---
title: Progress report for PhD September 2005
date: '2005-11-04'
updated: '2010-07-20'
source: drupal
legacy_nid: 2
tags:
- '2005'
- phd
- writing
summary: 'Part time, commenced march 2003, approx 1 yr 3 months into program Working
  Title : “Knowledge, knowing and seeing: an exploration of philosophical memetics
  through representation” Working with emerging technologies of high-resolution flat
  p'
slug: progress-report-for-phd-september-2005
---

Part time, commenced march 2003, approx 1 yr 3 months into program

##### Working Title : “Knowledge, knowing and seeing: an exploration of philosophical memetics through representation”

Working with emerging technologies of high-resolution flat panel displays, high performance 3D graphics accelerators and using software as a medium, this project explores the visual representation as a form of heuristic knowing.

This project falls within the following fields of practise:

##### Generative Art

> *Generative art refers to any art practice where the artist creates a process, such as a set of natural language rules, a computer program, a machine, or other procedural invention, which is then set into motion with some degree of autonomy contributing to or resulting in a completed work of art.

<span id="_ftnref1"></span>

[1]*

##### Software Art

There has been a renaissance in the idea of software as a medium for expression, some important contributions are:

- Design Automation - Lucas Nijs, Frederik De Bleser, Tom De Smedt  <http://research.nodebox.net/>
- John Maeda, <http://www.maedastudio.com>
- Casey Reas, Ben Fry <http://processing.org>

##### Text Art

A difference to typographic experimentation, in graphical representation, my interests lie in making a different relationship to the content of the text.

- TextArc – // <http://www.textarc.org/> W. Bradford Paley 2002
- Thompson and Craighead “Decorative Newsfeeds” <http://www.thomson-craighead.net/docs/decnews.html>

##### Project Motivation - Language traps

The power of language both natural and formal, visual, textual and numeric is to abstract concepts from the specific and particular to the universal.  The “naming” of the objects, concepts and actions is a powerful archetypal notion.  “As above, so below” is the corner stone of Western ritual magic, a Kaon describing the relationship between naming and power, a characteristic exhibited by most systems of knowledge (and other human hierarchical systems).  For example: the taxonomy of botany and zoology, the lexicon of art and artists of art history, the jargon of university bureaucracy.

In a formal language the structure or syntax of a language determine what can be said.  Programming is the process of abstracting simpler syntactical forms into more complex ones to create functional objects.  In some programming languages some concepts are very difficult to express, while in another they may be trivial.

The relationship between meaning and form in natural languages is more ambiguous and even more so in sophisticated visual representations. Natural language is not static, it evolves, the meanings of a word changes with usage, new words are coined to describe new experiences, concepts or objects.  Some become antiquated, obsolete or are made irrelevant by new insights.

Some word/concepts are so powerful that they can impede other ways of seeing and understanding.  Notions of self, consciousness, causality for instance deeply colour our thinking and dialogue about the nature of existence.  Endless debates about mind/body dualities, objectivity/subjectivity and other apparent paradoxes are born from the limitations of the entrenched conceptual and perceptual framework, rather than external fundamental structures.

Subjective representations are sometimes able to question the relevance of a worldview or conceptual framework in ways in which an analytical approach cannot.  A representation can give form to an intuition or a hunch, to make explicit the conceptual tensions that exist in any state of being.

##### Progress

##### Sketching, Crafting and Engineering – Python and C/C++

As discussed in a previous paper

<span id="_ftnref2"></span>

[2], early experiments in digital media by artists all involved the artist developing their own software.  This changed in the mid 1980’s with the development of the personal computer and sophisticated high end imaging systems such as the Qantel Paintbox.  While a thriving underground “demoscene” movement in “freestyle” programming flourished in northern Europe, in mainstream practise there was a move towards artworks being developed with proprietary application environments, such as Adobe Photoshop of Macromedia Director.

Since the turn of the century there has been a resurgence of interest in programming for artists and in the development of open-source

<span id="_ftnref3"></span>

[3] creative tools.  In particular “Processing”

<span id="_ftnref4"></span>

[4] by Casey Reas and Ben Fry from MIT, jMax

<span id="_ftnref5"></span>

