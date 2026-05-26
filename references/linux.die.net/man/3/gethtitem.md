---
title: "gethtitem(3): searches item in hash table - Linux man page"
source: "https://linux.die.net/man/3/gethtitem"
---

# gethtitem(3) - Linux man page

## Name

gethtitem - searches an item in a hash table

## Synopsys

```
#include "mut.h"
int gethtitem(table, key)
ht ∗table;
void ∗key;
```

## Parameters

*table*

Hash table pointer

*key*

Key used by the hash coding function

## Description

**gethtitem()** searches an item in the hash table pointed to by *table* .

## Return Value

If the key *key* exists, the associated value is returned, if it doesn't, the function returns **EMPTYHT** .

## Example

```
#include <stdio.h>
#include "mut.h"
 check (p)
losig_list *p;
{
char *amatla;
losig_list *ptsig;
locon_list *ptcon;
ht *h;
```

**for (i = 0, ptsig = p->LOSIG; ptsig; i++, ptsig = ptsig->NEXT);**

**h = **addht** (i);**

**/* two connectors can't have the same name! */**

**for (ptcon = p->LOCON; ptcon; ptcon = ptcon->NEXT)**

**addhtitem(h, ptcon->NAME, 0);**

**for (ptsig = p->LOSIG; ptsig; ptsig = ptsig->NEXT) {**

**if (ptsig->TYPE == INTERNAL) {**

**amatla = getsigname(ptsig);**

**/* this is nicely done with sethtitem! */**

**if (gethtitem(h, amatla) == EMPTYHT) {**

**printf("N %s;\n", amatla);**

**addhtitem(h, amatla, 0);**

**}**

**}**

**}**

**delht();**

**}**

## See Also

