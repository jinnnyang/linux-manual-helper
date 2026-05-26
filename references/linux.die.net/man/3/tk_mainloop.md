---
title: tk_mainloop(3) - Linux man page
source: "https://linux.die.net/man/3/tk_mainloop"
---

# tk_mainloop(3) - Linux man page

## Name

Tk_MainLoop - loop for events until all windows are deleted

## Synopsis

```
#include <tk.h>

Tk_MainLoop ()
_________________________________________________________________
```

## Description

**Tk_MainLoop** is a procedure that loops repeatedly calling **Tcl_DoOneEvent** . It returns only when there are no applications left in this process (i.e. no main windows exist anymore). Most windowing applications will call **Tk_MainLoop** after initialization; the main execution of the application will consist entirely of callbacks invoked via **Tcl_DoOneEvent** .

## Keywords

application, event, main loop