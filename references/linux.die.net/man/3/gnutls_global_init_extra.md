---
title: gnutls_global_init_extra(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_global_init_extra"
---

# gnutls_global_init_extra(3) - Linux man page

## Name

gnutls_global_init_extra - initializes the global state of gnutls-extra

## Synopsis

**#include <gnutls/extra.h>**

**int gnutls_global_init_extra(** *void* **);**

## Arguments

void

## Description

This function initializes the global state of gnutls-extra library to defaults.

Note that **gnutls_global_init()** has to be called before this function. If this function is not called then the gnutls-extra library will not be usable.

This function is not thread safe, see the discussion for **gnutls_global_init()** on how to deal with that.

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