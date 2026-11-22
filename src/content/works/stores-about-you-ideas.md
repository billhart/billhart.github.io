---
title: Stores about you (Ideas)
date: '2006-02-20'
updated: '2010-06-03'
source: drupal
legacy_nid: 55
tags:
- '2005'
- phd
- stories about you
summary: Stories about you is an installation, the idea is to reflect the complex
  and conflicting narrattives that we all have running inside us, the cumulation of
  of incidents and the retelling of them that go to make up who we are.  That encounter
slug: stores-about-you-ideas
---

*Stories about you* is an installation, the idea is to reflect the complex and conflicting narrattives that we all have running inside us, the cumulation of of incidents and the retelling of them that go to make up who we are.  That encountering some of these stories being told about us, which may or may not be true may cause us to reflect upon our judgement of others and ourselves.  We as conscious beings are the sum of the stories that we tell ourselves.

Technically the installation of this work consists of a large high resolution screen (1280x1024) or better,  a web cam set unobtrusefly into a wall at some distance from the screen, and a computer behind the scenes to drive it all with an internet connection.

The web cam samples the room once or twice per second, the image that is grabbed uses a Haar face detector from the [opencv computer vision library](http://www.intel.com/technology/computing/opencv/index.htm), to detect if someone is looking at the camera, if they are it grabs their image.  Another image processing library [vigra](http://kogs-www.informatik.uni-hamburg.de/~koethe/vigra/) is used to extract the edges of the image (using a method called Canny edge detection).  These edges are then sorted and turned into contours.

When it is time to draw a new face text is acquired from the confession web site  [www.notproud.com](http://www.notproud.com/) a confession is broken into chunk of text which are then rendered as image textured onto floating ribbons.  One by one these ribbons float down and form the contours of the face acquired earlier.  The viewer can engage in the purient interest of reading the confessions and simultaneously may encounter the shock of recognising themselves or some other person they know.
