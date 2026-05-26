---
title: "gfloppy(1): simple floppy formatter for GNOME - Linux man page"
source: "https://linux.die.net/man/1/gfloppy"
---

# gfloppy(1) - Linux man page

## Name

gfloppy - a simple floppy formatter for the GNOME

## Synopsis

**gfloppy**

or select **Floppy Formatter** from the **System** submenu of the Applications menu.

or right click on the floppy icon on your desktop and select **Floppy Formatter**

## Description

**gfloppy** is a simple floppy formatter for Linux. It supports the DOS format and the ext2 file system. In order to create DOS floppies you need to have the mtools package installed.

For full documentation see the **Floppy Formatter** online help.

## Options

In addition to the standard GNOME options **gfloppy** supports the following one.

**--device=** *DEVICE*
: The device to format (instead of */dev/floppy/0* or */dev/fd0* ).

## Author

**Floppy Formatter** was written by Jonathan Blandford (<[jrb@redhat.com](mailto:jrb@redhat.com)>).

This manual page was written by Jochen Voss <[voss@mathematik.uni-kl.de](mailto:voss@mathematik.uni-kl.de)>.

## See Also

***[mformat](https://linux.die.net/man/1/mformat)** (1)* , ***[fdformat](https://linux.die.net/man/8/fdformat)** (8)* , ***superformat** (8)* , and the **fdutils** info manual