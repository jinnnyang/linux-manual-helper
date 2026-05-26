---
title: "cdiff(1): wrapper tool for colordiff - Linux man page"
source: "https://linux.die.net/man/1/cdiff"
---

# cdiff(1) - Linux man page

## Name

cdiff - a wrapper tool for colordiff

## Synopsis

**cdiff** { *URL|FILE* }

## Description

cdiff is a wrapper for colordiff and will add colour to a diff given in a URL or a file, e.g.

: 
  ```
  cdiff http://some.url.com/foo/thing.patch
  ```

It also adds support for reading gzip, bzip2, xz, and lzma compressed diffs, and like colordiff, also supports reading diffs from standard input if URL or a filename is not specified. cdiff pipes colordiff's output through less -R.

## See Also

cdiff is part of the colordiff package, which should be consulted for further reference.