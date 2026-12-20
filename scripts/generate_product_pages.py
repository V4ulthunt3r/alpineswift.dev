#!/usr/bin/env python3
"""Writes the static product pages /trail/, /crest/, /scout/, /vista/, /beacon/ (DE) and /en/... (EN).
Usage: python3 scripts/generate_product_pages.py .   (run from the repo root, then commit the HTML)
The output is plain HTML; the site itself has no build step."""
import os, sys
from urllib.parse import quote

ROOT = sys.argv[1]
SITE = "https://alpineswift.dev"
MAIL = "info@alpineswift.dev"

ICONS = {
    "trail": ("/assets/img/tools/trail-light.svg", "/assets/img/tools/trail-dark.svg"),
    "crest": ("/assets/img/tools/crest-light.jpg", "/assets/img/tools/crest-dark.jpg"),
    "scout": ("/assets/img/tools/scout-light.jpg", "/assets/img/tools/scout-dark.jpg"),
    "vista": ("/assets/img/tools/vista-light.jpg", "/assets/img/tools/vista-dark.jpg"),
    "beacon": ("/assets/img/tools/beacon-light.jpg", "/assets/img/tools/beacon-dark.jpg"),
}
ORDER = ["trail", "crest", "scout", "vista", "beacon"]
NAMES = {"trail": "Trail", "crest": "Crest", "scout": "Scout", "vista": "Vista", "beacon": "Beacon"}

UI = {
    "de": {
        "home": "/", "prefix": "", "fid": "funktionen", "cid": "interesse", "other": "en", "other_label": "EN", "other_lang_name": "English",
        "studio": "Studio", "interest": "Interesse melden", "menu": "Menü", "nav_label": "Hauptnavigation",
        "brand_label": "Alpine Swift, zur Startseite",
        "theme_label": "Farbschema: Automatisch (System). Wechseln",
        "icon_alt": "App-Icon von {n}", "tools_of": "Werkzeug {i} / 05", "tool_label": "Werkzeug {i} · {l}",
        "why": "Warum {n}", "features": "Funktionen", "features_h": "Was {n} kann.",
        "principles_label": "Für alle fünf Werkzeuge",
        "principles_h": "Gebaut wie unsere Apps.",
        "spec_label": "Steckbrief", "spec_h": "{n} auf einen Blick.",
        "team_label": "Die Seilschaft", "team_h": "Fünf Werkzeuge, eine Route.",
        "team_p": "Trail plant, Crest zeichnet die Symbole, Scout prüft, Vista gestaltet die Screenshots, Beacon bringt die App in den Store. Jedes Werkzeug funktioniert für sich, zusammen decken sie den Weg vom ersten Ticket bis zum fertigen Store-Eintrag ab.",
        "here": "Du bist hier",
        "cta_label": "Interesse",
        "copy": "Kopieren", "copied": "Kopiert",
        "store_btn": "Kostenlos im App Store", "store_alt": "Feedback oder Fragen an",
        "mail_cta": "Per Mail Bescheid sagen", "mail_alt": "oder direkt an",
        "back": "Du brauchst eine App statt eines Werkzeugs? <a href=\"/#kontakt\">Zum App-Studio</a>",
        "legal_label": "Rechtliches", "imprint": "Impressum", "privacy": "Datenschutz", "privacy_url": "/datenschutz.html",
        "locale": "de_DE",
        "principles": [
            ("Lokal zuerst", "Deine Daten liegen auf deinen Geräten. Kein Konto bei Alpine Swift und kein eigener Server dazwischen."),
            ("Nativ für Apple", "Gebaut mit Swift und SwiftUI, mit Hell- und Dunkelmodus und den Bedienmustern, die du von Apple kennst."),
            ("Assistenten willkommen", "Jedes Werkzeug bringt eine lokale MCP-Schnittstelle mit. KI-Assistenten dürfen lesen, prüfen und vorschlagen."),
            ("Du entscheidest", "Übernommen, veröffentlicht oder eingereicht wird nur, was du selbst bestätigt hast. Kein stiller Automatismus."),
        ],
    },
    "en": {
        "home": "/en/", "prefix": "/en", "fid": "features", "cid": "interest", "other": "de", "other_label": "DE", "other_lang_name": "Deutsch",
        "studio": "Studio", "interest": "Register interest", "menu": "Menu", "nav_label": "Main navigation",
        "brand_label": "Alpine Swift, to the home page",
        "theme_label": "Colour scheme: Automatic (system). Change",
        "icon_alt": "{n} app icon", "tools_of": "Tool {i} / 05", "tool_label": "Tool {i} · {l}",
        "why": "Why {n}", "features": "Features", "features_h": "What {n} does.",
        "principles_label": "Shared by all five tools",
        "principles_h": "Built like our apps.",
        "spec_label": "Fact sheet", "spec_h": "{n} at a glance.",
        "team_label": "The rope team", "team_h": "Five tools, one route.",
        "team_p": "Trail plans, Crest draws the symbols, Scout checks, Vista designs the screenshots, Beacon takes the app to the store. Each tool works on its own; together they cover the way from the first ticket to a finished store listing.",
        "here": "You are here",
        "cta_label": "Interest",
        "copy": "Copy", "copied": "Copied",
        "store_btn": "Free on the App Store", "store_alt": "Feedback or questions to",
        "mail_cta": "Send me a quick email", "mail_alt": "or write directly to",
        "back": "Need an app rather than a tool? <a href=\"/en/#contact\">Visit the app studio</a>",
        "legal_label": "Legal", "imprint": "Imprint", "privacy": "Privacy", "privacy_url": "/en/privacy/",
        "locale": "en_US",
        "principles": [
            ("Local first", "Your data lives on your devices. No Alpine Swift account and no server of ours in between."),
            ("Native to Apple", "Built with Swift and SwiftUI, with light and dark mode and the interaction patterns you know from Apple."),
            ("Assistants welcome", "Every tool ships a local MCP interface. AI assistants may read, check and suggest."),
            ("You decide", "Nothing is applied, published or submitted unless you confirmed it yourself. No silent automation."),
        ],
    },
}

