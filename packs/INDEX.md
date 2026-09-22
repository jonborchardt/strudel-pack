# Pack index

One folder per song under `packs/`. Load a pack in Strudel with `samples('<url>/packs/<pack>/strudel.json', '<url>/packs/<pack>/')`
(the map, then the folder its files live in),
then play a clip by its `sound` name: `s("discipline_drums_l2_003")`, or a bank with an index: `s("discipline_drums_l2:2")`.
Banks: `<pack>_<stem>` (every clip of a stem), `<pack>_<stem>_<kind>`. Kinds: `l1`/`l2`/`l4` are 1/2/4-bar loops cut on the
song's bar grid (`bars` tells Strudel how long they are at the song tempo), `hit` is a detected burst with a little tail,
`ph` is a sung phrase with its `transcript`. `file` is relative to `packs/`. `index.json` has the same records as JSON.

| pack | title | bpm | clips | MB | sections |
|---|---|---|---|---|---|
| 1-000-000 | 1,000,000 | 136 | 1007 | 540 | Drum intro @2, Gtr Intro @6, a1 @14, a1b @22, A inst @30, b1 @38, a2 @52, Vx in @56, Bass @64, b2 @72, b3 @88, Outro @104, Outro Gtr @112, Bass @120, 8 Add @128, End @136 |
| 999-999 | 999,999 | 91 | 145 | 116 | top @3, insert 8 bars @11 |
| corona-radiata | Corona Radiata | 55 | 473 | 639 | Track 2 @4, rozz @28, 2.28 @38, Possible end @60, Print 2 Here @68 |
| demon-seed | Demon Seed | 132 | 758 | 573 | Start @3, Riff 1 @15, Hi tone @23, riff 2 @35, gtr Add @43, Mid @71, Back in @87, There is a seed @99, End @111 |
| discipline | Discipline | 122 | 1594 | 944 | intro @2, gtr @6, a1 @14, Chorus 1 @30, ReIntro @38, a2 @42, Chorus 2 @58, piano @66, Drm break @74, Piano in @82, Full vx @90, Music Back @98, Fade Start @122 |
| echoplex | Echoplex | 124 | 1370 | 779 | Intro @2, gtr Intro @6, V1 @10, CH1 @28, Re In @36, V2 @40, CH2 @52, Break @68, ch3 @76, Ch 3 gtr Double+Piano @84, New Riff 1 @92, Claps @100, Pluk Gtrs @108, More gtrs @116, drop @132, Drm out @140, End @148 |
| head-down | Head Down | 122 | 830 | 475 | Beat @2, Gtr @6, V1 @14, P1 @30, Ch 1 @38, Marker 15 @50, Drop @54, V2 @58, Ch 2 @74, Mid drop @90, Ch 3 @107, Outro @122, End @151 |
| letting-you | Letting You | 91 | 616 | 478 | Intro @2, Modular 1 @4, v1 @12, vb1 @16, ch1 @20, drop @28, Modular 2 @30, v2 @34, vb2 @38, Ch2 @42, M8 @50, V3 @54, Ch3 @58, Outro @66, end @89 |
| lights-in-the-sky | Lights in the Sky | 55 | 167 | 183 | Short Selection @1, Verse 1 @2, Chorus 1 @18, Verse 2 @26, Chorus 2 @42, End @50 |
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

