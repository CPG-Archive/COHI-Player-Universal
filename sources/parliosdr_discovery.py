####################################################
# COHI-Player-Universal
# Automatic search for parlioSDR boards (ESP32-P4) via mDNS / Zeroconf
# V1.0.0, 25.12.2026
# Author: Claus Peter Gallenmiller, cpg-radio@gmx.de
####################################################

# The parlioSDR firmware announces itself in the local network like the STEMlab,
# but with its own service type, so that the STEMlab search (_http._tcp, rp-...)
# does not treat it as a STEMlab:
#
#   host name   parliosdr-XXXXXX.local      (XXXXXX = last 6 hex digits of the MAC)
#   service     parliosdr-XXXXXX._parliosdr._tcp.local., port = control port (5000)
#   TXT         data=1234 ctrl=5000 mode=duc|raw bits=<DAC bits>
#
# The board has an address from the DHCP server or, without DHCP server, a link-local
# address (169.254.x.x). In both cases the search finds it under the same name.
#
# Limits (as for the STEMlab): mDNS uses multicast and does not pass routers, the board
# must be in the same network segment, the firewall must let UDP port 5353 through.
#
# Stand-alone test on the Raspberry Pi:
#   python3 parliosdr_discovery.py          (lists all boards found within 2 s)

import logging
import socket
import time

from zeroconf import ServiceBrowser, Zeroconf

from i18n import tr

logger = logging.getLogger(__name__)

SERVICE_TYPE = "_parliosdr._tcp.local."
NAME_PREFIX = "parliosdr-"
DEFAULT_WAIT_S = 2.0
PROBE_TIMEOUT_S = 3.0
AUTO_VALUES = ("", "auto", "0.0.0.0")      # smisdr_address values that mean "always search"


def _decode_txt(properties):
    """TXT entries (bytes -> bytes) as str -> str."""
    txt = {}
    for key, value in (properties or {}).items():
        k = key.decode("utf-8", "replace") if isinstance(key, bytes) else str(key)
        if value is None:
            v = ""
        elif isinstance(value, bytes):
            v = value.decode("utf-8", "replace")
        else:
            v = str(value)
        txt[k] = v
    return txt


class ParlioListener:
    """Collects all parlioSDR boards announced while the search is running."""

    def __init__(self):
        self.devices = {}                      # service name -> device dict

    def _read(self, zc, service_type, name):
        if not name.startswith(NAME_PREFIX):
            return
        info = zc.get_service_info(service_type, name)
        if info is None:
            return
        ipv4 = [socket.inet_ntoa(a) for a in info.addresses if len(a) == 4]
        if not ipv4:
            return
        txt = _decode_txt(info.properties)
        self.devices[name] = {
            "name": name.split(".")[0],         # parliosdr-XXXXXX
            "host": (info.server or "").rstrip("."),
            "ip": ipv4[0],
            "ips": ipv4,                        # all IPv4 addresses announced for this board
            "control_port": info.port,
            "data_port": int(txt.get("data", 1234)) if txt.get("data", "").isdigit() else 1234,
            "mode": txt.get("mode", ""),
            "bits": txt.get("bits", ""),
        }

    def add_service(self, zc, service_type, name):
        self._read(zc, service_type, name)

    def update_service(self, zc, service_type, name):
        self._read(zc, service_type, name)    # e.g. new address after DHCP <-> link-local

    def remove_service(self, zc, service_type, name):
        self.devices.pop(name, None)


def search_parliosdr(wait_s=DEFAULT_WAIT_S):
    """Search the local network for parlioSDR boards.

    Returns a list of dicts (name, host, ip, ips, control_port, data_port, mode, bits),
    sorted by name, so that the same board is chosen every time if there are several.
    """
    zc = Zeroconf()
    try:
        listener = ParlioListener()
        ServiceBrowser(zc, SERVICE_TYPE, listener)
        time.sleep(wait_s)
        devices = sorted(listener.devices.values(), key=lambda d: d["name"])
    finally:
        zc.close()
    for d in devices:
        logger.info("parlioSDR found: %s (%s) at %s, control port %s, data port %s, mode %s, %s bit",
                    d["name"], d["host"], d["ip"], d["control_port"], d["data_port"],
                    d["mode"] or "?", d["bits"] or "?")
    return devices


def is_auto_address(address):
    """True for smisdr_address values that mean "search the network every time"."""
    return str(address or "").strip().lower() in AUTO_VALUES


def probe(address, port, timeout=PROBE_TIMEOUT_S):
    """TCP connection to the control port. Returns None if reachable, else the error text."""
    try:
        with socket.create_connection((address, port), timeout=timeout):
            return None
    except OSError as exc:
        return str(exc)


def resolve_address(address, control_port, info_cb=None):
    """Address to use for a smiSDR / parlioSDR, same procedure as for the STEMlab:

    1. smisdr_address is a fixed address / name: TCP connection to the control port
       (3 s timeout). If it answers, the address is used without a search.
    2. smisdr_address is auto (or does not answer): mDNS search, the first board
       (sorted by name) is used.

    Returns (address, error). address is None if nothing was found; error is then the
    reason (text of the failed probe, if there was one).
    """
    error = None
    if not is_auto_address(address):
        error = probe(address, control_port)
        if error is None:
            return address, None
        logger.info("smisdr: %s:%s not reachable (%s) - searching parlioSDR via mDNS",
                    address, control_port, error)
        if info_cb:
            info_cb(tr("no response from {address}, searching network ...").format(address=address))
    devices = search_parliosdr()
    if not devices:
        return None, error
    found = _first_reachable(devices, control_port)
    if found is None:
        # announced, but no address answers on the control port (e.g. an outdated record)
        logger.warning("smisdr: parlioSDR found, but no announced address answers on port %s: %s",
                       control_port, [d["ips"] for d in devices])
        return None, tr("no announced address answers")
    if info_cb:
        info_cb(tr("parlioSDR found: {address}").format(address=found))
    return found, None


def _first_reachable(devices, control_port, timeout=1.0):
    """First announced address (boards sorted by name) that answers on the control port.

    A board can be reachable via LAN and USB at the same time, and a record from an earlier
    connection can still be around - so the addresses are checked instead of taking the first one.
    """
    for d in devices:
        for ip in d.get("ips") or [d["ip"]]:
            if probe(ip, d.get("control_port") or control_port, timeout) is None:
                return ip
    return None


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    found = search_parliosdr()
    if not found:
        print("no parlioSDR found (same network segment? UDP port 5353 open?)")
