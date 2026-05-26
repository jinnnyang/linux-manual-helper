---
title: sgml2html(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/sgml2html"
---

# sgml2html(1) - Linux man page

## Name

sgml2html - create HTML output from a LinuxDoc DTD SGML source file

## Synopsis

**sgml2html [generic-option...] [--split** *0|1|2* **] [--toc** *0|1|2* **] [--dosnames] [--imagebuttons]** *file* [.sgml]

## Description

**sgml2html** is an old and obsoleted form of the html converter command of LinuxDoc-Tools. It is recommended to switch the new form **linuxdoc -B html** now. This converts a LinuxDoc DTD SGML source file to HTML output. Output will appear in the top level file *file.html* and *file-n.html* for each section, where *file* is the name of the SGML source file and *n* is the section name.

The attribute/value pair "output=html" is set for conditionals.

## Options

**sgml2html accepts all the generic options described in linuxdoc** (1), and the following specific options:

--split, -s
: What level to split source documents. 0 = don't split, 1 = split by major sections, 2 = split by subsections.

--toc, -T
: What level to generate toc. 0 = don't generate toc at all, 1 = includes major sections(/chapters/parts), 2 = includes subsections.

--dosnames, -h
: Use ".htm" rather than ".html" as the extension of

--imagebuttons, -I
: Use the "next", "previous", and "contents" arrow image icons included in /usr/share/linuxdoc-tools as navigation buttons.

--footer, -F
: 
  Use the specified file as the footer in each resulted html file. Default footer is just plain
  
  ```
  </BODY>\n </HTML>\n
  ```

--header, -H
: 
  Use the specified file as the top part of the header in each resulted html file. Note this is not the full part of the header. (i.e. the title and the links (next,previous,contents) in the default header are retained. Default is
  
  ```
  <!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 3.2 Final//EN">\n
  <HTML>\n <HEAD>\n
  ```

file

The SGML source file, named either *file* or *file.sgml* .

## Files

Many files and executables in /usr/share/linuxdoc-tools and /usr/bin are used.

## Bugs

None known.

## Author

Originally written by Greg Hankins <[greg.hankins@cc.gatech.edu](mailto:greg.hankins@cc.gatech.edu)>, and Cees de Groot <[cg@cdegroot.com](mailto:cg@cdegroot.com)> for SGML-Tools (v1). Currently maintained by Taketoshi Sano <[sano@debian.org](mailto:sano@debian.org)> for Linuxdoc-Tools.

## See Also

**[linuxdoc](https://linux.die.net/man/1/linuxdoc)** (1), **[sgml2info](https://linux.die.net/man/1/sgml2info)** (1), **[sgml2latex](https://linux.die.net/man/1/sgml2latex)** (1), **[sgml2lyx](https://linux.die.net/man/1/sgml2lyx)** (1), **[sgml2rtf](https://linux.die.net/man/1/sgml2rtf)** (1), **[sgml2txt](https://linux.die.net/man/1/sgml2txt)** (1), **[sgmlcheck](https://linux.die.net/man/1/sgmlcheck)** (1).

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEL5YJ2gf-j52obQETscBegE&pixel=true) ![https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRU8Dg6dfKO1k8pBn0EtrRp4rG_xXrsjul99s9lWYYTY3J4rl_E4h1MCGffkMtTm6lSNLTI_jQ-sQL1ZFmXdDifn_EVjA)