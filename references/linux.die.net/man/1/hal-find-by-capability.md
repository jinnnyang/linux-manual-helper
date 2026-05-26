---
title: hal-find-by-capability(1) - Linux man page
source: "https://linux.die.net/man/1/hal-find-by-capability"
---

# hal-find-by-capability(1) - Linux man page

## Name

hal-find-by-capability - find device objects by capability matching

## Synopsis

**hal-find-by-capability** [options]

## Description

*hal-get-capability* finds device object in the **HAL** device database by looking at device capabilities. For more information about both the big picture and specific **HAL** properties, refer to the *HAL spec* which can be found in */usr/share/doc/hal-0.5.14/spec/hal-spec.html* depending on the distribution.

## Options

The following options are supported:

*--capability*
: The name of the capability.

*--verbose*
: Verbose output.

*--help*
: Print out usage.

*--version*
: Print the version.

## Return Value

If devices matching the given capability are found each UDI ( *Unique Device Identifier* ) is printed on stdout and the program exits with exit code 0. If no devices are found or an error occured, the program exits with a non-zero exit code.

## Bugs

Please send bug reports to either the distribution or the HAL mailing list, see [http://lists.freedesktop.org/mailman/listinfo/hal](http://lists.freedesktop.org/mailman/listinfo/hal) on how to subscribe.

## See Also

***[hald](https://linux.die.net/man/8/hald)** (8)* , ***[lshal](https://linux.die.net/man/1/lshal)** (1)* , ***[hal-set-property](https://linux.die.net/man/1/hal-set-property)** (1)* , ***[hal-get-property](https://linux.die.net/man/1/hal-get-property)** (1)* , ***[hal-find-by-property](https://linux.die.net/man/1/hal-find-by-property)** (1)* , ***[dbus-send](https://linux.die.net/man/1/dbus-send)** (1)*

## Author

Written by David Zeuthen <[david@fubar.dk](mailto:david@fubar.dk)> with a lot of help from many others.

## Referenced By

**[hal-is-caller-locked-out](https://linux.die.net/man/1/hal-is-caller-locked-out)** (1), **[hal-lock](https://linux.die.net/man/1/hal-lock)** (1)