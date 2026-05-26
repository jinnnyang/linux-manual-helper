---
title: "xmlngrep(1): searches XML files - Linux man pageTemu"
source: "https://linux.die.net/man/1/xmlngrep"
---

# xmlngrep(1) - Linux man page

## Name

xmlgrep - searches XML files

## Syntax

xmlgrep [ *options* ] [ *level* ] *path*

## Description

Select subsets of xmlfiles for output.

Format of *path* :
: 
  PATH = NODE(.NODE)*
  
  NODE = NAME(:SELECTOR)*
  
  SELECTOR = PROP(=|!=|~=)([*]|VALUE)
  
  When using PCRE ( prop~=regex ) be careful to escape any '.'s. That is "ab.*z" must be given as "ab.*z".

## Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEANdw5HJJxkNgxFts9YUgig&pixel=true) ![img](https://mktimg.kwcdn.com/material-image/674dcf1a-f80a-49e5-a90d-8aa50b1e22fb.png) ">![](https://aimg.kwcdn.com/upload_aimg/material_res/da88290c-664e-470c-be68-ae9ef78ec406.png.slim.png) ![img](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQsUYXY-6mvfwMZy8uBbo5k-36qpZ1Sd14rCpbR-B3uFB26YM_XZ9FvObwVpeqZ2Bq7NvXm8L2lCnhoanECgh9pFMw_rw)

**-f** *file*
: 
  Use *file* as input.

**-d** *delim*
: 
  Use *delim* as output delimiter.

**-D** *delim*
: 
  Replace delimiter with *delim* when encountered in the document.

**-x**
: 
  Remove all text nodes.

**-q**
: 
  Silent. Output nothing.

**-u**
: 
  Keep UTF8 as output encoding of text.

**-g**
: 
  Search globaly.

**-S**
: 
  Do not invoke xmlserver.

**-K --killserver**
: 
  Kill any active xmlserver on given file.

**-T**
: 
  Make sure to print the XML documents topnode.
  
  This is useful for stacked xmlgreps.

**-p**
: 
  Do NOT prune unmatched nodes.

**-c**
: 
  Output only children of the matched nodes (and at the matched level).

**-N**
: 
  Loadtest. Do nothing after parsing xmlfile.

**-h, --help**
: 
  Output help information and exit.

**-V, --version**
: 
  Output version information and exit.

## Exit Status

Exit with zero status if a match is found, otherwise exit with non-zero status.

## Examples

Test file:

<?xml version="1.0" encoding="ISO-8859-1"?>  
<top>  
<a>

<b u="kalle">B1</b>

</a>

<a>

<b>B2</b>

<c>C1<b>B3</b></c>

</a>

<m>

Some text here..

</m>

<multi u="groda" id="150"/>

<multi u="kalle" id="150"/>

</top>

Look for node sequence "top->a->b" (levelwise). Display from level 2.  
$ xmlgrep -f test.xml 2 top.a.b  
<b u="kalle">B1</b>  
<b>B2</b>

Look for node "c" anywhere in tree.  
$ xmlgrep -gf test.xml 0 c  
<c>C1<b>B3</b></c>

Look for node "b" with property "u" with value "kalle".  
$ xmlgrep -f test.xml 2 top.a.b:u=kalle  
<b u="kalle">B1</b>

Node named multi where u is not "groda" and id is 150.  
$ xmlgrep -gf test.xml 0 multi:u!=groda:id=150  
<multi u="kalle" id="150"/>

## Authors

Jens L��s <[Jens.Laas@data.slu.se](mailto:Jens.Laas@data.slu.se)>

## See Also

***[xmlfmt](https://linux.die.net/man/1/xmlfmt)** (1) **[xmlmod](https://linux.die.net/man/1/xmlmod)** (1)*