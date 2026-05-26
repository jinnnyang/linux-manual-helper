---
title: flow-capture(1) - Linux man page
source: "https://linux.die.net/man/1/flow-capture"
---

# flow-capture(1) - Linux man page

## Name

flow-capture - Manage storage of flow file archives by expiring old data.

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[Now Withdraw  
Without Waiting](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CpfrjPZ8BaobnCrSWjeYP38PG0AiSs-f6hgHo27LC7BXA0qKvkQ4QASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTjAU_QzbTUMlvLHfy88_Ij_OWnpUPCIYrS6scc4t31kJg25e-Zw-QTb4aET3JQY5dV2g7QE9tuxmGpaLlRpM1WXhgo8AVGsWZwc1waj2mVOKvYlFZzd_YtgN0pSJYuvUkFkAEE9taAelM9L0WJDBqM6wSmLYJyzhg5sFtRpOYLln_jVJo8WqshDCTB6k08PZJqNqJTGBp91vvXW0bzZ96mcvtA7kX6Tciqol1MmyAdehTFsQvVj8gjoUhyN_fZMjin1kxNg4HGSUUxJwxo3zhd3NXZ7R5pMKoaLYe63LY9uABmxL1lwATc36OJ1QWIBcKhg5JXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAfYtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY2N2rgPSwlAOxCVZ0Dz651jongAoBmAsByAsBqg0CSlDIDQHqDRMIrYCtgPSwlAMVNEvDBh3foRGK8A0CiA4JsA7Hj4DzGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXBggBOAFIAaoYFwkAAAAA4Cn1QBIKMTg2Mjc3OTY0MhgBshgJEgLvThgBIgEA0BgB6BgBgBkDwhkCCAE&ae=1&gclid=EAIaIQobChMIxvmsgPSwlAMVNEvDBh3foRGKEAEYASAAEgKy-PD_BwE&num=1&cid=CAQS0gEABaugfQDeLgvXDE0yhdcUP950M0QBYKff1lbMznx-IR8ofWf97CEFAkUETnELveMRQWW0hRBL5bPZD25vcyq4e6VfW8Mt8n34f0YvWmOIqya4Dh9YC0D4MfsEb-H6wBLMyVQgbMYUmS_TAe6kqjfrdfbkKnRbEd53bpWcU0ZNqeF5T7-m2tkp_EXVur3h80XB_2Pa1NkDHfuSXyESKnzYaBaoUAJ9maHVRnzyvnTg1dK_nW6KnmSIKTGrzt6Nyz-zMf0WmbeDG8TuK5GhZaAC8tYYAQ&sig=AOD64_3BL6NRlfuNjEpjbipgp6OBzc37jg&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgbraid%3D0AAAAAoawgPZ4dQo0D0FLBybqHXQ296kE8%26gc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMIxvmsgPSwlAMVNEvDBh3foRGKEAEYASAAEgKy-PD_BwE)[Try our 40% off challenge. End of day  
drawdown, use a trade copier, & no  
activation fee.](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CpfrjPZ8BaobnCrSWjeYP38PG0AiSs-f6hgHo27LC7BXA0qKvkQ4QASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTjAU_QzbTUMlvLHfy88_Ij_OWnpUPCIYrS6scc4t31kJg25e-Zw-QTb4aET3JQY5dV2g7QE9tuxmGpaLlRpM1WXhgo8AVGsWZwc1waj2mVOKvYlFZzd_YtgN0pSJYuvUkFkAEE9taAelM9L0WJDBqM6wSmLYJyzhg5sFtRpOYLln_jVJo8WqshDCTB6k08PZJqNqJTGBp91vvXW0bzZ96mcvtA7kX6Tciqol1MmyAdehTFsQvVj8gjoUhyN_fZMjin1kxNg4HGSUUxJwxo3zhd3NXZ7R5pMKoaLYe63LY9uABmxL1lwATc36OJ1QWIBcKhg5JXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAfYtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY2N2rgPSwlAOxCVZ0Dz651jongAoBmAsByAsBqg0CSlDIDQHqDRMIrYCtgPSwlAMVNEvDBh3foRGK8A0CiA4JsA7Hj4DzGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXBggBOAFIAaoYFwkAAAAA4Cn1QBIKMTg2Mjc3OTY0MhgBshgJEgLvThgBIgEA0BgB6BgBgBkDwhkCCAE&ae=1&gclid=EAIaIQobChMIxvmsgPSwlAMVNEvDBh3foRGKEAEYASAAEgKy-PD_BwE&num=1&cid=CAQS0gEABaugfQDeLgvXDE0yhdcUP950M0QBYKff1lbMznx-IR8ofWf97CEFAkUETnELveMRQWW0hRBL5bPZD25vcyq4e6VfW8Mt8n34f0YvWmOIqya4Dh9YC0D4MfsEb-H6wBLMyVQgbMYUmS_TAe6kqjfrdfbkKnRbEd53bpWcU0ZNqeF5T7-m2tkp_EXVur3h80XB_2Pa1NkDHfuSXyESKnzYaBaoUAJ9maHVRnzyvnTg1dK_nW6KnmSIKTGrzt6Nyz-zMf0WmbeDG8TuK5GhZaAC8tYYAQ&sig=AOD64_3BL6NRlfuNjEpjbipgp6OBzc37jg&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgbraid%3D0AAAAAoawgPZ4dQo0D0FLBybqHXQ296kE8%26gc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMIxvmsgPSwlAMVNEvDBh3foRGKEAEYASAAEgKy-PD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CpfrjPZ8BaobnCrSWjeYP38PG0AiSs-f6hgHo27LC7BXA0qKvkQ4QASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTjAU_QzbTUMlvLHfy88_Ij_OWnpUPCIYrS6scc4t31kJg25e-Zw-QTb4aET3JQY5dV2g7QE9tuxmGpaLlRpM1WXhgo8AVGsWZwc1waj2mVOKvYlFZzd_YtgN0pSJYuvUkFkAEE9taAelM9L0WJDBqM6wSmLYJyzhg5sFtRpOYLln_jVJo8WqshDCTB6k08PZJqNqJTGBp91vvXW0bzZ96mcvtA7kX6Tciqol1MmyAdehTFsQvVj8gjoUhyN_fZMjin1kxNg4HGSUUxJwxo3zhd3NXZ7R5pMKoaLYe63LY9uABmxL1lwATc36OJ1QWIBcKhg5JXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAfYtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY2N2rgPSwlAOxCVZ0Dz651jongAoBmAsByAsBqg0CSlDIDQHqDRMIrYCtgPSwlAMVNEvDBh3foRGK8A0CiA4JsA7Hj4DzGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXBggBOAFIAaoYFwkAAAAA4Cn1QBIKMTg2Mjc3OTY0MhgBshgJEgLvThgBIgEA0BgB6BgBgBkDwhkCCAE&ae=1&gclid=EAIaIQobChMIxvmsgPSwlAMVNEvDBh3foRGKEAEYASAAEgKy-PD_BwE&num=1&cid=CAQS0gEABaugfQDeLgvXDE0yhdcUP950M0QBYKff1lbMznx-IR8ofWf97CEFAkUETnELveMRQWW0hRBL5bPZD25vcyq4e6VfW8Mt8n34f0YvWmOIqya4Dh9YC0D4MfsEb-H6wBLMyVQgbMYUmS_TAe6kqjfrdfbkKnRbEd53bpWcU0ZNqeF5T7-m2tkp_EXVur3h80XB_2Pa1NkDHfuSXyESKnzYaBaoUAJ9maHVRnzyvnTg1dK_nW6KnmSIKTGrzt6Nyz-zMf0WmbeDG8TuK5GhZaAC8tYYAQ&sig=AOD64_3BL6NRlfuNjEpjbipgp6OBzc37jg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgbraid%3D0AAAAAoawgPZ4dQo0D0FLBybqHXQ296kE8%26gc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMIxvmsgPSwlAMVNEvDBh3foRGKEAEYASAAEgKy-PD_BwE)[Take Profit Trader](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CpfrjPZ8BaobnCrSWjeYP38PG0AiSs-f6hgHo27LC7BXA0qKvkQ4QASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTjAU_QzbTUMlvLHfy88_Ij_OWnpUPCIYrS6scc4t31kJg25e-Zw-QTb4aET3JQY5dV2g7QE9tuxmGpaLlRpM1WXhgo8AVGsWZwc1waj2mVOKvYlFZzd_YtgN0pSJYuvUkFkAEE9taAelM9L0WJDBqM6wSmLYJyzhg5sFtRpOYLln_jVJo8WqshDCTB6k08PZJqNqJTGBp91vvXW0bzZ96mcvtA7kX6Tciqol1MmyAdehTFsQvVj8gjoUhyN_fZMjin1kxNg4HGSUUxJwxo3zhd3NXZ7R5pMKoaLYe63LY9uABmxL1lwATc36OJ1QWIBcKhg5JXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAfYtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY2N2rgPSwlAOxCVZ0Dz651jongAoBmAsByAsBqg0CSlDIDQHqDRMIrYCtgPSwlAMVNEvDBh3foRGK8A0CiA4JsA7Hj4DzGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXBggBOAFIAaoYFwkAAAAA4Cn1QBIKMTg2Mjc3OTY0MhgBshgJEgLvThgBIgEA0BgB6BgBgBkDwhkCCAE&ae=1&gclid=EAIaIQobChMIxvmsgPSwlAMVNEvDBh3foRGKEAEYASAAEgKy-PD_BwE&num=1&cid=CAQS0gEABaugfQDeLgvXDE0yhdcUP950M0QBYKff1lbMznx-IR8ofWf97CEFAkUETnELveMRQWW0hRBL5bPZD25vcyq4e6VfW8Mt8n34f0YvWmOIqya4Dh9YC0D4MfsEb-H6wBLMyVQgbMYUmS_TAe6kqjfrdfbkKnRbEd53bpWcU0ZNqeF5T7-m2tkp_EXVur3h80XB_2Pa1NkDHfuSXyESKnzYaBaoUAJ9maHVRnzyvnTg1dK_nW6KnmSIKTGrzt6Nyz-zMf0WmbeDG8TuK5GhZaAC8tYYAQ&sig=AOD64_3BL6NRlfuNjEpjbipgp6OBzc37jg&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgbraid%3D0AAAAAoawgPZ4dQo0D0FLBybqHXQ296kE8%26gc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMIxvmsgPSwlAMVNEvDBh3foRGKEAEYASAAEgKy-PD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUo_rBAkDb_w00Lv8IBAPrMk4_vb68pnbKjnBPmGu6m52x5ymFNxu_hhOWAAh_RfT0j0wrFbJoqTNj_utvZwAnCJkLlOUXY7N6lyHyAGfqYLcL66Lqplm4juTot0MGyWL7oSaCk3vKKz2bi-SUVHWaOEprbJe0hKrSJJGCo486uTUykTr03iVSGsxmaOXTgyCUeyyr22tui-1dcOR6upmUxpkLwgu21kAbWyuE9Aurqx5Az91ETlHehgiHgRz11lI9dKQrOA-zRVnSIdSd2n06G3UzUMOdlVYVOcWMPBoLpA8X7LWefhZnxT37aEVNc5QNgKyQXH89RS6xuN9g8QtMg14_y65LYq2TDh9ZcC7_l6xW4wy-a1WBY2_Vzx_BBku2Ff45JvUG5VJ2LWa6Hn_xgg70puga37ru4XJAJw_3b52bF6t9XvbJV3RyLygzyExkfiQwsz7jHj43Oqm4pL3vVgY7N0CIQ02zuKn7-wrU5nF0G63WAxPJUgfmKO-E45zWI2fep398lBd_SR0ARaxXYo96vSalrD4O5EqgiLKTlI1K-4UMSMu5dilMEqUK-gsBMTDtI96uveznrZ_-n7R-EIkLyY0YMkFfUyVc1pmMmCmrlkVUYx3vdIdxJMLquxbMuzdXXNM33_gMCa3nS85-2uJ5E2hOmdoNo-347YjfeiWYzI3FOj8D_shOc_ps_bnYIIIoY7PHlVXucvbMsKWVOLnIP3KocNphyNreIwoYyxxhodf_oB8adl8H_SwUHe55uJO-hKcQxbu0gStvFtBz8n6Zgwkrvm8_yS9r51MORsOfgZ5DwgQGbLF6pFGibeScbQpJfq98vow3805nutUWXk75uImAUh9-jAiTM9pRiuObe6Fy9nrLXlUUnApfaaCrx0V4a_HIsu897ALOPLzHUnXSJk5iNAAo2tnq0-ZMQLgrQslS1BpDRdj-pf-93HQv0FPCbphHtKmTmgXSTQZpSA0j3LRSulICLdFfSwXO2l1tENnX8OWBgkq7g4HIg0cC-IKskuLGJO7Z2slCjqMvTKKgmmkSp8KqTIxDHVR7OUPR2dNkPOBLU1m9DHrx_YU4yBqhDmF06PJOn7tQcKqSPAOYsrVe6AOPipy-QACaxmrfzfhg6OHlMK9S9GREgnhJLmxNl7-TAHA7vMX_o4vhkJAk-IwSRYoA6dLvqrQjLL9y-kblFtOx-pyMjlIcYpSTe2QGEe3qLPHeMPg6gO0BSaLKzGGmOqHmAaFKuFTWqsh7GQ8VXVmnz9AaXLvC6pH-WSMYkGUIkc50rd0uFKWleCEbht3JrZHOb-8j3SsjY5xCFrYqfhy1rtk6tvLXbHVAjvpiP7uhzPDzNaSVQH7iu9hfvZ8EbBl0I62XjxlWaJtl0sgo2Iax5cobOqSkdSmXuCtoHxSDXw8YjWWaCrnpWgtCXmBMti0_oArSRzPvYxK7NfAoDDgtHMc_dVpc0P6luqyDZSpJFxX29h9NTKS0u1olzOxejWWvsVRfFEFHuh-7inSmDTuEKcbr-sfHJoACNH8WC_NSW60z2v-8w8RziIMCdrDweOZgjs3apBEPzdadnZBODxw08-uPjXUlI5AeIi3CsRorHW5ZwFI46BbMFZ1MhR5aWkfgsbVZi5cgsmzS5RFIn59Xrh0cO7aOt6UsgGw-6g8i-r--vV0OQqZ55Uf3ziilPy0GNESpZyrU602GxUhBmRk_NNTlWpxatgBG-mdA65DP5xbit1uX5FqRqXLd7xSM5bxvvS8S3O_5LKeuIqYYqTNCLA536flgr08lrCWlwXHdgGvp-pbQa15MipOdJCowlaZGTfUxk2R8MIhRSgxvT9mNLZUd6Kv94O7kG_z9UUqndRhkrtb-ik-Q3OeCQwQqotL56rqGCRbQlEjAL8H35bS9ONO_TgglWtmz78o5BNQrIDHv3HsVCNjmjlXpeq9lGl82330VxYsuI5fTU7HefRWgK3vfoEe5Rd641Hk43z-m4owtL6GUQzw9JXwI-Ry2jCpETVaTt-j6KOUvQrZqBsTxvv99oPQ5j0cVE34WRxpAu_v0ww9lA5Ok8pgP9Ig6ttywCAMt-3PueJUbML7v7YcY69eV4xQDfLBQ8JYI88XIhDqniYinv078ce_iHS9-Kb_iv0nmjxOBVtUXVp67QxPYRCHHUGyeVp7v76grtYdldUSCH4W4dbJsiNxmdgY8S-5nIS6FLfeGj3YEeQa1XfAVb8wIzJtUk3O-pA1J_wXpzpaBXFznp98aEf7viPO1FuNEN5xvbixKuBPdtakYMz7rIqWSITcGc-vmNdc2Q8avou_aIxFRAeRniHRHkZjrWWbCDesQoDuhDBIc-tQcRFsiQ46ADjjjbzwdPCUd3UIbvQEAcTx_rkeNXIImuylCS2lRuu35ywcF1TgtWyGByledT-K6pQ2ewSJSWa9spYwdbaURxuPynHVj9r4ZRVJTLfvODiEBSjIHMmVoIgQ99VqBV&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQAl7tggDxVMEL5jAETOzwJlyf7Ij0N4PJMGwaJ65A628_LrhkdMaYY6ulsodXLFKg2CxeMCD85PAeodzFfUDW67YQ41Q)