[5] from IRCAM but there are many others.

My own interest in this mode of production has stemmed from a number of frustrations:

- Cost of propriety software and increasing threats of litigation for not complying with restrictive licensing agreements.
- Lack of ability to customise proprietary software or to integrate it with other software.
- Concerns about how the limitations that commercial applications place upon the aesthetic potentials of the medium.

My initial experiments began in 2000 after trying to develop novel image rendering techniques in Adobe Photoshop and finding this much easier to do using The Gimp

<span id="_ftnref6"></span>

[6].

Shortly after I began to experiment with trying to create real time generated imagery

<span id="_ftnref7"></span>

[7], and started looking at different applications and toolkits.  Again I found that none of the commercial applications could do what I wanted, and I turned, somewhat reluctantly, to writing my own software.

A requirement for my practise is to be able to construct works in an interrupted mode, where a significant amount can be achieved in a day, and the threads picked up at a later date reasonably easily.  I’ve always enjoyed working with a significant level of complexity.

In the first six months of this course I developed two test programs, these were developed using a commonly used language called C++ and a low-level graphics library called OpenGL.

I had a number of dissatisfactions with this approach:

- The OpenGL library was arcane, and difficult to figure out what was going on.
- The software was inflexible, difficult to maintain and modify, and didn’t encourage further experimentation.  Once I’d got through the slog of constructing a piece I found I was too fatigued to refine it.

I started looking at different toolkits and environments for working in 3D space, which would abstract the OpenGL interface.  These seemed to fall into two groups: Game Engines and Visualisation toolkits (or Scene Graphs).    Both of these groups seem to have limitation for what I wanted to do, so eventually I returned to the OpenGL toolkit, and brought a big fat book

<span id="_ftnref8"></span>

[8].

However the examination of programming methodologies has been more fruitful.

The traditional approach to producing software objects has been from an engineering perspective, producing well-defined objects for mass distribution.  This has always been at odds with the “hack”, the quick “one of” expression, or single purpose experimental tool.

There are literally thousands of different programming languages

<span id="_ftnref9"></span>

[9], it is probably the single greatest indicator of the potential for creativity in this medium.  Ideas developed in different languages take on different expressions.

<span id="_ftnref10"></span>

[10]  Quickly I characterised languages into two forms, interpreted un-typed scripting languages and compiled strongly typed programming languages (which is what I had been using)

<span id="_ftnref11"></span>

[11].  It was essential that the language I chose have the ability to use the OpenGL library and ideally should be able to access other libraries and tools in the public domain.

Around this time I became aware of Casey Rea’s ideas on software sketches, and I formed the analogy between sketching ideas in scripting languages as opposed to drafting them in a compiled language (as in technical drawing).

Eventually I came upon a scripting language called Python

<span id="_ftnref12"></span>

[12], this is a rich expressive language with several key attributes:

