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

<a href="https://v1cferr.dev/en-us/projects/dotfiles"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/dotfiles-dark.svg"><img src="assets/projects/dotfiles-light.svg" width="32%" alt="dotfiles (active, personal): One NixOS flake describes my machines, so putting exactly my system on another one is easy. Built with Nix, NixOS, Linux, Arch Linux."></picture></a>
<a href="https://v1cferr.dev/en-us/projects/fai-meet"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/fai-meet-dark.svg"><img src="assets/projects/fai-meet-light.svg" width="32%" alt="FAI Meet (active, professional): Record a meeting, or send a recording, and get back the transcript, a summary and the minutes."></picture></a>
<a href="https://v1cferr.dev/en-us/projects/portfolio-weblog"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/portfolio-weblog-dark.svg"><img src="assets/projects/portfolio-weblog-light.svg" width="32%" alt="Personal Hub (v1cferr.dev) (active, personal): My personal hub, where versioned, validated content is the source of truth and the site is one view of it. 65 merged PRs · 15 ADRs · 121 e2e tests · Lighthouse 100 on desktop. Built with Next.js, React, TypeScript, Tailwind CSS, Nix, Vercel, GitHub Actions."></picture></a>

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
