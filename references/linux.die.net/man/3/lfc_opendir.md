---
title: lfc_opendir(3) - Linux man page
source: "https://linux.die.net/man/3/lfc_opendir"
---

# lfc_opendir(3) - Linux man page

## Name

lfc_opendir - open a LFC directory in the name server

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "lfc_api.h"**

**lfc_DIR *lfc_opendir (const char *** *path* **)**

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWM8Y1SiEIF2ns3ywbh9NyFq7IasV0GSrdX1gyBhe00nIJFOvcOu1GqhHwEaprPensXEK-0obqc6flZgWC3JRyrcuebnWPysZqzDftqQ_IDNusdaZ9sZs533tty_1NIcpMgNKunQJQzLRRJtkORtoNgQEwzx1ne3rIYCKr7q0DlM3kgIZLC9JNnHPmmgDMFVW0LeCb_iJNU6OylbGh4N8DPRAKQy3x-hIOVfrLA2HhVmGCeEz5DBMGuD8kHBfxNajEu2AyuKNhNUi6Q4JVem1t_fOE8ujYwo5L12pSpE3KQhFS4lM3JHmvEyPGqZktcskocxxgLTeBKAvRWyPEg78PDDUNSF7rOspW5PeyqmKF_d6MEJcKYNyWYqSe5RCURM1NfnWAoDf9wqpOTjw_Rh_GBB8sQhryIwzHuWioFmTh8JeNMCEEennCGsrS9pIShpssQyTSEs5OL72TbHvkKMdyPPmV7ykmIvU0Arl72cHcsphmsamvLDivJJiXzypTBSdmHKHx6d1-JDdXR-6pkqVfEOzxpDPwqSrhwDU7oq9xuF3N9kOiJv0LKNMaqbBw1aPWld3Y2lvyNs2834utia5jqkOPN2MMAN9PS71pfaK-geFfOFVC0Ys8ZFXIWV7Hl_SewuDKFIEqUxzZPpg5P13_MqF_q0hXVS2-jbQFXIT_0oy9dWMjQIsRxzytL-t-_oHiYVgtsjqch7z7NKDb7bWAgv01kt-8sWFPyeMQhc6fJouA4u24i59K2v-0NTvvoWMsjia_h2hFGTsHlW4BpoctpfqaE__FeqDc7-W6faYYUbpzxF-uAgnqYoyjH7hWSPdtZtmedY0dw74IDGFX5CY5VMjvzNPsC5Pq6FkhERSX_TrRnGD_7xOEYuPsSCvRAMNx2GIjh04WqvTEADiOicj_Cj_LoA0zCzVYLsBdBw-B1kt2AecfUUzjcE2piW0GNxozfvUgMIy1ItmuZXQafY0-3s_iYPGuQm6YbymOJeuqnQq_koEw-2p5OxeFJSX3TtmJ9sW9oGqHWiCoxGt0_24NFp9bUEs5x6sqQDLguGbhZ76ZofEt_BiZaaN97sN685ImG021aEZoFGKZxeLYJnnj-fPs1NnIAHdqRRLhmDhw7Y7UdYAFIETIoTsvELQUXsHn1fK1ZWKiWp_GJ5YlDR-kk2VZL-a-Zmr3mrDP4AuXk0rSqoXUBA3LpHEbLIyCUTFhsEwyYL59tRx50gFD_oRAyWz5v1u54lOEhF0th_7TD8i_LMUIKNuoofnwc74wVE3aScazAYS5pMo1iYWmVo1OBp4IiAgu6RPQGg_y6lb2NTjVwtSQVl3K4JWiTKUDMTqmQh_wUNwlqruTM_DgtVDTzgLd5hLuvI0_1dRToCkU4asJI7JA3aPBi1fTAlN5zfRDYGDX8TczYopeFqJlJaLtlgqIJzWOVBwELsRsV0tQIxf9t45jq6nzJsLZMqtFwj3YSOsPAK8QvLGpGd69WqMhCZ4hO_qs3vhnJTR4hr9HXPXjOlgNfuGxJpbUw-B2E0f67NEHDdI4gtIBjBBLzJcnwqhz_MRp4YbBOdJxw1ws6sfcPMzKV0j5ZHhHOWaNPguE-fR0tE0pRFmHjpN549dfGOLOd2pC0leEGK62M7CAybCcrZ-xJAMaIkRMJYBDYIRo-5pUKXYOIvcARXnbUzn7VBQN6XEH8vespVpT_xmMv9_xRpsn7HpGzCHPQCf10MZMHcyieIISuKYbUMSLiXIJWoSh3f7rwrnDBuYP6bpey8YcyCNpf_LrruvshM9LojLpYKzHsnRIQSr7xHpKwIseT0NiufziAnRCrPRIvhkjJ5ittcJxPOitpxGln2DfLLNXCKdVD8uvRddwbiFo19Rm3j8LAuAzsW7YQJLMK0US_k5wlfAt5xF5qAOfgVLtfaW54rvCy3xwTlb4xBRUfolrKmRG5-ev7a-OzddMt9tLeXMjkjuC4lml-yNC2mNzGQ9WFkgW5EqZc4jtwkxxnfpXhML7ZORkjONqiqS-kWWJu2wt3Fq4TuXbYAHl3aSUWcSFswSRWNyHaVqtur0YHcbV_f3o5kwxcHKhni956DaNkxaEpWAzsbog6S_EoUWg1qXDWCZIoFbpPT1ZkrII7DaDedUsd_Vl06Lni3XIK2NjznnotVdzB0ckDMbdy3TuUHucnCFMgQ1iLRPeaBla7RpFbU2i9jqXToiA53F2y2j5HdohTWLSPAJ1E-7HzAfR1UBv6PlSvaZSsJUFgNQDpqMXP-nY6zs0laIHTC4IIzY3n2Vv7nglIL3_vBm2AmSs446rrZyqA2dG98167SZMvspr6e1Ljf6RrmTuEQ4Mq6Uo6VVv6Lt_H6W7EN0_iFqMCcGjBjxtmImai9NNMYAgJEH6US1eTxNfX0k_3oQLexGC2jDVkmdXaUfVLNn-Fbrz2ZqW_Sfu2Y08OW7RoVp1IVKBfVAMzoKuC8R5chcQAZ0ofn6m8Nh8E9rUQ_GW1u29phdH-S_ySNF2niLjkrRpn-QYX&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSx_cj44ocPyDw9umxZZ_wqiF6f0Ed4SltCLT4cFyWMvOLLwEx19B06zDS8xKjpaA67980ut8wK-KTpEMpeVjerlf9tng) **lfc_opendir** opens a LFC directory in the name server to be used in subsequent **lfc_readdir** operations. A **lfc_DIR** structure and a buffer to cache the directory entries are allocated in the client API.

