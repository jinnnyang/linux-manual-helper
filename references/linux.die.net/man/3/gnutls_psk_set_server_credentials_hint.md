---
title: gnutls_psk_set_server_credentials_hint(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_psk_set_server_credentials_hint"
---

# gnutls_psk_set_server_credentials_hint(3) - Linux man page

## Name

gnutls_psk_set_server_credentials_hint - Set a identity hint, in a %gnutls_psk_server_credentials_t structure

## Synopsis

**#include <gnutls/gnutls.h>**

**int gnutls_psk_set_server_credentials_hint(gnutls_psk_server_credentials_t** *res* **, const char *** *hint* **);**

## Arguments

gnutls_psk_server_credentials_t res
: is a **gnutls_psk_server_credentials_t** structure.

const char * hint
: is the PSK identity hint string

## Description

This function sets the identity hint, in a **gnutls_psk_server_credentials_t** structure. This hint is sent to the client to help it chose a good PSK credential (i.e., username and password).

## Returns

**GNUTLS_E_SUCCESS** on success, or an error code.

## Since

2.4.0

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.