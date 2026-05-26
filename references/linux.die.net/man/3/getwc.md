---
title: "getwc(3): read wide char from FILE stream - Linux man page"
source: "https://linux.die.net/man/3/getwc"
---

# getwc(3) - Linux man page

## Name

fgetwc, getwc - read a wide character from a FILE stream

## Synopsis

```
#include <stdio.h>
#include <wchar.h>
wint_t fgetwc(FILE *stream);wint_t getwc(FILE *stream);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy)[![Draper Average Guard Costs for a 1500 SqFt Home](https://imagesnep.admaster.cc/ML/1dea8a67f728ce0b3b478714106ded5e__scv1__622x368.webp)### Draper Average Guard Costs for a 1500 SqFt HomeHomeBuddy](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=6c84f59019ffb1f017cccd131fbd0e26&acid=21238&data=XKpCYjBzssAVBJ3mujyoTRyALgkanXszgParsQ-NcJypudTqMtc_ln0l6JB4UDKSnhPLG14VNSE3QcQBrYRigHQQLvvYT7wReSKUVU5sUD1ntkEa98WJfCvJDkAVXDWA-v2l01h5yoVrfz9DZhXHTsiQiFx8sIEgTW3rSbwXvmOXVyvoTzjx2ENyNy6XRffzj3dztGBsF51JZH83W32nQ4GPn28uT1_cwORR_K6Wecf8EgCMVGvaVPsIQ4VCYDyFTLo5UWTQw-he164tjPzBWCtLqdm1HNM17Bl0bODJveFTaw5Ne8VQbzf9KBNwnfy8vURjHJ9EdEGloXNtIalHn7AZUJ0mMpbENFoubydXTcfMbCcWCIUAsDdB9gKsWWB-LRRcIfTEcFLMQu7ta2jSHYPV_J-SqQPEOlO1oQw4CwiLRSHQwGY44PifLoAa3jF-118xOXWbK_Yxck25bZuY9MzMEvPnnrig0RuxVJY2CtICzd9xubio0uzdIZkugsj7rTQ0ONYMRouDRTUNFn5UbQmjms0cwg32sxW1S6Eo-eeSUNimdbAII-bX3tdpfqxoeLY3b5diC8b-JTE2qclJURUcpJi0ERWQmxw_aQDjvBhHeBmVFhT5Liql1vFMHYRkK-3vSnMzh4uJVRE17S-YdoMByXx66vq8haGl_u6MZC193PjMHETclzwuLR9RQmLK-ZQBI7LXlZLARb2xfubzTERsXO8a-BfW_gfeW7HXGbF0Yat1r3Ia-HgImg3p4y35Lo3QzOeHsh7xzajAjlgkmotMyQkcp3yHsfrfH6Fa1qnskWGavulOsOfUX0czuRzev6qLFGHZbtzeNg7-qS98QIQd6cxyInG7COO1T95M99jAqRq-rRf9fSknRvrVut7684qFE4AQ8gEGGweSXtcaX857L2Q-ez6vMAKeNWFCZZl_nG_IUJ2x1j_8nLFd6YMrXh5RaoEDGW-z6okH4BUNcA2Rlxh3ghmycNO9-rPNm8vUWeUAB6oRbohF7YQu-_HwWUiiFVvFQUTp-XVo7v1HnFPN6KKTN1vcVlbniVF3NACLKWrum_2S-veIZGm_ESdS36L_pJ0tS3Guh0QYcNybCKVc6_EZJSB_GYbuBRXB6Yt74ZGM-sxql30BbIWmv8C_1KHPOqGVEcZVFJ7yXXlo7DCGHY2sOVhteEOCihxIpZ8Jato69IGO0Pu7TKL7Yh0DIldZuRBGAvBRds173OJvRQ5hI5b0oEZ0H4PiIBIfyykoEj45lWlaGZsojVXuLBJ0zYr93IwKm-JjNox4Cgt8rEMVy6zPZH7sbfpib6aDHbCem_9W5utg372RBANCoIx5H08oLNs-3S0-5dvzbw-ULh6cy9vShTHDmVNpLQ-gq2kL1BNcS3Hc2rbd0DCXGfpbjNegsWnPaZLNTS_ScZHKKioJdp-Erg3uvoWzRvKZTvMYEJ61HnyM0iaJP221TTSWpEDEmGDblJCP3WCgb2TttzAEOzcRAOZ16NmmEy4jpNIveJ0BlTw6cuWhd_gw-uu7PGNLaGJFsA2ezXIYl8ggHKmB71Sxx4xK1qXXjD35x92X3sGVoWAoWuL0QAkwG2aen99IWcEAab421794wRj2CVuLEG3it43GZhL8yWjoiBKh1LMIeObH64MQfOAe2tMD2QXqVcFrs4AkDmhbu9GC-0du1AGM9vwWjR22aHQga6_or9x0moIpdydN6rl6rgEnj0vShaE54GFhnymlKOqAxOhZMaBMGnMMNC0ya5bGTqEmQqY522qNw33i3pjn7dPyJGNIeWAEDG6X_R-LKQEzjPjFMngSgz7VC9nAhF8ae0UurfIeOKJflaG8-oWO3ELilTT8ISGnpgnlhqSDHwZusHoQ3uw-XmOqsI4V9S0AjAPwBMcKvPSrDyl4mEs9EWbZpLwGW9LWfrnwANWA2D5iaXaWxHU52kvqWagjuYDlW--51A_1K4KwWJtHRPgS5RX4_7pVhkFIbLa-6OJAP8yjpqWMqYFJkzlQCyOPO_ALTRpKBHNjDzjvRtvRJff_7RqFcfMXYKXF5GDACdf4CruDcjFyEnSzfDjusMU-uUlT3gib9SbhCOBe3HiLV59a6EP2&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.030594&tid=82&gprice=hx6IPFIAGH12hB54taQcSQEg0F2s03VfhRpY308kL_Q&campaignid=5079861&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCWF9n2n4CarPLMpS4odAP4PvNoAaltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgT3AU_QuWJj_X9me0W6KfN4i0Rox8gJSMiMSh8YxQA0707JYb_Q0Ud9LOVL3V6RiigOjp0Pp6VCnB0vwzTMyN_J9EhkY8rCczgD7WqqqVlNZkQKgycs-61e1rXBiDZmXxJGaAjzHYW7klLQ92yleRMq1LwQhPutVbSHLBJFNXte95ii7SeMFQCwz7nfePLvvZKnE93l6ZKUlrRk1GSujn18Xrl39aM7RHQ-_UaMjSKAIbXbve1ECMNlC-C4h00DYy5n8zMWq2JzNzhWbEzcf18al79e5g3e2aAhB0RgoPN1cjzTZSKozmEtnI5FDYat4NegDvtPXzC4CBKABvDErpqHrO3tQ6AGIagHk9ixAqgHlNixAqgHldixAqgHpr4bqAeW2BuoB6qbsQKoB_-esQKoB9-fsQKoB62-sQKoB7_TsQLYBwDSCC4IgGEQATIIioKAgICAgAg6D4BAgMCAgICAqIACqIOQEEi9_cE6WLCMmqHJspQD-gsCCAGADAGqDQJVU-oNEwjSpZqhybKUAxUUXAgEHeB9E2SIDgnQFQGAFwGyFxAYDCoKMTg2Mjc3OTY0MlABqhgXCSlcj8IFcNdAEgoxODYyNzc5NjQyGAE%26num%3D1%26sig%3DAOD64_2IlvD83xk_Hr9nIi89t3gTc6uiDg%26client%3Dca-pub-5823754184406795%26adurl%3D)![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=6c84f59019ffb1f017cccd131fbd0e26&acid=21238&data=PyMJ2bGDdK45_oarLz-ZHQmn82Y8mqsuPKjA-30rLqtHteWhTz12uOeECWN5jcHpiPXI6fksrG5p2DwTzn8dT57OtwSM5jTJpX7tbT2LvndsEid1Uh4VQg1BIlCwLzykZSP5NlWWaixTXXV8DVAL2niIjxSABQS7UCgtHCEorhueudyYxhlJiqef-bzJu9ScZpNYwYENnY3mDd1dZ836vWJO0X-SB58qnHsIGSjhXHkFq1cuecfXAqVv3od07aABLAktfTWL8SxSFR5A7oEntbhvCmuGA712pBbDahpqECmVNhOc5w-owK4Qh_zI31jfBbAQxIJQb0GP0dY6MaF15Vvsn_0lKKYmHZUR_VopySh-G5OTkipBTDXSxy0uoPLSBgLt2ir6Nl5QTufrdaKZnAZiKocQwtz-1IEBG-YsrEU-XWY3TT83P6WLwcbtIjUsNttSXdoHM-K58d9MS6jZVKK3ABPdFyCRTc4dPkcDgWI9uuza-nkGPJRt0u3xZZke69BDwG09QjL2zdNQF6fHsAZ9TnYEG3r64nALFJJCpVet2tygkrcwg5RWSD47m9b-KYiN8CpDr-jaQI5kDatgK0YdPQ-9Fy-4PVcFWuQbexsQIkjdOqBuJQV16X44ZEQNSXenDcDknvQgh_NNjzADqI3nnIh2mAw9uZn3JeeJeowLYy7NgLN0GfPKiEYFRpu7FfPVnHqubG_rBklPn80v0A3LlXOuGhqFICzyOsaWwJkjQI9DY7b2CZmB3gDan-QkSTYNJpmeAJnqyNt2ySGxJQbFE-1ept3Kqq5dWJTfrMbMyDx3iWGkRlgvALtjkmNYAjfkl4Hbrqw3kx7dSmpCcrU_NQ92F2xniRd7Vw-iLDeTJtp_68FZQvePkVNvSy1siPn80s5ncco65fii-vmdT-MPXR3q0GrWEbD6i0y73JrN0zvGvep3P6DM399iZ0LB48jNk0SLz4YK6O4I95gvp6Ld2vZQUzyGQQkmpAYVFn8jNQK9UG01KXplFw0laRdMcBKiIaluSZZocKQh20LDznCq0W89gL0AbKkqgXpeNV4RwR_TMfa47f07PeHVURCLyBfUmSw-UpW62YXtADfYWYwQ_ak5iL5uxOPUDGwDYjrNAWSgOY2sy_uUQQ6ML6WWIzKzrImn-69KB6rKOlEf_qmjqYCtu3sDYd3D9A4UqS9tFDamah9Im83k4JnF4T85LJ6ReiQTAMEvDcbHfU6p63vO2WLIhEnJIb6NWVAPjMhR3Yd3NsznSdW0Z0uM5btQ0yx_AS_7cDF8f0_zSH1fjbdW5szUjqwN-5JYXPytibgjUfIUT0PbXVO3TmPzJPuvYlKFYvgopmcp-45rdBMhoGhB6pYPajZjml5DJITHxHj5xDp2IbNzsOZIYFdtjy8JQ-f9spx6AMwrH9P-s4g2QQxZu8XtCsZmTY5aLVdXPy6NfXYt2ZKFKC4bghzEQxp8bZtF9UCpcB7TneXsA1SNG89Bf2H3CmPMhOqzd_Jwx_j43CKsObJ3ADBx3WBBgrRJxuqBAq6mCFK7vK8vf2ghAaa5XwmJyY6Lj9zu2PhRu7mbR5CCQyETtuxSz7G_gq1im4VWSk66Hyq9Mt3zIlXoLtGux15zAEnnM9xpoDi7Fysh_MLeriWUP4bV8VdnoBAP5haSh-QbeLjtvBotshSvJs8FaNka_ZUI_yxHnyUs1sV82oLPaADLyL_3w18VVpYIsfhrbLNU2Q-HTyn6FTx9qw&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.030594&tid=82&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS-mQVHtapcM6XYJzdtU38pkKDuHYLeDiVnn4Dpcc4E8DBAOiqx7PtVq-ptNktWdOkSgc2wB0n0v9aSCskTtEakEOUwRQ) The **fgetwc** () function is the wide-character equivalent of the ***[fgetc](https://linux.die.net/man/3/fgetc)** (3)* function. It reads a wide character from *stream* and returns it. If the end of stream is reached, or if *ferror(stream)* becomes true, it returns **WEOF** . If a wide-character conversion error occurs, it sets *errno* to **EILSEQ** and returns **WEOF** .

The **getwc** () function or macro functions identically to **fgetwc** (). It may be implemented as a macro, and may evaluate its argument more than once. There is no reason ever to use it.

For nonlocking counterparts, see ***[unlocked_stdio](https://linux.die.net/man/3/unlocked_stdio)** (3)* .

## Return Value

The **fgetwc** () function returns the next wide-character from the stream, or **WEOF** .

## Errors

Apart from the usual ones, there is

**EILSEQ**
: The data obtained from the input stream does not form a valid character.

## Conforming to

C99, POSIX.1-2001.

## Notes

The behavior of **fgetwc** () depends on the **LC_CTYPE** category of the current locale.

In the absence of additional information passed to the ***[fopen](https://linux.die.net/man/3/fopen)** (3)* call, it is reasonable to expect that **fgetwc** () will actually read a multibyte sequence from the stream and then convert it to a wide character.

## See Also

***[fgetws](https://linux.die.net/man/3/fgetws)** (3)* , ***[fputwc](https://linux.die.net/man/3/fputwc)** (3)* , ***[ungetwc](https://linux.die.net/man/3/ungetwc)** (3)* , ***[unlocked_stdio](https://linux.die.net/man/3/unlocked_stdio)** (3)*