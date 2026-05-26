---
title: gnutls_server_name_set(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_server_name_set"
---

# gnutls_server_name_set(3) - Linux man page

## Name

gnutls_server_name_set - set a name indicator to be sent as an extension

## Synopsis

**#include <gnutls/gnutls.h>**

**int gnutls_server_name_set(gnutls_session_t** *session* **, gnutls_server_name_type_t** *type* **, const void *** *name* **, size_t** *name_length* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

gnutls_server_name_type_t type
: specifies the indicator type

const void * name
: is a string that contains the server name.

size_t name_length
: holds the length of name

## Description

This function is to be used by clients that want to inform (via a TLS extension mechanism) the server of the name they connected to. This should be used by clients that connect to servers that do virtual hosting.

The value of *name* depends on the *ind* type. In case of GNUTLS_NAME_DNS, an ASCII or UTF-8 null terminated string, without the trailing dot, is expected. IPv4 or IPv6 addresses are not permitted.

## Returns

On success, **GNUTLS_E_SUCCESS** (zero) is returned, otherwise an error code is returned.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.