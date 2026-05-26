---
title: schema2example(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/schema2example"
---

# schema2example(1) - Linux man page

## Name

xml2example - convert XML schema knowledge into Perl or XML examples

## Synopsis

```
xml2example xml-file  schema-file (s)  >outfile

xml2example -x xml-file -s  schema-file (s) -o outfile
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEcq7gNnAm26q-ZLCyJluTU&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQNGw4Aow1Olv3HoYIuC3g1YjG_zdQVUeymvDTD5kkYgMvWQGCKTetnJG3ZZneUN9ckhC_dQtMlCSQlVPP-fDdiDILb-A)

XML schemas are quite hard to read, certainly when multiple name-spaces are involved. The *template()* function in XML::Compile::Schema function can help displaying the expected structure of a message; this module is a wrapper around that function.

**Options**

You can either specify an XML message filename and one or more schema filenames as arguments, or use the options.
--xml|-x filename
: The file which contains the xml message. A single dash means "stdin".

--schema|-s **filename** (s)
: This option can be repeated, or the filenames separated by comma's, if you have more than one schema file to parse. All imported and included schema components have to be provided explicitly.

--type|-t TYPE
: 
  The type of the root element, required if the XML is not namespaceo qualified, although the schema is. If not specified, the root element is automatically inspected.
  
  The TYPE notation is "{namespace}localname". Be warned to use quoting on the UNIX command-line, because curly braces have a special meaning for the shell.

--output|-o filename
: By default, the output is to stdout.

--show STRING
: A comma seperated list of comment components which should be included, by default "ALL". An empty string or "NONE" will exclude all comments. The STRING can also be a comma separated combination of "struct", "type", "occur", and "facets".

## See Also

This module is part of Perl's XML-Compile distribution. Website: [http://perl.overmeer.net/xml-compile/](http://perl.overmeer.net/xml-compile/)

## License

Copyrights 2008 by Mark Overmeer. For other contributors see ChangeLog.

This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See [http://www.perl.com/perl/misc/Artistic.html](http://www.perl.com/perl/misc/Artistic.html)