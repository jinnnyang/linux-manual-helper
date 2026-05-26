---
title: gnutls_pkcs12_bag_set_friendly_name(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_pkcs12_bag_set_friendly_name"
---

# gnutls_pkcs12_bag_set_friendly_name(3) - Linux man page

## Name

gnutls_pkcs12_bag_set_friendly_name - This function sets a friendly name into the bag element

## Synopsis

**#include <gnutls/pkcs12.h>**

**int gnutls_pkcs12_bag_set_friendly_name(gnutls_pkcs12_bag_t** *bag* **, int** *indx* **, const char *** *name* **);**

## Arguments

gnutls_pkcs12_bag_t bag
: The bag

int indx
: The bag's element to add the id

const char * name
: the name

## Description

This function will add the given key friendly name, to the specified, by the index, bag element. The name will be encoded as a 'Friendly name' bag attribute, which is usually used to set a user name to the local private key and the certificate pair.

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