---
title: "unsingle(1): Macintosh file format transformer - Linux man pagetemu"
source: "https://linux.die.net/man/1/unsingle"
---

# unsingle(1) - Linux man page

## Name

megatron, unhex, unbin, unsingle, hqx2bin, single2bin, macbinary - Macintosh file format transformer

## Synopsis

**megatron** [ *sourcefile* ...]

**unbin** [ *sourcefile* ...] **  
unhex** [ *sourcefile* ...] **  
unsingle** [ *sourcefile* ...] **  
hqx2bin** [ *sourcefile* ...] **  
single2bin** [ *sourcefile* ...] **  
macbinary** [ *sourcefile* ...]

## Description

**megatron** is used to transform files from BinHex, MacBinary, AppleSingle, or **netatalk** style AppleDouble formats into MacBinary or **netatalk** style AppleDouble formats. The **netatalk** style AppleDouble format is the file format used by **afpd,** the **netatalk** Apple Filing Protocol (AppleShare) server. BinHex, MacBinary, and AppleSingle are commonly used formats for transferring Macintosh files between machines via email or file transfer protocols. **megatron** uses its name to determine what type of tranformation is being asked of it.

If **megatron** is called as **unhex** , **unbin** or **unsingle** , it tries to convert **file** (s) from BinHex, MacBinary, or AppleSingle into AppleDouble format. BinHex is the format most often used to send Macintosh files by e-mail. Usually these files have an extension of ".hqx". MacBinary is the format most often used by terminal emulators "on the fly" when transferring Macintosh files in binary mode. MacBinary files often have an extension of ".bin". Some Macintosh LAN-based email packages use uuencoded AppleSingle format to "attach" or "enclose" files in email. AppleSingle files don't have a standard filename extension.

If **megatron** is called as **hqx2bin** , **single2bin** , or **macbinary** , it will try to convert the **file** (s) from BinHex, AppleSingle, or AppleDouble into MacBinary. This last translation may be useful in moving Macintosh files from your **afpd** server to some other machine when you can't copy them from the server using a Macintosh for some reason.

If **megatron** is called with any other name, it uses the default translation, namely **unhex** .

If no source file is given, or if *sourcefile* is ' **-** ', and if the conversion is from a BinHex or MacBinary file, **megatron** will read from standard input.

The filename used to store any output file is the filename that is encoded in the source file. MacBinary files are created with a ".bin" extension. In the case of conflicts, the old file is overwritten!

## See Also

**[afpd](https://linux.die.net/man/8/afpd)** (8)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJXSrdWAroqY1WQWo67vRyI&pixel=true) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRjYWem6E-gDudDYPm695PFERKPhQXud_Rd8gySirbJQxceaGdoghzdtzGLpbmPZxxSyc0agAaVWpdwObKt8S84PmbLyA)