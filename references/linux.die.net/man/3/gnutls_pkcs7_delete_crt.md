---
title: gnutls_pkcs7_delete_crt(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_pkcs7_delete_crt"
---

# gnutls_pkcs7_delete_crt(3) - Linux man page

## Name

gnutls_pkcs7_delete_crt - deletes a certificate from a PKCS7 certificate set

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_pkcs7_delete_crt(gnutls_pkcs7_t** *pkcs7* **, int** *indx* **);**

## Arguments

gnutls_pkcs7_t pkcs7
: should contain a gnutls_pkcs7_t structure

int indx
: the index of the certificate to delete

## Description

This function will delete a certificate from a PKCS7 or RFC2630 certificate set. Index starts from 0. Returns 0 on success.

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