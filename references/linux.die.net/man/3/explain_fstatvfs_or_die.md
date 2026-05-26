---
title: explain_fstatvfs_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_fstatvfs_or_die"
---

# explain_fstatvfs_or_die(3) - Linux man page

## Name

explain_fstatvfs_or_die - get file system statistics and report errors

## Synopsis

#include <libexplain/fstatvfs.h>  
void explain_fstatvfs_or_die(int fildes, struct statvfs *data);  
int explain_fstatvfs_on_error(int fildes, struct statvfs *data);

## Description

The **explain_fstatvfs_or_die** function is used to call the **[fstatvfs](https://linux.die.net/man/2/fstatvfs)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_fstatvfs](https://linux.die.net/man/3/explain_fstatvfs)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_fstatvfs_on_error** function is used to call the **[fstatvfs](https://linux.die.net/man/2/fstatvfs)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_fstatvfs](https://linux.die.net/man/3/explain_fstatvfs)** (3) function, but still returns to the caller.

*fildes*

The fildes, exactly as to be passed to the **[fstatvfs](https://linux.die.net/man/2/fstatvfs)** (2) system call.

*data*

The data, exactly as to be passed to the **[fstatvfs](https://linux.die.net/man/2/fstatvfs)** (2) system call.

## Return Value

The **explain_fstatvfs_or_die** function only returns on success, see **[fstatvfs](https://linux.die.net/man/2/fstatvfs)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_fstatvfs_on_error** function always returns the value return by the wrapped **[fstatvfs](https://linux.die.net/man/2/fstatvfs)** (2) system call.

## Example

The **explain_fstatvfs_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_fstatvfs_or_die(fildes, data);
  ```

## See Also

**[fstatvfs](https://linux.die.net/man/2/fstatvfs)** (2)

: get file system statistics

**[explain_fstatvfs](https://linux.die.net/man/3/explain_fstatvfs)** (3)
: explain **[fstatvfs](https://linux.die.net/man/2/fstatvfs)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2010 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVpGtOPmcElmb6A9q65y0IcTWfyMcBh2FOgpi7kvNPuPc2YaNRXtsAwoV6piIykq9yklJ_L4G9KkC_yCZpi3341Nh4T5Tit8qTlBj5Ucj0K8mfxkOnMwPwa6EDAPGBHpocZv3lt-QDfHjg7o_d7K8qVtvbFMTuERHbvzX9oMNd2cMoA7st8c2zTgOgqtyPnPZoBQwyj-dF7yfJVmzMBQ4dZgAMJktWtlJPj6cEUlk1sZjNtK2JBXzp497wDKuRtrBu9corqlfz_IRck2nT7id5bAlk2OTUY5Pny3pDRI2Z4Z_ccOwSaCy8lV9QQCnIOLEYQI7nhZaxI7IRJ-gxFwhIQIqvtTRkKOySZ7RbDLnJPmY2AkxJiNFvvPs-1qaF_NxWthxCnJ78FSHaZJWsCmuohrlbbd_kCYn7xa0WaKY9FaMvqIhg09sAddhQOPSdePlujSdmfhDPy7YhyKQAbf94A39iD6OSlZ_-4mBgb1nBbwtHl7TrZMsXB3oJHwkMkZTCSciNWq_c0-q15EozQ-XpeaXq2o957AkGH5_ztzyuFbmkmHtDWd1AV4EVJbB-FnYg9SVjz1HaRCA2YQiDVaNf5SDnfOwnlnQlKTny_V4soN13L-_udAlbQPknG4cVDssLINT1EFq2My12FN7pYUPzAfrmBDvyaQ-lTlQg28VdjNQkeDKtHuWjXdHIibd4fp5ojs5crTNfw9Z3XVrox2EogMChpK6rYCBHA6pacm1neXFLoTLAjqpB4imrLo0s7kYFjZSlSrHs-BeZ3Qq4TPQN7l8ZgkKEuoX1mQejT30FyVgc_CqsNDIK_x_niB7TvT5WC0Qhu8cJMOTiABb3JM96xHI1yrWkWhks2FUINkWfMyJ9EMqCHrpUUgdG__8ZxlUUlwqdVZhZ6PYImnieujMxFzlhQ5IJmo626W64QoAWEg-RzIuBjHFbb0qrFhqEL9gTiTxUan4pC2PhUM5tp7aZEZeFu9c0ZfRBrzBWSlrYmGeExA1HriMAUZHoKT8vDDDPHXJw5miWQCcOm8GepnoLMXpU7rU2JTjHVxTIxiMe6Fba-PB89AEpMNRcWpVCWeagfOA2XZsBfoeVPDKW5XVSjYfMUDlKzLLvLvBLXW-h-pcbLTu91ojbLz_nEDe4Ctha4a6VI2dyLDqO0rzK60NLg7zOqI0ypW30n1p9J9PhDe66vZ_vnMiTaOmuP_6TGkUE-BYfDRXvZjHqT3PuXnPFV6tFMCHqbMMDnMr3TETdz9GYZ0nLg7zON6drnNHmmza3ga0aq5NAKsBvE6UjzwfGbLrfgqXtMnGCd6A8frfW7xE2fvFXNiAG3GGCaT5oMJ3EvGwPPEFx7tZM8S3XuPrATMz0lzd5_7gCumi66KBCXDphtMOPIHPBXu-4tzDzF-pogdVJaXZnEG7In7dPQFxDTZz5zMBw0zjJXlo8XKBiRzkBp3evMpyDB5FzX0bq99RKd2WZR7iZ3vyt7ib4eOXjdA-4NBXqD8z1sZpm4-gN0GVs5mBIvPbYC9PprYuOdwpg87OlfDx0WTFb6qKfhILYYLP6q0p0c2SOKLrrEJr1hdsKefIuDi69U0D-7qkRNTKRII9sm9z5UALlmJ6zK_APPrHtBGZJe2oCz9cQHTDmBdsMupLflrgVxzRq3vPCP_C-xO0SPk_R5Sy1Dkf7QnPslsdpSr-wjiFzj4pVIoMD8e-CJWynH3Yx5PzqOyqk1BEwaCaAfkY1xi9JMvfqzHtnKp0JlCt0UwQkL3WolX98BY922wPpDWU-dwU0hIwNmvBIWW9i3T3TGk9eoVsFfomvQWCkDTx05cYIHm9eVliAvvpTQPyljxA3Dy-Ulh219_zC05Zk26icJRt1D3BN7CJU1555h65hsPxBRtXdIKGPREdIq6zzgplUaEBw7vShwvRnnZmL1MRErZpbjZJNrv-mswcRleh5l1jKpKlYcm4PHraZoijJQR24BSBVBnMpri4ZLAcSJeGBu7JiUyN14O50rGxykMCqZeWdnp0WFAdDbNURH9ISg8duKrDWxw8t7_5YiUu07kz71rYGiGAEqCN3x0OUlWZoG1vlvFeQkT7LWmk5Dsn5--qRh-RQqOXf0Ck9EuerRamvLDrrb8Y9poSRVgQYRTTN9oxqHp-4yoLFBED8BZvtde3eyEVkc13TNaFxvWC1M04Xz6-mBrWPn5_LWeZo8_P3FiK_Ti-nT-6wepgUbf7buCNHQBDd1iuE_qV5AHK-63iueGHlJyzWgu0UA5f85biOs42KRq18G0xoIuZYta-LMYCpECZq8XOIG3IWeYp8z2yTFFkmgx-SKIL-BPEXGWQe5SoGl12DnzzvHHh0JYuuMdbMWnGLNox2_chDGZX9eoNxGyphJdSGKlDEMZCdAKqMDaju7etovUeeVa_3UiEoLldwBySknJ4HIMAPcl_eJr7Kvt_W5Hu0jWpIkxMlM2exAJITKz4pPPV9iHrLhwdV505u8S-nGiB4VxAddQyXxba6WJAY&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRXimU-aOmnT-wOZ-BABaCmAly7oqNf4nIrsw39GyEwtT6LHbAeaQeqMz6Ryq_X_zOrQgJ0ZhxebVU72bQkOkz_nK4ysg)