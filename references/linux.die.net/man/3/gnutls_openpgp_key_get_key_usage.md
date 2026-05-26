---
title: gnutls_openpgp_key_get_key_usage(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_openpgp_key_get_key_usage"
---

# gnutls_openpgp_key_get_key_usage(3) - Linux man page

## Name

gnutls_openpgp_key_get_key_usage - This function returns the key's usage

## Synopsis

**#include <gnutls/openpgp.h>**

**int gnutls_openpgp_key_get_key_usage(gnutls_openpgp_key_t** *key* **, unsigned int *** *key_usage* **);**

## Arguments

gnutls_openpgp_key_t key
: should contain a gnutls_openpgp_key_t structure

unsigned int * key_usage
: where the key usage bits will be stored

## Description

This function will return certificate's key usage, by checking the key algorithm. The key usage value will ORed values of the: GNUTLS_KEY_DIGITAL_SIGNATURE, GNUTLS_KEY_KEY_ENCIPHERMENT.

A negative value may be returned in case of parsing error.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>.

## Copyright

Copyright © 2004 Free Software Foundation.  
Permission is granted to make and distribute verbatim copies of this manual provided the copyright notice and this permission notice are preserved on all copies.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.