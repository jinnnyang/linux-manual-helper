---
title: "flogin(1): Cisco/Foundry login script - Linux man page"
source: "https://linux.die.net/man/1/flogin"
---

# flogin(1) - Linux man page

## Name

clogin - Cisco/Foundry login script

## Synopsis

**clogin** [ **-autoenable** ] [ **-noenable** ] [ **-dSV** ] [ **-c** command] [ **-E** var=x] [ **-e** enable-password] [ **-f** cloginrc-file] [ **-p** user-password] [ **-s** script-file] [ **-t** timeout] [ **-u** username] [ **-v** vty-password] [ **-w** enable-username] [ **-x** command-file] [ **-y** ssh_cypher_type] router [router...]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[Now Withdraw  
Without Waiting](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C6pKjOZ8BavusA4KDjeYP-9fKkAiSs-f6hgHo27LC7BWhpvjz0B0QASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTdAU_QqEZimkiwjpbLU7BQc5v2CXZLTruR7_q2PyDaCSDdwTmQ8GJ9Ub7Jb-qJRz5Gien2UByeQPUqLpW1Cg-lpEYdSO3fb66KWAhIS0BSuXE4b9Ph2uZ2OtCmoFMqgt_KnwzvV-dMeepOmASHFgDQWbc9tX_hnGv5qAiPHk4ILMow0--WIqgugWnTVWwIvJezToKMyXqQWyYEfCljbJAwTiA7818JHdflB6MQFwh9dop6gEkx0XujF5WmSqNimXjP98ERrzgF8uyVThdNxNuYPzQUSSxweFxiaUTV1mOXwATc36OJ1QWIBcKhg5JXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYypax_vOwlAOxCVZ0Dz651jongAoBmAsByAsBqg0CSlDIDQHqDRMIsrKx_vOwlAMVgkHDBh37qxKC8A0CiA4JsA7Hj4DzGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAw-_BAEgoxODYyNzc5NjQyGAGyGAkSAu9OGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIu62x_vOwlAMVgkHDBh37qxKCEAEYASAAEgLzbfD_BwE&num=1&cid=CAQS5QEABaugfeiT-UDeFNRkBoD8bDEbT9Mn0NMIEx91uyny1mwc2SqHs7o4p31h-3jE8WTtmlEjuZ4j1ISWzBxeRC20FRQ1yCk1XAv6O_ulGQVxJ_ps7M0gPUEeEOR5lABhR5fW3dIg3JlSBKvzw3tagidGJjFNwNmgkWAQPvvPeqkrrlFcP2WiNNFK785oknUATxrjEPEOlb_W6mzIBGBhSyqoG4psHDJHos4D8Qo3tFadvsxilqBIxcg6VtbtjkB-06uWC11ZR6RKUR3wWZmgNqbeiIFsFQcCy4mflbLpPRDpue5-NdkMGAE&sig=AOD64_3qYN-quvna67FDzClcDGaPxxhFAw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMIu62x_vOwlAMVgkHDBh37qxKCEAEYASAAEgLzbfD_BwE)[Try our 40% off challenge. End of day  
drawdown, use a trade copier, & no  
activation fee.](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C6pKjOZ8BavusA4KDjeYP-9fKkAiSs-f6hgHo27LC7BWhpvjz0B0QASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTdAU_QqEZimkiwjpbLU7BQc5v2CXZLTruR7_q2PyDaCSDdwTmQ8GJ9Ub7Jb-qJRz5Gien2UByeQPUqLpW1Cg-lpEYdSO3fb66KWAhIS0BSuXE4b9Ph2uZ2OtCmoFMqgt_KnwzvV-dMeepOmASHFgDQWbc9tX_hnGv5qAiPHk4ILMow0--WIqgugWnTVWwIvJezToKMyXqQWyYEfCljbJAwTiA7818JHdflB6MQFwh9dop6gEkx0XujF5WmSqNimXjP98ERrzgF8uyVThdNxNuYPzQUSSxweFxiaUTV1mOXwATc36OJ1QWIBcKhg5JXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYypax_vOwlAOxCVZ0Dz651jongAoBmAsByAsBqg0CSlDIDQHqDRMIsrKx_vOwlAMVgkHDBh37qxKC8A0CiA4JsA7Hj4DzGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAw-_BAEgoxODYyNzc5NjQyGAGyGAkSAu9OGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIu62x_vOwlAMVgkHDBh37qxKCEAEYASAAEgLzbfD_BwE&num=1&cid=CAQS5QEABaugfeiT-UDeFNRkBoD8bDEbT9Mn0NMIEx91uyny1mwc2SqHs7o4p31h-3jE8WTtmlEjuZ4j1ISWzBxeRC20FRQ1yCk1XAv6O_ulGQVxJ_ps7M0gPUEeEOR5lABhR5fW3dIg3JlSBKvzw3tagidGJjFNwNmgkWAQPvvPeqkrrlFcP2WiNNFK785oknUATxrjEPEOlb_W6mzIBGBhSyqoG4psHDJHos4D8Qo3tFadvsxilqBIxcg6VtbtjkB-06uWC11ZR6RKUR3wWZmgNqbeiIFsFQcCy4mflbLpPRDpue5-NdkMGAE&sig=AOD64_3qYN-quvna67FDzClcDGaPxxhFAw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMIu62x_vOwlAMVgkHDBh37qxKCEAEYASAAEgLzbfD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C6pKjOZ8BavusA4KDjeYP-9fKkAiSs-f6hgHo27LC7BWhpvjz0B0QASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTdAU_QqEZimkiwjpbLU7BQc5v2CXZLTruR7_q2PyDaCSDdwTmQ8GJ9Ub7Jb-qJRz5Gien2UByeQPUqLpW1Cg-lpEYdSO3fb66KWAhIS0BSuXE4b9Ph2uZ2OtCmoFMqgt_KnwzvV-dMeepOmASHFgDQWbc9tX_hnGv5qAiPHk4ILMow0--WIqgugWnTVWwIvJezToKMyXqQWyYEfCljbJAwTiA7818JHdflB6MQFwh9dop6gEkx0XujF5WmSqNimXjP98ERrzgF8uyVThdNxNuYPzQUSSxweFxiaUTV1mOXwATc36OJ1QWIBcKhg5JXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYypax_vOwlAOxCVZ0Dz651jongAoBmAsByAsBqg0CSlDIDQHqDRMIsrKx_vOwlAMVgkHDBh37qxKC8A0CiA4JsA7Hj4DzGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAw-_BAEgoxODYyNzc5NjQyGAGyGAkSAu9OGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIu62x_vOwlAMVgkHDBh37qxKCEAEYASAAEgLzbfD_BwE&num=1&cid=CAQS5QEABaugfeiT-UDeFNRkBoD8bDEbT9Mn0NMIEx91uyny1mwc2SqHs7o4p31h-3jE8WTtmlEjuZ4j1ISWzBxeRC20FRQ1yCk1XAv6O_ulGQVxJ_ps7M0gPUEeEOR5lABhR5fW3dIg3JlSBKvzw3tagidGJjFNwNmgkWAQPvvPeqkrrlFcP2WiNNFK785oknUATxrjEPEOlb_W6mzIBGBhSyqoG4psHDJHos4D8Qo3tFadvsxilqBIxcg6VtbtjkB-06uWC11ZR6RKUR3wWZmgNqbeiIFsFQcCy4mflbLpPRDpue5-NdkMGAE&sig=AOD64_3qYN-quvna67FDzClcDGaPxxhFAw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMIu62x_vOwlAMVgkHDBh37qxKCEAEYASAAEgLzbfD_BwE)[Take Profit Trader](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C6pKjOZ8BavusA4KDjeYP-9fKkAiSs-f6hgHo27LC7BWhpvjz0B0QASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTdAU_QqEZimkiwjpbLU7BQc5v2CXZLTruR7_q2PyDaCSDdwTmQ8GJ9Ub7Jb-qJRz5Gien2UByeQPUqLpW1Cg-lpEYdSO3fb66KWAhIS0BSuXE4b9Ph2uZ2OtCmoFMqgt_KnwzvV-dMeepOmASHFgDQWbc9tX_hnGv5qAiPHk4ILMow0--WIqgugWnTVWwIvJezToKMyXqQWyYEfCljbJAwTiA7818JHdflB6MQFwh9dop6gEkx0XujF5WmSqNimXjP98ERrzgF8uyVThdNxNuYPzQUSSxweFxiaUTV1mOXwATc36OJ1QWIBcKhg5JXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYypax_vOwlAOxCVZ0Dz651jongAoBmAsByAsBqg0CSlDIDQHqDRMIsrKx_vOwlAMVgkHDBh37qxKC8A0CiA4JsA7Hj4DzGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAw-_BAEgoxODYyNzc5NjQyGAGyGAkSAu9OGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIu62x_vOwlAMVgkHDBh37qxKCEAEYASAAEgLzbfD_BwE&num=1&cid=CAQS5QEABaugfeiT-UDeFNRkBoD8bDEbT9Mn0NMIEx91uyny1mwc2SqHs7o4p31h-3jE8WTtmlEjuZ4j1ISWzBxeRC20FRQ1yCk1XAv6O_ulGQVxJ_ps7M0gPUEeEOR5lABhR5fW3dIg3JlSBKvzw3tagidGJjFNwNmgkWAQPvvPeqkrrlFcP2WiNNFK785oknUATxrjEPEOlb_W6mzIBGBhSyqoG4psHDJHos4D8Qo3tFadvsxilqBIxcg6VtbtjkB-06uWC11ZR6RKUR3wWZmgNqbeiIFsFQcCy4mflbLpPRDpue5-NdkMGAE&sig=AOD64_3qYN-quvna67FDzClcDGaPxxhFAw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMIu62x_vOwlAMVgkHDBh37qxKCEAEYASAAEgLzbfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVVXsU1JC7YvEoYvekqT3FXstJdJx5QyWcNuK785XiQgi2aXKCJBlJnoQ-g7Ra-F9Ong1BoIPB4C3YsIwIu9Lrttz1Q_N1HrrtX12jeeooXth6YZstxPQXX3eIYIkfjAQ9TTqjD-dgehJj2jVfcAfruTBVepQz39QFdeYr2Ral82vHC1LAZ3T9iPxgf0DUnPLQE1hOaShKqKNMXoYo7LJWNY9fHBwgUqXKrT_DMsalKIlKA30_fwY156lwno4NhKVdKu-MquxAzwpjM0Zaq4KR5dymYURflf7t7gAL6GSwKonZhuEmWTovHf5zUMrAXrkOBpBcO-dwvnS3oSum1CE69782qbfs-IKaQQBGAJVdJvdT77t6E5kYVwtnkJxpt2sbm9PmzWeQg85vgtcH4o25hTf2rMtsIJYcikJIO9QhC9rFOGXmBj8cDQ9u60v8-y48hJ99t8w4oyc3l9aiFkURhchLc83AOamc50I0UtAfPPbcYfm3o7vvp47rjuuIj1TfLmUU1vRgb8tU5WdEy1pXu3v8e8jUJvKRX5Hh4J3GgA5eZuXCM9tKSM1k9NNihiHObntFFRr7m268VJr8F7rtprYwr6OenemwoQascYIV-YwKpdv0q88exGT3sq4sUhBzb43hogFd52ldYeCzDo8Cs3K9fr4mZWpLJNWI60-WlYt2UWJ59Z1NhgR9QwxldKgMh_DT5UjSIUS9beKCYCpBFsRwEbsJP1AaVn7Ntp90gCREMB2Mk5Dw6dy9goHudN5PPHaRThlFTx5tPDYjDfb1a_aXQGN2Fft8YaChgJUcsmWrxglVDWy9Ko8qDFD-ml6300x6pHf1fWXJz3LsDXT0lkgvrYldOLhCOsXAhQ1_As8T3T4Qn7SH4zr3DkXOJerJeBWOBMJarzsWAxI6S6yWnZqjtcneZS98XsP1d2F25XZhudVhpjCFRfhQBY7Alv92TNS9UAtiMb9C2zIYYI5aI1K9YmOSoG0sci9wMBBCUSbrMDEU7aSKg1wG0abK4YO6Vbe4BVm90UPh_jQUu1r7lOYLTUh4gqB_IyfOQ1AuRjtcV1xXlQP6r_4RnBfBZ4VNiXP4HzrutP_AljZ9HxJU2innws7e6sw1baNVOaPArv3F6it2DfEO-fowBd4YqNelE1Cs2vowYRyj4zTTh6JHemDLYPzwSBBgm8yY-QxZ-8KvTr8Uiga2UI5VgIiOrLCi-3PP6tXjfoTaGpwVdsp6MF0zbB4hgUj73qmj472hYZGTFEqsBh09OrNpImtTfZk_XTgtuHMaUJx3bqo7LQ62xqN-2VXTa1YA_g6kh1pOVYqJsBccxeDbZOWv0_3_A3OPyTXxX7sT16oiScgrkOp7rmYQPbSO4eIOGPGud4W6tLJqCmDuN8CE5q0JKdqOBFJQqDu2E081bxW5Lp3ALZl0ntRTC9RFL_Fil3pTK3zeRCTh2jM8EWPhz8vloddP7rL1zUEW-y5qrftTwc8dYk0_YhB5TR8vsoAHw9BruRyzi4KHEDtfWPm19EPREeir0S4lKg4hgFS_dni8ek1oamkHoAshSM3rO9onfNjgg-Zgf_oGxn3dBmaH45FPBWx7i93ROi2zrzjVdZquQg4xFUfPxvqtYhR_VfeUG8MOVzOD1MGgpVHgpP5PtD6mZT4ClyBDJgPMLIx3x1jcIh_Cbx0eKcX5-E_wH52uSeQsXk_ZIsTBskK7jmzu3wfwOuBxOqnktgV-6IwNZlB45qCVR9c_VOb_tEpT-m2m2Wx8tXfj333c3t_BQz22udFOEqmU863nc_PdMShyyCn_qOKZSBD_VtiV9cLtePOzvzaxSNnGMg3mtAH8zZs0HA_lz3Ci30dTnIMHefMrTq1u968v8WOXHX2SRiTu6GIPSC-ce-xRtFyDw8wpqZpt3drmVeHL_VJ1tGflUH3yNspoUwayW5CUuOwtoi291DR5sAYa0Ib3ISHWKRfgfguOjaOspE0BCJs3GI8MyZw3RvbqYzL1qUd0dUFH3fwr_fRuC8msjsgdaVtguIDzEttXkaCKYw87VXqRdU4RmRVS1xtcJ_9YOVuWbMa4G651nFzgPeenQVK_S2ev0FyKpTV3Z2tsiIUlQkqqHCnf0r8kdwPrpE-crtxGv3FK3Tdbe6ZWlM_VWmeDlDLVKaP2UXkdUvmZ9-w2xHFP8KPHEAefbdS2Ocit1LMJ5OqTCJDISll5aaQ-Qoc9Z54Tr12h33hDg6v5vHyGrnj4pk7GXh1m00w8E6qEzUIJvH2MVzEyNqSuW4IU4zBjMKH--BlMFTF10ireFGPrpSAW1ArTdiMtYZ34LUyldOTHCP3iRBeYXSMZgQo49UIhRZ3Op0t8-VGuQDV9JKDswkRnuhZbjls-1KPpMnIctPxxCZAFMrNEjH382Yv8b7X1gkXE5ypS4YclDVbeI0kl_tf3IRMZ9nrwS7ORtZfFIaUsm_9OYDvPQYyI0WE-TGmt7VgmfWGVOvwcNJBd1yVrCKTbsQD-unUQB7yoCTTLKXbxOF_j0qys6-7z3o9QXrujGBTHmFsRYr-Cs_NM29GLeKpygot_4VqAKLMqO9RazqlXoVkS24um-T1fiNDgewN6RsScXBifI19vJEpBfoROskMuR5RBGQ-6wXYZRHwvATW6DynZLA2WMEA_RNe0jf3sHKTaZYAxQeHzExs2DO_z16BveirpFwdE-fProfTWM3f1hc9KOBTxUryHBI-J1LZoYO4JZT1BCyngEsTJC2m7VuN3gLlkcQrVRHXVSVCRMs9yBQ-Hlq7wlnKMokSN3gASn-EKoCJXg&opi=122715837)

