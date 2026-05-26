---
title: readclose_append(3) - Linux man page
source: "https://linux.die.net/man/3/readclose_append"
---

# readclose_append(3) - Linux man page

## Name

readclose_append - read a whole file into a stralloc

## Syntax

**#include <readclose.h>**

int **readclose_append** (int fd,stralloc* *sa* , size_t *bufsize* );

## Description

readclose_append reads the whole content into the stralloc *sa* , appending it to the existing content. The file is read in chunks of *bufsize* bytes size. If everything worked fine, readclose_append returns 0. On error, readclose_append returns -1 and sets errno appropriately.

## See Also

***[open_read](https://linux.die.net/man/3/open_read)** (3)* , ***[openreadclose](https://linux.die.net/man/3/openreadclose)** (3)* , ***[readclose](https://linux.die.net/man/3/readclose)** (3)*