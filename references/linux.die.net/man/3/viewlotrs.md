---
title: "viewlotrs(3): elements of lotrs_list - Linux man page"
source: "https://linux.die.net/man/3/viewlotrs"
---

# viewlotrs(3) - Linux man page

## Name

viewlotrs - display elements of a **lotrs_list**

## Synopsys

```
#include "mlo.h"
void viewlotrs(pttrs)
lotrs_list ∗pttrs;
```

## Parameter

*pttrs*

Pointer to the **lotrs** to be scaned

## Description

**viewlotrs** scans all the primary elements of the **lotrs_list** loaded in ram, and displays a textual output of the data strcuture contents.  
Its use is mostly for debugging purposes, and educational ones, since the output is quite verbose, even if very easy to understand.

## Example

```
#include <stdio.h>
#include "mlo.h"
void view_trs(ptfig)
lofig_list ∗ptfig;
{
lotrs_list ∗trs;
```

**for (trs = ptfig->LOTRS; trs; trs = trs->NEXT)**

**viewlotrs(trs);**

**}**

## See Also

**mbk** (1), **[lotrs](https://linux.die.net/man/3/lotrs)** (3), **[viewlo](https://linux.die.net/man/3/viewlo)** (3), **[viewlofig](https://linux.die.net/man/3/viewlofig)** (3), **viewlotrs** (3), **[viewlosig](https://linux.die.net/man/3/viewlosig)** (3), **[viewloinscon](https://linux.die.net/man/3/viewloinscon)** (3), **viewlofigcon** (3).

## Referenced By

**[viewloins](https://linux.die.net/man/3/viewloins)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVLfo5B6cQ4pSbbSy74BS-tDjv5Q-1Q3oxgnvtIFjupZWBvNascSQeN4xVb3MPWz2xWFCxPk88_g-nmzjhGJJEMweqlP-S3O0GTs4Y_E46AKmHM_YXZrnBvSl0vsWOTZ_3oS0QNcVdETFT8jkX7JcmU0lfCI91sQNjxu4zfyW_l76rywSHMMxTfcbDu9RmLZ7Vwozqb0f8urwAKshG7X2_7xTelCynalMCPjsdxaLdaDcIx9lmJNt_7drdYyEq8yAu-7lu3NPQWnzPGtHE2uMzACyIVYXQMAtP45cTGQISMU1-G69jsPBD3d9RrB8lXuMR-BI4l3ove-J36XIeGIWcv41VKVigr6uvEUXiT6Hy1gwyhVJo2m46Fu-Zsc2WtSUSGOrN_0QP6KWix_RbtFKfQRzN7Fhi_ozrw79OHP8yV31R-Fi0njn1PDUKi3iviFq15vNnzRk6p1WMJzDjTt7NTKexnfKfd0-UVCWy7kz-Z0uUYmqfhjKQgw36t5ENPKo6lzhbsnR2To8wIW2HkgDG3nIjLjJCJMa4Z4fZo4BYzyRyvqF8Mi9a02mww7BnLGfjp6ahdkFWXI6lUqmN-ZutLd13pVE9aNEnyiJnS9-vX3CWGvDwworIod8kjHzoGg8ny4e04VjkELkVMza40eweGa3uv80YKnZXAi4ry8KTne3rSigx_u_Cbm0K_DM_Xw5p8Crb8GNQiaqX3U_gRiPR6g7Yf-2HoJEcZ5hOBOooMBEiuAujJ9M2Y--enzNQXAohqDbrNfW9zgcBDM7er5TlCYSQyx3s5VhTx9JpGO2TSl9o5QRbUUgZSRPH13PoX9qwVHWePv2pKCggHP6MuK3kksgGys_ydv6hQn1OFz4xkP0pKug1MOKy4cxtV-MFLKz1Pl7HZX6IdXy9c1itFOunZhyt-swoEbq7XxndHL2ADDydzoOuHSFmrcRPXoKOaj4osXMCd_R5DE_gTUATXWCG7Hf2KwobZxeX5VvK-58LrL04vKsK-Zbu0y9mdbbjLQ4ebUhhoei2_RykZPpf0GO2iternJE5qYI6H5PxfVxtM3-QkppozuoJnaRndacb5_QNzdIco3xul2lwYePYwNaWCZCRPb2PouqBxJSjPUeji62z3uiZjgkBkUIQS--GoGiOr8FCcJ94NUDhSoslDrPHIkn-WnM8_JPcauUorqNuCoi4WkDICAGWSd1AWF9TgMssmm5Jnq_Rq5BQKZAcgTS7O10LDsd3iEEt_pAV2eQvXfUFfc_rCMIR4ok6UAgxgbV5CpfDO2hy-HYgHXKdmPBRd5nOX-3h1arXbAfuYAT1M7EPX2fx4187hA9LJlDTyGg27gYQ3EDlVS0u0yJGwJhYn65cdnACAwB3rrEYi9BicrKXDADIvyW35SX8C_Pzokhqy0nBRjnbP6zD_F3IqDc0F2X6Fduv5_QLAOqLECHB4SVxP95gqY9LmAZPsMXWVshztXDrHe3UxvJM4HGnZ1rsJ8ONwVEeVMH62eRljjy8F46BcjkFJBtLxmHGlIauJ-bsf69cawhZuvOmgUxZ50k_mWoKNLMipdchgQyCVikXmrIR4V8AeR8OI69SezqY4o3B71L1b5JGz2Pp3an-tv8Qz-iiAeJok2HiLNEoXkvaI16Ybo31k0f_uggIwh06hJ_spalS_HDxFaHcCaGmBACB-ermJwVo_uJb06QDhZvHMY-aO7fjVljs_B77ZVjRN7mOfPrTHAx5g0hxls5OCip6h5QKD09f-PeABCgUqttgWT4GsovbLrRPJp06cPjRxMQ-TbGFi7df7w_zE9qUVKAgXcJMtkC-vC7ndsIYsIcbuCnuXrsRj8_UpeYk7_PBpdQB_X2P2DMDVBfAg-D0J1aGC5sNJik22ciFAjyoLnuwloJzWkFVxGSqdpHD31k8hKFeyMwX8IzEmoD62cbXJrwSmeKqi_IbJPcmNZh5Q39DCEkVlXc2p2n3JxS67rUDcaE8HOWP3ac1UMw2_Sn67i3mIUmUSN68YAoKrBJ851BwvYUGxo0Mb3gdAL4QOT6ZhNws8Qjx4oO8ZdpTXuqVkhkXH9ug7cmKyYbBJ83a0v4LCay4hHp4rf8UJ0ubOscKP7X3prvtwnLpyOnGxsffHjaU_rg5ffaGf7Dn8r9rkTFls5KXljhndtfgUxQetaFrX1rkmoCc-3yb3qq68wE_Xvo6iqNCmIXVVjlWF3pzKDR-o1D4hN6xEU60ACWtCkXRaxgRdAAGy0HMCfcLySz7peASbXOEo8D33FV8ikaDnfHkYYay_RzjkQak1-k2iAoPTPxF5rPTyNq0Z4PU7UVp3VzHIMXS__nFMAB6LiFapTCgmzCgqD9JncdFBH4r7iHj_kziULZqBpeXAqTU5dHFK_xY8V4BxX8jFN62GvZyULcUVO0PAM_GLW4vzDfXbQ0Bs0s-LK7TjWfDXlbC8EkjUf2bKPa6r88dJ_k-7NPnHQxGEf7BqUR6e2LNR-heFpOX21O9JC27CEomufBecIGL4dPTz8NwvNmoNfDUFHCaZMUHo6boSv06HHOirsXg-sBFeZAf3w0eODEk_T5FHKQ8o&opi=122715837)Learn moreReplayLearn more