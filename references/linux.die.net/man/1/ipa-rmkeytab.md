---
title: ipa-rmkeytab(1) - Linux man page
source: "https://linux.die.net/man/1/ipa-rmkeytab"
---

# ipa-rmkeytab(1) - Linux man page

## Name

ipa-rmkeytab - Remove a kerberos principal from a keytab

## Synopsis

ipa-rmkeytab [ **-p** principal-name ] [ **-k** keytab-file ] [ **-r** realm ] [ **-d** ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/3204214269030233115)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Csset1rgBauGND-qVjeYP9dq0OKjK3YKHAaTx9ZfJFQoQASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgTlAU_QH07vPjeV9DvWdqQj0gxCvJkZXXIKPuPZD2cnunfWAla_7jbH2Oa-2R6x5ibwwMbRcZnCxeyEDQ4fhdD3Jbr8FI1sQf-nqKLm0V4SoVt5ATMVRa4LOQDssK3rl6DqTONFGI6ht0unU5z9MCMHSKShXx_qtbVJyiVwtKVZ5p9HzKUwSe-A1vqDIxJj3EizZ0wT2KTpcm0AvCiOmBHpeoK3x130R6zO707TE9adxt5roDVzM3dN7PEXEirE4J_6RohXqcBAsdQJPP2P1OEM75CD513qMcByr1JKYaUd7NmVJwJA7AjABPzk5pbZBYgFhI7P1legBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljmt4u1jLGUA7EJVynMlZ205oiACgGYCwHICwGiDAOQAQGqDQJKUMgNAeoNEwiF1Yy1jLGUAxXqSsMGHXUtDQfwDQKIDgnYEwvQFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAQG34QBIKMTg2Mjc3OTY0MhgBshgJEgKLTxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI4dCMtYyxlAMV6krDBh11LQ0HEAEYASAAEgLLgvD_BwE&num=1&cid=CAQS9AEABaugfWCeFwTp1nmFvX4dlGjIuddwbG6Sh8D4u2DOm01-HIFmLcwOTxeleOgMvnSxL1AZvAGELJj7HFe44XLL4cJ4RmhDy7dmjAjYaUUC1QbrxWmqBuaEZ1g6-wkIjX7U7w8Ko2qAjyTsrDbdUSuPFVVa2kNtdjs9Krbqi9xn-QBIMkDVCGRwVIkxDdE5cZvx5L1uTi5BqUVNGhX_UFVvC5HWRwvfjlgmDLUDXY2ut2scYPNMMkOUPNklshbbNKl6ED2pXdjVB_6uuz3pHBa7OKPWopzrro_Mwi8AAmr4aWx2pNhJ6i34HZ41T19e0ux8JHVbGAE&sig=AOD64_3mVI9mq9G9sOJ-xhTv0pJGmDOImg&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/default-261/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737268860%26utm_campaign%3D23535535876%26utm_content%3D803330621970%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(simple_workouts)_tm1(beginners)_tm2(workout)%26utm_adname%3DGAbestabv4AVGcb1v2AVGci1v1_v1_cYM_dST_pic_MM_tm1(beginners)_tm2(workout)_len_p(google)_aMs_gM_300x250_22-07-25%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMI4dCMtYyxlAMV6krDBh11LQ0HEAEYASAAEgLLgvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX_2BZesZOofim2HW38bh957T8oy7Qh6pp82RbChVZtg9gE7wA4YP4qNzLK2OD9CoGDvoaI7qmTwc75SlwRZLOu2uy3moLTy1ZQ3vm_lise6WKQD-BHXKvfYPhrg_f7Fw0rNC7zUxrRkJBo8d8V_bvstAwoa1SrfckKdZngeSex1NOKppJqd7bL-sQ-dXeoUfVrG1FpRYXzUtlDlq_RSqFr6TIjRtTT8V_8cD1meg3lRgmihLwjAG9KImWn57jEhvwfJHiJz0Ae6wU-CFekFD0or87odzmDv1ccHxQubZW9HUptAO3KWXLk-IJkH2XhZ1Rjb_3izXQeSmSwM8xzHNzCz_WN9e_-iD9b3F2QnsXM7E9Dxb8FU1yF2VuVI6TjhIlo0j-AQBL2asQ4Q-fQ6dNnicPqsbEa_aBudSGxePCd2TwhcHHQFiSyt9kbSyigulTwOWIhPhkq4WprBDXYiRfgkbvWiV663kjpzqEQsEQJaXeum5XdHVjleudfmYgcG1tp-EcrxJhESre6Eg09Pz0lFexTc4Ev0VlbBdbgtqxGSut74qIvRljKtdlTBRZX6qJkx__ShOVYAiy53bGMdSnjBDjL3OtfIuD_1yN-LkdKnJdtaNW49-kVQxVPgrdAo_gr2pVjwyV2voIE50iOT1wGz6R97p8xTFDbhjW8GsGkgQ_vxsolsOBRLsMIfNwsMDTSME8KDA9WE1iVcaPzk2qFWrpMtH1PKh49Axo0KtZNTmdjkVZPXaU-51im0jT5WJFRULUQt05Zb7gLvPJJwZatQL_xt1-GJ3mIAhvsnyfYLOTQZqY5Gjux0g4C109bDSd1Dh18VIy3tyxH3Rr30agAJPQIpQBbqwaqcVR-3ctpDE4yoYxZVySTix5il6jSEXfiTIcx6Szn-FLELUgDHER2hK4KehNLDGCuSeLoOGOkhfnBHtiXKrtnGVTMg3NzVKcskXR8oiVcwI_xDDac-4dt8aaY7bcZf9sQp0TuS-fhAPn2cBd0arbQ78CkTn7WiEBtme8ZjtKYiz-_iAiUHVm4olC6D6zMylLVwpqXaCngKyksLEk5VhopTkQHLyvESI7j2w-6StnZO9_NnRegZ6txcsZoImQeYyFWcYZ0_qy6-UruRfZ9Z78Noy7qEb6smwhhoKzb_9zPQVWFJWC2bYLj9DMu_bhMUZSU0U0Gy69qV9Ov2NQ3suWgt7VZHgpZXcL3UkeotW48X5SF4R-WdudQzsHWLnEtTv3s8S3-anGLMG7F-Itjyv0uwcwq5jvRfqx7xXkRIDscKAcrsq4EwqP9clVP3Aap5k8E7-PQsqwz32y3bVQu-ZJwgrxm7xWVFqlc-gaIiozUDE_LTpjsBP1sKwN-FteZKp76Tchi6EHkovGpFShc3vF3L3_zxxLahiCnkExoBvTfcMAikg97qJL_6MLUuI1Ojim8zFrg-qD9qz4OPOQ4XZ54MmzrS_qhFqJAwdJAQHnXzeNOUhNvSyCk9nnnq9mYmC39XI2ctWtwoHXiNZnUJBYCcHOOBH-N58pjYHaJ3Hnzr1p2j5Q44o64ZTZIYuLJwts8eWkdGj70Uo1r8fUJMTIQW4-dzmPlO5a4L_Z079g1Hw7ekqwVkq1NbIR7GTDd3YXKTiERGbCn8DKl1cVp9hVy0svAqD86llerfkZeGM_YGJiDv_W3dRR8LbxHy4tPYRn8cjmqBGhRgy1HYddtBIPqk3HBNfKpNJyIbLHfJwdzHLrXPh81eSbvrNBwRPUzN0WBW4EtI9pBlftcWYk1Zjlacdgr3fUrUXJXdCeI0mMU0n5Ubz7E8V_kHJ6x69gwigpFBHBAXNfCqMabQwbuNd6rjgvyahnpylyQMrsvnec-nRZs1o-NKtqKVL_5-HbwACFYmsRcfa8gp_suIKLAPpsubRfQyBNWxaaIe40qIWxWEUqvnbobdO4s7z-LLl-YbI9YYzS3T6Pnl8boQsC-6PUZ7SM6FMQN7r0vKrHKt_MwntI19DbX1oEWao-yrarMYnyZ4u1_y3WMOabNIeGMn6OtRVmNnNWHCs5jPyVnCeLM9EZ7yavT3HCsZO24kr9JtM5YLRLZDaaaZcNTKNOdsvjUdKmURZ1CZzcvHv71k0QjJXt4G8J8m0I95YkbDO8IIdu1Q9bRMAoE3eKQasCSF4CFbutQVcIn02uLcXSi5xUFVuHOUTSNlh9UmnJteexeABcFycLj1rzbTbgtvNyhqaq3WSMLlo-TuqzTFE1n4l04jl0rJ6t1cLZDAwbUVkd6mLYcHGDvOihkJHpY86KlCK-LDNx6z3cnz-D3IlyTl4U1Er-akgdkgJtkoCKEjUpumpkcPyC_e0EyFvjWP0KUDgesi1vnpWGkm_mx7a-DWvsGIGjUjQlX3B_T_FxBqUyUiIHD0j-hfmtGUZk5XLn89FDV-GXzoSL6lRMZTk51I-t5vo63_Mdj&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQE2phxvx5-95taNIRDbeh3vXCcQ0iRckaiFU41W0hYM3ekkF9giDfYlX9Xe1GiE_Iv6tbzKR-pkYkJooTnZ96oUpvfWA) Removes a kerberos principal from a *keytab* .

