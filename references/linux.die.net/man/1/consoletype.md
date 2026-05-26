---
title: consoletype(1) - Linux man page
source: "https://linux.die.net/man/1/consoletype"
---

# consoletype(1) - Linux man page

## Name

**consoletype - print type of the console connected to standard input**

## **Synopsis**

**consoletype [ *stdout*** ] [ *fg* ]

## Description

**consoletype prints the type of console connected to standard input, and checks whether the console connected to standard input is the current foreground virtual console. With no arguments, it prints *vt*** if console is a virtual terminal (/dev/tty* or /dev/console device if not on a serial console), *serial* if standard input is a serial console (/dev/console or /dev/ttyS*) and *pty* if standard input is a pseudo terminal.

## Return Value

**consoletype when passed no arguments returns**

1. if on virtual terminal
2. if on serial console
3. if on a pseudo terminal.

   When passed the *stdout* argument, **consoletype** returns
4. in all cases, and prints the console type to stdout.

   When passed the *fg* argument, **consoletype** returns
5. if the console connected to standard input is the current virtual terminal
6. otherwise.

## Referenced By

**[setsysfont](https://linux.die.net/man/8/setsysfont)** (8)