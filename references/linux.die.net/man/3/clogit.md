---
title: clogit(3) - Linux man page
source: "https://linux.die.net/man/3/clogit"
---

# clogit(3) - Linux man page

## Name

Clogit - log server messages in local log or in system logger

## Synopsis

**#include "Clog.h"**

**int Cinitlog (char *** *cmd* **, char *** *logfile* **)**

**int Clogit (int** *level* **, char *** *func* **, char *** *msg* **, ...)**

**int Cvlogit (int** *level* **, char *** *func* **, char *** *msg* **, va_list** *ap* **)**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-DiVnjfp9eaPX_PlKgOLZboPjHJe3Plee0pSMPDP2E_uosmBYwrRWcP0HFiZ3q40TxFrsCK5V_R0cLuuTJieBnhl0nVnY5Cer9guYvo-mx7Pirby3w)[![Advertisement](https://s0.2mdn.net/simgad/3186243243671837807)](https://ad.doubleclick.net/pcs/click?xai=AKAOjssUaHsEEeqlEJRTUc9lZhEzyuS-FdRwKMak7xoxpJ8xL7CX2uTZ_z_OH5YxrQcQgcw3UOR_KwAUFeuXSy8avpynPvLuZm5MO7piY39duVqMqhsR5zPfuFHNQPaccwLbaEaYIZdFP9_iwg6adh0RP88evzGCiw-pj9fUS_1tHIJz7fM4w1GVVeUj4I7oAOzBjnruT5FHyjy0ddlpKAr4_-4ha5hsZqjaP9QzkGWxg4pScQIAIDbcVEGgg3AoE0jeFE0WFi9iysTE6jsGfaSsKFWP2wVf2NGQ1bDEecye3JC_-RA-ZaiC9vrv6Vl4p7g266V9KV9q5nLN6lkgkwjUkEV9awEuerpM9ZfQCRuYmH6KT6jO0IaNlL7qBFA-pHNPupz_l4XarWLx86BSy5QPv8XhSHl9ET5Q8sahF6UgysGQZ8u3ihYRalHmnhFkLLq1BDmnWakNK9bG7TnEauR720n7NctFlnmaNmJ2YIRzqgaRLpRvdwdEcXbpnva-9VDH6oqQq8Oidt8R1JjSqT2Ie5iKk4hMDB1AFE1z5N0gowufaV_fYi79vFdrXXMYy2VNJxRTAH6V-XWLMQRl7EieZfOsI-yv2H1hfZ0i_lSWszQJe8ernu0lSAYBbzYDLfqI3PsJnOlDwGOVrjx3lmd0QDCjaCrp6XkNM151Abs733YpEVJV-YsUnJjboGEQNPsrbqeKcqP8L5mnHjoiZOQe97cNJC18TNWynKmPF1mc8Xr5duwawvJ22Q7a6kNTLYaHED1JUn5frchlmDLuHw3HOnmxK_-un4yrk_cO9MZnblW4T9P7Ne4S7HIsTmYoeN1fJTxGNp8spjqv0CtTMtEl_HCI0jpiCcK6QPDg4zKLwYdz8iR_Y4fRB62ioVFvIvBoQfi9z69kjv56MYGTCQk7MBal2SNyNc6jsmCkjZLdNi9v1S-dJp7BrT-KpQXsyWuh0TSfRCuerbe7qSj087V0URE4Sp5loufzfUrH0s1uDIVJg3r-ldOC95bhiKkN6qLSCze8sQLTljqdSy7Ye8Nlfqnd_lLRDJypCNil4FdXlYN9p6wCEOKDLQG_dMN4QRwfv6Sg6XnLmvv6W-A8SOxvYytWIsCBX7hlFHlJKnIcX1Vnu0ftmHZo5ODJHP41zFqLfAVIAf3MVG9ccxBK6RkUkOosNombavSaYEmepM4qKCo07QEI_gUk6Ie0alVngjzmiPHPmJrKOt-y2J5saXNq0FO83chpQ8JUJw9OFDA3qKPryp6XA2mskVJPuvEkOJS6hFxkU7JoGvFmPV_dVxioPWX80BFo1YLNNX1Hr_nna6ARhDiTMRrmMv11PhMTM8dLWpAg5_fPomkmckXyeouENsRjYnVkb2FJYZDl9lnfmc1hwer9ysZZ18-fTYg7CHkSzN0gi-t8gjsMx5B--1SUJA-UoJysmqGU5gceckkbto1cjYgU21LYkTwtuE__OjNfx3hzHZ6W37c5NFYmMMd5LBiaLqMgMmk67XSuAmijof7cIRIfLUUTKh0mIkGFl6yelCpltBCjzmM0Yw56ejxC7jxf41GFwQ3QwuRIWF6yJYke9bq_qyQX1QoGOEjuvRrSxbAm0ieeFwH7CVu_Sl2yoPoRIHqzmq69eZUUmqpuaclOZv1HabGsljp0f8DR4wopGYkqZPcWZkFXyMMX86WO5AgL-RvDm0dy89qIBlcw_6IWKeA-UBgq&sai=AMfl-YRqR-zUFAwlILD1s89DIkbGvhR2gRWdLJNDs52q7a0Zk5p6eRn-45WaVHjWC0-Qetj8g_zxXjxBGit3ccgoCMh4y5C7KQXCENE_E1keziHR0h0qs7a9JneKZ3xdenZ9RdLay_RBwZqNU4LzT2UJezaokKtVW-REFEfvYbY3hDeCcR8F6uUT_uY-6BsALerk1dkZIf4k7NRJKHRHE2koVYkMRzW98Dko4ydeF0aOS3p_-J3UCehPuxBLlPS_WvE7oyNttLbZczgLZC8ET-aEQv6vjxRkO3tUJW9PNUi5oSdwZ4H03-bFaQFfgMUMDPFZm5aBbmeuLtotDPqSTpAyD-3JyYLGe2tcPatwwVsKFoo7INn0Q7AUtPwAZMjuIMGwu0kDX60gwEsiatpzQFUfNritVM3A1vGozyuWTCCAPVMCME_exjUhCb-NXK3UPsFN1an9fOCAmcBR7-30wpyU2GPLmtZv1oneSi4KT4oYPUok1eOMwSYbA6BzTcSvtjrfpOxQxaUCfOvlJbYT28QmypL_5BljHjiplElH65kPTRGl2AqcEz02ccE5y5nivHT7TJUpvhBYQVlH2lDyb5XilxdDMhAxtV9hJJQKErfNFffk2TAHu5d1xQoidGf6oQQX_1a1wRE-mNYvOLcD3WcFV7swQSAIU3_tOgf6NaV4VEgYTwvGGCtZDQo1qjwT76yxbddq8yIOMHWMtXF2XqRRMfFD4Ln6l2ii0CO_ba8zsUua7lI61ej_LbhR_hEi1MA&sig=Cg0ArKJSzB6QrISmXH2i&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUQIXbXB5A1GcfqFm9MYvkV51vpFbZWsHv4wdy9NgU_DVrg3iIBPmS1E6-bWRwNSfrIvsldyQaTdr93XnYjDXNzdFZnX3fbCiuj4zMAwCur_ZaBUhIHOWnup_4wjjWh7WXpEElL4wifIIr_TYSHHRqrlqb9ic8nbyXujKpBcfKUbPO_JkYe3E1gE2wkROPdjV9sJW-ri1LkKx6-o7pG_1yaRFQURHK921vr-yHVbw-M6qRyMuTcsvpPquOA6P8L0o35e7fCfXz0B0UCX4o8UaMQdQ4BKyO_v_xkBcVIo1Ds6tnABizMl5-8uQ03hb7ZddXSF9J3R_MuJVE5xsLfXO4t0rINkfv_RFRYmBvUpjxr4j-OTCz4Dy_8GPipVgCAiqrjkUHQKkCgvXm25F3lHKgMXdzx4zH5Sf5dybP7BZs7gBwHGDkY1vTnOmCcFBTYdYT2NGyyZMVRrB_hyVS1DvOz--LIVDL8rDs76OzMLZRdIQHBEYC-40L_3lN8y2B33m-Un6CzNdDvL0G8bN1p1qZamdvhl3R-eZIE9GfaYAI_V8H8hYAgV6AlFVRiWRFxR0Wjo4MWsa0WNN4XFr1aEnc_rf3JeyNw3MW5JKW1K5CLK4cwgkV6I5-lNUVfX-oijzCTXDBOdgiUBDfKQIzYlC-0RxwbLZMa_9DgNn4q_DmwyX6pCDL-kOAWhU4JiiLT03mHthFYcZDdo6fL0ShfkfA3f2aHHKg05eHQM8Ck3U_vZ_JGM8pFWKU3ZWJltb5V--ezFVEH_Mj_0PRR1c4K_ml0FBgIg99lH48PecnWy_MjPDqM0UU6-fp06ZmYmHpvixUy5_7yjBgrBzg34dBtHs_JM4TcDVu-hhHk0PzejapewfunRoDwolq_6tfsQxb-NIZjQQVkstLVyK1jn1JntgervGED75PzH7yugiMlBVrQXR2AaSdj6H8ijxqlrPWpIG_iluHBqy-76PDDAf6XvYOHpi7xQAM5nWBJx1Y-BUEM7eEkhzQSAHQiSTewHD3Pdsh4q5LPdH0sxMbmcJAHs3PEdFcoocbSILfSO2w7VV3sQ44pi7BKDPBqTUEYu1AVX39eTpVyXBniONuRZT7z9TJw3DP3iLzYHJ3D3rlqNnr6v7sRoy9eYoAXXxiD1DsNjhlPK33Hi5U71Rxhj8VkLvFJ54DInShcyQT-m8PzDjdLbMSyrAtU3qYgktqxNO1WYFio2I2cQZ-davdRHI5kW7TFOw3T7nPxD8DwJ69-utvOXv8978oSQTflmQ_iY6tu15POB-XxKuGxqBE9PA9qAD0ZMqYpTk_Hn9u6EYXIzveHIP7_186dOgqJMELEhQ8CwtD_5Bb9xm8AJAUsNOEKLyobMIRhvyDd5nNpMk5z7OiQLMoharl9XesNk9lVgvoxW0u_pv97ozb9DJVCuZPPLC6nM09sbFgjwirswZURVwTS74ky_IaDRmwQVmkA4hW2-kRWu_dv6te62rRaBkm4-KB_LItTRf9RloTkg9QLrquyNti3kDH83x7DUneSV3B-XJLYO7MDrX8RGF1E4WPhChzsvP_9pjidjkRgmG94Ffe0guaXqPMtGsI0LBl7Ywgq7DCB4GNm1k46YYpKLOYQ4xkKFMAV-cdW9iOz2dztf-1DSWNMou4XjM7XQulqWwkCG39M-KUyo3UwAWDQZZOW_cNTBKIZpXPywAoJMklpmf2CVHu9EWDFLzk-L4sy7wYTaU11KmT6sL-BaP7X7EwrG8ye39wb-dCtiQzl3d4zbvPwk8vG5GBeAXaxFT6Vlk8vx4QZhLG7146VzFoyGu1xoYQbOVRIN4EV77c-X7rswzKDjuZeka9fgYPgx6vt28S-rfZ6cqmjCiIyaWT9amsZfr0L6WmedeAdjNHkXoFC3FD0eTkLBxyDT47oaCDFldM8wrOENgZaCk4dwE5_Y4yuDVcVgeZC8YHmlRrdZLfzX8DhbJh7OMZWsbEdLXDNVRCLcU_gKj1Oopt0X7hr6zFyYpYUuSnv1auQHTcd2rBZwzHZhVE5oeWPbV8VVDc3fVN8s5N7sjqz4PFPED6-VBq_3Xf1AmpQyNp8HDLm4NMGy1C7Cy1ghZOOn3ylolp9e5MhsNeaxPPs8yTWd0OUNHIKlAkFWhwrSHm1rxB9QwNvigYNRtBviCaetqinCKJkzeUuL3PxMjW3sa9Q6Ih-Poc81tvrsPLmFAWgu5EL93g3mt65IqYzaVzFX3i42VU_0Lx1uwHrOv4i1-m9mXEaqd75H_nKQgSAahU8GjOQRFkIo0mnHUVoC5XXRpJlH4WfG9OkmFeu6-V3vJmF4uKwSWxK5NFvVxthe5qakJ4h0iu72aTHg_i4FZ8ofsfYsUDH9vf-CvqIcvKiqdMgwg)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTTI7D7RE1n2YhR5OkU2MFJBi0VdLziIfmOKA0VABoTDZyJCnFpdKHh20ivSulndQfo-FpS_359nPJ0FREwvrEa-UPbLA) **Cinitlog** initializes the server logging routines.

**Clogit** logs server messages in a local log or in the system logger.

**Cvlogit** is the same as **Clogit** but takes a va_list instead of a variable number of arguments.

*cmd*
: specifies a string to be prepended to the syslog messages.

*logfile*
: specifies a path for the server log file. If set to **syslog** , the system logger will be used. By default, only messages with level at least as important as LOG_INFO will be logged. The level threshold can be changed with the environment variable LOG_PRIORITY.

*level*
: is associated with the message. The possible values, in order of decreasing importance are:

**LOG_EMERG**
**LOG_ALERT**
**LOG_CRIT**
**LOG_ERR**
**LOG_WARNING**
**LOG_NOTICE**
**LOG_INFO**
**LOG_DEBUG**
*func*
: is the name of the function that issues the message.

*msg*
: is a format as in printf.

## Return Value

These routines return 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**EFAULT**
: *logfile* is a NULL pointer.

**ENAMETOOLONG**
: The length of *logfile* exceeds **CA_MAXPATHLEN** .

## Referenced By

**[lfc-dli](https://linux.die.net/man/8/lfc-dli)** (8)