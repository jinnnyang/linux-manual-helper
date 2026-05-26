---
title: xmdatafieldsetaddmode(3) - Linux man page
source: "https://linux.die.net/man/3/xmdatafieldsetaddmode"
---

# xmdatafieldsetaddmode(3) - Linux man page

## Name

**XmDataFieldSetAddMode** - A DataField function that sets the state of Add mode

## Synopsis

```
#include <Xm/DataF.h>
 void XmDataFieldSetAddMode (
 Widget widget ,
 Boolean state );
```

## Description

**XmDataFieldSetAddMode** controls whether or not the DataField widget is in Add mode. When the widget is in Add mode, the insert cursor can be moved without disturbing the primary selection.

*widget*

Specifies the DataField widget ID

*state*

Specifies whether or not the widget is in Add mode. A value of True turns on Add mode; a value of False turns off Add mode.
For a complete definition of DataField and its associated resources, see **[xmdatafield](https://linux.die.net/man/3/xmdatafield)** (3).

## Related

**[xmdatafield](https://linux.die.net/man/3/xmdatafield)** (3).