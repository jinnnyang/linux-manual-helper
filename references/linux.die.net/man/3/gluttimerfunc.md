---
title: gluttimerfunc(3) - Linux man page
source: "https://linux.die.net/man/3/gluttimerfunc"
---

# gluttimerfunc(3) - Linux man page

## Name

**glutTimerFunc** - Sets the Timer callback for the current window.

## Library

OpenGLUT - idletimer

## Synopsis

**#include <openglut.h>**

*void*

**glutTimerFunc** ( *unsigned int msec* , *void( *callback )( int data )* , *int data* );

: 
  ## Parameters

*msec* Milliseconds till invocation.

*callback* Client function for timer event.

*data* Arbitrary data; passed to **callback** .

## Description

After *at least* **msec** milliseconds, OpenGLUT will call **callback** , passing in your user-supplied **data** parameter. OpenGLUT will call your function only once.

This callback is *not* bound to any window.

## Caveats

Unlike most other callbacks, timers only occur once.

Unlike most other callbacks, you cannot deregister a timer callback.

Unlike most other callbacks, you can register an arbitrary number of timers.

## See Also

**[glutidlefunc](https://linux.die.net/man/3/glutidlefunc)** (3) **[glutmainloop](https://linux.die.net/man/3/glutmainloop)** (3) **[glutmainloopevent](https://linux.die.net/man/3/glutmainloopevent)** (3)

BSD Epoch BSD