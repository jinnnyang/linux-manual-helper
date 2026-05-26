---
title: "open_rw(3): open file for reading/writing - Linux man page"
source: "https://linux.die.net/man/3/open_rw"
---

# open_rw(3) - Linux man page

## Name

open_rw - open a file for reading and writing

## Syntax

**#include <open.h>**

int **open_rw** (const char * *filename* );

## Description

open_rw opens the file *filename* for reading and writing use and returns the file handle. If the file does not exist, it will be created with mode 0644. If there was an error opening or creating the file, open_rw returns -1 and sets errno accordingly.

## See Also

***[open](https://linux.die.net/man/2/open)** (2)*