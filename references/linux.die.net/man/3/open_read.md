---
title: "open_read(3): open file for reading - Linux man page"
source: "https://linux.die.net/man/3/open_read"
---

# open_read(3) - Linux man page

## Name

open_read - open a file for reading

## Syntax

**#include <open.h>**

int **open_read** (const char * *filename* );

## Description

open_read opens the file *filename* for reading and returns the file handle. If there was an error opening the file, open_read returns -1 and sets errno accordingly.

## See Also

***[open](https://linux.die.net/man/2/open)** (2)*

## Referenced By

**[openreadclose](https://linux.die.net/man/3/openreadclose)** (3), **[readclose](https://linux.die.net/man/3/readclose)** (3), **[readclose_append](https://linux.die.net/man/3/readclose_append)** (3)