**clogin** is an **[expect](https://linux.die.net/man/1/expect)** (1) script to automate the process of logging into a Cisco router, catalyst switch, Extreme switch, Juniper ERX/E-series, Procket Networks, or Redback router. There are complementary scripts for Alteon, Avocent (Cyclades), Bay Networks (nortel), ADC-kentrox EZ-T3 mux, Foundry, HP Procurve Switches and Cisco AGMs, Hitachi Routers, Juniper Networks, MRV optical switch, Netscreen firewalls, Netscaler, Riverstone, Netopia, and Lucent TNT, named **alogin, avologin, blogin, elogin, flogin, fnlogin, hlogin, htlogin, jlogin, mrvlogin, nlogin, nslogin, rivlogin, tlogin,** and **tntlogin,** respectively.

**clogin** reads the *.cloginrc* file for its configuration, then connects and logs into each of the routers specified on the command line in the order listed. Command-line options exist to override some of the directives found in the *.cloginrc* configuration file.

The command-line options are as follows:

**-S**

Save the configuration on exit, if the device prompts at logout time. This only has affect when used with -s.

**-V**

Prints package name and version strings.

**-c**

Command to be run on each router list on the command-line. Multiple commands maybe listed by separating them with semi-colons (;). The argument should be quoted to avoid shell expansion.

**-d**

Enable expect debugging.

**-E**

Specifies a variable to pass through to scripts (-s). For example, the command-line option -Efoo=bar will produce a global variable by the name Efoo with the initial value "bar".

**-e**

Specify a password to be supplied when gaining enable privileges on the **router** (s). Also see the password directive of the *.cloginrc* file.

**-f**

Specifies an alternate configuration file. The default is *$HOME/.cloginrc* .

**-p**

Specifies a password associated with the user specified by the **-u** option, user directive of the *.cloginrc* file, or the Unix username of the user.

**-s**

The filename of an **[expect](https://linux.die.net/man/1/expect)** (1) script which will be sourced after the login is successful and is expected to return control to **clogin,** with the connection to the router intact, when it is done. Note that **clogin** disables *log_user* of **[expect](https://linux.die.net/man/1/expect)** (1) **when -s** is used. Example **script** (s) can be found in share/rancid/*.exp.

**-t**

Alters the timeout interval; the period that **clogin** waits for an individual command to return a prompt or the login process to produce a prompt or failure. The argument is in seconds.

**-u**

Specifies the username used when prompted. The command-line option overrides any user directive found in *.cloginrc* . The default is the current Unix username.

**-v**

Specifies a vty password, that which is prompted for upon connection to the router. This overrides the vty password of the *.cloginrc* file's password directive.

**-w**

Specifies the username used if prompted when gaining enable privileges. The command-line option overrides any user or enauser directives found in *.cloginrc* . The default is the current Unix username.

**-x**

Similar to the **-c** option; **-x** specifies a file with commands to run on each of the routers. The commands must not expect additional input, such as 'copy rcp startup-config' does. For example:
: 
  ```
  show version
  show logging
  ```

**-y**

Specifies the encryption algorithm for use with the **[ssh](https://linux.die.net/man/1/ssh)** (1) -c option. The default encryption type is often not supported. See the **[ssh](https://linux.die.net/man/1/ssh)** (1) man page for details. The default is 3des.

## Returns

If the login script fails for any of the devices on the command-line, the exit value of the script will be non-zero and the value will be the number of failures.

## Environment

**clogin** recognizes the following environment variables.

**CISCO_USER**
: Overrides the user directive found in the *.cloginrc* file, but may be overridden by the **-u** option.

**CLOGIN**

**clogin** will not change the banner on your xterm window if this includes the character 'x'.
**CLOGINRC**
: Specifies an alternative location for the *.cloginrc* file, like the **-f** option.

**HOME**

Normally set by **[login](https://linux.die.net/man/1/login)** (1) to the user's home directory, HOME is used by **clogin** to locate the *.cloginrc* configuration file.

## Files

*$HOME/.cloginrc* Configuration file.

## See Also

**[cloginrc](https://linux.die.net/man/5/cloginrc)** (5), **[expect](https://linux.die.net/man/1/expect)** (1)

## Caveats

**clogin** expects CatOS devices to have a prompt which includes a '>', such as "router> (enable)". It uses this to determine, for example, whether the command to disable the pager is "set length 0" or "term length 0".

The HP Procurve switches that are Foundry OEMs use flogin, not hlogin.

The Extreme is supported by **clogin,** but it has no concept of an "enabled" privilege level. You must set autoenable for these devices in your *.cloginrc* .

The -S option is a recent addition, it may not be supported in all of the login scripts or for every target device.

## Bugs

Do not use greater than (>) or pound sign (#) in device banners. These are the normal terminating characters of device prompts and the login scripts need to locate the initial prompt. Afterward, the full prompt is collected and makes a more precise match so that the scripts know when the device is ready for the next command.

All these login scripts for separate devices should be rolled into one. This goal is exceedingly difficult.

The HP Procurve switch, Motorola BSR, and Cisco AGM CLIs rely heavily upon terminal escape codes for cursor/screen manipulation and assumes a vt100 terminal type. They do not provide a way to set a different terminal type or adjust this behavior. The resulting escape codes make automating interaction with these devices very difficult or impossible. Thus bin/hpuifilter, which must be found in the user's PATH, is used by hlogin to filter these escape sequences. While this works for rancid's collection, there are side effects for interactive logins via hlogin; most of which are formatting annoyances that may be remedied by typing CTRL-R to reprint the current line.

WARNING: repeated ssh login failures to HP Procurves cause the switch's management interface to lock-up (this includes snmp, ping) and sometimes it will crash. This is with the latest firmware; 5.33 at the time of this writing.