---
title: "taia_uint(3): convert seconds into struct taia - Linux man page"
source: "https://linux.die.net/man/3/taia_uint"
---

# taia_uint(3) - Linux man page

## Name

taia_uint - convert seconds into struct taia

## Syntax

**#include <taia.h>**

extern int **taia_uint** (struct taia* *t* ,unsigned int *secs* );

## Description

taia_uint converts *secs* into a struct taia (setting the fractional part to zero).