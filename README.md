
<!-- aegean:media:start -->
<p align="center"><img src="assets/social-preview.png" alt="AegeanWorks social preview" width="100%"></p>
<!-- aegean:media:end -->
<p align="center"><sub>Independent studio · Türkiye · local-first by default</sub></p>

<p align="center">
  <a href="https://aegeanworks.studio/"><img src="https://img.shields.io/badge/website-live-22D3EE?style=flat-square&labelColor=0B1220" alt="Website"></a>
  <a href="https://x.com/AegeanWorks"><img src="https://img.shields.io/badge/X-@AegeanWorks-000000?style=flat-square&labelColor=0B1220" alt="X (@AegeanWorks)"></a>
  <img src="https://img.shields.io/badge/AIKit-integrated-6F42C1?style=flat-square&labelColor=0B1220" alt="AIKit integrated">
  <a href="COMMERCIAL.md"><img src="https://img.shields.io/badge/licensing-Aegean%201.1%20%2B%20ACL--1.0-22D3EE?style=flat-square&labelColor=0B1220" alt="Licensing"></a>
  <a href="https://github.com/AegeanWorks?tab=repositories"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.github.com%2Fusers%2FAegeanWorks&query=public_repos&label=public%20repos&color=8B5CF6&style=flat-square&labelColor=0B1220" alt="Public repositories"></a>
</p>

<h3 align="center">We build software that thinks, remembers, and explains itself.</h3>

---

## What we build

AegeanWorks is an independent studio building **local-first AI systems**, **cognitive tooling**, and **computational research**. The work favors small composable parts, inspectable state, and software that still works when the network does not.

| Area | What it means in practice |
|---|---|
| **Cognitive systems** | Agent frameworks, tool routing, memory layers, and explicit belief control. |
| **Governed autonomy** | Delivery gates, audit trails, and disruption recovery for AI coding agents. |
| **Personal science** | N=1 experimentation, neuro-acoustics, and falsification-first research tooling. |
| **Playable systems** | Simulations, puzzles, and games built to make complex mechanics legible. |

### Where to start

