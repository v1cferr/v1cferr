<!-- BEGIN:hero -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="880" alt="Victor Ferreira (v1cferr). AI Systems Analyst at FAI·UFSCar. I take AI from prototype to production. Focus: Build: Multi-agent systems, Enterprise AI agents, Generative UI, MCP · A2A; Ship: AI Engineering, LLMOps, Evals, Guardrails, Structured outputs; Ground: RAG/GraphRAG, Context engineering, Model routing, Self-hosted inference; Daily: Agentic dev environments, AI coworkers.">
</picture>
<!-- END:hero -->

<!-- BEGIN:contact -->
<a href="https://v1cferr.dev"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/contact/site-dark.svg"><img src="assets/contact/site-light.svg" height="36" alt="v1cferr.dev, my personal hub"></picture></a>
<a href="https://www.linkedin.com/in/v1cferr"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/contact/linkedin-dark.svg"><img src="assets/contact/linkedin-light.svg" height="36" alt="LinkedIn"></picture></a>
<a href="https://v1cferr.dev/cv/victor-ferreira.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/contact/cv-dark.svg"><img src="assets/contact/cv-light.svg" height="36" alt="CV (PDF)"></picture></a>
<a href="mailto:dev.victorferreira@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/contact/email-dark.svg"><img src="assets/contact/email-light.svg" height="36" alt="Email: dev.victorferreira@gmail.com"></picture></a>
<!-- END:contact -->

<!-- BEGIN:module -->
```nix
{ pkgs, ... }:

{
  victor = {
    name     = "Victor Ferreira";
    handle   = "v1cferr";
    role     = "AI Systems Analyst";
    at       = "FAI·UFSCar";
    location = "São Carlos, SP, Brazil";
  };

  environment.systemPackages = with pkgs; [ python313 typescript nix gleam ];

  stack = {
    backend  = [ "FastAPI" "SQLAlchemy 2.0 (async)" "Alembic" "PostgreSQL" ];
    frontend = [ "Next.js (App Router)" "React" "Tailwind" ];
    ai       = [ "RAG" "Ollama" "MCP" ];
    infra    = [ "NixOS" "Docker Compose" "Caddy" "Playwright" "Azure (Bicep)" ];
  };

  focus    = {
    build  = [ "Multi-agent systems" "Enterprise AI agents" "Generative UI" "MCP · A2A" ];
    ship   = [ "AI Engineering" "LLMOps" "Evals" "Guardrails" "Structured outputs" ];
    ground = [ "RAG/GraphRAG" "Context engineering" "Model routing" "Self-hosted inference" ];
    daily  = [ "Agentic dev environments" "AI coworkers" ];
  };
  projects = [ "dotfiles" "fai-meet" "portfolio-weblog" ];  # linked below

  now  = [
    "Writing on the weblog: moving from Arch Linux to NixOS"
  ];
  next = [
    "Publish a Nix package or flake for the community"
  ];

  networking.hostName = "nixos-kingston";  # Arc B580, btrfs, Secure Boot with my own keys

  programs.llm = {
    enable   = true;
    provider = "ollama";
    local    = true;         # nothing leaves the machine
    trust    = "proposals";  # a model is never the source of a fact
  };

  meta = {
    homepage     = "https://v1cferr.dev";
    setup        = "https://v1cferr.dev/en-us/setup";
    linkedin     = "https://www.linkedin.com/in/v1cferr";
    cv           = "https://v1cferr.dev/cv/victor-ferreira.pdf";
    email        = "dev.victorferreira@gmail.com";
    lastModified = "2026-12-09";  # read from git, the way a flake.lock is
  };
}
```
<!-- END:module -->

<!-- BEGIN:projects -->
### Featured work

<a href="https://v1cferr.dev/en-us/projects/dotfiles"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/dotfiles-dark.svg"><img src="assets/projects/dotfiles-light.svg" width="32%" alt="dotfiles (active, personal): One NixOS flake describes my machines, so putting exactly my system on another one is easy. 2 NixOS hosts · 3 devices as data · 188 modules · 22 ADRs. Built with Nix, NixOS, Home Manager, Hyprland, sops-nix, GitHub Actions, Linux, Arch Linux. Languages: Nix 38%, QML 34%, Python 13%, TypeScript 9%, Shell 4%, Lua 2%." title="dotfiles: Nix, NixOS, Home Manager, Hyprland, sops-nix, GitHub Actions, Linux, Arch Linux"></picture></a>
<a href="https://v1cferr.dev/en-us/projects/fai-meet"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/fai-meet-dark.svg"><img src="assets/projects/fai-meet-light.svg" width="32%" alt="FAI Meet (active, professional): Record a meeting, or send a recording, and get back the transcript, a summary and the minutes. 167 pytest + 105 Vitest · 32 ADRs · v0.8.2. Built with Python, FastAPI, faster-whisper, Ollama, LiteLLM, Open WebUI, PostgreSQL, Tauri, React, Astro, Docker, GitLab CI." title="FAI Meet: Python, FastAPI, faster-whisper, Ollama, LiteLLM, Open WebUI, PostgreSQL, Tauri, React, Astro, Docker, GitLab CI"></picture></a>
<a href="https://v1cferr.dev/en-us/projects/portfolio-weblog"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/portfolio-weblog-dark.svg"><img src="assets/projects/portfolio-weblog-light.svg" width="32%" alt="Personal Hub (v1cferr.dev) (active, personal): My personal hub, where versioned, validated content is the source of truth and the site is one view of it. 65 merged PRs · 15 ADRs · 121 e2e tests · Lighthouse 100 on desktop. Built with Next.js, React, TypeScript, Tailwind CSS, Nix, Vercel, GitHub Actions. Languages: TypeScript 93%, MDX 4%, CSS 2%, Other 1%." title="Personal Hub (v1cferr.dev): Next.js, React, TypeScript, Tailwind CSS, Nix, Vercel, GitHub Actions"></picture></a>

