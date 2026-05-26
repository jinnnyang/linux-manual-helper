---
title: gnutls_x509_crq_set_subject_alt_name(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_x509_crq_set_subject_alt_name"
---

# gnutls_x509_crq_set_subject_alt_name(3) - Linux man page

## Name

gnutls_x509_crq_set_subject_alt_name - Set the subject Alternative Name

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_crq_set_subject_alt_name(gnutls_x509_crq_t** *crq* **, gnutls_x509_subject_alt_name_t** *nt* **, const void *** *data* **, unsigned int** *data_size* **, unsigned int** *flags* **);**

## Arguments

gnutls_x509_crq_t crq
: a certificate of type **gnutls_x509_crq_t**

gnutls_x509_subject_alt_name_t nt
: is one of the **gnutls_x509_subject_alt_name_t** enumerations

const void * data
: The data to be set

unsigned int data_size
: The size of data to be set

unsigned int flags
: **GNUTLS_FSAN_SET** to clear previous data or **GNUTLS_FSAN_APPEND** to append.

## Description

This function will set the subject alternative name certificate extension. It can set the following types:

&GNUTLS_SAN_DNSNAME: as a text string

&GNUTLS_SAN_RFC822NAME:

as a text string

&GNUTLS_SAN_URI: as a text string

&GNUTLS_SAN_IPADDRESS: as a binary IP address (4 or 16 bytes)

Other values can be set as binary values with the proper DER encoding.

## Returns

On success, **GNUTLS_E_SUCCESS** is returned, otherwise a negative error value.

## Since

2.8.0

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.