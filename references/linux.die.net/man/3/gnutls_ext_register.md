---
title: gnutls_ext_register(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_ext_register"
---

# gnutls_ext_register(3) - Linux man page

## Name

gnutls_ext_register - Register a handler for a TLS extension

## Synopsis

**#include <gnutls/gnutls.h>**

**int gnutls_ext_register(int** *type* **, const char *** *name* **, gnutls_ext_parse_type_t** *parse_type* **, gnutls_ext_recv_func** *recv_func* **, gnutls_ext_send_func** *send_func* **);**

## Arguments

int type
: the 16-bit integer referring to the extension type

const char * name
: human printable name of the extension used for debugging

gnutls_ext_parse_type_t parse_type
: either **GNUTLS_EXT_TLS** or **GNUTLS_EXT_APPLICATION** .

gnutls_ext_recv_func recv_func
: a function to receive extension data

gnutls_ext_send_func send_func
: a function to send extension data

## Description

This function is used to register a new TLS extension handler.

## Returns

**GNUTLS_E_SUCCESS** on success, or an error code.

## Since

2.6.0

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.