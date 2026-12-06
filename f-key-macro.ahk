; =============================================================================
;  F-key macro  (AutoHotkey v2)
;
;  Press F   -> 2 is tapped (held 50 ms), and 0.1 s after 2 was pressed,
;               F is pressed and held.
;  Hold F    -> F stays held for as long as you physically hold it.
;  Release F -> F is released, then 1 is pressed once.
;
;  F8  = turn the macro on/off (shows a tooltip)
;  F10 = quit the script
; =============================================================================
#Requires AutoHotkey v2.0
#SingleInstance Force
#MaxThreadsPerHotkey 1
KeyHistory 0
ListLines False
ProcessSetPriority "High"

; --- Settings ----------------------------------------------------------------
TAP_MS    := 50       ; how long 2 is held down (milliseconds)
DELAY_MS  := 100      ; time between the 2 press and the F press (100 = 0.1 s)
TWO_FIRST := true     ; true  = 2 first, then F after DELAY_MS
                      ; false = F first, then 2 after DELAY_MS

; Only run the macro while this window is active (set to "" to work in every window).
TARGET_WINDOW := "ahk_exe RobloxPlayerBeta.exe"

; --- State -------------------------------------------------------------------
fHeld   := false      ; true while you physically hold F
steps   := []         ; the timed key presses for this F press
nextStep := 1         ; which step runs next
startAt := 0          ; precise time F was pressed

DllCall("winmm\timeBeginPeriod", "UInt", 1)     ; 1 ms timer accuracy
OnExit((*) => (ReleaseAll(), DllCall("winmm\timeEndPeriod", "UInt", 1)))

; =============================================================================
;  F pressed: run the timed steps once
; =============================================================================
#HotIf IsTargetActive()
$*f:: {
    global fHeld, steps, nextStep, startAt
    if fHeld                    ; ignore Windows key auto-repeat
        return
    fHeld := true

    if TWO_FIRST
        steps := [[0, "{2 down}"], [TAP_MS, "{2 up}"], [DELAY_MS, "{f down}"]]
    else
        steps := [[0, "{f down}"], [DELAY_MS, "{2 down}"], [DELAY_MS + TAP_MS, "{2 up}"]]
    nextStep := 1
    startAt  := Now()

    RunRemainingSteps()
}
#HotIf

; =============================================================================
;  F released: finish any step not done yet, release F, press 1 once
; =============================================================================
$*f up:: {
    global fHeld
    Critical "On"               ; a fast re-press of F waits until this finishes
    if !fHeld {
        Send "{Blind}{f up}"    ; macro wasn't active: just pass F up through
        return
    }
    RunRemainingSteps()         ; only matters if you let go in under 0.1 s
    Send "{Blind}{f up}"
    Send "{Blind}{1}"
    fHeld := false
}

; =============================================================================
;  F8 = on/off, F10 = exit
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

; Runs each remaining step at its exact time. Each step is sent only once,
; even if the F-down and F-up handlers both reach it.
RunRemainingSteps() {
    global steps, nextStep, startAt
    while nextStep <= steps.Length {
        i := nextStep
        WaitUntil(startAt + steps[i][1])
        wasCritical := A_IsCritical
        Critical "On"
        if nextStep = i {
            nextStep := i + 1
            Send "{Blind}" steps[i][2]
        }
        Critical wasCritical        ; restore (keeps the F-up handler critical)
    }
}

ReleaseAll() {
    global fHeld, steps, nextStep
    if fHeld {
        Send "{Blind}{2 up}"
        Send "{Blind}{f up}"
    }
    steps    := []
    nextStep := 1
    fHeld    := false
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

; Waits until the given Now() time: 1 ms sleeps, then spins the last moment.
WaitUntil(target) {
    loop {
        remaining := target - Now()
        if remaining <= 0
            return
        if remaining > 2
            Sleep 1
    }
}
