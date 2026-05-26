---
title: gnutls_x509_crt_get_proxy(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_x509_crt_get_proxy"
---

# gnutls_x509_crt_get_proxy(3) - Linux man page

## Name

gnutls_x509_crt_get_proxy - This function returns the proxy certificate info

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_crt_get_proxy(gnutls_x509_crt_t** *cert* **, unsigned int *** *critical* **, int *** *pathlen* **, char **** *policyLanguage* **, char **** *policy* **, size_t *** *sizeof_policy* **);**

## Arguments

gnutls_x509_crt_t cert
: should contain a **gnutls_x509_crt_t** structure

unsigned int * critical
: will be non zero if the extension is marked as critical

int * pathlen
: pointer to output integer indicating path length (may be NULL), non-negative values indicate a present pCPathLenConstraint field and the actual value, -1 indicate that the field is absent.

char ** policyLanguage
: output variable with OID of policy language

char ** policy
: output variable with policy data

size_t * sizeof_policy
: output variable size of policy data

## Description

This function will get information from a proxy certificate. It reads the ProxyCertInfo X.509 extension (1.3.6.1.5.5.7.1.14).

## Returns

On success, **GNUTLS_E_SUCCESS** (zero) is returned, otherwise an error code is returned.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.