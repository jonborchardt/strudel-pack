# Pack index

One folder per song under `packs/`. Load a pack in Strudel with `samples('<url>/packs/<pack>/strudel.json', '<url>/packs/<pack>/')`
(the map, then the folder its files live in),
then play a clip by its `sound` name: `s("discipline_drums_l2_003")`, or a bank with an index: `s("discipline_drums_l2:2")`.
Banks: `<pack>_<stem>` (every clip of a stem), `<pack>_<stem>_<kind>`. Kinds: `l1`/`l2`/`l4` are 1/2/4-bar loops cut on the
song's bar grid (`bars` tells Strudel how long they are at the song tempo), `hit` is a detected burst with a little tail,
`ph` is a sung phrase with its `transcript`. `file` is relative to `packs/`. `index.json` has the same records as JSON,
plus strudel-bench's axes per clip (`density brightness weight space articulation aggression groove variation organicness
width register`, 0..1 as a percentile of the whole store, .5 = middle) and the vocabulary words they spell (`feel`, `moods`).

| pack | title | bpm | clips | MB | sections |
|---|---|---|---|---|---|
| 1-000-000 | 1,000,000 | 136 | 1007 | 540 | Drum intro @2, Gtr Intro @6, a1 @14, a1b @22, A inst @30, b1 @38, a2 @52, Vx in @56, Bass @64, b2 @72, b3 @88, Outro @104, Outro Gtr @112, Bass @120, 8 Add @128, End @136 |
| 1-ghosts-i | 1 Ghosts I | 60 | 260 | 238 | Start @2, FK 1 @18, FK 2 enter @26, FK hi Melody @38, FK out @50, End @59 |
| 10-ghosts-ii | 10 Ghosts II | 102 | 350 | 253 | Claps @2, Extend @6, AB Gtr Loops @14, Drop @46, Outro AB @54 |
| 11-ghosts-ii | 11 Ghosts II | 90 | 348 | 223 | Marker 11 @1, Gtr In @2, Double Bass @6, Bt @10, Classical 1 @14, Dropping Bombs @22, Build @26, Piano break @38, Drop @46, Outro @47, End @55 |
| 12-ghosts-ii | 12 Ghosts II | 75 | 209 | 196 | Start @2, Into Outro @21 |
| 13-ghosts-ii | 13 Ghosts II | 59 | 235 | 267 | start @2, Drum @10, Logic string @16, Drones @18, Drone out @45, end @51 |
| 14-ghosts-ii | 14 Ghosts II | 83 | 467 | 367 | start bt @1, A 1 @9, B @25, BFD @33, A 2 @37, Adrian @44, B 2 @49, Outro @57, Ruff end @65 |
| 15-ghosts-ii | 15 Ghosts II | 101 | 157 | 119 | end @50 |
| 16-ghosts-ii | 16 Ghosts II | 102 | 712 | 432 | start @2, Big Gtrs @30, Outro ish @46, At out @61 |
| 17-ghosts-ii | 17 Ghosts II | 81 | 283 | 246 | Staart @1, Drop @34, Gtr end @42, end @48 |
| 18-ghosts-ii | 18 Ghosts II | 86 | 1167 | 907 | Start @1, Gtr enter @9, Bass 1 @17, Gtr Riff @33, Bass 2 -Vocal @49, French Connection Moment @65, Bass New Gtr Riff @81, Vocal Build @86, Vocals Out @105, end @113 |
| 19-ghosts-iii | 19 Ghosts III | 80 | 173 | 142 |  |
| 2-ghosts-i | 2 Ghosts I | 63 | 454 | 258 | Start @1, Lo Piano @25, Piano Melody @33, End @77 |
| 20-ghosts-iii | 20 Ghosts III | 140 | 622 | 295 | intro @2, A @10, B @26, Apres @34, A2 @38, B2 @54, B2 b @62, Piano part @78, Ak Baking Track @298 |
| 21-ghosts-iii | 21 Ghosts III | 71 | 285 | 273 | Marker 2 @1, intro @2, Drms @16, Synth noiz @18, dropish @26, B sect @34, Track stop @50, end @53, End @53 |
| 22-ghosts-iii | 22 Ghosts III | 120 | 398 | 206 | in @2, end @78 |
| 23-ghosts-iii | 23 Ghosts III | 73 | 247 | 229 | intro @2, A1 @6, B1 @14, Apres Ch @22, A2 @27, B2 @35, Outro @43 |
| 24-ghosts-iii | 24 Ghosts III | 122 | 389 | 228 | In @2, Synth 1 @6, Synth 2 @14, Drop @38, Back in  Voice hook @54, Out @78, End @86 |
| 25-ghosts-iii | 25 Ghosts III | 54 | 221 | 120 | Intro @2, Music in @6 |
| 26-ghosts-iii | 26 Ghosts III | 158 | 1309 | 579 | Start @2, in @6, Riff @18, RE In @30, Outro @54, end @80 |
| 27-ghosts-iii | 27 Ghosts III | 138 | 498 | 265 | Intro @1, 1. @8, B1 @9, A.1 @17, B2 @33, A 2 @49, B3 @65, Outro @81, End @98 |
| 28-ghosts-iv | 28 Ghosts IV | 60 | 1043 | 993 | Start @2, V1 @5, V1B @13, B 1 @21, Drop @31, A2 @33, B2 @41, Marker 5 @51 |
| 29-ghosts-iv | 29 Ghosts IV | 99 | 483 | 383 | Start @2, Flute @6, Bass @10, Piano 1 @18, Piano Hook 1 @28, Bass 2 @34, Piano 2 @42, Piano Hook 2 @52, Outro @58, Bass Out @62 |
| 3-ghosts-i | 3 Ghosts I | 135 | 1746 | 771 | intro @1, A1 @17, A2 @33, b1 @49, A3 @65, A4 @81, B2 @97, Outro @113 |
| 30-ghosts-iv | 30 Ghosts IV | 95 | 203 | 313 | Intro Bt @2, Music @6, Ultra @10, Wierd gtr @11, Wierd Melody @14, Beat Like @20, Drop @26, Back in @30, Marimba @34, Fade @38, end @42 |
| 31-ghosts-iv | 31 Ghosts IV | 61 | 265 | 312 | Beat @1, Vrs 1 @5, Chorus @14, v2 @21, Ch 2 @29, Bt @37 |
| 32-ghosts-iv | 32 Ghosts IV | 122 | 745 | 403 | Start @1, 4s @9, Mando 1 @21, hi Mando @41, Drop @65, Piano Back @81, Back in @85, Full Live Bass @93, Mando Hi Back @105, End @134 |
| 33-ghosts-iv | 33 Ghosts IV | 89.5 | 554 | 427 | intro @1, V1 @17, v1 b @33, Ch 1 @41, Apres Ch @45, V2 @47, V2b @55, Ch2 @61, Apres ch 2 @69, Outro 1 @73, Outro 2 @81, End @91 |
| 34-ghosts-iv | 34 Ghosts IV | 64 | 604 | 538 | A 1 @2, A 2 @14, B1 @22, Drop @42, B2 @44, End @98 |
| 35-ghosts-iv | 35 Ghosts IV | 74 | 336 | 242 | In @2, resonator @6, Delay @10, riff 1 @14, Main Verse riff @18, Chorus @26, Drop @34, V2 @38, Ch2 @46, Outro @54, Outro riff @58, End @67 |
| 36-ghosts-iv | 36 Ghosts IV | 64 | 132 | 162 | Start @2, Piano @3, B @27 |
| 37-ghosts | 37 Ghosts | 143.5 | 732 | 376 | Start @2, Bucchy Drop @34, Pluck @38 |
| 38-ghosts | 38 Ghosts | 132 | 688 | 493 |  |
| 4-ghosts-i | 4 Ghosts I | 72 | 220 | 193 | In @2, Heavy 1 @6, Drop 1 @9, Drums @10, Heavy 2 @14, Heavy 3 @26, Outro @34, Marker 1 @87 |
| 5-ghosts-i | 5 Ghosts I | 81 | 246 | 241 | start @10, Gtr Pat 1 @14, Gtr Pat 2 @30, Gtr Pat 3 Chorus @42, end @66 |
| 6-ghosts-i | 6 Ghosts I | 61 | 365 | 461 | Idea start @1, Mtron @5, Kon start @11, further away @41, chord change back @53, End @67 |
| 7-ghosts-i | 7 Ghosts I | 98 | 165 | 92 | Bt @2, Kaoss @6, Gtr @10, Voyager @30, L @35, R @39, end @43 |
| 8-ghosts-i | 8 Ghosts I | 56 | 412 | 534 | Intro Beat @2, a 1 @4, b1 @20, a2 @28, Outro @36, End @45 |
| 9-ghosts-i | 9 Ghosts I | 80 | 339 | 177 | Start @1, Bt @3, Piano @7, FK @19, Drones @43, Drm with Samp @59 |
| 999-999 | 999,999 | 91 | 145 | 116 | top @3, insert 8 bars @11 |
| corona-radiata | Corona Radiata | 55 | 473 | 639 | Track 2 @4, rozz @28, 2.28 @38, Possible end @60, Print 2 Here @68 |
| demon-seed | Demon Seed | 132 | 750 | 571 | Start @3, Riff 1 @15, Hi tone @23, riff 2 @35, gtr Add @43, Mid @71, Back in @87, There is a seed @99, End @111 |
| discipline | Discipline | 122 | 1628 | 938 | intro @2, gtr @6, a1 @14, Chorus 1 @30, ReIntro @38, a2 @42, Chorus 2 @58, piano @66, Drm break @74, Piano in @82, Full vx @90, Music Back @98, Fade Start @122 |
| echoplex | Echoplex | 124 | 1370 | 779 | Intro @2, gtr Intro @6, V1 @10, CH1 @28, Re In @36, V2 @40, CH2 @52, Break @68, ch3 @76, Ch 3 gtr Double+Piano @84, New Riff 1 @92, Claps @100, Pluk Gtrs @108, More gtrs @116, drop @132, Drm out @140, End @148 |
| head-down | Head Down | 122 | 830 | 475 | Beat @2, Gtr @6, V1 @14, P1 @30, Ch 1 @38, Marker 15 @50, Drop @54, V2 @58, Ch 2 @74, Mid drop @90, Ch 3 @107, Outro @122, End @151 |
| letting-you | Letting You | 91 | 616 | 478 | Intro @2, Modular 1 @4, v1 @12, vb1 @16, ch1 @20, drop @28, Modular 2 @30, v2 @34, vb2 @38, Ch2 @42, M8 @50, V3 @54, Ch3 @58, Outro @66, end @89 |
| lights-in-the-sky | Lights in the Sky | 55 | 167 | 176 | Short Selection @1, Verse 1 @2, Chorus 1 @18, Verse 2 @26, Chorus 2 @42, End @50 |
| the-four-of-us-are-dying | The Four of Us are Dying | 83 | 615 | 532 | Top @3, Bass @11, Weird Gtrs enter @19, New Sect @67, Bass @75, Bak in @83, Riff @87, end @101 |

## 1-000-000 — 1,000,000 (136 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| bass | bass | 91 | l1 59, l2 23, l4 9 |
| bv | vocal | 117 | l1 60, l2 29, l4 11, ph 17 |
| drums | drums | 228 | l1 131, l2 65, l4 32 |
| expand | synth | 34 | l1 20, l2 10, l4 4 |
| gtr | guitar | 219 | l1 126, l2 62, l4 31 |
| gtr2 | guitar | 95 | l1 56, l2 27, l4 12 |
| lv | vocal | 132 | l1 63, l2 30, l4 9, ph 30 |
| rozz | synth | 0 |  |
| rozz2 | synth | 40 | l1 23, l2 12, l4 5 |
| tamb | perc | 51 | l1 31, l2 15, l4 2, hit 3 |

| sound | stem | section | bars | feel | transcript |
|---|---|---|---|---|---|
| 1_000_000_bv_ph_001 | bv | b1 | 0.431 | very sparse, very bright, light, dreamy, very aggressive, straight, very mechanical, wide | time |
| 1_000_000_bv_ph_002 | bv | b1 | 0.487 | busy, very bright, very light, very dreamy, very aggressive, swung, human, wide | for |
| 1_000_000_bv_ph_003 | bv | b2 | 1.23 | very bright, light, very aggressive, straight, mechanical | so to fall |
| 1_000_000_bv_ph_004 | bv | b2 | 2.085 | very busy, bright, light, dreamy, very aggressive, straight | I don't feel anything at all |
| 1_000_000_bv_ph_005 | bv | b3 | 0.612 | sparse, very bright, light, very dry, punchy, aggressive, straight, very narrow | to |
| 1_000_000_bv_ph_006 | bv | b3 | 0.521 | very busy, very bright, light, dreamy, very aggressive, swung | fall |
| 1_000_000_bv_ph_007 | bv | b3 | 0.487 | very sparse, very bright, very light, aggressive, straight, very mechanical | feel |
| 1_000_000_bv_ph_008 | bv | b3 | 0.748 | bright, dry, very aggressive, straight | feel anything |
| 1_000_000_bv_ph_009 | bv | Outro | 0.884 | busy, bright, massive, dry, very punchy, aggressive, straight | feel I |
| 1_000_000_bv_ph_010 | bv | Outro Gtr | 0.442 | massive, very dry, aggressive, very swung | don't |
| 1_000_000_bv_ph_011 | bv | Outro Gtr | 0.227 | busy, very bright, massive, very dreamy, aggressive, very swung | feel |
| 1_000_000_bv_ph_012 | bv | Outro Gtr | 0.839 | very bright, very dreamy, punchy, aggressive, swung | anything |
| 1_000_000_bv_ph_013 | bv | Outro Gtr | 0.521 | very busy, very bright, massive, very dreamy, punchy, very aggressive, swung | I |
| 1_000_000_bv_ph_014 | bv | Bass | 0.68 | busy, punchy, aggressive, straight | don't |
| 1_000_000_bv_ph_015 | bv | Bass | 0.544 | busy, bright, very dry, aggressive, straight | I don't |
| 1_000_000_bv_ph_016 | bv | Bass | 0.238 | busy, very bright, very dreamy, very aggressive, human | feel |
| 1_000_000_bv_ph_017 | bv | Bass | 0.476 | busy, bright, massive, very dreamy, aggressive, straight | anything |
| 1_000_000_lv_ph_001 | lv | a1 | 4.091 | bright, light, dreamy, aggressive, straight, very narrow | Kind of hard, hard to see When you crawl, on your hands and your knees |
| 1_000_000_lv_ph_002 | lv | a1 | 2.063 | very bright, light, dreamy, very aggressive, straight, mechanical, very narrow | With your face, with your face In the trough, in the trough |
| 1_000_000_lv_ph_003 | lv | a1 | 2.074 | very bright, light, dreamy, aggressive, swung, very narrow | Wait your turn, wait your turn While they finish you off |
| 1_000_000_lv_ph_004 | lv | a1b | 3.185 | bright, light, dreamy, aggressive, straight, very narrow | Don't know when it's done or how Should've found out, should've found out |
| 1_000_000_lv_ph_005 | lv | a1b | 2.754 | very bright, light, dreamy, very aggressive, swung, very narrow | Should've happened by now Got these lines, on my face |
| 1_000_000_lv_ph_006 | lv | a1b | 2.573 | busy, very bright, light, very dreamy, aggressive, swung, very narrow | After all this time And I still haven't found my base |
| 1_000_000_lv_ph_007 | lv | A inst | 0.453 | very sparse, very bright, light, very dry, punchy, very aggressive, straight, very mechanical, very narrow | I |
| 1_000_000_lv_ph_008 | lv | b1 | 2.153 | sparse, very bright, very light, dry, very aggressive, very swung, very narrow | jump from every rooftop So |
| 1_000_000_lv_ph_009 | lv | b1 | 1.575 | very sparse, very bright, very light, very aggressive, straight, mechanical, very narrow | high, so far to fall |
| 1_000_000_lv_ph_010 | lv | b1 | 0.714 | very sparse, bright, very light, very dry, aggressive, straight, very mechanical, very narrow | Feel |
| 1_000_000_lv_ph_011 | lv | b1 | 2.063 | very sparse, very bright, very light, aggressive, straight, human, very narrow | a million miles away I |
| 1_000_000_lv_ph_012 | lv | b1 | 1.927 | very sparse, very bright, very light, very dreamy, very aggressive, very swung, mechanical, narrow | don't feel anything at all |
| 1_000_000_lv_ph_013 | lv | a2 | 0.419 | busy, bright, light, dreamy, aggressive, straight, very wide | I |
| 1_000_000_lv_ph_014 | lv | Vx in | 1.927 | sparse, bright, light, aggressive, very swung, very narrow | wake up, I wake up On the floor, on the floor |
| 1_000_000_lv_ph_015 | lv | Vx in | 2.063 | very bright, very light, dreamy, aggressive, very swung, very narrow | Started up again Like a man was anymore |
| 1_000_000_lv_ph_016 | lv | Vx in | 2.119 | sparse, bright, light, aggressive, very swung, mechanical, very narrow | I don't know, I don't know If it does, if it does |
| 1_000_000_lv_ph_017 | lv | Vx in | 3.729 | very bright, light, aggressive, very swung, very narrow | This is really all that there ever was Put the gun in my mouth |
| 1_000_000_lv_ph_018 | lv | Bass | 1.655 | busy, very bright, light, very dreamy, very aggressive, straight, very narrow | Close your eyes My fucking |
| 1_000_000_lv_ph_019 | lv | Bass | 0.771 | very sparse, very bright, light, dreamy, very aggressive, straight, very mechanical, very narrow | pretty patterns |
| 1_000_000_lv_ph_020 | lv | Bass | 0.918 | very sparse, very bright, light, very aggressive, very swung, very mechanical, very narrow | On the floor, |
| 1_000_000_lv_ph_021 | lv | Bass | 2.675 | sparse, very bright, light, dreamy, aggressive, very swung, mechanical, very narrow | that's enough But I still need my mama |
| 1_000_000_lv_ph_022 | lv | b2 | 2.425 | very bright, very light, dreamy, very aggressive, straight, very narrow | I jump from every rooftop So |
| 1_000_000_lv_ph_023 | lv | b2 | 1.666 | sparse, very bright, very light, dreamy, aggressive, very swung, mechanical, very narrow | high, so far to fall |
| 1_000_000_lv_ph_024 | lv | b2 | 0.669 | very sparse, very bright, very light, very dry, aggressive, straight, very mechanical, very narrow | Close |
| 1_000_000_lv_ph_025 | lv | b2 | 0.895 | very sparse, very bright, very light, very dry, aggressive, straight, very mechanical, very narrow | away, need |
| 1_000_000_lv_ph_026 | lv | b2 | 1.422 | very bright, very light, very dreamy, aggressive, straight | a help I |
| 1_000_000_lv_ph_027 | lv | b3 | 1.632 | sparse, very bright, very light, aggressive, swung, mechanical, very narrow | jump from every rooftop |
| 1_000_000_lv_ph_028 | lv | b3 | 0.918 | very sparse, very bright, very light, very dry, aggressive, straight, very mechanical, very narrow | So |
| 1_000_000_lv_ph_029 | lv | b3 | 2.233 | very sparse, very bright, very light, dry, aggressive, very swung, mechanical, very narrow | high, so far to fall I |
| 1_000_000_lv_ph_030 | lv | b3 | 2.301 | sparse, bright, very light, very dreamy, aggressive, straight, very narrow | don't feel anything at all |

## 1-ghosts-i — 1 Ghosts I (60 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| fk-drone-hi | drone | 55 | l1 32, l2 15, l4 8 |
| fk-droney-lo | drone | 55 | l1 32, l2 15, l4 8 |
| fk-hi | other | 14 | l1 8, l2 3, l4 2, hit 1 |
| fk-stab | synth | 39 | l1 23, l2 11, l4 5 |
| piano | keys | 97 | l1 56, l2 27, l4 14 |

## 10-ghosts-ii — 10 Ghosts II (102 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| ab-brg-gtr | guitar | 13 | l1 8, l2 3, l4 2 |
| ab-gtr | guitar | 6 | l1 4, l2 2 |
| bat-3-bounce-01 | other | 68 | l1 34, l2 14, l4 7, hit 13 |
| beat | drums | 95 | l1 55, l2 26, l4 14 |
| clap | perc | 8 | hit 8 |
| noizy-gtr | guitar | 0 |  |
| piano1 | keys | 41 | l1 24, l2 10, l4 7 |
| piano2 | keys | 83 | l1 48, l2 23, l4 12 |
| scary | other | 36 | l1 21, l2 9, l4 4, hit 2 |

## 11-ghosts-ii — 11 Ghosts II (90 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| ab-gtr | guitar | 37 | l1 23, l2 11, l4 3 |
| beat | drums | 53 | l1 32, l2 14, l4 7 |
| bow-bass | bass | 61 | l1 36, l2 17, l4 8 |
| classical | strings | 39 | l1 23, l2 11, l4 5 |
| double-bass | bass | 61 | l1 36, l2 17, l4 8 |
| gtr | guitar | 53 | l1 32, l2 14, l4 7 |
| kick | drums | 0 |  |
| piano | keys | 33 | l1 19, l2 10, l4 4 |
| piano-delay | keys | 11 | l1 6, l2 3, l4 2 |

## 12-ghosts-ii — 12 Ghosts II (75 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| bass | bass | 35 | l1 21, l2 10, l4 4 |
| cello | strings | 36 | l1 21, l2 10, l4 5 |
| drums | drums | 35 | l1 21, l2 10, l4 4 |
| piano | keys | 34 | l1 20, l2 10, l4 4 |
| piano-b-sect | keys | 33 | l1 19, l2 10, l4 4 |
| uni-gtr | guitar | 36 | l1 21, l2 10, l4 5 |

## 13-ghosts-ii — 13 Ghosts II (59 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| breath | vocal | 47 | l1 26, l2 13, l4 6, hit 2 |
| drone | drone | 53 | l1 31, l2 15, l4 7 |
| drums | drums | 0 |  |
| piano | keys | 80 | l1 46, l2 22, l4 12 |
| strings | strings | 55 | l1 32, l2 15, l4 8 |

## 14-ghosts-ii — 14 Ghosts II (83 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| ab-gtr | guitar | 16 | l1 11, l2 3, l4 2 |
| ab-gtr2 | guitar | 13 | l1 8, l2 3, l4 2 |
| ac-bass | bass | 43 | l1 23, l2 13, l4 7 |
| ac-bass-di | bass | 43 | l1 23, l2 13, l4 7 |
| drums | drums | 55 | l1 32, l2 15, l4 8 |
| mando-drone | guitar | 47 | l1 28, l2 12, l4 7 |
| mando-hi | guitar | 6 | l1 4, l2 1, l4 1 |
| mando-pluck | guitar | 13 | l1 8, l2 3, l4 2 |
| mando-prog | guitar | 26 | l1 16, l2 6, l4 4 |
| meta | other | 101 | l1 57, l2 27, l4 14, hit 3 |
| poly | synth | 104 | l1 60, l2 29, l4 15 |

## 15-ghosts-ii — 15 Ghosts II (101 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| bass | bass | 29 | l1 18, l2 7, l4 4 |
| crowd-kick | drums | 2 | l1 1, l2 1 |
| loop | other | 61 | l1 33, l2 15, l4 8, hit 5 |
| marimba | keys | 65 | l1 40, l2 18, l4 7 |

## 16-ghosts-ii — 16 Ghosts II (102 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| ab-big-chr | other | 40 | l1 24, l2 10, l4 4, hit 2 |
| ab-ch-rise | other | 9 | l1 5, l2 2, l4 1, hit 1 |
| ab-computer-gtr | guitar | 5 | l1 4, l2 1 |
| ab-gtr-hi-drone | guitar | 21 | l1 13, l2 5, l4 3 |
| ab-gtr-loops | guitar | 41 | l1 26, l2 10, l4 5 |
| attack-synth | synth | 71 | l1 42, l2 18, l4 11 |
| bag-of-coins | perc | 42 | l1 23, l2 11, l4 6, hit 2 |
| brking-gtr | guitar | 23 | l1 13, l2 10 |
| dist-tamb | perc | 74 | l1 43, l2 20, l4 9, hit 2 |
| filtered-drums | drums | 12 | l1 12 |
| fucked-bongo | perc | 44 | l1 4, hit 40 |
| gtr-drone | guitar | 27 | l1 16, l2 7, l4 4 |
| gtr-riff-hi | guitar | 27 | l1 16, l2 7, l4 4 |
| perc | perc | 169 | hit 169 |
| rm-drums | drums | 0 |  |
| robo | synth | 22 | l1 16, l2 4, l4 2 |
| tamb | perc | 83 | l1 46, l2 23, l4 12, hit 2 |
| tamb-half | perc | 2 | hit 2 |

## 17-ghosts-ii — 17 Ghosts II (81 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| arp-gtr | guitar | 40 | l1 23, l2 12, l4 5 |
| flute | winds | 55 | l1 32, l2 16, l4 7 |
| gtr1 | guitar | 69 | l1 40, l2 20, l4 9 |
| gtr2 | guitar | 27 | l1 16, l2 8, l4 3 |
| gtr3 | guitar | 24 | l1 14, l2 7, l4 3 |
| gtr4 | guitar | 20 | l1 12, l2 6, l4 2 |
| marimba | keys | 48 | l1 28, l2 14, l4 6 |

## 18-ghosts-ii — 18 Ghosts II (86 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| bass | bass | 95 | l1 56, l2 25, l4 14 |
| beat | drums | 194 | l1 111, l2 55, l4 28 |
| bees-gtr | guitar | 26 | l1 16, l2 6, l4 4 |
| brokenglass | other | 28 | l1 16, l2 7, l4 4, hit 1 |
| drone | drone | 41 | l1 24, l2 11, l4 6 |
| drone-2 | drone | 27 | l1 16, l2 7, l4 4 |
| falling-gtr | guitar | 146 | l1 85, l2 40, l4 21 |
| fb-gtr | guitar | 13 | l1 8, l2 3, l4 2 |
| gutteral | vocal | 15 | l1 10, hit 5 |
| hi-noise | drone | 12 | l1 8, l2 2, l4 2 |
| hum-gtr | guitar | 175 | l1 102, l2 49, l4 24 |
| loop1 | other | 88 | l1 50, l2 23, l4 12, hit 3 |
| loop2 | other | 21 | l1 12, l2 4, l4 3, hit 2 |
| loop3 | other | 15 | l1 9, l2 1, l4 1, hit 4 |
| more-riff | guitar | 27 | l1 18, l2 9 |
| pluky | synth | 29 | l1 18, l2 7, l4 4 |
| riff | guitar | 55 | l1 32, l2 15, l4 8 |
| riff-hvyer | guitar | 22 | l1 13, l2 6, l4 3 |
| strachy-throat | vocal | 26 | l1 8, l2 7, l4 3, hit 8 |
| throat | vocal | 4 | l1 2, hit 2 |
| wash-drone | drone | 13 | l1 8, l2 3, l4 2 |
| wind-gtr | guitar | 95 | l1 56, l2 25, l4 14 |

## 19-ghosts-iii — 19 Ghosts III (80 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| breathsnare | drums | 0 |  |
| brian-loops1 | other | 63 | l1 36, l2 17, l4 9, hit 1 |
| brian-loops2 | other | 15 | l1 2, hit 13 |
| brian-loops3 | other | 25 | hit 25 |
| brian-loops4 | other | 4 | hit 4 |
| droneindia | drone | 16 | l1 10, l2 4, l4 2 |
| drummachinedelay | drums | 0 |  |
| lowdrone | drone | 0 |  |
| noises-loop | drone | 16 | l1 10, l2 4, l4 2 |
| sonar | synth | 0 |  |
| sonar-delay | synth | 13 | l1 8, l2 4, l4 1 |
| tablafreakout | perc | 21 | l1 6, l2 3, l4 1, hit 11 |

## 2-ghosts-i — 2 Ghosts I (63 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| drone-noise | drone | 43 | l1 25, l2 12, l4 6 |
| drone1 | drone | 114 | l1 65, l2 33, l4 16 |
| drone2 | drone | 73 | l1 42, l2 21, l4 10 |
| piano | keys | 32 | l1 18, l2 10, l4 4 |
| piano-chords | keys | 75 | l1 43, l2 21, l4 11 |
| throbing | other | 117 | l1 66, l2 33, l4 17, hit 1 |

## 20-ghosts-iii — 20 Ghosts III (140 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| ali-fuzz-gtr | guitar | 23 | l1 14, l2 6, l4 3 |
| ali-gtr | guitar | 68 | l1 40, l2 19, l4 9 |
| bass | bass | 68 | l1 40, l2 19, l4 9 |
| chr-gtr | guitar | 13 | l1 8, l2 3, l4 2 |
| drums | drums | 67 | l1 39, l2 19, l4 9 |
| gtr-process1 | guitar | 24 | l1 20, l2 2, l4 2 |
| gtr-process2 | guitar | 24 | l1 20, l2 2, l4 2 |
| kick | drums | 0 |  |
| nasty-gtr1 | guitar | 8 | l1 8 |
| nasty-gtr2 | guitar | 8 | l1 8 |
| peri | other | 18 | l1 10, l2 3, hit 5 |
| piano | keys | 87 | l1 50, l2 25, l4 12 |
| pulsing | synth | 204 | l1 117, l2 58, l4 29 |
| reply-gtr | guitar | 2 | l1 2 |
| warm-buzz-gtr | guitar | 8 | l1 8 |

## 21-ghosts-iii — 21 Ghosts III (71 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| ab-gtr | guitar | 25 | l1 16, l2 6, l4 3 |
| african-marim | keys | 21 | l1 13, l2 6, l4 2 |
| bass-synth | bass | 5 | l1 4, l2 1 |
| drums | drums | 60 | l1 35, l2 17, l4 8 |
| marimba | keys | 82 | l1 47, l2 23, l4 12 |
| mono-synth | synth | 33 | l1 19, l2 9, l4 5 |
| sakara | other | 32 | hit 32 |
| synth-solo | synth | 27 | l1 16, l2 7, l4 4 |

## 22-ghosts-iii — 22 Ghosts III (120 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| buch-01-r | synth | 30 | l1 18, l2 8, l4 4 |
| buchla-digeridoo | winds | 4 | l1 3, l2 1 |
| buchla-low | synth | 46 | l1 27, l2 12, l4 7 |
| buchla-sub | bass | 85 | l1 50, l2 25, l4 10 |
| drums | drums | 60 | l1 36, l2 16, l4 8 |
| dulcimer | keys | 65 | l1 38, l2 19, l4 8 |
| piano | keys | 99 | l1 56, l2 29, l4 14 |
| xtra-piano | keys | 9 | l1 6, l2 3 |

## 23-ghosts-iii — 23 Ghosts III (73 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| gtrs1 | guitar | 34 | l1 19, l2 11, l4 4 |
| gtrs2 | guitar | 20 | l1 13, l2 6, l4 1 |
| hi-mod | synth | 13 | l1 8, l2 4, l4 1 |
| lo | other | 5 | l1 1, hit 4 |
| lo-mod | synth | 11 | l1 7, l2 3, l4 1 |
| lo-pulse | synth | 64 | l1 38, l2 18, l4 8 |
| noizy-riff | guitar | 12 | l1 8, l2 3, l4 1 |
| pik-up | other | 8 | l1 2, l2 1, hit 5 |
| pulse | synth | 80 | l1 46, l2 23, l4 11 |

## 24-ghosts-iii — 24 Ghosts III (122 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| atmos-rhythm | drone | 40 | l1 24, l2 10, l4 6 |
| doom-type | other | 10 | l1 5, l2 1, l4 1, hit 3 |
| dying | other | 35 | l1 17, l2 5, l4 2, hit 11 |
| filt-beat | drums | 26 | l1 16, l2 7, l4 3 |
| gtr-noiz | guitar | 5 | l1 4, l2 1 |
| guitar-crazy | guitar | 26 | l1 16, l2 7, l4 3 |
| hitz | perc | 66 | l1 35, l2 14, l4 2, hit 15 |
| metal-door | other | 25 | l1 15, hit 10 |
| oct-voice | vocal | 22 | l1 12, l2 6, l4 3, hit 1 |
| scary-atmos | drone | 47 | l1 30, l2 11, l4 6 |
| stringy | other | 23 | l1 14, l2 5, l4 2, hit 2 |
| talk | vocal | 26 | l1 16, l2 3, hit 7 |
| voice | vocal | 26 | l1 12, l2 7, l4 3, hit 4 |
| voice-harm | vocal | 12 | hit 12 |

## 25-ghosts-iii — 25 Ghosts III (54 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| ab-disturbing | other | 44 | l1 25, l2 11, l4 5, hit 3 |
| ab-gtr | guitar | 7 | l1 6, l2 1 |
| drums | drums | 12 | l1 12 |
| loop | other | 56 | l1 32, l2 15, l4 7, hit 2 |
| mod-part1 | synth | 42 | l1 25, l2 12, l4 5 |
| mod-part2 | synth | 39 | l1 25, l2 11, l4 3 |
| wood | other | 21 | hit 21 |

## 26-ghosts-iii — 26 Ghosts III (158 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| bass | bass | 110 | l1 65, l2 30, l4 15 |
| cello | strings | 54 | l1 32, l2 15, l4 7 |
| contra | strings | 55 | l1 32, l2 15, l4 8 |
| delay-gtr | guitar | 33 | l1 20, l2 9, l4 4 |
| drums | drums | 123 | l1 72, l2 35, l4 16 |
| glocken | keys | 12 | l1 9, l2 3 |
| gtr-drone1 | guitar | 137 | l1 80, l2 38, l4 19 |
| gtr-drone2 | guitar | 118 | l1 68, l2 33, l4 17 |
| gtr-drone3 | guitar | 93 | l1 56, l2 24, l4 13 |
| gtr-drone4 | guitar | 12 | l1 9, l2 2, l4 1 |
| gtr-drone5 | guitar | 13 | l1 8, l2 3, l4 2 |
| mod | synth | 119 | l1 70, l2 33, l4 16 |
| nasty-gtr | guitar | 83 | l1 48, l2 23, l4 12 |
| nasty-gtr2 | guitar | 83 | l1 48, l2 23, l4 12 |
| noiz-gtr1 | guitar | 20 | l1 12, l2 5, l4 3 |
| noiz-gtr2 | guitar | 12 | l1 12 |
| piano | keys | 0 |  |
| riff | guitar | 33 | l1 20, l2 8, l4 5 |
| sloshy-tamb | perc | 22 | l1 12, l2 6, l4 3, hit 1 |
| tamb | perc | 77 | l1 44, l2 21, l4 11, hit 1 |
| tape-delay | other | 17 | l1 9, l2 5, l4 2, hit 1 |
| viola | strings | 83 | l1 48, l2 23, l4 12 |

## 27-ghosts-iii — 27 Ghosts III (138 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| ab-gtr1 | guitar | 132 | l1 77, l2 36, l4 19 |
| ab-gtr2 | guitar | 82 | l1 48, l2 23, l4 11 |
| b-linea | other | 72 | l1 39, l2 15, l4 3, hit 15 |
| b-lineb | other | 60 | l1 30, l2 10, l4 7, hit 13 |
| drums | drums | 152 | l1 87, l2 44, l4 21 |

## 28-ghosts-iv — 28 Ghosts IV (60 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| banjo | guitar | 27 | l1 15, l2 8, l4 4 |
| banjo-b | guitar | 46 | l1 27, l2 14, l4 5 |
| banjo-b-hi | guitar | 49 | l1 29, l2 14, l4 6 |
| banjo-b-lo | guitar | 51 | l1 31, l2 15, l4 5 |
| bass | bass | 132 | l1 76, l2 38, l4 18 |
| drone | drone | 39 | l1 25, l2 12, l4 2 |
| drone2 | drone | 69 | l1 42, l2 19, l4 8 |
| drone3 | drone | 42 | l1 25, l2 12, l4 5 |
| drone4 | drone | 28 | l1 16, l2 8, l4 4 |
| drone5 | drone | 93 | l1 54, l2 27, l4 12 |
| drums | drums | 72 | l1 43, l2 20, l4 9 |
| gtr-2-di | guitar | 66 | l1 38, l2 19, l4 9 |
| gtr | guitar | 29 | l1 16, l2 9, l4 4 |
| gtr-answer | guitar | 3 | l1 2, l2 1 |
| gtr1-di | guitar | 50 | l1 29, l2 15, l4 6 |
| gtr1-rm | guitar | 50 | l1 29, l2 15, l4 6 |
| gtr2-rm | guitar | 65 | l1 37, l2 19, l4 9 |
| little-drums | drums | 24 | l1 14, l2 7, l4 3 |
| piano-bk | keys | 23 | l1 14, l2 7, l4 2 |
| piano-hi-bk | keys | 26 | l1 16, l2 8, l4 2 |
| piano-hi-pzm | keys | 26 | l1 16, l2 8, l4 2 |
| piano-pzm | keys | 23 | l1 14, l2 7, l4 2 |
| timpani | perc | 10 | l1 5, hit 5 |

## 29-ghosts-iv — 29 Ghosts IV (99 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| ac-bass | bass | 15 | l1 15 |
| ak-chops | other | 30 | l1 16, l2 6, l4 2, hit 6 |
| ali-noiz | drone | 2 | l1 1, l2 1 |
| clap | perc | 4 | hit 4 |
| crazy | other | 51 | l1 29, l2 12, l4 6, hit 4 |
| crisp1 | other | 68 | l1 38, l2 17, l4 10, hit 3 |
| crisp2 | other | 10 | l1 6, l2 1, l4 1, hit 2 |
| dly-drums | drums | 6 | l1 4, l2 2 |
| drums | drums | 69 | l1 42, l2 17, l4 10 |
| flute | winds | 0 |  |
| kalim-hits | keys | 1 | l1 1 |
| kalimber | keys | 10 | l1 7, l2 2, l4 1 |
| melodica | winds | 5 | l1 4, l2 1 |
| perc1 | perc | 7 | l1 4, l2 1, l4 1, hit 1 |
| perc2 | perc | 14 | l1 8, l2 3, l4 2, hit 1 |
| piano1 | keys | 29 | l1 18, l2 8, l4 3 |
| piano2 | keys | 14 | l1 8, l2 4, l4 2 |
| shaker1 | perc | 5 | l1 3, l2 1, hit 1 |
| tamb1 | perc | 64 | l1 36, l2 16, l4 9, hit 3 |
| tamb2 | perc | 46 | l1 26, l2 11, l4 7, hit 2 |
| tamb3 | perc | 12 | l1 8, l2 2, hit 2 |
| vosty | other | 21 | l1 12, l2 5, l4 3, hit 1 |

## 3-ghosts-i — 3 Ghosts I (135 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| ambient-gtr-a | guitar | 52 | l1 32, l2 13, l4 7 |
| ambient-gtr-b | guitar | 47 | l1 29, l2 12, l4 6 |
| bass | bass | 95 | l1 58, l2 25, l4 12 |
| bass-riff | bass | 12 | l1 7, l2 3, l4 2 |
| c64 | synth | 79 | l1 47, l2 21, l4 11 |
| cntr-pnt-synth | synth | 84 | l1 51, l2 21, l4 12 |
| droney-dist-gtr | guitar | 29 | l1 17, l2 8, l4 4 |
| droney-gtr | guitar | 27 | l1 17, l2 7, l4 3 |
| drum-loop | drums | 124 | l1 75, l2 25, l4 24 |
| hat | drums | 13 | l1 13 |
| kick | drums | 212 | l1 124, l2 60, l4 28 |
| konga | perc | 196 | l1 112, l2 55, l4 27, hit 2 |
| mox-kick | drums | 0 |  |
| muzak | other | 16 | l1 8, hit 8 |
| off-hit | perc | 83 | hit 83 |
| perc-a | perc | 24 | l1 15, l2 3, hit 6 |
| perc-b | perc | 40 | l1 20, l2 10, hit 10 |
| room-loop | other | 15 | l1 3, hit 12 |
| scary-chant | vocal | 28 | l1 10, hit 18 |
| shaker-a | perc | 51 | hit 51 |
| shaker-b | perc | 16 | hit 16 |
| shaker-c | perc | 21 | l1 12, l2 3, l4 1, hit 5 |
| snr | drums | 0 |  |
| tamb | perc | 34 | l1 8, hit 26 |
| the-clap | perc | 89 | hit 89 |
| toms | drums | 211 | l1 121, l2 59, l4 31 |
| violin-b-sect | strings | 68 | l1 41, l2 20, l4 7 |
| violin-bowed | strings | 18 | l1 12, l2 3, l4 3 |
| violin-chops | strings | 8 | l1 8 |
| violin-rhythms | strings | 54 | l1 32, l2 14, l4 8 |

## 30-ghosts-iv — 30 Ghosts IV (95 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| beat | drums | 29 | l1 19, l2 7, l4 3 |
| fb-gtr | guitar | 3 | l1 2, l2 1 |
| gtr-atmos | guitar | 11 | l1 8, l2 2, l4 1 |
| marimba | keys | 13 | l1 8, l2 3, l4 2 |
| music-loop | other | 56 | l1 32, l2 14, l4 8, hit 2 |
| puck-gtr | guitar | 4 | l1 3, l2 1 |
| ultrahormonix | other | 48 | l1 28, l2 12, l4 5, hit 3 |
| weird-melody | other | 39 | l1 22, l2 10, l4 5, hit 2 |

## 31-ghosts-iv — 31 Ghosts IV (61 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| ab-stabs | synth | 2 | l1 2 |
| big-gtr | guitar | 26 | l1 16, l2 6, l4 4 |
| crazy-gtr1 | guitar | 13 | l1 8, l2 3, l4 2 |
| crazy-gtr2 | guitar | 9 | l1 6, l2 2, l4 1 |
| drums | drums | 62 | l1 36, l2 17, l4 9 |
| noiz | drone | 1 | l1 1 |
| poly | synth | 26 | l1 16, l2 7, l4 3 |
| poly-processed | synth | 26 | l1 16, l2 7, l4 3 |
| river-4 | other | 8 | l1 5, l2 2, hit 1 |
| river1 | other | 27 | l1 16, l2 6, l4 3, hit 2 |
| river2 | other | 7 | l1 3, hit 4 |
| river3 | other | 14 | l1 8, l2 2, l4 2, hit 2 |
| river5 | other | 14 | l1 8, l2 3, l4 2, hit 1 |
| river6 | other | 28 | l1 16, l2 8, l4 3, hit 1 |
| vrs-gtr | guitar | 2 | l1 2 |

## 32-ghosts-iv — 32 Ghosts IV (122 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| ab-end | other | 5 | l1 3, l2 1, hit 1 |
| ab-loop1 | other | 43 | l1 25, l2 11, l4 4, hit 3 |
| ab-loop2 | other | 13 | l1 8, l2 3, l4 1, hit 1 |
| ab-loop3 | other | 9 | l1 5, l2 2, l4 1, hit 1 |
| ab-loop4 | other | 17 | l1 10, l2 4, l4 2, hit 1 |
| ab-pluky | synth | 13 | l1 8, l2 3, l4 2 |
| adrian-outro | other | 9 | l1 5, l2 2, l4 1, hit 1 |
| bass | bass | 48 | l1 28, l2 13, l4 7 |
| beat | drums | 120 | l1 72, l2 33, l4 15 |
| drone | drone | 22 | l1 13, l2 6, l4 3 |
| filtered-beat | drums | 26 | l1 16, l2 7, l4 3 |
| kk | drums | 0 |  |
| mando-chops | guitar | 90 | l1 53, l2 25, l4 12 |
| mando-long | guitar | 37 | l1 23, l2 10, l4 4 |
| mando-master | guitar | 31 | l1 19, l2 8, l4 4 |
| mando-mid | guitar | 31 | l1 20, l2 8, l4 3 |
| piano | keys | 194 | l1 112, l2 54, l4 28 |
| trem-drone | drone | 37 | l1 22, l2 10, l4 5 |

## 33-ghosts-iv — 33 Ghosts IV (89.5 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| ali-noise | drone | 8 | l1 6, l2 1, l4 1 |
| ali-noise-beat | drums | 61 | l1 36, l2 16, l4 9 |
| bass | bass | 107 | l1 64, l2 27, l4 16 |
| filtered-noiz | drone | 9 | l1 8, l2 1 |
| hat | drums | 70 | l1 44, l2 18, l4 8 |
| poly-bt | synth | 121 | l1 72, l2 31, l4 18 |
| pong | other | 43 | l1 18, l2 7, l4 2, hit 16 |
| pong-answer | other | 24 | l1 11, l2 6, l4 2, hit 5 |
| sqeaky-shoes | other | 56 | l1 32, l2 13, l4 6, hit 5 |
| strait | other | 25 | l1 11, l2 4, l4 2, hit 8 |
| verby | other | 30 | l1 15, l2 1, hit 14 |

## 34-ghosts-iv — 34 Ghosts IV (64 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| ac-bass | bass | 34 | l1 20, l2 9, l4 5 |
| amp-piano | keys | 8 | l1 5, l2 2, l4 1 |
| banjo | guitar | 5 | l1 4, l2 1 |
| bass-synth | bass | 13 | l1 8, l2 3, l4 2 |
| bass-synth2 | bass | 54 | l1 32, l2 15, l4 7 |
| frch-horns | winds | 26 | l1 16, l2 7, l4 3 |
| glass | other | 13 | l1 8, l2 3, l4 1, hit 1 |
| mando1 | guitar | 17 | l1 10, l2 5, l4 2 |
| mando2 | guitar | 16 | l1 10, l2 4, l4 2 |
| mando3 | guitar | 29 | l1 17, l2 8, l4 4 |
| mod-drums | drums | 88 | l1 51, l2 25, l4 12 |
| modular-solo | synth | 22 | l1 13, l2 6, l4 3 |
| noise-melody1 | drone | 19 | l1 11, l2 6, l4 2 |
| noise-melody2 | drone | 26 | l1 16, l2 7, l4 3 |
| noise-melody3 | drone | 19 | l1 11, l2 6, l4 2 |
| noise-melody4 | drone | 19 | l1 11, l2 6, l4 2 |
| outro-piano | keys | 22 | l1 12, l2 7, l4 3 |
| piano | keys | 34 | l1 20, l2 9, l4 5 |
| shining | other | 65 | l1 37, l2 18, l4 8, hit 2 |
| synth | synth | 75 | l1 44, l2 21, l4 10 |

## 35-ghosts-iv — 35 Ghosts IV (74 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| ab-feedback | other | 8 | l1 4, l2 1, l4 1, hit 2 |
| ab-gtr | guitar | 0 |  |
| ab-gtr2 | guitar | 24 | l1 15, l2 6, l4 3 |
| ak-fx | other | 46 | l1 17, l2 8, l4 4, hit 17 |
| bass-synth | bass | 0 |  |
| ch-gtr | guitar | 8 | l1 5, l2 2, l4 1 |
| droney | drone | 7 | l1 4, l2 2, l4 1 |
| drums | drums | 110 | l1 64, l2 31, l4 15 |
| gtr | guitar | 24 | l1 14, l2 6, l4 4 |
| sqeaky1 | other | 52 | hit 52 |
| sqeaky2 | other | 52 | hit 52 |
| vrs-gtr | guitar | 2 | l1 2 |
| vrs-gtr2 | guitar | 3 | l1 3 |

## 36-ghosts-iv — 36 Ghosts IV (64 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| bass | bass | 13 | l1 8, l2 4, l4 1 |
| outside | other | 64 | l1 37, l2 18, l4 8, hit 1 |
| piano | keys | 55 | l1 32, l2 16, l4 7 |

## 37-ghosts — 37 Ghosts (143.5 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| 8bit-saarang | drone | 34 | l1 20, l2 9, l4 5 |
| ali-aliens | other | 55 | l1 32, l2 15, l4 7, hit 1 |
| ali-bass-outro | bass | 47 | l1 28, l2 13, l4 6 |
| ali-beeps | other | 13 | l1 7, l2 3, l4 2, hit 1 |
| bees-saarang | drone | 17 | l1 12, l2 4, l4 1 |
| broken-saarang | drone | 60 | l1 37, l2 15, l4 8 |
| curious-saarang | drone | 28 | l1 19, l2 8, l4 1 |
| droids | other | 10 | l1 6, l2 2, l4 1, hit 1 |
| drone | drone | 55 | l1 32, l2 15, l4 8 |
| drone-saarang | drone | 53 | l1 32, l2 14, l4 7 |
| elephant | other | 20 | l1 12, l2 5, l4 2, hit 1 |
| flyby | other | 5 | l1 3, l2 1, hit 1 |
| humming-saarang | vocal | 56 | l1 32, l2 15, l4 8, hit 1 |
| indian-chops | other | 14 | l1 8, l2 3, l4 2, hit 1 |
| indian1 | other | 26 | l1 15, l2 7, l4 3, hit 1 |
| indian2 | other | 27 | l1 16, l2 7, l4 3, hit 1 |
| lo-quack | other | 7 | l1 4, l2 1, l4 1, hit 1 |
| low-saarang | drone | 39 | l1 24, l2 8, l4 7 |
| muff-saarang | drone | 55 | l1 32, l2 15, l4 8 |
| noisy-screams | vocal | 30 | l1 18, l2 7, l4 3, hit 2 |
| saarang-plucks | drone | 0 |  |
| saarang-plucks2 | drone | 0 |  |
| saarang1 | drone | 55 | l1 32, l2 15, l4 8 |
| shimmer-gtr | guitar | 26 | l1 16, l2 7, l4 3 |

## 38-ghosts — 38 Ghosts (132 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| beat1 | drums | 28 | l1 18, l2 7, l4 3 |
| beat2 | drums | 136 | l1 80, l2 38, l4 18 |
| buccy | other | 82 | l1 47, l2 22, l4 11, hit 2 |
| bwrds-gtr | guitar | 39 | l1 24, l2 10, l4 5 |
| pedal-dly1 | other | 24 | l1 13, l2 5, l4 2, hit 4 |
| pedal-dly2 | other | 30 | l1 16, l2 8, l4 4, hit 2 |
| piano | keys | 83 | l1 48, l2 23, l4 12 |
| seq-bass | bass | 69 | l1 46, l2 17, l4 6 |
| space-echo-hi | synth | 20 | l1 12, l2 5, l4 3 |
| space-echo-lo | synth | 41 | l1 24, l2 11, l4 6 |
| squacking | other | 11 | l1 4, l2 2, l4 1, hit 4 |
| synth-solo | synth | 55 | l1 32, l2 15, l4 8 |
| tamb | perc | 55 | l1 32, l2 15, l4 7, hit 1 |
| throaty-synth | vocal | 2 | l1 1, hit 1 |
| tr-vox1 | vocal | 4 | l1 1, hit 3 |
| tr-vox2 | vocal | 3 | l1 2, hit 1 |
| tr-vox3 | vocal | 6 | l1 3, l2 1, hit 2 |

## 4-ghosts-i — 4 Ghosts I (72 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| 2nd-bass | bass | 13 | l1 8, l2 3, l4 2 |
| ali-ac | other | 68 | l1 38, l2 19, l4 10, hit 1 |
| ali-gtr | guitar | 30 | l1 18, l2 7, l4 5 |
| bass | bass | 35 | l1 20, l2 10, l4 5 |
| drums | drums | 39 | l1 23, l2 11, l4 5 |
| gtr1 | guitar | 12 | l1 8, l2 3, l4 1 |
| gtr2 | guitar | 13 | l1 8, l2 3, l4 2 |
| gtr3 | guitar | 8 | l1 6, l2 2 |
| gtr4 | guitar | 2 | l1 2 |

## 5-ghosts-i — 5 Ghosts I (81 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| beat | drums | 13 | l1 13 |
| groan | vocal | 106 | l1 58, l2 26, l4 15, hit 7 |
| gtr | guitar | 74 | l1 41, l2 22, l4 11 |
| noise | drone | 0 |  |
| piano | keys | 53 | l1 31, l2 15, l4 7 |

## 6-ghosts-i — 6 Ghosts I (61 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| kon-hi | other | 36 | l1 20, l2 8, l4 3, hit 5 |
| kon-river | other | 76 | l1 42, l2 19, l4 11, hit 4 |
| m-tron | keys | 31 | l1 21, l2 5, l4 5 |
| vibes | keys | 110 | l1 64, l2 31, l4 15 |
| vibes-dly | keys | 112 | l1 65, l2 32, l4 15 |

## 7-ghosts-i — 7 Ghosts I (98 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| 909-k | drums | 0 |  |
| bend-gtrs | guitar | 0 |  |
| bend-gtrs-answer | guitar | 0 |  |
| bwrds-gtr | guitar | 8 | l1 6, l2 2 |
| chunk-gtr | guitar | 0 |  |
| computer-gtr | guitar | 0 |  |
| drums | drums | 82 | l1 48, l2 23, l4 11 |
| modular-bass | bass | 13 | l1 12, l2 1 |
| more-bend-gtr | guitar | 0 |  |
| pulse-gtr | guitar | 3 | l1 2, l2 1 |
| pulses | synth | 11 | l1 11 |
| strum-gtr | guitar | 4 | l1 4 |
| swell-gtr | guitar | 9 | l1 8, l2 1 |
| talking-synth | vocal | 35 | l1 20, l2 9, l4 5, ph 1 |

| sound | stem | section | bars | feel | transcript |
|---|---|---|---|---|---|
| 7_ghosts_i_talking_synth_ph_001 | talking-synth | end | 1.887 | busy, very dreamy, swung, human, very narrow | Thank you for watching and don't forget to like, share and subscribe for more videos! |

## 8-ghosts-i — 8 Ghosts I (56 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| drums | drums | 74 | l1 42, l2 21, l4 11 |
| chops2 | other | 10 | l1 6, l2 1, l4 1, hit 2 |
| chops3 | other | 22 | l1 12, l2 1, l4 1, hit 8 |
| chops4 | other | 12 | l1 6, hit 6 |
| chops5 | other | 28 | l1 16, l2 7, l4 4, hit 1 |
| chops6 | other | 6 | l1 3, l2 1, l4 1, hit 1 |
| chops7 | other | 6 | l1 4, hit 2 |
| chops8 | other | 28 | l1 16, l2 6, l4 4, hit 2 |
| chops9 | other | 21 | l1 12, l2 4, l4 3, hit 2 |
| gtr1 | guitar | 4 | l1 4 |
| hi-nasty | other | 67 | l1 38, l2 18, l4 10, hit 1 |
| lo-nasty | other | 70 | l1 40, l2 19, l4 10, hit 1 |
| muddy-nasty | other | 63 | l1 36, l2 17, l4 9, hit 1 |
| noiz | drone | 1 | l1 1 |

## 9-ghosts-i — 9 Ghosts I (80 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| beat | drums | 142 | l1 81, l2 41, l4 20 |
| beat-fx | drums | 20 | l1 12, l2 6, l4 2 |
| drone | drone | 34 | l1 20, l2 10, l4 4 |
| french-horns | winds | 3 | l1 2, l2 1 |
| modular | synth | 29 | l1 17, l2 8, l4 4 |
| organ | keys | 20 | l1 12, l2 6, l4 2 |
| piano | keys | 68 | l1 39, l2 20, l4 9 |
| strings | strings | 10 | l1 6, l2 3, l4 1 |
| suspense | drone | 13 | l1 8, l2 4, l4 1 |

## 999-999 — 999,999 (91 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| andromeda | synth | 12 | l1 12 |
| bass | bass | 52 | l1 30, l2 15, l4 7 |
| drone | drone | 55 | l1 32, l2 16, l4 7 |
| slip | other | 26 | l1 15, l2 7, l4 3, hit 1 |

## corona-radiata — Corona Radiata (55 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| drone | drone | 115 | l1 66, l2 33, l4 16 |
| drums | drums | 83 | l1 47, l2 24, l4 12 |
| gtr | guitar | 62 | l1 35, l2 18, l4 9 |
| melody-3 | other | 12 | l1 7, l2 2, l4 1, hit 2 |
| melody | other | 29 | l1 16, l2 7, l4 3, hit 3 |
| melody2 | other | 32 | l1 18, l2 9, l4 4, hit 1 |
| noise | drone | 1 | l1 1 |
| rozz | synth | 28 | l1 16, l2 8, l4 4 |
| sweep | synth | 9 | l1 6, l2 3 |
| vossynth | synth | 84 | l1 48, l2 24, l4 12 |
| warped | synth | 18 | l1 11, l2 5, l4 2 |

## demon-seed — Demon Seed (132 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| anasynth | synth | 46 | l1 28, l2 14, l4 4 |
| bass | bass | 144 | l1 84, l2 42, l4 18 |
| breakdown | other | 27 | l1 13, l2 7, l4 2, hit 5 |
| bv | vocal | 11 | l1 6, l2 3, ph 2 |
| bv2 | vocal | 36 | l1 21, l2 10, l4 4, hit 1 |
| drums | drums | 181 | l1 105, l2 52, l4 24 |
| gtr | guitar | 113 | l1 67, l2 33, l4 13 |
| keys | keys | 9 | l1 7, l2 2 |
| keys2 | keys | 8 | l1 8 |
| lv | vocal | 124 | l1 47, l2 23, l4 9, ph 45 |
| pluck-synth | synth | 0 |  |
| strings | strings | 10 | l1 6, l2 3, l4 1 |
| tone | synth | 41 | l1 27, l2 12, l4 2 |

| sound | stem | section | bars | feel | transcript |
|---|---|---|---|---|---|
| demon_seed_bv_ph_001 | bv | There is a seed | 0.748 | sparse, bright, very light, straight, wide | Keeps growin', |
| demon_seed_bv_ph_002 | bv | There is a seed | 0.572 | bright, very light, very dreamy, swung, wide | keeps growin' |
| demon_seed_lv_ph_001 | lv | Riff 1 | 0.323 | very busy, bright, very dreamy, punchy, aggressive, swung, very wide | It keeps growing, |
| demon_seed_lv_ph_002 | lv | Riff 1 | 0.147 | very bright, dreamy, very swung, mechanical, very wide | I |
| demon_seed_lv_ph_003 | lv | Riff 1 | 0.484 | light, dreamy, straight, mechanical, very wide | can feel it breathe |
| demon_seed_lv_ph_004 | lv | Riff 1 | 0.293 | very sparse, bright, light, dry, straight, very mechanical, very wide | I've |
| demon_seed_lv_ph_005 | lv | Riff 1 | 0.271 | bright, very dreamy, aggressive, straight, very wide | been trying, |
| demon_seed_lv_ph_006 | lv | Riff 1 | 0.491 | busy, bright, very dreamy, aggressive, straight, very wide | it keeps growing |
| demon_seed_lv_ph_007 | lv | Hi tone | 0.33 | very sparse, bright, dry, aggressive, straight, very mechanical, very wide | I can |
| demon_seed_lv_ph_008 | lv | Hi tone | 0.484 | sparse, aggressive, straight, human, very wide | feel it breathe |
| demon_seed_lv_ph_009 | lv | Hi tone | 0.601 | busy, bright, dreamy, punchy, aggressive, straight, mechanical, very wide | I've been trying, |
| demon_seed_lv_ph_010 | lv | Hi tone | 0.381 | busy, bright, very dreamy, punchy, aggressive, straight, mechanical, very wide | keeps growing |
| demon_seed_lv_ph_011 | lv | Hi tone | 0.213 | sparse, bright, dry, aggressive, straight, very mechanical, very wide | I |
| demon_seed_lv_ph_012 | lv | Hi tone | 0.447 | busy, bright, dry, aggressive, swung, very wide | can feel it breathe |
| demon_seed_lv_ph_013 | lv | Hi tone | 0.477 | bright, very dreamy, aggressive, straight, very wide | I've been trying, |
| demon_seed_lv_ph_014 | lv | Hi tone | 0.301 | very busy, very bright, very dreamy, aggressive, very wide | keep myself |
| demon_seed_lv_ph_015 | lv | Hi tone | 0.301 | sparse, very bright, light, very dry, punchy, aggressive, straight, mechanical, very wide | It |
| demon_seed_lv_ph_016 | lv | Hi tone | 0.403 | busy, very bright, dreamy, aggressive, swung, very narrow | keeps growing, |
| demon_seed_lv_ph_017 | lv | Hi tone | 0.719 | bright, very dreamy, aggressive, straight, very narrow | and I can feel it breathe |
| demon_seed_lv_ph_018 | lv | Hi tone | 0.528 | very busy, bright, very dreamy, punchy, aggressive, straight, very narrow | I've been trying, |
| demon_seed_lv_ph_019 | lv | Hi tone | 0.235 | very busy, very bright, very dreamy, aggressive, straight, very narrow | Joe |
| demon_seed_lv_ph_020 | lv | Hi tone | 0.315 | busy, bright, light, very dry, punchy, aggressive, mechanical, very narrow | It |
| demon_seed_lv_ph_021 | lv | riff 2 | 0.396 | busy, bright, very dreamy, punchy, aggressive, straight, very narrow | keeps growing, |
| demon_seed_lv_ph_022 | lv | riff 2 | 0.748 | very dreamy, punchy, aggressive, straight, very narrow | and I can feel it breathe |
| demon_seed_lv_ph_023 | lv | riff 2 | 0.396 | sparse, bright, light, very dry, punchy, aggressive, very swung, very narrow | I've |
| demon_seed_lv_ph_024 | lv | riff 2 | 0.616 | sparse, light, dry, aggressive, straight, human, very narrow | been trying to |
| demon_seed_lv_ph_025 | lv | gtr Add | 0.55 | sparse, bright, light, dry, straight, narrow | reaching the point. |
| demon_seed_lv_ph_026 | lv | gtr Add | 0.557 | sparse, bright, light, straight, mechanical, narrow | Reaching the point. |
| demon_seed_lv_ph_027 | lv | gtr Add | 0.521 | sparse, bright, light, dry, aggressive, straight, mechanical, narrow | Reaching the point. |
| demon_seed_lv_ph_028 | lv | gtr Add | 0.499 | sparse, bright, light, dry, aggressive, very swung, mechanical, narrow | Reaching the point. |
| demon_seed_lv_ph_029 | lv | gtr Add | 0.359 | busy, very bright, very dreamy, punchy, straight, very narrow | Use my fist, |
| demon_seed_lv_ph_030 | lv | gtr Add | 0.176 | very busy, very bright, light, very dreamy, smooth, very narrow | draw. |
| demon_seed_lv_ph_031 | lv | gtr Add | 0.337 | busy, very bright, very swung, very narrow | Use my phone. |
| demon_seed_lv_ph_032 | lv | gtr Add | 0.169 | very busy, very bright, very dry, straight, narrow | Use my |
| demon_seed_lv_ph_033 | lv | gtr Add | 0.073 | very sparse, very light, dry, aggressive, straight, very mechanical, very narrow | fist. |
| demon_seed_lv_ph_034 | lv | gtr Add | 0.279 | very sparse, bright, light, very swung, very mechanical, very narrow | Everything I can. |
| demon_seed_lv_ph_035 | lv | gtr Add | 0.44 | sparse, bright, light, dreamy, straight, mechanical, very narrow | I will use my phone. |
| demon_seed_lv_ph_036 | lv | gtr Add | 0.821 | very bright, light, very dry, aggressive, straight, very narrow | I will use my fist to |
| demon_seed_lv_ph_037 | lv | gtr Add | 0.264 | very bright, light, dreamy, aggressive, straight, mechanical, very narrow | destroy |
| demon_seed_lv_ph_038 | lv | gtr Add | 0.733 | bright, light, very dreamy, punchy, aggressive, straight, human, very narrow | everything I can. |
| demon_seed_lv_ph_039 | lv | Mid | 0.88 | sparse, light, dry, aggressive, very swung, mechanical, very narrow | One, two, three, four, five, six. |
| demon_seed_lv_ph_040 | lv | Back in | 1.027 | bright, light, very dreamy, punchy, very swung | One, two, three, four, five, six. |
| demon_seed_lv_ph_041 | lv | Back in | 1.555 | very sparse, bright, dry, straight, mechanical, very wide | There is a scene inside of me. |
| demon_seed_lv_ph_042 | lv | There is a seed | 1.635 | very sparse, bright, very dreamy, punchy, aggressive, straight, mechanical, very wide | There is a scene inside of me. |
| demon_seed_lv_ph_043 | lv | There is a seed | 0.323 | busy, very bright, light, dry, aggressive, straight, very wide | There is a scene. |
| demon_seed_lv_ph_044 | lv | There is a seed | 0.499 | busy, very bright, dreamy, punchy, aggressive, swung, mechanical, very wide | There is a scene. |
| demon_seed_lv_ph_045 | lv | There is a seed | 0.11 | very busy, very bright, light, straight, very wide | Sign. |

## discipline — Discipline (122 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| bass | bass | 206 | l1 121, l2 58, l4 27 |
| bv | vocal | 146 | l1 68, l2 34, l4 16, ph 28 |
| drums | drums | 265 | l1 152, l2 76, l4 37 |
| lead | vocal | 175 | l1 69, l2 35, l4 12, ph 59 |
| lo-tone | synth | 16 | l1 12, l2 4 |
| marimba | keys | 55 | l1 32, l2 16, l4 7 |
| perc | perc | 1 | hit 1 |
| piano | keys | 168 | l1 98, l2 49, l4 21 |
| riff | guitar | 194 | l1 112, l2 56, l4 26 |
| tone | synth | 98 | l1 57, l2 28, l4 13 |
| vostok-bass | bass | 137 | l1 80, l2 40, l4 17 |
| vostok-riff | guitar | 79 | l1 46, l2 23, l4 10 |
| woo-voc | vocal | 43 | l1 24, l2 9, l4 3, hit 7 |
| xpander | synth | 45 | l1 26, l2 13, l4 6 |

| sound | stem | section | bars | feel | transcript |
|---|---|---|---|---|---|
| discipline_bv_ph_001 | bv | Music Back | 0.579 | very busy, very bright, aggressive, very swung | myself |
| discipline_bv_ph_002 | bv | Music Back | 1.352 | busy, very dreamy, aggressive, swung | do once |
| discipline_bv_ph_003 | bv | Music Back | 1.891 | very bright, aggressive, swung, human | I start I cannot stop myself |
| discipline_bv_ph_004 | bv | Music Back | 4.158 | very bright, dreamy, punchy, aggressive, swung | do no once I start I cannot stop myself do |
| discipline_bv_ph_005 | bv | Music Back | 0.874 | very sparse, dry, aggressive, straight, very mechanical | Once |
| discipline_bv_ph_006 | bv | Music Back | 1.769 | very bright, dreamy, punchy, aggressive, straight | I start, I cannot stop myself |
| discipline_bv_ph_007 | bv | Music Back | 0.579 | very sparse, very bright, very dry, punchy, very aggressive, straight, very mechanical | Do, |
| discipline_bv_ph_008 | bv | Music Back | 0.63 | sparse, very light, aggressive, very swung | no |
| discipline_bv_ph_009 | bv | Music Back | 2.46 | very bright, dry, punchy, aggressive, straight | Once I start, I cannot stop myself |
| discipline_bv_ph_010 | bv | Fade Start | 1.322 | very dreamy, aggressive, swung | Do, once |
| discipline_bv_ph_011 | bv | Fade Start | 1.82 | very bright, light, aggressive, straight | I start, I cannot stop myself |
| discipline_bv_ph_012 | bv | Fade Start | 0.661 | very sparse, very bright, very dry, punchy, very aggressive, straight, very mechanical | Do, |
| discipline_bv_ph_013 | bv | Fade Start | 0.417 | sparse, very light, dreamy, aggressive, very swung, very mechanical | no |
| discipline_bv_ph_014 | bv | Fade Start | 2.41 | sparse, very bright, dry, punchy, aggressive, swung | Once I start, I cannot stop myself |
| discipline_bv_ph_015 | bv | Fade Start | 0.458 | busy, very dreamy, aggressive, very swung | Do, |
| discipline_bv_ph_016 | bv | Fade Start | 2.043 | very bright, light, aggressive, very swung | once I start I cannot stop myself, |
| discipline_bv_ph_017 | bv | Fade Start | 0.508 | bright, very dreamy, punchy, aggressive, very swung | do, |
| discipline_bv_ph_018 | bv | Fade Start | 2.887 | very bright, punchy, aggressive, straight | no, once I start I cannot stop myself, |
| discipline_bv_ph_019 | bv | Fade Start | 0.315 | very busy, dreamy, aggressive, straight | do, |
| discipline_bv_ph_020 | bv | Fade Start | 2.104 | very bright, dreamy, punchy, aggressive, straight | once I start I cannot stop myself, |
| discipline_bv_ph_021 | bv | Fade Start | 0.397 | bright, very dreamy, aggressive, straight | do, |
| discipline_bv_ph_022 | bv | Fade Start | 0.193 | sparse, very light, dreamy, aggressive, straight, very mechanical | no, |
| discipline_bv_ph_023 | bv | Fade Start | 2.105 | very bright, punchy, aggressive, swung, wide | once I start I cannot stop myself, |
| discipline_bv_ph_024 | bv | Fade Start | 0.437 | very busy, very dreamy, aggressive, straight | do, |
| discipline_bv_ph_025 | bv | Fade Start | 2.013 | very bright, dreamy, aggressive, straight | no, once I start I cannot stop myself, do, once I start I cannot stop myself, do, once I start I cannot stop myself, do, no, once I start I cannot stop myself, do, no, once I start I cannot stop myself, do, no, once I start I cannot stop myself, do, no, once I start I cannot stop myself, do, no, once I start I cannot stop myself, do, no, once I start I cannot stop myself, do, no, once I start I cannot stop myself, do, no, once I start I cannot stop myself, do, no, once I start I cannot stop myself, do, no, once I start I cannot stop myself, do, no, once I start I cannot stop myself, do, no, once I start I cannot stop myself, do, no |
| discipline_bv_ph_026 | bv | Fade Start | 0.569 | very sparse, very bright, very dry, punchy, very aggressive, straight, very mechanical | And |
| discipline_bv_ph_027 | bv | Fade Start | 1.007 | light, dreamy, aggressive | you know, |
| discipline_bv_ph_028 | bv | Fade Start | 1.952 | very bright, light, dreamy, punchy, aggressive, very swung, wide | once I start I cannot stop myself |
| discipline_lead_ph_001 | lead | gtr | 0.488 | busy, very bright, very light, very dry, punchy, aggressive, straight, very narrow | Am I, |
| discipline_lead_ph_002 | lead | a1 | 0.956 | sparse, very bright, light, punchy, very aggressive, very swung, very narrow | am I so tough enough? |
| discipline_lead_ph_003 | lead | a1 | 2.847 | sparse, bright, very light, very dreamy, aggressive, very swung, human, narrow | Feels like I'm wearing down, down, down, down, down |
| discipline_lead_ph_004 | lead | a1 | 0.895 | very bright, very light, dreamy, very aggressive, swung, narrow | Is my viciousness |
| discipline_lead_ph_005 | lead | a1 | 2.338 | bright, very light, very dreamy, aggressive, straight, narrow | Losing ground, ground, ground, ground, ground |
| discipline_lead_ph_006 | lead | a1 | 1.027 | very bright, very light, very aggressive, straight, narrow | Am I taking too much? |
| discipline_lead_ph_007 | lead | a1 | 2.033 | very sparse, bright, very light, dreamy, aggressive, straight, very mechanical, narrow | Did I cross the line, line, line? |
| discipline_lead_ph_008 | lead | a1 | 1.128 | sparse, bright, very light, dreamy, punchy, aggressive, very narrow | I need my rolling mass |
| discipline_lead_ph_009 | lead | a1 | 1.454 | bright, very light, very dreamy, very aggressive, straight, very narrow | Very clearly defined |
| discipline_lead_ph_010 | lead | Chorus 1 | 0.59 | very sparse, bright, very light, very dry, aggressive, straight, very mechanical | I |
| discipline_lead_ph_011 | lead | Chorus 1 | 1.311 | very bright, very light, very dreamy, punchy, aggressive, swung | need your help, I |
| discipline_lead_ph_012 | lead | Chorus 1 | 1.505 | sparse, bright, very light, dreamy, punchy, aggressive, straight, mechanical | need your discipline You |
| discipline_lead_ph_013 | lead | Chorus 1 | 0.895 | very sparse, bright, very light, aggressive, straight, mechanical | know once I start, |
| discipline_lead_ph_014 | lead | Chorus 1 | 1.179 | very sparse, very bright, very light, punchy, aggressive, very swung, human, narrow | I cannot help myself |
| discipline_lead_ph_015 | lead | ReIntro | 0.468 | very sparse, very bright, very light, very dry, punchy, aggressive, straight, very mechanical, narrow | When |
| discipline_lead_ph_016 | lead | a2 | 0.61 | very bright, very light, dry, very aggressive, straight, mechanical, narrow | starting up, |
| discipline_lead_ph_017 | lead | a2 | 1.25 | very bright, very light, very dreamy, punchy, very aggressive, very swung, very narrow | feels like I'm losing touch |
| discipline_lead_ph_018 | lead | a2 | 0.793 | bright, very light, very dreamy, aggressive, swung, very narrow | Nothing |
| discipline_lead_ph_019 | lead | a2 | 0.722 | very bright, very light, aggressive, very narrow | matters to me, |
| discipline_lead_ph_020 | lead | a2 | 0.915 | very bright, light, very dreamy, very aggressive, very swung, human, very narrow | nothing matters as |
| discipline_lead_ph_021 | lead | a2 | 0.722 | sparse, very bright, light, very dry, punchy, very aggressive, straight, mechanical, very narrow | much I |
| discipline_lead_ph_022 | lead | a2 | 0.854 | sparse, very bright, very light, dry, very aggressive, mechanical, very narrow | see you left a mark |
| discipline_lead_ph_023 | lead | a2 | 1.942 | sparse, very bright, very light, dreamy, punchy, very aggressive, very swung, narrow | Up and down my skin, skin, skin |
| discipline_lead_ph_024 | lead | a2 | 1.825 | sparse, bright, very light, very dreamy, punchy, aggressive, straight, mechanical, narrow | I don't know where I end |
| discipline_lead_ph_025 | lead | a2 | 0.407 | very sparse, bright, very light, very dry, aggressive, straight, very mechanical, very narrow | And |
| discipline_lead_ph_026 | lead | a2 | 0.671 | sparse, light, aggressive, swung, mechanical, very narrow | where you begin |
| discipline_lead_ph_027 | lead | a2 | 0.447 | very sparse, light, very dry, aggressive, straight, very mechanical, very narrow | I |
| discipline_lead_ph_028 | lead | Chorus 2 | 0.681 | bright, very light, dreamy, aggressive, very swung, mechanical | need your discipline |
| discipline_lead_ph_029 | lead | Chorus 2 | 0.335 | sparse, bright, very light, dry, straight, very mechanical, very wide | I |
| discipline_lead_ph_030 | lead | Chorus 2 | 0.773 | sparse, bright, very light, very dry, aggressive, swung, mechanical | need your help |
| discipline_lead_ph_031 | lead | Chorus 2 | 0.335 | very sparse, bright, very light, dry, aggressive, straight, very mechanical, very wide | I |
| discipline_lead_ph_032 | lead | Chorus 2 | 0.742 | sparse, very bright, very light, aggressive, straight, narrow | need your discipline |
| discipline_lead_ph_033 | lead | Chorus 2 | 0.864 | very sparse, bright, very light, dry, straight, very mechanical | You |
| discipline_lead_ph_034 | lead | Chorus 2 | 0.905 | sparse, bright, very light, dry, aggressive, straight, mechanical | know once I start |
| discipline_lead_ph_035 | lead | Chorus 2 | 1.225 | sparse, very bright, very light, dreamy, aggressive, very swung, narrow | I cannot myself |
| discipline_lead_ph_036 | lead | piano | 0.305 | very sparse, very bright, very light, very dry, punchy, very aggressive, straight, very mechanical, narrow | I |
| discipline_lead_ph_037 | lead | Music Back | 0.803 | very sparse, very bright, very light, punchy, aggressive, straight, very mechanical, very narrow | need your discipline |
| discipline_lead_ph_038 | lead | Music Back | 1.128 | sparse, bright, very light, very dreamy, very punchy, aggressive, swung, very narrow | I need your help |
| discipline_lead_ph_039 | lead | Music Back | 1.251 | very bright, very light, very dreamy, very punchy, aggressive, very swung, very narrow | I need your discipline |
| discipline_lead_ph_040 | lead | Music Back | 0.783 | very sparse, bright, very light, very dry, punchy, aggressive, straight, very mechanical, very narrow | Because |
| discipline_lead_ph_041 | lead | Music Back | 2.013 | sparse, very bright, very light, very dreamy, punchy, aggressive, swung, very narrow | once I start I cannot stop myself |
| discipline_lead_ph_042 | lead | Music Back | 0.742 | sparse, very bright, very light, dry, punchy, aggressive, straight, very mechanical, very narrow | I need your discipline |
| discipline_lead_ph_043 | lead | Music Back | 0.518 | very sparse, very bright, very light, very dry, punchy, aggressive, straight, very mechanical, very narrow | I |
| discipline_lead_ph_044 | lead | Music Back | 0.681 | very sparse, very bright, very light, very dry, aggressive, straight, very mechanical, very narrow | need your help |
| discipline_lead_ph_045 | lead | Music Back | 0.498 | very sparse, bright, very dry, punchy, aggressive, straight, very mechanical, very narrow | I |
| discipline_lead_ph_046 | lead | Music Back | 0.793 | sparse, very bright, light, punchy, aggressive, straight, mechanical, very narrow | need your discipline |
| discipline_lead_ph_047 | lead | Music Back | 2.735 | sparse, very bright, very light, dreamy, very punchy, aggressive, very swung, very narrow | Because once I start I cannot stop myself |
| discipline_lead_ph_048 | lead | Fade Start | 0.417 | very sparse, very bright, light, very dry, very punchy, aggressive, straight, very mechanical, very narrow | Once |
| discipline_lead_ph_049 | lead | Fade Start | 1.911 | sparse, very bright, very light, very dreamy, aggressive, straight, very narrow | I start I cannot stop myself |
| discipline_lead_ph_050 | lead | Fade Start | 2.054 | very bright, very light, very dreamy, very punchy, aggressive, swung, very narrow | Once I start I cannot stop myself |
| discipline_lead_ph_051 | lead | Fade Start | 0.773 | very bright, very light, dry, punchy, aggressive, very swung, very narrow | I need your discipline |
| discipline_lead_ph_052 | lead | Fade Start | 0.905 | very sparse, bright, very light, very dry, aggressive, straight, very mechanical, very narrow | Once |
| discipline_lead_ph_053 | lead | Fade Start | 3.711 | sparse, very bright, very light, punchy, aggressive, very swung, human, very narrow | I start I cannot stop myself Can I stop myself? |
| discipline_lead_ph_054 | lead | Fade Start | 0.854 | busy, very bright, very light, very dreamy, aggressive, swung, very narrow | Can I stop myself? |
| discipline_lead_ph_055 | lead | Fade Start | 1.728 | very bright, very light, very dreamy, very punchy, aggressive, swung, very narrow | I need you to discipline because |
| discipline_lead_ph_056 | lead | Fade Start | 2.267 | sparse, very bright, very light, aggressive, straight, very narrow | once I start I cannot stop myself |
| discipline_lead_ph_057 | lead | Fade Start | 0.559 | very sparse, very bright, very light, very dry, very punchy, aggressive, straight, very mechanical, very narrow | Once |
| discipline_lead_ph_058 | lead | Fade Start | 3.558 | sparse, very bright, very light, punchy, aggressive, very swung, very narrow | I start I cannot stop myself Can I stop myself? |
| discipline_lead_ph_059 | lead | Fade Start | 2.328 | sparse, very bright, very light, punchy, aggressive, straight, human, very narrow | Take all the swarms, I start, I cannot stop myself! |

## echoplex — Echoplex (124 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| bass | bass | 184 | l1 108, l2 50, l4 26 |
| bv | vocal | 26 | l1 22, ph 4 |
| ch-gtr | guitar | 82 | l1 48, l2 22, l4 12 |
| clap | perc | 57 | hit 57 |
| drone | drone | 58 | l1 34, l2 16, l4 8 |
| drums | drums | 155 | l1 88, l2 46, l4 21 |
| ld-voc | vocal | 113 | l1 49, l2 17, l4 7, ph 40 |
| main-riff | guitar | 198 | l1 116, l2 55, l4 27 |
| outgtr | guitar | 44 | l1 26, l2 12, l4 6 |
| outriff | guitar | 97 | l1 56, l2 27, l4 14 |
| outriff2 | guitar | 62 | l1 36, l2 17, l4 9 |
| perc | perc | 112 | l1 64, l2 29, l4 16, hit 3 |
| piano | keys | 93 | l1 54, l2 26, l4 13 |
| plucks | synth | 71 | l1 41, l2 20, l4 10 |
| strumout | guitar | 18 | l1 12, l2 4, l4 2 |

| sound | stem | section | bars | feel | transcript |
|---|---|---|---|---|---|
| echoplex_bv_ph_001 | bv | CH1 | 1.509 | sparse, very light, very dry, very aggressive, very swung, narrow | It's just a ghost of these walls |
| echoplex_bv_ph_002 | bv | CH1 | 0.444 | very sparse, very light, very dry, aggressive, straight, very mechanical, narrow | It's |
| echoplex_bv_ph_003 | bv | CH1 | 1.612 | very sparse, very light, dreamy, aggressive, swung, narrow | just a ghost of these walls |
| echoplex_bv_ph_004 | bv | V2 | 1.147 | very busy, dark, light, dreamy, aggressive, straight, wide | La la la la la la la la la |
| echoplex_ld_voc_ph_001 | ld-voc | V1 | 1.436 | sparse, bright, light, very dreamy, punchy, aggressive, straight, very narrow | Nice and high and far apart |
| echoplex_ld_voc_ph_002 | ld-voc | V1 | 1.064 | sparse, very bright, light, very dreamy, punchy, aggressive, very swung, very narrow | Just like they said |
| echoplex_ld_voc_ph_003 | ld-voc | V1 | 1.669 | bright, light, very dreamy, punchy, aggressive, straight, human, very narrow | I built this place with broken parts |
| echoplex_ld_voc_ph_004 | ld-voc | V1 | 1.41 | very bright, light, very dreamy, very punchy, aggressive, straight, very narrow | Just like they said |
| echoplex_ld_voc_ph_005 | ld-voc | V1 | 1.891 | bright, light, very dreamy, aggressive, very swung, very narrow | You chip away the old version of you |
| echoplex_ld_voc_ph_006 | ld-voc | V1 | 1.617 | bright, light, very dreamy, punchy, aggressive, very swung, human, very narrow | You'd be surprised at what you can do |
| echoplex_ld_voc_ph_007 | ld-voc | V1 | 1.266 | sparse, bright, light, very dreamy, punchy, aggressive, swung, mechanical, very narrow | I'm safe in here, irrelevant |
| echoplex_ld_voc_ph_008 | ld-voc | V1 | 0.873 | very bright, very dreamy, punchy, aggressive, straight, very narrow | Just like they said |
| echoplex_ld_voc_ph_009 | ld-voc | V1 | 2.191 | busy, bright, dreamy, aggressive, straight, very narrow | My voice just echoes off these walls |
| echoplex_ld_voc_ph_010 | ld-voc | CH1 | 0.734 | very sparse, dark, very dry, aggressive, straight, very mechanical, very narrow | My |
| echoplex_ld_voc_ph_011 | ld-voc | CH1 | 1.912 | sparse, bright, dry, aggressive, straight, very narrow | voice just echoes off these walls |
| echoplex_ld_voc_ph_012 | ld-voc | CH1 | 0.61 | very sparse, very dry, aggressive, straight, very mechanical, very narrow | You |
| echoplex_ld_voc_ph_013 | ld-voc | V2 | 1.374 | very sparse, light, dry, swung, very mechanical, very narrow | feel me breathe, I am watching you |
| echoplex_ld_voc_ph_014 | ld-voc | V2 | 0.372 | very sparse, very dry, aggressive, straight, very mechanical, very narrow | I |
| echoplex_ld_voc_ph_015 | ld-voc | V2 | 0.878 | very bright, light, very dreamy, punchy, aggressive, very swung, very narrow | see it all |
| echoplex_ld_voc_ph_016 | ld-voc | V2 | 1.643 | bright, light, very dreamy, aggressive, straight, very narrow | The many ways you can't get to me |
| echoplex_ld_voc_ph_017 | ld-voc | V2 | 0.527 | very sparse, bright, very light, very dry, aggressive, straight, very mechanical, very narrow | I |
| echoplex_ld_voc_ph_018 | ld-voc | V2 | 0.734 | sparse, very bright, light, dry, very swung, mechanical, very narrow | see them all |
| echoplex_ld_voc_ph_019 | ld-voc | V2 | 0.486 | very sparse, light, very dry, punchy, aggressive, straight, very mechanical, very narrow | I |
| echoplex_ld_voc_ph_020 | ld-voc | V2 | 1.509 | bright, light, very dreamy, punchy, aggressive, very swung, very narrow | see the hell you put yourself through |
| echoplex_ld_voc_ph_021 | ld-voc | V2 | 2.439 | sparse, bright, light, dry, aggressive, swung, mechanical, very narrow | All the things I could do if I wanted to |
| echoplex_ld_voc_ph_022 | ld-voc | V2 | 2.366 | bright, very dreamy, aggressive, straight, very narrow | My voice just echoes off these walls |
| echoplex_ld_voc_ph_023 | ld-voc | CH2 | 0.599 | very sparse, dark, very dry, aggressive, straight, very mechanical, very narrow | My |
| echoplex_ld_voc_ph_024 | ld-voc | CH2 | 1.891 | sparse, bright, dry, aggressive, straight, mechanical, very narrow | voice just echoes off these walls |
| echoplex_ld_voc_ph_025 | ld-voc | CH2 | 2.418 | dreamy, aggressive, straight, very narrow | I don't need anything at all |
| echoplex_ld_voc_ph_026 | ld-voc | CH2 | 2.366 | bright, very dreamy, aggressive, swung, very narrow | My voice just echoes off these walls |
| echoplex_ld_voc_ph_027 | ld-voc | CH2 | 0.599 | very sparse, very bright, very dry, punchy, very aggressive, straight, very mechanical, very narrow | Not |
| echoplex_ld_voc_ph_028 | ld-voc | Ch 3 gtr Double+Piano | 0.744 | very sparse, bright, very light, straight, very mechanical | just lonely, |
| echoplex_ld_voc_ph_029 | ld-voc | New Riff 1 | 0.703 | very sparse, bright, very light, straight, very mechanical | just lonely, |
| echoplex_ld_voc_ph_030 | ld-voc | Claps | 0.465 | busy, bright, very light, very dreamy, aggressive, straight, mechanical | slow |
| echoplex_ld_voc_ph_031 | ld-voc | Claps | 0.692 | busy, bright, very light, very dreamy, very swung | Hey, you'll |
| echoplex_ld_voc_ph_032 | ld-voc | drop | 1.715 | sparse, dreamy, aggressive, very swung, human, wide | never get to me in here |
| echoplex_ld_voc_ph_033 | ld-voc | drop | 1.116 | dreamy, straight, wide | You will never, |
| echoplex_ld_voc_ph_034 | ld-voc | drop | 0.403 | busy, very dreamy, aggressive, straight, human, wide | ever, |
| echoplex_ld_voc_ph_035 | ld-voc | drop | 0.77 | very busy, dreamy, aggressive, swung, wide | ever, ever |
| echoplex_ld_voc_ph_036 | ld-voc | drop | 1.54 | sparse, dry, aggressive, straight, human, wide | Get to me in here |
| echoplex_ld_voc_ph_037 | ld-voc | Drm out | 2.118 | sparse, dreamy, aggressive, very swung, wide | You will never, ever, ever |
| echoplex_ld_voc_ph_038 | ld-voc | Drm out | 0.475 | busy, bright, dreamy, aggressive, very swung, wide | To |
| echoplex_ld_voc_ph_039 | ld-voc | Drm out | 0.961 | sparse, dark, massive, dry, very swung, human, wide | me in here |
| echoplex_ld_voc_ph_040 | ld-voc | Drm out | 1.917 | busy, dark, very dreamy, aggressive, straight, wide | You will never, ever, ever |

## head-down — Head Down (122 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| bass | bass | 81 | l1 48, l2 24, l4 9 |
| bv | vocal | 16 | l1 6, l2 3, l4 1, ph 6 |
| chorus-gtr | guitar | 98 | l1 58, l2 28, l4 12 |
| crazy-synth | synth | 21 | l1 13, l2 6, l4 2 |
| drone | drone | 9 | l1 6, l2 3 |
| drums | drums | 209 | l1 120, l2 60, l4 29 |
| gtr-riff | guitar | 129 | l1 69, l2 40, l4 20 |
| lead-voc | vocal | 85 | l1 34, l2 14, l4 6, ph 31 |
| outro-synth | synth | 15 | l1 9, l2 4, l4 2 |
| piano | keys | 54 | l1 32, l2 16, l4 6 |
| riff-mutated | guitar | 113 | l1 63, l2 35, l4 15 |

| sound | stem | section | bars | feel | transcript |
|---|---|---|---|---|---|
| head_down_bv_ph_001 | bv | V2 | 0.844 | sparse, very bright, very light, very dry, aggressive, straight, human | you become but |
| head_down_bv_ph_002 | bv | V2 | 0.966 | sparse, very bright, light, very dry, punchy, aggressive, straight, mechanical | you didn't but you didn't think you |
| head_down_bv_ph_003 | bv | V2 | 0.976 | very sparse, bright, very light, very dry, aggressive, straight, very mechanical | would happen to you yourself |
| head_down_bv_ph_004 | bv | V2 | 0.447 | very sparse, bright, very light, very dry, aggressive, straight, very mechanical | this |
| head_down_bv_ph_005 | bv | Ch 2 | 0.834 | very sparse, bright, very light, dreamy, straight, mechanical, wide | is all in |
| head_down_bv_ph_006 | bv | Ch 2 | 1.901 | very sparse, very light, very dry, aggressive, straight, wide | and none of you |
| head_down_lead_voc_ph_001 | lead-voc | V1 | 0.58 | bright, very light, very dry, aggressive, straight, mechanical, very narrow | What you looking at? |
| head_down_lead_voc_ph_002 | lead-voc | V1 | 0.549 | very bright, light, dreamy, aggressive, very swung, very narrow | Head down! |
| head_down_lead_voc_ph_003 | lead-voc | V1 | 0.254 | very sparse, bright, very dry, very punchy, aggressive, straight, very mechanical, very narrow | I'm |
| head_down_lead_voc_ph_004 | lead-voc | V1 | 0.6 | very bright, light, dry, aggressive, straight, very narrow | too late for that! |
| head_down_lead_voc_ph_005 | lead-voc | V1 | 0.437 | very bright, very light, dry, aggressive, swung, very narrow | What you want? |
| head_down_lead_voc_ph_006 | lead-voc | V1 | 0.529 | sparse, very bright, light, very dreamy, aggressive, straight, very narrow | What you got? |
| head_down_lead_voc_ph_007 | lead-voc | V1 | 0.6 | sparse, bright, light, very dreamy, aggressive, very swung, mechanical, very narrow | Know your place! |
| head_down_lead_voc_ph_008 | lead-voc | V1 | 0.61 | sparse, bright, very light, aggressive, swung, very mechanical, very narrow | Don't ever forget! |
| head_down_lead_voc_ph_009 | lead-voc | Ch 1 | 1.566 | very sparse, punchy, straight, mechanical, narrow | And this is not my face |
| head_down_lead_voc_ph_010 | lead-voc | Ch 1 | 1.688 | busy, bright, very light, very dreamy | And this is not my life |
| head_down_lead_voc_ph_011 | lead-voc | Ch 1 | 2.064 | bright, very light, dreamy, straight | There is not a single thing here |
| head_down_lead_voc_ph_012 | lead-voc | Ch 1 | 1.128 | very dreamy, straight, human | I can't recognize |
| head_down_lead_voc_ph_013 | lead-voc | Ch 1 | 1.494 | bright, very light, very dreamy, swung | And this is all a dream |
| head_down_lead_voc_ph_014 | lead-voc | Ch 1 | 1.454 | very sparse, bright, very light, very dreamy, very swung, mechanical | None of you |
| head_down_lead_voc_ph_015 | lead-voc | Marker 15 | 0.62 | sparse, bright, very light, dry, punchy, very swung, human, narrow | give anything |
| head_down_lead_voc_ph_016 | lead-voc | Marker 15 | 0.335 | very bright, very light, very swung, mechanical | To |
| head_down_lead_voc_ph_017 | lead-voc | V2 | 0.386 | sparse, bright, light, dry, aggressive, straight, mechanical, very narrow | run from, |
| head_down_lead_voc_ph_018 | lead-voc | V2 | 0.498 | very bright, light, aggressive, straight, mechanical, very narrow | to become |
| head_down_lead_voc_ph_019 | lead-voc | V2 | 0.651 | sparse, bright, very light, very dry, aggressive, straight, very narrow | Think, |
| head_down_lead_voc_ph_020 | lead-voc | V2 | 0.488 | sparse, bright, very light, dreamy, very swung, mechanical, very narrow | how many years |
| head_down_lead_voc_ph_021 | lead-voc | V2 | 0.468 | sparse, bright, very light, very dry, aggressive, straight, mechanical, very narrow | will you stop? |
| head_down_lead_voc_ph_022 | lead-voc | V2 | 0.264 | very sparse, bright, light, aggressive, straight, very mechanical, very narrow | Play through! |
| head_down_lead_voc_ph_023 | lead-voc | Ch 2 | 1.413 | sparse, light, very dreamy, punchy, very swung, mechanical | And this is not my face |
| head_down_lead_voc_ph_024 | lead-voc | Ch 2 | 2.232 | sparse, bright, punchy, straight | And this is not my life |
| head_down_lead_voc_ph_025 | lead-voc | Ch 2 | 2.298 | sparse, bright, light, very swung | There is not a single thing here |
| head_down_lead_voc_ph_026 | lead-voc | Ch 2 | 1.22 | busy, very dreamy, swung | I can't recognize |
| head_down_lead_voc_ph_027 | lead-voc | Ch 2 | 1.566 | bright, very light, very dreamy, very swung | And this is all a dream |
| head_down_lead_voc_ph_028 | lead-voc | Ch 2 | 1.637 | very sparse, bright, very light, very dreamy, straight, mechanical | None of you are real |
| head_down_lead_voc_ph_029 | lead-voc | Ch 2 | 1.444 | sparse, bright, very light, very dreamy, straight | And I give everything |
| head_down_lead_voc_ph_030 | lead-voc | Ch 2 | 0.447 | very sparse, very light, dry, straight, very mechanical | And |
| head_down_lead_voc_ph_031 | lead-voc | Ch 2 | 0.808 | bright, very light, dry, straight, human | I give... |

## letting-you — Letting You (91 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| bass | bass | 38 | l1 23, l2 10, l4 5 |
| bv | vocal | 44 | l1 25, l2 10, l4 6, hit 3 |
| crankmel | synth | 16 | l1 8, l2 6, l4 2 |
| drone | drone | 50 | l1 29, l2 14, l4 7 |
| drums | drums | 152 | l1 87, l2 43, l4 22 |
| gtr2 | guitar | 80 | l1 48, l2 21, l4 11 |
| gtrs | guitar | 102 | l1 61, l2 27, l4 14 |
| lv | vocal | 104 | l1 44, l2 19, l4 10, ph 31 |
| outrosynth | synth | 20 | l1 12, l2 5, l4 3 |
| stabsynth | synth | 10 | l1 6, l2 3, l4 1 |

| sound | stem | section | bars | feel | transcript |
|---|---|---|---|---|---|
| letting_you_lv_ph_001 | lv | v1 | 0.303 | very sparse, very bright, light, dreamy, aggressive, straight, very mechanical, narrow | The bad |
| letting_you_lv_ph_002 | lv | vb1 | 0.402 | very sparse, very bright, light, aggressive, straight, very mechanical, narrow | thing is, |
| letting_you_lv_ph_003 | lv | ch1 | 0.546 | sparse, very bright, very light, dreamy, punchy, very aggressive, straight, mechanical, very narrow | we are letting you get away |
| letting_you_lv_ph_004 | lv | ch1 | 0.789 | sparse, very bright, very light, very dreamy, punchy, very aggressive, straight, mechanical, very narrow | And we are letting you get away |
| letting_you_lv_ph_005 | lv | ch1 | 0.819 | sparse, very bright, very light, very dreamy, very aggressive, straight, mechanical, very narrow | We are letting you get away |
| letting_you_lv_ph_006 | lv | ch1 | 0.827 | sparse, very bright, very light, dreamy, very punchy, very aggressive, swung, mechanical, very narrow | And we are letting you get away |
| letting_you_lv_ph_007 | lv | ch1 | 0.129 | very sparse, very bright, very light, very aggressive, straight, very mechanical, very narrow | And |
| letting_you_lv_ph_008 | lv | v2 | 0.682 | very sparse, very bright, light, very aggressive, very swung, very mechanical, narrow | we are letting you left to be |
| letting_you_lv_ph_009 | lv | v2 | 0.501 | very sparse, very bright, light, dreamy, very aggressive, straight, very mechanical, narrow | Not to really |
| letting_you_lv_ph_010 | lv | v2 | 1.081 | very sparse, very bright, light, very aggressive, straight, mechanical, narrow | To power and take some freedom |
| letting_you_lv_ph_011 | lv | v2 | 0.349 | sparse, very bright, light, very aggressive, very swung, very human, narrow | To |
| letting_you_lv_ph_012 | lv | vb2 | 0.516 | very sparse, very bright, light, dreamy, very aggressive, straight, very mechanical, narrow | take hold |
| letting_you_lv_ph_013 | lv | vb2 | 0.682 | very sparse, very bright, light, very aggressive, straight, very mechanical, narrow | The world is |
| letting_you_lv_ph_014 | lv | vb2 | 0.243 | very sparse, very bright, very light, very aggressive, straight, very mechanical, narrow | on |
| letting_you_lv_ph_015 | lv | vb2 | 0.387 | very sparse, very bright, light, dreamy, very aggressive, straight, very mechanical, narrow | To |
| letting_you_lv_ph_016 | lv | vb2 | 0.497 | very sparse, very bright, light, dreamy, very aggressive, straight, very mechanical, narrow | me so |
| letting_you_lv_ph_017 | lv | vb2 | 0.394 | very sparse, very bright, light, very aggressive, straight, very mechanical, narrow | We just, |
| letting_you_lv_ph_018 | lv | Ch2 | 0.622 | very sparse, very bright, very light, dreamy, punchy, very aggressive, very swung, very human, very narrow | we are letting you get away |
| letting_you_lv_ph_019 | lv | Ch2 | 0.493 | sparse, very bright, light, dreamy, very aggressive, very swung, human, very narrow | And |
| letting_you_lv_ph_020 | lv | Ch2 | 0.319 | sparse, very bright, very light, dry, very aggressive, straight, very narrow | we are letting |
| letting_you_lv_ph_021 | lv | V3 | 0.334 | very sparse, bright, very light, aggressive, straight, very mechanical, very narrow | with hate |
| letting_you_lv_ph_022 | lv | V3 | 1.191 | very bright, very light, very dreamy, aggressive, very swung, human, very narrow | Believe in your serenity |
| letting_you_lv_ph_023 | lv | V3 | 2.48 | sparse, very bright, very light, very aggressive, very swung, very narrow | Began to suffocate, for us is far too late, and we are letting you get away, |
| letting_you_lv_ph_024 | lv | Ch3 | 0.751 | very bright, very light, very dreamy, punchy, very aggressive, very swung, human, very narrow | we are letting you get away, |
| letting_you_lv_ph_025 | lv | Ch3 | 0.773 | sparse, very bright, very light, dreamy, very aggressive, very swung, mechanical, very narrow | and we are letting you get away, |
| letting_you_lv_ph_026 | lv | Ch3 | 0.751 | sparse, very bright, very light, very dreamy, very aggressive, swung, very narrow | and we are letting you get away, |
| letting_you_lv_ph_027 | lv | Ch3 | 0.853 | sparse, very bright, very light, punchy, very aggressive, very human, very narrow | and we are letting you get away, and we are letting you get away, |
| letting_you_lv_ph_028 | lv | Ch3 | 0.281 | sparse, very bright, light, very dreamy, very aggressive, straight, very mechanical, very narrow | and we are |
| letting_you_lv_ph_029 | lv | Ch3 | 0.364 | sparse, very bright, light, punchy, very aggressive, straight, mechanical, very narrow | letting you |
| letting_you_lv_ph_030 | lv | Ch3 | 0.576 | sparse, very bright, light, dreamy, punchy, very aggressive, straight, human, very narrow | get away, and we are letting you get away, and we are letting |
| letting_you_lv_ph_031 | lv | Ch3 | 0.319 | very sparse, bright, light, very dry, aggressive, straight, very mechanical, very narrow | you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are |

## lights-in-the-sky — Lights in the Sky (55 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| lights-amb | drone | 25 | l1 15, l2 7, l4 3 |
| flute | winds | 14 | l1 9, l2 4, l4 1 |
| piano | keys | 84 | l1 49, l2 24, l4 11 |
| voc | vocal | 44 | l1 8, l2 2, l4 1, ph 33 |

| sound | stem | section | bars | feel | transcript |
|---|---|---|---|---|---|
| lights_in_the_sky_voc_ph_001 | voc | Verse 1 | 0.568 | massive, dreamy, punchy, straight, very human | She's mostly gone |
| lights_in_the_sky_voc_ph_002 | voc | Verse 1 | 0.445 | massive, very dreamy, punchy, very swung, very human | Some other play |
| lights_in_the_sky_voc_ph_003 | voc | Verse 1 | 0.16 | very sparse, dark, very massive, very dry, aggressive, straight, very mechanical | The |
| lights_in_the_sky_voc_ph_004 | voc | Verse 1 | 0.11 | busy, dark, very dreamy, straight, very human, narrow | thing |
| lights_in_the_sky_voc_ph_005 | voc | Verse 1 | 0.321 | very sparse, massive, dry, very punchy, straight, very mechanical | coming true |
| lights_in_the_sky_voc_ph_006 | voc | Verse 1 | 0.17 | very sparse, dark, massive, very dry, aggressive, straight, very mechanical | The |
| lights_in_the_sky_voc_ph_007 | voc | Verse 1 | 0.655 | sparse, very dry, punchy, very swung, very human, narrow | justified thing |
| lights_in_the_sky_voc_ph_008 | voc | Verse 1 | 0.165 | sparse, very massive, very dry, punchy, aggressive, straight, narrow | I |
| lights_in_the_sky_voc_ph_009 | voc | Verse 1 | 0.348 | sparse, massive, very dry, swung, mechanical | used to do |
| lights_in_the_sky_voc_ph_010 | voc | Chorus 1 | 0.16 | dark, straight, very human, narrow | Ching, |
| lights_in_the_sky_voc_ph_011 | voc | Chorus 1 | 0.124 | dark, light, very dreamy, straight, very human, narrow | fall, |
| lights_in_the_sky_voc_ph_012 | voc | Chorus 1 | 0.252 | busy, dark, dry, swung, very human, narrow | I'm here |
| lights_in_the_sky_voc_ph_013 | voc | Chorus 1 | 0.506 | sparse, light, very dreamy, very punchy, very swung, mechanical, narrow | Side you, |
| lights_in_the_sky_voc_ph_014 | voc | Chorus 1 | 0.39 | sparse, narrow | it's in the sky |
| lights_in_the_sky_voc_ph_015 | voc | Chorus 1 | 0.763 | very sparse, massive, very dry, punchy, straight, mechanical, narrow | Staying right beside |
| lights_in_the_sky_voc_ph_016 | voc | Verse 2 | 0.243 | very sparse, very light, very dry, very punchy, aggressive, straight, very mechanical, narrow | I'm |
| lights_in_the_sky_voc_ph_017 | voc | Verse 2 | 0.348 | dark, dry, straight, very human, narrow | just a waste |
| lights_in_the_sky_voc_ph_018 | voc | Verse 2 | 0.266 | dark, massive, dry, punchy, very swung, human | and can't |
| lights_in_the_sky_voc_ph_019 | voc | Verse 2 | 0.128 | dark, massive, very dreamy, punchy, straight, very human | clear |
| lights_in_the_sky_voc_ph_020 | voc | Verse 2 | 0.348 | busy, massive, dry, straight, very human | Disappear |
| lights_in_the_sky_voc_ph_021 | voc | Verse 2 | 0.193 | very sparse, dark, massive, very dry, aggressive, straight, very mechanical | Leave |
| lights_in_the_sky_voc_ph_022 | voc | Chorus 2 | 0.275 | very sparse, dark, massive, dry, straight, very mechanical | you here |
| lights_in_the_sky_voc_ph_023 | voc | Chorus 2 | 0.165 | busy, very dreamy, straight, very human, narrow | Ching, |
| lights_in_the_sky_voc_ph_024 | voc | Chorus 2 | 0.202 | dark, massive, dry, straight, human | you drown |
| lights_in_the_sky_voc_ph_025 | voc | Chorus 2 | 0.307 | dark, light, very dreamy, very swung, narrow | Follow |
| lights_in_the_sky_voc_ph_026 | voc | Chorus 2 | 0.225 | sparse, dark, massive, dry, very swung, very mechanical | down |
| lights_in_the_sky_voc_ph_027 | voc | Chorus 2 | 0.49 | very sparse, dark, very light, very dreamy, punchy, very swung, mechanical, narrow | side you |
| lights_in_the_sky_voc_ph_028 | voc | Chorus 2 | 0.193 | very sparse, dark, very light, very dry, aggressive, straight, very mechanical | It's |
| lights_in_the_sky_voc_ph_029 | voc | Chorus 2 | 0.348 | dark, dry, straight, very human, narrow | in the sky |
| lights_in_the_sky_voc_ph_030 | voc | Chorus 2 | 0.578 | busy, dark, very dreamy, straight, very human | Waving goodbye |
| lights_in_the_sky_voc_ph_031 | voc | Chorus 2 | 0.27 | very sparse, massive, very dry, straight, very mechanical | And |
| lights_in_the_sky_voc_ph_032 | voc | Chorus 2 | 0.206 | very sparse, dry, straight, very mechanical, narrow | stay |
| lights_in_the_sky_voc_ph_033 | voc | End | 0.211 | very sparse, dark, very light, very dreamy, punchy, aggressive, very swung, very mechanical, narrow | you |

## the-four-of-us-are-dying — The Four of Us are Dying (83 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| bass | bass | 133 | l1 77, l2 38, l4 18 |
| drums | drums | 164 | l1 94, l2 47, l4 23 |
| gtr-drone | guitar | 87 | l1 50, l2 25, l4 12 |
| gtr | guitar | 42 | l1 26, l2 12, l4 4 |
| keys | keys | 84 | l1 46, l2 26, l4 12 |
| weirdgtr | guitar | 105 | l1 61, l2 30, l4 14 |
