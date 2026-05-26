---
title: ffi_prep_cif(3) - Linux man pageTemu
source: "https://linux.die.net/man/3/ffi_prep_cif"
---

# ffi_prep_cif(3) - Linux man page

## Name

**ffi_prep_cif** - Prepare a **ffi_cif** structure for use with **ffi_call**

## Synopsis

**#include <ffi.h>**

*ffi_status*

```
ffi_prep_cif ( ffi_cif *cif ,  ffi_abi abi ,  unsigned int nargs , ffi_type *rtype ,  ffi_type **atypes );
```

: 
  ## Description

The **ffi_prep_cif** function prepares a **ffi_cif** structure for use with **ffi_call** *abi* specifies a set of calling conventions to use. *atypes* is an array of *nargs* pointers to **ffi_type** structs that describe the data type, size and alignment of each argument. *rtype* points to an **ffi_type** that describes the data type, size and alignment of the return value.

## Return Values

Upon successful completion, **ffi_prep_cif** returns **FFI_OK** . It will return **FFI_BAD_TYPEDEF** if *cif* is **NULL** or *atypes* or *rtype* is malformed. If *abi* does not refer to a valid ABI, **FFI_BAD_ABI** will be returned. Available ABIs are defined in **<ffitarget.h>**

## See Also

**[ffi](https://linux.die.net/man/3/ffi)** (3), **[ffi_call](https://linux.die.net/man/3/ffi_call)** (3)

BSD February 15, 2008 BSD

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPX_47l-Q-9m52aSMKC2o0k&pixel=true) ![img](https://mktimg.kwcdn.com/material-image/69e2422b-391c-4b9c-a936-a799d7839702.png) ">![](https://aimg.kwcdn.com/upload_aimg/material_res/da88290c-664e-470c-be68-ae9ef78ec406.png.slim.png) ![img](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/1c1f28b3fc1948d29104e450a3655044-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSkKPYvdOVg_ZgeTlW4UElwPJHmGTMqOZzVsFHMtmRfLCjmWUFVB3zVYQOdFaBbSM_DHSlW2G9b4CBsnajtGEXnMxDLnA)