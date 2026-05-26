---
title: gnutls_pk_get_id(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_pk_get_id"
---

# gnutls_pk_get_id(3) - Linux man page

## Name

gnutls_pk_get_id - Get #gnutls_pk_algorithm_t from a string

## Synopsis

**#include <gnutls/gnutls.h>**

**gnutls_pk_algorithm_t gnutls_pk_get_id(const char *** *name* **);**

## Arguments

const char * name
: is a string containing a public key algorithm name.

## Description

Convert a string to a **gnutls_pk_algorithm_t** value. The names are compared in a case insensitive way. For example, gnutls_pk_get_id("RSA") will return **GNUTLS_PK_RSA** .

## Returns

a **gnutls_pk_algorithm_t** id of the specified public key algorithm string, or **GNUTLS_PK_UNKNOWN** on failures.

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