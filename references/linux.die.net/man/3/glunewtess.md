---
title: "glunewtess(3): create tessellation object - Linux man page"
source: "https://linux.die.net/man/3/glunewtess"
---

# glunewtess(3) - Linux man page

## Name

**gluNewTess** - create a tessellation object

## C Specification

GLUtesselator* **gluNewTess** ( void )

## Description

**gluNewTess** creates and returns a pointer to a new tessellation object. This object must be referred to when calling tessellation functions. A return value of 0 means that there is not enough memory to allocate the object.

## See Also

****gluTessBeginPolygon** (3G)** , ****gluDeleteTess** (3G)** , ****gluTessCallback** (3G)**