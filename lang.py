"""UI language. English is the source language; other languages map its texts. deck.json "lang" picks one, without
it Windows' display language ($LANG on Linux) decides (German -> Deutsch, anything else -> English). Texts are fixed at start."""
import ctypes, json, os, sys
from pathlib import Path

LANGS = {'en': 'English', 'de': 'Deutsch'}
FROZEN = getattr(sys, 'frozen', False)  # running as the PyInstaller .exe
# Microsoft Store (MSIX) build: the install folder is read-only, so data goes to %LOCALAPPDATA%\OnyxIO
STORE = FROZEN and sys.platform == 'win32' and ctypes.windll.kernel32.GetCurrentPackageFullName(
    ctypes.byref(ctypes.c_uint32(0)), None) != 15700  # 15700: APPMODEL_ERROR_NO_PACKAGE
HOME = Path(os.environ['LOCALAPPDATA']) / 'OnyxIO' if STORE else Path(sys.executable if FROZEN else __file__).parent  # deck.json, deck.log and plugins live here
HOME.mkdir(exist_ok=True)


def pick():
    try:
        lang = json.loads((HOME / 'deck.json').read_text('utf-8')).get('lang')
    except (OSError, ValueError):
        lang = None
    if lang in LANGS:
        return lang
    if sys.platform != 'win32':
        return 'de' if os.environ.get('LANG', '').startswith('de') else 'en'
    return 'de' if ctypes.windll.kernel32.GetUserDefaultUILanguage() & 0x3FF == 0x07 else 'en'


LANG = 'en' if sys.argv[1:2] == ['test'] else pick()  # self-tests check the English texts


def tr(s, **kw):
    s = DE.get(s, s) if LANG == 'de' else s
    return s.format(**kw) if kw else s


