####################################################
# COHI-Player-Universal
# V1.2.0, 12.11.2026
# Author: Claus Peter Gallenmiller, cpg-radio@gmx.de
# Modified by radiolab81:
#   V1.1.0, 10.11.2026: smiSDR / parlioSDR output with 8 to 14 bit DAC formats
#   V1.1.1, 11.11.2026: UDP field strength control, sferics / lightning simulation (AMWaveSynth protocol)
#   V1.2.6, 30.11.2026: texts of the parlioSDR operating mode (mode raw / mode duc)
#   V1.2.10, 14.12.2026 (CPG): text for a refused shutdown without root
####################################################

TEXTS = {
    "switch to stream view": "zur Stream-Ansicht wechseln",
    "switch to player view": "zur Player-Ansicht wechseln",
    "COHI-Player": "COHI-Player",
    "COHI-Stream": "COHI-Stream",
    "RF backend:\n": "HF-Backend:\n",
    "RF backend:": "HF-Backend:",
    "currently playing WAV file: ": "aktuell gespielte WAV-Datei: ",
    "currently playing WAV file: {name}": "aktuell gespielte WAV-Datei: {name}",
    "currently playing live streams: ": "aktuell gespielte Live-Streams: ",
    "currently playing live streams: {name}": "aktuell gespielte Live-Streams: {name}",
    "current playing time: ": "aktuelle Spielzeit: ",
    "total playing time: ": "Gesamtspielzeit: ",
    "Previous WAV": "Vorige WAV",
    "Restart": "Neustart",
    "Next WAV": "Nächste WAV",
    "Pause": "Pause",
    "Continue": "Weiter",
    "ON/OFF": "AN/AUS",
    "Shutdown": "Aus",
    "Quit": "Beenden",
    "Spectrum": "Spektrum",
    "Waveform": "Zeitverlauf",
    "Load": "Laden",
    "Save": "Sichern",
    "Edit": "Ändern",
    "WAV File": "WAV-Datei",
    "Duration": "Dauer",
    "Src.": "Qu.",
    "Path": "Pfad",
    "Status": "Status",
    "Freq.": "Freq.",
    "BW": "BB",
    "Station": "Sender",
    "connecting ({device}) ...": "verbinde ({device}) ...",
    "connected ({device}): {address}": "verbunden ({device}): {address}",
    "error: {message}": "Fehler: {message}",
    "no WAV files found, program will exit": "keine WAV-Dateien gefunden, Programm wird beendet",
    "Load station list": "Senderliste laden",
    "Save station list": "Senderliste speichern",
    "CSV files (*.csv)": "CSV-Dateien (*.csv)",
    "No valid stations found in {file}.": "In {file} wurden keine gültigen Sender gefunden.",
    "Saving failed: {error}": "Speichern fehlgeschlagen: {error}",
    "Edit station": "Sender bearbeiten",
    "Delete station": "Sender löschen",
    "Please select a row in the table first.": "Bitte zuerst eine Zeile in der Tabelle auswählen.",
    "FATAL ERROR": "SCHWERER FEHLER",
    "not found": "nicht gefunden",
    "C++ tool not found": "C++-Werkzeug nicht gefunden",
    "Please run 'make' in the installation directory to compile the required C++ tools (see Makefile).":
        "Bitte im Installationsverzeichnis 'make' ausführen, um die benötigten C++-Werkzeuge zu übersetzen (siehe Makefile).",
    "Confirm shutdown": "Herunterfahren bestätigen",
    "Do you really want to shut down the system?": "Soll das System wirklich heruntergefahren werden?",
    "Unsaved changes": "Ungespeicherte Änderungen",
    "The live station list has been modified and not saved yet. Quit anyway?":
        "Die Live-Senderliste wurde geändert und noch nicht gespeichert. Trotzdem beenden?",

    "unknown hwconfig '{value}' in config_sdr.yaml (known: {known})":
        "unbekannte hwconfig '{value}' in config_sdr.yaml (bekannt: {known})",
    "unexpected error while connecting: {error}": "unerwarteter Fehler beim Verbinden: {error}",
    "device not found / not reachable": "Gerät nicht gefunden / nicht erreichbar",
    "unexpected error during device configuration: {error}":
        "unerwarteter Fehler bei der Gerätekonfiguration: {error}",
    "station list could not be updated: {error}": "Senderliste konnte nicht aktualisiert werden: {error}",
    "shutting down host system ...": "fahre Rechner herunter ...",
    "The computer could not be shut down (no permission). Please shut it down via the system menu.":
        "Der Rechner konnte nicht heruntergefahren werden (keine Berechtigung). Bitte über das Systemmenü herunterfahren.",
    "unexpected error during shutdown: {error}": "unerwarteter Fehler beim Herunterfahren: {error}",
    "no WAV files found, playback not possible": "keine WAV-Dateien gefunden, Wiedergabe nicht möglich",
    "invalid header: {file}": "ungültiger Header: {file}",
    "unexpected error during playback: {error}": "unerwarteter Fehler bei der Wiedergabe: {error}",
    "streaming error: {error}": "Streaming-Fehler: {error}",

    "no response from {address}, searching network ...":
        "keine Antwort von {address}, durchsuche das Netzwerk ...",
    "STEMlab found: {address}": "STEMlab gefunden: {address}",
    "connection kept unchanged": "Verbindung unverändert beibehalten",
    "no connection to the STEMlab - server could not be started":
        "keine Verbindung zum STEMlab - Server konnte nicht gestartet werden",
    "SSH connection to {address} failed: {error}": "SSH-Verbindung zu {address} fehlgeschlagen: {error}",
    "socket connection to the STEMlab failed: {error}":
        "Socket-Verbindung zum STEMlab fehlgeschlagen: {error}",
    "socket streaming started": "Socket-Streaming gestartet",
    "station list could not be loaded: {error}": "Senderliste konnte nicht geladen werden: {error}",
    "cohi_stemlab_live_upconverter not found: {path} (see cohi_stemlab_live_upconverter.cpp - must be compiled first, e.g. with 'make', or set stemlab_live_upconverter_path in config_sdr.yaml)":
        "cohi_stemlab_live_upconverter nicht gefunden: {path} (siehe cohi_stemlab_live_upconverter.cpp - muss zuerst übersetzt werden, z. B. mit 'make', oder stemlab_live_upconverter_path in config_sdr.yaml setzen)",
    "cohi_stemlab_live_upconverter could not be started: {error}":
        "cohi_stemlab_live_upconverter konnte nicht gestartet werden: {error}",
    "cohi_stemlab_live_upconverter terminated unexpectedly (return code {code}{detail})":
        "cohi_stemlab_live_upconverter unerwartet beendet (Rückgabecode {code}{detail})",
    "shutting down STEMlab ...": "fahre STEMlab herunter ...",
    "STEMlab shut down": "STEMlab heruntergefahren",

    "fl2k_file not found: {path}": "fl2k_file nicht gefunden: {path}",
    "output pipeline kept unchanged": "Ausgabe-Pipeline unverändert beibehalten",
    "ffmpeg/fl2k_file could not be started: {error}":
        "ffmpeg/fl2k_file konnte nicht gestartet werden: {error}",
    "fl2k upconverter started (IF {if_hz} Hz, target sample rate {rate} Hz)":
        "fl2k-Upconverter gestartet (ZF {if_hz} Hz, Ziel-Abtastrate {rate} Hz)",
    "ratio of target to source sample rate ({ratio:.2f}) is not a power of two - may cause audio problems.":
        "Verhältnis von Ziel- zu Quell-Abtastrate ({ratio:.2f}) ist keine Zweierpotenz - kann Tonprobleme verursachen.",
    "stopping ffmpeg/fl2k_file ...": "beende ffmpeg/fl2k_file ...",
    "fl2k pipeline stopped": "fl2k-Pipeline beendet",
    "cohi_native_upconverter not found: {path} (see cohi_native_upconverter.cpp - must be compiled first, e.g. with 'make', or set fl2k_cpp_upconverter_path in config_sdr.yaml)":
        "cohi_native_upconverter nicht gefunden: {path} (siehe cohi_native_upconverter.cpp - muss zuerst übersetzt werden, z. B. mit 'make', oder fl2k_cpp_upconverter_path in config_sdr.yaml setzen)",
    "COHI-Stream: {count} stations started": "COHI-Stream: {count} Sender gestartet",
    "cohi_native_upconverter/fl2k_file could not be started: {error}":
        "cohi_native_upconverter/fl2k_file konnte nicht gestartet werden: {error}",
    "fl2k upconverter (cpp) started (IF {if_hz} Hz, target sample rate {rate} Hz)":
        "fl2k-Upconverter (cpp) gestartet (ZF {if_hz} Hz, Ziel-Abtastrate {rate} Hz)",
    "cohi_native_upconverter terminated unexpectedly (return code {code}{detail})":
        "cohi_native_upconverter unerwartet beendet (Rückgabecode {code}{detail})",
    "fl2k (native): target sample rate {target} Hz is not an integer multiple of the recording sample rate {source} Hz - this path currently only supports integer ratios. Please use fl2k_upconverter: ffmpeg or report it so it can be extended.":
        "fl2k (native): Ziel-Abtastrate {target} Hz ist kein ganzzahliges Vielfaches der Abtastrate der Aufnahme ({source} Hz) - dieser Pfad unterstützt derzeit nur ganzzahlige Verhältnisse. Bitte fl2k_upconverter: ffmpeg verwenden oder melden, damit er erweitert werden kann.",
    "fl2k_file could not be started: {error}": "fl2k_file konnte nicht gestartet werden: {error}",
    "fl2k upconverter (native) started (IF {if_hz} Hz, target sample rate {rate} Hz, upsampling {factor}x)":
        "fl2k-Upconverter (native) gestartet (ZF {if_hz} Hz, Ziel-Abtastrate {rate} Hz, Überabtastung {factor}x)",

    "{file} could not be read: {error}": "{file} konnte nicht gelesen werden: {error}",
    "no WAV directories (filename/filename2/...) configured in {file}":
        "in {file} sind keine WAV-Verzeichnisse (filename/filename2/...) konfiguriert",
    "invalid value for {key} in {file}: {error}": "ungültiger Wert für {key} in {file}: {error}",
    "{key} in {file} must not be negative": "{key} in {file} darf nicht negativ sein",
    "invalid value for {key} in {file}: '{value}' (valid: {valid})":
        "ungültiger Wert für {key} in {file}: '{value}' (gültig: {valid})",
    "{key} must be set in {file} for hwconfig: {hwconfig} and program_variant: COHI-Stream (there is no WAV file there from which LO frequency/sample rate could be taken automatically)":
        "{key} muss in {file} gesetzt sein bei hwconfig: {hwconfig} und program_variant: COHI-Stream (dort gibt es keine WAV-Datei, aus der LO-Frequenz/Abtastrate automatisch übernommen werden könnten)",
    "{key} in {file} must be positive": "{key} in {file} muss positiv sein",
    "invalid value for {key} in {file} (known: {valid})":
        "ungültiger Wert für {key} in {file} (bekannt: {valid})",

    "Frequency (kHz):": "Frequenz (kHz):",
    "Bandwidth (kHz):": "Bandbreite (kHz):",
    "Station name:": "Sendername:",
    "Add": "Hinzufügen",
    "Modify": "Ändern",
    "Delete": "Löschen",
    "Cancel": "Abbrechen",
    "Invalid input": "Ungültige Eingabe",
    "Frequency and bandwidth must be valid numbers (e.g. 556.0)":
        "Frequenz und Bandbreite müssen gültige Zahlen sein (z. B. 556.0)",
    "Station name must not be empty": "Der Sendername darf nicht leer sein",
    "URL must not be empty": "Die URL darf nicht leer sein",

    "COHI-Player Debug: Spectrum / Waterfall": "COHI-Player Debug: Spektrum / Wasserfall",
    "Frequency range up to:": "Frequenzbereich bis:",
    "Smoothing:": "Glättung:",
    "Frequency": "Frequenz",
    "Level": "Pegel",
    "COHI-Player Debug: Waveform": "COHI-Player Debug: Zeitverlauf",
    "Stop": "Stopp",
    "Reset": "Zurücksetzen",
    "Show magnitude": "Betrag anzeigen",
    "Show I/Q": "I/Q anzeigen",
    "Output signal waveform": "Zeitverlauf des Ausgangssignals",
    "Sample": "Abtastwert",
    "Amplitude": "Amplitude",
    "Min: {min}   Max: {max}": "Min: {min}   Max: {max}",

    "Error: PyYAML is not installed.": "Fehler: PyYAML ist nicht installiert.",
    "Install with: pip install pyyaml --break-system-packages":
        "Installation mit: pip install pyyaml --break-system-packages",
    "Error: PyQt5 is not installed.": "Fehler: PyQt5 ist nicht installiert.",
    "Install with: pip install PyQt5 --break-system-packages":
        "Installation mit: pip install PyQt5 --break-system-packages",
    "(For the terminal version without a graphical interface see cohi_config_setup.py)":
        "(Für die Terminal-Version ohne grafische Oberfläche siehe cohi_config_setup.py)",
    "STEMlab (Red Pitaya)": "STEMlab (Red Pitaya)",
    "FL2K (USB VGA dongle as improvised RF transmitter)":
        "FL2K (USB-VGA-Dongle als improvisierter HF-Sender)",
    "WAV playback only (historical recordings)": "nur WAV-Wiedergabe (historische Aufnahmen)",
    "internet live streams only": "nur Internet-Livestreams",
    "both at once (WAV + live streams)": "beides gleichzeitig (WAV + Livestreams)",
    '3.5" small display (e.g. Raspberry Pi 4 with touchscreen)':
        '3,5"-Kleindisplay (z. B. Raspberry Pi 4 mit Touchscreen)',
    '7" or larger': '7" oder größer',
    "automatic (follow the system language)": "automatisch (der Systemsprache folgen)",
    "  <- current": "  <- aktuell",
    "COHI-Player Configuration Assistant": "COHI-Player Konfigurationsassistent",
    "COHI-Player Configuration": "COHI-Player Konfiguration",
    "Summary": "Zusammenfassung",
    "[Y/n]": "[J/n]",
    "[y/N]": "[j/N]",
    "Step 1/4: Output hardware": "Schritt 1/4: Ausgabe-Hardware",
    "Step 2/4: Operating mode": "Schritt 2/4: Betriebsart",
    "Step 3/4: Display size": "Schritt 3/4: Displaygröße",
    "Step 4/4: Language (takes effect after restart)": "Schritt 4/4: Sprache (wirkt nach Neustart)",
    "Output hardware": "Ausgabe-Hardware",
    "Operating mode": "Betriebsart",
    "Display size": "Displaygröße",
    "1. Output hardware": "1. Ausgabe-Hardware",
    "2. Operating mode": "2. Betriebsart",
    "3. Display size": "3. Displaygröße",
    "Selection [1-{count}, Enter = keep unchanged]: ":
        "Auswahl [1-{count}, Enter = unverändert lassen]: ",
    "  Please enter a number between 1 and {count} (or press Enter).":
        "  Bitte eine Zahl zwischen 1 und {count} eingeben (oder Enter drücken).",
    "Error while reading {file}: {error}": "Fehler beim Lesen von {file}: {error}",
    "Error while writing: {error}": "Fehler beim Schreiben: {error}",
    "Warning: {file} is not valid YAML ({error})": "Warnung: {file} ist kein gültiges YAML ({error})",
    "Current values cannot be read reliably - defaults are assumed. Please check the file carefully after saving.":
        "Die aktuellen Werte können nicht zuverlässig gelesen werden - es werden Standardwerte angenommen. Bitte die Datei nach dem Speichern sorgfältig prüfen.",
    "{file} was not found.": "{file} wurde nicht gefunden.",
    "Please run this in the COHI-Player installation directory, or pass the path as an argument:":
        "Bitte im Installationsverzeichnis von COHI-Player ausführen oder den Pfad als Argument übergeben:",
    "Current configuration in {file}:": "Aktuelle Konfiguration in {file}:",
    "Note: {variant!r} with hwconfig: fl2k requires fl2k_upconverter: cpp (current: {current!r}).":
        "Hinweis: {variant!r} mit hwconfig: fl2k erfordert fl2k_upconverter: cpp (aktuell: {current!r}).",
    "Set it to 'cpp' automatically?": "Automatisch auf 'cpp' setzen?",
    "WARNING: fl2k_upconverter stays at {current!r} - {variant!r} will NOT work with it. Please check fl2k_upconverter manually in {file} afterwards.":
        "WARNUNG: fl2k_upconverter bleibt bei {current!r} - {variant!r} funktioniert damit NICHT. Bitte fl2k_upconverter anschließend in {file} manuell prüfen.",
    "NOTE: hwconfig: stemlab + program_variant: COHI-Stream additionally requires stemlab_live_lo_freq and stemlab_live_sample_rate in {file} - this tool does NOT set these values (they depend on the actual station list). Please add them manually afterwards - see the comments at the relevant place in the file.":
        "HINWEIS: hwconfig: stemlab + program_variant: COHI-Stream erfordert zusätzlich stemlab_live_lo_freq und stemlab_live_sample_rate in {file} - dieses Werkzeug setzt diese Werte NICHT (sie hängen von der tatsächlichen Senderliste ab). Bitte anschließend manuell ergänzen - siehe die Kommentare an der entsprechenden Stelle in der Datei.",
    "{label}: {old}  (unchanged)": "{label}: {old}  (unverändert)",
    "No changes were made.": "Es wurden keine Änderungen vorgenommen.",
    "Save {file} now with these changes?": "{file} jetzt mit diesen Änderungen speichern?",
    "Cancelled, no changes saved.": "Abgebrochen, nichts gespeichert.",
    "Warning: key '{key}:' was not found in the file - please add '{key}: {value}' manually.":
        "Warnung: Schlüssel '{key}:' wurde in der Datei nicht gefunden - bitte '{key}: {value}' manuell ergänzen.",
    "Saved. Backup copy of the previous version: {file}":
        "Gespeichert. Sicherungskopie der vorherigen Version: {file}",
    "Cancelled.": "Abgebrochen.",
    "hwconfig: stemlab + program_variant: COHI-Stream additionally requires stemlab_live_lo_freq and stemlab_live_sample_rate in config_sdr.yaml - this tool does NOT set these values (they depend on the actual station list). Please add them manually afterwards.":
        "hwconfig: stemlab + program_variant: COHI-Stream erfordert zusätzlich stemlab_live_lo_freq und stemlab_live_sample_rate in config_sdr.yaml - dieses Werkzeug setzt diese Werte NICHT (sie hängen von der tatsächlichen Senderliste ab). Bitte anschließend manuell ergänzen.",
    "{variant!r} with hwconfig: fl2k requires fl2k_upconverter: cpp (current: {current!r}). It will be set automatically when saving.":
        "{variant!r} mit hwconfig: fl2k erfordert fl2k_upconverter: cpp (aktuell: {current!r}). Es wird beim Speichern automatisch gesetzt.",
    "The following changes will be saved:": "Folgende Änderungen werden gespeichert:",
    "Save now?": "Jetzt speichern?",
    "Save changes?": "Änderungen speichern?",
    "Saved": "Gespeichert",
    "No changes": "Keine Änderungen",
    "{file} has been updated.\nBackup copy: {backup}": "{file} wurde aktualisiert.\nSicherungskopie: {backup}",
    "Note:": "Hinweis:",
    "Warning: the following keys were not found in the file and must be added manually: {keys}":
        "Warnung: Die folgenden Schlüssel wurden in der Datei nicht gefunden und müssen manuell ergänzt werden: {keys}",
    "Error while saving": "Fehler beim Speichern",

    "COHI-Coder": "COHI-Coder",
    "": "",
    "Ready": "Bereit",
    "Parameter": "Parameter",
    "Output File Name:": "Name der Ausgabedatei:",
    "Browse...": "Durchsuchen ...",
    "Path to Soundfiles:": "Pfad zu den Audiodateien:",
    "Duration (s or h:m:s):": "Dauer (s oder h:m:s):",
    "LO-Frequency (Hz):": "LO-Frequenz (Hz):",
    "Sample Rate (Hz):": "Abtastrate (Hz):",
    "Modulation Depth:": "Modulationsgrad:",
    "Audio Bandwidth (Hz):": "Audiobandbreite (Hz):",
    "Silence between Audios (s):": "Stille zwischen Audios (s):",
    "Seed:": "Startwert (Seed):",
    "Peak Estimation Timing (s):": "Zeitraum Spitzenwertschätzung (s):",
    "Peak Safety Margin (dB):": "Sicherheitsabstand Spitzenwert (dB):",
    "File Split Timing (s):": "Dateiteilung nach (s):",
    "e.g. AM2_cohi_coder_0.wav": "z. B. AM2_cohi_coder_0.wav",
    "e.g. /home/pi/Sound": "z. B. /home/pi/Sound",
    "empty = automatic": "leer = automatisch",
    "empty = random": "leer = zufällig",
    "empty = single continuous file": "leer = eine durchgehende Datei",
    "Automatic": "Automatisch",
    "Start": "Start",
    "End (current)": "Ende (aktuell)",
    "Reset Min/Max": "Min/Max zurücksetzen",
    "Level: -": "Pegel: -",
    "Level min: {min}%   max: {max}%": "Pegel min: {min}%   max: {max}%",
    "COHI-Coder - Spectrum preview": "COHI-Coder - Spektrum-Vorschau",
    "COHI-Coder - Waveform preview": "COHI-Coder - Zeitverlauf-Vorschau",
    "Duration must be greater than 0": "Die Dauer muss größer als 0 sein",
    "Select sound file directory": "Verzeichnis der Audiodateien wählen",
    "Select output file": "Ausgabedatei wählen",
    "WAV files (*.wav)": "WAV-Dateien (*.wav)",
    "Load playlist": "Playlist laden",
    "M3U playlists (*.m3u);;All files (*)": "M3U-Playlists (*.m3u);;Alle Dateien (*)",
    "M3U playlists (*.m3u)": "M3U-Playlists (*.m3u)",
    "Save playlist": "Playlist speichern",
    "Rendering ...": "Berechne ...",
    "Loaded: {name} ({count} stations)": "Geladen: {name} ({count} Sender)",
    "[CP1252 detected instead of UTF-8]": "[CP1252 statt UTF-8 erkannt]",
    "Nothing to save": "Nichts zu speichern",
    "No playlist is loaded.": "Es ist keine Playlist geladen.",
    "Already running": "Läuft bereits",
    "A rendering job is already running.": "Es läuft bereits eine Berechnung.",
    "No playlist": "Keine Playlist",
    "Please load or create a playlist first.": "Bitte zuerst eine Playlist laden oder erstellen.",
    "Invalid file name": "Ungültiger Dateiname",
    "The output file name must end with '_0.wav'.": "Der Name der Ausgabedatei muss auf '_0.wav' enden.",
    "Invalid path": "Ungültiger Pfad",
    "Please enter a valid sound file path.": "Bitte einen gültigen Pfad zu den Audiodateien angeben.",
    "Done": "Fertig",
    "Error while rendering - see log": "Fehler bei der Berechnung - siehe Log",
    "Error": "Fehler",
    "No file": "Keine Datei",
    "Please render a WAV file first (Start button).":
        "Bitte zuerst eine WAV-Datei berechnen (Schaltfläche Start).",
    "Saved: {name}": "Gespeichert: {name}",
    "{status} - duration: {min} to {max}": "{status} - Dauer: {min} bis {max}",
    "Invalid duration": "Ungültige Dauer",
    "Rendering completed:": "Berechnung abgeschlossen:",
    "Done: {path}": "Fertig: {path}",
    "cohi_coder.py exited with exit code {code}.": "cohi_coder.py wurde mit Exit-Code {code} beendet.",
    "Invalid time format: '{text}' (expected H:MM:SS or MM:SS)":
        "Ungültiges Zeitformat: '{text}' (erwartet H:MM:SS oder MM:SS)",
    "Error while loading": "Fehler beim Laden",
    "Edit playlist group": "Playlist-Gruppe bearbeiten",
    "Add Track...": "Titel hinzufügen ...",
    "Remove Track": "Titel entfernen",
    "Move Up": "Nach oben",
    "Move Down": "Nach unten",
    "Select sound files": "Audiodateien wählen",
    "Audio files (*.mp3 *.wav *.flac *.ogg *.m4a);;All files (*)":
        "Audiodateien (*.mp3 *.wav *.flac *.ogg *.m4a);;Alle Dateien (*)",
    "Title": "Titel",
    "File name": "Dateiname",
    "Frequency must be greater than 0": "Die Frequenz muss größer als 0 sein",
    "At least one track is required (see 'Add Track...')":
        "Mindestens ein Titel ist erforderlich (siehe 'Titel hinzufügen ...')",
    "Frequency must be a valid number (e.g. 576.0)": "Die Frequenz muss eine gültige Zahl sein (z. B. 576.0)",
    "File does not start with #EXTM3U - not a valid extended M3U playlist (see m3u_playlist.py)":
        "Datei beginnt nicht mit #EXTM3U - keine gültige erweiterte M3U-Playlist (siehe m3u_playlist.py)",
    "invalid carrier frequency": "ungültige Trägerfrequenz",
    "no tracks": "keine Titel",
    "all files missing": "alle Dateien fehlen",
    "{missing}/{total} files missing": "{missing}/{total} Dateien fehlen",
    'File cannot be decoded as {encoding} ({error}) - if it is an older file created on Windows, try encoding="cp1252"':
        'Datei kann nicht als {encoding} gelesen werden ({error}) - bei einer älteren, unter Windows erstellten Datei encoding="cp1252" versuchen',
    "Station '{name}': no #EXTGRP (carrier frequency) given":
        "Sender '{name}': kein #EXTGRP (Trägerfrequenz) angegeben",
    "Station '{name}': contains no tracks": "Sender '{name}': enthält keine Titel",
    "Line {line}: #EXTGRP without a preceding #PLAYLIST": "Zeile {line}: #EXTGRP ohne vorangehendes #PLAYLIST",
    "Line {line}: #EXTGRP frequency '{value}' is not a number":
        "Zeile {line}: #EXTGRP-Frequenz '{value}' ist keine Zahl",
    "Line {line}: file name '{name}' without a preceding #PLAYLIST":
        "Zeile {line}: Dateiname '{name}' ohne vorangehendes #PLAYLIST",
    "Station lists (*.csv *.m3u *.m3u8);;CSV files (*.csv);;M3U playlists (*.m3u *.m3u8);;All files (*)":
        "Senderlisten (*.csv *.m3u *.m3u8);;CSV-Dateien (*.csv);;M3U-Playlists (*.m3u *.m3u8);;Alle Dateien (*)",
    "LO frequency/sample rate of this list take effect after a restart":
        "LO-Frequenz/Samplerate dieser Liste wirken erst nach einem Neustart",
    "This station has {count} entries from an M3U list (first one shown). Keep the URL unchanged to keep the playlist; a different URL replaces it.":
        "Dieser Sender hat {count} Einträge aus einer M3U-Liste (der erste ist angezeigt). URL unverändert lassen, um die Playlist zu behalten; eine andere URL ersetzt sie.",
    'smiSDR / parlioSDR (Raspberry SMI or ESP32-P4 via network, 5 / 12.5 MSps)':
        'smiSDR / parlioSDR (Raspberry SMI oder ESP32-P4 über das Netzwerk, 5 / 12,5 MS/s)',
    'NOTE: hwconfig: smisdr - please check smisdr_address, the ports and smisdr_sample_rate in {file} - this tool does NOT set these values.':
        'HINWEIS: hwconfig: smisdr - bitte smisdr_address, die Ports und smisdr_sample_rate in {file} prüfen - dieses Programm setzt diese Werte NICHT.',
    'hwconfig: smisdr - please check smisdr_address, the ports and smisdr_sample_rate in config_sdr.yaml - this tool does NOT set these values.':
        'hwconfig: smisdr - bitte smisdr_address, die Ports und smisdr_sample_rate in config_sdr.yaml prüfen - dieses Programm setzt diese Werte NICHT.',
    'smiSDR/parlioSDR not reachable at {address}:{port} ({error})':
        'smiSDR/parlioSDR nicht erreichbar unter {address}:{port} ({error})',
    'smiSDR/parlioSDR control port {address}:{port} did not accept the width/rate command':
        'Steuerport {address}:{port} der smiSDR/parlioSDR hat den Befehl width/rate nicht angenommen',
    'smiSDR/parlioSDR data port {address}:{port} not reachable ({error})':
        'Datenport {address}:{port} der smiSDR/parlioSDR nicht erreichbar ({error})',
    'recording (up to {edge} Hz) does not fit the smisdr output rate ({setting}) - use a higher smisdr_sample_rate':
        'Aufnahme (bis {edge} Hz) passt nicht zur smisdr-Ausgaberate ({setting}) - bitte eine höhere smisdr_sample_rate verwenden',
    '{key} in {file}: without a control port (smisdr_control_port: 0) the rate cannot be set on the device - please give 5, 10 or 12.5 explicitly':
        '{key} in {file}: ohne Steuerport (smisdr_control_port: 0) kann die Rate am Gerät nicht gesetzt werden - bitte 5, 10 oder 12.5 explizit angeben',
    'cohi_native_upconverter could not be started: {error}':
        'cohi_native_upconverter konnte nicht gestartet werden: {error}',
    'smisdr output started (IF {if_hz} Hz, {rate} MSps, {fmt})':
        'smisdr-Ausgabe gestartet (ZF {if_hz} Hz, {rate} MSps, {fmt})',
    'smisdr connection lost: {error}':
        'smisdr-Verbindung verloren: {error}',
    'stopping cohi_native_upconverter ...':
        'beende cohi_native_upconverter ...',
    'smisdr output stopped':
        'smisdr-Ausgabe beendet',
    'smiSDR / parlioSDR with FPGA DUC (baseband I/Q, in-band signaling)':
        'smiSDR / parlioSDR mit FPGA-DUC (Basisband-I/Q, In-Band-Signalisierung)',
    'NOTE: hwconfig: smisdr_iq - please check smisdr_address and the ports in {file} - this tool does NOT set these values.':
        'HINWEIS: hwconfig: smisdr_iq - bitte smisdr_address und die Ports in {file} prüfen - dieses Programm setzt diese Werte NICHT.',
    'hwconfig: smisdr_iq - please check smisdr_address and the ports in config_sdr.yaml - this tool does NOT set these values.':
        'hwconfig: smisdr_iq - bitte smisdr_address und die Ports in config_sdr.yaml prüfen - dieses Programm setzt diese Werte NICHT.',
    'recording (up to {edge} Hz) is above the usable range of the DUC ({limit} Hz) - check smisdr_iq_ref_clock':
        'Aufnahme (bis {edge} Hz) liegt oberhalb des nutzbaren Bereichs des DUC ({limit} Hz) - bitte smisdr_iq_ref_clock prüfen',
    'smisdr_iq output started (NCO {freq} Hz, I/Q {rate} kSps, DUC in the FPGA)':
        'smisdr_iq-Ausgabe gestartet (NCO {freq} Hz, I/Q {rate} kS/s, DUC im FPGA)',
    'sample rate {rate} Hz of the recording is not supported by the DUC gateware (only 250000, 500000 and 1250000 Hz)':
        'Samplerate {rate} Hz der Aufnahme wird vom DUC-Gateware nicht unterstützt (nur 250000, 500000 und 1250000 Hz)',
    'stopping smisdr_iq output ...':
        'beende smisdr_iq-Ausgabe ...',
    'smisdr_iq output stopped':
        'smisdr_iq-Ausgabe beendet',
    'the control port {address}:{port} is not reachable':
        'der Steuerport {address}:{port} ist nicht erreichbar',
    "the device did not switch to mode {mode} (answer: '{answer}')":
        "das Gerät hat nicht auf den Modus {mode} umgeschaltet (Antwort: '{answer}')",
    "smisdr_iq_dsp is 'soft', but the device does not know the command 'mode' (no software DUC) - use smisdr_iq_dsp: fpga or auto":
        "smisdr_iq_dsp steht auf 'soft', aber das Gerät kennt den Befehl 'mode' nicht (kein Soft-DUC) - bitte smisdr_iq_dsp: fpga oder auto verwenden",
    'smisdr_iq output started (NCO {freq} Hz, I/Q {rate} kSps, soft DUC of the ESP32)':
        'smisdr_iq-Ausgabe gestartet (NCO {freq} Hz, I/Q {rate} kS/s, Soft-DUC des ESP32)',
    'sending to the smiSDR/parlioSDR failed: {error}':
        'Senden an die smiSDR/parlioSDR fehlgeschlagen: {error}',
    'stemlab_live_sample_rate in {file} ({value}) is not supported by the DUC gateware of hwconfig: smisdr_iq (supported: {rates})':
        'stemlab_live_sample_rate in {file} ({value}) wird vom DUC-Gateware bei hwconfig: smisdr_iq nicht unterstützt (unterstützt: {rates})',
}
