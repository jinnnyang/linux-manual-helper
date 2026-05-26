---
title: qmod(1) - Linux man page
source: "https://linux.die.net/man/1/qmod"
---

# qmod(1) - Linux man page

## Name

qmod - modify a Sun Grid Engine queue and running job

## Syntax

**qmod** [ **options** ] [ **wc_job_range_list** | **wc_queue_list** ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CEt2kAQwCavbiNvnGgeAPyaeisQSBxK-HhgG_ire65xStnIWTlg4QASCHifUBYImLxIT0E6ABjIGZgj7IAQGoAwHIA0iqBOEBT9B0KVPfh4qx0CI5Njvao9ESLxYUqh9shzdsRXC9-wviJIAvHMR2QL_LuyBDzImXDAA_MuQwGay2vvyfGg7ilbVEsmt0_-ST2e2qQ2Vfj3n1wp3GBMq7qurH8qtvtbkIOPCQymLMHR8SY4dxr8LF66EPKGl0bHT717MN96JSkO4Ra1HU61CTwQaE6CeJ5_vOfLtwXphl2kRJ1Ir8PQsbmsP_QoIByWKpPrH_qiQ0YKea77zoKtz6xtwLOkPQLPOkwCI7aLAoc41hnVgtEfqQWcr6vA7xoYBhOn9DiZk3eBVawATkzuzupgWIBdvq9K5UoAYugAeMuenhGKgHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8dHf3duxlAOxCYh9zSeMR5m4gAoBmAsByAsBqg0CSlDIDQHqDRMI_erf3duxlAMVeWMABh3JkyhG8A0CiA4J2BMNiBQB0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAKA340ASCjE4NjI3Nzk2NDIYAbIYCRICsV8YLiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMItuff3duxlAMVeWMABh3JkyhGEAEYASAAEgLNmPD_BwE&num=1&cid=CAQS9QEABaugfXIxKDWVz85sy1iwTazi3O3nFDiGFNsmfp-D1og61R04uGpDu7g3QxVzJo2NfAPT1Xdgtq2a0bM-nKhQzh0fCgRQNWm9mDfjv1WB6XfgnOiIyepVzKubT9BDEeckCPluVOFyCtNnZU4S8lr4IZT8jnCRWSzW-WSCJC4YI9HkrCEnaoFv3LerCSOUbT1ht_0mQceFCBrBbHoUBXo9_tNZ3GGPNxYpHqhHaTINCUjX8CpuQ2MCgCj5tJi3QVxNJMD8xc7JY-H_5ti2bP9_VwjNdAIOL2WHkOz8je_Yxvdu0lW9489ve6R-2HtAHtcsKILxXBgB&sig=AOD64_2RJL2GaKJh0vnYn5ACiWvKJLB_9Q&client=ca-pub-5823754184406795&rf=1&nb=19&adurl=https://www.geelark.com/features/geelark-ai/%3Finvite_code%3DGGENREM%26gad_source%3D5%26gad_campaignid%3D22646961499%26gclid%3DEAIaIQobChMItuff3duxlAMVeWMABh3JkyhGEAEYASAAEgLNmPD_BwE)[AI Video  
Editing  
Tools](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CEt2kAQwCavbiNvnGgeAPyaeisQSBxK-HhgG_ire65xStnIWTlg4QASCHifUBYImLxIT0E6ABjIGZgj7IAQGoAwHIA0iqBOEBT9B0KVPfh4qx0CI5Njvao9ESLxYUqh9shzdsRXC9-wviJIAvHMR2QL_LuyBDzImXDAA_MuQwGay2vvyfGg7ilbVEsmt0_-ST2e2qQ2Vfj3n1wp3GBMq7qurH8qtvtbkIOPCQymLMHR8SY4dxr8LF66EPKGl0bHT717MN96JSkO4Ra1HU61CTwQaE6CeJ5_vOfLtwXphl2kRJ1Ir8PQsbmsP_QoIByWKpPrH_qiQ0YKea77zoKtz6xtwLOkPQLPOkwCI7aLAoc41hnVgtEfqQWcr6vA7xoYBhOn9DiZk3eBVawATkzuzupgWIBdvq9K5UoAYugAeMuenhGKgHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8dHf3duxlAOxCYh9zSeMR5m4gAoBmAsByAsBqg0CSlDIDQHqDRMI_erf3duxlAMVeWMABh3JkyhG8A0CiA4J2BMNiBQB0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAKA340ASCjE4NjI3Nzk2NDIYAbIYCRICsV8YLiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMItuff3duxlAMVeWMABh3JkyhGEAEYASAAEgLNmPD_BwE&num=1&cid=CAQS9QEABaugfXIxKDWVz85sy1iwTazi3O3nFDiGFNsmfp-D1og61R04uGpDu7g3QxVzJo2NfAPT1Xdgtq2a0bM-nKhQzh0fCgRQNWm9mDfjv1WB6XfgnOiIyepVzKubT9BDEeckCPluVOFyCtNnZU4S8lr4IZT8jnCRWSzW-WSCJC4YI9HkrCEnaoFv3LerCSOUbT1ht_0mQceFCBrBbHoUBXo9_tNZ3GGPNxYpHqhHaTINCUjX8CpuQ2MCgCj5tJi3QVxNJMD8xc7JY-H_5ti2bP9_VwjNdAIOL2WHkOz8je_Yxvdu0lW9489ve6R-2HtAHtcsKILxXBgB&sig=AOD64_2RJL2GaKJh0vnYn5ACiWvKJLB_9Q&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.geelark.com/features/geelark-ai/%3Finvite_code%3DGGENREM%26gad_source%3D5%26gad_campaignid%3D22646961499%26gclid%3DEAIaIQobChMItuff3duxlAMVeWMABh3JkyhGEAEYASAAEgLNmPD_BwE)[Open](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CEt2kAQwCavbiNvnGgeAPyaeisQSBxK-HhgG_ire65xStnIWTlg4QASCHifUBYImLxIT0E6ABjIGZgj7IAQGoAwHIA0iqBOEBT9B0KVPfh4qx0CI5Njvao9ESLxYUqh9shzdsRXC9-wviJIAvHMR2QL_LuyBDzImXDAA_MuQwGay2vvyfGg7ilbVEsmt0_-ST2e2qQ2Vfj3n1wp3GBMq7qurH8qtvtbkIOPCQymLMHR8SY4dxr8LF66EPKGl0bHT717MN96JSkO4Ra1HU61CTwQaE6CeJ5_vOfLtwXphl2kRJ1Ir8PQsbmsP_QoIByWKpPrH_qiQ0YKea77zoKtz6xtwLOkPQLPOkwCI7aLAoc41hnVgtEfqQWcr6vA7xoYBhOn9DiZk3eBVawATkzuzupgWIBdvq9K5UoAYugAeMuenhGKgHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8dHf3duxlAOxCYh9zSeMR5m4gAoBmAsByAsBqg0CSlDIDQHqDRMI_erf3duxlAMVeWMABh3JkyhG8A0CiA4J2BMNiBQB0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAKA340ASCjE4NjI3Nzk2NDIYAbIYCRICsV8YLiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMItuff3duxlAMVeWMABh3JkyhGEAEYASAAEgLNmPD_BwE&num=1&cid=CAQS9QEABaugfXIxKDWVz85sy1iwTazi3O3nFDiGFNsmfp-D1og61R04uGpDu7g3QxVzJo2NfAPT1Xdgtq2a0bM-nKhQzh0fCgRQNWm9mDfjv1WB6XfgnOiIyepVzKubT9BDEeckCPluVOFyCtNnZU4S8lr4IZT8jnCRWSzW-WSCJC4YI9HkrCEnaoFv3LerCSOUbT1ht_0mQceFCBrBbHoUBXo9_tNZ3GGPNxYpHqhHaTINCUjX8CpuQ2MCgCj5tJi3QVxNJMD8xc7JY-H_5ti2bP9_VwjNdAIOL2WHkOz8je_Yxvdu0lW9489ve6R-2HtAHtcsKILxXBgB&sig=AOD64_2RJL2GaKJh0vnYn5ACiWvKJLB_9Q&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.geelark.com/features/geelark-ai/%3Finvite_code%3DGGENREM%26gad_source%3D5%26gad_campaignid%3D22646961499%26gclid%3DEAIaIQobChMItuff3duxlAMVeWMABh3JkyhGEAEYASAAEgLNmPD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CEt2kAQwCavbiNvnGgeAPyaeisQSBxK-HhgG_ire65xStnIWTlg4QASCHifUBYImLxIT0E6ABjIGZgj7IAQGoAwHIA0iqBOEBT9B0KVPfh4qx0CI5Njvao9ESLxYUqh9shzdsRXC9-wviJIAvHMR2QL_LuyBDzImXDAA_MuQwGay2vvyfGg7ilbVEsmt0_-ST2e2qQ2Vfj3n1wp3GBMq7qurH8qtvtbkIOPCQymLMHR8SY4dxr8LF66EPKGl0bHT717MN96JSkO4Ra1HU61CTwQaE6CeJ5_vOfLtwXphl2kRJ1Ir8PQsbmsP_QoIByWKpPrH_qiQ0YKea77zoKtz6xtwLOkPQLPOkwCI7aLAoc41hnVgtEfqQWcr6vA7xoYBhOn9DiZk3eBVawATkzuzupgWIBdvq9K5UoAYugAeMuenhGKgHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8dHf3duxlAOxCYh9zSeMR5m4gAoBmAsByAsBqg0CSlDIDQHqDRMI_erf3duxlAMVeWMABh3JkyhG8A0CiA4J2BMNiBQB0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAKA340ASCjE4NjI3Nzk2NDIYAbIYCRICsV8YLiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMItuff3duxlAMVeWMABh3JkyhGEAEYASAAEgLNmPD_BwE&num=1&cid=CAQS9QEABaugfXIxKDWVz85sy1iwTazi3O3nFDiGFNsmfp-D1og61R04uGpDu7g3QxVzJo2NfAPT1Xdgtq2a0bM-nKhQzh0fCgRQNWm9mDfjv1WB6XfgnOiIyepVzKubT9BDEeckCPluVOFyCtNnZU4S8lr4IZT8jnCRWSzW-WSCJC4YI9HkrCEnaoFv3LerCSOUbT1ht_0mQceFCBrBbHoUBXo9_tNZ3GGPNxYpHqhHaTINCUjX8CpuQ2MCgCj5tJi3QVxNJMD8xc7JY-H_5ti2bP9_VwjNdAIOL2WHkOz8je_Yxvdu0lW9489ve6R-2HtAHtcsKILxXBgB&sig=AOD64_2RJL2GaKJh0vnYn5ACiWvKJLB_9Q&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.geelark.com/features/geelark-ai/%3Finvite_code%3DGGENREM%26gad_source%3D5%26gad_campaignid%3D22646961499%26gclid%3DEAIaIQobChMItuff3duxlAMVeWMABh3JkyhGEAEYASAAEgLNmPD_BwE)[Create engaging content  
faster using AI-powered  
templates.](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CEt2kAQwCavbiNvnGgeAPyaeisQSBxK-HhgG_ire65xStnIWTlg4QASCHifUBYImLxIT0E6ABjIGZgj7IAQGoAwHIA0iqBOEBT9B0KVPfh4qx0CI5Njvao9ESLxYUqh9shzdsRXC9-wviJIAvHMR2QL_LuyBDzImXDAA_MuQwGay2vvyfGg7ilbVEsmt0_-ST2e2qQ2Vfj3n1wp3GBMq7qurH8qtvtbkIOPCQymLMHR8SY4dxr8LF66EPKGl0bHT717MN96JSkO4Ra1HU61CTwQaE6CeJ5_vOfLtwXphl2kRJ1Ir8PQsbmsP_QoIByWKpPrH_qiQ0YKea77zoKtz6xtwLOkPQLPOkwCI7aLAoc41hnVgtEfqQWcr6vA7xoYBhOn9DiZk3eBVawATkzuzupgWIBdvq9K5UoAYugAeMuenhGKgHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8dHf3duxlAOxCYh9zSeMR5m4gAoBmAsByAsBqg0CSlDIDQHqDRMI_erf3duxlAMVeWMABh3JkyhG8A0CiA4J2BMNiBQB0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAKA340ASCjE4NjI3Nzk2NDIYAbIYCRICsV8YLiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMItuff3duxlAMVeWMABh3JkyhGEAEYASAAEgLNmPD_BwE&num=1&cid=CAQS9QEABaugfXIxKDWVz85sy1iwTazi3O3nFDiGFNsmfp-D1og61R04uGpDu7g3QxVzJo2NfAPT1Xdgtq2a0bM-nKhQzh0fCgRQNWm9mDfjv1WB6XfgnOiIyepVzKubT9BDEeckCPluVOFyCtNnZU4S8lr4IZT8jnCRWSzW-WSCJC4YI9HkrCEnaoFv3LerCSOUbT1ht_0mQceFCBrBbHoUBXo9_tNZ3GGPNxYpHqhHaTINCUjX8CpuQ2MCgCj5tJi3QVxNJMD8xc7JY-H_5ti2bP9_VwjNdAIOL2WHkOz8je_Yxvdu0lW9489ve6R-2HtAHtcsKILxXBgB&sig=AOD64_2RJL2GaKJh0vnYn5ACiWvKJLB_9Q&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.geelark.com/features/geelark-ai/%3Finvite_code%3DGGENREM%26gad_source%3D5%26gad_campaignid%3D22646961499%26gclid%3DEAIaIQobChMItuff3duxlAMVeWMABh3JkyhGEAEYASAAEgLNmPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUmaJrQmw1H-EZ9C8YM1W2dPPmT478DJy8lgXjtTJCMiFUz6fzZ7jgpvbfXBMnOJ6BsusK4erpH6ZyCnwVqCGGXttScW8B5BdUldTyKEdBFRHjM1H4nGvUbeQprG7xyY6wBrZ6pxF59kscR3W_buDSYb-kcEQyHsis8cNGTIJVM-rkMWKL45U7HBBag5Y_VWQTU06yr-YLGZz79tuA7PV6uIuLm7I2QwxXXK0Ym8dKXLZdHDf_BnVzIlZBIqdlhY82MVVvlQtjmnxl75e3S6wvqgrn5yH6ZLX_MZkaEMvT1B0c3WwnxIosODSOhhuVTcIyk1bBvCG53z2_NWOy_rXsu7ttkWs7C2_t8n8Hazhcto50ng25GZGkPjcXPbtfC7m342BnN4pn5TeRGoh7MG1tg3FBWcBn_INdMTVjNmG4dbF-2jQ9901G5ATwd-Z5mBqbhJ8mlqOu4U8zg9o3DWjxVFjdHeVOBvkzYoOekd74pV8WOEpzWYQbOjbViC3EGo9bKgizyeswCxvMG6trX7zYOwt8_-P66VpdGyDlF707-kho1n7MB17KrCorDDjwcSWx8m8XhCIGlBvcMvp0s4vmR1CKYY0xsWUkyv6VNLtpxZ2xbcGCF0eNdRrWk1Aj7rKuS916CI9bMYhatMP--kW2W9JMI6q2mfmOZwjBixdCm9Ll9jt6tW326Zp3zcm8zESjwi1i-Vm-DIgEGSTD61sbhJJqHpMe-M5_4KaNPCDOsTRAjapyVbIapLYoRpAdkIK5dc7Ioq6v-0cob7OW6qbn_kzlk_FZmWaK3XIEs9i6eQDyeQxB2JawMSs-zr_bTsuqY2kBUUrZ05mu3BpnHUllfkiuSMu3WlshH_0hC1hNzHE8h5K-carXazOpNe4OgUQCWBTyO-_S1sNVHk0hGvh-Op39YTrWtxGknsXVk2TSnK88W4cGEXc4K3fSV9qJpcuZDorMPj5W-szGotJlbHE7EDA28xdXYKnWXAdgv02Fthu4-ueb58EodsyecMYyRuOge6lt5_D28hA9I355iEnUI9y6Wm3Y8tbAB1DuJ6NzZ2cL5Pg3CyFPjDvRw7cFfg-yy0vr47W3Eb38Cg8TLiLSswOtxgTXFOkJusQpumiAMs9QxVuhxsT4WX1_BcJBgro-YCWtovD6MrsFkcIGepfVd5ZJ8anujGQ4aWG4JmohYzxTfQfbijtHEctu1qTJOUvvByE73eLz9fItdk7trQ8pm4CQB5wPMNlQb2fg_Jhvwh5eomcSZs2mSWU3REkN4FCuhElyU0AP2Lj8OBSueVaKpHqAJRL_jigN4NnWKaydPRhQNXnsz2gO8Gl3x-Y0wmKyHjA9a6PgtY8S7TksvLhSP9jYxYWH_FQam_b8ClBC0-89LjsoE29pk_PUACVlmFdMims9_vqrj3WxxNMWnTQyLaZPMbtSogS2tg0yjTCBo-EP4oENBNUDgvnJqicXOmr_KeZ3ldFQ3QIqvwSD__LHJHOV1UKqtCWxBU7RLKsTap1ZkZmz-bnhjArXTvtd4ALHJwRsFUVCYEKQG79cHhMSobnghO0IpDRKddmyyTk-OeRLs4kZvEDV3Z_em876dIt05OdVJEioPv8vy5WAQ8g-ShL9F7mFN7CGiNpEMRiJgM-Ti3S472rh-JYjs3MY7n3jq25NCuwBHCvM5-krKzp-8VDcwfwrVUk-Is6xazNYUA8QVUICHOmCm5fCr6Z_o3pbGjw2u9Cy1XC_NmcMp-7awqx18wmEcEHnPfNW5Bz086Z9fTbiP7myzHrXO9AseSB1GWdkMQ6Lrk7m7PAR1JDduPNrqy257im93AGCg7fRQrkJV9y5JI3ifG1UacSI_Sbvyj0douMagbsO1-ohunTEO9Wz6o0uEb9jI0dbH4J6dVhee-xrO5lY80R3KPLSbBa9VyqYED2hgr9FU3Eyximc0ihiGGtCfGS9sdUPYA2_HiICLDB3N6lr81WCrXaDGwq6MsJdmRWyRsiy7z1tgbcQ2JJhhZE7YjcUbvwGh1kZxDdncLxW2H7YZtY29uC0gpTiD-IFet64hM4rqIaxT1_qy72FxRxDaisVvCqpPh4CblsSlW6vf59-jcZXfcVEVpuEMh5kwCd-DBwxAvzfNMq6BFjN4C2c1ZA4e_IHUsXDBbHnR2N4gXDtHgUZSYdcJX2nPe08BKrXVsA4c3NwOtQm2lf8AsPxaOX7WTddET2yHLHS87OdmfWwvP7ZgnmnZLy35ww_ItGGZBjYuiY4XeqKOCUSzK9CKHRIAk69MM_in6qB9FzH-eOR4K887NfZOYQOAIbviM3QEttRDCM9htW6-sJ6F0UhZVvToWEJWg4meNd8Uflx_CBnUNrMo_L0yPZduLAlKnaTdWf8mLxEccO01hUmnxOBm5O3bNn3GXT1lUi6ijgDs9Ye97mmtlDUYunoxSfOvYs7EhAdDNNg_joCRUV0h8aP8Yhkn4tJLAQ&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQwukPWWw6b8oQiuLDKWUgqwVg7iGcvrLK2cPlT3BL_yHwRNYLECYZAioyYPSc-B-VajioALBlLnFR1RroE-qG3D9jaeA)

