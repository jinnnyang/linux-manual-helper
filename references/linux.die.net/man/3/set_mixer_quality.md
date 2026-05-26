---
title: set_mixer_quality(3) - Linux man page
source: "https://linux.die.net/man/3/set_mixer_quality"
---

# set_mixer_quality(3) - Linux man page

## Name

set_mixer_quality - Sets the resampling quality of the mixer. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void set_mixer_quality(int quality);**

## Description

Sets the resampling quality of the mixer. Valid values are the same as the 'quality' config variable. Please read chapter "Standard config variables" for details. You can call this function at any point in your program, even before allegro_init().

## See Also

***[get_mixer_quality](https://linux.die.net/man/3/get_mixer_quality)** (3)*

## Referenced By

**[install_sound](https://linux.die.net/man/3/install_sound)** (3)