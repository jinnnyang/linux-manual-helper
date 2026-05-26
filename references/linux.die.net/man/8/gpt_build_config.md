---
title: gpt_build_config(8) - Linux man pagetemu
source: "https://linux.die.net/man/8/gpt_build_config"
---

# gpt_build_config(8) - Linux man page

## Name

**gpt_build_config** - Returns a minimized list of ldflags from a list of globus packages and external libraries.

## Synopsis

gpt_build_config -src <source metadata file> -f <globus_flavor_name> -link [static|shared]

## Description

**gpt_build_config** creates a file in it's current directory named gpt_build_temp.sh that contains a list of necessary flags assembled from the build environment metadata of the packages on which the source metadata depends. This scanning is done recursively to cover the entire dependency tree. This script was initially inspired by the shell script gnome_config.

## Link Order

The flag list returned by **gpt_build_config** is assembled in dependent order. A dependency between two libraries occurs when one library needs the symbols of another library in order to link correctly. For most linkers the library providing the symbols has to be linked after the library that needs the symbols. For example, from the line:

```
-L/opt/Xpm/lib -lXpm -L/usr/lib/X11 -lXm -lX
```

**gpt_build_config** assumes that the library Xpm is dependent on Xm which in turn is dependent on X. In addition, **gpt_build_config** assumes that Xpm is located in /opt/Xpm/lib and Xm and X are both located in /usr/lib/X11.

## Bugs

Circular dependencies between libraries are not supported.

## Author

Michael Bletzinger <mbletzin.ncsa.uiuc.edu> and Eric Blau <eblau.ncsa.uiuc.edu>

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESED5gCzcvDUQrOWIUtfo0akk&pixel=true) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/1f07be6a316043b7abe6eccf058e57c8-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/1f07be6a316043b7abe6eccf058e57c8-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)