| sound | stem | section | bars | transcript |
|---|---|---|---|---|
| 1_000_000_bv_ph_001 | bv | b1 | 0.431 | time |
| 1_000_000_bv_ph_002 | bv | b1 | 0.487 | for |
| 1_000_000_bv_ph_003 | bv | b2 | 1.23 | so to fall |
| 1_000_000_bv_ph_004 | bv | b2 | 2.085 | I don't feel anything at all |
| 1_000_000_bv_ph_005 | bv | b3 | 0.612 | to |
| 1_000_000_bv_ph_006 | bv | b3 | 0.521 | fall |
| 1_000_000_bv_ph_007 | bv | b3 | 0.487 | feel |
| 1_000_000_bv_ph_008 | bv | b3 | 0.748 | feel anything |
| 1_000_000_bv_ph_009 | bv | Outro | 0.884 | feel I |
| 1_000_000_bv_ph_010 | bv | Outro Gtr | 0.442 | don't |
| 1_000_000_bv_ph_011 | bv | Outro Gtr | 0.227 | feel |
| 1_000_000_bv_ph_012 | bv | Outro Gtr | 0.839 | anything |
| 1_000_000_bv_ph_013 | bv | Outro Gtr | 0.521 | I |
| 1_000_000_bv_ph_014 | bv | Bass | 0.68 | don't |
| 1_000_000_bv_ph_015 | bv | Bass | 0.544 | I don't |
| 1_000_000_bv_ph_016 | bv | Bass | 0.238 | feel |
| 1_000_000_bv_ph_017 | bv | Bass | 0.476 | anything |
| 1_000_000_lv_ph_001 | lv | a1 | 4.091 | Kind of hard, hard to see When you crawl, on your hands and your knees |
| 1_000_000_lv_ph_002 | lv | a1 | 2.063 | With your face, with your face In the trough, in the trough |
| 1_000_000_lv_ph_003 | lv | a1 | 2.074 | Wait your turn, wait your turn While they finish you off |
| 1_000_000_lv_ph_004 | lv | a1b | 3.185 | Don't know when it's done or how Should've found out, should've found out |
| 1_000_000_lv_ph_005 | lv | a1b | 2.754 | Should've happened by now Got these lines, on my face |
| 1_000_000_lv_ph_006 | lv | a1b | 2.573 | After all this time And I still haven't found my base |
| 1_000_000_lv_ph_007 | lv | A inst | 0.453 | I |
| 1_000_000_lv_ph_008 | lv | b1 | 2.153 | jump from every rooftop So |
| 1_000_000_lv_ph_009 | lv | b1 | 1.575 | high, so far to fall |
| 1_000_000_lv_ph_010 | lv | b1 | 0.714 | Feel |
| 1_000_000_lv_ph_011 | lv | b1 | 2.063 | a million miles away I |
| 1_000_000_lv_ph_012 | lv | b1 | 1.927 | don't feel anything at all |
| 1_000_000_lv_ph_013 | lv | a2 | 0.419 | I |
| 1_000_000_lv_ph_014 | lv | Vx in | 1.927 | wake up, I wake up On the floor, on the floor |
| 1_000_000_lv_ph_015 | lv | Vx in | 2.063 | Started up again Like a man was anymore |
| 1_000_000_lv_ph_016 | lv | Vx in | 2.119 | I don't know, I don't know If it does, if it does |
| 1_000_000_lv_ph_017 | lv | Vx in | 3.729 | This is really all that there ever was Put the gun in my mouth |
| 1_000_000_lv_ph_018 | lv | Bass | 1.655 | Close your eyes My fucking |
| 1_000_000_lv_ph_019 | lv | Bass | 0.771 | pretty patterns |
| 1_000_000_lv_ph_020 | lv | Bass | 0.918 | On the floor, |
| 1_000_000_lv_ph_021 | lv | Bass | 2.675 | that's enough But I still need my mama |
| 1_000_000_lv_ph_022 | lv | b2 | 2.425 | I jump from every rooftop So |
| 1_000_000_lv_ph_023 | lv | b2 | 1.666 | high, so far to fall |
| 1_000_000_lv_ph_024 | lv | b2 | 0.669 | Close |
| 1_000_000_lv_ph_025 | lv | b2 | 0.895 | away, need |
| 1_000_000_lv_ph_026 | lv | b2 | 1.422 | a help I |
| 1_000_000_lv_ph_027 | lv | b3 | 1.632 | jump from every rooftop |
| 1_000_000_lv_ph_028 | lv | b3 | 0.918 | So |
| 1_000_000_lv_ph_029 | lv | b3 | 2.233 | high, so far to fall I |
| 1_000_000_lv_ph_030 | lv | b3 | 2.301 | don't feel anything at all |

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
| lv | vocal | 132 | l1 47, l2 23, l4 9, ph 53 |
| pluck-synth | synth | 0 |  |
| strings | synth | 10 | l1 6, l2 3, l4 1 |
| tone | synth | 41 | l1 27, l2 12, l4 2 |

