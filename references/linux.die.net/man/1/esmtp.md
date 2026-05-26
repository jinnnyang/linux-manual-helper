---
title: esmtp(1) - Linux man page
source: "https://linux.die.net/man/1/esmtp"
---

# esmtp(1) - Linux man page

## Name

esmtp - libESMTP to Sendmail compatibility interface

## Synopsis

**esmtp** [ *flags* ] [ *address ...* ]  
**sendmail** [ *flags* ] [ *address ...* ]

**mailq**

**sendmail -bp**

**newaliases**

**sendmail -bi**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[Now Withdraw  
Without Waiting](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CKNmsGJkBaujWJfnvjeYPjL6tuA-Ss-f6hgHo27LC7BXWw9PYlTAQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTYAU_QuLQHtYrIHP_0x20q19qQw0lPCzDNdmra3nqTJA1X7oyHZirCg_ibiizv3XJX5n7kBUTTHdjPOKCDkG71S5y6uz9_JhIoG8bTs3veDbLeCMnOugcmmxSWjuyfzAPXsLGvxrT7-yLazFq7gDx1eYKciY8A-m42mJ-jewnt5bCyQe09rqw3MYmzgAcA4gGad5jIFaQfzM5ffOdiQwpunBqgOgMQbdbRRlr7rDn3IS_2_yl8Mzaph5r9Euow7JlmuWWJnr3EC34bomsNOEn79YFNI9QFNBVykMAE3N-jidUFiAXCoYOSV4AH9rmSlQOoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLaJv5LusJQDsQlWdA8-udY6J4AKAZgLAcgLAaoNAkpQyA0B6g0TCJDGv5LusJQDFfl3wwYdDF8L9_ANAogOCbAOx4-A8xjYEwvQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAMJ3zQBIKMTg2Mjc3OTY0MhgBshgJEgLvThgBIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI6MK_ku6wlAMV-XfDBh0MXwv3EAEYASAAEgLO-fD_BwE&num=1&cid=CAQS0gEABaugfZf4R7J4ajKl4Z0EFL9LBDvpydGx_4DpaT71hOb8MLxWIBuST-1i29S--PaDqmWmheAFprlD5TaT1PIhNXVEPwAUhL9d8-RzkpubK-9A2TsKkkKQqdGneyxODNdnZlOn4MA-rlMPGaLLfX2bGRUzQ4mUS2QMyeU8egVZrPLzxAqVcZf1EOU1cxvwWe2HwGKMtFGymuvNuR5De8Ys568j-RwrZ4JiFLaSYRdY2WXPEOF9NgyOku29qZ-Ph8gMsRz2jp6LEHzuy5yZ4ophiPYYAQ&sig=AOD64_2qViMe5ZH6Wy3-cdMDwC4Qdyln1w&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMI6MK_ku6wlAMV-XfDBh0MXwv3EAEYASAAEgLO-fD_BwE)[Try our 40% off challenge. End of day  
drawdown, use a trade copier, & no  
activation fee.](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CKNmsGJkBaujWJfnvjeYPjL6tuA-Ss-f6hgHo27LC7BXWw9PYlTAQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTYAU_QuLQHtYrIHP_0x20q19qQw0lPCzDNdmra3nqTJA1X7oyHZirCg_ibiizv3XJX5n7kBUTTHdjPOKCDkG71S5y6uz9_JhIoG8bTs3veDbLeCMnOugcmmxSWjuyfzAPXsLGvxrT7-yLazFq7gDx1eYKciY8A-m42mJ-jewnt5bCyQe09rqw3MYmzgAcA4gGad5jIFaQfzM5ffOdiQwpunBqgOgMQbdbRRlr7rDn3IS_2_yl8Mzaph5r9Euow7JlmuWWJnr3EC34bomsNOEn79YFNI9QFNBVykMAE3N-jidUFiAXCoYOSV4AH9rmSlQOoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLaJv5LusJQDsQlWdA8-udY6J4AKAZgLAcgLAaoNAkpQyA0B6g0TCJDGv5LusJQDFfl3wwYdDF8L9_ANAogOCbAOx4-A8xjYEwvQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAMJ3zQBIKMTg2Mjc3OTY0MhgBshgJEgLvThgBIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI6MK_ku6wlAMV-XfDBh0MXwv3EAEYASAAEgLO-fD_BwE&num=1&cid=CAQS0gEABaugfZf4R7J4ajKl4Z0EFL9LBDvpydGx_4DpaT71hOb8MLxWIBuST-1i29S--PaDqmWmheAFprlD5TaT1PIhNXVEPwAUhL9d8-RzkpubK-9A2TsKkkKQqdGneyxODNdnZlOn4MA-rlMPGaLLfX2bGRUzQ4mUS2QMyeU8egVZrPLzxAqVcZf1EOU1cxvwWe2HwGKMtFGymuvNuR5De8Ys568j-RwrZ4JiFLaSYRdY2WXPEOF9NgyOku29qZ-Ph8gMsRz2jp6LEHzuy5yZ4ophiPYYAQ&sig=AOD64_2qViMe5ZH6Wy3-cdMDwC4Qdyln1w&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMI6MK_ku6wlAMV-XfDBh0MXwv3EAEYASAAEgLO-fD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CKNmsGJkBaujWJfnvjeYPjL6tuA-Ss-f6hgHo27LC7BXWw9PYlTAQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTYAU_QuLQHtYrIHP_0x20q19qQw0lPCzDNdmra3nqTJA1X7oyHZirCg_ibiizv3XJX5n7kBUTTHdjPOKCDkG71S5y6uz9_JhIoG8bTs3veDbLeCMnOugcmmxSWjuyfzAPXsLGvxrT7-yLazFq7gDx1eYKciY8A-m42mJ-jewnt5bCyQe09rqw3MYmzgAcA4gGad5jIFaQfzM5ffOdiQwpunBqgOgMQbdbRRlr7rDn3IS_2_yl8Mzaph5r9Euow7JlmuWWJnr3EC34bomsNOEn79YFNI9QFNBVykMAE3N-jidUFiAXCoYOSV4AH9rmSlQOoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLaJv5LusJQDsQlWdA8-udY6J4AKAZgLAcgLAaoNAkpQyA0B6g0TCJDGv5LusJQDFfl3wwYdDF8L9_ANAogOCbAOx4-A8xjYEwvQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAMJ3zQBIKMTg2Mjc3OTY0MhgBshgJEgLvThgBIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI6MK_ku6wlAMV-XfDBh0MXwv3EAEYASAAEgLO-fD_BwE&num=1&cid=CAQS0gEABaugfZf4R7J4ajKl4Z0EFL9LBDvpydGx_4DpaT71hOb8MLxWIBuST-1i29S--PaDqmWmheAFprlD5TaT1PIhNXVEPwAUhL9d8-RzkpubK-9A2TsKkkKQqdGneyxODNdnZlOn4MA-rlMPGaLLfX2bGRUzQ4mUS2QMyeU8egVZrPLzxAqVcZf1EOU1cxvwWe2HwGKMtFGymuvNuR5De8Ys568j-RwrZ4JiFLaSYRdY2WXPEOF9NgyOku29qZ-Ph8gMsRz2jp6LEHzuy5yZ4ophiPYYAQ&sig=AOD64_2qViMe5ZH6Wy3-cdMDwC4Qdyln1w&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMI6MK_ku6wlAMV-XfDBh0MXwv3EAEYASAAEgLO-fD_BwE)[Take Profit Trader](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CKNmsGJkBaujWJfnvjeYPjL6tuA-Ss-f6hgHo27LC7BXWw9PYlTAQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTYAU_QuLQHtYrIHP_0x20q19qQw0lPCzDNdmra3nqTJA1X7oyHZirCg_ibiizv3XJX5n7kBUTTHdjPOKCDkG71S5y6uz9_JhIoG8bTs3veDbLeCMnOugcmmxSWjuyfzAPXsLGvxrT7-yLazFq7gDx1eYKciY8A-m42mJ-jewnt5bCyQe09rqw3MYmzgAcA4gGad5jIFaQfzM5ffOdiQwpunBqgOgMQbdbRRlr7rDn3IS_2_yl8Mzaph5r9Euow7JlmuWWJnr3EC34bomsNOEn79YFNI9QFNBVykMAE3N-jidUFiAXCoYOSV4AH9rmSlQOoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLaJv5LusJQDsQlWdA8-udY6J4AKAZgLAcgLAaoNAkpQyA0B6g0TCJDGv5LusJQDFfl3wwYdDF8L9_ANAogOCbAOx4-A8xjYEwvQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAMJ3zQBIKMTg2Mjc3OTY0MhgBshgJEgLvThgBIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI6MK_ku6wlAMV-XfDBh0MXwv3EAEYASAAEgLO-fD_BwE&num=1&cid=CAQS0gEABaugfZf4R7J4ajKl4Z0EFL9LBDvpydGx_4DpaT71hOb8MLxWIBuST-1i29S--PaDqmWmheAFprlD5TaT1PIhNXVEPwAUhL9d8-RzkpubK-9A2TsKkkKQqdGneyxODNdnZlOn4MA-rlMPGaLLfX2bGRUzQ4mUS2QMyeU8egVZrPLzxAqVcZf1EOU1cxvwWe2HwGKMtFGymuvNuR5De8Ys568j-RwrZ4JiFLaSYRdY2WXPEOF9NgyOku29qZ-Ph8gMsRz2jp6LEHzuy5yZ4ophiPYYAQ&sig=AOD64_2qViMe5ZH6Wy3-cdMDwC4Qdyln1w&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMI6MK_ku6wlAMV-XfDBh0MXwv3EAEYASAAEgLO-fD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUcqG8oX4b7Sg5g1MDlxmrrfSJj3Fx7p8DKQ4o7XqjiLevcIsqt573C9v7NeeJ4eo2RHgrD6_uslhf9458Zipolbgog6oofEPvErLkuF85cDd2l05socgNZ-tQpQ-WFwRmDge5ABVtquPhyuo57FewOugrotYuVCnK0EiXqhfSCxmFnEki7y6QCzjLPtbGmmMUQKq7Wi3NA2KQo42IIRzPC80QyVilmfqecnA4ga7X_GyqxWYfnaq7D8zMZd549gtlZhOU87BlCxPIFsT51p602SYNyaKHDt58CbUqsq1dc9IE0KduVINkGjXBITru5idS8CfGRrHoZP4kX-zg7WviRV_rF9foA2VFQKke4Md4vHCbhAotftFySgLJAPxtzlnNh1ff-zFnlmgMAUWIArH4njZ8l0yC1OEVW63CEH-4x4670I1WoGPxwt5jv31mqA0vdYCWJuthxZZfu9QRhFeJu1EnkZaY2Z8iOJL5Sdhp9h86J3JuwjsRB9blmkLh6AZfnWQa9ouUY3hip2hyepPSr1mJYhlyULyc-WT2PPFz2cBm9FmnP7y-jK_7v3Fs0W6nrjWzus27H1gr8yD_LI4P1hxgK8Ezegx3r3ajSF1IMTp6nqggCgNGbl3VJ3GiB_wwobb9E2OsjFC_rV5nGOhZBxkMAFlLKq20CCAR8Cb3dyiUdmyRzVQL-Fr-GhLeXb6k8CtXIa7odXXyyptkp_I7xgalHtcSdK7Hs-Kyqdam4G6kUp-3qN3ed2dAYvxmE8namWMBhFLrPGeC1l51gNNhs18cqkegAgDyBDpRNFz-aHuYw6bz1okXV-aQ4ag7sHwydwZ9rDLHHnfDBnSGP6Ac05uuvqwMYPp-YQMJ84b1nZY3_25FxH48IYDDbKaraCZ2uboZWRwtntLgbu0DPGrUh7fjkCuhvz5LKYSxK67UJv3yoTTkvZHoxxunH2SsIFw__MCFeKhhm7WnthfAz0oOHKEztqGs_ocD0jM-RXBsOijBJLQXtxnj4wVhK0Xdy3m2T-Bx-4EFIirnx3NWcqHAOLQoGAyO6TlAmJsnCKBeNA9OSqV9q9EXv--0WaT-NJgS0AwI1AgEE6RoIB1k5WlDrjK1tuPrdQnww1uIus6Km_xwIRYeTNRWAYUx4hfGclxZ7KpVEmjY-_JBP-bRrgzwXPKZpCoQ0_PoghQIS-YDy1fLgNfGJCR9_pVYq8ImO-SDRgUzy9dZKl8aSu8rT4Tknp89Kz26IvlXQDfPp6vdUsIPnlKTlhnSPXdsdVme3fm0i_hfy8RPAbHj9WZburz2Ptg2wLcCuLonQU3pFFHcpmY_dhfNCLo4Ui1z_x2h5NfLr_ZGh2MLlheWABNnXZMw4H52pNVSOl1nnWoXWX3GZNqNpHaV_8G_LIV7aT-Dqem6huB_eEN770PTcTdWKgrapL6waI3mf7MwlXqMJTWLpuTkDURa5aE3Cv9SR0RWp37ebI5-SlUCxA3zxuqItwFDbbAwAMN-fMAvsCRiZFLz_MdPqMY-nBBSCc9OVb4TNRmw2EndvYCJ1e9KxCBrAaCTldedMCa1QYjWzDyjR9N7Kd5nLDFtxsPWkj_IUjtdwiQFEbsryKYdM86XZKjq2JHeehCmKB1c92ebJL6HhPCWmvRNRjbIP60OiDS34I4hV0wNHVi_QaHX1MIkcGZsDdMdnCtUV-GVvMafdlZe5xmNYImy72DKg3_aF5dCqDsTUn-QzjmeGPPcB5bDiBwC__m13J1i5-lcV81LHbSSxGRQUdxVgmmtKTDpAPYrMwzpWK_GGnxkWGpJt2kIsusHuClICmHQi7BRWzUi-fPXimcOt3CpItxU7Sz4BLCaAs81Ggus-T2B6qj9_njwxPYvrMbe4s7bXFBK2IhTlVQurlAliDv35nVMoROWuTFrwb1gUGLXOQUNBPJo-UQAHFIt3hjy6cbTVspBnpdt2YyPgB-klj4vQaALNRgdrA8exG4vtcB1NrkNdpGo1e7XVlRpHnioj5BYPKW2yckiTCX6LGhxWlraSq3p1h_8tcZuFE8R6671f5bp8cLuv-rX70BU-tVfpEBsv7nWJcB0YIiTSc4FLQzumYO-LwwJATz9cKwskkbSD_3V9Ys4ammbA9oDdgkDfpg-fDLUqnOpDuAshnXcJ09M29qFXUdR-wKegKZo8_jKTUSJlVCbxARwRVn4fSrcrzklj21KK0q-i_9FWhNbWTZioxK2FLwEvgHujN8jFga06uAXSD6nzRL8SiWHFiAXkdtZ21pDRdSFliA9neBZEpk2Dx1PbHKy52JX7r4WgWVGbuz1hu5btR1g9_47vjcbnv4zhfIZrrUsC2MKmZRJbAX0M2n2Iy4o1T-HpSFMwoNuNB7dTkhN-ShQ06vA3Sw0TQ7M2p_C4ExHSrIKc02hlYmAgpPyeuihVRA9XXaG0m3PJlNZWw_sm0A&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQCl24RWBCnJnQKfeq5X3C76zOH9PwctTFd5an-YqM5pXqKpHjGcTgMZJR2Ck_4S0VC8ZIxjlgxndXLX-ZgE3EOH-wM_A) **Esmtp** is a send-only **sendmail** emulator for machines which normally retrieve their mail from a centralized mailhub using programs such as **fetchmail** .

