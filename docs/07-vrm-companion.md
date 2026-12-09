# 07 · Misha and VRM

Misha is Cortex's 3D companion. A VRM avatar describes a humanoid model built on glTF, including humanoid bone mappings, expressions, and author metadata. A VRM Animation (VRMA) file carries reusable motion. Cortex loads the avatar into Three.js and uses Pixiv's VRM plugins for avatar and animation loading. The target avatar receives a clip built from the motion and its humanoid mapping. [VRM specification](https://github.com/vrm-c/vrm-specification) · [VRMA overview](https://vrm.dev/en/vrma/) · [three-vrm-animation](https://pixiv.github.io/three-vrm/docs/modules/three-vrm-animation.html)

## From app state to rendered motion

![Misha body animation and mouth-weight rendering paths](../figures/vrm-companion.svg)

1. The manifest lists selectable motion IDs and their sources, with loop, fade, priority, and mood metadata. The app builds a compact catalog for voice context.
2. A companion signal can carry state, animation ID, expression, mood, camera preset, and priority. The renderer resolves the ID against the manifest and uses a state-based fallback when needed.
3. The asset manager loads and caches clips. The animation controller selects and blends actions, respects priority, and can return to idle after a one-shot gesture.
4. The render loop updates body pose, expression and mouth weights, camera, look-at target, and VRM state before drawing. The controller can estimate mouth weights from audio frequency bins when an audio element is available. Playback without that input uses a text-guided synthetic cue. Capture which path runs when evaluating lip sync.

Body motion and mouth motion can update together. This lets a speaking loop animate posture while mouth weights change at each rendered frame. The expression names `aa`, `ih`, `ou`, `ee`, and `oh` are VRM mouth shapes. They serve as visual cues, with no claim of phoneme recognition accuracy.

The Android companion has a separate native Filament renderer and a poster-frame fallback. Its build packages the base avatar while excluding the desktop motion library. Record the platform and rendering path for every companion capture. The source anchors are `android/app/src/main/java/com/cortex/android/companion/MishaFilamentView.kt` and `android/build.gradle`.

## What to demonstrate

| Example | Observable evidence |
| --- | --- |
| Idle, listening, and speaking | Companion state transitions and first visible frame for each state. |
| One-shot gesture | Gesture finishes, then idle resumes without a frozen pose. |
| Invalid animation ID | State fallback appears and companion rendering continues. |
| Spoken reply and interruption | Mouth starts with playback and returns to rest when speech is interrupted. |
| Rendering overhead | Median and p95 frame duration on the same device with the companion visible and hidden. |

For screenshots in the paper, record the build and asset attribution. Include a capture of the real product only after checking the avatar and clip permissions, including asset metadata and accompanying license files. Original schematic diagrams are available in the figures folder.

**Source anchors** — `vrm.md`, `frontend/public/vrm/misha/manifest.json`, `frontend/src/companion/CompanionStage.tsx`, `frontend/src/companion/vrm/VRMAssetManager.ts`, `MishaRenderer.ts`, `MishaAnimationController.ts`, and `MishaLipSyncController.ts` under the same VRM directory.
