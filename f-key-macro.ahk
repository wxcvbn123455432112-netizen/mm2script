; =============================================================================
;  F-key macro  (AutoHotkey v2)
;
;  Press F   -> F is held down AND 2 is tapped for exactly 50 ms (once).
;  Hold F    -> F stays held for as long as you physically hold it.
;  Release F -> F is released immediately, then 1 is pressed once.
;
;  F8  = turn the macro on/off (shows a tooltip)
;  F10 = quit the script
; =============================================================================
#Requires AutoHotkey v2.0
#SingleInstance Force
#MaxThreadsPerHotkey 1          ; a second F-down can never run on top of the first
KeyHistory 0
ListLines False
ProcessSetPriority "High"

; --- Settings ----------------------------------------------------------------
TAP_MS        := 50             ; how long 2 is held down (milliseconds)

; Only run the macro while this window is active (set to "" to work in every window).
; Example for the Roblox desktop app:  TARGET_WINDOW := "ahk_exe RobloxPlayerBeta.exe"
TARGET_WINDOW := "ahk_exe RobloxPlayerBeta.exe"

; --- State -------------------------------------------------------------------
fHeld        := false           ; true while the user physically holds F
twoDown      := false           ; true while 2 is being held by the macro
twoReleaseAt := 0               ; precise time (ms) at which 2 must be released

; Ask Windows for 1 ms timer resolution so Sleep is accurate (default is ~15.6 ms).
DllCall("winmm\timeBeginPeriod", "UInt", 1)
OnExit((*) => (ReleaseAll(), DllCall("winmm\timeEndPeriod", "UInt", 1)))

; =============================================================================
;  F pressed
; =============================================================================
#HotIf IsTargetActive()
$*f:: {
    global fHeld, twoDown, twoReleaseAt
    if fHeld                    ; Windows keyboard auto-repeat -> ignore
        return
    fHeld := true

    Send "{Blind}{f down}"      ; hold F
    Send "{Blind}{2 down}"      ; start the 2 tap at the very same moment
    twoDown      := true
    twoReleaseAt := Now() + TAP_MS

    WaitUntil(twoReleaseAt)     ; exactly 50 ms
    Release2()
}
#HotIf

; =============================================================================
;  F released
;  "~" lets your real F-up through instantly, so F is released with no delay.
;  Not window-restricted, so F can never get stuck if you alt-tab while holding.
; =============================================================================
~$*f up:: {
    global fHeld, twoDown, twoReleaseAt
    Critical "On"               ; a fast re-press of F waits until this finishes
    if !fHeld
        return

    Send "{Blind}{f up}"        ; make sure F is up (harmless if already up)

    ; Only if you released F in under 50 ms: finish the 2 tap first,
    ; so 2 is still exactly 50 ms long and 1 never overlaps with 2.
    if twoDown {
        WaitUntil(twoReleaseAt)
        Release2()
    }

    Send "{Blind}{1}"           ; press 1 once
    fHeld := false
}

; =============================================================================
;  F8 = on/off, F10 = exit  (work even while the macro is turned off)
; =============================================================================
#SuspendExempt
F8:: {
    Suspend -1
    if A_IsSuspended
        ReleaseAll()
    ToolTip "F macro: " (A_IsSuspended ? "OFF" : "ON")
    SetTimer () => ToolTip(), -1000
}
F10::ExitApp
#SuspendExempt False

; =============================================================================
;  Helpers
; =============================================================================
Release2() {
    global twoDown
    Critical "On"               ; 2-up can't be split by the F-up handler
    if twoDown {
        twoDown := false
        Send "{Blind}{2 up}"
    }
    Critical "Off"
}

ReleaseAll() {
    global fHeld, twoDown
    if twoDown
        Send "{Blind}{2 up}"
    if fHeld
        Send "{Blind}{f up}"
    twoDown := false
    fHeld   := false
}

IsTargetActive() => (TARGET_WINDOW = "" || WinActive(TARGET_WINDOW))

; High-precision clock in milliseconds.
Now() {
    static freq := 0
    if !freq
        DllCall("QueryPerformanceFrequency", "Int64*", &freq)
    DllCall("QueryPerformanceCounter", "Int64*", &count := 0)
    return count * 1000 / freq
}

; Wait until the given Now() time; sleeps in 1 ms steps, then spins the last ms.
WaitUntil(target) {
    loop {
        remaining := target - Now()
        if remaining <= 0
            return
        if remaining > 2
            Sleep 1
    }
}
