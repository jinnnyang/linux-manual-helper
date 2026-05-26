---
title: ttytype(5) - Linux man page
source: "https://linux.die.net/man/5/ttytype"
---

# ttytype(5) - Linux man page

## Name

ttytype - terminal device to default terminal type mapping

## Description

The */etc/ttytype* file associates ***[termcap](https://linux.die.net/man/5/termcap)** (5)* / ***[terminfo](https://linux.die.net/man/5/terminfo)** (5)* terminal type names with tty lines. Each line consists of a terminal type, followed by whitespace, followed by a tty name (a device name without the */dev/* ) prefix.

This association is used by the program ***[tset](https://linux.die.net/man/1/tset)** (1)* to set the environment variable **TERM** to the default terminal name for the user's current tty.

This facility was designed for a traditional time-sharing environment featuring character-cell terminals hardwired to a UNIX minicomputer. It is little used on modern workstation and personal UNIX systems.

## Files

*/etc/ttytype*
: the tty definitions file.

## Example

A typical */etc/ttytype* is:

> con80x25 tty1  
> vt320 ttys0

## See Also

***[termcap](https://linux.die.net/man/5/termcap)** (5)* , ***[terminfo](https://linux.die.net/man/5/terminfo)** (5)* , ***[agetty](https://linux.die.net/man/8/agetty)** (8)* , ***[mingetty](https://linux.die.net/man/8/mingetty)** (8)*