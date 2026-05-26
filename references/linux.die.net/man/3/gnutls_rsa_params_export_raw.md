---
title: gnutls_rsa_params_export_raw(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_rsa_params_export_raw"
---

# gnutls_rsa_params_export_raw(3) - Linux man page

## Name

gnutls_rsa_params_export_raw - export the RSA parameters

## Synopsis

**#include <gnutls/gnutls.h>**

**int gnutls_rsa_params_export_raw(gnutls_rsa_params_t** *params* **, gnutls_datum_t *** *m* **, gnutls_datum_t *** *e* **, gnutls_datum_t *** *d* **, gnutls_datum_t *** *p* **, gnutls_datum_t *** *q* **, gnutls_datum_t *** *u* **, unsigned int *** *bits* **);**

## Arguments

gnutls_rsa_params_t params
: a structure that holds the rsa parameters

gnutls_datum_t * m
: will hold the modulus

gnutls_datum_t * e
: will hold the public exponent

gnutls_datum_t * d
: will hold the private exponent

gnutls_datum_t * p
: will hold the first *prime (p)*

gnutls_datum_t * q
: will hold the second prime (q)

gnutls_datum_t * u
: will hold the coefficient

unsigned int * bits
: if non null will hold the prime's number of bits

## Description

This function will export the RSA parameters found in the given structure. The new parameters will be allocated using **gnutls_malloc()** and will be stored in the appropriate datum.

## Returns

**GNUTLS_E_SUCCESS** on success, or an negative error code.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.