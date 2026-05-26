---
title: gnutls_certificate_get_peers(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_certificate_get_peers"
---

# gnutls_certificate_get_peers(3) - Linux man page

## Name

gnutls_certificate_get_peers - return the peer's raw certificate

## Synopsis

**#include <gnutls/gnutls.h>**

**const gnutls_datum_t * gnutls_certificate_get_peers(gnutls_session_t** *session* **, unsigned int *** *list_size* **);**

## Arguments

gnutls_session_t session
: is a gnutls session

unsigned int * list_size
: is the length of the certificate list

## Description

Get the peer's raw certificate (chain) as sent by the peer. These certificates are in raw format (DER encoded for X.509). In case of a X.509 then a certificate list may be present. The first certificate in the list is the peer's certificate, following the issuer's certificate, then the issuer's issuer etc.

In case of OpenPGP keys a single key will be returned in raw format.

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