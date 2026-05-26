---
title: gnutls_pkcs12_bag_encrypt(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_pkcs12_bag_encrypt"
---

# gnutls_pkcs12_bag_encrypt(3) - Linux man page

## Name

gnutls_pkcs12_bag_encrypt - This function will encrypt a bag

## Synopsis

**#include <gnutls/pkcs12.h>**

**int gnutls_pkcs12_bag_encrypt(gnutls_pkcs12_bag_t** *bag* **, const char *** *pass* **, unsigned int** *flags* **);**

## Arguments

gnutls_pkcs12_bag_t bag
: The bag

const char * pass
: The password used for encryption, must be ASCII

unsigned int flags
: should be one of **gnutls_pkcs_encrypt_flags_t** elements bitwise or'd

## Description

This function will encrypt the given bag.

## Returns

On success, **GNUTLS_E_SUCCESS** (zero) is returned, otherwise an error code is returned.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.