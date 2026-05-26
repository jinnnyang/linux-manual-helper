---
title: gnutls_openpgp_crt_check_hostname(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_openpgp_crt_check_hostname"
---

# gnutls_openpgp_crt_check_hostname(3) - Linux man page

## Name

gnutls_openpgp_crt_check_hostname - compare hostname with the key's hostname

## Synopsis

**#include <gnutls/openpgp.h>**

**int gnutls_openpgp_crt_check_hostname(gnutls_openpgp_crt_t** *key* **, const char *** *hostname* **);**

## Arguments

gnutls_openpgp_crt_t key
: should contain a **gnutls_openpgp_crt_t** structure

const char * hostname
: A null terminated string that contains a DNS name

## Description

This function will check if the given key's owner matches the given hostname. This is a basic implementation of the matching described in RFC2818 (HTTPS), which takes into account wildcards.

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