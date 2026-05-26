---
title: cert2spc(1) - Linux man page
source: "https://linux.die.net/man/1/cert2spc"
---

# cert2spc(1) - Linux man page

## Name

cert2spc - Transform multiple X.509 certificates to a Software Publisher Certificate

## Synopsis

**cert2spc certificate|crl [certificate|crl ...] outputfile.spc**

## Description

Combine a list of X.509 certificates or X.509 CRL (Certificate Revocation List) into a Software Publisher Certificate (PKCS#7 file). The SPC file is required for signing a PE file (like an assembly) using signcode.

## Parameters

*certificate*
: One (or more) X.509 certificate to add (space separated).

*crl*
: One (or more) X.509 CRL to add (space separated).

*output.spc*
: Software Publisher Certificate to output. If the specified file exists it will be overwritten.

## Author

Written by Sebastien Pouliot

## Copyright

Copyright © 2002, 2003 Motus Technologies. Released under BSD license.

## Mailing Lists

Visit [http://lists.ximian.com/mailman/listinfo/mono-devel-list](http://lists.ximian.com/mailman/listinfo/mono-devel-list) for details.

## Web Site

Visit [http://www.mono-project.com](http://www.mono-project.com/) for details

## See Also

*****[makecert](https://linux.die.net/man/1/makecert)** (1)*** **,** ***[signcode](https://linux.die.net/man/1/signcode)** (1)*

## Referenced By

**[httpcfg](httpcfg)** (1)