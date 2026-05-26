---
title: "plbop(3): Begin new page - Linux man page"
source: "https://linux.die.net/man/3/plbop"
---

# plbop(3) - Linux man page

## Name

**plbop** - Begin a new page

## Synopsis

**plbop** ()

## Description

Begins a new page. For a file driver, the output file is opened if necessary. Advancing the page via ***pleop** (3plplot)* and ***plbop** (3plplot)* is useful when a page break is desired at a particular point when plotting to subpages. Another use for ***pleop** (3plplot)* and ***plbop** (3plplot)* is when plotting pages to different files, since you can manually set the file name by calling ***plsfnam** (3plplot)* after the call to ***pleop** (3plplot)* . (In fact some drivers may only support a single page per file, making this a necessity.) One way to handle this case automatically is to page advance via ***pladv** (3plplot)* , but enable familying (see ***plsfam** (3plplot)* ) with a small limit on the file size so that a new family member file will be created on each page break.

Redacted form: **plbop()**

This function is used in examples 2,20.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).