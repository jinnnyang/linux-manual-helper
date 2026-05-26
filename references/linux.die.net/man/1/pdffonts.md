---
title: pdffonts(1) - Linux man page
source: "https://linux.die.net/man/1/pdffonts"
---

# pdffonts(1) - Linux man page

## Name

pdffonts - Portable Document Format (PDF) font analyzer (version 3.00)

## Synopsis

**pdffonts** [options] [ *PDF-file* ]

## Description

**Pdffonts** lists the fonts used in a Portable Document Format (PDF) file along with various information for each font.

The following information is listed for each font:

**name**
: the font name, exactly as given in the PDF file (potentially including a subset prefix)

**type**
: the font type -- see below for details

**emb**
: "yes" if the font is embedded in the PDF file

**sub**
: "yes" if the font is a subset

**uni**
: "yes" if there is an explicit "ToUnicode" map in the PDF file (the absence of a ToUnicode map doesn't necessarily mean that the text can't be converted to Unicode)

**object ID**
: the font dictionary object ID (number and generation)

PDF files can contain the following types of fonts:

> Type 1

> Type 1C -- aka Compact Font Format (CFF)

> Type 3

> TrueType

> CID Type 0 -- 16-bit font with no specified type

> CID Type 0C -- 16-bit PostScript CFF font

> CID TrueType -- 16-bit TrueType font

## Options

**-f** *number*
: Specifies the first page to analyze.

**-l** *number*
: Specifies the last page to analyze.

**-opw** *password*
: Specify the owner password for the PDF file. Providing this will bypass all security restrictions.

**-upw** *password*
: Specify the user password for the PDF file.

**-v**
: Print copyright and version information.

**-h**
: Print usage information. ( **-help** and **--help** are equivalent.)

## Exit Codes

The Xpdf tools use the following exit codes:

1. No error.
2. Error opening a PDF file.
3. Error opening an output file.
4. Error related to PDF permissions.
5. Other error.

## Author

The pdffonts software and documentation are copyright 1996-2004 Glyph & Cog, LLC.

## See Also

***[pdftops](https://linux.die.net/man/1/pdftops)** (1)* , ***[pdftotext](https://linux.die.net/man/1/pdftotext)** (1)* , ***[pdfinfo](https://linux.die.net/man/1/pdfinfo)** (1)* , ***[pdftoppm](https://linux.die.net/man/1/pdftoppm)** (1)* , ***[pdfimages](https://linux.die.net/man/1/pdfimages)** (1)* ,

## Referenced By

**[xpdf](https://linux.die.net/man/1/xpdf)** (1)