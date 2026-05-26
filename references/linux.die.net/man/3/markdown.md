---
title: "markdown(3): process Markdown documents - Linux man page"
source: "https://linux.die.net/man/3/markdown"
---

# markdown(3) - Linux man page

## Name

**markdown** - process Markdown documents

## Library

Markdown (libmarkdown, -lmarkdown)

## Synopsis

**#include <mkdio.h>**

*MMIOT*

***mkd_in** ( *FILE *input* , *int flags* );

*MMIOT*

***mkd_string** ( *char *string* , *int size* , *int flags* );

*int*

**markdown** ( *MMIOT *doc* , *FILE *output* , *int flags* );

: 
  ## Description

These functions convert *Markdown* documents and strings into HTML. **markdown** () processes an entire document, while **mkd_text** () processes a single string.

To process a file, you pass a FILE* to **mkd_in** (), and if it returns a nonzero value you pass that in to **markdown** (), which then writes the converted document to the specified *FILE** . If your input has already been written into a string (generated input or a file opened with **[mmap](https://linux.die.net/man/2/mmap)** (2)) you can feed that string to **mkd_string** () and pass its return value to **markdown.** ()

**Markdown** () accepts the following flag values (or-ed together if needed) to restrict how it processes input:

```
MKD_NOLINKS '                     Don't do link processing, block  <a> tags.
```

*MKD_NOIMAGE* ' Don't do image processing, block *<img>* . *  
MKD_NOPANTS* ' Don't run *smartypants()* . *  
MKD_NOHTML* ' Don't allow raw html through AT ALL *  
MKD_STRICT* ' Disable superscript and relaxed emphasis. *  
MKD_TAGTEXT* ' Process text inside an html tag; no *<em>* , no *<bold>* , no html or *[]* expansion. *  
MKD_NO_EXT* ' Don't allow pseudo-protocols. *  
MKD_CDATA* ' Generate code for xml *![CDATA[...]]* . *  
MKD_NOSUPERSCRIPT* ' Don't generate superscripts. Emphasis happens _everywhere_ *  
MKD_NOTABLES* ' Disallow tables. *  
MKD_NOSTRIKETHROUGH*  
Forbid *~~strikethrough~~* . *  
MKD_TOC* ' Do table-of-contents processing. *  
MKD_1_COMPAT* ' Compatibility with MarkdownTest_1.0 *  
MKD_AUTOLINK* ' Make [http://foo.com](http://foo.com/) into a link even without *<> s.  
MKD_SAFELINK* ' Paranoid check for link protocol. *  
MKD_NOHEADER* ' Don't process header blocks. *  
MKD_TABSTOP* ' Expand tabs to 4 spaces. *  
MKD_NODIVQUOTE* ' Forbid *>%class%* blocks. *  
MKD_NOALPHALIST* ' Forbid alphabetic lists. *  
MKD_NODLIST* ' Forbid definition lists. *  
MKD_EXTRA_FOOTNOTE*  
Enable markdown extra-style footnotes.

## Return Values

**markdown** () returns 0 on success, 1 on failure. The **mkd_in** () and **mkd_string** () functions return a MMIOT* on success, null on failure.

## See Also

**[markdown](https://linux.die.net/man/1/markdown)** (1), **[mkd-callbacks](https://linux.die.net/man/3/mkd-callbacks)** (3), **[mkd-functions](https://linux.die.net/man/3/mkd-functions)** (3), **[mkd-line](https://linux.die.net/man/3/mkd-line)** (3), **[markdown](https://linux.die.net/man/7/markdown)** (7), **[mkd-extensions](https://linux.die.net/man/7/mkd-extensions)** (7), **[mmap](https://linux.die.net/man/2/mmap)** (2).

[http://daringfireball.net/projects/markdown/syntax](http://daringfireball.net/projects/markdown/syntax)

## Bugs

Error handling is minimal at best.

The *MMIOT* created by **mkd_string** () is deleted by the **markdown** function.

Mastodon December 20, 2007 Mastodon

## Referenced By

**[makepage](https://linux.die.net/man/1/makepage)** (1), **[mkd2html](https://linux.die.net/man/1/mkd2html)** (1), **[theme](https://linux.die.net/man/1/theme)** (1)