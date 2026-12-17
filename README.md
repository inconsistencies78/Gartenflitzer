# Gartenflitzer

Ein kleines Rennspiel im 90er-Stil: Ein Spielzeugauto fährt durch einen Garten. Läuft im Browser, auf PC, Tablet und Handy (quer halten).

**Datenschutz:** Das Spiel ist eine einzige HTML-Datei. Es lädt nichts nach (keine Schriften, keine Bibliotheken, keine CDNs), hat kein Tracking und keine Anmeldung. Gespeichert werden nur Einstellungen, Controller-Belegung und Rundenrekord, und zwar im Browser des jeweiligen Geräts (localStorage).

## Steuerung

| | Tastatur Spieler 1 | Tastatur Spieler 2 | Controller | Touch |
|---|---|---|---|---|
| Lenken | Pfeil links/rechts | A / D | Steuerkreuz | ◀ ▶ |
| Gas | Pfeil hoch | W | B | Gas |
| Bremse | Pfeil runter | S | Y | Bremse |
| Extra | Leertaste | Q | A | Extra |
| Pause | Esc | Esc | Start | II |

## Auf GitHub Pages veröffentlichen

1. Auf github.com ein neues Repository anlegen, z. B. `gartenflitzer`. Wichtig: Mit einem kostenlosen Konto funktioniert GitHub Pages nur bei **öffentlichen** Repositories.
2. Die Dateien `index.html` und `README.md` hochladen: im Repository **Add file → Upload files**, dann **Commit changes**.
3. **Settings → Pages** öffnen. Unter *Build and deployment* bei *Source* „Deploy from a branch“ wählen, Branch `main` und Ordner `/ (root)`, dann **Save**.
4. Nach ein bis zwei Minuten ist das Spiel erreichbar unter `https://DEIN-NUTZERNAME.github.io/gartenflitzer/`. Die Adresse steht dann auch oben unter Settings → Pages.

Hinweis: Das Spiel selbst sammelt keine Daten. GitHub als Hoster verarbeitet beim Aufruf aber technisch bedingt die IP-Adresse der Besucher (Server-Logs). Ob das für die Schule so in Ordnung ist, klärst du am besten kurz mit der Schulleitung oder der/dem Datenschutzbeauftragten. Das kann ich nicht verbindlich beurteilen.

Alternative ohne Internet: `index.html` auf einen USB-Stick kopieren und direkt im Browser öffnen. Das funktioniert auch offline.

## QR-Code lokal erstellen

Der QR-Code wird auf deinem Rechner erzeugt. Der Link wird dabei an keinen Online-Dienst geschickt.

```bash
pip install "qrcode[pil]"
python make_qr.py https://DEIN-NUTZERNAME.github.io/gartenflitzer/
```

Das Skript speichert `gartenflitzer-qr.png`, die Datei kannst du ausdrucken. Ohne Skript geht es auch direkt im Terminal:

```bash
qr "https://DEIN-NUTZERNAME.github.io/gartenflitzer/" > gartenflitzer-qr.png
```

## Tipps für die IT-AG

- Am Handy: im Browser öffnen, quer halten. „Vollbild“ im Menü hilft, auf iPhones geht das nicht überall.
- Zu zweit spielt man am besten an einem Rechner mit zwei Controllern oder geteilter Tastatur.
- Wer mag, kann die Datei in einem Editor öffnen und z. B. `LAPS=3` (Rundenzahl) oder `MAXS=210` (Höchsttempo) ändern.
