---
title: "unbin(1): Macintosh file format transformer - Linux man pagetemu"
source: "https://linux.die.net/man/1/unbin"
---

# unbin(1) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGuhcQA4bVaERF6Bvyx-o_k&pixel=true) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-goods-image-g/2079f61f2c/cd2f47fa-3813-4ec4-91be-85b03a6aa23b_5184x5184.jpeg.format.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-goods-image-g/2079f61f2c/cd2f47fa-3813-4ec4-91be-85b03a6aa23b_5184x5184.jpeg.format.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSr1qe9uPTtJxuapvACM5LiFgtk1fm4ju3GEo54BDOkDk7QZmzgzUL9J5QQyYvHtim8yAy20mDOA1CEUZcO0gD_PfrTsQ)