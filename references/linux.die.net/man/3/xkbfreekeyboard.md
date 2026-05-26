---
title: xkbfreekeyboard(3) - Linux man page
source: "https://linux.die.net/man/3/xkbfreekeyboard"
---

# xkbfreekeyboard(3) - Linux man page

## Name

XkbFreeKeyboard - Destroys either an entire XkbDescRec or just some of its members

## Synopsis

**void XkbFreeKeyboard (XkbDescPtr** *xkb* **, unsigned int** *which* **, Bool** *free_all* **);**

## Arguments

*xkb*

keyboard description with components to free

*which*

mask selecting components to free
*free_all*
: True => free all components and *xkb*

## Description

*XkbFreeKeyboard* frees the components of *xkb* specified by *which* and sets the corresponding values to NULL. If *free_all* is True, *XkbFreeKeyboard* frees every non-NULL component of *xkb* and then frees the *xkb* structure itself.