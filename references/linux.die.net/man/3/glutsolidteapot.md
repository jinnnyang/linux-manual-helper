---
title: "glutsolidteapot(3): Draw solid teapot - Linux man page"
source: "https://linux.die.net/man/3/glutsolidteapot"
---

# glutsolidteapot(3) - Linux man page

## Name

**glutSolidTeapot** - Draw a solid teapot.

## Library

OpenGLUT - geometry

## Synopsis

**#include <openglut.h>**

*void*

**glutSolidTeapot** ( *GLdouble size* );

: 
  ## Parameters

*size* Scale factor.

## Description

Draws the standard Teapot, solid shaded, using OpenGL evaluators. This is the classic "Utah Teapot" of computer graphics. The base should lie in the xy-plane with "up" being along the positive z axis.

This is derived from SGI code. It should also be the same as the teapot modeled by Martin Newell in 1975.

## See Also

**[glutwireteapot](https://linux.die.net/man/3/glutwireteapot)** (3)

BSD Epoch BSD