---
title: xfocuschangeevent(3) - Linux man page
source: "https://linux.die.net/man/3/xfocuschangeevent"
---

# xfocuschangeevent(3) - Linux man page

## Name

XFocusChangeEvent - FocusIn and FocusOut event structure

## Structures

The structure for *FocusIn* and *FocusOut* events contains:

```
typedef struct {
```

: 
  int type;
  
  /* FocusIn or FocusOut */
  
  unsigned long serial;
  
  /* # of last request processed by server */
  
  Bool send_event;
  
  /* true if this came from a SendEvent request */
  
  Display *display;
  
  /* Display the event was read from */
  
  Window window;
  
  /* window of event */
  
  int mode;
  
  /* NotifyNormal, NotifyGrab, NotifyUngrab */
  
  int detail;
  
  /*
  
  * NotifyAncestor, NotifyVirtual, NotifyInferior,
  
  * NotifyNonlinear,NotifyNonlinearVirtual, NotifyPointer,
  
  * NotifyPointerRoot, NotifyDetailNone
  
  */

} XFocusChangeEvent;  
typedef XFocusChangeEvent XFocusInEvent;  
typedef XFocusChangeEvent XFocusOutEvent;

When you receive these events, the structure members are set as follows.

The type member is set to the event type constant name that uniquely identifies it. For example, when the X server reports a *GraphicsExpose* event to a client application, it sends an *XGraphicsExposeEvent* structure with the type member set to *GraphicsExpose* . The display member is set to a pointer to the display the event was read on. The send_event member is set to *True* if the event came from a *SendEvent* protocol request. The serial member is set from the serial number reported in the protocol but expanded from the 16-bit least-significant bits to a full 32-bit value. The window member is set to the window that is most useful to toolkit dispatchers.

The window member is set to the window on which the *FocusIn* or *FocusOut* event was generated. This is the window used by the X server to report the event. The mode member is set to indicate whether the focus events are normal focus events, focus events while grabbed, focus events when a grab activates, or focus events when a grab deactivates. The X server can set the mode member to *NotifyNormal* , *NotifyWhileGrabbed* , *NotifyGrab* , or *NotifyUngrab* .

All *FocusOut* events caused by a window unmap are generated after any *UnmapNotify* event; however, the X protocol does not constrain the ordering of *FocusOut* events with respect to generated *EnterNotify* , *LeaveNotify* , *VisibilityNotify* , and *Expose* events.

Depending on the event mode, the detail member is set to indicate the notify detail and can be *NotifyAncestor* , *NotifyVirtual* , *NotifyInferior* , *NotifyNonlinear* , *NotifyNonlinearVirtual* , *NotifyPointer* , *NotifyPointerRoot* , or *NotifyDetailNone* .

## See Also

**[xanyevent](https://linux.die.net/man/3/xanyevent)** (3), **[xbuttonevent](https://linux.die.net/man/3/xbuttonevent)** (3), **[xcreatewindowevent](https://linux.die.net/man/3/xcreatewindowevent)** (3), **[xcirculateevent](https://linux.die.net/man/3/xcirculateevent)** (3), **[xcirculaterequestevent](https://linux.die.net/man/3/xcirculaterequestevent)** (3), **[xcolormapevent](https://linux.die.net/man/3/xcolormapevent)** (3), **[xconfigureevent](https://linux.die.net/man/3/xconfigureevent)** (3), **[xconfigurerequestevent](https://linux.die.net/man/3/xconfigurerequestevent)** (3), **[xcrossingevent](https://linux.die.net/man/3/xcrossingevent)** (3), **[xdestroywindowevent](https://linux.die.net/man/3/xdestroywindowevent)** (3), **[xerrorevent](https://linux.die.net/man/3/xerrorevent)** (3), **[xexposeevent](https://linux.die.net/man/3/xexposeevent)** (3), **[xgraphicsexposeevent](https://linux.die.net/man/3/xgraphicsexposeevent)** (3), **[xgravityevent](https://linux.die.net/man/3/xgravityevent)** (3), **[xkeymapevent](https://linux.die.net/man/3/xkeymapevent)** (3), **[xmapevent](https://linux.die.net/man/3/xmapevent)** (3), **[xmaprequestevent](https://linux.die.net/man/3/xmaprequestevent)** (3), **[xpropertyevent](https://linux.die.net/man/3/xpropertyevent)** (3), **[xreparentevent](https://linux.die.net/man/3/xreparentevent)** (3), **[xresizerequestevent](https://linux.die.net/man/3/xresizerequestevent)** (3), **[xselectionclearevent](https://linux.die.net/man/3/xselectionclearevent)** (3), **[xselectionevent](https://linux.die.net/man/3/xselectionevent)** (3), **[xselectionrequestevent](https://linux.die.net/man/3/xselectionrequestevent)** (3), **[xunmapevent](https://linux.die.net/man/3/xunmapevent)** (3), **[xvisibilityevent](https://linux.die.net/man/3/xvisibilityevent)** (3) *  
Xlib - C Language X Interface*

## Referenced By

**[xclientmessageevent](https://linux.die.net/man/3/xclientmessageevent)** (3)