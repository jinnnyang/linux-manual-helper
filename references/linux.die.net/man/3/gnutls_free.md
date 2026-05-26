---
title: "gnutls_free(3): Returns free() like function - Linux man page"
source: "https://linux.die.net/man/3/gnutls_free"
---

# gnutls_free(3) - Linux man page

## Name

gnutls_free - Returns a free() like function

## Synopsis

**#include <gnutls/gnutls.h>**

**void gnutls_free(void *** *ptr* **);**

## Arguments

void * ptr

## Description

This function will free data pointed by ptr.

The deallocation function used is the one set by **gnutls_global_set_mem_functions()** .

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.