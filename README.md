<p align="center"><img src="docs/logo.png" width="220" alt="OnyxIO logo"></p>

<p align="center">
  <a href="LICENSE"><img alt="license" src="https://img.shields.io/github/license/Moepchi/OnyxIO?color=0a7bbb"></a>
  <a href="https://github.com/Moepchi/OnyxIO/actions/workflows/tests.yml"><img alt="tests" src="https://img.shields.io/github/actions/workflow/status/Moepchi/OnyxIO/tests.yml?branch=main&label=tests&logo=github"></a>
  <img alt="python" src="https://img.shields.io/badge/python-%3E%3D3.10-3776ab?logo=python&logoColor=white">
  <img alt="platform" src="https://img.shields.io/badge/platform-Windows%2010%20%7C%2011%20%7C%20Linux%20%28experimental%29-0078d4">
  <img alt="languages" src="https://img.shields.io/badge/UI-English%20%7C%20Deutsch-555">
  <a href="https://github.com/Moepchi/OnyxIO/releases/latest"><img alt="release" src="https://img.shields.io/github/v/release/Moepchi/OnyxIO?color=e05d1a"></a>
  <a href="https://github.com/Moepchi/OnyxIO/releases"><img alt="downloads" src="https://img.shields.io/github/downloads/Moepchi/OnyxIO/total?color=e05d1a"></a>
  <img alt="status" src="https://img.shields.io/badge/status-public%20beta-dfb317">
</p>

<p align="center"><a href="https://apps.microsoft.com/detail/9NRD7LWPDMGF?mode=direct"><img src="https://get.microsoft.com/images/en-us%20dark.svg" width="200" alt="Get it from Microsoft"></a></p>

# OnyxIO

*Formerly Dark Mount Deck.* A lean, open replacement for IO Center for the **be quiet! Dark Mount** keyboard on Windows (Linux experimental): the eight display keys
work like a Stream Deck, plus lighting and macros. One Python program, no installer, no account, no telemetry.

**Light Mount (experimental):** lighting (effects, layers, reactive keys) and macros on M1–M5 work, as does
key assignment including the dial and the Fn layer, tested by two users so far. No display keys or Media Dock on that board. Reports welcome as
GitHub issues, captures with the [capture kit](tools/lightmount-capture).

