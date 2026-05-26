---
title: gnutls_auth_get_type(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_auth_get_type"
---

# gnutls_auth_get_type(3) - Linux man page

## Name

gnutls_auth_get_type - Returns the type of credentials for the current authentication schema.

## Synopsis

**#include <gnutls/gnutls.h>**

**gnutls_credentials_type_t gnutls_auth_get_type(gnutls_session_t** *session* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

## Description

Returns type of credentials for the current authentication schema. The returned information is to be used to distinguish the function used to access authentication data.

Eg. for CERTIFICATE ciphersuites (key exchange algorithms: **GNUTLS_KX_RSA** , **GNUTLS_KX_DHE_RSA** ), the same function are to be used to access the authentication data.

## Returns

The type of credentials for the current authentication schema, a **gnutls_credentials_type_t** type.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.