| sound | stem | section | bars | transcript |
|---|---|---|---|---|
| demon_seed_bv_ph_001 | bv | There is a seed | 0.748 | Keeps growin', |
| demon_seed_bv_ph_002 | bv | There is a seed | 0.572 | keeps growin' |
| demon_seed_lv_ph_001 | lv | Riff 1 | 0.323 | It keeps growing, |
| demon_seed_lv_ph_002 | lv | Riff 1 | 0.147 | I |
| demon_seed_lv_ph_003 | lv | Riff 1 | 0.484 | can feel it breathe |
| demon_seed_lv_ph_004 | lv | Riff 1 | 0.293 | I've |
| demon_seed_lv_ph_005 | lv | Riff 1 | 0.271 | been trying, |
| demon_seed_lv_ph_006 | lv | Riff 1 | 0.491 | it keeps growing |
| demon_seed_lv_ph_007 | lv | Hi tone | 0.337 | I can |
| demon_seed_lv_ph_008 | lv | Hi tone | 0.484 | feel it breathe |
| demon_seed_lv_ph_009 | lv | Hi tone | 0.601 | I've been trying, |
| demon_seed_lv_ph_010 | lv | Hi tone | 0.381 | keeps growing |
| demon_seed_lv_ph_011 | lv | Hi tone | 0.301 | I |
| demon_seed_lv_ph_012 | lv | Hi tone | 0.447 | can feel it breathe |
| demon_seed_lv_ph_013 | lv | Hi tone | 0.477 | I've been trying, |
| demon_seed_lv_ph_014 | lv | Hi tone | 0.301 | keep myself |
| demon_seed_lv_ph_015 | lv | Hi tone | 0.301 | It |
| demon_seed_lv_ph_016 | lv | Hi tone | 0.403 | keeps growing |
| demon_seed_lv_ph_017 | lv | Hi tone | 0.953 | and I can feel it breathe |
| demon_seed_lv_ph_018 | lv | Hi tone | 0.374 | I |
| demon_seed_lv_ph_019 | lv | Hi tone | 0.447 | have been trying |
| demon_seed_lv_ph_020 | lv | Hi tone | 0.425 | Joe |
| demon_seed_lv_ph_021 | lv | Hi tone | 0.293 | It |
| demon_seed_lv_ph_022 | lv | riff 2 | 0.418 | keeps growing |
| demon_seed_lv_ph_023 | lv | riff 2 | 1.148 | and I can feel it breathe |
| demon_seed_lv_ph_024 | lv | riff 2 | 0.22 | I've |
| demon_seed_lv_ph_025 | lv | riff 2 | 0.279 | been trying |
| demon_seed_lv_ph_026 | lv | gtr Add | 0.55 | reaching the point, |
| demon_seed_lv_ph_027 | lv | gtr Add | 0.865 | reaching the point, reaching |
| demon_seed_lv_ph_028 | lv | gtr Add | 0.396 | the point |
| demon_seed_lv_ph_029 | lv | gtr Add | 0.352 | reaching |
| demon_seed_lv_ph_030 | lv | gtr Add | 0.396 | the point |
| demon_seed_lv_ph_031 | lv | gtr Add | 0.301 | use |
| demon_seed_lv_ph_032 | lv | gtr Add | 0.293 | my fist, |
| demon_seed_lv_ph_033 | lv | gtr Add | 0.183 | draw, |
| demon_seed_lv_ph_034 | lv | gtr Add | 0.345 | use my phone, |
| demon_seed_lv_ph_035 | lv | gtr Add | 0.286 | use my |
| demon_seed_lv_ph_036 | lv | gtr Add | 0.073 | fist |
| demon_seed_lv_ph_037 | lv | gtr Add | 0.535 | everything I can |
| demon_seed_lv_ph_038 | lv | gtr Add | 0.293 | I |
| demon_seed_lv_ph_039 | lv | gtr Add | 0.433 | will use my voice, |
| demon_seed_lv_ph_040 | lv | gtr Add | 0.609 | I will use my fist |
| demon_seed_lv_ph_041 | lv | gtr Add | 0.308 | to |
| demon_seed_lv_ph_042 | lv | gtr Add | 0.249 | destroy |
| demon_seed_lv_ph_043 | lv | gtr Add | 0.785 | everything I can |
| demon_seed_lv_ph_044 | lv | gtr Add | 0.381 | 1, |
| demon_seed_lv_ph_045 | lv | Mid | 0.733 | 2, 3, 4, 5, 6 |
| demon_seed_lv_ph_046 | lv | Mid | 0.374 | 1, |
| demon_seed_lv_ph_047 | lv | Back in | 0.777 | 2, 3, 4, 5, 6 |
| demon_seed_lv_ph_048 | lv | Back in | 1.569 | there is a scene inside of me |
| demon_seed_lv_ph_049 | lv | There is a seed | 1.643 | there is a scene inside of me |
| demon_seed_lv_ph_050 | lv | There is a seed | 0.161 | there |
| demon_seed_lv_ph_051 | lv | There is a seed | 0.293 | is a scene, |
| demon_seed_lv_ph_052 | lv | There is a seed | 0.55 | there is a scene |
| demon_seed_lv_ph_053 | lv | There is a seed | 0.22 | inside |

