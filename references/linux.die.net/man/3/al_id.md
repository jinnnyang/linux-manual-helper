---
title: al_id(3) - Linux man page
source: "https://linux.die.net/man/3/al_id"
---

# al_id(3) - Linux man page

## Name

AL_ID - Converts four 8 bit values to a packed 32 bit integer ID. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**Macro AL_ID(a,b,c,d)**

## Description

This macro can be used to create a packed 32 bit integer from 8 bit characters, on both 32 and 64 bit machines. These can be used for various things, like custom datafile objects or system IDs. Example:

```
#define OSTYPE_LINUX       AL_ID('T','U','X',' ')
```

## See Also

***[dat_id](https://linux.die.net/man/3/dat_id)** (3)*