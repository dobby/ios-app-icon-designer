# iOS App Icon Designer

`ios-app-icon-designer` is a Codex skill for designing and shipping native iOS app icons.

It covers the full workflow:

- designer-style icon exploration sheets before finalizing a direction
- generated foreground/background layer handling
- iOS 26 Icon Composer `.icon` packages
- default, dark, tinted, and clear/glass rendition verification
- foreground scaling, chroma-key fallback, grain preservation, and asset-catalog checks

## Install

```bash
npx skills add dobby/ios-app-icon-designer
```

Install only this skill when a repo contains multiple skills:

```bash
npx skills add dobby/ios-app-icon-designer --skill ios-app-icon-designer
```

## Quick Usage

Ask Codex to use the skill:

```text
Use $ios-app-icon-designer to redesign this app icon. Start with a design exploration sheet, then build the chosen direction as layered iOS Icon Composer assets.
```

Export Icon Composer renditions from an installed skill:

```bash
skills/ios-app-icon-designer/scripts/export_icon_renditions.py \
  path/to/AppIcon.icon \
  --output /tmp/icon-renders
```

## Repository Layout

- `skills/ios-app-icon-designer/SKILL.md` - agent workflow instructions
- `skills/ios-app-icon-designer/references/icon-composer.md` - Icon Composer JSON and rendition notes
- `skills/ios-app-icon-designer/scripts/export_icon_renditions.py` - helper to export Default/Dark/Tinted/Clear renditions and contact sheets
- `skills/ios-app-icon-designer/agents/openai.yaml` - UI metadata

## Requirements

- macOS with Xcode for Icon Composer `ictool`
- ImageMagick (`magick`) for contact sheets and common image operations
- Python 3 for the helper script

The skill can still guide design exploration without Xcode, but final iOS `.icon` verification requires Icon Composer tooling.
