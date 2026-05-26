---
title: gnutls_openpgp_set_recv_key_function(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_openpgp_set_recv_key_function"
---

# gnutls_openpgp_set_recv_key_function(3) - Linux man page

## Name

gnutls_openpgp_set_recv_key_function - Used to set a key retrieval callback for PGP keys

## Synopsis

**#include <gnutls/openpgp.h>**

**void gnutls_openpgp_set_recv_key_function(gnutls_session_t** *session* **, gnutls_openpgp_recv_key_func** *func* **);**

## Arguments

gnutls_session_t session
: a TLS session

gnutls_openpgp_recv_key_func func
: the callback

## Description

This funtion will set a key retrieval function for OpenPGP keys. This callback is only useful in server side, and will be used if the peer sent a key fingerprint instead of a full key.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.