---
title: gnutls_x509_crl_init(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_x509_crl_init"
---

# gnutls_x509_crl_init(3) - Linux man page

## Name

gnutls_x509_crl_init - initializes a #gnutls_x509_crl_t structure

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_crl_init(gnutls_x509_crl_t *** *crl* **);**

## Arguments

gnutls_x509_crl_t * crl
: The structure to be initialized

## Description

This function will initialize a CRL structure. CRL stands for Certificate Revocation List. A revocation list usually contains lists of certificate serial numbers that have been revoked by an Authority. The revocation lists are always signed with the authority's private key.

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