**Esmtp** does not attempt to provide all the functionality of **sendmail** : it is intended to be used by mail user agents as **mutt** .

## Options

Most **sendmail** options are irrelevant to **esmtp** . Those marked ''ignored'' or ''default'' have no effect on mail transfer. Those marked ''unsupported'' are fatal errors.

**-Ac** (ignored)
: Use submit.cf even if the operation mode does not indicate an initial mail submission.

**-Am** (ignored)
: Use sendmail.cf even if the operation mode indicates an initial mail submission.

**-B** *type*
: Set the body type to *type* . Current legal values are 7BIT or 8BITMIME.

**-ba** (unsupported)
: Go into ARPANET mode.

**-bd** (unsupported)
: Run as a daemon.

**-bD** (unsupported)
: Same as **-bd** except runs in foreground.

**-bh** (unsupported)
: Print the persistent host status database.

**-bH** (unsupported)
: Purge expired entries from the persistent host status database.

**-bi** (ignored)
: Initialize the alias database.

**-bm** (default)
: Deliver mail in the usual way.

**-bp**
: Print a listing of the **queue** (s).

**-bP** (unsupported)
: Print number of entries in the **queue** (s); only available with shared memory support.

**-bs** (unsupported)
: Use the SMTP protocol as described in RFC821 on standard input and output.

