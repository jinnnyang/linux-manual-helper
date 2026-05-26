---
title: gnutls_rsa_params_export_pkcs1(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_rsa_params_export_pkcs1"
---

# gnutls_rsa_params_export_pkcs1(3) - Linux man page

## Name

gnutls_rsa_params_export_pkcs1 - export RSA params to a pkcs1 structure

## Synopsis

**#include <gnutls/gnutls.h>**

**int gnutls_rsa_params_export_pkcs1(gnutls_rsa_params_t** *params* **, gnutls_x509_crt_fmt_t** *format* **, unsigned char *** *params_data* **, size_t *** *params_data_size* **);**

## Arguments

gnutls_rsa_params_t params
: Holds the RSA parameters

gnutls_x509_crt_fmt_t format
: the format of output params. One of PEM or DER.

unsigned char * params_data
: will contain a PKCS1 RSAPublicKey structure PEM or DER encoded

size_t * params_data_size
: holds the size of params_data (and will be replaced by the actual size of parameters)

## Description

This function will export the given RSA parameters to a PKCS1 RSAPublicKey structure. If the buffer provided is not long enough to hold the output, then GNUTLS_E_SHORT_MEMORY_BUFFER will be returned.

If the structure is PEM encoded, it will have a header of "BEGIN RSA PRIVATE KEY".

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