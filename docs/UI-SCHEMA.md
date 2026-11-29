# BlockDesign UI schema

This contract covers the local BlockDesign 0.2.0 editor on the default `main` branch. [Module and storage architecture](architecture.md) covers runtime, project storage and the optional coding workflow.

## Current shell and routes

| Area | Owner and behavior |
| --- | --- |
| Browser entry | `./start.command` starts the local Python module host, and the browser opens the editor at `/` on `127.0.0.1:5190` by default. HTML, CSS and ES modules own the whole interface. `src/app.js` mounts the editor once around one state store. Projects, layer/view selection and dialogs live inside this document. [Entry point](../start.command) · [Loopback host](../scripts/server.py) · [App](../src/app.js) |
| Header | A wrapping header with a 56 px minimum and 40 vh maximum groups sidebar toggles, editing layers 1–3, Structure/Design, grid, zoom, undo/redo, DE/EN and help. The save status is a live region and exposes an explicit retry when saving fails. [Markup](../index.html#L10) · [Header state](../src/shell/header.js) · [CSS](../styles/blockdesigner.css#L71) |
| Workspace layout | MySpace defaults to 216 px left, the workspace has a 240 px minimum, and AI-Space defaults to 332 px right. Each side is independently visible and draggable within 180–600 px. The outer grid scrolls when it cannot fit. The app remembers sidebar widths/visibility and monitor position in `blockdesigner.layout.v1` browser storage. [CSS](../styles/blockdesigner.css#L71) · [Sidebar state](../src/shell/sidebars.js) |
| Left, center and right roles | MySpace owns local projects, history, source import and optional coding handoff. The middle owns the document, canvas, preview and value monitor. AI-Space owns the local conversation, selected-box properties, palette, proposals and review actions. Three editing layers are document state and remain independent of these three surfaces. [Markup](../index.html#L22) · [Source panel](../src/panels/source.js) · [Selection panel](../src/panels/selection.js) · [AI panel](../src/panels/ai-space.js) |

## Controls and accessibility

| Role | Interaction and dimensions |
| --- | --- |
| Navigation and sidebar controls | Layers, view, language and grid expose pressed state. The sidebar toggles expose `aria-expanded` and `aria-controls`. Hidden sidebars leave the keyboard order. The 8 px draggable edges are focusable separators with Left/Right moving 16 px at a time. [Sidebar logic](../src/shell/sidebars.js) · [View and grid controls](../src/workspace/layers-grid.js) |
| Canvas and selection | Default document size is 1000 × 640 document px. Zoom scales the presentation and keeps document coordinates fixed. Click or Enter selects a box. Shift adds/removes selection and the first selected box is primary. Boxes outside the active layer are removed from the Tab order and exposed as disabled. Accessible names and pressed state follow the box and selection. [Renderer](../src/workspace/render.js) · [Input contract](../src/input/shortcuts.js) · [Model](../src/core/model.js) |
| Monitor, help and history | The draggable monitor has a 208 px fixed width capped to viewport width and supports 8 px keyboard moves. Help opens a native HTML dialog, focuses Close and restores the prior focus or the canvas. History uses a separate dialog to inspect snapshots and explicitly restore. [Monitor](../src/workspace/monitor.js) · [Help](../src/shell/help.js) · [History panel](../src/panels/myspace.js) |
| Actions, fields and feedback | Shared tokens provide 40 px button/input/select heights, 14 px body text, square edges and a 2 px keyboard focus outline. The canvas uses its own visible outline. The AI composer is a labelled textarea with a primary Send action. Preview, Apply and Discard remain separately identifiable. Status, errors and save progress remain visible within the editor. [Shared tokens](../styles/networkpunkt.css) · [Editor styles](../styles/blockdesigner.css) · [AI states](../src/panels/ai-space.js) |

## Agent Authority alignment

The family target uses one shell with matched navigation, workspace and inspector roles, independent side panes and shared control behavior. See ThreadDesk Big Plan `cd7aae5362cd` and `eb87628ca009` and the [Agent Authority reference capture](https://github.com/landjunge/AgentAuthority/blob/0b27b01df5a6f0da19e5ad4424449a8134b26aac/docs/native-macos-20261012/native-dark.png).

| Target | Current gap |
| --- | --- |
| Shared 64-point family header with five 44-point targets and native shell controls where an app has a native shell. | The browser editor has its own 56 px minimum action header. Its header has no family switch row. |
| Center priority at compact widths, with easy discovery of left navigation and selected context. | The two sidebars already resize, collapse and persist independently. The browser scrolls the grid when the visible sides and the 240 px workspace cannot fit. The left region contains projects and history, and the right region combines AI work with selected-box context. |

Keep the virtual gripper, editing layers, project history, source linkage and preview/apply workflows in their existing roles. The optional coding handoff uses the separately configured operator workflow. [Workflow profile](WORKFLOW-PROFILE.md)

## Verification

Use the Node core tests and focused Chromium cases in an isolated host and project store. The browser runner below uses the configured ThreadDesk Python/Playwright environment and accepts case IDs.

```sh
npm test
npm run browser:upgrade -- BU-HELP-FOCUS BU-SIDEBARS-MONITOR-GRID BU-PALETTE-CHAT-DE-EN
```

The [browser suite](../tests/upgrade_browser.py) checks help focus, sidebar width and visibility, monitor movement, grid and DE/EN. The [browser zoom fixture](../tests/native_zoom.py) covers Chrome zoom with a separate test host. Use a wide and compact viewport, test sidebar keyboard/pointer controls, selection and help focus return, and cover empty, pending and failed save or preview states. Record the tested revision, fixture and viewport with evidence. [Historical browser results](acceptance/browser-results.json) · [Architecture test guide](architecture.md#gezielte-prüfwege)
