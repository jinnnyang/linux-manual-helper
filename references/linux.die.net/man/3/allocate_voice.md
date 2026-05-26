---
title: allocate_voice(3) - Linux man page
source: "https://linux.die.net/man/3/allocate_voice"
---

# allocate_voice(3) - Linux man page

## Name

allocate_voice - Allocates a soundcard voice for a sample. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int allocate_voice(const SAMPLE *spl);**

## Description

Allocates a soundcard voice and prepares it for playing the specified sample, setting up sensible default parameters (maximum volume, centre pan, no change of pitch, no looping). When you are finished with the voice you must free it by calling deallocate_voice() or release_voice(). Allegro can manage up to 256 simultaneous voices, but that limit may be lower due to hardware reasons.

## Return Value

Returns the voice number, or -1 if no voices are available.

## See Also

***[deallocate_voice](https://linux.die.net/man/3/deallocate_voice)** (3)* , ***[reallocate_voice](https://linux.die.net/man/3/reallocate_voice)** (3)* , ***[release_voice](https://linux.die.net/man/3/release_voice)** (3)* , ***[load_sample](https://linux.die.net/man/3/load_sample)** (3)*

## Referenced By

**[voice_check](https://linux.die.net/man/3/voice_check)** (3), **[voice_start](https://linux.die.net/man/3/voice_start)** (3)