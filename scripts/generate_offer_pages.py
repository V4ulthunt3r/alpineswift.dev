#!/usr/bin/env python3
"""Writes the static offer pages (new app, take over an app, app care) in DE and EN.
Usage: python3 scripts/generate_offer_pages.py .   (run from the repo root, then commit the HTML)
The output is plain HTML; the site itself has no build step.
Rule for the copy: no prices, response times or promises that are not already stated on the home page."""
import json, os, sys
from urllib.parse import quote

ROOT = sys.argv[1]
SITE = "https://alpineswift.dev"
MAIL = "info@alpineswift.dev"
ORDER = ["neu", "uebernahme", "betreuung"]
SLUGS = {
    "de": {"neu": "app-entwickeln-lassen", "uebernahme": "app-uebernehmen", "betreuung": "app-betreuung"},
    "en": {"neu": "app-development", "uebernahme": "app-takeover", "betreuung": "app-maintenance"},
}
NUM = {"neu": "01", "uebernahme": "02", "betreuung": "03"}
ROT = {"neu": 0, "uebernahme": 24, "betreuung": -18}
PATH = {
    "neu": "M30 370 C110 330 140 270 190 230 S300 150 370 40",
    "uebernahme": "M20 250 C90 300 150 300 200 250 S300 120 380 140",
    "betreuung": "M40 40 C120 90 150 170 200 200 S290 330 370 370",
}


def url(lang, key):
    return ("/en" if lang == "en" else "") + f"/{SLUGS[lang][key]}/"


UI = {
    "de": {
        "home": "/", "other": "en", "other_label": "EN", "other_lang_name": "English", "locale": "de_DE",
        "studio": "Studio", "cta": "Projekt anfragen", "menu": "Menü", "nav_label": "Hauptnavigation",
        "brand_label": "Alpine Swift, zur Startseite", "theme_label": "Farbschema: Automatisch (System). Wechseln",
        "service": "Leistung", "of": "Leistung {i} / 03",
        "steps_label": "Ablauf", "get_label": "Leistungsumfang", "proof_label": "Aus der Praxis",
        "faq_label": "Häufige Fragen", "faq_h": "Gut zu wissen.",
        "more_label": "Weitere Einstiege", "more_h": "Andere Ausgangslage?", "here": "Du bist hier",
        "copy": "Kopieren", "copied": "Kopiert", "contact": "Kontakt",
        "mail_cta": "Anfrage per Mail starten", "mail_alt": "oder direkt an",
        "trust_label": "Worauf du dich verlassen kannst",
        "trust": ["Ein fester Ansprechpartner", "Anforderungen und Entscheidungen festgehalten", "Dein Developer-Account, deine Einnahmen", "Code-Übergabe und Nutzungsrechte im Angebot geregelt"],
        "hint": "Der Button öffnet eine Mail mit drei kurzen Fragen. Ein paar Sätze reichen.",
        "back": "Lieber erst die Arbeit sehen? <a href=\"/#projekte\">Zu den Projekten</a>",
        "proof_link": "/#projekte", "proof_more": "Ansehen",
        "legal_label": "Rechtliches", "imprint": "Impressum", "privacy": "Datenschutz", "privacy_url": "/datenschutz.html",
        "greeting": "Hallo Peter,", "bye": "Viele Grüße",
    },
    "en": {
        "home": "/en/", "other": "de", "other_label": "DE", "other_lang_name": "Deutsch", "locale": "en_US",
        "studio": "Studio", "cta": "Start a project", "menu": "Menu", "nav_label": "Main navigation",
        "brand_label": "Alpine Swift, to the home page", "theme_label": "Colour scheme: Automatic (system). Change",
        "service": "Service", "of": "Service {i} / 03",
        "steps_label": "Process", "get_label": "What's included", "proof_label": "In practice",
        "faq_label": "Frequently asked questions", "faq_h": "Good to know.",
        "more_label": "Other ways in", "more_h": "Different starting point?", "here": "You are here",
        "copy": "Copy", "copied": "Copied", "contact": "Contact",
        "mail_cta": "Start an email enquiry", "mail_alt": "or write directly to",
        "trust_label": "What you can count on",
        "trust": ["One fixed point of contact", "Requirements and decisions written down", "Your developer account, your revenue", "Code handover and usage rights set out in the proposal"],
        "hint": "The button opens an email with three short questions. A few sentences are enough.",
        "back": "Want to see the work first? <a href=\"/en/#projects\">See projects</a>",
        "proof_link": "/en/#projects", "proof_more": "View",
        "legal_label": "Legal", "imprint": "Imprint", "privacy": "Privacy", "privacy_url": "/en/privacy/",
        "greeting": "Hi Peter,", "bye": "Best regards",
    },
}

CARE_DE = '<a href="/app-betreuung/">Mehr zur Betreuung</a>'
CARE_EN = '<a href="/en/app-maintenance/">More about ongoing care</a>'
TAKE_DE = '<a href="/app-uebernehmen/">App übernehmen</a>'
TAKE_EN = '<a href="/en/app-takeover/">Take over an app</a>'
OWN_DE = ("Wem gehören App, Code und Store-Account?",
          "Veröffentlicht wird über deinen eigenen Developer-Account. Du bleibst Eigentümer deiner App und aller Einnahmen. Code-Übergabe, Zugänge und Nutzungsrechte halten wir im Angebot fest.")
OWN_EN = ("Who owns the app, the code and the store account?",
          "The app is published through your own developer account. You remain the owner of your app and all its revenue. Code handover, access and usage rights are set out in the proposal.")

