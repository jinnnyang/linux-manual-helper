---
title: gnutls_x509_crt_get_issuer_dn_oid(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_x509_crt_get_issuer_dn_oid"
---

# gnutls_x509_crt_get_issuer_dn_oid(3) - Linux man page

## Name

gnutls_x509_crt_get_issuer_dn_oid - This function returns the Certificate's issuer distinguished name OIDs

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_crt_get_issuer_dn_oid(gnutls_x509_crt_t** *cert* **, int** *indx* **, void *** *oid* **, size_t *** *sizeof_oid* **);**

## Arguments

gnutls_x509_crt_t cert
: should contain a **gnutls_x509_crt_t** structure

int indx
: This specifies which OID to return. Use zero to get the first one.

void * oid
: a pointer to a buffer to hold the OID (may be null)

size_t * sizeof_oid
: initially holds the size of *oid*

## Description

This function will extract the OIDs of the name of the Certificate issuer specified by the given index.

If *oid* is null then only the size will be filled.

## Returns

GNUTLS_E_SHORT_MEMORY_BUFFER if the provided buffer is not long enough, and in that case the *sizeof_oid will be updated with the required size. On success 0 is returned.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.