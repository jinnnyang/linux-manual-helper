---
title: gnutls_certificate_get_ours(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_certificate_get_ours"
---

# gnutls_certificate_get_ours(3) - Linux man page

## Name

gnutls_certificate_get_ours - return the raw certificate sent in the last handshake

## Synopsis

**#include <gnutls/gnutls.h>**

**const gnutls_datum_t * gnutls_certificate_get_ours(gnutls_session_t** *session* **);**

## Arguments

gnutls_session_t session
: is a gnutls session

## Description

Get the certificate as sent to the peer, in the last handshake. These certificates are in raw format. In X.509 this is a certificate list. In OpenPGP this is a single certificate.

## Returns

return a pointer to a **gnutls_datum_t** containing our certificates, or **NULL** in case of an error or if no certificate was used.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.