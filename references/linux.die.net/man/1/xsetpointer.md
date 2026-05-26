---
title: xsetpointer(1) - Linux man page
source: "https://linux.die.net/man/1/xsetpointer"
---

# xsetpointer(1) - Linux man page

## Name

xsetpointer - set an X Input device as the main pointer

## Synopsis

**xsetpointer -l** | *device-name*

## Description

Xsetpointer sets an XInput device as the main pointer. When called with the -l flag it lists the available devices. When called with the -c/+c flag, it toggles the sending of core input events, for servers which implement a virtual core pointer; -c disables core events, and +c enables.

## Author

Frederic Lepied