**-bt** (unsupported)
: Run in address test mode.

**-bv** (unsupported)
: Verify names only - do not try to collect or deliver a message.

**-C** *file*
: Use alternate configuration file.

**-d** *X* (ignored)
: Set debugging value to *X* .

**-F** *fullname*
: Set the full name of the sender.

**-f** *name*
: 
  Sets the name of the ''from'' person (i.e., the envelope sender of the mail). This address may also be used in the From: header if that header is missing during initial submission. The envelope sender address is used as the recipient for delivery status notifications and may also appear in a Return-Path: header.
  
  This address is also used to select from different identities in the configuration file.
  
  If no envelope sender is specified in the command line then the default identity's address is used.

**-G** (ignored)
: Relay (gateway) submission of a message.

**-h** *N* (ignored)
: Set the hop count to *N* .

**-I** (ignored)
: Same as **-bi** .

**-i** (ignored)
: Ignore dots alone on lines by themselves in incoming messages. This should be set if you are reading data from a file.

**-L** *tag* (ignored)
: Set the identifier used in syslog messages to the supplied *tag* .

**-N** *dsn*
: Set delivery status notification conditions to *dsn* , which can be 'never' for no notifications or a comma separated list of the values 'failure' to be notified if delivery failed, 'delay' to be notified if delivery is delayed, and 'success' to be notified when the message is successfully delivered.

