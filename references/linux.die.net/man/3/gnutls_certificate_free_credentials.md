---
title: gnutls_certificate_free_credentials(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_certificate_free_credentials"
---

# gnutls_certificate_free_credentials(3) - Linux man page

## Name

gnutls_certificate_free_credentials - Used to free an allocated gnutls_certificate_credentials_t structure

## Synopsis

**#include <gnutls/gnutls.h>**

**void gnutls_certificate_free_credentials(gnutls_certificate_credentials_t** *sc* **);**

## Arguments

gnutls_certificate_credentials_t sc
: is a **gnutls_certificate_credentials_t** structure.

## Description

This structure is complex enough to manipulate directly thus this helper function is provided in order to free (deallocate) it.

This function does not free any temporary parameters associated with this structure (ie RSA and DH parameters are not freed by this function).

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.