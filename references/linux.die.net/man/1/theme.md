---
title: "theme(1): create web page from template file - Linux man pagetemu"
source: "https://linux.die.net/man/1/theme"
---

# theme(1) - Linux man page

## Name

**theme** - create a web page from a template file

## Synopsis

**theme** [ **-d** *root* ] [ **-E** ] [ **-f** ] [ **-o** *file* ] [ **-p** *pagename* ] [ **-t** *template* ] [ **-V** ] [ *textfile* ]

## Description

The **theme** utility takes a **[markdown](https://linux.die.net/man/7/markdown)** (7)-formatted *textfile* (or stdin if not specified,) compiles it, and combines it with a *template* (

```
page.theme  bydefault) to produce a web page.   If a path to the template is notspecified,  theme  looks for  page.theme  in the current directory, then eachparent directory up to the  document root  (                                                 set with  -d  or, if unset, the root directory  of the system.)  If  page.theme  is found,  theme  copies itto the output, looking for  <?theme action?>  html tags and processing theembedded  action  as appropriate.
 theme  processes the following actions:
       author '          Prints the author  name (s) from the  mkd_doc_author (3)function.
       body '          Prints the formatted  markdown (7) input file.
       date '          Prints the date returned by  mkd_doc_date (3) or, if none,the date the input file was last modified.
       dir '          Prints the directory part of the pagename
        include ( file )               Prints the contents of  file .   markdown (7) translation will  NOT be done on this file.
       source '          The filename part of the pagename.
       style '          Print any stylesheets (see  mkd-extensions (7)) found inthe input file.
       title '          Print the title returned by  mkd_doc_title (3), or, ifthat does not exist, the source filename.
        version                Print the version of  discount (7) that this copy of theme wascompiled with.
    If input is coming from a file and the output was not set with the  -o option,  writes the output to   file-sans-text.html  (if)  file  has a  .text suffix, that will be stripped off and replaced with  .html ; otherwise a .html  will be appended to the end of the filename.)
The options are as follows:
        -d   root               Set the  document root  to  root
        -E '         Normally theme will not expand  <?theme body?>  or  <?themetoc?>  in the  <head>  section, or  <?theme style?>  in the  <body> section, but the  -E  option overrides this and allows expansionseverywhere.
       -f '         Forcibly overwrite existing html files.
        -o   filename               Write the output to  filename .
        -p   path               Set the pagename to  path .
        -t   filename               Use  filename  as the template file.
```

## Return Values

The **theme** utility exits 0 on success, and >0 if an error occurs.

## See Also

**[markdown](https://linux.die.net/man/1/markdown)** (1), **[markdown](https://linux.die.net/man/3/markdown)** (3), **[markdown](https://linux.die.net/man/7/markdown)** (7), **[mkd-extensions](https://linux.die.net/man/7/mkd-extensions)** (7).

## Author

David Parsons ([orc@pell.chi.il.us](mailto:orc@pell.chi.il.us))

MASTODON January 23, 2008 MASTODON

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKeOMiNFtagLngSQjA5cVZA&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR_pjQwB1DAfa9Q3cUEkO2xFgI4pYYeqweB5PO6JbfjU2W1xV0H0Y2saQLSUV6fHCVIrEYo4Yb8SW02smopZo24eyv3wA)