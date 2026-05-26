---
title: "grub(8): grub shell - Linux man page"
source: "https://linux.die.net/man/8/grub"
---

# grub(8) - Linux man page

## Name

grub - the grub shell

## Synopsis

**grub** [ *OPTION* ]...

## Description

Enter the GRand Unified Bootloader command shell.

**--batch**
: turn on batch mode for non-interactive use

**--boot-drive** = *DRIVE*
: specify stage2 boot_drive [default=0x0]

**--config-file** = *FILE*
: specify stage2 config_file [default=/boot/grub/grub.conf]

**--device-map** = *FILE*
: use the device map file FILE

**--help**
: display this message and exit

**--hold**
: wait until a debugger will attach

**--install-partition** = *PAR*
: specify stage2 install_partition [default=0x20000]

**--no-config-file**
: do not use the config file

**--no-curses**
: do not use curses

**--no-floppy**
: do not probe any floppy drive

**--no-pager**
: do not use internal pager

**--preset-menu**
: use the preset menu

**--probe-second-floppy**
: probe the second floppy drive

**--read-only**
: do not write anything to devices

**--verbose**
: print verbose messages

**--version**
: print version information and exit

## Reporting Bugs

Report bugs to <[bug-grub@gnu.org](mailto:bug-grub@gnu.org)>.

## See Also

The full documentation for **grub** is maintained as a Texinfo manual. If the **info** and **grub** programs are properly installed at your site, the command

**info grub**

should give you access to the complete manual.

## Referenced By

**[autoupdate](https://linux.die.net/man/8/autoupdate)** (8), **[boot](https://linux.die.net/man/7/boot)** (7), **[grubby](https://linux.die.net/man/8/grubby)** (8), **[plymouth](https://linux.die.net/man/8/plymouth)** (8), **[proc](https://linux.die.net/man/5/proc)** (5), **[sulogin](https://linux.die.net/man/8/sulogin)** (8), **[virt-resize](https://linux.die.net/man/1/virt-resize)** (1)