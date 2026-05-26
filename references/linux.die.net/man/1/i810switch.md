---
title: i810switch(1) - Linux man page
source: "https://linux.die.net/man/1/i810switch"
---

# i810switch(1) - Linux man page

## Name

i810switch - enable/disable screen output on i810 video hardware

## Synopsis

**i810switch [** *crt* **[** *on* | off **] ] [** *lcd* **[** *on* | off **] ]**

**i810switch** *probe*

## Description

This manual page documents briefly the **i810switch** , command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.

**i810switch** is a program that enables/disables the output to the CRT display and LCD, depending on the i810 graphics controller hardware. With no options, it displays the current output status.

## Options

A summary of options are included below.

**lcd [ on | off ]**
: Turn the main LCD display on or off.

**crt [ on | off ]**
: Turn the external video display on or off.

**probe**
: Display a register dump of the graphics controller.

## See Also

***sonypi** (1)*

## Author

i810switch was written by mano <[mano@ac3.mopera.ne.jp](mailto:mano@ac3.mopera.ne.jp)> and Antonino Daplas <[adaplas@pol.net](mailto:adaplas@pol.net)>. This manual page was written by James Bromberger <[jeb@debian.org](mailto:jeb@debian.org)>, for the Debian GNU/Linux system (but may be used by others).

## Referenced By

**[i810rotate](https://linux.die.net/man/1/i810rotate)** (1)