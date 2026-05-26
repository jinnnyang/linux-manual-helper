---
title: gnutls_certificate_allocate_credentials(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_certificate_allocate_credentials"
---

# gnutls_certificate_allocate_credentials(3) - Linux man page

## Name

gnutls_certificate_allocate_credentials - Used to allocate a gnutls_certificate_credentials_t structure

## Synopsis

**#include <gnutls/gnutls.h>**

**int gnutls_certificate_allocate_credentials(gnutls_certificate_credentials_t *** *res* **);**

## Arguments

gnutls_certificate_credentials_t * res
: is a pointer to a **gnutls_certificate_credentials_t** structure.

## Description

This structure is complex enough to manipulate directly thus this helper function is provided in order to allocate it.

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