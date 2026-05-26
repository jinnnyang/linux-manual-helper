---
title: gnutls_x509_crl_verify(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_x509_crl_verify"
---

# gnutls_x509_crl_verify(3) - Linux man page

## Name

gnutls_x509_crl_verify - This function verifies the given crl against a given trusted one

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_crl_verify(gnutls_x509_crl_t** *crl* **, const gnutls_x509_crt_t *** *CA_list* **, int** *CA_list_length* **, unsigned int** *flags* **, unsigned int *** *verify* **);**

## Arguments

gnutls_x509_crl_t crl
: is the crl to be verified

const gnutls_x509_crt_t * CA_list
: is a certificate list that is considered to be trusted one

int CA_list_length
: holds the number of CA certificates in CA_list

unsigned int flags
: Flags that may be used to change the verification algorithm. Use OR of the gnutls_certificate_verify_flags enumerations.

unsigned int * verify
: will hold the crl verification output.

## Description

This function will try to verify the given crl and return its status. See **gnutls_x509_crt_list_verify()** for a detailed description of return values.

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