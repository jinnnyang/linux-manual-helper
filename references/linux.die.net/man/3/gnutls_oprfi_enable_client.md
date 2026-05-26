---
title: "gnutls_oprfi_enable_client(3): API function - Linux man page"
source: "https://linux.die.net/man/3/gnutls_oprfi_enable_client"
---

# gnutls_oprfi_enable_client(3) - Linux man page

## Name

gnutls_oprfi_enable_client - API function

## Synopsis

**#include <gnutls/gnutls.h>**

**void gnutls_oprfi_enable_client(gnutls_session_t** *session* **, size_t** *len* **, unsigned char *** *data* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

size_t len
: length of Opaque PRF data to use in client.

unsigned char * data
: Opaque PRF data to use in client.

## Description

Request that the client should attempt to negotiate the Opaque PRF Input TLS extension, using the given data as the client's Opaque PRF input.

The data is copied into the session context after this call, so you may de-allocate it immediately after calling this function.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.