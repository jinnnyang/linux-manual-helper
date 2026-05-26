---
title: tk_gethinstance(3) - Linux man page
source: "https://linux.die.net/man/3/tk_gethinstance"
---

# tk_gethinstance(3) - Linux man page

## Name

Tk_GetHINSTANCE - retrieve the global application instance handle

## Synopsis

```
#include <tk.h>

 HINSTANCE
 Tk_GetHINSTANCE ()
_________________________________________________________________
```

## Description

**Tk_GetHINSTANCE** returns the Windows application instance handle for the Tk application. This function is only available on Windows platforms.

## Keywords

identifier, instance