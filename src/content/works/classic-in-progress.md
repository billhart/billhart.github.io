---
title: Classic (In progress)
date: '2006-07-06'
updated: '2010-07-20'
source: drupal
legacy_nid: 86
tags:
- '2006'
- classic
- memetic variations
- openscenegraph
- phd
summary: '"Classic" component of the memetic variations quartet manifestation. Classic
  because it uses spline based interpolation between keyframes generated from images
  using the fabulous python numarray package - I use numarray rather than numpy be'
archive_video: files/videos/video/classic.mp4
featured_image: "/media/archive/img/classic00001.jpg"
slug: classic-in-progress
video_file: /media/video/classic-in-progress.mp4
media_poster: "/media/archive/video_thumbs/878/video-thumb-for--1.jpg"
---

"Classic" component of the memetic variations quartet manifestation. Classic because it uses spline based interpolation between keyframes generated from images using the fabulous python [numarray](http://numeric.scipy.org/ "Numpy/Numarray/Numeric python home page") package - I use numarray rather than numpy because the compatibilty with boost.python python/C++ wrapping is better . Rather than working with full words, I chose mathematical symbols and a simple density algorithm to construct the image, no need to align the symbols to the contours. Most of the symbols are from the Lucidia Sans Unicode, using the ugly but functional interface of [fontforge](http://fontforge.sourceforge.net/ "Font editing software") .

The images are all of objects shot with the copy stand (link needed) I cobbled together. Images have defined shape agains a white background. Whilst the image sequences are predefined, it would be possible to construct a multitude of short sequences with nodal endpoints, to randomly switch between sequences. Easier though is just to create a very long sequence, so that repetition is hard to spot.

Still to do:

- implement an algorithim to ensure an image isn't repeated too often.
- Cull back the font symbols. I originally tried for as much diversity as possible, but its a bit muddied. The relationship between mark and image isn't obvious.
- More work on the images, too many pliers/scissor type objects, some like the cotton reel are hard to recognise. Needs to be conceptually tighter.
