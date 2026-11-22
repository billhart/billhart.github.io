---
title: Painters algorithim
date: '2006-07-09'
updated: '2010-06-03'
source: drupal
legacy_nid: 105
tags:
- '2004'
- NPR
- methods
- phd
summary: A common term in the NPR literature refers to the "painters algorithim",
  where by the image is constructed firstly from large marks, which then become successively
  smaller as more detail is added.  I attempted a variation on this in the Sto
slug: painters-algorithim
---

A common term in the NPR literature refers to the "painters algorithim", where by the image is constructed firstly from large marks, which then become successively smaller as more detail is added. I attempted a variation on this in the [Story of the Eye](/ocular-coincidences-78/) based on the experiments used in Boys own Camera Club, which also used an [Canny edge detector](http://en.wikipedia.org/wiki/Canny_edge_detector "Canny edge detector (wikipedia)") from the vigra software to use fine text to draw outlines. The outlines aided the readability of the image, but were/are aesthetically unexciting. I tried to control the size of the marks in the "painters algorithim" using a f(x)= 1/x type function, and increasing the opacity of the marks as they became smaller. In retrospect it may be better to draw a bunch of marks at a similar scale, and then draw the next ones over the top at a smaller scale rather than having a continuous scale.

I've also looked at using vision processing tools such as corner detectors in story of the eye, to try to cut down on long words obliterating fine details which hinder comprehension of the underlying form.
