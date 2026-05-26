---
title: gnutls_certificate_type_list(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_certificate_type_list"
---

# gnutls_certificate_type_list(3) - Linux man page

## Name

gnutls_certificate_type_list - Get a list of supported certificate types

## Synopsis

**#include <gnutls/gnutls.h>**

**const gnutls_certificate_type_t * gnutls_certificate_type_list(** *void* **);**

## Arguments

void

## Description

Get a list of certificate types. Note that to be able to use OpenPGP certificates, you must link to libgnutls-extra and call **gnutls_global_init_extra()** .

## Returns

a zero-terminated list of **gnutls_certificate_type_t** integers indicating the available certificate types.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.