---
title: xmfileselectiondosearch(3) - Linux man page
source: "https://linux.die.net/man/3/xmfileselectiondosearch"
---

# xmfileselectiondosearch(3) - Linux man page

## Name

**XmFileSelectionDoSearch** - A FileSelectionBox function that initiates a directory search

## Synopsis

```
#include <Xm/FileSB.h>
 void XmFileSelectionDoSearch (
 Widget widget ,
 XmString dirmask );
```

## Description

**XmFileSelectionDoSearch** initiates a directory and file search in a FileSelectionBox widget. For a description of the actions that the FileSelectionBox takes when doing a search, see **[xmfileselectionbox](https://linux.die.net/man/3/xmfileselectionbox)** (3).

*widget*

Specifies the FileSelectionBox widget ID.

*dirmask*

Specifies the directory mask used in determining the directories and files displayed in the FileSelectionBox lists. This value is used as the *mask* member of the input data **XmFileSelectionBoxCallbackStruct** structure passed to the FileSelectionBox's **XmNqualifySearchDataProc** . The *dir* and *pattern* members of that structure are NULL.
For a complete definition of FileSelectionBox and its associated resources, see **[xmfileselectionbox](https://linux.die.net/man/3/xmfileselectionbox)** (3).

## Related

**[xmfileselectionbox](https://linux.die.net/man/3/xmfileselectionbox)** (3).