Kerberos keytabs are used for services (like sshd) to perform kerberos authentication. A keytab is a file with one or more secrets (or keys) for a kerberos principal.

A kerberos service principal is a kerberos identity that can be used for authentication. Service principals contain the name of the service, the hostname of the server, and the realm name.

ipa-rmkeytab provides two ways to remove principals. A specific principal can be removed or all principals for a given realm can be removed.

All encryption types and versions of a principal are removed.

The realm may be included when removing a specific principal but it is not required.

**NOTE:** removing a principal from the keytab does not affect the Kerberos principal stored in the IPA server. It merely removes the entry from the local keytab.

## Options

**-p principal-name**
: The non-realm part of the full principal name.

**-k keytab-file**
: The keytab file to append the **principal** (s) from.

**-r realm**
: A realm to remove all principals for.

**-d**
: Debug mode. Additional information is displayed.

## Examples

Remove the NFS service principal on the host foo.example.com from /tmp/nfs.keytab.

# ipa-rmkeytab -p nfs/foo.example.com -k /tmp/nfs.keytab

Remove the ldap service principal on the host foo.example.com from /etc/krb5.keytab.

# ipa-rmkeytab -p ldap/foo.example.com -k /etc/krb5.keytab

Remove all principals for the realm EXAMPLE.COM.

# ipa-rmkeytab -r EXAMPLE.COM -k /etc/krb5.keytab

## Exit Status

The exit status is 0 on success, nonzero on error.

1 Kerberos

initialization failed

2 Memory allocation error

3 Unable to open keytab

4 Unable to parse the principal name

5 Principal name or realm not found

in keytab

6 Unable to remove principal from keytab

## Referenced By

**[ipa](https://linux.die.net/man/1/ipa)** (1), **[ipa-join](https://linux.die.net/man/1/ipa-join)** (1)