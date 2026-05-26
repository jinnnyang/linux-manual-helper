---
title: uuid_time(3) - Linux man page
source: "https://linux.die.net/man/3/uuid_time"
---

# uuid_time(3) - Linux man page

## Name

uuid_time - extract the time at which the UUID was created

## Synopsis

```
#include <uuid/uuid.h>
time_t uuid_time(uuid_t uu, struct timeval *ret_tv)
```

## Description

The **uuid_time** function extracts the time at which the supplied time-based UUID *uu* was created. Note that the UUID creation time is only encoded within certain types of UUIDs. This function can only reasonably expect to extract the creation time for UUIDs created with the ***[uuid_generate_time](https://linux.die.net/man/3/uuid_generate_time)** (3)* and ***uuid_generate_time_safe** (3)* functions. It may or may not work with UUIDs created by other mechanisms.

## Return Values

The time at which the UUID was created, in seconds since January 1, 1970 GMT (the epoch), is returned (see ***[time](https://linux.die.net/man/2/time)** (2)* ). The time at which the UUID was created, in seconds and microseconds since the epoch, is also stored in the location pointed to by *ret_tv* (see ***[gettimeofday](https://linux.die.net/man/2/gettimeofday)** (2)* ).

## Author

Theodore Y. Ts'o

## Availability

**libuuid** is part of the util-linux-ng package since version 2.15.1 and is available from [ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/](ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/).

## See Also

***[uuid](https://linux.die.net/man/3/uuid)** (3)* , ***[uuid_clear](https://linux.die.net/man/3/uuid_clear)** (3)* , ***[uuid_compare](https://linux.die.net/man/3/uuid_compare)** (3)* , ***[uuid_copy](https://linux.die.net/man/3/uuid_copy)** (3)* , ***[uuid_generate](https://linux.die.net/man/3/uuid_generate)** (3)* , ***[uuid_is_null](https://linux.die.net/man/3/uuid_is_null)** (3)* , ***[uuid_parse](https://linux.die.net/man/3/uuid_parse)** (3)* , ***[uuid_unparse](https://linux.die.net/man/3/uuid_unparse)** (3)*

## Referenced By

**[libuuid](https://linux.die.net/man/3/libuuid)** (3)