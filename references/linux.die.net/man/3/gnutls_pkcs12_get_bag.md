---
title: gnutls_pkcs12_get_bag(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_pkcs12_get_bag"
---

# gnutls_pkcs12_get_bag(3) - Linux man page

## Name

gnutls_pkcs12_get_bag - This function returns a Bag from a PKCS12 structure

## Synopsis

**#include <gnutls/pkcs12.h>**

**int gnutls_pkcs12_get_bag(gnutls_pkcs12_t** *pkcs12* **, int** *indx* **, gnutls_pkcs12_bag_t** *bag* **);**

## Arguments

gnutls_pkcs12_t pkcs12
: should contain a gnutls_pkcs12_t structure

int indx
: contains the index of the bag to extract

gnutls_pkcs12_bag_t bag
: An initialized bag, where the contents of the bag will be copied

## Description

This function will return a Bag from the PKCS12 structure.

## Returns

On success, **GNUTLS_E_SUCCESS** is returned, otherwise a negative error value.

After the last Bag has been read GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE will be returned.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.