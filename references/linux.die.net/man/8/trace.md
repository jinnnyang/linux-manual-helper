---
title: "trace(8): Postfix delivery status reports - Linux man page"
source: "https://linux.die.net/man/8/trace"
---

# trace(8) - Linux man page

## Name

bounce - Postfix delivery status reports

## Synopsis

```
bounce  [generic Postfix daemon options]
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CITezbLkCaqCTJdHekPIPtYaaQJ_moP6GAdSFlvLvFdrZHhABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBCakCdUZ2UKe_gz6oAwHIA8sEqgTbAU_QsjsvYp8kofhSrrJr7GqxvxjiLNGvp7SaP9pBjtaib8FdeeFVHG_WCCytx_wLxtNERS8ogB60TPDQHXYHrBmHhBN95__0xd9AlCJH7NudKwdOGBGP0o0Ik5EKfrkII9LBatn34lKzkdqIwkI0JDVnUR6aOgcA2LGBRssCYGpfDS3kp-tAAFlFBmNlpXnfG7J41WcbJJ2_39kJwWgbu8wM2aSizL4SIH2ykuSBp_X8wlH0WsTRxTjaIQlaRS39A9ABJNlUcvh0aOMJkXdZNixduYWiugobptf0k8AEwfSlx-UFiAW6zMvhWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNji5Y6Bs5QDsQkLBSAkFXOj_4AKAZgLAcgLAYAMAaIMCCoGCgSW4rECqg0CQ07IDQHqDRMI8P3ljoGzlAMVUS9ECB01gwYI8A0CiA4JuBPkA9gTA9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIoPnljoGzlAMVUS9ECB01gwYIEAEYASAAEgIA9fD_BwE&num=1&cid=CAQS0gEABaugfbMy61sw2GxTtVKIm4OezInD97_TnYSWAJd0alzKJlwiDD-K3EGBBwkf8wsn7n4InLJ7JsMaYCYaevTZifufssBonDnT_OGc_YYooZYL9O6LtaireYZs9xfGXKmOmDkkW5pZ68Rv8fcjgYeoAJLXXytBiOo49PlFk77cB8V34zp0pDOvma2DLTPD1TZDjtkAvlo5KeCezqWiVdmSDjc8SB-erm1LBt10EEbbsPfie0vqbW0q0UIbwa0ngrOYgIXDmeUFr-qKdHlUmrh_5JYYAQ&sig=AOD64_2s7vLADY5FRT6d2Ak7KxljxVgWEw&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIoPnljoGzlAMVUS9ECB01gwYIEAEYASAAEgIA9fD_BwE)[9.9元囤算力，Token一  
站式调用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CITezbLkCaqCTJdHekPIPtYaaQJ_moP6GAdSFlvLvFdrZHhABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBCakCdUZ2UKe_gz6oAwHIA8sEqgTbAU_QsjsvYp8kofhSrrJr7GqxvxjiLNGvp7SaP9pBjtaib8FdeeFVHG_WCCytx_wLxtNERS8ogB60TPDQHXYHrBmHhBN95__0xd9AlCJH7NudKwdOGBGP0o0Ik5EKfrkII9LBatn34lKzkdqIwkI0JDVnUR6aOgcA2LGBRssCYGpfDS3kp-tAAFlFBmNlpXnfG7J41WcbJJ2_39kJwWgbu8wM2aSizL4SIH2ykuSBp_X8wlH0WsTRxTjaIQlaRS39A9ABJNlUcvh0aOMJkXdZNixduYWiugobptf0k8AEwfSlx-UFiAW6zMvhWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNji5Y6Bs5QDsQkLBSAkFXOj_4AKAZgLAcgLAYAMAaIMCCoGCgSW4rECqg0CQ07IDQHqDRMI8P3ljoGzlAMVUS9ECB01gwYI8A0CiA4JuBPkA9gTA9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIoPnljoGzlAMVUS9ECB01gwYIEAEYASAAEgIA9fD_BwE&num=1&cid=CAQS0gEABaugfbMy61sw2GxTtVKIm4OezInD97_TnYSWAJd0alzKJlwiDD-K3EGBBwkf8wsn7n4InLJ7JsMaYCYaevTZifufssBonDnT_OGc_YYooZYL9O6LtaireYZs9xfGXKmOmDkkW5pZ68Rv8fcjgYeoAJLXXytBiOo49PlFk77cB8V34zp0pDOvma2DLTPD1TZDjtkAvlo5KeCezqWiVdmSDjc8SB-erm1LBt10EEbbsPfie0vqbW0q0UIbwa0ngrOYgIXDmeUFr-qKdHlUmrh_5JYYAQ&sig=AOD64_2s7vLADY5FRT6d2Ak7KxljxVgWEw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIoPnljoGzlAMVUS9ECB01gwYIEAEYASAAEgIA9fD_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CITezbLkCaqCTJdHekPIPtYaaQJ_moP6GAdSFlvLvFdrZHhABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBCakCdUZ2UKe_gz6oAwHIA8sEqgTbAU_QsjsvYp8kofhSrrJr7GqxvxjiLNGvp7SaP9pBjtaib8FdeeFVHG_WCCytx_wLxtNERS8ogB60TPDQHXYHrBmHhBN95__0xd9AlCJH7NudKwdOGBGP0o0Ik5EKfrkII9LBatn34lKzkdqIwkI0JDVnUR6aOgcA2LGBRssCYGpfDS3kp-tAAFlFBmNlpXnfG7J41WcbJJ2_39kJwWgbu8wM2aSizL4SIH2ykuSBp_X8wlH0WsTRxTjaIQlaRS39A9ABJNlUcvh0aOMJkXdZNixduYWiugobptf0k8AEwfSlx-UFiAW6zMvhWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNji5Y6Bs5QDsQkLBSAkFXOj_4AKAZgLAcgLAYAMAaIMCCoGCgSW4rECqg0CQ07IDQHqDRMI8P3ljoGzlAMVUS9ECB01gwYI8A0CiA4JuBPkA9gTA9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIoPnljoGzlAMVUS9ECB01gwYIEAEYASAAEgIA9fD_BwE&num=1&cid=CAQS0gEABaugfbMy61sw2GxTtVKIm4OezInD97_TnYSWAJd0alzKJlwiDD-K3EGBBwkf8wsn7n4InLJ7JsMaYCYaevTZifufssBonDnT_OGc_YYooZYL9O6LtaireYZs9xfGXKmOmDkkW5pZ68Rv8fcjgYeoAJLXXytBiOo49PlFk77cB8V34zp0pDOvma2DLTPD1TZDjtkAvlo5KeCezqWiVdmSDjc8SB-erm1LBt10EEbbsPfie0vqbW0q0UIbwa0ngrOYgIXDmeUFr-qKdHlUmrh_5JYYAQ&sig=AOD64_2s7vLADY5FRT6d2Ak7KxljxVgWEw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIoPnljoGzlAMVUS9ECB01gwYIEAEYASAAEgIA9fD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CITezbLkCaqCTJdHekPIPtYaaQJ_moP6GAdSFlvLvFdrZHhABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBCakCdUZ2UKe_gz6oAwHIA8sEqgTbAU_QsjsvYp8kofhSrrJr7GqxvxjiLNGvp7SaP9pBjtaib8FdeeFVHG_WCCytx_wLxtNERS8ogB60TPDQHXYHrBmHhBN95__0xd9AlCJH7NudKwdOGBGP0o0Ik5EKfrkII9LBatn34lKzkdqIwkI0JDVnUR6aOgcA2LGBRssCYGpfDS3kp-tAAFlFBmNlpXnfG7J41WcbJJ2_39kJwWgbu8wM2aSizL4SIH2ykuSBp_X8wlH0WsTRxTjaIQlaRS39A9ABJNlUcvh0aOMJkXdZNixduYWiugobptf0k8AEwfSlx-UFiAW6zMvhWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNji5Y6Bs5QDsQkLBSAkFXOj_4AKAZgLAcgLAYAMAaIMCCoGCgSW4rECqg0CQ07IDQHqDRMI8P3ljoGzlAMVUS9ECB01gwYI8A0CiA4JuBPkA9gTA9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIoPnljoGzlAMVUS9ECB01gwYIEAEYASAAEgIA9fD_BwE&num=1&cid=CAQS0gEABaugfbMy61sw2GxTtVKIm4OezInD97_TnYSWAJd0alzKJlwiDD-K3EGBBwkf8wsn7n4InLJ7JsMaYCYaevTZifufssBonDnT_OGc_YYooZYL9O6LtaireYZs9xfGXKmOmDkkW5pZ68Rv8fcjgYeoAJLXXytBiOo49PlFk77cB8V34zp0pDOvma2DLTPD1TZDjtkAvlo5KeCezqWiVdmSDjc8SB-erm1LBt10EEbbsPfie0vqbW0q0UIbwa0ngrOYgIXDmeUFr-qKdHlUmrh_5JYYAQ&sig=AOD64_2s7vLADY5FRT6d2Ak7KxljxVgWEw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIoPnljoGzlAMVUS9ECB01gwYIEAEYASAAEgIA9fD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVFCTpDaqDvAydJOV1b3v-LzATBA1IsPz48z77VMRQpcPpmbridTb--5PgZN2FC3TTp022M2vRJSCsnoCOJsnx0BFMHGZ6DelBuJExewEyBRxjvU6ecGFi2q0oNJvdFTOnCA3V6F9bYyILl2BFS_a_I1bRgMB5xUhpxshACZOGYiSasLIzAJbJOj-YPrVajP4ux82Ts2Ao3YzfUGzOFimBhueH2inaWJLpVmFVEN4SueFz16DwTir2pQ-1ScnPgg3esRcKwpeVvCxrbf35IaBtjV9gT6xMg18FyLJ0Ea3cy_q-t1r0DCMI19Rbm_ZSHseX7XFyxdczsNmd_dOnC3rvovk8Un3PZl3ufpz7XCmgK2cc2eIN79IJv4cuu4Ak9Lnmr4UMmxUhkRm6LY5oMVXJM1bsJFKK2O7bC87SUfNtCMz-cuLxZb1buTNJJbmp8WqCM_XQROGg4r4_EaAwhtozvoV7_0kDDtMbIcFPaiWjVhiyphyxvdYPu-6SDTJHlNuRqwqHzCxu9b06hhfbofdKvxsV40EvImc5VC6HsFAMMDIjQvh49qvQJvufWW41mxSQtdnxGmLkCs3Gr-5NnBO605C_GlhjJ3TdJWSI1Xp07USTfT6XSCTWh3MgmyBFkN0ePjFapMNKOe-dnxYSmdIFZQn1OrtW6COXNtbL8RG5lzvTaIb9h0S0QDyi8nIYAsT6q_FTf8y-AtmE7sAt8H2mnMUpkdA8JvgAXb9IXpgZdezquLpWBVoUKV4ENMHD_m4c1XOa4LLCPgSN6_u0q8gQeLH4xeo5bJd_4xcf7SKu0xqqIT58yHlnmhrI4ELdc6tsAVdNbl5uz7_YTR0U9cfrXqOVxc2Iq34EDuUQ31NRC7NRckDK8k2hNcsjXTuKWh6lFzqFmJUOAcJezYAglSrNKdqMDkYGEHl4s1DwlskJK36WmNK_Thehf4mLycypothOBXg3sgkhv2hdiobAzlx2xkTNgRfJx1M9F0A75DkRM5XFrFgZc_GICQ3fp01U0yA6pgAlOWDqV_3DN9OdIHGZo7jbL6reimYBb8sCBbKOFBXD0YZPG4JXAXRi3dOza9QbrBZi6hIfe_0v_UPqsR1pH6R2VPzM-JA-zfugRr9m2X1MxGunyVAO4cFHnaEseuZ4-3PjJrNUc_w600va67bzMZ6g06VEr-Hkf-GCo9vcL9QYCdfB9L5SSNVKF0R4HaXMW7S40wqRp1sfBxz83Y7jVz_Cl-7PMP3Dw1TXL1vC9lxkNI3X7yUV4uZW10lrBePB8WkWflhQkk_-pPtLfnSzfOBnDU-RqqgrZSYGNabq8rpnvQi-E1AsZbUqgmpCDC47suO-iZfu3EVRaFgpAVHvXo4TPr-Rz64lq0bKxr4Jc4feOOLt3mpQ-_vzH94QEXvosraYKp33YKBykvvE36KrYM1dEUMnyBwyZRk3OZUtK2tQQjrdCbJFJt9LCYt7iW-tp4sr2hpaqYyhsCzm12VzmxF8M25O3vvQ6asIQtuNtsKh5lszl3HSKbeik7uz8A1R9miGI0iURUvkQz2rXBInCRKwzTSooBvTp687XXGCh7U0oPI6858Ng2Z0WF2QI3rd3MS8q5wU8AxhMkSsIc4UcqzTv07LO_ND7DY9HT4JGouge6y4lV5yl1ZppDcwpYBnKABCXQCjSymMUXKtLZEyxlpjxjcNP95w4Thd7KcJlLSImVgV37LI8F_KS3hZxZJfAuSLVI0cXeShSeeSeQi5KbyjXUGqKdgH_-6tAOoccMVAheVJpOVcFA4PnjuNvxWkkAkssBysdZmsSagezk1xFCECLONVhOdctqgpGIogLhqukBE1ByacLkrkf35FKv3nOtVmydN2GH4t3L7eB8FY_EEqcwjtuGPdDd0_54MkauGUYL-zfipJx9VtcTBQEifAS7PAo2G_LzySqfP4INFhcm5aquNRa0mPUbSq06s0a28uzXHJZQyA53C7GnCZsHLTRu437rZxCDIA8z5S_B9pRqCjFVfVebBEOBFHLx9gJZWkiwsvw-OUzMPaCqDE4U63uA5kC2upgu7HbuPG-LO9gajtEpAO-2rWLRFHzQXbW2TgVnoMR-9_CTECEuWWFJpRe1yEY-WdiHEaG5WoIAYHUBX7mrT5i9ImbjjwiJzd95A8aOelQogwPuu6BKNKvXosDvUc-hgo-2tXt0_3kLZ099XYmoe11TyvtJvAn3Fmk-Ziv4w3_93KRs08miw68rzvfUMLecq-3gCy0xbfl9rHd8Wmvj85kdtOJZTUPVLODbEq0A_H7HTeZThqzzpVa9jXT6yayiklg1FYUdmniGRzk3sIapGZJWrY63gb1pzyqrW6yjDbRUCMx4V2jSg_PqMT1j9Tr4CkCWK7lXJT7zYJexbcZ4TUEC473Bkm9hm3VS8TZB1LLz0nbLyuVIlNrLTehcTU&opi=122715837)

The **bounce** (8) daemon maintains per-message log files with delivery status information. Each log file is named after the queue file that it corresponds to, and is kept in a queue subdirectory named after the service name in the **master.cf** file (either **bounce** , **defer** or **trace** ). This program expects to be run from the **[master](https://linux.die.net/man/8/master)** (8) process manager.

The **bounce** (8) daemon processes two types of service requests:

• Append a recipient (non-)delivery status record to a per-message log file.

• Enqueue a delivery status notification message, with a copy of a per-message log file and of the corresponding message. When the delivery status notification message is enqueued successfully, the per-message log file is deleted.
The software does a best notification effort. A non-delivery notification is sent even when the log file or the original message cannot be read.

Optionally, a bounce (defer, trace) client can request that the per-message log file be deleted when the requested operation fails. This is used by clients that cannot retry transactions by themselves, and that depend on retry logic in their own client.

## Standards

```
RFC 822 (ARPA Internet Text Messages)
RFC 2045 (Format of Internet Message Bodies)
RFC 2822 (ARPA Internet Text Messages)
RFC 3462 (Delivery Status Notifications)
RFC 3464 (Delivery Status Notifications)
RFC 3834 (Auto-Submitted: message header)
```

## Diagnostics

Problems and transactions are logged to **[syslogd](https://linux.die.net/man/8/syslogd)** (8).

## Configuration Parameters

Changes to **main.cf** are picked up automatically, as **bounce** (8) processes run for only a limited amount of time. Use the command " **postfix reload** " to speed up a change.

The text below provides only a parameter summary. See **[postconf](https://linux.die.net/man/5/postconf)** (5) for more details including examples.

**2bounce_notice_recipient (postmaster)**
: The recipient of undeliverable mail that cannot be returned to the sender.

**backwards_bounce_logfile_compatibility (yes)**
: Produce additional **bounce** (8) logfile records that can be read by Postfix versions before 2.0.

**bounce_notice_recipient (postmaster)**
: The recipient of postmaster notifications with the message headers of mail that Postfix did not deliver and of SMTP conversation transcripts of mail that Postfix did not receive.

**bounce_size_limit (50000)**
: The maximal amount of original message text that is sent in a non-delivery notification.

**bounce_template_file (empty)**
: Pathname of a configuration file with bounce message templates.

**config_directory (see 'postconf -d' output)**
: The default location of the Postfix main.cf and master.cf configuration files.

**daemon_timeout (18000s)**
: How much time a Postfix daemon process may take to handle a request before it is terminated by a built-in watchdog timer.

**delay_notice_recipient (postmaster)**
: The recipient of postmaster notifications with the message headers of mail that cannot be delivered within $delay_warning_time time units.

**deliver_lock_attempts (20)**
: The maximal number of attempts to acquire an exclusive lock on a mailbox file or **bounce** (8) logfile.

**deliver_lock_delay (1s)**
: The time between attempts to acquire an exclusive lock on a mailbox file or **bounce** (8) logfile.

**ipc_timeout (3600s)**
: The time limit for sending or receiving information over an internal communication channel.

**internal_mail_filter_classes (empty)**
: What categories of Postfix-generated mail are subject to before-queue content inspection by non_smtpd_milters, header_checks and body_checks.

**mail_name (Postfix)**
: The mail system name that is displayed in Received: headers, in the SMTP greeting banner, and in bounced mail.

**max_idle (100s)**
: The maximum amount of time that an idle Postfix daemon process waits for an incoming connection before terminating voluntarily.

**max_use (100)**
: The maximal number of incoming connections that a Postfix daemon process will service before terminating voluntarily.

**notify_classes (resource, software)**
: The list of error classes that are reported to the postmaster.

**process_id (read-only)**
: The process ID of a Postfix command or daemon process.

**process_name (read-only)**
: The process name of a Postfix command or daemon process.

**queue_directory (see 'postconf -d' output)**
: The location of the Postfix top-level queue directory.

**syslog_facility (mail)**
: The syslog facility of Postfix logging.

**syslog_name (see 'postconf -d' output)**
: The mail system name that is prepended to the process name in syslog records, so that "smtpd" becomes, for example, "postfix/smtpd".

## Files

```
/var/spool/postfix/bounce/* non-delivery records
/var/spool/postfix/defer/* non-delivery records
/var/spool/postfix/trace/* delivery status records
```

## See Also

```
bounce (5), bounce message template format
 qmgr (8), queue manager
 postconf (5), configuration parameters
 master (5), generic daemon options
 master (8), process manager
 syslogd (8), system logging
```

## License

The Secure Mailer license must be distributed with this software.

## **AUTHOR** (S)

```
Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
```

## Referenced By

**[discard](https://linux.die.net/man/8/discard)** (8), **[error](https://linux.die.net/man/8/error)** (8), **[local](https://linux.die.net/man/8/local)** (8), **[oqmgr](https://linux.die.net/man/8/oqmgr)** (8), **[pipe](https://linux.die.net/man/8/pipe)** (8), **[postfix](https://linux.die.net/man/1/postfix)** (1), **[smtp](https://linux.die.net/man/8/smtp)** (8)