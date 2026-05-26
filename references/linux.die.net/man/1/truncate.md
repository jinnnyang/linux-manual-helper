---
title: truncate(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/truncate"
---

# truncate(1) - Linux man page

## Name

truncate - shrink or extend the size of a file to the specified size

## Synopsis

**truncate** *OPTION* ... *FILE* ...

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKQk5h7yUVe7EDv15qIJTa4&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQs1czS5poD4x2-cSmWoegS1Yx7x5kq_LBs6CiD2f0Kv7kTanw_l6mHfI7yc-FmfPi2QhujSJaIztIO8z-R74XJdgixCQ)

Shrink or extend the size of each FILE to the specified size

A FILE argument that does not exist is created.

If a FILE is larger than the specified size, the extra data is lost. If a FILE is shorter, it is extended and the extended part (hole) reads as zero bytes.

Mandatory arguments to long options are mandatory for short options too.

**-c** , **--no-create**
: do not create any files

**-o** , **--io-blocks**
: Treat SIZE as number of IO blocks instead of bytes

**-r** , **--reference** = *FILE*
: use this FILE's size

**-s** , **--size** = *SIZE*
: use this SIZE

**--help**
: display this help and exit

**--version**
: output version information and exit

SIZE may be (or may be an integer optionally followed by) one of following: KB 1000, K 1024, MB 1000*1000, M 1024*1024, and so on for G, T, P, E, Z, Y.

SIZE may also be prefixed by one of the following modifying characters: '+' extend by, '-' reduce by, '<' at most, '>' at least, '/' round down to multiple of, '%' round up to multiple of.

Note that the **-r** and **-s** options are mutually exclusive.

## Author

Written by Padraig Brady.

## Reporting Bugs

Report truncate bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report truncate translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

***[dd](https://linux.die.net/man/1/dd)** (1)* , ***[truncate](https://linux.die.net/man/2/truncate)** (2)* , ***[ftruncate](https://linux.die.net/man/2/ftruncate)** (2)*

The full documentation for **truncate** is maintained as a Texinfo manual. If the **info** and **truncate** programs are properly installed at your site, the command

**info coreutils aqtruncate invocationaq**

should give you access to the complete manual.

## Referenced By

**[fallocate](https://linux.die.net/man/1/fallocate)** (1), **[virt-resize](https://linux.die.net/man/1/virt-resize)** (1), **[virt-sparsify](https://linux.die.net/man/1/virt-sparsify)** (1)