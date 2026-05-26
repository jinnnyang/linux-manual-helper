---
title: uuid_clear(3) - Linux man page
source: "https://linux.die.net/man/3/uuid_clear"
---

# uuid_clear(3) - Linux man page

## Name

uuid_clear - reset value of UUID variable to the NULL value

## Synopsis

```
#include <uuid/uuid.h>
void uuid_clear(uuid_t uu);
```

## Description

The **uuid_clear** function sets the value of the supplied uuid variable *uu* to the NULL value.

## Author

Theodore Y. Ts'o

## Availability

**libuuid** is part of the util-linux-ng package since version 2.15.1 and is available from [ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/](ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/).

## See Also

***[uuid](https://linux.die.net/man/3/uuid)** (3)* , ***[uuid_compare](https://linux.die.net/man/3/uuid_compare)** (3)* , ***[uuid_copy](https://linux.die.net/man/3/uuid_copy)** (3)* , ***[uuid_generate](https://linux.die.net/man/3/uuid_generate)** (3)* , ***[uuid_is_null](https://linux.die.net/man/3/uuid_is_null)** (3)* , ***[uuid_parse](https://linux.die.net/man/3/uuid_parse)** (3)* , ***[uuid_unparse](https://linux.die.net/man/3/uuid_unparse)** (3)*

## Referenced By

**[libuuid](https://linux.die.net/man/3/libuuid)** (3), **[uuid_time](https://linux.die.net/man/3/uuid_time)** (3)