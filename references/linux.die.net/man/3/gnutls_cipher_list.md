---
title: gnutls_cipher_list(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_cipher_list"
---

# gnutls_cipher_list(3) - Linux man page

## Name

gnutls_cipher_list - Get a list of supported ciphers

## Synopsis

**#include <gnutls/gnutls.h>**

**const gnutls_cipher_algorithm_t * gnutls_cipher_list(** *void* **);**

## Arguments

void

## Description

Get a list of supported cipher algorithms. Note that not necessarily all ciphers are supported as TLS cipher suites. For example, DES is not supported as a cipher suite, but is supported for other purposes (e.g., PKCS **8** or similar).

## Returns

a zero-terminated list of **gnutls_cipher_algorithm_t** integers indicating the available ciphers.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.