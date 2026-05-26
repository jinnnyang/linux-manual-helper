---
title: gnutls_x509_dn_oid_known(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_x509_dn_oid_known"
---

# gnutls_x509_dn_oid_known(3) - Linux man page

## Name

gnutls_x509_dn_oid_known - return true if the given OID is known

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_dn_oid_known(const char *** *oid* **);**

## Arguments

const char * oid
: holds an Object Identifier in a null terminated string

## Description

This function will inform about known DN OIDs. This is useful since functions like **gnutls_x509_crt_set_dn_by_oid()** use the information on known OIDs to properly encode their input. Object Identifiers that are not known are not encoded by these functions, and their input is stored directly into the ASN.1 structure. In that case of unknown OIDs, you have the responsibility of DER encoding your data.

## Returns

1 on known OIDs and 0 otherwise.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.