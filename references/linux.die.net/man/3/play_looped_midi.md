---
title: play_looped_midi(3) - Linux man page
source: "https://linux.die.net/man/3/play_looped_midi"
---

# play_looped_midi(3) - Linux man page

## Name

play_looped_midi - Starts playing a MIDI file with a user-defined loop position. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int play_looped_midi(MIDI *midi, int loop_start, int loop_end);**

## Description

Starts playing a MIDI file with a user-defined loop position. When the player reaches the loop end position or the end of the file (loop_end may be -1 to only loop at EOF), it will wind back to the loop start point. Both positions are specified in the same beat number format as the midi_pos variable.

## Return Value

The return value has the same meaning as that of play_midi(): non-zero if an error occurs, zero otherwise.

## See Also

***[play_midi](https://linux.die.net/man/3/play_midi)** (3)* , ***[midi_pos](https://linux.die.net/man/3/midi_pos)** (3)* , ***[midi_loop_start](https://linux.die.net/man/3/midi_loop_start)** (3)*