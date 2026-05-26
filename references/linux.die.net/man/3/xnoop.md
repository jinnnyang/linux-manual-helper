---
title: "xnoop(3): No Operation - Linux man page"
source: "https://linux.die.net/man/3/xnoop"
---

# xnoop(3) - Linux man page

## Name

XNoOp - No Operation

## Syntax

int XNoOp(Display * *display* );

## Arguments

*display*

Specifies the connection to the X server.

## Description

The *XNoOp* function sends a *NoOperation* protocol request to the X server, thereby exercising the connection.

## See Also

*Xlib - C Language X Interface*