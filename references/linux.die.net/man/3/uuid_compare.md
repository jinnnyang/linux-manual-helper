---
title: uuid_compare(3) - Linux man page
source: "https://linux.die.net/man/3/uuid_compare"
---

# uuid_compare(3) - Linux man page

## Name

uuid_compare - compare whether two UUIDs are the same

## Synopsis

```
#include <uuid/uuid.h>
int uuid_compare(uuid_t uu1, uuid_t uu2)
```

## Description

The **uuid_compare** function compares the two supplied uuid variables *uu1* and *uu2* to each other.

## Return Value

Returns an integer less than, equal to, or greater than zero if *uu1* is found, respectively, to be lexigraphically less than, equal, or greater than *uu2* .

## Author

Theodore Y. Ts'o

## Availability

**libuuid** is part of the util-linux-ng package since version 2.15.1 and is available from [ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/](ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/).

## See Also

***[uuid](https://linux.die.net/man/3/uuid)** (3)* , ***[uuid_clear](https://linux.die.net/man/3/uuid_clear)** (3)* , ***[uuid_copy](https://linux.die.net/man/3/uuid_copy)** (3)* , ***[uuid_generate](https://linux.die.net/man/3/uuid_generate)** (3)* , ***[uuid_is_null](https://linux.die.net/man/3/uuid_is_null)** (3)* , ***[uuid_parse](https://linux.die.net/man/3/uuid_parse)** (3)* , ***[uuid_unparse](https://linux.die.net/man/3/uuid_unparse)** (3)*

## Referenced By

**[libuuid](https://linux.die.net/man/3/libuuid)** (3), **[uuid_time](https://linux.die.net/man/3/uuid_time)** (3)