# Pack index

One folder per song under `packs/`. Load a pack in Strudel with `samples('<url of packs>/<pack>/strudel.json')`,
then play a clip by its `sound` name: `s("discipline_drums_l2_003")`, or a bank with an index: `s("discipline_drums_l2:2")`.
Banks: `<pack>_<stem>` (every clip of a stem), `<pack>_<stem>_<kind>`. Kinds: `l1`/`l2`/`l4` are 1/2/4-bar loops cut on the
song's bar grid (`bars` tells Strudel how long they are at the song tempo), `hit` is a detected burst with a little tail,
`ph` is a sung phrase with its `transcript`. `file` is relative to `packs/`. `index.json` has the same records as JSON.

| pack | title | bpm | clips | MB | sections |
|---|---|---|---|---|---|
| discipline | Discipline | 122 | 1586 | 935 | intro @2, gtr @6, a1 @14, Chorus 1 @30, ReIntro @38, a2 @42, Chorus 2 @58, piano @66, Drm break @74, Piano in @82, Full vx @90, Music Back @98, Fade Start @122 |

## discipline — Discipline (122 bpm)

| stem | role | clips | kinds |
|---|---|---|---|
| bass | bass | 206 | l1 121, l2 58, l4 27 |
| bv | vocal | 141 | l1 68, l2 34, l4 16, ph 23 |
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
| woo-voc | vocal | 36 | l1 24, l2 9, l4 3 |
| xpander | synth | 45 | l1 26, l2 13, l4 6 |

| sound | stem | section | bars | transcript |
|---|---|---|---|---|
| discipline_bv_ph_001 | bv | Music Back | 0.579 | myself |
| discipline_bv_ph_002 | bv | Music Back | 1.352 | do once |
| discipline_bv_ph_003 | bv | Music Back | 1.891 | I start I cannot stop myself |
| discipline_bv_ph_004 | bv | Music Back | 4.158 | do no once I start I cannot stop myself do |
| discipline_bv_ph_005 | bv | Music Back | 0.813 | once |
| discipline_bv_ph_006 | bv | Music Back | 1.932 | I start I cannot stop myself |
| discipline_bv_ph_007 | bv | Music Back | 3.64 | do no once I start I cannot stop myself |
| discipline_bv_ph_008 | bv | Fade Start | 0.58 | do |
| discipline_bv_ph_009 | bv | Fade Start | 0.864 | once |
| discipline_bv_ph_010 | bv | Fade Start | 2.206 | I start I cannot stop myself and |
| discipline_bv_ph_011 | bv | Fade Start | 3.396 | you know, once I start I cannot stop myself |
| discipline_bv_ph_012 | bv | Fade Start | 0.773 | and you know, |
| discipline_bv_ph_013 | bv | Fade Start | 2.369 | once I start I cannot stop myself and |
| discipline_bv_ph_014 | bv | Fade Start | 3.619 | you know, once I start I cannot stop myself and |
| discipline_bv_ph_015 | bv | Fade Start | 0.457 | you know, |
| discipline_bv_ph_016 | bv | Fade Start | 2.155 | once I start I cannot stop myself and you know, once I start I cannot stop myself and you |
| discipline_bv_ph_017 | bv | Fade Start | 0.102 | know, once I start I cannot stop myself and you know, once I start I cannot stop myself and you know, once I start I cannot stop myself and you know, once I start I cannot stop myself and you know, once I start I cannot stop myself and you know, once I start I cannot stop myself and you know, once I start I cannot stop myself and you know, once I start I cannot stop myself and you know, once I start I cannot stop myself and you know, once I start I cannot stop myself and you know, once I start I cannot stop myself and you know, once I start I cannot stop myself and you know, once I start I cannot stop myself and you know, once I start I cannot stop myself and you know, once I start |
| discipline_bv_ph_018 | bv | Fade Start | 3.446 | Do, no, once I start I cannot stop myself. |
| discipline_bv_ph_019 | bv | Fade Start | 0.386 | Do, |
| discipline_bv_ph_020 | bv | Fade Start | 2.145 | once I start I cannot stop myself. |
| discipline_bv_ph_021 | bv | Fade Start | 0.427 | Do, |
| discipline_bv_ph_022 | bv | Fade Start | 0.264 | no, |
| discipline_bv_ph_023 | bv | Fade Start | 2.064 | once I start I cannot stop myself. |
