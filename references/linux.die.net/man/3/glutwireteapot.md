---
title: "glutwireteapot(3): Draw wireframe teapot - Linux man page"
source: "https://linux.die.net/man/3/glutwireteapot"
---

# glutwireteapot(3) - Linux man page

## Name

**glutWireTeapot** - Draw a wireframe teapot.

## Library

OpenGLUT - geometry

## Synopsis

**#include <openglut.h>**

*void*

**glutWireTeapot** ( *GLdouble size* );

: 
  ## Parameters

*size* Scale factor.

## Description

This function draws the standard Teapot in wireframe using OpenGL evaluators. This is the classic "Utah Teapot" of computer graphics. The base should lie in the xy-plane with "up" being along the positive z axis.

This is derived from SGI code. It should also be the same as the teapot modeled by Martin Newell in 1975.

## See Also

**[glutsolidteapot](https://linux.die.net/man/3/glutsolidteapot)** (3)

BSD Epoch BSD