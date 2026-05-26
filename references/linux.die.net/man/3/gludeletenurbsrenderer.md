---
title: "gludeletenurbsrenderer(3): destroy NURBS object - Linux man page"
source: "https://linux.die.net/man/3/gludeletenurbsrenderer"
---

# gludeletenurbsrenderer(3) - Linux man page

## Name

**gluDeleteNurbsRenderer** - destroy a NURBS object

## C Specification

void **gluDeleteNurbsRenderer** ( GLUnurbs* *nurb* )

## Parameters

*nurb*

Specifies the NURBS object to be destroyed.

## Description

**gluDeleteNurbsRenderer** destroys the NURBS object (which was created with **gluNewNurbsRenderer** ) and frees any memory it uses. Once **gluDeleteNurbsRenderer** has been called, *nurb* cannot be used again.

## See Also

****gluNewNurbsRenderer** (3G)**