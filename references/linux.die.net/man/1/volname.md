---
title: "volname(1): return volume name - Linux man page"
source: "https://linux.die.net/man/1/volname"
---

# volname(1) - Linux man page

## Name

volname - return volume name

## Synopsis

volname [<device-file>]

## Description

**Volname** returns the volume name for a device formatted with an ISO-9660 file system, typically a CD-ROM. It also works with normal files that contain a ISO-9660 file system.

The file name can be specified on the command line. If omitted, it defaults to /dev/cdrom.

## Author

**Volname** was written by Jeff Tranter ([tranter@pobox.com](mailto:tranter@pobox.com)) and is released under the conditions of the GNU General Public License. See the file COPYING and notes in the source code for details.

## See Also

***[eject](https://linux.die.net/man/1/eject)** (1)*