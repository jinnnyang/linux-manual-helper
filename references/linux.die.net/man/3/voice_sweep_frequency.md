---
title: voice_sweep_frequency(3) - Linux man page
source: "https://linux.die.net/man/3/voice_sweep_frequency"
---

# voice_sweep_frequency(3) - Linux man page

## Name

voice_sweep_frequency - Starts a frequency sweep for a voice. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void voice_sweep_frequency(int voice, int time, int endfreq);**

## Description

Starts a frequency sweep (glissando) from the current pitch to the specified ending pitch, lasting for time milliseconds.

## See Also

***[voice_set_frequency](https://linux.die.net/man/3/voice_set_frequency)** (3)*

## Referenced By

**[voice_stop_frequency_sweep](https://linux.die.net/man/3/voice_stop_frequency_sweep)** (3)