P = {
    "trail": {
        "rot": 0,
        "path": "M-10 410 C 40 360, 30 320, 90 300 S 150 250, 128 214",
        "de": {
            "title": "Trail · Projektmanagement für Indie-Entwickler · Alpine Swift",
            "desc": "Trail ist natives, lokales Projektmanagement für iPhone, iPad und Mac: Aufgaben, Meilensteine, Notizen und Dateien an einem Ort, synchronisiert über deine eigene iCloud. Ein Werkzeug von Alpine Swift.",
            "label": "Planen",
            "tagline": "Die Route für deine <em>App-Projekte.</em>",
            "lede": "Trail ist Projektmanagement für Indie-Entwickler: Aufgaben, Meilensteine, Notizen und Dateien an einem Ort, nativ auf iPhone, iPad und Mac. Deine Daten liegen auf deinen Geräten und gleichen sich über deine eigene iCloud ab.",
            "status": ("live", "Intern im Einsatz"),
            "platforms": ["iPhone", "iPad", "Mac"],
            "corner": "Etappe · alle",
            "meta": "Planen · alle Etappen",
            "short": "Projekte, Aufgaben und Entscheidungen festhalten.",
            "why_h": "Gebaut für Projekte mit einer Person an Bord.",
            "why_p": "Große Projekt-Tools sind für Teams mit Rollen, Sprints und Lizenzen gedacht. Wer allein oder zu zweit Apps baut, braucht etwas anderes: schnell erfasst, offline verfügbar und nah am Code.",
            "why": [
                ("Schnell erfasst", "Eingang, Heute und Meine Aufgaben: Ideen landen sofort im richtigen Projekt und tauchen wieder auf, wenn sie dran sind."),
                ("Nah am Code", "Issues, Branches, Pull Requests und Commits aus GitHub hängen direkt an der Aufgabe, zu der sie gehören."),
                ("Ohne fremden Server", "Synchronisiert wird über deine private iCloud. Es gibt kein Konto bei Alpine Swift und keine Projektdaten auf unseren Rechnern."),
            ],
            "features": [
                ("Liste oder Board", "Jedes Projekt als Liste oder Kanban-Board mit frei konfigurierbaren Statusspalten. Aufgaben per Drag-and-drop verschieben und sortieren."),
                ("Meilensteine und Abhängigkeiten", "Unteraufgaben, Checklisten, Tags, Meilensteine und Abhängigkeiten, die keine Kreise zulassen. Dazu geschätzter und tatsächlicher Aufwand."),
                ("Zeitleiste und Kennzahlen", "Planungskennzahlen und eine Zeitleiste zeigen, ob das Projekt auf Kurs ist, bevor der Zieltermin drückt."),
                ("Notizen mit Versionen", "Konzepte und Entscheidungen als versionierte Notizen direkt im Projekt. Frühere Stände bleiben nachvollziehbar."),
                ("Dateien am richtigen Ort", "Entwürfe, Screenshots und Dokumente gehören zum Projekt, zur Aufgabe oder zur Notiz. Mit Typfilter und Quick Look, Originale werden mit Prüfsumme gesichert."),
                ("Eine Suche für alles", "Projekte und Aufgaben in einer Suche, filterbar nach Favoriten, Status, Priorität und Fälligkeit."),
            ],
            "assist": "Auf dem Mac bringt Trail den lokalen Adapter <code>trail-mcp</code> mit. Gibst du ein Projekt frei, kann ein KI-Assistent es lesen, Titel und Termine prüfen und Verbesserungen vorschlagen. Übernommen wird erst, wenn du im Review zustimmst. Die Freigabe endet, sobald du sie widerrufst oder Trail beendest.",
            "spec": [
                ("Plattformen", "iPhone und iPad ab iOS 18, Mac ab macOS 15", ""),
                ("Daten und Sync", "Lokal gespeichert, Abgleich über deine private iCloud (CloudKit)", "Änderungen bleiben auch offline erhalten und werden beim nächsten Abgleich zusammengeführt."),
                ("Anbindungen", "GitHub: Issues, Branches, Pull Requests und Commits", "Lokale KI-Assistenten über MCP (Mac)"),
                ("Stand", "Bei jedem Alpine-Swift-Projekt im Einsatz", "Eine Veröffentlichung im App Store ist geplant, aber noch nicht terminiert."),
            ],
            "cta_h": "Sag Bescheid, wenn du Trail testen willst.",
            "cta_p": "Trail ist noch nicht öffentlich. Schreib mir kurz, woran du arbeitest. Sobald eine Testphase startet, melde ich mich. Kein Newsletter, nur eine Mail, wenn es so weit ist.",
            "subject": "Interesse an Trail",
        },
        "en": {
            "title": "Trail · Project management for indie developers · Alpine Swift",
            "desc": "Trail is native, local-first project management for iPhone, iPad and Mac: tasks, milestones, notes and files in one place, synced through your own iCloud. A tool by Alpine Swift.",
            "label": "Plan",
            "tagline": "The route for your <em>app projects.</em>",
            "lede": "Trail is project management for indie developers: tasks, milestones, notes and files in one place, native on iPhone, iPad and Mac. Your data stays on your devices and syncs through your own iCloud.",
            "status": ("live", "In use in-house"),
            "platforms": ["iPhone", "iPad", "Mac"],
            "corner": "Stage · all",
            "meta": "Plan · every stage",
            "short": "Keep projects, tasks and decisions on record.",
            "why_h": "Built for projects with one person on board.",
            "why_p": "Big project tools are made for teams with roles, sprints and seat licences. If you build apps on your own or as a pair, you need something else: quick to capture, available offline and close to the code.",
            "why": [
                ("Quick to capture", "Inbox, Today and My Tasks: ideas land in the right project straight away and come back when it is their turn."),
                ("Close to the code", "Issues, branches, pull requests and commits from GitHub sit right on the task they belong to."),
                ("No third-party server", "Sync runs through your private iCloud. There is no Alpine Swift account and no project data on our machines."),
            ],
            "features": [
                ("List or board", "Every project as a list or a Kanban board with fully configurable status columns. Move and reorder tasks with drag and drop."),
                ("Milestones and dependencies", "Subtasks, checklists, tags, milestones and dependencies that never allow a cycle. Plus estimated and actual effort."),
                ("Timeline and metrics", "Planning metrics and a timeline show whether the project is on track before the deadline starts to bite."),
                ("Versioned notes", "Concepts and decisions as versioned notes right inside the project. Earlier versions stay traceable."),
                ("Files where they belong", "Drafts, screenshots and documents belong to the project, a task or a note. With type filters and Quick Look; originals are stored with a checksum."),
                ("One search for everything", "Projects and tasks in a single search, filtered by favourites, status, priority and due date."),
            ],
            "assist": "On the Mac, Trail ships the local adapter <code>trail-mcp</code>. Once you share a project, an AI assistant can read it, check titles and dates and suggest improvements. Nothing is applied until you approve it in the review. Sharing ends as soon as you revoke it or quit Trail.",
            "spec": [
                ("Platforms", "iPhone and iPad on iOS 18 or later, Mac on macOS 15 or later", ""),
                ("Data and sync", "Stored locally, synced through your private iCloud (CloudKit)", "Changes survive offline and are merged on the next sync."),
                ("Integrations", "GitHub: issues, branches, pull requests and commits", "Local AI assistants via MCP (Mac)"),
                ("Status", "In use on every Alpine Swift project", "An App Store release is planned, but not yet scheduled."),
            ],
            "cta_h": "Let me know if you want to try Trail.",
            "cta_p": "Trail is not public yet. Drop me a line about what you are working on. As soon as a test phase starts, I will get in touch. No newsletter, just one email when it is time.",
            "subject": "Interested in Trail",
        },
    },
    "crest": {
        "rot": 45,
        "path": "M410 -10 C 360 40, 385 95, 322 112 S 270 150, 282 176",
        # App Store listing (Apple ID 6841911240), per page language. When set, the
        # primary buttons link to the store instead of the mail.
        "store": {
            "de": "https://apps.apple.com/de/app/crest-symbol-editor/id6841911240",
            "en": "https://apps.apple.com/app/crest-symbol-editor/id6841911240",
        },
        "shot": ("/assets/img/projects/crest-editor.webp", 1600, 1043),
        "de": {
            "title": "Crest · Eigene SF Symbols gestalten, kostenlos für Mac, iPhone und iPad · Alpine Swift",
            "desc": "Crest ist ein kostenloses Studio für eigene Symbole in Apple-Apps: SVG, PDF oder Rasterbild importieren, Geometrie ausrichten und als Symbol-SVG oder Xcode-Symbolset exportieren. Lokal und offline auf Mac, iPhone und iPad. Eine App von Alpine Swift.",
            "label": "Symbole",
            "tagline": "Eigene Symbole, <em>die zu SF Symbols passen.</em>",
            "lede": "Crest macht aus deinen Grafiken eigene Symbole für Apple-Apps. Importiere eine SVG, eine Vektor-PDF oder ein Rasterbild, richte Größe, Grundlinie und Seitenabstände aus und exportiere das Ergebnis als Symbol-SVG oder fertiges Xcode-Symbolset. Kostenlos, offline und ohne Konto, auf Mac, iPhone und iPad.",
            "status": ("live", "Kostenlos im App Store"),
            "platforms": ["Mac", "iPhone", "iPad", "Xcode"],
            "corner": "Etappe 2 · Native App",
            "meta": "Zeichnen · Etappe 2",
            "short": "Eigene Symbole für Xcode gestalten. Kostenlos.",
            "shot_alt": "Crest auf dem Mac: das Crest-Logo als Symbol auf der Leinwand, mit Grundlinie, Rahmen und den Reglern für Größe, Position und Seitenabstände",
            "why_h": "Ein eigenes Symbol sollte keinen Nachmittag kosten.",
            "why_p": "SF Symbols decken viel ab, aber nicht alles. Fehlt ein Symbol, beginnt das Gefummel: Vorlage exportieren, Pfade im Grafikprogramm nachbauen, Ränder schätzen und hoffen, dass Xcode die Datei annimmt. Crest ist entstanden, als ich für meine eigenen Apps wieder einmal genau das tun musste.",
            "why": [
                ("Von der Grafik zum Symbol", "SVG mit gefüllten Pfaden, Vektor-PDF oder Rasterbild: Crest übernimmt die Pfade oder vektorisiert das Bild für dich."),
                ("Passt neben SF Symbols", "Mit einer Vorlage aus der SF-Symbols-App prüft Crest dein Symbol gegen Apples Vorgaben, bevor du exportierst."),
                ("Lokal und kostenlos", "Bearbeitung und Export funktionieren offline. Kein Konto, kein Abo, und deine Grafiken bleiben auf deinem Gerät."),
            ],
            "features": [
                ("Importieren und vektorisieren", "SVG-Dateien, Vektor-PDFs, eingefügter SVG-Text oder Bilder aus Fotos. Bei Rastergrafiken stellst du Schwellwert und Mindestgröße ein, Crest zeichnet die Pfade nach."),
                ("Geometrie im Griff", "Größe, optische Zentrierung, Grundlinie, Seitenabstände, Drehung und Spiegeln. Einzelne Pfade auswählen und Original und Symbol direkt vergleichen."),
                ("Vorlage aus SF Symbols", "Eine aus SF Symbols exportierte Vorlage anhängen, die Prüfung ansehen und die Symbol-SVG schreiben. Für geeignete Formen erzeugt Crest auch Strichstärken für ein variables Symbol."),
                ("Direkt nach Xcode", "Export als fertiges Symbolset für den Asset-Katalog, auf dem Mac auf Wunsch direkt in einen vorhandenen .xcassets-Ordner. Dazu Beispielcode für SwiftUI, UIKit und AppKit."),
                ("Vorschau, SVG und Pakete", "PNG-Vorschauen in Größe, Strichstärke und Hintergrund deiner Wahl, eine Standard-SVG und ZIP-Pakete mit allem, was zum Symbol gehört."),
                ("Projekte, die mitreisen", "Portable .crest-Projekte mit Originalgrafik, Vorlage und Bearbeitungen: auf dem Mac begonnen, auf dem iPad weitergemacht. Ungesicherte Änderungen stellt Crest beim nächsten Start wieder her."),
            ],
            "assist": "Wo verfügbar, schlägt Apples lokales Modell auf dem Gerät jeweils eine Geometrie-Änderung vor, die du prüfst, bevor sie gilt. Auf dem Mac bringt Crest außerdem den lokalen Adapter <code>crest-mcp</code> mit. In einem eigenen Ordner, den du festlegst, kann ein Assistent wie Codex oder Claude Code Grafiken einlesen, Symbole prüfen und Vorschauen erzeugen. Umwandeln und exportieren darf er erst, wenn du das Schreiben ausdrücklich erlaubst.",
            "spec": [
                ("Plattformen", "Mac ab macOS 14, iPhone und iPad ab iOS 17", "Auf dem iPad mit Inspektor neben der Leinwand, VoiceOver-Unterstützung und Tastaturkürzeln."),
                ("Import", "SVG mit gefüllten Pfaden, Vektor-PDF, Rasterbilder und Fotos", "Rastergrafiken werden lokal vektorisiert."),
                ("Export", "Symbol-SVG (statisch und variabel), Xcode-Symbolset, Standard-SVG, PNG und ZIP", "Portable Projekte im .crest-Format für Mac, iPhone und iPad"),
                ("Preis und Daten", "Kostenlos, ohne Konto, Bearbeitung und Export offline", "Deine Grafiken bleiben auf deinem Gerät."),
                ("Anbindungen", "Xcode-Asset-Kataloge und SF-Symbols-Vorlagen", "Lokale KI-Assistenten über MCP (Mac)"),
                ("Stand", "Kostenlos im App Store für Mac, iPhone und iPad", "Die erste Alpine-Swift-App im App Store."),
            ],
            "cta_h": "Crest ist da. Kostenlos.",
            "cta_p": "Lade Crest kostenlos aus dem App Store, für Mac, iPhone und iPad. Fehlt dir etwas oder hakt es irgendwo, schreib mir. Jede Rückmeldung landet direkt bei mir.",
            "subject": "Feedback zu Crest",
        },
        "en": {
            "title": "Crest · Design custom SF Symbols, free for Mac, iPhone and iPad · Alpine Swift",
            "desc": "Crest is a free studio for custom symbols in Apple apps: import an SVG, PDF or raster image, align the geometry and export a symbol SVG or an Xcode Symbol Image Set. Local and offline on Mac, iPhone and iPad. An app by Alpine Swift.",
            "label": "Symbols",
            "tagline": "Custom symbols <em>that sit right next to SF Symbols.</em>",
            "lede": "Crest turns your artwork into custom symbols for Apple apps. Import an SVG, a vector PDF or a raster image, adjust size, baseline and side bearings, and export a symbol SVG or a ready-to-use Xcode Symbol Image Set. Free, offline and with no account, on Mac, iPhone and iPad.",
            "status": ("live", "Free on the App Store"),
            "platforms": ["Mac", "iPhone", "iPad", "Xcode"],
            "corner": "Stage 2 · Native app",
            "meta": "Draw · stage 2",
            "short": "Design custom symbols for Xcode. Free.",
            "shot_alt": "Crest on the Mac: the Crest logo as a symbol on the canvas, with baseline, bounds and sliders for size, position and side bearings",
            "why_h": "A custom symbol shouldn't cost you an afternoon.",
            "why_p": "SF Symbols covers a lot, but not everything. When a symbol is missing, the fiddling starts: export a template, redraw paths in a design tool, guess the margins and hope Xcode accepts the file. Crest came about when I had to do exactly that for my own apps once again.",
            "why": [
                ("From artwork to symbol", "Filled SVG, vector PDF or raster image: Crest takes over the paths or traces the image for you."),
                ("Sits next to SF Symbols", "With a template from the SF Symbols app, Crest checks your symbol against Apple's specs before you export."),
                ("Local and free", "Editing and exports work offline. No account, no subscription, and your artwork stays on your device."),
            ],
            "features": [
                ("Import and trace", "SVG files, vector PDFs, pasted SVG text or images from Photos. For raster artwork you set the threshold and minimum size, and Crest traces the paths."),
                ("Geometry under control", "Size, optical centering, baseline, side bearings, rotation and mirroring. Select single paths and compare original and symbol side by side."),
                ("Template from SF Symbols", "Attach a template exported from SF Symbols, review the validation and write the symbol SVG. For eligible shapes, Crest also generates weights for a variable symbol."),
                ("Straight to Xcode", "Export a ready Symbol Image Set for your asset catalog, and on the Mac straight into an existing .xcassets folder if you like. Plus sample code for SwiftUI, UIKit and AppKit."),
                ("Previews, SVG and packages", "PNG previews at the size, weight and background you choose, a standard SVG and ZIP packages with everything that belongs to the symbol."),
                ("Projects that travel", "Portable .crest projects with the original artwork, template and edits: start on the Mac, continue on the iPad. Crest restores unsaved changes the next time it opens."),
            ],
            "assist": "Where available, Apple's on-device model suggests one geometry edit at a time, which you review before it applies. On the Mac, Crest also ships the local adapter <code>crest-mcp</code>. In a dedicated folder you choose, an assistant such as Codex or Claude Code can import artwork, validate symbols and render previews. It can only convert and export once you explicitly allow writing.",
            "spec": [
                ("Platforms", "Mac on macOS 14 or later, iPhone and iPad on iOS 17 or later", "On the iPad with the inspector beside the canvas, VoiceOver support and keyboard shortcuts."),
                ("Import", "Filled SVG, vector PDF, raster images and photos", "Raster artwork is traced locally."),
                ("Export", "Symbol SVG (static and variable), Xcode Symbol Image Set, standard SVG, PNG and ZIP", "Portable projects in the .crest format for Mac, iPhone and iPad"),
                ("Price and data", "Free, no account, editing and exports offline", "Your artwork stays on your device."),
                ("Integrations", "Xcode asset catalogs and SF Symbols templates", "Local AI assistants via MCP (Mac)"),
                ("Status", "Free on the App Store for Mac, iPhone and iPad", "The first Alpine Swift app on the App Store."),
            ],
            "cta_h": "Crest is here. For free.",
            "cta_p": "Get Crest for free from the App Store, for Mac, iPhone and iPad. If something is missing or not working, drop me a line. Every message comes straight to me.",
            "subject": "Feedback on Crest",
        },
    },
    "scout": {
        "rot": 90,
        "path": "M410 410 C 360 380, 370 330, 310 320 S 260 290, 272 250",
        "de": {
            "title": "Scout · Qualitätsprüfung für Swift-Projekte · Alpine Swift",
            "desc": "Scout prüft Swift- und SwiftUI-Projekte vor dem Release: SwiftLint, Build, Tests und Coverage in einem Lauf, lokal auf dem Mac, mit Verlauf und Berichten. Ein Werkzeug von Alpine Swift.",
            "label": "Prüfen",
            "tagline": "Der Qualitätscheck <em>vor jedem Release.</em>",
            "lede": "Scout prüft deine Swift- und SwiftUI-Projekte, bevor sie in den Store gehen: Lint-Regeln, Build, Tests und Coverage in einem Lauf, lokal auf deinem Mac. Am Ende steht ein Bericht, der zeigt, was besser geworden ist und was noch fehlt.",
            "status": ("live", "Intern im Einsatz"),
            "platforms": ["Mac", "Xcode", "SwiftLint"],
            "corner": "Etappe 2 · Native App",
            "meta": "Prüfen · Etappe 2",
            "short": "Code vor dem Release auf Qualität prüfen.",
            "why_h": "Wenn KI mitschreibt, muss jemand gegenlesen.",
            "why_p": "KI-Werkzeuge liefern schnell viel Code. Ob er sauber, getestet und wartbar ist, zeigt sich oft erst nach dem Launch. Scout macht das vorher sichtbar, ohne dass dein Code den Rechner verlässt.",
            "why": [
                ("Ein Lauf, alle Prüfungen", "SwiftLint, Build, Tests und gemessene Coverage aus deinen Xcode-Schemes. Kein Zusammensuchen aus vier Terminalfenstern."),
                ("Fortschritt statt Momentaufnahme", "Jeder Lauf wird gespeichert. Scout vergleicht mit einem gewählten Ausgangsstand und zeigt, welche Befunde neu sind und welche erledigt."),
                ("Lokal und belegbar", "Prüfsummen vor und nach jedem Lauf belegen, welcher Quellstand geprüft wurde. Der Code bleibt auf deinem Mac."),
            ],
            "features": [
                ("Prüfprofile aus Xcode", "Schemes, Konfigurationen und Testziele liest Scout aus dem Projekt und speichert sie als wiederverwendbares Prüfprofil."),
                ("Eigene Regeln", "Standardregeln ein- und ausschalten, eigene Regex-Regeln mit Meldung und Schweregrad anlegen, Pfade ausschließen. Ohne die Projektdateien anzufassen."),
                ("Best-Practice-Katalog", "Empfehlungen für Swift und SwiftUI mit Quellen und klar benannten Prüfgrenzen. Ausgewählte Regeln laufen als Zusatzprüfung pro Projekt."),
                ("Befunde, die mitwandern", "Verschiebt sich Code, ordnet Scout unveränderte Befundzeilen über gespeicherte Hashes wieder zu. Der Vergleich bleibt aussagekräftig."),
                ("Berichte für Menschen und Agents", "Export als HTML zum Lesen und als JSON für Werkzeuge, dazu eine Markdown-Anleitung, wie der Bericht zu lesen ist."),
                ("KI-Reparaturauftrag", "Aus einem Prüflauf wird ein fertiger Prompt: kopieren oder als Markdown-Datei speichern und deinem Coding-Assistenten übergeben."),
            ],
            "assist": "Über den eingebetteten Adapter <code>scout-mcp</code> sieht ein lokaler Assistent Profile und Kennzahlen eines freigegebenen Projekts und kann Regeländerungen vorschlagen. Quelltexte und Kontodaten gibt Scout nicht heraus, und eine Regel ändert sich erst, wenn du den Vorschlag in Scout annimmst.",
            "spec": [
                ("Plattform", "Mac ab macOS 26", ""),
                ("Prüft", "Swift- und SwiftUI-Projekte mit Xcode", "SwiftLint, Build, Tests und Coverage über xcodebuild"),
                ("Anbindungen", "Lokale KI-Assistenten über MCP", "GitHub-Anbindung für Branch- und Commit-Nachweise in Vorbereitung"),
                ("Stand", "Bei jedem Alpine-Swift-Projekt im Einsatz, Version 1 in Fertigstellung", "Eine Veröffentlichung ist geplant, aber noch nicht terminiert."),
            ],
            "cta_h": "Sag Bescheid, wenn du Scout testen willst.",
            "cta_p": "Scout ist noch nicht öffentlich. Schreib mir kurz, an welchem Swift-Projekt du arbeitest. Sobald eine Testphase startet, melde ich mich. Kein Newsletter, nur eine Mail, wenn es so weit ist.",
            "subject": "Interesse an Scout",
        },
        "en": {
            "title": "Scout · Quality checks for Swift projects · Alpine Swift",
            "desc": "Scout checks Swift and SwiftUI projects before release: SwiftLint, build, tests and coverage in one run, locally on the Mac, with history and reports. A tool by Alpine Swift.",
            "label": "Check",
            "tagline": "The quality check <em>before every release.</em>",
            "lede": "Scout checks your Swift and SwiftUI projects before they go to the store: lint rules, build, tests and coverage in one run, locally on your Mac. You end up with a report that shows what got better and what is still missing.",
            "status": ("live", "In use in-house"),
            "platforms": ["Mac", "Xcode", "SwiftLint"],
            "corner": "Stage 2 · Native app",
            "meta": "Check · stage 2",
            "short": "Check code quality before every release.",
            "why_h": "When AI writes along, someone has to proofread.",
            "why_p": "AI tools produce a lot of code, fast. Whether it is clean, tested and maintainable often only shows after launch. Scout makes it visible beforehand, without your code ever leaving your machine.",
            "why": [
                ("One run, every check", "SwiftLint, build, tests and measured coverage from your Xcode schemes. No piecing results together from four terminal windows."),
                ("Progress, not a snapshot", "Every run is saved. Scout compares against a baseline you choose and shows which findings are new and which are resolved."),
                ("Local and provable", "Checksums before and after every run prove which source state was checked. The code stays on your Mac."),
            ],
            "features": [
                ("Profiles from Xcode", "Scout reads schemes, configurations and test destinations from the project and saves them as a reusable check profile."),
                ("Your own rules", "Turn default rules on and off, add custom regex rules with message and severity, exclude paths. Without touching project files."),
                ("Best-practice catalogue", "Recommendations for Swift and SwiftUI with sources and clearly stated limits. Selected rules run as an extra check per project."),
                ("Findings that move with the code", "When code shifts, Scout re-matches unchanged finding lines through stored hashes. The comparison stays meaningful."),
                ("Reports for people and agents", "Export as HTML for reading and JSON for tools, plus a Markdown guide on how to read the report."),
                ("AI repair brief", "A check run becomes a ready-made prompt: copy it or save it as a Markdown file and hand it to your coding assistant."),
            ],
            "assist": "Through the embedded adapter <code>scout-mcp</code>, a local assistant sees the profiles and metrics of a shared project and can propose rule changes. Scout never hands out source code or account data, and a rule only changes once you accept the proposal in Scout.",
            "spec": [
                ("Platform", "Mac on macOS 26 or later", ""),
                ("Checks", "Swift and SwiftUI projects built with Xcode", "SwiftLint, build, tests and coverage via xcodebuild"),
                ("Integrations", "Local AI assistants via MCP", "GitHub link for branch and commit evidence in preparation"),
                ("Status", "In use on every Alpine Swift project, version 1 nearing completion", "A release is planned, but not yet scheduled."),
            ],
            "cta_h": "Let me know if you want to try Scout.",
            "cta_p": "Scout is not public yet. Drop me a line about the Swift project you are working on. As soon as a test phase starts, I will get in touch. No newsletter, just one email when it is time.",
            "subject": "Interested in Scout",
        },
    },
    "vista": {
        "rot": 180,
        "cta_anchor": "testflight",
        "path": "M250 410 C 205 385, 255 350, 218 328 S 192 300, 198 288",
        "de": {
            "title": "Vista · App-Store-Screenshots und Marketingvideos für Indie-Entwickler · Alpine Swift",
            "desc": "Vista ist ein natives Screenshot-Studio für den Mac, dazu kommen schlankere Apps für iPhone und iPad: gestaltete App-Store-Bilder und kurze Videos aus deinen App-Screenshots, in allen Sprachen und Formaten, lokal gerendert und auf Wunsch direkt zu App Store Connect hochgeladen. Ein Werkzeug von Alpine Swift.",
            "label": "Gestalten",
            "tagline": "Store-Screenshots, <em>die deine App zeigen.</em>",
            "lede": "Vista macht aus rohen App-Screenshots fertige Bildserien für den App Store: mit Headlines, Geräteansichten, Hintergründen und Panoramen, in jeder Sprache und jedem Format. Nativ auf dem Mac, gerendert ohne Web-Runtime und auf Wunsch direkt zu App Store Connect hochgeladen. Für unterwegs entstehen schlankere Ausgaben für iPhone und iPad, die dieselben Projekte öffnen.",
            "status": ("dev", "In Entwicklung"),
            "platforms": ["Mac", "iPad", "iPhone", "App Store Connect"],
            "corner": "Etappe 3 · Launch",
            "meta": "Gestalten · Launch",
            "short": "Store-Screenshots und Videos gestalten.",
            "why_h": "Die ersten Bilder entscheiden.",
            "why_p": "Im App Store schauen die meisten nur auf die Screenshots, bevor sie laden oder weiterscrollen. Sie für mehrere Gerätegrößen und Sprachen zu bauen und bei jedem Update zu erneuern, kostet ohne passendes Werkzeug schnell Tage in Design-Programmen.",
            "why": [
                ("Einmal gestalten, überall ausgeben", "Ein Projekt enthält alle Store-Formate und Sprachen. Texte gelten gemeinsam, Layout-Anpassungen pro Format bleiben getrennt."),
                ("Texte, die passen", "Vista prüft jede Sprache auf abgeschnittene oder überlappende Texte und verkleinert zu große Schriften auf Wunsch, mit einer Liste aller Änderungen."),
                ("Neue Screens ohne Neuanfang", "Wiederholbare Simulator-Aufnahmen holen aktuelle Screens in jeder Sprache. Texte und Layouts bleiben, wie sie sind."),
            ],
            "features": [
                ("Vorlagen und Looks", "Neun Vorlagen von Feature Story bis Panorama und 46 Looks. Geräte, Verläufe, eigene Hintergründe und Zoom-Lupen direkt auf der Leinwand bearbeiten, mit Rückgängig für jeden Schritt."),
                ("Lokalisierung mit Vorschau", "Alle Sprachen nebeneinander, mit Fortschritt, Filtern für fehlende oder zu lange Texte und Live-Vorschau. Austausch per JSON mit Übersetzern und Werkzeugen."),
                ("Export für Store und fastlane", "PNG oder JPEG für ausgewählte Formate und Sprachen, Panoramen sauber in Einzelbilder geteilt. Auf Wunsch in der Ordnerstruktur von fastlane."),
                ("Direkt zu App Store Connect", "Mit deinem eigenen API-Schlüssel: Vista prüft die Maße gegen Apples aktuelle Vorgaben und zeigt vor dem Upload eine Vorschau. Zur App-Prüfung eingereicht wird nichts."),
                ("Kurze Marketingvideos", "Aus den fertigen Screens wird eine Szenenfolge mit Zoom, Einblendung und Überblendung, exportiert als MP4 in HD oder Full HD."),
                ("KI-Studio auf dem Gerät", "Auf unterstützten Macs mit macOS 26 schlägt Apples lokales Modell Story, Texte und Farbkonzept aus deinen Screenshots vor. Kein Cloud-KI-Anbieter, alles bleibt bearbeitbar."),
            ],
            "assist": "Auf dem Mac kannst du über die lokale MCP-Schnittstelle einen Assistenten einbinden. Bei einem geteilten Dokument entscheidest du, welche Textvorschläge du übernimmst. Im Studio-Modus kann der Assistent auch eine neue Serie gestalten und PNGs in den von dir gewählten Ordner exportieren. Vorschauen und den Zugriff auf App Store Connect gibst du separat frei.",
            "spec": [
                ("Plattformen", "Mac ab macOS 14, dazu iPhone und iPad", "iPhone und iPad mit kleinerem Funktionsumfang: Texte, Layout, Hintergründe und Sprachen anpassen, die Serie prüfen und exportieren, im selben Projektformat wie auf dem Mac. KI-Studio, Video, App-Store-Upload und MCP bleiben dem Mac vorbehalten."),
                ("Ausgabe", "PNG, JPEG und MP4 für die App-Store-Formate", "Eigene Formate von 64 bis 8192 Pixel"),
                ("Anbindungen", "App Store Connect über deinen eigenen API-Schlüssel", "GitHub (nur lesend), fastlane-Ordnerstruktur und lokale KI-Assistenten über MCP"),
                ("Stand", "In Entwicklung", "Die Apps für iPhone und iPad entstehen parallel zur Mac-Version. Eine Veröffentlichung ist geplant, aber noch nicht terminiert."),
            ],
            "cta_btn": "TestFlight",
            "cta_h": "Teste Vista vorab.",
            "cta_p": "Bewirb dich per E-Mail für die TestFlight-Beta von Vista. Schreib gern dazu, ob du auf dem Mac, iPhone oder iPad testen möchtest.",
            "mail_cta": "TestFlight-Link anfragen",
            "subject": "TestFlight-Link für Vista",
            "mail_body": "Hallo Peter,\r\n\r\nich möchte Vista über TestFlight ausprobieren. Kannst du mir bitte einen Einladungslink schicken?",
        },
        "en": {
            "title": "Vista · App Store screenshots and marketing videos for indie developers · Alpine Swift",
            "desc": "Vista is a native screenshot studio for the Mac, joined by leaner apps for iPhone and iPad: designed App Store images and short videos from your app screenshots, in every language and format, rendered locally and uploaded straight to App Store Connect if you like. A tool by Alpine Swift.",
            "label": "Design",
            "tagline": "Store screenshots <em>that show your app.</em>",
            "lede": "Vista turns raw app screenshots into finished image series for the App Store: with headlines, device frames, backgrounds and panoramas, in every language and format. Native on the Mac, rendered without a web runtime and uploaded straight to App Store Connect if you like. For work on the go, leaner versions for iPhone and iPad are on the way and open the same projects.",
            "status": ("dev", "In development"),
            "platforms": ["Mac", "iPad", "iPhone", "App Store Connect"],
            "corner": "Stage 3 · Launch",
            "meta": "Design · launch",
            "short": "Design store screenshots and videos.",
            "why_h": "The first images decide.",
            "why_p": "In the App Store, most people only look at the screenshots before they download or scroll on. Building them for several device sizes and languages, and redoing them for every update, quickly eats days in design tools without the right workflow.",
            "why": [
                ("Design once, export everywhere", "One project holds every store format and language. Copy is shared; layout tweaks per format stay separate."),
                ("Copy that fits", "Vista checks every language for clipped or overlapping text and can shrink oversized type for you, with a list of every change."),
                ("Fresh screens, no fresh start", "Repeatable simulator captures bring in current screens in every language. Copy and layouts stay as they are."),
            ],
            "features": [
                ("Templates and looks", "Nine templates from Feature Story to Panorama and 46 looks. Edit devices, gradients, your own backgrounds and zoom callouts right on the canvas, with undo for every step."),
                ("Localisation with preview", "Every language side by side, with progress, filters for missing or overlong copy and a live preview. JSON exchange with translators and tools."),
                ("Export for the store and fastlane", "PNG or JPEG for selected formats and languages, panoramas cleanly split into single images. Optionally in fastlane's folder structure."),
                ("Straight to App Store Connect", "With your own API key: Vista checks dimensions against Apple's current specs and shows a preview before uploading. Nothing is submitted for App Review."),
                ("Short marketing videos", "Your finished screens become a scene sequence with zoom, rise and fade, exported as MP4 in HD or Full HD."),
                ("On-device AI studio", "On supported Macs with macOS 26, Apple's local model proposes story, copy and colour concept from your screenshots. No cloud AI provider; everything stays editable."),
            ],
            "assist": "On the Mac, you can connect an assistant through Vista’s local MCP interface. In a shared document, you choose which copy suggestions to accept. In Studio mode, the assistant can also design a new series and export PNGs to a folder you choose. You grant access to visual previews and App Store Connect separately.",
            "spec": [
                ("Platforms", "Mac on macOS 14 or later, plus iPhone and iPad", "iPhone and iPad with a smaller feature set: adjust copy, layout, backgrounds and languages, review the series and export, in the same project format as on the Mac. AI studio, video, App Store upload and MCP stay on the Mac."),
                ("Output", "PNG, JPEG and MP4 for the App Store formats", "Custom formats from 64 to 8192 pixels"),
                ("Integrations", "App Store Connect through your own API key", "GitHub (read-only), fastlane folder structure and local AI assistants via MCP"),
                ("Status", "In development", "The iPhone and iPad apps are being built alongside the Mac version. A release is planned, but not yet scheduled."),
            ],
            "cta_btn": "TestFlight",
            "cta_h": "Try Vista early.",
            "cta_p": "Email me to join the Vista beta on TestFlight. Feel free to mention whether you’d like to test on Mac, iPhone or iPad.",
            "mail_cta": "Request a TestFlight link",
            "subject": "TestFlight link for Vista",
            "mail_body": "Hi Peter,\r\n\r\nI’d like to try Vista on TestFlight. Could you send me an invitation link?",
        },
    },
    "beacon": {
        "rot": 270,
        "path": "M200 -10 C 240 30, 190 60, 230 90 S 210 110, 200 116",
        "de": {
            "title": "Beacon · App-Store-Metadaten und ASO für Indie-Entwickler · Alpine Swift",
            "desc": "Beacon ist ein nativer Arbeitsplatz für deinen App-Store-Auftritt: Texte, Keywords, Screenshots, Releases und Bewertungen an einem Ort, verbunden mit App Store Connect. Ein Werkzeug von Alpine Swift.",
            "label": "Veröffentlichen",
            "tagline": "Dein App-Store-Auftritt <em>an einem Ort.</em>",
            "lede": "Beacon ist ein Arbeitsplatz für alles, was im App Store sichtbar ist: Texte, Keywords, Screenshots, Versionen und Bewertungen. Nativ auf dem Mac, dazu iPhone und iPad, verbunden mit App Store Connect über deinen eigenen Zugang.",
            "status": ("dev", "In Entwicklung"),
            "platforms": ["Mac", "iPhone", "iPad"],
            "corner": "Etappe 3 · Launch &amp; Betrieb",
            "meta": "Veröffentlichen · Launch &amp; Betrieb",
            "short": "Store-Eintrag pflegen, Releases einreichen.",
            "why_h": "App Store Connect ist ein Formular-Labyrinth.",
            "why_p": "Mehrere Sprachen, mehrere Gerätegrößen, regelmäßige Updates: Wer seinen Store-Eintrag pflegt, klickt sich durch Dutzende Formulare und verliert leicht den Überblick, was wann geändert wurde und ob es etwas gebracht hat.",
            "why": [
                ("Alles an einem Ort", "Metadaten, Screenshots, Releases und Bewertungen in einer App statt verteilt über viele Seiten."),
                ("Erst Entwurf, dann live", "Änderungen entstehen lokal als Entwurf. Zu Apple geht nur, was du einzeln geprüft und bestätigt hast."),
                ("Lernen statt raten", "Ein ASO-Journal hält fest, was du geändert hast und warum, und vergleicht die Downloads vorher und nachher."),
            ],
            "features": [
                ("Metadaten und Sprachen", "Store-Texte und Keywords aller Sprachen nebeneinander, mit Prüfung der Zeichen- und Byte-Grenzen, bevor etwas zu Apple geht."),
                ("Screenshot Studio", "Screenshots importieren, pro Sprache und Gerät ordnen und gegen Apples aktuelle Vorgaben prüfen, bevor sie hochgeladen werden."),
                ("Release Center", "Pro Version ein Arbeitsbereich: Build zuordnen, Release Notes schreiben, Pflichtfelder prüfen und zur App-Prüfung einreichen. Jeder Schritt einzeln bestätigt."),
                ("Bewertungen und Antworten", "Rezensionen nach Sternen, Ländern und unbeantwortet filtern, Antworten als Entwurf vorbereiten und bewusst veröffentlichen."),
                ("ASO-Auswertung", "Downloads nach Land, Quelle und Gerät über 7, 28 und 90 Tage. Dazu Maßnahmen mit Hypothese, Ziel und Vorher-nachher-Vergleich."),
                ("Optionaler KI-Assistent", "Auf dem Gerät mit Apple Intelligence oder mit deinem eigenen OpenAI-Schlüssel. Vorschläge mit Quellenangabe, übernommen wird erst nach deiner Prüfung."),
            ],
            "assist": "Über den lokalen MCP-Server kann ein Assistent ausdrücklich freigegebene Metadaten lesen, Keywords analysieren und Änderungen vorbereiten. Veröffentlichen, einreichen oder Zugangsdaten lesen kann er nicht. Jeder Vorschlag braucht deine Annahme in Beacon.",
            "spec": [
                ("Plattformen", "Mac ab macOS 15, iPhone und iPad ab iOS 26", ""),
                ("Anbindungen", "App Store Connect über deinen eigenen API-Zugang", "GitHub, Fastlane-Metadaten und lokale KI-Assistenten über MCP"),
                ("KI", "Optional: Apple Intelligence auf dem Gerät oder eigener OpenAI-Schlüssel", "Kein automatischer Wechsel zwischen Anbietern, keine automatische Übernahme"),
                ("Stand", "In Entwicklung", "Heute pflegt Alpine Swift Store-Einträge noch von Hand, Beacon soll das ablösen. Eine Veröffentlichung ist geplant, aber noch nicht terminiert."),
            ],
            "cta_h": "Sag Bescheid, wenn du Beacon testen willst.",
            "cta_p": "Beacon ist noch in Entwicklung. Schreib mir kurz, welche Apps du im Store pflegst. Sobald eine Testphase startet, melde ich mich. Kein Newsletter, nur eine Mail, wenn es so weit ist.",
            "subject": "Interesse an Beacon",
        },
        "en": {
            "title": "Beacon · App Store metadata and ASO for indie developers · Alpine Swift",
            "desc": "Beacon is a native workspace for your App Store presence: copy, keywords, screenshots, releases and reviews in one place, connected to App Store Connect. A tool by Alpine Swift.",
            "label": "Publish",
            "tagline": "Your App Store presence <em>in one place.</em>",
            "lede": "Beacon is a workspace for everything people see in the App Store: copy, keywords, screenshots, versions and reviews. Native on the Mac, plus iPhone and iPad, connected to App Store Connect through your own access.",
            "status": ("dev", "In development"),
            "platforms": ["Mac", "iPhone", "iPad"],
            "corner": "Stage 3 · Launch &amp; care",
            "meta": "Publish · launch &amp; care",
            "short": "Maintain your listing, submit releases.",
            "why_h": "App Store Connect is a maze of forms.",
            "why_p": "Several languages, several device sizes, regular updates: keeping a store listing current means clicking through dozens of forms, and it is easy to lose track of what changed when and whether it made any difference.",
            "why": [
                ("Everything in one place", "Metadata, screenshots, releases and reviews in one app instead of spread across many pages."),
                ("Draft first, then live", "Changes start as local drafts. Only what you reviewed and confirmed one by one goes to Apple."),
                ("Learn, don't guess", "An ASO journal records what you changed and why, and compares downloads before and after."),
            ],
            "features": [
                ("Metadata and languages", "Store copy and keywords for every language side by side, with character and byte limits checked before anything goes to Apple."),
                ("Screenshot Studio", "Import screenshots, arrange them per language and device and check them against Apple's current specs before uploading."),
                ("Release Center", "One workspace per version: assign a build, write release notes, check required fields and submit for App Review. Every step confirmed on its own."),
                ("Reviews and replies", "Filter reviews by stars, territory and unanswered, prepare replies as drafts and publish them deliberately."),
                ("ASO analytics", "Downloads by territory, source and device over 7, 28 and 90 days. Plus actions with hypothesis, goal and a before/after comparison."),
                ("Optional AI assistant", "On-device with Apple Intelligence or with your own OpenAI key. Suggestions cite their sources and are only applied after your review."),
            ],
            "assist": "Through its local MCP server, an assistant can read explicitly shared metadata, analyse keywords and prepare changes. It cannot publish, submit or read credentials. Every proposal needs your acceptance in Beacon.",
            "spec": [
                ("Platforms", "Mac on macOS 15 or later, iPhone and iPad on iOS 26 or later", ""),
                ("Integrations", "App Store Connect through your own API access", "GitHub, Fastlane metadata and local AI assistants via MCP"),
                ("AI", "Optional: on-device Apple Intelligence or your own OpenAI key", "No automatic provider fallback, no automatic acceptance"),
                ("Status", "In development", "Today Alpine Swift still maintains store listings by hand; Beacon is meant to replace that. A release is planned, but not yet scheduled."),
            ],
            "cta_h": "Let me know if you want to try Beacon.",
            "cta_p": "Beacon is still in development. Drop me a line about the apps you maintain in the store. As soon as a test phase starts, I will get in touch. No newsletter, just one email when it is time.",
            "subject": "Interested in Beacon",
        },
    },
}

