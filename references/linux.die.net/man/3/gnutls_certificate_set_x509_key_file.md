---
title: gnutls_certificate_set_x509_key_file(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_certificate_set_x509_key_file"
---

# gnutls_certificate_set_x509_key_file(3) - Linux man page

## Name

gnutls_certificate_set_x509_key_file - Used to set keys in a gnutls_certificate_credentials_t structure

## Synopsis

**#include <gnutls/gnutls.h>**

**int gnutls_certificate_set_x509_key_file(gnutls_certificate_credentials_t** *res* **, const char *** *certfile* **, const char *** *keyfile* **, gnutls_x509_crt_fmt_t** *type* **);**

## Arguments

gnutls_certificate_credentials_t res
: is a **gnutls_certificate_credentials_t** structure.

const char * certfile
: is a file that containing the certificate list (path) for the specified private key, in PKCS7 format, or a list of certificates

const char * keyfile
: is a file that contains the private key

gnutls_x509_crt_fmt_t type
: is PEM or DER

## Description

This function sets a certificate/private key pair in the gnutls_certificate_credentials_t structure. This function may be called more than once (in case multiple keys/certificates exist for the server).

Currently only PKCS-1 encoded RSA and DSA private keys are accepted by this function.

## Returns

**GNUTLS_E_SUCCESS** on success, or an error code.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.