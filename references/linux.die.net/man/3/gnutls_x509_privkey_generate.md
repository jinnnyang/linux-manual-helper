---
title: gnutls_x509_privkey_generate(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_x509_privkey_generate"
---

# gnutls_x509_privkey_generate(3) - Linux man page

## Name

gnutls_x509_privkey_generate - generate a private key

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_privkey_generate(gnutls_x509_privkey_t** *key* **, gnutls_pk_algorithm_t** *algo* **, unsigned int** *bits* **, unsigned int** *flags* **);**

## Arguments

gnutls_x509_privkey_t key
: should contain a **gnutls_x509_privkey_t** structure

gnutls_pk_algorithm_t algo
: is one of RSA or DSA.

unsigned int bits
: the size of the modulus

unsigned int flags
: unused for now. Must be 0.

## Description

This function will generate a random private key. Note that this function must be called on an empty private key.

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