MARK = """<svg viewBox="70 100 1085 1010" aria-hidden="true">
        <path class="mk-mtn" d="M88 1095 L617 621 L1068 1050 L665 740 L567 925 L509 862 Z"/>
        <path class="mk-facet" d="M665 740 L1068 1050 L722 900 Z"/>
        <g class="mk-bird"><path d="M647 118 C700 225 820 350 975 402 C1000 390 1030 376 1058 377 C1074 378 1084 386 1088 393 L1106 401 C1082 403 1061 412 1047 429 C1040 440 1036 452 1035 461 C1100 540 1150 680 1135 812 C1115 690 1050 582 945 515 C870 545 800 585 737 628 L823 533 L678 546 C740 530 800 510 850 487 L875 463 C760 380 660 255 647 118 Z"/><path class="mk-wing" d="M1135 812 C1115 690 1050 582 945 515 L988 503 C1062 562 1116 664 1135 812 Z"/></g>
      </svg>"""

THEME_ICON = """<svg viewBox="0 0 20 20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><g class="ti-auto"><circle cx="10" cy="10" r="7"/><path d="M10 3a7 7 0 0 0 0 14z" fill="currentColor" stroke="none"/></g><g class="ti-light"><circle cx="10" cy="10" r="3.6"/><path d="M10 1.5v2.2M10 16.3v2.2M1.5 10h2.2M16.3 10h2.2M4 4l1.6 1.6M14.4 14.4 16 16M4 16l1.6-1.6M14.4 5.6 16 4"/></g><g class="ti-dark"><path d="M16.5 12.4A7 7 0 0 1 7.6 3.5a7 7 0 1 0 8.9 8.9z"/></g></svg>"""


def icon(slug, alt, size, lazy=True):
    light, dark = ICONS[slug]
    ld = ' loading="lazy"' if lazy else ''
    return (f'<span class="tool-icon"><img class="ic-light" src="{light}" width="{size}" height="{size}" alt="{alt}"{ld} decoding="async">'
            f'<img class="ic-dark" src="{dark}" width="{size}" height="{size}" alt=""{ld} decoding="async"></span>')


