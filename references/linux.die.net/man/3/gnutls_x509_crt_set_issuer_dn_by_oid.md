---
title: gnutls_x509_crt_set_issuer_dn_by_oid(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_x509_crt_set_issuer_dn_by_oid"
---

# gnutls_x509_crt_set_issuer_dn_by_oid(3) - Linux man page

## Name

gnutls_x509_crt_set_issuer_dn_by_oid - Set the Certificate request issuer's distinguished name

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_crt_set_issuer_dn_by_oid(gnutls_x509_crt_t** *crt* **, const char *** *oid* **, unsigned int** *raw_flag* **, const void *** *name* **, unsigned int** *sizeof_name* **);**

## Arguments

gnutls_x509_crt_t crt
: a certificate of type **gnutls_x509_crt_t**

const char * oid
: holds an Object Identifier in a null terminated string

unsigned int raw_flag
: must be 0, or 1 if the data are DER encoded

const void * name
: a pointer to the name

unsigned int sizeof_name
: holds the size of *name*

## Description

This function will set the part of the name of the Certificate issuer, specified by the given OID. The input string should be ASCII or UTF-8 encoded.

Some helper macros with popular OIDs can be found in gnutls/x509.h With this function you can only set the known OIDs. You can test for known OIDs using **gnutls_x509_dn_oid_known()** . For OIDs that are not known (by gnutls) you should properly DER encode your data, and call this function with *raw_flag* set.

Normally you do not need to call this function, since the signing operation will copy the signer's name as the issuer of the certificate.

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