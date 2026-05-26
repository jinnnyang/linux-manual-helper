---
title: gnutls_compression_get(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_compression_get"
---

# gnutls_compression_get(3) - Linux man page

## Name

gnutls_compression_get - Returns the currently used compression algorithm.

## Synopsis

**#include <gnutls/gnutls.h>**

**gnutls_compression_method_t gnutls_compression_get(gnutls_session_t** *session* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

## Description

Get currently used compression algorithm.

## Returns

the currently used compression method, a **gnutls_compression_method_t** value.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.