## discipline — Discipline (122 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| bass | bass | 206 | l1 121, l2 58, l4 27 |
| bv | vocal | 142 | l1 68, l2 34, l4 16, ph 24 |
| drums | drums | 265 | l1 152, l2 76, l4 37 |
| lead | other | 145 | l1 69, l2 35, l4 12, hit 29 |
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

| sound | stem | section | bars | transcript |
|---|---|---|---|---|
| discipline_bv_ph_001 | bv | Music Back | 0.64 | I cannot stop myself |
| discipline_bv_ph_002 | bv | Music Back | 0.58 | do, |
| discipline_bv_ph_003 | bv | Music Back | 2.786 | once I start I cannot stop myself and |
| discipline_bv_ph_004 | bv | Music Back | 3.213 | do know, once I start I cannot stop myself. |
| discipline_bv_ph_005 | bv | Music Back | 0.62 | Do, |
| discipline_bv_ph_006 | bv | Music Back | 2.298 | once I start I cannot stop myself |
| discipline_bv_ph_007 | bv | Music Back | 0.651 | Do, |
| discipline_bv_ph_008 | bv | Music Back | 2.582 | no, once I start I cannot stop myself |
| discipline_bv_ph_009 | bv | Fade Start | 0.732 | Do, |
| discipline_bv_ph_010 | bv | Fade Start | 2.074 | once I start I cannot stop myself |
| discipline_bv_ph_011 | bv | Fade Start | 1.393 | Do, no, |
| discipline_bv_ph_012 | bv | Fade Start | 2.074 | once I start I cannot stop myself |
| discipline_bv_ph_013 | bv | Fade Start | 0.559 | Do, |
| discipline_bv_ph_014 | bv | Fade Start | 2.145 | once I start I cannot stop myself |
| discipline_bv_ph_015 | bv | Fade Start | 0.59 | Do, |
| discipline_bv_ph_016 | bv | Fade Start | 0.275 | no, |
| discipline_bv_ph_017 | bv | Fade Start | 1.962 | once I start I cannot stop myself |
| discipline_bv_ph_018 | bv | Fade Start | 0.437 | Do, |
| discipline_bv_ph_019 | bv | Fade Start | 1.861 | once I start I cannot stop myself |
| discipline_bv_ph_020 | bv | Fade Start | 0.681 | and |
| discipline_bv_ph_021 | bv | Fade Start | 3.741 | do no once I start I cannot stop myself and |
| discipline_bv_ph_022 | bv | Fade Start | 0.874 | do once |
| discipline_bv_ph_023 | bv | Fade Start | 1.911 | I start I cannot stop myself |
| discipline_bv_ph_024 | bv | Fade Start | 3.528 | and do no once I start I cannot stop myself |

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

