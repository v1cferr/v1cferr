<!-- BEGIN:hero -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="880" alt="Victor Ferreira (v1cferr). AI Systems Analyst at FAI·UFSCar. I take AI from prototype to production. Focus: AI Engineering, LLMOps, RAG/GraphRAG, Agents, MCP, Local LLMs, Structured outputs.">
</picture>
<!-- END:hero -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/reproducible.svg">
  <img src="assets/reproducible-light.svg" width="880" alt="The same flake.lock, built six years apart, resolving to the identical /nix/store path">
</picture>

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

  projects = {
    dotfiles      = "this machine, declared";
    grad-radar    = "19 official sources, swept twice a day";
    acuttis-point = "a timeclock that asks before it acts";
    obsidian-rag  = "RAG over my own notes, all local";
  };

  networking.hostName = "nixos-kingston";

  hardware = {
    cpu  = "Intel i5-11400";
    gpu  = "Intel Arc B580";                    # open xe driver, Mesa, no CUDA
    disk = "Kingston KC3000, btrfs subvolumes";
    boot = "GRUB, dualboot, Secure Boot signed with my own keys";
  };

  programs.llm = {
    enable   = true;
    provider = "ollama";
    local    = true;         # nothing leaves the machine
    trust    = "proposals";  # a model is never the source of a fact
  };

  meta = {
    homepage     = "https://v1cferr.dev";
    setup        = "https://v1cferr.dev/en-us/setup";
    linkedin     = "https://linkedin.com/in/v1cferr";
    email        = "dev.victorferreira@gmail.com";
    lastModified = "2026-09-20";  # read from git, the way a flake.lock is
  };
}
```

[v1cferr.dev](https://v1cferr.dev) · [setup](https://v1cferr.dev/en-us/setup) · [LinkedIn](https://www.linkedin.com/in/v1cferr/) · [dev.victorferreira@gmail.com](mailto:dev.victorferreira@gmail.com)

<!--
A language/stats card can go here, e.g.:
https://github-readme-stats.vercel.app/api/top-langs/?username=v1cferr&layout=compact&langs_count=8&hide=html,css,tex&hide_border=true
Left out on purpose: the public instance is frequently rate-limited and renders as a
broken image, which reads worse than no card at all. Self-host it if you want it back.
-->
