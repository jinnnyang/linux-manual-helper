---
title: "tcl_init(3): find/source initialization script - Linux man page"
source: "https://linux.die.net/man/3/tcl_init"
---

# tcl_init(3) - Linux man page

## Name

Tcl_Init - find and source initialization script

## Synopsis

```
#include <tcl.h>

 int
 Tcl_Init ( interp )
```

## Arguments

Tcl_Interp **interp* (in)

Interpreter to initialize.

_________________________________________________________________

## Description

**Tcl_Init** is a helper procedure that finds and **source** s the **init.tcl** script, which should exist somewhere on the Tcl library path.

**Tcl_Init** is typically called from **Tcl_AppInit** procedures.

## See Also

Tcl_AppInit, Tcl_Main

## Keywords

application, initialization, interpreter