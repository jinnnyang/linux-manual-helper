---
title: gnutls_pkcs7_get_crl_raw(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_pkcs7_get_crl_raw"
---

# gnutls_pkcs7_get_crl_raw(3) - Linux man page

## Name

gnutls_pkcs7_get_crl_raw - returns a crl in a PKCS7 crl set

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_pkcs7_get_crl_raw(gnutls_pkcs7_t** *pkcs7* **, int** *indx* **, void *** *crl* **, size_t *** *crl_size* **);**

## Arguments

gnutls_pkcs7_t pkcs7
: should contain a **gnutls_pkcs7_t** structure

int indx
: contains the index of the crl to extract

void * crl
: the contents of the crl will be copied there (may be null)

size_t * crl_size
: should hold the size of the crl

## Description

This function will return a crl of the PKCS7 or RFC2630 crl set.

## Returns

On success, **GNUTLS_E_SUCCESS** is returned, otherwise a negative error value. If the provided buffer is not long enough, then *crl_size* is updated and **GNUTLS_E_SHORT_MEMORY_BUFFER** is returned. After the last crl has been read **GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE** will be returned.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.