*Qmod* enables users classified as *owners* (see **queue_conf** (5) for details) of a workstation to modify the state of Sun Grid Engine queues for his/her machine as well as the state of his/her own jobs. A manager/operator or root can execute *qmod* for any queue and job in a cluster but only from administrative hosts. Find additional information concerning *wc_queue_list* and *wc_job_list* in **[sge_types](https://linux.die.net/man/1/sge_types)** (1).

## Options

**-c**

**Note:** Deprecated, may be removed in future release. Please use the **-cj** or **-cq** switch instead.
: Clears the error state of the specified **jobs** (s)/ **queue** (s).

**-cj**

Clears the error state of the specified **jobs** (s).

**-cq**

Clears the error state of the specified **queue** (s).

**-d**

Disables the **queue** (s), i.e. no further jobs are dispatched to disabled queues while jobs already executing in these queues are allowed to finish.

**-e**

Enables the **queue** (s).

**-f**

Force the modification action for the queue despite the apparent current state of the queue. For example if a queue appears to be suspended but the job execution seems to be continuing the manager/operator can force a suspend operation which will send a SIGSTOP to the jobs. In any case, the queue or job status will be set even if the **[sge_execd](https://linux.die.net/man/8/sge_execd)** (8) controlling the queues/jobs cannot be reached. Requires manager/operator privileges.

**-help**

Prints a listing of all options.

**-r**

**Note:** Deprecated, may be removed in future release. Please use the **-rj** or **-rq** switch instead.
: If applied to queues, reschedules all jobs currently running in this queue. If applied to running jobs, reschedules the jobs. Requires root or manager privileges. In order for a job to be rescheduled, it or the queue in which it is executing must have the rerun flag activated. (See -r option in the **[qsub](https://linux.die.net/man/1/qsub)** (1) man page and the *rerun* option in the **queue_conf** (5) man page for more information.) Additional restrictions apply for parallel and checkpointing jobs. (See the *reschedule_unknown* description in the **[sge_conf](https://linux.die.net/man/5/sge_conf)** (5) man page for details).

**-rj**

If applied to running jobs, reschedules the jobs. Requires root or manager privileges.

**-rq**

If applied to queues, reschedules all jobs currently running in this queue. Requires root or manager privileges.

**-s**

**Note:** Deprecated, may be removed in future release. Please use the **-sj** or **-sq** switch instead.
: If applied to queues, suspends the queues and any jobs which might be active. If applied to running jobs, suspends the jobs.

**-sj**

If applied to running jobs, suspends the jobs. If a job is both suspended explicitly and via suspension of its queue, a following unsuspend of the queue will not release the suspension state on the job.

**-sq**

If applied to queues, suspends the queues and any jobs which might be active.

**-us**

**Note:** Deprecated, may be removed in future release. Please use the **-usj** or **-usq** switch instead.
: If applied to queues, unsuspends the queues and any jobs which might be active. If applied to jobs, unsuspends the jobs.

**-usj**

If applied to jobs, unsuspends the jobs. If a job is both suspended explicitly and via suspension of its queue, a following unsuspend of the queue will not release the suspension state on the job.

**-usq**

If applied to queues, unsuspends the queues and any jobs which might be active.

## Environmental Variables

**SGE_ROOT**

Specifies the location of the Sun Grid Engine standard configuration files.

**SGE_CELL**

If set, specifies the default Sun Grid Engine cell. To address a Sun Grid Engine cell *qmod* uses (in the order of precedence):

The name of the cell specified in the environment variable SGE_CELL, if it is set.

The name of the default cell, i.e. **default** .

**SGE_DEBUG_LEVEL**

If set, specifies that debug information should be written to stderr. In addition the level of detail in which debug information is generated is defined.

**SGE_QMASTER_PORT**

If set, specifies the tcp port on which **[sge_qmaster](https://linux.die.net/man/8/sge_qmaster)** (8) is expected to listen for communication requests. Most installations will use a services map entry for the service "sge_qmaster" instead to define that port.

## Files

```
<sge_root>/<cell>/common/act_qmaster
```

: Sun Grid Engine master host file

## See Also

**[sge_intro](https://linux.die.net/man/1/sge_intro)** (1), **[sge_ckpt](https://linux.die.net/man/1/sge_ckpt)** (1), **[qstat](https://linux.die.net/man/1/qstat)** (1), **queue_conf** (5), **[sge_execd](https://linux.die.net/man/8/sge_execd)** (8), **[sge_types](https://linux.die.net/man/1/sge_types)** (1).

## Copyright

See **[sge_intro](https://linux.die.net/man/1/sge_intro)** (1) for a full statement of rights and permissions.

## Referenced By

**[drmaa_jobcontrol](https://linux.die.net/man/3/drmaa_jobcontrol)** (3), **[qhost](https://linux.die.net/man/1/qhost)** (1), **[qquota](https://linux.die.net/man/1/qquota)** (1), **[qselect-ge](https://linux.die.net/man/1/qselect-ge)** (1), **[qstat-ge](https://linux.die.net/man/1/qstat-ge)** (1), **[sge_checkpoint](https://linux.die.net/man/5/sge_checkpoint)** (5), **[sge_pe](https://linux.die.net/man/5/sge_pe)** (5), **[sge_queue_conf](https://linux.die.net/man/5/sge_queue_conf)** (5), **[submit](https://linux.die.net/man/1/submit)** (1) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVvmtjIQIxoMM7zMuxKAtBfks3sK7kIj-pTHpW9rAzJ6tmofjKEYj0OfcepXN9loKbw8SCBHbmyrDOnNtHmzdQ5RlLawg5NABxSdLnBNJlJgZCU-ZJ8XIhR7yNFEvvvYw5xD2VHSgFvK48Fljq_eo3gOQxw1QPHjimYehTG6m21nDWDyiG9jZNF52rUaycg_0xJxeuaIvcYTHewJvLyqSQPNnnoZppRirrct89OmlZzGbthHW6SqPaMmuyj77qlwEw3T2kiYwiuiiO_G94ntvQvSUYe5QEgJpCs_Lvw4QXhMPCgB3ad0WtUVS6GAqiPYh9zmqoBE2zlI29iS3T-4VypZ-vrN9EgOdMu1uUBQEXyrgoV5vkkvla-z_FiSp3zatdiWmu0dban5mdCZ-nzUSLtLlcGmH_KgXcqp9RDq-ZhsT3BiRZYk09iAcKJpjSqrk9wko2Z2kjux3LW6jFVqyZ6CHdCtzjmX-5_RL7Rl-cQKgZQq8eVsRSTQQyjqxqP-rDjY4CfHWiKm4FeKeQ-4O6yB5PBYcA25oTvoUneRo2guO5EJqrS-6-9CHA7BVDH59S3A1HWzWzj2bHpirkTpdaug3cbdK5CRs_X8u_8gHR15XPrGh-2Sfs8jgYLnZGxuQD9ixGKYJQxgsqTUIsApu7k1c-kiCGlwnC-6VI42lY9twUfrz6mkbbvfEDBEnpH0g6Tk27hPmYL_uhtK2IrCYwR1b9eA_NFdea12S-JMk2lJRSUUs5hhJ85aV3wWZECJ9MvjmabILZ9y31y50Yi-Agkxf3J-9SOAQFK6RQoaYJvMTzsnr9ieFTzAA2qT3hisCD-bkrCBHwukERudi-MmsjvcyHmJXuYT5dnUT4578MmO7cKs734sNY7nlGqPHSNSRJ5EE9qmKxL_8rwE3BEmdM6sxxPeYpytdnKQopaXOqxJ_9yk45pTFWVXZhCaE9pRQfselurX3yCcDhEzMiE9uuiyB6teyaFOLK3MdswqsyGOSZGfHhV_UAq_89mttq-05GtWlw7Nxt-509xP3UjZYccsZNT-rWYOvC6_FC5swo_zOlbBv8g9zB_MEaugfA1qXMPG8MvFX-CHfHucaUu3MBlB5FqJn2a2R7YYVoNrm346AhIr8W5kpj2VHKmCxFqjMKqTXjKbpJNJ7s8ONsqcaY7XBx7QhsVliqLYoUsuULxTdmO1DKTdt0UrmPFQfGOWnKMMsnHma-g7vQtdbpSwyDRt7KXtCl9brjCxwkC5fVsXT5rBeNQGAsTxULno88XI7PT5kCAh0c7LMmUt8VmfzUhkr32O9FbuOCRCEh7Culus-6t8RcxBGMsPPjf6si-5x_NQv9VLEYPE0ZkZtC8Yyx3qPy079NjefMX6mGFL5MfngHrJ-9x6orYJ4RKAoifzW0IlVrjeaNdKY4s9qxUEcI-isgtmyP_MyE3Ha-e900q4KKmElsE-su8OFrmYBNboCFeCAmKOhdO4nHgifWttWKNEWy5ANR9uyZkNDJogchqykNuvdpkboENWThAC-zrK3tsPNFmlM9Hs9yAwh4vRuCBk5J3y6OGA4m2n3eJ1N-jFPeIffyCN0tidYv6l1jk4oNsy6ufSnQSZSC9YNAT_3CDzF91Pc2u7DMr3RN0WyzubWq7M8BBbAEM3vTyWqFZjL_Nsed1mfPFLzvkr-tc0-jr5nm4UzTu9KnpTsYxfC8kFtKtAfZG4yI2F7QjiMjpf1zu7Rikq0TXkJe2gq2-wAKFSMDYDtjUTZcJ3f_sNtuvwIws9s_6qRHFTIrwusJgXSSfrA7ZKh8susI1TSOQtx-59z5TZmehVhBHoL5-upnkmv019JKwwLT1u33q7KwBntsGycRiGTJ-IzUIEHJnlJKgbp9L-NHwQ_NZQKfZODI_F3Pk259GpidrzlLwZSc1AVKuR1of6tXZjluu4CUJXrQQvocFev_wMh8l6eLB_GDshzfhyiZn9b8uhu_0H9HEH20U1C0oqAogBW6XpTTS7NDUpS1Yt6GQ1FXNATHDk1FjwOgmzf1_PNBJ2sBXQyyXlLyRpaYDPcT3_0NrJXojKJldUQIgOrlTjrCXJnYr96u0aFJKwJv2AlSznfnJ6SstGhImL0Obl-_Kl-dqbG2pkwHDsPYBZy56A7jTzDASzFRJl0bRNhWT-wDEiCs4UXKJOsWn_-36fC8V11MNP6Lxryme5xlILUxg580t-cxvwTkaDxgfSD8KBHl8xWQ97dNnY8BOv87vF-vsC_zm4MjCZSh3e1lRjaEowRABuZ1T95oaupFsjRD6gbcdNbkUjqmXZJZSXENJlho3n9iiCxtbjWGjbLKbPQFnuzWvltDxF894hQ43QfNsLgxuQhCc8RePx5Tig5agLoHs6XnBz1BL4Ixr3iL9fFL3sQksklDhVFQtEhygZOFaDhXNkpzxAVFeDse8WvM&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQV5_bGsI7iCCJ7TsrFP3dKTzc8WIijhTP500ScIQWTRQGgYTirKqN-1n02WZXOv9goCyE3jSLikJCwvWjHo88XjkbRQg)