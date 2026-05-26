---
title: "xkbprint(1): print XKB keyboard description - Linux man pagetemutemu"
source: "https://linux.die.net/man/1/xkbprint"
---

# xkbprint(1) - Linux man page

## Name

xkbprint - print an XKB keyboard description

## Synopsis

**xkbprint** [options] source [ output_file ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESECvXwlVNvZoedsk7iLqcJI8&pixel=true) ![https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTMHq1zpyks8PJwwc6kDv62ZjZuF0FA8MNZ_2Eego_SVjnksssjzFOs1Unm1HBGWqfI30oMaFc50pArAkz_QBgGKGTGHA)

The *xkbprint* command generates a printable or encapsulated PostScript description of the XKB keyboard description specified by *source* . The *source* can be any compiled keymap (.xkm) file that includes a geometry description or an X display specification. If an *output_file* is specified, xkbprint writes to it. If no output file is specified, xkbprint creates replaces the extension of the source file with *.ps* or *.eps* depending on the requested format. If the source is a non-local X display (e.g.:0), xkbprint appends the appropriate prefix to the display specification, replacing the colon with a dash. For a local display, xkprint uses server- *n* where *n* is the number of the display.

## Options

**-?, -help**
: Prints a usage message.

**-color**
: Print using the colors specified in the geometry file; by default, xkbprint prints a black-and-white image of the keyboard.

**-dflts**
: Attempt to compute default names for any missing components, such as keys.

**-diffs**
: Show symbols only where they are explicitly bound.

**-eps**
: Generate an encapsulated PostScript file.

**-fit**
: Fit the keyboard image on the page (default).

**-full**
: Print the keyboard at full size.

**-grid *res***
: Print a grid with *res* mm resolution over the keyboard.

**-if *fontName***
: Specifies an internal PostScript type 1 font to dump to the specified output file or to *fontName* .pfa, if no output file is specified. No keyboard description is printed if an internal font is dumped.

**-label *type***
: Specifies the labels to be printed on keys; legal types are: *none* , *name* , *code* , *symbols* .

**-lc *<locale>***
: Specifies a locale in which KeySyms should be resolved.

**-level1**
: Generate level 1 PostScript.

**-level2**
: Generate level 2 PostScript.

**-lg *group***
: Print symbols in keyboard groups starting from *group* .

**-ll *level***
: Print symbols starting from shift level *level* .

**-mono**
: Generate black-and-white image of keyboard (default).

**-n *num***
: Print *num* copies.

**-nkg *num***
: Print the symbols in *num* keyboard groups.

**-npk *num***
: Number of keyboard images to print on each page; for EPS files, this specifies the total number of keyboard images to print.

**-o *file***
: Write output to *file* .

**-R *directory***
: Use *directory* as the root directory; all path names are interpreted relative to *directory* .

**-pict *which***
: Controls use of pictographs instead of keysym names where available. *which* can be any of *all* , *none* , or *common* (default).

**-synch**
: Forces synchronization for X requests.

**-w *level***
: Sets warning level (0 for no warning, 10 for all warnings).

## See Also

***[x](https://linux.die.net/man/7/x)** (7)* , ***[xkbcomp](https://linux.die.net/man/1/xkbcomp)** (1)*

## Copyright

Copyright 1995, Silicon Graphics Computer Systems Copyright 1995, 1998 The Open Group  
See ***[x](https://linux.die.net/man/7/x)** (7)* for a full statement of rights and permissions.

## Author

Erik Fortune, Silicon Graphics '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESECvXwlVNvZoedsk7iLqcJI8&pixel=true) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTVVj7amfSO1RQy-2Kdd1lhBOTVrurRHdz_DAR6vyncCLtaQBo3m1dt9RdTNed9T5P-7CdPRi7EVDlYa6_JgNcJLznMfA)