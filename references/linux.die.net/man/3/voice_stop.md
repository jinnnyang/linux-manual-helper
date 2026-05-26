---
title: voice_stop(3) - Linux man page
source: "https://linux.die.net/man/3/voice_stop"
---

# voice_stop(3) - Linux man page

## Name

voice_stop - Stops a voice. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void voice_stop(int voice);**

## Description

Stops a voice, storing the current position and state so that it may later be resumed by calling voice_start().

## See Also

***[voice_start](https://linux.die.net/man/3/voice_start)** (3)* , ***[deallocate_voice](https://linux.die.net/man/3/deallocate_voice)** (3)* , ***[release_voice](https://linux.die.net/man/3/release_voice)** (3)* , ***[exstream](https://linux.die.net/man/3/exstream)** (3)*