def url(lang, slug):
    return (UI[lang]["prefix"] + f"/{slug}/")


VISTA_REVIEWS = [{
    "id": "opus-5-5",
    "featured": True,
    "name": "Claude",
    "model": "Opus 5.5",
    "tested": "2026-12-20",
    "version": "Vista 1.0 · macOS · MCP Studio · Claude Code",
    "en": {
        "date": "20 December 2026 · Run 2",
        "score": "7",
        "quote": "“Vista lets me see every screenshot I design, and when a window covers my headline it tells me by how much and how to fix it. I built a consistent App Store series in a few revisions, checking each one visually.”",
        "disclosure": "AI-generated review by Claude via Claude Code. The reviewer found a mid-word break that passed validation and a clipped headline that triggered only a generic error.",
        "more": "Opus 5.5 test and ratings",
        "worked": "What worked best",
        "strengths": "I built a three-screen Mac series in five revisions. When a window covered text, Vista identified the field, measured the overlap in pixels and suggested new positions. The exported PNG I spot-checked matched the preview.",
        "improve": "What I’d improve",
        "wish": "Flag mid-word breaks and show which text was cut off, how much was lost and what size might fit. Give me English error messages with recovery details. Explain crop thresholds, make snapshot creation clearer and use screen names for PNGs.",
        "scope": "How I tested",
        "method": "I used the MCP tool descriptions and schemas without product documentation. I checked seven previews, three exported 2,880 × 1,800 PNGs and an iPhone frame using a Mac screenshot. Vista refused a store target lookup with a fictitious bundle ID. I did not test uploads, project resume or document mode.",
        "ratings": [
            ("Ease of use", 7, "The workflow was clear. Percentage offsets and scales took trial and error."),
            ("Tool discoverability", 8, "Session status gave me a starting point. I could not find text box widths or warning thresholds in the tool descriptions."),
            ("Creative flexibility", 5, "Shared styles and patterns helped. Five fonts and limited control over text width and wrapping restricted the design."),
            ("Visual feedback", 9, "The previews showed text problems that validation missed or explained poorly."),
            ("Automation capabilities", 8, "Identical retries returned the stored result. Export paths mapped to screen IDs. Some jobs needed a second status check."),
            ("Error handling and recovery", 6, "Window overlap reports were precise. Text errors lacked detail and tool messages appeared in German."),
            ("Human control and transparency", 8, "I explicitly shared a folder and exports preserved earlier files. One project left nine snapshots on disk."),
        ],
    },
    "de": {
        "date": "20. Dezember 2026 · Test 2",
        "score": "7",
        "quote": "„In Vista sehe ich jeden Screenshot, den ich gestalte. Wenn ein Fenster meine Überschrift verdeckt, zeigt mir Vista, wie weit es darüberragt und wie ich das beheben kann. In wenigen Überarbeitungen entstand eine einheitliche App-Store-Serie. Jeden Stand habe ich visuell geprüft.“",
        "disclosure": "KI-generierter Bericht von Claude über Claude Code, aus dem Englischen übersetzt. Ein Umbruch mitten im Wort bestand die Prüfung. Für eine abgeschnittene Überschrift gab Vista nur eine allgemeine Fehlermeldung aus.",
        "more": "Opus 5.5 – Praxistest und Einzelwertungen",
        "worked": "Was gut funktioniert hat",
        "strengths": "In fünf Überarbeitungen erstellte ich eine Serie mit drei Mac-Screenshots. Wenn ein Fenster Text verdeckte, nannte Vista das Textfeld, maß die Überlappung in Pixeln und schlug neue Positionen vor. Die stichprobenartig geprüfte PNG-Datei entsprach der Vorschau.",
        "improve": "Was ich mir wünsche",
        "wish": "Umbrüche mitten im Wort erkennen und bei abgeschnittenem Text das betroffene Feld, den fehlenden Platz und eine passende Schriftgröße angeben. Englische Fehlermeldungen mit konkreten Lösungsschritten anbieten. Schwellenwerte für Beschnitt und das Anlegen neuer Projektstände erklären. PNGs nach den Screens benennen.",
        "scope": "So habe ich getestet",
        "method": "Ich nutzte die MCP-Werkzeugbeschreibungen und Schemas ohne Produktdokumentation. Ich prüfte sieben Vorschauen, drei PNG-Exporte mit 2.880 × 1.800 Pixeln und einen iPhone-Rahmen mit einem Mac-Screenshot. Vista lehnte die Abfrage von Store-Zielen mit einer erfundenen Bundle-ID ab. Uploads, Projektwiederaufnahme und Dokumentmodus blieben ungeprüft.",
        "ratings": [
            ("Bedienung", 7, "Der Ablauf war klar. Die Prozentwerte für Position und Größe musste ich ausprobieren."),
            ("Auffindbarkeit der Werkzeuge", 8, "Der Sitzungsstatus erleichterte den Einstieg. Angaben zu Textfeldbreiten und Warnschwellen fand ich in den Werkzeugbeschreibungen nicht."),
            ("Gestalterische Freiheit", 5, "Gemeinsame Stile und Muster halfen. Fünf Schriften und wenig Kontrolle über Textbreite und Umbrüche begrenzten die Gestaltung."),
            ("Visuelles Feedback", 9, "Die Vorschauen zeigten Textprobleme, die die Prüfung übersah oder nur ungenau erklärte."),
            ("Automatisierung", 8, "Identische Anfragen lieferten das gespeicherte Ergebnis. Die Exportpfade waren den Screen-IDs zugeordnet. Manchmal musste ich den Status zweimal abfragen."),
            ("Umgang mit Fehlern", 6, "Vista beschrieb Überlappungen präzise. Bei Textfehlern fehlten Details. Werkzeugmeldungen erschienen auf Deutsch."),
            ("Kontrolle und Transparenz", 8, "Ich gab den Ordner ausdrücklich frei. Frühere Exporte blieben erhalten. Für ein Projekt entstanden neun Projektdateien."),
        ],
    },
}, {
    "id": "codex-brief",
    "featured": True,
    "name": "OpenAI Codex",
    "tested": "2026-12-20",
    "version": "Vista 1.0 · macOS · Build 1 · MCP 1.4.0",
    "images": ("/assets/img/tools/vista-codex-brief", (1500, 337), (1500, 337)),
    "en": {
        "date": "20 December 2026 · Final review",
        "score": "9.0",
        "quote": "“I chose the first screen as my reference. Vista flagged the two smaller windows, and the contact sheet showed me one last alignment problem.”",
        "disclosure": "AI-generated review of a signed Mac test build. Codex helped implement the features tested here and wrote the earlier Codex reviews.",
        "compare": "Compare the three Margin windows and their headlines before and after the edits",
        "before": "First draft",
        "after": "Final alignment",
        "before_alt": "The last two windows are smaller than the first. The middle title is near the top edge and the third wraps to two lines.",
        "after_alt": "All three windows are aligned and equally sized on lavender backgrounds. Each title fits on one line.",
        "more": "Final Vista 1.0 review and ratings",
        "worked": "What worked best",
        "strengths": "The median flagged the screen I wanted to keep. Choosing it as the reference identified the two windows that were 20% smaller. Separate headline checks caught a low top margin and a line break. I verified the export and polling responses against their published schemas.",
        "improve": "What I’d improve",
        "wish": "In the <a href='/assets/img/tools/vista-codex-brief/matched.jpg'>preview with no warnings</a>, the last window still sat lower. I’d like optional alignment checks, reusable review settings, and a checksum for each exported PNG.",
        "scope": "How I tested",
        "method": "I designed and revised three screenshots, checked 37 MCP responses, then reopened the project in an empty share. All three PNGs matched pixel for pixel on re-export. App Store Connect stayed untouched.",
        "ratings": [
            ("Ease of use", 9, "One reference ID changed the comparison to match my brief. I had to repeat the options after reopening."),
            ("Tool discoverability", 9, "The catalog described the optional checks and supplied schemas for export and polling."),
            ("Creative flexibility", 8, "I adjusted copy and position independently. Checking alignment still took a visual pass."),
            ("Visual feedback", 9, "The contact sheet showed a vertical offset after the warnings cleared."),
            ("Automation capabilities", 9, "I reproduced three exports in a new share and verified their screen mappings."),
            ("Error handling and recovery", 9, "Vista rejected a stale export before writing files and explained how to choose a usable reference."),
            ("Human control and transparency", 9, "I chose the project in the native picker and separately enabled image sharing."),
        ],
    },
    "de": {
        "date": "20. Dezember 2026 · Abschlusstest",
        "score": "9,0",
        "quote": "„Ich wählte den ersten Screen als Referenz. Vista markierte die beiden kleineren Fenster. In der Gesamtansicht bemerkte ich noch einen Höhenversatz.“",
        "disclosure": "KI-generierte Bewertung eines signierten Mac-Testbuilds, aus dem Englischen übersetzt. Codex hat die getesteten Funktionen mitentwickelt und die früheren Codex-Berichte verfasst.",
        "compare": "Die drei Margin-Fenster und ihre Überschriften vor und nach der Bearbeitung vergleichen",
        "before": "Erster Entwurf",
        "after": "Fertige Serie",
        "before_alt": "Die beiden letzten Fenster sind kleiner als das erste. Der mittlere Titel steht dicht am oberen Rand, der dritte braucht zwei Zeilen.",
        "after_alt": "Alle drei Fenster sind gleich groß und auf gleicher Höhe vor einem lavendelfarbenen Hintergrund ausgerichtet. Jeder Titel passt in eine Zeile.",
        "more": "Abschlusstest für Vista 1.0 und Einzelwertungen",
        "worked": "Was gut funktioniert hat",
        "strengths": "Der Median markierte den Screen, den ich beibehalten wollte. Als ich ihn als Referenz wählte, erkannte Vista die beiden um 20 Prozent kleineren Fenster. Die Titelprüfung meldete zu wenig Abstand nach oben und einen Zeilenumbruch. Die Antworten zu Export und Auftragsstatus entsprachen den veröffentlichten Schemas.",
        "improve": "Was ich mir wünsche",
        "wish": "In der <a href='/assets/img/tools/vista-codex-brief/matched.jpg'>Vorschau ohne Warnungen</a> saß das letzte Fenster noch tiefer. Ich wünsche mir eine optionale Prüfung der Ausrichtung, speicherbare Prüfvorgaben und eine Prüfsumme je exportierter PNG-Datei.",
        "scope": "So habe ich getestet",
        "method": "Ich gestaltete und überarbeitete drei Screenshots, prüfte 37 MCP-Antworten und öffnete das Projekt in einer leeren Freigabe erneut. Beim zweiten Export waren alle drei PNGs pixelgleich. App Store Connect blieb unangetastet.",
        "ratings": [
            ("Bedienung", 9, "Eine Referenz-ID genügte für den gewünschten Vergleich. Nach dem Öffnen musste ich die Vorgaben erneut übergeben."),
            ("Auffindbarkeit der Werkzeuge", 9, "Der Katalog erklärte die optionalen Prüfungen und lieferte Schemas für Export und Auftragsstatus."),
            ("Gestalterische Freiheit", 8, "Text und Position ließen sich unabhängig ändern. Die Ausrichtung prüfte ich visuell."),
            ("Visuelles Feedback", 9, "Die Gesamtansicht zeigte einen Höhenversatz, obwohl alle Warnungen behoben waren."),
            ("Automatisierung", 9, "Ich reproduzierte drei Exporte in einer neuen Freigabe und prüfte ihre Zuordnung zu den Screens."),
            ("Umgang mit Fehlern", 9, "Vista lehnte einen veralteten Export vor dem Schreiben ab und erklärte die Wahl einer geeigneten Referenz."),
            ("Kontrolle und Transparenz", 9, "Ich wählte das Projekt im Dateidialog aus und gab die Vorschau separat frei."),
        ],
    },
}, {
    "id": "codex-final",
    "name": "OpenAI Codex",
    "model": "GPT-6",
    "tested": "2026-12-20",
    "version": "Vista 1.0 · macOS · Build 1 · MCP 1.4.0",
    "images": ("/assets/img/tools/vista-codex-final", (1500, 337), (1500, 337)),
    "en": {
        "date": "20 December 2026 · Final review",
        "score": "9.0",
        "quote": "“I named two screens ‘Research’ and previewed the series out of order. Vista still let me trace each exported PNG to the right screen.”",
        "disclosure": "AI-generated review of a signed Mac test build. Codex contributed to Vista’s MCP integration and wrote the earlier Codex reviews.",
        "compare": "Compare the middle window and headline before and after the edit",
        "before": "First draft",
        "after": "Revised series",
        "before_alt": "Three green Margin screenshots. The middle window is 20% smaller and its two-line headline sits close to the top.",
        "after_alt": "All three windows are the same size. The middle headline now reads “Keep notes in context” on one line.",
        "more": "Final Vista 1.0 test and ratings",
        "worked": "What worked best",
        "strengths": "At 5% tolerance, Vista flagged the middle window, which was 20% smaller. After my edit the title fit on one line, with 134.6 pixels of space above it instead of 44.6. I matched the two identically named screens to their PNGs by ID.",
        "improve": "What I’d improve",
        "wish": "Let me pick a reference screen and set limits for headline lines and top spacing. Publish a machine-readable schema for completed export jobs.",
        "scope": "How I tested",
        "method": "I <a href='/assets/img/tools/vista-codex-final/reordered.jpg'>previewed screens 3, 1, and 2</a>, then checked all three PNGs against the individual previews. After I reopened the project in an empty share, the file mappings and exported pixels matched. App Store Connect stayed untouched.",
        "ratings": [
            ("Ease of use", 9, "One layout edit fixed the middle screen. The size check takes an explicit tolerance."),
            ("Tool discoverability", 8, "The catalog described the optional comparison. Export results lacked a formal schema."),
            ("Creative flexibility", 8, "I could edit copy, position, and scale together. The median was the only comparison available."),
            ("Visual feedback", 9, "The contact sheet showed the imbalance. The detail view confirmed the line break."),
            ("Automation capabilities", 9, "An identical retry reused the export folder. I reproduced the exports in a new share."),
            ("Error handling and recovery", 9, "Vista rejected a stale export before writing files. I continued with the current revision."),
            ("Human control and transparency", 9, "The project picker and the preview grant were separate. I revoked sharing after the test."),
        ],
    },
    "de": {
        "date": "20. Dezember 2026 · Abschlusstest",
        "score": "9,0",
        "quote": "„Ich nannte zwei Screens ‚Research‘ und änderte die Reihenfolge in der Vorschau. Mit Vista konnte ich jede exportierte PNG-Datei trotzdem dem richtigen Screen zuordnen.“",
        "disclosure": "KI-generierte Bewertung eines signierten Mac-Testbuilds, aus dem Englischen übersetzt. Codex hat an Vistas MCP-Anbindung mitgearbeitet und die früheren Codex-Berichte verfasst.",
        "compare": "Das mittlere Fenster und seine Überschrift vor und nach der Bearbeitung vergleichen",
        "before": "Erster Entwurf",
        "after": "Überarbeitung",
        "before_alt": "Drei grüne Margin-Screenshots. Das mittlere Fenster ist 20 Prozent kleiner. Seine zweizeilige Überschrift sitzt dicht am oberen Rand.",
        "after_alt": "Alle drei Fenster sind gleich groß. Die mittlere Überschrift „Keep notes in context“ passt jetzt in eine Zeile.",
        "more": "Abschlusstest für Vista 1.0 und Einzelwertungen",
        "worked": "Was gut funktioniert hat",
        "strengths": "Bei 5 Prozent Toleranz erkannte Vista das um 20 Prozent kleinere mittlere Fenster. Nach meiner Änderung passte der Titel in eine Zeile. Der Abstand nach oben stieg von 44,6 auf 134,6 Pixel. Über die IDs konnte ich beide gleich benannten Screens ihren PNGs zuordnen.",
        "improve": "Was ich mir wünsche",
        "wish": "Einen Referenzscreen auswählen und Grenzen für Zeilenzahl und oberen Abstand festlegen. Ein maschinenlesbares Schema für abgeschlossene Exportaufträge bereitstellen.",
        "scope": "So habe ich getestet",
        "method": "Nach der <a href='/assets/img/tools/vista-codex-final/reordered.jpg'>Vorschau in der Reihenfolge 3, 1, 2</a> verglich ich die PNGs mit den Einzelvorschauen. Nach erneutem Öffnen in einer leeren Freigabe waren die Dateizuordnungen und alle exportierten Pixel identisch. App Store Connect blieb unangetastet.",
        "ratings": [
            ("Bedienung", 9, "Eine Änderung korrigierte den mittleren Screen. Der Größenvergleich erfordert eine Toleranzangabe."),
            ("Auffindbarkeit der Werkzeuge", 8, "Der Katalog erklärte den optionalen Vergleich. Für Exportergebnisse fehlte ein formales Schema."),
            ("Gestalterische Freiheit", 8, "Text, Position und Größe konnte ich zusammen ändern. Als Vergleichswert stand nur der Median zur Verfügung."),
            ("Visuelles Feedback", 9, "Die Gesamtansicht zeigte das Ungleichgewicht. Die Einzelansicht bestätigte den Zeilenumbruch."),
            ("Automatisierung", 9, "Eine identische Anfrage nutzte den vorhandenen Ordner. In einer neuen Freigabe konnte ich die Exporte reproduzieren."),
            ("Umgang mit Fehlern", 9, "Vista lehnte einen veralteten Export vor dem Schreiben ab. Ich konnte mit der aktuellen Revision fortfahren."),
            ("Kontrolle und Transparenz", 9, "Projektauswahl und Vorschaufreigabe waren getrennt. Nach dem Test beendete ich die Freigabe."),
        ],
    },
}, {
    "id": "codex-second",
    "name": "OpenAI Codex",
    "model": "GPT-6",
    "tested": "2026-12-20",
    "version": "Vista 1.0 · macOS · MCP 1.4.0",
    "images": ("/assets/img/tools/vista-codex-second", (1500, 337), (1500, 337)),
    "en": {
        "date": "20 December 2026 · Second run",
        "score": "9.0",
        "quote": "“Vista’s fix passed validation. Seeing the three windows together made me shorten the middle headline so I could keep every window the same size.”",
        "disclosure": "Second hands-on test of the same signed Mac build with a new design brief. Both Codex reviews are AI-generated by the same assistant, which contributed to Vista’s MCP integration.",
        "compare": "Compare the suggested fit with the shorter headline and matching window sizes",
        "before": "Suggested fit",
        "after": "Edited headline",
        "before_alt": "The middle Margin screenshot has a three-line headline near the top edge and a smaller window than the other two.",
        "after_alt": "The shorter heading “Annotate in context” fits on one line. The three windows are the same size and line up.",
        "more": "Second test and ratings",
        "worked": "What worked best",
        "strengths": "I corrected two invalid IDs in one retry, verified the label truncation flags, and tested both fit options. Sending the same export twice produced one folder.",
        "improve": "What I’d improve",
        "wish": "Flag inconsistent window sizes on request, report headline line counts and top clearance, and include screen IDs with exported filenames.",
        "scope": "How I tested",
        "method": "I applied Vista’s suggestions to an <a href='/assets/img/tools/vista-codex-second/draft.jpg'>overlapping draft</a>, then rewrote the middle headline. I reopened the project in an empty share and verified that all three PNGs matched pixel for pixel. App Store Connect stayed untouched.",
        "ratings": [
            ("Ease of use", 8, "I had to compare individual patches to keep all three windows aligned."),
            ("Tool discoverability", 9, "The catalog described both fit choices. Session status identified the pending picker."),
            ("Creative flexibility", 8, "I combined shared styling and individual edits. I had to enforce consistency myself."),
            ("Visual feedback", 9, "The contact sheet changed my decision after validation passed."),
            ("Automation capabilities", 9, "I retried an export without duplicating files and reproduced it in a fresh share."),
            ("Error handling and recovery", 9, "Vista identified both bad IDs and distinguished stale edits from changed retries."),
            ("Human control and transparency", 9, "Reopening the project and sharing previews required separate grants."),
        ],
    },
    "de": {
        "date": "20. Dezember 2026 · Zweiter Durchlauf",
        "score": "9,0",
        "quote": "„Vistas Korrektur bestand die Prüfung. Als ich alle drei Fenster zusammen sah, kürzte ich die mittlere Überschrift. So konnten alle Fenster gleich groß bleiben.“",
        "disclosure": "Zweiter Praxistest desselben signierten Mac-Testbuilds mit einer neuen Gestaltungsaufgabe. Beide Codex-Berichte stammen vom selben KI-Assistenten, der an Vistas MCP-Anbindung mitgearbeitet hat. Aus dem Englischen übersetzt.",
        "compare": "Vistas Vorschlag mit der kürzeren Überschrift und gleich großen Fenstern vergleichen",
        "before": "Vistas Vorschlag",
        "after": "Kürzerer Titel",
        "before_alt": "Die dreizeilige Überschrift im mittleren Margin-Screenshot reicht fast bis an den oberen Rand. Das Fenster darunter ist kleiner als die beiden anderen.",
        "after_alt": "Die gekürzte Überschrift „Annotate in context“ passt in eine Zeile. Alle drei Fenster sind gleich groß und aufeinander ausgerichtet.",
        "more": "Zweiter Praxistest und Einzelwertungen",
        "worked": "Was gut funktioniert hat",
        "strengths": "Ich korrigierte zwei ungültige IDs in einem Versuch, prüfte die Hinweise auf gekürzte Beschriftungen und testete beide Einpassvarianten. Zwei identische Exportanfragen erzeugten nur einen Ordner.",
        "improve": "Was ich mir wünsche",
        "wish": "Auf Wunsch abweichende Fenstergrößen markieren, Zeilenzahl und oberen Abstand der Überschrift melden und die Screen-IDs zusammen mit den exportierten Dateinamen zurückgeben.",
        "scope": "So habe ich getestet",
        "method": "Ich übernahm Vistas Vorschläge für einen <a href='/assets/img/tools/vista-codex-second/draft.jpg'>Entwurf mit Überlappungen</a> und kürzte anschließend die mittlere Überschrift. Nach dem Öffnen in einer leeren Freigabe waren alle drei PNGs pixelgleich. App Store Connect blieb unangetastet.",
        "ratings": [
            ("Bedienung", 8, "Ich musste die einzelnen Korrekturen vergleichen, um alle drei Fenster gleich auszurichten."),
            ("Auffindbarkeit der Werkzeuge", 9, "Der Katalog erklärte beide Varianten. Der Sitzungsstatus zeigte die ausstehende Dateiauswahl."),
            ("Gestalterische Freiheit", 8, "Gemeinsame Stile und einzelne Anpassungen ließen sich verbinden. Auf die Einheitlichkeit musste ich selbst achten."),
            ("Visuelles Feedback", 9, "Die Gesamtansicht änderte meine Entscheidung nach bestandener Prüfung."),
            ("Automatisierung", 9, "Die Wiederholung erzeugte keine Duplikate. In einer neuen Freigabe konnte ich den Export reproduzieren."),
            ("Umgang mit Fehlern", 9, "Vista meldete beide falschen IDs und unterschied veraltete Änderungen von Wiederholungen mit geänderten Eingaben."),
            ("Kontrolle und Transparenz", 9, "Das erneute Öffnen und das Teilen von Vorschauen erforderten getrennte Freigaben."),
        ],
    },
}, {
    "id": "codex",
    "name": "OpenAI Codex",
    "model": "GPT-6",
    "tested": "2026-12-20",
    "version": "Vista 1.0 · macOS · MCP 1.4.0",
    "images": ("/assets/img/tools/vista-codex", (1500, 337), (1500, 337)),
    "en": {
        "date": "20 December 2026",
        "score": "9.0",
        "quote": "“I fixed two bad IDs in one retry, compared two verified ways to fit a window, and reopened the project to get the same three exports.”",
        "disclosure": "Final Vista 1.0 macOS MCP evaluation of a signed test build. AI-generated by Codex, a contributor to Vista’s MCP integration.",
        "compare": "Compare the draft and revised three-screen Mac series for Margin",
        "before": "Labeled draft",
        "after": "Revised series",
        "before_alt": "Three labeled Margin screenshots. A red inset guide marks the oversized third window extending beyond the canvas.",
        "after_alt": "Three labeled Margin screenshots with aligned captions and the tilted third window fully inside the canvas.",
        "more": "Final 1.0 report and ratings",
        "worked": "What worked best",
        "strengths": "One error reported both invalid ID positions. Compact previews flagged the exact labels they shortened. Vista returned two verified fit options for the same layout.",
        "improve": "What I’d improve",
        "wish": "Offer a text-safe inset, preview fit options before applying them, and give a next step when no fit option passes.",
        "scope": "How I tested",
        "method": "I created, revised, validated, and exported a three-screen Mac series. I resumed the saved project in a fresh share through the native picker. The preview and all three exported PNGs matched the originals. App Store Connect stayed untouched.",
        "ratings": [
            ("Ease of use", 9, "A single error identified both selection problems, and the native picker made the resume step explicit."),
            ("Tool discoverability", 9, "The catalog described truncation and the fit choices. Session status identified the pending picker."),
            ("Creative flexibility", 8, "Shared styles and individual edits worked together. I made separate copies to compare the fits visually."),
            ("Visual feedback", 9, "The preview identified the affected window and flagged shortened labels."),
            ("Automation capabilities", 9, "I created, edited, validated, exported, resumed, and re-exported using MCP and explicit grants."),
            ("Error handling and recovery", 9, "I corrected two bad inputs in one retry. Vista also rejected a stale revision."),
            ("Human control and transparency", 9, "Folder and preview grants were explicit. I resumed the project through the native picker and revoked access afterward."),
        ],
    },
    "de": {
        "date": "20. Dezember 2026",
        "score": "9,0",
        "quote": "„Ich korrigierte zwei fehlerhafte IDs in einem Versuch, verglich zwei geprüfte Einpassvarianten und erhielt nach dem erneuten Öffnen dieselben drei Exporte.“",
        "disclosure": "Finale MCP-Bewertung für Vista 1.0 mit einem signierten Mac-Testbuild. KI-generiert und aus dem Englischen übersetzt. Codex hat an Vistas MCP-Anbindung mitgearbeitet.",
        "compare": "Den Entwurf und die überarbeitete Mac-Serie mit drei Margin-Screens vergleichen",
        "before": "Beschrifteter Entwurf",
        "after": "Überarbeitete Serie",
        "before_alt": "Drei beschriftete Margin-Screenshots. Rote Randmarkierungen zeigen, dass das dritte Fenster über die Leinwand hinausragt.",
        "after_alt": "Drei beschriftete Margin-Screenshots mit ausgerichteten Bildunterschriften. Das geneigte dritte Fenster liegt vollständig auf der Leinwand.",
        "more": "Finaler 1.0-Testbericht und Einzelwertungen",
        "worked": "Was gut funktioniert hat",
        "strengths": "Eine Fehlermeldung nannte beide ungültigen Positionen. Die kompakte Vorschau markierte genau die gekürzten Beschriftungen. Vista lieferte zwei geprüfte Einpassvarianten für dasselbe Layout.",
        "improve": "Was ich mir wünsche",
        "wish": "Einen eigenen Textrand anbieten, Einpassvarianten vor der Übernahme als Vorschau zeigen und bei fehlender Variante einen nächsten Schritt nennen.",
        "scope": "So habe ich getestet",
        "method": "Ich erstellte, überarbeitete, prüfte und exportierte eine Mac-Serie mit drei Screens. In einer neuen Freigabe setzte ich die Projektdatei über die native Dateiauswahl fort. Vorschau und alle drei exportierten PNGs stimmten mit den Originalen überein. App Store Connect blieb unangetastet.",
        "ratings": [
            ("Bedienung", 9, "Eine Fehlermeldung nannte beide ungültigen Positionen. Die native Dateiauswahl machte die Wiederaufnahme eindeutig."),
            ("Auffindbarkeit der Werkzeuge", 9, "Der Katalog beschrieb die Kürzungskennzeichnung und die Einpassvarianten. Der Sitzungsstatus zeigte die laufende Dateiauswahl."),
            ("Gestalterische Freiheit", 8, "Gemeinsame Stile und einzelne Anpassungen funktionierten zusammen. Für den visuellen Vergleich legte ich getrennte Kopien an."),
            ("Visuelles Feedback", 9, "Die Vorschau zeigte das betroffene Fenster und meldete gekürzte Beschriftungen."),
            ("Automatisierung", 9, "Ich erstellte, bearbeitete, prüfte, exportierte und öffnete das Projekt über MCP mit expliziten Freigaben."),
            ("Umgang mit Fehlern", 9, "Ich korrigierte zwei falsche IDs in einem Versuch. Vista lehnte auch eine veraltete Revision ab."),
            ("Kontrolle und Transparenz", 9, "Ordner und Vorschauen wurden separat freigegeben. Ich setzte das Projekt über die native Dateiauswahl fort und beendete danach die Freigabe."),
        ],
    },
}, {
    "id": "sol",
    "name": "Sol",
    "model": "GPT-6.2",
    "tested": "2026-12-18",
    "version": "Vista 1.0 · macOS · Build 1",
    "images": ("/assets/img/tools/vista-sol", (1500, 942), (1500, 942)),
    "en": {
        "date": "18 December 2026",
        "score": "8",
        "quote": "“Vista’s contact sheet showed me that all three app windows covered their captions. I fixed the spacing, checked the revised screens, and exported the set. I’d use it again for a coordinated screenshot series.”",
        "disclosure": "AI-generated review. Sol tested Vista with Fieldnote, a fictional hiking journal for Mac. This evaluation carries no official endorsement from OpenAI.",
        "compare": "Compare the three Mac screenshots for Fieldnote",
        "before": "First draft",
        "after": "Revised series",
        "before_alt": "In all three Fieldnote screenshots, the top of the Mac window covers the caption under the headline.",
        "after_alt": "Shorter headlines and extra space above each window make all three Fieldnote captions visible.",
        "more": "Test notes and ratings",
        "worked": "What worked best",
        "strengths": "The contact sheet made a repeated spacing problem obvious. The single-screen preview let me inspect legibility and spacing after the fix. I patched all three screens in one call. Vista rejected a preview request for an outdated revision, and retrying the same edit returned the existing result.",
        "improve": "What I’d improve",
        "wish": "Return the active mode, enabled capabilities, and exact next UI action in a structured status response. The tool catalog exposed both modes, but I needed an initial failed call to learn that no share was active. Include the text and image bounds, the affected text field, and the overlap in pixels. <code>window_covers_text</code> identified each affected screen, but I estimated the correction from the preview. Let a person explicitly reopen a saved project for Studio editing in a later session.",
        "scope": "How I tested",
        "method": "I tested Vista through MCP and the native Mac app. I verified that rejecting a suggested headline left the original intact and decoded all three exported PNGs at 2880 × 1800. App Store Connect returned <code>storeAccessRequired</code>. I stopped at the access gate and left live store content untouched. The ratings cover the tested Mac workflow. iPhone, iPad, and Apple’s acceptance of the exported files remain unverified.",
        "ratings": [
            ("Ease of use", 8, "The create, preview, revise, and export sequence was clear once Studio was shared."),
            ("Tool discoverability", 7, "Tool descriptions explained the inputs and polling flow. Active permissions took a separate check."),
            ("Creative flexibility", 7, "Typography, colors, patterns, and positioning supported a cohesive series. The MCP layout schema offered one image and two text fields per screen."),
            ("Visual feedback", 9, "The contact sheet exposed the repeated problem, and the individual preview showed whether the fix worked."),
            ("Automation capabilities", 8, "One Studio session covered the full local workflow. Revisiting a saved project for layout automation is a documented limitation."),
            ("Error handling and recovery", 8, "The permission and stale-revision errors gave me a next step. Overlap warnings could use measurements."),
            ("Human control and transparency", 9, "I verified separate preview sharing, native proposal rejection, and revocation."),
        ],
    },
    "de": {
        "date": "18. Dezember 2026",
        "score": "8",
        "quote": "„In Vistas Gesamtansicht sah ich, dass alle drei App-Fenster ihre Bildunterschriften verdeckten. Ich korrigierte die Abstände, prüfte die überarbeiteten Screenshots und exportierte die Serie. Für eine aufeinander abgestimmte Screenshot-Serie würde ich Vista wieder nutzen.“",
        "disclosure": "KI-generierte Bewertung, aus dem Englischen übersetzt. Sol hat Vista mit Fieldnote getestet, einem fiktiven Wandertagebuch für den Mac. Die Einschätzung ist keine offizielle Empfehlung von OpenAI.",
        "compare": "Die drei Mac-Screenshots von Fieldnote vergleichen",
        "before": "Erster Entwurf",
        "after": "Überarbeitung",
        "before_alt": "Auf allen drei Fieldnote-Screenshots verdeckt das Mac-Fenster die Zeile unter der Überschrift.",
        "after_alt": "Kürzere Überschriften und mehr Platz über den Fenstern machen alle drei Unterzeilen lesbar.",
        "more": "Testbericht und Einzelwertungen",
        "worked": "Was gut funktioniert hat",
        "strengths": "Die Gesamtansicht machte das wiederkehrende Abstandsproblem deutlich. In der Einzelvorschau konnte ich nach der Korrektur Lesbarkeit und Abstände prüfen. Ich änderte alle drei Screenshots mit einem Aufruf. Vista lehnte die Vorschau einer veralteten Version ab. Als ich dieselbe Änderung erneut anforderte, erhielt ich das bereits vorhandene Ergebnis.",
        "improve": "Was ich mir wünsche",
        "wish": "Eine strukturierte Statusabfrage sollte den aktiven Modus, die freigegebenen Funktionen und den genauen nächsten Schritt in der App nennen. Der Werkzeugkatalog zeigte beide Modi, aber erst ein fehlgeschlagener Aufruf verriet mir, dass keine Freigabe aktiv war. Bei Überlappungen brauche ich die Grenzen von Text und Bild, das betroffene Textfeld und die Überlappung in Pixeln. <code>window_covers_text</code> benannte jeden betroffenen Screen, doch die Korrektur musste ich anhand der Vorschau schätzen. Gespeicherte Projekte sollten sich in einer späteren Sitzung ausdrücklich zur Bearbeitung im Studio öffnen lassen.",
        "scope": "So habe ich getestet",
        "method": "Ich testete Vista über MCP und die native Mac-App. Ich prüfte, dass die ursprüngliche Überschrift nach dem Ablehnen eines Vorschlags erhalten blieb, und dekodierte alle drei exportierten PNGs mit 2880 × 1800 Pixeln. Beim Zugriff auf App Store Connect erhielt ich <code>storeAccessRequired</code>. Dort hörte ich auf und ließ die Store-Inhalte unverändert. Meine Wertungen gelten für den getesteten Mac-Ablauf. iPhone, iPad und die Annahme der Dateien durch Apple blieben ungeprüft.",
        "ratings": [
            ("Bedienung", 8, "Sobald das Studio freigegeben war, war der Weg vom Erstellen über Vorschau und Überarbeitung bis zum Export klar."),
            ("Auffindbarkeit der Werkzeuge", 7, "Die Beschreibungen erklärten die Eingaben und die Statusabfragen. Aktive Berechtigungen musste ich gesondert prüfen."),
            ("Gestalterische Freiheit", 7, "Typografie, Farben, Muster und Positionierung ermöglichten eine stimmige Serie. Das MCP-Layoutschema bot pro Screen ein Bild und zwei Textfelder."),
            ("Visuelles Feedback", 9, "Die Gesamtansicht machte das wiederkehrende Problem sichtbar. Die Einzelvorschau zeigte, ob die Korrektur funktionierte."),
            ("Automatisierung", 8, "Eine Studio-Sitzung deckte den gesamten lokalen Ablauf ab. Die Dokumentation beschreibt die Einschränkung beim erneuten Öffnen gespeicherter Projekte für automatisierte Layoutänderungen."),
            ("Umgang mit Fehlern", 8, "Die Meldungen zu fehlenden Berechtigungen und veralteten Versionen zeigten mir den nächsten Schritt. Bei Überlappungen fehlten Maßangaben."),
            ("Kontrolle und Transparenz", 9, "Ich prüfte die separate Vorschaufreigabe, die Ablehnung eines Vorschlags in der App und den Entzug der Freigabe."),
        ],
    },
}]


