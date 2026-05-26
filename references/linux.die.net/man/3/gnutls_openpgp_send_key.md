---
title: gnutls_openpgp_send_key(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_openpgp_send_key"
---

# gnutls_openpgp_send_key(3) - Linux man page

## Name

gnutls_openpgp_send_key - This function will order gnutls to send the openpgp fingerprint instead of the key

## Synopsis

**#include <gnutls/gnutls.h>**

**void gnutls_openpgp_send_key(gnutls_session_t** *session* **, gnutls_openpgp_key_status_t** *status* **);**

## Arguments

gnutls_session_t session
: is a pointer to a **gnutls_session_t** structure.

gnutls_openpgp_key_status_t status
: is one of OPENPGP_KEY, or OPENPGP_KEY_FINGERPRINT

## Description

This function will order gnutls to send the key fingerprint instead of the key in the initial handshake procedure. This should be used with care and only when there is indication or knowledge that the server can obtain the client's key.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>.

## Copyright

Copyright © 2004 Free Software Foundation.  
Permission is granted to make and distribute verbatim copies of this manual provided the copyright notice and this permission notice are preserved on all copies.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.