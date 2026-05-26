---
title: gnutls_pkcs12_bag_get_friendly_name(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_pkcs12_bag_get_friendly_name"
---

# gnutls_pkcs12_bag_get_friendly_name(3) - Linux man page

## Name

gnutls_pkcs12_bag_get_friendly_name - This function returns the friendly name of the bag element

## Synopsis

**#include <gnutls/pkcs12.h>**

**int gnutls_pkcs12_bag_get_friendly_name(gnutls_pkcs12_bag_t** *bag* **, int** *indx* **, char **** *name* **);**

## Arguments

gnutls_pkcs12_bag_t bag
: The bag

int indx
: The bag's element to add the id

char ** name
: will hold a pointer to the name (to be treated as const)

## Description

This function will return the friendly name, of the specified bag element. The key ID is usually used to distinguish the local private key and the certificate pair.

## Returns

On success, **GNUTLS_E_SUCCESS** is returned, otherwise a negative error value. or a negative value on error.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.