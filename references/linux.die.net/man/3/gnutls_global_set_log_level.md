---
title: gnutls_global_set_log_level(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_global_set_log_level"
---

# gnutls_global_set_log_level(3) - Linux man page

## Name

gnutls_global_set_log_level - set the logging level

## Synopsis

**#include <gnutls/gnutls.h>**

**void gnutls_global_set_log_level(int** *level* **);**

## Arguments

int level
: it's an integer from 0 to 9.

## Description

This is the function that allows you to set the log level. The level is an integer between 0 and 9. Higher values mean more verbosity. The default value is 0. Larger values should only be used with care, since they may reveal sensitive information.

Use a log level over 10 to enable all debugging options.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.