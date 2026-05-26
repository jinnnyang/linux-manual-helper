---
title: "gnutls_sign_callback_get(3): API function - Linux man page"
source: "https://linux.die.net/man/3/gnutls_sign_callback_get"
---

# gnutls_sign_callback_get(3) - Linux man page

## Name

gnutls_sign_callback_get - API function

## Synopsis

**#include <gnutls/gnutls.h>**

**gnutls_sign_func gnutls_sign_callback_get(gnutls_session_t** *session* **, void **** *userdata* **);**

## Arguments

gnutls_session_t session
: is a gnutls session

void ** userdata
: if non- **NULL** , will be set to abstract callback pointer.

## Description

Retrieve the callback function, and its userdata pointer.

## Returns

The function pointer set by **gnutls_sign_callback_set()** , or if not set, **NULL** .

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.