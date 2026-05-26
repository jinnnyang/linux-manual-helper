---
title: register_sample_file_type(3) - Linux man page
source: "https://linux.die.net/man/3/register_sample_file_type"
---

# register_sample_file_type(3) - Linux man page

## Name

register_sample_file_type - Registers custom loading/saving sample routines. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void register_sample_file_type(const char *ext, SAMPLE *(*load)(const char *filename), int (*save)(const char *filename, SAMPLE *spl));**

## Description

Informs the load_sample() function of a new sample file type, providing routines to read and write samples in this format (either function may be NULL). Example:

```
SAMPLE *load_mp3(const char *filename)
{
   ...
}

   register_sample_file_type("mp3", load_mp3, NULL);
```

## See Also

***[load_sample](https://linux.die.net/man/3/load_sample)** (3)* , ***[save_sample](https://linux.die.net/man/3/save_sample)** (3)*

## Referenced By

**[load_voc](https://linux.die.net/man/3/load_voc)** (3), **[load_wav](https://linux.die.net/man/3/load_wav)** (3)