**-n** (default)
: Don't do aliasing.

**-O** *option* = *value* (ignored)
: Set option *option* to the specified *value* . This form uses long names.

**-o** *x value* (ignored)
: Set option *x* to the specified *value* . This form uses single character names only.

**-p** *protocol* (ignored)
: Set the name of the protocol used to receive the message.

**-q** [ *time* ] (ignored)
: Process saved messages in the queue at given intervals.

**-qp** [ *time* ] (ignored)
: Similar to **-q *time*** , except that instead of periodically forking a child to process the queue, forks a single persistent child for each queue that alternates between processing the queue and sleeping.

**-qf** (ignored)
: Process saved messages in the queue once and do not fork(), but run in the foreground.

**-qG** *name* (ignored)
: Process jobs in queue group called *name* only.

**-q** [ *!* ] **I** *substr* (ignored)
: Limit processed jobs to those containing *substr* as a substring of the queue id or not when *!* is specified.

**-q** [ *!* ] **R** *substr* (ignored)
: Limit processed jobs to those containing *substr* as a substring of one of the recipients or not when *!* is specified.

**-q** [ *!* ] **S** *substr* (ignored)
: Limit processed jobs to those containing *substr* as a substring of the sender or not when *!* is specified.

**-R** *return*
: Set the amount of the message to be returned if the message bounces. The *return* parameter can be 'full' to return the entire message or 'hdrs' to return only the headers. In the latter case also local bounces return only the headers.

**-r** *name*
: An alternate and obsolete form of the **-f** flag.

**-t**
: Read message for recipients. To:, Cc:, and Bcc: lines will be scanned for recipient addresses. The Bcc: line will be deleted before transmission.

**-V** *envid*
: Set the original envelope id.

**-v**
: Go into verbose mode.

**-X** *logfile*
: Log all traffic in and out of mailers in the indicated log file.

**--**
: Stop processing command flags and use the rest of the arguments as addresses.

## Files

~/.esmtprc
: User configuration file. Only read if no configuration file is specified on the command line.

/etc/esmtprc
: System configuration file. Only read if no configuration file is specified on the command line and there is no user configuration file.

## See Also

***[esmtprc](https://linux.die.net/man/5/esmtprc)** (5)* , ***[fetchmail](https://linux.die.net/man/1/fetchmail)** (1)*

## Author

Jos['e] Fonseca