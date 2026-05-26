---
title: load_voc(3) - Linux man page
source: "https://linux.die.net/man/3/load_voc"
---

# load_voc(3) - Linux man page

## Name

load_voc - Loads a sample from a Creative Labs VOC file. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**SAMPLE *load_voc(const char *filename);**

## Description

Loads a sample from a Creative Labs VOC file. Example:

```
SAMPLE *sample = load_wav("alarm.wav");
if (!sample)
   abort_on_error("Couldn't alert user!");
```

## Return Value

Returns a pointer to the SAMPLE or NULL on error. Remember to free this sample later to avoid memory leaks.

## See Also

***[load_sample](https://linux.die.net/man/3/load_sample)** (3)* , ***[register_sample_file_type](https://linux.die.net/man/3/register_sample_file_type)** (3)*

## Referenced By

**[load_voc_pf](https://linux.die.net/man/3/load_voc_pf)** (3)