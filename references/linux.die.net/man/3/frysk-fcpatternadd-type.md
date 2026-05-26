---
title: frysk-fcpatternadd-type(3) - Linux man page
source: "https://linux.die.net/man/3/frysk-fcpatternadd-type"
---

# frysk-fcpatternadd-type(3) - Linux man page

## Name

FcPatternAddInteger, FcPatternAddDouble, FcPatternAddString, FcPatternAddMatrix, FcPatternAddCharSet, FcPatternAddBool - Add a typed value to a pattern

## Synopsis

**#include <fontconfig.h>**

FcBool FcPatternAddInteger (FcPattern * *p **, const char * *object **, int *i **);*********

FcBool FcPatternAddDouble (FcPattern * *p **, const char * *object **, double *d **);*********

FcBool FcPatternAddString (FcPattern * *p **, const char * *object **, const char * *s **);*********

FcBool FcPatternAddMatrix (FcPattern * *p **, const char * *object **, const FcMatrix * *m **);*********

FcBool FcPatternAddCharSet (FcPattern * *p **, const char * *object **, const FcCharSet * *c **);*********

FcBool FcPatternAddBool (FcPattern * *p **, const char * *object **, FcBool *b **);*********

## Description

These are all convenience functions that insert objects of the specified type into the pattern. Use these in preference to FcPatternAdd as they will provide compile-time typechecking. These all append values to any existing list of values.

## Version

Fontconfig version 2.4.2