| sound | stem | section | bars | transcript |
|---|---|---|---|---|
| echoplex_bv_ph_001 | bv | CH1 | 1.509 | It's just a ghost of these walls |
| echoplex_bv_ph_002 | bv | CH1 | 0.444 | It's |
| echoplex_bv_ph_003 | bv | CH1 | 1.612 | just a ghost of these walls |
| echoplex_bv_ph_004 | bv | V2 | 1.147 | La la la la la la la la la |
| echoplex_ld_voc_ph_001 | ld-voc | V1 | 1.436 | Nice and high and far apart |
| echoplex_ld_voc_ph_002 | ld-voc | V1 | 1.064 | Just like they said |
| echoplex_ld_voc_ph_003 | ld-voc | V1 | 1.669 | I built this place with broken parts |
| echoplex_ld_voc_ph_004 | ld-voc | V1 | 1.41 | Just like they said |
| echoplex_ld_voc_ph_005 | ld-voc | V1 | 1.891 | You chip away the old version of you |
| echoplex_ld_voc_ph_006 | ld-voc | V1 | 1.617 | You'd be surprised at what you can do |
| echoplex_ld_voc_ph_007 | ld-voc | V1 | 1.266 | I'm safe in here, irrelevant |
| echoplex_ld_voc_ph_008 | ld-voc | V1 | 0.873 | Just like they said |
| echoplex_ld_voc_ph_009 | ld-voc | V1 | 2.191 | My voice just echoes off these walls |
| echoplex_ld_voc_ph_010 | ld-voc | CH1 | 0.734 | My |
| echoplex_ld_voc_ph_011 | ld-voc | CH1 | 1.912 | voice just echoes off these walls |
| echoplex_ld_voc_ph_012 | ld-voc | CH1 | 0.61 | You |
| echoplex_ld_voc_ph_013 | ld-voc | V2 | 1.374 | feel me breathe, I am watching you |
| echoplex_ld_voc_ph_014 | ld-voc | V2 | 0.372 | I |
| echoplex_ld_voc_ph_015 | ld-voc | V2 | 0.878 | see it all |
| echoplex_ld_voc_ph_016 | ld-voc | V2 | 1.643 | The many ways you can't get to me |
| echoplex_ld_voc_ph_017 | ld-voc | V2 | 0.527 | I |
| echoplex_ld_voc_ph_018 | ld-voc | V2 | 0.734 | see them all |
| echoplex_ld_voc_ph_019 | ld-voc | V2 | 0.486 | I |
| echoplex_ld_voc_ph_020 | ld-voc | V2 | 1.509 | see the hell you put yourself through |
| echoplex_ld_voc_ph_021 | ld-voc | V2 | 2.439 | All the things I could do if I wanted to |
| echoplex_ld_voc_ph_022 | ld-voc | V2 | 2.366 | My voice just echoes off these walls |
| echoplex_ld_voc_ph_023 | ld-voc | CH2 | 0.599 | My |
| echoplex_ld_voc_ph_024 | ld-voc | CH2 | 1.891 | voice just echoes off these walls |
| echoplex_ld_voc_ph_025 | ld-voc | CH2 | 2.418 | I don't need anything at all |
| echoplex_ld_voc_ph_026 | ld-voc | CH2 | 2.366 | My voice just echoes off these walls |
| echoplex_ld_voc_ph_027 | ld-voc | CH2 | 0.599 | Not |
| echoplex_ld_voc_ph_028 | ld-voc | Ch 3 gtr Double+Piano | 0.744 | just lonely, |
| echoplex_ld_voc_ph_029 | ld-voc | New Riff 1 | 0.703 | just lonely, |
| echoplex_ld_voc_ph_030 | ld-voc | Claps | 0.465 | slow |
| echoplex_ld_voc_ph_031 | ld-voc | Claps | 0.692 | Hey, you'll |
| echoplex_ld_voc_ph_032 | ld-voc | drop | 1.715 | never get to me in here |
| echoplex_ld_voc_ph_033 | ld-voc | drop | 1.116 | You will never, |
| echoplex_ld_voc_ph_034 | ld-voc | drop | 0.403 | ever, |
| echoplex_ld_voc_ph_035 | ld-voc | drop | 0.77 | ever, ever |
| echoplex_ld_voc_ph_036 | ld-voc | drop | 1.54 | Get to me in here |
| echoplex_ld_voc_ph_037 | ld-voc | Drm out | 2.118 | You will never, ever, ever |
| echoplex_ld_voc_ph_038 | ld-voc | Drm out | 0.475 | To |
| echoplex_ld_voc_ph_039 | ld-voc | Drm out | 0.961 | me in here |
| echoplex_ld_voc_ph_040 | ld-voc | Drm out | 1.917 | You will never, ever, ever |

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

