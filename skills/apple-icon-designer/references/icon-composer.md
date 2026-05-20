# Icon Composer Reference

Use this reference when constructing `.icon` packages, exporting previews, compiling installed app assets, or diagnosing default/dark/clear/tinted icon failures.

## Platform Model

- Icon Composer creates one multilayer file for iOS, iPadOS, macOS, watchOS, and App Store usage.
- iOS/iPadOS/macOS have default, dark, and mono previews. Mono includes clear and tinted options.
- watchOS has no appearance variants to preview.
- The `.icon` filename matters. In Xcode, the target's app icon setting should match the `.icon` filename without the extension.

## Layer Model

- A `.icon` package is a directory with `icon.json` and `Assets/`.
- Put layer image files at `Assets/<name>.png`; root-level asset names resolve reliably.
- Use 1024x1024 PNGs for square icon source layers unless the platform or existing project has a known different source size.
- Layer order in `icon.json` is front-to-back in the current Icon Composer package format.
- Visual layers should be generated bitmap PNGs. Keep them transparent wherever Icon Composer owns the fill/backplate.
- Use separate layers for object, effects, glyphs, and shadows when they need independent appearance behavior.

## Backplate Rules

- Prefer Icon Composer fill/color/gradient metadata for the default backplate.
- Do not include rounded corners, Liquid Glass highlights, system shadows, or plate borders in a PNG layer.
- Use image backgrounds only when the user explicitly wants a custom visual background, such as a textured field that should remain part of the art.
- Hide custom backgrounds in clear/tinted modes when the system material should show through.

## JSON Pattern

This pattern keeps foreground art visible while letting custom backgrounds disappear for clear/tinted previews:

```json
{
  "fill": "automatic",
  "groups": [
    {
      "layers": [
        {
          "glass": false,
          "image-name": "foreground.png",
          "name": "foreground",
          "opacity": 1
        },
        {
          "glass": false,
          "image-name": "background.png",
          "name": "background",
          "opacity-specializations": [
            { "appearance": "dark", "value": 0 },
            { "appearance": "tinted", "value": 0 }
          ]
        },
        {
          "glass": false,
          "image-name": "background-dark.png",
          "name": "background-dark",
          "opacity": 0,
          "opacity-specializations": [
            { "appearance": "dark", "value": 1 },
            { "appearance": "tinted", "value": 0 }
          ]
        }
      ],
      "shadow": { "kind": "neutral", "opacity": 0.5 },
      "translucency": { "enabled": true, "value": 0.5 }
    }
  ],
  "supported-platforms": {
    "circles": ["watchOS"],
    "squares": "shared"
  }
}
```

## Preview With `ictool`

Use Icon Composer's bundled CLI for actual previews:

```bash
ICTOOL="/Applications/Xcode.app/Contents/Applications/Icon Composer.app/Contents/Executables/ictool"
"$ICTOOL" AppIcon.icon --export-image --output-file default.png --platform macOS --rendition Default --width 1024 --height 1024 --scale 1
"$ICTOOL" AppIcon.icon --export-image --output-file dark.png --platform macOS --rendition Dark --width 1024 --height 1024 --scale 1
"$ICTOOL" AppIcon.icon --export-image --output-file clear-light.png --platform macOS --rendition ClearLight --width 1024 --height 1024 --scale 1
"$ICTOOL" AppIcon.icon --export-image --output-file tinted-dark.png --platform macOS --rendition TintedDark --width 1024 --height 1024 --scale 1
```

`ictool --export-image` creates preview PNGs. It does not compile the icon into the form LaunchServices uses for an installed macOS app.

## Compile With `actool`

For Xcode projects, a normal build should compile the `.icon` package. For SwiftPM or custom macOS app bundles, call `actool` directly:

```bash
DEVELOPER_DIR="${DEVELOPER_DIR:-/Applications/Xcode.app/Contents/Developer}" \
xcrun actool AppIcon.icon \
  --compile /tmp/compiled-icon \
  --platform macosx \
  --minimum-deployment-target 14.0 \
  --app-icon AppIcon \
  --output-partial-info-plist /tmp/compiled-icon/asset-info.plist
```

Expected outputs for macOS include:

- `Assets.car`
- `<AppIconName>.icns`
- `asset-info.plist`

For a hand-built macOS `.app`, copy `Assets.car` and the generated `.icns` into `Contents/Resources`, then merge or mirror the icon keys from the partial plist into `Contents/Info.plist`.

Verify the compiled catalog:

```bash
xcrun assetutil --info /path/to/App.app/Contents/Resources/Assets.car
```

Look for entries such as `IconGroup`, `IconImageStack`, `NSAppearanceNameAqua`, `NSAppearanceNameDarkAqua`, and `ISAppearanceTintable` when those appearances are expected.

## Failure Patterns

- Blank installed macOS icon: `.icon` was copied but not compiled into `Assets.car`, or plist icon keys do not match the compiled asset name.
- Stale installed icon: LaunchServices or Dock cache still has the previous app identity; rebuild, reinstall, and relaunch after compiled resources are updated.
- Squircle inside a squircle: a rounded app plate was baked into a fallback `.icns` or PNG layer.
- Dark mode has a colored plate: the backplate was baked into an image layer instead of being Icon Composer metadata or system fill.
- Default mode has no background: the fallback path is foreground-only, or `actool` output was not copied into the app bundle.
- Tinted/clear looks wrong: custom backgrounds were not hidden on the `tinted` appearance path.
