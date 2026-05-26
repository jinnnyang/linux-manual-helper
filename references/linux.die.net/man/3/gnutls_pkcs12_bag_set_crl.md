---
title: gnutls_pkcs12_bag_set_crl(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_pkcs12_bag_set_crl"
---

# gnutls_pkcs12_bag_set_crl(3) - Linux man page

## Name

gnutls_pkcs12_bag_set_crl - insert the CRL into the bag

## Synopsis

**#include <gnutls/pkcs12.h>**

**int gnutls_pkcs12_bag_set_crl(gnutls_pkcs12_bag_t** *bag* **, gnutls_x509_crl_t** *crl* **);**

## Arguments

gnutls_pkcs12_bag_t bag
: The bag

gnutls_x509_crl_t crl
: the CRL to be copied.

## Description

This function will insert the given CRL into the bag. This is just a wrapper over **gnutls_pkcs12_bag_set_data()** .

## Returns

the index of the added bag on success, or a negative value on failure.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.