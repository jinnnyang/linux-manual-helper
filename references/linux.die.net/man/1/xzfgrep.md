---
title: "xzfgrep(1): search compressed files for regex - Linux man pagetemu"
source: "https://linux.die.net/man/1/xzfgrep"
---

# xzfgrep(1) - Linux man page

## Name

xzgrep - search compressed files for a regular expression

## Synopsis

**xzgrep** [ *grep_options* ] [ **-e** ] *pattern file* ...  
**xzegrep** ...  
**xzfgrep** ...  
**lzgrep** ...  
**lzegrep** ...  
**lzfgrep** ...

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEI483GyYVmxxzpk6Gei1zxM&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRNFjTDV3RHxvFch8mq8jIHegSLXCPf3TTOi_qvBhlpgvlWspBI6JPlz0Pwv9yYKAIdLI7cZdASzmMKiDkFneP5SYmbSA) **xzgrep** invokes ***[grep](https://linux.die.net/man/1/grep)** (1)* on *files* which may be either uncompressed or compressed with ***[xz](https://linux.die.net/man/1/xz)** (1)* , ***[lzma](https://linux.die.net/man/1/lzma)** (1)* , ***[gzip](https://linux.die.net/man/1/gzip)** (1)* , or ***[bzip2](https://linux.die.net/man/1/bzip2)** (1)* . All options specified are passed directly to ***[grep](https://linux.die.net/man/1/grep)** (1)* .

If no *file* is specified, then the standard input is decompressed if necessary and fed to ***[grep](https://linux.die.net/man/1/grep)** (1)* . When reading from standard input, ***[gzip](https://linux.die.net/man/1/gzip)** (1)* and ***[bzip2](https://linux.die.net/man/1/bzip2)** (1)* compressed files are not supported.

If **xzgrep** is invoked as **xzegrep** or **xzfgrep** then ***[egrep](https://linux.die.net/man/1/egrep)** (1)* or ***[fgrep](https://linux.die.net/man/1/fgrep)** (1)* is used instead of ***[grep](https://linux.die.net/man/1/grep)** (1)* . The same applies to names **lzgrep** , **lzegrep** , and **lzfgrep** , which are provided for backward compatibility with LZMA Utils.

## Environment

**GREP**
: If the **GREP** environment variable is set, **xzgrep** uses it instead of ***[grep](https://linux.die.net/man/1/grep)** (1)* , ***[egrep](https://linux.die.net/man/1/egrep)** (1)* , or ***[fgrep](https://linux.die.net/man/1/fgrep)** (1)* .

## See Also

***[grep](https://linux.die.net/man/1/grep)** (1)* , ***[xz](https://linux.die.net/man/1/xz)** (1)* , ***[gzip](https://linux.die.net/man/1/gzip)** (1)* , ***[bzip2](https://linux.die.net/man/1/bzip2)** (1)* , ***[zgrep](https://linux.die.net/man/1/zgrep)** (1)*