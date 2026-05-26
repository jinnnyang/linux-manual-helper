---
title: xmdatafieldgetstring(3) - Linux man page
source: "https://linux.die.net/man/3/xmdatafieldgetstring"
---

# xmdatafieldgetstring(3) - Linux man page

## Name

**XmDataFieldGetString** - A DataField function that accesses the string value

## Synopsis

```
#include <Xm/DataF.h>
 char * XmDataFieldGetString (
 Widget widget );
```

## Description

**XmDataFieldGetString** accesses the string value of the DataField widget. The application is responsible for freeing the storage associated with the string by calling **XtFree** .

*widget*

Specifies the DataField widget ID
For a complete definition of DataField and its associated resources, see **[xmdatafield](https://linux.die.net/man/3/xmdatafield)** (3).

## Return

Returns a character pointer to the string value of the DataField widget. This returned value is a copy of the value of the **XmNvalue** resource. Returns an empty string if the length of the DataField widget's string is 0 (zero).

## Related

**[xmdatafield](https://linux.die.net/man/3/xmdatafield)** (3) and **[xmdatafieldgetstringwcs](https://linux.die.net/man/3/xmdatafieldgetstringwcs)** (3).