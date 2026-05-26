---
title: igrep(1) - Linux man page
source: "https://linux.die.net/man/1/igrep"
---

# igrep(1) - Linux man page

## Title

igrep -- search images for matching metadata

## Synopsis

```
Usage:   igrep  [ options ]  pattern  filename...
```

## Description

This program is part of the OpenImageIO ([http://www.openimageio.org](http://www.openimageio.org/)) tool suite. Detailed documentation is avaliable in pdf format with the OpenImageIO distribution.

## Options

**-i**

Ignore upper/lower case distinctions

**-v**

Invert match (select non-matching files)

**-E**

Pattern is an extended regular expression

**-f**

Match against file name as well as metadata

**-l**

List the matching files (no detail)

**-r**

Recurse into directories

**-d**

Print directories (when recursive)

**-a**

Search all subimages of each file

**--help**

Print help message