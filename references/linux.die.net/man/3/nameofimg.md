---
title: "nameofimg(3): Return name of image - Linux man page"
source: "https://linux.die.net/man/3/nameofimg"
---

# nameofimg(3) - Linux man page

## Name

Tk_NameOfImage - Return name of image.

## Synopsis

```
#include <tk.h>

 CONST char *
 Tk_NameOfImage ( typePtr )
```

## Arguments

Tk_ImageMaster **masterPtr* (in)

Token for image, which was passed to image manager's *createProc* when the image was created.

_________________________________________________________________

## Description

This procedure is invoked by image managers to find out the name of an image. Given the token for the image, it returns the string name for the image.

## Keywords

image manager, image name