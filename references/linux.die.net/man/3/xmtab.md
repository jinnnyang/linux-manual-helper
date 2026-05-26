---
title: "xmtab(3): Data type for tab stop - Linux man page"
source: "https://linux.die.net/man/3/xmtab"
---

# xmtab(3) - Linux man page

## Name

**XmTab** - Data type for a tab stop

## Synopsis

```
#include <Xm/Xm.h>
XmTab
```

## Description

**XmTab** is a data structure that specifies a tab stop to be used in rendering an **XmString** containing tab components. An **XmTab** value contains a value, a unit type, an offset model (either **XmABSOLUTE** or **XmRELATIVE** ), an alignment model ( **XmALIGNMENT_BEGINNING** ), and a decimal point character. The resource file syntax for **XmTab** is specified in the **XmTabList** reference page.

## Related

**[xmtabcreate](https://linux.die.net/man/3/xmtabcreate)** (3), **[xmtabfree](https://linux.die.net/man/3/xmtabfree)** (3), **[xmtabgetvalues](https://linux.die.net/man/3/xmtabgetvalues)** (3), **[xmtablist](https://linux.die.net/man/3/xmtablist)** (3), and **[xmtabsetvalue](https://linux.die.net/man/3/xmtabsetvalue)** (3).