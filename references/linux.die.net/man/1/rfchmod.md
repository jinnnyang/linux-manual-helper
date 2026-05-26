---
title: "rfchmod(1): change file access permission - Linux man page"
source: "https://linux.die.net/man/1/rfchmod"
---

# rfchmod(1) - Linux man page

## Name

rfchmod - change file access permission

## Synopsis

**rfchmod** *mode file...*

## Description

**rfchmod** provides an interface to the **shift** remote file I/O daemon (rfiod) for changing the file access permission, so called file mode.

*mode*

argument allows users to specify the file access permission applied to the file. Only the absolute octal representation of the file access permission is supported. For values of mode, see ****[chmod](https://linux.die.net/man/1/chmod)** (1)** .

*file*

argument is either a remote file name of the form:

*hostname* **:** *path*

: or a local file name (not containing the :/ character combination).

Modification of the file access permission require authorisation.

## See Also

****[chmod](https://linux.die.net/man/1/chmod)** (1), **[rfio_chmod](https://linux.die.net/man/3/rfio_chmod)** (3).**

## Author

**LCG Grid Deployment** Team