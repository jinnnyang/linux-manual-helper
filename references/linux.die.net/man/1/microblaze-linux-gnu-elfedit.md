---
title: microblaze-linux-gnu-elfedit(1) - Linux man page
source: "https://linux.die.net/man/1/microblaze-linux-gnu-elfedit"
---

# microblaze-linux-gnu-elfedit(1) - Linux man page

## Name

elfedit - Update the ELF header of ELF files.

## Synopsis

elfedit [ **--input-mach=** *machine* ] [ **--input-type=** *type* ] [ **--input-osabi=** *osabi* ] **--output-mach=** *machine* **--output-type=** *type* **--output-osabi=** *osabi* [ **-v** | **--version** ] [ **-h** | **--help** ] *elffile* ...

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-BYrENXpNQORcb58E7S6oFqOTozdrvVaMgREMWj4UofWEB345RIjke2kwVkM5LlebKS_f-C1WUYo7YVDAW6BrDsBq6kuUwkbVESMqQ_gxi0YctHfSY)[![Advertisement](https://s0.2mdn.net/simgad/1610342236209154600)](https://ad.doubleclick.net/pcs/click?xai=AKAOjssuz78tskl_0rn4hiLwlXjvwuEYn91Cvxw-SPBsxC4MZ8RTsPnT2XvAynTjemMkkDZghQSMde0BXIINANr7Z0Ufz5pdvy9onX0HFrqCFRNL29GWVDsm07F6QUrMRtR-6xRKJQqPErDLF-FSVfa8wfeimE7kMMkiFv_igv7WBao6Ij78lac3bVyeFiSmiyHoLsdhwyZh6NfEZLUq-WwZf8s2VU7jazOuvsyIfyHlmIluqc_eWsxov5GCbo-xNV6dz_YzSiu80VnCPapiWZMeFZsPjs8PR_GS9bUtQOaFZ0nJPPwWJY-WuLWVSWGXzRVRPDYLXpkJf1-db8pF8BytF_cwOB_8yQj4oL0LGcgCeFQfr8Ady3bszrbghUOgicDGNmCgc7e78zlwIbuUoe_asKTMco4ZPtm0fMhd4O9V2SvFBFfFQhBDQC0uKgsQ6OhQhYvi3PC3D_XQNbJonWOI-EaOTRX7GrgyDV_5SnvmT7RqgH8OjhE3NnLz2m12xfCMSGCcXXO05XoPLBMQmwQrK9gZww1o7xnp77bzDC3RuocjwvbS7rlJ3W31HZcUwoXqEMKdti_BBgdAGAniSiCctAy0jpw_iXV9GX_HX7vLiRkqLTaaNMsOJOAlU1q6MuxI5ZNcLC84r3gWNf7PXhXDB2odQmwe8niLJ6KaIYxDTk9MGlDKCnDjJtACV4eOfNv1Wfo_pfKVQMjyyd0eFrhNjrZRV3BPLad9YmXQcAH7E-ZiwpV9PajHUuU1RIN58G_YzLPELw3ktD0JfDv07yn8IuG2SfH9iCt9P_fi5wkdMRgXwYKhS1U6nPeF8mnWHKg2wdz8s8MLurM8OG_c7FFqoLHsCMe0BUr4dT9n9yugvDEP-FnVGxJWPVWS_K3hib-GDvGkOGV43T7QHz6nF8qfdnecuRE96tC9Aqryg0jmv6XKXdxg6btkFy-DJ_Ttq6kC6O-hw31QqAB9NzsZyU-5Dl6ELdUkCM8xa8Dps9wt6BQMFefnCaEsEV0mz30q09rNy7QlVUBoiyrxJKg7dBShq8KaAJRVXoPeNOSw6FyC4rS7GP9T3DtODKZpGZClQ3ohMdO5No62TDIr9n9HyTx8Ra5rFXYJId6J1UfqdXs52mA7ZnkgfzXGxTKTf6WDe5VpLOfdm1-58_pdmivT1xuyRYI8jI8Iw84-e3MuEp3G_Qa6jSyloKB915yRIyZqLoY1kMfuDoYeB2iXWU3ZpVRphv8A84_yb3SOPR4mNyJeqGYfDS7agVzvLGVglxqk3SGpExs5gTwm6KWUdbTlyHbmAGBv0vQ_CC9JvqqcatB7NrTOOsNMINDdv1RDSpZ6y4M2d8bXC4mKAQV6KGnDp96wkmBOVVreodEAFs9ywGBrN0vfKqFbrTVSlQknihJ8wZMzpZjchFH36fjV1tA-8zyJeKBNl4mCrtfmfFjKLc1kTeGx_Q4oGCnfPv8nRBOKPNy4AGcyUgJJubo0CCNXJw6sBz4a_YAG49Ci60mhtbHiLx3jJ6ihRV-EQhWqBV2BfwabcAnr_mdr7YltvYrBH9De9QoYCALOXNvfaKz5J-VuS_pg3s8QCpDSBA4e9U3KIs3C2fXh0CCRjJH_pVKwQg6O9FYtkoddv6N38cZ8PKv1K856mXbNavrve5vKO762Bsqhi9h-j8JC-QHH0XrYqRcpFIqVhtBDbPD1qoSjzUHbGfDsRDJMS7UuxQ&sai=AMfl-YS_32ktaaoq1Xv9krL8trLfuFBdPpTnHbnq5IMbBriePd3R2LYU1ks7ztH63GDn1k8Sk--ChV8QnoAYIr1lchECndCiComfqgdl7_-68mG-2ZjF2QsIbhHs09lBGGbMXvjSACSEaTE6vuTabtp8TIBnm9Fs2kQO4CqR_H0lX5iO4YTUpA27eDgG6SEVURLmhkM2-EZ3B9HEj24lX2xgoKjHWaYLdiHLvPhxp8OnRNyD13D5u3h7K2h_xnoDB8FHy8cIqG74-C8RV-OwsTCQ-_XmeMhznX2otpGdJwdmobg-YtbzVVzkun14XPRMammtWgjcdJ4KQ4W6Nf0VnwIxz5U069W5BSJi3p9wuxuGKyZAPI1QN7oJd3qL7SxNCvSGp4NpGpXKS1eLESm_aF-mDmvxAca0bYz1-Pnp6bK1V1qwqevQopDFyg5C4bFM1l0V4uRFXGJUwLQadqGf7kCxPRYm3szE72zZu1_W-c9riIUTYxcMVz2mbLgEA1-9KVnNtnMqbRKtg0UCmJZC6LbDOmoy04YuXahACiJSCB5E8Bd6NwTzBpHvBTVf3RjlcwkieTGMYpvjLT7d4AubmsOyyj7ztYauEpRNslVR7VkV2Unb3jbp9VhEvBahN1LvSzUj-uQpDn13cJH-O11-n20yX6ubi6tXbNWlFRdkjVRu4HZze4b-Bh8sIgotR-CmI5y3ZaZh3LAgb34yNQ5o3-WoTOBDBPF1zk8rx2Ks5WGrmfyb3na6YeqC5wf204Lhu37jOB5IsRKeqLw9kvAzSCmcZBjXvQWngzNIBjOKQPmIO4La6g&sig=Cg0ArKJSzKLfng8byUUM&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaXRuc2xlZXAuY29t&urlfix=1&adurl=https://www.sitnsleep.com/search%3Fq%3Dbeautyrest%2520black%26rows%3D1200%26start%3D0%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23822624595)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU-UvY-3gvie2NFCWfkD3RNmSC1AlKjt8p-G72EJxlWEYXOkIbGunZ0yXar3gw5hwheikGfEAhoXsWRVfrfeVmPQuzjsPh64WDH2VoDVRM7Gycv637Z_GTMDA7sPUtQI_6Dq4ogfP9FF7KN-uoV-NtEKPglYkyatL-noWXTBc9JPS4YguyQUfLFScmKGnS83T1lDmGyPWsTIv5Tqsb65ChkeRSRjgcL4bcOhZKrZxq3qlz9VF0NXoamzNCY8M05NfPc9QByFmFuNQuT0mGzPTXhIuXBT7BS0cgv8T7gycjVcnine2hy6yzGTy3mwFsW_HgNLPx0mOfea9EJE370LwvKajfWZOPXwb9Ask6kctpVocpGcAT2Vb7ne9jp43hqy4LOzeoaMiznssLNuXkyMHuA6LT6x017B6LXwiyHEiVAfm7JMFy1c-T0k2qTGMeccqGPvgmV2V61th4Dj93u9K5LD_tEsh3_prIgZyq8ZHKpK4-gsvflFABEeflG67OciFsSoQ5CTZdlJ1z2HQjFUYcVv-IUjVO7E2m1TB3DooIjhG6sxsS_K_eY_SwL9EfwyBFnqgPEtFMsvSfVAV8CaRnEyUw0eF5oizt_1WIQKzmpZ1Dx9DPk94qfQREkBh7D1cbTyrQBzPjizDG8WyIIB4KNzcX0HxSxg1kgIPIp277TpXiSSobe8M9vqT0jtug3Pn8ppoguZfDwrwwsbpJd6-b_5YYDMhT-VTijFAbZg0QioXqiEFoz2uGGNyM9cSqDPmQqotHF5kwxRgPZ9t2u5Y0OF4C-zrfR5z7OQZuzihF35ifQrqNEEHVCi7dx9_OdNiSq9Gt3z3kw4hgDj7e8a7ns9L6JL2d3mUbolOGNSmhiPEIQp4AmRMU0Q61TRUYj0uLgfzqultp8VgcUz69cZwdB0-qmmuQYmQwB5ff3aMQzBkivERV1cHjA85WXrQyu_cVN9cE-FizMhXkE0pQxVKWwmxbRR7XZHmpD-MRHkBo0Seu3UbTb_CkNJ6QFHyXAxdJlVKeKHdOzG1bZYY0b6vtHPDcfvYmkYYzHShZH-jwOWKt8aPFf1cP9inIhoNBiP7XxzutnioSMHNm5_sPfETYOTKsejbZT-Z9n-US5LctMNdehJxWZQgrs9A3H5O8eXZD6PDLR-hviE3ZvQP6lCexDGVtTF84O0ooWrNYvgOvd9WfMbmiM3h56KPtFlQ4_3MHSq9_FIs2XCfpqEPtvU8Zr0LT_sGWOxUSVfhVv9jdMtrsPHo2dYSX0oqNvmxEYiKskQIlgE6l42f4bjeSZoTt64eBwJDmRWrZEHZ_zdZn76e6tIb8UBaRWsjIqfA1XdsCtULX2tRn9bKSKyZEXr1T-AG1jXEQJ0Bb_ezhYjO2irHBysf_bqvGe7EXBVlXAGFxRo17Sei4LxV8ISOrl4BF8vejlNFjRCSLXJC8zZf-Vk-NRrtrp1WkpCgt4fkk9B87WapZG2mNynePh6UdQymW9nEWglGXQqwLlGWlMgUIE6lukosFryTPw0bLFsFMr7URB38bFBwQ93UiFjrwHu6_kGM49DLOcRT68hSyrjPWSHnZV0-zSCeuOt7J09e2DRgz9htxM8_twGJ5zGcnz4xovJvX2VU7DkkiVwOtFlx5O6h5nW69WCWWd7BSgjOFIxwtV4-LtAcSTSlymgHn_AlaSPL-ZfgIFvPkAVUlU19KVsBftNdAEh2ymYr1Z5XFey2jJarMuhYMQw7vhwj8VnTkskpq0qCOLh0Xo3LVtmE4IO4O5Fr8za_6p-P40lffeA-8C0qdh5J2XHQBb7gqmpR5AWwBUEgZaG9jETunkZSD5DRB26AOFKqqFLEVtCQC2nl6LYfTSXiRdEZHOtfNvuuPecUhAKqr6OsMQoduMqM0Q7X2rHjSTflT-o1bdI6yPqw9_aMKA5JX6mSr6VehLvBF0oPtd2UPH21_6Vhci3fTGtDDHkP_YvQY0pGp6etILAt3RzJcJe-5VTptvyPr6LJALxsGj2CRB5XV4OvYqe2FVBxQw5xVJzmNmW-J6iZI4jI1fptY5X4ZR5ang4EYxXuA9QLzMCqtb_0ktnVbg_tjKqinIQVZrlvUpemVLhQWNxVK9Lbu5KN5bUvulTE01sm6RjyT8MQoOVAGA8D-CpfhIgC30ln9QVQQDFgqH8mk6W_Uu5o7Lk-Py-vhU-GPgc_PQyvf5xuHRhW801YkiS75D-BrEC-8DJSe23neVDlKi6NwSqr0f3g07qWC1feaB1jNjnKd7I-QwvdmSDlMMw3vwClsPNXvcR-OUqMVIzr0DaX243gfdQBDgySUfmikyDxgmN2Gv_Q9mEORmv7v2TNNaLv0dd8s23DbdZw1aDC7DZJRTaxo-pzYFbq1qo9PsrA__pw)

**elfedit** updates the ELF header of ELF files which have the matching ELF machine and file types. The options control how and which fields in the ELF header should be updated.

*elffile* ... are the ELF files to be updated. 32-bit and 64-bit ELF files are supported, as are archives containing ELF files.

## Options

The long and short forms of options, shown here as alternatives, are equivalent. At least one of the **--output-mach** , **--output-type** and **--output-osabi** options must be given.

**--input-mach=** *machine*
: 
  Set the matching input ELF machine type to *machine* . If **--input-mach** isn't specified, it will match any ELF machine types.
  
  The supported ELF machine types are, *L1OM* , *K1OM* and *x86-64* .

**--output-mach=** *machine*
: Change the ELF machine type in the ELF header to *machine* . The supported ELF machine types are the same as **--input-mach** .

**--input-type=** *type*
: 
  Set the matching input ELF file type to *type* . If **--input-type** isn't specified, it will match any ELF file types.
  
  The supported ELF file types are, *rel* , *exec* and *dyn* .

**--output-type=** *type*
: Change the ELF file type in the ELF header to *type* . The supported ELF types are the same as **--input-type** .

**--input-osabi=** *osabi*
: 
  Set the matching input ELF file OSABI to *osabi* . If **--input-osabi** isn't specified, it will match any ELF OSABIs.
  
  The supported ELF OSABIs are, *none* , *HPUX* , *NetBSD* , *GNU* , *Linux* (alias for *GNU* ), *Solaris* , *AIX* , *Irix* , *FreeBSD* , *TRU64* , *Modesto* , *OpenBSD* , *OpenVMS* , *NSK* , *AROS* and *FenixOS* .

**--output-osabi=** *osabi*
: Change the ELF OSABI in the ELF header to *osabi* . The supported ELF OSABI are the same as **--input-osabi** .

**-v**
**--version**
: Display the version number of **elfedit** .

**-h**
**--help**
: Display the command line options understood by **elfedit** .

**@** *file*
: 
  Read command-line options from *file* . The options read are inserted in place of the original @ *file* option. If *file* does not exist, or cannot be read, then the option will be treated literally, and not removed.
  
  Options in *file* are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The *file* may itself contain additional @ *file* options; any such options will be processed recursively.

## See Also

**[readelf](https://linux.die.net/man/1/readelf)** (1), and the Info entries for *binutils* .

## Copyright

Copyright © 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012 Free Software Foundation, Inc.

Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled " GNU Free Documentation License".

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWRXOpjVNyHL1ITJVYSaU7cDebHmT330rHNSNhkuOr3HxKWI59E1cXW8eqWNB5VkVcBPXXYdduJcoCRw0GwertvrHaAwtdpH1WS8OhRONBv4Uh0qwgzo0PQzu61M2rdVubFP03g_8-7ANBNMyKB5ce3fuHDbD87LPDkdGtLr4OCdv2QuD6tSZmlZwZLOWbYLdgdPmxuvJE6bTVvfQcmamMbF9Mq1ssU6dR0Av2JsMa7h8IaL891NrE1MQbLE33aRClZ_lhkLSKFvLKnXLDcFTWsVc7-sjZh1JA-9IxF2rOzt08sOflKmZv8IyyJOmxErNYYcrfZBhmAl6y7CvCHrH_GpNfFVR5qQWYQCJSZOSFXMkUvsBZRQlrXo8DMOir6nQB338CgajMMFmNSjRq6FRDsRxVsZXhS4DKQnSaNFnmSfMy9wChtJse5TqFtL31A0aNFNOulR-OWVhWJkHs43Es1RCo5X9imCIJ88yyiW0nm2QvkMjSaSwTXhEqgUOK2QbgywDZAFoSt7C1Ql4Igi1t9P8F3rTigNN8qzsKXg9RfwpglqVDXA_Fdh0YzVArxC7mokxNRVT3yewA5sa7F9mvznbijhJ95vgrmElQhv3LrQE2M7Qk4LLMGdlII7ePV0mV9qVbaGZfR8c2JnsNPQqZBwCnB0nYyb7VvRelDyMeIzAC0iELGrUwiCdX8SWwYXY0-nPkbCKDAp7qRaU2gfPntWD7r3htWqG8TcOugdpZLDixJasndx4ChohiVukc5zRPyjvW8uOlb5vgSQlj2mfNKfaVi-t8zjToAb90VwTdZ9OchWB64JLoNyZnt9cH-vyY3Y1ztsroaQvl1TkBnl3zyk2BNMdAzCVdMnNR1z3AI4RqWwpR0L-vR1zSCPV-bY29AaIZbp_e1qMiG9q3HTWx63pDPOFvT7fhph7bubGuc4bQUpKPEZy0MIfY0hkg-TuaPV57fvgcwVweny-dBgsCSX71tu9RS7LUed804R0bDgzWt9TdW-9coLkvA8XMPZOuxhx5TJB2ypVkqDtM4sO81UByCf9EraqMIz8SSZPnMKH25PTqy2D6vUr2ohts5MPVBkfp81shyVOFzsWmkfgydYD7Wtaz08fhCYS5SrA7TpI6L4e8Fb1x6U6bwgJDK_1eCwTSoiwbDkptHrxPHCXTTyzNIDy1VHyD_8tyYgaeIrujN2-B8QYgpTxfYgI0HMPa-4TG2QmLgbQN6aI7tvKAZ3RznUGPNminTxZKAs3caVVL4KRFAfmxlTG68U45N6K5BE8b9C4Hm5LmKe0kxmUpRzqfj9PJ1Xw7aS7HqU3cgPmWXE3ofYHvyJMvD-iRcRsZ3MzOxPRJhTIytCWpoV6KGOoXy5VzZk9K9gpcuobLJsLtZX1I0878SbZxX8YWnYQA92PN_p5e9Sn9Yqfv0tzkuzRhOuaRyhHd-DmszArTNjyWNukIzko5vEDnDlm2xbmQ5xYaddjTCd-iu2ueFIJRtXpbA7-hwa8o3RVAqN3fMKx3QfdWiuW0eJY80rG_1XCTmKn1Ybj2ZIh95TxcCpE-F4200WP5kMUcSbzgjm11mJxBTkNrygIKdKoe23Wz0aypUNbsdihnFWCtB4zVBxO1BReH92kCCF0hnAzg-6Bd-5BAYuzN5XiwoK6wKG0v6QeVUHQbNEiZIkaJGOjvvurw8rRrkaVDggt8LH40kJ79vSsDqg-SljtSn09e7wjJt0AGimlYwr5xNg8kh6P3UmpxoyBiEXGH9Jz6RoYkf603wKaDeI06exRiR-B_7-tPQym0mW2nmdDC2NadY61WCFLjBLfq0PTVFOqtu76Xyqgxwmx8SKnqefNu9JjEjWRi2eBuX3CRInvymrtIMCLgrk_8g-FLPs401XAQ3ZhLeXj_E1mHFoqRxJ7_fA7ZSfUTWUDj2lU1qJtV_lnKVcHddp0nyaELKEblYOIc0pawms_UQ7pMLQtA_SX4DgJ-WMhWuNTyEBrb8EFXl0RtEe7Ven9KPO3uyhlPKO1c1tWrCRWyFblY3eWBvXKnoPKSYQqJmWCSq5DBgWid0iAUbrGAIaquqHUcdtr20VaPhSLtNpylkwu3YMEwKp7tbFNo48cXgaTiuGu9yIaFM7oiwfcot6VwoXq5jbN1PxwUSmfIDx7AUjLsgwJNl1PTqumJgSJBfu-6T72La49L_8tS33Ar3emKEI1_5ag9EeOMzcM8JldS6OuOEdJb6RAcFThSUZJefLz_ZwtAPG_sAw0ZCFDDxOatAAsl7Po5l2200l2T5DrCtfPDFdf2DG2fZHmCzAVWuSU_v8LLzqPmgKPm2gxnwLsKWCFioeEAmEjOns_va-pfcOnx3PYItk_gYWGNuvYPcHcUG8tF9ES_dX26Z6SRlTWQgf0MIm_-PbLyQ_FmYO_8HlEWcORtZnYnnaTawZry7GCJXbGVhcTSiPx19bMOORRqQNipJFkitlebGAXLsyUL0TVLZhMIvOJLeR6Hrq0VtBcq46K56G3Nayjmaa8495mCVyzPT8nq-DmIH8TI&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTwgUd0MOaeNdll7s6LBRFCIpIpXzYhgq5D-9B_G7jXOblNMwfwuG8Gxpp9LiOqIaEEKbC2-0naZDLsnSswUqQd7_Ejqg)