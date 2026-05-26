---
title: "djvmcvt(1): Convert multi-page DjVu documents - Linux man page"
source: "https://linux.die.net/man/1/djvmcvt"
---

# djvmcvt(1) - Linux man page

## Name

djvmcvt - Convert multi-page DjVu documents.

## Synopsis

### Creating a bundled document:

**djvmcvt -b[undled]** *docin.djvu docout.djvu*

### Creating an indirect document:

**djvmcvt -i[ndirect]** *docin.djvu dir index.djvu*

## Description

This program converts any multi-page DjVu document to either the bundled or indirect multi-page format. The input file *docin.djvu* must be either the file name of a bundled document or the index file of an indirect document.

## Options

**-b[undled]**
: Create a bundled multi-page DjVu document named *docout.djvu* .

**-i[ndirect]**
: Create an indirect multi-page DjVu document. All the files composing the indirect document will be stored into directory *dir* . The index file will be named *index.djvu* .

## Credits

This program was initially written by Andrei Erofeev <[andrew_erofeev@yahoo.com](mailto:andrew_erofeev@yahoo.com)> and was improved by Bill Riemers <[docbill@sourceforge.net](mailto:docbill@sourceforge.net)> and many others.

## See Also

***[djvu](https://linux.die.net/man/1/djvu)** (1)* , ***djvmcvt** (1)*

## Referenced By

**[djvm](https://linux.die.net/man/1/djvm)** (1), **[djvused](https://linux.die.net/man/1/djvused)** (1), **[djvuserve](https://linux.die.net/man/1/djvuserve)** (1)