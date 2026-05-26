---
title: "gnutls_openpgp_key_get_id(3): Gets keyID - Linux man page"
source: "https://linux.die.net/man/3/gnutls_openpgp_key_get_id"
---

# gnutls_openpgp_key_get_id(3) - Linux man page

## Name

gnutls_openpgp_key_get_id - Gets the keyID

## Synopsis

**#include <gnutls/openpgp.h>**

**int gnutls_openpgp_key_get_id(gnutls_openpgp_key_t** *key* **, unsigned char** *keyid[8]* **);**

## Arguments

gnutls_openpgp_key_t key
: the structure that contains the OpenPGP public key.

unsigned char keyid[8]

## Description

Returns the 64-bit keyID of the OpenPGP key.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>.

## Copyright

Copyright © 2004 Free Software Foundation.  
Permission is granted to make and distribute verbatim copies of this manual provided the copyright notice and this permission notice are preserved on all copies.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.