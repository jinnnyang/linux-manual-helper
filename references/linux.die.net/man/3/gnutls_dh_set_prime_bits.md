---
title: gnutls_dh_set_prime_bits(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_dh_set_prime_bits"
---

# gnutls_dh_set_prime_bits(3) - Linux man page

## Name

gnutls_dh_set_prime_bits - Used to set the bits for a DH ciphersuite

## Synopsis

**#include <gnutls/gnutls.h>**

**void gnutls_dh_set_prime_bits(gnutls_session_t** *session* **, unsigned int** *bits* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

unsigned int bits
: is the number of bits

## Description

This function sets the number of bits, for use in an Diffie-Hellman key exchange. This is used both in DH ephemeral and DH anonymous cipher suites. This will set the minimum size of the prime that will be used for the handshake.

In the client side it sets the minimum accepted number of bits. If a server sends a prime with less bits than that **GNUTLS_E_DH_PRIME_UNACCEPTABLE** will be returned by the handshake.

This function has no effect in server side.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.