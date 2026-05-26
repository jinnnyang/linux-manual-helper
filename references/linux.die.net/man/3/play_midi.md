---
title: play_midi(3) - Linux man page
source: "https://linux.die.net/man/3/play_midi"
---

# play_midi(3) - Linux man page

## Name

play_midi - Starts playing the specified MIDI file. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int play_midi(MIDI *midi, int loop);**

## Description

Starts playing the specified MIDI file, first stopping whatever music was previously playing. If the loop flag is set to non-zero, the data will be repeated until replaced with something else, otherwise it will stop at the end of the file. Passing a NULL pointer will stop whatever music is currently playing.

## Return Value

Returns non-zero if an error occurs (this may happen if a patch-caching wavetable driver is unable to load the required samples, or at least it might in the future when somebody writes some patch-caching wavetable drivers :-)

## See Also

***[install_sound](https://linux.die.net/man/3/install_sound)** (3)* , ***[load_midi](https://linux.die.net/man/3/load_midi)** (3)* , ***[play_looped_midi](https://linux.die.net/man/3/play_looped_midi)** (3)* , ***[stop_midi](https://linux.die.net/man/3/stop_midi)** (3)* , ***[midi_pause](https://linux.die.net/man/3/midi_pause)** (3)* , ***[midi_seek](https://linux.die.net/man/3/midi_seek)** (3)* , ***[midi_pos](https://linux.die.net/man/3/midi_pos)** (3)* , ***[midi_time](https://linux.die.net/man/3/midi_time)** (3)* , ***[midi_msg_callback](https://linux.die.net/man/3/midi_msg_callback)** (3)* , ***[exmidi](https://linux.die.net/man/3/exmidi)** (3)*