---
title: gnutls_openpgp_crt_get_subkey_usage(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_openpgp_crt_get_subkey_usage"
---

# gnutls_openpgp_crt_get_subkey_usage(3) - Linux man page

## Name

gnutls_openpgp_crt_get_subkey_usage - returns the key's usage

## Synopsis

**#include <gnutls/openpgp.h>**

**int gnutls_openpgp_crt_get_subkey_usage(gnutls_openpgp_crt_t** *key* **, unsigned int** *idx* **, unsigned int *** *key_usage* **);**

## Arguments

gnutls_openpgp_crt_t key
: should contain a gnutls_openpgp_crt_t structure

unsigned int idx
: the subkey index

unsigned int * key_usage
: where the key usage bits will be stored

## Description

This function will return certificate's key usage, by checking the key algorithm. The key usage value will ORed values of **GNUTLS_KEY_DIGITAL_SIGNATURE** or **GNUTLS_KEY_KEY_ENCIPHERMENT** .

A negative value may be returned in case of parsing error.

## Returns

key usage value.

## Since

2.4.0

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.