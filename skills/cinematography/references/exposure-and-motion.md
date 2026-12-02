# Exposure, shutter and motion rendering

Physical capture: choose frame rate for delivery and motion intent, then shutter and exposure. Exposure time in seconds = shutter angle / (360 × capture fps), assuming one exposure per frame. A 180-degree shutter at 24 fps gives 1/48 s; at 30 fps, 1/60 s; at 60 fps, 1/120 s. Shorter exposure usually produces sharper individual motion samples; longer exposure produces more motion blur. The conventional 180-degree setting is a starting point, not a required cinematic aesthetic.

Distinguish capture rate, playback rate and export rate. 60 fps conformed to 24 fps yields 0.4× speed if every captured frame is preserved; real-time 60→24 conversion needs a cadence/retiming decision. Do not claim interpolated frames were originally captured. For generated video, verify actual exported fps and duration using available metadata rather than guessing from prompt.

## Exposure plan
- Aperture, exposure time, lighting and ND affect captured light; EI/ISO affects signal interpretation and sometimes sensor mode. Do not describe increasing digital ISO as physically increasing captured photons. Use camera-specific log profiles, monitoring transforms, waveform/false color and exposure guidance when available.
- Prioritize highlight retention, face readability, texture and intended shadows. Avoid fixed skin IRE targets across cameras, complexions, profiles and looks. Keep white balance, lens/filter and exposure strategy documented across matching shots.
- Verify flicker against actual source frequency and dimming mode; mains frequency alone cannot guarantee flicker-free capture. Avoid intentional rapid flashing or high-contrast strobe in family content. For delivery use the applicable broadcaster/platform accessibility rules, not an invented universal safe threshold.

In virtual 3D renderers settings can diverge from physical cameras; consult engine docs. In generative video, describe the desired visible motion blur, lighting and temporal rhythm; use shutter, fps and exposure fields only when actual controls exist, otherwise mark as visual cues or unknown. Inspect rolling-shutter-like warps, inconsistent motion blur and cadence before approving.
