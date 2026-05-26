---
title: gnutls_certificate_set_x509_crl(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_certificate_set_x509_crl"
---

# gnutls_certificate_set_x509_crl(3) - Linux man page

## Name

gnutls_certificate_set_x509_crl - Used to add CRLs in a gnutls_certificate_credentials_t structure

## Synopsis

**#include <gnutls/gnutls.h>**

**int gnutls_certificate_set_x509_crl(gnutls_certificate_credentials_t** *res* **, gnutls_x509_crl_t *** *crl_list* **, int** *crl_list_size* **);**

## Arguments

gnutls_certificate_credentials_t res
: is a **gnutls_certificate_credentials_t** structure.

gnutls_x509_crl_t * crl_list
: is a list of trusted CRLs. They should have been verified before.

int crl_list_size
: holds the size of the crl_list

## Description

This function adds the trusted CRLs in order to verify client or server certificates. In case of a client this is not required to be called if the certificates are not verified using **gnutls_certificate_verify_peers2()** . This function may be called multiple times.

## Returns

**GNUTLS_E_SUCCESS** on success, or an error code.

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