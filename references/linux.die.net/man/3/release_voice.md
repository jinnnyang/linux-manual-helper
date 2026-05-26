---
title: release_voice(3) - Linux man page
source: "https://linux.die.net/man/3/release_voice"
---

# release_voice(3) - Linux man page

## Name

release_voice - Releases a soundcard voice. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void release_voice(int voice);**

## Description

Releases a soundcard voice, indicating that you are no longer interested in manipulating it. The sound will continue to play, and any resources that it is using will automatically be freed when it finishes. This is essentially the same as deallocate_voice(), but it waits for the sound to stop playing before taking effect.

## See Also

***[allocate_voice](https://linux.die.net/man/3/allocate_voice)** (3)* , ***[deallocate_voice](https://linux.die.net/man/3/deallocate_voice)** (3)*

## Referenced By

**[voice_start](https://linux.die.net/man/3/voice_start)** (3), **[voice_stop](https://linux.die.net/man/3/voice_stop)** (3)