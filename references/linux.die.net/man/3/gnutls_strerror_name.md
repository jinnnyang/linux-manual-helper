---
title: "gnutls_strerror_name(3): API function - Linux man page"
source: "https://linux.die.net/man/3/gnutls_strerror_name"
---

# gnutls_strerror_name(3) - Linux man page

## Name

gnutls_strerror_name - API function

## Synopsis

**#include <gnutls/gnutls.h>**

**const char * gnutls_strerror_name(int** *error* **);**

## Arguments

int error
: is an error returned by a gnutls function.

## Description

Return the GnuTLS error code define as a string. For example, gnutls_strerror_name (GNUTLS_E_DH_PRIME_UNACCEPTABLE) will return the string "GNUTLS_E_DH_PRIME_UNACCEPTABLE".

## Returns

A string corresponding to the symbol name of the error code.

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