- **Agents and governed autonomy** → AIKit (private), crash-resilient governance for AI coding agents.
- **Personal science** → [N1-Engine](https://github.com/AegeanWorks/N1-Engine) (archived), rigorous N-of-1 experimentation on your own machine.
- **Play in the browser** → the [Live catalog](https://aegeanworks.studio/play.html): Prism-Relay, Weft, Iris, Tessera, Meridian, Palette, Afterimage and Orrery run in-page.
- **The whole orbit** → the [public project atlas](#public-project-atlas) below, or [all repositories](https://github.com/AegeanWorks?tab=repositories).

Archived projects stay inspectable: their last verified builds remain in the Live catalog, marked as archived. See [Earlier work](#earlier-work-archived).

---

## Featured systems

Active today:

### AIKit (private)
Crash-resilient governance and delivery gates for AI coding agents: versioned task ledger, commit-level verification, secret scanning, and per-project gates. Free for personal use under AL-1.1; commercial use under ACL-1.0.

### Earlier work (archived)

These projects are archived, not under active development. Their ideas carry on in current systems.

- **[N1-Engine](https://github.com/AegeanWorks/N1-Engine)** — **[ARCHIVED]** A local-first, privacy-focused platform for rigorous N-of-1 self-experimentation: apply scientific statistics to your own life data, on your own machine.
- **[NeuroCore](https://github.com/AegeanWorks/NeuroCore)** — **[ARCHIVED]** A self-hosted, modular agent framework for persistent, tool-using autonomous systems: workflows, long-term memory, RAG, and a plugin surface. Its memory and tool-routing ideas live on in current agent work.
- **[NeuralBeat](https://github.com/AegeanWorks/NeuralBeat)** — **[ARCHIVED]** A mathematically precise neuro-acoustic desktop app for binaural, monaural, and isochronic tones with hardware-aware safety limits.

---

## Public project atlas

Every project repository below is public unless marked Private; the private systems keep a public dossier while their source stays private. Browse the full set on [GitHub](https://github.com/AegeanWorks?tab=repositories). The website's live atlas reads public repository titles, descriptions and topics from the GitHub API at page load; this snapshot remains the fallback for no-JavaScript readers and API failures. The portfolio toolbar filters by search, topic and archive status, keeps that view in the URL, and can reveal every topic in the catalogue from a bounded, scrollable topic shelf. Each portfolio card carries the repository's logo when it has one, and opens a local dossier with its social preview when one exists, metadata, commit-stamped screenshots when media exists, and a README excerpt. Captures open in an in-page viewer with previous/next, captions and commit provenance, while the repository link remains one click away. Browser apps and games also appear on the [Live page](https://aegeanworks.studio/play.html) with their version and commit; Prism-Relay, Weft, Iris, Tessera, Meridian, Palette, Afterimage and Orrery run in the page. Archiving a project keeps its last verified build in the Live catalog, marked as archived, so a retired repository stays playable instead of disappearing. Palette is the local-first image editor with layers, blend modes, clipping masks, layer transforms, gradients, selections, clipboard, layer-via-copy/cut, flatten, crop ratios, canvas size, histogram/auto levels, local autosave recovery, drawing tools, clone stamp, dodge/burn, adjustments, filters and scaled PNG/JPEG/WebP export; images never leave the browser. The [Editor page](https://aegeanworks.studio/editor.html) still offers a full-window Palette session.

<details>
<summary><b>Cognitive AI &amp; Agent Infrastructure</b></summary>

| Project | Status | Description |
|---|---|---|
| [Aegean-TGE](https://github.com/AegeanWorks/Aegean-TGE) | Active | Native Windows hybrid CPU and GPU LLM inference engine in C++20 that treats system RAM and GPU VRAM as one coordinated memory tier. |
| [ModelDuck](https://github.com/AegeanWorks/ModelDuck) | Active | A local GGUF model server and coding-model tuner: load a model, serve an OpenAI-compatible API, tune it for code. Runs on the CPU or a Vulkan GPU; no cloud account, no telemetry. |
| [Cairn](https://github.com/AegeanWorks/Cairn) | Active | An agent-first systems language with its own x86-64 backend. Cairn compiles straight to a Windows PE executable: no C compiler, no assembler, no linker, no libc, no runtime library. |
| [NeuroCore](https://github.com/AegeanWorks/NeuroCore) | Archived | A complete, self-hosted AI agent framework. Visual flow editor · Persistent memory · RAG · Tools · Multi-platform messaging · Community marketplace. |
| [AIKit](https://aegeanworks.studio/project.html?repo=AIKit) | Private | Crash-resilient governance and delivery gates for AI coding agents: versioned task ledger, commit-level verification, secret scanning and per-project gates. Free for personal use under AL-1.1; commercial use under ACL-1.0. |
| [Lacon](https://github.com/AegeanWorks/Lacon) | Archived | An AI that thinks in as few letters as possible, recursively over a long context. Everything is in this project: the alphabet, the budget, the thinker and the recursive engine. No network, no API key, no model weights. The core is standard library only; an optional adapter reads Pebble source when the sibling Pebble project is... |
| [Lattice](https://github.com/AegeanWorks/Lattice) | Archived | A provenance-first research knowledge graph for humans and AI agents. Ingest papers, record claims only with an exact quote and locator, link those claims to research questions, and let agents query a deterministic evidence graph instead of a pile of summaries. |
| [Assay](https://github.com/AegeanWorks/Assay) | Archived | Tamper-evident audit evidence for AI agents. |
| [Aegean-Licensing](https://github.com/AegeanWorks/Aegean-Licensing) | Archived | Aegean Licensing is integrated into AegeanWorks/AIKit. The Aegean License family (AL, AGL and ASL 1.1), the commercial program and certificate verification now ship as aegean_licensing/ plus licenses/ and COMMERCIAL.md. |
| [ChatDuck](https://github.com/AegeanWorks/ChatDuck) | Archived | A fast, local-first web chat UI for any OpenAI-compatible model server, including ModelDuck. It is one static page and a few modules: no build step, no framework, no backend, and no telemetry. |
| [AegeanWorks](https://github.com/AegeanWorks/AegeanWorks) | Active | AegeanWorks is an independent studio building local-first AI systems, cognitive tooling, and computational research. The work favors small composable parts, inspectable state, and software that still works when the network does not. |
| [Brain](https://github.com/AegeanWorks/Brain) | Archived | A deterministic agent with memory, a planner and a self-model: talk to it in a terminal, or run the ablation and telemetry batteries. |
| [Postbox](https://github.com/AegeanWorks/Postbox) | Archived | A local webhook inbox with replay. Point a webhook at it, inspect what arrived, then replay it to another target. Zero dependencies, Python 3.10+, localhost only. |
| [Probe](https://github.com/AegeanWorks/Probe) | Archived | Local-first capability probe: a falsifiable CLI that runs an inspectable battery of environment checks - filesystem round-trip, shell execution, git state, imports and timing - and writes a verifiable JSON report of what was actually measured. |
| [Trireme](https://github.com/AegeanWorks/Trireme) | Archived | AIKit development testbed. Trireme is an offline sailing route planner: deterministic shortest-time routing over small sea charts. |
| [Coda](https://github.com/AegeanWorks/Coda) | Archived | Coda is a deterministic, dependency-free Rust sound compiler that turns a small textual score into reproducible stereo WAV audio, with seeded arrangement styles for locally generated music. It is published as a public repository at github.com/AegeanWorks/Coda. |
| [Sieve](https://github.com/AegeanWorks/Sieve) | Archived | Sieve is a zero-dependency, deterministic regular-expression engine and ripgrep-like CLI written in Rust, with inspectable matching, a small pattern language and no network calls. |
| [Atelier](https://github.com/AegeanWorks/Atelier) | Archived | Local-first agent workspace: multi-conversation chat, file editing, git diffs, terminal, browser preview, and plans in one fast UI for any model API. |
| [Sextant](https://github.com/AegeanWorks/Sextant) | Archived | Deterministic finite-state-machine verification, replay and golden-trace regression for event-driven code — with zero dependencies and plain-text traces you can review in a diff. |
| [Kiln](https://github.com/AegeanWorks/Kiln) | Archived | Kiln is a zero-dependency, deterministic Rust CLI that forges reproducible JSON and CSV test fixtures from a tiny typed schema and a seed, so programmers get stable, reviewable test data offline. |
| [Knot](https://github.com/AegeanWorks/Knot) | Archived | Knot is a zero-dependency C++17 include-graph analyzer for programmers: it parses include directives with an explicit state machine, detects cycles, quantifies transitive header cost, traces the exact include chain that pulls a header in, reports the reverse blast radius of changing a header, diffs a tree against a recorded baseline... |
| [Noesis](https://github.com/AegeanWorks/Noesis) | Active | Noesis: evidence-led cognitive training app |
| [Harness](https://github.com/AegeanWorks/Harness) | Archived | A sandboxed agent harness that turns coding tasks into green test suites with full transcripts and budgets. |
| [Harness-Lab](https://github.com/AegeanWorks/Harness-Lab) | Archived | An evolving Rust harness test bed for protocol-aware and blind agent experiments. |
| [Anvil](https://github.com/AegeanWorks/Anvil) | Active | Fast AI-guided manual weight editing in Rust: propose exact tensor edits, apply them directly, and test the result as fast as possible. |
| [Thinking-Core](https://github.com/AegeanWorks/Thinking-Core) | Archived | Pure weight-level, infinitely expandable, 128K-context recursive thinking core in Rust + ROCm for fast thinking, coding, and multi-file editing. |
| [Forgebench](https://github.com/AegeanWorks/Forgebench) | Active | Lightning-fast public reasoning and coding benchmark for model edits: apply an edit and get a verified verdict in under 60 seconds, with tools externalising knowledge. |
| [Reelwright](https://github.com/AegeanWorks/Reelwright) | Archived | AI-operated, local-first production for polished, fact-grounded showcases of AegeanWorks projects and products. |
| [Crucible](https://github.com/AegeanWorks/Crucible) | Archived | Weight-tuning with AI analysts in the loop. ModelDuck is the exam, crucible is the fire. Training happens here; the coding tests come from ModelDuck. This project never grades its own homework. |

</details>

<details>
<summary><b>Research &amp; Simulation</b></summary>

| Project | Status | Description |
|---|---|---|
| [N1-Engine](https://github.com/AegeanWorks/N1-Engine) | Archived | A local-first, privacy-focused, and scientifically rigorous platform for personal N=1 experimentation. |
| [Fluid-Universe](https://github.com/AegeanWorks/Fluid-Universe) | Active | Falsification-first research codebase testing a Z3 circulant origin of the Koide lepton relation, with a separately labelled nematic-fluid UV speculation. Free non-commercial research under ASL-1.1; commercial use under ACL-1.0. |
| [PNN](https://github.com/AegeanWorks/PNN) | Archived | Oral, blood-brain barrier-penetrant agents that soften hypothalamic perineuronal nets to restore insulin signaling in obesity. |
| [Primordia](https://github.com/AegeanWorks/Primordia) | Archived | Primordia is a zero-dependency evolution sandbox: seed a biosphere, run its clock, and watch genomes vary, compete and speciate. A run replays exactly from its seed, and a fossil record keeps the story of what happened. |
| [Orrery](https://github.com/AegeanWorks/Orrery) | Archived | An N-body gravitational sandbox that runs in your terminal or in your browser. Nine carefully chosen worlds, a symplectic integrator, optional relativity and collision physics, live energy diagnostics, orbit trails, CSV and JSON export, and no dependencies outside the Python standard library. |
| [Research-Engine](https://github.com/AegeanWorks/Research-Engine) | Active | A falsification-first research engine that turns questions into provenance-backed claims, executable kill tests, and auditable verdicts. |
| [NeurologyClinicTemplates-TR](https://github.com/AegeanWorks/NeurologyClinicTemplates-TR) | Archived | Standardized Turkish anamnesis (patient history) templates for common neurology complaints, helping neurologists, residents and medical students document assessments completely and systematically. Free personal use under AL-1.1; commercial use under ACL-1.0. |
| [Atlas](https://github.com/AegeanWorks/Atlas) | Archived | An interactive visual knowledge platform for learning material — easy drag-and-drop. |

</details>

<details>
<summary><b>Health, Neuro &amp; Personal Tools</b></summary>

| Project | Status | Description |
|---|---|---|
| [NeuralBeat](https://github.com/AegeanWorks/NeuralBeat) | Archived | The Ultimate Neuro-Acoustic Desktop Application |
| [NeuroOptic](https://github.com/AegeanWorks/NeuroOptic) | Archived | NeuroOptic is a research-grade visual oscillator for brainwave entrainment: configurable 1-120 Hz frequencies, hardware-aware safety limits and drift-free phase accumulation. |
| [NeuralDeck](https://github.com/AegeanWorks/NeuralDeck) | Archived | Your personal, privacy-focused AI assistant for creating Anki flashcards from any document. |
| [NobetWizard](https://github.com/AegeanWorks/NobetWizard) | Archived | Nöbet Wizard is a powerful, web-based application built with Python and Streamlit designed to automate the creation of monthly duty rosters (nöbet listesi). It handles complex constraints, personnel preferences, and fair distribution rules to generate optimal schedules in seconds. |
| [Mnemo](https://github.com/AegeanWorks/Mnemo) | Archived | A dependency-free, local-first spaced-repetition flashcard CLI. Add what you want to remember, study it on the days the SM-2 algorithm says it is due, and watch the schedule stretch as you recall and compress it when you forget. Everything stays in one readable JSON file on your machine. |
| [Meridian](https://github.com/AegeanWorks/Meridian) | Archived | A zero-dependency time zone meeting planner that runs entirely in the browser: add people and cities, compare every local hour side by side, find the overlap that works for everyone, then share it as a link or a calendar file. |
| [Palette](https://github.com/AegeanWorks/Palette) | Archived | A zero-dependency, Photoshop-style image editor for the browser. Layers, filters, undo/redo and local export; images never leave the device. |
| [Afterimage](https://github.com/AegeanWorks/Afterimage) | Archived | A visual perception gauntlet with a daily challenge: one tile in every grid is a shade, a size, or an angle off. Installable, offline-capable PWA. |
| [NoMoreClutter](https://github.com/AegeanWorks/NoMoreClutter) | Archived | An intelligent AI-powered desktop application that automatically organizes your files using Large Language Models (LLMs). Say goodbye to cluttered folders and let AI analyze, categorize, and rename your files with smart descriptive names! |
| [CardMon](https://github.com/AegeanWorks/CardMon) | Active | Smart bank and credit card portfolio manager for tracking limits, debt balances, installments, payment schedules, and native file system storage (.cardmon). |

</details>

<details>
<summary><b>Developer Tools &amp; Utilities</b></summary>

| Project | Status | Description |
|---|---|---|
| [Tessera](https://github.com/AegeanWorks/Tessera) | Archived | A seamless pattern studio: compose geometric tiles in the browser and export crisp SVG. |
| [Pocket-Planner](https://github.com/AegeanWorks/Pocket-Planner) | Archived | A local-first task manager for capturing, prioritizing, and completing work from a fast terminal workflow. |
| [Dupefinder](https://github.com/AegeanWorks/Dupefinder) | Archived | Read-only duplicate file finder that groups byte-identical files by size and SHA-256 and reports reclaimable space. |
| [Driftwood](https://github.com/AegeanWorks/Driftwood) | Archived | Offline CLI that ranks code hotspots by combining git churn history with file complexity, so maintainers know where refactoring pays off. |
| [Chronos](https://github.com/AegeanWorks/Chronos) | Archived | Chronos is a lightweight, local-first developer focus and session orchestrator. It helps developers track deep-work sessions, manage micro-milestones, log interruptions, and generate productivity insights with zero external dependencies. |
| [Gauge](https://github.com/AegeanWorks/Gauge) | Archived | A zero-dependency terminal ruler for numeric series. gauge reads numbers from arguments, a file or a pipe and draws a sparkline, signed bars, a histogram, a box plot or a compact statistics block. stats --json is the machine surface for another tool. |
| [Tally](https://github.com/AegeanWorks/Tally) | Archived | A dependency-free, local-first expense ledger for the terminal. Record what you spend, list it, and see where the money went. Everything stays in one readable JSON file on your machine. |
| [Tempo](https://github.com/AegeanWorks/Tempo) | Archived | A focus timer you run on your own machine: one Python process, a browser page, no dependencies, no account and no network calls. Phases alternate focus and break, and every fourth break is a long one. |
| [Pebble](https://github.com/AegeanWorks/Pebble) | Archived | A tiny, dependency-free scripting language: lexer, parser, tree-walking evaluator and REPL. Built as an AIKit evaluation project — the process is under test as much as the code. |
| [Photo-Harbor](https://github.com/AegeanWorks/Photo-Harbor) | Active | Self-hosted photo server for Windows: an iPhone sends new photos over home Wi-Fi through Apple Shortcuts, no app needed, and an optional native Android app does the same, with a verified-hash cleanup and a gallery. |
| [Muse](https://github.com/AegeanWorks/Muse) | Archived | Prompt-driven AI music creation with an automated listener that scores how well each track fits the theme and can retry using the judge's own suggestions, exposed as a CLI (single tracks or a JSON batch) and Python library. |
| [UI-Sandbox](https://github.com/AegeanWorks/UI-Sandbox) | Archived | A small React + Vite surface for exercising AIKit's bounded UI guard. The app is deliberately simple: one screen, token-driven theming, and a labelled control for every interaction. |
| [Aegean-Reforge](https://github.com/AegeanWorks/Aegean-Reforge) | Archived | Aegean Reforge is integrated into AegeanWorks/AIKit. Progressive, evidence-backed Git history auditing and safe repair now ships as reforge/ plus reforge.py. |
| [Foundry](https://github.com/AegeanWorks/Foundry) | Archived | A Keystone extension for faster game creation. It emits canonical target manifests, deterministic Keystone asset packs that Keystone loads through its real registry, and generic asset packs copied from Shooter that a consumer can install as files plus a digest-verified manifest. |
| [Idea-Catcher](https://github.com/AegeanWorks/Idea-Catcher) | Archived | Idea Catcher is integrated into AegeanWorks/AIKit. Repository analysis, idea intake and cross-project integration register now ships as idea_catcher/ plus idea_catcher.py. |
| [Capability-Showcase](https://github.com/AegeanWorks/Capability-Showcase) | Archived | A polished local-first showcase that demonstrates AI-assisted planning, implementation, testing, and resilient CLI design. |
| [Compat-Sample-Headless](https://github.com/AegeanWorks/Compat-Sample-Headless) | Archived | Built for AIKit (ADR-315): headless proof sample for the AI-compat drive contract. |
| [Compat-Sample-UI](https://github.com/AegeanWorks/Compat-Sample-UI) | Archived | Built for AIKit (ADR-315): mock UI sample for the AI-compat drive proof, no runnable interface. |
| [Traceglass](https://github.com/AegeanWorks/Traceglass) | Active | Traceglass is a local Rust terminal workbench for comparing ordered execution traces. |

</details>

<details>
<summary><b>Games &amp; Playable Experiments</b></summary>

| Project | Status | Description |
|---|---|---|
| [Weft](https://github.com/AegeanWorks/Weft) | Archived | A zero-dependency thread-routing puzzle: connect matching spools, cover every cell across 24 chambers and a daily weave. Read-only portfolio reference. |
| [Iris](https://github.com/AegeanWorks/Iris) | Archived | A neon color-mixing puzzle: route red, green and blue beams through rotating mirrors and dye cells, blend exact hues, and light every receiver across three episodes. |
| [Dustline](https://aegeanworks.studio/project.html?repo=Dustline) | Private | Dustline: Survivors is a top-down horde-survival shooter in the spirit of Vampire Survivors: an endless procedural world with open combat arenas, auto-firing weapons, seven maps, nineteen mob types plus NetWatch hunters, five rotating bosses with random affixes plus three mega bosses, a dedicated eight-boss Boss Rush mode, a 10-minute OPS... |
| [Aldervale](https://github.com/AegeanWorks/Aldervale) | Archived | ALDERVALE - a 2.5D medieval RPG with three renderers over one engine: a GPU WebGL2 build, a software pixel build and a dense ASCII terminal build. |
| [MemoryReconstruction](https://github.com/AegeanWorks/MemoryReconstruction) | Active | A top-down action roguelike about rebuilding a shattered world from lost memories. |
| [Crypt-Crawler](https://github.com/AegeanWorks/Crypt-Crawler) | Archived | Tactical turn-based web dungeon crawler with procedural levels, Normal/Hard difficulty, class passives, status combos, per-floor omens, a turn-cost trap search and disarm, mimic chests, a two-way merchant, seed replay, five-slot equipment, side-by-side loot comparison, filterable inventory, a persistent lore codex, branching soul... |
| [Cyberpulse](https://github.com/AegeanWorks/Cyberpulse) | Archived | CyberPulse is a retro-cyberpunk terminal hacking simulation game designed around empirical behavioral psychology: procedural puzzle nodes, seeded side-subnet hosts, ICE defenses, push-your-luck extraction, persistent career progression and a five-act story campaign, played in the terminal or the Web Cyberdeck. |
| [Fold](https://github.com/AegeanWorks/Fold) | Archived | A small 4x4 tile-merge game you run on your own machine: one Python process, a browser page, no third-party dependencies, no account and no network calls. Slide the grid, join matching tiles, and chase 2048. The server owns the rules; the browser only renders the snapshot it returns. |
| [Prism-Relay](https://github.com/AegeanWorks/Prism-Relay) | Archived | A neon light-routing puzzle game: rotate mirrors and splitters, split beams through prisms, fold space through portals, and charge every receiver across four episodes. |
| [Voidfarer](https://github.com/AegeanWorks/Voidfarer) | Archived | Zero-dependency space flight and exploration simulator: autonomous deep-space fleet, procedural galaxy, Windows cockpit. Free personal play under AGL-1.1; commercial use under ACL-1.0. |
| [Keystone](https://github.com/AegeanWorks/Keystone) | Archived | Game-agnostic 3D engine core in Rust: deterministic headless rendering with an optional wgpu GPU tier, scene graph, meshes, fixed-step simulation, animation, navigation, and audio. No display required for the default engine. |
| [Shooter](https://github.com/AegeanWorks/Shooter) | Archived | Fast arena shooter on the Keystone engine. Engine owns render/loop/input/serialization (projects/keystone); this package owns state/rules/scene and loads via --game shooter.game:ShooterGame. |
| [Neon-Dash](https://github.com/AegeanWorks/Neon-Dash) | Archived | Neon Dash is a deterministic 3D obstacle-dodger on the Keystone engine: start from a title screen with your run records, pick a difficulty, dodge tall walls and lane-tracking hunter drones, jump low barriers, chain orb combos and near misses, grab shield/slow/magnet power-ups, clear three checkpoints, and defeat the Warden boss... |
| [Vaultbreak](https://github.com/AegeanWorks/Vaultbreak) | Archived | Multi-floor 3D relic heist game and live subsystem testbed for the Keystone Engine (projects/keystone): 5 Vault Floors, directional stealth vision cones and acoustic hearing, sweeping security cameras, hackable Security Terminal + TileMap.with_cell secret breach, bouncing EMP/Smoke orbs (resolve_sphere_aabb + ray_sphere), crouch... |
| [Beaconfall](https://github.com/AegeanWorks/Beaconfall) | Archived | Beaconfall is a 3D downhill time trial built with Keystone. Drive 400 metres through a pine-lined mountain course, steer around boulders and reach the finish before the clock runs out. No single stationary line avoids every obstacle. |

</details>

---

## Research threads

- **Obesity and incretin regulation** — GLP-1 signaling, hypothalamic circuitry, and falsifiable mechanistic models.
- **Memory integrity** — how agents store, revise, and falsify beliefs without drifting.
- **Neuro-acoustics** — precise entrainment, perceptual safety, and measurable outcomes.
- **Computational cosmology** — lepton mass relations and fluid analogies, kept clearly separated from speculation.
- **Consciousness engineering** — architecture questions treated as engineering constraints, not decoration.

---

## Philosophy

> **Local-first over API dependency.**  
> **Modular over monolithic.**  
> **Structured cognition over prompt chaos.**  
> **Falsification over confident prose.**

---

## Toolbox

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white&labelColor=0B1220" alt="Python">
  <img src="https://img.shields.io/badge/Rust-000000?style=for-the-badge&logo=rust&logoColor=white&labelColor=0B1220" alt="Rust">
  <img src="https://img.shields.io/badge/C%2B%2B-00599C?style=for-the-badge&logo=cplusplus&logoColor=white&labelColor=0B1220" alt="C++">
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white&labelColor=0B1220" alt="TypeScript">
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=0B1220&labelColor=0B1220" alt="JavaScript">
  <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white&labelColor=0B1220" alt="Git">
</p>

---

<!-- aegean:brand-assets:start -->
## 🎨 Brand Assets

> **AI-Generated Brand Artwork.** The banner and logo are **AI-generated brand assets**. They are illustrative and may not literally depict every feature or the full project scope.
<!-- aegean:brand-assets:end -->

## License

AegeanWorks publishes source-available and open-source projects. AL-1.1 for software, AGL-1.1 for games, ASL-1.1 for research, and the Aegean Commercial License 1.0 (ACL-1.0) for commercial use; see [COMMERCIAL.md](COMMERCIAL.md). The browser app builds under `docs/live/` keep their own license: AL-1.1 for apps and AGL-1.1 for games. The vendored Palette build under `docs/editor/` is AL-1.1 for personal use and ACL-1.0 for commercial use. Some repositories keep GNU AGPL-3.0, Apache-2.0 or MIT, and each repository's LICENSE governs. Versions published under GNU AGPL-3.0 keep that grant, including its commercial permissions. The canonical texts and tier table live in this repository's [COMMERCIAL.md](COMMERCIAL.md) and `LICENSES/`, mirrored in the archived [Aegean-Licensing license catalog](https://github.com/AegeanWorks/Aegean-Licensing/blob/main/licenses/CATALOG.md). A commercial certificate can be checked against the public register at [aegeanworks.github.io/AegeanWorks/verify.html](https://aegeanworks.studio/verify.html).

---

## Social

We publish build-in-public updates about new systems, research notes and releases on X. Posts go through the studio's own X manager in `tools/social/`: topic, evidence, media, spam and approval gates run before anything is published, and compose is reviewed before an armed click.

- **Studio** — [@AegeanWorks](https://x.com/AegeanWorks)
- **Founder** — [@aegean_E](https://x.com/aegean_E) · [@_aegean_](https://x.com/_aegean_)

---

## Connect

- **Website** — [aegeanworks.github.io/AegeanWorks](https://aegeanworks.studio/)
- **Install and offline** — the site is installable and caches its shell, project snapshot and trust pages for offline reading.
- **Security** — [security.html](https://aegeanworks.studio/security.html)
- **Privacy** — [privacy.html](https://aegeanworks.studio/privacy.html)
- **Accessibility** — [accessibility.html](https://aegeanworks.studio/accessibility.html)
- **GitHub** — [@AegeanWorks](https://github.com/AegeanWorks)
- **X** — [@AegeanWorks](https://x.com/AegeanWorks), [@aegean_E](https://x.com/aegean_E), [@_aegean_](https://x.com/_aegean_)
- **Commercial licensing** — [aegean-licensing@proton.me](mailto:aegean-licensing@proton.me)

<p align="center"><sub>Built in public, one inspectable system at a time.</sub></p>

---

## Cold-Start Quick Reference

- **Runtime Prerequisites**: Git 2.30+, Python 3.10+ (standard library only), and Node 20+ for the Node parity gates.

**Canonical Regression Shield Gate**:
```bash
python -m unittest discover -s tests
```

**Browser-Verifier Parity Gate**:
```bash
node tests/verify/run-tests.mjs
```

**Live-Atlas Parity Gate**:
```bash
node tests/atlas/run-tests.mjs
```

**Project-Page Parity Gate**:
```bash
node tests/project/run-tests.mjs
```

**Live-Catalog Parity Gate**:
```bash
node tests/live/run-tests.mjs
```

The Python suite and the four Node parity suites run in GitHub Actions on every push and pull request (`.github/workflows/tests.yml`). The Node suites pin the browser verifier, the live GitHub atlas, the README renderer and the live catalog to the same rules as the Python code. A scheduled `media.yml` run pulls logos, social previews and repository captures, regenerates the manifests and commits them when a repository changed. A scheduled `live.yml` run copies the browser app builds, enforces their static contract, and records their versions and commits.

### What's Inside

```text
AegeanWorks/
├── README.md                <- Profile and public project atlas
├── LICENSE                  <- Aegean License 1.1 (AL-1.1): free personal use
├── COMMERCIAL.md            <- Licensing tiers and ACL-1.0 commercial terms
├── LICENSES/                <- Pinned license text for REUSE metadata
│   ├── LicenseRef-AL-1.1.txt
│   ├── LicenseRef-AGL-1.1.txt <- Live app and game builds
│   └── LicenseRef-ASL-1.1.txt <- Live research tool builds
├── REUSE.toml               <- REUSE aggregate license annotations
├── .gitignore               <- Git and AIKit transient-state exclusions
├── .gitattributes           <- Byte-stable checkouts for hashed browser builds
├── package.json             <- Node module marker for the browser-core parity suites
├── catalogue_exceptions.py  <- Shared catalogue policy and exception ledger loader
├── assets/
├── docs/                    <- Static GitHub Pages site and its assets
│   ├── .nojekyll            <- Serve files exactly as committed
│   ├── CNAME                <- The custom domain the Pages site serves on
│   ├── 404.html             <- Branded not-found page
│   ├── index.html           <- Studio profile and public project atlas
│   ├── project.html         <- Local project dossier (metadata and README excerpt)
│   ├── project-core.js      <- Pure README block and repository lookup rules
│   ├── project.js           <- Dossier fetch and safe text rendering
│   ├── lightbox-core.js     <- Pure viewer index and counter rules
│   ├── lightbox.js          <- Dialog viewer: navigation, focus and metadata
│   ├── live.html            <- Redirect to the play.html address
│   ├── live-core.js         <- Pure manifest, lookup and version-label rules
│   ├── live.js              <- Catalog rendering, player and URL state
│   ├── live-home.js         <- Homepage live app cards
│   ├── live.json            <- Synced app versions, commits and digests
│   ├── play.html            <- Live app catalog and fullscreen player
│   ├── live/                <- Versioned builds, screenshots and slider data
│   ├── licensing/           <- Bundled register, terms and agreement snapshot for the browser verifier
│   ├── editor.html          <- Palette image editor workbench
│   ├── editor/              <- Vendored Palette build and content-hash manifest
│   ├── media/               <- Dossier logos, social previews and screenshots
│   ├── assets/              <- Site-only images (private-game teaser screenshots)
│   ├── atlas-snapshot.json  <- Static fallback for the atlas and dossiers
│   ├── verify.html          <- Public certificate verifier (certificate stays local)
│   ├── verify-core.js       <- Shared format-2 canonicalization and checks
│   ├── verify.js            <- Browser UI and canonical register fetch
│   ├── atlas-core.js        <- Pure live-atlas validation, inference and sync planning
│   ├── atlas.js             <- GitHub API fetch, cache and DOM reconciliation
│   ├── app.js               <- Navigation, filtering, reveal and service-worker registration
│   ├── sw-client.js         <- Shell update check, reload and stale-cache recovery
│   ├── sw.js                <- Cached shell, offline fallback and API cache
│   ├── offline.html         <- Branded offline page
│   ├── styles.css           <- Zero-dependency design system
│   ├── favicon.svg          <- Site mark
│   ├── icon-192.png         <- Install icon
│   ├── icon-512.png         <- Install icon
│   ├── apple-touch-icon.png <- iOS home-screen icon
│   ├── og.png               <- Social card
│   ├── robots.txt           <- Crawler rules
│   ├── sitemap.xml          <- Indexed pages
│   ├── security.html        <- Security model and disclosure
│   ├── privacy.html         <- Data handling and third-party requests
│   ├── accessibility.html   <- WCAG commitment, limits and feedback
│   ├── .well-known/
│   │   └── security.txt     <- RFC 9116 disclosure metadata
│   └── site.webmanifest     <- Web app manifest
├── .github/
│   ├── FUNDING.yml          <- Sponsorship configuration
│   └── workflows/
│       ├── tests.yml        <- CI regression gate on every push
│       ├── media.yml        <- Weekly refresh of logos, previews and captures
│       └── live.yml    <- Weekly refresh of the browser app builds
├── .aikit/
│   ├── project.json         <- Project identity and test command
│   ├── media.json           <- Reviewed brand media state and approvals
│   ├── catalogue-exceptions.json <- Reviewed route / omit / no-artwork exceptions
│   ├── guidelines.md        <- Project-only rules
│   ├── decisions.md         <- ADR register
│   ├── codebase_map.md      <- Generated AST symbol catalog
│   ├── task_ledger.json     <- Delivery ledger
│   ├── task_ledger_archive.jsonl <- Archived delivery checkpoints
│   ├── ui.json              <- Bounded UI surfaces and their evidence digests
│   ├── ui_history.json      <- Reviewed UI task history
│   └── reforge.json         <- Progressive audit run state and applied findings
├── tools/
│   ├── build_dossier_media.py  <- Fetches, optimizes and verifies dossier media
│   ├── build_game_teasers.py <- Registers, ingests, verifies and syncs private-game teasers
│   ├── build_sitemap.py   <- Generates the sitemap from static pages and the project catalogue
│   ├── sync_editor.py     <- Copies and verifies the Palette editor build
│   ├── sync_live_apps.py  <- Copies and verifies the browser app builds
│   └── social/            <- Studio X manager: gates, media pipeline, browser publish
└── tests/
    ├── test_profile.py      <- Content, metadata and link integrity tests
    ├── test_catalogue_exceptions.py <- Exception ledger and media-skip contract
    ├── test_game_teasers.py <- Teaser pipeline contract: register, ingest, check, sync
    ├── test_social_manager.py <- Social gates: topic, evidence, media, spam, approval
    ├── test_social_browser.py <- Browser publish: package, compose-only, armed click
    ├── test_social_review.py <- Aesthetic review: distortion, size, sharpness blocks
    ├── test_sync_live_digest.py <- Live build digest and retention tests
    ├── test_sync_editor_digest.py <- Editor line-ending and binary digest tests
    ├── live/
    │   └── run-tests.mjs     <- Live catalog and version-label parity
    ├── metadata/
    │   └── repositories.json <- GitHub title, topic and description snapshot
    ├── vectors/
    │   └── verification-vector.json <- Known-answer certificate fixture
    ├── verify/
    │   └── run-tests.mjs    <- Browser-verifier parity suite
    ├── atlas/
    │   └── run-tests.mjs    <- Live GitHub atlas parity suite
    └── project/
        └── run-tests.mjs    <- README-rendering parity suite
```

<!-- aegean:screenshots:start -->
## Screenshots

<a href="https://github.com/AegeanWorks/AegeanWorks/commit/ea26791"><img src="assets/screenshots/2026-11-03-home.png" alt="AegeanWorks home at 2026-11-03"></a>

<a href="https://github.com/AegeanWorks/AegeanWorks/commit/ea26791"><img src="assets/screenshots/2026-11-03-live.png" alt="AegeanWorks live catalog at 2026-11-03"></a>

*commit `ea26791` · 2026-11-03 · viewport 1440x900 · home plus live catalog*
<!-- aegean:screenshots:end -->
