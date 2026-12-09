<!-- BEGIN:hero -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="880" alt="Victor Ferreira (v1cferr). AI Systems Analyst at FAI·UFSCar. I take AI from prototype to production. Focus: AI Engineering, LLMOps, RAG/GraphRAG, Agents, MCP, Local LLMs, Structured outputs.">
</picture>
<!-- END:hero -->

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

  focus    = [
    "AI Engineering" "LLMOps" "RAG/GraphRAG" "Agents" "MCP" "Local LLMs"
    "Structured outputs"
  ];
  projects = [ "dotfiles" "portfolio-weblog" "imobos" ];  # linked below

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

- **[dotfiles](https://v1cferr.dev/en-us/projects/dotfiles)**: One NixOS flake describes my machines, so putting exactly my system on another one is easy.
- **[Personal Hub (v1cferr.dev)](https://v1cferr.dev/en-us/projects/portfolio-weblog)**: My personal hub, where versioned, validated content is the source of truth and the site is one view of it.
  <sub>65 merged PRs · 15 ADRs · 121 e2e tests · Lighthouse 100 on desktop</sub>
- **[imobos](https://v1cferr.dev/en-us/projects/imobos)** · *archived*: One place that tells a real estate broker who needs attention today, why, and the next action.

Every project, with its case study: [v1cferr.dev/projects](https://v1cferr.dev/en-us/projects)
<!-- END:projects -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/reproducible.svg">
  <img src="assets/reproducible-light.svg" width="880" alt="The same flake.lock, built six years apart, resolving to the identical /nix/store path">
</picture>

<!-- BEGIN:contact -->
[v1cferr.dev](https://v1cferr.dev) · [setup](https://v1cferr.dev/en-us/setup) · [LinkedIn](https://www.linkedin.com/in/v1cferr) · [CV](https://v1cferr.dev/cv/victor-ferreira.pdf) · [dev.victorferreira@gmail.com](mailto:dev.victorferreira@gmail.com)
<!-- END:contact -->

<!--
A language/stats card can go here, e.g.:
https://github-readme-stats.vercel.app/api/top-langs/?username=v1cferr&layout=compact&langs_count=8&hide=html,css,tex&hide_border=true
Left out on purpose: the public instance is frequently rate-limited and renders as a
broken image, which reads worse than no card at all. Self-host it if you want it back.
-->
