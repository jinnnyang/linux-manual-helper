---
title: midi_pos(3) - Linux man page
source: "https://linux.die.net/man/3/midi_pos"
---

# midi_pos(3) - Linux man page

## Name

midi_pos - Stores the current position in the MIDI file. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**extern volatile long midi_pos;**

## Description

Stores the current position (beat number) in the MIDI file, or contains a negative number if no music is currently playing. Useful for synchronising animations with the music, and for checking whether a MIDI file has finished playing.

## See Also

***[play_midi](https://linux.die.net/man/3/play_midi)** (3)* , ***[midi_msg_callback](https://linux.die.net/man/3/midi_msg_callback)** (3)* , ***[exmidi](https://linux.die.net/man/3/exmidi)** (3)*

## Referenced By

**[get_midi_length](https://linux.die.net/man/3/get_midi_length)** (3), **[midi_seek](https://linux.die.net/man/3/midi_seek)** (3), **[midi_time](https://linux.die.net/man/3/midi_time)** (3), **[play_looped_midi](https://linux.die.net/man/3/play_looped_midi)** (3)