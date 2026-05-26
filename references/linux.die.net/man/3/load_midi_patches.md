---
title: load_midi_patches(3) - Linux man page
source: "https://linux.die.net/man/3/load_midi_patches"
---

# load_midi_patches(3) - Linux man page

## Name

load_midi_patches - Forces the MIDI driver to load a set of patches. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int load_midi_patches();**

## Description

Forces the MIDI driver to load the entire set of patches ready for use. You will not normally need to call this, because Allegro automatically loads whatever data is required for the current MIDI file, but you must call it before sending any program change messages via the midi_out() command.

## Return Value

Returns non-zero if an error occurred.

## See Also

***[install_sound](https://linux.die.net/man/3/install_sound)** (3)* , ***[midi_out](https://linux.die.net/man/3/midi_out)** (3)*