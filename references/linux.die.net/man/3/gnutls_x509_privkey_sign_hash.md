---
title: gnutls_x509_privkey_sign_hash(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_x509_privkey_sign_hash"
---

# gnutls_x509_privkey_sign_hash(3) - Linux man page

## Name

gnutls_x509_privkey_sign_hash - sign hash using the private key

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_privkey_sign_hash(gnutls_x509_privkey_t** *key* **, const gnutls_datum_t *** *hash* **, gnutls_datum_t *** *signature* **);**

## Arguments

gnutls_x509_privkey_t key
: Holds the key

const gnutls_datum_t * hash
: holds the data to be signed

gnutls_datum_t * signature
: will contain newly allocated signature

## Description

This function will sign the given hash using the private key. Do not use this function directly unless you know what it is. Typical signing requires the data to be hashed and stored in special formats (e.g. BER Digest-Info for RSA).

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