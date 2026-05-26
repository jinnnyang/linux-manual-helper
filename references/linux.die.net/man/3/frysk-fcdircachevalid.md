---
title: frysk-fcdircachevalid(3) - Linux man page
source: "https://linux.die.net/man/3/frysk-fcdircachevalid"
---

# frysk-fcdircachevalid(3) - Linux man page

## Name

FcDirCacheValid - check directory cache timestamp

## Synopsis

**#include <fontconfig.h>**

FcBool FcDirCacheValid (const FcChar8 * *cache_file **);***

## Description

Returns FcTrue if *cache_file* is no older than the directory containing it, else FcFalse.

## Version

Fontconfig version 2.4.2