**flow-capture** [ **-hu** ] [ **-b** *big|little* ] [ **-C** *comment* ] [ **-c** *flow_clients* ] [ **-d** *debug_level* ] [ **-D** *daemonize* ] [ **-e** *expire_count* ] [ **-f** *filter_fname* ] [ **-F** *filter_definition* ] [ **-E** *expire_size* ] [ **-n** *rotations* ] [ **-N** *nesting_level* ] [ **-p** *pidfile* ] [ **-R** *rotate_program* ] [ **-S** *stat_interval* ] [ **-t** *tag_fname* ] [ **-T** *active_def* **|** *active_def,active_def...* ] [ **-V** *pdu_version* ] [ **-z** *z_level* ] **-w** *workdir* [ **-x** *xlate_fname* ] [ **-X** *xlate_definition* ] *localip/remoteip/port*

## Description

The **flow-capture** utility will receive and store NetFlow exports to disk. The flow files are rotated *rotations* times per day and expiration of old flow files can be configured by number of files or total space utilization. Files are stored in *workdir* and can optionally be stored in additional levels of directories. Active files created by **flow-capture** begin with 'tmp'. Files that are complete begin with 'ft'.

When the *remoteip* is configured only flows from that exporter will be processed, this is the most secure and recommended configuration. When the *localip* is configured **flow-capture** will only process flows sent to the *localip* IP address. If *remoteip* is 0 (not configured) flows from any source IP address are accepted. Multiple non aggregated PDU versions may be accepted at once to support Cisco's Catalyst 6500 NetFlow implementation which exports from both the supervisor and MSFC with the same IP address and same port but different export versions. In this case the exports will be stored in the format specified by *pdu_version* or whichever export type is received first.

