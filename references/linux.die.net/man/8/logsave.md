---
title: "logsave(8): save output of command in logfile - Linux man page"
source: "https://linux.die.net/man/8/logsave"
---

# logsave(8) - Linux man page

## Name

logsave - save the output of a command in a logfile

## Synopsis

**logsave** [ **-asv** ] *logfile* cmd_prog [ ... ]

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[![](https://tpc.googlesyndication.com/daca_images/simgad/4719595567788508527)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CYLyI4e4DatuzHfyM_tMP-cfn0Q2flu6GhwGS5u3S7xSl1Y-XjQ4QASCHifUBYInrxYT0E6AB7LPywAHIAQKoAwHIA8kEqgThAU_QKTc_GSve4Wnjmtgy9OAz98l8i6SceeCx7M2-kyBOMP4CYcFB1l73YN5slP_oPGTR_d9odpfR5yxyyn3j4DutU39bCyjd3PeFs8vnryZN3ZcwnQQbwQrmA7ZB2epiTdD58xdKpWlmFEslsT90baX13h9cR8jmc95F8hLv3pRFMpXEqibcIwPHjLlicH5e5tsRr24Vy5SMtvmQ7Ca-WDvc_m4gC7g85QkJuUqCwVX1enkAqGu7ulBVPL2UhB5g12pzk9KK4UNuUXKImTY91gZARcgz3_DrHPisIzZd5x5cjcAEwreU-8cFiAXYref_VqAGAoAH_MuNvwKoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJCmnJ6otZQDsQlWqbjMGQa7mIAKAZgLAcgLAaIMPmIZChdjb20uYW1vbWVkaWEubXVzY2xlbWF0ZWoZChdjb20uYW1vbWVkaWEubWFkbXVzY2xlc3gBiAEBkAEBqg0CSlDIDQHqDRMIhbCgnqi1lAMVfIZ_BB354zna8A0CiA4J2BMN0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAACBj8UASCjE4NjI3Nzk2NDIYAbIYCRICqlMYAiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMIm6ignqi1lAMVfIZ_BB354znaEAEYASAAEgKfOfD_BwE&num=1&cid=CAQS6AEABaugfWqc59QEVIC77Bo0XGPx8l6LhDjKtwzdVwfWsyYb6AiQM625xypo2E5fSor9hQfExLHp_Envfnqn71JKPkAG1YtIcl8LxXcljmGRKR-CIPlIivKCtrHtjd2ubj4Ry_BilWJxB1zkFqrOBJaU28tt4W3rVcgBer7RDk1iLuyvGMttjkhFeCb6MmjM5ibnbQtyTdH_Yq6vKJsPLGpDOs9eYmHCw2MRuK_9K1CeRNxH0IxWc2SL49aoq2FQY-hYixx0wF-nzbhX1Hkc6TeCgjF-GtV5ziZPLNnTv13fve2V0vU0v39MGAE&sig=AOD64_38IYDxwOfjKzi32ozGS0-VgvC7RQ&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D191115893698%26utm_campaign%3D23353480920%26utm_content%3D799220720623%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martarts)_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23353480920%26gclid%3DEAIaIQobChMIm6ignqi1lAMVfIZ_BB354znaEAEYASAAEgKfOfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW8jWdGKQKTwbJ-Fo18NBwC6_yVBk3ixqFfZjTgEKWc8jb8AgT5vupSIiphWHUU4nWVIHMkS6Z1kxirBZZWrK8m4OQknYdIkgL9q7J2LmgXYniDthja_wGbXCnqoJtsyDwaRYlicxftcHGbgVBf0XE8Veae1Q6nsdU8UmHrnYw_RYo8zUinIPJGKN2nswjJBBXy5Y93-c7wW9ak-1ASyFplER5Pplz4mhk-I4PxN5obBiOP7a4fu-MKWiW0jFhnsiaw-C_rjlCDtRk3r5pJvhJ0eQCtg1zX4I32PSqTKMzfXTX-haJ06gnLlGY2pWbKIIsgbHkMK29jJRKmr6mZtZUj0FGGkaMFTk5leiapwJ2sOllRfbDJdhHtUxmApg9PohMTWcd2yXQ4fIdoB48pWOC45JdVrDTZaJ7AX5jUP_5pC8ElFcuMFba3aYwnZECeyWf5z9Aer8FsFs2Pyshqj4JnR9EL-JgsXo1wryTjtN-R3Z7HTWNK1HMJWsq3iDQq5tg6Ksu0jPiFzChJvNy7jps-lrbx2HtgKwR8ujYczGHz5s0pdcfmys_6Hva6oecO2ZWpy5meD2BJgJlT0CCKEQnywMbTLxErDzjclokXJetCtGeUklMIaBw-BmsOt3ztSDm24XFzmWCCCwaafzD_fTY9e6EwFETpf64UH0L9mETvxQi7vKXHP69dzNYD9EScLdtHSyCptlYmpm4iLnO9lr_0gC5m6AzVnNLAKKPwzTlq2fJqqpQy-0L4F9IvNQJSXV3_1I9RpVLKYORd64k8amH7UTw_8K557IMT_BstqejVED2Q_dqrtYAGcqdy-cbi566pnF8fC6Ab8SVmieFL0h0tA_8kircAIIrfbnvfK3Xuv-v2IpUV7a4n9caR7Dz08zEiiMQByVGX4FWpo9XL4yjLrJiZIQfH6yPgzArpbaKQDFB_h-30w9x2QMBCwgU-uWDMX_Cy9KyfYsszD87J1m3Nd0y7ibwwkzGSKJP37rIWCUY9Tw07hSLiFeTW8flIVu6MIn4iN0mbfaKz_DdmurMcfJSo4sE1ZumttdtzLiVmBWfKFffmPT8MNHNqnHniCTZkVpTM_Cy8JLGL97IrjiDwHtfF5KtUq_ymo7k0Py2f7IX9eqHdfuTFaNaOyu9vMkmxzVnfBz65I1T8R7dqAxMp3yqsssXFSNc0Q_caoC-pHZfLYEvEprE4gaLYGsPowMxNrmWkiC__-Dnr9hx03xFMS6gSTFMxJslO27jZRBVICq6WkU0hcyUTKRj8kESR9hzhFFlIFJfElSEKMSkOCWWIyq0p-9guf0nQE4OIta-xKLjzQjeRzlfi5rLQL6LkpzzakY9BDAtFnE1q7tSTMqG9i3djIrYF2ZeoLJMd7ZyKpRz44fglnv64Y_2qXgN0tX18Ei3bRepUs5E9AtVgYwa2aOuWyinN8N3aPNUflNdajXWZm95DNvdVqIhBOzI9t_MnkWkwCyc0RmDUJU4NUtM8AznAJvfP9596KBAzvBFkYTbxpUK7b60v5dwdDJThtfR0TO8FOpOcUDCZfVoOGmT9uB69g8qAr5VFCyfn-wQAK9xY4VO9yBVZHFjN__VzkOKUqJ5-v89Y2mNgaIsXMIbQlOCnR1A4VxvlUrBQ4hwy0Qz3Tawr4TSxzEVJYjPCwbDvbG5hNSeLe6Nl72mrAMPMQesDFkMWLLzuS1M8lKshfLpvPzvnZZKE_hYDA45YF0jriOmkph36tuTBZjUzt8pnSPcHGUtSrnBu66PzB8fY0wPGPcVwn5U_ad69Cj7uOhETuwhfz0Wgcfio_vm6jb_cEsMpBuOdvAiUB76_z4eVzk-o7sK3hUGSEqNNaVZMTL5KqmpVtTmQBGRRdGAGmWFb_bLTHUFxnDMt1DmBz2w2TPB0Da6MKbZzFzqopZhuG359unREDbfvDwCSY7wYjuQLl4crjTRuVUyQqACd54WKGX03vhbYlTZzu1Rf3n7u5kfj1Vkh1aWArK8pqB16cixR72ffF8aCgPI-pp-ItjiotIcqj1ovxQvqzpBAIFjuhNggvmWHJy2KGHYwIcPcraeq_7-rZtNnP_x6gHnTH3UX4IFDH4UUoiNDO6oB86-nyWqmZRUVdERTVaprzuj7FTXy7vrOJ9KjOS2HtYgRwked2rRlb2Sf_t9nwxQhMoqM9lk_-IFSSNGIZwf4-xFO96okGa_GoxeVqYRCTv5jZWSs_v_rx7RlleGr1th5jpzVF49gIyJsQ5BRgeRXD1YMwAZJnMS5Suy-k8IBmGhpIOjN4jn8ZKQ3X-wZ9GXPKxv5vvTYG24Blgu8uOdgs6TZI0abfrXRh50Wgo4J4P_8T7D8lJIDu5ekBhDtlRKis_tUmFJ659nWJGkojZniva9iJ1WSFyA8sp89AX6ZXvXL2e1WMLqNPyeW3OXoDqvE4enWXUdIdZ5ufX00OrJSVaRxV254FiPc8KsGgG4FVlXEz42uT30i0kR3_vjG2Wu9X7e02TekCiFznUJ1H5xHQbghYmVw--P_dGk7b9XHaLFm9GsEgmyVaYo6Jg&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ3yxOo3Bt1u663S_vcLH5tfG2C2g4N7U2HYtDatI55eCZgTwmiwxETl1129zr31YnijOvhrGVfGPTCBRJglTFdak9qww) The **logsave** program will execute *cmd_prog* with the specified **argument** (s), and save a copy of its output to *logfile* . If the containing directory for *logfile* does not exist, **logsave** will accumulate the output in memory until it can be written out. A copy of the output will also be written to standard output.

If *cmd_prog* is a single hyphen ('-'), then instead of executing a program, **logsave** will take its input from standard input and save it in *logfile*

**logsave** is useful for saving the output of initial boot scripts until the /var partition is mounted, so the output can be written to /var/log.

## Options

**-a**
: This option will cause the output to be appended to *logfile* , instead of replacing its current contents.

**-s**
: This option will cause **logsave** to skip writing to the log file text which is bracketed with a control-A (ASCII 001 or Start of Header) and control-B (ASCII 002 or Start of Text). This allows progress bar information to be visible to the user on the console, while not being written to the log file.

**-v**
: This option will make **logsave** to be more verbose in its output to the user.

## Author

Theodore Ts'o ([tytso@mit.edu](mailto:tytso@mit.edu))

## See Also

***[fsck](https://linux.die.net/man/8/fsck)** (8)*