P = {
"neu": {
 "de": {
  "nav": "Neue App", "short": "Eine neue App für iPhone, iPad oder Mac, von der Idee bis in den Store.", "corner": "Neubau",
  "title": "App entwickeln lassen · iPhone, iPad & Mac · Alpine Swift",
  "desc": "Native App für iPhone, iPad oder Mac entwickeln lassen: Konzept, Entwicklung und Launch im App Store aus einer Hand. Persönlich betreut von Peter Hildel, Zirndorf bei Nürnberg.",
  "service_type": "App-Entwicklung",
  "h1": "App entwickeln lassen.",
  "tagline": "Von der Idee bis in den Store. <em>Mit einem festen Ansprechpartner.</em>",
  "lede": "Du hast eine Idee oder einen konkreten Bedarf im Unternehmen und suchst jemanden, der daraus eine native App für iPhone, iPad oder Mac macht. Ich begleite dich vom ersten Gespräch bis zur Veröffentlichung und auf Wunsch darüber hinaus.",
  "chips": ["iPhone", "iPad", "Mac", "Swift &amp; SwiftUI"],
  "who_label": "Für wen", "who_h": "Für wen das passt.",
  "who": [
   ("Gründer &amp; Startups", "Du willst eine Idee testen, ohne gleich alles zu bauen. Wir grenzen die erste Version so ein, dass sie in den Store kommt und echte Rückmeldungen bringt."),
   ("Unternehmen &amp; Teams", "Eine App für deine Kunden, für interne Abläufe oder den Außendienst. Mit festgehaltenen Anforderungen und nachvollziehbaren Entscheidungen."),
   ("Ohne Vorwissen", "Du brauchst kein Pflichtenheft und keine Technikkenntnisse. Ein paar Sätze zur Idee reichen für das erste Gespräch."),
  ],
  "steps_h": "So läuft es ab.",
  "steps": [
   ("Erstgespräch", "Start", "Ziel, Zielgruppe und Rahmen klären.", "Worum geht es, für wen ist die App, welcher Zeitrahmen ist realistisch? Danach weißt du, ob und wie wir zusammenpassen."),
   ("Konzept &amp; Prototyp", "Etappe 1", "Aus der Idee wird ein klarer Plan.", "Kernfunktionen und Umfang der ersten Version stehen fest. Ein klickbarer Prototyp macht die App greifbar, bevor programmiert wird. Für den vereinbarten Umfang bekommst du eine Aufwandsschätzung und ein Angebot."),
   ("Entwicklung", "Etappe 2", "Nativ gebaut, Fortschritt sichtbar.", "Swift und SwiftUI, mit den Bedienmustern, die Apple-Nutzer kennen. Du bekommst laufend Einblick in den Fortschritt."),
   ("Launch", "Etappe 3", "Von der fertigen App in den Store.", "Store-Texte, Screenshots, App-Review und Veröffentlichung über deinen eigenen Developer-Account."),
   ("Betreuung", "Danach", "Deine App bleibt auf Kurs.", "Fehlerbehebung, neue Betriebssysteme und Weiterentwicklung. " + CARE_DE),
  ],
  "get_h": "Was du bekommst.",
  "get": [
   ("Eine native App", "Für iPhone, iPad oder Mac, gebaut mit Swift und SwiftUI. Android oder Web ergänzen wir mit Flutter, wenn dein Projekt das braucht."),
   ("Einen klaren Umfang", "Anforderungen und Entscheidungen sind festgehalten. Du weißt, was als Nächstes entsteht."),
   ("Geprüften Code", "Code-Prüfungen und Tests begleiten die Entwicklung. Abnahme und Verantwortung liegen bei mir."),
   ("Den Store-Auftritt", "Store-Texte, Screenshots und die Begleitung durch das App-Review."),
   ("Deine App, dein Account", "Veröffentlicht wird über deinen Developer-Account. Du bleibst Eigentümer der App und aller Einnahmen."),
   ("Einen Ansprechpartner", "Wer dein Konzept kennt, schreibt auch den Code. Keine Weitergabe an wechselnde Teams."),
  ],
  "proof_h": "Gebaut, veröffentlicht, gepflegt.",
  "proof": [
   ("Games Bucket List", "iPhone · iPad", "Offline-Daten mit iCloud-Sync, Teilen-Erweiterung und Kurzbefehle. Seit September 2026 im App Store."),
   ("LidShift", "macOS · Menüleiste", "Eine Bezahl-App für den Mac mit Grafik in Metal, von der Preisgestaltung bis zum Review."),
   ("Pulse Orbit", "iPhone · iPad · Spiel", "Flüssige 60 fps und seit Oktober 2025 bis Version 1.4.1 weiterentwickelt."),
  ],
  "faq": [
   ("Was kostet es, eine App entwickeln zu lassen?", "Das hängt vom Umfang, den Plattformen und vorhandenen Grundlagen ab. Nach dem Erstgespräch bekommst du eine Aufwandsschätzung. Wenn du einen Budgetrahmen hast, nenn ihn gern direkt, dann schneiden wir die erste Version passend zu."),
   ("Brauche ich schon ein fertiges Konzept?", "Nein. Das Konzept entsteht in der ersten Etappe gemeinsam. Für den Start reichen ein paar Sätze zur Idee."),
   ("Und was ist mit Android?", "Der Schwerpunkt liegt auf iPhone, iPad und Mac. Wenn deine Zielgruppe auch Android nutzt, ergänzen Flutter oder eine Web-App den Apple-Schwerpunkt."),
   OWN_DE,
  ],
  "cta_h": "Erzähl mir von deiner Idee.",
  "cta_p": "Was soll die App können und für wen ist sie gedacht? Gemeinsam finden wir den sinnvollen nächsten Schritt.",
  "subject": "Neue App: Projektanfrage",
  "questions": ["Worum geht es? (ein paar Sätze zur Idee reichen)", "Für wen ist die App gedacht?", "Grober Zeitrahmen und, falls schon klar, Budgetrahmen:"],
 },
 "en": {
  "nav": "New app", "short": "A new app for iPhone, iPad or Mac, from the idea to the App Store.", "corner": "New build",
  "title": "App development for iPhone, iPad & Mac · Alpine Swift",
  "desc": "Have a native app for iPhone, iPad or Mac built: concept, development and App Store launch from one hand. Personally run by Peter Hildel near Nuremberg, Germany.",
  "service_type": "App development",
  "h1": "Have your app built.",
  "tagline": "From idea to the App Store. <em>With one person you can call.</em>",
  "lede": "You have an idea or a concrete need in your company and are looking for someone to turn it into a native app for iPhone, iPad or Mac. I'll take you from the first conversation to release, and beyond if you like.",
  "chips": ["iPhone", "iPad", "Mac", "Swift &amp; SwiftUI"],
  "who_label": "Who it's for", "who_h": "Who this is for.",
  "who": [
   ("Founders &amp; startups", "You want to test an idea without building everything at once. We shape the first version so it reaches the store and brings real feedback."),
   ("Businesses &amp; teams", "An app for your customers, internal workflows or field teams. With documented requirements and decisions you can follow."),
   ("No tech background needed", "You don't need a specification or technical knowledge. A few sentences about the idea are enough for the first conversation."),
  ],
  "steps_h": "How it works.",
  "steps": [
   ("First call", "Start", "Goal, audience and scope.", "What is it about, who is the app for, what timeline is realistic? Afterwards you'll know whether and how we fit together."),
   ("Concept &amp; prototype", "Stage 1", "The idea becomes a clear plan.", "Core features and the scope of the first version are set. A clickable prototype makes the app tangible before any code is written. For the agreed scope you receive an estimate and a proposal."),
   ("Development", "Stage 2", "Built natively, progress visible.", "Swift and SwiftUI, with the interactions Apple users know. You get regular insight into progress."),
   ("Launch", "Stage 3", "From finished app to store release.", "Store copy, screenshots, App Review and release through your own developer account."),
   ("Ongoing care", "Afterwards", "Your app stays on course.", "Bug fixes, new operating systems and further development. " + CARE_EN),
  ],
  "get_h": "What you get.",
  "get": [
   ("A native app", "For iPhone, iPad or Mac, built with Swift and SwiftUI. Android or web can be added with Flutter when your project needs it."),
   ("A clear scope", "Requirements and decisions are documented. You know what comes next."),
   ("Reviewed code", "Code reviews and tests accompany development. Acceptance and accountability sit with me."),
   ("Your store presence", "Store copy, screenshots and guidance through App Review."),
   ("Your app, your account", "Published through your developer account. You remain the owner of the app and all its revenue."),
   ("One point of contact", "The person who knows your concept also writes the code. No hand-offs to changing teams."),
  ],
  "proof_h": "Built, released, maintained.",
  "proof": [
   ("Games Bucket List", "iPhone · iPad", "Offline data with iCloud sync, a share extension and Shortcuts. On the App Store since September 2026."),
   ("LidShift", "macOS · Menu bar", "A paid Mac app with graphics in Metal, from pricing to App Review."),
   ("Pulse Orbit", "iPhone · iPad · Game", "A smooth 60 fps, and developed further up to version 1.4.1 since October 2025."),
  ],
  "faq": [
   ("What does it cost to have an app built?", "That depends on scope, platforms and what already exists. After the first call you receive an estimate. If you have a budget range, share it right away so we can shape the first version to fit."),
   ("Do I need a finished concept?", "No. The concept is worked out together in the first stage. A few sentences about the idea are enough to start."),
   ("What about Android?", "The focus is iPhone, iPad and Mac. If your audience also uses Android, Flutter or a web app complement the Apple focus."),
   OWN_EN,
  ],
  "cta_h": "Tell me about your idea.",
  "cta_p": "What should the app do, and who is it for? Together we'll work out a useful next step.",
  "subject": "New app: project enquiry",
  "questions": ["What is it about? (a few sentences about the idea are enough)", "Who is the app for?", "Rough timeline and, if you know it already, budget range:"],
 },
},
"uebernahme": {
 "de": {
  "nav": "App übernehmen", "short": "Deine bestehende App braucht einen neuen Entwickler oder hängt fest.", "corner": "Übernahme",
  "title": "Bestehende App übernehmen lassen · Alpine Swift",
  "desc": "Deine iOS- oder Mac-App braucht einen neuen Entwickler? Bestandsaufnahme, Fehlerbehebung, Launch und Weiterentwicklung bestehender Apps. Alpine Swift, Zirndorf bei Nürnberg.",
  "service_type": "Übernahme bestehender Apps",
  "h1": "App übernehmen.",
  "tagline": "Wenn deine App einen neuen <em>Entwickler braucht.</em>",
  "lede": "Die bisherige Agentur ist weg, der Freelancer nicht mehr erreichbar oder die App hängt kurz vor dem Launch fest. Ich schaue mir an, was da ist, sage dir klar, wo die App steht, und bringe sie wieder in Bewegung.",
  "chips": ["iOS", "iPadOS", "macOS", "Swift", "Flutter"],
  "who_label": "Ausgangslage", "who_h": "Typische Ausgangslagen.",
  "who": [
   ("Der Entwickler ist weg", "Agentur oder Freelancer stehen nicht mehr zur Verfügung, und niemand kennt den Code. Bevor etwas geändert wird, verschaffen wir uns einen Überblick."),
   ("Die App hängt fest", "Fast fertig, aber der Launch kommt nicht zustande. Oder das App-Review lehnt die App ab, und keiner weiß genau, warum."),
   ("Die App altert", "Neue iOS-Versionen, veraltete Abhängigkeiten, Abstürze, die sich häufen. Die App läuft noch, aber nicht mehr lange gut."),
  ],
  "steps_h": "So läuft es ab.",
  "steps": [
   ("Erstgespräch", "Start", "Wo steht die App, was ist das Ziel?", "Du erzählst, was es gibt und was passieren soll. Einen fertigen Überblick brauchst du nicht, den verschaffen wir uns gemeinsam."),
   ("Bestandsaufnahme", "Etappe 1", "Code, Zugänge, Store-Eintrag.", "Ich prüfe, ob sich der Code bauen lässt, wie er aufgebaut ist und welche Zugänge vorhanden sind: Repository, Developer-Account, Server und Dienste."),
   ("Einschätzung", "Etappe 2", "Klarheit, bevor es losgeht.", "Du erfährst, was trägt, was fehlt und wo die Risiken liegen. Daraus entsteht ein Vorschlag für den nächsten Schritt mit Aufwandsschätzung."),
   ("Weiterarbeit", "Etappe 3", "Korrekturen, Launch oder Weiterentwicklung.", "Je nach Lage beheben wir gezielt Fehler, bringen die App in den Store oder planen die nächsten Versionen."),
   ("Betreuung", "Danach", "Damit es nicht wieder so weit kommt.", "Regelmäßige Updates und ein fester Ansprechpartner. " + CARE_DE),
  ],
  "get_h": "Was es braucht, was du bekommst.",
  "get": [
   ("Den Quellcode", "Zugriff auf das Repository oder den vollständigen Quellcode. Ohne Code lässt sich eine App nur neu bauen, nicht übernehmen."),
   ("Die Zugänge", "Developer-Account, Store-Eintrag und, falls vorhanden, Server, Datenbanken und Dienste. Was fehlt, klären wir gemeinsam."),
   ("Eine klare Einschätzung", "Was in gutem Zustand ist, was nachgebessert werden muss und was sich besser neu baut. Mit Begründung, damit du entscheiden kannst."),
   ("Festgehaltene Entscheidungen", "Anforderungen, Änderungen und Entscheidungen werden dokumentiert, damit die App nicht noch einmal zur Blackbox wird."),
   ("Geprüften Code", "Code-Prüfungen und Tests, bevor Änderungen live gehen. Mein Werkzeug Scout hilft, Fehlerquellen im bestehenden Code zu finden."),
   ("Deine App bleibt deine", "Die App bleibt in deinem Developer-Account. Du bleibst Eigentümer der App und aller Einnahmen."),
  ],
  "proof_h": None, "proof": [],
  "faq": [
   ("Welche Apps kannst du übernehmen?", "Schwerpunkt sind native Apps für iPhone, iPad und Mac in Swift, dazu Flutter-Apps. Ob ein Projekt passt, zeigt die Bestandsaufnahme."),
   ("Was, wenn der Code fehlt oder unvollständig ist?", "Dann sagt dir die Bestandsaufnahme genau das. Manchmal lässt sich der Stand rekonstruieren, manchmal ist ein gezielter Neubau der bessere Weg. Du bekommst beide Optionen mit Begründung."),
   ("Was kostet eine Übernahme?", "Das hängt vom Zustand der App und vom Ziel ab. Die Bestandsaufnahme ist die Grundlage für eine Aufwandsschätzung. Wenn du einen Budgetrahmen hast, nenn ihn gern direkt."),
   ("Muss die App in einen anderen Account umziehen?", "Nein. Die App bleibt in deinem Developer-Account, du behältst die Kontrolle. Liegt sie noch im Account der früheren Agentur, klären wir den Transfer zu dir."),
  ],
  "cta_h": "Erzähl mir von deiner App.",
  "cta_p": "Was gibt es schon, und was soll als Nächstes passieren? Danach wissen wir, wo wir ansetzen.",
  "subject": "Bestehende App: Anfrage",
  "questions": ["Um welche App geht es? (Store-Link, falls vorhanden)", "Was ist die Lage, und was soll als Nächstes passieren?", "Gibt es Zugriff auf Quellcode und Developer-Account?"],
 },
 "en": {
  "nav": "Take over an app", "short": "Your existing app needs a new developer or is stuck.", "corner": "Takeover",
  "title": "Take over an existing app · Alpine Swift",
  "desc": "Your iOS or Mac app needs a new developer? Assessment, bug fixing, launch and further development of existing apps. Alpine Swift, near Nuremberg, Germany.",
  "service_type": "Existing app takeover",
  "h1": "Take over your app.",
  "tagline": "When your app needs <em>a new developer.</em>",
  "lede": "The agency is gone, the freelancer no longer answers, or the app is stuck just before launch. I look at what's there, tell you clearly where the app stands, and get it moving again.",
  "chips": ["iOS", "iPadOS", "macOS", "Swift", "Flutter"],
  "who_label": "Starting point", "who_h": "Typical starting points.",
  "who": [
   ("The developer is gone", "The agency or freelancer is no longer available, and nobody knows the code. Before anything changes, we get an overview."),
   ("The app is stuck", "Almost finished, but the launch never happens. Or App Review keeps rejecting the app and nobody is quite sure why."),
   ("The app is ageing", "New iOS versions, outdated dependencies, crashes piling up. The app still runs, but not well for much longer."),
  ],
  "steps_h": "How it works.",
  "steps": [
   ("First call", "Start", "Where is the app, what is the goal?", "You tell me what exists and what should happen. You don't need a full overview, we'll build that together."),
   ("Assessment", "Stage 1", "Code, access, store listing.", "I check whether the code builds, how it's structured and what access exists: repository, developer account, servers and services."),
   ("Recommendation", "Stage 2", "Clarity before we start.", "You learn what holds up, what's missing and where the risks are. That leads to a proposal for the next step with an estimate."),
   ("Next steps", "Stage 3", "Fixes, launch or further development.", "Depending on the situation we fix specific issues, take the app to the store or plan the next versions."),
   ("Ongoing care", "Afterwards", "So it doesn't happen again.", "Regular updates and one point of contact. " + CARE_EN),
  ],
  "get_h": "What it takes, what you get.",
  "get": [
   ("The source code", "Access to the repository or the complete source code. Without code an app can only be rebuilt, not taken over."),
   ("The access", "Developer account, store listing and, if any, servers, databases and services. We'll work out together what's missing."),
   ("A clear assessment", "What's in good shape, what needs work and what is better rebuilt. With reasons, so you can decide."),
   ("Documented decisions", "Requirements, changes and decisions are written down so the app doesn't become a black box again."),
   ("Reviewed code", "Code reviews and tests before changes go live. My tool Scout helps find weak spots in existing code."),
   ("Your app stays yours", "The app stays in your developer account. You remain the owner of the app and all its revenue."),
  ],
  "proof_h": None, "proof": [],
  "faq": [
   ("Which apps can you take over?", "The focus is native apps for iPhone, iPad and Mac in Swift, plus Flutter apps. The assessment shows whether a project is a fit."),
   ("What if the code is missing or incomplete?", "Then the assessment tells you exactly that. Sometimes the state can be reconstructed, sometimes a focused rebuild is the better way. You get both options with reasons."),
   ("What does a takeover cost?", "That depends on the state of the app and the goal. The assessment is the basis for an estimate. If you have a budget range, share it right away."),
   ("Does the app have to move to another account?", "No. The app stays in your developer account and you keep control. If it still sits in the former agency's account, we'll sort out the transfer to you."),
  ],
  "cta_h": "Tell me about your app.",
  "cta_p": "What exists already, and what should happen next? Then we'll know where to start.",
  "subject": "Existing app: enquiry",
  "questions": ["Which app is it? (store link, if there is one)", "What's the situation, and what should happen next?", "Is there access to the source code and developer account?"],
 },
},
"betreuung": {
 "de": {
  "nav": "Betreuung", "short": "Updates, Fehlerbehebung und Store-Pflege für eine App, die schon im Store ist.", "corner": "Langstrecke",
  "title": "App-Betreuung &amp; App-Store-Pflege · Alpine Swift",
  "desc": "Updates für neue iOS-Versionen, Fehlerbehebung, Store-Pflege und Weiterentwicklung für deine iPhone-, iPad- oder Mac-App. Alpine Swift, Zirndorf bei Nürnberg.",
  "service_type": "App-Betreuung und App-Store-Pflege",
  "h1": "App-Betreuung.",
  "tagline": "Nach dem Launch fängt die Arbeit <em>erst an.</em>",
  "lede": "Jedes Jahr kommt eine neue iOS-Version, Nutzer melden Fehler, Apple ändert die Regeln für den Store. Ich halte deine App aktuell, im Store gepflegt und offen für neue Funktionen.",
  "chips": ["iOS", "iPadOS", "macOS", "App Store"],
  "who_label": "Für wen", "who_h": "Für wen das passt.",
  "who": [
   ("Nach dem Launch mit mir", "Deine App ist mit Alpine Swift entstanden. Die Betreuung schließt direkt an, ohne Einarbeitung."),
   ("Deine App, neu bei mir", "Die App stammt von jemand anderem. Dann beginnen wir mit einer Bestandsaufnahme, wie beim Einstieg " + TAKE_DE + "."),
   ("Ohne eigenes Entwicklerteam", "Du brauchst keinen Entwickler in Vollzeit, aber jemanden, der die App kennt und sich kümmert, wenn etwas ansteht."),
  ],
  "steps_h": "So läuft es ab.",
  "steps": [
   ("Erstgespräch", "Start", "Was braucht deine App?", "Wir klären, wie es um die App steht und was regelmäßig anfällt."),
   ("Bestandsaufnahme", "Bei Bedarf", "Für Apps, die ich nicht gebaut habe.", "Code, Zugänge und Zustand prüfen, bevor die Betreuung beginnt."),
   ("Umfang festlegen", "Vereinbarung", "Passend zu deiner App.", "Von Updates für neue Betriebssysteme bis zur laufenden Weiterentwicklung: Den Umfang vereinbaren wir passend zu deinem Projekt."),
   ("Laufende Betreuung", "Langstrecke", "Updates, Pflege, neue Funktionen.", "Was ansteht, wird festgehalten, umgesetzt und über deinen Developer-Account veröffentlicht."),
  ],
  "get_h": "Was dazugehört.",
  "get": [
   ("Neue Betriebssysteme", "Deine App mit neuen Versionen von iOS, iPadOS und macOS prüfen und anpassen, wo es nötig ist."),
   ("Fehlerbehebung", "Abstürze und gemeldete Fehler nachvollziehen, beheben und als Update veröffentlichen."),
   ("Store-Pflege", "Store-Texte, Screenshots und Angaben aktuell halten, dazu die Begleitung durch das App-Review bei jedem Update."),
   ("Weiterentwicklung", "Neue Funktionen planen und in Etappen umsetzen, die zu deinem Budget passen."),
   ("Technik im Blick", "Abhängigkeiten, Schnittstellen und Vorgaben von Apple beobachten, bevor sie zum Problem werden."),
   ("Ein fester Ansprechpartner", "Jemand, der deine App kennt. Keine wechselnden Zuständigkeiten, keine neue Einarbeitung."),
  ],
  "proof_h": "Langstrecke im eigenen Portfolio.",
  "proof": [
   ("Weed Radar", "Seit Juni 2024", "Im App Store und bis heute gepflegt."),
   ("Pulse Orbit", "Seit Oktober 2025", "Bis Version 1.4.1 weiterentwickelt."),
   ("Games Bucket List", "Seit September 2026", "Drei Updates seit dem Launch."),
  ],
  "faq": [
   ("Was kostet die Betreuung?", "Das hängt davon ab, wie viel regelmäßig anfällt. Den Umfang vereinbaren wir passend zu deiner App. Wenn du einen Budgetrahmen hast, nenn ihn gern direkt."),
   ("Betreust du auch Apps, die du nicht gebaut hast?", "Ja. Dann beginnen wir mit einer Bestandsaufnahme von Code und Zugängen. Mehr dazu unter " + TAKE_DE + "."),
   ("Was passiert, wenn eine neue iOS-Version kommt?", "Apple stellt neue Versionen vorab für Entwickler bereit. Diese Zeit nutzen wir, um deine App zu prüfen und bei Bedarf anzupassen."),
   OWN_DE,
  ],
  "cta_h": "Lass uns über deine App sprechen.",
  "cta_p": "Was steht gerade an, und was soll in Zukunft regelmäßig passieren? Danach wissen wir, welcher Umfang passt.",
  "subject": "App-Betreuung: Anfrage",
  "questions": ["Um welche App geht es? (Store-Link, falls vorhanden)", "Was steht gerade an?", "Wer hat die App bisher entwickelt?"],
 },
 "en": {
  "nav": "Ongoing care", "short": "Updates, bug fixes and store upkeep for an app that is already live.", "corner": "Long haul",
  "title": "App maintenance &amp; App Store care · Alpine Swift",
  "desc": "Updates for new iOS versions, bug fixes, store upkeep and further development for your iPhone, iPad or Mac app. Alpine Swift, near Nuremberg, Germany.",
  "service_type": "App maintenance and App Store care",
  "h1": "Ongoing app care.",
  "tagline": "After launch, the real work <em>begins.</em>",
  "lede": "Every year brings a new iOS version, users report bugs, and Apple changes the store rules. I keep your app current, well kept in the store and open to new features.",
  "chips": ["iOS", "iPadOS", "macOS", "App Store"],
  "who_label": "Who it's for", "who_h": "Who this is for.",
  "who": [
   ("Launched with me", "Your app was built with Alpine Swift. Care continues straight on, no onboarding needed."),
   ("Your app, new to me", "Someone else built the app. Then we start with an assessment, just like when you " + TAKE_EN.replace(">Take over an app<", ">take over an app<") + "."),
   ("No in-house developers", "You don't need a full-time developer, but someone who knows the app and steps in when something comes up."),
  ],
  "steps_h": "How it works.",
  "steps": [
   ("First call", "Start", "What does your app need?", "We look at where the app stands and what comes up regularly."),
   ("Assessment", "If needed", "For apps I didn't build.", "Check code, access and condition before care begins."),
   ("Agree the scope", "Agreement", "To suit your app.", "From updates for new operating systems to ongoing development: we agree the scope to suit your project."),
   ("Ongoing care", "Long haul", "Updates, upkeep, new features.", "What's due is written down, built and released through your developer account."),
  ],
  "get_h": "What's included.",
  "get": [
   ("New operating systems", "Check your app against new versions of iOS, iPadOS and macOS and adapt it where needed."),
   ("Bug fixes", "Trace crashes and reported bugs, fix them and release them as an update."),
   ("Store upkeep", "Keep store copy, screenshots and details current, plus guidance through App Review with every update."),
   ("Further development", "Plan new features and build them in stages that fit your budget."),
   ("Technology in view", "Watch dependencies, APIs and Apple's requirements before they become a problem."),
   ("One point of contact", "Someone who knows your app. No changing responsibilities, no fresh onboarding."),
  ],
  "proof_h": "The long haul in my own portfolio.",
  "proof": [
   ("Weed Radar", "Since June 2024", "On the App Store and maintained to this day."),
   ("Pulse Orbit", "Since October 2025", "Developed further up to version 1.4.1."),
   ("Games Bucket List", "Since September 2026", "Three updates since launch."),
  ],
  "faq": [
   ("What does ongoing care cost?", "That depends on how much comes up regularly. We agree the scope to suit your app. If you have a budget range, share it right away."),
   ("Do you also look after apps you didn't build?", "Yes. Then we start with an assessment of code and access. More under " + TAKE_EN + "."),
   ("What happens when a new iOS version comes out?", "Apple releases new versions to developers ahead of launch. We use that time to check your app and adapt it where needed."),
   OWN_EN,
  ],
  "cta_h": "Let's talk about your app.",
  "cta_p": "What's due right now, and what should happen regularly from here on? Then we'll know which scope fits.",
  "subject": "Ongoing care: enquiry",
  "questions": ["Which app is it? (store link, if there is one)", "What's due right now?", "Who has developed the app so far?"],
 },
},
}

