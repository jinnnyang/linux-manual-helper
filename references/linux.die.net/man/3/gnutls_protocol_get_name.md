---
title: gnutls_protocol_get_name(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_protocol_get_name"
---

# gnutls_protocol_get_name(3) - Linux man page

## Name

gnutls_protocol_get_name - Returns a string with the name of the specified SSL/TLS version

## Synopsis

**#include <gnutls/gnutls.h>**

**const char * gnutls_protocol_get_name(gnutls_protocol_t** *version* **);**

## Arguments

gnutls_protocol_t version
: is a (gnutls) version number

## Description

Convert a **gnutls_protocol_t** value to a string.

## Returns

a string that contains the name of the specified TLS version (e.g., "TLS1.0"), or **NULL** .

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.