NetFlow exports are UDP and do not employ congestion control or a retransmission mechanism. If the server flow-capture is configured on is too busy, or the network is congested or lossy NetFlow exports will be lost. An estimate of lost flows is recorded in the flow files, and logged via syslog. Most servers will provide a count of dropped packets due to full socket buffers via the **netstat** utility. For example **netstat -s | grep full** will provide a count of UDP packets dropped due to full socket buffers. If this is a persistent occurrence either **flow-capture** will need a larger server or the compression level should be decreased with -z.

A SIGHUP signal will cause **flow-capture** to close the current file and create a new one.

A SIGQUIT or SIGTERM signal will cause **flow-capture** to close the current file and exit.

## Options

**-b** *big* **|** *little*

: Byte order of output.

**-c** *flow_clients*
: Enable *flow_clients* TCP clients. When libwrap is available the client must be in a permit list for the service flow-capture-client.

**-C** *Comment*
: Add a comment.

**-d** *debug_level*
: Enable debugging.

**-e** *expire_count*
: Retain the maximum number of files so that the total file count is less than *expire_count* . Defaults to 0 (do not expire).

**-E** *expire_size*
: Retain the maximum number of files so that the total storage is less than *expire_size* . The letters b,K,M,G can be used as multipliers, ie 16 Megabytes is 16M. Default to 0 (do not expire).

