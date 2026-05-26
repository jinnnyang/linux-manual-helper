---
title: "sgml2xml(1): SGML to XML converter - Linux man pagetemu"
source: "https://linux.die.net/man/1/sgml2xml"
---

# sgml2xml(1) - Linux man page

## Name

osx - An SGML to XML converter

## Synopsis

**osx** [ **-CeghnRvx** ] [ **-a** *name* ] [ **-A** *architecture* ] [ **-b** *encoding* ] [ **-c** *catalog_file* ] [ **-d** *directory* ] [ **-D** *directory* ] [ **-i** *name* ] [ **-f** *file* ] [ **-l** *dtd_file* ] [ **-w** *warning_type* ] [ **-x** *xml_output_option* ...] [ *sysid* ...]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEL5YJ2gf-j52obQETscBegE&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/da049251-07a0-4d23-b007-0b5be35f75dd.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/da049251-07a0-4d23-b007-0b5be35f75dd.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSjQzd37IWqMz9jtqOIqeyfuaAxpy3nYV2ERAD4b4UBOG9-N_RDF65cntuEWgdIucihMeZ58PZnDzsJ3F1aRljRf3rviA)

**osx** converts SGML to XML. **osx** parses and validates the SGML document contained in

and writes an equivalent XML document to the standard output. **osx** will warn about SGML constructs which have no XML equivalent.
Part of an SGML System Conforming to International Standard ISO 8879 -- Standard Generalized Markup Language. An SGML Extended Facilities system conforming to Annex A of International Standard ISO/IEC 10744 -- Hypermedia/Time-based Structuring Language.

## Options

The following options are available:

**-a** *name* , **--activate=** *name*

: Make doctype or linkname *name* active.

**-A** *name* , **--architecture=** *name*
: Parse with respect to architecture *name* .

**-b** *encoding* , **--encoding=** *encoding*
: Use the BCTF *encoding* for output. By default **osx** uses UTF-8.

**-c** *sysid* , **--catalog=** *sysid*
: Map public identifiers and entity names to system identifiers using the catalog entry file whose system identifier is *sysid* .

**-C** , **--catalogs**
: This has the same effect as in ****[onsgmls](https://linux.die.net/man/1/onsgmls)** (1)** .

**-d** *directory* , **--entity_output_location=** *directory*
: Place output files in *directory* .

**-D** *directory* , **--directory=** *directory*
: Search *directory* for files specified in system identifiers. This has the same effect as in ****[onsgmls](https://linux.die.net/man/1/onsgmls)** (1)** .

**-e** , **--open-entities**
: Describe open entities in error messages.

**-E** *max_errors* , **--max-errors=** *max_errors*
: Give up after *max_errors* errors.

**-f** *file* , **--error-file=** *file*
: Redirect errors to *file* . This is useful mainly with shells that do not support redirection of stderr.

**-g** , **--open-elements**
: Describe open elements in error messages.

**-h** , **--help**
: Display a help text and exit.

**-i** *name* , **--include=** *name*
: This has the same effect as in ****[onsgmls](https://linux.die.net/man/1/onsgmls)** (1)** .

**-l** *dtd-file* , **--dtd_location=** *dtd-file*
: Specify that the resulting XML file should conform to the DTD in *dtd-file* .

**-n** , **--error-numbers**
: Show error numbers in error messages.

**--references**
: Show references in error messages.

**-R** , **--restricted**
: This has the same effect as in ****[onsgmls](https://linux.die.net/man/1/onsgmls)** (1)** .

**-v** , **--version**
: Print the version number and exit.

**-w** *type* , **--warning=** *type*
: Control warnings and errors according to type. This has the same effect as in ****[onsgmls](https://linux.die.net/man/1/onsgmls)** (1)** .

**-x** *xml_output_option* , **--xml-output-option=** *xml_output_option*
: 
  Control the XML output according to the value of *xml_output_option* as follows:
  
  **no-nl-in-tag** Don't use newlines inside start-tags. Usually **osx** uses newlines inside start-tags so as to reduce the probability of excessively long lines.
  
  **id** Output attribute declarations for ID attributes.
  
  **notation** Output declarations for notations.
  
  **ndata** Output declarations for external data entities. XML requires these to be NDATA. **osx** will warn about CDATA and SDATA external data entities and output them as NDATA entities.
  
  **cdata** Use XML CDATA sections for CDATA marked sections and for elements with a declared content of CDATA.
  
  **comment** Output comment declarations. Comment declarations in the DTD will not be output.
  
  **lower** Prefer lower case. Names that were subjected to upper-case substitution by SGML will be folded to lower case. This does not include reserved names; XML requires these to be in upper-case.
  
  **pi-escape** Escape &<> in the contents of processing instructions using the amp, lt and gt entities. This allows processing instructions to contain the string >?, but requires that applications handle the escapes.
  
  **empty** Use the <e/> syntax for element types e declared as EMPTY.
  
  **attlist** Output an ATTLIST declaration for every element specifying the type of all attributes. The default will always be #IMPLIED.
  
  **report-input-sources** Output a processing instruction to report when an input source other than the main file is opened or closed in the instance. Do not report any input source changes in the DTD.
  
  **report-entities** Output a processing instruction to report when an external entity reference has been resolved in the instance. Do not report any entity resolutions in the DTD.
  
  **no-expand-external** Preserve external entities, write a declaration driver file named "extEntities.dtf", and include that file in the instance's internal subset.
  
  **no-expand-internal** Preserve internal entities, write a declaration driver file named "intEntities.dtf", and include that file in the instance's internal subset.
  
  **no-external-decl** Do not include the external entities declaration driver file in the instance's internal subset.
  
  **no-internal-decl** Do not include the internal entities declaration driver file in the instance's internal subset.
  
  **no-output-outside-outdir** When preserving external entities, do not write output files outside the specified output directory ("." by default). In other words, if an external entity's system identifier includes enough instances of ".." to cause osx to write a file outside (above) the output directory, exit (by default osx will issue a warning but will write the file and continue.
  
  **no-overwrite** When preserving internal or external entities, multiple output files will be written. If this option is specified, do not overwrite existing files; instead, attempt to append a number to the end of the original filename to create a unique filename. Exit with an error if too many (100) such files already exist.
  
  **preserve-case** Preserve casing as specified in the DTD for element names; attribute names; attribute values which are token lists.
  
  **sdata-as-pis** When translating SDATA entities (whether expanding them or providing a definition for them in the output's internal subset), express them as processing instructions instead of as general internal entities.
  
  Multiple **-x** options are allowed.

## See Also

****[onsgmls](https://linux.die.net/man/1/onsgmls)** (1)** , ****[ospam](https://linux.die.net/man/1/ospam)** (1)** , ****onsgmlnorm** (1)** , ****[ospent](https://linux.die.net/man/1/ospent)** (1)**

## Authors

**James Clark**

: Author.

**Ian Castle** <[ian.castle@openjade.org](mailto:ian.castle@openjade.org)>
: Author.

## Copyright

## Referenced By

**[db2x_xsltproc](https://linux.die.net/man/1/db2x_xsltproc)** (1), **[sgml2xml-isoent](https://linux.die.net/man/1/sgml2xml-isoent)** (1)