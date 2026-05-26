---
title: xmlcatalog(1) - Linux man page
source: "https://linux.die.net/man/1/xmlcatalog"
---

# xmlcatalog(1) - Linux man page

## Name

xmlcatalog - Command line tool to parse and manipulate XML or SGML catalog files.

## Synopsis

**xmlcatalog** [ **--sgml --shell --create --del** ***VALUE** (S)* [ **--add** *TYPE ORIG REPLACE* **--add** *FILENAME* ] **--noout --no-super-update** [ **-v --verbose** ]] { *CATALOGFILE* } { *ENTITIES* ...}

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/1203460705620258254)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CCgSN5loCav6jEdG0geAPxKvHsAOvv8CBhwHPl9Oq3RW_4R4QASCHifUBYImLxIT0E6AB7cLZtQLIAQKoAwHIA8kEqgTaAU_Qh-mvoPewAXcIENNYsLPzwNWnQwomjkiF7sqJC9pDRMVN9CrRF071XOWdY9f9dWHYG3vf3P7E7NZjlC15eFJxazW_7TPuYCxAg6RrVH_ih5WTdh-ARRcgRpHcmkPQhSQl-HI_1lxHHu9pvQZAss11Zi8atzRvkNFMl3kVWPWqVa-0N4Dj3hTYS6ugnf3ZXqFc2_5fuL-XE_KX8hpnc3_LN_2FEp5nXpSizfXQmP33I8qzSKgHIbEJJEDdsX3XzljjbZnbbe7ZlXfNLKMFgNEJE5m1ylsIrixTwASXiv22zQWIBc2tuYJYoAYCgAf7vKbKAagHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY35qR_KaylAOxCdAynR9atbrUgAoBmAsByAsBogwDkAEBqg0CSlDIDQHqDRMIuLOR_KaylAMVUVoABh3E1RE28A0CiA4J2BMN0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAJA89EASCjE4NjI3Nzk2NDIYAbIYCRICi08YAiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI_q6R_KaylAMVUVoABh3E1RE2EAEYASAAEgKl1PD_BwE&num=1&cid=CAQS5AEABaugfcuenDkjNcCKnMtZx4BB3XwBdrFh4E9R1hIzABXioBMMcCqITe3H_9cjLg_Dc5X215G90bs02d0iK2yPVSkhgsPNGzdYpFq13X83IyVi93ofEpmDfr93J_K6viuBgh0Kl8Req5uA3oOpnQLiYhsMRt26NddI8aorenmdTjNDWnDqay2qhZvZLIF5tkP9rnPTF0BEU0OkbbCtzOdwrGxhpldMCfcBn-N_fY7Zve4yWTgKN5T5GrPGq0m2-bep8ydY_us9I8xzTPm6DUgTCcbVIbOUR84Halj4uO33BGXWWGIYAQ&sig=AOD64_0NHfNkDSc6EMxHobqKg_NThRQkag&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://plan.muscle-booster.io/%3Fbranch-name%3Dtaichi%26link-id%3Dgo2tcg%26gender%3Dmale%26skip-general%3Dtrue%26track%3Dtrue%26utm_source%3Dgoogle%26utm_medium%3Dcpc%26campaign_id%3D23627454157%26adgroup_id%3D192583517463%26ad_id%3D807926520123%26utm_term%3D%26placement%3Dlinux.die.net%26timer_reset%3Dtrue%26gad_source%3D5%26gad_campaignid%3D23627454157%26gclid%3DEAIaIQobChMI_q6R_KaylAMVUVoABh3E1RE2EAEYASAAEgKl1PD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXh0yDUa14vG_F0xQk6wrvOz7lr-NEzRWNy5-kQYNTG5D0lA1PqslT6YuswPoNGU_ena646yj4kJIC0EM0jPmzdhD_4duU45p5gzJkgOZLaas9TixWkPDYk5vVUdWDuFTdmhsJtzOEu03qc2V9wzhb5AWlsaok3dmzjcoX9XpBrkSnzMZ4Ye_goTDJrWnKl5PMZYtFxnX5pmIv8bkNdSlf-y8Nfd5ftNtweI3tcFtrbrwqlcd1uHk8SmNZRtcsgScKQWgsL3_5EbH7ghtt79yGtI8r8sUOOsF6oQyyWWODveSc_96M06bgL0B5seeMoQBPhJaPDp0cZncch0FfBUEPZInhKdy4VFP_I3drwPLNs2lOKYnll3Md_ewn-ajritfke7wv9cJwQGfN4VjCxv_KVmCvkvBQjidDTTpW42mtMSLhc8ukPz1yG_8Y7K-u_WoDwMhauq2mdXEECSx8GqVonz7U9ijub2Dd0VU7k8jNk3awY05Fv0MJDnbKEdzFLBNngtBQcJi142g9n6FBN24dX7I6jagqwWIAJorwVUz4p-ssEumVdZ6TIZW_wZk4JyrsXhzWZbgQrrRfzOm1TVmExADypQbBJezC2ARg9zmQikWd_TKyAgq2ACZXFLKX-_jgDG6-53xFQZbxcUFhQBdQhR3ZG8j2bOu3UGK-B0V-mk8oPBbbq-jZHQqslyjdhUF6etvo9-TjgIrkgvrqMLuFDfc50O5nPrInw3IU7gWwB7UNxXOUeZKZQB3w5TxJY8iflwTmcI5V8kXmEMQ5DxEIDR7rPrEuNR8CopMZ60OgYrYfBGJIV0CwoBtCokW2v4hxKJKtsa45CYpR77ZD_ZCQY_2UStzSgvkP8q3RE0qvZ-1uB69N6GVZsXLhhL13OrqJsMrrcXQ47RrBhUbFVLYy-osFQQRPRV-zCrtFi69yqUkslwQ7O0IyRtVOSCkXiBZEqVUDdOMJ1TqtxAp0LqSD7yjHx5Nyp322lfCSt_ds3leKdH8bHuG5EjzYmzxjP20Yq43pj-pqZ5JlKnDwHZcmcD9EM7ZGEIxJNW2CFh9CauboA1LSnc-RBnpBmi-SxGWWHSPW6qLv-yv_3gPav0G0gV6T5dXqvkjc1F0nzVXR_mIvYaqf-4F8pXycrf4vqAlrlSU6OLoUtubunkBMgWatPEHXUpVrtVDD5vQ6JRDVshbRndFWOoCMpmVjLpS_XjJlpsaM4SYApVECtUF7c0EacLoKOazkQXqnWR8kE-rc1e0BYk8BSqmpc4CdA6uTJ30zoC_FbT2swjedEDbpjdeoyAPHE_vqlKFtZj2iNOD6SjqugTQrLx0Av5Rc2tjjuWGiBJLPPfdVG9TwJ9W7k5uiqsKK0pGgeHS1bjc9levGlOxkD6bZsm-01BAM8reli71NfcPbTlOj0ch0pIdDBIu35ZkNzL25FgM0p6QT6N_m3qx8O8Kst056eN0DYTgKKCYdV-Wv_qqA9QEg1LPJUZNJa54zwhcW9vy8Xnx9TTI6gUS-VdPqOiKN3uh-tUh1ccNZy8jNMzgrLjDIrSSMn2sizeTNaAPFYxKIMXmcggt_ZBR0ftJqpwBTIRR8ks-32pqaPXk88BCvUAr9SVNH__9K9rMs5lNdaO1hc2hjdzarnC5dYajxIfDmISGSl4osx1p2VlrKWWgTWRLEyLaxsSLXY_0AP_I3aq3zt5h-QBXsTCe6H2tXimDnsm7UicIIaoKJepsUAQjfcf3NKicMvcXNlhYS5fEGkuKDF21AkreEaf9eQO9-eG4U8spQrQVEVCB7YM209cvEjrmo9OeN1tykX5YHEUOs0MjSQ5ZOChjnl-7DQUt7OmJxqrCrgN-m86tLld8l95FaMoJqadgnbPcYH6c06M5yV8JsrZ4FBWblep5wf-VtG5livzDEGJw4bybQe4bZRjL2g6OFi9_GbQIYvOndzktoBxhOBsmAU5AarWxBOvSLbOY2nYouvrOxuvnYdHopBtguF4pehRG1wohSY9o2YPt55lVLPG9fHf0V1ytnupPq0mQ-JSpj2Hcp_o7mpO773e2jfn8d9AyAiVt28VoXRMyb86NW_UpzwNDBmQs38YqhiyaGGYEJtTO_TqeWYmK80orfU3OtYSjuY2FOzHjb4nYTkVCResvaBwAIgjKRrAJTheV4joRD1gZfJBr0zHTAPDge85Ddm7_YUwFLFWyRQr1WSRUuCcmi5Nhc6ok25m8n0Z23ICKaCBuu393G-HLQf7SjBX48-rmb_FLqq3KuYhf0RO8_MLNdkXvSc5hNdyduYkxeUl5PnylXEBFukvsewNQ8QeBnX8Ryb7KaWzTt4UAZoOZ1SISvg2hB5HEiaRhwX4D1UpNZjkNc7i9gmqz2qvkD01TfWjdSlUe_uoUkZWzZyuhb46NLjBdLPTw2ZiZQQTe1RKhoc1bpUSRKmds82jHR2VI1SFJ1BaQwfs6-Lpy0W8fjyNqiyKjgznToS0XGkJkDWfzPtiBt-kdo_DKZ2KhS4SF_UHGdtLuMcAZN-MFQE9ePE6f3jPNOMmZlszNa4I5zC8Y4gQlLyY8Oo1HqRUP9BPc6PJqiPaP3y31V8wGhzO0htmHxaTJEgPP_ukIy293DItJyLaUYFsRp8rv7abc3VgIIaw17HTgNi-WfvMgfILguSjuEQgrU0VHBhntx1g0_WHXKZbKEty_aA3y-Jx_w3QaCulFkfbl_lT7YJjbvC9PQnVtaOP1117Lou2ro5ep3sCl8Qz97DypqTVuXjAA&opi=122715837)

