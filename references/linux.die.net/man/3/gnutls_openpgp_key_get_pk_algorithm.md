---
title: gnutls_openpgp_key_get_pk_algorithm(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_openpgp_key_get_pk_algorithm"
---

# gnutls_openpgp_key_get_pk_algorithm(3) - Linux man page

## Name

gnutls_openpgp_key_get_pk_algorithm - This function returns the key's PublicKey algorithm

## Synopsis

**#include <gnutls/openpgp.h>**

**int gnutls_openpgp_key_get_pk_algorithm(gnutls_openpgp_key_t** *key* **, unsigned int *** *bits* **);**

## Arguments

gnutls_openpgp_key_t key
: is an OpenPGP key

unsigned int * bits
: if bits is non null it will hold the size of the parameters' in bits

## Description

This function will return the public key algorithm of an OpenPGP certificate.

If bits is non null, it should have enough size to hold the parameters size in bits. For RSA the bits returned is the modulus. For DSA the bits returned are of the public exponent.

Returns a member of the GNUTLS_PKAlgorithm enumeration on success, or a negative value on error.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>.

## Copyright

Copyright © 2004 Free Software Foundation.  
Permission is granted to make and distribute verbatim copies of this manual provided the copyright notice and this permission notice are preserved on all copies.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.