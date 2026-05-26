---
title: "xmlgrep(1): searches XML files - Linux man pagetemutemu"
source: "https://linux.die.net/man/1/xmlgrep"
---

# xmlgrep(1) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKP9DmNvcX-jjwokPBd0wV4&pixel=true) ![https://img.kwcdn.com/product/open/5b5e3822feec402c827881fe61c9cd8e-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/5b5e3822feec402c827881fe61c9cd8e-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKP9DmNvcX-jjwokPBd0wV4&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)