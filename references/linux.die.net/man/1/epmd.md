---
title: epmd(1) - Linux man page
source: "https://linux.die.net/man/1/epmd"
---

# epmd(1) - Linux man page

## Name

epmd - Erlang Port Mapper Daemonepmd [-d|-debug] [DbgExtra...] [-port No] [-daemon] [-relaxed_command_check]Starts the port mapper daemonepmd [-d|-debug] [-port No] [-names|-kill|-stop Name]Communicates with a running port mapper daemon

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[Now Withdraw  
Without Waiting](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CNjj0epgBat62O-r6_tMPkYnx4QeKuqz6hgHK-bmO2BWI1Yim1TIQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTXAU_QQGPLmDA5Tx4g-VMSqh-CCMNISkwstGlVjO709XRA12MMT3Hm6SORH-LEjKhmTik3ymW9ycY-CRetgqwUonDzTi6x3VuQCU0lnP_9BFX6insc9EvNGOdEV4VJKCDorW_vNRz0xwDFGJ052iZC9y1NaDxpo88CUk-XsUfaSl5igz1Gmhw4EQiPPO_yMwiL2hEw6Lp0YDLRs8-NugyrPQpBL9yT049Gk1p-dpM-YHbi442iL-BCxU02IOdrAaJQmocAi_h_SntA0X75s0CCHH1xCd7nspcSwAStmf-AxAWIBc7Mr5RXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYrN2lx-2wlAOxCVZ0Dz651jongAoBmAsByAsBqg0CSlDIDQHqDRMIpuGpx-2wlAMVar1_BB2RRDx88A0CiA4JsA6VvNLtGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAr9pAEgoxODYyNzc5NjQyGAGyGAkSAu9OGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI3tupx-2wlAMVar1_BB2RRDx8EAEYASAAEgL0_vD_BwE&num=1&cid=CAQS0QEABaugfV5LkUPxz6MS6r7aCrjwrO6ZQeLOIzRl2uCEbw0RMEA6RuSyn0RkIZaZAzmHNUCmsRVBJ0gc1vlqGdSL3tlWUPg1i7eU0nWlwdZfQtC1MWGXXNCyzbFjEiQVaaHZOFUCJA8tE4HlrRr23T1_YH51dBrC3VnLXO4hyW8MaeQx2A8M9Ax5pP_SOAHHq4hg4aI_EbcakEmchby5f72GQvIyVNur3SQ4i-PXu0qmh2wkGPm5JhysyKeBRu56RR0FlhCBj7Tk0MhrbGewXpwa1RgB&sig=AOD64_0yv-m-N-2rmW4nmlz54-xlKT0z7Q&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400956596%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23396607566%26gclid%3DEAIaIQobChMI3tupx-2wlAMVar1_BB2RRDx8EAEYASAAEgL0_vD_BwE)[Try our 40% off challenge. End of day  
drawdown, use a trade copier, & no  
activation fee.](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CNjj0epgBat62O-r6_tMPkYnx4QeKuqz6hgHK-bmO2BWI1Yim1TIQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTXAU_QQGPLmDA5Tx4g-VMSqh-CCMNISkwstGlVjO709XRA12MMT3Hm6SORH-LEjKhmTik3ymW9ycY-CRetgqwUonDzTi6x3VuQCU0lnP_9BFX6insc9EvNGOdEV4VJKCDorW_vNRz0xwDFGJ052iZC9y1NaDxpo88CUk-XsUfaSl5igz1Gmhw4EQiPPO_yMwiL2hEw6Lp0YDLRs8-NugyrPQpBL9yT049Gk1p-dpM-YHbi442iL-BCxU02IOdrAaJQmocAi_h_SntA0X75s0CCHH1xCd7nspcSwAStmf-AxAWIBc7Mr5RXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYrN2lx-2wlAOxCVZ0Dz651jongAoBmAsByAsBqg0CSlDIDQHqDRMIpuGpx-2wlAMVar1_BB2RRDx88A0CiA4JsA6VvNLtGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAr9pAEgoxODYyNzc5NjQyGAGyGAkSAu9OGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI3tupx-2wlAMVar1_BB2RRDx8EAEYASAAEgL0_vD_BwE&num=1&cid=CAQS0QEABaugfV5LkUPxz6MS6r7aCrjwrO6ZQeLOIzRl2uCEbw0RMEA6RuSyn0RkIZaZAzmHNUCmsRVBJ0gc1vlqGdSL3tlWUPg1i7eU0nWlwdZfQtC1MWGXXNCyzbFjEiQVaaHZOFUCJA8tE4HlrRr23T1_YH51dBrC3VnLXO4hyW8MaeQx2A8M9Ax5pP_SOAHHq4hg4aI_EbcakEmchby5f72GQvIyVNur3SQ4i-PXu0qmh2wkGPm5JhysyKeBRu56RR0FlhCBj7Tk0MhrbGewXpwa1RgB&sig=AOD64_0yv-m-N-2rmW4nmlz54-xlKT0z7Q&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400956596%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23396607566%26gclid%3DEAIaIQobChMI3tupx-2wlAMVar1_BB2RRDx8EAEYASAAEgL0_vD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CNjj0epgBat62O-r6_tMPkYnx4QeKuqz6hgHK-bmO2BWI1Yim1TIQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTXAU_QQGPLmDA5Tx4g-VMSqh-CCMNISkwstGlVjO709XRA12MMT3Hm6SORH-LEjKhmTik3ymW9ycY-CRetgqwUonDzTi6x3VuQCU0lnP_9BFX6insc9EvNGOdEV4VJKCDorW_vNRz0xwDFGJ052iZC9y1NaDxpo88CUk-XsUfaSl5igz1Gmhw4EQiPPO_yMwiL2hEw6Lp0YDLRs8-NugyrPQpBL9yT049Gk1p-dpM-YHbi442iL-BCxU02IOdrAaJQmocAi_h_SntA0X75s0CCHH1xCd7nspcSwAStmf-AxAWIBc7Mr5RXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYrN2lx-2wlAOxCVZ0Dz651jongAoBmAsByAsBqg0CSlDIDQHqDRMIpuGpx-2wlAMVar1_BB2RRDx88A0CiA4JsA6VvNLtGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAr9pAEgoxODYyNzc5NjQyGAGyGAkSAu9OGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI3tupx-2wlAMVar1_BB2RRDx8EAEYASAAEgL0_vD_BwE&num=1&cid=CAQS0QEABaugfV5LkUPxz6MS6r7aCrjwrO6ZQeLOIzRl2uCEbw0RMEA6RuSyn0RkIZaZAzmHNUCmsRVBJ0gc1vlqGdSL3tlWUPg1i7eU0nWlwdZfQtC1MWGXXNCyzbFjEiQVaaHZOFUCJA8tE4HlrRr23T1_YH51dBrC3VnLXO4hyW8MaeQx2A8M9Ax5pP_SOAHHq4hg4aI_EbcakEmchby5f72GQvIyVNur3SQ4i-PXu0qmh2wkGPm5JhysyKeBRu56RR0FlhCBj7Tk0MhrbGewXpwa1RgB&sig=AOD64_0yv-m-N-2rmW4nmlz54-xlKT0z7Q&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400956596%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23396607566%26gclid%3DEAIaIQobChMI3tupx-2wlAMVar1_BB2RRDx8EAEYASAAEgL0_vD_BwE)[Take Profit Trader](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CNjj0epgBat62O-r6_tMPkYnx4QeKuqz6hgHK-bmO2BWI1Yim1TIQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTXAU_QQGPLmDA5Tx4g-VMSqh-CCMNISkwstGlVjO709XRA12MMT3Hm6SORH-LEjKhmTik3ymW9ycY-CRetgqwUonDzTi6x3VuQCU0lnP_9BFX6insc9EvNGOdEV4VJKCDorW_vNRz0xwDFGJ052iZC9y1NaDxpo88CUk-XsUfaSl5igz1Gmhw4EQiPPO_yMwiL2hEw6Lp0YDLRs8-NugyrPQpBL9yT049Gk1p-dpM-YHbi442iL-BCxU02IOdrAaJQmocAi_h_SntA0X75s0CCHH1xCd7nspcSwAStmf-AxAWIBc7Mr5RXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYrN2lx-2wlAOxCVZ0Dz651jongAoBmAsByAsBqg0CSlDIDQHqDRMIpuGpx-2wlAMVar1_BB2RRDx88A0CiA4JsA6VvNLtGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAr9pAEgoxODYyNzc5NjQyGAGyGAkSAu9OGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI3tupx-2wlAMVar1_BB2RRDx8EAEYASAAEgL0_vD_BwE&num=1&cid=CAQS0QEABaugfV5LkUPxz6MS6r7aCrjwrO6ZQeLOIzRl2uCEbw0RMEA6RuSyn0RkIZaZAzmHNUCmsRVBJ0gc1vlqGdSL3tlWUPg1i7eU0nWlwdZfQtC1MWGXXNCyzbFjEiQVaaHZOFUCJA8tE4HlrRr23T1_YH51dBrC3VnLXO4hyW8MaeQx2A8M9Ax5pP_SOAHHq4hg4aI_EbcakEmchby5f72GQvIyVNur3SQ4i-PXu0qmh2wkGPm5JhysyKeBRu56RR0FlhCBj7Tk0MhrbGewXpwa1RgB&sig=AOD64_0yv-m-N-2rmW4nmlz54-xlKT0z7Q&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400956596%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23396607566%26gclid%3DEAIaIQobChMI3tupx-2wlAMVar1_BB2RRDx8EAEYASAAEgL0_vD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXx5pgcMwSZvwtKNKH5bBNl7wFyVP2x9H8_KJKrlEbnm4Tylyg3sVCnl1xXM43WKWIvdGmUIme69FvoZ3pNhumZi5AdWktZE6Ng_yesiQasp6vneYPiyQZ2bjJ5MhePITb20LaQK_DDz-gOM1nqyitbmKhqxXmlh8u3qQjo9pZsL4T7mNaY7H2vU6ykKTnKMq6aA6KJ5lJwnDZX5sZf5z5wPuEoolaeMZj2CegzASr7nLG4PgQhOuxJsz44vUUCloUJCszmPjApt9ZChQ5rFUy9quFJxYOZVKyowKsOJrlvLTlDUV-GY7JfDTg-UAFGqFjLkNfhYzxN_RS6_nFAfdxnUlsD9D1fVE6lZbfiarJOa9uqJ96H37u58IRcPhRki1tyeJBnESOhKQDM2XuuHi_oq0fn5w5eljmoAewsGfOA3OgXpBEL6EnNwr9sCpmgbFnZK1q-1Qx7CXgoh07gb-PL8YgRgFhtQ2dDsCP7fvB4MxQ-q65JhKoiuiaVYUC-jfPw9O8MPNBPPPT2OCbylIHNYBYpsDQnVFqKirVKM-F0FiaLhplXQLaUoARL5U9hF3DCDs8Zv563bHuy87WUiYbXj2cgEEX3dABbzbTlmkS9cWB5GHsFxIF9VMH7K9y6cO4vCX9tvPT5sHDGV5yxB9wsj8DiqUJZa7yymAvCN5q4jxg05OFjMitsWh8dwmNbwF30LKtjaCWuAWkT2GB4FNnE2_Rm0opsWZNkiI_pOe9nbLIU6jtPP7mmz_IUgw4BQqklOg2NDcGdshQWRC_PIL4iyNrKcHz3rBHwMLxvoVl4hL59RwFd7-0hh-AjWkK8ZdAaMhFb6NWzyoAed3-8teR3O4OaUISz3ExO_lMwPB_AzoOPTofv8_JuYJlsPNMzgOv-Tgf8_Kyz1EWdgcLNFKKz5rSyyD3MGxZzZ8dKhLqUzZ60f5C0hl9swfhnVxwVF3RaWbIt4fuP-oKuF4TsAdpicBcP2qNMEAYV-6zXLciLEfiB3ruvHZ5QdmZ_z-fSOl_TM0Tq3E0vOefXaWJ-9GJY_76vtemFQg3Bt3aI41JLEhdBAubq239eW6rSeuh0wjQ6H8sQWYe11LEr7_R36ZtRfxxxTKFe3rY1LitvMTQx5rTc2IL5mQsoU1n1S8OX7SXB31tVc9q0XuCgbKOqr-Qk1JjyPOvkbm5sooBhqgYtDFvkd8tTu8anhbhPA8qC6_VfaIjNhQknExp8BB2B0mxAUrB10dhQndyboPFDkZ3N5Q2QU6D_gdb37NkXO4uMftzcnGy03F8kd2x4xtLZwvvSaePVLSo5AJOo3HPqw2MsbL3oXT9yVdGlUTr3MDMOJAiX455fZNAgOnm4p5ibyWPe7Jwn_Dtq5CQBEXmKx6Ecmzryz2P0R3fjSOBn2e3x11uDQ6az5kEHIQnxw7NCDxGPRndxknwOCU_PWugCg0u6Xq7nXouIrZRARJGwvxJlPD8Hz0WkhGgTGVGvQIB1dwP9nn6BRGp0OxfwadiJSetsqQH2pMI1RKxU_1LuPyEKr37E2sgEzP2iDu5lUJ1586u8YSzVzk9fdNbLVSwJqY_82ZfpAf56vEUMtRaxrc0jP-uFfD9xRHDhGKhU7qLq6y4vSS_3MdSKen47aUZrIVURFGZMqijpX4_adjTmlJTBid_SlPywopIVaQgPt8PQAcDTiHFVS9QHa5qTFrafIrNCEBGDT82K_3mECAFmPJ5Q-gYHceyv93-skINMB2yaUJOQa8hQbagN2axD0pCLOwSYxnVUnRIYQaohwGVgDg6miDk0t4XfxBTV1qFF13CeB7Efpb5C0tCkaBA94lr58uZ7qDdpRMcZT-FPuUicMF85sWIJ90QieJ2Y_XiR4jGWbvqa-mq8VkyCg_Pk-fZjY2HUAXbXBnjNON3lcmLJ6nwksYQMY8Jf7LZLdMJZxwLS-pLh000K6bcZPwn1ljPhffwh3ZtsYiWxUqjENBpwPakQwf7mJmju04StpuY9lWsZM5GxKhfqxHgHVtKDJO0pE31YvrwWvT8V_iKWeQZaSC5CXjWtrfRDI24I4JG2FxSJ6OzHtXxDgqCjmSe42NWy3MrCPi9O9E6u95E4tg5O0Mezd0IGd_JpTZ1dtVjPerfUGzqdZSKC3OccqFm7F52i-eCI91MX1YFmAB8InQA2qcpFsDnbjdEjdm6dKpR1c6XPS43E-molQTwHagWUhJmxo5mOPO0GdgDEm-9EDaaHZVmAOQHklhyW_UbkuDqZE9ZSdQlz4wUHrhyPARML70d74PqMPQfCxPo_Z4Hn4vPP7m9J5xX2zpkVw3TtxDRw1M16cKzd9uBqMux9Apks_4z8EVIbJEX0Xw95tKGvo88VUmCs0VKkHO0wSTIZHKk7VAahJIP4hMScKB2KRiErxbPIieKNg9xRkQwB_8mReWp3TRU&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTDKqK39XIg-hnpfnsXA41c4511MRlaankhamS5bcVLjqvN7gR0jd0qPRh2FN_KBnghMPEh4dmC_ZOmU6njYkCyE6xUUw)

