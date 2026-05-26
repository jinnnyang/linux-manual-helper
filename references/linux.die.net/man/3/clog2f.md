---
title: "clog2f(3): base-2 logarithm of complex number - Linux man page"
source: "https://linux.die.net/man/3/clog2f"
---

# clog2f(3) - Linux man page

## Name

clog2, clog2f, clog2l - base-2 logarithm of a complex number

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double complex clog2(double complex** *z* **);**  
**float complex clog2f(float complex** *z* **);**  
**long double complex clog2l(long double complex** *z* **);**

## Description

The call ***clog2** (z)* is equivalent to ***clog** (z)/* **log** (2).

The other functions perform the same task for *float* and *long double* .

Note that *z* close to zero will cause an overflow.

## Conforming to

These function names are reserved for future use in C99.

## Availability

Not yet in glibc, as at version 2.8.

## See Also

***[cabs](https://linux.die.net/man/3/cabs)** (3)* , ***[cexp](https://linux.die.net/man/3/cexp)** (3)* , ***[clog](https://linux.die.net/man/3/clog)** (3)* , ***[clog10](https://linux.die.net/man/3/clog10)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)* [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVEiUlAnXfyaSlvvb_IsJ5WcSvLgLIPeSWtyMSDyfMszmBd_XsGw_edccKeCSaXAuBk1DBFq05aOhKvX9UbtZ0hDp4ReyHFQTNmiHpjSPZUC00ITELjRD7K2Q14apMv8wmWbhbgrm_zXdjscXNv4ac39fM57tEylHqbQBslWd2kv8K6WkWqhs1OOmWUUCY_wJe4XzDxGpEl_l90DEVWCschk22o1Bvx7Wj6XQrc8YR9bcgjVsm6nr20F_Pbi6OekcRajBkdH31IjMgBIjp0O7xfz_6LF90C1GiV6zWUqarITbLSpHwe8eqmBprOVy2lj3nV6TSEzoUdpsGH3FS3NWp2zRKWwNIQORr0oHJ1WhAaiY_hX0AwCADjZ5kNSSwgx9uFnv_nTyIg5ZRsCyZLp_Wwd9h4Ym7uFQ77vC1Ne0BsGGlaWu6kg69qMGg6WdIMBFH9mhZaEz_Q0mSYAYy1FhTVzMsNo9WcKsPzLDHbggyIvnB6dTNXHHc0z7JDjl1iFlKe1Ak_MIxTumEUE26zeWktJ-kkwBUeGIJzBEm4eNx1grRFVZ8OnWK7jtbJfIdhTAx-_AIMsuF8KfhfNAXnXRVLu6FH3TwLonF-BY2RrNF4reLsYLTr4SVU4FgiCRcG2yCYoSKfFxa_qItgdyDZvOeEQVSLsFwhpbu5F7MW-MlVrGhHcARC5dLouwu_4Ej-cBg7nAZ3AQjb5DC58D83y9Rzjo6jeIrXWNqISDgskoE7ZNZ-oUtOKLJ1WeBkyC7ek6oqdBVptljLmuLPmCgWkBGTYYLjuorAwQsJd1yHS5zZyPsYDXb_8bWBStlM5jFnX0yrpT7WzLPHgURNofWHj6GOJC26em9IsouxHTV4wrIGPejdudFXcw8xMfTF-NXTbijVZnbN8ikA73_NnOlQuxxHf0sQR62uxnA5yw_JrIYeeaPh3Op0bkOsRzXdW17S1WQoX1O7mE1R7uvFZuW-zUnrjr97xa7DYhsltu7jyE0yf5IwGRoRUkKKNIk6pIOHbTswvr1jY_lYU2ssA2s5lTUzIEPRVCbnRPjPYXKoPFHh0C577DAW4j9FTXFffXcV7Twdsg8tzvCIaY80yqD7b6s-MYaTZ6VKEv20FgghnjBr1PwxbYxUjyvUkbuIVxNkMjccmxCsxZzccQsMHMNK5cg-Pmo_YhNGnAHe6eukuS1SNjwJKmL7HLkb8TC518CoI44EwXgOSASpAdZVWH-_icSyRD8naFH-_gytuTY7_3I3qPGBEpe4SYg2t7EACQNGQSFXWDKCntcaXFC8YMtRmOAfA7H2gOZHE56CRtxTq4ZBii81Gy-Px7-IV93WiZnR7961InlGBxMM3Q6cdrzCX1mHsjC6vd_FNWIa8OFlRsEWzAw3oyFpwAbcsVxuNIFtNqAR4ou0gINF5f_SA1vz_UMxDdGyG4Bq_raCwfhZGYoEem6sszenC9Ol65qG-jtzMBcbAIqDHBEEb6yXO7RJ4mUZIR36dIp1jM8SMAAwmJM6aHGfXkKhb2IKBLEulT0ZNpJvCOsnSKi2sl8JFpQXbK57RNiQ0FiOEOLWrLJ1ciHsuIx1kNYg0uWO5ciTExAijryeV6Ww237V6j04wShHul7nUDk3J_FQDAQMFn2mHqvzrZi3BCCHvSkYObUM6B9KAchh4y-ReOI4DUtcP4ihWy_LuWYGXj92rvIM5z1EN6lO247F3S9klg4JGQU1tnzKwsE32kUzUI8kwn9ufGxUeKZM3bDB9zo_0dvcM2ZIvBviVP_u21KFy8UnZr08PrDIgLatzGbQr3vmuMCGvhcJZ2Ppbuyk_u2U8vGsM2NHNkZKJZdyLvyVOEdyEcnHO5IGEsPe-cA-hTfqDCy8OjAHaqG91y8e5JiIrNunU-ffZ9nuzuDUr_cGZIQeSytZCzXmK-ai_tgD9JDnAFvUE8mRTETY0XrrD6lTLO9qHUIJ35qsWSyj_xTFNfcR3eUoGnCfn7u-n_8yXS6yG12Dwq21WERIiBVjlNJlUf72Z1FTirfVcz1pcJcvoFVyLGB3KQ75LKjuEu9RuCZrksbybssSiSlNZJB_0YBfUAKVA5CWi8yCckQDLn_ma8S6xXKTMbkL6jpQay2QXNifhXR6wlmp4WgoULwb6xRgb84JHWenX8haduXvgbTVsisJDm0X9BwfLc70Eef0WoT5J3vzJi4UizI555P1boenfpYagHf4CwqT5Sua1zg7ddn-fxYbK0toF-zSMgCu5ZyoMSIWfO_dPwtrStQfcxR4aKdZ_uxq3bE1c6tSd6kq8Dqg5_MEB2XuJc0k_Phjgfeb478mVnc92Ym_f7u6MXH6ACJvn8v6tNG9WGLHIqQUyThEa2kjJeMN3IQVMNnNYNmjzIcKn6riBOH1VGngMdaP53huIRlfrZj9Kvw__ebY7lyQh5cfFzvjtldObbVn0Qn_ZZeQ2zZnt9fnYwwmrOrfazljq5MIz7UgbnCzFZEeYDgMS2rJmfaqF62XEKWd1NCBmu2Q&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRzDZU98eLDiwaISzV2VDsxWeUteZ_Vcup4utwgKAV12kj997qi5aMpYF_LkETenp462YiAIJIt10U4xs26pbmQoQHwKA)