---
title: "frysk-fcpatternadd(3): Add value to pattern - Linux man page"
source: "https://linux.die.net/man/3/frysk-fcpatternadd"
---

# frysk-fcpatternadd(3) - Linux man page

## Name

FcPatternAdd - Add a value to a pattern

## Synopsis

**#include <fontconfig.h>**

FcBool FcPatternAdd (FcPattern * *p **, const char * *object **, FcValue *value **, FcBool *append **);************

## Description

Adds a single value to the list of values associated with the property named 'object *. If 'append* is FcTrue, the value is added at the end of any existing list, otherwise it is inserted at the begining. 'value' is saved (with FcValueSave) when inserted into the pattern so that the library retains no reference to any application-supplied data structure.

## Version

Fontconfig version 2.4.2