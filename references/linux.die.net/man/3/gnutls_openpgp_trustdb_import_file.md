---
title: gnutls_openpgp_trustdb_import_file(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_openpgp_trustdb_import_file"
---

# gnutls_openpgp_trustdb_import_file(3) - Linux man page

## Name

gnutls_openpgp_trustdb_import_file - This function will import a RAW or BASE64 encoded key

## Synopsis

**#include <gnutls/openpgp.h>**

**int gnutls_openpgp_trustdb_import_file(gnutls_openpgp_trustdb_t** *trustdb* **, const char *** *file* **);**

## Arguments

gnutls_openpgp_trustdb_t trustdb
: The structure to store the parsed key.

const char * file
: The file that holds the trustdb.

## Description

This function will convert the given RAW or Base64 encoded trustdb to the native gnutls_openpgp_trustdb_t format. The output will be stored in 'trustdb'.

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