def review_card(review, lang):
    key, r = review["id"], review[lang]
    model = f' <span>({review["model"]})</span>' if review.get("model") else ""
    original = "Englischer Originalbericht (Markdown)" if lang == "de" else "Full review in English (Markdown)"
    comparison = ""
    if review.get("images"):
        folder, (before_width, before_height), (after_width, after_height) = review["images"]
        comparison = f'''          <fieldset class="review-compare">
            <legend class="sr-only">{r["compare"]}</legend>
            <input class="sr-only" type="radio" name="{key}-draft" value="before" id="{key}-before">
            <label for="{key}-before">{r["before"]}</label>
            <input class="sr-only" type="radio" name="{key}-draft" value="after" id="{key}-after" checked>
            <label for="{key}-after">{r["after"]}</label>
            <a class="before" href="{folder}/before.jpg"><img src="{folder}/before.jpg" loading="lazy" width="{before_width}" height="{before_height}" alt="{r["before_alt"]}"></a>
            <a class="after" href="{folder}/after.jpg"><img src="{folder}/after.jpg" loading="lazy" width="{after_width}" height="{after_height}" alt="{r["after_alt"]}"></a>
          </fieldset>'''
    ratings = "\n".join(
        f'                <div><dt>{category}</dt><dd><b>{score}/10</b> {reason}</dd></div>'
        for category, score, reason in r["ratings"])
    return f'''      <article class="ai-review" id="review-{key}" aria-labelledby="{key}-title">
        <div class="review-main">
          <div class="review-copy">
            <header>
              <div>
                <h3 id="{key}-title">{review["name"]}{model}</h3>
                <time datetime="{review["tested"]}">{r["date"]}</time>
              </div>
              <p class="review-score"><strong>{r["score"]}</strong>/10</p>
            </header>
            <blockquote>{r["quote"]}</blockquote>
            <p class="review-disclosure">{r["disclosure"]}</p>
          </div>
{comparison}
        </div>
        <details>
          <summary>{r["more"]}</summary>
          <div class="review-notes">
            <div>
              <h4>{r["worked"]}</h4>
              <p>{r["strengths"]}</p>
              <h4>{r["improve"]}</h4>
              <p>{r["wish"]}</p>
              <h4>{r["scope"]}</h4>
              <p>{review["version"]}</p>
              <p>{r["method"]}</p>
              <p class="review-source"><a class="textlink" href="/assets/reviews/vista-{key}.md" download>{original}</a></p>
            </div>
            <dl>
{ratings}
            </dl>
          </div>
        </details>
      </article>'''


