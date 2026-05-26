---
title: gnutls_x509_crt_set_proxy_dn(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_x509_crt_set_proxy_dn"
---

# gnutls_x509_crt_set_proxy_dn(3) - Linux man page

## Name

gnutls_x509_crt_set_proxy_dn - Set Proxy Certificate subject's distinguished name

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_crt_set_proxy_dn(gnutls_x509_crt_t** *crt* **, gnutls_x509_crt_t** *eecrt* **, unsigned int** *raw_flag* **, const void *** *name* **, unsigned int** *sizeof_name* **);**

## Arguments

gnutls_x509_crt_t crt
: a gnutls_x509_crt_t structure with the new proxy cert

gnutls_x509_crt_t eecrt
: the end entity certificate that will be issuing the proxy

unsigned int raw_flag
: must be 0, or 1 if the CN is DER encoded

const void * name
: a pointer to the CN name, may be NULL (but MUST then be added later)

unsigned int sizeof_name
: holds the size of *name*

## Description

This function will set the subject in *crt* to the end entity's *eecrt* subject name, and add a single Common Name component *name* of size *sizeof_name* . This corresponds to the required proxy certificate naming style. Note that if *name* is **NULL** , you MUST set it later by using **gnutls_x509_crt_set_dn_by_oid()** or similar.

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