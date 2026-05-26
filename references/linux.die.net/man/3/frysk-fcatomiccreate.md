---
title: "frysk-fcatomiccreate(3): create FcAtomic object - Linux man page"
source: "https://linux.die.net/man/3/frysk-fcatomiccreate"
---

# frysk-fcatomiccreate(3) - Linux man page

## Name

FcAtomicCreate - create an FcAtomic object

## Synopsis

**#include <fontconfig.h>**

FcAtomic * FcAtomicCreate (const FcChar8 * *file **);***

## Description

Creates a data structure containing data needed to control access to *file* . Writing is done to a separate file. Once that file is complete, the original configuration file is atomically replaced so that reading process always see a consistent and complete file without the need to lock for reading.

## Version

Fontconfig version 2.4.2