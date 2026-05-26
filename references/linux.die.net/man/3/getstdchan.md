---
title: getstdchan(3) - Linux man page
source: "https://linux.die.net/man/3/getstdchan"
---

# getstdchan(3) - Linux man page

## Name

Tcl_GetStdChannel, Tcl_SetStdChannel - procedures for retrieving and replacing the standard channels

## Synopsis

```
#include <tcl.h>

 Tcl_Channel
 Tcl_GetStdChannel ( type )

 Tcl_SetStdChannel ( channel, type )
```

## Arguments

int *type* (in)

The identifier for the standard channel to retrieve or modify. Must be one of **TCL_STDIN** , **TCL_STDOUT** , or **TCL_STDERR** .

Tcl_Channel *channel* (in)

The channel to use as the new value for the specified standard channel.

_________________________________________________________________

## Description

Tcl defines three special channels that are used by various I/O related commands if no other channels are specified. The standard input channel has a channel name of **stdin** and is used by **read** and **gets** . The standard output channel is named **stdout** and is used by **puts** . The standard error channel is named **stderr** and is used for reporting errors. In addition, the standard channels are inherited by any child processes created using **exec** or **open** in the absence of any other redirections.

The standard channels are actually aliases for other normal channels. The current channel associated with a standard channel can be retrieved by calling **Tcl_GetStdChannel** with one of **TCL_STDIN** , **TCL_STDOUT** , or **TCL_STDERR** as the *type* . The return value will be a valid channel, or NULL.

A new channel can be set for the standard channel specified by *type* by calling **Tcl_SetStdChannel** with a new channel or NULL in the *channel* argument. If the specified channel is closed by a later call to **Tcl_Close** , then the corresponding standard channel will automatically be set to NULL.

If **Tcl_GetStdChannel** is called before **Tcl_SetStdChannel** , Tcl will construct a new channel to wrap the appropriate platform-specific standard file handle. If **Tcl_SetStdChannel** is called before **Tcl_GetStdChannel** , then the default channel will not be created.

If one of the standard channels is set to NULL, either by calling **Tcl_SetStdChannel** with a NULL *channel* argument, or by calling **Tcl_Close** on the channel, then the next call to **Tcl_CreateChannel** will automatically set the standard channel with the newly created channel. If more than one standard channel is NULL, then the standard channels will be assigned starting with standard input, followed by standard output, with standard error being last.

See **Tcl_StandardChannels** for a general treatise about standard channels and the behaviour of the Tcl library with regard to them.

## See Also

