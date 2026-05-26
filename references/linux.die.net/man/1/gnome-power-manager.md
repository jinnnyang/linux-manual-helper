---
title: gnome-power-manager(1) - Linux man page
source: "https://linux.die.net/man/1/gnome-power-manager"
---

# gnome-power-manager(1) - Linux man page

## Name

gnome-power-manager - gnome power manager userspace daemon

## Synopsis

**gnome-power-manager** [ **--verbose** ] [ **--debug** ] [ **--help** ]

## Description

This manual page documents briefly the **gnome-power-manager** command.

**gnome-power-manager** is the backend program of the GNOME power management infrastructure providing a complete and integrated solution to power management under the GNOME desktop environment.

It supports features such as suspending, hibernating, screen blanking, cpu frequency switching and more in one small neat package.

## Options

This program follows the usual GNU command line syntax, with long options starting with two dashes ('-'). A summary of options is included below.

**--help**

Show summary of options.
**--verbose**
: Show extra debugging.

**--no-daemon**
: Do not detach **gnome-power-manager** into the background so that error messages will be displayed on console.

**--debug**
: Only show specific debugging options. Useful for developers only.

## See Also

gnome-power-preferences (1).

The programs are documented fully on [http://gnome.org/projects/gnome-power-manager/](http://gnome.org/projects/gnome-power-manager/) .

## Author

This manual page was written by Oliver Grawert <[ogra@ubuntu.com](mailto:ogra@ubuntu.com)> for the Debian system and updated by Ow Mun Heng <[nikeow@yahoo.com](mailto:nikeow@yahoo.com)>