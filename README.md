# Apple Icon Designer

`apple-icon-designer` is a Codex skill for designing and shipping native Apple platform app icons.

It covers the full workflow:

- designer-style exploration sheets before finalizing a direction
- generated PNG layer handling for foreground objects, liquid/effects, brackets, glyphs, shadows, and menu bar variants
- Icon Composer `.icon` packages for iOS, iPadOS, macOS, watchOS, and App Store use
- default, dark, clear, and tinted Liquid Glass rendition verification where supported
- `actool` compilation for installed app bundles, especially SwiftPM/custom macOS apps

## Install

```bash
npx skills add dobby/apple-icon-designer
```

Install only this skill when a repo contains multiple skills:

```bash
npx skills add dobby/apple-icon-designer --skill apple-icon-designer
```

## Quick Usage

Ask Codex to use the skill:

```text
Use $apple-icon-designer to redesign this app icon. Start with a design exploration sheet, then build the chosen direction as generated PNG layers in an Icon Composer package.
```

Export Icon Composer renditions from an installed skill:

```bash
skills/apple-icon-designer/scripts/export_icon_renditions.py \
  path/to/AppIcon.icon \
  --platform macOS \
  --output /tmp/icon-renders
```

Compile Icon Composer assets for a custom macOS app bundle:

```bash
skills/apple-icon-designer/scripts/compile_icon_assets.py \
  path/to/AppIcon.icon \
  --platform macosx \
  --minimum-deployment-target 14.0 \
  --app-icon AppIcon \
  --output /tmp/compiled-icon
```

## Repository Layout

- `skills/apple-icon-designer/SKILL.md` - agent workflow instructions
- `skills/apple-icon-designer/references/icon-composer.md` - Icon Composer, ictool, and actool notes
- `skills/apple-icon-designer/scripts/export_icon_renditions.py` - helper to export Default/Dark/Clear/Tinted renditions and contact sheets
- `skills/apple-icon-designer/scripts/compile_icon_assets.py` - helper to compile `.icon` packages into asset catalogs
- `skills/apple-icon-designer/agents/openai.yaml` - UI metadata

## Requirements

- macOS with Xcode for Icon Composer, `ictool`, `actool`, and `assetutil`
- ImageMagick (`magick`) for contact sheets and common image operations
- Python 3 for helper scripts

The skill can still guide design exploration without Xcode, but final installed-icon verification requires Apple's icon tooling.
