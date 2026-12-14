<!-- readme-header-v1: Kopf nach ThreadDesk docs/contracts/readme-header-v1.md. Nicht von Hand umgestalten; scripts/readme_header.py apply/check verwenden. -->

<!-- README-LANGUAGES -->
<p align="center"><a href="README.md">English</a> &nbsp;|&nbsp; <strong>Deutsch</strong></p>

<p align="center">
  <img src="assets/readme/normalized/BlockDesign-large.svg" alt="BlockDesign" width="256" height="256">
</p>

<p align="center">
  <a href="https://github.com/landjunge/KiraBridge/blob/main/README.de.md" title="KiraBridge"><img src="assets/readme/normalized/KiraBridge-small.svg" alt="KiraBridge" width="48" height="48"></a>
  &nbsp;
  <a href="https://github.com/landjunge/ThreadDesk/blob/main/README.de.md" title="ThreadDesk"><img src="assets/readme/normalized/ThreadDesk-small.svg" alt="ThreadDesk" width="48" height="48"></a>
  &nbsp;
  <a href="https://github.com/landjunge/4AllPass/blob/main/README.de.md" title="4AllPass"><img src="assets/readme/normalized/4AllPass-small.svg" alt="4AllPass" width="48" height="48"></a>
  &nbsp;
  <a href="https://github.com/landjunge/TollGate/blob/main/README.de.md" title="TollGate"><img src="assets/readme/normalized/TollGate-small.svg" alt="TollGate" width="48" height="48"></a>
  &nbsp;
  <a href="https://github.com/landjunge/AgentAuthority/blob/master/README.de.md" title="Agent Authority"><img src="assets/readme/normalized/Agent-Authority-small.svg" alt="Agent Authority" width="48" height="48"></a>
  &nbsp;
  <a href="https://github.com/landjunge/KirOS/blob/main/README.de.md" title="KirOS"><img src="assets/readme/normalized/KirOS-small.svg" alt="KirOS" width="48" height="48"></a>
</p>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/design/wordmarks/BlockDesign-dark.svg"><img src="assets/design/wordmarks/BlockDesign-light.svg" alt="BlockDesign" width="320"></picture></p>

<!-- AUTO-DOWNLOADS:START -->
<p align="center">
  <img src="assets/readme/download-macos-apple-silicon.svg" alt="macOS Apple Silicon: In Vorbereitung / Coming soon" width="190" height="52">
  &nbsp;
  <img src="assets/readme/download-macos-intel.svg" alt="macOS Intel: In Vorbereitung / Coming soon" width="190" height="52">
  &nbsp;
  <img src="assets/readme/download-windows.svg" alt="Windows: In Vorbereitung / Coming soon" width="190" height="52">
  &nbsp;
  <img src="assets/readme/download-linux-desktop.svg" alt="Linux Desktop: In Vorbereitung / Coming soon" width="190" height="52">
  &nbsp;
  <img src="assets/readme/download-debian-server.svg" alt="Debian Server: In Vorbereitung / Coming soon" width="190" height="52">
</p>
<p align="center"><a href="https://github.com/landjunge/BlockDesign/archive/refs/heads/main.zip">Quellcode herunterladen / Download source ZIP</a></p>
<!-- AUTO-DOWNLOADS:END -->

### So startest du

**BlockDesign läuft im Browser.** Der Download oben enthält den Quellcode. Ein fertiges Installationspaket gibt es noch nicht.

Ist alles [eingerichtet](#installation), starte **start.command** und öffne [BlockDesign auf diesem Computer](http://127.0.0.1:5190). Lass das Startfenster geöffnet. Sobald du den Editor siehst, kannst du auch ohne KI arbeiten.

<p align="center"><strong>BlockDesigner · 0.2.0</strong></p>

## Nutzen

BlockDesigner ist ein lokaler Browsereditor für Boxen und Entwürfe. MySpace enthält Projekte und Historie, der Workspace den bearbeitbaren Entwurf und der KI-Space das Gespräch. Der Editor hat drei Bearbeitungsebenen und speichert Projekte und Historie auf dem lokalen Datenträger.

## Funktionen und Stand

| Stand | Umfang |
| --- | --- |
| Im Quellcode verfügbar | Lokale Projekte mit Ebenen, Auswahl, Rückgängig/Wiederholen und früheren Ständen bearbeiten. PNG-Referenzen zuordnen oder statische HTML-IDs erfassen. H öffnet die Tastaturhilfe. |
| Experimentell | Lokale KI nutzt eine ausdrücklich eingerichtete ThreadDesk-/Ollama-Verbindung. Der separate Codeauftrag braucht ein Betreiberprofil und unterscheidet Übergabe, Start und Bewertung. |
| Geplant | Mikrofon, Webseitenexport, Symbolbibliothek und externe Backups. Die lokale Historie liegt auf demselben Datenträger. |

**Entwurf im Team besprechen.** Gib bei der Übergabe Projekt, gespeicherten Stand, Ebene und gewünschte Änderung an. Der lokale Stand bleibt auf diesem Rechner. Ein Projektverweis allein überträgt den Entwurf nicht auf einen Server.

<details>
<summary>Hinweise zu Downloads und Einrichtung</summary>

## Downloads

Der Tag **0.2.0** bezeichnet den Quellstand. Auf GitHub gibt es derzeit keinen veröffentlichten Installer. Das Quellcode-ZIP oben enthält den Browsereditor.

</details>

## Installation

Benötigt werden Python 3.12 und ein kompatibler lokaler ThreadDesk-Modulhost. Im Quellordner ausführen:

```sh
./start.command --check
./start.command
```

`http://127.0.0.1:5190` öffnen und das Terminal geöffnet lassen. Strg+C beendet diesen Server. Editor und lokale Projekte bleiben bedienbar, wenn die optionale KI-Verbindung fehlt. [Einstieg und geprüfter Umfang](docs/acceptance/USER-START-20261019.md)

## Dokumentation

[UI-Schema](docs/UI-SCHEMA.md) · [Architektur](docs/architecture.md) · [Betreiberprofil](docs/WORKFLOW-PROFILE.md) · [Prüfbelege](docs/acceptance/REPORT.md) · [Technische und historische Referenz](docs/README-REFERENCE-20261130.md)

## Lizenz

Es gilt die [Netzwerkpunkt Personal Use License 1.0](LICENSE).
