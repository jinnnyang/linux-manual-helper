---
title: x509_verify_param_clear_flags(3) - Linux man page
source: "https://linux.die.net/man/3/x509_verify_param_clear_flags"
---

# x509_verify_param_clear_flags(3) - Linux man page

## Name

X509_VERIFY_PARAM_set_flags, X509_VERIFY_PARAM_clear_flags, X509_VERIFY_PARAM_get_flags, X509_VERIFY_PARAM_set_purpose, X509_VERIFY_PARAM_set_trust, X509_VERIFY_PARAM_set_depth, X509_VERIFY_PARAM_get_depth, X509_VERIFY_PARAM_set_time, X509_VERIFY_PARAM_add0_policy, X509_VERIFY_PARAM_set1_policies - X509 verification parameters

## Synopsis

```
#include <openssl/x509_vfy.h>

int X509_VERIFY_PARAM_set_flags(X509_VERIFY_PARAM *param, unsigned long flags);
int X509_VERIFY_PARAM_clear_flags(X509_VERIFY_PARAM *param,
                                                       unsigned long flags);
unsigned long X509_VERIFY_PARAM_get_flags(X509_VERIFY_PARAM *param);

int X509_VERIFY_PARAM_set_purpose(X509_VERIFY_PARAM *param, int purpose);
int X509_VERIFY_PARAM_set_trust(X509_VERIFY_PARAM *param, int trust);

void X509_VERIFY_PARAM_set_time(X509_VERIFY_PARAM *param, time_t t);

int X509_VERIFY_PARAM_add0_policy(X509_VERIFY_PARAM *param,
                                               ASN1_OBJECT *policy);
int X509_VERIFY_PARAM_set1_policies(X509_VERIFY_PARAM *param,
                                       STACK_OF(ASN1_OBJECT) *policies);

void X509_VERIFY_PARAM_set_depth(X509_VERIFY_PARAM *param, int depth);
int X509_VERIFY_PARAM_get_depth(const X509_VERIFY_PARAM *param);
```

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU7ZczijSHACgDKgYb7Z8wZCdlY5L2SG8U2QBCqQuXxuK3OIF_aBefgc9omF9Uc137GIANLqJOfS6vMWM4AfSCwVuvDPxCTolqoskoUd-fAYJZHbPoypUEBevT2ptPzxUmtT_NaN_h1Xh_RWPcgcIG5F5qj5XFMf-H1Ng-nXTvd7k1zvEsK0-nW4sgLMiHd_U1NnzCIBsZh5fdhdnDZ0y8hXBRDiIQDQlZLeDbSqlMAlSvXPQdVulyZZE9xjjJ4oqWCcEROor__LDVuRURWuPgpWahB2uJZPg794bp3KikDPxVuIcgP6qubBl5S5IhudSiKgIOGW_bE3N78W-z-HoR0nJgefFwymx6na9lkc-f4j1LrkEdlQnZZT_Y1bfSvoikvLivwZDMZ1FkWOUBawFBLraDjngoIFyJ6yTZVUzFee_3OizYCDbvcseiR1miwf1Im8BmFSaq_CNOa_a7VLSfq06-pmNf_FvzFr_hCByr-kevU7uahoG9sgmG8UIVK0BVrIZPVXPHw9QKrwVU8Uil2f3ET2ZtprsSrT6GdqGrvrP0eCrXmsiEb60Pk_1BruYivNLX2QV7JgX_6Fvz35eh3UTvpy2Pt-18EUnw2TtcZ1frO3qF682Xpr-Ip9dvZHxLhn05D2lCXdQfyGAprt7PDE_9YEULlIqAm93jq6Xz65-_Uoo2gvkCSiwn3ctqm1nF0X8J2tWHmoXC8vU9ECkqYJ7LVJeRPSPnA13TbhVUnMakz3zQSH7fJ2ji9okGou-cs2qejOvfMHUPL_T74j33PzQLHLqpXIyMGcrvRMvy5avBECAd7puNLugFmAca7XYtUGles34UaDdknSmIEfRaLV_KX3U_tRkhhjL18AahLrAAowT39ijgDIzaP_bgo5zTwcIhfzromizxw2fREOQuLVi11x-eWH08gUCKH3IuYtyd7z4iXeEJMZDfaZzW0SUKWbHknWsaMDL5Ndg-CUH71OFLnb0MED7Fs0PvlBpii6IS1-rUD0NPErcbzPbiNXFMNppVyidtHFwH2XraN7DhvZTQtHxMg2EizdLwbj8HvPw72icirgvwUY136dEmluPTNxU4u_xrxUjgDP5vY9MxdBDbeimGsCwmiQi5712xGppOT3pfA7_qaN0cxbr9-gtICEsRyE4rrG4qggTMBkXb3FANurjrBlL5V2DudTZ_n2oG7QoMzt-7d_fgKP_A6mc-DqiQPp3y9ZE6aw26rLxSSfMTefWExl8xtoI3eJ06tj3c9zJv8SLrBx1661VDiGHn_SEcfnmjuq-jbEryxH9wUPeYfc5rgijfNXGDpuRa5EXOao3-RJeFY1N4th5DYXwoQpwBBJUHlk_OfjVhy01xGXnpr-mmyv8lnJ2cq2CLg9UWZPUFFAx6Tuap8TXnj3T6Tps2NJVSgl2d31CLdhXj60HI4ZlCcWp0TIvKU8VjVY3wnZfCv_BjPXza681yZK6YFb974E_HqoMEYgIejdfIYIKR2LesE3WKeGYXi8WtpnDxDWDQedXTaDGNcmehhuzBJqunDuNTxoTe_gDkEWZ6ScgmdVsmfwyhQWh-1aE89jMpHXnDWyzCdOh40faZB42eX9qZS6Bo8hl1Hp8oRtq0DzpqeW0MMOZT52yP2chaPj_xdjD_PbL5MIGG3s2Qp8-QJ2MuKDVbH1Sbxks8qY4N-_-lmR889v98rueADjH0rAsKtIkCRbP7fc5wAW_NXgiys29HG6uvSTGNbmu6vRTuHczqcpJ7TmOckC_H6oc_aWnN3sWzFeLE9FTmsYtgIi5j2gOvU7V87KW63T5jcEIhhzLPUunMwt-v5DmJuDu_avSwFAkgjuQKY1rGfAh7a7VQwivxZwHreRSsUsoVPXmqbD-svmzycZl50kWDN7kbeRSuadvjO5y1d3i9EWb1SjQVYUxHuwzObH4b0Lv1NVP4L3fhWFOWnYUf5k7jeBJifBu2-9S2Rt1KSzcM7VFuKA8gDBYJH1qwg6M-aQQESxOJJS6Pm3AF92vE1jL19_FRmnUm6vh3caIHqZ6vN-ZWKHBWspPC9V2658LdYGHzay3wI-yIScZ_D1hhe7sH1dtbhtR8Tc9LfuP35CeBo08KNdurKCWiAcNPKjhCt8SEDtuGJ_MiUEWLvicov3GuqXMg36aK6o_VpiNYTJZI5Ns3PMgfcyVFiOAcnjP4-Q3UmCWLrsSI5xvjHChCHM0dnL468TU2DdrhmF3DJ6YBS6iTqoc8dpoBwAyyRS157GrKS5usdQxTyujFQncRyXopTdLhxDHn0fDfxi473gQ3ZEIJ9ofyXO0vhxY7ClORG-44V83ndNnwPVixairBNoE2jua9Lp3ZczwI3YDcAmVLYAWU0pzE5QZQ_7ErZsHGBtoT6piH_Av9pym6wmSGWq4RxqZZlQUdbA2KUp4v3L0QZcA3Xys53EfWTHXXgy8SqYa2VRF0zV2YlJFPJmjpiM1w8Jwf9b5eMxM4xA_8Rpea1zgY-Q1x7e5tfkWE2_DLjWyAzh8oMM8V67dgrnQ&opi=122715837)Learn moreReplayLearn more

