---
title: sss_ssh_authorizedkeys(1) - Linux man page
source: "https://linux.die.net/man/1/sss_ssh_authorizedkeys"
---

# sss_ssh_authorizedkeys(1) - Linux man page

## Name

sss_ssh_authorizedkeys - get OpenSSH authorized keys

## Synopsis

**sss_ssh_authorizedkeys** [ *options* ] *USER*

## Description

**sss_ssh_authorizedkeys** acquires SSH public keys for user *USER* and outputs them in OpenSSH authorized_keys format (see the "AUTHORIZED_KEYS FILE FORMAT" section of **[sshd](https://linux.die.net/man/8/sshd)** (8) for more information).

**[sshd](https://linux.die.net/man/8/sshd)** (8) can be configured to use **sss_ssh_authorizedkeys** for public key user authentication if it is compiled with support for either "AuthorizedKeysCommand" or "PubkeyAgent" **[sshd_config](https://linux.die.net/man/5/sshd_config)** (5) options.

If "AuthorizedKeysCommand" is supported, **[sshd](https://linux.die.net/man/8/sshd)** (8) can be configured to use it by putting the following directive in **[sshd_config](https://linux.die.net/man/5/sshd_config)** (5):

: 
  ```
  AuthorizedKeysCommand /usr/bin/sss_ssh_authorizedkeys
  ```

If "PubkeyAgent" is supported, **[sshd](https://linux.die.net/man/8/sshd)** (8) can be configured to use it by using the following directive for **[sshd](https://linux.die.net/man/8/sshd)** (8) configuration:
: 
  ```
  PubKeyAgent /usr/bin/sss_ssh_authorizedkeys %u
  ```

## Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-AHVzaytJuX2GW2kuUj8Ew8HqzRMGma5UaWAicZvuJDRUe_8Aotu46WKpwGYXRgsJZh9O4z_vZROJJ2-7gSkV9jaiCtjYsam7fRuKCTu2SCTA-bHiA)[![Advertisement](https://s0.2mdn.net/simgad/13735442446056718673)](https://ad.doubleclick.net/pcs/click?xai=AKAOjssYYG6fxXCv3ZtPJN4xXQxt3A5T6h4a8EpFWOkgXq2qmtYj35duWTMhmpBaR0yW18fHrNUSJt5lyAdP1b9lhWiUZbtFRslH-lVMT0vojDBi2YaeXB8p00-gWPBxiC40n3Ft51DFE0lY7yJC0HOtqfcv-kjbnLN48B1YdHAfKx-PDg4rQ4Uc-kSYAJowxQegcrPTV9a_4JZTO70cZblEOIj-mhUzyUKzAU1VP0g2cHtHdPw23WbfX1aLyBCa_o1Jc55A7NC4Dd2AKZSqWi83jK6msdtVMtRp0u1zPlwpqizQxVNItR_19AWZfNIwZhlLthsdZY8LHqAGjirDMA_39wsLs5ALrJ5u_NxoGjJdVNPLV8kbSqVurdPGw02GV85RuD3NqviHvn4rxYeEDogffTMqrqnkRliEJz0VU0zvigUTm8kuDfAVh3xmzdbIgtEYr5RzfPH16Dc98QIsbPHalqYMlsUizS1vOBdaLdZLaPRRZioaxSdayFDwE1wonCqvrMVENFDUIh5syXiCzCfRwSh_j2kowq8vtoEFpOqsuffONtGi33LxZIa2XMHpIe0Ec8osMTsp49vLIm0VTl90eNiVdAyzuFhGh0fq0pMJPD2N-AMwwtOB6zdRgCAXdScSRO6M-ASy1-CwK2tqPBXct1PjnsllbD7r_RIjYdFc83_3asiWN3F5Px66RG6wU-UrfgJnNjpIX3ygB-G2xSpoEKgDyq4amTy1cDgxeblr1dwtofT9Hh2y6m63biWdKeE2_vTj57FfLb9m2Zi7qx9rS8BXDikXBy1Z2PkkARfAniCV-u7zRy_Rw4vsH2cRUK_VIm_Ov62Kqk_-r-1UB_wmgMvgReLNY2hcmG9n-vYXYLsETL1rarMd7Z0GOUeSskawgNXj_Mi7KmOzZa8KkGbjR4_xSiIvfUlB3-vGD1QH7ZNGVcn2HbXSWW1u8-XeMslMDJyOlvel0JtH4w86hVrJYjr0T9q1_cyJ4mBVsNugOWocWazPvg-AnGjFEcR_2SP7MGZpj5MjfXx0_YIYQzvpTwJ_ePbZ6q289zVNFNMYH078tiYRHVPqBWZaLBpivztC2p9IoD6SYR8MdVkub0kuihHpxowfJRCa8TmrqEwW8Gantwe0hJKjm3EhPQYiuzzIE25NymxauzlD61X3JxJ4EQaGkPMO-vTSaBrfwfOI80BZMdxYxosiHuOjUUqqeBpuBJ0aZMmRw1BnfFAyPrHh9CG9eo9ZNIU1yT9mhaxM4QUc0lR0ggd2bfYS9a7Y645ApURJjsjl7r4ElCgXvGMJZeQ_CtszSjl0kY0_Wak6gcRZotNw9OTerx1_MwaLw9w-rMj9wOrDkWCa4SLLPHrMSIiAWJp2mjwgN6G9_W7BeQoizOyfBgx5UEwmzIVNgA9hH1biAE1pQGOa01JWW8E5OPtgUNjEGDRkLld8hYh3eWenCAg6mNGHOWLBlklYbp-SECq5R5YwVkWJgSQeTc78KJBoeadoB7GA0Sge25hK_3BgJ7WleQKtP8ytxTKRwNAUE7zP0AQo0wg4QAR4t2DvECG4nsGVz2oYsFp_ynyzudcrBxpWW6eU0yqFozJbyCpGBbeIa8I6-If5bGnXnb6kYxd1tvhtI84WhrETKOHxARO3rPTXKld7R3CNwSDMI9Mhu_nT_wI1oEBni1rMTfq6T4ddUKZtZTeDYwvqHzjiZgwgTiuLK44ooeQcd-fIkcTISQMnqjRWwKKBCA2N2djtOL5oSBrZwOnW0ICzrl77aDQ9D6BBh4Dhnot257akewhkjhPza_NRtESCMb8xl6aCtKumn5L9WkRwmqRDgmCVZqvhKHmh6mA&sai=AMfl-YSrGuTYCRX5X3Z-iStQRQSySy4hSAsel25taepf6XcemCHRz_DNzetGVIFEBFjvjNvu8kem-ZAaweFtg5gN78YFONYOrS7WA6z7oZ8-4NGOuqfrgZn9-4u-v1dSQclNRPhZnnToQpYf7F2LJL6lCYR4b5k2QIxL2CdiuAkkuw2K5hhVrqqPaQMfGHklxzpOxvPX9U9KO4KE-qmKsp9rpL-Br33ufzI1hWyjW5pGvwqchFVytWY5A2wudivKWRWxGsJ5DwXciu4PCVGxuoziSK5nSEUtreSueX9rfb-94yY_vCWbGL9U0h8YMBke3BOceKcGrTvTc2CWmqltYhgSUykUHjxLr-qVseUDcFMV9r87ThqwaDUYjLp-jA33g0hTpXXtwqlDNHVdrjulpL5k-gsrT10YSBgmMBrPmySrbq0620pqYfwrYeU-UAzDccFB3PdnawTRQjQjcNNGVNLPtgq_FMbLmDwGwjxzpt71pzTVGEPMx9lYAJp4QtbHn3BVf3_DJAyJ7JDskHOm5_Rhajr7oxEglc2Ninp4MCAbSQrB1FpNJVH7EmNDcbkjhYZhcetkUmlbths-DBnKAkHh2mGRczuJH_IovdAJJYnTTLQwpHitQd3R1inQlyimU1DAPLygqIrj2nHEZKgLcRDnmG5bB9-liFvV8kkZ8aRWLwI087MPzI40Lga_yxYijVmTPIqqZWuToGipsAbWjOfmNyamD2w5MSrTCT30uqZbO-lP2ww3jDtc4j208S4_egI&sig=Cg0ArKJSzAOSD08p7I3L&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9rb250YWt0LmF6&urlfix=1&adurl=https://kontakt.az/ru/soyuducu-toshiba-gr-rt624we-pmj-06-ru%3Futm_source%3Dgoogle%26utm_medium%3Ddv360%26utm_campaign%3Dyerine%2Bdusdu%26utm_term%3D336x280%26utm_content%3Dpd%252C%2BSoyuducu%2BToshiba%2BGR-RT624WE-PMJ%252806%2529%252C%2Bphoto%252C%2Bpm-18%252C%2BCOOP%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23804634123)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXcSX8sfaMOYQKyr2aqEV4AbqyW5kO5mBUNaq3OY1e1rnfNWUJ_fIKfZwE30Hv0lHD38xljmGzhin_xT3t3RRZz4EodMPFpD2E5375PXDnGvNgebEPLOkxtfBKNPOQRqkgTvjPvuweajXGvZtA3O3btl8LC2Ey8V5uCHfqIJApixMhTzqPh33Gj-JMB1mjLN7G9j3Xz8Kq3LkpNDIuteqLI4sbiW4XX49jNxsixNDxX8oPAljngaYj36aa0kKd4h6rCVVUuCCg8xMgebh4dkGV5fK0uNMIo2CSpHpdZ178uH0uVe_UbtvIrDI6Sdo02KH53jFkalbq0WGZrLv6dfNmZk33f9XynQzJesDTXfEDQaHNpCg-OzOMTqZtQYovq_72yQ9TRQbRRzofW_tuqNEfAF87ZvLx8nx9OC3AAHGammfOdFReeaIH4wQ20PJxnGBfDuA15w2r0BsrFYDNm6GaRHertGtgnh5Uhr_KJzih8dJb4UKk1TRMLmVe0WVObu9XYW2PL-h6Ln1JgWBDpnQrGp5CXhiLugKyw3i4Rs7vZyxBts4bjRmySOx1Ys_8DSf127csMkKuDv721P4pZlIMBcZBDTCMqAuHp2T97dji4a59X-2T6AM-jM60NwryRk84G6GR5zLqRBJX5_gtnhxNrNwHKFo3nYy9vS9mvuWOcX6FwT0XHIf4CIZSw6iwVU-vJBcnOvrmfWCdavw6mDdwWOTzjwrOqjnzh1yEqgBRsWVnHC4iCbZ9snq-QN1tOJWRRQP8_Z3AD-aBesmwQAB80HQxgmqKkkYsKyoK0ACvUbwSCLJPxP4P5zia_h9oZNBiW9Q_u_XWfBsB7pkm3O0bt7cnOF-1kpUsyguRyDOaiJ95A8pCsqlNUQfYw1mjvSymKdQP8HQX9vQA1UB2V5gP4vdH0o6OQICWRrWnA4RyHGJmx1g1RHKJa0pL-XXW09nagYvIEYEe43fks-I9kLILpj9HIIpSqQhKDFmYhxowadKObr8ShVnFzBnG48WvqKhAnXqMBFEo-ElkL3VbSDTTZp0q1aUJIXnh6V_5FYBfmriZIhmXWlR_SAi1Kk8v_K66ulMEClgveAVrlGjhCf2_cD43xD3D5Nb8-UfcSuLy88IhoPjnQfMdsWSFA3hsq1gGWVILSrzmgQSUk6VwShrV0hrT49-RFZJIreZUmBifW8fjKtGoTODDvOsx6i2Ng0Du5DaMUlQ5KyUqEEbqznZjRKa5hkoUcf_sPNBBq-1gx75n-36U_lzipZXC9hiozuZBgQ276jPQdScHlc5jWbL1F3Ee3W4sHvma4r1f3S1GQc3kt8BZVT5Tqebt0fGGD6eQ6oV6cMnB1NgXAAUHhquqkC6-goOCfWYZcMqHFlWdOMQQjT48PfrKppV1QGyri_bjvhhYvJpXPkqe6DrLRzNraG-ehObHYmYY4BYmMQd-t55nUvhsZX_bUF8VfGaZSxtnJGtBL0jKZBC_QuL9IYEOUZiWRhL56JRT3TFzS_lvjmkNpsM_QqScktOfnRlqxYv7O5nVSkQrhJKhs3USwZ5Oj68NCm-k6dJigIxDKMg4w0C2XRDbcFaXyomxiEm6cDVtEXlZIcCDSkqcgepmhAMPlNVQiwHIH6OQRV-E2Hb1NnZZwS_YjICDOuf6UWDO5iJ8y9p6gt3hm_Epmwnuz4g7tBMEXpDmKUYojLV1ew9m2TLu0h0Nm7QNGNn19GOHGHzoz4wEU-ZlWFr5FNIVXX7XnAYn9SodiPpV39VzpW6Y1REvTyyZV2nECtc03uSSXVFTDLg3s7-tEmRIn3w5-2TOZXFFu7FDipxhiMHd1UWkBm_djGrg-ukt2xFTIbqqVbTUtU79zJTAZe5_PXJ7xnak4P_jfMd04dzYoZ38Xe2_AurATzD1MOdQFva7ETNKoyyOmb_dECuJedGf9pNo7mIEGxHWnBV7ODbAZUN_neR7lzCzNaAtQ120cSiBYN7hwBYdDolrJwYde3nErhB6xL2R7U73eVzdHmTX7MBcDUuABfYosO425UmkTrrVVNHT1uIRT-1d_PCahfJsORHcu4_GQ3b8PbiPKWf_ZaJnhAImE_JicGOIa5sz04qaQGo_NyFyyLDe8UDHxUfuwxBAwyNzLB3cqe-WPgfMhc4BxWH04yuS0ntt91S_XGLZcA-0ywGlNaSPFWXjEehrl5Q1AGNGLq8hNcay-XCpPNlzdwnNx1MNRuLI)

**-d** , **--domain** *DOMAIN*

: Search for user public keys in SSSD domain *DOMAIN* .

**-?** , **--help**
: Display help message and exit.

## See Also

**[sssd](https://linux.die.net/man/8/sssd)** (8), **[sssd.conf](https://linux.die.net/man/5/sssd.conf)** (5), **[sssd-ldap](https://linux.die.net/man/5/sssd-ldap)** (5), **[sssd-krb5](https://linux.die.net/man/5/sssd-krb5)** (5), **[sssd-simple](https://linux.die.net/man/5/sssd-simple)** (5), **[sssd-ipa](https://linux.die.net/man/5/sssd-ipa)** (5), **[sssd-ad](https://linux.die.net/man/5/sssd-ad)** (5), **[sssd-sudo](https://linux.die.net/man/5/sssd-sudo)** (5), **[sss_cache](https://linux.die.net/man/8/sss_cache)** (8), **[sss_debuglevel](https://linux.die.net/man/8/sss_debuglevel)** (8), **[sss_groupadd](https://linux.die.net/man/8/sss_groupadd)** (8), **[sss_groupdel](https://linux.die.net/man/8/sss_groupdel)** (8), **[sss_groupshow](https://linux.die.net/man/8/sss_groupshow)** (8), **[sss_groupmod](https://linux.die.net/man/8/sss_groupmod)** (8), **[sss_useradd](https://linux.die.net/man/8/sss_useradd)** (8), **[sss_userdel](https://linux.die.net/man/8/sss_userdel)** (8), **[sss_usermod](https://linux.die.net/man/8/sss_usermod)** (8), **[sss_obfuscate](https://linux.die.net/man/8/sss_obfuscate)** (8), **[sss_seed](https://linux.die.net/man/8/sss_seed)** (8), **[sssd_krb5_locator_plugin](https://linux.die.net/man/8/sssd_krb5_locator_plugin)** (8), **sss_ssh_authorizedkeys** (8), **sss_ssh_knowhostsproxy** (8), **[pam_sss](https://linux.die.net/man/8/pam_sss)** (8).

## Authors

**The SSSD upstream - [http://fedorahosted.org/sssd](http://fedorahosted.org/sssd)**