---
title: Point Clouds
date: '2010-07-22'
updated: '2010-07-22'
source: drupal
legacy_nid: 197
tags:
- '2010'
- projects
- research
- point clouds
summary: ' As part of the Sargasso project I''ve been exploring capturing and generating
  point clouds.  The process is simple, take lots of photos in a space (seems to work
  best when there is an object of focus).  Feed the photo''s to some "structure f'
featured_image: /media/archive/img/1/dino1Snap00.jpg
slug: point-clouds
---

![Close view of a point cloud showing a dinosaur figure on a pedestal](/media/archive/img/1/dino1Snap02.jpg)

![Wide view of the point cloud with the dinosaur figure at the centre of the room](/media/archive/img/1/dino1Snap00.jpg)

As part of the Sargasso project I've been exploring capturing and generating point clouds.  The process is simple, take lots of photos in a space (seems to work best when there is an object of focus).  Feed the photo's to some "structure from motion" software from Noah Snavely at the University of Washington called [bundler](http://phototour.cs.washington.edu/bundler/).

This software (similar to Microsoft [Photosynth](http://photosynth.net/)) identifies features in the photo's and then triangulates to work out where the photo was taken from.  Another set of software by Yasutaka Furukawa also from the University of Washington called [PMVS2](http://grail.cs.washington.edu/software/pmvs/) (Patched-based Multi-view Stereo Software) then calculates a dense cloud of points.  This all takes a while.

I'm interested in using the technique to generate 3D models, and originally I had thought of constructing a mesh from the points, but on looking at these raw point clouds, I was excited by that sense of the unexpected, by their slightly "spooky" photographic quality unlike 3D models.  Next up to have a go at animating these.
