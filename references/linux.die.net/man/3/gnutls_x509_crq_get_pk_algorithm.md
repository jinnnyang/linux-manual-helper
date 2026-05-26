---
title: gnutls_x509_crq_get_pk_algorithm(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_x509_crq_get_pk_algorithm"
---

# gnutls_x509_crq_get_pk_algorithm(3) - Linux man page

## Name

gnutls_x509_crq_get_pk_algorithm - This function returns the certificate request's PublicKey algorithm

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_crq_get_pk_algorithm(gnutls_x509_crq_t** *crq* **, unsigned int *** *bits* **);**

## Arguments

gnutls_x509_crq_t crq
: should contain a gnutls_x509_crq_t structure

unsigned int * bits
: if bits is non null it will hold the size of the parameters' in bits

## Description

This function will return the public key algorithm of a PKCS \fB10 certificate request.

If bits is non null, it should have enough size to hold the parameters size in bits. For RSA the bits returned is the modulus. For DSA the bits returned are of the public exponent.

## Returns

a member of the **gnutls_pk_algorithm_t** enumeration on success, or a negative value on error.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.