---
title: "tcl_gethostname(3): name of local host - Linux man page"
source: "https://linux.die.net/man/3/tcl_gethostname"
---

# tcl_gethostname(3) - Linux man page

## Name

Tcl_GetHostName - get the name of the local host

## Synopsis

```
#include <tcl.h>

 const char *
 Tcl_GetHostName ()
_________________________________________________________________
```

## Description

**Tcl_GetHostName** is a utility procedure used by some of the Tcl commands. It returns a pointer to a string containing the name for the current machine, or an empty string if the name cannot be determined. The string is statically allocated, and the caller must not modify of free it.

## Keywords

hostname