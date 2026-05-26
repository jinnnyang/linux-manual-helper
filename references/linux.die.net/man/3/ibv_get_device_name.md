---
title: "ibv_get_device_name(3): RDMA device's name - Linux man page"
source: "https://linux.die.net/man/3/ibv_get_device_name"
---

# ibv_get_device_name(3) - Linux man page

## Name

ibv_get_device_name - get an RDMA device's name

## Synopsis

```
#include <infiniband/verbs.h>
const char *ibv_get_device_name(struct ibv_device *device);
```

## Description

**ibv_get_device_name()** returns a human-readable name associated with the RDMA device *device.*

## Return Value

**ibv_get_device_name()** returns a pointer to the device name, or NULL if the request fails.

## See Also

***[ibv_get_device_list](https://linux.die.net/man/3/ibv_get_device_list)** (3)* , ***[ibv_get_device_guid](https://linux.die.net/man/3/ibv_get_device_guid)** (3)* , ***[ibv_open_device](https://linux.die.net/man/3/ibv_open_device)** (3)*

## Authors

Dotan Barak <[dotanba@gmail.com](mailto:dotanba@gmail.com)>