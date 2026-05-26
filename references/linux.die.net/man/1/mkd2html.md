---
title: "mkd2html(1): markdown to html converter - Linux man page"
source: "https://linux.die.net/man/1/mkd2html"
---

# mkd2html(1) - Linux man page

## Name

**mkd2html** - markdown to html converter

## Synopsis

**mkd2html** [ **-css** *file* ] [ **-header** *string* ] [ **-footer** *string* ] [ *file* ]

: 
  ## Description

**mkd2html** utility parses a **[markdown](https://linux.die.net/man/7/markdown)** (7)-formatted *textfile* (or stdin if not specified,) and generates a web page. It reads *file* or *file.text* and writes the result in *file.html* (where file is the passed argument.)

**mkd2html** is part of discount.

## Options

```
-css   file '                Specifies a CSS file.
```

: 
  **-header** *string*  
  Specifies a line to add to the <header> tag.
  
  **-footer** *string*  
  Specifies a line to add before the <body> tag.
  
  ## Return Values

The **mkd2html** utility exits 0 on success, and >0 if an error occurs.

## See Also

**[markdown](https://linux.die.net/man/1/markdown)** (1), **[markdown](https://linux.die.net/man/3/markdown)** (3), **[markdown](https://linux.die.net/man/7/markdown)** (7), **[mkd-extensions](https://linux.die.net/man/7/mkd-extensions)** (7).

## Author

David Parsons ([orc@pell.chi.il.us](mailto:orc@pell.chi.il.us))

MASTODON January 10, 2010 MASTODON