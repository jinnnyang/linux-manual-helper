---
title: "gludeletetess(3): destroy tessellation object - Linux man page"
source: "https://linux.die.net/man/3/gludeletetess"
---

# gludeletetess(3) - Linux man page

## Name

**gluDeleteTess** - destroy a tessellation object

## C Specification

void **gluDeleteTess** ( GLUtesselator* *tess* )

## Parameters

*tess*

Specifies the tessellation object to destroy.

## Description

**gluDeleteTess** destroys the indicated tessellation object (which was created with **gluNewTess** ) and frees any memory that it used.

## See Also

****gluBeginPolygon** (3G)** , ****gluNewTess** (3G)** , ****gluTessCallback** (3G)**