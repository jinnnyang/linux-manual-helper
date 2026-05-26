---
title: explain_fseek_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_fseek_or_die"
---

# explain_fseek_or_die(3) - Linux man page

## Name

explain_fseek_or_die - reposition a stream and report errors

## Synopsis

#include <libexplain/fseek.h>  
void explain_fseek_or_die(FILE *fp, long offset, int whence);  
int explain_fseek_on_error(FILE *fp, long offset, int whence);

## Description

The **explain_fseek_or_die** function is used to call the **[fseek](https://linux.die.net/man/3/fseek)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_fseek](https://linux.die.net/man/3/explain_fseek)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_fseek_on_error** function is used to call the **[fseek](https://linux.die.net/man/3/fseek)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_fseek](https://linux.die.net/man/3/explain_fseek)** (3) function, but still returns to the caller.

*fp*

The fp, exactly as to be passed to the **[fseek](https://linux.die.net/man/3/fseek)** (3) system call.

*offset*

The offset, exactly as to be passed to the **[fseek](https://linux.die.net/man/3/fseek)** (3) system call.

*whence*

The whence, exactly as to be passed to the **[fseek](https://linux.die.net/man/3/fseek)** (3) system call.

## Return Value

The **explain_fseek_or_die** function only returns on success, see **[fseek](https://linux.die.net/man/3/fseek)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_fseek_on_error** function always returns the value return by the wrapped **[fseek](https://linux.die.net/man/3/fseek)** (3) system call.

## Example

The **explain_fseek_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_fseek_or_die(fp, offset, whence);
  ```

## See Also

**[fseek](https://linux.die.net/man/3/fseek)** (3)

: reposition a stream

**[explain_fseek](https://linux.die.net/man/3/explain_fseek)** (3)
: explain **[fseek](https://linux.die.net/man/3/fseek)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2010 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUe_l635237ami5KBOUXvFrS2NvPc0z7WECpiIZ-lJ4ENG5zEqU8yYApOiw_n0vVS-GquomIb8K59MSuzetZ1qgIGyIqEltoJgmG_roG8Zm0CuLcakUfHNlJLvpXjUOfmvzbB4WgCAWb8CISKRlmr9syWiDOdChfED6OA6nuh7EjZAZPwP5UtPj9JeD8t5HRAyd8ZfpTJqDwKKooHdhszQB5XyB6GSvdyguOD5QW3iHPMcjmhQJfqODsuNldmDh8lBe-VrFJz7E1cf6NrvpdDxOmIqKiBOy6bX8kw2Pl8AbN5W54z7cDg4CgFSH74CG_B_A1DBrphYNUZ23Zh-Om3qnfOamLdOJ-GZD3A7n4xCnFlf1JoEygIyIfLXZo4p7DaODrmrLraP6R9aIn7v1Fc4neZZ3i1fbcUdbig9-HtpGU48MkTvTsFb_kaSf6XtyFvik3o8-pSemJF3Lyd7J54gZjgLmT0FSaok3mvoUTZCiy5ew5cfNSseWf2AbWNm_zkT9kZ3cqtQONBFGRPYsfLxmen1eYef_ebtayyUpKn6-kl9wnReH4EaoUC6xZsVvSk33yVcTRLPzDgzIwDEZsvhaK1IM0MR_CKU6IKyNIeLH7IGs6MjJoVcNAJbjPiQ32QAAYfN_l-QUDbS9_wRqyIQ2LpKwA_TJJgEaCPwbEBEGmV4Yi8B6B7uQhug-mwhY4sMU7iEwLdBxNorX3-sgo-cFHxWu5e6uIoHOjtmsYW4tuvQr-DyArYu0uJinK7sh3veROGZP1CTTXdZ0JoEOB8hSQpjoVnyyxW3L70V0rmsAV-6QQFRLMUAe_jmg1TQTSEIzqNj_LJOtCH6pRhlgX7ULMiPG8xyMNuDDUQQ5ml3au6sQON_SCAgbCT4tc9rp-xVGxreM5sTEuW3Wx3SQxtD9DTmWT7g43cBx50evwv2OYBEWWPsbjUyP7068v0VL9qMlszyj3Gndi2JHkR7mZuUVxtBTX2AhGLJfMB2Vf40O243oQKDEL3SUm12lvYSb0qZ4h6-NXM_wgVnaNzOdrzNAsn5N9Orfv6cYFN7iF0dhMd7tlP0kU_MjSSUYpPJLDUDPOUsdYes-O9uwq2WZ9Khsu-rrey7XC8IQT3khWXoIzTQ6IrRHd4OR4Xp6CZdVVh83IQfXafsddk6urVL615zQ68w9BvkQ1Sih2IvwIbZXmHasqEJt6w-C7gQQAy5Zq-G7p6qocGWW7OyP46_HE507jWz5XsvLNhK9X0WZsI7jcpR1sBqPTR9OWK9YSBDHrnqdhChzMO4u12tyQ1Mat_OZEbBV9nx0MkbiYjMQLrAPjaMyJdl_65yZW2cEwRUdzCjTbMaYrT5mBiOEKqh64i6Heniwq0EyRTaYcY6zhpgJqBk2vYlRLcY6NGeAraAnhVYoNqoRyfy7wyAYJbuk8HaeZZNfUKyw5jvZ6QX5QxvkMlSikzmnCkYrDtPrgdsA7n8RNR9RKa1UcYbCBrjLMo810QA3OEn34jEdDnDd5Ehdm3QwZ0j6b4iB8ww_0MTNbfQ8U_CmrWRg8vG6rZPuYFY7SfgJmqSXWL4oI52jXMammfhxvSdItOe5RqON8vd2XO7OM8v3SdNMRLMj4YaE28c7XkELWkBdO1Hr1EqRVjU2QbEdM_mC6ahVq8s3xyn0Ht-znythmCulX9TvlkPUKsmtWOe26Hd7ILfG29YVfkSaeqA3wcF9rsjWFoePlvx_9eqONvJV56i0XtN6xEpfOPU5SLZIk9tnwsHIeRljoNESHdAncDyfSCZdhAps9iySz-w14EHmsnd0BxJk6x1XEMcFs4prK-ihjoBznqKVa8A-4RGGJk8ApEQNXSm7_a51VDYNFSRKqH96G_xWkD1T3bjQSJBkLlN-uQjXQM85bmPG9C4EepypgyIduX3bib3xs6qKi0Q993kFR__Qh9SbMl5Mb36T4G-9YT0OmjLqdrOoqTnhAmCZumaYbxsnmpcDdWSOugRlVjYvNjXkedAjGh-HthIIm-nQW6vt0hj0n7AcdSApG_y0b5sJB0XHQkzbE8A9CGzFJq889JpTk4oXD2V1E10jp9tIJJZZkJy_FSKttyrCRGeHjutb34ri9NUf9Z41YTXjar2xpIWtUZdVdy_efAwAAiEwbxcLuVrtr8gTwtn-ds8yigWH2uSscO8x8jDjxygPd9FNmln5NTRpb0Rg_pjenQy9vA0aazB2gZNeVFbJZUymZukRhABN2Jw_x1ajR1tJQy7uJujA0EaieI386NwDyesBXis6ZcprEmymKqlG9ma2BqTQi57SR_l2uqWPQuoyes35XmNyZyl_pwvG64qFeKfoUBn-7BB7_ihFZNVN0xfGlMm_r-ohjXiFhcLpAQ_S0OmGzDV9GFYe7VNQ-mMSs3tteSU7Wx6KI-yZeefGBXMMmqYvEYume_dsTVSAS1-c-KgMkwBxrMphG3MMK4jb0WcsOehe7uqw4hBpirCg1GDndua50EO8Ue_qzKZpyhGK&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTPIvueHtCDdOvwd2ju6FwLSY7nF-COS4f2jY4zlUd06qdKeeeDaidsRDob2Iw9krJ64Sw-K1iveRe0YhX9YeR3uKVhpQ)