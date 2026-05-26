---
title: "vcut(1): cuts Ogg Vorbis files - Linux man page"
source: "https://linux.die.net/man/1/vcut"
---

# vcut(1) - Linux man page

## Name

vcut - cuts Ogg Vorbis files

## Synopsis

**vcut** *infile.ogg outfile1.ogg outfile2.ogg [* cutpoint | +cutpoint]

## Description

**vcut** reads an Ogg Vorbis audio file and splits it at the given cutpoint, which is a sample number. If the cutpoint is prefixed with '+', the cutpoint is an integer number of seconds.

## Authors

Program Author:
: Michael Smith <[msmith@xiph.org](mailto:msmith@xiph.org)>

Manpage Author:
: Christoper L Cheney <[ccheney@debian.org](mailto:ccheney@debian.org)>