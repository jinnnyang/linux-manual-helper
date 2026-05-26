---
title: gnutls_openpgp_crt_get_subkey_pk_rsa_raw(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_openpgp_crt_get_subkey_pk_rsa_raw"
---

# gnutls_openpgp_crt_get_subkey_pk_rsa_raw(3) - Linux man page

## Name

gnutls_openpgp_crt_get_subkey_pk_rsa_raw - export the RSA public key

## Synopsis

**#include <gnutls/openpgp.h>**

**int gnutls_openpgp_crt_get_subkey_pk_rsa_raw(gnutls_openpgp_crt_t** *crt* **, unsigned int** *idx* **, gnutls_datum_t *** *m* **, gnutls_datum_t *** *e* **);**

## Arguments

gnutls_openpgp_crt_t crt
: Holds the certificate

unsigned int idx
: Is the subkey index

gnutls_datum_t * m
: will hold the modulus

gnutls_datum_t * e
: will hold the public exponent

## Description

This function will export the RSA public key's parameters found in the given structure. The new parameters will be allocated using **gnutls_malloc()** and will be stored in the appropriate datum.

## Returns

**GNUTLS_E_SUCCESS** on success, otherwise an error.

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