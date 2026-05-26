---
title: "keyctl_chown(3): Change ownership of key - Linux man page"
source: "https://linux.die.net/man/3/keyctl_chown"
---

# keyctl_chown(3) - Linux man page

## Name

keyctl_chown - Change the ownership of a key

## Synopsis

```
#include <keyutils.h>

long keyctl_chown(key_serial_t   key  , uid_t   uid  , gid_t   gid  );
```

## Description

**keyctl_chown** () changes the user and group ownership details of a key.

A setting of **-1** on either *uid* or *gid* will cause that setting to be ignored.

A process that does not have the **SysAdmin** capability may not change a key's UID or set the key's GID to a value that does not match the process's GID or one of its group list.

The caller must have **setattr** permission on a key to be able change its ownership.

## Return Value

On success **keyctl_chown** () returns **0 .** On error, the value **-1** will be returned and errno will have been set to an appropriate error.

## Errors

**ENOKEY**

The specified key does not exist.
**EKEYEXPIRED**
: The specified key has expired.

**EKEYREVOKED**
: The specified key has been revoked.

**EDQUOT**

Changing the UID to the one specified would run that UID out of quota.

**EACCES**

The key exists, but does not grant **setattr** permission to the calling process.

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