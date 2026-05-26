---
title: glutmainloop(3) - Linux man page
source: "https://linux.die.net/man/3/glutmainloop"
---

# glutmainloop(3) - Linux man page

## Name

**glutMainLoop** - The standard GLUT event loop entry point.

## Library

OpenGLUT - mainloop

## Synopsis

**#include <openglut.h>**

*void*

**glutMainLoop** ( *void* );

: 
  ## Description

This is the main driving force for an event-driven OpenGLUT program. It alternates between calling glutMainLoopEvent() to process pending events and then either sleeping or calling your idle function (see glutIdleFunc()).

This function can return, but GLUT's version of this function never returned. And you must do special things to OpenGLUT to cause OpenGLUT's version to return.

The cross-reference section for this function's documentation should ideally contain every callback, but the list would be tediously long and prone to omissions.

## Caveats

For OpenGLUT developers' internal documentation: Runs until the **ExecState** changes to **GLUT_EXEC_STATE_STOP.**

## Bugs

Talking to other message systems (e.g., network layers) can be a bit bothersome under the GLUT event model.

## See Also

**[glutmainloopevent](https://linux.die.net/man/3/glutmainloopevent)** (3) **[glutleavemainloop](https://linux.die.net/man/3/glutleavemainloop)** (3) **[glutidlefunc](https://linux.die.net/man/3/glutidlefunc)** (3)

BSD Epoch BSD

## Referenced By

**[glutinit](https://linux.die.net/man/3/glutinit)** (3), **[glutsetoption](https://linux.die.net/man/3/glutsetoption)** (3), **[gluttimerfunc](https://linux.die.net/man/3/gluttimerfunc)** (3)