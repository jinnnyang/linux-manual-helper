---
title: siglongjmp(3) - Linux man page
source: "https://linux.die.net/man/3/siglongjmp"
---

# siglongjmp(3) - Linux man page

## Name

longjmp, siglongjmp - nonlocal jump to a saved stack context

## Synopsis

```
#include <setjmp.h>

void longjmp(jmp_buf   env  , int   val  );

void siglongjmp(sigjmp_buf   env  , int   val  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**siglongjmp** (): _POSIX_C_SOURCE >= 1 || _XOPEN_SOURCE || _POSIX_C_SOURCE

## Description

**longjmp** () and **[setjmp](https://linux.die.net/man/3/setjmp)** (3) are useful for dealing with errors and interrupts encountered in a low-level subroutine of a program. **longjmp** () restores the environment saved by the last call of **[setjmp](https://linux.die.net/man/3/setjmp)** (3) with the corresponding *env* argument. After **longjmp** () is completed, program execution continues as if the corresponding call of **[setjmp](https://linux.die.net/man/3/setjmp)** (3) had just returned the value *val* . **longjmp** () cannot cause 0 to be returned. If **longjmp** () is invoked with a second argument of 0, 1 will be returned instead.

**siglongjmp** () is similar to **longjmp** () except for the type of its *env* argument. If, and only if, the **[sigsetjmp](https://linux.die.net/man/3/sigsetjmp)** (3) call that set this *env* used a nonzero *savesigs* flag, **siglongjmp** () also restores the signal mask that was saved by **[sigsetjmp](https://linux.die.net/man/3/sigsetjmp)** (3).

## Return Value

These functions never return.

## Conforming To

C89, C99, and POSIX.1-2001 specify **longjmp** (). POSIX.1-2001 specifies **siglongjmp** ().

## Notes

POSIX does not specify whether **longjmp** () will restore the signal context (see **[setjmp](https://linux.die.net/man/3/setjmp)** (3) for some more details). If you want to portably save and restore signal masks, use **[sigsetjmp](https://linux.die.net/man/3/sigsetjmp)** (3) and **siglongjmp** ().

The values of automatic variables are unspecified after a call to **longjmp** () if they meet all the following criteria:

• they are local to the function that made the corresponding **[setjmp](https://linux.die.net/man/3/setjmp)** (3) call;

• their values are changed between the calls to **[setjmp](https://linux.die.net/man/3/setjmp)** (3) and **longjmp** (); and

• they are not declared as *volatile* .
Analogous remarks apply for **siglongjmp** ().

**longjmp** () and **siglongjmp** () make programs hard to understand and maintain. If possible an alternative should be used.

## See Also

**[setjmp](https://linux.die.net/man/3/setjmp)** (3), **[sigsetjmp](https://linux.die.net/man/3/sigsetjmp)** (3)

## Referenced By

**[alloca](https://linux.die.net/man/3/alloca)** (3), **[pth](https://linux.die.net/man/3/pth)** (3), **[pthread_cleanup_push](https://linux.die.net/man/3/pthread_cleanup_push)** (3), **[setcontext](https://linux.die.net/man/2/setcontext)** (2), **[sigaltstack](https://linux.die.net/man/2/sigaltstack)** (2) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUGd2LW4EcGEGUNf9UP9kBL0bLCF3Aw3a8NC0o9pyYNAL6DzvzmOw3bfDV86uuJArUQuHUYY9Mhy8IkDwP5CcBGk-yTB1hmL7txAqahAgiIDDtIssnGy5qrU9XRbQEnYVjccL-Ewc2F-q1VekzDm34uBaGXgpDIsTMTK0r1zeXi-T4guwgG3D4K-3Uq39Egx1WgFZUuDgAeA52r1Ci41CGDjoVI_xHjvMTaH2iJ3hBO7Fg64dV937JfnD08bSqVsyRD8qSJBPXjM6Gw8a1szqxHa3SiibXrznNkPeFulS6oBz-KNBinym2Lh-Td-iSf7lEspE1qRH31AFr0GTYjJIVSPp1hD0Vm-DwxOx_sUh9Yg7vAeXoUJ7z6YX6ec4V3nnJsCfr4YIpT4kt1Q7_eQZB9BzJE-s66Cy0LA5B8im_DVF9VPUaXEzI0thFU7oJ_B4cp963DMrdzQk8lh_Jq9se7mTwVNV-VUVRcLbeFHKL3xm5_UdBgLhvZt1ipzrkPW6xMX6aZ3uuglLNY6kYM1mGhyoHXU6LqTxsj74YEWXfh-NRqZY-d8uLvi0txWfD8zbxeK22_GtG3NAYrODZLXL1qVIuUYl8Bvqr21mAnvtGrYf0s8A-L3u8YxMYh-cnFacdsdeUBSbEOjdhhMEBFOH7gF-g_mzGRHOjmHh7p5FiHOxF8ldnHujgt0w1F6VqK_CgNPSfKTttLgB6UC2BPa9uWGOGsU2TB7G9283wZi8mrdm2A8fRkW1DYZtZkbd7FSEZ4z_5M_YSEIkS9-8YRQUZzwcRtKrB7r0ATcPqzj6ys7ulb5PcI6pWUWDfju4ALlItKUixoYfCgWg27mfN9FDNOcaoNRIubwLXOb9SVAj2gePJaR_rWmszgWyTstNjczPS0J_DdxM1F0TGiwTuzvHQRVEn2mtS2BbHEtwMvO5ER1UciBsCp9yn9N-zm82kr9M5C8-uPWuQDVKvT4crTs--fIZGxXU_OfuM2DEncpM2U67QhME8G35G3i08S8DqmJmciTxQCkRVXT7gXwkGjjI6uK_9g6_gHje8BE7bdkdmcK_VvvrgVwS1_b5BciObmr43NURqVR8AeNfNhZsK7xY7Hq2mG3f_P71t5P9CNf2PcLh4wPiTyIlYGOkTnrkQ7WYYkckbcNEUE5AiBLAo2Nv_VucHyDjSvwmvPj5inLyvOkmR9W98q2juIaLJBJVqbt4_gkKSHAqZOohwtVi_4P36v4vFtcMouwFkWzIq-kMCCnkN_xCYXslY80wMagiYRiQ9q-OPziDz5dgIq-sCZTJKSWrDL6GQtEgRRSO37sex82N2lcYS7sToFt970nDAqh0hjiVV7Oof0ubtvZDHgkHLp0LpCB6xMbBT-kSzJOi-BEHKe40xQHa-u3Qdm51SlbVSHaxN9_Jrpr7irdhfotignHFrabpnL2_CVeCckVZcCmFaxStVb9jCV7vxbYTjuf10DCXSxlh9cDoa5uwUWYziDoCOcm_EtYdfBWBJggMtePAXs9t8j8ahGTGAOw0LUIcgznpBJhXUKHW6nUkVjvrCXa8oRIsvMzNTqZpi0fUBgnxZ4ytssbfEXowheExaO3BI-PWhDi-q603RYSya_Vy3y-KECOL6mUK3-2j6IFeOsojvmmaIxUouDMnxJkOHk11FMxXJvofdNVvbCOZR9IkfQ1O3uwXHUvzJDtQOhhf4mL7e3BF-aZfPDBH9ZQi6M0WS6FOZsVIRwuQ-DJoab5oood9uWAprc_6DsnZyfFtPfp9Vfc5o7VQoe3lWSPudWi52QNQwrNN0tTYK292IjrOuWO6R6Mj0h96anNd8QHvG6bwmkbbKpVwDWaR9zAP1mA5aOpjjoEY0gyZPD9hmt1iiiV_BYxhn7i9p-cgSP7YS1W866em5RZk0GEYSsko_Mc-lbydAXr0dYmE3Nj_rbxluj3YC7-tdUk_rfrbTbXO5zu6PDzZwxVuf-e8qEy41VRwsBMFz1b-ZM1tVrSRqwOnm1pqVr28_Sgorcila-ZYDIV8kGQmIvgyTUvAyUg7njzDJIimlSof8DcmC4cRhuVZJtiiaIpYRv_I2n0KBGTd7Qcesupid9WOIlLIsXr9c35gZfZdkXyW4PueVe7dBOL5sYLwE9ythCHjUptots2otfNWh1KraLAGB4t_YGQYUmzpBnfLQUw-p_WxCl4auvA5LeBj4WanohaBDARMZM3Geho4DUQ_HGXr1wnhieCT7kz0YBrf38qxxurFIRMbVNqLumRaVJ84VGDrdxDBj-2Zwm-NV1mPrzQd_ZKOlEY6EbPC7D0_6pNWKRpb5sjgy5OPWzaDZXOI_TO7M_cQSOme7dTT6guBpLnRKJSXHcqHtPL6zCg-FIwsZmIrnxwsyDhPJAOSlmJBbH8VAc4TG-7E_KM5hDT5_2Kz5sJ2-F9KQMoWuoDQ&opi=122715837)Learn moreReplayLearn more