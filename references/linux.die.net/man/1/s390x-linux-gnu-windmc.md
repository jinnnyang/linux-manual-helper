---
title: s390x-linux-gnu-windmc(1) - Linux man pagetemutemu
source: "https://linux.die.net/man/1/s390x-linux-gnu-windmc"
---

# s390x-linux-gnu-windmc(1) - Linux man page

## Name

windmc - generates Windows message resources.

## Synopsis

windmc [options] input-file

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPxYXvzXndSFDwBG4X8qAl0&pixel=true) ![https://img.kwcdn.com/product/open/5b5e3822feec402c827881fe61c9cd8e-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/5b5e3822feec402c827881fe61c9cd8e-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d65267f2-19b1-4626-8181-a16625620d7f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d65267f2-19b1-4626-8181-a16625620d7f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQt4UpCvFMUO_T-ZSTyEaZERcv7H48k3NRCOHEDF_NPsHygt7jnBQ9Ylnt_NX8dsWLjAn9TRUYWB-rcLYot8MnEx2mj0g)

**windmc** reads message definitions from an input file (.mc) and translate them into a set of output files. The output files may be of four kinds:

"h"

A C header file containing the message definitions.
"rc"
: A resource file compilable by the **windres** tool.

"bin"
: One or more binary files containing the resource data for a specific message language.

"dbg"
: A C include file that maps message id's to their symbolic name.

The exact description of these different formats is available in documentation from Microsoft.

When **windmc** converts from the "mc" format to the "bin" format, "rc", "h", and optional "dbg" it is acting like the Windows Message Compiler.

## Options

**-a**
**--ascii_in**
: Specifies that the input file specified is ASCII . This is the default behaviour.

**-A**
**--ascii_out**
: Specifies that messages in the output "bin" files should be in ASCII format.

**-b**
**--binprefix**
: Specifies that "bin" filenames should have to be prefixed by the basename of the source file.

**-c**
**--customflag**
: Sets the customer bit in all message id's.

**-C** *codepage*
**--codepage_in** *codepage*
: Sets the default codepage to be used to convert input file to UTF16 . The default is ocdepage 1252.

**-d**
**--decimal_values**
: Outputs the constants in the header file in decimal. Default is using hexadecimal output.

**-e** *ext*
**--extension** *ext*
: The extension for the header file. The default is .h extension.

**-F** *target*
**--target** *target*
: Specify the BFD format to use for a bin file as output. This is a BFD target name; you can use the **--help** option to see a list of supported targets. Normally **windmc** will use the default format, which is the first one listed by the **--help** option.

**-h** *path*
**--headerdir** *path*
: The target directory of the generated header file. The default is the current directory.

**-H**
**--help**
: Displays a list of command line options and then exits.

**-m** *characters*
**--maxlength** *characters*
: Instructs **windmc** to generate a warning if the length of any message exceeds the number specified.

**-n**
**--nullterminate**
: Terminate message text in "bin" files by zero. By default they are terminated by CR/LF .

**-o**
**--hresult_use**
: Not yet implemented. Instructs "windmc" to generate an OLE2 header file, using HRESULT definitions. Status codes are used if the flag is not specified.

**-O** *codepage*
**--codepage_out** *codepage*
: Sets the default codepage to be used to output text files. The default is ocdepage 1252.

**-r** *path*
**--rcdir** *path*
: The target directory for the generated "rc" script and the generated "bin" files that the resource compiler script includes. The default is the current directory.

**-u**
**--unicode_in**
: Specifies that the input file is UTF16 .

**-U**
**--unicode_out**
: Specifies that messages in the output "bin" file should be in UTF16 format. This is the default behaviour.

**-v**
**--verbose**
: Enable verbose mode.

**-V**
**--version**
: Prints the version number for **windmc** .

**-x** *path*
**--xdgb** *path*
: The path of the "dbg" C include file that maps message id's to the symbolic name. No such file is generated without specifying the switch.

**@** *file*
: 
  Read command-line options from *file* . The options read are inserted in place of the original @ *file* option. If *file* does not exist, or cannot be read, then the option will be treated literally, and not removed.
  
  Options in *file* are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The *file* may itself contain additional @ *file* options; any such options will be processed recursively.

## See Also

the Info entries for *binutils* .

## Copyright

Copyright © 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012 Free Software Foundation, Inc.

Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled " GNU Free Documentation License".

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPxYXvzXndSFDwBG4X8qAl0&pixel=true) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)