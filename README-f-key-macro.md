# F-key macro (AutoHotkey v2)

`f-key-macro.ahk`:

| You do      | Macro does                                                              |
|-------------|-------------------------------------------------------------------------|
| Press F     | Taps 2 (held 50 ms, once), then presses and holds F 0.1 s after 2       |
| Hold F      | Keeps F held the whole time, with no repeated 2 taps                    |
| Release F   | Releases F, then presses 1 once                                         |

## Setup
1. Install **AutoHotkey v2** from https://www.autohotkey.com (Windows only).
2. Download `f-key-macro.ahk`.
3. Double-click it. A green "H" icon shows in the system tray while it runs.
4. Optional: right-click it, choose *Run as administrator* if the game runs as admin.
5. The macro only works while Roblox (`RobloxPlayerBeta.exe`) is the active window.
   To use it everywhere, set
   `TARGET_WINDOW := ""`.

## Timing settings (top of the script)
- `TAP_MS := 50`: how long 2 is held
- `DELAY_MS := 100`: time from the 2 press to the F press
- `TWO_FIRST := true`: set to `false` to press F first and 2 after the delay

## Controls
- **F8**: turn the macro on or off
- **F10**: quit the script
