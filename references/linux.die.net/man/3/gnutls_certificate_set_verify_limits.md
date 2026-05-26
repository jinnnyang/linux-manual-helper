---
title: gnutls_certificate_set_verify_limits(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_certificate_set_verify_limits"
---

# gnutls_certificate_set_verify_limits(3) - Linux man page

## Name

gnutls_certificate_set_verify_limits - set the upper limits to be used at certificate verification

## Synopsis

**#include <gnutls/gnutls.h>**

**void gnutls_certificate_set_verify_limits(gnutls_certificate_credentials_t** *res* **, unsigned int** *max_bits* **, unsigned int** *max_depth* **);**

## Arguments

gnutls_certificate_credentials_t res
: is a gnutls_certificate_credentials structure

unsigned int max_bits
: is the number of bits of an acceptable certificate (default 8200)

unsigned int max_depth
: is maximum depth of the verification of a certificate chain (default 5)

## Description

This function will set some upper limits for the default verification function, **gnutls_certificate_verify_peers2()** , to avoid denial of service attacks. You can set them to zero to disable limits.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.