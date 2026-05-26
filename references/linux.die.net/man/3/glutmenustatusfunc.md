---
title: glutmenustatusfunc(3) - Linux man page
source: "https://linux.die.net/man/3/glutmenustatusfunc"
---

# glutmenustatusfunc(3) - Linux man page

## Name

**glutMenuStatusFunc** - Modern variant of glutMenuStateFunc()

## Library

OpenGLUT - menucallback

## Synopsis

**#include <openglut.h>**

*void*

**glutMenuStatusFunc** ( *void( *callback )( int status* , *int x* , *int y )* );

: 
  ## Parameters

*callback* Client menu status hook.

## Description

Broadly, OpenGLUT operates in two modes. At any given time, it is either in menu mode (with a popup menu display, possibly with subitems) or it is not.

When moving from non-menu to menu status, **callback** (if defined) will be called with **GLUT_MENU_IN_USE** . Conversely, when moving from menu to non-menu status, **callback** (if defined) will be called with **GLUT_MENU_NOT_IN_USE** .

This differs from glutMenuStateFunc() in that **callback** is also given the **x** and **y** coordinates of the mouse when the menu state transition took place.

This callback is bound to *both* the current window and the current menu .

## Bugs

Your callback is not actually called presently.

## See Also

**[glutmenustatefunc](https://linux.die.net/man/3/glutmenustatefunc)** (3)

BSD Epoch BSD

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUMs4ZvzBZarnVgRAQ8IrEckP0ubhLyMfYV5q3-ibWQz8Dz_NefdCPTRTEjRGHBxV3TwxDc6vUwR8dVwGnelhZNVv4mfhyj6hZKUctrVsXdFQMmm5IAi8hlcz_LXhjvW6FU2644sq2ozD-U2_0Blqmlyvuam-h2qq3n-9s3Pa6o_lUFK51yltFko6RPP926JROW3w8iKXA3moy9kCPi3kinlesFzYXEU--cmN1bCb1UWQTBKU045WhKsbgNReA0IGQYzR-Bi6RellTbM9-eLf2vCiwP4kcMRUGAvwR2H_8s1uvFaK_VrjWOLJMeWVA-xvKtI5ccfc-vyHQqm4VcnX9ZkV_-ffvexR5NChzO-nnJgoEOU83Zd2gYJBdZNNfqe9NsDDHPgvp2T8P0Zw8fmElZj5R0GcEC2ug9qVtIZQbgA1PSZXCnTsCIW8h4XXEb7PR7VjGjvPjPcIR6jjIdWz1svI8P4DpMExpnGnCZHsoRbPNues0Qk6_yFiWJWAw64VEyDME4BMXe67ZhAqW-QvEk1SQgen_JdZwVYMC12_swsFEf8iUqbkehd2ZaTD4kOFHXchP1mUhuvsWHxnEdAsY9xBQHEM0ANuQneOz8G56PKEbod4ooD3-GVPclnoX-fXxdlOY88LJSLu4dfGQRqWIATzlCwIedsAGq2Hz9SHb9aZUq9Axx0NXTouhPiZZO03VC0zT_otIB3v860tn7uNtFM3RjHa4uIMzaQ1WQQOk3XJPEEu2310RzRg8I-oTtZhMIFsd33mkq0imBUXBiS5vJwf_hVThyFsgdT5GpJhCLOUX6KwtcmckOREHYHIFvU1G-tybi-HEUqFGvYyFpsP5Lbk6-tQxjO17c-7fsKo3_Y-qeNb1WuJoOI6ppPUQwptl62ojW2EDAa5iPLclq0TJlTYrJf-sJiKUFHUfLkIxwJ3e8Pmod6ONDe_eACwHpwv1STCOyN4kk15vgGk7wA0IN6-Ky_tJ1PsG2xR-K3Ku1fdbcJHxt_3OQlHboqVsK0t_1dis7JMhs-uG1jAMPUVdcDyhhu9jfp890T14soRSD5A2uKqDnw8MGESzUnBVACe6b9FUumZLBaOIaGnoqHC6v8KeKbsWq6p4BmnD9zVAF33Sgz00wXn8WZIFXLyaIk9bNEVbR5OYWYDI3iw8W4g1zIoAW7E0p9Rjx57IB_WYp0Ic2wNbulAbwCqMfYS8J7tD5DIYKwD2NBLpD7-x1M2TNBiyeWwgl93wTzRqHteeG7kcMa3CRZxBmxKpzBd2OLNAe-PUTdKXhilEQgkalybe74_9wEhZKUfAdjRyQwuhBvFa3BQlXhM_hMTizr3L02rzQ7TtfZ-zzCD7C_61CSnN08698KgDyTLrvtwILRTvHCpCPCiUgHqk0W0X8BjhYwkRX-wT1Tztco2QGWj3sw3mqLRLlbQx3z3Nz-81vRYVwCkTAaSRXGRFb0qwsdU5oOvueZ8zex-QF-2kIoiM1zCTNkxASxeSJP0H-obS3Pt_XD7y7XIqHWgCB1Yig9DrfDWqvbzBfD4PsgDA-9uNhkdduxF91oS2rQ_Z7p9CW_TiS_O7SR2k9MxHFO32UFTN_AB0msd7c8-aW74JZEzdch9hgo34H19n-3DSbPt14oJSIZHIJMgXnNmvCYXtLX2Nc55aih1KMcAA6uxg5MwWavDvzmqg0JzNM08R7rdKOvlQw4BbNkaOoJM5KqP9ZYrgtWxu55yGZ2PurAxRy4ObvwYdnxREAuAmjNwPpVA-oVaF0slHtXnUAj5elkjg2KVtY7zQb2NBlDiaNb-0zKqvuPvTbyqu-95G31jGG0tiwhAaDzQPSo7OPeWmSkPKVRoPmosFdNH4JQ8JKNhZ9cpkDnHDW8L7bVDaUvBOp3xHe6hywa0heJyKntO5Fd6G7J62MMU2G0_1_MNXHRRacE8e8LPihpvTqOYQoC-lYG5RUCZYxszwaPSeLz40hdzTQNepRs5Arn7AfF-eODu82kJvIa269Obe3HmVU32I_LNxu2p3yHg6P9diEW-EALRRrqouZAFu67e4zSMSVn0CEOCbWZJWUSG-O-i1IYdppzEHqtXc_PIFaY38aKYI3GONychW0j3pKbSgBeItGumCcKMnyHDAqHQTfDb55QvQGf9QzwJjm66WzBpos8ur68cCTWa-RXvJnFULwtdalIA1mYwEQcHDzANtZTcz5Ac96AWkITYHqjxW4cksRFP0Fl7Rr2JP2TddLVunWR8PmY1pSZlTvCqyAUWOA_ouZzEWV2_NBDvopKaH-udEaBZr3K_ERdv_1DRwCxufzlxSjKGcEOIqAl7MKlU3PMDTjDpzga_sHU6sFjOfO2p-yC6fm7w8AhNVFBYQuLgIEok6WZeusLecVTimIdjLvyDD-pqFvDaDw4XP94mIzhx_YUta6WQuHskYCPBKogXebiI6S8TeWMJp3-kIZTP9cGzMtUdXfxcijVxhUMg6lXKSl-Exdlx5yl1XLZysf6dEg&opi=122715837)Learn moreReplayLearn more