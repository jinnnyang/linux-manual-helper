---
title: gnutls_mac_list(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_mac_list"
---

# gnutls_mac_list(3) - Linux man page

## Name

gnutls_mac_list - Get a list of supported MAC algorithms

## Synopsis

**#include <gnutls/gnutls.h>**

**const gnutls_mac_algorithm_t * gnutls_mac_list(** *void* **);**

## Arguments

void

## Description

Get a list of hash algorithms for use as MACs. Note that not necessarily all MACs are supported in TLS cipher suites. For example, MD2 is not supported as a cipher suite, but is supported for other purposes (e.g., X.509 signature verification or similar).

## Returns

Return a zero-terminated list of **gnutls_mac_algorithm_t** integers indicating the available MACs.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.