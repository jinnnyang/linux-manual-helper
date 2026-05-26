---
title: gnutls_set_default_export_priority(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_set_default_export_priority"
---

# gnutls_set_default_export_priority(3) - Linux man page

## Name

gnutls_set_default_export_priority - Sets some default priority on the cipher suites supported by gnutls.

## Synopsis

**#include <gnutls/gnutls.h>**

**int gnutls_set_default_export_priority(gnutls_session_t** *session* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

## Description

Sets some default priority on the ciphers, key exchange methods, macs and compression methods. This function also includes weak algorithms.

## this is the Same As Calling

gnutls_priority_set_direct (session, "EXPORT", NULL);

This function is kept around for backwards compatibility, but because of its wide use it is still fully supported. If you wish to allow users to provide a string that specify which ciphers to use (which is recommended), you should use **gnutls_priority_set_direct()** or **gnutls_priority_set()** instead.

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