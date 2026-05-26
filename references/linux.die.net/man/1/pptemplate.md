---
title: pptemplate(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/pptemplate"
---

# pptemplate(1) - Linux man page

## Name

pptemplate - script to generate Makefile.PL and PP file skeleton

## Synopsis

```
# generate Makefile.PL and mymodule.pd in CWD
pptemplate PDL::MyModule;
```

## Description

The **pptemplate** script is the easiest way to start a new module for PDL that contains PP code (see also PDL::PP ). The usage is simply

```
pptemplate modulename;
```

As a result pptemplate will generate a perl Makefile for the new module ( *Makefile.PL* ) that contains the minimal structure to generate a module from PP code and also a skeleton file for your new module.

The file will be called *mymod.pd* if you called "pptemplate" as

```
pptemplate PDL::CleverAlgs::Mymod;
```

I suppose you can work out the naming rule ";)". If not resort to experimentation or the source code.

"pptemplate" will refuse to overwrite existing files of the same name to avoid accidents. Move them out of the way if you really want to scrap them.

**Options**

Currently there is only the "-i" option which switches "pptemplate" into the so called *internal mode* . It should only be used when you are starting a new module within the main PDL tree that is supposed to be part of the PDL distribution and the normal PDL build process, e.g.

```
cd PDL/IO;
mkdir Mpthree; cd Mpthree;
pptemplate -i PDL::IO::Mpthree;
```

## Bugs

Maybe ";)". Feedback and bug reports are welcome.

## Copyright

Copyright © 2001, Christian Soeller. All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as PDL itself (see <[http://pdl.perl.org](http://pdl.perl.org)>).

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEILdmR436FJ_M4Ov9BpIBgM&pixel=true) ![https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/8198f60b76024c6fbc52c11a9fa08fef-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/8198f60b76024c6fbc52c11a9fa08fef-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/065913bc9cc84718a5f34883c4a5ec91-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/065913bc9cc84718a5f34883c4a5ec91-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ9l9e3yOEYgFcrknqhaP61UXLuknfc-G9l2RWWeMG-JZWUL5N6xSyAK6XmBY3j2tucCvBhxgJjbMjgQep9pJ9zw1QYPw)