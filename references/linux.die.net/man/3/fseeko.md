---
title: "fseeko(3): seek to/report file position - Linux man page"
source: "https://linux.die.net/man/3/fseeko"
---

# fseeko(3) - Linux man page

## Name

fseeko, ftello - seek to or report file position

## Synopsis

```
#include <stdio.h>
int fseeko(FILE *stream, off_t offset, int whence);
off_t ftello(FILE *stream);
```

## Description

The **fseeko** () and **ftello** () functions are identical to ***[fseek](https://linux.die.net/man/3/fseek)** (3)* and ***[ftell](https://linux.die.net/man/3/ftell)** (3)* (see ***[fseek](https://linux.die.net/man/3/fseek)** (3)* ), respectively, except that the *offset* argument of **fseeko** () and the return value of **ftello** () is of type *off_t* instead of *long* .

On many architectures both *off_t* and *long* are 32-bit types, but compilation with

> ```
> #define _FILE_OFFSET_BITS 64
> ```

will turn *off_t* into a 64-bit type.

## Return Value

On successful completion, **fseeko** () returns 0, while **ftello** () returns the current offset. Otherwise, -1 is returned and *errno* is set to indicate the error.

## Errors

See the ERRORS in ***[fseek](https://linux.die.net/man/3/fseek)** (3)* .

## Conforming to

SUSv2, POSIX.1-2001.

## Notes

These functions are found on System V-like systems. They are not present in libc4, libc5, glibc 2.0 but are available since glibc 2.1.

## See Also

***[fseek](https://linux.die.net/man/3/fseek)** (3)*

## Referenced By

**[fmemopen](https://linux.die.net/man/3/fmemopen)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy "ad")[COPD Relief That’s Leaving Lung Doctors Surprised](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=fa9622ca67ab0691a66dd63af49ac67a&acid=28511&data=I-2ic5rk3WZskPM9JfqYsfs6BSPEQvYU33pWUaKgt3X5ziE_CT-8nVq9cazsSSvKp6Py8rcuP-OappVP1IafDijAJUkaw8mry1k7dWJiDwuP_yo5P2zYJjiGXVwF7C7hfDaZByKi71vrLwPprK1T6vSvwwiLOCMJktVxj9nSh7zMgu-mOex9xKmKsjeXcTisJZh3EkcEsDEQoO9zZPD2Qsd__llP2ToxgleUx4V7Azca0UMDmGI7-n1URcPHgRKl2Y33k1wLU2ELiTL-qvFEs6Fj8rGOy76X_EHI67CS_yWxeIflNZLRC9HfmRpnLs1VBoJ_hq9mQvx2j-4Z2AAqy8aw6e-n-Xa-xsMccxhx5WTG-dIMEv2y4vJIbrGlToGSH3sInCOgSCCPY9Ib7iULaacwRj70qxVCqJny6fprmzG596ByRYjw5s5TWVQeRfMEixQOeoZDBmvPo3qxvfMMFzVkLinNzvctcSdd5m3c-zY0M4ghv1W4pQ3M3hSr65FiWBZT0gAmUa3mzM-atmxnB0uHHy3-YzWrFfBEl6rRVuKQBWefRjNn6wg5kRnugdvjMG-x3EL-tt1kAdVZBWgy1XHcFDccZxH2Cvg6AOzXIQkaIU7tOHHQpsOvBlvuLP5KRkwqN_MGjZk1R84EvN5RqMnTtNvbRjuxEMYqzboDY_HyjRkR4SWaq3O9nJ-_jKVPBvMu-b3nN6aRf7LYKOYzMg6Kh0Lr9Mh1wZtAjOiZ857Uqy6Y18RAZL-EHaCqwUoOodHR42wKLyWQWB-TOjgpVC2RckVDaXQV3dFEvlRVeCdMWyaCm7ZtuYKVGZa88PNEjMthuqe7-F5uEdWgKPmxqAX9F2KSbJbiO5wQ2sf9QBKI2W9BeVbOMCEEkaDfcTqNYKtOIQ_9GTfM5nuEnA_pUNYgxGYR4HnoFcSLsLoaklvr9fIQisIycOHjnRycm8Z4PZu7_pyVQ9EiYlKLmOfm_FOCNsRPec8UhZ_x09oLqalTIK67hjhREHDohc_-WVCQ-vi0Y_AplP8lYZe4yIQJHm_PwqBZCBd24k5qva2x1HNv6DVoMWGDKTPveMHY9RaC89IWjZOBtTgdgbDlwGMAETfaru0G11AnZ6WHajAp4iMVSLGPyHBblo15lMiSuyP6jHcuny_JpPD-QHqOTprwm5srlUB76uOP4aMj_6eRAC4mnnU2RseS7CwTeXQ_95WsZ3SM_uw66vK01cwgQ4cK_WxJgFyIglfl_DcoOoevwziLzg9AfQzkNBao3-lAtsYNVGomByl7Yf-D_FprvKZHJAAFUOCCqcnOqegEcDkFHDPBtQcHw1oBtLg7laLaR5H2MhwFNLAbkcfygh9DnrBUqE6K0d9msVQL61Ny9nIqR3R4Whd5ywycoPqpjNzxOya8IFpQLedFUNEudzu-cJ_oFif7FeoAy7KJwQGnpv5Vyqa1TG7VtT_eNJfqIbvmVpeHUl9axVl1JrvKSFHhMh6ziO42R2apT0ngOa0jyk2_9fT-AG7liMPtn5AJQQ6UUso2o8OHxMG3awmUNJvZJPF6piE70AVAi5RLqkyYpHRJTgDPTEkjykvzcm3iCF8m5nb_cMT7GhkMvcFWAI_18EPWfI4PGSQSUnkpNcdfUx5MH10ltgNTo6r7BBeO4zCGVMG3R-u6O9dt2Yg6PiqFMG9jhg2gDMPCCR-Qpg73bzvPRVSenu_fiQ-iAVof27mqEWlTRY_GNAevez6pJS404jflmf8InBWyDAcJuoyetV6znbTRcLG7JnEUbK4Ts_eTaAYounRUouMlPtobzIiTxLS4fSEIfCqoZMaBalCZY_upEkY8zVv2pg6SUIhF2epuy59Tm4dxw44CoX6MillEjQgY745GdN9LhNOLeH5oUJDBgdaLcbRYO0ZYtEMs3S3i3Qcz0z2SFVqCJNxF6YpuMpEGHZeR2a4JVtJxxnraHfV4q6Qlcb60A8DRbqf9wY6SCjUZYzXXXc85B8msExjQz_JGd_rQc_cd5LKKL--9g9x7KD__9A1pA3YAlOXcwskgyR0o0bytN_EnweorkJb--i3zRBTPro5Q8g01rOfL6jnBV1eJWL0uJFvW_NaMBzoXWEtF7FM7ZJIB3yggHcc_FOY_4i15Nj-qb7HGH3fAJhYGUTF9invUozDKUn7tvAyiUsRohZJApYRXJoUli6jBfZLVyA&uid=mid_ec00a4ecb4765eafdc0ae7b411bcfa5f&mguid=&ap=0.170715&tid=102&gprice=VVsWzqpdJcYJW114PzwUvw2SlqUcYACD22Y7hJc5u8M&campaignid=4956100&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCFTXQJ3QCaqX1GqilodAPnZONuAyltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSDAk_QCsIksUFDJhurOkmzV0SI1zK8pe3GXFDmlryJo7mRhN-hQ-dMpEo6YcSBMw2vGnUJslGJhaH4CLnOwgxEudzdwDtVJQIF8a9nktvB1QP72NQ6OzuOx7OZ9aUXoT8kgh4aX-zhUYna1NnjSnSes--AapJzeFLPoI8MwaVDlhFGpUwbdOGoC5jZj3JgNDXdKQdQMGUZ2lf53-24hBBW20z9TlBuACNPkRNNVs68uwDNsoKLC3hIog_k08P8BsKJbbi_8qmnDyqoLJYBrtpdv9yelRdNqpQnQYgz0YDC5DjXSke76r3eKjkMN2N-cX6TQSKKa9Z9GmdvPqVM-z839RfkdyGABuuvsNTM7cGSkgGgBiGoB5PYsQKoB5TYsQKoB5XYsQKoB6a-G6gHltgbqAeqm7ECqAf_nrECqAffn7ECqAetvrECqAe_07EC2AcA0gguCIBhEAEyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDkBBIvf3BOlidi_uGv7KUA_oLAggBgAwBqg0CVVPqDRMIoqr7hr-ylAMVqFIIBB2dSQPHiA4J0BUBgBcBshcQGAwqCjkyNDY0NDU2NDRQAaoYFwlI4XoUBJoAQRIKOTI0NjQ0NTY0NBgB%26num%3D1%26sig%3DAOD64_25FDhV43nYz5b3i5ZmGrSIIhqk0g%26client%3Dca-pub-5823754184406795%26adurl%3D "COPD Relief That’s Leaving Lung Doctors Surprised")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=fa9622ca67ab0691a66dd63af49ac67a&acid=28511&data=JEvLJWFoiEK0SGvSDORmMPeY4haIf8e5NkDtDsq1DhhOQigr-v0HaPFFZaiLRfOrLPjPOjUkK-xt5S_M-SA43uu5Z3gl6uNLKTvYMajE6gxkfGA8ny85zTY-SSFUlbM0tdKtmJnpbSEFM5C7maGDfMZCDzA_T_T4a4Xos7lqB6jGL-3tTiK-YOjO7W-bf5UPHLVLVnJz6nI3lP7qCtLbz0fRDEy-XbH09qcf2NS1CV1lgOdyNCvnvlgmton1mzeVeUfjPpLsr75TStfxZbG6qf2qqb-zVxmTvVWItyKAa6hybOLa4plE-zXdo4VmPWZFFgG3wHSU-5tWsy4TPFmO_W4LRe6wtxO9z_819n4YeLomFUgMIxKy1YY8rOdGoESop82IXtiuS-2CfReO6OdUgw2G_LqhSCmiwfBmGzcq225vjFaBYu2KLHgb4bmTIMEpiejEAwMP3Q9i4txKqfYstdgHVjQWUH_k9ektVoX8oWdC8insOfTTxpbUZGXIFsakiZXLUZKsK1K8IWPeUJJXNW8jh-zim9K_fFbLyahM2p-M-a_f09bKDVhGajFzf-jsKXAv7s4vhsTPWNFo_-lbPdCfmCeJeR72k7n-z14mc08VD88jq1N9Nx4vlvOX_QfyBp2ppN1trHp3Udfr_C0Q8GBWqDn952Mkw2H4sKQKWTqaZ8D4uFj4euXA4a_3YkPBj6GtY41xAHdkCxODd_oJ0uwPPiewD1LcbYa_-A8TJi6r70q5t_N3cJ-sKMAvhf5tjWScF8K3JAuv1bm-q0L8YE-CaaUzI00otiwTVAy-Iaqnvq54KsgLskUgj9inf8GQcmIR9-0iRwCdNaaCDUqRUrpSNzFhzYf96fZcE7qjuv_zhpfNbJ1WeqNycBEl5DsYBrYitJeSaEvFR4mz6i4E2iffCLEb4DhVHGPkI1XRWL614qrSgE-UC8QOOvzskldhotpKnm26jUTvVMqqvqMTCSOA_HPdP1ER8aevtUSlM6DemYakuolgh_og471WkvKi82qQ2XqTk-hKXHn-s_90JLCBYs5Nu9kVyMep1yaWK_9H8Ho5jz6lQORicytfN9-3rLiYc3US1qaGsZzd7B2-2WShGpI61ArC0S7KXedmK4wGOuj_i8vLq3zMpwTRZe0bs-xedXJgzw-Bo8nxwxj3k8M7CkzrWlJfWeSd2N3xzU-ko3ziMNfGNQ87pJl11NTIYosUd7ok5n1xHPVWv_SK5jGAL4pfXrwODNXrkpb5deZjCVIbrvqfjfr69vWWlYZohC_JlRPE2WpHIkrnxcOYzug9iZpg1xO-0A6B3HXhiv1RotR4OBP9L_CtcW6HUB8-ZeFXW2Xax8VTxYLZrdqzEQu1IsxxPmI4aDfGd9Rpl0e5ncc2b5NTGM-bxAQ2-QVjeKzTvwQ3kvlx3g8FrW-QM2iHA-3kE0mmDrqkZBEugN373sjfzCClRndgGvY6iaarwkYtW8BBVLpMwHTLvMMiWYBAsENNqVrpNS6N0983Ka_RKCb00we0DbnM20XvkkaVlglxCbZsroVB6Zg2Gmz971wTpcx_Dd8B3a1T9kr9-28UZEnujr10OmW3isfxx-CLOUQzBGD5Q65XTrEWDMsxgx-WHlYyDnuVY1vpN_4IaY3ivMlYNGFtxyRiY6i0NDj_Ly05bPTw8K5MVKc1Kyr_cVxvOXGxu8ySizvSNt1B3BuzMQD3X4brFaaNh5IUja6_UndRu4oMhp4ui3KUUFjp1t1ZM9wLgKFUEp7MjFoA1NVHQ7m1Er6BzPK8qYG6KiZDBi8be3RKe_axl5VERhbw9g&uid=mid_ec00a4ecb4765eafdc0ae7b411bcfa5f&mguid=&ap=0.170715&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSnTucel9fMgwEcqYq7acgO-6l6NkrbX4baP5re3MGZE2U0gWF3baQ-OcE_64UrnXxw5oVKn8LI2FgiD0zo7qlwglxfuw)