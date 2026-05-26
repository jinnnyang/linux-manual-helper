---
title: wxperl_overload(1) - Linux man page
source: "https://linux.die.net/man/1/wxperl_overload"
---

# wxperl_overload(1) - Linux man page

## Name

wxperl_overload - create overload declarations for wxPerl extensions

## Synopsis

```
# usually invoked from Makefile
wxperl_overload <.cpp file> <.h file> files...

wxperl_overload <.cpp file> <.h file> file.lst
```

## Documentation

This script if usually invoked from an "ExtUtils::MakeMaker"-generated file by using "WX_OVERLOAD" in *Makefile.PL* .

Scans the files given on the command line or listed in the *.lst* file searching for wxPerl overload declarations. Writes a *.h* file with matching *.cpp* file containing the definition for wxPerl overload constants.