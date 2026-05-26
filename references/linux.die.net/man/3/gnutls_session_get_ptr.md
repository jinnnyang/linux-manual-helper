---
title: gnutls_session_get_ptr(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_session_get_ptr"
---

# gnutls_session_get_ptr(3) - Linux man page

## Name

gnutls_session_get_ptr - Get the user pointer from the session structure

## Synopsis

**#include <gnutls/gnutls.h>**

**void * gnutls_session_get_ptr(gnutls_session_t** *session* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

## Description

Get user pointer for session. Useful in callbacks. This is the pointer set with **gnutls_session_set_ptr()** .

## Returns

the user given pointer from the session structure, or **NULL** if it was never set.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.