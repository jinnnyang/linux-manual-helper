---
title: pmrequestnameid(3) - Linux man page
source: "https://linux.die.net/man/3/pmrequestnameid"
---

# pmrequestnameid(3) - Linux man page

## Name

**pmNameID** - translate a PMID to a performance metric name

## C Synopsis

**#include <pcp/pmapi.h>**

```
int pmNameID(pmID   pmid  , char **  name  );
```

**cc ... -lpcp**

## Description

Given a Performance Metric ID (PMID) via *pmid* , **pmNameID** will determine the corresponding metric name, if any, in the Performance Metrics Name Space (PMNS), and return this via *name* .

If the PMNS contains multiple names associated with the requested PMID, one of these will be returned via *name* , but there is no way to determine which of the duplicate names this will be. See **[pmnameall](https://linux.die.net/man/3/pmnameall)** (3) if all of the corresponding names are required.

*name* is a null-byte terminated string, allocated by **pmNameID** using **malloc** (3C) and it is the caller's responsibility to call **free** (3C) to release the storage when the value is no longer required.

In the absence of errors, **pmNameID** returns zero.

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmgetchildren](https://linux.die.net/man/3/pmgetchildren)** (3), **[pmgetchildrenstatus](https://linux.die.net/man/3/pmgetchildrenstatus)** (3), **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3), **[pmloadasciinamespace](https://linux.die.net/man/3/pmloadasciinamespace)** (3), **[pmloadnamespace](https://linux.die.net/man/3/pmloadnamespace)** (3), **[pmlookupname](https://linux.die.net/man/3/pmlookupname)** (3), **[pmnameall](https://linux.die.net/man/3/pmnameall)** (3), **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4), **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4) and **[pmns](https://linux.die.net/man/4/pmns)** (4).

## Diagnostics

**PM_ERR_NOPMNS**

: Failed to access a PMNS for operation. Note that if the application hasn't a priori called **[pmloadnamespace](https://linux.die.net/man/3/pmloadnamespace)** (3) and wants to use the distributed PMNS, then a call to **pmNameId** must be made after the creation of a context (see **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3)).

**PM_ERR_PMID**
: *pmid* does not correspond to a defined PMID in the PMNS.

**PM_ERR_***
: Other diagnostics are for protocol failures when accessing the distributed PMNS.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVdgFK-wB7Qv73PaOyCSBKiX7UQXwbpnQZLasYwBjYzAqlJXLhSEFedLuhcdrVyKOEZnuwCtytQP_GqbgBGzoaD0rmxD1Fv-KfDF7vI9ITzfAo_hkjJIHTdZaVS3Tqnns4Nxt01auUR-BGHImSyDwYc4F8t0OpF1Bx4aJ6PPPFAo_0Lp_gl0TnaLiUiaIt0CFgCSVftvijEXIfve1uESIZRpk5zgujhpnvOvsTH_sy8nv0du6JDesWuh7RiK9Yz8UIxLz2rGJ4IXjJlfU2caWOR51uf3DrUR-6GMfHMVz5qc7oM999LaFHJs-VbDpFyEAm5-Qyyd0lrbd34TSSuK-6Kf-nEXeToeVb5_t9AWEXe6bHqYmFJGhA4HlB06RZQsDpDilzpMbcelAKMQoUDsiKfFgiTZrWrsoJGInmV1dr1OBF8XjZimUWNt_Ng_T6jzqoXrTc9tEgkJkLuvxLIW3esquyumDjdgpnIRvQ5yRnN-piwHAfaXkasQxsfS2EFoYBq9auTBsffWG9hx0Y9L8tnuxc7PlnNAcA9ydfTHyqaeUkn5OmNzMJP33bIyF0tnq27h7qBhufUEFY2HiWyJUozkPmG_MY8G_sL0qUDa9-P8UklaPzFKxaAyHt4F7EJfa8uiOIgiGbM-EFtXT_eFo8FuJYhTpzfXQiJ_SKtF5ZpOxdrLx9Ko_dd7Ktw_FxS3alEb2jN6MzGbjSg2dmHDpGczO3o9G9C-5fmwr8Q8zOKxr37wH0fcgoachl5EDQqsvsCieuagu8Ga7Cm-VQIX-HUzk_gT54XfRhd0O9D_224IZUXeVZFG0rBZRdTZM_qPh4vY64No36BY_SY_21x7n-fZ4vemSnNZdFWshNZXzRJJnEsQsA1X1RfS0r5lP2U_n2Dv3hm1PdNgz_OPOQOIii-_wQkhM_w6kiLINpZSPNKDe90ShPiUqVdmiZ5tREIECSGsOeWW_1ZlLBd3og7XH6qIpDUPw84H8nzAzGgKugXDx6SOhS7sJP4HhvHIKW7E0YZYj1qWMsTbDArui4_tk4SK5YuIaLw0WppEQsh9HaDxemb8iDWtiCyiWLmzkSY4yG8N8UQ-RcJZK7kVgpuiPFyLVEPNAA6f37e9t1bv-zEI9z_aRc6dkJ6DzAFMGzfR4R9983dc-lJI68yi8Eql0K-bs85isKAMTmqaO2Y4ANS-N9NxbpSz78BotaNReSo3LOpAMbxPWb-wmXgI9mZHjTdZeyNVnmDgHc_PPzMvm5vb9-RaVmbXqW82Knm0T_n9cfUfWkfJXaloGxpUg3EP0tpibKqpk26t-LUrZo8Vs2n47eQkK1N1GzWsy-ZDiqsD96dvepdvY3LaBDlK0LpyP-BzKU42CkuzR58rCKmzv4l94q5OXtxZuUBTZa4xPPHAtSKeiH3CFD7ZS7nJxCm5bCUwMntdDV0xtMPZdb1fjx_DPqOQPzNBA-CEUfUbe1VZXhwl-JMTbOvLeUerP-py6Kj7vVF6VllsxQT7bi56NC-EPPYie3r2Bd7Uk0brBkwkYj3EFxR2KdfBR-WUYwj0orx8IeazYmb_-7QfrKA1HlAXrdjceMEcGTJeroE__aemL1ToM-yEb1Mgry7g7GygYs2m0hWP4U3vmTbNMCUfpayhR3zNazvFZZd1FO_EGSB0IJqCYCR54gQrcelGPsYR8-rwpxOS0Ory6y70M4rrY_Yx1Xf2oti_l3n5-BIi8Ad09Dx41R59Ww4OJwKjkXRiFhmmDVBy3rgdfdP9wXeZ7rB47l_uxzFmQzlon9f-wqulXYV3MLDkIalzJvn0sFdGG-uKgek3JPj-xIjbbNZt6FtZaJwnZMT0jRW6AEEcexUPEaq49psDM0g_Ul6dqwhyq60shZxwHskfMRAOrMY6bnBoX6FoaVRZV06yRt_MhdbXWGkBiuZuWDJ9Eay0e7kEOwOePnug8rvwJfbZAhpV0zCnUig5FdmZ2eMWPUIFRY7D3dUzAxlGsRxPKbv4fzTRLfCQ-ouhITQBrC4ZSD1Dhx3tRr9Ra9208DEWxtqoZGgTbuTC7FDzMc5LmPdGsLlWcQXv3tXfbkUAYLRMuohTcS_BasXV7b7eTy1x8h5XevnClsO7guWpWyuPipfB05AFWT_W-TRGP96yU_P-5LoWDwMf5xUZ4PmMgizbd6zdX6zraiXnuzSi-KZHVDjNzt7G0H8CD-Zjj98L1u3ymeGtL64qiaDiEMmeBoLeH_nssyM4HqGGEt_CJqDpAWdECugqxjFVdDRQrVq2A1oOSlQQ1L4lyCmpFuvh072CmxLuelpGjX0v90JVPHjqhvg4Jwh38Zrqd3Ut7bVhpvHGRv3owCgEq-JHcIkAhxZcUbRVl3bZiwQEoiFPwLvHXkXe_08DFHeI7i4dqqRUsfFw8mnvZUoJbtqqkrUHt8QJ2YZwXfPsV_XtUznlMUwONzlH8S0upFwiMpBQADrCiSk5YmFWvK5ABRBRdXdIVJQjDG5zZp98ukvFn1mxHkDKITMyrZj7Myh&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQIS_8iJovuy6tFtH9ng3uqpGmPU9je2gL5h5rNSHHeqw-rTI8xjDuPv5-vKDAt6TdqSghfeic1kyORwW4uuznDHHgt2g)