DE = {
    # display keys
    'No action': 'Keine Aktion',
    'Open program / file / folder': 'Programm / Datei / Ordner öffnen',
    'Path, e.g. C:\\Windows\\notepad.exe': 'Pfad, z. B. C:\\Windows\\notepad.exe',
    'Open website': 'Website öffnen',
    'e.g. https://www.youtube.com': 'z. B. https://www.youtube.com',
    'Send hotkey': 'Tastenkürzel senden',
    'e.g. ctrl+shift+m, win+d, alt+f4, f13': 'z. B. ctrl+shift+m, win+d, alt+f4, f13',
    'Type text': 'Text eingeben',
    'typed at the cursor position': 'wird an der Cursorposition getippt',
    'Media / volume': 'Medien / Lautstärke',
    'Run command': 'Befehl ausführen',
    'e.g. powershell -File C:\\scripts\\x.ps1': 'z. B. powershell -File C:\\skripte\\x.ps1',
    'Previous page': 'Vorherige Seite',
    'the last one comes before the first': 'vor der ersten kommt die letzte',
    'Next page': 'Nächste Seite',
    'after the last one comes the first again': 'nach der letzten kommt wieder die erste',
    'Next track': 'Nächster Titel',
    'Previous track': 'Vorheriger Titel',
    'Stop': 'Stopp',
    'Mute': 'Stumm',
    'Volume up': 'Lauter',
    'Volume down': 'Leiser',
    'Unknown key in hotkey: "{name}"': 'Unbekannte Taste im Kürzel: "{name}"',
    'Please choose a media action.': 'Bitte eine Medien-Aktion wählen.',
    'Keys': 'Tasten',
    'New page': 'Neue Seite',
    'Delete page': 'Seite löschen',
    'Page {n} / {total}': 'Seite {n} / {total}',
    'Delete page {n} with all its keys?': 'Seite {n} mit allen Tasten löschen?',
    'Plugin settings': 'Plugin-Einstellungen',
    'Actions – drag onto a key or double-click': 'Aktionen – auf eine Taste ziehen oder doppelklicken',
    'Key {n}': 'Taste {n}',
    'Title': 'Titel',
    'Background': 'Hintergrund',
    'State {n}': 'Zustand {n}',
    'Automatic': 'Automatisch',
    'Top': 'Oben',
    'Middle': 'Mitte',
    'Bottom': 'Unten',
    'Image': 'Bild',
    'Rotate image': 'Bild drehen',
    'Rotate all': 'Alles drehen',
    'Action': 'Aktion',
    'Target / value': 'Ziel / Wert',
    'Choose …': 'Wählen …',
    'Remove': 'Entfernen',
    'File …': 'Datei …',
    'Folder …': 'Ordner …',
    'Apply': 'Übernehmen',
    'Quit': 'Beenden',
    'Open': 'Öffnen',
    'Start with Windows': 'Mit Windows starten',
    'Start at login': 'Beim Anmelden starten',
    '(none)': '(keins)',
    'Images': 'Bilder',
    'All files': 'Alle Dateien',
    'Settings appear below': 'Einstellungen erscheinen unten',
    'Plugin missing: {id}': 'Plugin fehlt: {id}',
    'Plugin\nmissing': 'Plugin\nfehlt',
    'Stream Deck plugins loaded: {n}, skipped: {skipped} (encrypted Marketplace plugins, list in deck.log; '
    'own plugins go into the “plugins” folder)':
        'Stream-Deck-Plugins geladen: {n}, übersprungen: {skipped} (verschlüsselte Marketplace-Plugins, Liste in '
        'deck.log; eigene Plugins in den Ordner „plugins“)',
    'Loading settings …': 'Einstellungen werden geladen …',
    'Microsoft Edge not found.': 'Microsoft Edge nicht gefunden.',
    'This action has no settings.': 'Diese Aktion hat keine Einstellungen.',
    'Drag a plugin action onto a key – its settings appear here.':
        'Eine Plugin-Aktion auf eine Taste ziehen – ihre Einstellungen erscheinen hier.',
    # keyboard connection (status line)
    'Keyboard: {state}': 'Tastatur: {state}',
    'Update {v} available': 'Update {v} verfügbar',
    'Check for updates': 'Nach Updates suchen',
    'connecting …': 'verbinde …',
    'connected': 'verbunden',
    'Edit': 'Bearbeiten',
    'Copy': 'Kopieren',
    'Paste': 'Einfügen',
    'Swap with next key': 'Mit nächster Taste tauschen',
    'Clear': 'Leeren',
    'Multi action': 'Multi-Aktion',
    'several actions one after another – steps below': 'mehrere Aktionen nacheinander – Schritte unten',
    'Folder': 'Ordner',
    '8 keys of its own; double-click opens it here': 'eigene 8 Tasten; Doppelklick öffnet ihn hier',
    'Back (leave folder)': 'Zurück (Ordner verlassen)',
    'Multi': 'Multi',
    'Wait (ms)': 'Warten (ms)',
    'Wait: 0 to 60000 ms.': 'Warten: 0 bis 60000 ms.',
    'Multi action – steps': 'Multi-Aktion – Schritte',
    'Open folder': 'Ordner öffnen',
    'Leave folder': 'Ordner verlassen',
    'Add': 'Hinzufügen',
    'runs top to bottom, Apply saves': 'läuft von oben nach unten, Übernehmen speichert',
    'Please choose what the step does.': 'Bitte wähle, was der Schritt tun soll.',
    'error': 'Fehler',
    'Settings': 'Einstellungen',
    'Keyboard layout': 'Tastaturlayout',
    'Language': 'Sprache',
    'connected, {what}': 'verbunden, {what}',
    'connected, error: {e}': 'verbunden, Fehler: {e}',
    'connected, error on key {n}: {e}': 'verbunden, Fehler bei Taste {n}: {e}',
    'disconnected ({why}), retrying …': 'getrennt ({why}), neuer Versuch …',
    'no answer': 'keine Antwort',
    'Light Mount – experimental': 'Light Mount – experimentell',
    'no answer – unplug the keyboard and plug it back in': 'keine Antwort – Tastatur einmal ab- und wieder anstecken',
    'busy – is IO Center running?': 'belegt, läuft IO Center?',
    'Dark Mount (MI_02) not found': 'Dark Mount (MI_02) nicht gefunden',
    # lighting
    'Lighting': 'Beleuchtung',
    'Lighting applied': 'Beleuchtung übernommen',
    'Static': 'Statisch',
    'Color wave': 'Farbwelle',
    'Breathing': 'Atmen',
    'Reactive': 'Reaktiv',
    'Ripple': 'Wassertropfen',
    'Wave width %': 'Wellenbreite %',
    'Random color per drop': 'Zufallsfarbe pro Tropfen',
    'Live preview': 'Live-Vorschau',
    'Custom': 'Baukasten',
    'Pattern': 'Muster',
    'Pattern scale %': 'Musterskala %',
    'Press reaction': 'Druckreaktion',
    'Still': 'Ruhend',
    'Radial': 'Radial',
    'Spiral': 'Spirale',
    'Random': 'Zufall',
    'None': 'Aus',
    'Flash': 'Aufleuchten',
    'Wave': 'Welle',
    'Free formula': 'Freie Formel',
    'Formula OK': 'Formel OK',
    'x y = key, t = s, d a = dist/angle from centre, seit = s since press; value = palette position':
        'x y = Taste, t = s, d a = Abstand/Winkel zur Mitte, seit = s seit Druck; Wert = Palettenposition',
    'not allowed: {x}': 'nicht erlaubt: {x}',
    'unknown: {x}': 'unbekannt: {x}',
    'only the listed functions': 'nur die aufgeführten Funktionen',
    'Up': 'Hoch',
    'Down': 'Runter',
    'Left': 'Links',
    'Right': 'Rechts',
    'Clockwise': 'Im Uhrzeigersinn',
    'Counterclockwise': 'Gegen den Uhrzeigersinn',
    'One color': 'Einfarbig',
    'Two colors (Reactive: press, rest)': 'Zweifarbig (Reaktiv: Druck, Ruhe)',
    'Gradient': 'Verlauf',
    'Effect': 'Effekt',
    'Direction': 'Richtung',
    'Colors': 'Farben',
    'Brightness %': 'Helligkeit %',
    'Speed %': 'Tempo %',
    'All / none': 'Alle / keine',
    'Map LEDs …': 'LEDs zuordnen …',
    'Import IO Center profile …': 'IO-Center-Profil importieren …',
    'IO Center profile': 'IO-Center-Profil',
    'Cannot read profile: {e}': 'Profil nicht lesbar: {e}',
    'Back': 'Zurück',
    'Next': 'Weiter',
    'Done': 'Fertig',
    'The top one wins, the base effect fills the rest.': 'Oben gewinnt, der Grundeffekt füllt den Rest.',
    'Base effect': 'Grundeffekt',
    'Base effect  ({fx}, rest)': 'Grundeffekt  ({fx}, Rest)',
    'Layer {n}': 'Ebene {n}',
    'Layer': 'Ebene',
    'LED {led} of {first}–{last} is lit white, everything else is off. Click the key in the picture that is lit. '
    'If none is lit or the blue one is already right: “Next”. Green = mapped ({done} of {total}).':
        'LED {led} von {first}–{last} leuchtet weiß, alles andere ist aus. Klicke im Bild die Taste an, die leuchtet. '
        'Leuchtet keine oder stimmt die blaue schon: „Weiter“. Grün = zugeordnet ({done} von {total}).',
    'No LED map yet: run “Map LEDs …” once (one LED after another, about 3 minutes). The frame already works.':
        'Noch keine LED-Zuordnung: einmal „LEDs zuordnen …“ ausführen (eine LED nach der anderen, etwa 3 Minuten). '
        'Der Rahmen geht schon.',
    'The keyboard computes the base effect itself and keeps it even without this program. With Static, Breathing '
    'and Reactive the direction does not matter. “+” adds a layer above it; click its keys and edge LEDs or drag a '
    'box around them.':
        'Den Grundeffekt rechnet die Tastatur selbst und behält ihn auch ohne dieses Programm. Bei Statisch, Atmen '
        'und Reaktiv spielt die Richtung keine Rolle. Mit „+“ kommt eine Ebene darüber; ihre Tasten und Rand-LEDs '
        'anklicken oder mit gedrückter Maus einrahmen.',
    'Click keys and edge LEDs or drag a box around them (Shift = add, Ctrl = toggle; blue outline = in this layer). '
    'The keyboard shows layers only while this program runs, the base effect afterwards. Edges covered by the numpad '
    'stay off.':
        'Tasten und Rand-LEDs anklicken oder mit gedrückter Maus einrahmen (Shift = dazu, Strg = an/aus; blau '
        'umrandet = in dieser Ebene). Ebenen zeigt die Tastatur nur, solange dieses Programm läuft, danach wieder '
        'den Grundeffekt. Vom Numpad verdeckte Ränder bleiben aus.',
    ' {n} keys have no LED yet.': ' {n} Tasten haben noch keine LED.',
    # macros
    'Macros': 'Makros',
    'Macro': 'Makro',
    'Macro {n}': 'Makro {n}',
    'Reload': 'Neu laden',
    'Playback': 'Abspielen',
    'Delays': 'Pausen',
    'Steps': 'Schritte',
    'Once': 'Einmal',
    'Hold (while pressed)': 'Halten (solange gedrückt)',
    'Repeat': 'Wiederholen',
    'None': 'Keine',
    'Fixed': 'Fest',
    'As recorded': 'Wie aufgenommen',
    'ms (with “Fixed”)': 'ms (bei „Fest“)',
    'Keyboard': 'Tastatur',
    'Mouse': 'Maus',
    'Keyboard + mouse': 'Tastatur + Maus',
    'Wheel': 'Mausrad',
    'released': 'losgelassen',
    '● Record': '● Aufnehmen',
    '■ Stop': '■ Stopp',
    'Recording appends at the end. Several steps: Shift/Ctrl-click.':
        'Aufnahme hängt hinten an. Mehrere Schritte: Shift/Strg-Klick.',
    'Recording – press the keys, then “■ Stop”.': 'Aufnahme läuft – drücke die Tasten, dann „■ Stopp“.',
    'Recording keys needs the LED mapping: Lighting → “Map LEDs …” once.':
        'Für die Tastenaufnahme braucht OnyxIO die LED-Zuordnung: einmal Beleuchtung → „LEDs zuordnen …“.',
    'Delay after (ms)': 'Pause danach (ms)',
    'Set': 'Setzen',
    'Assign key …': 'Taste zuweisen …',
    'The keyboard holds at most {n} macros.': 'Die Tastatur speichert höchstens {n} Makros.',
    'A macro holds at most {n} steps.': 'Ein Makro hat höchstens {n} Schritte.',
    'Press a key …': 'Taste drücken …',
    'Now press the key that should trigger the macro.': 'Drücke jetzt die Taste, die das Makro auslösen soll.',
    '{key} cannot be assigned.': '{key} lässt sich nicht belegen.',
    '{key} now triggers “{macro}”.': '{key} löst jetzt „{macro}“ aus.',
    'Unbind': 'Lösen',
    'none': 'keine',
    'Delete “{name}”?': '„{name}“ löschen?',
    'Macros read': 'Makros gelesen',
    'Key assigned': 'Taste belegt',
    'Keys unbound': 'Tasten gelöst',
    'Macro created': 'Makro angelegt',
    'Macro deleted': 'Makro gelöscht',
    'Macro saved': 'Makro gespeichert',
    'Macros live on the keyboard and run there even without this program, like with IO Center. OnyxIO reads your '
    'key presses for this only while recording or during “Assign key”. Display keys and Fn cannot be recorded or '
    'assigned; set up display keys under “Keys”.':
        'Makros liegen auf der Tastatur und laufen dort auch ohne dieses Programm, wie bei IO Center. Nur während der '
        'Aufnahme oder „Taste zuweisen“ wertet OnyxIO deine Tastendrücke dafür aus. Displaytasten und Fn lassen sich '
        'nicht aufnehmen oder belegen; Displaytasten stellst du unter „Tasten“ ein.',
    'Macros live on the keyboard and run there even without this program, like with IO Center. OnyxIO reads your '
    'key presses for this only while recording. Macros go on M1–M5; “Unbind” gives the key its media function back.':
        'Makros liegen auf der Tastatur und laufen dort auch ohne dieses Programm, wie bei IO Center. Nur während der '
        'Aufnahme wertet OnyxIO deine Tastendrücke dafür aus. Makros kommen auf M1–M5; „Lösen“ gibt der Taste ihre '
        'Media-Funktion zurück.',
    'Accent color': 'Menüfarbe',
    'Clock': 'Uhr',
    'Idle screen': 'Leerlaufgrafik',
    'Show idle screen after': 'Leerlaufgrafik zeigen nach',
    'Turn display off after': 'Display ausschalten nach',
    'Idle image': 'Leerlaufbild',
    's (0 = never)': 's (0 = nie)',
    'Show what is playing (Spotify, browser, …)': 'Anzeigen, was gerade läuft (Spotify, Browser, …)',
    'Dock arrows ◀ ▶ switch pages, the page is shown as profile': 'Dock-Pfeile ◀ ▶ blättern die Seiten, die Seite erscheint als Profil',
    'Color, clock, idle screen and image are stored on the dock and written only with Apply. Time, page and what is playing are sent while OnyxIO runs.': 'Farbe, Uhr, Leerlaufgrafik und Bild liegen auf dem Dock und werden nur mit Übernehmen geschrieben. Uhrzeit, Seite und was gerade läuft schickt OnyxIO, solange es läuft.',
    'Times: 5 – 3600 s, display off 0 – 3600 s.': 'Zeiten: 5 – 3600 s, Display aus 0 – 3600 s.',
    'Media Dock settings applied': 'Media-Dock-Einstellungen übernommen',
    'Mirror on the Media Dock': 'Auf dem Media Dock anzeigen',
    'On the dock right now:': 'Zurzeit auf dem Dock:',
    'Key assignment': 'Tastenbelegung',
    'Click a key to give it another job. Orange = already changed.': 'Taste anklicken und ihr eine andere Aufgabe geben. Orange = schon geändert.',
    'Normal key': 'Normale Taste',
    'With Fn held': 'Mit gedrückter Fn-Taste',
    'From the factory: {what}': 'Ab Werk: {what}',
    'Press': 'Drücken',
    'Turn left': 'Nach links drehen',
    'Turn right': 'Nach rechts drehen',
    'Does nothing': 'Ohne Funktion',
    'Other key / shortcut': 'Andere Taste / Tastenkürzel',
    'Media': 'Medien',
    'Keyboard lighting': 'Tastaturbeleuchtung',
    'Ctrl': 'Strg',
    'Shift': 'Umschalt',
    'No key selected': 'Keine Taste ausgewählt',
    'only works while OnyxIO runs': 'geht nur, solange OnyxIO läuft',
    'Stored on the keyboard, works without OnyxIO too.': 'Liegt auf der Tastatur und geht auch ohne OnyxIO.',
    'This key is not known yet: run “Map LEDs …” under Lighting once.': 'Diese Taste ist noch nicht bekannt: einmal „LEDs zuordnen …“ unter Beleuchtung durchlaufen.',
    'Please choose or enter a target first.': 'Bitte erst ein Ziel auswählen oder eingeben.',
    'Key is normal again': 'Taste ist wieder normal',
    'Mute microphone': 'Mikrofon stumm',
    'Left button': 'Linke Maustaste',
    'Right button': 'Rechte Maustaste',
    'Wheel button': 'Mausrad drücken',
    'Forward button': 'Maustaste Vor',
    'Back button': 'Maustaste Zurück',
    'Wheel up': 'Mausrad hoch',
    'Wheel down': 'Mausrad runter',
    'Wheel left': 'Mausrad links',
    'Wheel right': 'Mausrad rechts',
    'File Explorer': 'Explorer',
    'Calculator': 'Rechner',
    'Task Manager': 'Task-Manager',
    'Lock PC': 'PC sperren',
    'Shut down PC': 'PC herunterfahren',
    'Sleep': 'Energie sparen',
    'Hibernate': 'Ruhezustand',
    'Snipping Tool': 'Snipping Tool',
    'Notepad': 'Editor',
    'Paint': 'Paint',
    'Airplane mode': 'Flugmodus',
    'Xbox Game Bar': 'Xbox Game Bar',
    'Windows settings': 'Windows-Einstellungen',
    'Refresh (F5)': 'Aktualisieren (F5)',
    'Task view': 'Taskansicht',
    'Close window (Alt + F4)': 'Fenster schließen (Alt + F4)',
    'Cut': 'Ausschneiden',
    'Browser': 'Browser',
    'E-mail': 'E-Mail',
    'Next effect': 'Nächster Effekt',
    'Previous effect': 'Vorheriger Effekt',
    'Brighter': 'Heller',
    'Darker': 'Dunkler',
    'Game Mode': 'Game Mode',
    'Display keys': 'Display-Tasten',
    'Plugin images at most every': 'Plugin-Bilder höchstens alle',
    'seconds': 'Sekunden',
    "Each new image is written to the keyboard's flash memory, which wears out over time. Shorter times give fresher live values (clocks, CPU meters) but more wear. Minimum 10 s. Keys you press or apply always update at once.":
        'Jedes neue Bild wird in den Flash-Speicher der Tastatur geschrieben, der sich mit der Zeit abnutzt. Kürzere Zeiten zeigen Live-Werte (Uhr, CPU-Anzeige) aktueller, nutzen den Speicher aber stärker ab. Mindestens 10 s. Gedrückte oder übernommene Tasten aktualisieren immer sofort.',
    'Game Mode on / off': 'Game Mode an / aus',
    'blocks the Windows key and more; choose what under Settings': 'sperrt Windows-Taste und mehr, Auswahl in den Einstellungen',
    'Game Mode is on, blocked are:': 'Game Mode ist an, gesperrt sind:',
    'Game Mode is off. When on, it blocks:': 'Game Mode ist aus. Eingeschaltet sperrt er:',
    'Game Mode switched': 'Game Mode umgeschaltet',
    'Game Mode saved': 'Game Mode gespeichert',
    'Shift + Tab': 'Umschalt + Tab',
    'Alt + F4': 'Alt + F4',
    'Windows keys': 'Windows-Tasten',
    'Alt + Tab': 'Alt + Tab',
    'Caps Lock': 'Feststelltaste',
    'ON': 'AN',
    'OFF': 'AUS',
}