MARK = """<svg viewBox="70 100 1085 1010" aria-hidden="true">
        <path class="mk-mtn" d="M88 1095 L617 621 L1068 1050 L665 740 L567 925 L509 862 Z"/>
        <path class="mk-facet" d="M665 740 L1068 1050 L722 900 Z"/>
        <g class="mk-bird"><path d="M647 118 C700 225 820 350 975 402 C1000 390 1030 376 1058 377 C1074 378 1084 386 1088 393 L1106 401 C1082 403 1061 412 1047 429 C1040 440 1036 452 1035 461 C1100 540 1150 680 1135 812 C1115 690 1050 582 945 515 C870 545 800 585 737 628 L823 533 L678 546 C740 530 800 510 850 487 L875 463 C760 380 660 255 647 118 Z"/><path class="mk-wing" d="M1135 812 C1115 690 1050 582 945 515 L988 503 C1062 562 1116 664 1135 812 Z"/></g>
      </svg>"""
THEME_ICON = """<svg viewBox="0 0 20 20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><g class="ti-auto"><circle cx="10" cy="10" r="7"/><path d="M10 3a7 7 0 0 0 0 14z" fill="currentColor" stroke="none"/></g><g class="ti-light"><circle cx="10" cy="10" r="3.6"/><path d="M10 1.5v2.2M10 16.3v2.2M1.5 10h2.2M16.3 10h2.2M4 4l1.6 1.6M14.4 14.4 16 16M4 16l1.6-1.6M14.4 5.6 16 4"/></g><g class="ti-dark"><path d="M16.5 12.4A7 7 0 0 1 7.6 3.5a7 7 0 1 0 8.9 8.9z"/></g></svg>"""


