####################################################
# COHI-Player-Universal
# Operating mode of parlioSDR on the control port (hwconfig: smisdr, smisdr_iq)
# V1.2.6, 30.11.2026, RL81
####################################################

# parlioSDR (ESP32-P4) has two modes, switched on the control port (port 5000):
#
#   "mode"       -> "mode raw" | "mode duc"     query
#   "mode duc"   -> "mode duc"                  the ESP32 mixes the I/Q stream up in software
#                                               (soft DUC, replaces the FPGA); expects the I/Q
#                                               stream with in-band signalling
#   "mode raw"   -> "mode raw"                  the stream is passed 1:1 to the DAC (finished RF
#                                               samples, or I/Q with in-band signalling for a real
#                                               FPGA behind the ESP32); can take up to 3 s if a
#                                               soft DUC session has to end first
#   "duc width 8|16", "duc offset on|off", "duc gain auto|<x>", ...   settings of the soft DUC
#
# A mode switch ends a running data connection and is a no-op if the mode is already set, so it
# is sent BEFORE the data connection is opened. The answer comes after the switch is complete.
# A plain smiSDR (Raspberry Pi) does not know these commands and sends no answer: the query then
# returns None and nothing else is sent - behaviour as before.

import logging
import re
import socket
import time

from i18n import tr

logger = logging.getLogger(__name__)

CONTROL_TIMEOUT_S = 0.5
QUERY_TIMEOUT_S = 0.3         # a device that knows "mode" answers at once
SWITCH_TIMEOUT_S = 6.0        # "mode raw" waits up to 3 s for the end of a soft DUC session
EXTRA_TIMEOUT_S = 1.0

IQ_DSP_AUTO = "auto"          # soft DUC of the ESP32 if the device knows modes, otherwise FPGA
IQ_DSP_SOFT = "soft"          # soft DUC demanded (error if the device has none)
IQ_DSP_FPGA = "fpga"          # in-band signalling passed on to an FPGA (device stays in mode raw)
IQ_DSP_VALUES = (IQ_DSP_AUTO, IQ_DSP_SOFT, IQ_DSP_FPGA)

_REPLY = re.compile(r"^mode\s+(raw|duc)\b", re.IGNORECASE)


class ModeError(Exception):
    """the message is meant for the user (already translated)"""


def parse_mode_switch(value):
    """smisdr_mode_switch: true / false"""
    if isinstance(value, bool):
        return value
    raise ValueError("true or false expected")


def parse_iq_dsp(value):
    """smisdr_iq_dsp: auto | soft | fpga"""
    text = IQ_DSP_AUTO if value is None else str(value).strip().lower()
    if text not in IQ_DSP_VALUES:
        raise ValueError("valid: " + ", ".join(IQ_DSP_VALUES))
    return text


def parse_duc_commands(value):
    """smisdr_duc_commands: list of settings for the soft DUC, each starting with 'duc '"""
    commands = value or []
    if isinstance(commands, str):
        commands = [commands]
    if not isinstance(commands, list) or not all(
            isinstance(c, str) and c.strip().lower().startswith("duc ") for c in commands):
        raise ValueError("a list of commands starting with 'duc ', e.g. [\"duc width 8\", \"duc offset on\"]")
    return tuple(c.strip() for c in commands)


def control_request(address, port, command, reply_timeout):
    """One short connection per command; the answer line is read. -> (reachable, reply):
    reachable is False if the connection failed; reply is '' if nothing came in time."""
    chunks = b""
    try:
        with socket.create_connection((address, port), timeout=CONTROL_TIMEOUT_S) as ctrl:
            ctrl.sendall(command.encode("ascii"))
            end = time.monotonic() + reply_timeout
            while b"\n" not in chunks:
                remaining = end - time.monotonic()
                if remaining <= 0:
                    break
                ctrl.settimeout(remaining)
                try:
                    data = ctrl.recv(256)
                except (socket.timeout, OSError):
                    break
                if not data:
                    break
                chunks += data
    except OSError as exc:
        logger.error("smisdr: control command %r to %s:%s failed: %s", command.strip(), address, port, exc)
        return False, ""
    reply = chunks.decode("ascii", "replace").splitlines()[0].strip() if chunks else ""
    logger.info("smisdr: control command %r -> %r", command.strip(), reply)
    return True, reply


def _unreachable(address, port):
    return ModeError(tr("the control port {address}:{port} is not reachable").format(
        address=address, port=port))


def query_mode(address, port):
    """-> 'raw' | 'duc' | None (the device does not know 'mode', e.g. smiSDR)"""
    reachable, reply = control_request(address, port, "mode\n", QUERY_TIMEOUT_S)
    if not reachable:
        raise _unreachable(address, port)
    match = _REPLY.match(reply)
    return match.group(1).lower() if match else None


def switch_mode(address, port, mode):
    """'raw' | 'duc'; waits for the answer, which comes after the switch has been completed"""
    reachable, reply = control_request(address, port, "mode {}\n".format(mode), SWITCH_TIMEOUT_S)
    if not reachable:
        raise _unreachable(address, port)
    match = _REPLY.match(reply)
    if not match or match.group(1).lower() != mode:
        raise ModeError(tr("the device did not switch to mode {mode} (answer: '{answer}')").format(
            mode=mode, answer=reply))
    logger.info("smisdr: device is in mode %s now", mode)


def send_extra(address, port, command):
    """one 'duc ...' setting; a refusal is only logged (the device keeps its previous setting)"""
    reachable, reply = control_request(address, port, command.strip() + "\n", EXTRA_TIMEOUT_S)
    if not reachable:
        raise _unreachable(address, port)
    if reply.lower().startswith(("fehler", "error", "duc status |")):
        logger.warning("smisdr: %r was refused by the device: %s", command, reply)


def prepare_iq(address, port, iq_dsp, duc_commands, has_modes=None):
    """Brings the device into the mode that fits the I/Q stream with in-band signalling.
    -> (soft_duc, has_modes): soft_duc True if the ESP32 mixes up (width / rate are then not
    sent). has_modes False/True is the answer of an earlier call (a device that does not know
    'mode' is not asked again)."""
    mode = None
    if has_modes is not False:
        mode = query_mode(address, port)
        has_modes = mode is not None
    if mode is None:
        if iq_dsp == IQ_DSP_SOFT:
            raise ModeError(tr(
                "smisdr_iq_dsp is 'soft', but the device does not know the command 'mode' "
                "(no software DUC) - use smisdr_iq_dsp: fpga or auto"))
        logger.info("smisdr_iq: device has no operating modes (smiSDR) - FPGA pass-through")
        return False, False
    if iq_dsp == IQ_DSP_FPGA:
        if mode == "duc":
            switch_mode(address, port, "raw")        # the I/Q stream goes to the FPGA behind the ESP32
        return False, True
    if mode != "duc":
        switch_mode(address, port, "duc")
    for command in duc_commands:
        send_extra(address, port, command)
    return True, True


def prepare_raw(address, port, has_modes=None):
    """Finished RF samples need "mode raw": a device in the soft DUC mode would read them as I/Q.
    -> has_modes (see prepare_iq)"""
    if has_modes is False:
        return False
    mode = query_mode(address, port)
    if mode == "duc":
        switch_mode(address, port, "raw")
    return mode is not None
