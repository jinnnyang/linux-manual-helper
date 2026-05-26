---
title: wipefs(8) - Linux man page
source: "https://linux.die.net/man/8/wipefs"
---

# wipefs(8) - Linux man page

## Name

wipefs - wipe a filesystem signature from a device

## Synopsis

**wipefs** [ **-ahnp** ] [ **-o** *offset* ] *device*

## Description

**wipefs** allows to erase filesystem or raid signatures (magic strings) from the *device* to make the filesystem invisible for libblkid. **wipefs** does not erase the whole filesystem or any other data from the device. When used without options -a or -o, it lists all visible filesystems and offsets of their signatures.

## Options

**-a, --all**
: Erase all available signatures.

**-h, --help**
: Print help and exit.

**-n, --no-act**
: Causes everything to be done except for the write() call.

**-o, --offset** *offset*
: Specifies location (in bytes) of the signature which should be erased from the device. The offset number may include a "0x" prefix, and then the number will be read as a hex value. It is possible to specify multiple -o options.

**-p, --parsable**
: Print out in parsable instead of printable format. Encode all potentially unsafe characters of a string to the corresponding hex value prefixed by '\x'.

## Author

Karel Zak <[kzak@redhat.com](mailto:kzak@redhat.com)>.

## Availability

The wipefs command is part of the util-linux-ng package and is available from [ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/](ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/).

## See Also

***[blkid](https://linux.die.net/man/8/blkid)** (8) **[findfs](https://linux.die.net/man/8/findfs)** (8)*