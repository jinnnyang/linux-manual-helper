---
title: "open_trunc(3): open file for writing - Linux man page"
source: "https://linux.die.net/man/3/open_trunc"
---

# open_trunc(3) - Linux man page

## Name

open_trunc - open a file for writing

## Syntax

**#include <open.h>**

int **open_trunc** (const char * *filename* );

## Description

open_trunc opens the file *filename* for write-only use and returns the file handle. If the file exists, it will be truncated to zero bytes length. If it does not exist, it will be created with mode 0644. If there was an error opening or creating the file, open_trunc returns -1 and sets errno accordingly.

## See Also

***[open](https://linux.die.net/man/2/open)** (2)*