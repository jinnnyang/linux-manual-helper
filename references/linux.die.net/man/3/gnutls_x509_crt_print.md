---
title: gnutls_x509_crt_print(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_x509_crt_print"
---

# gnutls_x509_crt_print(3) - Linux man page

## Name

gnutls_x509_crt_print - Pretty print X.509 certificates

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_crt_print(gnutls_x509_crt_t** *cert* **, gnutls_certificate_print_formats_t** *format* **, gnutls_datum_t *** *out* **);**

## Arguments

gnutls_x509_crt_t cert
: The structure to be printed

gnutls_certificate_print_formats_t format
: Indicate the format to use

gnutls_datum_t * out
: Newly allocated datum with zero terminated string.

## Description

This function will pretty print a X.509 certificate, suitable for display to a human.

If the format is **GNUTLS_CRT_PRINT_FULL** then all fields of the certificate will be output, on multiple lines. The **GNUTLS_CRT_PRINT_ONELINE** format will generate one line with some selected fields, which is useful for logging purposes.

The output *out* needs to be deallocate using **gnutls_free()** .

## Returns

On success, **GNUTLS_E_SUCCESS** is returned, otherwise a negative error value.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.