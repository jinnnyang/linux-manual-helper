---
title: "fcloseall(3): close all open streams - Linux man page"
source: "https://linux.die.net/man/3/fcloseall"
---

# fcloseall(3) - Linux man page

## Name

fcloseall - close all open streams

## Synopsis

```
#define _GNU_SOURCE         /* See  feature_test_macros (7) */#include <stdio.h>
int fcloseall(void);
```

## Description

The **fcloseall** () function closes all of the calling process's open streams. Buffered output for each stream is written before it is closed (as for ***[fflush](https://linux.die.net/man/3/fflush)** (3)* ); buffered input is discarded.

The standard streams, *stdin* , *stdout* , and *stderr* are also closed.

## Return Value

This function returns 0 if all files were successfully closed; on error, **EOF** is returned.

## Conforming to

This function is a GNU extension.

## See Also

***[close](https://linux.die.net/man/2/close)** (2)* , ***[fclose](https://linux.die.net/man/3/fclose)** (3)* , ***[fflush](https://linux.die.net/man/3/fflush)** (3)* , ***[fopen](https://linux.die.net/man/3/fopen)** (3)* , ***[setbuf](https://linux.die.net/man/3/setbuf)** (3)*