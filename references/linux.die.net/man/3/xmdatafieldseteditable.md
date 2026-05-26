---
title: xmdatafieldseteditable(3) - Linux man page
source: "https://linux.die.net/man/3/xmdatafieldseteditable"
---

# xmdatafieldseteditable(3) - Linux man page

## Name

**XmDataFieldSetEditable** - A DataField function that sets the edit permission

## Synopsis

```
#include <Xm/DataF.h>
 void XmDataFieldSetEditable (
 Widget widget ,
 Boolean editable );
```

## Description

**XmDataFieldSetEditable** sets the edit permission state of the DataField widget. When set to True, the text string can be edited.

*widget*

Specifies the DataField widget ID

*editable*

Specifies a Boolean value that when True allows text string edits
For a complete definition of DataField and its associated resources, see **[xmdatafield](https://linux.die.net/man/3/xmdatafield)** (3).

## Related

**[xmdatafield](https://linux.die.net/man/3/xmdatafield)** (3).