---
title: gnutls_x509_crq_get_key_rsa_raw(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_x509_crq_get_key_rsa_raw"
---

# gnutls_x509_crq_get_key_rsa_raw(3) - Linux man page

## Name

gnutls_x509_crq_get_key_rsa_raw - export the RSA public key

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_crq_get_key_rsa_raw(gnutls_x509_crq_t** *crq* **, gnutls_datum_t *** *m* **, gnutls_datum_t *** *e* **);**

## Arguments

gnutls_x509_crq_t crq
: Holds the certificate

gnutls_datum_t * m
: will hold the modulus

gnutls_datum_t * e
: will hold the public exponent

## Description

This function will export the RSA public key's parameters found in the given structure. The new parameters will be allocated using **gnutls_malloc()** and will be stored in the appropriate datum.

## Returns

On success, **GNUTLS_E_SUCCESS** is returned, otherwise a negative error value.

## Since

2.8.0

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.