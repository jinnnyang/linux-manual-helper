---
title: "deleteimg(3): Destroy image - Linux man page"
source: "https://linux.die.net/man/3/deleteimg"
---

# deleteimg(3) - Linux man page

## Name

Tk_DeleteImage - Destroy an image.

## Synopsis

```
#include <tk.h>

Tk_DeleteImage ( interp, name )
```

## Arguments

Tcl_Interp **interp* (in)

Interpreter for which the image was created.

CONST char **name* (in)

Name of the image.

_________________________________________________________________

## Description

**Tk_DeleteImage** deletes the image given by *interp* and *name* , if there is one. All instances of that image will redisplay as empty regions. If the given image does not exist then the procedure has no effect.

## Keywords

delete image, image manager