| sound | stem | section | bars | transcript |
|---|---|---|---|---|
| head_down_bv_ph_001 | bv | V2 | 0.844 | you become but |
| head_down_bv_ph_002 | bv | V2 | 0.966 | you didn't but you didn't think you |
| head_down_bv_ph_003 | bv | V2 | 0.976 | would happen to you yourself |
| head_down_bv_ph_004 | bv | V2 | 0.447 | this |
| head_down_bv_ph_005 | bv | Ch 2 | 0.834 | is all in |
| head_down_bv_ph_006 | bv | Ch 2 | 1.901 | and none of you |
| head_down_lead_voc_ph_001 | lead-voc | V1 | 0.58 | What you looking at? |
| head_down_lead_voc_ph_002 | lead-voc | V1 | 0.549 | Head down! |
| head_down_lead_voc_ph_003 | lead-voc | V1 | 0.254 | I'm |
| head_down_lead_voc_ph_004 | lead-voc | V1 | 0.6 | too late for that! |
| head_down_lead_voc_ph_005 | lead-voc | V1 | 0.437 | What you want? |
| head_down_lead_voc_ph_006 | lead-voc | V1 | 0.529 | What you got? |
| head_down_lead_voc_ph_007 | lead-voc | V1 | 0.6 | Know your place! |
| head_down_lead_voc_ph_008 | lead-voc | V1 | 0.61 | Don't ever forget! |
| head_down_lead_voc_ph_009 | lead-voc | Ch 1 | 1.566 | And this is not my face |
| head_down_lead_voc_ph_010 | lead-voc | Ch 1 | 1.688 | And this is not my life |
| head_down_lead_voc_ph_011 | lead-voc | Ch 1 | 2.064 | There is not a single thing here |
| head_down_lead_voc_ph_012 | lead-voc | Ch 1 | 1.128 | I can't recognize |
| head_down_lead_voc_ph_013 | lead-voc | Ch 1 | 1.494 | And this is all a dream |
| head_down_lead_voc_ph_014 | lead-voc | Ch 1 | 1.454 | None of you |
| head_down_lead_voc_ph_015 | lead-voc | Marker 15 | 0.62 | give anything |
| head_down_lead_voc_ph_016 | lead-voc | Marker 15 | 0.335 | To |
| head_down_lead_voc_ph_017 | lead-voc | V2 | 0.386 | run from, |
| head_down_lead_voc_ph_018 | lead-voc | V2 | 0.498 | to become |
| head_down_lead_voc_ph_019 | lead-voc | V2 | 0.651 | Think, |
| head_down_lead_voc_ph_020 | lead-voc | V2 | 0.488 | how many years |
| head_down_lead_voc_ph_021 | lead-voc | V2 | 0.468 | will you stop? |
| head_down_lead_voc_ph_022 | lead-voc | V2 | 0.264 | Play through! |
| head_down_lead_voc_ph_023 | lead-voc | Ch 2 | 1.413 | And this is not my face |
| head_down_lead_voc_ph_024 | lead-voc | Ch 2 | 2.232 | And this is not my life |
| head_down_lead_voc_ph_025 | lead-voc | Ch 2 | 2.298 | There is not a single thing here |
| head_down_lead_voc_ph_026 | lead-voc | Ch 2 | 1.22 | I can't recognize |
| head_down_lead_voc_ph_027 | lead-voc | Ch 2 | 1.566 | And this is all a dream |
| head_down_lead_voc_ph_028 | lead-voc | Ch 2 | 1.637 | None of you are real |
| head_down_lead_voc_ph_029 | lead-voc | Ch 2 | 1.444 | And I give everything |
| head_down_lead_voc_ph_030 | lead-voc | Ch 2 | 0.447 | And |
| head_down_lead_voc_ph_031 | lead-voc | Ch 2 | 0.808 | I give... |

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

