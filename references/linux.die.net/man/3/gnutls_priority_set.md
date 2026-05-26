---
title: gnutls_priority_set(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_priority_set"
---

# gnutls_priority_set(3) - Linux man page

## Name

gnutls_priority_set - Sets priorities for the cipher suites supported by gnutls.

## Synopsis

**#include <gnutls/gnutls.h>**

**int gnutls_priority_set(gnutls_session_t** *session* **, gnutls_priority_t** *priority* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

gnutls_priority_t priority
: is a **gnutls_priority_t** structure.

## Description

Sets the priorities to use on the ciphers, key exchange methods, macs and compression methods.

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