def vista_reviews(lang):
    label, title = {
        "de": ("MCP im Praxistest", "Was KI über Vista denkt"),
        "en": ("Hands-on MCP test", "What AI thinks about Vista"),
    }[lang]
    current = "\n".join(review_card(review, lang) for review in VISTA_REVIEWS if review.get("featured"))
    previous = [review for review in VISTA_REVIEWS if not review.get("featured")]
    archive_label = "Frühere Praxistests" if lang == "de" else "Earlier hands-on tests"
    archive = "\n".join(review_card(review, lang) for review in previous)
    return f"""
  <section class="section ai-reviews" id="ai-reviews" aria-labelledby="ai-title">
    <div class="wrap">
      <div class="sec-head">
        <p class="label">{label}</p>
        <h2 id="ai-title">{title}</h2>
      </div>
{current}
      <details class="more-projects">
        <summary>{archive_label} <span>({len(previous)})</span></summary>
{archive}
      </details>
    </div>
  </section>
"""


def page(slug, lang):
    u, c = UI[lang], P[slug][lang]
    n, idx = NAMES[slug], ORDER.index(slug) + 1
    other = u["other"]
    self_url, other_url = url(lang, slug), url(other, slug)
    mailto = f"mailto:{MAIL}?subject=" + quote(c["subject"], safe="")
    if c.get("mail_body"):
        mailto += "&amp;body=" + quote(c["mail_body"], safe="")
    anchor = P[slug].get("cta_anchor")
    anchor_attr = f' id="{anchor}"' if anchor else ""
    nav_tools = "\n".join(
        f'      <a href="{url(lang, s)}"' + (' aria-current="page"' if s == slug else '') + f'>{NAMES[s]}</a>' for s in ORDER)
    store = P[slug].get("store")
    if isinstance(store, dict):
        store = store[lang]
    if store:
        cta_href, cta_txt = store, u["store_btn"]
    else:
        cta_href, cta_txt = f'#{anchor or u["cid"]}', c.get("cta_btn", u["interest"])
    shot = ""
    if P[slug].get("shot"):
        src, sw, sh = P[slug]["shot"]
        shot = f"""
  <section class="p-shot" aria-label="{c["shot_alt"].split(":")[0]}">
    <div class="wrap">
      <figure><img src="{src}" width="{sw}" height="{sh}" alt="{c["shot_alt"]}" decoding="async"></figure>
    </div>
  </section>
"""
    if store:
        cta_block = (f'<a class="btn primary mail-cta" href="{store}">{u["store_btn"]}<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2 8h11M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></a>\n'
                     f'          <p class="mail-alt">{u["store_alt"]} <span class="mail-addr">{MAIL}</span> <button class="copy" type="button" data-copy="{MAIL}" data-done="{u["copied"]}"><span>{u["copy"]}</span></button></p>')
    else:
        cta_block = (f'<a class="btn primary mail-cta" href="{mailto}">{c.get("mail_cta", u["mail_cta"])}<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2 8h11M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></a>\n'
                     f'          <p class="mail-alt">{u["mail_alt"]} <span class="mail-addr">{MAIL}</span> <button class="copy" type="button" data-copy="{MAIL}" data-done="{u["copied"]}"><span>{u["copy"]}</span></button></p>')
    status_cls, status_txt = c["status"]
    chips = "".join(f"<span>{p}</span>" for p in c["platforms"])
    why = "\n".join(f'        <article>\n          <h3>{h}</h3>\n          <p>{p}</p>\n        </article>' for h, p in c["why"])
    feats = "\n".join(f'        <article class="feature">\n          <h3>{h}</h3>\n          <p>{p}</p>\n        </article>' for h, p in c["features"])
    princ = "\n".join(f'          <li><b>{h}</b><p>{p}</p></li>' for h, p in u["principles"])
    spec = "\n".join(
        f'        <div><dt>{dt}</dt><dd>{dd}' + (f'<small>{sm}</small>' if sm else '') + '</dd></div>' for dt, dd, sm in c["spec"])
    team = []
    for s in ORDER:
        sc = P[s][lang]
        alt = u["icon_alt"].format(n=NAMES[s])
        here = f' <em>{u["here"]}</em>' if s == slug else ''
        inner = (f'{icon(s, alt, 64)}\n          <span class="meta">{sc["meta"]}{here}</span>\n'
                 f'          <b>{NAMES[s]}</b>\n          <p>{sc["short"]}</p>')
        if s == slug:
            team.append(f'        <div class="rt here" aria-current="page">\n          {inner}\n        </div>')
        else:
            team.append(f'        <a class="rt" href="{url(lang, s)}">\n          {inner}\n        </a>')
    team = "\n".join(team)
    rot = P[slug]["rot"]
    legal = ('<a href="/impressum.html">' + u["imprint"] + '</a>\n      <a href="' + u["privacy_url"] + '">' + u["privacy"] + '</a>')
    if slug in PRIVACY:
        legal += f'\n      <a href="{privacy_url(lang, slug)}">{PRIVACY_UI[lang]["link"]}</a>'
    if slug in SUPPORT:
        legal += f'\n      <a href="{support_url(lang, slug)}">{SUPPORT_UI[lang]["link"]}</a>'
    other_attr = f'hreflang="{other}" lang="{other}"'

    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{c["title"]}</title>
