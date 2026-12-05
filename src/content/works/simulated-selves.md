---
title: Simulated Selves
date: '2024-03-15'
source: original
tags:
- '2024'
- AI
- art works
- documentation
- exhibition
- installation
- research
summary: An interactive installation by Svenja Kratz and Bill Hart in which digital doubles of the artists converse and answer visitors’ questions.
slug: simulated-selves
featured_image: /media/uploads/simulated-selves/studio-test.jpg
image_caption: Studio test of the sculptures, screens and telephone interface, February 2024
---

<script>
  import ArchiveVideo from '#lib/components/ArchiveVideo.svelte';
  import { archiveVideos, archiveVideoSrc } from '#lib/archive-videos.js';
</script>

*Simulated Selves: In Conversation* is a collaborative installation by Svenja Kratz and Bill Hart, presented at the Cultural Forecourt, South Bank, for Queensland Museum’s [World Science Festival Brisbane, 15–24 March 2024](https://www.worldsciencefestival.com.au/wp-content/uploads/2024/03/WSFB-2024-Program_Low-Res-1.pdf#page=18).

[Explore the Simulated Selves project archive](https://simulated-selves.billh.art/)

## The installation

Two seated, multi-limbed figures with life-cast heads were installed in an open shipping container fitted out as a waiting room. Screens showed animated likenesses of the artists in conversation about selfhood, creativity, and human and machine intelligence. Visitors could pick up a modified telephone, hear a dial-up modem sound, and ask a question. Speech recognition passed the question to the system so the avatars could respond.

![The illuminated Simulated Selves installation in its open shipping container at night](/media/uploads/simulated-selves/installation-night.jpg)

![The two life-cast figures in a studio test, with the artists’ avatars on screens and a rotary telephone between them](/media/uploads/simulated-selves/studio-test.jpg)

## What we made

The early proposal called for projection-mapped busts that would listen through an ear horn. The final design moved to high-brightness screens for an outdoor setting and used a familiar telephone as the interface. The room also held a gallery of generated images, virtual windows, a video aquarium and generated background music. The figures’ extra limbs gave physical form to the kinds of errors image generators made with hands and bodies.

The avatars were made with Unreal Engine’s MetaHuman tools from scans and images of the artists. Their dialogue drew on recorded conversations and material the artists supplied about their work and ideas. The installation made a speculative question tangible. What might a digital double preserve about a person, and what would change when it spoke on their behalf?

![Design rendering of the open shipping container showing the figures, virtual windows, pictures, plants and seating](/media/uploads/simulated-selves/container-design.jpg)

## Project documentation

<figure class="studio-video">
  <ArchiveVideo src={archiveVideoSrc(archiveVideos['simulated-selves'])} title="Studio testing of avatars" poster="/media/uploads/simulated-selves/avatar-studio-poster.jpg" />
  <figcaption>Studio testing of avatars</figcaption>
</figure>

- [Initial proposal and design iterations](https://simulated-selves.billh.art/project-pitch.html)
- [Production blog with tests in casting, avatar development, generated video and sound](https://simulated-selves.billh.art/blog.html)
- [Final project overview](https://simulated-selves.billh.art/final-project.html) and [visitor instructions (PDF)](https://simulated-selves.billh.art/images/simulated-selves_instructions.pdf)

The project was supported by the University of Tasmania’s School of Creative Arts and Media, with technical assistance from Nic Randall, Murray Antill and Peter Stannard.

<style>
  .studio-video {
    margin: 1.35rem 0;
  }

  .studio-video figcaption {
    margin-top: .45rem;
    font-size: .9rem;
  }
</style>
