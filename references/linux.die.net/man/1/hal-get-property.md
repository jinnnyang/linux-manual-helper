---
title: hal-get-property(1) - Linux man page
source: "https://linux.die.net/man/1/hal-get-property"
---

# hal-get-property(1) - Linux man page

## Name

hal-get-property - get a property from a device object

## Synopsis

**hal-get-property** [options]

## Description

*hal-get-property* retrieves a property from a device object in the **HAL** device database. For more information about both the big picture and specific **HAL** properties, refer to the *HAL spec* which can be found in */usr/share/doc/hal-0.5.14/spec/hal-spec.html* depending on the distribution.

## Options

The following options are supported:

*--udi*
: The UDI ( *Unique Device Identifier* ) of the device object.

*--key*
: The name of the property.

*--hex*
: Show int32/uint64 values in hex (without a leading 0x).

*--verbose*
: Verbose output.

*--help*
: Print out usage.

*--version*
: Print the version.

## Return Value

If both the property and device object exists the value of the property is printed on *stdout* and the program will exit with exit code 0. Otherwise the exit code will be non-zero.

## Bugs

Please send bug reports to either the distribution or the HAL mailing list, see [http://lists.freedesktop.org/mailman/listinfo/hal](http://lists.freedesktop.org/mailman/listinfo/hal) on how to subscribe.

## See Also

***[hald](https://linux.die.net/man/8/hald)** (8)* , ***[lshal](https://linux.die.net/man/1/lshal)** (1)* , ***[hal-set-property](https://linux.die.net/man/1/hal-set-property)** (1)* , ***[hal-find-by-property](https://linux.die.net/man/1/hal-find-by-property)** (1)* , ***[hal-find-by-capability](https://linux.die.net/man/1/hal-find-by-capability)** (1)*

## Author

Written by David Zeuthen <[david@fubar.dk](mailto:david@fubar.dk)> with a lot of help from many others.

## Referenced By

**[hal-is-caller-locked-out](https://linux.die.net/man/1/hal-is-caller-locked-out)** (1), **[hal-lock](https://linux.die.net/man/1/hal-lock)** (1)