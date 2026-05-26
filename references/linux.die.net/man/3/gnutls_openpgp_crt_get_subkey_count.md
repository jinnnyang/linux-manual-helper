---
title: gnutls_openpgp_crt_get_subkey_count(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_openpgp_crt_get_subkey_count"
---

# gnutls_openpgp_crt_get_subkey_count(3) - Linux man page

## Name

gnutls_openpgp_crt_get_subkey_count - return the number of subkeys

## Synopsis

**#include <gnutls/openpgp.h>**

**int gnutls_openpgp_crt_get_subkey_count(gnutls_openpgp_crt_t** *key* **);**

## Arguments

gnutls_openpgp_crt_t key
: is an OpenPGP key

## Description

This function will return the number of subkeys present in the given OpenPGP certificate.

## Returns

the number of subkeys, or a negative value on error.

## Since

2.4.0

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.