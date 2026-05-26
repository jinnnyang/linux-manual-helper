---
title: gnutls_certificate_server_set_request(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_certificate_server_set_request"
---

# gnutls_certificate_server_set_request(3) - Linux man page

## Name

gnutls_certificate_server_set_request - Used to set whether to request a client certificate

## Synopsis

**#include <gnutls/gnutls.h>**

**void gnutls_certificate_server_set_request(gnutls_session_t** *session* **, gnutls_certificate_request_t** *req* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

gnutls_certificate_request_t req
: is one of GNUTLS_CERT_REQUEST, GNUTLS_CERT_REQUIRE

## Description

This function specifies if we (in case of a server) are going to send a certificate request message to the client. If *req* is GNUTLS_CERT_REQUIRE then the server will return an error if the peer does not provide a certificate. If you do not call this function then the client will not be asked to send a certificate.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.