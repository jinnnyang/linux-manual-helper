---
title: "libnet10-config(1): libnet installation - Linux man page"
source: "https://linux.die.net/man/1/libnet10-config"
---

# libnet10-config(1) - Linux man page

## Name

libnet10-config - Get information about a libnet installation

## Synopsis

**libnet10-config [options]**

## Description

**libnet10-config** displays information about a previous libnet installation.

## Options

--cflags
: Set of compiler options (CFLAGS) to use when compiling files that use libnet.

--libs
: Shows the complete set of libs and other linker options you will need in order to link your application with libnet.

--defines
: Set of compiler defines used to compile libnet.

## Examples

What linker options do I need when I link with libnet?

libnet10-config --libs

What compiler options do I need when I compile using libnet functions?

libnet10-config --cflags

## See Also

***[libnet10](https://linux.die.net/man/3/libnet10)** (3)*

## Author

This manual page was written by Domenico Andreoli <[cavok@debian.org](mailto:cavok@debian.org)> for the Debian GNU/Linux system (but may be used by others).