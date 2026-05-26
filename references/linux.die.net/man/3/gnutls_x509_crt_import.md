---
title: gnutls_x509_crt_import(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_x509_crt_import"
---

# gnutls_x509_crt_import(3) - Linux man page

## Name

gnutls_x509_crt_import - This function will import a DER or PEM encoded Certificate

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_crt_import(gnutls_x509_crt_t** *cert* **, const gnutls_datum_t *** *data* **, gnutls_x509_crt_fmt_t** *format* **);**

## Arguments

gnutls_x509_crt_t cert
: The structure to store the parsed certificate.

const gnutls_datum_t * data
: The DER or PEM encoded certificate.

gnutls_x509_crt_fmt_t format
: One of DER or PEM

## Description

This function will convert the given DER or PEM encoded Certificate to the native gnutls_x509_crt_t format. The output will be stored in *cert* .

If the Certificate is PEM encoded it should have a header of "X509 CERTIFICATE", or "CERTIFICATE".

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