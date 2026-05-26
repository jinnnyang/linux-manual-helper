---
title: ibv_alloc_pd(3) - Linux man page
source: "https://linux.die.net/man/3/ibv_alloc_pd"
---

# ibv_alloc_pd(3) - Linux man page

## Name

ibv_alloc_pd, ibv_dealloc_pd - allocate or deallocate a protection domain (PDs)

## Synopsis

```
#include <infiniband/verbs.h>
struct ibv_pd *ibv_alloc_pd(struct ibv_context *context);
int ibv_dealloc_pd(struct ibv_pd *pd);
```

## Description

**ibv_alloc_pd()** allocates a PD for the RDMA device context *context.*

**ibv_dealloc_pd()** deallocates the PD *pd.*

## Return Value

**ibv_alloc_pd()** returns a pointer to the allocated PD, or NULL if the request fails.

**ibv_dealloc_pd()** returns 0 on success, or the value of errno on failure (which indicates the failure reason).

## Notes

**ibv_dealloc_pd()** may fail if any other resource is still associated with the PD being freed.

## See Also

***[ibv_reg_mr](https://linux.die.net/man/3/ibv_reg_mr)** (3)* , ***[ibv_create_srq](https://linux.die.net/man/3/ibv_create_srq)** (3)* , ***[ibv_create_qp](https://linux.die.net/man/3/ibv_create_qp)** (3)* , ***[ibv_create_ah](https://linux.die.net/man/3/ibv_create_ah)** (3)* , ***[ibv_create_ah_from_wc](https://linux.die.net/man/3/ibv_create_ah_from_wc)** (3)*

## Authors

Dotan Barak <[dotanba@gmail.com](mailto:dotanba@gmail.com)>

## Referenced By

**[ibv_dereg_mr](https://linux.die.net/man/3/ibv_dereg_mr)** (3), **[ibv_destroy_srq](https://linux.die.net/man/3/ibv_destroy_srq)** (3)