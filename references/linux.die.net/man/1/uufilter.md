---
title: "uufilter(1): decode uuencoded files to stdout - Linux man page"
source: "https://linux.die.net/man/1/uufilter"
---

# uufilter(1) - Linux man page

## Name

uufilter - decode uuencoded files to stdout

## Synopsis

*uufilter* [-f *outfilename* ] [-l] [-s] [-v] [ *infilename* ]

## Description

*Uufilter* is a "smart" uuencoded file decoder that can optionally dump the file to stdout.

If no filename is supplied, input is read from stdin.

*Uufilter* automatically ignores lines that do not appear to be part of the uuencoded file. This is particularly useful in uudecoding files that have been concatenated from several email or news postings without stripping off the headers or otherwise editing extraneous content.

## Options

-f *filename*
: Dump output to *filename* rather than the name specified in the uuencoded file.

-l
: Lenient mode. This is useful if passed through a mailer that adds trailing spaces.

-s
: Dump output to stdout rather than to the filename indicated in the uuencoded file.

-v
: Verbose mode; talks about what's going on.

## Author

Jim Frost ([jimf@centerline.com](mailto:jimf@centerline.com))