### More projects

<a href="https://v1cferr.dev/en-us/projects/acuttis-point"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/acuttis-point-dark.svg"><img src="assets/projects/acuttis-point-light.svg" width="32%" alt="acuttis-point (active, personal): It asks on my phone before each timekeeping punch, and only punches on its own if I don't answer in time. 292 tests · 14 e2e in Chromium. Built with Gleam, Playwright, Node.js, NixOS, Nix, ntfy, SQLite." title="acuttis-point: Gleam, Playwright, Node.js, NixOS, Nix, ntfy, SQLite"></picture></a>
<a href="https://v1cferr.dev/en-us/projects/kb-onenote"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/kb-onenote-dark.svg"><img src="assets/projects/kb-onenote-light.svg" width="32%" alt="Base de conhecimento do OneNote (active, professional): Asks our OneNote notes in the chat: retrieval plus a time-aware graph of people, work and dates. RAG + temporal graph · 15-question evaluation. Built with Python, Graphiti, FalkorDB, Docling, LiteLLM, Open WebUI, Retrieval-augmented generation (RAG), Prometheus." title="Base de conhecimento do OneNote: Python, Graphiti, FalkorDB, Docling, LiteLLM, Open WebUI, Retrieval-augmented generation (RAG), Prometheus"></picture></a>
<a href="https://v1cferr.dev/en-us/projects/duo-streak-daemon"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/duo-streak-daemon-dark.svg"><img src="assets/projects/duo-streak-daemon-light.svg" width="32%" alt="duo-streak-daemon (active, personal): A bot I built does my daily Duolingo practice, with a local model answering the exercises. 1 run a day · local model, no API quota · declared in Nix. Built with Python, Playwright, Ollama, Gemini API, FastAPI, Next.js, PostgreSQL, SQLite, Docker, Nix, ntfy." title="duo-streak-daemon: Python, Playwright, Ollama, Gemini API, FastAPI, Next.js, PostgreSQL, SQLite, Docker, Nix, ntfy"></picture></a>
<a href="https://v1cferr.dev/en-us/projects/fila-fai"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/fila-fai-dark.svg"><img src="assets/projects/fila-fai-light.svg" width="32%" alt="fila-fai (active, professional): Shares one GPU across every system: priorities, reserved slots and light and heavy lanes, on plain RabbitMQ. v0.6.1 · 4 priority levels · used by the model gateway, Ollama and Docling. Built with Python, RabbitMQ, LiteLLM, Ollama, Docling." title="fila-fai: Python, RabbitMQ, LiteLLM, Ollama, Docling"></picture></a>
<a href="https://v1cferr.dev/en-us/projects/inscricoes-vs-editais"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/inscricoes-vs-editais-dark.svg"><img src="assets/projects/inscricoes-vs-editais-light.svg" width="32%" alt="Inscrições vs Editais (active, professional): Checks each application against its project's call, for People Management, always with human review. 239 tests on FAI's side · every result reviewed. Built with Python, Docling, LiteLLM, Ollama, S3 object storage, Google Drive, Grafana, Docker." title="Inscrições vs Editais: Python, Docling, LiteLLM, Ollama, S3 object storage, Google Drive, Grafana, Docker"></picture></a>
<a href="https://v1cferr.dev/en-us/projects/lattes-automator"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/lattes-automator-dark.svg"><img src="assets/projects/lattes-automator-light.svg" width="32%" alt="Lattes Automator AI (active, professional): Searches, collects and summarizes public Lattes CVs with AI, one by one or in batches, with live progress. 200 commits, 90% mine · 19 test files · CI. Built with Python, FastAPI, Playwright, Next.js, TypeScript, Supabase, Ollama, OpenAI API, Gemini API, Docker." title="Lattes Automator AI: Python, FastAPI, Playwright, Next.js, TypeScript, Supabase, Ollama, OpenAI API, Gemini API, Docker"></picture></a>
<a href="https://v1cferr.dev/en-us/projects/mira"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/mira-dark.svg"><img src="assets/projects/mira-light.svg" width="32%" alt="Mira (active, professional): Documents in, animated HTML deck out: an agent reads, a planner outlines, a deterministic build draws. 7 bounded steps · 19 test files + e2e · local by default. Built with JavaScript, Node.js, D3.js, Three.js, Apache Tika, Ollama, Anthropic API, OpenAI API, Gemini API, Playwright, Docker." title="Mira: JavaScript, Node.js, D3.js, Three.js, Apache Tika, Ollama, Anthropic API, OpenAI API, Gemini API, Playwright, Docker"></picture></a>
<a href="https://v1cferr.dev/en-us/projects/fai-ai-platform"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/fai-ai-platform-dark.svg"><img src="assets/projects/fai-ai-platform-light.svg" width="32%" alt="Plataforma de IA da FAI (active, professional): One GPU server, one model gateway and every service declared as code, for the foundation's AI apps. ~600 commits, 97% mine · ~30 stacks · 19 model routes. Built with LiteLLM, Ollama, vLLM, faster-whisper, Docling, Open WebUI, MLflow, RabbitMQ, Docker, Caddy, Ansible, GitLab CI, Coolify, OpenBao, Prometheus, Grafana." title="Plataforma de IA da FAI: LiteLLM, Ollama, vLLM, faster-whisper, Docling, Open WebUI, MLflow, RabbitMQ, Docker, Caddy, Ansible, GitLab CI, Coolify, OpenBao, Prometheus, Grafana"></picture></a>
<a href="https://v1cferr.dev/en-us/projects/credit-radar"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/credit-radar-dark.svg"><img src="assets/projects/credit-radar-light.svg" width="32%" alt="credit-radar (experimental, personal): My radar for Brazil's credit market rates and my own SCR credit exposure, kept as auditable history. 230 backend tests · 76 e2e with axe · 7 BCB series daily. Built with Python, FastAPI, PostgreSQL, SQLAlchemy, Next.js, TypeScript, Docker, Playwright. Languages: TypeScript 49%, Python 48%, CSS 1%, Other 2%." title="credit-radar: Python, FastAPI, PostgreSQL, SQLAlchemy, Next.js, TypeScript, Docker, Playwright"></picture></a>
<a href="https://v1cferr.dev/en-us/projects/obsidian-rag"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/obsidian-rag-dark.svg"><img src="assets/projects/obsidian-rag-light.svg" width="32%" alt="obsidian-rag (experimental, personal): A chatbot over my Obsidian vault that cites the source note, and nothing leaves the machine. Phase 0 CLI · 4 commands · fits an 8 GB GPU. Built with Python, Ollama, LightRAG, RAG-Anything, Retrieval-augmented generation (RAG), Local LLMs. Languages: Python 100%." title="obsidian-rag: Python, Ollama, LightRAG, RAG-Anything, Retrieval-augmented generation (RAG), Local LLMs"></picture></a>
<a href="https://v1cferr.dev/en-us/projects/comprovantes-pre-check"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/comprovantes-pre-check-dark.svg"><img src="assets/projects/comprovantes-pre-check-light.svg" width="32%" alt="Pré-análise de comprovantes (experimental, professional): Checks receipts before the staff review them; the quality step decides with rules, no LLM in the call. 245 commits · 27 test files · evals · 30 logged decisions. Built with Python, FastAPI, Docling, LiteLLM, RabbitMQ, MLflow, Open WebUI, Docker, GitLab CI." title="Pré-análise de comprovantes: Python, FastAPI, Docling, LiteLLM, RabbitMQ, MLflow, Open WebUI, Docker, GitLab CI"></picture></a>
<a href="https://v1cferr.dev/en-us/projects/spendflow"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/spendflow-dark.svg"><img src="assets/projects/spendflow-light.svg" width="32%" alt="SpendFlow (experimental, personal): AI-powered personal finance I build with a collaborator, for clarity and control over my spending data. 1,781 backend tests · 466 frontend tests · 37 migrations in CI. Built with Next.js, React, TypeScript, Python, FastAPI, Supabase, PostgreSQL, Ollama, Redis, Docker." title="SpendFlow: Next.js, React, TypeScript, Python, FastAPI, Supabase, PostgreSQL, Ollama, Redis, Docker"></picture></a>

Every project, with its case study: [v1cferr.dev/projects](https://v1cferr.dev/en-us/projects)
<!-- END:projects -->

<!-- BEGIN:weblog -->
### Latest from the weblog

- `2026-11-28` [I bought one Anthropic share on its first day](https://v1cferr.dev/en-us/weblog/one-anthropic-share)
- `2026-11-27` [Personal architecture: the lion and the USB](https://v1cferr.dev/en-us/weblog/personal-architecture-lion-and-usb)
- `2026-11-25` [How this site is built](https://v1cferr.dev/en-us/weblog/how-this-site-is-built)

An engineering journal: what I build, how it works and what I learned. [All posts](https://v1cferr.dev/en-us/weblog)
<!-- END:weblog -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/languages-dark.svg">
  <img src="assets/languages-light.svg" width="880" alt="Languages by bytes of code across my public repositories; the card's own text lists each share">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/reproducible.svg">
  <img src="assets/reproducible-light.svg" width="880" alt="The same flake.lock, built six years apart, resolving to the identical /nix/store path">
</picture>