**mbk** (1), **[addht](https://linux.die.net/man/3/addht)** (3), **[delht](https://linux.die.net/man/3/delht)** (3), **[addhtitem](https://linux.die.net/man/3/addhtitem)** (3), **[delhtitem](https://linux.die.net/man/3/delhtitem)** (3), **[viewht](https://linux.die.net/man/3/viewht)** (3).

## Referenced By

**[sethtitem](https://linux.die.net/man/3/sethtitem)** (3) '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=c4609ffdfdaa7389d73013683d19bb80&acid=35131&data=-qQszfracF0c8IrKbjNF21pA2-lfjxb7AXCQIpnvXn7aIS2hx61-zOwCYwvc2WVGK8deQ_0OA17mpqBaK8Dq7d78X_ZE_Dhbj4ITcodN4UB_KeeQK-JyNxgW1FB211hpwHae5-s56ERV8anyS4jDaPvMiiKVxfteZ_loNvOkphgIoQkIvzEtoAQ0OJKxxIZ0XNSkxKjbiPhw4biC5I27kY621pZIih3rnv0_KLSd91h6hT1EM6ZRIl9gsa9KqJI2cEOBrWS7F6sYRvuODz5iOk8KdBOz4Q1JRJHv7IBKc9sH2LnL0KhhyA4LHmUdx-6YYHryxjq5jwbiyKw-ome_KiRPP4hOtzqt8Ni12psLxm4lODPgjigohjdmxXHPSwHAigFBe9TRZVdPMBitgsKnK1ch5l7zjX9jDwQpOnKgiODJ9DAyjWUTQ6bPbGbIF_hnuMhX7kIKBpbMgTvPofuSwN6zFLlD88kODvlZEqSUlEgXlfhZ3QqSuh1SyvwvcJG5i1Db3hGuk-BJrW389lGtM2nlgRGCOgyQ7NlCpgyuRNMROOFB6PtDngj-NBLaGjobtVWqpHOfV0gLhjy3lLB-Z_bj75JU1TfndRQCguYNkPVz3VTFBiH1vdKPcppct_Lo4mQX0lcTY9Ae8MScf7ahmI55pEgFEr1mGls2JXgfLROoRNHJN1Z-mQZzC2NdWA8-jzgcQwGRpWaowkVkZ0fTCVVM6mbGxA4KWqcnpInz7u3e4nmyuG5cMui7s67OrSuREqvfbMh1hkwIcaT8wUIRQnR_ONFXTLkAOlE_6Q8GSHzZRR2bMwz0Un6U8M3etmiRWd5PZxqJ0ZvlaIXmG8T4z6OqiqnOiNPeIEklP8cvEBJ5iigmPIz-Ed6im2WwDTnTqVINSo3MyHEpmN5CAihmUzyHmBCDAEMvYclvlD7oG5xO7Zv0gQoNVT_d5A_3mRm6FXV6vuMWlMamrMttsV8zdX82kpe-pKTo-ryGy7fUzWv_dxOQ5v1Byub5ICma92z2-30GjU_tZoO5oXP-FfV55qY2pMt-V_Sc_PiLohxCJy8hIWuFyJvaEmCauSM9qH2g57bSbFKTa0zSCzJnNDfC3iGbzVedeW4v8nTf2FmdwQrOKLFzbL7y-NQWlItnkK3iKQWYs69rUWS89BoT2TDQ8dbywH1fpPNRuFs8BCpyrWxPMqZcEvtpOpvFMR-psR4l8L_Ck7KVVS7xqJlI4M3J_813-UPEjHUJRjP49zNn4HfL8LKy39xb0T89avR3HqP9OqtlrRUcs6vmILQX-gcaL2XWR5UdvcR226bzcKvVKsMpjsU-rfPfRdVl2GlbLERF9sG36WARnWyckMi_x0Z-LLt46IWuSBNuBahjcPCjKuVMMtHgSSUSZpSZbz3g6dLMw_eUOa0NNGOHOKp-5kyoZb31GzJrcJSLzbk1eyiUcit-Kun2GiKKDPF0KU4kBWqeYrkrf47q4OIxiQpxaXcfWyB8br5P1q1M1yMMS3FcC7B81gnC3alggb4waympPa6j7vi_QZox44fFCa02JIgy61jzK8YVBh53Fb-pXwuZYZBwc4rBOl607wqDbSpKXn9L3L3mzciZ2o-UE8WAMH49zXaDUjHjP8S2l0p17kBIxaOF67L7zDehQj9d8229tjOE1nYgIvQR4TUFQzYyMqgRvNpdJI7bKTznw5FP55Mdbt1FHkyD4zeTzF5tpeUQ9vDwPa5tH2Ocat6G7WZlQJ2zhtqgz6CdX-GOWoPhS4o27GEBgdNsT3_ZluykPMLs7eDXScC3b3ipeKqBW9Lp2AMxaxVMqx7NmeHc90wX7Z05LbrrpvIPH2QCj1xIc6TQ_PbrXSpKivTNrO7HB1vOAIU0Te6lL76TE1XO66L4kC9QGo1qHCKM2ndTqudhvRlOB43CBy2J8BuRhAbrUNDWVmugIEoBORJSxO4LUZrIhNdhbQsGjcztw9wdCsa3n3WNXrZUhF8l2RXwJq5w-ZeI1Hw-h-CGOM_HjQYwt-WSBPA-mSMBhFZOiZj-6gYuUnw6t3KBM0cysIYzTdfNLzqSS9dWyvlr-Fslumlu5hJGCEp7fW6G2g_jPxpQf0hmK8idZbJa9dQJMBX6a10R30u1WNm1G7MV80pdzsMpDd1KJ7cVafbTf2y73VmNsMfUUd4dnKmrGYUqYEAWh3Sa9mozyyQSaxkDknKP3dnhkISEvWTalXF_FmOjBJv34yvXAHKoWYVP4WwN-2z8V42avF_NYI6rGw&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.025866&tid=102&gprice=1WoyEbAWKYn5iLUMdQKbv0U7qnlZtXPLCbr3PwzDAWs&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCt_xKR3wCatvtMunukPIPsMfkiQWltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSFAk_QcoQQgFpIwffn2n5AMK79C7lei1K9OPCc0XMRU-S-HE68t26ODi7Zf9XVulKzNC4oZM8z5xO8ZHAIHFhhsgbdynlH76svhhEBIRebG7qkIwYJdukW_kcIw1-Cea16gX83fTEFgMc1aJq89LuRsLSeStZVgk1r7a8R0W_ZTyS48jJAc1i5oGwo22kmfnxByPPFiCNGQAEH-mTgD1IhqXM9tcMnuC98vQF4PpCoZVh-x85nh4HSp091s5p6HXKdrl4r_KJOSyTjZHdHOq17An1aRqkn9uzdnzg5UCkIoDjLhME_b8jQL8DFE2rYJh2fx2P1KQawOBftNKgIRlmVCqRjaxaFiYAG1OqakpDN7ZndAaAGIagHk9ixAqgHlNixAqgHldixAqgHpr4bqAeW2BuoB6qbsQKoB_-esQKoB9-fsQKoB62-sQKoB7_TsQLYBwDSCC4IgGEQATIIioKAgICAgAg6D4BAgMCAgICAqIACqIOQEEi9_cE6WKOQ_ObGspQD-gsCCAGADAGqDQJVU-oNEwjKsfzmxrKUAxVpN0QIHbAjOVGIDgnQFQGAFwGyFxAYDCoKOTI0NjQ0NTY0NFABqhgXCc3MzMwEiNNAEgo5MjQ2NDQ1NjQ0GAE%26num%3D1%26sig%3DAOD64_1yYX_zv92zO5tX9wCoOkdz6aBJ0g%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=c4609ffdfdaa7389d73013683d19bb80&acid=35131&data=bZkIaOlOKng_x55BioVMoDUlMUPPU1S4W5ivKnGqDFpZ1KrbjIMsZSH3g6FntUBBDk3B1Z7GjAr6ShF9sFNjXM8bjNqKWsQNbe14apEZf2uKcuDfKrPT1OD6a9hLISpr8GJnz5aV0Aatah1RofNrKCMbCiJ_Cir9M5vXV4lMTSPPFpHpZ1zI_NLnaXKkDhl7TDSoe_H2-FCwUPOcZg0AHCdVQ7q8xGoZU94_XjtutEFqWJbIjE-Jf4j0QnSbhyyRwA0PI9kFgTBI1LAAdkJO3MwOqgawBevCG0kR3XVkWbiDKVMS1fqXAIuPE6R7jiX1UCK0SqiNJnNbEwh4xb3A0-Az1906VwNpR8bG6m5zOD5wtXyszLxwx6qHMsJTfBCjo1cpIaU5pIiu5v_a-kFRWmIGAK3Ua6Cxifaz7ouLQYpXx0a4n3tdkcJj1suu64am56ZeecSk8HEcbL7DMnGmTCuvm6Y7stLGxMh3IrbJwpBEnJrVfFjwtU6HiPqLLSz_GZfpgRWLXIxu1CjGNWJR0AGqP6HnEaqgDNFCknh7CjesVxtENWSq5ye9vG7iOlpO4YuoSxdZYwr1dJoh8t6DLTDbBJFjGAOjFrqdYitVB6NLd0VeLt2oD2NMEwrWC29kZrbfXQbL5atyXhE1N5_uXUWYqwYOO05HMHq3YeNjqw27RxAsImIpb521kVaekrI4eVUmwH-InUI6TT49ByNTFfUGVXGnQbdHoTi5pBs49v0PQCQx-mWlw8MHPW6CD5awmzO8FHi9rmpX7TMtiwsJC6ZyuCEH4QR_BDlGlTUojwrstIVv0EyJ54Dn90FI6hCAH6WF2Q0mjZrd-vhCJmWOouMJdJ30YWaPP0VfdXdNy9p1uJ406VWgxyqva69Sz6_lSJsW0QXI6L8yk-IHzb1OT4yIeM6CzROXCkO1gL14pMT1jiOGr4tjGQQMDnTMuhFjqybihun2BFlOMEin0Ewl4qeIUD5DARGyYbh4zf98sR8L1pQ1Mox8PhOhsZCOPcuVnGJss9cWU9Fh0YCPehxlys7WrWb_qAjzCy0zeT_UR7r6kzmQbnffNkYB09IivHaZeva_vq_JDL8Tnn4WUGe700r-Cf1quL82CyQ9nSRZiJXw6YepSzQ3EJqN0c6lMrY0ngl_oUArivToJaJGPR5Y6-8TqEpoE1orNUQEMD8uw8e58k-2oQirqtkLEqw52siS-VpvVuTJie3zGmQPdNY0Mwc8IKj4ELKY_eIisqV09-oDaFleScdrzsFppy6t1LfLtljUnNQXF6yguvSAJBIiz4bVFF5VpA4NFoY5FJIO8guy7yR_PnZUr1nF-SrWd4YDDqhK3IR0KyL5_N2_XBaIQHhJIsT6wIQQS12oUivRt72zKEViWNcMC6_htXbzCz-D3PEt1xiW6WbyrvVU5GIctCtj_KDdQHHaQWTbf9U3LkjUu8_NEdFomy-otikIdt1KdJPyn7NC8ltboGBAFSeJfW0DyuqVJ3mnt2JyDya6Kws2K05bQnz9gb4Fco26BWclflhAOYxHbVRUlmoSxx7xGjb_lUsWuim1jWufeMMqDIHVy4yE3teMjj1cM7S0o5UQlB9UzQ1VPGmwJmLJgSaraiwwfo2GX_qvjj--FA9YuEoDMa2RPueJcnJKaKv9E1SmG5Jk42pfWGHp7aUHvuYkA9Krvske8YFE4E1Fo3XY4Uq2CJIiq94voJ9Iw2y-I6NFmQwATQsYeSNMro4GkMYKWg&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.025866&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT-CXUc_1wF-N4zjD0sHTPgL1K_mmeJBlUJ3OftyZKDwoM5XYK6E4U8gBCRyep-I9yR8z95Riu4uz5SZWliW2MP_doOYg)