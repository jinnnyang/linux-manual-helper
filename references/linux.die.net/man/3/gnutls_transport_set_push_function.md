---
title: gnutls_transport_set_push_function(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_transport_set_push_function"
---

# gnutls_transport_set_push_function(3) - Linux man page

## Name

gnutls_transport_set_push_function - set the function to send data

## Synopsis

**#include <gnutls/gnutls.h>**

**void gnutls_transport_set_push_function(gnutls_session_t** *session* **, gnutls_push_func** *push_func* **);**

## Arguments

gnutls_session_t session
: gnutls session

gnutls_push_func push_func
: a callback function similar to **write()**

## Description

This is the function where you set a push function for gnutls to use in order to send data. If you are going to use berkeley style sockets, you do not need to use this function since the default ( ***[send](https://linux.die.net/man/2/send)** (2)* ) will probably be ok. Otherwise you should specify this function for gnutls to be able to send data.

PUSH_FUNC is of the form, ssize_t (*gnutls_push_func)(gnutls_transport_ptr_t, const void*, size_t);

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.