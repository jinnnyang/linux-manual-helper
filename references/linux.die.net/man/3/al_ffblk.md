---
title: al_ffblk(3) - Linux man page
source: "https://linux.die.net/man/3/al_ffblk"
---

# al_ffblk(3) - Linux man page

## Name

al_ffblk - Cross platform structure storing file information. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**struct al_ffblk**

## Description

```
int attrib;       - actual attributes of the file found
time_t time;      - modification time of file
char name[512];   - name of file
```

Read the description of al_findfirst for a description on how to obtain/use this structure.

## See Also

***[al_findfirst](https://linux.die.net/man/3/al_findfirst)** (3)* , ***[al_ffblk_get_size](https://linux.die.net/man/3/al_ffblk_get_size)** (3)*