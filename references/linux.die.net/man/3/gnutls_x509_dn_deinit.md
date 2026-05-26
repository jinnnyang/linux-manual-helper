---
title: "gnutls_x509_dn_deinit(3): API function - Linux man page"
source: "https://linux.die.net/man/3/gnutls_x509_dn_deinit"
---

# gnutls_x509_dn_deinit(3) - Linux man page

## Name

gnutls_x509_dn_deinit - API function

## Synopsis

**#include <gnutls/x509.h>**

**void gnutls_x509_dn_deinit(gnutls_x509_dn_t** *dn* **);**

## Arguments

gnutls_x509_dn_t dn
: a DN opaque object pointer.

## Description

This function deallocates the DN object as returned by **gnutls_x509_dn_import()** .

## Since

2.4.0

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.