---
title: "argz(3): functions to handle argz list - Linux man page"
source: "https://linux.die.net/man/3/argz"
---

# argz(3) - Linux man page

## Name

argz_add, argz_add_sep, argz_append, argz_count, argz_create, argz_create_sep, argz_delete, argz_extract, argz_insert, argz_next, argz_replace, argz_stringify - functions to handle an argz list

## Synopsis

```
#include <argz.h>

error_t argz_add(char **  argz  , size_t *  argz_len  , const char *  str  );

error_t argz_add_sep(char **  argz  , size_t *  argz_len  ,
             const char *  str  , int   delim  );

error_t argz_append(char **  argz  , size_t *  argz_len  ,
             const char *  buf  , size_t   buf_len  );

size_t argz_count(const char *  argz  , size_t   argz_len  );

error_t argz_create(char * const   argv  [], char **  argz  ,
             size_t *  argz_len  );

error_t argz_create_sep(const char *  str  , int   sep  , char **  argz  ,
             size_t *  argz_len  );

error_t argz_delete(char **  argz  , size_t *  argz_len  , char *  entry  );

void argz_extract(char *  argz  , size_t   argz_len  , char  **  argv  );

error_t argz_insert(char **  argz  , size_t *  argz_len  , char *  before  ,
             const char *  entry  );

char *argz_next(char *  argz  , size_t   argz_len  , const char *  entry  );

error_t argz_replace(char **  argz  , size_t *  argz_len  , const char *  str  ,
             const char *  with  , unsigned int *  replace_count  );

void argz_stringify(char *  argz  , size_t   len  , int   sep  );
```

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUEGLT3PP3X3HwAtzSjxpU2rxYJ8OHelEu6uYZkoYN6vakAjoeyKhaDmy-ip9Rmqn-sxrTUALl1BXIkUe65AvHr_4hMksv9Obc_9LjYc_VD1ZKM2sOBBKVm-oubZO1e_vQs5g6F7gqr___FelMCso7n7dmKldiEWkY40wEwHw_mxzH6aNA7_xzg0yINHSmzlZfLRelZ-AVtOn7gFK7Vs4DchbHgOl7aqvm0WjDiP6z2x1lqAdw8V6BZvLoBUWVtG8fBIWZPa2q2bdp3Ft47Q29M013MsfQIWVuPHYj60Yl_b6kIY3Y1cxynn6cQrjO2nAoZsYNR6euwE6jeSW4Z8XmYXgYmzIfOdIi-MasGIcFAeicmmihsabZdRaDp4UXi-YM5OH0KT704xWLsbh8CgKNsmwbgKw3yThgyiMDPgvCpEG03vyMMm917rNUJlN2LfsoqP8WS78vngIQF-jH8c1QlyuMDqS6W7l94ylS1rTU-DU3Vn501WR01z8F4v3rn8UhwzZG340W1gy1Mt9wGfV5iZJKhndeFZszt151dbIBfSQ6NJVqRO72kNutvHH-LDFGvjvMLVV8PIuNHCnVSWLVwoogms-pQsfYOH8d5BaOpxkFJNJ_todwlgTJATL50P1AgJwIEC1fNDX6EreEpfzZVMifYPW-xQTL82fZ8E_Czvn_l3Vrn_TBzd0klfv6UFV9V2jvEf_fvUmBmMD9zQCKqKMVUz973_13WH4lJTeRUncUeDjSCOW7tuLhVe7LlKhCI01cpGUQo1CQhiBWUMDHMIHpjTpcs-cGMs15EMt24elIC-zUh0jcJv206LoRfhq7xAj_th8n9xZo71Nx5JejeatC5OKMMKoyh452H5oQhbi8jeXWRR9aYdSZgxoCUTjKFhQxwxF0keqAzYZ9pvJwqUw-SNXjXRR5mCmWo03W7D-yJGgW4HxQvqLydN9dJ0U-nJmxTHAkOj-lfz3-9ykaNDzR6UWhxw1wah0V1Rl4WYa30CEyaJVOnzOLmZ0vRIVmm_ZtfTsG6CSYXirpW34NwSedNHu7ydWlXq_IiDWtXxd57CXv3N2L1T2SsDkKB88e9x_QYf4OrVbkhAKZ45WXWgQFJMyliufYdxR7_a8nQA2y83mF8O13VIZV9dPMO0Yilbu6_wK5YTyhrwZTPCmTRHPrAEKrbl0-uejq0ScXnoZKlQibLMS-G6s0qKD1IWHX3x5enG4gye9U8MvdJuoqcSC6ajXz2Sj-SK70ELlEB7ZSYNarmAjtKVnR4Yu-gyfB4i_UY0To-0fDARGM1SnHAgEeElLJFdmS-xNAOdqFcZQXhT9GOpHwfKyH9637lvMDNwhqEDQaSphZZ_7VEGcPhCqxOzUaii14PYTfuYhqFvuRfSly1s4sCULFadzwTR5M7N0UUGBnQJjyPKuwDJtVOROB8P6QrPtH6SuOxorx7KqMy27piS9atZuxjgcdjQF7_8aZFZK1k-sToTkMJID4aJTDIZlTekA-TY8tJHBClDY76jSpnVXkBRnmDd2O4978uZvIfuhbad34OMnQGlvxyLGBNBKzFu-075KI8uz1m6tTjt6iXvP-EqUHrrwg9kSVAzqa3dnAbwCT_LI47KfQIq15fyppvokSXuHEQmWynNTM6_zykfRu8Keso3DiskiM624tgvSsQ6HR2KNv8VpC_cnqw79WmTvNvwPyDMqgrwBSUgFDAy2O1bky6brkCm3JDbzUyQJxMXeEsow1ZPYgH8qH4jDb-34XWS9glN7W6-MHiRhxRpqGBbF3yE9MeSwv6JIYynLsbyNlZOXjsxhUFVpqkMf5XU2fCSAkxflMYrw33mRlVfW_iRq4malI4gT3oj1WMaWUhmQ3kFFvjfY-C8nEDHoTFDk2F4Gyz6_7dICgbE1AQmz6frpeVQF_I9P0D6YXWV_DxkHhwXe2oRGLsBbsZh3vb8Po5FV-sx1A9AgcJb_dK05sVoqIsTC7sdp6OClOYkoBoYCKx6agyVB8mE8WksiB0vD7j2bp8T_ownbwJbHZYkBIKuFkQHI_yLWVLcNcBTTV_7NPql-u5UJTzb_4SVRazfX7jfYBSfZeKVUds0LEgS4RnqgmztSm77iv2VfEG84B5JgeiF0HYuAFz6f5L3adtUz_cvO1464j6cqdt3tsRz0SY0Rn-jkzprmnipT9drZt-0f9zvR3asRg2LSCbjtL2uCyQ_xsJib02vJzZy2012haFkyrK7gKAiKH8axnQ-JggBdB3mMmBzr6RtYYCedHGLam8pT0iBv5omTcGV5DIDzP1YW9TDYjEqTAnzMDGEOPA-jknpojVbSI3HxxqeEwvGMFV1aOkTwbUmIN71CwG3Yg8sgY1K97IrnPFU3g2KfCquM6seeiPbFzuHMyghHr6DKbFLjE7XmLSDpMaXvem2u-R68rO-wuLV0pmeuJtcRp1rMPBEFAYqCtsSUk3MzEX25u6mez4LI8ZDnaMp7TndrTg0GmWiGUOBDLf2mXuzSGFdmy1_ynLDP1t4ZO-0SMWc-N1XLJd8HXX89FBnfD7cp9PW-BDez3iM-RsBkl1CwxuFP9cgMUz_tpTy7E&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTWcnMxhdiL655XrSH8jHtFrweV21RRELDU8sWYm0FVyxQ2Gxwdu7IJAVHs_xtmMXoWSKceImWOYHvrGdjH5Ixf7Um-dg)

