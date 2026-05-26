---
title: "gnutls_x509_dn_import(3): API function - Linux man page"
source: "https://linux.die.net/man/3/gnutls_x509_dn_import"
---

# gnutls_x509_dn_import(3) - Linux man page

## Name

gnutls_x509_dn_import - API function

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_dn_import(gnutls_x509_dn_t** *dn* **, const gnutls_datum_t *** *data* **);**

## Arguments

gnutls_x509_dn_t dn
: the structure that will hold the imported DN

const gnutls_datum_t * data
: should contain a DER encoded RDN sequence

## Description

This function parses an RDN sequence and stores the result to a **gnutls_x509_dn_t** structure. The structure must have been initialized with **gnutls_x509_dn_init()** . You may use **gnutls_x509_dn_get_rdn_ava()** to decode the DN.

## Returns

On success, **GNUTLS_E_SUCCESS** is returned, otherwise a negative error value.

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