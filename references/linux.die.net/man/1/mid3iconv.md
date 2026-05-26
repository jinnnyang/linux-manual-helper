---
title: "mid3iconv(1): convert ID3 tag encodings - Linux man page"
source: "https://linux.die.net/man/1/mid3iconv"
---

# mid3iconv(1) - Linux man page

## Name

mid3iconv - convert ID3 tag encodings

## Synopsis

**mid3iconv** [ *options* ] *filename* ...

## Description

**mid3iconv** converts ID3 tags from legacy encodings to Unicode and stores them using the ID3v2 format.

## Options

--debug, -d
: Print updated tags

--dry-run, -p
: Do not actually modify files

--encoding, -e
: Convert from this encoding. By default, your locale's default encoding is used.

--force-v1
: Use an ID3v1 tag even if an ID3v2 tag is present

--quiet, -q
: Only output errors

--remove-v1
: Remove any ID3v1 tag after processing the files

## Author

Emfox Zhou.

Based on id3iconv ([http://www.cs.berkeley.edu/~zf/id3iconv/](http://www.cs.berkeley.edu/~zf/id3iconv/)) by Feng Zhou.