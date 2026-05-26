---
title: gnutls_pkcs12_bag_get_data(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_pkcs12_bag_get_data"
---

# gnutls_pkcs12_bag_get_data(3) - Linux man page

## Name

gnutls_pkcs12_bag_get_data - This function returns the bag's data

## Synopsis

**#include <gnutls/pkcs12.h>**

**int gnutls_pkcs12_bag_get_data(gnutls_pkcs12_bag_t** *bag* **, int** *indx* **, gnutls_datum_t *** *data* **);**

## Arguments

gnutls_pkcs12_bag_t bag
: The bag

int indx
: The element of the bag to get the data from

gnutls_datum_t * data
: where the bag's data will be. Should be treated as constant.

## Description

This function will return the bag's data. The data is a constant that is stored into the bag. Should not be accessed after the bag is deleted.

## Returns

On success, **GNUTLS_E_SUCCESS** is returned, otherwise a negative error value.and a negative error code on error.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.