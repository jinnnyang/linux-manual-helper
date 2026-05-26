---
title: "openreadclose(3): read whole file into stralloc - Linux man page"
source: "https://linux.die.net/man/3/openreadclose"
---

# openreadclose(3) - Linux man page

## Name

openreadclose - read a whole file into a stralloc

## Syntax

**#include <openreadclose.h>**

int **openreadclose** (const char * *filename* , stralloc* *sa* ,size_t *bufsize* );

## Description

openreadclose opens the file *filename* for reading and reads the whole content into the stralloc *sa* . The file is read in chunks of *bufsize* bytes size. If everything worked fine, openreadclose returns 1. If the file did not exist, openreadclose returns 0. On every other error, openreadclose returns -1 and sets errno appropriately.

## See Also

***[open_read](https://linux.die.net/man/3/open_read)** (3)* , ***[readclose](https://linux.die.net/man/3/readclose)** (3)*

## Referenced By

**[readclose_append](https://linux.die.net/man/3/readclose_append)** (3)