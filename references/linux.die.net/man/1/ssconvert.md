---
title: "ssconvert(1): spreadsheet format converter - Linux man pagetemu"
source: "https://linux.die.net/man/1/ssconvert"
---

# ssconvert(1) - Linux man page

## Name

ssconvert - a command line spreadsheet format converter

## Synopsis

**ssconvert** [ *OPTIONS* ] *infile outfile*

**ssconvert** [ *OPTIONS* ] **--merge-to** *outfile infile1 infile2* **...**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEH67uO62Tl1KSH5m0kklASQ&pixel=true) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRbXpYOl-zWJCucyqcvUK9u_faxsZYkP-8fkk8sdewF29HD7oiPFNQXhFZu5gTEWXHBBcTulAXW0p7bQVnqnvNogoITXQ)

**ssconvert** is a command line utility to convert spreadsheet files between various spreadsheet file formats. It is a companion utility to **Gnumeric** , the powerful spreadsheet program created by the GNOME project.

**ssconvert** accepts either file names or URIs as *infile outfile* . The special URIs *fd://0* and *fd://1* can be used for standard input and standard output respectively.

## Options

This program follows the usual GNU command line syntax, with single letter options starting with a single dash ('-') and longer options starting with two dashes ('--').

**Main options**

**--recalc**
: Recalculate all formulas before writing.

**--list-exporters**
: List the available exporters (file formats).

**-T, --export-type=** *ID*
: Specify which exporter to use; see below for a list. This is only necessary when the right format does not follow from the output file name.

**-O, --export-options=** *optionsstring*
: Specify parameters for the chosen exporter. *optionsstring* is a list of *parameter* = *value* pairs, separated by spaces. The parameter names and values allowed are specific to the exporter and are documented below. Multiple parameters can be specified

**--list-importers**
: List the available importers (file formats). **-T, --import-type=** *ID* Specify which importer to use; see below for a list. This is only necessary when the right format does not follow from the input file name.

**-E, --import-encoding=** *STRING*
: Specify an encoding for imported content.

**-M, --merge-to=** *FILENAME*
: Merge a collection of workbooks into one. Sheet size will expand to the largest in all the workbooks. Names in the scope of individual workbooks will end up in the scope of the merged workbook. The merge will be aborted if there are name conflicts.

**Help options**

**-v, --version**
: Display ssconvert's version.

**-h, --help, --usage**
: Display a brief usage message.

**Path options**

**-L, --lib-dir=STRING**
: Set the root library directory.

**-D, --data-dir=STRING**
: Adjust the root data directory.

## List Of Important Ids

Gnumeric_XmlIO:sax

: Gnumeric's XML file format

Gnumeric_Excel:excel_dsf
: Microsoft Excel (tm) 97/2000/XP & 5.0/95 format

Gnumeric_Excel:xlsx
: Microsoft Excel (tm) 2007 ("Office Open XML", OOXML ) format

Gnumeric_pdf:pdf_assistant
: Portable Document Format

Gnumeric_stf:stf_assistant
: Text export (configurable) (*.txt)

Gnumeric_stf:stf_csv
: Comma Separated Values

## List Of Less Important Ids

Gnumeric_sylk:sylk

: SYmbolic LinK (SYLK) or Multiplan format

Gnumeric_Excel:excel_biff8
: Microsoft Excel (tm) 97/2000/XP format

Gnumeric_Excel:excel_biff7
: Microsoft Excel (tm) 5.0/95 format

Gnumeric_dif:dif
: Data Interchange Format (*.dif)

Gnumeric_html:roff
: TROFF (*.me) format.

Gnumeric_html:latex_table
: LaTeX 2e (*.tex) table fragment

Gnumeric_html:latex
: LaTeX 2e (*.tex)

Gnumeric_html:xhtml_range
: XHTML range - for export to clipboard

Gnumeric_html:xhtml
: XHTML (*.html)

Gnumeric_html:html40frag
: HTML (*.html) fragment

Gnumeric_html:html40
: HTML 4.0 (*.html)

Gnumeric_html:html32
: HTML 3.2 (*.html)

Gnumeric_OpenCalc:openoffice
: OpenDocument or OpenOffice Calc (*.ods) format

Gnumeric_paradox:paradox
: Paradox database (*.db) format

## OPTIONS FOR THE PORTABLE DOCUMENT FORMAT (*.pdf) EXPORTER

sheet

Name of the workbook sheet to operate on.

paper

Paper size. Valid values include " **A4** " for ISO A4 and " **na_letter_8.5x11in** " for US Letter.

## OPTIONS FOR THE CONFIGURABLE TEXT (*.txt) EXPORTER

sheet

Name of the workbook sheet to operate on.

eol

End Of Line convention; how lines are terminated. " **unix** " for linefeed, " **mac** " for carriage return; " **windows** " for carriage return plus linefeed.
charset
: The character encoding of the output. Defaults to UTF-8.

locale

quote

The character or string used for quoting fields. Defaults to " **\"** " (quotation mark / double quote).
separator
: The string used to separate fields. Defaults to space.

format

Acceptable values: " **automatic** ", " **raw** ", or " **preserve** ".
transliterate-mode
: How to handle characters that cannot be represented in the chosen output character set. Acceptable values: " **transliterate** ", or " **escape** ".

quoting-mode
: When does data need to be quoted? " **never** ", " **auto** " (puts quotes where needed), or " **always** ". Defaults to " **never** ".

quoting-on-whitespace
: Controls whether initial or terminal whitespace forces quoting. Defaults to **TRUE** .

## Examples

To convert the gnumeric file *foo.gnumeric* to a Microsoft Excel(TM) format file *foo.xls* :

**ssconvert** *foo.gnumeric foo.xls*

The export format can be specified explicitly, to override the default (which is based on the file extension):

**ssconvert --export-type=** Gnumeric_stf:stf_csv *foo.xls foo.txt*

To convert an Excel format file *statfuns.xls* to a text file, specifying the semicolon as the separator character:

**ssconvert -O 'separator=; format=raw'** *samples/excel/statfuns.xls statfuns.txt*

## License

**ssconvert** is licensed under the terms of the General Public License (GPL), version 2. For information on this license look at the source code that came with the software or see the GNU project page.

## Copyright

The copyright on the **gnumeric** software and source code is held by the individual authors as is documented in the source code.

## Author

**ssconvert** 's primary author is Jody Goldberg <[jody@gnome.org](mailto:jody@gnome.org)>; **ssconvert** builds on the **gnumeric** codebase.

The initial version of this manpage was written by J.H.M. Dassen (Ray) <[jdassen@debian.org](mailto:jdassen@debian.org)>.

## See Also

**[gnumeric](https://linux.die.net/man/1/gnumeric)** (1), **[ssgrep](https://linux.die.net/man/1/ssgrep)** (1), **[ssindex](https://linux.die.net/man/1/ssindex)** (1)

The Gnumeric Homepage.

The GNOME project page.