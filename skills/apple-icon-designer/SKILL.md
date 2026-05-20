---
name: apple-icon-designer
description: Design, generate, refine, compile, verify, and install native Apple platform app icons for iOS, iPadOS, macOS, and watchOS using design exploration sheets, generated PNG layers, Icon Composer .icon packages, ictool previews, and actool/Xcode asset compilation. Use when the user asks to create or redesign an Apple app icon, generate icon directions, create a design sheet, refine a chosen direction, separate transparent foreground layers, support default/dark/clear/tinted Liquid Glass modes, edit or validate a .icon package, export Icon Composer renditions, build menu bar glyphs, or update an installed app icon.
---

# Apple Icon Designer

Use this skill to produce real Apple platform icons, not mockups that merely look icon-like. Keep the design process visible, but use Apple's icon pipeline for the final artifact.

## Workflow

1. Inspect the app before designing:
   - Read the current icon source, usually an `.icon` package, `Assets.xcassets/AppIcon`, `.icns`, or app build script.
   - Review app screenshots or run the app to understand color, contrast, texture, platform, and brand feel.
   - Note the primary metaphor, silhouette, menu bar/watch constraints, and colors that must survive at small sizes.

2. Start with a design exploration sheet:
   - Generate a single sheet first, not one isolated final icon.
   - Include the current icon when available, rough sketches, and 6-10 labeled directions.
   - Vary metaphor, silhouette, palette, depth, foreground density, platform fit, and material treatment.
   - Keep annotations short, like a designer board: `dark glass`, `heavy base`, `focus brackets`, `single-line glyph`, `foreground only`.
   - Ask for or infer a preferred direction, then create refined variations around that direction.

3. Lock the chosen artwork:
   - When the user validates a generated visual, treat that exact raster image as the source of truth.
   - Do not redraw, reinterpret, simplify, or "clean up" approved artwork with SVG, Swift, AppKit, CoreGraphics, Canvas, or other procedural drawing.
   - Allowed raster operations are only mechanical: crop, trim, scale, extend canvas, alpha cleanup, minor color/level adjustment, preview sheets, and format conversion.
   - If transparency is needed, generate or extract a transparent PNG. If transparent generation fails, use a solid chroma background and key it carefully.

4. Build final artwork as Icon Composer layers:
   - Use generated bitmap PNGs for visual layers. Typical layers are foreground object, liquid/effect, brackets/glyph, and optional shadows.
   - Keep foreground layers on transparent 1024x1024 canvases unless a platform-specific size is required.
   - Let Icon Composer own the system backplate, rounded shape, Liquid Glass treatment, and appearance behavior whenever possible.
   - Configure the default backplate/fill as Icon Composer color or gradient metadata, not as a baked plate image, unless the user explicitly wants a custom image background.
   - Do not bake rounded corners, system highlights, glass plate shine, or the whole app squircle into layer PNGs.

5. Preview before compiling:
   - Export actual Icon Composer renditions with `ictool`, not hand-composited guesses.
   - For iOS/iPadOS/macOS, inspect default, dark, clear, and tinted previews. For watchOS, inspect the watch preview because there are no appearance variants.
   - If the user requests a gated workflow, show each source asset, then a combined layer preview, then Icon Composer previews before touching the app.

6. Compile and install with the platform build pipeline:
   - For Xcode projects, add the `.icon` file to the project and set the app icon target setting to the `.icon` filename without extension.
   - For hand-built macOS bundles or SwiftPM apps, compile the `.icon` package with `actool` and copy the produced `Assets.car`, generated `.icns`, and partial plist icon keys into the app bundle.
   - Do not treat `ictool --export-image` previews or a loose copied `.icon` folder as proof that the installed app icon is valid.
   - Install/run only after the compiled asset path is verified.

## Hard Rules

- Never use SVG as the production source for Apple app icon artwork.
- Never use Swift, AppKit, CoreGraphics, HTML Canvas, or other code drawing to recreate approved production icon art.
- Never substitute a procedural redraw for a user-approved generated bitmap.
- Never bake Icon Composer's rounded plate into a PNG layer for a Liquid Glass icon.
- Never claim a legacy `.icns` fallback supports default/dark/clear/tinted adaptive behavior. It does not.
- Never ship a hand-built macOS app with only `CFBundleIconName` and a loose `.icon` package; compile the asset catalog or the installed icon can be blank or stale.
- Keep menu bar icons separate from app icons: use a simple monochrome outline template, usually white-on-transparent or black-on-transparent depending on the asset pipeline.

## Useful Commands

Read `references/icon-composer.md` before editing `.icon` JSON, debugging Icon Composer renditions, or wiring a hand-built macOS app.

Export renditions and a contact sheet:

```bash
python3 skills/apple-icon-designer/scripts/export_icon_renditions.py \
  /path/to/AppIcon.icon \
  --platform macOS \
  --output /tmp/icon-renders
```

Compile a `.icon` package with `actool`:

```bash
python3 skills/apple-icon-designer/scripts/compile_icon_assets.py \
  /path/to/AppIcon.icon \
  --platform macosx \
  --minimum-deployment-target 14.0 \
  --app-icon AppIcon \
  --output /tmp/compiled-icon
```

Common foreground scale operation:

```bash
magick foreground-source.png -resize 840x840 -background none -gravity center -extent 1024x1024 foreground.png
```

Common chroma-key cleanup when transparent generation is unavailable:

```bash
magick foreground-magenta.png -resize 1024x1024 -alpha set -fuzz 28% -transparent '#ff00ff' foreground.png
```
