---
title: xtcallacceptfocus(3) - Linux man page
source: "https://linux.die.net/man/3/xtcallacceptfocus"
---

# xtcallacceptfocus(3) - Linux man page

## Name

XtCallAcceptFocus - calla widget's accept_focus procedure

## Syntax

Boolean XtCallAcceptFocus(Widget *w* , Time * *time* );

## Arguments

*time*

Specifies the X time of the event that is causing the accept focus.

*w*

Specifies the widget.

## Description

The *XtCallAcceptFocus* function calls the specified widget's accept_focus procedure, passing it the specified widget and time, and returns what the accept_focus procedure returns. If accept_focus is NULL, *XtCallAcceptFocus* returns *False* .

## See Also

**[xtsetkeyboardfocus](https://linux.die.net/man/3/xtsetkeyboardfocus)** (3) *  
X Toolkit Intrinsics - C Language Interface  
Xlib - C Language X Interface*