---
title: "umad_get_port(3): open/close InfiniBand port - Linux man pagetemu"
source: "https://linux.die.net/man/3/umad_get_port"
---

# umad_get_port(3) - Linux man page

## Name

umad_get_port, umad_release_port - open and close an InfiniBand port

## Synopsis

```
#include <infiniband/umad.h>

int umad_get_port(char   *ca_name  , int   portnum  , umad_port_t   *port  );
int umad_release_port(umad_port_t   *port  );
```

## Description

**umad_get_port()** fills the *port* structure with the IB port attributes specified by *ca_name* and *portnum* , or the default port if *ca_name* is NULL and *portnum* is zero. If only one of *ca_name* and *portnum* are specified, the other is used as a filter. For example, passing a NULL *ca_name* and 2 for the *portnum* means get a port from any of the local IB devices, as long as it is the second port. Note that the library may use some reference scheme to support port caching therefore **umad_release_port()** should be called before the *port* structure can be deallocated. The argument *port* is an **umad_port_t** struct, as specified in <infiniband/umad.h>.

```
typedef struct umad_port {
        char ca_name[UMAD_CA_NAME_LEN];                 /* Name of the device */
        int portnum;                                    /* Physical port number */
        uint base_lid;                                  /* Base port LID */
        uint lmc;                                       /* LMC of LID */
        uint sm_lid;                                    /* SM LID */
        uint sm_sl;                                     /* SM service level */
        uint state;                                     /* Logical port state */
        uint phys_state;                                /* Physical port state */
        uint rate;                                      /* Port link bit rate */
        uint64_t capmask;                               /* Port capabilities */
        uint64_t gid_prefix;                            /* Gid prefix of this port */
        uint64_t port_guid;                             /* GUID of this port */
} umad_port_t;
```

**umad_release_port()** releases the resources that were allocated by the **umad_get_port()** function for the specified IB *port* .

## Return Value

**umad_get_port()** and **umad_release_port()** return 0 on success, and a negative value on error.

## Authors

Hal Rosenstock <[halr@voltaire.com](mailto:halr@voltaire.com)>

Dotan Barak <[dotanb@mellanox.co.il](mailto:dotanb@mellanox.co.il)>

## Referenced By

**[umad_get_issm_path](https://linux.die.net/man/3/umad_get_issm_path)** (3), **[umad_open_port](https://linux.die.net/man/3/umad_open_port)** (3) '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJ5U5dzfGt4kvwf4h6XHPdc&pixel=true) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSrXShpaNH1eKNG_8oqj7R9X2smQLk1KwCmYB_Vn_xPcaO5JfeRCwD5s6KhzUvatWiKs3urY7UQb1IJyHFoJayrQr4vmQ)