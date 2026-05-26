---
title: gnutls_ia_get_client_avp_ptr(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_ia_get_client_avp_ptr"
---

# gnutls_ia_get_client_avp_ptr(3) - Linux man page

## Name

gnutls_ia_get_client_avp_ptr - Returns the pointer which is sent to TLS/IA callback

## Synopsis

**#include <gnutls/extra.h>**

**void * gnutls_ia_get_client_avp_ptr(gnutls_ia_client_credentials_t** *cred* **);**

## Arguments

gnutls_ia_client_credentials_t cred
: is a **gnutls_ia_client_credentials_t** structure.

## Description

Returns the pointer that will be provided to the TLS/IA callback function as the first argument.

## Returns

The client callback data pointer.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.