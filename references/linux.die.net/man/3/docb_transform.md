---
title: "docb_transform(3): Transform XML to HTML - Linux man pagetemu"
source: "https://linux.die.net/man/3/docb_transform"
---

# docb_transform(3) - Linux man page

## Name

docb_transform - Transform XML to HTML

## Description

*docb_transform* contains functions for transforming XML documentation source code to HTML.

## Exports

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESECN_cDrYcItr1K2Yw59GQco&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRTcWQ6JdeDeyx8Y9CT3Z2ZEVOYbSNFTkDfmTw4xFyqK3b-hSpBQPvHSu6erVoU0Pcpi1PBatl8Wxc1jh_J6o6fAnOp2A)

**file(File) -> ok | {error, Reason}  
file(File, Options) -> ok | {error, Reason}**

: Types:
: File = string()  
  Options = [Opt]  
  Opt -- see below
: 
  Transforms XML documentation source code to HTML.
  
  *File* is a documentation source file, given with or without the *.xml* extension as *Name.xml* or *Name* .
  
  If *File* contains XML code according to a basic DTD ( *chapter* , *erlref* , ...), the resulting HTML file is named *Name.html* .
  
  If *File* contains XML code according to a compound DTD ( *application* or *part* ), several files are created:
: 
  *
  
  A cover page for the application with two frames, *Name_frame.html* .
  
  *
  
  The contents of the left frame and a front page, *Name.html* and *Name_first.html* .
  
  *
  
  A bibliography and a glossary, *Name_cite.html* and *Name_term.html* .
  
  *
  
  In the case of an *application* DTD an index is created, *Name.kwc* and *Name_index.html* .
  
  *
  
  One HTML file for each file included from *File* .
  
  *
  
  Also, if there exists a *fascicules.xml* file where the value of the *entry* attribute for *File* is *"yes"* , the cover page is copied to *index.html* .

## Options

*{html_mod, Module}, Module=atom()* :

: A callback module can be used for specifying HTML snippets that should be included in the generated HTML files, see below.

*{outdir, Dir}, Dir=string()* :
: Destination for generated files. Default is current working directory.

*{number, Number}, Number=int()* :
: First chapter number when transforming a *chapter* file. Default is 1.

*{ptype, unix|windows}* :
: For *path* elements, the specified file path should be presented.

*silent* :
: Silent - no warnings, only error information is printed.

*{top, Index}, Index=string()* :
: Specifies the value of "Top" in the left frame of a front page, which normally should be some kind of top index file for the documentation.

*{vsn, Vsn}, Vsn=string()* :
: Application version number. Overrides a version number defined in the XML document. Visible in the left frame and on the front page.

*{term_defs, File}, File=string()* :
: Use the global glossary definitions in *File* , which should contain a list of tuples *{Id, Name, Definition, Owner}* . See the section **<term>, <termdef> - Glossary** in the User's Guide.

*{cite_defs, File}, File=string()* :
: Use the global bibliography definitions in *File* , which should contain a list of tuples *{Id, Title, Info, Owner}* . See the section **<cite>, <citedef> - Bibliography** in the User's Guide.

## Callback Module

A *html_mod* callback module can include the functions specified below. Note that there is no check that the resulting HTML code is valid. All functions are optional.

## Exports

**Module:head() -> string()**

: 
  Defines a HTML snippet to be included in the head of a document, after the *<HEAD>* start tag and *<TITLE>* tag:
  
  ```
  <HTML>
  <HEAD>
    <TITLE>...</TITLE>
    - snippet is included here -
    ...
  </HEAD>
  </HTML>
  ```

**Module:top() -> string()**
: Defines a HTML snippet to be included at the top of a document, after the *<BODY>* start tag.

**Module:bottom() -> string()**
: Defines a HTML snippet to be included at the bottom of a document, before the *</BODY>* end tag.

**Module:seealso(SeeAlso) -> Href**
: Types:
: SeeAlso = Href = string()
: 
  When referring to another part of the document, or another document, the XML tag *<seealso>* is used: *<seealso marker="File#Marker">...text...</seealso>* . By default, this is translated to *<A HREF="File.html#Marker>...text...</A>* .
  
  This function makes it possible to specify an alternative translation *Href* of the *marker* attribute value *SeeAlso* . For example, in OTP this is used to resolve cross references between applications.

## Referenced By

**[docbuilder](https://linux.die.net/man/6/docbuilder)** (6)