These functions are glibc-specific.

An argz vector is a pointer to a character buffer together with a length. The intended interpretation of the character buffer is an array of strings, where the strings are separated by null bytes ('\0'). If the length is nonzero, the last byte of the buffer must be a null byte.

These functions are for handling argz vectors. The pair (NULL,0) is an argz vector, and, conversely, argz vectors of length 0 must have NULL pointer. Allocation of nonempty argz vectors is done using **[malloc](https://linux.die.net/man/3/malloc)** (3), so that **[free](https://linux.die.net/man/3/free)** (3) can be used to dispose of them again.

**argz_add** () adds the string *str* at the end of the array **argz* , and updates **argz* and **argz_len* .

**argz_add_sep** () is similar, but splits the string *str* into substrings separated by the delimiter *delim* . For example, one might use this on a UNIX search path with delimiter ':'.

**argz_append** () appends the argz vector ( *buf* , *buf_len* ) after ( **argz* , **argz_len* ) and updates **argz* and **argz_len* . (Thus, **argz_len* will be increased by *buf_len* .)

**argz_count** () counts the number of strings, that is, the number of null bytes ('\0'), in ( *argz* , *argz_len* ).

**argz_create** () converts a UNIX-style argument vector *argv* , terminated by *(char *) 0* , into an argz vector ( **argz* , **argz_len* ).

**argz_create_sep** () converts the null-terminated string *str* into an argz vector ( **argz* , **argz_len* ) by breaking it up at every occurrence of the separator *sep* .

**argz_delete** () removes the substring pointed to by *entry* from the argz vector ( **argz* , **argz_len* ) and updates **argz* and **argz_len* .

**argz_extract** () is the opposite of **argz_create** (). It takes the argz vector ( *argz* , *argz_len* ) and fills the array starting at *argv* with pointers to the substrings, and a final NULL, making a UNIX-style argv vector. The array *argv* must have room for *argz_count* ( *argz* , *argz_len* ) + 1 pointers.

**argz_insert** () is the opposite of **argz_delete** (). It inserts the argument *entry* at position *before* into the argz vector ( **argz* , **argz_len* ) and updates **argz* and **argz_len* . If *before* is NULL, then *entry* will inserted at the end.

**argz_next** () is a function to step trough the argz vector. If *entry* is NULL, the first entry is returned. Otherwise, the entry following is returned. It returns NULL if there is no following entry.

**argz_replace** () replaces each occurrence of *str* with *with* , reallocating argz as necessary. If *replace_count* is non-NULL, **replace_count* will be incremented by the number of replacements.

**argz_stringify** () is the opposite of **argz_create_sep** (). It transforms the argz vector into a normal string by replacing all null bytes ('\0') except the last by *sep* .

## Return Value

All argz functions that do memory allocation have a return type of *error_t* , and return 0 for success, and **ENOMEM** if an allocation error occurs.

## Conforming To

These functions are a GNU extension. Handle with care.

## Bugs

Argz vectors without a terminating null byte may lead to Segmentation Faults.

## See Also

**[envz_add](https://linux.die.net/man/3/envz_add)** (3)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW006ha998_WDFm5IJABs7XY-gk2qrGkfs7libpSawSX4bSE4250MDS7p6xRNgNWFB-Ck6rHtIedWyBKSr8dNWC3h6niiWDmnpjxrYflrkbCnmRzGGyDX1vuy8YZMgYn-lLgi5LEYOBuSjwjCFvzWHmstaiL0qch2-BHePGRLwpVdqc5tUNWZP_OjoqaVaP9kkziRQf1_yTxALepGUog3Z5Criijbdaa6VMzb2hxxzA50itUcSwngSPcG54c0wDURASq-8__K4180SQgThPAMr_j4UNGVGirKBxK69bTslpVHsHY9OF2DOtGj7mnOlwr-ANh4ueukr1O8fwV8MBSwVnDhQE14baUiPIcoLi8J_vwBT5sd-1RjOyHecjjL4daefUMvu_FI8vbaOC7yS236E5XmkQat6y4bEjEnstYxGjoyagsZ3bKn2uM14cWcMi8-LFXXeyo58u0xL0STpNOe9PFHt9zIrAgFXQiVVoyu_oZ1KPoaW4GzvMmrzzB_CDlVKaTDUj25vokrruoy7_vMhj5XpMNNsFQTikHYmPQeTxJ27RbosZ_LlvmtwDXmUCZMlDMVTlAXSFH0FNA6UY84fTpWrzRRtmF8-USZ9aMIainnFOtcF8I2O-kSy_buclrV2VW2SAmGHBQt-M0sQzskzfNSBHAuKlFnYjOCmh6zRwvN_K-BNjSq8ApGHWr87Iz247rsqwYOfbKDHMARgisDgWGLho_gZ8sSkcqUmSdnXB4QHnOhSniXrP0gZDpIp7KwTeE3iMRxjbdHdX_bL-dM3MLEe3APxOTk0DV9G5nOyu4kSUo1E5Qk3JiiIPKQGPktPyNEF5A2ydtJLunJ68CQBk6sTGq0asYRcZvpmz19wiUqE4mzO_VYLDYSuZp7ZbQmP-U8aTuxL894i66gIKUgTC473Ji_pqX-_SV0jI5leKaGck1UrR_KYXVAc7XAU9YTg0RyBLqWPss_B7JezypGjbOyQchu8eUZRnd1jqIwnlo8qMqGOZvQNQqce8pzbXUdlWWvKlbemnDbGiCcQstGvn90iNWpbERk7nJcaqVxX-_HEk2OJ3QaDBp7L0G31UU_HRTe7zxGiK7An8rwZhFIxYTgHBMuXEwSTknQpK5KYGrqZFxiMTdsPS_ePMivm-ZWImDSs7fyIkQ7TNv5PRZxTZbzn47uIl9pBnuB6c_3ELGaGj0G8iRC6g0OHGor8mOAgUiENqssvZNN48-kNZ2onEfcnCS1nl6PxGuj5PgyPvssl2FMXm17EYt7Kc1iu5wDcZQsmLfSy-Ejq_r0XBmb59Dp7mnEs7OU6nApJOUDaqDE5UJRtVGxv7tNCEGLZcM4RxrcfWITunryOLsiKchd10lyp8dlo8Oim5Syvc1TGxQ7hIJeRub2Tsyx6uM_1LyHGrk3nN8W0xW5bc3EU6WCglrkTzh_HSj4YBpBWguVDQ0DjVwqfMv82LyHF1YGwdGfTLCgVxM4Uaa2XbaO7dwWq7d4s0qZ1jKH2TElZW2KrAdOrr9VeInYlM5N6Ie1jGnFiOiJTP7weL29wqBGmK25uvDiAaOR11M_yeYkYSe5wuGYETwOT9xUx32xuDV3BXku6sYloIUcqpW2viQT8fhIOHTG10YI08AOVpWUI3UxqT7WwPZpGA0YKoXPkdtSd-Z3TsOTzgFouRPFSK6uu5ts4RYihnvSPHmp55AUr36BMCTysVfTYbYvqMRqy5OdtkfTt-Owa9K_5nkAJ0o6Ec93CDFYgcx1G6PqpbwwPthv7NwjNCIR6_6qsPXX5At3iLOGpL0VyWs6vrZ-wV0__T_-CDmIXsRibna5Q6g5_t6Ed0s10k7lRx7ZCbT2Xk2gZOWh1OH8ouf1eLxPQN_lgpkpUP7zIBCzw9p3lPjmI3C0XU-7LRax6ty6NNOvyM59W0kQ8V_j2yJP0kLj8v8Ja96m5s7rmP-Q_KpphJ25_nfdr7d2S2OeL0rrGtEJuLYH-dWabhI4mu6iPyvLq74noiqx2XueQfwjaebpJNkxheoO2WlwadSKon-M6nxS4EtPbLUay-eNtzf4QnNv4KbkhbD3klRpyLV81mZHPM9w6erJFDE5FN-k2HfLT-t7v1PtiEmpw-riIQfgm_UgjKi5wIF-Xe5mMpmg13ogJREMe1XWcsrQpMPd3Jt6wF5xo0AzLpf_grdn5nHT9tw19Ra8JdiuJQsE7sbDk7kRABCRp187DyFGhPZQrwjH43ZdXxa8qseYUZzlLejCzOfWKNwr9WJDLvLGPDv75aeCufC2U9C51V1F_w3eXBR7m6fpJH6ZhoCJzWa465J9cjMXpHTqXCowNt8Mzqz00BLJZmGEBUADPCKDBQMU5Y65P8CxsnmgIwiX_qwaHSZ0u20nEXWCq8t5IkeKyQV62_lcBa5AL7iQp2aqF9CalNEsb9r_1uSXl7ofNvq9LNEAH8V0jxiW3veI4l2MPiihB_DTPhUOgQmpZUKUUvm-LiTzgPAvXr6DsdisP_6cPZpJK9qgf4fqeWWldZqkUeGqD_qsGFstxCeYKHIJSPs36wpWwkCZ2zr36-e-IkDMi04kSy4DrwJCv_&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQPJZ9watQyTn-rqIzBM4NoDaUB1MCUYnj7EHcrtIoTEuOS9-TSYaGlyrdMka_GTOWZV8Mhbj_27AJ-RROkMn4YqQim4w)