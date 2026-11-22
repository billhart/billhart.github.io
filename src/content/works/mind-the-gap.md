---
title: Mind the Gap
date: '2011-04-23'
updated: '2011-04-26'
source: merged
legacy_nid: 205
tags:
- '2010'
- generative
- research
- sequencing
- video
summary: On a seven week study trip overseas in August - October 2010, I went to 9
  cities (San Francisico, New York, Philadelphia, Washington, New Orleans, Kansas
  City, London, Antwerp and Hong Kong) and visited six schools and a plethora of galleri
archive_video: files/videos/video/mind_the_gap.mp4
featured_image: /media/archive/video_thumbs/989/video-thumb-for-989-3.jpg
slug: mind-the-gap
vimeo_id: '118448999'
---

<script>
  import VimeoEmbed from "#lib/components/VimeoEmbed.svelte";
</script>

On a seven week study trip overseas in August - October 2010, I went to 9 cities (San Francisico, New York, Philadelphia, Washington, New Orleans, Kansas City, London, Antwerp and Hong Kong) and visited six schools and a plethora of galleries and museums - taking some 2000+ photos.  Contemporary social horror is sitting down with a friend recently returned from travel with a hard drive full of photos - at least in the days of the analogue holiday snap you knew what you had to endure and some idea of how long it would take from the size of the stack of photos or the number of slide carousels....

To distill the experience I decided to revisit a process I had initially developed for fellow artist Martin Walch.  Martin had been doing a project of taking time lapse photos out his window over some years, and we developed a simple algorithm to determine the pacing and cross dissolve rate of this sequence of photos using python and the python imaging library PIL, based on calculating a metric of difference between successive images (we tried a bunch of different ones, but I think settled on a rms (root mean squared) difference summed over all pixels).

I tried a different approach with this collection of images, rather than sticking to a temporal sequence I characterised the images by spliting them into four quarters and calculated an average luminance and r,g,b colour components for each image.  I then wrote some software which tried to calculate a trajectory through the images which minimized frame to frame discrepancies.  I was trying to approximate either a graphic match of form or an overall hue match between successive images.  The greater the discrepancy between successive images the longer the period each image is visible - so at some times there may be up to ten images super imposed.

The effect starts with a fairly smooth flow of low contrast imagery gradually becomming more chaotic.  The sound comes from a CSound granular synthesis instrument call Schedkwen using recordings of the ubiquitous underground train announcement from London and Hong Kong - "Mind the Gap".  This video compresses the 2000+ images into a 3 minute stream, and as the imagery changes rapidly it doesn't compress particularly well - so it will probably require some patience to wait for the video to buffer, it will probably stutter on older machines

<VimeoEmbed id="118448999" />
