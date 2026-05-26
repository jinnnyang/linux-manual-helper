---
title: gnutls_global_deinit(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_global_deinit"
---

# gnutls_global_deinit(3) - Linux man page

## Name

gnutls_global_deinit - deinitialize the global data

## Synopsis

**#include <gnutls/gnutls.h>**

**void gnutls_global_deinit(** *void* **);**

## Arguments

void

## Description

This function deinitializes the global data, that were initialized using **gnutls_global_init()** .

Note! This function is not thread safe. See the discussion for **gnutls_global_init()** for more information.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.