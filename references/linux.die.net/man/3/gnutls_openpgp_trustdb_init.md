---
title: gnutls_openpgp_trustdb_init(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_openpgp_trustdb_init"
---

# gnutls_openpgp_trustdb_init(3) - Linux man page

## Name

gnutls_openpgp_trustdb_init - This function initializes a gnutls_openpgp_trustdb_t structure

## Synopsis

**#include <gnutls/openpgp.h>**

**int gnutls_openpgp_trustdb_init(gnutls_openpgp_trustdb_t *** *trustdb* **);**

## Arguments

gnutls_openpgp_trustdb_t * trustdb
: The structure to be initialized

## Description

This function will initialize an OpenPGP trustdb structure.

Returns 0 on success.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>.

## Copyright

Copyright © 2004 Free Software Foundation.  
Permission is granted to make and distribute verbatim copies of this manual provided the copyright notice and this permission notice are preserved on all copies.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.