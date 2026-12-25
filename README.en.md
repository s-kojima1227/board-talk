<h1 align="center"><img src="images/logo.png" width="420" alt="board-talk"></h1>

<p align="center"><a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT License"></a> <img src="https://img.shields.io/badge/Claude%20Code-plugin-D97757" alt="Claude Code plugin"> <img src="https://img.shields.io/badge/version-0.2.0-brightgreen" alt="version 0.2.0"></p>

<p align="center"><strong>Talk things through with Claude on a whiteboard, not in long chat messages.</strong><br><a href="README.md">日本語</a></p>

<p align="center"><img src="images/hero-en.svg" width="100%" alt="An illustration of board-talk in use: one-line replies in chat on the left; on the whiteboard, a table and a diagram branching out from one question"></p>

<p align="center"><sub>An illustration, not a screenshot. The real app differs in detail.</sub></p>

It starts with one starting point on the board: a question, a topic, or a half-formed idea. Comment on whatever catches your eye, and Claude answers by growing a branch from that spot. The answer takes the shape that fits it: a node, a diagram, a table, a sketch, or an embedded document. Chat gets one line.

The story behind it, and what changed after using it, is in this article (in Japanese): [zenn.dev/handy_inc/articles/board-talk-intro](https://zenn.dev/handy_inc/articles/board-talk-intro)

## Who it is for

- You find long chat replies tiring to read.
- As a discussion grows, you lose track of which point came from where.
- You think better with diagrams and tables than with prose.

## Requirements

- Claude Code
- Access to Claude whiteboards (the Whiteboard artifact type)

## Install

Install it as a Claude Code plugin. Two lines, no setup.

```bash
claude plugin marketplace add s-kojima1227/board-talk
claude plugin install board-talk@board-talk
```

## How to use it

<p align="center"><img src="images/usage-en.svg" width="100%" alt="How to use it, in four panels: ask in chat, one starting point appears, comment and a branch grows, repeat and tidy up when messy"></p>

1. Tell Claude: "Let's discuss this on a board: (your topic)."
2. Claude creates a board and puts one starting point on it.
3. Comment on any part of the board and send it to Claude. The answer branches out from that spot.
4. Repeat. When an area gets crowded, select it and comment "tidy this up."

## Register your own patterns

You can register a preference of the form "for this kind of request, draw it this way" as a pattern. For example: "compare options in a table", "show steps as a left-to-right flow", or "color what was verified differently from what was not". board-talk is only the base that holds the rules of the conversation; how each kind of task is drawn is yours to add.

<p align="center"><img src="images/patterns-en.svg" width="100%" alt="How patterns work: register name, when and how; they are loaded when a board talk starts; a request is matched against when; Claude draws the way how says. Stored as personal or project patterns"></p>

board-talk provides only the three things below. How you decide what goes into a pattern, and when and how you register it, is up to you.

<details>
<summary>Details (the shape of a pattern, the script, where patterns are saved)</summary>

**1. The shape of a pattern**

Three fields, all required.

| Field | Content |
| --- | --- |
| `name` | What to call it |
| `when` | When to use it |
| `how` | How to draw it (layout, what colors mean, what "done" looks like) |

Each pattern is a folder. When words alone are not enough, put a drawing script, a sample image or anything else in the same folder.

```
patterns/
  progress/
    pattern.json   … name, when, how
    board.py       … files kept with the pattern (optional)
```

**2. A script to register, list, show and remove**

[skills/board-talk/scripts/patterns.py](skills/board-talk/scripts/patterns.py). It refuses a pattern with an empty required field. Once the skill is loaded, Claude can run this script without a permission prompt. Scripts kept inside a pattern are not covered: running one goes through Claude Code's usual permission flow.

**3. Loading**

When a board conversation starts, the registered patterns are loaded. A pattern registered in the middle of a conversation is used from the next answer. A request that matches a pattern's `when` is drawn following its `how`.

Patterns are saved in one of two places. If both have the same name, the project one wins.

- Personal: the plugin's data directory (kept across plugin updates; removed when the plugin is uninstalled)
- Project: `<repository>/.claude/board-talk/patterns/` (commit it to share with your team)

The script that manages patterns runs on Python 3. Without Python 3, board-talk works without patterns.

</details>

## What the skill asks of Claude

The full text is in [skills/board-talk/SKILL.md](skills/board-talk/SKILL.md). It is written in Japanese; Claude follows it in whatever language you use.

- Start small: one starting point first.
- Connect the exchange with branches, so each answer grows from the comment it responds to.
- Choose the shape of each answer on the spot: a diagram, a table or a sketch when that says it better.
- Never rewrite what has been drawn. Corrections and decisions go on new branches.
- Reply in chat with one line.
- Do any research without making you leave the board.

## How it differs from similar tools

- Tools that branch an AI conversation on a canvas (Obsidian plugins, Flowith and others) answer with text nodes. board-talk chooses the shape of each answer to fit its content.
- Diagramming integrations (Excalidraw, tldraw, FigJam, Miro and others) are for making diagrams, and the conversation stays in chat. With board-talk, the conversation itself happens on the board.

## License

[MIT](LICENSE)