| sound | stem | section | bars | transcript |
|---|---|---|---|---|
| letting_you_lv_ph_001 | lv | v1 | 0.303 | The bad |
| letting_you_lv_ph_002 | lv | vb1 | 0.402 | thing is, |
| letting_you_lv_ph_003 | lv | ch1 | 0.546 | we are letting you get away |
| letting_you_lv_ph_004 | lv | ch1 | 0.789 | And we are letting you get away |
| letting_you_lv_ph_005 | lv | ch1 | 0.819 | We are letting you get away |
| letting_you_lv_ph_006 | lv | ch1 | 0.827 | And we are letting you get away |
| letting_you_lv_ph_007 | lv | ch1 | 0.129 | And |
| letting_you_lv_ph_008 | lv | v2 | 0.682 | we are letting you left to be |
| letting_you_lv_ph_009 | lv | v2 | 0.501 | Not to really |
| letting_you_lv_ph_010 | lv | v2 | 1.081 | To power and take some freedom |
| letting_you_lv_ph_011 | lv | v2 | 0.349 | To |
| letting_you_lv_ph_012 | lv | vb2 | 0.516 | take hold |
| letting_you_lv_ph_013 | lv | vb2 | 0.682 | The world is |
| letting_you_lv_ph_014 | lv | vb2 | 0.243 | on |
| letting_you_lv_ph_015 | lv | vb2 | 0.387 | To |
| letting_you_lv_ph_016 | lv | vb2 | 0.497 | me so |
| letting_you_lv_ph_017 | lv | vb2 | 0.394 | We just, |
| letting_you_lv_ph_018 | lv | Ch2 | 0.622 | we are letting you get away |
| letting_you_lv_ph_019 | lv | Ch2 | 0.493 | And |
| letting_you_lv_ph_020 | lv | Ch2 | 0.319 | we are letting |
| letting_you_lv_ph_021 | lv | V3 | 0.334 | with hate |
| letting_you_lv_ph_022 | lv | V3 | 1.191 | Believe in your serenity |
| letting_you_lv_ph_023 | lv | V3 | 2.48 | Began to suffocate, for us is far too late, and we are letting you get away, |
| letting_you_lv_ph_024 | lv | Ch3 | 0.751 | we are letting you get away, |
| letting_you_lv_ph_025 | lv | Ch3 | 0.773 | and we are letting you get away, |
| letting_you_lv_ph_026 | lv | Ch3 | 0.751 | and we are letting you get away, |
| letting_you_lv_ph_027 | lv | Ch3 | 0.853 | and we are letting you get away, and we are letting you get away, |
| letting_you_lv_ph_028 | lv | Ch3 | 0.281 | and we are |
| letting_you_lv_ph_029 | lv | Ch3 | 0.364 | letting you |
| letting_you_lv_ph_030 | lv | Ch3 | 0.576 | get away, and we are letting you get away, and we are letting |
| letting_you_lv_ph_031 | lv | Ch3 | 0.319 | you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are letting you get away, and we are |

## lights-in-the-sky — Lights in the Sky (55 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| lights-amb | drone | 25 | l1 15, l2 7, l4 3 |
| flute | other | 15 | l1 9, l2 4, l4 1, hit 1 |
| piano | keys | 84 | l1 49, l2 24, l4 11 |
| voc | vocal | 43 | l1 8, l2 2, l4 1, ph 32 |

