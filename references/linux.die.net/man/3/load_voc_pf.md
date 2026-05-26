---
title: load_voc_pf(3) - Linux man page
source: "https://linux.die.net/man/3/load_voc_pf"
---

# load_voc_pf(3) - Linux man page

## Name

load_voc_pf - Packfile version of load_voc. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**SAMPLE *load_voc_pf(PACKFILE *f);**

## Description

A version of load_voc() which reads from a packfile. Example:

```
PACKFILE *packfile;
SAMPLE *sample;

packfile = pack_fopen("sound.wav", F_READ);
if (!packfile)
   abort_on_error("Couldn't open sound.wav");

sample = load_wav_pf(packfile);
if (!sample)
   abort_on_error("Error loading sound.wav");
```

## Return Value

Returns a pointer to the SAMPLE or NULL on error. Remember to free this sample later to avoid memory leaks.

## See Also

***[load_voc](https://linux.die.net/man/3/load_voc)** (3)*