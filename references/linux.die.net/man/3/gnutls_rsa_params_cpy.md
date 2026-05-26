---
title: gnutls_rsa_params_cpy(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_rsa_params_cpy"
---

# gnutls_rsa_params_cpy(3) - Linux man page

## Name

gnutls_rsa_params_cpy - copy an RSA parameters structure

## Synopsis

**#include <gnutls/gnutls.h>**

**int gnutls_rsa_params_cpy(gnutls_rsa_params_t** *dst* **, gnutls_rsa_params_t** *src* **);**

## Arguments

gnutls_rsa_params_t dst
: Is the destination structure, which should be initialized.

gnutls_rsa_params_t src
: Is the source structure

## Description

This function will copy the RSA parameters structure from source to destination.

## Returns

**GNUTLS_E_SUCCESS** on success, or an negative error code.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.