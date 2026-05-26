---
title: "uuid_copy(3): copy UUID value - Linux man page"
source: "https://linux.die.net/man/3/uuid_copy"
---

# uuid_copy(3) - Linux man page

## Name

uuid_copy - copy a UUID value

## Synopsis

```
#include <uuid/uuid.h>
void uuid_copy(uuid_t dst, uuid_t src);
```

## Description

The **uuid_copy** function copies the UUID variable *src* to *dst* .

## Return Value

The copied UUID is returned in the location pointed to by *dst* .

## Author

Theodore Y. Ts'o

## Availability

**libuuid** is part of the util-linux-ng package since version 2.15.1 and is available from [ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/](ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/).

## See Also

***[uuid](https://linux.die.net/man/3/uuid)** (3)* , ***[uuid_clear](https://linux.die.net/man/3/uuid_clear)** (3)* , ***[uuid_compare](https://linux.die.net/man/3/uuid_compare)** (3)* , ***[uuid_generate](https://linux.die.net/man/3/uuid_generate)** (3)* , ***[uuid_is_null](https://linux.die.net/man/3/uuid_is_null)** (3)* , ***[uuid_parse](https://linux.die.net/man/3/uuid_parse)** (3)* , ***[uuid_unparse](https://linux.die.net/man/3/uuid_unparse)** (3)*

## Referenced By

**[libuuid](https://linux.die.net/man/3/libuuid)** (3), **[uuid_time](https://linux.die.net/man/3/uuid_time)** (3)