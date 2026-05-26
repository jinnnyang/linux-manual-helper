---
title: "lshal(1): HAL devices - Linux man page"
source: "https://linux.die.net/man/1/lshal"
---

# lshal(1) - Linux man page

## Name

lshal - list HAL devices

## Synopsis

**lshal** [options]

## Description

*lshal* is a utility for displaying items in the **HAL** device database. For more information about both the big picture and specific **HAL** properties, refer to the *HAL spec* which can be found in */usr/share/doc/hal-0.5.14/spec/hal-spec.html* depending on the distribution.

## Options

The following options are supported:

*-m, --monitor*
: Print changes emitted by the **hald** daemon.

*-s, --short*
: Short output.

*-t, --tree*
: Display the devices organized in a tree.

*-u, --show*
: Show only the given UDI ( *Unique Device Identifier* ).

*-h, --help*
: Print out usage.

*-V, --version*
: Print the version.

## Bugs

Please send bug reports to either the distribution or the HAL mailing list, see [http://lists.freedesktop.org/mailman/listinfo/hal](http://lists.freedesktop.org/mailman/listinfo/hal) on how to subscribe.

## See Also

***[hald](https://linux.die.net/man/8/hald)** (8)* , ***[hal-get-property](https://linux.die.net/man/1/hal-get-property)** (1)* , ***[hal-set-property](https://linux.die.net/man/1/hal-set-property)** (1)* , ***[hal-find-by-property](https://linux.die.net/man/1/hal-find-by-property)** (1)* , ***[hal-find-by-capability](https://linux.die.net/man/1/hal-find-by-capability)** (1)*

## Author

Written by David Zeuthen <[david@fubar.dk](mailto:david@fubar.dk)> with a lot of help from many others.

## Referenced By

**[dstat](https://linux.die.net/man/1/dstat)** (1), **[gnome-mount](https://linux.die.net/man/1/gnome-mount)** (1), **[hal-disable-polling](https://linux.die.net/man/1/hal-disable-polling)** (1), **[hal-is-caller-locked-out](https://linux.die.net/man/1/hal-is-caller-locked-out)** (1), **[hal-lock](https://linux.die.net/man/1/hal-lock)** (1)