**-f** *filter_fname*
: Filter list filename. Defaults to */etc/flow-tools/cfg/filter* .

**-F** *filter_definition*
: Select the active definition. Defaults to default.

**-h**

Display help.
**-n** *rotations*
: Configure the number of times flow-capture will create a new file per day. The default is 95, or every 15 minutes.

**-N** *nesting_level*
: Configure the nesting level for storing flow files. The default is 0. -3 YYYY/YYYY-MM/YYYY-MM-DD/flow-file -2 YYYY-MM/YYYY-MM-DD/flow-file -1 YYYY-MM-DD/flow-file 0 flow-file 1 YYYY/flow-file 2 YYYY/YYYY-MM/flow-file 3 YYYY/YYYY-MM/YYYY-MM-DD/flow-file

**-p** *pidfile*
: Configure the process ID file. Use - to disable pid file creation.

**-R** *rotate_program*
: Execute *rotate_program* with the first argument as the flow file name after rotating it.

**-S** *stat_interval*
: When configured **flow-capture** will log a timestamped message every *stat_interval* minutes indicating counters such as the number of flows received, packets processed, and lost flows.

**-t** *tag_fname*
: Load tags from *tag_name*

**-T** *active_def* **|** *active_def,active_def...*
: Use *active_def* as the active tag **definition** (s).

