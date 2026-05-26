---
title: "gludeletequadric(3): destroy quadrics object - Linux man page"
source: "https://linux.die.net/man/3/gludeletequadric"
---

# gludeletequadric(3) - Linux man page

## Name

**gluDeleteQuadric** - destroy a quadrics object

## C Specification

void **gluDeleteQuadric** ( GLUquadric* *quad* )

## Parameters

*quad*

Specifies the quadrics object to be destroyed.

## Description

**gluDeleteQuadric** destroys the quadrics object (created with **gluNewQuadric** ) and frees any memory it uses. Once **gluDeleteQuadric** has been called, *quad* cannot be used again.

## See Also

****gluNewQuadric** (3G)**