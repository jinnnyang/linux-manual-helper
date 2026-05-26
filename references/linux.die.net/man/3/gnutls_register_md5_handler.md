---
title: "gnutls_register_md5_handler(3): API function - Linux man page"
source: "https://linux.die.net/man/3/gnutls_register_md5_handler"
---

# gnutls_register_md5_handler(3) - Linux man page

## Name

gnutls_register_md5_handler - API function

## Synopsis

**#include <gnutls/extra.h>**

**int gnutls_register_md5_handler(** *void* **);**

## Arguments

void

## Description

Register a non-libgcrypt based MD5 and HMAC-MD5 handler. This is useful if you run Libgcrypt in FIPS-mode. Normally TLS requires use of MD5, so without this you cannot use GnuTLS with libgcrypt in FIPS mode.

## Returns

**GNUTLS_E_SUCCESS** on success, otherwise an error.

## Since

2.6.0

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.