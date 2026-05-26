---
title: gnutls_x509_crl_get_authority_key_id(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_x509_crl_get_authority_key_id"
---

# gnutls_x509_crl_get_authority_key_id(3) - Linux man page

## Name

gnutls_x509_crl_get_authority_key_id - get the CRL authority's identifier

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_crl_get_authority_key_id(gnutls_x509_crl_t** *crl* **, void *** *ret* **, size_t *** *ret_size* **, unsigned int *** *critical* **);**

## Arguments

gnutls_x509_crl_t crl
: should contain a **gnutls_x509_crl_t** structure

void * ret
: The place where the identifier will be copied

size_t * ret_size
: Holds the size of the result field.

unsigned int * critical
: will be non zero if the extension is marked as critical (may be null)

## Description

This function will return the CRL authority's key identifier. This is obtained by the X.509 Authority Key identifier extension field (2.5.29.35). Note that this function only returns the keyIdentifier field of the extension.

## Returns

On success, **GNUTLS_E_SUCCESS** is returned, otherwise a negative value in case of an error.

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