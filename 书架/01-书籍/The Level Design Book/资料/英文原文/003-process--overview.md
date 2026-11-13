---
type: bilingual-original
book_id: level-design-book-study
---

来源：[How to make a level](https://book.leveldesignbook.com/process/overview.md)

<!-- id: ldb-process--overview-0001 -->

# How to make a level

^ldb-process--overview-0001

<!-- id: ldb-process--overview-0002 -->

Overview of general workflow and concepts for video game level design

^ldb-process--overview-0002

<!-- id: ldb-process--overview-0003 -->

Most 3D level design projects involve this process:

^ldb-process--overview-0003

<!-- id: ldb-process--overview-0004 -->

1. [**Pre-production**](https://book.leveldesignbook.com/process/preproduction.md): plan out the big ideas and overall experience design.
2. [**Combat**](https://book.leveldesignbook.com/process/combat.md) **(optional)**: for combat games, define how player(s) and enemy types interact.
3. [**Layout**](https://book.leveldesignbook.com/process/layout.md)**:** sketch a visual top-down 2D plan for a level.
4. [**Blockout**](https://book.leveldesignbook.com/process/blockout.md)**:** build a basic in-game 3D rough draft and playtest it.
5. [**Scripting**](https://book.leveldesignbook.com/process/scripting.md): integrate events and behaviors (missions, quests, doors, buttons, AI)
6. [**Lighting**](https://book.leveldesignbook.com/process/lighting.md)**:** arrange light sources for depth and readability
7. [**Environment Art**](https://book.leveldesignbook.com/process/env-art.md): "art pass" the level with props and set dressing
8. [**Release**](https://book.leveldesignbook.com/process/release.md): document, publicize, and publish the project.

^ldb-process--overview-0004

<!-- id: ldb-process--overview-0005 -->

If you don't know where to start, try doing everything. With more experience, you will learn when to skip or expand a phase.

^ldb-process--overview-0005

<!-- id: ldb-process--overview-0006 -->

![[书架/01-书籍/The Level Design Book/资料/附件/00bebba7f3a1f8c7c6486fc8.jpg]]

*underpass in de\_dust by Dave "DaveJ" Johnston, for Counter-Strike 1.6*

^ldb-process--overview-0006

<!-- id: ldb-process--overview-0007 -->

## Tailor the process

^ldb-process--overview-0007

<!-- id: ldb-process--overview-0008 -->

Every level / project has different needs. There is no single foolproof way to make a level.

^ldb-process--overview-0008

<!-- id: ldb-process--overview-0009 -->

* **Group projects** need more [**pre-production**](https://book.leveldesignbook.com/process/preproduction.md) and planning, like [pacing](https://book.leveldesignbook.com/process/preproduction/pacing.md) outlines and [layout](https://book.leveldesignbook.com/process/layout.md) drawings. Without enough communication and documentation, collaborators can't collaborate.
* [**Combat**](https://book.leveldesignbook.com/process/combat.md) **games / multiplayer maps** need more [**blockout**](https://book.leveldesignbook.com/process/blockout.md) time to tune [encounters](https://book.leveldesignbook.com/process/combat/encounter.md) and [map balance](https://book.leveldesignbook.com/process/combat/balance.md) with a strong focus on [**playtesting**](https://book.leveldesignbook.com/process/blockout/playtesting.md)**.**
* **Single player levels with a** [**storytelling**](https://book.leveldesignbook.com/process/env-art/storytelling.md) **focus** benefit less from a long blockout period. That may sound appealing but it's actually a special hell with zero certainty. When is a story "good enough"? You'll need a lot of iterations on [scripting](https://book.leveldesignbook.com/process/scripting.md) and [environment art](https://book.leveldesignbook.com/process/env-art.md). If your story changes, you'll have to redo everything, and it's hard to keep everything in sync. Ever play a game where the story doesn't make sense? That's probably going to be your game too.

^ldb-process--overview-0009

<!-- id: ldb-process--overview-0010 -->

## Process overview

^ldb-process--overview-0010

<!-- id: ldb-process--overview-0011 -->

### 1. [Pre-production](https://book.leveldesignbook.com/process/preproduction.md)

^ldb-process--overview-0011

<!-- id: ldb-process--overview-0012 -->

**Pre-production** is about planning the basic shape and scope of the project. What is the project about? What are the design goals and constraints?

^ldb-process--overview-0012

<!-- id: ldb-process--overview-0013 -->

Beginners often neglect project planning entirely, while experienced designers sometimes over-plan. Big commercial studios often spend months or even years in pre-production. When collaborating in a group, this phase is very important because this is when you all align your expectations. When working solo as a hobbyist, you can probably get away with less planning.

^ldb-process--overview-0013

<!-- id: ldb-process--overview-0014 -->

Pre-production plans are usually text documents, boards with movable cards, and spreadsheets.

^ldb-process--overview-0014

<!-- id: ldb-process--overview-0015 -->

*For more on conceptual planning, see* [*Pre-production*](https://book.leveldesignbook.com/process/preproduction.md)

^ldb-process--overview-0015

<!-- id: ldb-process--overview-0016 -->

![[书架/01-书籍/The Level Design Book/资料/附件/1a3d516f24aa684afd5d3560.jpg]]

*photo of internal planning board for The Last Of Us (Naughty Dog), from "Videogames" at Victoria and Albert Museum*

^ldb-process--overview-0016

<!-- id: ldb-process--overview-0017 -->

### 2. [Combat design](https://book.leveldesignbook.com/process/combat.md) (optional)

^ldb-process--overview-0017

<!-- id: ldb-process--overview-0018 -->

If your project is about combat, then what does a typical fight look like, what is a battle made of? How do players prepare? How can you make fights feel varied and fresh?

^ldb-process--overview-0018

<!-- id: ldb-process--overview-0019 -->

Combat is like any other game system or mechanic. You should define these experience design goals *before* you make levels for them.

^ldb-process--overview-0019

<!-- id: ldb-process--overview-0020 -->

If you're making a combat game from scratch, the fights won't "feel good" until programmers and artists make it functional and readable. You basically have to make the whole game before you'll know what the combat feels like! Because it's so much work, we recommend modding combat games so you can practice on pre-built battle-tested systems.

^ldb-process--overview-0020

<!-- id: ldb-process--overview-0021 -->

*For more on designing fights, weapons, and enemies, see* [*Combat*](https://book.leveldesignbook.com/process/combat.md)*.*

^ldb-process--overview-0021

<!-- id: ldb-process--overview-0022 -->

*For a list of recommended combat games to mod, see* [*Tools*](https://book.leveldesignbook.com/appendix/tools.md)*.*

^ldb-process--overview-0022

<!-- id: ldb-process--overview-0023 -->

![[书架/01-书籍/The Level Design Book/资料/附件/3308af44e5a9bfadbb105309.png]]

*spreadsheet breakdown showing the moveset matrix for valkyrie bosses in God of War (2018), ​by Jason de Heras (via Twitter)*

^ldb-process--overview-0023

<!-- id: ldb-process--overview-0024 -->

### 3. [Layout](https://book.leveldesignbook.com/process/layout.md)

^ldb-process--overview-0024

<!-- id: ldb-process--overview-0025 -->

The **layout** is the basic structure of the level, usually a flat 2D drawing of core areas and elements.

^ldb-process--overview-0025

<!-- id: ldb-process--overview-0026 -->

For a small solo hobby project, a simple layout sketch, even a scribble, can be enough.

^ldb-process--overview-0026

<!-- id: ldb-process--overview-0027 -->

For a group / big project, detailed layout drawings are important communication tools. No one can read your mind; if you don't visualize it and talk about it, then no one will know what you want.

^ldb-process--overview-0027

<!-- id: ldb-process--overview-0028 -->

Layout drawings are usually top-down 2D floor plans, but isometric / perspective drawings are common too. Remember, this isn't about being a great artist; it's about communication! The drawing is a visual plan for where the player can go and what they can do.

^ldb-process--overview-0028

<!-- id: ldb-process--overview-0029 -->

*For more on visual space planning, see* [*Layout*](https://book.leveldesignbook.com/process/layout.md)

^ldb-process--overview-0029

<!-- id: ldb-process--overview-0030 -->

![[书架/01-书籍/The Level Design Book/资料/附件/9f751eb812abd7aa45beb618.jpg]]

*layout drawing of multiplayer map "Warpath" for Team Fortress Classic, by Robin Walker*

^ldb-process--overview-0030

<!-- id: ldb-process--overview-0031 -->

### 4. [Blockout](https://book.leveldesignbook.com/process/blockout.md)

^ldb-process--overview-0031

<!-- id: ldb-process--overview-0032 -->

A **blockout** is a playable rough draft of the level, built with simple blocky 3D shapes in low detail.

^ldb-process--overview-0032

<!-- id: ldb-process--overview-0033 -->

We prototype the basic structure of the level so we can playtest it within the game engine. Playtesting helps us decide whether the level is too small or too big, confusing or entertaining, balanced or broken, etc.

^ldb-process--overview-0033

<!-- id: ldb-process--overview-0034 -->

This playtesting is important for any combat game, or anything where rearranging a room can cause big changes in player behavior. If you realize a room design isn't working, then you can modify it more easily when it is made of simple shapes.

^ldb-process--overview-0034

<!-- id: ldb-process--overview-0035 -->

Blockout files are playable game levels / scene files loaded into the game engine.

^ldb-process--overview-0035

<!-- id: ldb-process--overview-0036 -->

*For more on in-game 3D prototyping, see* [*Blockout*](https://book.leveldesignbook.com/process/blockout.md)

^ldb-process--overview-0036

<!-- id: ldb-process--overview-0037 -->

![[书架/01-书籍/The Level Design Book/资料/附件/6754182812eeae5abd118b31.jpg]]

*blockout screenshot for a cliff level in Uncharted 4 (Naughty Dog), by Em Schatz*

^ldb-process--overview-0037

<!-- id: ldb-process--overview-0038 -->

### 5. [Scripting](https://book.leveldesignbook.com/process/scripting.md)

^ldb-process--overview-0038

<!-- id: ldb-process--overview-0039 -->

**Scripting** is about integrating behaviors, events, and game logic into a level.

^ldb-process--overview-0039

<!-- id: ldb-process--overview-0040 -->

[Door scripting](https://book.leveldesignbook.com/process/scripting/doors.md) is one of the most difficult problems in game development. Trains and moving platforms are even more complicated. It's better to start with buttons and collectibles.

^ldb-process--overview-0040

<!-- id: ldb-process--overview-0041 -->

Mission objectives, quests, cutscenes, choreography -- and any AI control / combat / [encounter design](https://book.leveldesignbook.com/process/combat/encounter.md) -- often rely on scripting. If you're scared of coding, don't be afraid, many game engines and toolsets have special scripting languages and tools to simplify the programming process.

^ldb-process--overview-0041

<!-- id: ldb-process--overview-0042 -->

Level design culture tends to underappreciates scripters, yet scripting is what makes a level feel "alive" and is crucial for transforming a map into an experience.

^ldb-process--overview-0042

<!-- id: ldb-process--overview-0043 -->

*For more about making levels do stuff, see* [*Scripting*](https://book.leveldesignbook.com/process/scripting.md)

^ldb-process--overview-0043

<!-- id: ldb-process--overview-0044 -->

![[书架/01-书籍/The Level Design Book/资料/附件/e5269bda62612df7a9c02fc1.jpg]]

*in an early version of Gone Home, doors didn't quite work correctly... from blog post "Code Judo" by Johnnemann Nordhagen*

^ldb-process--overview-0044

<!-- id: ldb-process--overview-0045 -->

### 6. [Lighting](https://book.leveldesignbook.com/process/lighting.md)

^ldb-process--overview-0045

<!-- id: ldb-process--overview-0046 -->

**Lighting** adds shadow and depth to a blockout, helping players understand the core shape of the level.

^ldb-process--overview-0046

<!-- id: ldb-process--overview-0047 -->

Without light, the 3D game world will feel more like a flat 2D image, and it will be difficult to gauge distances or understand the full layout. Light and shadow also serve as a form of cover / layer of information essential for combat gameplay.

^ldb-process--overview-0047

<!-- id: ldb-process--overview-0048 -->

While the game industry usually treats lighting more as a decorative facet of environment art, we argue that lighting has crucial gameplay functions and must be crafted in deep consultation with level designers.

^ldb-process--overview-0048

<!-- id: ldb-process--overview-0049 -->

*For more on lighting design for gameplay, see* [*Lighting*](https://book.leveldesignbook.com/process/lighting.md)*.*

^ldb-process--overview-0049

<!-- id: ldb-process--overview-0050 -->

![[书架/01-书籍/The Level Design Book/资料/附件/813c88184716ead3996e08d3.jpg]]



medieval lighting study with light entities [by Harley Wilson (via Artstation.com)](https://www.artstation.com/artwork/lBLzJ)

^ldb-process--overview-0050

<!-- id: ldb-process--overview-0051 -->

### 7. [Environment Art](https://book.leveldesignbook.com/process/env-art.md)

^ldb-process--overview-0051

<!-- id: ldb-process--overview-0052 -->

Once you have enough certainty about the overall shape and flow of the level, you can begin adding more **environment art,** or visual detail.

^ldb-process--overview-0052

<!-- id: ldb-process--overview-0053 -->

An **art pass** is the process of adding these details. Most projects will require multiple art passes.

^ldb-process--overview-0053

<!-- id: ldb-process--overview-0054 -->

Many people think art passing is the "fun part." Beginners often rush too quickly into art passing without adequate planning, layout, or blockout work. A premature art pass locks-in early design mistakes because it becomes "expensive" to change the level and thus redo all the artwork. So, resist the urge! Don't rush into an art pass!

^ldb-process--overview-0054

<!-- id: ldb-process--overview-0055 -->

*For more about making levels pretty, see* [*Environment Art*](https://book.leveldesignbook.com/process/env-art.md)

^ldb-process--overview-0055

<!-- id: ldb-process--overview-0056 -->

![[书架/01-书籍/The Level Design Book/资料/附件/e6fc23b9c13e59852a84949e.gif]]

*animated GIF of development process for a snowy military dock level in Sniper Elite*

^ldb-process--overview-0056

<!-- id: ldb-process--overview-0057 -->

### 8. [Release](https://book.leveldesignbook.com/process/release.md)

^ldb-process--overview-0057

<!-- id: ldb-process--overview-0058 -->

When the project is complete, it is time to **release** and make sure it reaches your audience.

^ldb-process--overview-0058

<!-- id: ldb-process--overview-0059 -->

For commercial projects, the game launch is just the beginning of the nightmare -- you must continue to market and publicize the project, gauge user feedback, ship bug fixes, and even build out additional post-launch content.

^ldb-process--overview-0059

<!-- id: ldb-process--overview-0060 -->

For personal portfolio projects, you must document the level design properly, or else no one will understand what you did. Without effective documentation, the project basically does not exist.

^ldb-process--overview-0060

<!-- id: ldb-process--overview-0061 -->

Beginners often do not put enough time into the release phase, and assume the project will speak for itself -- *but if no one knows about it, then your work has no one to speak to.*

^ldb-process--overview-0061

<!-- id: ldb-process--overview-0062 -->

*For more on publishing a level / building a portfolio, see* [*Release*](https://book.leveldesignbook.com/process/release.md)*.*

^ldb-process--overview-0062

<!-- id: ldb-process--overview-0063 -->

## To review

^ldb-process--overview-0063

<!-- id: ldb-process--overview-0064 -->

Level design usually involves multiple steps, in this general order: (1) pre-production, (2) combat design (unless it's not a combat game), (3) layout, (4) blockout, (5) scripting, (6) lighting, (7) environment art, and (8) release.

^ldb-process--overview-0064

<!-- id: ldb-process--overview-0065 -->

But every project is different. Sometimes you may want to skip a layout phase, or expand a scripting phase, or do environment art before scripting, etc.

^ldb-process--overview-0065

<!-- id: ldb-process--overview-0066 -->

If you are early in a project or early your level design career, you should probably try doing everything until you figure out what process works best for you.

^ldb-process--overview-0066

<!-- id: ldb-process--overview-0067 -->

## Now what?

^ldb-process--overview-0067

<!-- id: ldb-process--overview-0068 -->

* Start with the beginning -- learn about [pre-production](https://book.leveldesignbook.com/process/preproduction.md) for level design. Even just a little bit of planning will help a lot. It will help you figure out what the hell you're doing.
* Day-to-day, most level designers tend to focus on the [layout](https://book.leveldesignbook.com/process/layout.md) and [blockout](https://book.leveldesignbook.com/process/blockout.md).

^ldb-process--overview-0068