This daemon acts as a name server on all hosts involved in distributed Erlang computations. When an Erlang node starts, the node has a name and it obtains an address from the host OS kernel. The name and the address are sent to the *epmd* daemon running on the local host. In a TCP/IP environment, the address consists of the IP address and a port number. The name of the node is an atom on the form of *Name@Node* . The job of the *epmd* daemon is to keep track of which node name listens on which address. Hence, *epmd* map symbolic node names to machine addresses.

The TCP/IP *epmd* daemon actually only keeps track of the *Name* (first) part of an Erlang node name, the *Host* part (whatever is after the *@* is implicit in the node name where the *epmd* daemon was actually contacted, as is the IP address where the Erlang node can be reached. Consistent and correct TCP naming services are therefore required for an Erlang network to function correctly.

> Starting the port mapper daemon:
> : The daemon is started automatically by the *erl* command if the node is to be distributed and there is no running instance present. If automatically launched, environment variables has to be used to alter the behavior of the daemon. See the **Environment variables** section below.
> 
> If the -daemon argument is not given, the *epmd* runs as a normal program with the controlling terminal of the shell in which it is started. Normally, it should run as a daemon.

> Regular start-up options are described in the **Regular options** section below.

> The *DbgExtra* options are described in the **DbgExtra options** section below.

Communicating with a running port mapper daemon:
: Communicating with the running epmd daemon by means of the *epmd* program is done primarily for debugging purposes.

The different queries are described in the **Interactive options** section below.

## Regular Options

These options are available when starting the actual name server. The name server is normally started automatically by the *erl* command (if not already available), but it can also be started at i.e. system start-up.

> *-address List* :
> : Let this instance of *epmd* listen only on the comma-separated list of IP addresses and on the loopback address (which is implicitly added to the list if it has not been specified). This can also be set using the *ERL_EPMD_ADDRESS* environment variable, see the section **Environment variables** below.
> 
> *-port No* :
> : Let this instance of epmd listen to another TCP port than default 4369. This can also be set using the *ERL_EPMD_PORT* environment variable, see the section **Environment variables** below
> 
> *-d | -debug* :
> : Enable debug output. The more *-d* flags given, the more debug output you will get (to a certain limit). This option is most useful when the epmd daemon is not started as a daemon.
> 
> *-daemon* :
> : Start epmd detached from the controlling terminal. Logging will end up in syslog when available and correctly configured. If the epmd daemon is started at boot, this option should definitely be used. It is also used when the *erl* command automatically starts *epmd* .
> 
> *-relaxed_command_check* :
> : Start the epmd program with relaxed command checking (mostly for backward compatibility). This affects the following:
> 
> *
> : With relaxed command checking, the *epmd* daemon can be killed from the localhost with i.e. *epmd -kill* even if there are active nodes registered. Normally only daemons with an empty node database can be killed with the *epmd -kill* command.
> 
> *
> : The *epmd -stop* command (and the corresponding messages to epmd, as can be given using *erl_interface/ei* ) is normally always ignored, as it opens up for strange situation when two nodes of the same name can be alive at the same time. A node unregisters itself by just closing the connection to epmd, why the *stop* command was only intended for use in debugging situations.
> 
> With relaxed command checking enabled, you can forcibly unregister live nodes.

> Relaxed command checking can also be enabled by setting the environment variable *ERL_EPMD_RELAXED_COMMAND_CHECK* prior to starting *epmd* .

> Only use relaxed command checking on systems with very limited interactive usage.

## Dbgextra Options

These options are purely for debugging and testing epmd clients, they should not be used in normal operation.

> *-packet_timeout Seconds* :
> : Set the number of seconds a connection can be inactive before epmd times out and closes the connection (default 60).
> 
> *-delay_accept Seconds* :
> : To simulate a busy server you can insert a delay between epmd gets notified about that a new connection is requested and when the connections gets accepted.
> 
> *-delay_write Seconds* :
> : Also a simulation of a busy server. Inserts a delay before a reply is sent.

## Interactive Options

These options make *epmd* run as an interactive command displaying the results of sending queries ta an already running instance of *epmd* . The epmd contacted is always on the local node, but the *-port* option can be used to select between instances if several are running using different port on the host.

> *-port No* :
> : Contacts the *epmd* listening on the given TCP port number (default 4369). This can also be set using the *ERL_EPMD_PORT* environment variable, see the section **Environment variables** below
> 
> *-names* :
> : List names registered with the currently running epmd
> 
> *-kill* :
> : Kill the currently running *epmd* .
> 
> Killing the running *epmd* is only allowed if *epmd -names* show an empty database or *-relaxed_command_check* was given when the running instance of *epmd* was started. Note that *-relaxed_command_check* is given when starting the daemon that is to accept killing when it has live nodes registered. When running epmd interactively, *-relaxed_command_check* has no effect. A daemon that is started without relaxed command checking has to be killed using i.e. signals or some other OS specific method if it has active clients registered.

*-stop Name* :
: Forcibly unregister a live node from *epmd* 's database

This command can only be used when contacting *epmd* instances started with the *-relaxed_command_check* flag. Note that relaxed command checking has to be enabled for the *epmd* daemon contacted, When running epmd interactively, *-relaxed_command_check* has no effect.

## Environment Variables

> *ERL_EPMD_ADDRESS* :
> : This environment variable may be set to a comma-separated list of IP addresses, in which case the *epmd* daemon will listen only on the specified address(es) and on the loopback address (which is implicitly added to the list if it has not been specified). The default behaviour is to listen on all available IP addresses.
> 
> *ERL_EPMD_PORT* :
> : This environment variable can contain the port number epmd will use. The default port will work fine in most cases. A different port can be specified to allow several instances of epmd, representing independent clusters of nodes, to co-exist on the same host. All nodes in a cluster must use the same epmd port number.
> 
> *ERL_EPMD_RELAXED_COMMAND_CHECK* :
> : If set prior to start, the *epmd* daemon will behave as if the *-relaxed_command_check* option was given at start-up. If consequently setting this option before starting the Erlang virtual machine, the automatically started *epmd* will accept the *-kill* and *-stop* commands without restrictions.

## Logging

On some operating systems *syslog* will be used for error reporting when epmd runs as an daemon. To enable the error logging you have to edit /etc/syslog.conf file and add an entry

```
!epmd
*.*<TABs>/var/log/epmd.log
```

where <TABs> are at least one real tab character. Spaces will silently be ignored.

## Access Restrictions

The *epmd* daemon accepts messages from both localhost and remote hosts. However, only the query commands are answered (and acted upon) if the query comes from a remote host. It is always an error to try to register a nodename if the client is not a process located on the same host as the *epmd* instance is running on, why such requests are considered hostile and the connection is immediately closed.

The queries accepted from remote nodes are:

> *
> : Port queries - i.e. on which port does the node with a given name listen
> 
> *
> : Name listing - i.e. give a list of all names registered on the host

To restrict access further, firewall software has to be used.

## Referenced By

**[erl](https://linux.die.net/man/1/erl)** (1), **[net_adm](https://linux.die.net/man/3/net_adm)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/13453215158435146535)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CYgGWepgBavXrOYXq_tMPw6bL4QWqss2BhwHo1vLR5hWl1Y-XjQ4QASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgTWAU_Q1tv04SIOA7_n90QMksKvfBVOATZDnmkrjaatjwKDL0JQsmKWyF-Jo-oSwE7Ur0qoKE3x1UT1VWBsBcKGqJEvDBOd1xk-KFoL1ZdHSVe3hlyJBZsmy3_2FgacGZNYbNGYMbqZBa7qvp7j6jMfQpf1yXkLi7OdqHO3Jg3Z6vjUThO4qEEZJtiSnch7wugTECx3H_R3N59HhFJqyCQeqDyIXdJ2JVDtdJBk8hkQF5hO4ZmYmLyeGly61ireFvwbbA1iO-H7cuk9J2SOItDtjsy6cQ1dS1rABKy0hqXWBYgFluLd5legBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliflqXH7bCUA7EJVqm4zBkGu5iACgGYCwHICwGiDAOQAQGqDQJKUMgNAeoNEwi7mKjH7bCUAxUFtX8EHUPTMlzwDQKIDgnYEw3QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgo5MjQ2NDQ1NjQ0UAa6FwI4AaoYFwkAAAAAAEe-QBIKOTI0NjQ0NTY0NBgBshgJEgKqUxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI9ZCox-2wlAMVBbV_BB1D0zJcEAEYASAAEgLmj_D_BwE&num=1&cid=CAQS9AEABaugfUJlXIDd2TaJcIFSD9HVVVYmtriL5by-izxdzSvUK-JbPJDGkO4amjnuGXtzC_-dYv-i277a6rmO4YlyrPTzsSuYHXOVlFXlZV2UMSYLsCBIRIDzLllUiWjfL1oGQhi-quxUXqSxvQawbBQOIUC601ev5h8f7XPs0RhTm15ZKNykfzqOs2wzMUPSYN5-pzLy1hh-uO1KBz_SVTalNqUMfP5KaA-r4urPK_wDtxa2AUi16RTqPgK83lDTTMm7ln6NcZYfQH1ioCqOACPijgsnYF4IItbD6OrAgVQZgIUHPZGRLeLZS4h80843uUZdsYnoGAE&sig=AOD64_0YQmphjSBI-Yz3b9ltj439SS60Ow&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D194961840684%26utm_campaign%3D23569330454%26utm_content%3D797539799716%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv()_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_970x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23569330454%26gclid%3DEAIaIQobChMI9ZCox-2wlAMVBbV_BB1D0zJcEAEYASAAEgLmj_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXD7l0icErKSq12JzyIY2SQY7Ps2C7foxm0QRJXezyk3lQD2pNmagBiuqeWi26R4W5egIif2twIIsbjLIn2jrD0fiWWuDJxjWc6lVqf2FJPDOIMqGKRTr5i0Eh3o22Y_FSmxvHOUA5r7u_FkQdqP1BDOxMqQ0jDCoOnIdjh37esdTJDp6rhtZSOuRx-RD0TDX-XDWUo0Jjj_PZL0oLE1JO3dx2Z9RK4mTProKS--9IHXXloJamxtsja2oK9QTxYZSs9dicGAZuFq5wp3pWrdHyFvhn9SBFp6MuoeSSwEjRpOA0xuEon7pv1FadNEmMKwgriVrlWewvHipK9FPnICLVJIWrd3mXME3_d6WcMaoWO7HW5vgP4LsNmnMc39jYAP7uNqlMwqh4mEeS5x29OvKVZ-CUSwINHniA26KYQFtZEhc0I6AFHH9MLn1XxDgHnEsy3MvSWq1qshGtUL9z7-CpgeGWaUE0XlFTc7V5jEbO4CjDyU6427Rt-sGU8y2P8cp8EWS-ZQ3d-a2xxhndDh-ej0id3vGKqjxs3-JMafqtFhxCkHUYG-hbJrcaDcnGIbVXIhSA6AnDq8TU_i1zgCsJFTkst5madoge4BzFHCNaimvEZHoNAExcumJPo4Gfsvj14grQwCv5pbNSgaCTTjKY3W5meGOy5Yenydtpz9U2VYavyGCqWbTz_2WDadd_CD4shJroEg6kz9wHFFysIwx6LEv2qgXnh7ode21MEONRvIYsLdEoaM6ivGpp6nXA2bDEzPjCPIOYn89i5K_P4SUgXCoqcF9Gr-_9IYFjz27vRLU54Bmdg6JAxB20jIR-vSizVdbGkRnWr4G_zl6ac-ySsuheUjn5tTO3UIFY3y6EnEDG6QRyBhSH8Rq11tvAoKeNqfkorabg6cL9WuWdzx5keunGN0i4qgY2MyoYG_R9sSIrzW4BChqtrUjmg_KpcreHhe6peIAIa8QFrPYAeCMSW8zqLn9Ph9frURbQeFQib5gB3kO-h4Lg_WoSUKQx1HgNFwCIgNOk5WCAMIMJwLJvPNLA0O_7wprnmEBCXDK4y0VPinMS_lmt9ylDjHEDkGQzJHOsTCK6_Sm-bM2N9a9COLb-Ezx1clZKZ--uvAt2BURaXYb54lbhKBiFnGasO57TdCsnoP9-iavy2fAnnzLvF4VdiBfISLBMczEVKQQewZu9Rlf1TqJT6FhimR_Zb3fchXe46vfs7OsPRZyAUMxJUew79ci6Jr27VxDMZGXR3FlixqW35SJdup3vPMUNMOSNpTYOqgAEngrQMozIyWAi9MrX3LDtbT-G1AY56latjnEYs_zwsU41XsrqNe-J2t56SbfDo6zGVRqcO99fyuXXM2WyREMySK-tZ3irGccKVP9DIMF6imEJPSlpRj4HnDiNMm6QUk-9GcKU5H1dwo7zrvP-p3Sb-xhjVQix-JJ0eyGM6Xfi6226-6PxshANublVA5yhTfBwML7P5cX7wCGsjJlVtTSbPPatCStapFjNECnlHmXE7dipWW1-tyG1jG3UXu90h5wztZoIJyJM0mEO310lf8CpAwqOrd9v2Olgtp2AWmhXH6w6IE6ANEXW4r7kTokOB5XzeZyyqhjI3clJGj23cq3Ggyx9FvXAJarOK4NXyt1ZlsqK1w7Um3HOYe2OjpvMjAryse3DtXmX_oAcY2T_M8mBIt4B-DHyoqBJv4vS33wpeHv1EmaGKST_1Dc79tSDljgGnB_hadKbOpSPThiicoNygi6jLmKC4FbCqUZF1q5KyXUR-vz40wBgVxA_deixTT8gT3diteuaNNv7mOJpfSdmAEpBA49K1ft0Jf8_2nWEq7mY62Q3HQwxRMUbkoi3GMzWAgCdGNnk1kpFv4yJYfCnw4uqHDMXxmCsw2yDwsmyRzhdzJKsfgDv1LWJasddEwwoZmGxGI_BNVuOYrqfgncMGzz8bp9j2_0_jxqfClT757lZ1I_HuvZYjcDR9k2YyN1rtFFKaOWpQK1x1N94LMMpZRNg5qGbepZhOagTYPxYNh23ESn0Lej8epgM-dzlZM6xTzvJ1keZfEnP3MjdOZjy8kXVzjkzlvpXTdqglbBEScf_gahlYIxDwYc8oCri_tRMYs7oVG4lQj2qF7DVl2S7XDW411UKCxKR6pRgOAjy9XcAJmxd4gGPzub8o9KdOiQzvb5h2Mlytgs801-exWRCIB96x9S9vRuftudV5Y8qn8rtnmm9g7oOazf2Oiil1I56HjpqIiBS2wcsyp46viVl_0sRscps2Hgizi6HWKP7Goi8DCg5ry1mGDdQVSImxwHPZfNia4tnw2TpKPDz0vk3xBelIBT7VBhSwLdJ3mll0NB2YOGAkc1wq4cJIZBU3-Tf1fQc4mfn68pS9j41GRMykeQ4ZsGqfK9Bhqja5TiKcX_JYAwNDGn3zG00vSzw&opi=122715837)