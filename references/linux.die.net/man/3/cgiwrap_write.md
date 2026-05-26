---
title: "cgiwrap_write(3): wrapper for fwrite - Linux man page"
source: "https://linux.die.net/man/3/cgiwrap_write"
---

# cgiwrap_write(3) - Linux man page

## Name

cgiwrap_write - wrapper for the fwrite(stdout)

## Synopsis

```
#include <cgi/cgiwrap.h>

NEOERR *cgiwrap_write (const char *buf, int buf_len);
```

## Arguments

buf - a character buffer  
buf_len - the length of the buffer in buf

## Description

cgiwrap_write is the block data output function for cgiwrap that replaces fwrite(stdout) in

regular CGIs

## Return Value

None

## See Also

***[cgiwrap_iterenv](https://linux.die.net/man/3/cgiwrap_iterenv)** (3)* , ***[cgiwrap_putenv](https://linux.die.net/man/3/cgiwrap_putenv)** (3)* , ***[cgiwrap_init_emu](https://linux.die.net/man/3/cgiwrap_init_emu)** (3)* , ***[cgiwrap_writef](https://linux.die.net/man/3/cgiwrap_writef)** (3)* , ***[cgiwrap_init_std](https://linux.die.net/man/3/cgiwrap_init_std)** (3)* , ***[cgiwrap_writevf](https://linux.die.net/man/3/cgiwrap_writevf)** (3)* , ***[cgiwrap_read](https://linux.die.net/man/3/cgiwrap_read)** (3)* , ***cgiwrap_write** (3)* , **cgiwrap_getenv**

## Referenced By

**[cgiwrap_getenv](https://linux.die.net/man/3/cgiwrap_getenv)** (3)