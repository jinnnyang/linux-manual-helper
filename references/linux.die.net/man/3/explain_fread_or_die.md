---
title: explain_fread_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_fread_or_die"
---

# explain_fread_or_die(3) - Linux man page

## Name

explain_fread_or_die - binary stream input and report errors

## Synopsis

#include <libexplain/fread.h>  
void explain_fread_or_die(void *ptr, size_t size, size_t nmemb, FILE *fp);

## Description

The **explain_fread_or_die** function is used to call the **[fread](https://linux.die.net/man/3/fread)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_fread](https://linux.die.net/man/3/explain_fread)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  size_t how_many = explain_fread_or_die(ptr, size, nmemb, fp);
  ```

*ptr*

The ptr, exactly as to be passed to the **[fread](https://linux.die.net/man/3/fread)** (3) system call.

*size*

The size, exactly as to be passed to the **[fread](https://linux.die.net/man/3/fread)** (3) system call.

*nmemb*

The nmemb, exactly as to be passed to the **[fread](https://linux.die.net/man/3/fread)** (3) system call.

*fp*

The fp, exactly as to be passed to the **[fread](https://linux.die.net/man/3/fread)** (3) system call.
Returns:
: This function only returns on success, the number read or 0 on end-of-input. On failure, prints an explanation and exits.

## See Also

**[fread](https://linux.die.net/man/3/fread)** (3)

: binary stream input

**[explain_fread](https://linux.die.net/man/3/explain_fread)** (3)
: explain **[fread](https://linux.die.net/man/3/fread)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX2Ump28VFbm4ns1-C4GTDPre9hwKpqsb8MmV0zCur1I3J-h20Ey0dUyT-t-P9AdEb4VubxDG6S-3F9mb0aim9mrV95ozz4jQO1v546K_n7QgMqCI6Kc-PA5-DmYFTwkvtH93Uyi2iqhhZazKTaA5pLeJoXha2i5T2DZ6HpMG2KOU0M5m66Qm7mG-GeeU1-UfWo-9cikGFmrN9rokM_K9-juUCE9MhPCPhJWDalHHI07SK8UQcGUU2Nl6ojiNjQxn0BYUweYtERopPLG21sbATR7X2BLts0it4Hq6cjdsOeUU2AWgXSszLOitd4frW6JcPHWwtaRl9Ayak0Y8Bol-VSrEOAvas5IXw7gJd8-CJr6u6shBTpuhOpUYYpBQaz7df7-5HE-sodxXUvmDlNC_PUdFoGjUvdvms21JvSnZycLrWK1LVxGZtOgtXo12G1c8W_DoB0Ts-0OnaZ9lN-eoDRxWs1uhgi6P89QDB3sMmrU14aufdCeP7P_PeqfBUBW9yucTwN-py7vvDksBZBZ04iSx1CiBiZd4LPwhF-qN1j1OM1wgowB3I7PgSK5TnUH1Ji-dPgCCn1A9y0mqhwekh2aWfWmabLUK92v312sc3eegEkTRM94EosM4762txf2vLPf2-cE3NYCJi4wruvbFuqDdub5Sq7jD9EUaHleg9T0NSwg5sMyR2TsLIF8cNeGnTvDqRDsokY-F6BlCGr1oCCGep_U0sRQSqEmv6A5aGHeZ6EgG1TBRXb1_o8KVXyZKFR2kwW-SYPjdeazgd3y8qUq25DynkMReTBALdXTesWmN2j1RzGLamSKWYBE_606R4Uy6dJC_kBWrfDnV5dOck9N4MQNwG2i3YAAHNRM_5LZyzSgDdHwe4qc1BfZakjPS6RT2YRwjx3HCcisHiIqLi0qAIywVVg0cXJV488CxFz3M4J8_-7gmiEFOvvJmF761ixuHA8_MT1Dduv0g4rE-Jfdfo-Izq2kjcd4DMItvr9EZEAqsZOt8cX829oGPN9skrfMXPSmTu5zGNw65vk9xoLyUHf6nMmzrZBuxMzvyPnkxq2QzN8m2JruKKWUNMFEcHnNL6ZqE__UFe953R71QINB_zh7arTKCaklHPBjRpj3kMWPVIMzD5yfYPMTs89sI9X-3yh0W6edPU3i76WyJLW0fRGZq-2aoKYwCbEnpleTk0Zekhz4l3V_jsheNm7JFFOB97XUuaF4I7v9t3ylHM7wsaEx0m2BlKbOBmsMCxoNAeIwKMEfg34ZsiUBuqP1t8zUGETOBa-sHjd1FBhgM43VIOxBBuX501y_7ceLKchYp0xGG8GrrDDMsNPe4c7ARja06kdSDm6NNx5JTMICFN70uN0ysXXbGJVxUKo9WKo95ZgshQhhCUEX3uek7TWYPCLkzL6SCpSe5gJvvATjgt6ulfKxMWn-8EdlG5uG_8TSc7rq5JAuPkr-IKSXaZune-hhaaJKufL7Z1wNcThWf4q6Q6ej7q_osHMICTl_QdjdZ807AMTpJwfieDURZEow0WFoPXLAYosgFrX1cb59hrYU7ETOWysdJhxX_D4gGd5kKugxllDcynVwtyKyuVM64aF8osg37LOeKEmmpjSAsDyIZe-qYh7SbNXpBrZhB7p_j2n0tvHZlJ6RNeLoH2Zr-_6QEN0dxM_Qz_OE8K5uLkkWYJqjlXfGvdWRUoLmxC0HNBEe1Cd8ctTr43hG-ckdEoKjzSwktFAYp9TjQDty7oIXzNESvHbAHGGTb1yB9W9CY78DLRkTqQkuUNpUA19fFaDPO7worSO4uP0uATsIajFE88ReQkmiHWb_rnS2L_3jxDMoa20z28rC4Pa5LPvP-6htO8kqtijRX-buWPT6Z1WO6Fz3GVsj2roXKq-QOxQY4ywCgZXa3WsEqV6r2HXGzGyEFWi_f93KH6IDQxhK6viyEgZlsKevh5v35ef7lntdi4nqk4yL7xTri6cnt-15niGoRSXFQysPrJGWk0iGPsyQLmbTgLPJtgC7IKyYH0l2FuiLqyXh-E5NM4C4G7FzutVXzRce-WjMSm2ccI_NML57-W-iBqDdU7bn1WIW2PGC_88x73QkwZbrcUgJIJOsWRdLfPOD2lx1k4GwCoNtXYaluVw4aWLn8UES5jp5_RVYWzAjg7Pn7scDuL0vFHK2vGEsw8TVVgTR2-B78dfNRuV6pbFXwlm-YU43e_zzIkAU9FVKtAK4xcVXRj3rSLXeFOXDxrMZFxY7wK4Druse3gzpk8QhQTHKHEh2h69DKQUwSMr70MJZVIOdUrYuik2CdR9RUV9BPxTBxxF-fN6Lwp0rf4ZdMDXeV2Ic6sNUp7LscJvSf3YIN3XoMWQP1tQ8h0KV6jvGNjmtYdJtPnO-dPzpgq87ndZLr0zKoJN-5Wk4H9GnN1n1Pum56klfgg08tr-gzrnEe2DjBmvaEzJ1Gj-jZhIXtKIuN8W3XwZzYwnazQDwfHLOS9yHpWu8gPBRTY_6_EW&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS-dS9qVzqVChlFzMmT-oAaGjf5iCq44TNAX_8qPFuTu2eLMxGCG039sLoxEnZeqjL43vV1HGv4vb_f6I_MH_OWpg6esA)