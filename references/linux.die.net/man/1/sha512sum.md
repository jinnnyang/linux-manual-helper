---
title: sha512sum(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/sha512sum"
---

# sha512sum(1) - Linux man page

## Name

sha512sum - compute and check SHA512 message digest

## Synopsis

**sha512sum** [ *OPTION* ]... [ *FILE* ]...

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEI9UkRsH_vwnLHgrYX60J2E&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTPD_PnGTM7PZCz2caXrRItfg_ANuIZOsJ1JILPvnSkK0wioPywSGffahlMhuKC4qCOYYV-m4jDCvK7EgDkNT6tgfkRJw)

Print or check SHA512 (512-bit) checksums. With no FILE, or when FILE is -, read standard input.

**-b** , **--binary**
: read in binary mode

**-c** , **--check**
: read SHA512 sums from the FILEs and check them

**-t** , **--text**
: read in text mode (default)

Note: There is no difference between binary and text mode option on GNU system.

### The following three options are useful only when verifying checksums:

**--quiet**
: don't print OK for each successfully verified file

**--status**
: don't output anything, status code shows success

**-w** , **--warn**
: warn about improperly formatted checksum lines

**--help**
: display this help and exit

**--version**
: output version information and exit

The sums are computed as described in FIPS-180-2. When checking, the input should be a former output of this program. The default mode is to print a line with checksum, a character indicating type ('*' for binary, ' ' for text), and name for each FILE.

## Author

Written by Ulrich Drepper, Scott Miller, and David Madore.

## Reporting Bugs

Report sha512sum bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report sha512sum translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

The full documentation for **sha512sum** is maintained as a Texinfo manual. If the **info** and **sha512sum** programs are properly installed at your site, the command

**info coreutils aqsha512sum invocationaq**

should give you access to the complete manual.