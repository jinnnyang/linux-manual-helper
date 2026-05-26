---
title: xmreptypegetnamelist(3) - Linux man page
source: "https://linux.die.net/man/3/xmreptypegetnamelist"
---

# xmreptypegetnamelist(3) - Linux man page

## Name

**XmRepTypeGetNameList** - A representation type manager function that generates a list of values for a representation type

## Synopsis

```
#include <Xm/RepType.h>
 String * XmRepTypeGetNameList (
 XmRepTypeId rep_type_id ,
 Boolean use_uppercase_format );
```

## Description

**XmRepTypeGetNameList** generates a NULL-terminated list of the value names associated with the specified representation type. Each value name is a NULL-terminated string. This routine allocates memory for the returned data. The application must free this memory using **XtFree** .

*rep_type_id*
: Specifies the identification number of the representation type.

*use_uppercase_format*
: Specifies a Boolean value that controls the format of the name list. If the value is True, each value name is in uppercase characters prefixed by **Xm** ; if it is False, the names are in lowercase characters.

## Return

Returns a pointer to an array of the value names.

## Related

**[xmreptypegetid](https://linux.die.net/man/3/xmreptypegetid)** (3), **[xmreptypegetregistered](https://linux.die.net/man/3/xmreptypegetregistered)** (3), and **[xmreptyperegister](https://linux.die.net/man/3/xmreptyperegister)** (3).