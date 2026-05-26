---
title: vftovp(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/vftovp"
---

# vftovp(1) - Linux man page

## Name

vftovp - convert virtual font (vf) files to virtual property lists (vpl)

## Synopsis

**vftovp** [ **-charcode-format** *=format* ] [ **-verbose** ] *vf_name[.vf] tfm_name[.tfm]* [ *vpl_name[.vpl]* ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGRQjbCUvrBqr9Gcp2q1e3A&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ0yaqyqUmASL_7XxO5d8UrB-f91e572YZY6ABMH27Rf5kxRIt1jOoporfiu9ZbU1SeeISaul4Kmyz-vLiRnDcnaSo0BA)

This manual page is not meant to be exhaustive. The complete documentation for this version of TeX can be found in the info file or manual *Web2C: A TeX implementation* .

The **vftovp** program translates a (program-oriented) virtual font file and its accompanying TeX font metric file to a (human-oriented) property list file. Thus, the virtual font can be edited, and its exact contents can be displayed mnemonically. It also serves as a VF-file validating program; if no error messages are given, the input files are correct.

The filenames are extended with the appropriate extension if necessary.

## Options

The argument *format* to **-charcode-format** specifies how character codes are output in the VPL file. By default, only letters and digits are output using the **C** integer code (i.e., in ASCII); the others are output in octal. (Unless the font's coding scheme starts with **TeX math sy** or **TeX math ex** , when all are output in octal.) If *format* is **ascii** , all character codes that correspond to graphic characters, besides the left and right parentheses, are output in ASCII. On the other hand, if *format* is **octal** , all character codes are output in octal.

Without the **-verbose** option, **vftovp** operates silently. With it, a banner and progress report are printed on *stdout* .

## Environment

**vftovp** looks for *vf_name* using the environment variable VFFONTS. If that is not set, it uses the variable TEXFONTS. If that is not set, it uses the system default.

See **[tex](https://linux.die.net/man/1/tex)** (1) for the details of the searching.

## See Also

**[pltotf](https://linux.die.net/man/1/pltotf)** (1), **[tftopl](https://linux.die.net/man/1/tftopl)** (1), **[vptovf](https://linux.die.net/man/1/vptovf)** (1).

## Authors

Donald E. Knuth wrote the program, based in part on an idea of David Fuchs, starting with the code for **[tftopl](https://linux.die.net/man/1/tftopl)** (1). Karl Berry adapted it for compilation with **web2c** .

## Referenced By

**[ovf2ovp](https://linux.die.net/man/1/ovf2ovp)** (1), **[ovp2ovf](https://linux.die.net/man/1/ovp2ovf)** (1)