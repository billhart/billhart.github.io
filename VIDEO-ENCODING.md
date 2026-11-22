# H.265 video conversion report

27 videos converted. Original total: 1295.2 MB. H.265 total: 852.8 MB (34.2% smaller overall). Largest output: 76.4 MB. All outputs are below 90 MB.

Original files were not changed. All copies passed a complete decode check, frame-count and timestamp checks, audio-presence checks, duration checks, and size checks. Odd image dimensions receive one pixel of padding without stretching.

Most files use Apple’s hardware HEVC encoder. Four detailed animations use libx265 after the first quality pass showed softened detail. Some individual copies are larger than the older source encoding to preserve fine text while remaining below the file-size limit.

The SSIM column measures a two-second sample at 30 seconds, or halfway through clips shorter than one minute. Values closer to 1 indicate closer structural similarity. These samples are not an exhaustive visual-quality assessment.

| Work | Original MB | H.265 MB | Sample SSIM | Copy |
| --- | ---: | ---: | ---: | --- |
| Stories about You (version 1) | 128.3 | 76.4 | 0.9996 | [stories-about-you-version-1.mp4](static/media/video/stories-about-you-version-1.mp4) |
| Ocular Coincidences | 47.1 | 25.5 | 0.9610 | [ocular-coincidences-78.mp4](static/media/video/ocular-coincidences-78.mp4) |
| Memetic Variations C++ | 26.7 | 65.7 | 0.9929 | [memetic-variations-c.mp4](static/media/video/memetic-variations-c.mp4) |
| Words of Art v0.1 | 4.0 | 3.6 | 0.9938 | [words-of-art-v0-1.mp4](static/media/video/words-of-art-v0-1.mp4) |
| Classic (In progress) | 71.8 | 39.5 | 0.9938 | [classic-in-progress.mp4](static/media/video/classic-in-progress.mp4) |
| quote | 35.6 | 47.3 | 0.9661 | [quote.mp4](static/media/video/quote.mp4) |
| Memetic Variations V3 | 74.2 | 39.8 | 0.9927 | [memetic-variations-v3.mp4](static/media/video/memetic-variations-v3.mp4) |
| Memetic Variations V4 | 31.8 | 19.4 | 0.9922 | [memetic-variations-v4.mp4](static/media/video/memetic-variations-v4.mp4) |
| Jitter (V2) | 158.3 | 75.4 | 0.9334 | [jitter-v2.mp4](static/media/video/jitter-v2.mp4) |
| Jitter (V1 - early work) | 6.7 | 5.0 | 0.9739 | [jitter-v1-early-work.mp4](static/media/video/jitter-v1-early-work.mp4) |
| Stories about you (Version 2) | 59.3 | 49.8 | 0.9982 | [stories-about-you-version-2.mp4](static/media/video/stories-about-you-version-2.mp4) |
| Exploration readings (Early Work) | 31.1 | 21.9 | 0.9718 | [exploration-readings-early-work.mp4](static/media/video/exploration-readings-early-work.mp4) |
| Text | 1.7 | 1.5 | 0.9922 | [text.mp4](static/media/video/text.mp4) |
| The writing machine (video documentation) | 34.5 | 31.7 | 0.9547 | [the-writing-machine-video-documentation.mp4](static/media/video/the-writing-machine-video-documentation.mp4) |
| Drawing Faces part 2 | 0.5 | 0.4 | 0.9471 | [drawing-faces-part-2.mp4](static/media/video/drawing-faces-part-2.mp4) |
| Flow (working title) V1 | 4.6 | 2.6 | 0.9759 | [flow-working-title-v1.mp4](static/media/video/flow-working-title-v1.mp4) |
| Stories about You (version 3) | 76.8 | 68.9 | 0.9993 | [stories-about-you-version-3.mp4](static/media/video/stories-about-you-version-3.mp4) |
| Classic (Color) | 29.3 | 18.3 | 0.9716 | [classic-color.mp4](static/media/video/classic-color.mp4) |
| Memetic Variations V5 | 182.4 | 75.7 | 0.9874 | [memetic-variations-v5.mp4](static/media/video/memetic-variations-v5.mp4) |
| Jitter - V3 | 103.5 | 75.3 | 0.9603 | [jitter-v3.mp4](static/media/video/jitter-v3.mp4) |
| Words of Art V2 | 16.9 | 15.2 | 0.9968 | [words-of-art-v2.mp4](static/media/video/words-of-art-v2.mp4) |
| Dialectic Seepage | 34.9 | 18.4 | 0.9827 | [dialectic-seepage.mp4](static/media/video/dialectic-seepage.mp4) |
| Communal Sense | 4.6 | 2.6 | 0.9759 | [communal-sense.mp4](static/media/video/communal-sense.mp4) |
| In the Guise of Thought - Front Screen (Screen Capture) | 28.6 | 14.9 | 0.9754 | [in-the-guise-of-thought-front-screen-screen-capture.mp4](static/media/video/in-the-guise-of-thought-front-screen-screen-capture.mp4) |
| In the guise of Thought - Rear Screen (Screen Capture) | 33.8 | 19.9 | 0.9878 | [in-the-guise-of-thought-rear-screen-screen-capture.mp4](static/media/video/in-the-guise-of-thought-rear-screen-screen-capture.mp4) |
| In the Guise of Thought - Front Screen (Video Documentation) | 35.4 | 19.9 | 0.9725 | [in-the-guise-of-thought-front-screen-video-documentation.mp4](static/media/video/in-the-guise-of-thought-front-screen-video-documentation.mp4) |
| In the guise of Thought - Rear Screen (Video Documentation) | 32.7 | 18.3 | 0.9753 | [in-the-guise-of-thought-rear-screen-video-documentation.mp4](static/media/video/in-the-guise-of-thought-rear-screen-video-documentation.mp4) |
