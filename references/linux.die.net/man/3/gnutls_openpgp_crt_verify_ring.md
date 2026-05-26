---
title: gnutls_openpgp_crt_verify_ring(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_openpgp_crt_verify_ring"
---

# gnutls_openpgp_crt_verify_ring(3) - Linux man page

## Name

gnutls_openpgp_crt_verify_ring - Verify all signatures in the key

## Synopsis

**#include <gnutls/openpgp.h>**

**int gnutls_openpgp_crt_verify_ring(gnutls_openpgp_crt_t** *key* **, gnutls_openpgp_keyring_t** *keyring* **, unsigned int** *flags* **, unsigned int *** *verify* **);**

## Arguments

gnutls_openpgp_crt_t key
: the structure that holds the key.

gnutls_openpgp_keyring_t keyring
: holds the keyring to check against

unsigned int flags
: unused (should be 0)

unsigned int * verify
: will hold the certificate verification output.

## Description

Verify all signatures in the key, using the given set of keys (keyring).

The key verification output will be put in *verify* and will be one or more of the **gnutls_certificate_status_t** enumerated elements bitwise or'd.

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