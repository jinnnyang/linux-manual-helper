---
title: uuid_is_null(3) - Linux man page
source: "https://linux.die.net/man/3/uuid_is_null"
---

# uuid_is_null(3) - Linux man page

## Name

uuid_is_null - compare the value of the UUID to the NULL value

## Synopsis

```
#include <uuid/uuid.h>
int uuid_is_null(uuid_t uu);
```

## Description

The **uuid_is_null** function compares the value of the supplied UUID variable *uu* to the NULL value. If the value is equal to the NULL UUID, 1 is returned, otherwise 0 is returned.

## Author

Theodore Y. Ts'o

## Availability

**libuuid** is part of the util-linux-ng package since version 2.15.1 and is available from [ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/](ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/).

## See Also

***[uuid](https://linux.die.net/man/3/uuid)** (3)* , ***[uuid_clear](https://linux.die.net/man/3/uuid_clear)** (3)* , ***[uuid_compare](https://linux.die.net/man/3/uuid_compare)** (3)* , ***[uuid_copy](https://linux.die.net/man/3/uuid_copy)** (3)* , ***[uuid_generate](https://linux.die.net/man/3/uuid_generate)** (3)* , ***[uuid_time](https://linux.die.net/man/3/uuid_time)** (3)* , ***[uuid_parse](https://linux.die.net/man/3/uuid_parse)** (3)* , ***[uuid_unparse](https://linux.die.net/man/3/uuid_unparse)** (3)*

## Referenced By

**[libuuid](https://linux.die.net/man/3/libuuid)** (3)