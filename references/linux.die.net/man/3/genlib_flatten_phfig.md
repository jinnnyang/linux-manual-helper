---
title: genlib_flatten_phfig(3) - Linux man page
source: "https://linux.die.net/man/3/genlib_flatten_phfig"
---

# genlib_flatten_phfig(3) - Linux man page

## Name

GENLIB_FLATTEN_PHFIG - flatten an instance in the current layout figure

## Synopsys

```
#include <genlib.h>
void GENLIB_FLATTEN_PHFIG(insname,concat)
char ∗insname;
char concat;
```

## Parameters

*insname*

Name of the instance to be flattened

*concat*

Indicate whether or not to concatenate instance name to instance' objects name

## Description

**FLATTEN_PHFIG** inserts the contents of an instance, but its connectors, in the current figure, and then destroys the instance.  
The *concat* parameter may take two values:

**YES**

to concatenate object name with instance names.

**NO**

to copy object names.
In most case, the *concat* value must be **YES** , in order to warranty the unicity of names in the figure. It may otherwise fail, because the function would try to add in the current figure some object with an already existing name.

## Example

```
#include <genlib.h>
main()
{
```

**/∗ Create a figure to work on ∗/**

**GENLIB_DEF_PHFIG("mycell");**

**.**

**.**

**.**

**/∗ Place an instance ∗/**

**GENLIB_PLACE("model","instance", SYM_X, 0, 0);**

**/∗ flatten an instance ∗/**

**GENLIB_FLATTEN_PHFIG("instance", YES);**

**/∗ Save all that on disk ∗/**

**GENLIB_SAVE_PHFIG();**

**}**

## See Also

**[genlib](https://linux.die.net/man/1/genlib)** (1), **[genlib_loins](https://linux.die.net/man/3/genlib_loins)** (3).

## Referenced By

**[genlib_flatten_all_phins](https://linux.die.net/man/3/genlib_flatten_all_phins)** (3), **[genlib_sc_bottom](https://linux.die.net/man/3/genlib_sc_bottom)** (3), **[genlib_sc_left](https://linux.die.net/man/3/genlib_sc_left)** (3), **[genlib_sc_place](https://linux.die.net/man/3/genlib_sc_place)** (3), **[genlib_sc_right](https://linux.die.net/man/3/genlib_sc_right)** (3), **[genlib_sc_top](https://linux.die.net/man/3/genlib_sc_top)** (3)