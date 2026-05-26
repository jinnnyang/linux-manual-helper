---
title: "ulimit(3): get/set user limits - Linux man page"
source: "https://linux.die.net/man/3/ulimit"
---

# ulimit(3) - Linux man page

## Name

ulimit - get and set user limits

## Synopsis

**#include <[ulimit.h](https://linux.die.net/include/ulimit.h)>**

**long ulimit(int** *cmd* **, long** *newlimit* **);**

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[![](https://tpc.googlesyndication.com/daca_images/simgad/3204214269030233115)](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CutXQQhMEaqbGCeDr_tMPka_q2A7D9ZOHhwGk8fWXyRUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE1AFP0LAYt_6rmMyOL2oECxPurZg_RMO6CuDebWRByAp8NpDAG9zdTxd1mkjDQicuTyhvhBBje4LVv2Jn_N4-O9tXGYfz4Zy7iCRALXh-b1zViOGD8xrlLMppsp6-cNExI-PQIwbIqL_U56U1oP0qEQbEaJkRhfsW127KcpPB6rXZlFSydZDoVxDbfrKU2xB52TyLsFL3p-dj9r-WopftWgH4sYIL_a1ln2kKYAoHB5hh3PADkuxJfhhG-OldcBD8JCCaEbMHoTheyhIyrT0NAwmqPNTdTMAE_OTmltkFiAWEjs_WV6AGAoAH_MuNvwKoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WM7W7PbKtZQDsQlXKcyVnbTmiIAKAZgLAcgLAaIMA5ABAaoNAkpQyA0B6g0TCMT28PbKtZQDFeC1fwQdkZca6_ANAogOCdgTC9AVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAeMBAEgoxODYyNzc5NjQyGAGyGAkSAotPGAIiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIpu_w9sq1lAMV4LV_BB2RlxrrEAEYASAAEgIRgPD_BwE&num=1&cid=CAQS9AEABaugffp_cyA4HK3K6refeDq3UWZS307DIfTATiWFXGEx_AIVjqfFkl31d0FmtFpYZ-OCpcWc4TivqDuiyuhl7e7TheShkO3yuhGzcAcJW9FYslr1Q6wN-soycIVOaE-PxFKwZTVQTaYTsgdo2mGCPkV6Q7-GaLL1tdRTjYGDVSO1a6fWO6dSN-wEOkdXeL1JIn5HKbbmPhhtPvG8srCc6cSkRj2YERS4Pjg5EkkjFVcKDVe15L9TLIrMZIJK2tpf9IBzQj83jeBXf-T5jSD95oHK3YlE0Y34c-sHUiR4Y3ggiSNlqDBZ-v6lDM-h26hoChoBGAE&sig=AOD64_0RYWeEUi1DYLmep3xSzrRkYow8Pg&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/default-261/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737268860%26utm_campaign%3D23535535876%26utm_content%3D803330621970%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(simple_workouts)_tm1(beginners)_tm2(workout)%26utm_adname%3DGAbestabv4AVGcb1v2AVGci1v1_v1_cYM_dST_pic_MM_tm1(beginners)_tm2(workout)_len_p(google)_aMs_gM_300x250_22-07-25%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMIpu_w9sq1lAMV4LV_BB2RlxrrEAEYASAAEgIRgPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUKHln_KxaU5QKrh1BMLvi-9OTbxzYteo8zwnFhljs29g4ABfrby_HAbtxBswGN7Ul9PFrPVG7UsExTWSt2jhIBeczc1b6at5G9B_4h_MDx--5yAISDCLaLNWMXzKBbeuZxWmOZHzQd2QQ-vUiD6RqSJt2Ng9-B3gLGONrIQn_u4L02PLa0Mpwt3kOYpyi1IwkNoreUGMOQC_cLRtAChlk4-OU-Ne2Hgw3XVVx_xlR-zLxdpgKLRSomzUZBWl9mjnUTt86wXTpUZTeE-0vFXd6fLI2snRV9l6rxXFRx-_QWRzzUdce7Man9glNsopA5q62zJXYZqONg0i3KUe4tRa7P6jHTwIu8UUWmgGLeN7k8nndKcP6Hr4FCjqogrZFPOLsRKhor8F8tJhRKsn9pEeG-BsN2wQKtjPTS5MI9B56HeCy0g4-9aWn7SWYZ2OMDFdzrYDWDh1N-dpiS-8o5UL4PQS5Xz4HdaM1Sou77IPLnH6DHp8P9qb_5wKckkh_KY-0IcwRLcsX3J9aI3pLccr2CPynl55Gind5Mnkw5XGKIQUf5_Q9TUdBYXbh24sjstDKaNeG3SvaEJPf4XVbZfoiw3DK0FGiK98FbPS3nxIBctwhkw64SbRdlnHEKbxkoWiedtBldkEimznGC4SRTwSDOEOe4HnjKrYklnljaOGoGuspMsVkn8Sylwr338e_bEqhBmweN5ge1OT2zvcDOmuBnvge6TOi_YbqJF44Q_mWo6cN8LYymezSw7et-khcQvR1ARMsz7jtooCxilOxBGu7Nl5MgjaJb6gkL5comNz7IqyukINgf83KXpC8hNeACLlKOW01CZktpN8KxQUPg3LnEIAo4nx2RxsPVlUHfz2_n62TRiOR3BJkE-kQ--Cwc-RgxmM-DC68rPoP-r8vYoRaS1L8BqZUpa_EAZXS-YZv5OH9KvRrDrdzz5ucATi9eex_FZtFA_7m3iw80t4u5wHrum73x2OJY4P1U1B76T4SCHAiqTnM-_oYTTpBi5V8sYBw9amGHuAy2UoW8hpeBHOfPeHLLWeWiZPUViLCRPn0XcvD899OKwGIpytqmg_61jIAUQMxOfF6wfJMvsoClM4ikKWyroa2f7xlBZJ1bq3br98sK6ZX8w5wpvFf92GAlMz5mnQRVGFe-jhbB_Ef7_W8nvs-vDPmuXKGdihnanPVol38neLBBx-Yx5vk1I5pomCrqjsOSRVzvT-pTA4YFAguMlJtmbcEpBip8pbelasPC5RRTJch-jcwBxxozhEL-21zW05KbJEt5k-lJa5-JRKdKmOmREnlHgDxYkDjOxKB0B9fJhkIcZItAjtzs3O640EBpKGbpIaC9HkOz93uQYqQlml4tpm11d4m754PF3RNIiEBPUp5x--mGgxkuqHkABoM5xgpCyS9X3a2Jm4-hJrJt5suKWupLK7H2Z226EMe3K3FXaBhKE4vJoMg2pICHxoDVpkl61F76Wpl-L7h9JyeXhyfjoR1IesvcFrGV2enjlqnPc6vnQuZm0eEtCI_fVly2fBvi6x-Y5M-LCfqiDsUj7pPz9UpR9n1YVsZp5N-BKDH3NJz75ri_vjfOJVeUBAUMc7fnasZwmxaH_gOsXe6f40yNLwg8kmx61L8cR6thShJ9Vnj8uI8e-sT0WNMi8OJCoS9SEJZU4k8IUDujR8M2BbOueLrWef31JxyiryHyAlBMjh1Dude5EfGp7fQ77aLp1NUm8rqi39YIll8q7hiZ9NImyi_Bd4S1TvEbdWKPLfNKwsCW9PIecA0jR40EtcXdKsbu8NFv8My5fNLxjsFGFu5S6Nm32RXzP1lR1GYj1k45qhxEg7VQOdsw1mg5W_aRSV7UQJ93uXZT-k1grYdtCDiaEJBKH7MzLQn2M7SM6hzUnDBev9pxWNFRKN7VVgsTueGxO5KZkk8FVNl3_dmQ0yX7vbSK3wnBMmleJuXQqJOYqmMiNY-g1qIo1KLkjhtx-XeroKoNICI9nO5zIY74lBgasKTnyIi0idKqI4XqyvQVVpBhagw_RB9PrT-zlwDzZhKZLZp6L3kEU0MHskuDlu3jk9TuUv8euELy-w6O7VWOodKB5azveSqnsVmEVysQdaOI9MG0h4yt2n3LHJkuDA9Y_BTW801xPQ5u7Fr2ZXcYWl-8a9cuDBd10WX4FK7jJp9fH85BxAAeNgQDAiP6y9QijWGD-HV1_aWzQe3hSTB5TkH6qaH4hHobQRlgO_MLulDXr7HRPqIE_IVnmMGppJ4Qs8H0Y2LXJlAdbY6KP2Mfd-9nvGjrIsR5tZyOW3KzqDLJ9pZlY89pzGMYEQtWTq_P5hkX8YkA_UVf4A8aiq0cc9VMBXJDgNLHW0LCCrIyMdDVA9NtK2oBKnzpBaziOotQUckZrqgYC6CjKHGJL-91TtsW8qEe&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQfzTJCskaSQVibd7y09jyEnVrYg1_rcObXcKYWmEfiIjDm1Ei9-VIFKWHdXemvefZqbgCfOoVZ4neVhgb-OMVm37umcA) Warning: This routine is obsolete. Use ***[getrlimit](https://linux.die.net/man/2/getrlimit)** (2)* , ***[setrlimit](https://linux.die.net/man/2/setrlimit)** (2)* , and ***[sysconf](https://linux.die.net/man/3/sysconf)** (3)* instead. For the shell command **ulimit** (), see ***[bash](https://linux.die.net/man/1/bash)** (1)* .

The **ulimit** () call will get or set some limit for the calling process. The *cmd* argument can have one of the following values.

**UL_GETFSIZE**
: Return the limit on the size of a file, in units of 512 bytes.

**UL_SETFSIZE**
: 
  Set the limit on the size of a file.
  
  - (Not implemented for Linux.) Return the maximum possible address of the data segment.
  - (Implemented but no symbolic constant provided.) Return the maximum number of files that the calling process can open.
  - ## Return Value
  
    On success, **ulimit** () returns a nonnegative value. On error, -1 is returned, and *errno* is set appropriately.
  
    ## Errors
  
    **EPERM**
    : A unprivileged process tried to increase a limit.
  
    ## Conforming to
  
    SVr4, POSIX.1-2001. POSIX.1-2008 marks **ulimit** () as obsolete.
  
    ## See Also
  
    ***[bash](https://linux.die.net/man/1/bash)** (1)* , ***[getrlimit](https://linux.die.net/man/2/getrlimit)** (2)* , ***[setrlimit](https://linux.die.net/man/2/setrlimit)** (2)* , ***[sysconf](https://linux.die.net/man/3/sysconf)** (3)*
  
    ## Referenced By
  
    **[byobu](https://linux.die.net/man/1/byobu)** (1), **[syscalls](https://linux.die.net/man/2/syscalls)** (2), **[unimplemented](https://linux.die.net/man/2/unimplemented)** (2)