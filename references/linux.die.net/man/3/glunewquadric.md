---
title: "glunewquadric(3): create quadrics object - Linux man page"
source: "https://linux.die.net/man/3/glunewquadric"
---

# glunewquadric(3) - Linux man page

## Name

**gluNewQuadric** - create a quadrics object

## C Specification

GLUquadric* **gluNewQuadric** ( void )

## Description

**gluNewQuadric** creates and returns a pointer to a new quadrics object. This object must be referred to when calling quadrics rendering and control functions. A return value of 0 means that there is not enough memory to allocate the object.

## See Also

****gluCylinder** (3G)** , ****gluDeleteQuadric** (3G)** , ****gluDisk** (3G)** , ****gluPartialDisk** (3G)** , ****gluQuadricCallback** (3G)** , ****gluQuadricDrawStyle** (3G)** , ****gluQuadricNormals** (3G)** , ****gluQuadricOrientation** (3G)** , ****gluQuadricTexture** (3G)** , ****gluSphere** (3G)**