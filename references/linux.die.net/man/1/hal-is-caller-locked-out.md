---
title: hal-is-caller-locked-out(1) - Linux man page
source: "https://linux.die.net/man/1/hal-is-caller-locked-out"
---

# hal-is-caller-locked-out(1) - Linux man page

## Name

hal-is-caller-locked-out - determine if a caller is locked out

## Synopsis

**hal-is-caller-locked-out** [options]

## Description

*hal-is-caller-locked-out* determines if a specific caller is locked out of a specific D-Bus interface on a specific device. For more information about both the big picture and specific **HAL** properties, refer to the *HAL spec* which can be found in */usr/share/doc/hal-0.5.14/spec/hal-spec.html* depending on the distribution.

## Options

The following options are supported:

*--udi*
: The UDI ( *Unique Device Identifier* ) of the device object.

*--interface*
: The name of the interface to check for.

*--caller*
: The unique D-Bus name on the system bus of the caller.

*--help*
: Print out usage.

*--version*
: Print the version.

## Return Value

If the given process is locked out or an error occurs, this program exits with exit code 1. Otherwise it exits with exit code 0. Note that only the super user (root) or other privileged users can use this tool.

## Bugs

Please send bug reports to either the distribution or the HAL mailing list, see [http://lists.freedesktop.org/mailman/listinfo/hal](http://lists.freedesktop.org/mailman/listinfo/hal) on how to subscribe.

## See Also

***[hald](https://linux.die.net/man/8/hald)** (8)* , ***[lshal](https://linux.die.net/man/1/lshal)** (1)* , ***[hal-get-property](https://linux.die.net/man/1/hal-get-property)** (1)* , ***[hal-set-property](https://linux.die.net/man/1/hal-set-property)** (1)* , ***[hal-find-by-property](https://linux.die.net/man/1/hal-find-by-property)** (1)* , ***[hal-find-by-capability](https://linux.die.net/man/1/hal-find-by-capability)** (1)*

## Author

Written by David Zeuthen <[david@fubar.dk](mailto:david@fubar.dk)> with a lot of help from many others.