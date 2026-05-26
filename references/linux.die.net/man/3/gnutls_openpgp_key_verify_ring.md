---
title: gnutls_openpgp_key_verify_ring(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_openpgp_key_verify_ring"
---

# gnutls_openpgp_key_verify_ring(3) - Linux man page

## Name

gnutls_openpgp_key_verify_ring - Verify all signatures in the key

## Synopsis

**#include <gnutls/openpgp.h>**

**int gnutls_openpgp_key_verify_ring(gnutls_openpgp_key_t** *key* **, gnutls_openpgp_keyring_t** *keyring* **, unsigned int** *flags* **, unsigned int *** *verify* **);**

## Arguments

gnutls_openpgp_key_t key
: the structure that holds the key.

gnutls_openpgp_keyring_t keyring
: holds the keyring to check against

unsigned int flags
: unused (should be 0)

unsigned int * verify
: will hold the certificate verification output.

## Description

Verify all signatures in the key, using the given set of keys (keyring).

The key verification output will be put in *verify* and will be one or more of the gnutls_certificate_status_t enumerated elements bitwise or'd.

## Gnutls_cert_invalid

A signature on the key is invalid.

## Gnutls_cert_revoked

The key has been revoked.

Note that this function does not verify using any "web of trust". You may use GnuPG for that purpose, or any other external PGP application.

Returns 0 on success.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>.

## Copyright

Copyright © 2004 Free Software Foundation.  
Permission is granted to make and distribute verbatim copies of this manual provided the copyright notice and this permission notice are preserved on all copies.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.