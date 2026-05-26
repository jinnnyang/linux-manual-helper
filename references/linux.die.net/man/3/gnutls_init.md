---
title: "gnutls_init(3): initialize session to null - Linux man page"
source: "https://linux.die.net/man/3/gnutls_init"
---

# gnutls_init(3) - Linux man page

## Name

gnutls_init - initialize the session to null (null encryption etc...).

## Synopsis

**#include <gnutls/gnutls.h>**

**int gnutls_init(gnutls_session_t *** *session* **, gnutls_connection_end_t** *con_end* **);**

## Arguments

gnutls_session_t * session
: is a pointer to a **gnutls_session_t** structure.

gnutls_connection_end_t con_end
: indicate if this session is to be used for server or client.

## Description

This function initializes the current session to null. Every session must be initialized before use, so internal structures can be allocated. This function allocates structures which can only be free'd by calling **gnutls_deinit()** . Returns zero on success.

*con_end* can be one of **GNUTLS_CLIENT** and **GNUTLS_SERVER** .

## Returns

**GNUTLS_E_SUCCESS** on success, or an error code.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.