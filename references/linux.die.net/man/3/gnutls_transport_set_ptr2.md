---
title: gnutls_transport_set_ptr2(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_transport_set_ptr2"
---

# gnutls_transport_set_ptr2(3) - Linux man page

## Name

gnutls_transport_set_ptr2 - Used to set first argument of the transport functions

## Synopsis

**#include <gnutls/gnutls.h>**

**void gnutls_transport_set_ptr2(gnutls_session_t** *session* **, gnutls_transport_ptr_t** *recv_ptr* **, gnutls_transport_ptr_t** *send_ptr* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

gnutls_transport_ptr_t recv_ptr
: is the value for the pull function

gnutls_transport_ptr_t send_ptr
: is the value for the push function

## Description

Used to set the first argument of the transport function (like PUSH and PULL). In berkeley style sockets this function will set the connection handle. With this function you can use two different pointers for receiving and sending.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.