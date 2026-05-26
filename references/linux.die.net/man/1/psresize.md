---
title: psresize(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/psresize"
---

# psresize(1) - Linux man page

## Name

psresize - rescale and centre the pages of a PostScript file

## Synopsis

**psresize** [ **-w *width*** ] [ **-h *height*** ] [ **-p *paper*** ] [ **-W *width*** ] [ **-H *height*** ] [ **-P *paper*** ] [ **-q** ] [ *infile* [ *outfile* ] ]

## Description

*Psresize* rescales and centres a document on a different size of paper. The input PostScript file should follow the Adobe Document Structuring Conventions.

The *-w* option gives the output paper width, and the *-h* option gives the output paper height, normally specified in **cm** or **in** to convert PostScript's points (1/72 of an inch) to centimeters or inches. The *-p* option can be used as an alternative, to set the output paper size to **a3, a4, a5, b5, letter, legal, tabloid, statement, executive, folio, quarto, 10x24** or **_glibc,** where latter one means the format of the current locale. The default output paper size is **_glibc.**

The *-W* option gives the input paper width, and the *-H* option gives the input paper height. The *-P* option can be used as an alternative, to set the input paper size. The default input paper size is **_glibc.**

*Psresize* normally prints the page numbers of the pages output; the *-q* option suppresses this.

## Examples

The following command can be used to convert a document on A4 size paper to letter size paper:

psresize -PA4 -pletter in.ps out.ps

## Environment Variables

**LC_ALL, LC_PAPER**
: These variables are specifying the papertype when used paper is **_glibc.** For details see the ***[locale](https://linux.die.net/man/7/locale)** (7)* manpage.

## Author

Copyright © Angus J. C. Duggan 1991-1995

## See Also

***[psbook](https://linux.die.net/man/1/psbook)** (1)* , ***[psselect](https://linux.die.net/man/1/psselect)** (1)* , ***[pstops](https://linux.die.net/man/1/pstops)** (1)* , ***[epsffit](https://linux.die.net/man/1/epsffit)** (1)* , ***[psnup](https://linux.die.net/man/1/psnup)** (1)* , ***psresize** (1)* , ***[psmerge](https://linux.die.net/man/1/psmerge)** (1)* , ***[fixscribeps](https://linux.die.net/man/1/fixscribeps)** (1)* , ***[getafm](https://linux.die.net/man/1/getafm)** (1)* , ***[fixdlsrps](https://linux.die.net/man/1/fixdlsrps)** (1)* , ***[fixfmps](https://linux.die.net/man/1/fixfmps)** (1)* , ***[fixpsditps](https://linux.die.net/man/1/fixpsditps)** (1)* , ***[fixpspps](https://linux.die.net/man/1/fixpspps)** (1)* , ***[fixtpps](https://linux.die.net/man/1/fixtpps)** (1)* , ***[fixwfwps](https://linux.die.net/man/1/fixwfwps)** (1)* , ***[fixwpps](https://linux.die.net/man/1/fixwpps)** (1)* , ***[fixwwps](https://linux.die.net/man/1/fixwwps)** (1)* , ***[extractres](https://linux.die.net/man/1/extractres)** (1)* , ***[includeres](https://linux.die.net/man/1/includeres)** (1)*

## Trademarks

**PostScript** is a trademark of Adobe Systems Incorporated.

## Bugs

*Psresize* does not accept all DSC comments.

## Referenced By

**[fixmacps](https://linux.die.net/man/1/fixmacps)** (1) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEP_wH16QyS_Qp7RLsEI6O-8&pixel=true) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR9xvAvQLPF82IQ_yT_yEtdYSBm4LQicyrF5CvEoFxU6ab27QnrfE40ozL-YrVhRGzW1cH4xqh0R9Jy5KCz8fqOEWvQdQ)