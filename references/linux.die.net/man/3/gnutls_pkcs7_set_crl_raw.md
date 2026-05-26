---
title: gnutls_pkcs7_set_crl_raw(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_pkcs7_set_crl_raw"
---

# gnutls_pkcs7_set_crl_raw(3) - Linux man page

## Name

gnutls_pkcs7_set_crl_raw - add a crl in a PKCS7 crl set

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_pkcs7_set_crl_raw(gnutls_pkcs7_t** *pkcs7* **, const gnutls_datum_t *** *crl* **);**

## Arguments

gnutls_pkcs7_t pkcs7
: should contain a **gnutls_pkcs7_t** structure

const gnutls_datum_t * crl
: the DER encoded crl to be added

## Description

This function will add a crl to the PKCS7 or RFC2630 crl set.

## Returns

On success, **GNUTLS_E_SUCCESS** is returned, otherwise a negative error value.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.