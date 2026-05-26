---
title: gnutls_openpgp_key_import(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_openpgp_key_import"
---

# gnutls_openpgp_key_import(3) - Linux man page

## Name

gnutls_openpgp_key_import - This function will import a RAW or BASE64 encoded key

## Synopsis

**#include <gnutls/openpgp.h>**

**int gnutls_openpgp_key_import(gnutls_openpgp_key_t** *key* **, const gnutls_datum_t *** *data* **, gnutls_openpgp_key_fmt_t** *format* **);**

## Arguments

gnutls_openpgp_key_t key
: The structure to store the parsed key.

const gnutls_datum_t * data
: The RAW or BASE64 encoded key.

gnutls_openpgp_key_fmt_t format
: One of gnutls_openpgp_key_fmt_t elements.

## Description

This function will convert the given RAW or Base64 encoded key to the native gnutls_openpgp_key_t format. The output will be stored in 'key'.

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