---
title: install_sound_input(3) - Linux man page
source: "https://linux.die.net/man/3/install_sound_input"
---

# install_sound_input(3) - Linux man page

## Name

install_sound_input - Initialises the sound recorder module. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int install_sound_input(int digi, int midi);**

## Description

Initialises the sound recorder module. You must install the normal sound playback system before calling this routine. The two card parameters should use the same constants as install_sound(), including DIGI_NONE and MIDI_NONE to disable parts of the module, or DIGI_AUTODETECT and MIDI_AUTODETECT to guess the hardware.

## Return Value

This function returns zero on success, and any other value if the machine or driver doesn't support sound recording.

## See Also

***[install_sound](https://linux.die.net/man/3/install_sound)** (3)* , ***[start_sound_input](https://linux.die.net/man/3/start_sound_input)** (3)* , ***[midi_recorder](https://linux.die.net/man/3/midi_recorder)** (3)*

## Referenced By

**[digi_recorder](https://linux.die.net/man/3/digi_recorder)** (3), **[remove_sound_input](https://linux.die.net/man/3/remove_sound_input)** (3)