---
title: freebcp(1) - Linux man page
source: "https://linux.die.net/man/1/freebcp"
---

# freebcp(1) - Linux man page

## Name

**freebcp** - bulk loading utility for Sybase and Microsoft databases

## Synopsis

```
freebcp  [[database.]owner.]object_name {in | [query]out}  datafile
 {  -c  |  -n  |  -f   formatfile  }
[ -b   batchsize ] [ -F   firstrow ] [ -L   lastrow ] [ -e   errfile ]
[ -I   interfaces ] [ -m   maxerrors ] [ -t   field_term ] [ -r   row_term ]
[ -h   hints ] [ -T   textsize ] [ -A   packet_size ] [ -O   options ]
[ -S   servername ] [ -U   username ] [ -P   password ] [ -EdVv ]
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[Now Withdraw  
Without Waiting](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CNqm-paABaof9FumT_tMP2vDTgQOSs-f6hgHo27LC7BXWw9PYlTAQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTkAU_QeYdu2zpgg2BFI7LBLa2Erx2OXJe1MAPaUZBFJlPQuIPWc4mB8YdU-7M5d6w29g-sgqy07OnR9c4O7-miRGACOy0hQQBAkRdS6W55XM2AG8Wf5RvWl8m_PklK-i_VX0NJ6JRjNeAbKnBMBp1Du_IpwJfVEfWJmhk_qWk7sKOg4YhBcT6ql9bL_q5jwRx0DJ8vzWgPVQxP1k8E5At2L3Ahhp3Sw69zAxVrciJYbVJykPCfpu0IiXA2Ki68WF5MWHIdMmL0Xfj75b301Ku7z9Z2NO9hoq74_iGGXFc1JqgzVP2g-MAE3N-jidUFiAXCoYOSV4AH9rmSlQOoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNP3iaz1sJQDsQlWdA8-udY6J4AKAZgLAcgLAaoNAkpQyA0B6g0TCN3rjaz1sJQDFemJfwQdWvg0MPANAogOCbAOx4-A8xjYEwvQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAEBX9QBIKMTg2Mjc3OTY0MhgBshgJEgLvThgBIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIx-ONrPWwlAMV6Yl_BB1a-DQwEAEYASAAEgKbdPD_BwE&num=1&cid=CAQS0QEABaugfXloIDWRtarN8nJjOnCPi0UDxBucLbJ_qakRscZtEuf55tZLeNrIt9R_MqySju_T1rwVf-TtW20cFoA641Rlx94SOpdTCK971TUUCRPDw2HudZvLfEoaiXThCADJWKQHis7VtQHiBDIAm6nuiOshnFRW3EwlOr8SROIvIPg6dHqQ5TMt99cdLMCLC3urWe0f2kZ0_SAvLC0w0YpZlLYa4jpUVP2Zje6CqsF474XbnYRzZTGVsWHqzsk4WKcRjzrq17GcwXP4FTpJVMiqJBgB&sig=AOD64_0qkHAkjrPGMNU7lEJossB0ooSAtg&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMIx-ONrPWwlAMV6Yl_BB1a-DQwEAEYASAAEgKbdPD_BwE)[Try our 40% off challenge. End of day  
drawdown, use a trade copier, & no  
activation fee.](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CNqm-paABaof9FumT_tMP2vDTgQOSs-f6hgHo27LC7BXWw9PYlTAQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTkAU_QeYdu2zpgg2BFI7LBLa2Erx2OXJe1MAPaUZBFJlPQuIPWc4mB8YdU-7M5d6w29g-sgqy07OnR9c4O7-miRGACOy0hQQBAkRdS6W55XM2AG8Wf5RvWl8m_PklK-i_VX0NJ6JRjNeAbKnBMBp1Du_IpwJfVEfWJmhk_qWk7sKOg4YhBcT6ql9bL_q5jwRx0DJ8vzWgPVQxP1k8E5At2L3Ahhp3Sw69zAxVrciJYbVJykPCfpu0IiXA2Ki68WF5MWHIdMmL0Xfj75b301Ku7z9Z2NO9hoq74_iGGXFc1JqgzVP2g-MAE3N-jidUFiAXCoYOSV4AH9rmSlQOoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNP3iaz1sJQDsQlWdA8-udY6J4AKAZgLAcgLAaoNAkpQyA0B6g0TCN3rjaz1sJQDFemJfwQdWvg0MPANAogOCbAOx4-A8xjYEwvQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAEBX9QBIKMTg2Mjc3OTY0MhgBshgJEgLvThgBIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIx-ONrPWwlAMV6Yl_BB1a-DQwEAEYASAAEgKbdPD_BwE&num=1&cid=CAQS0QEABaugfXloIDWRtarN8nJjOnCPi0UDxBucLbJ_qakRscZtEuf55tZLeNrIt9R_MqySju_T1rwVf-TtW20cFoA641Rlx94SOpdTCK971TUUCRPDw2HudZvLfEoaiXThCADJWKQHis7VtQHiBDIAm6nuiOshnFRW3EwlOr8SROIvIPg6dHqQ5TMt99cdLMCLC3urWe0f2kZ0_SAvLC0w0YpZlLYa4jpUVP2Zje6CqsF474XbnYRzZTGVsWHqzsk4WKcRjzrq17GcwXP4FTpJVMiqJBgB&sig=AOD64_0qkHAkjrPGMNU7lEJossB0ooSAtg&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMIx-ONrPWwlAMV6Yl_BB1a-DQwEAEYASAAEgKbdPD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CNqm-paABaof9FumT_tMP2vDTgQOSs-f6hgHo27LC7BXWw9PYlTAQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTkAU_QeYdu2zpgg2BFI7LBLa2Erx2OXJe1MAPaUZBFJlPQuIPWc4mB8YdU-7M5d6w29g-sgqy07OnR9c4O7-miRGACOy0hQQBAkRdS6W55XM2AG8Wf5RvWl8m_PklK-i_VX0NJ6JRjNeAbKnBMBp1Du_IpwJfVEfWJmhk_qWk7sKOg4YhBcT6ql9bL_q5jwRx0DJ8vzWgPVQxP1k8E5At2L3Ahhp3Sw69zAxVrciJYbVJykPCfpu0IiXA2Ki68WF5MWHIdMmL0Xfj75b301Ku7z9Z2NO9hoq74_iGGXFc1JqgzVP2g-MAE3N-jidUFiAXCoYOSV4AH9rmSlQOoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNP3iaz1sJQDsQlWdA8-udY6J4AKAZgLAcgLAaoNAkpQyA0B6g0TCN3rjaz1sJQDFemJfwQdWvg0MPANAogOCbAOx4-A8xjYEwvQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAEBX9QBIKMTg2Mjc3OTY0MhgBshgJEgLvThgBIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIx-ONrPWwlAMV6Yl_BB1a-DQwEAEYASAAEgKbdPD_BwE&num=1&cid=CAQS0QEABaugfXloIDWRtarN8nJjOnCPi0UDxBucLbJ_qakRscZtEuf55tZLeNrIt9R_MqySju_T1rwVf-TtW20cFoA641Rlx94SOpdTCK971TUUCRPDw2HudZvLfEoaiXThCADJWKQHis7VtQHiBDIAm6nuiOshnFRW3EwlOr8SROIvIPg6dHqQ5TMt99cdLMCLC3urWe0f2kZ0_SAvLC0w0YpZlLYa4jpUVP2Zje6CqsF474XbnYRzZTGVsWHqzsk4WKcRjzrq17GcwXP4FTpJVMiqJBgB&sig=AOD64_0qkHAkjrPGMNU7lEJossB0ooSAtg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMIx-ONrPWwlAMV6Yl_BB1a-DQwEAEYASAAEgKbdPD_BwE)[Take Profit Trader](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CNqm-paABaof9FumT_tMP2vDTgQOSs-f6hgHo27LC7BXWw9PYlTAQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTkAU_QeYdu2zpgg2BFI7LBLa2Erx2OXJe1MAPaUZBFJlPQuIPWc4mB8YdU-7M5d6w29g-sgqy07OnR9c4O7-miRGACOy0hQQBAkRdS6W55XM2AG8Wf5RvWl8m_PklK-i_VX0NJ6JRjNeAbKnBMBp1Du_IpwJfVEfWJmhk_qWk7sKOg4YhBcT6ql9bL_q5jwRx0DJ8vzWgPVQxP1k8E5At2L3Ahhp3Sw69zAxVrciJYbVJykPCfpu0IiXA2Ki68WF5MWHIdMmL0Xfj75b301Ku7z9Z2NO9hoq74_iGGXFc1JqgzVP2g-MAE3N-jidUFiAXCoYOSV4AH9rmSlQOoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNP3iaz1sJQDsQlWdA8-udY6J4AKAZgLAcgLAaoNAkpQyA0B6g0TCN3rjaz1sJQDFemJfwQdWvg0MPANAogOCbAOx4-A8xjYEwvQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAEBX9QBIKMTg2Mjc3OTY0MhgBshgJEgLvThgBIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIx-ONrPWwlAMV6Yl_BB1a-DQwEAEYASAAEgKbdPD_BwE&num=1&cid=CAQS0QEABaugfXloIDWRtarN8nJjOnCPi0UDxBucLbJ_qakRscZtEuf55tZLeNrIt9R_MqySju_T1rwVf-TtW20cFoA641Rlx94SOpdTCK971TUUCRPDw2HudZvLfEoaiXThCADJWKQHis7VtQHiBDIAm6nuiOshnFRW3EwlOr8SROIvIPg6dHqQ5TMt99cdLMCLC3urWe0f2kZ0_SAvLC0w0YpZlLYa4jpUVP2Zje6CqsF474XbnYRzZTGVsWHqzsk4WKcRjzrq17GcwXP4FTpJVMiqJBgB&sig=AOD64_0qkHAkjrPGMNU7lEJossB0ooSAtg&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMIx-ONrPWwlAMV6Yl_BB1a-DQwEAEYASAAEgKbdPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW7wWVlxwqND69unrUWVSPOs6fesNHtO_38Se5528dYfJyprhVSU1XUD6cNU45KPo5S8307AynFB08dUAIg49tDNicGamgVr4RTzPOeC1jvDFkAIlM8xI625nvI1T2IO-E9kPxAfGZlCaD89hV_Tsv4pzC0qUf1M2lBd43rP2rQFoa6959Vk6zz4_gEoWP4XZ6Rd2uj1dxeqkjtC3Izr97sOgHOf0wrnACPxWm_dBiTX3Hkx0hRSbbx-JJpw6k6hWvhWUTMjho5Aji-SEEmPgsTh-3MHQKe91dDfjiCpUkkEMrSfiH8RxdMGTjJlA1edAQUzszHcD5KIL_l4aphuffga7X1bBIMRhtHzQHqKwuSPQs8V0FV3HmomdxxTD-h8byeQwJiGIs_7tJZGw6g0IDX-Frxw3rvYmoK5Te3gWCfhCIxT2OFkJm2YPPDwx4jdAPe2wKNNV2Iob8MCuwvH7AAiaESvyHpcRAD91bQU6K7grMy7-j3I-BtpTLrnU7XEjH4hEp3ZSbkyWSXFRFWI1z7FoES3314-difHcvlwsmPL9BFBGEGRt1jy0DFyEVgDo9KH2S8Jlfz7OT25P2yRSIKNrytCl_0VZIG4ko5TBp3cwyscN-ng0nozITP-UyIVlEgiDY5s24eL1Uaoeog3HSeHo7dnOEYDnsZlNn9aM2o_aHAXJfTpPy0_G1N47I76iCSPUDTswFRsr8hhHzrFjaqXPgawCS3SSj7d4VUxGi_U1C_09cNd8kJ9ainYdJaKh9QKHXLGosgFBrfzkAlp8QRWWHsyOBn8zLTMoal49fyIl5VQiVLEpAHDAuvNw4BlRoys5_pOB2ZJ1QJZfeguxPx-IHyT4riuDcbE1iR_ly3etKX9pz3dmX8ev_ihsd9ssDR9s_vV0EyT5a-eLP3s-oMopFH-BMfRjzavmek_eTjANzkB8UrxZtbZ8U4r1P4MYzAJt43Jk8E7kTAdNyObg6g79Z3LOQD2lJo-M5YLKSeiAVPOpgeps3hFxpQANHKyMeNydMafV8ioanWjzSwDMrxudQa5Lj2H4i7hsWhESMU4tIZ6eHxFPok34FV5McP32nygszF7bRmtEcH4vGU2mCDGxiJRLIrLwwKzoHPOXxEupLc5oFK-VMYfU_sFQkRuy4MyrdrxyrOF6GLWV_5Frip0Z-DBHSyBhBIqKVY6IFimENKtSqG1kv6_KOmVQ3_7U2wqS0X2LxE0Rku5BkNsLbyElMbttTShPquAhzLOnY0pH6tJUe-nnr9UdtOWhT4b2gFX6-KKVTrVXbyzt-k_-0DYkCHJFkhHU1Oc5NhmvNxavhl43kaIUxLNKIkwiS5WE7ld59A8enrlLb_r4mXCnibYci0i1qk2ye40GbYDa2Y2LPg80h_tyIroEnolkdpFQ2HSdFksF0m1YhUK5mKruPw-XmqN1mz5xDZq8mr79PV5Wpi4PsXIrDIjfNmm5wDG84udycSK2FsbmbUGApkg19V7WEIwKPwUo3mJ68xTtH4rVQDHR1_QXJc_vRkZDt1wwdYNziCUynxyZ6KkLwxOOI7Wo_4o35D2vh_u2I5lZNe-zoF153xFWa0HEhFm8_1CMbrSY_I8CunwY6iGX2ft3le2ffIZhnqPoL1E9-NdtI_0blC9ljSmrKSzzDNg0YnpM3kXDivzqqrj-nekqgCQlV3L7TF7C0riiGSFDyFewxo8znyj9H4g-miDtN6elsfm2EzS6CnDeV_fxLrk5DYOzgz0X0BFbPEO798deD5hc0SUbdlmAEVqpc65ERS_fQaBmHueVVm0BWmV0obKzQj0VX30jnVrpKYwCGz7AR6o7BD5OoHmTTp2lQa8XrS5AV3gDkZdp2dGnwn_X8IXkfg5TF4ZPTbvvu9BoA5fVxm18K99i9FJVhAbY0AkU__1ogDpPwmPxRI4cJPhW-jFzw_yTVrMIXRbGfFamSVLPzBX-DSdT2Ahz-IJOXjDrJFNUNpuXR0Erd3pOia8Z2Lwapk1_f73CWnwGDDThSCEFpt0jLar-ngYVgZ8-y8_bjwjhCaQWRUWbgXBFByUTKY6O4nFzKAnqgYuMeMEAOpVf-fPe4_mO2PitxZu5lvHk05lSnuBVbcm6lPkNn4FjcG8zTYY9IIpLfN88NqDzx32UgCeYtTzvdEt1KgFyIyqKsqnGMDLCyWCj_FkhYBaBOmEXpgLJ3Mbq7kXGWZxcJwrPlafZ5_pcQYyoEkRFCvVLc4IqNP3uICijEfKMKKXKw22VrmQo4fZwAWbxb7I_C_-zDKAqaC2HxkTXeEH72pm3xtEFkVpO1_nl6DHKUpvHrF9YtnxPE9oRdKOHtKlpIfzQLyidK-8paOGfVJ0RkhlbthPnAcbNRAyU1qELkoM2v30JojwIaUlRKOuZRcJiTL5rY3nT6EcvxDpj7_2BIAYa1qizPkGvUPTxV66cyxgBXfZR4pI-179ReOfmsIpUrIlesWjA&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR7SPAss9o-eL0R6Ee9gDBvkQD7qItria46pNRz1ai-OI6UXXiZ2i5qA-tmiY6zhAFZV_LdX-PCbkbcd8DhkmyfY20FNA)

**freebcp** is a utility program distributed with FreeTDS. **freebcp** replicates (in part at least) the functionality of the "bcp" utility programs distributed by Sybase and Microsoft.

**freebcp** makes use of the db-lib bcp API provided by FreeTDS. This API is also available to application developers.

The manual pages or online help for Sybase or SQL Server can be referenced for more detailed information on "bcp" functionality.

## Tables And Files

**database**

: The database of the object being copied. Optional if the table/view is in the default database for *username* .

**owner**

The owner of the object being copied. Optional if *username* or the database owner is the owner of the table.
**object_name**
: Usually, object_name is the name of the database table you wish to access. It can also be a view (and, subject to constraints, it is sometimes possible to load a view). It can also be an SQL query, cf. queryout, below.

**in | [query]out**
: The direction of the bulk copy operation. 'in' indicates data are to be copied from a host file into a database table; 'out' indicates data are to be copied from a database table to a host file. 'queryout' indicates that table_name is in fact a query, rather than a database object. **freebcp** will execute the query and write the results to a file. (It is a good idea to have the query return one and only one result set.)

*datafile*
: The name of an operating system file.

## Options

**-c**

The host data file is (or will be) in "character" format, i.e., a text file. Encoding is determined by the client charset attribute in freetds.conf.

**-n**

The host data file is in "native" format. This is a format that **freebcp** will be able to process, but is not portable or readable.
**-f** *formatfile*
: The format of the host data file is described by *formatfile* . The layout of *formatfile* is identical to that understood by the Sybase and Microsoft bcp utilities, but is too complicated to describe here.

**-b** *batchsize*
: The number of rows per batch of data copied. Batching applies only when you are bulk copying into the database. Each batch of data is effectively 'committed' into the database. The default value for *batchsize* is 1000.

**-F** *firstrow*
: The first row to copy from the input file or database table. The default is the first row, row 1.

**-L** *lastrow*
: The last row to copy from an input file or database table. The default is the last row.

**-r** *row_term*
: The row terminator for a character file. May be more than one character. Default is newline ('\n'). Cf. **-c** , above.

**-t** *field_term*
: The field terminator for character file. Also known as a column delimiter. May be more than one character. Default is tab ('\t'). Cf. **-c** , above.

**-m** *maxerrors*
: Stop after encountering maxerror errors. Default 10.

**-e** *errfile*
: Write errors to error_file. For uploads. Includes line and column information, and the row data.

**-S** *servername*
: The name of the Database Server to which to connect.

**-U** *username*
: A database login name. If *username* is not provided, a domain login is attempted for TDS 7+ connections.

**-P** *password*
: A database *password* .

**-E**

Write the data in *datafile* to the table's IDENTITY column. Without this flag, the identity data present in the *datafile* will be ignored, and new IDENTITY values will be generated for the imported rows.

**-d**

Turn off any logging. (Unintuitive, perhaps.)
**-O** *options*
: SQL text to set connection *options* prior to the bcp operation. If *options* is a valid filename, the SQL is read from the file instead. Sometimes needed for queryout. Example: " **-O** 'SET QUOTED_IDENTIFIER ON'"

**-I** *interfaces*
: The name and location of the *interfaces* file to search when connecting to servername. Overrides freetds.conf.

**-h** *hints*
: Set bcp *hints* . For valid values, cf. **bcp_options** () in the FreeTDS Reference Manual.

**-T** *textsize*
: For text or image columns, set the maximum number of characters to request from the server. Defaults to the setting in freetds.conf. If not specified anywhere, defaults to the full size of the data.

**-A** *packet_size*
: Set the size of a TDS packet to *packet_size* . Not sure why you would want to do this, except as an experiment.

**-v -V**

Print the version information and exit.

## Environment

**DSQUERY**

: default *servername*

## Notes

When connecting to a Sybase database server, it is required that the TDS 5.0 protocol be used. When connecting to a Microsoft SQL Server 2000 database server, the TDS 7.1 protocol is required.

Theoretically both Sybase and Microsoft support the TDS 4.2 protocol, but in reality they implement the bcp portion of TDS 4.2 differently. FreeTDS has no way of knowing which type of server it's connected to, hence TDS protocol 4.2 is not supported.

## History

**freebcp** first appeared in FreeTDS 0.60

## Authors

The **freebcp** utility was written by Bill Thompson ([thompbil@exchange.uk.ml.com](mailto:thompbil@exchange.uk.ml.com))

## Bugs

Currently, there is no support for text data types in **freebcp** , when SQL Server 2000 is the target database.

## Referenced By

**[datacopy](https://linux.die.net/man/1/datacopy)** (1)