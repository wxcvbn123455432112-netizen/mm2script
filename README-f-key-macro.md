# F-key macro (AutoHotkey v2)

`f-key-macro.ahk`:

| You do      | Macro does                                                              |
|-------------|-------------------------------------------------------------------------|
| Press F     | Holds F down and, at the same moment, taps 2 for exactly 50 ms (once)   |
| Hold F      | Keeps F held the whole time, with no repeated 2 taps                    |
| Release F   | Releases F right away, then presses 1 once                              |

## Setup
1. Install **AutoHotkey v2** from https://www.autohotkey.com (Windows only).
2. Download `f-key-macro.ahk`.
3. Double-click it. A green "H" icon shows in the system tray while it runs.
4. Optional: right-click it, choose *Run as administrator* if the game runs as admin.
5. The macro only works while Roblox (`RobloxPlayerBeta.exe`) is the active window.
   To use it everywhere, set
   `TARGET_WINDOW := ""`.

## Controls
- **F8**: turn the macro on or off
- **F10**: quit the script
