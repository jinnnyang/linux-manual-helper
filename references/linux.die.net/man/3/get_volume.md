---
title: get_volume(3) - Linux man page
source: "https://linux.die.net/man/3/get_volume"
---

# get_volume(3) - Linux man page

## Name

get_volume - Retrieves the global sound output volume. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void get_volume(int *digi_volume, int *midi_volume);**

## Description

Retrieves the global sound output volume, both for digital samples and MIDI playback, as integers from 0 to 255. Parameters digi_volume and midi_volume must be valid pointers to int, or NULL if not interested in specific value.

## See Also

***[set_volume](https://linux.die.net/man/3/set_volume)** (3)* , ***[get_hardware_volume](https://linux.die.net/man/3/get_hardware_volume)** (3)*