**xmlcatalog** is a command line application allowing users to monitor and manipulate XML and SGML catalogs. It is included in **[libxml](https://linux.die.net/man/3/libxml)** (3).

Its functions can be invoked from a single command from the command line, or it can perform multiple functions in interactive mode. It can operate on both XML and SGML files.

## Options

**xmlcatalog** accepts the following options (in alphabetical order):

**--add** *TYPE ORIG REPLACE*
: Add an entry to *CATALOGFILE* . *TYPE* indicates the type of entry. Possible types are: *public* , *system* , *rewriteSystem* , *rewriteURI* , *delegatePublic* , *delegateSystem* , *nextCatalog* . *ORIG* is the original reference to be replaced, and *REPLACE* is the URI of the replacement entity to be used. The **--add** option will not overwrite *CATALOGFILE* , outputting to *stdout* , unless **--noout** is used. The **--add** will always take three parameters even if some of the XML catalog constructs will have only a single argument.

**--add** *FILENAME*
: If the **--add** option is used following the **--sgml** option, only a single argument, a *FILENAME* , is used. This is used to add the name of a catalog file to an SGML supercatalog, a file that contains references to other included SGML catalog files.

**--create**
: Create a new XML catalog. Outputs to *stdout* , ignoring *filename* unless **--noout** is used, in which case it creates a new catalog file *filename* .

**--del** ***VALUE** (S)*
: Remove entries from *CATALOGFILE* matching ***VALUE** (S)* . The **--del** option will not overwrite *CATALOGFILE* , outputting to *stdout* , unless **--noout** is used.

**--noout**
: Save output to the named file rather than outputting to *stdout* .

**--no-super-update**
: Do not update the SGML super catalog.

**--shell**
: Run a shell allowing interactive queries on catalog file *CATALOGFILE* . For the set of available commands see the section called "SHELL COMMANDS".

**--sgml**

Uses SGML super catalogs for **--add** and **--del** options.
**-v** , **--verbose**
: Output debugging information.

## Shell Commands

Invoking **xmlcatalog** with the **--shell** *CATALOGFILE* option opens a command line shell allowing interactive access to the catalog file identified by *CATALOGFILE* . Invoking the shell provides a command line prompt after which the following commands (described in alphabetical order) can be entered.

**add** *TYPE ORIG REPLACE*
: Add an entry to the catalog file. *TYPE* indicates the type of entry. Possible types are: *public* , *system* , *rewriteSystem* , *rewriteURI* , *delegatePublic* , *delegateSystem* , *nextCatalog* . *ORIG* is the original reference to be replaced, and *REPLACE* is the URI of the replacement entity to be used. The **--add** option will not overwrite *CATALOGFILE* , outputting to *stdout* , unless **--noout** is used. The **--add** will always take three parameters even if some of the XML catalog constructs will have only a single argument.

**debug**

Print debugging statements showing the steps **xmlcatalog** is executing.
**del** ***VALUE** (S)*
: Remove the catalog entry corresponding to ***VALUE** (S)* .

**dump**

Print the current catalog.

**exit**

Quit the shell.
**public** *PUBLIC-ID*
: Execute a Formal Public Identifier look-up of the catalog entry for *PUBLIC-ID* . The corresponding entry will be output to the command line.

**quiet**

Stop printing debugging statements.
**system** *SYSTEM-ID*
: Execute a Formal Public Identifier look-up of the catalog entry for *SYSTEM-ID* . The corresponding entry will be output to the command line.

## Environment

**XML_CATALOG_FILES**

: XML catalog behavior can be changed by redirecting queries to the user's own set of catalogs. This can be done by setting the **XML_CATALOG_FILES** environment variable to a list of catalogs. An empty one should deactivate loading the default */etc/xml/catalog* catalog.

## Diagnostics

**xmlcatalog** return codes provide information that can be used when calling it from scripts.

**0**

No error

**1**

Failed to remove an entry from the catalog

**2**

Failed to save to the catalog, check file permissions

**3**

Failed to add an entry to the catalog

**4**

Failed to look up an entry in the catalog

## See Also

**[libxml](https://linux.die.net/man/3/libxml)** (3)

More information can be found at

• **[libxml](https://linux.die.net/man/3/libxml)** (3) web page [http://www.xmlsoft.org/](http://www.xmlsoft.org/)

• **[libxml](https://linux.die.net/man/3/libxml)** (3) catalog support web page at [http://www.xmlsoft.org/catalog.html](http://www.xmlsoft.org/catalog.html)

• James Clark's SGML catalog page [http://www.jclark.com/sp/catalog.htm](http://www.jclark.com/sp/catalog.htm)

• OASISXML catalog specification [http://www.oasis-open.org/committees/entity/spec.html](http://www.oasis-open.org/committees/entity/spec.html)

## Author

John Fleck <[jfleck@inkstain.net](mailto:jfleck@inkstain.net)>.