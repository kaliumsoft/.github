# Kalium desktop themes

Windows personalization, Chrome and Windows Terminal themes using the brand palette: ink `#17122B`, cobalt `#2233A6`, lilac `#C9A4F4`, and the website's mist text `#EFE4FC`.

## Windows 10 / 11

Extract `kalium-windows.zip`. Open PowerShell in the extracted folder and run:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Install.ps1
```

The installer copies the theme and wallpaper into `%LOCALAPPDATA%\Microsoft\Windows\Themes\Kalium`, then opens the theme. It needs no administrator privileges. The execution policy override applies only to this PowerShell process.

For a manual installation, create that folder, copy `Kalium.theme` and `wallpaper.png` into it, then double-click the copied theme file.

The desktop centers the existing Kalium cobalt-and-lilac brand banner on an ink background. The accent is lilac; Windows and supported apps use dark mode. In **Settings → Personalization → Colors**, enable accent colors on title bars and window borders if desired. Windows controls the actual dark surface colors; a native theme cannot force every app or the taskbar to the exact ink color. The centered banner may crop on displays narrower than 1500 pixels.

To undo, choose another theme under **Settings → Personalization → Themes**. Once another theme is active, you can delete the installed `Kalium` folder.

### Why File Explorer does not match

File Explorer's content area, navigation pane and toolbar use Windows' built-in light or dark colors. This standard `.theme` file cannot replace them with the Kalium palette. If Explorer remains light, select **Settings → Personalization → Colors → Choose your mode → Dark**. That gives Explorer Windows' dark colors, not the custom ink background. Accent colors on title bars and borders also depend on the Windows version and window style.

Customizing Explorer's interior requires a different approach, such as a Windows contrast theme (which changes colors across applications and may simplify controls) or third-party visual-style tools. Neither is included in this package.

## Chrome desktop

1. Extract `kalium-chrome.zip` into a folder you will keep.
2. Open `chrome://extensions` and enable **Developer mode**.
3. Click **Load unpacked** and select the folder containing `manifest.json`.

The theme uses a cobalt tab strip, ink active tab and toolbar, lilac icons, and an ink new-tab page. It requests no permissions and contains no scripts. Chrome controls some surfaces and may vary their appearance between releases. Themes do not recolor websites.

To undo, open **Settings → Appearance → Theme → Reset to default**.

## Windows Terminal

Extract `kalium-terminal.zip`. `Kalium.json` contains one color scheme, not a complete Terminal settings file.

1. In Windows Terminal, open **Settings → Open JSON file** and back up that file.
2. Add the entire object from `Kalium.json` as an entry inside the top-level `"schemes": []` array. Separate existing entries with a comma. Keep all existing settings.
3. Save, then open **Settings → Profiles → Defaults → Appearance**, choose **Kalium - Ink & Lilac** under **Color scheme**, and save. Individual profiles with their own scheme override the default; select Kalium in those profiles too.

Alternatively, set `"colorScheme": "Kalium - Ink & Lilac"` inside the existing `"profiles" → "defaults"` object in your settings JSON.

The scheme uses exact ink, mist, lilac and cobalt for its background, text, cursor and selection. Its 16 ANSI colors extend the palette so errors, warnings and success output remain distinct. ANSI blue is lighter than brand cobalt for readability on ink. Programs that emit their own true-color values can override these colors. This scheme colors terminal content; it does not recolor File Explorer or Terminal's tab strip. For exact background colors, use 100% profile opacity and remove any profile background image.

To undo, choose your previous color scheme. You can then remove the Kalium entry from `schemes`.

Format: [Microsoft Windows Terminal color schemes](https://learn.microsoft.com/en-us/windows/terminal/customize-settings/color-schemes).

## Source and packaging

The folders beside this file are the unpacked sources. The Windows wallpaper is an unchanged copy of `brand/social/x-header-1500x500.png`; copy it again when that brand asset changes. Recreate the ZIP files from each platform folder after editing its files.

Formats: [Microsoft theme file reference](https://learn.microsoft.com/en-us/windows/win32/controls/themesfileformat-overview) and [Chrome theme reference](https://developer.chrome.com/docs/extensions/develop/ui/themes).

Files were checked structurally on Linux. Applying the themes still needs a Windows desktop, Windows Terminal and a desktop Chrome installation.
