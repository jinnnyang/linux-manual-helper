---
title: gnutls_openpgp_key_get_expiration_time(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_openpgp_key_get_expiration_time"
---

# gnutls_openpgp_key_get_expiration_time(3) - Linux man page

## Name

gnutls_openpgp_key_get_expiration_time - Extract the expire date

## Synopsis

**#include <gnutls/openpgp.h>**

**time_t gnutls_openpgp_key_get_expiration_time(gnutls_openpgp_key_t** *key* **);**

## Arguments

gnutls_openpgp_key_t key
: the structure that contains the OpenPGP public key.

## Description

Returns the time when the OpenPGP key expires. A value of '0' means that the key doesn't expire at all.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>.

## Copyright

Copyright © 2004 Free Software Foundation.  
Permission is granted to make and distribute verbatim copies of this manual provided the copyright notice and this permission notice are preserved on all copies.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.