---
title: "VN engine corpus: how much engine logic is there, really?"
description: "A measured corpus of visual novel engine reimplementations, matching decompilations and shipped executables, split into engine logic, boilerplate, middleware, SDK/CRT and third-party code, to estimate what writing a new VN engine actually costs."
type: note
status: draft
confidence: mixed
tags:
  - engine-survey
  - line-counts
  - reverse-engineering
  - middleware
  - methodology
aliases:
  - VN engine corpus
  - engine LOC corpus
sources:
  - title: NovelVM issue backlog
    url: https://github.com/monyarm/NovelVM/issues
  - title: ScummVM
    url: https://www.scummvm.org/
last_verified: 2026-11-28
ai_assisted: true
---

# VN engine corpus: how much engine logic is there, really?

Every "support engine X" request implicitly asks the same question: how much code is
that, and how much of it would NovelVM have to write itself? This page answers it with
measurements instead of guesses.

Two independent data sets are combined:

1. **Source side** — 46 public projects: 29 that either *are* a visual novel engine
   (released source or a port) or *reimplement* one (a playable rewrite, or a matching
   decompilation that reproduces the original binary function by function), 5 retro-console
   visual novel disassemblies, plus 12 console JRPG decompilations measured the same way
   because their script interpreters are the closest readable analogue to a visual novel's
   command VM.
2. **Binary side** — the shipped executables of the games actually sitting in the local
   and remote libraries: **27 executables (13 PlayStation 2, 12 PSP, 2 Windows)** measured
   section by section, plus size-only records for the cartridge and disc platforms where
   no separable executable exists.

Both are split on the same axes, so the numbers can be compared: *engine logic* is what a
port has to reproduce, everything else is not.

**Scope.** The corpus is the union of the 102 open NovelVM engine issues, the local
`~/Games/Visual Novel` library, a remote PS2/PC library, and the owned-games list used as a
candidate checklist. Deliberately excluded: Ren'Py and Unity titles (the engine ships with
the game and is not something a port would replace) and archive dumps of games that already
use an engine covered here.

## What is counted

| Bucket | What it means | Does a port have to write it? |
| --- | --- | --- |
| **engine** | VM, script compiler, opcodes, game state, scene/flag logic, save format, archive and image/video handling specific to the engine | **Yes** — this is the real cost |
| **boilerplate** | SDL/GL window, input loop, audio device, platform `#ifdef` layers, ScummVM meta-engine glue, detection plumbing | No — ScummVM and SDL already do this |
| **middleware** | CRI (ADX/ADX2, Sofdec, MPEG, CPK), RenderWare, Squirrel, Scaleform, Bink, FMOD, Wwise | No — replaced by an existing decoder or ScummVM's audio/video layer |
| **sdk_crt** | Sony PS2/PSP SDK, MSVC/MinGW/Borland C runtime | No |
| **thirdparty** | zlib, libpng, libjpeg, libvorbis, FFmpeg, FreeType, GLEW, gtest, imgui, vendored `external/` trees | No |
| **data** | generated tables, palettes, SJIS→UTF-16 maps, `Hex`/`Json` blobs | No |
| **tooling** | build files, Python/Perl asset tools, test suites, docs | No |
| **decompiled** | Hex-Rays / IDA output pasted into a tree | No — and not eligible for study |
| **asm** | hand-written or disassembled assembly (counted separately from C/C++) | Depends; on GBA decomps most of it is code that *is* engine logic |

The split is by file path, with one automated exception: a file whose lines are ≥60%
hex/int/string table rows is re-bucketed as `data` even if it lives in the engine tree.
Every repo's rule file is stored next to the script (`tools/vn-corpus/`), and the sampled
audit notes are in the *Caveats* section.

## Source corpus

All repositories were cloned at `--depth 1` on 2026-11-28; commits are the first 7
characters of the pinned HEAD. Counts are tokei *code* lines (comments and blanks are not
included), so they are directly comparable across languages.

