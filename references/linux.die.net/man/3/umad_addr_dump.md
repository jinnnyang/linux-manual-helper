---
title: umad_addr_dump(3) - Linux man page
source: "https://linux.die.net/man/3/umad_addr_dump"
---

# umad_addr_dump(3) - Linux man page

## Name

umad_addr_dump - dump addr structure to stderr

## Synopsis

```
#include <infiniband/umad.h>

void umad_addr_dump(ib_mad_addr_t   *addr  );
```

## Description

**umad_addr_dump()** dumps the given *addr* to stderr. The argument *addr* is an *ib_mad_addr_t* struct, as specified in <infiniband/umad.h>.

```
typedef struct ib_mad_addr {
        uint32_t qpn;
        uint32_t qkey;
        uint16_t lid;
        uint8_t  sl;
        uint8_t  path_bits;
        uint8_t  grh_present;
        uint8_t  gid_index;
        uint8_t  hop_limit;
        uint8_t  traffic_class;
        uint8_t  gid[16];
        uint32_t flow_label;
} ib_mad_addr_t;
```

## Return Value

**umad_addr_dump()** returns no value.

## Author

Hal Rosenstock <[halr@voltaire.com](mailto:halr@voltaire.com)>