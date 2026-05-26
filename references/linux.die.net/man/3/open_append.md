---
title: "open_append(3): open file for appending - Linux man page"
source: "https://linux.die.net/man/3/open_append"
---

# open_append(3) - Linux man page

## Name

open_append - open a file for appending

## Syntax

**#include <open.h>**

int **open_append** (const char * *filename* );

## Description

open_append opens the file *filename* for appending write-only use and returns the file handle. If it does not exist, it will be created with mode 0600. If there was an error opening or creating the file, open_append returns -1 and sets errno accordingly.

All write operations will append after the last byte, regardless of previous calls to ***[lseek](https://linux.die.net/man/2/lseek)** (2)* or other processes also appending to the same file.

## See Also

***[open](https://linux.die.net/man/2/open)** (2)*