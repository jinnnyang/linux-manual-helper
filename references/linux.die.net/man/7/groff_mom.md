---
title: "groff_mom(7): groff 'mom' macros - Linux man page"
source: "https://linux.die.net/man/7/groff_mom"
---

# groff_mom(7) - Linux man page

## Name

groff_mom - groff 'mom' macros

## Synopsis

**groff -mom** [ *files* ... ] **  
groff -m mom** [ *files* ... ]

## Description

**mom** ("my own macros", "my other macros", "maximum overdrive macros", ...) is a macro set for groff, designed primarily to format documents for PostScript output.

**mom** provides two categories of macros: macros for typesetting and macros for document processing. The typesetting macros provide access to groff's typesetting power in ways that are simpler to master and to use than groff's primitives. The document processing macros provide customizable markup "tags" that allow the user to design and output professional-looking documents with a minimum of typesetting intervention.

mom comes with her own (very) complete documentation in HTML format.

## Files

**om.tmac**

: - the main macro file

**mom.tmac**
: - a wrapper file that calls om.tmac directly.
: /usr/share/doc/groff/1.18.1.4/html/momdoc/toc.html - entry point to the HTML documentation

**/usr/share/doc/groff/1.18.1.4/examples/*.mom**
: - example files using mom

## Author

**mom** was written by Peter Schaffter. Please send bug reports to the groff bug mailing list or directly to the author.

## Referenced By

**[groff](https://linux.die.net/man/1/groff)** (1), **[groff_tmac](https://linux.die.net/man/5/groff_tmac)** (5)