- Python is very fast to develop and express working ideas (between 2 – 10 times faster than traditional languages such as Java and C++
- Python is easy to read and maintain, it is close to “natural” language expression
- Python is easy to integrate with software libraries developed in other languages; this is called “wrapping”.

Python has one big drawback for the type of work I want to do, it’s very slow for numerically intensive work, around 20-1000x slower that C++.  However a “rule of thumb” with writing programs is that 90% of the time is spent using only 10% of the written code.  The approach I have taken is to rewrite the numerically intensive parts of my pieces in C++ as “engines” that I can wrap and insert into my python sketches.

So far (apart from still being a bit frustrated by OpenGL) this approach seems to work well, I’ve been able to follow the development model below comfortably.

- Conceptualisation – forming a “mental picture” of the idea, this may occur in a series of stages over several years.
- Experimentation – searching and trying ways of expressing the form of the initial conception.  This may involve spending a considerable amount of time searching the Internet middens for scraps of code, as well as writing small experimental applications.  The conceptualisation may further clarify as part of the process of experimentation.
- Construction – This is the drafting/engineering stage where the core computationally intense components are constructed.
- Refinement – Once the core components have been constructed and a framework to place them in developed, then a process of iterative refinement begins.  This might involve tuning numerical parameters, trying our different functionality.  This is largely a meditative process; watch, ponder, try something else, repeat until satisfied.

##### NPR – Non Photographic Representation

Another consideration since early experimental works is the process of developing representations or renderings of source images using discrete elements such as text.   In computer science this fall into the area of research called NPR or Non Photographic Representation, and has a number of applications:

- Creating diagrammatic views from photographic or 3D models as illustrative aids.
- Aesthetic tools, filters for programs such as Photoshop to turn images into charcoal drawings or paintings for instance.
- Image synthesis – constructing new compositions using the characteristics of existing images.

<span id="_ftnref13"></span>

[13]

I haven’t as yet found a direct application for these algorithms, but a useful concept that emerged from these readings was the idea of image salience, of abstracting or reducing an image to salient marks or regions or areas.

I’ve continued to develop and refine my own crude recipes, for instance:

Place a word at this point aligned to the contours of the source image and of the same tone

- Randomly select a point on the image plane
- Randomly select a point on the image plane
- Repeat reducing the size of each work until the image is tonally present
- Find the outlines of the image and place a small word at each point on the outline.

##### Works in Progress:

##### Ocular Coincidences

##### Earlier version – Memetic Variations

- Coded with C/C++, difficult to modify and explore
- No clear conceptual underpinning
- Difficulties with target image perception.

##### Images of “eyes” and “eggs”

The text for this work comes from Georges Bataille Commentary upon the novella “Story of the Eye” in which he describes his childhood and circumstances in which he wrote the novella.

Bataille had an amazing interdisciplinary talent — he drew from diverse influences and used diverse modes of discourse to create his work. His novel The Story of the Eye, for example, published under the pseudonym Lord Auch (literally, Lord "to the shithouse" — "auch" being slang for telling somebody off by sending them to the toilet), was initially read as pure pornography, while interpretation of the work has gradually matured to reveal the considerable philosophical and emotional depth that is characteristic of other writers who have been categorized within "literature of transgression." The imagery of the novel is built upon a series of metaphors which in turn refer to philosophical constructs developed in his work: the eye, the egg, the sun, the earth, the testicle.

<span id="_ftnref14"></span>

[14]

##### Kinesthetic qualities of movement: splines, springs: deterministic or chaotic

I have experimented with a number of ways of constructing movement of the text fragments from one formed image to the next.  The classical approach is to use pre-computed cubic splines so that the text “flows” from one predetermined position to the next.  While this is visually soothing, I find it dull, probably too much exposure to spline interpolation.

The other approach has been to use an analogue of physical springs to attract the objects into position.  While this is still deterministic, it is has a richer range of dynamical behaviour. The final approach has been to use a modified tuned spring.

I made some experiments early in the course with cellular automata, which would form images by jostling together and plan to return and retry this approach.

##### Stories about You

##### Description

- Web cam mounted in gallery (well lit, but unobtrusive) detects and grabs image of face from gallery visitor using the Intel Open Computer Vision Library.
- Image is processed into a set of edges (lines) using Vigra computer vision library.
- Edges are sorted into sets of points and associated with phrases.  The text comes from a “confession” web site <http://notproud.com> 

<span id="_ftnref15"></span>

[15]
- The edges are rendered using this text in another part of the gallery on either a high-resolution screen or projector.

##### Intention

Confessions are a quintessential part of the interior monologue between the constructs forming the illusion of self.  The Internet allows confession to be an anonymous act, but at the same time partaking and transgressing the salacious qualities of gossip.  The intention is to set up a chance meditative encounter between the viewer, their image and prurient interest in the unacknowledged facets of public persona.

<span id="_ftnref16"></span>

[16]

##### Progress

- All elements are functional, but not fully integrated.
- Implementation of Verlet integration scheme

<span id="_ftnref17"></span>

[17] (enables ribbon simulation) has a wide range of applications for modelling dynamic behaviour.
- Some technical issues with rendering transparency
- Requires trial installation, and further refinement of edge rendering.
- May look at breaking ribbons of text into discrete words, to add tone to rendition of face.
- May look at including whole head (ears, chin, scalp) to improve recognition.

##### Potential and Future Directions

So far animations form images, rather than forms.

##### Further develop skills and techniques with OpenGL and Shader Languages

- Depth independent transparency
- Soft shadows
- Lighting and materials

##### Multi screen works

- Done some investigation into multi-screen display systems, using a package called Chromium

<span id="_ftnref18"></span>

[18] which apparently provides a way to transparently map OpenGL applications onto multiple screens.
- Have done some experimentation with reflecting displays on sheets of acetate, and played with ideas for circular projection systems.
- I have a long-term tension with the screen as an object rather than an image space, multi-screen or different display systems may provide a means to create different display spaces.

##### Domestic single screen packaging

In many ways I’m more interested in creating work outside a gallery setting.  Contemplation and meditation are aspects of the work I’d like to emphasise, which are foreign to the process of galley consumption.  A number of possibilities exist:

- Objectification, manifesting the work as a physical object/device consisting of screen with inbuilt processor and program.  This has the advantages of being able to solidify the work into a single form and experience.
- As a software package like a screensaver.
- As a web based work, this would involve rewriting the software as Java, this has the advantage of reaching a much wider audience, and participating in the global dialogue of software art, and the internet art exhibitions/competitions.

##### Idea Ecology

A circular multi-screen work in which fragments of texts would “flock” together to form larger entities.

---



<span id="ftn1"></span>





<span id="_ftn1"></span>

  
[1] Definition from Phillip Galanter.



<span id="ftn2"></span>





<span id="_ftn2"></span>

[2] Delivered semester 2, 2004.



<span id="ftn3"></span>





<span id="_ftn3"></span>

[3] Open source software generally denotes that the source code of computer software is open source as to study, change, and improve its design through the availability of its source code under an open source license, and is usually developed collaboratively.



<span id="ftn4"></span>





<span id="_ftn4"></span>

[4] <http://www.processing.org>



<span id="ftn5"></span>





<span id="_ftn5"></span>

[5] <http://freesoftware.ircam.fr>



<span id="ftn6"></span>





<span id="_ftn6"></span>

[6] The Gimp is an open source image editing program equivalent in functionality if not polish to Adobe Photoshop <http://www.gimp.org>



<span id="ftn7"></span>





<span id="_ftn7"></span>

[7] This project was called the writing machine <http://www.thewritingmachine.org>



<span id="ftn8"></span>





<span id="_ftn8"></span>

[8] The OpenGL Programming Manual Version 2



<span id="ftn9"></span>





<span id="_ftn9"></span>

[9] For some examples of different types of expression see <http://www.99-bottles-of-beer.net/>, where the song “99 bottles of beer on the wall” is expressed in 780+ different programming languages.



<span id="ftn10"></span>





<span id="_ftn10"></span>

[10] See the project “Software Structures” by Casey Reas at <http://artport.whitney.org>



<span id="ftn11"></span>





<span id="_ftn11"></span>

[11] I would make the analogy between two children’s construction toys; Lego and Meccano.  With Lego brightly coloured bricks snap together enabling different ideas to be prototyped and refined.  Meccano involves bolting pieces of metal together with nuts and bolts, a much more time consuming and inflexible process.



<span id="ftn12"></span>





<span id="_ftn12"></span>

[12] <http://www.python.org>



<span id="ftn13"></span>





<span id="_ftn13"></span>

[13] Aaron Hertzman - <http://www.mrl.nyu.edu/projects/image-analogies/>



<span id="ftn14"></span>





<span id="_ftn14"></span>

[14] <http://en.wikipedia.org/wiki/Bataille>



<span id="ftn15"></span>





<span id="_ftn15"></span>

[15] Anonymous electronic confessions started with the 1980 “Apology Project” by Allan Bridge using an answering machine (<http://www.apologyproject.com> ).  There are numerous internet variations, such as the delightful <http://www.postsecret.com>



<span id="ftn16"></span>





<span id="_ftn16"></span>

[16] The original “confession” project was the Apology Line a telephone answering service by Allan Bridge dating from 1980. <http://www.apologyproject.com/>



<span id="ftn17"></span>





<span id="_ftn17"></span>

[17] <http://www.gamasutra.com/resource_guide/20030121/jacobson_01.shtml>



<span id="ftn18"></span>





<span id="_ftn18"></span>

 [18] <http://chromium.sourceforge.net/>
