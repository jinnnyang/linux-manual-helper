---
title: frysk-fcconfigsubstitutewithpat(3) - Linux man page
source: "https://linux.die.net/man/3/frysk-fcconfigsubstitutewithpat"
---

# frysk-fcconfigsubstitutewithpat(3) - Linux man page

## Name

FcConfigSubstituteWithPat - Execute substitutions

## Synopsis

**#include <fontconfig.h>**

FcBool FcConfigSubstituteWithPat (FcConfig * *config **, FcPattern * *p **, FcPattern * *p_pat **, FcMatchKind *kind **);************

## Description

Performs the sequence of pattern modification operations, if *kind* is FcMatchPattern, then those tagged as pattern operations are applied, else if *kind* is FcMatchFont, those tagged as font operations are applied and p_pat is used for <test> elements with target=pattern.

## Version

Fontconfig version 2.4.2