def plain(s):
    return s.replace("&amp;", "&")


def page(key, lang):
    u, c = UI[lang], P[key][lang]
    other = u["other"]
    self_url, other_url = url(lang, key), url(other, key)
    body = u["greeting"] + "\n\n" + "".join(f"{i}. {q}\n\n\n" for i, q in enumerate(c["questions"], 1)) + u["bye"] + "\n"
    mailto = f"mailto:{MAIL}?subject={quote(c['subject'])}&amp;body={quote(body)}"
    nav = "\n".join(f'      <a href="{url(lang, k)}"' + (' aria-current="page"' if k == key else '') + f'>{P[k][lang]["nav"]}</a>' for k in ORDER)
    chips = "".join(f"<span>{p}</span>" for p in c["chips"])
    who = "\n".join(f'        <article>\n          <h3>{h}</h3>\n          <p>{p}</p>\n        </article>' for h, p in c["who"])
    steps = "\n".join(
        f'        <li class="stage">\n          <div class="plate"><span>{a}</span><small>{b}</small></div>\n'
        f'          <div class="stage-body"><h3>{h}</h3><p>{p}</p></div>\n        </li>' for a, b, h, p in c["steps"])
    get = "\n".join(f'        <article class="feature">\n          <h3>{h}</h3>\n          <p>{p}</p>\n        </article>' for h, p in c["get"])
    faq = "\n".join(f'        <details><summary>{q}</summary><p>{a}</p></details>' for q, a in c["faq"])
    proof = ""
    if c["proof"]:
        cards = "\n".join(
            f'        <a class="rt offer" href="{u["proof_link"]}">\n          <span class="meta">{m}</span>\n          <b>{n}</b>\n          <p>{p}</p>\n        </a>'
            for n, m, p in c["proof"])
        proof = f"""
  <section class="section" aria-labelledby="proof-title" style="padding-top:0">
    <div class="wrap">
      <div class="sec-head">
        <p class="label">{u["proof_label"]}</p>
        <h2 id="proof-title">{c["proof_h"]}</h2>
      </div>
      <div class="ropeteam three">
{cards}
      </div>
    </div>
  </section>
"""
    more = []
    for k in ORDER:
        oc = P[k][lang]
        if k == key:
            more.append(f'        <div class="rt offer here" aria-current="page">\n          <span class="meta">{u["service"]} {NUM[k]} <em>{u["here"]}</em></span>\n          <b>{oc["nav"]}</b>\n          <p>{oc["short"]}</p>\n        </div>')
        else:
            more.append(f'        <a class="rt offer" href="{url(lang, k)}">\n          <span class="meta">{u["service"]} {NUM[k]}</span>\n          <b>{oc["nav"]}</b>\n          <p>{oc["short"]}</p>\n        </a>')
    more = "\n".join(more)
    ld = json.dumps({
        "@context": "https://schema.org", "@type": "Service", "name": plain(c["h1"].rstrip(".")),
        "serviceType": plain(c["service_type"]), "description": plain(c["desc"]), "url": SITE + self_url,
        "provider": {"@id": SITE + "/#studio"}, "areaServed": ["DE", "AT", "CH"], "availableLanguage": ["de", "en"],
    }, ensure_ascii=False)
    other_attr = f'hreflang="{other}" lang="{other}"'
    legal = f'<a href="/impressum.html">{u["imprint"]}</a>\n      <a href="{u["privacy_url"]}">{u["privacy"]}</a>'

    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{c["title"]}</title>
