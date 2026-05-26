---
title: gnutls_rsa_params_generate2(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_rsa_params_generate2"
---

# gnutls_rsa_params_generate2(3) - Linux man page

## Name

gnutls_rsa_params_generate2 - generate temporary RSA parameters

## Synopsis

**#include <gnutls/gnutls.h>**

**int gnutls_rsa_params_generate2(gnutls_rsa_params_t** *params* **, unsigned int** *bits* **);**

## Arguments

gnutls_rsa_params_t params
: The structure where the parameters will be stored

unsigned int bits
: is the prime's number of bits

## Description

This function will generate new temporary RSA parameters for use in RSA-EXPORT ciphersuites. This function is normally slow.

Note that if the parameters are to be used in export cipher suites the bits value should be 512 or less. Also note that the generation of new RSA parameters is only useful to servers. Clients use the parameters sent by the server, thus it's no use calling this in client side.

## Returns

**GNUTLS_E_SUCCESS** on success, or an negative error code.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.