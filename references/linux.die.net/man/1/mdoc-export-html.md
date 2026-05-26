---
title: "mdoc-export-html(1): Convert mdoc XML to HTML - Linux man page"
source: "https://linux.die.net/man/1/mdoc-export-html"
---

# mdoc-export-html(1) - Linux man page

## Name

mdoc export-html - Convert **[mdoc](https://linux.die.net/man/5/mdoc)** (5) XML to HTML.

## Synopsis

**mdoc export-html** [OPTION]* DIRECTORIES

## Description

**mdoc export-html** creates HTML files from the **[mdoc](https://linux.die.net/man/5/mdoc)** (5)-formatted documentation XML files within *DIRECTORIES* .

## Options

**--ext** = *EXTENSION*

: 
  The file extension to use for created files.
  
  This defaults to *html* .

**--default-template**
: Writes the default XSLT used to *stdout* .

**--template** = *FILE*
: 
  An XSLT file to use to generate the created files.
  
  If not specified, uses the template produced by *--dump-template* .
  
  See the *TEMPLATE FORMAT* section below for more information.

**-o** , **--out** = *DIRECTORY*
: Write the created files within directory *DIRECTORY* .

**-h** , **-?** , **--help**
: Display a help message and exit.

## Template Format

The template file is an XSLT which needs to process the following input XML document:

```
<Page>
  <CollectionTitle>Collection Title</CollectionTitle>
  <PageTitle>Page Title</PageTitle>
  <Summary>Page Summary</Summary>
  <Signature>Type Declaration</Signature>
  <Remarks>Type Remarks</Remarks>
  <Members>Type Members</Members>
  <Copyright>Documentation Copyright</Copyright>
</Page>
```

The generated HTML also makes use of several CSS classes. You can either use the *create-default-style* named template found within the *--default-template* output to generate these classes, or explicitly define the following CSS classes:

: *.CollectionTitle*
: *.PageTitle*
: *.Summary*
: *.Signature*
: *.Remarks*
: *.Members*
: *.Copyright*
: *.Section*
: *.SectionBox*
: *.NamespaceName*
: *.NamespaceSummary*
: *.MemberName*
: *.MemberSignature*
: *.MemberBox*
: *.Subsection*
: *.SubsectionBox*
: *.SignatureTable*
: *.EnumerationsTable*
: *.CodeExampleTable*
: *.MembersListing*
: *.TypesListing*
: *.InnerSignatureTable*
: *.TypePermissionsTable*

## Html Links

All members within the HTML file have an *id* attribute to permit linking to a specific member. The value of the *id* attribute is the String ID of the specified member.

See the *CREF FORMAT* section of **[mdoc](https://linux.die.net/man/5/mdoc)** (5) for more information.

## Mailing Lists

Visit [http://lists.ximian.com/mailman/listinfo/mono-docs-list](http://lists.ximian.com/mailman/listinfo/mono-docs-list) for details.

## Web Site

Visit [http://www.mono-project.com/mdoc](http://www.mono-project.com/mdoc) for details

## Referenced By

**[mdoc](https://linux.die.net/man/1/mdoc)** (1), **[mdoc-update](https://linux.die.net/man/1/mdoc-update)** (1), **[monodocs2html](https://linux.die.net/man/1/monodocs2html)** (1)