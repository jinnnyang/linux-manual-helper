---
title: genlib_flatten_all_phins(3) - Linux man page
source: "https://linux.die.net/man/3/genlib_flatten_all_phins"
---

# genlib_flatten_all_phins(3) - Linux man page

## Name

GENLIB_FLATTEN_ALL_PHINS - flatten all instances in the current layout figure

## Synopsys

```
#include <genlib.h>
void GENLIB_FLATTEN_ALL_PHINS(concat, catal)
char concat, catal;
```

## Parameter

*concat*

Indicate whether or not to concatenate instance name to instance' objects name

*catal*

Indicate whether or not to look in the catalog file before flattening a cell

## Description

**FLATTEN_ALL_PHINS** inserts the contents of all the instances of the current figure in the current figure. All these instances are destroyed during the process, and therefore cannot be refered to later in the layout description.  
The *concat* parameter may take two values:

**YES**

to concatenate object name with instance names.

**NO**

to copy object names.
In most case, the *concat* value must be **YES** , in order to warranty the unicity of names in the figure. It may otherwise fail, because the function would try to add in the current figure some object with an already existing name.  
The *catal* parameter may also take two values:
**YES**

to check the catalog file to see if the model of an instance is in it. If the model belong to the catalog, then it is *not* flattened.

**NO**

in this case, no checks are done, and every instance is flattened.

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

**PHINS("model","instance", "sig1", "sig2", EOL);**

**/∗ flatten all figure instance ∗/**

**GENLIB_FLATTEN_ALL_PHINS(YES, YES);**

**/∗ Save all that on disk ∗/**

**GENLIB_SAVE_PHFIG();**

**}**

## See Also

**[genlib](https://linux.die.net/man/1/genlib)** (1), **[genlib_place](https://linux.die.net/man/3/genlib_place)** (3), **[genlib_place_left](https://linux.die.net/man/3/genlib_place_left)** (3), **[genlib_place_right](https://linux.die.net/man/3/genlib_place_right)** (3), **[genlib_place_top](https://linux.die.net/man/3/genlib_place_top)** (3), **[genlib_place_bottom](https://linux.die.net/man/3/genlib_place_bottom)** (3), **[genlib_place_on](https://linux.die.net/man/3/genlib_place_on)** (3), **[genlib_flatten_phfig](https://linux.die.net/man/3/genlib_flatten_phfig)** (3), ****[genlib_flatten_all_loins](https://linux.die.net/man/3/genlib_flatten_all_loins)** (3).**

## Referenced By

**[genlib_sc_bottom](https://linux.die.net/man/3/genlib_sc_bottom)** (3), **[genlib_sc_left](https://linux.die.net/man/3/genlib_sc_left)** (3), **[genlib_sc_place](https://linux.die.net/man/3/genlib_sc_place)** (3), **[genlib_sc_right](https://linux.die.net/man/3/genlib_sc_right)** (3), **[genlib_sc_top](https://linux.die.net/man/3/genlib_sc_top)** (3)