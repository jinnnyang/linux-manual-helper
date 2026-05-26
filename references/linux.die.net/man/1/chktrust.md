---
title: "chktrust(1): Check trust of PE executable - Linux man page"
source: "https://linux.die.net/man/1/chktrust"
---

# chktrust(1) - Linux man page

## Name

chktrust - Check the trust of a PE executable.

## Synopsis

**chktrust [options] filename**

## Description

Verify if an PE executable (CLR assembly, Win32 EXE or DLL) has a valid **Authenticode** (r) signature that can be traced back to a trusted certificate authority (CA). This means that

(a) the signature is valid (i.e. file integrity) and,
(b) the code-signing certificate can be chained back to one of the
: certificates in the Trust store.

## Options

*-q* , "-quiet"
: Quiet mode. Limited display on console.

*-v* , "-verbose"
: Verbose mode. More details displayed on the console.

*-help* , "-h", "-?", "/?"
: Display help about this tool.

## Known Restrictions

chktrust cannot validate Authenticode signatures on CAB files.

## Author

Written by Sebastien Pouliot

## Copyright

Copyright © 2003 Motus Technologies. Copyright © 2004 Novell. Released under BSD license.

## Mailing Lists

Visit [http://lists.ximian.com/mailman/listinfo/mono-list](http://lists.ximian.com/mailman/listinfo/mono-list) for details.

## Web Site

Visit [http://www.mono-project.com](http://www.mono-project.com/) for details

## See Also

*****[signcode](https://linux.die.net/man/1/signcode)** (1)*** **,** ***[makecert](https://linux.die.net/man/1/makecert)** (1)* , *****[certmgr](https://linux.die.net/man/1/certmgr)** (1)*** **,** ***[setreg](https://linux.die.net/man/1/setreg)** (1)*