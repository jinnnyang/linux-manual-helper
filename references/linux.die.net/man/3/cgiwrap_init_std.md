---
title: cgiwrap_init_std(3) - Linux man page
source: "https://linux.die.net/man/3/cgiwrap_init_std"
---

# cgiwrap_init_std(3) - Linux man page

## Name

cgiwrap_init_std - Initialize cgiwrap with default functions

## Synopsis

```
#include <cgi/cgiwrap.h>

void cgiwrap_init_std (int argc, char **argv, char **envp);
```

## Arguments

the arguments to main, namely argc/argv/envp

## Description

cgiwrap_init_std will initialize the cgiwrap subsystem to use the default CGI functions, ie getenv/putenv/stdio. In reality, all this is doing is setting up the data for the cgiwrap_iterenv() function.

## Return Value

None

## See Also

***[cgiwrap_iterenv](https://linux.die.net/man/3/cgiwrap_iterenv)** (3)* , ***[cgiwrap_putenv](https://linux.die.net/man/3/cgiwrap_putenv)** (3)* , ***[cgiwrap_init_emu](https://linux.die.net/man/3/cgiwrap_init_emu)** (3)* , ***[cgiwrap_writef](https://linux.die.net/man/3/cgiwrap_writef)** (3)* , ***cgiwrap_init_std** (3)* , ***[cgiwrap_writevf](https://linux.die.net/man/3/cgiwrap_writevf)** (3)* , ***[cgiwrap_read](https://linux.die.net/man/3/cgiwrap_read)** (3)* , ***[cgiwrap_write](https://linux.die.net/man/3/cgiwrap_write)** (3)* , **cgiwrap_getenv**

## Referenced By

**[cgiwrap_getenv](https://linux.die.net/man/3/cgiwrap_getenv)** (3)