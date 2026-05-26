---
title: midi_out(3) - Linux man page
source: "https://linux.die.net/man/3/midi_out"
---

# midi_out(3) - Linux man page

## Name

midi_out - Streams a block of MIDI commands into the player. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void midi_out(unsigned char *data, int length);**

## Description

Streams a block of MIDI commands into the player in realtime, allowing you to trigger notes, jingles, etc, over the top of whatever MIDI file is currently playing.

## See Also

***[install_sound](https://linux.die.net/man/3/install_sound)** (3)* , ***[load_midi_patches](https://linux.die.net/man/3/load_midi_patches)** (3)* , ***[midi_recorder](https://linux.die.net/man/3/midi_recorder)** (3)*