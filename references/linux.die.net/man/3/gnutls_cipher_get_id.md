---
title: gnutls_cipher_get_id(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_cipher_get_id"
---

# gnutls_cipher_get_id(3) - Linux man page

## Name

gnutls_cipher_get_id - Returns the gnutls id of the specified in string algorithm

## Synopsis

**#include <gnutls/gnutls.h>**

**gnutls_cipher_algorithm_t gnutls_cipher_get_id(const char *** *name* **);**

## Arguments

const char * name
: is a MAC algorithm name

## Description

The names are compared in a case insensitive way.

## Returns

return a **gnutls_cipher_algorithm_t** value corresponding to the specified cipher, or **GNUTLS_CIPHER_UNKNOWN** on error.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.