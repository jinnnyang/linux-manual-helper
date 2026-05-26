---
title: asn1parser(1) - Linux man page
source: "https://linux.die.net/man/1/asn1parser"
---

# asn1parser(1) - Linux man page

## Name

asn1Parser - ASN.1 syntax tree generator for libtasn1

## Synopsis

**asn1Parser** [ *OPTION* ] *FILE*

## Description

Read FILE with ASN.1 definitions and generate a C array that is used with libtasn1 functions.

Mandatory arguments to long options are mandatory for short options too.

**-c** , **--check**
: checks the syntax only

**-o** , **--output** FILE
: output file

**-n** , **--name** NAME
: array name

**-h** , **--help**
: display this help and exit

**-v** , **--version**
: output version information and exit

## Author

Written by Fabio Fiorina.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GNU Libtasn1 home page: <[http://www.gnu.org/software/libtasn1/](http://www.gnu.org/software/libtasn1/)>. General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>.

## Copyright

Copyright © 2009 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

The full documentation for **asn1Parser** is maintained as a Texinfo manual. If the **info** and **asn1Parser** programs are properly installed at your site, the command

**info libtasn1**

should give you access to the complete manual.