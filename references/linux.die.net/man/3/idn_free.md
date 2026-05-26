---
title: "idn_free(3): API function - Linux man page"
source: "https://linux.die.net/man/3/idn_free"
---

# idn_free(3) - Linux man page

## Name

idn_free - API function

## Synopsis

**#include <idn.h>**

**void idn_free(void *** *ptr* **);**

## Arguments

void * ptr
: memory region to deallocate, or **NULL** .

## Description

Deallocates memory region by calling **free()** . If *ptr* is **NULL** no operation is performed.

Normally applications de-allocate strings allocated by libidn by calling **free()** directly. Under Windows, different parts of the same application may use different heap memory, and then it is important to deallocate memory allocated within the same module that allocated it. This function makes that possible.

## Reporting Bugs

Report bugs to <[bug-libidn@gnu.org](mailto:bug-libidn@gnu.org)>. GNU Libidn home page: [http://www.gnu.org/software/libidn/](http://www.gnu.org/software/libidn/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010 Simon Josefsson.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libidn** is maintained as a Texinfo manual. If the **info** and **libidn** programs are properly installed at your site, the command

**info libidn**

should give you access to the complete manual.