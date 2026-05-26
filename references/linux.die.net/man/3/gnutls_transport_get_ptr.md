---
title: gnutls_transport_get_ptr(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_transport_get_ptr"
---

# gnutls_transport_get_ptr(3) - Linux man page

## Name

gnutls_transport_get_ptr - Used to return the first argument of the transport functions

## Synopsis

**#include <gnutls/gnutls.h>**

**gnutls_transport_ptr_t gnutls_transport_get_ptr(gnutls_session_t** *session* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

## Description

Used to get the first argument of the transport function (like PUSH and PULL). This must have been set using **gnutls_transport_set_ptr()** .

## Returns

first argument of the transport function.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.