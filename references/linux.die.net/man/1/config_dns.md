---
title: "config_dns(1): Configures DNS lookups - Linux man page"
source: "https://linux.die.net/man/1/config_dns"
---

# config_dns(1) - Linux man page

## Name

config:dns - Configures DNS lookups.

## Synopsis

config:dns [options]

## Description

Use the config:dns command to configure DNS proxying and DNS lookups. When you execute the config:dns command, you must use one of the options described below.

## Options

The following options are supported for the config:dns command:

**proxy <on | off>**

Enables (on) or disables (off) the DNS proxying feature.

**proxy-port <integer>**

Specifies the port number used by the DNS proxy.

**resolve-timeout <seconds>**

Specifies the DNS lookup timeout in seconds. (The default value is 20.)

**retries <number>**

Specifies the number of DNS retries. (The default value is 5.)

## Examples

**Example 1. Specifying 10 seconds as the DNS lookup timeout**

```
traffic_shell> config:dns resolve-timeout 10
traffic_shell>
```

**Example 2. Specifying a value of three for DNS retries**

```
traffic_shell> config:dns retries 3
traffic_shell>
```

## See Also

show:dns-resolver, show:dns-stats

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV3S8ZkMw4wFCrNKHuJTHm8wPHqt73E3lkoxZTRqoZggEZiSeix4h4jQ7qa3KnFgiK4SHINZ--0LX3aYxcnZkNQc4S58E5dC4CALUSdoKb5RfPCSxmTdBUIO9Cj4AbiP4fusYey5aqgnIvG9VJl_THXBGYvoCUfA293iXB2XKfzMFwfnqhcNJLsQ_1HsP6r29MqZ-Yx4TwPqoiYxRPFqhPM_snWYjGs0bHyB9L_AOJNaBSy_GMrGTpdWOPR255OBzzWeyv47pY4kBxkpNL5ZkrfaJ2SNFT-TRF39HMq99qrX7o8ySSvo2aa1bF8v_xehEBVwjK5Jfb-GtyckRGfCYR_lzD1cEyCt4JydR78fNzHkQ-F082XFTPg9dstgrYHkv94XDojcbjoIs3cenzjxf2Dfm6mYURnLIJm7mPdl-gHHEBZ0pJICN3N7bb5zerz2Jskq3RINfveEEoqMbPA-_uMr7HS_O8OqxswqQAaJrTaMHrLUhzQRtXXqWqjZzK7dIJ8uTbpa30mE0bmM67UlsGWy-YmYjvM2LeydOsG0S941C7j9r591KqYBHjiHoKQbONP2ihzDs-XvRcMmYd1bV4z4ok3m_1looFo4ehxuR_F7cGQereo9ApfEYFBWX2KtF03ZTzcDYRCgqCYXmV-TU-incVR4RYnFEsEibXfQM27Hgq7Mm7TQ8JeOr4sdQKZbBSK50mt7RlFXVZovFOO6k-briBxIdxHwqoCkQUnhbhuTgL-mdIqPa5TvGPmMHNCMgh7v-CuR4rH5gNScSs9_h8XmUsUGjN06LRRMRcNDJ7oT_DyiHIQ30DL8VbVDkdrKYA-FPIll5AY_t6UE9eGGW4fFWpslBjzPdeGwi56OTJkW_qvU0SDDR439IePuy7uTl0Tm2Saz_iinhKNQgaqUQAkKeD1tbwlOJ1Nik1NT_2go_4uFGiA1eZUGZWslNgRuvrs79C0P-J9IMUzDtUQ5fKwocluIGFVbjQiUP18txO-Qzj0aE1E7srcA_gre5coexVWszbC-vQm854Uf-tbCLUGaLTNQXjKyy4XWpEXBCoiY3VC8-49fUPZ3cLjmeLqLTHyoj2wvCfEaCy0CCiiFDioTqMKhSPXV3rS_EjT04yFVyBlanKZrryuKb_JR-M85nEAoTm2qAW9zMy_eO1upLsdC7oY0MVGk0OJihy9pCD5pqVZDpweqK5bY8n1vMhugr7pSa01XhYm4sCBxYQihHc0IppXD3Qx395rY4fdvJ5jZDHquv_6JWa_Ne_ZIdD9aqx2lMFOLWk0-FeAv5AifWXtam7OIOm-waUlfyoWyTYukNaeyFVMTWTpFlp9PPbSyNXyVdpjZsbK7xln1q8HmAgdl9yBvA7jHt8pBB5JpIDZSjvOK1BA5OjPMy3vWPX5JW6NErsfm11-1tTjAA9mmlG5C8bRELehVeAkgag1g1mWHiJG9XbMuGt0LBGa-RlT3vvTwmo7ypUow54qm6713EwMJvNvAmz2oEL-OCmyzYWu3qL9q5S-KkIIcgnGApfzyg6qZ3_SIUoeXWwRZw4Iop44SqpJrpyw_VgNak47_mgMRo6PQd2nu7t4bUMbsuLQSxAVrexmJ67V20ZKkWiyb-L3Vx8zS7J_mmOhCyabCvWeiGP5wEW-UOZhcHMhPnSLp006NrBlMGNim8FiPYTcOXQUJYJyiSAlh3IjReccKO2FY9Pm-Mj5hIQDfvkiU5e_S4Ti5SCvUSBBK-I6qE_h0oNQsUVZ3KtEAVFsxriNXFSrYfCvExiyF6IL--w7A1I0W0cps1f5_HFI_nixdcp3ukVfVUwBVOf2WRuCIiig7l4arVXZbCaTV8vDS6-auUc3r9eMUUNp54lzVs_vRxv6bXCIfQA9JHLx7LLZAcutapYZCFkDuPdFqwzFFUrbYtzsS-kWeMsRz2-vqgV2cXYI5L2SftxCKwv76V5owPdBeqMl32AqeQNtJWsr_kVKg2wUOs2xoLUM0vbJwhjrmSkkd5G1qUqNOX2n_ZqpLjtTSq2-LEP-USko6HH2_-JoU8yLgpXiIOUtxUHq_RKoEN8HGgPXaY4qVHwzFkRFvrTFMr4ecql9cjRRc5L8Rae7rrlvPy4CsnmgDAeOeWyLC4hosF14Mvlkq0rN3bUageL99aqjST8fowFYaH71WFbMh49X9K69mlP393IF89VJgkrwm9P5ic0elRF7WM_bRr3q3Ob8_yR3YYQgZWuKB2kmoRbILnKkHr2wpRueij0gMs-lCFjBSyBiaAKSQjZsNkTKnjLGs3Zm-l3Uqiyzg2VJ7tnbA_2Ock67pIHVf0DS3XHb5YEbdS2Qt2RsdnEJvqsT5fQ0WRW81P6jeAdV2r700YLKlF99o85p7x7rxQO2klXRLhSklhiYlF8DDoSz-EdBjsjQ-PV8gNmCFdTZsv9fJug8R6O6fRpdis36FFs9gc-Kn8SoSTT1nqE9ZB5Qccs0-Q60MrZkjwh2KwKgm-TWhg3AQHC-E9lzN3quYWK_GOR6BocF96im3Y-q81Jy2Fg1&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSgF1C7fd3MxkL61wIzzzwBuL2kDN1C2KaazMHCYOANfdmSXFtKxi8_u2_6SMQeXXbabSv25-D6ebo4lXjO5rTlrMjDjA)