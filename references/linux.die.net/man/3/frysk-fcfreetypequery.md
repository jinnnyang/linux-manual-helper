---
title: frysk-fcfreetypequery(3) - Linux man page
source: "https://linux.die.net/man/3/frysk-fcfreetypequery"
---

# frysk-fcfreetypequery(3) - Linux man page

## Name

FcFreeTypeQuery - compute pattern from font file (and index)

## Synopsis

**#include <fontconfig.h> #include <fcfreetype.h>**

FcPattern * FcFreeTypeQuery (const char * *file **, int *id **, FcBlanks * *blanks **, int * *count **);************

## Description

Constructs a pattern representing the 'id'th font in 'file'. The number of fonts in 'file' is returned in 'count'.

## Version

Fontconfig version 2.4.2