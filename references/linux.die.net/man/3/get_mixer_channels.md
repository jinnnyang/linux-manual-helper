---
title: get_mixer_channels(3) - Linux man page
source: "https://linux.die.net/man/3/get_mixer_channels"
---

# get_mixer_channels(3) - Linux man page

## Name

get_mixer_channels - Returns the number of output channels. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int get_mixer_channels(void);**

## Description

Returns the number of output channels. 2 for stereo, 1 for mono, 0 if the mixer isn't active.

## See Also