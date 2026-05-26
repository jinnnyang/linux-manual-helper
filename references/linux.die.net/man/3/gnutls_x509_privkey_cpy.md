---
title: "gnutls_x509_privkey_cpy(3): copy private key - Linux man page"
source: "https://linux.die.net/man/3/gnutls_x509_privkey_cpy"
---

# gnutls_x509_privkey_cpy(3) - Linux man page

## Name

gnutls_x509_privkey_cpy - copy a private key

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_privkey_cpy(gnutls_x509_privkey_t** *dst* **, gnutls_x509_privkey_t** *src* **);**

## Arguments

gnutls_x509_privkey_t dst
: The destination key, which should be initialized.

gnutls_x509_privkey_t src
: The source key

## Description

This function will copy a private key from source to destination key.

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