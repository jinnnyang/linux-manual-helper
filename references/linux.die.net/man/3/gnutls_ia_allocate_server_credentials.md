---
title: gnutls_ia_allocate_server_credentials(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_ia_allocate_server_credentials"
---

# gnutls_ia_allocate_server_credentials(3) - Linux man page

## Name

gnutls_ia_allocate_server_credentials - Used to allocate an gnutls_ia_server_credentials_t structure

## Synopsis

**#include <gnutls/extra.h>**

**int gnutls_ia_allocate_server_credentials(gnutls_ia_server_credentials_t *** *sc* **);**

## Arguments

gnutls_ia_server_credentials_t * sc
: is a pointer to a **gnutls_ia_server_credentials_t** structure.

## Description

This structure is complex enough to manipulate directly thus this helper function is provided in order to allocate it.

Adding this credential to a session will enable TLS/IA, and will require an Application Phase after the TLS handshake (if the client support TLS/IA). Use **gnutls_ia_require_inner_phase()** to toggle the TLS/IA mode.

## Returns

On success, **GNUTLS_E_SUCCESS** (0) is returned, otherwise an error code is returned.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.