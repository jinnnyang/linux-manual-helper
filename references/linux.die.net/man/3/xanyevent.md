---
title: "xanyevent(3): generic X event structures - Linux man page"
source: "https://linux.die.net/man/3/xanyevent"
---

# xanyevent(3) - Linux man page

## Name

XAnyEvent, XEvent - generic X event structures

## Structures

All the event structures declared in < *X11/Xlib.h* > have the following common members:

```
typedef struct {
```

int type;

unsigned long serial;

/* # of last request processed by server */

Bool send_event;

/* true if this came from a SendEvent request */

Display *display;

/* Display the event was read from */

Window window;

} XAnyEvent;

The type member is set to the event type constant name that uniquely identifies it. For example, when the X server reports a *GraphicsExpose* event to a client application, it sends an *XGraphicsExposeEvent* structure with the type member set to *GraphicsExpose* . The display member is set to a pointer to the display the event was read on. The send_event member is set to *True* if the event came from a *SendEvent* protocol request. The serial member is set from the serial number reported in the protocol but expanded from the 16-bit least-significant bits to a full 32-bit value. The window member is set to the window that is most useful to toolkit dispatchers.

The *XEvent* structure is a union of the individual structures declared for each event type:

```
typedef union _XEvent {
```
: 
  int type;
  
  /* must not be changed */
  
  XAnyEvent xany;
  
  XKeyEvent xkey;
  
  XButtonEvent xbutton;
  
  XMotionEvent xmotion;
  
  XCrossingEvent xcrossing;
  
  XFocusChangeEvent xfocus;
  
  XExposeEvent xexpose;
  
  XGraphicsExposeEvent xgraphicsexpose;
  
  XNoExposeEvent xnoexpose;
  
  XVisibilityEvent xvisibility;
  
  XCreateWindowEvent xcreatewindow;
  
  XDestroyWindowEvent xdestroywindow;
  
  XUnmapEvent xunmap;
  
  XMapEvent xmap;
  
  XMapRequestEvent xmaprequest;
  
  XReparentEvent xreparent;
  
  XConfigureEvent xconfigure;
  
  XGravityEvent xgravity;
  
  XResizeRequestEvent xresizerequest;
  
  XConfigureRequestEvent xconfigurerequest;
  
  XCirculateEvent xcirculate;
  
  XCirculateRequestEvent xcirculaterequest;
  
  XPropertyEvent xproperty;
  
  XSelectionClearEvent xselectionclear;
  
  XSelectionRequestEvent xselectionrequest;
  
  XSelectionEvent xselection;
  
  XColormapEvent xcolormap;
  
  XClientMessageEvent xclient;
  
  XMappingEvent xmapping;
  
  XErrorEvent xerror;
  
  XKeymapEvent xkeymap;
  
  long pad[24];

} XEvent;

An *XEvent* structure's first entry always is the type member, which is set to the event type. The second member always is the serial number of the protocol request that generated the event. The third member always is send_event, which is a *Bool* that indicates if the event was sent by a different client. The fourth member always is a display, which is the display that the event was read from. Except for keymap events, the fifth member always is a window, which has been carefully selected to be useful to toolkit dispatchers. To avoid breaking toolkits, the order of these first five entries is not to change. Most events also contain a time member, which is the time at which an event occurred. In addition, a pointer to the generic event must be cast before it is used to access any other information in the structure.

## See Also

**[xbuttonevent](https://linux.die.net/man/3/xbuttonevent)** (3), **[xcreatewindowevent](https://linux.die.net/man/3/xcreatewindowevent)** (3), **[xcirculateevent](https://linux.die.net/man/3/xcirculateevent)** (3), **[xcirculaterequestevent](https://linux.die.net/man/3/xcirculaterequestevent)** (3), **[xcolormapevent](https://linux.die.net/man/3/xcolormapevent)** (3), **[xconfigureevent](https://linux.die.net/man/3/xconfigureevent)** (3), **[xconfigurerequestevent](https://linux.die.net/man/3/xconfigurerequestevent)** (3), **[xcrossingevent](https://linux.die.net/man/3/xcrossingevent)** (3), **[xdestroywindowevent](https://linux.die.net/man/3/xdestroywindowevent)** (3), **[xerrorevent](https://linux.die.net/man/3/xerrorevent)** (3), **[xexposeevent](https://linux.die.net/man/3/xexposeevent)** (3), **[xfocuschangeevent](https://linux.die.net/man/3/xfocuschangeevent)** (3), **[xgraphicsexposeevent](https://linux.die.net/man/3/xgraphicsexposeevent)** (3), **[xgravityevent](https://linux.die.net/man/3/xgravityevent)** (3), **[xkeymapevent](https://linux.die.net/man/3/xkeymapevent)** (3), **[xmapevent](https://linux.die.net/man/3/xmapevent)** (3), **[xmaprequestevent](https://linux.die.net/man/3/xmaprequestevent)** (3), **[xpropertyevent](https://linux.die.net/man/3/xpropertyevent)** (3), **[xreparentevent](https://linux.die.net/man/3/xreparentevent)** (3), **[xresizerequestevent](https://linux.die.net/man/3/xresizerequestevent)** (3), **[xselectionclearevent](https://linux.die.net/man/3/xselectionclearevent)** (3), **[xselectionevent](https://linux.die.net/man/3/xselectionevent)** (3), **[xselectionrequestevent](https://linux.die.net/man/3/xselectionrequestevent)** (3), **[xunmapevent](https://linux.die.net/man/3/xunmapevent)** (3), **[xvisibilityevent](https://linux.die.net/man/3/xvisibilityevent)** (3) *  
Xlib - C Language X Interface*

## Referenced By

**[xclientmessageevent](https://linux.die.net/man/3/xclientmessageevent)** (3), **[xifevent](https://linux.die.net/man/3/xifevent)** (3), **[xnextevent](https://linux.die.net/man/3/xnextevent)** (3), **[xputbackevent](https://linux.die.net/man/3/xputbackevent)** (3), **[xsendevent](https://linux.die.net/man/3/xsendevent)** (3)