---
title: "gnutls_x509_dn_get_rdn_ava(3): API function - Linux man page"
source: "https://linux.die.net/man/3/gnutls_x509_dn_get_rdn_ava"
---

# gnutls_x509_dn_get_rdn_ava(3) - Linux man page

## Name

gnutls_x509_dn_get_rdn_ava - API function

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_dn_get_rdn_ava(gnutls_x509_dn_t** *dn* **, int** *irdn* **, int** *iava* **, gnutls_x509_ava_st *** *ava* **);**

## Arguments

gnutls_x509_dn_t dn
: input variable with opaque DN pointer

int irdn
: index of RDN

int iava
: index of AVA.

gnutls_x509_ava_st * ava
: Pointer to structure which will hold output information.

## Description

Get pointers to data within the DN.

Note that *ava* will contain pointers into the *dn* structure, so you should not modify any data or deallocate it. Note also that the DN in turn points into the original certificate structure, and thus you may not deallocate the certificate and continue to access *dn* .

## Returns

Returns 0 on success, or an error code.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.