| sound | stem | section | bars | transcript |
|---|---|---|---|---|
| lights_in_the_sky_voc_ph_001 | voc | Verse 1 | 0.568 | She's mostly gone |
| lights_in_the_sky_voc_ph_002 | voc | Verse 1 | 0.445 | Some other play |
| lights_in_the_sky_voc_ph_003 | voc | Verse 1 | 0.16 | The |
| lights_in_the_sky_voc_ph_004 | voc | Verse 1 | 0.11 | thing |
| lights_in_the_sky_voc_ph_005 | voc | Verse 1 | 0.321 | coming true |
| lights_in_the_sky_voc_ph_006 | voc | Verse 1 | 0.17 | The |
| lights_in_the_sky_voc_ph_007 | voc | Verse 1 | 0.655 | justified thing |
| lights_in_the_sky_voc_ph_008 | voc | Verse 1 | 0.165 | I |
| lights_in_the_sky_voc_ph_009 | voc | Verse 1 | 0.348 | used to do |
| lights_in_the_sky_voc_ph_010 | voc | Chorus 1 | 0.16 | Ching, |
| lights_in_the_sky_voc_ph_011 | voc | Chorus 1 | 0.124 | fall, |
| lights_in_the_sky_voc_ph_012 | voc | Chorus 1 | 0.252 | I'm here |
| lights_in_the_sky_voc_ph_013 | voc | Chorus 1 | 0.506 | Side you, |
| lights_in_the_sky_voc_ph_014 | voc | Chorus 1 | 0.39 | it's in the sky |
| lights_in_the_sky_voc_ph_015 | voc | Chorus 1 | 0.763 | Staying right beside |
| lights_in_the_sky_voc_ph_016 | voc | Verse 2 | 0.243 | I'm |
| lights_in_the_sky_voc_ph_017 | voc | Verse 2 | 0.348 | just a waste |
| lights_in_the_sky_voc_ph_018 | voc | Verse 2 | 0.266 | and can't |
| lights_in_the_sky_voc_ph_019 | voc | Verse 2 | 0.128 | clear |
| lights_in_the_sky_voc_ph_020 | voc | Verse 2 | 0.348 | Disappear |
| lights_in_the_sky_voc_ph_021 | voc | Verse 2 | 0.193 | Leave |
| lights_in_the_sky_voc_ph_022 | voc | Chorus 2 | 0.275 | you here |
| lights_in_the_sky_voc_ph_023 | voc | Chorus 2 | 0.165 | Ching, |
| lights_in_the_sky_voc_ph_024 | voc | Chorus 2 | 0.202 | you drown |
| lights_in_the_sky_voc_ph_025 | voc | Chorus 2 | 0.426 | Fall down |
| lights_in_the_sky_voc_ph_026 | voc | Chorus 2 | 0.28 | Side |
| lights_in_the_sky_voc_ph_027 | voc | Chorus 2 | 0.248 | you, |
| lights_in_the_sky_voc_ph_028 | voc | Chorus 2 | 0.417 | it's in the sky |
| lights_in_the_sky_voc_ph_029 | voc | Chorus 2 | 0.578 | Waving goodbye |
| lights_in_the_sky_voc_ph_030 | voc | Chorus 2 | 0.206 | And |
| lights_in_the_sky_voc_ph_031 | voc | Chorus 2 | 0.206 | stay |
| lights_in_the_sky_voc_ph_032 | voc | End | 0.215 | you |

## the-four-of-us-are-dying — The Four of Us are Dying (83 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| bass | bass | 133 | l1 77, l2 38, l4 18 |
| drums | drums | 164 | l1 94, l2 47, l4 23 |
| gtr-drone | guitar | 87 | l1 50, l2 25, l4 12 |
| gtr | guitar | 42 | l1 26, l2 12, l4 4 |
| keys | keys | 84 | l1 46, l2 26, l4 12 |
| weirdgtr | guitar | 105 | l1 61, l2 30, l4 14 |
