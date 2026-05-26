---
title: gnutls_transport_set_pull_function(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_transport_set_pull_function"
---

# gnutls_transport_set_pull_function(3) - Linux man page

## Name

gnutls_transport_set_pull_function - set a read like function

## Synopsis

**#include <gnutls/gnutls.h>**

**void gnutls_transport_set_pull_function(gnutls_session_t** *session* **, gnutls_pull_func** *pull_func* **);**

## Arguments

gnutls_session_t session
: gnutls session

gnutls_pull_func pull_func
: a callback function similar to **read()**

## Description

This is the function where you set a function for gnutls to receive data. Normally, if you use berkeley style sockets, do not need to use this function since the default ( ***[recv](https://linux.die.net/man/2/recv)** (2)* ) will probably be ok.

PULL_FUNC is of the form, ssize_t (*gnutls_pull_func)(gnutls_transport_ptr_t, void*, size_t);

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.