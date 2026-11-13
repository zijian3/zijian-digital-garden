---
type: bilingual-original
book_id: level-design-book-study
---

来源：[What is level design](https://book.leveldesignbook.com/introduction.md)

<!-- id: ldb-introduction-0001 -->

# What is level design

^ldb-introduction-0001

<!-- id: ldb-introduction-0002 -->

What is a level, what is level design, and how to use this book

^ldb-introduction-0002

<!-- id: ldb-introduction-0003 -->

## What is a level

^ldb-introduction-0003

<!-- id: ldb-introduction-0004 -->

![[书架/01-书籍/The Level Design Book/资料/附件/3e21a7c563236ac181c3be88.jpg]]



diagram of a basketball court superimposed on overview of Blood Gulch (Halo 1), by [@neilsonks (via Twitter)](https://twitter.com/neilsonks/status/1658549380691968003)

^ldb-introduction-0004

<!-- id: ldb-introduction-0005 -->

A **level** is a space where a game happens. Some examples:

^ldb-introduction-0005

<!-- id: ldb-introduction-0006 -->

* the Fortnite island, an obstacle course ("obby") in Roblox
* a basketball court, race track, or playground
* a Monopoly board, crossword puzzle, coloring book

^ldb-introduction-0006

<!-- id: ldb-introduction-0007 -->

All these game spaces set **boundaries** for players to move and interact.

^ldb-introduction-0007

<!-- id: ldb-introduction-0008 -->

Different levels offer **variation.** For example all basketball courts have similar shapes, but an outdoor court and an indoor gym offer different **experiences**, **cultures,** and **moods.**

^ldb-introduction-0008

<!-- id: ldb-introduction-0009 -->

Level designers focus on how different game spaces can make players **feel** and **behave**.

^ldb-introduction-0009

<!-- id: ldb-introduction-0010 -->

## What is level design

^ldb-introduction-0010

<!-- id: ldb-introduction-0011 -->

We define level design broadly, but with a specific disclaimer:

^ldb-introduction-0011

<!-- id: ldb-introduction-0012 -->

**Level design is the practice of planning and building spaces for video games...**

^ldb-introduction-0012

<!-- id: ldb-introduction-0013 -->

**... usually first-person or third-person action shooters.**

^ldb-introduction-0013

<!-- id: ldb-introduction-0014 -->

This book is still useful for sidescrolling platformers, top-down strategy games, or non-combat games. But for better or worse, most level design theory engages with 3D shooters as the default medium, dating back to the invention of the level designer role during the shooter-heavy 1990s.

^ldb-introduction-0014

<!-- id: ldb-introduction-0015 -->

*For more about the history of the level designer role, see* [*History of the level designer*](https://book.leveldesignbook.com/culture/history-level-designer.md)*.*

^ldb-introduction-0015

<!-- id: ldb-introduction-0016 -->

![[书架/01-书籍/The Level Design Book/资料/附件/6754182812eeae5abd118b31.jpg]]

*"island arrival" blockout development screenshot by Em Schatz for Uncharted 4*

^ldb-introduction-0016

<!-- id: ldb-introduction-0017 -->

### Functional level design vs. environment art

^ldb-introduction-0017

<!-- id: ldb-introduction-0018 -->

Level designers focus on shaping player behavior. In large studios, they often write documentation, draft [layouts](https://book.leveldesignbook.com/process/layout.md), build [blockouts](https://book.leveldesignbook.com/process/blockout.md), observe [playtests](https://book.leveldesignbook.com/process/blockout/playtesting.md), and [balance](https://book.leveldesignbook.com/process/combat/balance.md) maps and [encounters](https://book.leveldesignbook.com/process/combat/encounter.md).

^ldb-introduction-0018

<!-- id: ldb-introduction-0019 -->

In contrast, an **environment artist** focuses more on graphics. They [art pass](https://book.leveldesignbook.com/process/env-art.md) models, materials, set dressing, and [lighting](https://book.leveldesignbook.com/process/lighting.md) to refine the level's visual appearance. While this is mostly decoration, good environment art supports experience design goals and helps players play.

^ldb-introduction-0019

<!-- id: ldb-introduction-0020 -->

So there are two ways to understand level design:

^ldb-introduction-0020

<!-- id: ldb-introduction-0021 -->

* *formal industrial sense* of capital-L capital-D "Level Design" *without environment art*
* *broad common sense* "level design" *includes environment art* / anything in a level

^ldb-introduction-0021

<!-- id: ldb-introduction-0022 -->

In this book we emphasize the *formal industrial* "Level Design" for learning purposes, but always remember that your players engage with *broad common sense* "level design" as a whole.

^ldb-introduction-0022

<!-- id: ldb-introduction-0023 -->

![[书架/01-书籍/The Level Design Book/资料/附件/edc5f67eef9581f6f7cf1ad9.jpg]]

*diagram comparing "Level Design" vs "level design" vs "environment art", using process images of Gallente Research Facility from Dust 514*

^ldb-introduction-0023

<!-- id: ldb-introduction-0024 -->

### Room design vs. world design

^ldb-introduction-0024

<!-- id: ldb-introduction-0025 -->

Level designers can spend days or even weeks designing a single room.

^ldb-introduction-0025

<!-- id: ldb-introduction-0026 -->

But for a huge battle royale, open world, or MMO with hundreds / thousands of rooms, agonizing over a single room is impractical. A **world designer** considers [flow](https://book.leveldesignbook.com/process/layout/flow.md) and [wayfinding](https://book.leveldesignbook.com/process/blockout/wayfinding.md) for neighborhoods instead of houses, biomes instead of places, categories instead of instances. This generic approach lets players and systems breathe. But without players or systems to fill that void, the resulting world may feel empty or bland.

^ldb-introduction-0026

<!-- id: ldb-introduction-0027 -->

To build a directed or scripted experience, obsess over every room like an architect.

^ldb-introduction-0027

<!-- id: ldb-introduction-0028 -->

But for player-heavy system-heavy games with lots of space, world design offers the lighter touch of an urban planner.

^ldb-introduction-0028

<!-- id: ldb-introduction-0029 -->

![[书架/01-书籍/The Level Design Book/资料/附件/4dd0785c83c5e983eb40b8e0.jpg]]

*in "Pleasant Park" in Fortnite, the individual room layout of each house matters less than the overall shape of the neighborhood*

^ldb-introduction-0029

<!-- id: ldb-introduction-0030 -->

### Theory vs. "go map"

^ldb-introduction-0030

<!-- id: ldb-introduction-0031 -->

This is a book, so obviously we think reading is good.

^ldb-introduction-0031

<!-- id: ldb-introduction-0032 -->

But as with any other art, a book can only introduce you to the craft. At some point you just have to close the book and go build some levels.

^ldb-introduction-0032

<!-- id: ldb-introduction-0033 -->

If you ask a Quake community mapper a lot of questions, there is a tradition to respond with the blunt answer: **"go map."** This curt expression might seem rude but it intends to nurture -- as if to say, "stop procrastinating, you'll figure it out; now go try to do it, you're ready."

^ldb-introduction-0033

<!-- id: ldb-introduction-0034 -->

The only way to become a level designer... is to make levels. Ideally, a lot of levels.

^ldb-introduction-0034

<!-- id: ldb-introduction-0035 -->

*Don't know what to make? See our list of suggested* [*Projects*](https://book.leveldesignbook.com/learning/projects.md)*.*

^ldb-introduction-0035

<!-- id: ldb-introduction-0036 -->

Sometimes we say "map" instead of "level." A map implies a free-form space that supports variety, while a level implies more scripted direction.

^ldb-introduction-0036

<!-- id: ldb-introduction-0037 -->

But it's not a big deal. Use these words interchangeably.

^ldb-introduction-0037

<!-- id: ldb-introduction-0038 -->

![[书架/01-书籍/The Level Design Book/资料/附件/4b3745c9da8c8ed395bb89cb.jpg]]

*screenshot of start hub in Quake 1 mod Arcane Dimensions, by Simon "sock" O'Callaghan et al *

^ldb-introduction-0038

<!-- id: ldb-introduction-0039 -->

## Philosophy

^ldb-introduction-0039

<!-- id: ldb-introduction-0040 -->

This book was written with specific ideals and beliefs about level design.

^ldb-introduction-0040

<!-- id: ldb-introduction-0041 -->

### Cleaner theory

^ldb-introduction-0041

<!-- id: ldb-introduction-0042 -->

Most level design books are either too academic and conceptual, or too commercial and reductive. We aim to explain and expand the same language that working level designers use, while also remaining critical enough to prune lazy thinking.

^ldb-introduction-0042

<!-- id: ldb-introduction-0043 -->

Level designers often lack language for discussing shape and volume, and benefit greatly from the architectural concept of [massing](https://book.leveldesignbook.com/process/blockout/massing.md). We cite outside concepts without realizing the deeper roots; for example, [critical paths](https://book.leveldesignbook.com/process/layout/flow.md#critical-path) come from critical path method, a scoping and dependency-checking tool in engineering. When we're imprecise with words and theory, thinking and communication suffers.

^ldb-introduction-0043

<!-- id: ldb-introduction-0044 -->

![[书架/01-书籍/The Level Design Book/资料/附件/6510edb23be7b7279cd08c35.png]]

*Various daylighting strategies used in architecture, by Francis Ching from "Form, Space, and Order"*

^ldb-introduction-0044

<!-- id: ldb-introduction-0045 -->

### Zooming out

^ldb-introduction-0045

<!-- id: ldb-introduction-0046 -->

Although level designers should focus on player behavior, sometimes we must zoom out and see the big picture.

^ldb-introduction-0046

<!-- id: ldb-introduction-0047 -->

A level is a combination of spatial design, art, psychology, programming, and culture. From the player's perspective, there is no difference between level design and environment art. Anything that affects the game world is level design.

^ldb-introduction-0047

<!-- id: ldb-introduction-0048 -->

Avoid the lure of simplistic dos-and-don'ts. Levels are more than collections of rooms and cover boxes, and more than landscapes with rocks and trees sprinkled on top. A level possesses history and culture and intent, and as responsible designers we must consider the entire play experience.

^ldb-introduction-0048

<!-- id: ldb-introduction-0049 -->

![[书架/01-书籍/The Level Design Book/资料/附件/e4a7a4b4e355ee3a6765a1f2.png]]

*still from "An Approach to Holistic Level Design" by Steve Lee at GDC 2017*

^ldb-introduction-0049

<!-- id: ldb-introduction-0050 -->

### Stay alive and free

^ldb-introduction-0050

<!-- id: ldb-introduction-0051 -->

The printed format tends to doom level design books to obsolescence within a few years. Fortunately, this book lives online. For the foreseeable future, we intend to continue updating the book as new developments or trends in level design emerge. Don't die.

^ldb-introduction-0051

<!-- id: ldb-introduction-0052 -->

This online book will stay free and open access until its servers shutdown -- and even then, its content will likely be archived across the internet. The level design community collectively made level design, and so it should continue to belong freely to the community. **We will never paywall this book nor sell any copies of this book.**

^ldb-introduction-0052

<!-- id: ldb-introduction-0053 -->

Unattributed book text (and unattributed images / content) are [licensed](https://book.leveldesignbook.com/appendix/license.md) under a permissive Creative Commons BY-NC-SA 4.0 license. You cannot sell this book nor sell any ports / translations. **All copies, translations, and derivative works must remain free and open access.**

^ldb-introduction-0053

<!-- id: ldb-introduction-0054 -->

![[书架/01-书籍/The Level Design Book/资料/附件/878fa90416e6fa5d6e76fc77.png]]

*all unattributed text and images are licensed under CC-BY-NC-SA 4.0*

^ldb-introduction-0054

<!-- id: ldb-introduction-0055 -->

## How to use this book

^ldb-introduction-0055

<!-- id: ldb-introduction-0056 -->

The book consists of four sections:

^ldb-introduction-0056

<!-- id: ldb-introduction-0057 -->

[**Process**](https://book.leveldesignbook.com/process/overview.md) details core level design concepts, and it is essential for beginners and students who need to learn level design workflows and language. Most readers should start here.

^ldb-introduction-0057

<!-- id: ldb-introduction-0058 -->

[**Culture**](https://book.leveldesignbook.com/culture/overview.md) covers level design trends from various perspectives, and offers short primers on the history of architecture, lighting, and other crafts adjacent to level design.

^ldb-introduction-0058

<!-- id: ldb-introduction-0059 -->

[**Studies**](https://book.leveldesignbook.com/studies/overview.md) analyze and unpack how a particular level works, accompanied by diagrams and screenshots.

^ldb-introduction-0059

<!-- id: ldb-introduction-0060 -->

[**Projects**](https://book.leveldesignbook.com/learning/projects.md) are self-guided tutorials and project ideas for students and hobbyists. Teachers should check [Notes for educators](https://book.leveldesignbook.com/learning/notes.md).

^ldb-introduction-0060

<!-- id: ldb-introduction-0061 -->

There's also an appendix, featuring a [**Tools** ](https://book.leveldesignbook.com/appendix/tools.md)list with recommended software and game engines, and links to additional level design [**Assets and Resources**](https://book.leveldesignbook.com/appendix/resources.md) (free models and textures, recommendations for other level design books, etc.) Lastly, we strongly recommend joining a level design [**Community**](https://book.leveldesignbook.com/appendix/communities.md), because a book can't love you back.

^ldb-introduction-0061

<!-- id: ldb-introduction-0062 -->

![[书架/01-书籍/The Level Design Book/资料/附件/e80a697ef4337e4144f9a844.jpg]]

*editor screenshot of an early open world blockout for Alba, by ustwo Games; image by Jessie Van Aelst*

^ldb-introduction-0062

<!-- id: ldb-introduction-0063 -->

## Now what?

^ldb-introduction-0063

<!-- id: ldb-introduction-0064 -->

* **Beginners:** get a general understanding of the [Process](https://book.leveldesignbook.com/process/overview.md), especially [Pre-production](https://book.leveldesignbook.com/process/preproduction.md), [Layout](https://book.leveldesignbook.com/process/layout.md), and [Blockout](https://book.leveldesignbook.com/process/blockout.md). Then pick a [Tool](https://book.leveldesignbook.com/appendix/tools.md), join a level design [Community](https://book.leveldesignbook.com/appendix/communities.md), and *go map.*
* **Somewhat experienced:** read about specific topics such as [Pacing](https://book.leveldesignbook.com/process/preproduction/pacing.md), [Flow](https://book.leveldesignbook.com/process/layout/flow.md), [Balance](https://book.leveldesignbook.com/process/combat/balance.md), [Massing](https://book.leveldesignbook.com/process/blockout/massing.md), [Metrics](https://book.leveldesignbook.com/process/blockout/metrics.md), and [Lighting](https://book.leveldesignbook.com/process/lighting.md) that usually go neglected in most online level design tutorials. 
  * We also take a strong stance [against "leading lines"](https://book.leveldesignbook.com/process/blockout/massing/composition.md) and [against shape psychology / color psychology](https://book.leveldesignbook.com/process/env-art/psychology.md), arguing these theories are either misleading, ineffective, or of limited use to level designers. 
* **Very experienced:** see our critical design [Studies](https://book.leveldesignbook.com/studies/overview.md), and maybe even contribute some of your own.

^ldb-introduction-0064
