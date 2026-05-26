---
title: "dpns_startsess(3): start session - Linux man page"
source: "https://linux.die.net/man/3/dpns_startsess"
---

# dpns_startsess(3) - Linux man page

## Name

dpns_startsess - start session

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "dpns_api.h"**

**int dpns_startsess (char *** *server* **, char *** *comment* **);**

## Description

**dpns_startsess** starts session. The connection to the Name Server is kept open until **dpns_endsess** is explicitly called. Requests issued between **dpns_startsess** and **dpns_endsess** are independent from each other and are individually committed or rolled back. The *comment* is logged in the server log.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**EINVAL**
: The length of *comment* exceeds **CA_MAXCOMMENTLEN** .

**SENOSHOST**
: Host unknown.

**SENOSSERV**
: Service unknown.

**SECOMERR**
: Communication error.

**ENSNACT**
: Name server is not running or is being shutdown.

## See Also

*****[dpns_endsess](https://linux.die.net/man/3/dpns_endsess)** (3)*** [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW6hQXj8vAwN8gNJB10_1ky4ubSPEJf8tbYSlqE7AlPICnzVxsaAJaxUFbAbAzu9P60yJefJ0Ty0j_VpTwHbR21aILBYxXSR0OKZPlDhJRAfnNZc8SpnDG-i1FiLdqxuxlFtEHTc5VoFC2pNFnmbgZSrqOhuJGJ8vhDyerx9tuDB0fZ5I9AguHbCmT_vBy8RsnsPwYTQQ42tPMGXhmxFPTpV0W54KRGfDO-JONU9CI3LBD9d-ir3QsKMtqX3VEASC6GCG5iFMFt_Z9GXVIZBdOyD4G-9_8e3GzCzINTFeAnKOoIvDcBklIn81c2_PEhkjAahFKFEZnAU4OeMeuADujiKqXA9RpRJ9mWcqfptAUHzX3ehiA-bF_rbyD2r_3CG0yGVfOklUUwwHWif59W1FXEJ4ytDZ6_wzh9A2Nc3nIvmonht9uhPz7Oe7ukov5oL1kRYzsQRv-LoH5H2R8Z0YamVPmJ07y8526cfuyVGxosG6o0kojECI-P6tBvmmzXqyAdqn5DXeRKGa_HAw8Bfc8pgp9DU4p71fEuPLMAxxxKoEIVKYnAv3hc6TPcZuV0hjbIDHC81je8kqlIzADVZPUd0KTbaDsKd_ocncXFErRbsicLgLkFP3_oJpTPIcW1Z5lEWBK9meDNnFMPLJmWktFmWPVzSFlHy8O7MN_qodSUAFEdjbBvcXiEx5e1vZ1DumaiszfxeJrszKLcUxsC4-i8X-W5D_MTqg-F_tDpG8sg9PAtODeZE4i1675gvz3ocfPW6nQ_yQLteHOkNXLDGtHnZX5LsCIYB5lW-LI2LjJ2cfIezyvJ13UGfDw-LVIyDV66LIlUcDgcmf4Qcfly9_8D1kJVNPTV_NkZAJbNl5F_vRfKihrNls-AGWP6ygiPlc4sBtqkzpVhZYyMkt7J-YMDuGuyQAbBEPyHawd1VrnlQD8TSy7DR99yROipHwCcnsS3ZUo6rhbO-dkii-zv4pJG5hMtH4s-mV4Cp7lUwvnWcFNWNcUZaxZwi8EdlofuBn1CLQsMBnIPM6lUInla8-KQVNvMFoBsGtQrGTZWhWMjtXo-Lp2AWPxIhiXHEeXcyzdxSzFHZi1KV5L2PYozHKG0MNMyRUimmh2pmnrt0AWNU-Wj7L_N1BmpBu832aekDRex43-2IDovcKKLIwoQ9LKdpyglpMcZa_H5Jb5dnGzedlsYUfb7SHvGkjqyEKQbDkWt4C6tortFbTpYdlPcv_3ndEy-qhdP4A93ViKNT7R5x1Q3OM9h0bO16jg-kRv1zrZw3um4by4nhprqUfF7XzH4-aFkMrGlMeZH4ztQuD5RMUwdRGQcs6EkGkUCKvIxNiTx8EXUeuIzXujBMSg8TfV1TPhxA8hdFjEUNLAi7UaDbdP3oAmB2KjTXP1k_9KJ485xqrjuuqn76_YX0e01B2_SkrMVOGsGS2b2vopRBCaketqOideM_-khzNbnEfZVnHjFeR4bGJfN_nupheHvpDWxyJCNYOxfIJrnMJml8PLq2P33NiEA_gb8hejZqk7nMNXdZwCx_kYBznC-AxqXHUkfsMTgB2fZ9dJkSo4gXg3iF0YllDiB_sjAIx0xZXCr54lbhyqKQdRFRU-lIiC70t7TYqxskkv26Nk_3VlK2L_F_DMp5fU_D436vXTd7q5NZq3EqFmZOtBr_ittnpHbw8hbdtQtfQaeIKwQr2QJx0xUmd6OX93EWbhW96yC9AYW_e_4RSuA0hO026-eXpJbcEipq3RoYjqLyUq1IygmzIWex0FsxH-HwA3BA3SZYx-9KaHaHPqlXY03xA79WvhmQcKxIMybw8kAVcTViW8GutNcBJyrx4LaoPnljaJ6l97XeVxSzKSHePZdugXWlzk4jHX7oIazGvFHq432u6rxOcakHbgfEXwMaumZuDxcRehf79M1Phh2GlYZCCOk9XR5B40ikEwoRnmLI4FsW0cnEjNV3kOFt0rKW-_-2Tm0xnz0vhQ-FV71qD2Ivr3wIK2wizgmY1NBGaBVKOEsuGakrswW5O8UA7g3YnM6gs_7OtHfBLYyuQKCoB8RZpXEoNCQOg862H-7S7_rrPq8jl6GEThRWkYTsZjaEf1gN6wFmwbRrHhsFdyc7mCChnECHRqBnE06CbkkdoC_tpLtUEjquzv4zcmzXDuCgS_r2UyGgQkK-Bk6y1q6yYHt6OcQGXJrk39dJ-le9GqvFUq-Rs2RaHazdDZPtchsgX-NNI_LEx_y_IFqJoacP8i8MAMTpcogH5mybwJSh4FaGPr-nLJJuZ1_8cESA6XxDV6YAAG9j0BcpjNOqDJTEF52TKsjR8U3AZlqLl6uIWyUE9B1YM4fh4AvL41YjBT4HZ1TK9Z1MYceNRB_wao_w8Lq-DazVL7Roo1MIQ4uY8jwAOpKp3mBT2Aqo8KocZLeEbMuL2Ay9sv6-d5X9RPaywS-zmgBzu0bOlRKz0HqzHFMKH1w2OHRSVLa329DE2g0A4aJwssyHrw34mNqZDmY4gOoxgCCCDuSQ6s5iNcG2A0ur_LyyCVv-Q&opi=122715837)Learn moreReplayLearn more