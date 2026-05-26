---
title: "funclose(3): close Funtools data file - Linux man page"
source: "https://linux.die.net/man/3/funclose"
---

# funclose(3) - Linux man page

## Name

**FunClose - close a Funtools data file**

## Synopsis

```
#include <funtools.h>

void FunClose(Fun fun)
```

## Description

The ***FunClose()*** routine closes a previously-opened Funtools data file, freeing control structures. If a Funtools reference handle was passed to the *FunOpen()* call for this file, and if copy mode also was specified for that file, then *FunClose()* also will copy the remaining extensions from the input file to the output file (if the input file still is open). Thus, we recommend always closing the output Funtools file **before** the input file. (Alternatively, you can call *FunFlush()* explicitly).

## See Also

See **funtools** (n) for a list of Funtools help pages