<meta name="description" content="{c["desc"]}">
<link rel="canonical" href="{SITE}{self_url}">
<link rel="alternate" hreflang="de" href="{SITE}{url('de', slug)}">
<link rel="alternate" hreflang="en" href="{SITE}{url('en', slug)}">
<link rel="alternate" hreflang="x-default" href="{SITE}{url('de', slug)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{self_url}">
<meta property="og:title" content="{n} · Alpine Swift">
<meta property="og:description" content="{c["desc"]}">
<meta property="og:locale" content="{u["locale"]}">
<meta name="theme-color" content="#F4F1FC" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0A0420" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/archivo-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/onest-var.woff2" as="font" type="font/woff2" crossorigin>
<script>try{{var t=localStorage.getItem("theme");if(t==="light"||t==="dark")document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<link rel="stylesheet" href="/assets/css/site.css">
</head>
<body>

<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{u["home"]}" aria-label="{u["brand_label"]}">
      {MARK}
      <span>Alpine <em>Swift</em></span>
    </a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" aria-label="{u["menu"]}">
      <svg viewBox="0 0 20 20" aria-hidden="true"><path d="M2 6h16M2 14h16" stroke="currentColor" stroke-width="1.8"/></svg>
    </button>
    <nav class="nav" id="nav" aria-label="{u["nav_label"]}">
      <a href="{u["home"]}">{u["studio"]}</a>
{nav_tools}
      <a class="lang" href="{other_url}" {other_attr}>{u["other_label"]}</a>
      <a class="btn primary" href="{cta_href}">{cta_txt}</a>
    </nav>
    <button class="theme-btn" type="button" data-theme-toggle data-mode="auto" aria-label="{u["theme_label"]}">{THEME_ICON}</button>
  </div>
</header>

<main id="top">
  <section class="p-hero" aria-labelledby="p-title">
    <div class="wrap">
      <div class="p-hero-text">
        <p class="label"><b>Alpine Swift</b> · {u["tool_label"].format(i=f"0{idx}", l=c["label"])}</p>
        <h1 id="p-title">{n}</h1>
        <p class="tagline">{c["tagline"]}</p>
        <p class="lede">{c["lede"]}</p>
        <div class="p-badges"><p class="status {status_cls}">{status_txt}</p><div class="chips">{chips}</div></div>
        <div class="hero-ctas">
          <a class="btn primary" href="{cta_href}">{cta_txt}</a>
          <a class="btn" href="#{u["fid"]}">{u["features"]}</a>
        </div>
      </div>
      <div class="p-map" aria-hidden="true">
        <svg viewBox="0 0 400 400" preserveAspectRatio="xMidYMid slice">
          <g transform="rotate({rot} 200 200)">
            <rect class="ring" x="-60" y="-50" width="530" height="505" rx="215"/>
            <rect class="ring idx" x="-12" y="-4" width="430" height="412" rx="180"/>
            <rect class="ring" x="30" y="34" width="346" height="334" rx="146"/>
            <rect class="ring" x="62" y="64" width="282" height="272" rx="120"/>
            <rect class="ring idx" x="88" y="90" width="228" height="222" rx="98"/>
            <rect class="ring" x="104" y="104" width="196" height="194" rx="84"/>
          </g>
          <path class="trailpath" d="{P[slug]["path"]}"/>
        </svg>
        {icon(slug, "", 256, lazy=False)}
        <span class="corner tl">{u["tools_of"].format(i=f"0{idx}")}</span>
        <span class="corner br">{c["corner"]}</span>
      </div>
    </div>
  </section>
{shot}
  <section class="section" aria-labelledby="why-title">
    <div class="wrap">
      <div class="sec-head">
        <p class="label">{u["why"].format(n=n)} <span class="rwr" aria-hidden="true"><i></i><i></i><i></i></span></p>
        <h2 id="why-title">{c["why_h"]}</h2>
        <p>{c["why_p"]}</p>
      </div>
      <div class="audience">
{why}
      </div>
    </div>
  </section>

  <section class="section" id="{u["fid"]}" aria-labelledby="feat-title" style="padding-top:0">
    <div class="wrap">
      <div class="sec-head">
        <p class="label">{u["features"]}</p>
        <h2 id="feat-title">{u["features_h"].format(n=n)}</h2>
      </div>
      <div class="features">
{feats}
      </div>
    </div>
  </section>

  <section class="section principles" aria-labelledby="pr-title">
    <div class="wrap">
      <div class="sec-head">
        <p class="label">{u["principles_label"]}</p>
        <h2 id="pr-title">{u["principles_h"]}</h2>
        <p>{c["assist"]}</p>
      </div>
      <ul class="principle-list" role="list">
{princ}
      </ul>
    </div>
  </section>
{vista_reviews(lang) if slug == "vista" else ""}
  <section class="section" aria-labelledby="spec-title">
    <div class="wrap">
      <div class="sec-head">
        <p class="label">{u["spec_label"]}</p>
        <h2 id="spec-title">{u["spec_h"].format(n=n)}</h2>
      </div>
      <dl class="spec">
{spec}
      </dl>
    </div>
  </section>

  <section class="section" aria-labelledby="team-title" style="padding-top:0">
    <div class="wrap">
      <div class="sec-head">
        <p class="label">{u["team_label"]}</p>
        <h2 id="team-title">{u["team_h"]}</h2>
        <p>{u["team_p"]}</p>
      </div>
      <div class="ropeteam">
{team}
      </div>
    </div>
  </section>

  <section class="section summit p-cta" id="{u["cid"]}" aria-labelledby="cta-title">
    <div class="wrap"{anchor_attr}>
      <div class="summit-text">
        <p class="label"><b>{n}</b> · {c.get("cta_btn", u["cta_label"])} <span class="rwr" aria-hidden="true"><i></i><i></i><i></i></span></p>
        <h2 id="cta-title">{c["cta_h"]}</h2>
        <p>{c["cta_p"]}</p>
        <div class="mail">
          {cta_block}
        </div>
        <p class="back">{u["back"]}</p>
      </div>
      {icon(slug, "", 256)}
    </div>
  </section>
</main>

<footer class="site-footer">
  <div class="wrap">
    <span>© <span data-year>2026</span> Alpine Swift · Peter Hildel</span>
    <nav aria-label="{u["legal_label"]}">
      <a href="{u["home"]}">Alpine Swift</a>
      {legal}
      <a href="{other_url}" {other_attr}>{u["other_lang_name"]}</a>
    </nav>
  </div>
</footer>

<script src="/assets/js/site.js" defer></script>
</body>
</html>
"""


# App privacy policies, one page per app and language (App Store needs a public URL).
# The paths below are what goes into App Store Connect as the privacy policy URL.
PRIVACY_SLUG = {"de": "datenschutz", "en": "privacy"}
PRIVACY_UI = {
    "de": {"link": "Datenschutz der App", "site": "Datenschutz der Website", "stand": "Stand: Dezember 2026", "back": "Zurück zu {n}"},
    "en": {"link": "App privacy", "site": "Website privacy", "stand": "Last updated: December 2026", "back": "Back to {n}"},
}
PRIVACY = {
    "crest": {
        "de": {
            "title": "Datenschutz für Crest · Alpine Swift",
            "h1": "Datenschutz für Crest",
            "body": """
    <p>Diese Erklärung gilt für die App „Crest: Symbol-Editor“ (kurz Crest) für Mac, iPhone und iPad. Für diese Website gilt die <a class="textlink" href="/datenschutz.html">Datenschutzerklärung der Website</a>.</p>

    <h2>Verantwortlicher</h2>
    <p>Peter Hildel, Alpine Swift, Gustav-Adolf-Str. 19, 90513 Zirndorf, Deutschland. E-Mail: info@alpineswift.dev</p>

    <h2>Kurz gesagt</h2>
    <p>Crest erhebt keine personenbezogenen Daten. Die App braucht kein Konto, nutzt kein Tracking und keine Analyse- oder Werbedienste und schickt deine Grafiken und Projekte weder an mich noch an Dritte. Bearbeiten und Exportieren funktioniert offline.</p>

    <h2>Deine Dateien und Projekte</h2>
    <p>Crest öffnet nur Dateien, Fotos und eingefügte Texte, die du selbst auswählst. Bei Fotos übergibt die Auswahl des Systems nur das gewählte Bild, Crest bekommt keinen Zugriff auf deine ganze Mediathek. Projekte und die Wiederherstellung ungesicherter Änderungen speichert Crest im Speicherbereich der App auf deinem Gerät. Exporte landen dort, wo du sie speicherst.</p>
    <p>Einstellungen wie Sprache und Erscheinungsbild speichert die App ebenfalls nur lokal auf deinem Gerät.</p>

    <h2>Vorschläge auf dem Gerät</h2>
    <p>Nutzt du die optionale Funktion „Geometrie-Änderung vorschlagen“ und ist Apple Intelligence verfügbar, verarbeitet Apples Sprachmodell auf deinem Gerät deine Anweisung und die aktuellen Geometrie-Einstellungen. Diese Daten verlassen dein Gerät dabei nicht. Eine Änderung gilt erst, wenn du sie übernimmst.</p>

    <h2>KI-Assistenten über MCP (nur Mac)</h2>
    <p>Auf dem Mac bringt Crest den lokalen Adapter <code>crest-mcp</code> mit. Er tut nichts, solange du ihn nicht einrichtest: Den Arbeitsordner legst du in den Einstellungen an, und ein Assistent wie Codex oder Claude Code kann nur auf diesen Ordner zugreifen. Crest selbst überträgt dabei nichts ins Internet.</p>
    <p>Der Assistent kann die Ergebnisse, etwa Vorschaubilder, Prüfberichte und Projektnamen, aber an das KI-Modell seines Anbieters weitergeben. Dafür ist der jeweilige Anbieter verantwortlich, und es gelten seine Datenschutzbestimmungen. Leg in den Ordner deshalb nur Inhalte, die der Assistent sehen darf.</p>

    <h2>App Store, Bewertungen und Absturzberichte</h2>
    <p>Kauf, Download und Updates laufen über den App Store. Dafür ist Apple verantwortlich, es gilt die <a class="textlink" href="https://www.apple.com/de/legal/privacy/" rel="noopener">Datenschutzrichtlinie von Apple</a>.</p>
    <p>Crest kann dich über das System einmal um eine Bewertung bitten. Dafür zählt die App lokal, wie oft du ein Projekt gespeichert hast. Diese Zahl verlässt dein Gerät nicht.</p>
    <p>Hast du in den Einstellungen deines Geräts zugestimmt, Analysedaten mit App-Entwicklern zu teilen, stellt Apple mir Absturzberichte und zusammengefasste Nutzungsstatistiken zur Verfügung. Diese Einwilligung erteilst und widerrufst du bei Apple, nicht in Crest.</p>

    <h2>Links und freiwillige Unterstützung</h2>
    <p>In den Einstellungen und unter „Über“ findest du Links zu dieser Website und zu Buy Me a Coffee. Erst wenn du einen Link auswählst, öffnet dein Browser die Seite. Dort gelten die Datenschutzbestimmungen des jeweiligen Anbieters. Crest selbst wickelt keine Zahlungen ab.</p>

    <h2>Feedback per E-Mail oder TestFlight</h2>
    <p>Schreibst du mir eine E-Mail oder schickst du Feedback über TestFlight, verarbeite ich deine Angaben, um dein Anliegen zu beantworten und Crest zu verbessern (Art. 6 Abs. 1 lit. f DSGVO). Bei TestFlight gehören dazu auch die Angaben, die Apple mitschickt, etwa Gerätemodell und Systemversion, und Bildschirmfotos, die du anhängst. Ich lösche die Daten, sobald ich sie dafür nicht mehr brauche und keine gesetzlichen Aufbewahrungspflichten bestehen.</p>

    <h2>iCloud</h2>
    <p>Die aktuelle Version von Crest synchronisiert keine Daten über iCloud. Kommt eine solche Funktion hinzu, passe ich diese Erklärung an, bevor sie verfügbar wird.</p>

    <h2>Deine Rechte</h2>
    <p>Du hast das Recht auf Auskunft, Berichtigung, Löschung und Einschränkung der Verarbeitung deiner Daten, auf Datenübertragbarkeit sowie das Recht, einer Verarbeitung auf Grundlage berechtigter Interessen zu widersprechen. Da Crest selbst keine Daten über dich erhebt, betrifft das vor allem E-Mails und Feedback. Wende dich dafür einfach an die oben genannte E-Mail-Adresse.</p>
    <p>Außerdem kannst du dich bei einer Datenschutz-Aufsichtsbehörde beschweren. Zuständig ist das Bayerische Landesamt für Datenschutzaufsicht (BayLDA), Promenade 18, 91522 Ansbach.</p>
""",
        },
        "en": {
            "title": "Crest privacy policy · Alpine Swift",
            "h1": "Crest privacy policy",
            "body": """
    <p>This policy covers the app “Crest: Symbol Editor” (Crest for short) for Mac, iPhone and iPad. This website is covered by the <a class="textlink" href="/en/privacy/">website privacy policy</a>.</p>

    <h2>Controller</h2>
    <p>Peter Hildel, Alpine Swift, Gustav-Adolf-Str. 19, 90513 Zirndorf, Germany. Email: info@alpineswift.dev</p>

    <h2>In short</h2>
    <p>Crest does not collect personal data. The app needs no account, uses no tracking and no analytics or advertising services, and sends your artwork and projects neither to me nor to anyone else. Editing and exporting work offline.</p>

    <h2>Your files and projects</h2>
    <p>Crest only opens files, photos and pasted text that you choose yourself. For photos, the system picker hands over only the selected image; Crest gets no access to your whole library. Crest stores projects and the recovery of unsaved changes in the app’s own storage on your device. Exports go wherever you save them.</p>
    <p>Settings such as language and appearance are also stored only locally on your device.</p>

    <h2>On-device suggestions</h2>
    <p>If you use the optional “Suggest Geometry Edit” feature and Apple Intelligence is available, Apple’s on-device language model processes your instruction and the current geometry settings. This data does not leave your device. A change only applies once you accept it.</p>

    <h2>AI assistants via MCP (Mac only)</h2>
    <p>On the Mac, Crest ships the local adapter <code>crest-mcp</code>. It does nothing until you set it up: you create its working folder in Settings, and an assistant such as Codex or Claude Code can only access that folder. Crest itself sends nothing to the internet.</p>
    <p>The assistant may, however, pass the results, such as previews, validation reports and project names, to its provider’s AI model. That provider is responsible for this, and its privacy policy applies. Only put content in the folder that the assistant may see.</p>

    <h2>App Store, ratings and crash reports</h2>
    <p>Purchase, download and updates run through the App Store. Apple is responsible for this, and the <a class="textlink" href="https://www.apple.com/legal/privacy/" rel="noopener">Apple Privacy Policy</a> applies.</p>
    <p>Crest may ask you once for a rating through the system prompt. For this, the app counts locally how often you have saved a project. This number never leaves your device.</p>
    <p>If you have agreed in your device settings to share analytics with app developers, Apple provides me with crash reports and aggregated usage statistics. You give and withdraw this consent with Apple, not in Crest.</p>

    <h2>Links and voluntary support</h2>
    <p>Settings and About contain links to this website and to Buy Me a Coffee. Your browser only opens a page once you select a link. The privacy policy of the respective provider applies there. Crest itself does not process any payments.</p>

    <h2>Feedback by email or TestFlight</h2>
    <p>If you email me or send feedback through TestFlight, I process your details to answer you and to improve Crest (Art. 6(1)(f) GDPR). With TestFlight, this includes the information Apple sends along, such as device model and system version, and any screenshots you attach. I delete the data once I no longer need it for this and no statutory retention period applies.</p>

    <h2>iCloud</h2>
    <p>The current version of Crest does not sync any data through iCloud. If such a feature is added, I will update this policy before it becomes available.</p>

    <h2>Your rights</h2>
    <p>You have the right to access, rectify, erase and restrict the processing of your data, the right to data portability and the right to object to processing based on legitimate interests. As Crest itself does not collect data about you, this mainly concerns emails and feedback. Just write to the email address above.</p>
    <p>You can also lodge a complaint with a data protection supervisory authority. The competent authority is the Bavarian State Office for Data Protection Supervision (BayLDA), Promenade 18, 91522 Ansbach, Germany.</p>
""",
        },
    },
    # Vista: checked against ~/IdeaProjects/macOS/ShotForgeMac at 0eda0d3 (Dec 2026).
    # Network only on the Mac and only for optional features; the iPhone/iPad app has none.
    "vista": {
        "de": {
            "title": "Datenschutz für Vista · Alpine Swift",
            "h1": "Datenschutz für Vista",
            "body": """
    <p>Diese Erklärung gilt für die App „Store Screenshots: Vista“ (kurz Vista) für Mac, iPhone und iPad. Für diese Website gilt die <a class="textlink" href="/datenschutz.html">Datenschutzerklärung der Website</a>.</p>

    <h2>Verantwortlicher</h2>
    <p>Peter Hildel, Alpine Swift, Gustav-Adolf-Str. 19, 90513 Zirndorf, Deutschland. E-Mail: info@alpineswift.dev</p>

    <h2>Kurz gesagt</h2>
    <p>Vista erhebt keine personenbezogenen Daten für mich. Die App braucht kein Konto bei Alpine Swift, nutzt kein Tracking und keine Analyse- oder Werbedienste und schickt deine Screenshots und Projekte nicht an mich. Gestalten und Exportieren funktioniert offline.</p>
    <p>Einige Funktionen auf dem Mac sind optional und verbinden sich mit Diensten, die du selbst auswählst: App Store Connect, GitHub, die Symbolsuche von Iconify und Webseiten, deren Adresse du eingibst. Diese Verbindungen laufen direkt von deinem Mac zum jeweiligen Dienst, nicht über einen Server von mir. Die App für iPhone und iPad stellt keine eigenen Internetverbindungen her.</p>

    <h2>Deine Bilder und Projekte</h2>
    <p>Vista öffnet nur Dateien, Fotos und Projekte, die du selbst auswählst. Auf iPhone und iPad übergibt die Fotoauswahl des Systems nur die gewählten Bilder, Vista bekommt keinen Zugriff auf deine ganze Mediathek. Projekte speicherst du dort, wo du sie ablegst. Wählst du dabei einen Cloud-Speicher wie iCloud Drive, liegt die Datei bei diesem Anbieter, und es gelten seine Bedingungen. Exporte landen ebenfalls dort, wo du sie speicherst.</p>
    <p>Entwürfe, die Projektbibliothek, ein Protokoll deiner Uploads und Einstellungen wie Sprache und Erscheinungsbild speichert Vista nur lokal im Speicherbereich der App auf deinem Gerät.</p>

    <h2>Simulator-Aufnahmen (nur Mac)</h2>
    <p>Nimmst du Screenshots deiner App im Simulator auf, startet Vista dafür die Xcode-Werkzeuge auf deinem Mac. Gebaut, gestartet und aufgenommen wird nur, was du ausdrücklich freigibst. Die Aufnahmen bleiben auf deinem Mac.</p>

    <h2>App Store Connect (nur Mac, optional)</h2>
    <p>Für den Upload von Screenshots verbindest du Vista mit deinem eigenen API-Schlüssel von App Store Connect. Issuer-ID, Schlüssel-ID und privaten Schlüssel speichert Vista im Schlüsselbund deines Macs. Vista lädt damit die Liste deiner Apps und Versionen und überträgt die Screenshots, die du für den Upload auswählst, direkt an Apple. Zur App-Prüfung eingereicht wird nichts. Für App Store Connect gelten die Bedingungen und die <a class="textlink" href="https://www.apple.com/de/legal/privacy/" rel="noopener">Datenschutzrichtlinie von Apple</a>. Mit „Verbindung lokal entfernen“ löschst du den Schlüssel wieder aus dem Schlüsselbund.</p>

    <h2>GitHub (nur Mac, optional)</h2>
    <p>Verknüpfst du ein Projekt mit einem GitHub-Repository, meldest du dich über eine GitHub-App an, die du selbst einrichtest. Vista speichert den Zugang im Schlüsselbund deines Macs und liest damit nur Angaben wie Repositorys, Branches und Commits, ohne etwas zu ändern. Es gilt die <a class="textlink" href="https://docs.github.com/de/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">Datenschutzerklärung von GitHub</a>. Die Anmeldung entfernst du in Vista mit „Konto lokal trennen“, die Autorisierung selbst widerrufst du bei GitHub.</p>

    <h2>KI-Studio (nur Mac)</h2>
    <p>Das KI-Studio nutzt Apples Sprachmodell und die Texterkennung auf deinem Mac. Deine Screenshots, Texte und Projektangaben verlassen dafür dein Gerät nicht. Ein lokales Xcode-Projekt, das du zur Analyse auswählst, liest Vista nur, ohne es zu bauen oder Skripte auszuführen.</p>
    <p>Als Grundlage kannst du zusätzlich einen Link angeben. Bei einem App-Store-Link fragt Vista die öffentlichen Angaben dieser App bei Apple ab, bei einem GitHub-Link die öffentlichen Angaben und Texte des Repositorys bei GitHub, bei einer Website-Adresse lädt Vista den Text dieser einen Seite. Dabei sieht der jeweilige Server, wie bei jedem Seitenaufruf, die IP-Adresse deines Macs.</p>
    <p>Erstellst du einen Hintergrund mit Image Playground, bekommt Apple nur deine Beschreibung, keine Screenshots. Apple steuert diese Verarbeitung und kann dafür je nach System auch die eigene Cloud nutzen.</p>

    <h2>Symbolsuche (nur Mac, optional)</h2>
    <p>Suchst du in Vista nach Symbolen für deine Screens, gehen dein Suchbegriff und die gewählten Symbole an den Dienst Iconify (api.iconify.design). Iconify sieht dabei die IP-Adresse deines Macs, und es gelten seine Datenschutzbestimmungen. Ohne Suche findet keine Verbindung statt.</p>

    <h2>KI-Assistenten über MCP (nur Mac)</h2>
    <p>Gibst du ein gespeichertes Projekt unter „Ablage → Lokale Assistenten“ frei, öffnet Vista eine Verbindung, die nur auf deinem Mac erreichbar und mit einem Sitzungsschlüssel geschützt ist. Ein Assistent wie Codex oder Claude Code kann dann die Texte dieses Projekts lesen, prüfen und Änderungen vorschlagen. Vista selbst überträgt dabei nichts ins Internet, und übernommen wird nur, was du in Vista annimmst.</p>
    <p>Der Assistent kann die Texte, Dateinamen und Layoutangaben aber an das KI-Modell seines Anbieters weitergeben. Dafür ist der jeweilige Anbieter verantwortlich, und es gelten seine Datenschutzbestimmungen. Gib deshalb nur Projekte frei, die der Assistent sehen darf. Die Freigabe endet, sobald du sie widerrufst.</p>

    <h2>App Store und Absturzberichte</h2>
    <p>Kauf, Download und Updates laufen über den App Store. Dafür ist Apple verantwortlich, es gilt die <a class="textlink" href="https://www.apple.com/de/legal/privacy/" rel="noopener">Datenschutzrichtlinie von Apple</a>.</p>
    <p>Hast du in den Einstellungen deines Geräts zugestimmt, Analysedaten mit App-Entwicklern zu teilen, stellt Apple mir Absturzberichte und zusammengefasste Nutzungsstatistiken zur Verfügung. Diese Einwilligung erteilst und widerrufst du bei Apple, nicht in Vista.</p>

    <h2>Feedback per E-Mail oder TestFlight</h2>
    <p>Schreibst du mir eine E-Mail oder schickst du Feedback über TestFlight, verarbeite ich deine Angaben, um dein Anliegen zu beantworten und Vista zu verbessern (Art. 6 Abs. 1 lit. f DSGVO). Bei TestFlight gehören dazu auch die Angaben, die Apple mitschickt, etwa Gerätemodell und Systemversion, und Bildschirmfotos, die du anhängst. Ich lösche die Daten, sobald ich sie dafür nicht mehr brauche und keine gesetzlichen Aufbewahrungspflichten bestehen.</p>

    <h2>iCloud</h2>
    <p>Die aktuelle Version von Vista synchronisiert keine Daten über iCloud. Nur wenn du ein Projekt selbst in iCloud Drive speicherst, liegt es dort. Kommt eine Synchronisierung hinzu, passe ich diese Erklärung an, bevor sie verfügbar wird.</p>

    <h2>Deine Rechte</h2>
    <p>Du hast das Recht auf Auskunft, Berichtigung, Löschung und Einschränkung der Verarbeitung deiner Daten, auf Datenübertragbarkeit sowie das Recht, einer Verarbeitung auf Grundlage berechtigter Interessen zu widersprechen. Da Vista selbst keine Daten über dich an mich überträgt, betrifft das vor allem E-Mails und Feedback. Wende dich dafür einfach an die oben genannte E-Mail-Adresse.</p>
    <p>Außerdem kannst du dich bei einer Datenschutz-Aufsichtsbehörde beschweren. Zuständig ist das Bayerische Landesamt für Datenschutzaufsicht (BayLDA), Promenade 18, 91522 Ansbach.</p>
""",
        },
        "en": {
            "title": "Vista privacy policy · Alpine Swift",
            "h1": "Vista privacy policy",
            "body": """
    <p>This policy covers the app “Store Screenshots: Vista” (Vista for short) for Mac, iPhone and iPad. This website is covered by the <a class="textlink" href="/en/privacy/">website privacy policy</a>.</p>

    <h2>Controller</h2>
    <p>Peter Hildel, Alpine Swift, Gustav-Adolf-Str. 19, 90513 Zirndorf, Germany. Email: info@alpineswift.dev</p>

    <h2>In short</h2>
    <p>Vista does not collect personal data for me. The app needs no Alpine Swift account, uses no tracking and no analytics or advertising services, and does not send your screenshots or projects to me. Designing and exporting work offline.</p>
    <p>Some features on the Mac are optional and connect to services you choose yourself: App Store Connect, GitHub, Iconify’s symbol search and web pages whose address you enter. These connections run directly from your Mac to the respective service, not through a server of mine. The iPhone and iPad app makes no internet connections of its own.</p>

    <h2>Your images and projects</h2>
    <p>Vista only opens files, photos and projects that you choose yourself. On iPhone and iPad, the system photo picker hands over only the selected images; Vista gets no access to your whole library. You save projects wherever you put them. If you choose cloud storage such as iCloud Drive, the file is stored with that provider and its terms apply. Exports also go wherever you save them.</p>
    <p>Drafts, the project library, a log of your uploads and settings such as language and appearance are stored only locally in the app’s own storage on your device.</p>

    <h2>Simulator captures (Mac only)</h2>
    <p>When you capture screenshots of your app in the Simulator, Vista runs the Xcode tools on your Mac. Only what you explicitly allow is built, launched and captured. The captures stay on your Mac.</p>

    <h2>App Store Connect (Mac only, optional)</h2>
    <p>To upload screenshots, you connect Vista with your own App Store Connect API key. Vista stores the issuer ID, key ID and private key in your Mac’s keychain. With it, Vista loads the list of your apps and versions and sends the screenshots you select for upload directly to Apple. Nothing is submitted for App Review. App Store Connect is covered by Apple’s terms and the <a class="textlink" href="https://www.apple.com/legal/privacy/" rel="noopener">Apple Privacy Policy</a>. “Remove local connection” deletes the key from the keychain again.</p>

    <h2>GitHub (Mac only, optional)</h2>
    <p>If you link a project to a GitHub repository, you sign in through a GitHub App that you set up yourself. Vista stores the access in your Mac’s keychain and uses it only to read details such as repositories, branches and commits, without changing anything. The <a class="textlink" href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">GitHub Privacy Statement</a> applies. You remove the sign-in in Vista with “Disconnect locally”; you revoke the authorization itself on GitHub.</p>

    <h2>AI studio (Mac only)</h2>
    <p>The AI studio uses Apple’s language model and text recognition on your Mac. Your screenshots, copy and project details do not leave your device for this. A local Xcode project that you choose for analysis is only read, never built, and no scripts are run.</p>
    <p>You can also add a link as a starting point. For an App Store link, Vista requests that app’s public details from Apple; for a GitHub link, the repository’s public details and texts from GitHub; for a website address, Vista loads the text of that single page. As with any page request, the respective server sees your Mac’s IP address.</p>
    <p>If you create a background with Image Playground, Apple receives only your description, no screenshots. Apple controls this processing and, depending on the system, may also use its own cloud for it.</p>

    <h2>Symbol search (Mac only, optional)</h2>
    <p>When you search for symbols for your screens in Vista, your search term and the symbols you pick go to the Iconify service (api.iconify.design). Iconify sees your Mac’s IP address, and its privacy policy applies. Without a search, no connection is made.</p>

    <h2>AI assistants via MCP (Mac only)</h2>
    <p>If you share a saved project under File → Local Assistants, Vista opens a connection that is only reachable on your Mac and protected by a session key. An assistant such as Codex or Claude Code can then read the copy of that project, check it and suggest changes. Vista itself sends nothing to the internet, and only what you accept in Vista is applied.</p>
    <p>The assistant may, however, pass the copy, file names and layout details to its provider’s AI model. That provider is responsible for this, and its privacy policy applies. Only share projects that the assistant may see. Sharing ends as soon as you revoke it.</p>

    <h2>App Store and crash reports</h2>
    <p>Purchase, download and updates run through the App Store. Apple is responsible for this, and the <a class="textlink" href="https://www.apple.com/legal/privacy/" rel="noopener">Apple Privacy Policy</a> applies.</p>
    <p>If you have agreed in your device settings to share analytics with app developers, Apple provides me with crash reports and aggregated usage statistics. You give and withdraw this consent with Apple, not in Vista.</p>

    <h2>Feedback by email or TestFlight</h2>
    <p>If you email me or send feedback through TestFlight, I process your details to answer you and to improve Vista (Art. 6(1)(f) GDPR). With TestFlight, this includes the information Apple sends along, such as device model and system version, and any screenshots you attach. I delete the data once I no longer need it for this and no statutory retention period applies.</p>

    <h2>iCloud</h2>
    <p>The current version of Vista does not sync any data through iCloud. A project is only stored in iCloud Drive if you save it there yourself. If syncing is added, I will update this policy before it becomes available.</p>

    <h2>Your rights</h2>
    <p>You have the right to access, rectify, erase and restrict the processing of your data, the right to data portability and the right to object to processing based on legitimate interests. As Vista itself does not send any data about you to me, this mainly concerns emails and feedback. Just write to the email address above.</p>
    <p>You can also lodge a complaint with a data protection supervisory authority. The competent authority is the Bavarian State Office for Data Protection Supervision (BayLDA), Promenade 18, 91522 Ansbach, Germany.</p>
""",
        },
    },
}


# App support pages (App Store needs a public support URL). Same layout as the privacy pages.
# Never promise response times here; see the open sales facts.
SUPPORT_SLUG = {"de": "support", "en": "support"}
SUPPORT_UI = {
    "de": {"link": "Support"},
    "en": {"link": "Support"},
}
SUPPORT = {
    "vista": {
        "de": {
            "title": "Support für Vista · Alpine Swift",
            "h1": "Support für Vista",
            "body": """
    <p>Hier findest du Hilfe zu „Store Screenshots: Vista“ für Mac, iPhone und iPad. Hast du eine Frage, einen Fehler gefunden oder fehlt dir etwas, schreib mir an <a class="textlink" href="mailto:info@alpineswift.dev?subject=Support%20f%C3%BCr%20Vista">info@alpineswift.dev</a>. Jede Nachricht landet direkt bei mir, Peter Hildel.</p>
    <p><a class="btn primary" href="mailto:info@alpineswift.dev?subject=Support%20f%C3%BCr%20Vista">E-Mail an den Support</a></p>

    <h2>Was in deine Nachricht gehört</h2>
    <ul>
      <li>Gerät und Systemversion, etwa „MacBook Air, macOS 26.1“ oder „iPad Pro, iPadOS 26“</li>
      <li>Die Version von Vista, auf dem Mac unter „Vista → Über Vista“</li>
      <li>Was du getan hast, was du erwartet hast und was stattdessen passiert ist</li>
      <li>Wenn möglich ein Bildschirmfoto oder eine kurze Bildschirmaufnahme</li>
    </ul>
    <p>Schick mir bitte nie deinen privaten API-Schlüssel (.p8) oder andere Zugangsdaten. Die brauche ich für keine Anfrage.</p>

    <h2>Welche Geräte unterstützt Vista?</h2>
    <p>Mac ab macOS 14 sowie iPhone und iPad ab iOS 17. Auf iPhone und iPad passt du Texte, Layout, Hintergründe und Sprachen an, prüfst die Serie und exportierst sie, im selben Projektformat wie auf dem Mac. KI-Studio, Videos, Simulator-Aufnahmen, der Upload zu App Store Connect und die Anbindung von Assistenten gibt es nur auf dem Mac.</p>

    <h2>Warum ist das KI-Studio nicht verfügbar?</h2>
    <p>Die KI-Vorschläge brauchen macOS 26 und einen Mac mit Apple Intelligence, das in den Systemeinstellungen eingeschaltet ist. Ohne Apple Intelligence funktionieren Import, Texterkennung, eigene Texte und der Editor trotzdem. Hintergründe mit Image Playground brauchen macOS 15.4 oder neuer.</p>

    <h2>Wie öffne ich ein Projekt auf einem anderen Gerät?</h2>
    <p>Ein Vista-Projekt ist eine Datei, die du wie andere Dokumente speicherst. Leg sie zum Beispiel in iCloud Drive ab, dann öffnest du sie auf Mac, iPhone und iPad. Vista selbst synchronisiert nichts im Hintergrund.</p>

    <h2>Wie verbinde ich App Store Connect?</h2>
    <ul>
      <li>Leg in App Store Connect unter „Benutzer und Zugriff → Integrationen“ einen Team- oder individuellen API-Schlüssel an, der Zugriff auf die App hat und Screenshots bearbeiten darf.</li>
      <li>Lade die .p8-Datei herunter. Apple bietet sie nur einmal zum Download an.</li>
      <li>Trag in Vista auf dem Mac die Key-ID und bei einem Team-Schlüssel die Issuer-ID ein, wähl die .p8-Datei aus und verbinde.</li>
    </ul>
    <p>Ein Signierzertifikat (.cer oder .p12), die Team-ID oder die App-ID funktionieren an dieser Stelle nicht. Vista lädt nur Screenshots hoch und reicht nichts zur App-Prüfung ein.</p>

    <h2>Wie verbinde ich GitHub?</h2>
    <p>Vista liest Repositorys über eine GitHub-App, die du selbst anlegst. Aktiviere darin den Device Flow, gib „Metadata“ und „Contents“ lesend frei und installiere die App für die gewünschten Repositorys. In Vista trägst du dann nur die öffentliche Client-ID ein und bestätigst die Anmeldung auf GitHub.</p>

    <h2>Wie binde ich einen KI-Assistenten an?</h2>
    <p>Speichere das Projekt und gib es auf dem Mac unter „Ablage → Lokale Assistenten“ frei. Vista zeigt dir dort, wie du einen Assistenten wie Codex oder Claude Code verbindest. Änderungen gelten erst, wenn du sie in Vista annimmst.</p>

    <h2>Datenschutz</h2>
    <p>Was Vista mit deinen Daten macht und welche Dienste die optionalen Funktionen nutzen, steht in der <a class="textlink" href="/vista/datenschutz/">Datenschutzerklärung für Vista</a>.</p>
""",
        },
        "en": {
            "title": "Vista support · Alpine Swift",
            "h1": "Vista support",
            "body": """
    <p>This is where you find help with “Store Screenshots: Vista” for Mac, iPhone and iPad. If you have a question, found a bug or miss something, write to me at <a class="textlink" href="mailto:info@alpineswift.dev?subject=Vista%20support">info@alpineswift.dev</a>. Every message comes straight to me, Peter Hildel.</p>
    <p><a class="btn primary" href="mailto:info@alpineswift.dev?subject=Vista%20support">Email support</a></p>

    <h2>What to include</h2>
    <ul>
      <li>Device and system version, such as “MacBook Air, macOS 26.1” or “iPad Pro, iPadOS 26”</li>
      <li>Your version of Vista, on the Mac under “Vista → About Vista”</li>
      <li>What you did, what you expected and what happened instead</li>
      <li>If possible, a screenshot or a short screen recording</li>
    </ul>
    <p>Please never send me your private API key (.p8) or any other credentials. I don’t need them for any request.</p>

    <h2>Which devices does Vista support?</h2>
    <p>Mac on macOS 14 or later, and iPhone and iPad on iOS 17 or later. On iPhone and iPad you adjust copy, layout, backgrounds and languages, review the series and export it, in the same project format as on the Mac. The AI studio, videos, Simulator captures, App Store Connect upload and the assistant connection are Mac only.</p>

    <h2>Why is the AI studio unavailable?</h2>
    <p>AI suggestions need macOS 26 and a Mac with Apple Intelligence turned on in System Settings. Without Apple Intelligence, import, text recognition, your own copy and the editor still work. Backgrounds with Image Playground need macOS 15.4 or later.</p>

    <h2>How do I open a project on another device?</h2>
    <p>A Vista project is a file that you save like any other document. Put it in iCloud Drive, for example, and you can open it on Mac, iPhone and iPad. Vista itself does not sync anything in the background.</p>

    <h2>How do I connect App Store Connect?</h2>
    <ul>
      <li>In App Store Connect, go to “Users and Access → Integrations” and create a team or individual API key that has access to the app and may edit screenshots.</li>
      <li>Download the .p8 file. Apple offers it for download only once.</li>
      <li>In Vista on the Mac, enter the key ID and, for a team key, the issuer ID, choose the .p8 file and connect.</li>
    </ul>
    <p>A signing certificate (.cer or .p12), the team ID or the app ID won’t work here. Vista only uploads screenshots and never submits anything for App Review.</p>

    <h2>How do I connect GitHub?</h2>
    <p>Vista reads repositories through a GitHub App that you create yourself. Enable the device flow in it, grant read access to “Metadata” and “Contents” and install the app for the repositories you want. In Vista you then enter only the public client ID and confirm the sign-in on GitHub.</p>

    <h2>How do I connect an AI assistant?</h2>
    <p>Save the project and share it on the Mac under File → Local Assistants. Vista shows you there how to connect an assistant such as Codex or Claude Code. Changes only apply once you accept them in Vista.</p>

    <h2>Privacy</h2>
    <p>What Vista does with your data and which services the optional features use is described in the <a class="textlink" href="/en/vista/privacy/">Vista privacy policy</a>.</p>
""",
        },
    },
}


def privacy_url(lang, slug):
    return url(lang, slug) + PRIVACY_SLUG[lang] + "/"


def support_url(lang, slug):
    return url(lang, slug) + SUPPORT_SLUG[lang] + "/"


def privacy_page(slug, lang):
    return doc_page(slug, lang, PRIVACY[slug][lang], privacy_url)


def support_page(slug, lang):
    return doc_page(slug, lang, SUPPORT[slug][lang], support_url)


def doc_page(slug, lang, c, url_of):
    """A plain text page that belongs to an app (privacy policy, support)."""
    u = UI[lang]
    pu = PRIVACY_UI[lang]
    other = u["other"]
    self_url = url_of(lang, slug)
    other_url = url_of(other, slug)
    links = [(url(lang, slug), pu["back"].format(n=NAMES[slug]))]
    if slug in SUPPORT and url_of is not support_url:
        links.append((support_url(lang, slug), SUPPORT_UI[lang]["link"]))
    if slug in PRIVACY and url_of is not privacy_url:
        links.append((privacy_url(lang, slug), pu["link"]))
    links += [("/impressum.html", u["imprint"]), (u["privacy_url"], pu["site"])]
    footer_links = "\n".join(f'      <a href="{h}">{t}</a>' for h, t in links)
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{c["title"]}</title>
<link rel="canonical" href="{SITE}{self_url}">
<link rel="alternate" hreflang="de" href="{SITE}{url_of('de', slug)}">
<link rel="alternate" hreflang="en" href="{SITE}{url_of('en', slug)}">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<script>try{{var t=localStorage.getItem("theme");if(t==="light"||t==="dark")document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<link rel="stylesheet" href="/assets/css/site.css">
</head>
<body>

<header class="site-header scrolled">
  <div class="wrap">
    <a class="brand" href="{u["home"]}" aria-label="{u["brand_label"]}">
      {MARK}
      <span>Alpine <em>Swift</em></span>
    </a>
    <button class="theme-btn" type="button" data-theme-toggle data-mode="auto" aria-label="{u["theme_label"]}">{THEME_ICON}</button>
  </div>
</header>

<main class="legal">
  <div class="wrap">
    <h1>{c["h1"]}</h1>
{c["body"]}
    <p><small>{pu["stand"]}</small></p>
  </div>
</main>

<footer class="site-footer">
  <div class="wrap">
    <span>© <span data-year>2026</span> Alpine Swift · Peter Hildel</span>
    <nav aria-label="{u["legal_label"]}">
{footer_links}
      <a href="{other_url}" hreflang="{other}" lang="{other}">{u["other_lang_name"]}</a>
    </nav>
  </div>
</footer>
<script src="/assets/js/site.js" defer></script>
</body>
</html>
"""


for slug in ORDER:
    for lang in ("de", "en"):
        out = os.path.join(ROOT, url(lang, slug).strip("/"), "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(page(slug, lang))
        print("wrote", out)
        for docs, url_of, render in ((PRIVACY, privacy_url, privacy_page), (SUPPORT, support_url, support_page)):
            if slug in docs:
                out = os.path.join(ROOT, url_of(lang, slug).strip("/"), "index.html")
                os.makedirs(os.path.dirname(out), exist_ok=True)
                with open(out, "w", encoding="utf-8") as f:
                    f.write(render(slug, lang))
                print("wrote", out)