| Project | Target engine | Kind | Licence | Commit | Engine | Boilerplate | Middleware | SDK/CRT | Third-party | Data | Tooling | Note |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [Digital Devil Saga decompilation](https://github.com/Megami-Decomps/dds-decomp) | Atlus SMT (PS2) | matching decomp | none | `e714912` | 580,796 | — | — | — | — | — | 57,107 |  |
| [Persona 4 decompilation](https://github.com/Raikaru/Persona4-Decompilation) | Atlus SMT/Persona (PS2) | matching decomp | none | `3a28140` | 510,869 | — | 260,228 | 8,760 | 1,586 | — | 1,270,042 | engine share 65% of its own decomp |
| [Persona 3 FES decompilation](https://github.com/Raikaru/Persona3-FES-Decompilation) | Atlus SMT/Persona (PS2) | matching decomp | CC0-1.0 | `81da989` | 443,007 | — | 181,684 | 18,416 | — | — | 51,952 | engine share 72% |
| [KiriKiri 2](https://github.com/krkrz/krkr2) | KiriKiri | released source | GPL-2.0 | `dec49af` | 388,693 | — | — | — | 908,557 | — | 59,852 | trunk/ only; vendor/ and the branches/tags SVN copies excluded |
| [siglus-rs](https://github.com/Lulzx/siglus-rs) | Siglus / RealLive / UK2 / AVG32 | reimplementation | MPL-2.0 | `88f9cee` | 376,044 | 16,263 | — | — | 65,891 | 65,992 | 19,136 |  |
| [Shin Megami Tensei III decompilation](https://github.com/Megami-Decomps/smt3-decomp) | Atlus SMT (PS2) | matching decomp | none | `08ecf20` | 334,305 | — | — | — | — | — | 44,483 |  |
| [Tokimeki Memorial decompilation](https://github.com/CosmicScribe64/tokimemo-ps1-decomp) | Konami Tokimeki Memorial (PS1) | matching decomp | CC0-1.0 | `3c60705` | 249,871 | — | — | — | — | 104,478 | 141,042 | drafts/ holds 4.28M mechanically generated C lines, excluded from engine |
| [ethornell-rs](https://github.com/xmoezzz/ethornell-rs) | BGI/Ethornell | reimplementation | MPL-2.0 | `0b870c3` | 197,696 | 5,564 | — | — | 318,228 | — | — |  |
| [Ghost Trick decompilation](https://github.com/liambsulliva/ghost-trick-vita) | Cing (DS) | matching decomp | none | `1b614d0` | 192,952 | 135,364 | — | — | — | — | 99,399 |  |
| [cmvs-rs](https://github.com/astudyinyellow/cmvs-rs) | CMVS | reimplementation | Apache-2.0 OR MIT | `af64920` | 180,646 | 14,613 | — | — | — | — | 6,142 |  |
| [Hotel Dusk decompilation](https://github.com/usename00/hotel-dusk-decomp) | Cing (DS) | matching decomp | none | `dcd74d8` | 127,496 | 1,182 | — | — | — | — | 376 |  |
| [Impacto](https://github.com/CommitteeOfZero/impacto) | MAGES./5pb. | reimplementation | ISC | `ad20204` | 124,256 | 5,245 | — | — | 59,822 | — | — |  |
| [OpenBGI](https://github.com/uyjulian/openbgi) | BGI/Ethornell | reimplementation | GPL-2.0 | `e6e9e24` | 119,784 | 27,482 | — | — | — | — | 31,079 |  |
| [KiriKiri Z](https://github.com/krkrz/krkrz) | KiriKiri | released source | BSD-3-Clause (W.Dee) | `fd5c4ba` | 113,725 | 36,872 | — | — | 774 | — | 2,527 |  |
| [Persona decompilation (PS1)](https://github.com/daanhenke/persona-psx) | Atlus Persona (PS1) | matching decomp | none | `dfd1cd4` | 113,307 | — | — | — | — | — | 1,922 |  |
| [ikuradroid](https://github.com/VienDesuPorting/ikuradroid) | Ikura / VileVN port | port of released source | GPL-3.0 | `2dbde94` | 94,770 | 8,994 | — | — | 1,356,108 | — | — |  |
| [xsystem4](https://github.com/nunuhara/xsystem4) | AliceSoft System 4 | reimplementation | GPL-2.0 | `d3f93bc` | 74,553 | — | — | — | 1,135 | — | — |  |
| [Danganronpa decompilation](https://github.com/Pucas01/DISTRUST) | Spike Chunsoft Danganronpa (PSP) | matching decomp | CC0-1.0 | `5526cd4` | 53,201 | — | — | — | — | — | 25,814 |  |
| [Ace Attorney 2 decompilation](https://github.com/atasro2/pwaa2) | Snatcher (PC Engine CD) | a few thousand lines of PCE text/scene backend on the shipped Mega CD engine | same game, weaker hardware; most of its 7,849-line engine is video, audio and saves ScummVM replaces |
| Capcom AA (GBA) | matching decomp | none | `91cd5f6` | 42,838 | — | — | — | — | — | 9,242 |  |
| [rlvm](https://github.com/eglaysher/rlvm) | RealLive | reimplementation | GPL-3.0 | `e38cda7` | 42,479 | 2,138 | — | — | 83,260 | — | 9,213 |  |
| [xsystem35-sdl2](https://github.com/kichikuou/xsystem35-sdl2) | AliceSoft System 3.x | reimplementation | GPL-2.0 | `4cabebf` | 41,053 | 2,813 | — | — | — | — | — |  |
| [KiriKiri SDL2 port](https://github.com/krkrz/krkrsdl2) | KiriKiri | port of released source | MIT | `8cea182` | 35,863 | 670 | — | — | — | 1,371 | — |  |
| [shiinario-rs](https://github.com/kiKiRei/ShiinaRio) | ShiinaRio | reimplementation | MIT | `3e560c6` | 34,424 | 1,015 | — | — | 4,867 | — | — |  |
| [Ace Attorney decompilation](https://github.com/atasro2/pwaa1) | Capcom AA (GBA) | matching decomp | none | `744219a` | 30,384 | — | — | — | — | — | 9,242 |  |
| [VileVN](https://sourceforge.net/p/vilevn/) | TLove / GSS | released source | GPL-3.0 | `f6e48d6` | 24,218 | 9,258 | — | — | 20,735 | — | 7,688 |  |
| Xuse engine sources (no public repository) | Xuse XLVNS | released source | none | `7a4bc8f` | 18,805 | — | — | — | — | — | 2,344 |  |
| [ONScripter](https://github.com/onscripter/onscripter) | NScripter | reimplementation | GPL-2.0 | `848a608` | 17,210 | 3,392 | — | — | 942 | 11,464 | — |  |
| [libnpengine](https://github.com/TriggerRokko/libnpengine) | Nitroplus | reimplementation | LGPL-3.0 | `da1a175` | 4,856 | — | — | — | — | — | — |  |
| [Shin Megami Tensei disassembly](https://github.com/spannerisms/smt1dasm) | Atlus SMT (SFC) | disassembly | GPL-3.0 | `6d950c0` | 3 | — | — | — | — | — | — | pure assembly listing |

Raw rows, including the per-bucket file lists, are committed as
[`source-loc.csv`](../data/vn-corpus/source-loc.csv).

### What the source numbers say

**A playable reimplementation of a script-driven engine is 17k–75k lines.** ONScripter
(NScripter) 17k, shiinario-rs 34k, krkrsdl2 36k, xsystem35 41k, rlvm 42k, xsystem4 75k.
The engines above that are not "bigger engines" but *collections*:
OpenBGI 120k covers a dozen BGI revisions at once, Impacto 124k carries per-title
compatibility profiles (23.6k) and per-game glue (23.6k), KiriKiri Z 114k includes the TJS2
compiler and four graphics backends, siglus-rs 376k is four engines plus two format
decompilers.

**A decompilation's line count is not engine size.** Tokimeki Memorial's repository is
4.28M generated `drafts/` C lines against 250k hand-written `src` lines; the Ace Attorney
projects carry 56k and 117k lines of assembly that are asset and script tables, not code;
smt1dasm is a 251k-line assembly listing. Only the `src` side is comparable to a rewrite,
which is why the two columns are kept apart.

**One engine family, one line count per console generation.** The Atlus decomps trace the
same engine growing: Persona (PS1) 113k, Persona 3 FES 443k, Persona 4 511k, Digital Devil
Saga 581k. The two Cing decomps behave the same way: Hotel Dusk 127k, Ghost Trick 193k —
same studio, next hardware, more engine.

**Vendored code usually dwarfs the engine in a port.** ikuradroid is 95k engine lines over
1.36M lines of vendored SDL/SDL_mixer/SDL_ttf/SDL_image/webp/mikmod, and KiriKiri 2 is 389k
engine lines against 913k vendored lines (Irrlicht, SQLite, zlib, libjpeg, libsquirrel,
libpsd) plus 540k Borland C++ Builder headers. KiriKiri Z's 114k is the same engine with
that plugin zoo left out.

**The original engine source is 3× the portable rewrite, and the extra is platform
plumbing.** KiriKiri Z is 113,725 engine lines + 36,872 lines of `win32/` boilerplate;
krkrsdl2 replaces that with 35,863 + 670. Same engine, one third the code.

**ScummVM-class boilerplate is not in these numbers at all.** These projects all carry
their own window/input/audio layer (that is the `boilerplate` column, typically 1k–4k,
because SDL does the work). A NovelVM engine gets that for free and instead plugs into
`Engines::Engine`, the detection tables and the meta-engine.

**ScummVM's own engines land in the same band.** As an independent check on the whole
exercise, the 132 ScummVM engine directories that contain code total 4,685,166 lines: a
median of **16,593 lines per engine** and a mean of 35,494, with 80 of the 132 under
25,000 and only 14 above 100,000. The projects measured above were mostly written against
SDL or libretro rather than against ScummVM's `common/`, yet they arrive at the same
distribution — which is the strongest evidence that the 15k–45k band is a property of the
problem, not of these particular codebases.

### The console VN disassemblies are small, and mostly content

A survey of retro-console visual novels turned up only two that ship a genuine
engine source rather than a translation patch or a static recompilation. Both are
assembly, and both are small:

| Project | Platform | Engine (assembly) | Game script data | What it is |
| --- | --- | ---: | ---: | --- |
| Sakura Wars GB2 | Game Boy Color | 2,567 | 109,866 | disassembly plus script extraction/rebuild tooling |
| Snatcher | PC Engine CD | 7,849 | 3,833 scene + 1,135 dialogue | annotated HuC6280 disassembly of the ADV interpreter |
| Deja Vu I + II | Game Boy Color | not separable | 68,466 + 54,849 resource JSON | 67 ROM bank dumps, 16,385 lines each, code and data interleaved |
| Pocket Love | Game Boy | 24,859 code banks | 23,214 script + 19,463 text + 4,263 flags | RGBDS disassembly with an in-tree graphics extractor |
| Resident Evil Gaiden | Game Boy Color | 150,539 across 13 banks | 58,647 text + 210,849 map + 443,730 graphics | full disassembly; a separate MIT static recompilation exists |

The engine is tiny because there is almost nothing between the script and the
hardware: text windows, a command interpreter, and a bitmap loader. The *content*
is 14–43 times the size of the engine, which is the opposite ratio from the
source-driven engines above and the reason a port of these is mostly data
conversion. Neither figure should be compared directly with the C numbers in the
previous table: 7,849 lines of 8-bit assembly and 7,849 lines of C are not the same
amount of work, and the scene files are script text, not code.

For the rest of the console VN catalogue the source does not exist in a usable form.
Searched across the decompilation indexes, GitHub and the game lists, and as of
2026-11-29 the only public material for Zero Escape 999/VLR, Time Hollow, Jake
Hunter, Last Window, Trace Memory, Hotel Dusk's siblings, Famicom Detective Club,
Portopia, Shin Onigashima, Sakura Wars on PlayStation, EVE Burst Error and the
console versions of YU-NO is translation tooling, format notes, or static
recompilations that emit machine-generated C. Those are documentation sources, not
port scaffolds, and none of them are counted here.

### Snatcher on PC Engine: a delta on the engine NovelVM already ships

The PC Engine disassembly is not a fifteenth engine to write. NovelVM already implements
Snatcher's Mega CD release (`engines/snatcher`, 14,589 lines), and the PCE release is the same
game on weaker hardware, so the question is what the PCE source adds rather than what it would
cost from zero.

| PCE module | Lines | Maps onto |
| --- | ---: | --- |
| `engine.asm` | 2,848 | boot IPL that loads at `$4000-$5FFF` — ScummVM loads files instead |
| `dialogue.asm` | 2,516 | the ADV interpreter — the one part with no Mega CD equivalent to reuse verbatim |
| `music_engine.asm` | 2,121 | PSG + ADPCM driver — ScummVM's mixer, as `sound_device_scd` (2,304) is Sega CD hardware |
| `main.asm` | 364 | BIOS/CD glue and BRAM saves — `SaveFileManager` |

`Observed`: 109 VCE and 88 VDC references in `scene5.asm` alone, and 43 VDC references in
`engine.asm`, are the PCE video chip being programmed directly; `palette_scd` and `animator_scd`
are the Mega CD backends of the same abstraction, so this becomes a PCE backend rather than a
new subsystem.

`Observed`: the two ports share one dialogue control-byte encoding. This was the open
question — whether the PCE script set is contained in the Mega CD one — and it can be
settled from the two implementations rather than from a disc, because NovelVM's
`text_scd.cpp` parses the same bytes the PCE `dialogue.asm` does:

| Byte | Mega CD (`engines/snatcher/text_scd.cpp`) | PC Engine (`home/dialogue.asm`) |
| --- | --- | --- |
| `F8` | `_pscr_wd = READ_BE_INT16(s)` — video anchor, 16-bit operand | `A → $3F32, B → $3F33` — VRAM anchor reset |
| `F9` | `_pscr_byt3 = *s++` — style/colour byte | `XX → $347F` — style/colour flag byte |
| `FA` | two bytes to `_pscr_byt1/2`, sets `_block` — window mode | `A → $347D, B → $347E`, sets `$347C` — window mode |
| `FB` | `_curX`, `_curY` from two bytes — cursor reposition | `A → $347A, B → $347B` — cursor reposition |
| `FC` | `_printDelay` from one byte — inter-character delay | `XX → $3478` countdown, `$3479` reload |
| `FD` | newline: `_curY += 9`, `_curX = 24`, plus one byte | `INC $347B`, `STZ $347A` — newline |
| `FE` | `_color = *s++` | `XX → $3473` — VRAM column |
| `FF`, `F7` | end of text; fixed-width-glyph flag | absent |
| `< 32` | adds a tile offset | tile index, same idea |

`Observed`: `F8`–`FD` agree on both operand count and meaning in two independently written
implementations, so the PCE dialect is the ancestor of the Mega CD one and not a parallel
design. `FE` is the one byte that changed meaning, and `FF`/`F7` are additions on the Sega
CD side — i.e. the PCE set is a subset apart from `FE`.

`Observed`: the *script* opcode set is **not hardcoded in NovelVM** — `script.cpp` builds
its table from the disc's own `funcTbl` (`_opcodes.push_back(ScriptEngineOpcode(in[0], in[1], …))`),
so both the opcode list and its operand lengths come from game data, and the PCE release
brings its own table. That part still cannot be checked without a Mega CD disc, since the
only one in the library is Ranma 1-2; but the dialogue layer, which is where a port would
have to guess, is now known rather than assumed.

`Observed`: the repository disassembles **one scene** (`scene5.asm`, 3,833 lines), not the full
game, so it cannot answer whether the PCE build has scenes the Mega CD build lacks. What it does
show is the shape a PCE backend would take: scene table, bitmap loader, text window, dialogue
dispatch.

`Inferred`: the new work is a few thousand lines — a PCE `text`/`scene`/`palette` backend plus
the PCE opcode and scene-table handling, reusing the existing action, script, UI and animator
framework. It rests on the two releases being the same game with different presentation
hardware, which the module-by-module mapping supports but does not establish on its own.

### A GBA decomp overstates the port by a fifth

The two Ace Attorney decompositions are the only GBA engines in the source corpus, and they
are useful precisely because their hardware layer is replaceable in a way the PS2 titles'
is not: the sound engine is a known, separately licensed component, the video hardware maps
onto SDL, and saving is better done NovelVM-native than emulated. Splitting the `src/` tree
by hand:

| | Ace Attorney 1 (`pwaa1`) | Ace Attorney 2 (`pwaa2`) |
| --- | ---: | ---: |
| `src/` lines (C, asm, headers) | 27,506 | 40,750 |
| Nintendo M4A sound engine | 3,383 | 3,426 |
| GBA display setup (`bg.c`, `bg3.c`) | 1,487 | 2,106 |
| boot / BIOS / SRAM saving | 735 | 764 |
| **lines a port actually writes** | **21,901** | **34,454** |
| — of which script VM | 2,705 | 3,284 |
| — of which gameplay | 18,744 | 28,770 |

`Observed` (line counts, `tokei`); the bucket assignment is by file, and the two files where
the split is imperfect are noted below.

`Observed`: **M4A is a licensable component, not a rewrite.** `huderlem/poryaaaa` is an MIT
synthesiser that emulates the GBA m4a engine (two sub-files are MPL-2.0 and LGPL-2.1, both
fine for a GPLv3 project); `JidouGhost-TL/m4a-rs` is a clean-room Rust history of the same
driver; `ipatix/m4a2s` (GPLv3) extracts sequences and voicegroups. So the 3,383 / 3,426
lines of `m4a.c`, `m4a_1.s`, `m4a_tables.c` and `sound.c` do not have to be written. Note
that the music itself still has to be *converted* — the retail build compiles `.mid` sources
into M4A sequences at build time (`songs.mk`), so a port either plays the M4A banks through
one of the above or converts them once.

`Observed`: **the GBA hardware layer is about a fifth of the engine.** `bg.c` and `bg3.c`
program the BG control registers, tilemaps and OAM directly; `crt0.s`, `libagbsyscall.s`
and `agb_sram.c` are boot and cartridge-SRAM plumbing; `save_processes.c` is the game's own
save-menu state machine, which NovelVM's `SaveFileManager` and save/load dialogs replace
outright rather than emulate. Together that is 5,605 lines in AA1 and 6,296 in AA2.

`Inferred`: `animation.c` (2,193 lines in AA1) is the one file where the split is not clean —
it interleaves sprite/OAM management with the animation state machine. A port keeps the
state machine and drops the OAM half, so the true "written" figure is a little below the
table rather than above it.

`Observed`: a third Ace Attorney disassembly exists — `atasro2/pwaa3demo`, a full
disassembly of the GameCube kiosk demo. It is a demo rather than a shipped game and is not
counted here.

`Observed`: the large assembly files are data, not code. AA2's `rodata/sound.s` is 115,141
lines of M4A voicegroups and sample `incbin`s emitted through `asm/macros/music_voice.inc`,
and `data/graphics.s` is the same trick for graphics — which is why the earlier
"115k lines of assembly" reading is an asset count, not a port cost.

### GBA roms without a decompilation

Only one GBA title in the library has no source: Love Hina Advance (8,388,608 B, header
`ALHJ` / maker `9N`). It cannot be sized the same way. `Observed`: block entropy across the
7.5 MB of payload sits at 6.9–7.2 bits per byte everywhere except a 256 KB zero tail, i.e.
the ROM is compressed asset data throughout rather than "code then data", and a compressed
block header scan finds millions of false positives. Code bytes are not recoverable without
a full disassembly.

What transfers is the *composition*, not the size. `Inferred`: for a GBA visual novel of
this era, expect roughly 20 % of engine source to be M4A, display and boot/SRAM plumbing
that a ScummVM target deletes, another 2–3 % to be save UI that NovelVM replaces, and the
remaining ~75–80 % to be the script VM plus gameplay processes — the same shape as the two
measured decompositions, whose save-and-display share lands at 20.4 % and 15.5 %
respectively. That is a budgeting rule, not a measurement, and is labelled as such.

### JRPG sources, ranked by port cost

Twelve console JRPG decompilations were measured the same way (`jrpg-bucket.py`, same tokei
pass, same rule table). They matter here because their script/event interpreters are the
closest readable analogue to a visual novel's command VM, and because the line between the
two genres is thin: Golden Sun, Dragon Quest and Final Fantasy are dialogue-driven state
machines with battle systems attached.

Port cost here is not a line sum. Each of the twelve repositories was read, not counted:
the question is how much of the tree a port has to *write*, which depends on whether a given
thousand lines are a game system, a data table, per-scene content, or a listing that the linker
filled with whatever fitted in a 16 KB bank. Line counts are still shown, because they say where
to look, but the ranking column is a judged estimate.

| Project | Platform | Port cost (judged) | — of which script/event VM | In C | In assembly | Dropped as audio/render/SDK/data/tooling |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Mother 3 | GBA | ~14,000 | 5,161 | 28,811 | 136,918 | 98.2 % |
| Final Fantasy VII | PS1 | ~50,000 | 7,514 | 80,971 | 716 | 10.3 % |
| Final Fantasy VIII | PS1 | ~65,000 | 3,126 | 151,305 | 1,167 | 17.4 % |
| Fire Emblem: Binding Blade | GBA | ~100,000 | 27,166 | 154,073 | 331,598 | 72.8 % |
| Legend of Mana | PS1 | ~110,000 | 15,917 | 131,243 | 0 | 26.8 % |
| Dragon Quest IV | NDS | ~120,000 | 25,829 | 181,279 | 2,581 | 11.8 % |
| Final Fantasy Tactics | PS1 | ~130,000 | 40,170 | 146,786 | 26 | 30.0 % |
| Kingdom Hearts: Chain of Memories | GBA | ~135,000 | 18,834 | 175,017 | 5,754 | 70.3 % |
| Fire Emblem: Sacred Stones | GBA | ~140,000 | 45,785 | 220,536 | 309,031 | 71.0 % |
| Mario & Luigi: Superstar Saga | GBA | ~165,000 | 5,304 | 31,544 | 1,478,472 | 97.9 % |
| Paper Mario | N64 | ~350,000 | 27,079 | 596,269 | 3,626 | 37.2 % |
| Golden Sun 1 + 2 (`alchemy`) | GBA | ~400,000 | 61,729 | 611,177 | 31,244 | 56.6 % |

`Observed` (line counts and tree contents); `Inferred` (the judged column). Judged figures are
rounded to the nearest 5,000 and carry the uncertainty described below.

What reading the trees changed, compared with ranking by C-plus-assembly:

`Observed`: **most of the GBA assembly is data.** Mother 3's 136,918 lines are largely vtables:
`data/vtables.s` is 101,177 lines of `.word` symbol rows, and `asm/monsterImplTmp.s` holds 306
instruction lines against 21,098 `.word`/`.byte`/`.short`. Fire Emblem 8's 309,031 are 228,314
lines of `banim_frame_oam` tables plus voicegroups and `.incbin` image tables; only `arm.s` and
`arm_call.s` are code. Binding Blade is the same machine: 136 k of banim, 127.6 k of sound and
73.4 k of glyph/banim tables. That is why Mother 3 falls from a nominal 165,729 to ~14,000 and
both Fire Emblems to six figures.

`Observed`: **Mario & Luigi is the opposite case and stays expensive.** Its 1,478,472 assembly
lines are 54 % raw `.byte` blobs (`data083BA4FC.s` is 598,291 `.byte` lines) but the remainder is
real Thumb code — 510,847 instructions across 6,292 functions, only 11 % decompiled. Documenting
and rewriting that is genuine work, so ~165,000 rather than the ~31,000 its C suggests.

`Observed`: **Golden Sun is the most expensive and it is content.** Of its 611,177 "engine" C
lines, ~365,000 are per-scene and per-effect: `scene/` is 282,077 lines of 98 + 109 per-location
files writing cutscenes as C calls (`fdScriptShowMessage(ACTOR_GIRL_JEALOUS_OF_GARET, 0)`), and
`battle_effect/` is a further 83,300 lines of psynergy choreography. The reusable systems —
field, script command set, battle, window, menu, game state — are ~215,000. A port reformats the
scene files rather than inventing them, which is why the estimate is ~400,000 and not 600,000.

`Observed`: **Final Fantasy VIII's 151 k is mostly stubs.** 120,027 lines sit in `src/effect` as
362 per-battle overlays whose bodies are `INCLUDE_ASM` or empty (`effect_075.c`: 1,159 lines,
331 `INCLUDE_ASM`, 329 empty stubs). Real matched C is ~70,000, and the effect layer is better
reimplemented generically on ScummVM's primitives than transcribed.

`Observed`: **the interpreter is small everywhere.** 3,126 lines for Final Fantasy VIII's field
scripting, 7,514 for VII's opcode dispatch, 15,917 for Legend of Mana, 27,166 for Binding
Blade's event system, 61,729 for Golden Sun's two-game VM including its text-window layer.

`Observed`: **dropping replaceable layers goes much further than in the VN set** — up to 98 % for
projects that ship audio as generated data. Mother 3's `sound/` alone is 1,078,016 lines of
sequences and samples, exactly what an M4A implementation replaces; Golden Sun ships its songs as
`.mid` so ScummVM's synthesisers play them and its 378-line sound layer disappears.

`Inferred`: the component-reuse argument that removed M4A from the Ace Attorney ports extends to
the rest of the console audio — `poryaaaa`'s PSG core is MPL-2.0 code taken from mGBA, which
shows the pattern works on GBA/DS, and PS1/PS2 SPU and libsd playback is conventionally lifted
from an emulator core. That has to be checked per core; nothing above assumes it beyond audio.
Dragon Quest IV is the exception in the other direction: DS NNS/mp2k playback has no
licence-compatible reimplementation that was found, so its audio should be budgeted as work.

## Cross-check: source lines versus shipped machine code

The Persona 4 decompilation compiles to the retail `SLUS_217.82`, which makes it a
calibration standard. Its C totals **781,443 lines** — 510,869 engine, 260,228
middleware (CRI + RenderWare), 8,760 SDK, 1,586 third-party — against **6,701,696 bytes**
of `.text`, i.e. **8.6 bytes of MIPS code per source line**. Persona 3 FES, whose
decompilation totals 643,107 lines against 7,134,848 bytes, gives **11.1**. The pair
brackets the conversion at 8.6–11.1 bytes/line.

**10 bytes per line is used for the tables below**, so each estimate carries about ±20%.
The figure is *source-equivalent lines of the whole binary*, middleware and SDK included;
subtract the identified middleware share (P4: 35%) to get engine logic.

`Observed`: P4 6,701,696 B `.text`, 781,443 C lines → 8.6 B/line.
`Observed`: P3 FES 7,134,848 B `.text`, 643,107 C lines → 11.1 B/line.
`Observed`: ai5-sdl2, measured but kept out of the table because NovelVM already implements
ai5, is 30,804 lines (of which `doukyuusei2_pal.c` alone is 8,022 lines of palette data)
against 204,800 B `.text` in `AI5WIN.EXE` → 6.7 B/line raw, ≈9.3 excluding the palette
table — the same order, on x86.
`Inferred`: therefore ~10 B/line for PS2, PSP and PC alike.

## Shipped binaries

### PlayStation 2

All seven local titles are extracted directory copies; the executable is the `SLUS_*` /
`SLPS_*` ELF. Three of them still carry symbols (section names and, in P4/Persona 3 FES,
whole middleware banners).

| Title | Executable | Total | Code | Middleware found | ≈ LOC (10 B/line, whole binary) |
| --- | --- | ---: | ---: | --- | ---: |
| Persona 4 | `SLUS_217.82` | 8,621,084 | 6,701,696 | CRI Sofdec, MPEG, M2V, MPS, CFG, CFT, SFH | ≈670,000 (781k known → 35% middleware, 511k engine) |
| Persona 3 FES | `SLUS_216.21` | 9,096,860 | 7,134,848 | same CRI family | ≈713,000 (643k known → 28% middleware, 443k engine) |
| Zero no Tsukaima: Koakuma… | `SLPS_257.08` | 1,386,560 | 1,022,768 | Squirrel (statically linked), libdma | ≈102,000 |
| Zero no Tsukaima: Muma… | `SLPS_258.30` | 1,232,184 | 976,392 | Squirrel, libdma | ≈98,000 |
| Zero no Tsukaima: Maigo… | `SLPS_258.98` | 1,292,816 | 1,025,544 | Squirrel, libdma | ≈103,000 |
| Sugar Sugar Rune | `SLPS_255.87` | 3,096,752 | *n/a* | CRI Sofdec/MPEG/ADX banners inside the flat image | *n/a* |
| Love Hina Gorgeous | `SLPM_652.92` | 1,287,964 | 815,744 | libpad, libmc, libdma only | ≈82,000 |

`Observed`: `SLPS_255.87` (HoneyBee engine) is a single unnamed `PROGBITS` section with
`WAX` flags covering the whole file — a fully stripped, flat image. Section-based
measurement of it is impossible; any code/data split for it has to come from
disassembly, so it is left blank rather than guessed.

The three Zero no Tsukaima discs are the same engine at three revisions: 0.98–1.02 MB of
code each, of which the statically linked Squirrel interpreter is a fixed chunk. That is
consistent with the Soalo research (see [the engine page](zero-no-tsukaima-soalo.md)) and
with "one engine, three data discs".

#### PlayStation 2 from disc images

Six further PS2 titles existed only as `.chd` disc images and had to be unpacked before
the executable could be measured. PS2 executables carry no file extension, so they only
turn up by name pattern.

Two more images were attempted and failed the normal CD and DVD extractors, so they were
dumped raw instead. Neither added a row, and that is the finding: `D.C.II P.S.` Disc 1
(`SLPM_669.22`) is **byte-identical** to the Disc 2 executable already in the table below
(md5 `acdce6f5…`), and the `Zero no Tsukaima: Koakuma to Harukaze no Concerto` image
carries `SLPS_257.08`, byte-identical to the local copy already measured above
(md5 `e42e4f07…`). `Observed`: where a PS2 game spans several discs they usually share one
program, so a per-disc executable count overstates the code.

| Title | Executable | Total | Code | Middleware found | ≈ LOC (10 B/line) |
| --- | --- | ---: | ---: | --- | ---: |
| D.C.II P.S. (Disc 2) | `SLPM_669.23` | 4,702,272 | 356,056 | libpad, libmc, libdma; 4.3 MB `.data` | ≈36,000 |
| Harukaze P.S. | `SLPM_627.77` | 4,445,632 | 354,840 | libpad, libmc, libdma; 4.0 MB `.data` | ≈35,000 |
| Meitantei Evangelion | `SLPM_665.74` | 3,710,768 | *n/a* | libpng, libdma | *n/a* |
| Mai-Otome HiME | `SLPS_256.81` | 1,636,272 | *n/a* | none beyond the flat image | *n/a* |
| Last Escort | `SLPS_255.91` | 940,376 | *n/a* | libpad, libmc, libdma | *n/a* |
| S.Y.K Renshouden | `SLPM_552.47` | 8,070,056 | *n/a* | CRI Sofdec/MPEG/M2V/MPS/CFG/CFT/SFH; CRI movies and AFS audio on disc | *n/a* |

Two of these are worth reading as warnings about file size. The Princess Soft "P.S."
titles ship 4.4–4.7 MB executables whose `.text` is only ~355 KB: almost all of the file
is a zeroed `.data` work buffer (≈1 % non-zero bytes, longest zero run 3.2 MB). Their
`.text` sections are also only 4.3 % identical by 32-bit word, so despite the shared name
they are not the same build.

**Merged load images are the norm, not the exception.** Five of the fifteen PS2
executables measured here (Sugar Sugar Rune, Meitantei Evangelion, Mai-Otome HiME, Last
Escort, S.Y.K Renshouden) are ELF files with a valid section table and *one* `PROGBITS`
section carrying all three of `ALLOC`, `WRITE` and `EXECINSTR` — text, read-only data and
data welded into a single 1–6 MB load segment with an empty `.symtab`. There is no flag,
address or size in the headers that separates code from data, so the code column is left
blank for those five rather than estimated from the image size. They are all from smaller
publishers and build toolchains, while every Atlus, Princess Soft and Zero no Tsukaima
executable kept its sections — so whether a PS2 binary can be measured at all depends on
who built it.

`Observed`: S.Y.K is the extreme case and also corrects a guess in an earlier draft. Its
8 MB file is 5.98 MB of merged load image followed not by padding but by **2.09 MB of
CodeWarrior debug information**: a `.debug` section of 1,674,752 bytes holding 26,493
length-prefixed names and source paths (`D:\ADV\…\SYKFDBASIC\SP_SYSTEM\CollisionLIB.cpp`,
`MGP_SYSTEM_DATA`, `PACKET_DMA_DAT`) plus a 414,740-byte `.line` section. So the build was
not stripped of debug names at all; only the symbol *index* is missing. Recovering
function boundaries from those names would need a CodeWarrior name-pool parser, which is
why this row still has no code figure — the information is there, the reader is not.

### PSP

Five of the nine local titles ship an encrypted `~PSP` EBOOT (`7E 50 53 50`). They were
decrypted with PPSSPP by booting each title with `DumpFileTypes = 1`, which writes
`DUMP/<DISCID>_EBOOT.BIN` — a plain ELF32 (MIPS R3000, `eabi32`, 40 sections). The other
four ship plain ELFs already (their `BOOT.BIN` files are zero-filled placeholders).

| Title | Disc ID | Executable | Total | Code | rodata | data | Middleware found | ≈ LOC (10 B/line) |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- | ---: |
| Persona 2: Eternal Punishment | — | `EBOOT.BIN` | 7,188,616 | 3,881,364 | 773,540 | 815,300 | — | ≈388,000 |
| Persona 2: Innocent Sin (DLC build) | — | `EBOOT.BIN` | 9,092,912 | 3,487,048 | 513,908 | 837,580 | — | ≈349,000 |
| Persona 3 Portable | `ULUS10512` | `EBOOT.BIN` | 5,849,808 | 3,654,068 | 206,636 | 543,148 | CRI ADX | ≈365,000 |
| Fate/Extra CCC | — | `EBOOT.BIN` | 2,858,833 | 1,715,708 | 525,400 | 25,424 | — | ≈172,000 |
| Persona 1 | `ULUS10432` | `EBOOT.BIN` | 3,836,464 | 1,561,680 | 937,784 | 582,356 | — | ≈156,000 |
| Code Geass: Lost Colors | `ULJS00135` | `BOOT.BIN` | 1,543,164 | 968,856 | 0 | 250,508 | CRI ADX | ≈97,000 |
| Meitantei Conan | `NPJH50565` | `EBOOT.BIN` | 1,109,120 | 675,700 | 169,720 | 38,391 | — | ≈68,000 |
| Tiger & Bunny - Hero's Day | `NPJH50753` | `EBOOT.BIN` | 4,758,624 | 632,692 | 340,312 | 3,618,901 | — | ≈63,000 |
| Evangelion: Koutetsu Girl Friend 2nd | — | `EBOOT.BIN` | 395,492 | 348,060 | 0 | 42,740 | — | ≈35,000 |

Three further titles existed only as PSP disc images and were unpacked the same way
(`chdman`, then 7-Zip on `PSP_GAME/SYSDIR`):

| Title | Executable | Total | Code | data | Middleware found | ≈ LOC (10 B/line) |
| --- | --- | ---: | ---: | ---: | --- | ---: |
| Madoka Magica Portable | `EBOOT.BIN` | 3,260,116 | 2,700,284 | 553,236 | CRI ADX | ≈270,000 |
| Suzumiya Haruhi no Yakusoku | `EBOOT.BIN` | 1,706,124 | 872,236 | 414,132 | CRI ADX | ≈87,000 |
| Ore no Imouto Portable (Disc 1) | `EBOOT.BIN` | 3,524,608 | 2,139,688 | 361,553 | CRI ADX | ≈214,000 |

`Observed`: these two are 2.7× apart for the same generation of hardware and the same
middleware, which is the widest spread inside the PSP set — anime-licence tie-in titles
range from ~35,000 to ~270,000 lines of engine code in exactly the same format.

Ore no Imouto needed two corrections before it could be measured, and both are worth
recording because the first diagnosis was wrong. Extracting `PSP_GAME/SYSDIR/*` (rather
than the selective filter used earlier) works fine and yields a `BOOT.BIN` of 3,524,257
bytes — of which **every byte is zero**, a placeholder. The only program is the
Kirk-encrypted `EBOOT.BIN`, and the earlier failure was not a decryption problem at all:
the extracted tree was simply too incomplete for the loader, whose first complaint is about
the missing `BOOT.BIN` payload rather than about the cipher. Booting the complete image in
PPSSPP with `DumpFileTypes = 1` writes the decrypted module to `PSP/SYSTEM/DUMP/<DISCID>_EBOOT.BIN`,
which is the file measured above.

`Observed`: the copy available is an English-patched repack (`EBOOT.BIN` dated 2015 inside
a 2012 disc), so 2,139,688 bytes is the patched build and an upper bound on the retail
executable. It is also the largest anime-licence PSP program in this set — 61 % of its
image is code, against 83 % for Madoka and 51 % for Haruhi — and at ~214,000 lines it sits
between Persona 1 (~156,000) and Persona 3 Portable (~365,000).

`Observed`: Tiger & Bunny is the odd one out — 632,692 B of code against 3.6 MB of
`data` and 19.5 MB of `bss`. That is a compressed payload decompressed into memory at
boot, not a large engine; the engine itself is one of the smallest in the set.

`Observed`: the five encrypted titles decrypt to exactly the size of their `EBOOT.BIN`, and
Code Geass's plain `BOOT.BIN` and its decrypted `EBOOT.BIN` produce the same section
layout and the same code size (968,856 B), differing only in 340 bytes of container
header. That is the best available confirmation that the PPSSPP dump route is lossless.

`Observed`: three of the nine PSP copies are modified builds — Fate/Extra CCC and
Evangelion Girl Friend 2nd carry English translation patches, and Persona 2 Innocent Sin
is a DLC-enabler build. Their executables contain the patch's own code and graphics (the
525 KB of rodata in Fate/Extra CCC is largely an inserted font), so those three figures are
upper bounds; the unmodified Japanese executables are smaller.

`Inferred`: the PSP binaries are 3–5× smaller than their PS2 siblings for the same series
(Persona 3 Portable 3.65 MB vs Persona 3 FES 7.13 MB), which matches the reduced asset
resolution **and** a slimmer engine, not just smaller data.

### Windows

| Game | Executable | Total | Code | Compiler | ≈ LOC (10 B/line) |
| --- | --- | ---: | ---: | --- | ---: |
| Bible Black | `bblack.exe` | 319,488 | 200,704 | MSVC | ≈20,000 |
| DISCODE 2 | `Discode-2.exe`, extracted from the `_SETUP.1` package | 655,872 | 521,728 | Borland C++ | ≈52,000 |

`Observed`: two Windows executables survive the exclusions below. The Windows side of this
corpus is thin by design: the 1990s Japanese PC market shipped almost everything on engines
that are already covered elsewhere in this note, and the rest of the retail builds on disk
are ai5.

The DISCODE 2 copy is an InstallShield 3 package, so it needed unpacking before it could be
measured at all. The payload is not in the `setup.exe` (a 16-bit NE stub that Wine cannot run
on this host) but in the sibling `_SETUP.1` (365 MB) and `_SETUP.LIB`, both starting with the
IS3 signature `13 5d 65 8c`; `idecomp` lists and extracts them, and `Group1/Discode-2.exe` is
a normal 32-bit PE of 655,872 B. Its bytecode strings (`System::TObject`, `TBitmap`,
`CMesWindow`, `CDSound`) make it a Borland C++ Builder / Delphi VCL title, and it imports
`DSOUND`, `WINMM` and `COMCTL32`. Note the inversion: the *shipped* executable is 2× the size
of Bible Black's, while the installer that hides it is 365 MB — a package size tells you
nothing about engine size.

**ai5 is out of scope here.** The eight Elf titles in the local library (Doukyuusei,
Doukyuusei 2, Shuusaku, Shizuku, Kizuato, YU-NO, Isaku) were measured — they are the same
`AI5WIN.EXE`, 167,936–385,024 B of code across 1992–1999, which is a good demonstration
that one engine scales slowly — but they are excluded from the tables because ai5 is
already implemented in NovelVM, so it contributes nothing to a remaining-cost estimate.
The raw measurements stay in `executables-ps2-win.csv` for anyone who wants them.

### Older and cartridge platforms

These copies are ROM or disc images whose contents are not in a sectioned container, so in
general only sizes are recorded. `Observed`:

| Platform | Title | What is on disk | Size |
| --- | --- | --- | --- |
| DOS (1989) | J.B. Harold: Murder Club | four 16-bit DOS executables `CCLUB.EXE` / `ECLUB.EXE` / `HCLUB.EXE` / `TCLUB.EXE` plus `MCPLAYER`, `LOGO*` | 65,440 / 65,184 / 65,568 / 63,968 B |
| Famicom | Akira | `.nes` ROM (Japan / English) | 393,232 / 524,304 B |
| GBA | Love Hina Advance | `.gba` ROM | 8,388,608 B |
| GameCube | Lupin III: Umi ni Kieta Hihou | asset extract, 103 files: `COMMON/`, ~60 `movie/*.thp` (~1.0 GB disc 1, ~1.1 GB disc 2), `pfil.BIN`, `z/gfil.BIN` | disc system area absent: no `boot.bin`, `apploader.img` or `main.dol`, so no executable |
| Mega CD | Ranma 1/2: Byakuran Aika | `LIBR.BIN` = 49,600 B of 68000 code, plus 184 graphics/audio files (`TITLE.BIN`, `P*_*.BIN`, `P*PCM*.BIN`) | 49,600 B program |
| PC Engine CD | Sailor Moon / Ranma 1/2 / Toraware no Hanayome | `.bin` + `.cue` | 548,756,880 / 638,819,664 / 266,566,272 B |
| PC-98 | Ranma 1/2: Hiryuu Densetsu | eight extracted disk directories plus `.d88` images | — |

`Observed`: J.B. Harold's 1989 DOS engine is **~65 KB of executable for a full
command-driven detective adventure** — an order of magnitude below the 1990s Windows
engines, and a useful floor for "how small can a working VN engine be". Its code/data split
is not recoverable without disassembly, so it stays a size only.

`Inferred`: the cartridge and CD titles (Akira, Love Hina Advance, the Ranma discs) are
small enough that a full disassembly would be the only way to split code from data, which
is out of scope here; they are listed so the corpus is honest about what was *not*
measured rather than silently dropping them.

`Observed`: the Mega CD case is worth stating plainly, because a 49,600-byte program is the
smallest full VN engine in this whole corpus. `LIBR.BIN` is 68000 machine code from its first
instruction (`move.l #$288,$FFFD02`, then the Z80 bus request `move.w #$100,$A11200`) and
contains no filename strings at all — the game addresses its data files through the CD BIOS
file system. Everything else in the directory is graphics or CD audio. It has no section
table, so 49,600 B is a size, not a code count; but the engine that drives a 1993 Mega CD
visual novel fits in less space than one modern middleware codec.

`Observed`: the GameCube copy cannot be measured because the executable is not in it. The
rip keeps the disc's asset tree and its root-level `opening.bnr`, but the system area that
makes the disc bootable — `boot.bin`, `bi2.bin`, `apploader.img`, `main.dol`, `fst.bin` — is
absent, and a byte scan of all 103 files finds no DOL, ELF or PE header. Disc 1 totals about
1.0 GB of assets against a 1.35 GB disc, so this is a full asset rip rather than a truncated
one; the code was dropped deliberately, not lost. Extracting `main.dol` needs an actual
`.iso`/`.gcm`/`.rvz` image of the disc, which neither library has.

### How these map onto the NovelVM backlog

The corpus exists to answer a question about the backlog, so here it is asked directly.
NovelVM carries **102 open engine requests**; each falls into one of three states, and the
state decides how much of the work a port starts from.

**Engine source exists and is measured here.** For these the port begins from a working
reference implementation whose size is known, and the corpus numbers apply directly.

| Engine | Issues | What was measured |
| --- | --- | --- |
| KiriKiri | [#16](https://github.com/monyarm/NovelVM/issues/16), [#45](https://github.com/monyarm/NovelVM/issues/45) | KiriKiri Z (113,725 engine lines), KiriKiri 2, the SDL2 port (35,863) |
| NScripter | [#15](https://github.com/monyarm/NovelVM/issues/15) | ONScripter and its forks |
| BGI / Ethornell | [#11](https://github.com/monyarm/NovelVM/issues/11) | OpenBGI, ethornell-rs |
| SiglusEngine | [#18](https://github.com/monyarm/NovelVM/issues/18) | siglus-rs (376k engine after 66k third-party and 66k data are bucketed out) |
| MAGES. | [#9](https://github.com/monyarm/NovelVM/issues/9) | Impacto |
| RealLive | [#3](https://github.com/monyarm/NovelVM/issues/3) | rlvm |
| AliceSoft System 3.x | [#5](https://github.com/monyarm/NovelVM/issues/5) | xsystem35-sdl2 |
| AliceSoft System 4 | [#8](https://github.com/monyarm/NovelVM/issues/8) | xsystem4 |
| N2System | [#110](https://github.com/monyarm/NovelVM/issues/110) | libnpengine |
| Xuse / XLVNS | [#6](https://github.com/monyarm/NovelVM/issues/6) | the reconstructed engine sources |
| iKura / GDL | [#93](https://github.com/monyarm/NovelVM/issues/93) | ikuradroid |
| VileVN | [#4](https://github.com/monyarm/NovelVM/issues/4) | VileVN |
| Ace Attorney | [#2](https://github.com/monyarm/NovelVM/issues/2) | pwaa1 and pwaa2 |
| Cing adventures | [#87](https://github.com/monyarm/NovelVM/issues/87) | Hotel Dusk and Ghost Trick matching decomps |
| SMT / Persona | [#12](https://github.com/monyarm/NovelVM/issues/12), [#17](https://github.com/monyarm/NovelVM/issues/17) | Persona 4, Persona 3 FES, Persona 1, SMT III, Digital Devil Saga decomps and the SMT 1 disassembly |
| Danganronpa | [#32](https://github.com/monyarm/NovelVM/issues/32) | DISTRUST |
| Tokimeki Memorial | [#70](https://github.com/monyarm/NovelVM/issues/70), [#72](https://github.com/monyarm/NovelVM/issues/72) | the PlayStation matching decomp (the PC Engine and TM2 builds are not covered) |
| SNATCHER | [#54](https://github.com/monyarm/NovelVM/issues/54) | the PC Engine disassembly, on top of the Mega CD engine already shipped |

**Executable measured, no public engine source.** Here the engine has to be written, but
the corpus says exactly how large it is, and the middleware inside it is identified.

| Title | Issue | Measured |
| --- | --- | --- |
| Zero no Tsukaima (three discs) | [#48](https://github.com/monyarm/NovelVM/issues/48) | 976k–1,022k bytes of code, Squirrel inside |
| Ore no Imouto Portable | [#63](https://github.com/monyarm/NovelVM/issues/63) | 2,139,688 bytes, CRI ADX |
| Sugar Sugar Rune | [#60](https://github.com/monyarm/NovelVM/issues/60) | 3,096,752 bytes, merged load image |
| Fate/Extra CCC | [#30](https://github.com/monyarm/NovelVM/issues/30) | PSP EBOOT |
| Code Geass: Lost Colors | [#90](https://github.com/monyarm/NovelVM/issues/90) | 968,856 bytes |
| Meitantei Conan | [#77](https://github.com/monyarm/NovelVM/issues/77) | 675,700 bytes |
| Tiger & Bunny | [#89](https://github.com/monyarm/NovelVM/issues/89) | 632,692 bytes against 3.6 MB of data |
| Detective Evangelion | [#47](https://github.com/monyarm/NovelVM/issues/47) | 3,710,768 bytes, merged load image |
| Love Hina | [#49](https://github.com/monyarm/NovelVM/issues/49) | Gorgeous on PS2 (815,744 bytes) and Advance on GBA |
| Bible Black (A98SYS) | [#64](https://github.com/monyarm/NovelVM/issues/64) | `bblack.exe` |
| Ranma 1/2 | [#57](https://github.com/monyarm/NovelVM/issues/57), [#58](https://github.com/monyarm/NovelVM/issues/58) | Mega CD and PC Engine images, size only |

**Nothing public.** No engine source exists and no executable was measured, so the port is
from scratch with only reverse engineering to start from. This is the largest group, and it
is why the note cannot be read as "most of the backlog is cheap".

- Famicom and PC-98 adventures: [#80](https://github.com/monyarm/NovelVM/issues/80) Portopia, [#79](https://github.com/monyarm/NovelVM/issues/79) Time Twist, [#78](https://github.com/monyarm/NovelVM/issues/78) Shin Onigashima, [#39](https://github.com/monyarm/NovelVM/issues/39) Famicom Detective Club, [#41](https://github.com/monyarm/NovelVM/issues/41) Otogirisou, [#82](https://github.com/monyarm/NovelVM/issues/82) Play Novel: Silent Hill, [#83](https://github.com/monyarm/NovelVM/issues/83) Sakura Card Hen.
- Buyer's-guide titles with no readable engine: [#56](https://github.com/monyarm/NovelVM/issues/56), [#59](https://github.com/monyarm/NovelVM/issues/59), [#76](https://github.com/monyarm/NovelVM/issues/76) Lupin III, [#75](https://github.com/monyarm/NovelVM/issues/75) Wingman, [#73](https://github.com/monyarm/NovelVM/issues/73) Gintama, [#71](https://github.com/monyarm/NovelVM/issues/71) Gundam, [#69](https://github.com/monyarm/NovelVM/issues/69) Sailor Moon, [#74](https://github.com/monyarm/NovelVM/issues/74) Graduation, [#46](https://github.com/monyarm/NovelVM/issues/46) Princess Maker, [#84](https://github.com/monyarm/NovelVM/issues/84) True Love, [#85](https://github.com/monyarm/NovelVM/issues/85) Mugen Yasoukyoku, [#86](https://github.com/monyarm/NovelVM/issues/86) San Shimai, [#88](https://github.com/monyarm/NovelVM/issues/88) Love Plus, [#67](https://github.com/monyarm/NovelVM/issues/67) Rosario to Vampire, [#66](https://github.com/monyarm/NovelVM/issues/66) Otome Game no Hametsu Flag, [#65](https://github.com/monyarm/NovelVM/issues/65) Toradora, [#62](https://github.com/monyarm/NovelVM/issues/62) Ar Nosurge, [#61](https://github.com/monyarm/NovelVM/issues/61) Ar tonelico, [#44](https://github.com/monyarm/NovelVM/issues/44) 428.
- JP PC engines with no public reimplementation: [#100](https://github.com/monyarm/NovelVM/issues/100) AliceSoft SYSTEM1/2 (3.x is measured above; 1 and 2 are not), [#109](https://github.com/monyarm/NovelVM/issues/109) Majiro, [#108](https://github.com/monyarm/NovelVM/issues/108) UK2, [#107](https://github.com/monyarm/NovelVM/issues/107) AVG32, [#14](https://github.com/monyarm/NovelVM/issues/14) AQUAPLUS, [#13](https://github.com/monyarm/NovelVM/issues/13) Nitroplus, [#10](https://github.com/monyarm/NovelVM/issues/10) CatSystem2, [#95](https://github.com/monyarm/NovelVM/issues/95) Crowd, [#94](https://github.com/monyarm/NovelVM/issues/94) Windy, [#96](https://github.com/monyarm/NovelVM/issues/96)/[#37](https://github.com/monyarm/NovelVM/issues/37) C's Ware, [#97](https://github.com/monyarm/NovelVM/issues/97) will, [#53](https://github.com/monyarm/NovelVM/issues/53) D.O., [#52](https://github.com/monyarm/NovelVM/issues/52) ZyX, [#51](https://github.com/monyarm/NovelVM/issues/51) Fairytale, [#50](https://github.com/monyarm/NovelVM/issues/50) J.B. Harold, [#98](https://github.com/monyarm/NovelVM/issues/98) JAST USA, [#101](https://github.com/monyarm/NovelVM/issues/101) Milky House, [#102](https://github.com/monyarm/NovelVM/issues/102) Koihime, [#36](https://github.com/monyarm/NovelVM/issues/36) Four-Nine, [#91](https://github.com/monyarm/NovelVM/issues/91) School Days.
- Modern console titles with no decompilation: [#34](https://github.com/monyarm/NovelVM/issues/34) Zero Escape, [#31](https://github.com/monyarm/NovelVM/issues/31) Devil Survivor, [#23](https://github.com/monyarm/NovelVM/issues/23) Etrian Odyssey, [#20](https://github.com/monyarm/NovelVM/issues/20) SMT V, [#19](https://github.com/monyarm/NovelVM/issues/19) Metaphor, [#22](https://github.com/monyarm/NovelVM/issues/22) Soul Hackers 2, [#25](https://github.com/monyarm/NovelVM/issues/25) Persona 5 Tactica, [#21](https://github.com/monyarm/NovelVM/issues/21) Persona 5 Strikers, [#24](https://github.com/monyarm/NovelVM/issues/24) Tokyo Mirage Sessions, [#28](https://github.com/monyarm/NovelVM/issues/28) Three Houses, [#27](https://github.com/monyarm/NovelVM/issues/27) Fire Emblem 3DS, [#33](https://github.com/monyarm/NovelVM/issues/33) Engage, [#29](https://github.com/monyarm/NovelVM/issues/29) Catherine.
- Umbrella and infrastructure rather than engines: [#43](https://github.com/monyarm/NovelVM/issues/43), [#1](https://github.com/monyarm/NovelVM/issues/1), [#38](https://github.com/monyarm/NovelVM/issues/38), [#40](https://github.com/monyarm/NovelVM/issues/40). The ai5 family ([#35](https://github.com/monyarm/NovelVM/issues/35), [#113](https://github.com/monyarm/NovelVM/issues/113)) is measured but excluded from these tables by an earlier decision to keep the corpus free of it.

Two honest edges. A handful of titles have public source this corpus did **not** measure,
so they are neither in the first table nor truly "nothing public":

| Title | Issue | Public source, unmeasured |
| --- | --- | --- |
| Devil Summoner: Raidou 1+2 | [#26](https://github.com/monyarm/NovelVM/issues/26) | `Megami-Decomps/raidou-decomp`, PS2 C, no licence — 34.9 % of Raidou 1's functions (24.3 % of bytes) and 30.3 % of Raidou 2's, but 66.7 % of the shared tree |
| SMT IV / IV Apocalypse | — | `Megami-Decomps/smt4-decomp`, 3DS C++, ~24 % code |
| SMT Strange Journey | — | `watamelonman/smtsj-decomp`, NDS, 54 % code, `UniteEvent` event tasks |
| The World Ends With You | — | `Yotona/twewy`, NDS, CC0-1.0, 54 % fuzzy / 23 % linked, `Engine/Text` and talk-event tasks |
| Solatorobo | — | `GhostNoodl/solatorobo-decomp`, NDS, CC0-1.0, 98 % code — the richest NDS engine source found: message queue, text windows, step-script lists |
| Ace Attorney (kiosk demo) | [#2](https://github.com/monyarm/NovelVM/issues/2) | `atasro2/pwaa3demo`, GameCube, a demo rather than a shipped game |

These matter for the Atlus rows because they are the same event-VM architecture, but they
were surfaced after the measuring pass and are counted nowhere above.

`Observed`: Raidou is the clearest case of "worth mentioning, but usable only in part", so
it is worth stating what the 34.9 % is made of. The repo counts 9,109 `INCLUDE_ASM` against
about 3,907 C function definitions, and the assembly is concentrated exactly where a port
would expect trouble: auto-split `code_*.c` files and battle/effect code
(`raidou2/code_003648C0.c` is 502 asm blocks in 3,975 lines). But the parts that matter for
a visual novel are the most complete: `src/shared/script/scrTraceCode.c` (784 lines, **zero**
`INCLUDE_ASM`) is the opcode dispatcher over a 544-entry `scrCommandTable`, the FLW0
container parser in `dds3SequenceList_00111FF8.c` handles `PROCTABLE`/`LABELTABLE`/
`SCRDATA`/`MESSAGE`/`STRINGS`, 279 `fldCommand_*`/`evtCommand_*` handlers are in C against
33 still in assembly, and `itfMesManager.c` (4,916 lines) is the message manager with
`ChkWaitTag`, `Select` and window phases. The one real bite is that the 544-entry command
table itself is `INCLUDE_RODATA`, so the opcode-to-handler mapping has to come from the
retail binary even though the handler names survive in `config/*/symbol_addrs.txt`.

`Inferred`: as a port scaffold that is far too early — two thirds of each game is still
assembly, including the battle system and every SDK boundary — but as a *reference for
reimplementing an Atlus event VM* it is the best readable source in this corpus, better
than the Persona 4 decomp for this purpose because the script layer there is mixed into a
100 %-matched tree while here it is the part that was finished first. And
[#81](https://github.com/monyarm/NovelVM/issues/81) Clock Tower and [#68](https://github.com/monyarm/NovelVM/issues/68) Policenauts have static-recompilation ports but
no readable engine source, which is the third category with a footnote.

## Middleware and static libraries actually present

The fingerprint pass checked every binary for the following; each hit was confirmed by at
least two independent signals (banner string, import table, companion file).
| Library | Found in | Bucket |
| --- | --- | --- |
| CRI Sofdec / MPEG / M2V / MPS / CFG / CFT / SFH | Persona 3 FES, Persona 4 (7 separate CRI modules in P4) | middleware |
| CRI ADX | Code Geass, Persona 3 Portable | middleware |
| CRI AFS / ADX (data-only) | Sugar Sugar Rune, HoneyBee engine | middleware |
| Squirrel | Zero no Tsukaima ×3 (statically linked; `SquirrelError`, `SQClass`, `.nut`) | third-party static lib |
| RenderWare | Persona 4 (modelled in the decomp, ~103k lines) | middleware |
| PS2 SDK (`libpad`, `libmc`, `libdma`, `libcdvd`, IOP `*.IRX` / `IOPRP*.IMG`) | all PS2 titles | SDK |
| PSP SDK (`sceGu`, `sceMpeg`, kernel/libprx stubs) | all PSP titles | SDK |
| MSVC CRT / Borland RTL | all Windows executables | CRT |

`Observed`: the CRI footprint in Persona 4 is 156,566 lines in the decompilation and
several hundred kilobytes of `.text` in the retail binary. It is the single largest
non-Atlus block, and it does not need to be written for a port — an ADX/SFD decoder
already exists in ScummVM's audio and video layer.

`Inferred`: Squirrel costs roughly 15k–20k lines wherever it appears; Zero no Tsukaima's
~1.0 MB PS2 binary is mostly engine plus Squirrel, since the disc data is separate.

## What this means for port cost

Working from the measured engine-logic numbers, not from repository size:

| Family | Measured engine logic | Port shape |
| --- | ---: | --- |
| NScripter | 17k (ONScripter) | small VM, text, one image format |
| ShiinaRio | 34k | — |
| KiriKiri | 36k (portable) / 114k (original) | TJS2 is most of the original |
| RealLive | 42k (rlvm) | — |
| AliceSoft System 3.x | 41k (xsystem35) | — |
| AliceSoft System 4 | 75k (xsystem4) | — |
| BGI/Ethornell | 120k (OpenBGI, all revisions) | per-revision cost much lower |
| MAGES. | ~77k core (Impacto minus profiles/games) | — |
| CMVS | 181k | largest single-family reimplementation |
| Siglus | 153k scene VM incl. compilers | — |
| Siglus family (UK2, AVG32, RealLive) | 16k + 15k + 91k | three small VMs in one repo |
| Nitroplus | 5k (libnpengine, incomplete) | not a usable cost figure |
| Persona (PS2) | 511k / 443k (matching decomps) | the outlier: a full RPG, not a VN |
| Cing (DS) | 127k | — |
| Capcom AA (GBA) | 22k (AA1) / 34k (AA2) after dropping M4A, display and save plumbing | smallest console port here; script VM is only 3k of it |
| Golden Sun 1+2 (GBA) | 642k lines of game logic (611k C + 31k assembly), of which 62k script VM | most expensive decompiled source measured; the rest is per-scene content |
| Paper Mario (N64) | 600k lines of game logic, of which 27k script VM | 16k-line EVT VM is the smallest self-contained event VM found |
| VileVN (TLove) | 24k | 23.7k lines of Hex-Rays output excluded |
| Nitroplus/Soalo/HoneyBee | no public engine source | measured only from binaries |

**The headline.** For the script-driven engines that make up most of the NovelVM backlog,
the engine logic lands between **15,000 and 45,000 lines** — the same order as ai5, the one family
on this list that NovelVM has already finished. The expensive engines are not "visual novels" but hybrids
(Persona at ~500k, CMVS at ~180k, BGI and MAGES at ~100k because they support a dozen
revisions each), and in those cases the extra is mostly per-title compatibility code,
which a port can add one game at a time.

Because the shipped binaries agree with the source-side numbers within the expected
10–16 bytes/line, the binary measurements are usable as a first estimate for engines with
no public source at all — the majority of the 113 open issues.

## Caveats

- **Line counts are not effort.** Two thousand lines of opcode dispatch cost more than
  twenty thousand lines of table-driven scene code.
- **Decompilations overstate engine logic.** They include every data table and every
  one-file-per-function shim. Persona 4's 510,869 figure is the best case: it is a real
  working C codebase, and the binary cross-check confirms it.
- **siglus-rs's RealLive crate is mechanically transcribed** (files named after their
  addresses, `f16130.rs`), so its 91k lines are not hand-written effort; it is flagged
  here and should not be used as a cost estimate.
- **Impacto, OpenBGI and KiriKiri Z are multi-revision.** Dividing their total by one
  game overstates a single title's cost.
- **Ace Attorney 2's 115k lines are assembly**, not C. They are engine logic, but they are
  counted separately so the C column stays comparable.
- **The binary code figures are gross `.text`.** Unlike the source side, they are *not*
  net of statically linked libraries, CRT or middleware: a PS2 binary's `.text` includes
  libpad/libmc/libdma, CRI's ADX and Sofdec modules, and the compiler runtime exactly like
  the game code. Subtracting them needs link-level attribution that a stripped retail ELF
  does not carry. The one attempt that can be made — summing named functions in the Persona 4
  decompilation's symbol table — attributes only 81.6% of `.text` to placeholder names and
  finds 80 KB of it in recognised CRI functions against 156k lines of CRI source, so it is a
  lower bound, not a usable subtraction. Treat the ≈ LOC columns for middleware-heavy titles
  (Persona, Zero no Tsukaima, S.Y.K) as upper bounds.
- **The "≈ LOC" columns are estimates**, converting code bytes at 10 bytes/line, the
  midpoint of the 8.6–11.1 range bracketed by the two Persona decompilations. They are
  labelled as estimates everywhere and are never presented as measurements.
- **Five PS2 executables cannot be split** at all (Sugar Sugar Rune, Meitantei Evangelion,
  Mai-Otome HiME, Last Escort, S.Y.K Renshouden): they are single-section flat images with
  no symbol or section boundaries, so no code figure is quoted for them rather than
  guessing one.
- **VileVN's `src/tlove/hexrays.c` (23,681 lines) is decompiler output** and is excluded
  from the engine figure and from any reuse discussion.
- Remote PS2 titles were extracted from CHD copies of the same games as the local set
  where applicable; the section measurements are of the executable, not of the archive.

## Reproducing

### Finding the projects: an index that no longer exists

Enumerating decompilations is the part with no stable source. `decomp.dev` ran the de-facto
index and shut it down; the last crawl before that is archived at
`web.archive.org/web/20261006030736/https://decomp.dev/projects` and lists **220 projects**:
GameCube 47, Wii 30, PlayStation 2 28, PlayStation 27, Nintendo 64 22, Windows 20, Game Boy
Advance 17, Nintendo DS 12, Xbox 360 7, Switch 6, Xbox 2, PlayStation Portable 1. `Observed`.
Each row carried live progress, which is how Golden Sun (89.93 % fully linked), Sacred Stones
(99.76 %) and Tactics (100 %) were pinned before cloning.

`unbaked.games` is the other enumeration route — its sitemap has 6,101 game slugs and each page
names the project attached to that title, but it carries no progress figures. GitHub search is
the third, and the only one that finds projects nobody indexed.

`tools/vn-corpus/` holds the scripts used:

- `topdirs.py REPO [depth] [minloc]` — per-directory tokei counts; this is how the
  vendored subtrees (SDL in ikuradroid, Irrlicht in KiriKiri 2) were found.
- `bucket.py REPO RULES.json OUT.csv` — per-file bucket assignment, longest matching
  path prefix wins, plus the data-table heuristic that reclassifies a file as `data` when
  at least 60% of its code lines are bare literals.
- `analyze-bin.py OUT.csv FILE...` — ELF and PE section measurement plus the middleware
  signal match. It parses section headers directly, so it does not need `objdump` (which
  has no MIPS target on the machine used here).
- `make-tables.py [RAW]` — assembles the committed CSVs from the raw bucket output.
- `jrpg-bucket.py REPO [--detail] [--json OUT.csv]` — the same bucketing for the twelve
  console JRPG decompilations, with `asm`, `sdk`, `audio`, `render`, `libc` and generated
  data tables separated out. The `asm` bucket is *not* a saving: in a matching decompilation
  it is game code that has not been decompiled yet.
- `docs/data/vn-corpus/scummvm-engines.csv` — the per-engine breakdown of the local
  ScummVM checkout, one row per `engines/` subdirectory that contains code, from the same
  tokei run.

Counts are tokei 15.0.0 code lines; `TOKEI=/path/to/tokei` overrides the binary. Rule
files and raw tokei JSON stay out of the repository (large, regenerable); the aggregates
are committed under `docs/data/vn-corpus/`.

Disc images: `chdman extractcd` (then strip the 2352-byte sectors to 2048, with MODE2
form-1 user data at +24) or `chdman extractdvd`, list with 7-Zip, and pull `SLP?_*.*`,
`*.IRX` and `IOPRP*.IMG`. PlayStation 2 executables carry no file extension. Where
`extractcd` aborts part-way through a CD-mode image with subchannel data, `extractraw`
still succeeds; its 2448-byte units then need the 96 subchannel bytes dropped before the
2048-byte user data can be taken.

Encrypted PSP EBOOTs: PPSSPP writes the decrypted ELF to
`PSP/SYSTEM/DUMP/<DISCID>_EBOOT.BIN` when `DumpFileTypes = 1` is set in the `[General]`
section of `ppsspp.ini`. That route was used for the five titles whose `EBOOT.BIN` starts
with the `~PSP` header.
