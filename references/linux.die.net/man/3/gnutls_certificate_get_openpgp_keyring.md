---
title: gnutls_certificate_get_openpgp_keyring(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_certificate_get_openpgp_keyring"
---

# gnutls_certificate_get_openpgp_keyring(3) - Linux man page

## Name

gnutls_certificate_get_openpgp_keyring - export keyring from a #gnutls_certificate_credentials_t

## Synopsis

**#include <gnutls/gnutls.h>**

**void gnutls_certificate_get_openpgp_keyring(gnutls_certificate_credentials_t** *sc* **, gnutls_openpgp_keyring_t *** *keyring* **);**

## Arguments

gnutls_certificate_credentials_t sc
: is a **gnutls_certificate_credentials_t** structure.

gnutls_openpgp_keyring_t * keyring
: the exported keyring. Should be treated as constant

## Description

This function will export the OpenPGP keyring associated with the given credentials.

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