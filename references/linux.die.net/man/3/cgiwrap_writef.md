---
title: "cgiwrap_writef(3): wrapper for printf - Linux man page"
source: "https://linux.die.net/man/3/cgiwrap_writef"
---

# cgiwrap_writef(3) - Linux man page

## Name

cgiwrap_writef - a wrapper for printf

## Synopsis

```
#include <cgi/cgiwrap.h>

NEOERR *cgiwrap_writef (const char *fmt, ...)
                        ATTRIBUTE_PRINTF(1,2);
```

## Arguments

fmt - standard printf fmt string and args

## Description

cgiwrap_writef is the formatted output command that replaces printf or fprintf(stdout)

in a standard CGI

## Return Value

None

## See Also

***[cgiwrap_iterenv](https://linux.die.net/man/3/cgiwrap_iterenv)** (3)* , ***[cgiwrap_putenv](https://linux.die.net/man/3/cgiwrap_putenv)** (3)* , ***[cgiwrap_init_emu](https://linux.die.net/man/3/cgiwrap_init_emu)** (3)* , ***cgiwrap_writef** (3)* , ***[cgiwrap_init_std](https://linux.die.net/man/3/cgiwrap_init_std)** (3)* , ***[cgiwrap_writevf](https://linux.die.net/man/3/cgiwrap_writevf)** (3)* , ***[cgiwrap_read](https://linux.die.net/man/3/cgiwrap_read)** (3)* , ***[cgiwrap_write](https://linux.die.net/man/3/cgiwrap_write)** (3)* , **cgiwrap_getenv**

## Referenced By

**[cgiwrap_getenv](https://linux.die.net/man/3/cgiwrap_getenv)** (3)