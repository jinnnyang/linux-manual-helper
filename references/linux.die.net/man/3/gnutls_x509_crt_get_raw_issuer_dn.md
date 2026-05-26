---
title: gnutls_x509_crt_get_raw_issuer_dn(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_x509_crt_get_raw_issuer_dn"
---

# gnutls_x509_crt_get_raw_issuer_dn(3) - Linux man page

## Name

gnutls_x509_crt_get_raw_issuer_dn - This function returns the issuer's DN DER encoded

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_crt_get_raw_issuer_dn(gnutls_x509_crt_t** *cert* **, gnutls_datum_t *** *start* **);**

## Arguments

gnutls_x509_crt_t cert
: should contain a **gnutls_x509_crt_t** structure

gnutls_datum_t * start
: will hold the starting point of the DN

## Description

This function will return a pointer to the DER encoded DN structure and the length.

## Returns

On success, **GNUTLS_E_SUCCESS** is returned, otherwise a negative error value.or a negative value on error.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.