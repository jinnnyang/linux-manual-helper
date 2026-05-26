---
title: "xputbackevent(3): put events back on queue - Linux man page"
source: "https://linux.die.net/man/3/xputbackevent"
---

# xputbackevent(3) - Linux man page

## Name

XPutBackEvent - put events back on the queue

## Syntax

XPutBackEvent(Display * *display* , XEvent * *event* );

## Arguments

*display*

Specifies the connection to the X server.

*event*

Specifies the event.

## Description

The *XPutBackEvent* function pushes an event back onto the head of the display's event queue by copying the event into the queue. This can be useful if you read an event and then decide that you would rather deal with it later. There is no limit to the number of times in succession that you can call *XPutBackEvent* .

## See Also

**[xanyevent](https://linux.die.net/man/3/xanyevent)** (3), **[xifevent](https://linux.die.net/man/3/xifevent)** (3), **[xnextevent](https://linux.die.net/man/3/xnextevent)** (3), **[xsendevent](https://linux.die.net/man/3/xsendevent)** (3) *  
Xlib - C Language X Interface*

## Referenced By

**[xflush](https://linux.die.net/man/3/xflush)** (3)