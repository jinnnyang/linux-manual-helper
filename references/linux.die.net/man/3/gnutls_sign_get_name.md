---
title: gnutls_sign_get_name(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_sign_get_name"
---

# gnutls_sign_get_name(3) - Linux man page

## Name

gnutls_sign_get_name - Get name string for a #gnutls_sign_algorithm_t

## Synopsis

**#include <gnutls/gnutls.h>**

**const char * gnutls_sign_get_name(gnutls_sign_algorithm_t** *algorithm* **);**

## Arguments

gnutls_sign_algorithm_t algorithm
: is a public key signature algorithm

## Description

Convert a **gnutls_sign_algorithm_t** value to a string.

## Returns

a pointer to a string that contains the name of the specified public key signature algorithm, or **NULL** .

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