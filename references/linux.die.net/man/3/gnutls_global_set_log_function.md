---
title: gnutls_global_set_log_function(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_global_set_log_function"
---

# gnutls_global_set_log_function(3) - Linux man page

## Name

gnutls_global_set_log_function - set the logging function

## Synopsis

**#include <gnutls/gnutls.h>**

**void gnutls_global_set_log_function(gnutls_log_func** *log_func* **);**

## Arguments

gnutls_log_func log_func
: it's a log function

## Description

This is the function where you set the logging function gnutls is going to use. This function only accepts a character array. Normally you may not use this function since it is only used for debugging purposes.

gnutls_log_func is of the form, void (*gnutls_log_func)( int level, const char*);

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.