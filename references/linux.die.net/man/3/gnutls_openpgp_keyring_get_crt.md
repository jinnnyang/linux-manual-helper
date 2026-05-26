---
title: gnutls_openpgp_keyring_get_crt(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_openpgp_keyring_get_crt"
---

# gnutls_openpgp_keyring_get_crt(3) - Linux man page

## Name

gnutls_openpgp_keyring_get_crt - export an openpgp certificate from a keyring

## Synopsis

**#include <gnutls/openpgp.h>**

**int gnutls_openpgp_keyring_get_crt(gnutls_openpgp_keyring_t** *ring* **, unsigned int** *idx* **, gnutls_openpgp_crt_t *** *cert* **);**

## Arguments

gnutls_openpgp_keyring_t ring
: Holds the keyring.

unsigned int idx
: the index of the certificate to export

gnutls_openpgp_crt_t * cert
: An uninitialized **gnutls_openpgp_crt_t** structure

## Description

This function will extract an OpenPGP certificate from the given keyring. If the index given is out of range **GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE** will be returned. The returned structure needs to be deinited.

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