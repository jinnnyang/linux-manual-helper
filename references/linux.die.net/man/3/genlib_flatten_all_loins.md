---
title: genlib_flatten_all_loins(3) - Linux man page
source: "https://linux.die.net/man/3/genlib_flatten_all_loins"
---

# genlib_flatten_all_loins(3) - Linux man page

## Name

GENLIB_FLATTEN_ALL_LOINS - flatten all instances in the current netlist figure

## Synopsys

```
#include <genlib.h>
void GENLIB_FLATTEN_ALL_LOINS(concat, catal)
char concat, catal;
```

## Parameter

*concat*

Indicate whether or not to concatenate instance name to instance' objects name *catal* Indicate whether or not to look in the catalog file before flattening a cell

## Description

**FLATTEN_ALL_LOINS** inserts the contents of all the instances of the current figure in the current figure. All these instances are destroyed during the process, and therefore cannot be refered to later in the netlist description.  
The *concat* parameter may take two values:

**YES**

to concatenate object name with instance names.

**NO**

to copy object names.
In most case, the *concat* value must be **YES** , in order to warranty the unicity of names in the figure. It may otherwise fail, because the function would try to add in the current figure some object with an already existing name. The *catal* parameter may also take two values:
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

**GENLIB_DEF_LOFIG("mycell");**

**.**

**.**

**.**

**/∗ Place an instance ∗/**

**GENLIB_LOINS("model","instance", "sig1", "sig2", EOL);**

**/∗ flatten all figure instance ∗/**

**GENLIB_FLATTEN_ALL_LOINS(YES, YES);**

**/∗ Save all that on disk ∗/**

**GENLIB_SAVE_LOFIG();**

**}**

## See Also

**[genlib](https://linux.die.net/man/1/genlib)** (1), **[genlib_loins](https://linux.die.net/man/3/genlib_loins)** (3), **[genlib_flatten_lofig](https://linux.die.net/man/3/genlib_flatten_lofig)** (3), ****[genlib_flatten_all_phins](https://linux.die.net/man/3/genlib_flatten_all_phins)** (3).**