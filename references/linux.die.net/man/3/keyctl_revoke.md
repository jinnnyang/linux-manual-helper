---
title: "keyctl_revoke(3): Revoke key - Linux man page"
source: "https://linux.die.net/man/3/keyctl_revoke"
---

# keyctl_revoke(3) - Linux man page

## Name

keyctl_revoke - Revoke a key

## Synopsis

```
#include <keyutils.h>

long keyctl_revoke(key_serial_t   key  );
```

## Description

**keyctl_revoke** () marks a key as being revoked.

After this operation has been performed on a key, attempts to access it will meet with error **EKEYREVOKED** .

The caller must have **write** permission on a key to be able revoke it.

## Return Value

On success **keyctl_revoke** () returns **0** . On error, the value **-1** will be returned and errno will have been set to an appropriate error.

## Errors

**ENOKEY**

The specified key does not exist.
**EKEYREVOKED**
: The key has already been revoked.

**EACCES**

The named key exists, but is not **writable** by the calling process.

## Linking

This is a library function that can be found in *libkeyutils* . When linking, **-lkeyutils** should be specified to the linker.

## See Also

**[keyctl](https://linux.die.net/man/1/keyctl)** (1), **  
add_key** (2), **  
keyctl** (2), **  
request_key** (2), **  
keyctl** (3), **  
request-key** (8)

## Referenced By

**[keyctl](https://linux.die.net/man/2/keyctl)** (2)