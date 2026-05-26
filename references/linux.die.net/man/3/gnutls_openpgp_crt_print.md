---
title: gnutls_openpgp_crt_print(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_openpgp_crt_print"
---

# gnutls_openpgp_crt_print(3) - Linux man page

## Name

gnutls_openpgp_crt_print - Pretty print OpenPGP certificates

## Synopsis

**#include <gnutls/openpgp.h>**

**int gnutls_openpgp_crt_print(gnutls_openpgp_crt_t** *cert* **, gnutls_certificate_print_formats_t** *format* **, gnutls_datum_t *** *out* **);**

## Arguments

gnutls_openpgp_crt_t cert
: The structure to be printed

gnutls_certificate_print_formats_t format
: Indicate the format to use

gnutls_datum_t * out
: Newly allocated datum with zero terminated string.

## Description

This function will pretty print an OpenPGP certificate, suitable for display to a human.

The format should be zero for future compatibility.

The output *out* needs to be deallocate using **gnutls_free()** .

## Returns

**GNUTLS_E_SUCCESS** on success, or an error code.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.