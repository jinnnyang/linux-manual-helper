---
title: xmlfmt(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/xmlfmt"
---

# xmlfmt(1) - Linux man page

## Name

xmlfmt - Print properties of xmlfiles formatted.

## Syntax

xmlfmt [ *options* ]

*path*

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKP9DmNvcX-jjwokPBd0wV4&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/ce05a21b5e54419d92b5154c020d5473-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/ce05a21b5e54419d92b5154c020d5473-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTLnodxsEpIGo8Wa7b3wXS01LunpiOgtHZgejcWc81i3Nu1fx3Hi9-1VJo58KgwRai52Ha5hnrWcaLTQSnainXeihBprA)

Print properties of xmlfiles formatted on a line by line basis.

Format of *path* :
: 
  node:prop = print value of nodes property  
  node.subnode:prop = print value of nodes subnodes property  
  %node = prune last node after match  
  @node = print textual value of node  
  {text}node:prop = prefix value with text  
  {text} = print text, always match  
  /{dflt}node:prop = print default text if prop missing
  
  Special props: * = values of all properties  
  ? = print the names of all properties  
  ?* = print the names and values of all properties: NAME=VALUE
  
  %@/{dflt}{pre}{post}path:prop

## Options

**-f** *file*
: Use *file* as input.

**-d** *delim*
: Use *delim* as output delimiter.

**-p**
: Prune matched nodes.

**-u**
: Keep output as UTF8.

**-n**
: Don't print newlines.

**-w**
: Wrap values containing whitespace.

**-s**
: Strip whitespace from ends of string.

**-U**
: Replace whitespace with underscore.

**-e**
: Use default if property is empty.

**-t**
: Don't add toplevel node.

**-h, --help**
: Output help information and exit.

**-V, --version**
: Output version information and exit.

## Examples

## Authors

Jens L��s <[Jens.Laas@data.slu.se](mailto:Jens.Laas@data.slu.se)>

## See Also

***[xmlgrep](https://linux.die.net/man/1/xmlgrep)** (1) **[xmlmod](https://linux.die.net/man/1/xmlmod)** (1)*