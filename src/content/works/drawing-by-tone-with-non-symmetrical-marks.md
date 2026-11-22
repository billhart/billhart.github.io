---
title: Drawing by tone with non symmetrical marks.
date: '2006-07-09'
updated: '2010-06-03'
source: drupal
legacy_nid: 103
tags:
- '2002'
- NPR
- methods
- phd
summary: Using text as marks for generating images means that the marks are non-symmetrical
  which tends to alias visual information in the horizontal direction.  A solution
  to this is to calculate an angle for the marks from the source image.  A sim
slug: drawing-by-tone-with-non-symmetrical-marks
---

Using text as marks for generating images means that the marks are non-symmetrical which tends to alias visual information in the horizontal direction. A solution to this is to calculate an angle for the marks from the source image. A simple method is to examine the derivatives (rate of change) of the image in two dimensions (up and down). The angle can then be calculated by taking the arc tangent of the ratio of the two derivatives. The derivatives can be calculated by using a gaussian filter. Procedure otherwise similar procedure to [Drawing by tone](/simple-drawing-by-tone/).
