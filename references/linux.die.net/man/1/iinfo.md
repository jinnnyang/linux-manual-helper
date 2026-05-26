---
title: iinfo(1) - Linux man page
source: "https://linux.die.net/man/1/iinfo"
---

# iinfo(1) - Linux man page

## Title

iinfo -- print information about images

## Synopsis

```
Usage:   iinfo  [ options ] filename...
```

## Description

This program is part of the OpenImageIO ([http://www.openimageio.org](http://www.openimageio.org/)) tool suite. Detailed documentation is avaliable in pdf format with the OpenImageIO distribution.

## Options

**--help**

Print help message

**-v**

Verbose output

**-m %s**

Metadata names to print (default: all)

**-f**

Prefix each line with the filename

**-s**

Sum the image sizes

**-a**

Print info about all subimages

**--hash**

Print SHA-1 hash of pixel values
**--stats**
: Print image pixel statistics (data window)