These functions manipulate the **X509_VERIFY_PARAM** structure associated with a certificate verification operation.

The *X509_VERIFY_PARAM_set_flags()* function sets the flags in **param** by oring it with **flags** . See the **VERIFICATION FLAGS** section for a complete description of values the **flags** parameter can take.

*X509_VERIFY_PARAM_get_flags()* returns the flags in **param** .

*X509_VERIFY_PARAM_clear_flags()* clears the flags **flags** in **param** .

*X509_VERIFY_PARAM_set_purpose()* sets the verification purpose in **param** to **purpose** . This determines the acceptable purpose of the certificate chain, for example SSL client or SSL server.

*X509_VERIFY_PARAM_set_trust()* sets the trust setting in **param** to **trust** .

*X509_VERIFY_PARAM_set_time()* sets the verification time in **param** to **t** . Normally the current time is used.

*X509_VERIFY_PARAM_add0_policy()* enables policy checking (it is disabled by default) and adds **policy** to the acceptable policy set.

*X509_VERIFY_PARAM_set1_policies()* enables policy checking (it is disabled by default) and sets the acceptable policy set to **policies** . Any existing policy set is cleared. The **policies** parameter can be **NULL** to clear an existing policy set.

*X509_VERIFY_PARAM_set_depth()* sets the maximum verification depth to **depth** . That is the maximum number of untrusted CA certificates that can appear in a chain.

