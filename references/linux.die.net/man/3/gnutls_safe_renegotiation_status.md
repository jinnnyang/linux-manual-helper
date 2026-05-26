---
title: gnutls_safe_renegotiation_status(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_safe_renegotiation_status"
---

# gnutls_safe_renegotiation_status(3) - Linux man page

## Name

gnutls_safe_renegotiation_status - API function

## Synopsis

**#include <gnutls/gnutls.h>**

**int gnutls_safe_renegotiation_status(gnutls_session_t** *session* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

## Description

Can be used to check whether safe renegotiation is being used in the current session.

## Returns

0 when safe renegotiation is not used and non zero when safe renegotiation is used.

## Since

2.10.0

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.