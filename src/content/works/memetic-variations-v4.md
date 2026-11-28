---
title: Memetic Variations V4
date: '2006-07-09'
updated: '2010-07-20'
source: drupal
legacy_nid: 100
tags:
- '2006'
- memetic variations
- phd
summary: Memetic Variations (v4) is part of the Memetic Variations quartet. The text
  is sourced from a list of 'isms and ' ologies from wikipedia, which tend to be fairly
  long.
archive_video: files/videos/video/meme4.mp4
featured_image: "/media/archive/img/meme00001.jpg"
slug: memetic-variations-v4
video_file: /media/video/memetic-variations-v4.mp4
media_poster: "/media/archive/video_thumbs/882/video-thumb-for--5.jpg"
---

*Memetic Variations (v4)* is part of the Memetic Variations quartet. The text is sourced from a list of ['isms](http://en.wikipedia.org/wiki/List_of_Isms) and '[ologies](http://en.wikipedia.org/wiki/-ology) from wikipedia, which tend to be fairly long. Because of this I have introduced a new drawing engine using curves rather than text as straight lines.The drawing engine uses a simplified version of the verlet "ribbon" engine used in *stories about you* and *words of art.*I tried several more complicated approaches to this before I realised I could do something quite simple. This version is 1D and only has one vertex in the y and and three in the x, a further 2 values are integrated for a z depth and transparency. As the springs for each object have the same forcing and damping parameters there is no need to calculate constraints or normals. Finally before drawing the object a vertex array is calculated using an analytical quadratic solution for curve fitting through three points to caculate a 2D surface. All the curves have a quadratic shape.

The drawing algorithm for fitting the curves to the source image is described here. The intention is to probe the relationship between ideas, beliefs and being. The images formed are to be suggestive of physicality, admittedly they are not there yet. Some are recognisable, some aren't.