**-u**

Preserve inherited umask. By default the umask will be set to 0022.
**-V** *pdu_version*
: 
  Use *pdu_version* format output.
  
  ```
  1    NetFlow version 1 (No sequence numbers, AS, or mask)
  5    NetFlow version 5
  6    NetFlow version 6 (5+ Encapsulation size)
  7    NetFlow version 7 (Catalyst switches)
  8.1  NetFlow AS Aggregation
  8.2  NetFlow Proto Port Aggregation
  8.3  NetFlow Source Prefix Aggregation
  8.4  NetFlow Destination Prefix Aggregation
  8.5  NetFlow Prefix Aggregation
  8.6  NetFlow Destination (Catalyst switches)
  8.7  NetFlow Source Destination (Catalyst switches)
  8.8  NetFlow Full Flow (Catalyst switches)
  8.9  NetFlow ToS AS Aggregation
  8.10 NetFlow ToS Proto Port Aggregation
  8.11 NetFlow ToS Source Prefix Aggregation
  8.12 NetFlow ToS Destination Prefix Aggregation
  8.13 NetFlow ToS Prefix Aggregation
  8.14 NetFlow ToS Prefix Port Aggregation
  1005 Flow-Tools tagged version 5
  ```

**-w** *workdir*
: Work in *workdir* .

