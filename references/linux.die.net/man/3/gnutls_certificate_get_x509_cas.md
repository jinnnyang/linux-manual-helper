---
title: gnutls_certificate_get_x509_cas(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_certificate_get_x509_cas"
---

# gnutls_certificate_get_x509_cas(3) - Linux man page

## Name

gnutls_certificate_get_x509_cas - Used to export all the CAs from a gnutls_certificate_credentials_t structure

## Synopsis

**#include <gnutls/gnutls.h>**

**void gnutls_certificate_get_x509_cas(gnutls_certificate_credentials_t** *sc* **, gnutls_x509_crt_t **** *x509_ca_list* **, unsigned int *** *ncas* **);**

## Arguments

gnutls_certificate_credentials_t sc
: is a **gnutls_certificate_credentials_t** structure.

gnutls_x509_crt_t ** x509_ca_list
: will point to the CA list. Should be treated as constant

unsigned int * ncas
: the number of CAs

## Description

This function will export all the CAs associated with the given credentials.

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