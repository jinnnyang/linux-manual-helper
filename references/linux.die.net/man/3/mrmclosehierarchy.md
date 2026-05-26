---
title: "mrmclosehierarchy(3): Closes UID hierarchy - Linux man page"
source: "https://linux.die.net/man/3/mrmclosehierarchy"
---

# mrmclosehierarchy(3) - Linux man page

## Name

**MrmCloseHierarchy** - Closes a UID hierarchy

## Synopsis

```
#include <Mrm/MrmPublic.h>
 Cardinal MrmCloseHierarchy (
 MrmHierarchy hierarchy_id );
```

## Description

The **MrmCloseHierarchy** function closes a UID hierarchy previously opened by **MrmOpenHierarchyPerDisplay** . All files associated with the hierarchy are closed by the Motif Resource Manager (MRM) and all associated memory is returned.

*hierarchy_id*
: Specifies the ID of a previously opened UID hierarchy. The *hierarchy_id* was returned in a previous call to **MrmOpenHierarchyPerDisplay** .

## Return

This function returns one of the following status return constants:

**MrmSUCCESS**
: The function executed successfully.

**MrmBAD_HIERARCHY**
: The hierarchy ID was invalid.

**MrmFAILURE**
: The function failed.

## Related

**[mrmopenhierarchyperdisplay](https://linux.die.net/man/3/mrmopenhierarchyperdisplay)** (3).

## Referenced By

**[mrmopenhierarchy](https://linux.die.net/man/3/mrmopenhierarchy)** (3), **[mrmopenhierarchyfrombuffer](https://linux.die.net/man/3/mrmopenhierarchyfrombuffer)** (3)