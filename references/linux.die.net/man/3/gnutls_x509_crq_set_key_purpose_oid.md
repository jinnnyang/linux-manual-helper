---
title: gnutls_x509_crq_set_key_purpose_oid(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_x509_crq_set_key_purpose_oid"
---

# gnutls_x509_crq_set_key_purpose_oid(3) - Linux man page

## Name

gnutls_x509_crq_set_key_purpose_oid - Sets the Certificate's key purpose OIDs

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_crq_set_key_purpose_oid(gnutls_x509_crq_t** *cert* **, const void *** *oid* **, unsigned int** *critical* **);**

## Arguments

gnutls_x509_crq_t cert
: a certificate of type **gnutls_x509_crq_t**

const void * oid
: a pointer to a null terminated string that holds the OID

unsigned int critical
: Whether this extension will be critical or not

## Description

This function will set the key purpose OIDs of the Certificate. These are stored in the Extended Key Usage extension (2.5.29.37) See the GNUTLS_KP_* definitions for human readable names.

Subsequent calls to this function will append OIDs to the OID list.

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