**-x** *xlate_fname*
: Translation config file name. Defaults to */etc/flow-tools/cfg/xlate.c fg*

**-X** *xlate_definition*
: Translation definition. Defaults to default.

**-z** *z_level*
: Configure compression level to *z_level* . 0 is disabled (no compression), 9 is highest compression.

## Examples

Receive flows from the exporter at 10.0.0.1 port 9800. Maintain 5 Gigabytes of flow files in /flows/krc4. Mask the source and destination IP addresses contained in the flow exports with 255.255.248.0.

**flow-capture -w /flows/krc4 -m 255.255.248.0 -E5G 0/10.0.0.1/9800**

Receive flows from any exporter on port 9800. Do not perform any flow file space management. Store the exports in /flows/krc4. Emit a stat log message every 5 minutes.

**flow-capture -w /flows/krc4 0/0/9800 -S5**

## Bugs

Empty directories are not removed.

## Files

Configuration files: Tag - */etc/flow-tools/cfg/tag.cfg* . Filter - */etc/flow-tools/cfg/filter.cfg* . Xlate - */etc/flow-tools/cfg/xlate.cfg* .

## Author

Mark Fullmer <[maf@splintered.net](mailto:maf@splintered.net)>

## See Also

**[flow-tools](https://linux.die.net/man/1/flow-tools)** (1)