---
title: gnutls_x509_crq_export(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_x509_crq_export"
---

# gnutls_x509_crq_export(3) - Linux man page

## Name

gnutls_x509_crq_export - Export the generated certificate request

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_crq_export(gnutls_x509_crq_t** *crq* **, gnutls_x509_crt_fmt_t** *format* **, void *** *output_data* **, size_t *** *output_data_size* **);**

## Arguments

gnutls_x509_crq_t crq
: Holds the request

gnutls_x509_crt_fmt_t format
: the format of output params. One of PEM or DER.

void * output_data
: will contain a certificate request PEM or DER encoded

size_t * output_data_size
: holds the size of output_data (and will be replaced by the actual size of parameters)

## Description

This

function will export the certificate request to a PKCS10

If the buffer provided is not long enough to hold the output, then GNUTLS_E_SHORT_MEMORY_BUFFER will be returned and *output_data_size will be updated.

If the structure is PEM encoded, it will have a header of "BEGIN NEW CERTIFICATE REQUEST".

## Return Value

In case of failure a negative value will be returned, and 0 on success.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.