---
title: gnutls_openpgp_key_verify_self(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_openpgp_key_verify_self"
---

# gnutls_openpgp_key_verify_self(3) - Linux man page

## Name

gnutls_openpgp_key_verify_self - Verify the self signature on the key

## Synopsis

**#include <gnutls/openpgp.h>**

**int gnutls_openpgp_key_verify_self(gnutls_openpgp_key_t** *key* **, unsigned int** *flags* **, unsigned int *** *verify* **);**

## Arguments

gnutls_openpgp_key_t key
: the structure that holds the key.

unsigned int flags
: unused (should be 0)

unsigned int * verify
: will hold the key verification output.

## Description

Verifies the self signature in the key. The key verification output will be put in *verify* and will be one or more of the gnutls_certificate_status_t enumerated elements bitwise or'd.

## Gnutls_cert_invalid

The self signature on the key is invalid.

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