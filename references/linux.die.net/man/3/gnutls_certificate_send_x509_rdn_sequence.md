---
title: gnutls_certificate_send_x509_rdn_sequence(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_certificate_send_x509_rdn_sequence"
---

# gnutls_certificate_send_x509_rdn_sequence(3) - Linux man page

## Name

gnutls_certificate_send_x509_rdn_sequence - order gnutls to send or not the x.509 rdn sequence

## Synopsis

**#include <gnutls/gnutls.h>**

**void gnutls_certificate_send_x509_rdn_sequence(gnutls_session_t** *session* **, int** *status* **);**

## Arguments

gnutls_session_t session
: is a pointer to a **gnutls_session_t** structure.

int status
: is 0 or 1

## Description

If status is non zero, this function will order gnutls not to send the rdnSequence in the certificate request message. That is the server will not advertize it's trusted CAs to the peer. If status is zero then the default behaviour will take effect, which is to advertize the server's trusted CAs.

This function has no effect in clients, and in authentication methods other than certificate with X.509 certificates.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.