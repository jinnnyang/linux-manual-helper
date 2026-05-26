---
title: "tld_default_table(3): API function - Linux man page"
source: "https://linux.die.net/man/3/tld_default_table"
---

# tld_default_table(3) - Linux man page

## Name

tld_default_table - API function

## Synopsis

**#include <tld.h>**

**const Tld_table * tld_default_table(const char *** *tld* **, const Tld_table **** *overrides* **);**

## Arguments

const char * tld
: TLD name (e.g. "com") as zero terminated ASCII byte string.

const Tld_table ** overrides
: Additional zero terminated array of **Tld_table** info-structures for TLDs, or **NULL** to only use library deault tables.

## Description

Get the TLD table for a named TLD, using the internal defaults, possibly overrided by the (optional) supplied tables.

## Return Value

Return structure corresponding to TLD *tld_str* , first looking through *overrides* then thru built-in list, or **NULL** if no such structure found.

## Reporting Bugs

Report bugs to <[bug-libidn@gnu.org](mailto:bug-libidn@gnu.org)>. GNU Libidn home page: [http://www.gnu.org/software/libidn/](http://www.gnu.org/software/libidn/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010 Simon Josefsson.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libidn** is maintained as a Texinfo manual. If the **info** and **libidn** programs are properly installed at your site, the command

**info libidn**

should give you access to the complete manual.