*path*
: specifies the logical pathname relative to the current LFC directory or the full LFC pathname.

## Return Value

This routine returns a pointer to be used in the subsequent directory function calls if the operation was successful or NULL if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**ENOENT**
: A component of *path* prefix does not exist or *path* is a null pathname.

**EACCES**
: Search permission is denied on a component of the *path* prefix or read permission is denied on *path* .

**EFAULT**
: *path* is a NULL pointer.

**ENOTDIR**
: A component of *path* prefix is not a directory.

**ENAMETOOLONG**
: The length of *path* exceeds **CA_MAXPATHLEN** or the length of a *path* component exceeds **CA_MAXNAMELEN** .

**SENOSHOST**
: Host unknown.

**SENOSSERV**
: Service unknown.

**SECOMERR**
: Communication error.

**ENSNACT**
: Name server is not running or is being shutdown.

## See Also

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[lfc_chdir](https://linux.die.net/man/3/lfc_chdir)** (3)*** , *****[lfc_closedir](https://linux.die.net/man/3/lfc_closedir)** (3)*** , *****[lfc_readdir](https://linux.die.net/man/3/lfc_readdir)** (3)*** **, ***[lfc_readdirg](https://linux.die.net/man/3/lfc_readdirg)** (3)*** , *****[lfc_rewinddir](https://linux.die.net/man/3/lfc_rewinddir)** (3)***

## Author

**LCG Grid Deployment** Team