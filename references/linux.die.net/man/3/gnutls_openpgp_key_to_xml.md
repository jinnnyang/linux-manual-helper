---
title: gnutls_openpgp_key_to_xml(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_openpgp_key_to_xml"
---

# gnutls_openpgp_key_to_xml(3) - Linux man page

## Name

gnutls_openpgp_key_to_xml - Return a certificate as a XML fragment

## Synopsis

**#include <gnutls/openpgp.h>**

**int gnutls_openpgp_key_to_xml(gnutls_openpgp_key_t** *key* **, gnutls_datum_t *** *xmlkey* **, int** *ext* **);**

## Arguments

gnutls_openpgp_key_t key
gnutls_datum_t * xmlkey
: he datum struct to store the XML result.

int ext
: extension mode (1/0), 1 means include key signatures and key data.

## Description

This function will return the all OpenPGP key information encapsulated as a XML string.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>.

## Copyright

Copyright © 2004 Free Software Foundation.  
Permission is granted to make and distribute verbatim copies of this manual provided the copyright notice and this permission notice are preserved on all copies.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.