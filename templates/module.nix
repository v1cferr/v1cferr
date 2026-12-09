{ pkgs, ... }:

{
  victor = {
@identity@
  };

  environment.systemPackages = with pkgs; [ python313 typescript nix gleam ];

  stack = {
    backend  = [ "FastAPI" "SQLAlchemy 2.0 (async)" "Alembic" "PostgreSQL" ];
    frontend = [ "Next.js (App Router)" "React" "Tailwind" ];
    ai       = [ "RAG" "Ollama" "MCP" ];
    infra    = [ "NixOS" "Docker Compose" "Caddy" "Playwright" "Azure (Bicep)" ];
  };

  focus    = @focus@;
  projects = @projects@;  # linked below

  now  = [
@now@
  ];
  next = [
@next@
  ];

  networking.hostName = "nixos-kingston";  # Arc B580, btrfs, Secure Boot with my own keys

  programs.llm = {
    enable   = true;
    provider = "ollama";
    local    = true;         # nothing leaves the machine
    trust    = "proposals";  # a model is never the source of a fact
  };

  meta = {
@meta@
    lastModified = "@lastModified@";  # read from git, the way a flake.lock is
  };
}
