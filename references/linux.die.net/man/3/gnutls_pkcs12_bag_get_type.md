---
title: gnutls_pkcs12_bag_get_type(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_pkcs12_bag_get_type"
---

# gnutls_pkcs12_bag_get_type(3) - Linux man page

## Name

gnutls_pkcs12_bag_get_type - This function returns the bag's type

## Synopsis

**#include <gnutls/pkcs12.h>**

**gnutls_pkcs12_bag_type_t gnutls_pkcs12_bag_get_type(gnutls_pkcs12_bag_t** *bag* **, int** *indx* **);**

## Arguments

gnutls_pkcs12_bag_t bag
: The bag

int indx
: The element of the bag to get the type

## Description

This function will return the bag's type.

## Returns

One of the **gnutls_pkcs12_bag_type_t** enumerations.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.