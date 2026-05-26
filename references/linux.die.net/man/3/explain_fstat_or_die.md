---
title: explain_fstat_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_fstat_or_die"
---

# explain_fstat_or_die(3) - Linux man page

## Name

explain_fstat_or_die - get file status and report errors

## Synopsis

#include <libexplain/fstat.h>  
void explain_fstat_or_die(int fildes, struct stat *buf);

## Description

The **explain_fstat_or_die** function is used to call the **[fstat](https://linux.die.net/man/2/fstat)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_fstat](https://linux.die.net/man/3/explain_fstat)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_fstat_or_die(fildes, buf);
  ```

*fildes*

The fildes, exactly as to be passed to the **[fstat](https://linux.die.net/man/2/fstat)** (2) system call.

*buf*

The buf, exactly as to be passed to the **[fstat](https://linux.die.net/man/2/fstat)** (2) system call.
Returns:
: This function only returns on success. On failure, prints an explanation and exits.

## See Also

**[fstat](https://linux.die.net/man/2/fstat)** (2)

: get file status

**[explain_fstat](https://linux.die.net/man/3/explain_fstat)** (3)
: explain **[fstat](https://linux.die.net/man/2/fstat)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUVHTSco-VrSChDO9ftQdrBiRvbDvig2gxpAF0Ofrw38SjhoTzTYiLTHCc6x6Tmxyy4LdzJarvrCs5Xk09CAXhKXhCgTx7totxIzAmYXnsYNplJR-1oHmIE8pW5GQ9T5Fi64xxqfPGdDVylmFQdpVgATv-NFOzP8GOzSdO4hti6oPQosm25iCtbVnRndFiXmI-cfKLoVbiS-loHTGDxcd5D3K_7E78YraobyZLe5yrFh98M9IYdkdPCyv6I2VgfeoTFuoIGrTBlg0rbSG9pQULtbloK_5vif4u73qUFpkTdx9dWcYWqdIA4Q0ojqDUGB5Bpgnq-NGVuRHh4vuoUd8Te-FK1JEFCAjHMfl9z0z7YBI1gWj2d27nRKQYeiWKfSD26Fbd-riYQLj6Y2lGJUM2JIHgdbS_sbawfuruxkIUZD-49JpHeJY0A9-em_PwTd6ufL9AkpfMUjd9Z2nWY6KdLPlx6sTdF_EufYIYTy7mzR7_gPY_GwzgI67iCGz_KQ1fkdxxZ7HEQam8MUs_xfTey1XxyWyFeHKXgU8ozcxMTmdEFDTA_18ir1hBeiYTNpBWzXUhEl-YJXTADUHKFoxpyXHqS9vL5468NJ9lATNv9G9xcZqxecm_zsIdJyiPjdgW3ljesi1YU_fkEJAVpYUqo9QJ7qO948-CqoneVJTO2CpBhVKUxOB24varElZXzo3JmIUoXKWIWcuLUUVRQ6aclbgHae639MLt6KStWSbEk0HXYYlHxYa-odtqY8CgZ_qVIIY026VDhhUYHOX8b5X8zm1x42YfwV0MerORvmpVlWzh_1Js8U5gtJSXbUtja9xI4B0978ZVMwZU7XMxH6sSwKDP-DUDdU1MxRaCcFF4wIZIpgirUIc05mqdHiwPpMbhPeOYh6uBIwDEmjiO2a-HAKknKcTIMX3s2sfS3u1dLD1Lzx-i_aQDfd6wLAvr0z6weohkerncDCOtHYxhjwtTGWUPBbnW_acHzbGEst873segfc1VhgfIGdZtpAX28E-hiwE8F_5GzpQ4mEQ8Lpx_4Buz2KwRH9hT_-sa9iOvBPZdQweOvOxISMtFFAyvegvxtOT6bzfRCXsvnhewYa1glfKUEnvwsHDxKZyagTjj31twaJpa5n6vPFMo8rJLpt2ThicN0tXdex7Y5Hezrfcy1hgeentqmLEV0-VhncK_aw3W38Mz8p_chxDXDxhFO9_s-KUT_uq3G_tQlp8Rm9V9WRgW7YCZfy9SSw4wvjZxmFsRA416K0i1UboLoNlA8JQeeDExqomcXcKS8cp5g95FWn9v3zULfwHOQksi25lvvdrLibtOiXgVBHwjPt8d7D6144fEqbHxy5my4CkzNc0Y_ldsIYF6VxeOhPkTm4cZxo82qbh_kEjTBI2C1Kxc7iBqFnPj8pZv3mCfznCp9bYE2cMybVO2AzD1g4wKI8wLLYMPEnOAaPynw1y7-seBX-uOKCWoLOVVeNTkNqTt2e6iPoio9MkJUSbVH-X-Ntqg1kMPKT3sq6RaUaDPp5RkJZ01fybXKGHf0zwbrGyF0A9Lzet7wj9pGSeGz7Xpiw24juZzHw1CG4iy25vBFt98etXjq783VG4mrpAjv666Ah92Sgo4w20Y9rT_nfkE6kcuZ_Jcs-dUhmHlhdvcnYOIxCrYxHJnXykG9u-U_KvR98-IEKy1TyZK9Cd-qDFR70nMDTqBqX7Iuco_CRG8l0R7xfezOzR9nqoCB4es_1yDWzg5L34z3yDS9Z0YyxQMIfuqDY52WeNbR_W5c4JUgsNuWOkfLFVewjXzL8Almo5yYn9KZBLAuVV0xvZlMQjueb0X98RRi44rNwikS0n7Y_ko1PTxxcO070f6Z7mnM22j3BohKl_vxHfu5ZlhvsBbllqncDavfFwmktqwdzC6gFweVWgcrBxPNuoWYzXeoynGISlMHp8VtQLrVL9Q9YTgGCMn0K6L6EIGnQogCA-oldm8kDQtXrX_8QyfsS6uW95JEtBrnJntc23WxfmPpMOEXYKU_beTn-LsmMw8_w1XvQCC3RnDo-z4NpVVKdjX9ENe_ExmfltTYlKdth41nIUWhV3d4nbrsa7wFr1ddE4ej4J6qmlzl7esiiI-4uvRsGakTrfcUQffQO9yWbd83ym425CITR1S_NJDGEypXQxJs6ATmgSC_MmNU9SdYfSnGKHE0nPhrKwUFKtkrb_YuJAmNdplzc7-_bHchbwUorml1gM45FWnkTOBkrM3vhve7zaXxDDFSE_XE1a_Dk7KHl0N4QbCwErdFr__xpsf8z-wf1rnfOmB91prMALxc7u3THYbHWtfUa6fTJxTRvqjAxgVQ8hE_Lw4wubKw8DsRLjVPw2irevSILrkZOM0_EziQNjW740wlAY3KUY-RV_p0RZD7sYpdVGLAM_2II2r1XS1tRJGdpOfkQaIXAqzQI2E3cyMSYKRE8s0rKYL6XAkb-kxfYw0gKzv4ueHNRQrAWnafQQDt1itVkKo&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSFKoSZHGqFoLnyrmJGI2JoAExh32uSAqePqE6tG4xF8SawBcZgYMSbPuATY3EahkPnirp0CdcoQHZLI_RnrGqYRz_ltg)