---
title: gnutls_rsa_params_import_pkcs1(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_rsa_params_import_pkcs1"
---

# gnutls_rsa_params_import_pkcs1(3) - Linux man page

## Name

gnutls_rsa_params_import_pkcs1 - import RSA params from a pkcs1 structure

## Synopsis

**#include <gnutls/gnutls.h>**

**int gnutls_rsa_params_import_pkcs1(gnutls_rsa_params_t** *params* **, const gnutls_datum_t *** *pkcs1_params* **, gnutls_x509_crt_fmt_t** *format* **);**

## Arguments

gnutls_rsa_params_t params
: A structure where the parameters will be copied to

const gnutls_datum_t * pkcs1_params
: should contain a PKCS1 RSAPublicKey structure PEM or DER encoded

gnutls_x509_crt_fmt_t format
: the format of params. PEM or DER.

## Description

This function will extract the RSAPublicKey found in a PKCS1 formatted structure.

If the structure is PEM encoded, it should have a header of "BEGIN RSA PRIVATE KEY".

## Returns

**GNUTLS_E_SUCCESS** on success, or an negative error code.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.