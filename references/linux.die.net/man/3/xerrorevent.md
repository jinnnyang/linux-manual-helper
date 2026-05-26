---
title: "xerrorevent(3): X error event structure - Linux man page"
source: "https://linux.die.net/man/3/xerrorevent"
---

# xerrorevent(3) - Linux man page

## Name

XErrorEvent - X error event structure

## Structures

The *XErrorEvent* structure contains:

```
typedef struct {
```

: 
  int type;
  
  Display *display;
  
  /* Display the event was read from */
  
  unsigned long serial;/* serial number of failed request */
  
  unsigned char error_code;/* error code of failed request */
  
  unsigned char request_code;/* Major op-code of failed request */
  
  unsigned char minor_code;/* Minor op-code of failed request */
  
  XID resourceid;
  
  /* resource id */

} XErrorEvent;

When you receive this event, the structure members are set as follows.

The serial member is the number of requests, starting from one, sent over the network connection since it was opened. It is the number that was the value of *NextRequest* immediately before the failing call was made. The request_code member is a protocol request of the procedure that failed, as defined in < *X11/Xproto.h* >.

## See Also

**[allplanes](https://linux.die.net/man/3/allplanes)** (3), **[xanyevent](https://linux.die.net/man/3/xanyevent)** (3), **[xbuttonevent](https://linux.die.net/man/3/xbuttonevent)** (3), **[xcreatewindowevent](https://linux.die.net/man/3/xcreatewindowevent)** (3), **[xcirculateevent](https://linux.die.net/man/3/xcirculateevent)** (3), **[xcirculaterequestevent](https://linux.die.net/man/3/xcirculaterequestevent)** (3), **[xcolormapevent](https://linux.die.net/man/3/xcolormapevent)** (3), **[xconfigureevent](https://linux.die.net/man/3/xconfigureevent)** (3), **[xconfigurerequestevent](https://linux.die.net/man/3/xconfigurerequestevent)** (3), **[xcrossingevent](https://linux.die.net/man/3/xcrossingevent)** (3), **[xdestroywindowevent](https://linux.die.net/man/3/xdestroywindowevent)** (3), **[xexposeevent](https://linux.die.net/man/3/xexposeevent)** (3), **[xfocuschangeevent](https://linux.die.net/man/3/xfocuschangeevent)** (3), **[xgraphicsexposeevent](https://linux.die.net/man/3/xgraphicsexposeevent)** (3), **[xgravityevent](https://linux.die.net/man/3/xgravityevent)** (3), **[xkeymapevent](https://linux.die.net/man/3/xkeymapevent)** (3), **[xmapevent](https://linux.die.net/man/3/xmapevent)** (3), **[xmaprequestevent](https://linux.die.net/man/3/xmaprequestevent)** (3), **[xpropertyevent](https://linux.die.net/man/3/xpropertyevent)** (3), **[xreparentevent](https://linux.die.net/man/3/xreparentevent)** (3), **[xresizerequestevent](https://linux.die.net/man/3/xresizerequestevent)** (3), **[xselectionclearevent](https://linux.die.net/man/3/xselectionclearevent)** (3), **[xselectionevent](https://linux.die.net/man/3/xselectionevent)** (3), **[xselectionrequestevent](https://linux.die.net/man/3/xselectionrequestevent)** (3), **[xunmapevent](https://linux.die.net/man/3/xunmapevent)** (3), **[xvisibilityevent](https://linux.die.net/man/3/xvisibilityevent)** (3) *  
Xlib - C Language X Interface*

## Referenced By

**[xclientmessageevent](https://linux.die.net/man/3/xclientmessageevent)** (3)