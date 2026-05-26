---
title: makepage(1) - Linux man page
source: "https://linux.die.net/man/1/makepage"
---

# makepage(1) - Linux man page

## Name

**makepage** - convert markdown input to a fully-formed xhtml page

## Synopsis

**makepage** [ **-V** ] [ **-F** *bitmap* ] [ **-f** *flags* ] [ *file* ]

: 
  ## Description

The **makepage** utility parses a **[markdown](https://linux.die.net/man/7/markdown)** (7)-formatted *textfile* (or stdin if not specified,) compiles it, then prints a fully-formed xhtml page to stdout.

The **-F** , **-f** , and **-V** flags are identical to the same options in **[markdown](https://linux.die.net/man/1/markdown)** (1).

**makepage** is part of discount.

## Return Values

The **makepage** utility exits 0 on success, and >0 if an error occurs.

## See Also

**[markdown](https://linux.die.net/man/1/markdown)** (1), **[markdown](https://linux.die.net/man/3/markdown)** (3), **[markdown](https://linux.die.net/man/7/markdown)** (7), **[mkd-extensions](https://linux.die.net/man/7/mkd-extensions)** (7).

## Author

David Parsons ([orc@pell.chi.il.us](mailto:orc@pell.chi.il.us))

MASTODON January 10, 2010 MASTODON