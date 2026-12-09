@AGENTS.md

Claude Code-specifiek: `.claude/skills`, `.claude/commands` en `.claude/rules` zijn symlinks naar `.agents/`; de installatie-guard staat in `.claude/settings.json`.

Terugval: is `.claude/rules` geen map (een checkout zonder symlinks), lees dan bij de start elke rule met `alwaysApply: true` uit `.agents/rules/`, en bij een bestand de rule waarvan `paths` erop past.
