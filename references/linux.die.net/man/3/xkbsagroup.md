---
title: xkbsagroup(3) - Linux man page
source: "https://linux.die.net/man/3/xkbsagroup"
---

# xkbsagroup(3) - Linux man page

## Name

XkbSAGroup - Returns the group_XXX field of act converted to a signed int

## Synopsis

**int XkbSAGroup (XkbAction** *act* **);**

## Arguments

*- act*

action from which to extract group

## Description

*XkbSAGroup* returns the *group_XXX* field of *act* converted to a signed int.

## Structure

Actions associated with the XkbGroupAction structure change the current group state when keys are pressed and released:

```
typedef struct _XkbGroupAction {
        unsigned char    type;       /∗ XkbSA_{Set|Latch|Lock}Group */
        unsigned char    flags;      /∗ with type, controls the effect on groups
*/
        char             group_XXX;  /∗ represents a group index or delta */
    } XkbGroupAction;
```

## Warning

This manpage seems to be incomplete