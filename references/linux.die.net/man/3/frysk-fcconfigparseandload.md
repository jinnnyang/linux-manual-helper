---
title: "frysk-fcconfigparseandload(3): load config file - Linux man page"
source: "https://linux.die.net/man/3/frysk-fcconfigparseandload"
---

# frysk-fcconfigparseandload(3) - Linux man page

## Name

FcConfigParseAndLoad - load a configuration file

## Synopsis

**#include <fontconfig.h>**

FcBool FcConfigParseAndLoad (FcConfig * *config **, const FcChar8 * *file **);******

## Description

Walks the configuration in 'file' and constructs the internal representation in 'config'. Any include files referenced from within 'file' will be loaded with FcConfigLoad and also parsed. If 'complain' is FcFalse, no warning will be displayed if 'file' does not exist.

## Version

Fontconfig version 2.4.2