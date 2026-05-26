---
title: gnutls_pkcs12_import(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_pkcs12_import"
---

# gnutls_pkcs12_import(3) - Linux man page

## Name

gnutls_pkcs12_import - This function will import a DER or PEM encoded PKCS12 structure

## Synopsis

**#include <gnutls/pkcs12.h>**

**int gnutls_pkcs12_import(gnutls_pkcs12_t** *pkcs12* **, const gnutls_datum_t *** *data* **, gnutls_x509_crt_fmt_t** *format* **, unsigned int** *flags* **);**

## Arguments

gnutls_pkcs12_t pkcs12
: The structure to store the parsed PKCS12.

const gnutls_datum_t * data
: The DER or PEM encoded PKCS12.

gnutls_x509_crt_fmt_t format
: One of DER or PEM

unsigned int flags
: an ORed sequence of gnutls_privkey_pkcs8_flags

## Description

This function will convert the given DER or PEM encoded PKCS12 to the native gnutls_pkcs12_t format. The output will be stored in 'pkcs12'.

If the PKCS12 is PEM encoded it should have a header of "PKCS12".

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