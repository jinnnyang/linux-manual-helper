---
title: cmciclientft.setproperty(3) - Linux man page
source: "https://linux.die.net/man/3/cmciclientft.setproperty"
---

# cmciclientft.setproperty(3) - Linux man page

## Name

CMCIClientFT.setProperty() - Set a named property value of an instance

## Synopsis

```
#include <cmci.h>
CMPIStatusCMCIClientFT.setProperty(CMCIClient*cl,
CMPIObjectPath*op,
constchar*name,
CMPIValue*value,
CMPITypetype);
```

## Description

Set the named property value of an instance identified by reference *op* .

Arguments are the client object pointer *cl* , an ObjectPath object pointer *op* with the namespace and classname to identify the instance, a pointer to a string with the property name to set in *name* , a pointer to the CMPIValue with the value to set in *value* , and *rc* which returns the operation status (suppressed when NULL).

## Return Value

When successful the **CMCIClientFT.setProperty()** function returns a CMPIStatus object with a successful operation status code set. When unsuccessful it returns the CMPIStatus object with the error code and corresponding error string set.

## Errors

## Examples

## Conforming to

## See Also

Common Manageability Programming Interface (CMPI) - OpenGroup,  
***[cmciclient](https://linux.die.net/man/3/cmciclient)** (3)* , ***[cmpistatus](https://linux.die.net/man/3/cmpistatus)** (3)* , ***[cmpiobjectpath](https://linux.die.net/man/3/cmpiobjectpath)** (3)* , ***[cmpivalue](https://linux.die.net/man/3/cmpivalue)** (3)* , ***CMPIType** (3)*