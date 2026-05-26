---
title: gnutls_db_get_ptr(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_db_get_ptr"
---

# gnutls_db_get_ptr(3) - Linux man page

## Name

gnutls_db_get_ptr - Returns the pointer which is sent to db functions

## Synopsis

**#include <gnutls/gnutls.h>**

**void * gnutls_db_get_ptr(gnutls_session_t** *session* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

## Description

Get db function pointer.

## Returns

the pointer that will be sent to db store, retrieve and delete functions, as the first argument.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.