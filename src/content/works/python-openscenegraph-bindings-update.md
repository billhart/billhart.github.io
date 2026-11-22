---
title: Python OpenSceneGraph bindings - Update
date: '2007-03-04'
updated: '2010-06-03'
source: drupal
legacy_nid: 135
tags:
- '2007'
- openscenegraph
- projects
- software
summary: I've pretty much given up on PyOSG, I tried to port it to OSG 1.2, but the
  boost error messages were just getting me down.  I've since found that Andrew Straw
  has done a "brutal hack job" available here via svn.  Instead I've switch back to
slug: python-openscenegraph-bindings-update
---

I've pretty much given up on PyOSG, I tried to port it to OSG 1.2, but the boost error messages were just getting me down. I've since found that Andrew Straw has done a "brutal hack job" available [here](http://code.astraw.com/projects/pyosg/)  via svn. Instead I've switch back to the much friendlier (and now faster) swig based interfaces. Paul Melis has wrapped OSG 1.2 with swig with a package called pyrund which seems to work quite well (on linux and mac) although callbacks are a bit less obvious. Also worth mentioning is Miguel Escriva's [osgPython](http://mescriva.codemaniacs.com/svn/osgPython/trunk/) , which uses the osgIntrospection package to reveal the inner workings of OSG - at this stage doesn't support callbacks, so is a little limited. Also [osgBindings](http://www.hitlabnz.org/~hse25/osgbindings.html) (part of osgART - augmented reality toolkit) from the hitlabnz, but these seem to be less developed, than Paul's.