## Return Values

*X509_VERIFY_PARAM_set_flags()* , *X509_VERIFY_PARAM_clear_flags()* , *X509_VERIFY_PARAM_set_purpose()* , *X509_VERIFY_PARAM_set_trust()* , *X509_VERIFY_PARAM_add0_policy()* and *X509_VERIFY_PARAM_set1_policies()* return 1 for success and 0 for failure.

*X509_VERIFY_PARAM_get_flags()* returns the current verification flags.

*X509_VERIFY_PARAM_set_time()* and *X509_VERIFY_PARAM_set_depth()* do not return values.

*X509_VERIFY_PARAM_get_depth()* returns the current verification depth.

## Verification Flags

The verification flags consists of zero or more of the following flags ored together.

**X509_V_FLAG_CRL_CHECK** enables CRL checking for the certificate chain leaf certificate. An error occurs if a suitable CRL cannot be found.

**X509_V_FLAG_CRL_CHECK_ALL** enables CRL checking for the entire certificate chain.

**X509_V_FLAG_IGNORE_CRITICAL** disabled critical extension checking. By default any unhandled critical extensions in certificates or (if checked) CRLs results in a fatal error. If this flag is set unhandled critical extensions are ignored. **WARNING** setting this option for anything other than debugging purposes can be a security risk. Finer control over which extensions are supported can be performed in the verification callback.

THe **X509_V_FLAG_X509_STRICT** flag disables workarounds for some broken certificates and makes the verification strictly apply **X509** rules.

**X509_V_FLAG_ALLOW_PROXY_CERTS** enables proxy certificate verification.

**X509_V_FLAG_POLICY_CHECK** enables certificate policy checking, by default no policy checking is peformed. Additional information is sent to the verification callback relating to policy checking.

**X509_V_FLAG_EXPLICIT_POLICY** , **X509_V_FLAG_INHIBIT_ANY** and **X509_V_FLAG_INHIBIT_MAP** set the **require explicit policy** , **inhibit any policy** and **inhibit policy mapping** flags respectively as defined in **RFC3280** . Policy checking is automatically enabled if any of these flags are set.

If **X509_V_FLAG_NOTIFY_POLICY** is set and the policy checking is successful a special status code is set to the verification callback. This permits it to examine the valid policy tree and perform additional checks or simply log it for debugging purposes.

By default some addtional features such as indirect CRLs and CRLs signed by different keys are disabled. If **X509_V_FLAG_EXTENDED_CRL_SUPPORT** is set they are enabled.

If **X509_V_FLAG_USE_DELTAS** ise set delta CRLs (if present) are used to determine certificate status. If not set deltas are ignored.

**X509_V_FLAG_CHECK_SS_SIGNATURE** enables checking of the root CA self signed cerificate signature. By default this check is disabled because it doesn't add any additional security but in some cases applications might want to check the signature anyway. A side effect of not checking the root CA signature is that disabled or unsupported message digests on the root CA are not treated as fatal errors.

The **X509_V_FLAG_CB_ISSUER_CHECK** flag enables debugging of certificate issuer checks. It is **not** needed unless you are logging certificate verification. If this flag is set then additional status codes will be sent to the verification callback and it **must** be prepared to handle such cases without assuming they are hard errors.

## Notes

The above functions should be used to manipulate verification parameters instead of legacy functions which work in specific structures such as *X509_STORE_CTX_set_flags()* .

## Bugs

Delta CRL checking is currently primitive. Only a single delta can be used and (partly due to limitations of **X509_STORE** ) constructed CRLs are not maintained.

If CRLs checking is enable CRLs are expected to be available in the corresponding **X509_STORE** structure. No attempt is made to download CRLs from the CRL distribution points extension.

## Example

Enable CRL checking when performing certificate verification during SSL connections associated with an **SSL_CTX** structure **ctx** :

```
X509_VERIFY_PARAM *param;
param = X509_VERIFY_PARAM_new();
X509_VERIFY_PARAM_set_flags(param, X509_V_FLAG_CRL_CHECK);
SSL_CTX_set1_param(ctx, param);
X509_VERIFY_PARAM_free(param);
```

## See Also

**[x509_verify_cert](https://linux.die.net/man/3/x509_verify_cert)** (3)

## History

TBA