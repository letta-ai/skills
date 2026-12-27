---
name: remotion-best-practices
description: Best practices for Remotion - Video creation in React
metadata:
  tags: remotion, video, react, animation, composition
---

## When to use

Use this skill whenever you are dealing with Remotion code to obtain the domain-specific knowledge.

The rule files are maintained upstream and are not bundled here. Links below point to the [April 2026 upstream snapshot](https://github.com/remotion-dev/skills/tree/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion) corresponding to this skill's rule list. Read only the relevant linked rules; resolve relative links inside them against the upstream rule URL, not this local directory. For newer Remotion versions, consult the [current official skills](https://github.com/remotion-dev/skills) and check compatibility with the project's installed version. If upstream references are unavailable, state that limitation rather than assuming the missing guidance.

## Captions

When dealing with captions or subtitles, load the [./rules/subtitles.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/subtitles.md) file for more information.

## Using FFmpeg

For some video operations, such as trimming videos or detecting silence, FFmpeg should be used. Load the [./rules/ffmpeg.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/ffmpeg.md) file for more information.

## Silence detection

When needing to detect and trim silent segments from video or audio files, load the [./rules/silence-detection.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/silence-detection.md) file.

## Audio visualization

When needing to visualize audio (spectrum bars, waveforms, bass-reactive effects), load the [./rules/audio-visualization.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/audio-visualization.md) file for more information.

## Sound effects

When needing to use sound effects, load the [./rules/sfx.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/sfx.md) file for more information.

## How to use

Read individual rule files for detailed explanations and code examples:

- [rules/3d.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/3d.md) - 3D content in Remotion using Three.js and React Three Fiber
- [rules/animations.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/animations.md) - Fundamental animation skills for Remotion
- [rules/assets.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/assets.md) - Importing images, videos, audio, and fonts into Remotion
- [rules/audio.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/audio.md) - Using audio and sound in Remotion - importing, trimming, volume, speed, pitch
- [rules/calculate-metadata.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/calculate-metadata.md) - Dynamically set composition duration, dimensions, and props
- [rules/can-decode.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/can-decode.md) - Check if a video can be decoded by the browser using Mediabunny
- [rules/charts.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/charts.md) - Chart and data visualization patterns for Remotion (bar, pie, line, stock charts)
- [rules/compositions.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/compositions.md) - Defining compositions, stills, folders, default props and dynamic metadata
- [rules/extract-frames.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/extract-frames.md) - Extract frames from videos at specific timestamps using Mediabunny
- [rules/fonts.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/fonts.md) - Loading Google Fonts and local fonts in Remotion
- [rules/get-audio-duration.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/get-audio-duration.md) - Getting the duration of an audio file in seconds with Mediabunny
- [rules/get-video-dimensions.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/get-video-dimensions.md) - Getting the width and height of a video file with Mediabunny
- [rules/get-video-duration.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/get-video-duration.md) - Getting the duration of a video file in seconds with Mediabunny
- [rules/gifs.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/gifs.md) - Displaying GIFs synchronized with Remotion's timeline
- [rules/images.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/images.md) - Embedding images in Remotion using the Img component
- [rules/light-leaks.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/light-leaks.md) - Light leak overlay effects using @remotion/light-leaks
- [rules/lottie.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/lottie.md) - Embedding Lottie animations in Remotion
- [rules/measuring-dom-nodes.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/measuring-dom-nodes.md) - Measuring DOM element dimensions in Remotion
- [rules/measuring-text.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/measuring-text.md) - Measuring text dimensions, fitting text to containers, and checking overflow
- [rules/sequencing.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/sequencing.md) - Sequencing patterns for Remotion - delay, trim, limit duration of items
- [rules/tailwind.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/tailwind.md) - Using TailwindCSS in Remotion
- [rules/text-animations.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/text-animations.md) - Typography and text animation patterns for Remotion
- [rules/timing.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/timing.md) - Interpolation curves in Remotion - linear, easing, spring animations
- [rules/transitions.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/transitions.md) - Scene transition patterns for Remotion
- [rules/transparent-videos.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/transparent-videos.md) - Rendering out a video with transparency
- [rules/trimming.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/trimming.md) - Trimming patterns for Remotion - cut the beginning or end of animations
- [rules/videos.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/videos.md) - Embedding videos in Remotion - trimming, volume, speed, looping, pitch
- [rules/parameters.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/parameters.md) - Make a video parametrizable by adding a Zod schema
- [rules/maps.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/maps.md) - Add a map using Mapbox and animate it
- [rules/silence-detection.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/silence-detection.md) - Adaptive silence detection using FFmpeg loudnorm and silencedetect
- [rules/voiceover.md](https://raw.githubusercontent.com/remotion-dev/skills/41a3b0685bc648c5f66b3c81d67c61589875eefb/skills/remotion/rules/voiceover.md) - Adding AI-generated voiceover to Remotion compositions using ElevenLabs TTS
