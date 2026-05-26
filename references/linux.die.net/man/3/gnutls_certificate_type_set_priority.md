---
title: gnutls_certificate_type_set_priority(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_certificate_type_set_priority"
---

# gnutls_certificate_type_set_priority(3) - Linux man page

## Name

gnutls_certificate_type_set_priority - Sets the priority on the certificate types supported by gnutls.

## Synopsis

**#include <gnutls/gnutls.h>**

**int gnutls_certificate_type_set_priority(gnutls_session_t** *session* **, const int *** *list* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

const int * list
: is a 0 terminated list of gnutls_certificate_type_t elements.

## Description

Sets the priority on the certificate types supported by gnutls. Priority is higher for elements specified before others. After specifying the types you want, you must append a 0. Note that the certificate type priority is set on the client. The server does not use the cert type priority except for disabling types that were not specified.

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