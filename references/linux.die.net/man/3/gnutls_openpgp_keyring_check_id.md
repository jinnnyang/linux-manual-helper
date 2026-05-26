---
title: gnutls_openpgp_keyring_check_id(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_openpgp_keyring_check_id"
---

# gnutls_openpgp_keyring_check_id(3) - Linux man page

## Name

gnutls_openpgp_keyring_check_id - Check if a key id exists in the keyring

## Synopsis

**#include <gnutls/openpgp.h>**

**int gnutls_openpgp_keyring_check_id(gnutls_openpgp_keyring_t** *ring* **, const gnutls_openpgp_keyid_t** *keyid* **, unsigned int** *flags* **);**

## Arguments

gnutls_openpgp_keyring_t ring
: holds the keyring to check against

const gnutls_openpgp_keyid_t keyid
: will hold the keyid to check for.

unsigned int flags
: unused (should be 0)

## Description

Check if a given key ID exists in the keyring.

## Returns

**GNUTLS_E_SUCCESS** on success (if keyid exists) and a negative error code on failure.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.