**[tcl_close](https://linux.die.net/man/3/tcl_close)** (3), **[tcl_createchannel](https://linux.die.net/man/3/tcl_createchannel)** (3), **[tcl_main](https://linux.die.net/man/3/tcl_main)** (3), **[tclsh](https://linux.die.net/man/1/tclsh)** (1)

## Keywords

standard channel, standard input, standard output, standard error

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy "ad")[Draper Average Guard Costs for a 1500 SqFt Home](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=56f0cec82e18bf0295f29800f3a8da36&acid=21238&data=VKhtaRFHaXoAg5Gdt1iq2fBhZG1bCzXoy4khfXJOFESPRttykYGQmhkt2NKKTTvH1Rvq9uIziUPldUNaKIItM4fvL-wYjUmPpzNmD9cLB0PiPPr0ewfm22pqKU8sd50fzj7gzBX5E4OhrlPyd4L_qd_OxpRzQRQmnkVCDjUWFy4VI48wbUIOtN_gkduKkKHzUKySz1r8zrdsYFK4gcs_UOxkSjRnEimGd3hRgHwUg6FOmasyiZPyCKQB1y2dYgIWnipVU8w_sm9M63d7lYMmcmh5H4UrTwO53dxJZ88TlolCCbweytLBjM6dENxwnziwcg-AnoWty33ycc-W8r680xYimkxdSbIkHeNrV61t2SZcReD92j12ptfR_ozFuOK_m7aoLn-xnKHjjnUoaAcZRDoxnTu-NhcMveOhIDIiuisr11uV-AVMwGgqOlsuswdTW1eY_l3sC161QT3YMm7VbufgquT0VhQTnXpAHf2-tRD_JjaRYaC-gLLKG8rqcixjjEGOwdxpCpwP_1Kb5wWAQ53YE7N1M1y_-ZH3jV39ql5Zplc38ezhoj1o8yzjsTc8n8Vqu1Smqc3H7fAASDpW2ryfK5bh00HEes1C_6O3IpwWRS0u5qZ7N_ssmOw_D7lC0K5qrIMOOKoJe5ReKFb56655iSV0evQv32demImsg4OBpSzUgO25TAkgsZHt1q6eOuQE3JS2jG0GsiCYe0yxkIQEiIMX-wAGNh216VO_oZ67Sa-er4YTDuie7fc-XtpgAzjO2Hm_D2Yr4kEppGxC3pl6n9OrS6H2lSjZRHrz-clY4Ib3c9WuaXwtF2MQpHVTfWYbvyyEcCKFNR1o9G252JsVD7q7l9h4RuhT5rL6K1Sbw3Sg7bBV3y9kjYEP4DfCfl-v2rfevBoxNQG_nvD5Pp2wXm-Pw8NR1lPLDpdrY2ay3XmW815SQT2gRxqRPX6Til0bxz2OXspu-PWE8xoIPzhP1eNmVV0GZXz34017jthvisBUYNkkuv7eb73B-se8nfBiZuPnx0oZGxW_SoOnDiycunpA2n6PgsBagni7Nwc51CaID6dILaSYB6KUbDRzI9_xBpcaLIBYF0OT47lX7sYBZlZUtL7H-76_Sgo_Hnk5KeWpNTrfPUj8Oo1NpXomMo6-uPVS7x6ytnbVzeOhDpga0DbNAuh2d16QI3Y_2LxvtY70inCaaWop-r_-A6v87t_P1JP4qggjfOVAHo792qZbzlccC5o2SbfZtoqYOgXh2nYnKv2Jrtc0F6y3i-3DlhaPwLg9gqvBKWgqboqfSU9yyw1CZgf5qz5iRyn1F_p-wb2bPjjBCyFNaUQQRd3gV5pjFAUeVX82O2kPJXuWp3D1CnJWQSSHP8wdSW7oeKZq6WhxwLqfWlZ_wm6oI1dXMPmSZks7Cuy2a0Y6qCz2-d09SCsF2ErxToot-MzAT4wL8tOFL_3eV-xs5640gSZp9KnljsXm5onIUi5rUrs2GXOy-kDTVD20Al5Cv4xV93XAveUbvQQU-SEovyhtdyQ5CjL8p5-2I71Y2MyfV3ihUGpoQqSuTlQ946xgybCT0upqDyd1B-FTg3due9z0UdzVCp3G5MBPuHN-P2m0sCFHbyPKVvwpoKWEQhcyKfj29QvJ1v7Vef_D6BdjUnm6CiT82i3ao03ERBKMW8Sz6cPYEDCqrC_McPS4dgQCV_ghEhlcpSVTJOh5-H3NS_fe8tS--f2Oce9Qa3Ber0H8lgttdq5yHXnpy_uQxMb8-DJuOA_nkN8Lp5OVZn1tEMPoOShJUYyIOmhMf_8ltim4zJYOOalO663-fP9Xd--sA7KQlsW-HrhEK04v3Bz5XXwUHtIo2xaAdA3SIkiwxl5v2Tyw9xsSy6623fGvboPxIYLdUgazkvv5gdBDoJq2DcF0CEX0s8zx2m2s8vf-BzEKg7O3fG2P_5ZLCV9irtsAeIGyvZrrvI5w1c-dbNwZyd5r4TqUQyPO80haa7cphYsapmIt4z2wk6DdVKgMHOY3MRYr0zXA4fUB6j2hIHGmuGuAspm857i0W8fcBHYb90NmNn4-XKH9Kh6C_vYRCQZ0aM0ndZEuWtQdXDazzuVs-ygb6Vyy&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.017513&tid=102&gprice=l3cHEgSykCQiCDLK8B8qaD_F2aaIasdW4FkPwtKp1zU&campaignid=5079861&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCgFXfZ34Cavy5FtTvkPIPwOPuoAGltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSGAk_Q3BTRxvS6cosAWLC7eRm1KiT3fUI5I03DsFEBh3kkGBFxK8LcpCN9r9cu_Z0XebAXUeX5pOipqy4Z4FcFpXWrv5XPmvkgkdgAUTgpdbQL7Sw-vtpCW46P28Bz8WZW1Y5a6iZ59HYybygWe0iy6JewG5-OsNVOEbwJP2Mjgm0Qv5xIVpjvSkzBx9VVw3wokt6AqlxHicPWJCDFaMXwcoggEfzEUTT5OENncsAcXeM2bEM5SvFRNF0t11PLukQ1Hi1GfLvGXiO8yt6OD2tWJVByx2bED2ObrwvEWaNCCn6zGl3CTi-T1QATqdqnDXFDl4NHCFAxueeotJ3oeVvuuTCAVRHF7luABtCQnIKZkvG05wGgBiGoB5PYsQKoB5TYsQKoB5XYsQKoB6a-G6gHltgbqAeqm7ECqAf_nrECqAffn7ECqAetvrECqAe_07EC2AcA0gguCIBhEAEyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDkBBIvf3BOljG8ZLqyLKUA_oLAggBgAwBqg0CVVPqDRMI8o2T6siylAMV1DdECB3AsRsUiA4J0BUBgBcBshcQGAwqCjkyNDY0NDU2NDRQAaoYFwkOAiuHBpDKQBIKOTI0NjQ0NTY0NBgB%26num%3D1%26sig%3DAOD64_29BzUebgQnlmMQI9251d9cvwJbcA%26client%3Dca-pub-5823754184406795%26adurl%3D "Draper Average Guard Costs for a 1500 SqFt Home")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=56f0cec82e18bf0295f29800f3a8da36&acid=21238&data=lkl53DMc9oOy0vrYjnocACn4zUHjBXUyNydNo2Foy2NeVKv2EODr31WEPe_UnztfMOGIxyWS_OEixS3Id6Q1UwZo20wg_pfLu43uoq71BKSRD9_tyQP8wmlYptxnmNlbYl7UEo2tMoc9JlL72GHdrzsPMea8VMVJSFbhI_-dbaBFx_Cc-qgewHGty6UDiHlRCUGUo8ecIJ4ZE3AgjeV5YO0azEYVzSTl2LbRafXlW6iynn4p1SwH9F5JL5tSG3tcU5qS_ZY-HbRw9TNSvhhZmf8C4XOTSfz2aLqnSy3Y2ZlRjDexVDvPQjMyUw2x0UmOvPP0lErhFjpIpYubdpsGqZOomxwf6iJBDTmOaFVBFEaxg8MV9CniILwQnEzqVctY-raSLPj7TuJzGpgcZNvMJrvCbvriN19L0EgchVXld7bnHAUWAD5a7h7e2sz9zEBorvgocbJazW2smfQ3_puxq6_pqkjba6z6gxmJypq1kIfP4L4xaQA_DeAM5jUXQaGsb6nHgZjWARQvO0pAq2OMl0pTkTiTf2S-ymi7owjW6CsO224uGIdK1e0W0aKTVGl7pZorewcGH1mM-6f12Vzc0IA_6KxfLy53V0SjCHQ7QnHZZM6yiWbqB8MbTXDWz2ZEazHB9vMXFfRoIwXPCdtomVR7ZE_TI7qP9s18HLZ6ETTtL0pccvRvJjH7wCE39bBU_AXKtPeDEmSyE-e7oA829pjXM_yYcBRdMEIM-jt_0B73J51XCTFBP1vXDEN-CBShmR8hsFrR-3g9Iv_gdCNyBe9RJHWZithZF8vjGOgbVvspp3-AdjoAosc2N-XNdjnntCM8VMURbGuFaEIqz_e0f1bkoRJ6xm11rs-cqViw32uVY9siAWNkdpbqeKlR2CNLwgIeW16DArjXv2M5SuFt65p6IX_ZwC1ZK10CZ5i1rW9L0phMYtCTSLZmj4W7NXEVqZM0nFKjhROXkyGk2i38IfBsgimQDmUPvdSp768n5D9naA1Onttv6-q6edpf8SCBk05d7wL2KmO_P3rjneUXmDOgNqMLGCO8ZqtbV32h3lXEkH7kfSB1Pe3k4dunEesFlKFURcM16H4B139-BqAyG86osQ0nm_nxlCR-q5mdwnsDOP6o2VPkvqRjxTLe-M7m2E9MVp6z6SR6re_zhwLScG_fyq8x1EKSsusHyzyucyDUJseXuJLz_zQbliu1cpKD1d3OS2GZFbBO020jKtd4GV4ctWaPfN3EhnaJZZs1Zlm0dJmF6XFAp5LTeod8FukAfA3aooOL2EnSibjfxiVKUfBxgLWRZm7rCHrqydr2UbfPXTIvCdfNIr7tXLpNy1iu9GvsFU9hMfjtFnerCIwUY5ZKQ4kzR6MAIGDRqmXSx2IICZ6Ia4OACiGzNPI-o0ona8TOchMeKSnWVERfZV-lJxDMXkUZ5n7tks3GVWzS1rbcG4N1Eze7tljMnp9eCnMzffEanHvjiwQDQrzBkl-pKQJjKDBzEjHSXpfIqdRzz9naDll7BEr1HfzlliLryfTvamqAxaTVFGnx0AkTSbcukUxVxSftu6izxwBZBl5DTVe6bs8L6HgCKUhvIXdyJ0BjYkBaRjh5QrMLE4I8MguCoFeYH31pd4THbCGOiGj__Cj5OZ7SrdjZjb5rYs-arZ1dKuwEUVQLdOWbbDlu1tQfUtknFde-qjTS-1F9KyRc-Dn6FsHaODZUcmLEzbCcdQoC4InKeJf-aKQHfasMxd6Nbw&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.017513&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTnhvVbMEK5VB6YU_R_u1SlTNWGn58QSdKEzWZM9y-jCMD_iBq2-e_QCPVMlv9Y4ffrBxJQOozg4XZoVSj9ZKWljfGpew)