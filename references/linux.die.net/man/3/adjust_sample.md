---
title: adjust_sample(3) - Linux man page
source: "https://linux.die.net/man/3/adjust_sample"
---

# adjust_sample(3) - Linux man page

## Name

adjust_sample - Alters the parameters of a sample while it is playing. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void adjust_sample(const SAMPLE *spl, int vol, int pan, int freq, int loop);**

## Description

Alters the parameters of a sample while it is playing (useful for manipulating looped sounds). You can alter the volume, pan, and frequency, and can also clear the loop flag, which will stop the sample when it next reaches the end of its loop. The values of the parameters are just like those of play_sample(). If there are several copies of the same sample playing, this will adjust the first one it comes across. If the sample is not playing it has no effect.

## See Also

***[play_sample](https://linux.die.net/man/3/play_sample)** (3)* , ***[exsample](https://linux.die.net/man/3/exsample)** (3)*