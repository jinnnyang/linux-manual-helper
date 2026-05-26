---
title: gnutls_session_get_client_random(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_session_get_client_random"
---

# gnutls_session_get_client_random(3) - Linux man page

## Name

gnutls_session_get_client_random - get the session's client random value

## Synopsis

**#include <gnutls/gnutls.h>**

**const void * gnutls_session_get_client_random(gnutls_session_t** *session* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

## Description

Return a pointer to the 32-byte client random field used in the session. The pointer must not be modified or deallocated.

If a client random value has not yet been established, the output will be garbage; in particular, a **NULL** return value should not be expected.

## Returns

pointer to client random data.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.