**[Deutsch weiter unten](#deutsch)**

![Keys tab](docs/keys.png)

> Unofficial community project, not affiliated with be quiet! or Elgato. It talks to the keyboard only through the
> same configuration protocol IO Center uses. It never flashes firmware and never touches the bootloader.

## Features

### Display keys
- Title, background color and image per key (PNG, JPG, GIF, …), rotate the image or the whole key.
- Actions: open a program / file / folder, open a website, send a hotkey (`ctrl+shift+m`, `win+d`, `f13`, …),
  type text, media / volume, run a command, previous / next page.
- **Pages** like on a Stream Deck: as many pages of 8 keys as you like; next/previous wrap around.
- Action list grouped by plugin – **drag an action onto a key** or double-click it.
- **Game Mode** on a key: one press switches it, with an image for on and off; what it blocks (Windows keys, Alt + Tab, …)
  is chosen under Settings (Dark Mount only).

### Stream Deck plugins
- Runs Elgato Stream Deck plugins (SDK 2) on the display keys: plugins installed by the Stream Deck app are found
  automatically, your own go into the `plugins` folder.
- Node.js and HTML plugins (HTML ones run in a hidden Microsoft Edge).
- The plugin's **settings page (Property Inspector) is embedded** right in the window.
- Encrypted Marketplace plugins are skipped on purpose (no DRM circumvention); see `deck.log` for the list.
- Each new image is a write to the keyboard's flash, so plugin images that change by themselves (clocks, meters)
  go out at most every 10 minutes per key; adjustable under Settings → Display keys (minimum 10 s).
- **Plugin extras:** besides the normal SDK events a plugin can send these over the same WebSocket
  (example: [`examples/onyxio-demo.sdPlugin`](examples/onyxio-demo.sdPlugin)):

  | Event | Payload | Effect |
  |---|---|---|
  | `onyxio.setLight` | `{"leds": {"Key_A": "#ff0000", "Led_KeyboardTop1": "#00ff00", "all": "#000000"}}` | Colors LEDs over every layer; `{}` turns the plugin's lights off. Names as in `deck.json` `keymap` and the edge LEDs `Led_Keyboard…` / `Led_Numpad…`. Ends with the plugin. |
  | `onyxio.setPage` | `{"page": 2}` | Switches the display keys to that page (1 = first). |
  | `onyxio.dockText` | `{"text": "Hello"}` + `context` | Shows the key's image and the text in the Media Dock's media view for 10 s (the dock has no command to switch to it). |

  Plugins still never see normal key presses, only their own display keys.

### Lighting
- Base effect computed by the keyboard itself (keeps running without this program): Static, Color wave, Tornado,
  Breathing, Reactive, Matrix – with direction, one / two colors or gradient, brightness and speed.
- **Layers** on top: pick keys and edge LEDs with a click or a drag box, each layer with its own effect (shown while
  the program runs). LEDs taken out of a layer stay dark.
- **Dark Mount numpad left or right**: picture, effects and edge LEDs follow the side it is plugged into; moving it
  mirrors the edge settings, without a restart. Covered edges stay off but can still be set.
- **OnyxIO-only layer effects** beyond the firmware's: **Ripple** (a colour wave spreads out from every pressed key,
  like a stone in water) and **Custom** – a building-block effect from a motion pattern, a press reaction and a scale,
  or switch on a **free formula** (`sin(t) + d/5`, …) for full control. See the
  [Free formula wiki](https://github.com/Moepchi/OnyxIO/wiki/Free-formula).
- Live preview of the whole keyboard incl. the edge LEDs and the display key images (can be turned off).
- Import the lighting of an IO Center profile (`.ioprofile`), from a Dark Mount or a Light Mount.
- LED mapping wizard for keys that have no LED assigned yet.

![Lighting tab](docs/lighting.png)

### Macros
- Macros are stored **on the keyboard** and work without this program.
- Record keyboard and mouse, edit steps and delays, playback once / while held / repeat.
- **Key assignment:** click any key on the keyboard picture and give it another job: another key or shortcut, media, mouse,
  Windows functions, lighting, a macro (all stored on the keyboard) or a program, website, text or command (run by OnyxIO).
  Each key has a second job for when Fn is held. On the Light Mount the dial counts as three keys (press, turn left,
  turn right), and macros go on M1–M5 only.
- Assign a macro to a key or unbind it.

![Key assignment tab](docs/keymap.png)

### Media Dock
- Accent color, 12 / 24 h clock, idle screen (clock or your own image), idle and display-off times – stored on the dock.
- While the program runs: the time, **what is playing** (Spotify, browser, … with cover art) and the current page as
  profile; the dock's ◀ ▶ arrows switch pages. The media keys on the dock work without any software.

![Media Dock tab](docs/dock.png)

### Other
- English and German UI (switch in *Settings*; default follows the Windows display language).
- Closing the window hides it in the **system tray**; the keys keep working. Click the tray icon to open it again,
  right-click → *Quit* (or the **Quit** button) ends the program. Windows 11 may put new tray icons in the ^ overflow.
- Privacy: key presses are evaluated only for the display keys, the Reactive preview (memory only) and while *you*
  record a macro or assign a key. Nothing is logged. OnyxIO makes no network requests of its own; only if you tick
  *Check for updates* it asks GitHub for the latest version number at start.

![Settings tab](docs/settings.png)

## Download (no Python needed)
<a href="https://apps.microsoft.com/detail/9NRD7LWPDMGF?mode=direct"><img src="https://get.microsoft.com/images/en-us%20dark.svg" width="200" alt="Get it from Microsoft"></a>

**Microsoft Store:** signed, updates itself, no SmartScreen warning. Settings live in `%LOCALAPPDATA%\OnyxIO`.

**Or the exe:** Get **`OnyxIO.exe`** from the [latest release](https://github.com/Moepchi/OnyxIO/releases/latest),
put it in a folder of its own and start it. `deck.json`, `deck.log` and the `plugins` folder are created next to it.
Windows SmartScreen may warn because the file is not signed: *More info → Run anyway*. The exe is built by GitHub
Actions straight from the tagged source – see the **[Code signing policy](https://github.com/Moepchi/OnyxIO/wiki/Code-signing-policy)**.

## Requirements (running from source)
- Windows 10 / 11, be quiet! Dark Mount (Light Mount experimental)
- Python 3.10+, Pillow, pystray, sv-ttk (the look) and the `winrt` packages for the Media Dock (`pip install -r requirements.txt`)
- Optional: Node.js (for Node plugins), Microsoft Edge (for HTML plugins and plugin settings, preinstalled on Windows)

## Start
```bash
pip install -r requirements.txt
pythonw deck.py
```
- **Start with Windows**: tick the box at the bottom right – OnyxIO then starts in the tray when you log in.
  `--min` starts it in the tray by hand.
- **Close IO Center first** – the keyboard accepts only one program at a time.
- **Status stays at "disconnected (no answer)"?** The keyboard sometimes hangs and answers no program at all,
  IO Center included (it then doesn't show the keyboard either). Unplug it once and plug it back in.
- Settings are saved in `deck.json` next to the program; plugin output goes to `deck.log`.
- Self-tests: `python deck.py test`, `python darkmount.py test` and `python sdhost.py test` (no keyboard needed).
- Build the .exe yourself: `pip install pyinstaller` then `pyinstaller OnyxIO.spec` (the same as the release
  build; it bundles the Media Dock's now-playing support and sets the version from `deck.py`).

## Linux (experimental)
Runs from source; tested on Ubuntu 24.04 so far, not yet on every desktop. Feedback welcome.
```bash
sudo apt install python3-pil python3-pil.imagetk python3-pystray playerctl   # plus wtype (Wayland) or xdotool (X11)
sudo cp 70-darkmount.rules /etc/udev/rules.d/ && sudo udevadm control --reload && sudo udevadm trigger
python3 deck.py
```
The udev rule lets your user reach the keyboard and send keys without root (replug the keyboard once).
Not yet on Linux: mouse steps in macros, plugin settings inside the window (they open separately),
Windows-only `.exe` plugins. HTML plugins need Chromium or Chrome. The modern look needs `pip install sv-ttk`
(e.g. in a venv); without it OnyxIO uses plain ttk.

## Files
| File | What |
|---|---|
| `deck.py` | the program (window, display keys, lighting, macros, Media Dock) |
| `sdhost.py` | host for Stream Deck plugins |
| `darkmount.py` | minimal client for the keyboard's protocol |
| `lang.py` | UI texts: English → German |
| `PROTOCOL.md` | protocol notes (German), observed from IO Center's own traffic |

## Adding a language
Copy the `DE` dictionary in `lang.py`, translate the values and add the code to `LANGS` and `tr()`.
Pull requests welcome.

## License
MIT – see [LICENSE](LICENSE). Stream Deck plugins keep their own licenses. "be quiet!", "Dark Mount", "Elgato" and
"Stream Deck" are trademarks of their owners.

---

<a id="deutsch"></a>
# OnyxIO (Deutsch)

*Früher Dark Mount Deck.* Ein schlanker, offener Ersatz für IO Center für die **be quiet! Dark Mount** unter Windows (Linux experimentell): Die acht Displaytasten
funktionieren wie ein Stream Deck, dazu Beleuchtung und Makros. Ein Python-Programm, kein Installer, kein Konto,
keine Telemetrie.

**Light Mount (experimentell):** Beleuchtung (Effekte, Ebenen, reaktive Tasten) und Makros auf M1–M5 laufen, ebenso die
Tastenbelegung samt Regler und Fn-Ebene, bisher von zwei Nutzern getestet. Displaytasten und Media Dock gibt es
dort nicht. Rückmeldungen gern als GitHub-Issue, Mitschnitte mit dem [Mitschnitt-Kit](tools/lightmount-capture).

> Inoffizielles Community-Projekt, nicht verbunden mit be quiet! oder Elgato. Es spricht mit der Tastatur nur über
> dasselbe Konfigurationsprotokoll wie IO Center. Es flasht nie Firmware und rührt den Bootloader nicht an.

## Funktionen

### Displaytasten
- Titel, Hintergrundfarbe und Bild pro Taste, Bild oder ganze Taste drehen.
- Aktionen: Programm / Datei / Ordner öffnen, Website öffnen, Tastenkürzel senden, Text eingeben,
  Medien / Lautstärke, Befehl ausführen, vorherige / nächste Seite.
- **Seiten** wie beim Stream Deck: beliebig viele Seiten mit 8 Tasten; vor/zurück läuft im Kreis.
- Aktionsliste nach Plugin gruppiert – **Aktion auf eine Taste ziehen** oder doppelklicken.
- **Game Mode** auf einer Taste: ein Druck schaltet um, mit je einem Bild für an und aus; was er sperrt (Windows-Tasten,
  Alt + Tab, …), steht in den Einstellungen (nur Dark Mount).

![Tasten](docs/de-keys.png)

### Stream-Deck-Plugins
- Führt Elgato-Stream-Deck-Plugins (SDK 2) auf den Displaytasten aus: Plugins der Stream-Deck-App werden automatisch
  gefunden, eigene kommen in den Ordner `plugins`.
- Node.js- und HTML-Plugins (HTML-Plugins laufen in einem unsichtbaren Microsoft Edge).
- Die **Plugin-Einstellungen (Property Inspector) sind direkt ins Fenster eingebettet**.
- Verschlüsselte Marketplace-Plugins werden bewusst übersprungen (keine DRM-Umgehung); Liste in `deck.log`.
- Jedes neue Bild ist ein Schreibvorgang im Flash der Tastatur, deshalb gehen Plugin-Bilder, die sich von selbst ändern
  (Uhr, Anzeigen), höchstens alle 10 Minuten pro Taste raus; einstellbar unter Einstellungen → Display-Tasten (mind. 10 s).
- **Plugin-Extras:** Zusätzlich zu den normalen SDK-Ereignissen kann ein Plugin über denselben WebSocket
  `onyxio.setLight` (LEDs über allen Ebenen färben), `onyxio.setPage` (Seite wechseln) und `onyxio.dockText` (Text in der Medienansicht auf
  dem Media Dock) senden – Details in der Tabelle im englischen Teil, Beispiel unter
  [`examples/onyxio-demo.sdPlugin`](examples/onyxio-demo.sdPlugin). Normale Tastendrücke sehen Plugins weiterhin nicht.

### Beleuchtung
- Grundeffekt, den die Tastatur selbst rechnet (läuft auch ohne dieses Programm): Statisch, Farbwelle, Tornado,
  Atmen, Reaktiv, Matrix – mit Richtung, ein / zwei Farben oder Verlauf, Helligkeit und Tempo.
- **Ebenen** darüber: Tasten und Rand-LEDs anklicken oder einrahmen, jede Ebene mit eigenem Effekt (sichtbar, solange
  das Programm läuft). Aus einer Ebene genommene LEDs bleiben dunkel.
- **Dark-Mount-Numpad links oder rechts**: Bild, Effekte und Rand-LEDs richten sich nach der Seite, an der es steckt;
  Umstecken spiegelt die Rand-Einstellung, ohne Neustart. Verdeckte Ränder bleiben aus, sind aber einstellbar.
- **Nur-OnyxIO-Ebeneneffekte** über die der Firmware hinaus: **Wassertropfen** (eine Farbwelle breitet sich von jeder
  gedrückten Taste aus, wie ein Stein im Wasser) und **Baukasten** – ein Effekt aus Muster, Druckreaktion und Skala,
  oder per **freier Formel** (`sin(t) + d/5`, …) komplett selbst gebaut. Siehe das
  [Wiki zur freien Formel](https://github.com/Moepchi/OnyxIO/wiki/Free-formula).
- Live-Vorschau der ganzen Tastatur inkl. Rand-LEDs und Displaytasten-Bildern (abschaltbar).
- Beleuchtung aus einem IO-Center-Profil (`.ioprofile`) importieren, von Dark Mount oder Light Mount.
- Assistent zum Zuordnen der LEDs.

![Beleuchtung](docs/de-lighting.png)

### Makros
- Makros liegen **auf der Tastatur** und funktionieren ohne dieses Programm.
- Tastatur und Maus aufnehmen, Schritte und Pausen bearbeiten, abspielen einmal / solange gedrückt / wiederholen.
- **Tastenbelegung:** jede Taste im Tastaturbild anklicken und ihr eine andere Aufgabe geben: andere Taste oder Kürzel,
  Medien, Maus, Windows-Funktionen, Beleuchtung, Makro (alles auf der Tastatur gespeichert) oder Programm, Website, Text
  oder Befehl (führt OnyxIO aus). Jede Taste hat eine zweite Aufgabe für gedrücktes Fn. Auf der
  Light Mount zählt der Regler als drei Tasten (drücken, links, rechts), und Makros gehen nur auf M1–M5.
- Makro einer Taste zuweisen oder lösen.

![Tastenbelegung](docs/de-keymap.png)

### Media Dock
- Menüfarbe, Uhr 12 / 24 h, Leerlaufgrafik (Uhr oder eigenes Bild), Zeiten für Leerlauf und Display aus – liegen auf
  dem Dock.
- Solange das Programm läuft: Uhrzeit, **was gerade läuft** (Spotify, Browser, … mit Cover) und die aktuelle Seite als
  Profil; die Pfeile ◀ ▶ am Dock blättern die Seiten. Die Medientasten am Dock gehen auch ohne Software.

![Media Dock](docs/de-dock.png)

### Sonstiges
- Oberfläche auf Englisch und Deutsch (in den *Einstellungen* umschalten; Standard folgt der Windows-Anzeigesprache).
- Fenster schließen legt es in den **Infobereich (Tray)**; die Tasten funktionieren weiter. Klick aufs Tray-Icon
  öffnet es wieder, Rechtsklick → *Beenden* (oder der Knopf **Beenden**) beendet das Programm. Windows 11 legt neue
  Tray-Icons eventuell unter ^ ab.
- Datenschutz: Tastendrücke werden nur für die Displaytasten, die Reaktiv-Vorschau (nur im Speicher) und während
  *du* ein Makro aufnimmst oder eine Taste zuweist ausgewertet. Nichts wird protokolliert. OnyxIO stellt von sich aus
  keine Netzwerkanfragen; nur wenn du *Nach Updates suchen* anhakst, fragt es beim Start GitHub nach der neuesten
  Versionsnummer.

![Einstellungen](docs/de-settings.png)

## Download (ohne Python)
<a href="https://apps.microsoft.com/detail/9NRD7LWPDMGF?mode=direct"><img src="https://get.microsoft.com/images/de%20dark.svg" width="200" alt="Bei Microsoft herunterladen"></a>

**Microsoft Store:** signiert, aktualisiert sich selbst, keine SmartScreen-Warnung. Die Einstellungen liegen in `%LOCALAPPDATA%\OnyxIO`.

**Oder die exe:** **`OnyxIO.exe`** aus dem [neuesten Release](https://github.com/Moepchi/OnyxIO/releases/latest) laden,
in einen eigenen Ordner legen und starten. `deck.json`, `deck.log` und der Ordner `plugins` entstehen daneben.
Windows SmartScreen kann warnen, weil die Datei nicht signiert ist: *Weitere Informationen → Trotzdem ausführen*. Die
exe baut GitHub Actions direkt aus dem getaggten Quellcode – siehe die **[Code signing policy](https://github.com/Moepchi/OnyxIO/wiki/Code-signing-policy#richtlinie-zur-code-signatur-deutsch)**.

## Voraussetzungen (aus dem Quellcode)
- Windows 10 / 11, be quiet! Dark Mount (Light Mount experimentell)
- Python 3.10+, Pillow, pystray, sv-ttk (die Optik) und die `winrt`-Pakete fürs Media Dock (`pip install -r requirements.txt`)
- Optional: Node.js (für Node-Plugins), Microsoft Edge (für HTML-Plugins und Plugin-Einstellungen, bei Windows dabei)

## Starten
```bash
pip install -r requirements.txt
pythonw deck.py
```
- **Mit Windows starten**: Haken unten rechts setzen – OnyxIO startet dann bei der Anmeldung im Tray.
  `--min` startet es von Hand im Tray.
- **Vorher IO Center schließen** – die Tastatur nimmt nur ein Programm gleichzeitig an.
- **Status bleibt bei „getrennt (keine Antwort)“?** Die Tastatur hängt sich manchmal auf und antwortet dann keinem
  Programm mehr, auch IO Center nicht (dort fehlt sie dann ebenfalls). Einmal ab- und wieder anstecken.
- Einstellungen landen in `deck.json` neben dem Programm, Plugin-Ausgaben in `deck.log`.
- Selbsttests: `python deck.py test`, `python darkmount.py test` und `python sdhost.py test` (ohne Tastatur).
- .exe selbst bauen: `pip install pyinstaller`, dann `pyinstaller OnyxIO.spec` (wie der Release-Build;
  bündelt die Now-Playing-Unterstützung fürs Media Dock und setzt die Version aus `deck.py`).

## Linux (experimentell)
Läuft aus dem Quellcode; bisher unter Ubuntu 24.04 getestet, noch nicht auf jedem Desktop. Rückmeldungen willkommen.
```bash
sudo apt install python3-pil python3-pil.imagetk python3-pystray playerctl   # dazu wtype (Wayland) oder xdotool (X11)
sudo cp 70-darkmount.rules /etc/udev/rules.d/ && sudo udevadm control --reload && sudo udevadm trigger
python3 deck.py
```
Die udev-Regel erlaubt deinem Benutzer ohne root den Zugriff auf die Tastatur und das Senden von Tasten (Tastatur
einmal neu einstecken). Unter Linux noch nicht: Mausschritte in Makros, Plugin-Einstellungen im Fenster (sie öffnen
sich separat), reine Windows-`.exe`-Plugins. HTML-Plugins brauchen Chromium oder Chrome. Die moderne Optik braucht
`pip install sv-ttk` (z. B. in einer venv); ohne nutzt OnyxIO schlichtes ttk.

## Lizenz
MIT – siehe [LICENSE](LICENSE). Stream-Deck-Plugins behalten ihre eigenen Lizenzen. „be quiet!“, „Dark Mount“,
„Elgato“ und „Stream Deck“ sind Marken ihrer jeweiligen Inhaber.
