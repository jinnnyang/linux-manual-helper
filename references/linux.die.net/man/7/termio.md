---
title: "termio(7): System V terminal driver interface - Linux man page"
source: "https://linux.die.net/man/7/termio"
---

# termio(7) - Linux man page

## Name

termio - System V terminal driver interface

## Description

**termio** is the name of the old System V terminal driver interface. This interface defined a *termio* structure used to store terminal settings, and a range of ***[ioctl](https://linux.die.net/man/2/ioctl)** (2)* operations to get and set terminal attributes.

The **termio** interface is now obsolete: POSIX.1-1990 standardized a modified version of this interface, under the name **termios** . The POSIX.1 data structure differs slightly from the System V version, and POSIX.1 defined a suite of functions to replace the various ***[ioctl](https://linux.die.net/man/2/ioctl)** (2)* operations that existed in System V. (This was done because ***[ioctl](https://linux.die.net/man/2/ioctl)** (2)* was unstandardized, and its variadic third argument does not allow argument type checking.)

If you're looking for page called "termio", then you can probably find most of the information that you seek in either ***[termios](https://linux.die.net/man/3/termios)** (3)* or ***[tty_ioctl](https://linux.die.net/man/4/tty_ioctl)** (4)* .

## See Also

***[reset](https://linux.die.net/man/1/reset)** (1)* , ***[setterm](https://linux.die.net/man/1/setterm)** (1)* , ***[stty](https://linux.die.net/man/1/stty)** (1)* , ***[termios](https://linux.die.net/man/3/termios)** (3)* , ***[tty](https://linux.die.net/man/4/tty)** (4)* , ***[tty_ioctl](https://linux.die.net/man/4/tty_ioctl)** (4)*

## Referenced By

**[csh](https://linux.die.net/man/1/csh)** (1), **[mgettydefs](https://linux.die.net/man/4/mgettydefs)** (4), **[wtimeout](https://linux.die.net/man/3/wtimeout)** (3)