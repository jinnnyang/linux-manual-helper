---
title: xmdatafieldgetstringwcs(3) - Linux man page
source: "https://linux.die.net/man/3/xmdatafieldgetstringwcs"
---

# xmdatafieldgetstringwcs(3) - Linux man page

## Name

**XmDataFieldGetStringWcs** - A DataField function that retrieves a copy of the wide character string value of a DataField widget

## Synopsis

```
#include <Xm/DataF.h>
 wchar_t * XmDataFieldGetStringWcs (
 Widget widget );
```

## Description

**XmDataFieldGetStringWcs** retrieves a copy of the wide character string value of the DataField widget. The application is responsible for freeing the storage associated with the string by calling **XtFree** .

*widget*

Specifies the DataField widget ID
For a complete definition of DataField and its associated resources, see **[xmdatafield](https://linux.die.net/man/3/xmdatafield)** (3).

## Return

Returns the wide character string value of the DataField widget. The function returns an empty string if the length of the DataField widget's string is 0 (zero).

## Related

**[xmdatafield](https://linux.die.net/man/3/xmdatafield)** (3) and **[xmdatafieldgetstring](https://linux.die.net/man/3/xmdatafieldgetstring)** (3).