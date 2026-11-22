---
title: (Simple) Drawing by Tone
date: '2006-07-09'
updated: '2010-07-20'
source: drupal
legacy_nid: 102
tags:
- '2001'
- NPR
- methods
- phd
summary: This is the simplest drawing algorithim I can think of, which I started using
  on my prints in around 2001 (no examples on this website).
slug: simple-drawing-by-tone
---

This is the simplest drawing algorithim I can think of, which I started using on my prints in around 2001 (no examples on this website).

1. Start with a white background, as a peice of paper has. The source photographic image should be &lt; 1/10 the size of the screen based image (depends on the mark size, the larger the mark, the coarser the image). If the source image is too large then there is a tendency for "noise" (fine detail) to obscure the final rendered image.
2. Convert the image to a 2D spline based representation.Over the years I have used a number of different methods to do this. I started this process using the [perl](http://www.perl.org "Perl Website") scripting language and an extension called the perl data language [pdl](http://pdl.perl.org "Perl Data Language") to which I had to add a wrapped fortran routine to do the interpolation. I then switch to using [vigra](http://kogs-www.informatik.uni-hamburg.de/~koethe/vigra/ "Vigra image processing toolkit") a vision processing toolkit with a python binding, current I use [numarray](http://numpy.scipy.org "Numpy / Numeric / Numarray home page") image processing module.
3. Randomly (make sure your random function has a flat distribution) select a point on the image surface, evaluate the tonal value using the spline representation of the image. Make a mark on your image surface using this tone.
4. Repeat 3 to build up the image. For low information images with good contrast and a squarish marks this is ~1500 times. For an information rich image and using non square marks this may be ~150,000 marks (as in a A0 sized printed image).

Variations: vary the opacity of the marks.
