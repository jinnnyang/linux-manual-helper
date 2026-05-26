---
title: gnutls_openpgp_send_cert(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_openpgp_send_cert"
---

# gnutls_openpgp_send_cert(3) - Linux man page

## Name

gnutls_openpgp_send_cert - order gnutls to send the openpgp fingerprint instead of the key

## Synopsis

**#include <gnutls/gnutls.h>**

**void gnutls_openpgp_send_cert(gnutls_session_t** *session* **, gnutls_openpgp_crt_status_t** *status* **);**

## Arguments

gnutls_session_t session
: is a pointer to a **gnutls_session_t** structure.

gnutls_openpgp_crt_status_t status
: is one of GNUTLS_OPENPGP_CERT, or GNUTLS_OPENPGP_CERT_FINGERPRINT

## Description

This function will order gnutls to send the key fingerprint instead of the key in the initial handshake procedure. This should be used with care and only when there is indication or knowledge that the server can obtain the client's key.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.