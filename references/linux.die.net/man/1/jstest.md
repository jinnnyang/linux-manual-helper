---
title: "jstest(1): joystick test program - Linux man page"
source: "https://linux.die.net/man/1/jstest"
---

# jstest(1) - Linux man page

## Name

jstest - joystick test program

## Synopsis

**jstest** [--normal] [--old] [--event] [--nonblock] [--select] <device-name>

## Description

**jstest** can be used to test all the features of the Linux joystick API, including non-blocking and ***[select](https://linux.die.net/man/2/select)** (2)* access, as well as version 0.x compatibility mode.

It is also intended to serve as an example implementation for those who wish to learn how to write their own joystick using applications.

## Options

*--normal*
: One-line mode showing immediate status.

*--old*
: Same as --normal, using 0.x interface.

*--event*
: Prints events as they come in.

*--nonblock*
: Same as --event, in nonblocking mode.

*--select*
: Same as --event, using ***[select](https://linux.die.net/man/2/select)** (2)* call.

## See Also

***[jscal](https://linux.die.net/man/1/jscal)** (1)* , ***[jsattach](https://linux.die.net/man/1/jsattach)** (1)* , ***[select](https://linux.die.net/man/2/select)** (2)* .