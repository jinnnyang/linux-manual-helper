---
title: gnutls_dh_get_peers_public_bits(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_dh_get_peers_public_bits"
---

# gnutls_dh_get_peers_public_bits(3) - Linux man page

## Name

gnutls_dh_get_peers_public_bits - return the bits used in DH authentication

## Synopsis

**#include <gnutls/gnutls.h>**

**int gnutls_dh_get_peers_public_bits(gnutls_session_t** *session* **);**

## Arguments

gnutls_session_t session
: is a gnutls session

## Description

Get the Diffie-Hellman public key bit size. Can be used for both anonymous and ephemeral Diffie-Hellman.

## Returns

the public key bit size used in the last Diffie-Hellman authentication with the peer, or a negative value in case of error.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.