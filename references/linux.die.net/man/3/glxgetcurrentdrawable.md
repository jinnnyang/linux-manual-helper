---
title: glxgetcurrentdrawable(3) - Linux man page
source: "https://linux.die.net/man/3/glxgetcurrentdrawable"
---

# glxgetcurrentdrawable(3) - Linux man page

## Name

glXGetCurrentDrawable - return the current drawable

## C Specification

GLXDrawable **glXGetCurrentDrawable** ( void )

## Description

**glXGetCurrentDrawable** returns the current drawable, as specified by **glXMakeCurrent** . If there is no current drawable, **None** is returned.

**glXGetCurrentDrawable** returns client-side information. It does not make a round trip to the server.

## See Also

**glXCreateGLXPixmap** , **glXMakeCurrent**