<meta name="description" content="{c["desc"]}">
<link rel="canonical" href="{SITE}{self_url}">
<link rel="alternate" hreflang="de" href="{SITE}{url('de', key)}">
<link rel="alternate" hreflang="en" href="{SITE}{url('en', key)}">
<link rel="alternate" hreflang="x-default" href="{SITE}{url('de', key)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{self_url}">
<meta property="og:title" content="{c["title"]}">
<meta property="og:description" content="{c["desc"]}">
<meta property="og:locale" content="{u["locale"]}">
<meta property="og:site_name" content="Alpine Swift">
<meta property="og:image" content="{SITE}/assets/img/social/alpine-swift-v1.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F4F1FC" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0A0420" media="(prefers-color-scheme: dark)">
<script type="application/ld+json">{ld}</script>
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/archivo-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/onest-var.woff2" as="font" type="font/woff2" crossorigin>
<script>try{{var t=localStorage.getItem("theme");if(t==="light"||t==="dark")document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<link rel="stylesheet" href="/assets/css/site.css">
</head>
<body class="offer-page">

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
{nav}
      <a class="lang" href="{other_url}" {other_attr}>{u["other_label"]}</a>
      <a class="btn primary" href="#kontakt">{u["cta"]}</a>
    </nav>
    <button class="theme-btn" type="button" data-theme-toggle data-mode="auto" aria-label="{u["theme_label"]}">{THEME_ICON}</button>
  </div>
</header>

<main id="top">
  <section class="p-hero offer" aria-labelledby="p-title">
    <div class="wrap">
      <div class="p-hero-text">
        <p class="label"><b>Alpine Swift</b> · {u["service"]}</p>
        <h1 id="p-title">{c["h1"]}</h1>
        <p class="tagline">{c["tagline"]}</p>
        <p class="lede">{c["lede"]}</p>
        <div class="p-badges"><div class="chips">{chips}</div></div>
        <div class="hero-ctas">
          <a class="btn primary" href="#kontakt">{u["cta"]}</a>
          <a class="btn" href="#ablauf">{c["steps_h"].rstrip(".")}</a>
        </div>
      </div>
      <div class="p-map" aria-hidden="true">
        <svg viewBox="0 0 400 400" preserveAspectRatio="xMidYMid slice">
          <g transform="rotate({ROT[key]} 200 200)">
            <rect class="ring" x="-60" y="-50" width="530" height="505" rx="215"/>
            <rect class="ring idx" x="-12" y="-4" width="430" height="412" rx="180"/>
            <rect class="ring" x="30" y="34" width="346" height="334" rx="146"/>
            <rect class="ring" x="62" y="64" width="282" height="272" rx="120"/>
            <rect class="ring idx" x="88" y="90" width="228" height="222" rx="98"/>
            <rect class="ring" x="104" y="104" width="196" height="194" rx="84"/>
          </g>
          <path class="trailpath" d="{PATH[key]}"/>
          <text class="p-num" x="200" y="236" text-anchor="middle">{NUM[key]}</text>
        </svg>
        <span class="corner tl">{u["of"].format(i=NUM[key])}</span>
        <span class="corner br">{c["corner"]}</span>
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="who-title">
    <div class="wrap">
      <div class="sec-head">
        <p class="label">{c["who_label"]} <span class="rwr" aria-hidden="true"><i></i><i></i><i></i></span></p>
        <h2 id="who-title">{c["who_h"]}</h2>
      </div>
      <div class="audience">
{who}
      </div>
    </div>
  </section>

  <section class="section" id="ablauf" aria-labelledby="steps-title" style="padding-top:0">
    <div class="wrap">
      <div class="sec-head">
        <p class="label">{u["steps_label"]}</p>
        <h2 id="steps-title">{c["steps_h"]}</h2>
      </div>
      <ol class="route-list" role="list">
{steps}
      </ol>
    </div>
  </section>

  <section class="section" aria-labelledby="get-title" style="padding-top:0">
    <div class="wrap">
      <div class="sec-head">
        <p class="label">{u["get_label"]}</p>
        <h2 id="get-title">{c["get_h"]}</h2>
      </div>
      <div class="features">
{get}
      </div>
    </div>
  </section>
{proof}
  <section class="section" aria-labelledby="faq-title" style="padding-top:0">
    <div class="wrap">
      <div class="sec-head">
        <p class="label">{u["faq_label"]}</p>
        <h2 id="faq-title">{u["faq_h"]}</h2>
      </div>
      <div class="faq-list">
{faq}
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="more-title" style="padding-top:0">
    <div class="wrap">
      <div class="sec-head">
        <p class="label">{u["more_label"]}</p>
        <h2 id="more-title">{u["more_h"]}</h2>
      </div>
      <div class="ropeteam three">
{more}
      </div>
    </div>
  </section>

  <section class="section summit p-cta" id="kontakt" aria-labelledby="cta-title">
    <div class="wrap">
      <div class="summit-text">
        <p class="label"><b>{P[key][lang]["nav"]}</b> · {u["contact"]} <span class="rwr" aria-hidden="true"><i></i><i></i><i></i></span></p>
        <h2 id="cta-title">{c["cta_h"]}</h2>
        <p>{c["cta_p"]}</p>
        <div class="mail">
          <a class="btn primary mail-cta" href="{mailto}">{u["mail_cta"]}<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2 8h11M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></a>
          <p class="mail-alt">{u["mail_alt"]} <span class="mail-addr">{MAIL}</span> <button class="copy" type="button" data-copy="{MAIL}" data-done="{u["copied"]}"><span>{u["copy"]}</span></button></p>
        </div>
        <p class="mail-hint">{u["hint"]}</p>
        <ul class="mail-trust" aria-label="{u["trust_label"]}">{"".join(f"<li>{t}</li>" for t in u["trust"])}</ul>
        <p class="back">{u["back"]}</p>
      </div>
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


for key in ORDER:
    for lang in ("de", "en"):
        out = os.path.join(ROOT, url(lang, key).strip("/"), "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(page(key, lang))
        print("wrote", out)
