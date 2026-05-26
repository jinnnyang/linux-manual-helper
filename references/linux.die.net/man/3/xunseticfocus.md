---
title: "xunseticfocus(3): set/unset input context focus - Linux man page"
source: "https://linux.die.net/man/3/xunseticfocus"
---

# xunseticfocus(3) - Linux man page

## Name

XSetICFocus, XUnsetICFocus - set and unset input context focus

## Syntax

void XSetICFocus(XIC *ic* );

void XUnsetICFocus(XIC *ic* );

## Arguments

*ic*

Specifies the input context.

## Description

The *XSetICFocus* function allows a client to notify an input method that the focus window attached to the specified input context has received keyboard focus. The input method should take action to provide appropriate feedback. Complete feedback specification is a matter of user interface policy.

Calling *XSetICFocus* does not affect the focus window value.

The *XUnsetICFocus* function allows a client to notify an input method that the specified input context has lost the keyboard focus and that no more input is expected on the focus window attached to that input context. The input method should take action to provide appropriate feedback. Complete feedback specification is a matter of user interface policy.

Calling *XUnsetICFocus* does not affect the focus window value; the client may still receive events from the input method that are directed to the focus window.

## See Also

**[xcreateic](https://linux.die.net/man/3/xcreateic)** (3), **[xopenim](https://linux.die.net/man/3/xopenim)** (3), **[xseticvalues](https://linux.die.net/man/3/xseticvalues)** (3), **[xmbresetic](https://linux.die.net/man/3/xmbresetic)** (3) *  
Xlib - C Language X Interface*