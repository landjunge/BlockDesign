<!-- readme-header-v1: Kopf nach ThreadDesk docs/contracts/readme-header-v1.md. Nicht von Hand umgestalten; scripts/readme_header.py apply/check verwenden. -->

<!-- README-LANGUAGES -->
<p align="center"><strong>English</strong> &nbsp;|&nbsp; <a href="README.de.md">Deutsch</a></p>

<p align="center">
  <img src="assets/readme/normalized/BlockDesign-large.svg" alt="BlockDesign" width="256" height="256">
</p>

<p align="center">
  <a href="https://github.com/landjunge/KiraBridge#readme" title="KiraBridge"><img src="assets/readme/normalized/KiraBridge-small.svg" alt="KiraBridge" width="48" height="48"></a>
  &nbsp;
  <a href="https://github.com/landjunge/ThreadDesk#readme" title="ThreadDesk"><img src="assets/readme/normalized/ThreadDesk-small.svg" alt="ThreadDesk" width="48" height="48"></a>
  &nbsp;
  <a href="https://github.com/landjunge/4AllPass#readme" title="4AllPass"><img src="assets/readme/normalized/4AllPass-small.svg" alt="4AllPass" width="48" height="48"></a>
  &nbsp;
  <a href="https://github.com/landjunge/TollGate#readme" title="TollGate"><img src="assets/readme/normalized/TollGate-small.svg" alt="TollGate" width="48" height="48"></a>
  &nbsp;
  <a href="https://github.com/landjunge/AgentAuthority#readme" title="Agent Authority"><img src="assets/readme/normalized/Agent-Authority-small.svg" alt="Agent Authority" width="48" height="48"></a>
  &nbsp;
  <a href="https://github.com/landjunge/KirOS#readme" title="KirOS"><img src="assets/readme/normalized/KirOS-small.svg" alt="KirOS" width="48" height="48"></a>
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

### How to get started

**BlockDesign runs in your browser.** The download above contains source code. A ready-to-use installer is not available yet.

Once [setup](#installation) is complete, run **start.command** and open [BlockDesign on this computer](http://127.0.0.1:5190). Keep the startup window open. When the editor appears, you can work without an AI connection.

<p align="center"><strong>BlockDesigner · 0.2.0</strong></p>

## What BlockDesign does

BlockDesigner is a local browser editor for arranging boxes and sketches. MySpace holds projects and history, Workspace holds the editable design, and AI Space holds the conversation. The editor has three editing layers and keeps projects and history on the local disk.

## Features and status

| Status | Scope |
| --- | --- |
| Available from source | Create and edit local projects with layers, selection, undo/redo and snapshots. Link a PNG reference or index static HTML IDs. Press H in the editor for its shortcuts. |
| Experimental | Local AI uses an explicitly configured ThreadDesk/Ollama connection. A separate coding workflow uses an operator profile and distinguishes issuing, starting and reviewing a task. |
| Planned | Microphone input, website export, a symbol library and external backups. Local history lives on the same disk. |

**Sharing a design with the team.** Identify the project and snapshot you want reviewed. Include the relevant layer and the change you expect in the handoff. The local snapshot stays on this computer. A project reference alone does not transfer the design to a server.

<details>
<summary>Download and setup details</summary>

## Downloads

The **0.2.0** tag identifies source code. GitHub currently has no published installer. The source ZIP above contains the browser editor.

</details>

## Installation

Use Python 3.12 and a compatible local ThreadDesk module host. In the source folder run:

```sh
./start.command --check
./start.command
```

Open `http://127.0.0.1:5190`, keep the terminal open, and press Ctrl+C to stop that server. The editor and local projects work while the optional AI connection is unavailable. [Startup guide and verified scope](docs/acceptance/USER-START-20261019.md)

## Documentation

[UI schema](docs/UI-SCHEMA.md) · [Architecture](docs/architecture.md) · [Operator profile](docs/WORKFLOW-PROFILE.md) · [Acceptance evidence](docs/acceptance/REPORT.md) · [Technical and historical reference](docs/README-REFERENCE-20261130.md)

## Lizenz / License

**Deutsch:** BlockDesign verwendet die **Netzwerkpunkt Personal Use License 1.0**. Maßgeblich ist die [vollständige Lizenz mit englischer Übersetzung](LICENSE). Bereits eingeräumte Rechte früherer Fassungen bleiben unberührt.

**English:** BlockDesign uses the **Netzwerkpunkt Personal Use License 1.0**. See the [full license and English translation](LICENSE). Previously granted rights for earlier versions remain unaffected.
