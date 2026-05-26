---
title: ssl_alert_desc_string_long(3) - Linux man page
source: "https://linux.die.net/man/3/ssl_alert_desc_string_long"
---

# ssl_alert_desc_string_long(3) - Linux man page

## Name

SSL_alert_type_string, SSL_alert_type_string_long, SSL_alert_desc_string, SSL_alert_desc_string_long - get textual description of alert information

## Synopsis

```
#include <openssl/ssl.h>

const char *SSL_alert_type_string(int value);
const char *SSL_alert_type_string_long(int value);

const char *SSL_alert_desc_string(int value);
const char *SSL_alert_desc_string_long(int value);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[![](https://tpc.googlesyndication.com/daca_images/simgad/9976351343427580664)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CSvL6ucYDaoKdCu-H7OsP9fiF6AHbk-6GhwHIndr_hxYKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE9wFP0DDrQ4LhBdQzJdmP-GLBfK4sM57hDnG3P8gr1Zi39lsJNKDl2lLpG6Oa_RuSvXPmu1F2igmqqhsktNX68oqtQ3i6qL9U3tRoVDevoVtE2frOPzoaIvNDw-56wflnbPm-9B6G1jNP_aGv8BNWSKy6tjq5XRUln9kK9ClxZyR_B0dXLVeqOL4yTe_4zmblVloFxsTjo5ZU7sWkzY7h3Vj9Jy-o0Z1E4nYUOCQRshgWFOq9y21wLyZjTZfU4Eaa6TNZZUrX9jhsgv6R42FE7TYCKhYheaN5FaXfQ2rrL9-R6iDzVuB04Mt5Vk0BNHBN3beroQaUEk5owASgz8vY3AWIBaa9y9tYoAYCgAf8y42_AqgHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYgLuZ-IG1lAOxCQU7jhZz_ys_gAoBmAsByAsBogwDkAEBqg0CSlDIDQHqDRMItOab-IG1lAMV7wN7Bx11fAEd8A0CiA4J2BMN0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAKAD7EASCjE4NjI3Nzk2NDIYAbIYCRICi08YAiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMIwt2b-IG1lAMV7wN7Bx11fAEdEAEYASAAEgK4lvD_BwE&num=1&cid=CAQS0AEABaugffMbYkbONwEcrmULQ7TMu79TvhDqPsmoV77uyE1_9mdkQlTnA-KUqjxxfdiGEpfhVhjutoOObgJ9Jjohsn9RDUFnd8blPGj9jQ7cWp7IR8ynkWK7uGmsP-29vb2OXg0yklIN3Ny-zH1r1WsUsx0ys0JjKmfbVB7mXTV5op5XhW71kVS96xNWeBbj9uDkn5fEpi_7iva2g1pIzEggnBCkSXI8S7UgoPvyfxuKCZtMj4rJd0TUUFJNgidtmqhdNsjnFFVkvxM_QmObWejfGAE&sig=AOD64_1NCTCuYm_3o6QrceW6XkANjfLR_w&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/advanced-military-vert/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D196680542112%26utm_campaign%3D23814397606%26utm_content%3D807491412884%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(Military)_tm1(Military)_tm2(Military)%26gad_source%3D5%26gad_campaignid%3D23814397606%26gclid%3DEAIaIQobChMIwt2b-IG1lAMV7wN7Bx11fAEdEAEYASAAEgK4lvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXcHcipEyhuQecP0R27DPqdY-rYYanTqkcru6S-v-eb8MHzDVXdz53M0vVb2GIY1N0BHBzVOh81K6XJkZryg-Q9ScrK8PGmS0_Hbubz3ZPHSPr2jbfYsiuMR0SyZ-3HWAvBAVMoweGysV83BOeX0RqHt0TCPncvxAsOlOweM8VJC6O4rQ2q8uYQOhB8GLGHm8T01mrUaZBuVPg-G6XlZ-IgeEl5jJDt-kf7u8eLX0Kg0idMl2_we6reK9V-ewYf2YEdUnwRhPlzaGopwr157wvZsokRaIOSeVMWXaQ189m9w3fyEZvhQJrydshbgeMNu803cyO_vxMsP_7FSTH9Gxux6FJ3VQJ0ytL2SklPrQL9dSYiEOJqd4LsnNgbDQlYAe-flQtwgnMNsoZhXuIQEXGhzruVsdK6z262L8AUgaq5aLbG6pMf6GwGblCCfCurCVe1pbV138Joy9sJj5WS2WZplI2hGHZZ5DVRZEzFMQJFMaKXeEBQ4cTOLlDy2ryUg5j3T1v_2DpPJKfkeweaT7s1Ev8U_L1h-hGfZtkv87lKq4fAHv448nbzdkg-_QECmxD4YKPJyEJK6s81bU8heYiDvrRFgCMeVBZdo8l8Om-PGP-vcbYbD0wHJPhsNdtlNj07t-sLjl4a6JGJVGhIimm3yu4MQS9RQQwXdMvqPkWnxXliTYe5ljaF1nMIRBnUfGcaHpbcLaFAGmFetVEzAOVOdjoTVo87o-2HHndhR18-sTtBnaKXXJEr4I7Z21SLF8gt_05yLkIWPs4RvJgH4LhZtrErtT2l-M-vOBqY0VOIk99CzyvEPUkbzR0JB3BZmzr5ipadSzysyLXEbY1r9mbOTcUsJnNcJd8f1Mje3CWi-6GIPbO-nmUYGJa1TrVioFwTHlWN4NPTIDNhlPzkz-ruOwAGtr_uRxQB99_t7mlWOS_Np9xyEeGhsMsgiYk8xXR1eswFFOR_crvyAFJnnFtfzceIOJnfmmvOvEXZg13nPDxCMipiUaU507qaoWoS_7Ah-zkwiVNS3UTTQy5DMcezb4W83VsYupIZt32JuaAXHADYSsinL9qPr10SFoV7IOHg7UqR4symfNze3DhCfPxOBRB2JB6CfE1bxSlkqRpikwHx6qlEGWo2OiNghy41Q3PMOjBA7t3aEjaXuLvR4_ucMl_JbeqEdM8xaM7BLwVCvWRJbv9S_V5dPVZnpcnTHdEFcAgAxK4rcSV5-S8PnEer1wWRrXmrZQckk-wNOBWE-zPtyFy4lhTQMWETvvjrv1OLGhRtXa2fhirpI7niEz3qjeIqsAMioiwSPt3hNYwVjoiDRX6TPnCR83MOFM_q70IH8KZFzecXG1TN9n35sRTtB1OIdeLyrZmAKAw-QldDXYAN0MnjprFJxpqx98PTT6H6v900uRv4R_Nvj9QCJ__nj_3S30fvNDYTMUQ6YLIXJKvBtiiBzyDHutQtf8Gm35Xm3dN8ygzL4c4LAQ3rw0Rhw1aHpMX_ExE95XW-Tt0CXbwasOeaeYjqsVhIuO4C1oDE1YF2THhVtAaVj_2rJdH5h10SGKBJdgopyCXgLoP-DdrD58ydeAQgPc_rojBQ0UbhDo2lnUiGzd7bs7pGuNQFvTruuP0hZt0vMLH2Zw9LdtHnpXIRSW9L1q0s7e2kY2xf2FMzYY6ffmW-mpBiolWoRqNw5OWGSrp-Q-fXzXb4yRAk7r-v8eFF-SPQrDv0Ar17vwG5lYTDRa6u2E7dbP-n14oJa4yEmCHzEHpWg1RLrhssT3WbksKfozlh5dlCeCer8bbxp2vvo-htLnm8DeC9_80BawlXfmksxkR33d8oLHfUduqbsWcrLciE6EyIF9wOHZ-p39-QLtFqc-i6VdtQf_S17UgIqYg5CvMHoNW4r2cQgVnQMkgGmDSkLgM5P0ea9z0_3155DdL1GZRCJDEHhlbRSeTnqh-czBiamjoKPhhzECHfC7L3j7P52N7Wxr5TI00a9tGGjdbUyOcTFLHsYlBEhxNs53kVE_9M6PNc8w_XIGbNY-TART_pE04BxQH5pDf9pwRoy8AECdtWlkZ1r4CaToUADL_T3QcxylHVnS2XHx5pEu--otqtHHEPh1Qy23HEdKKCkqOl1n659fhxK2QH9R8LV06pUOjPbidt6YXeGTFkSJf6mTbj6BLnoHjhIEkluWx8xZf0QvFjW2gpnknrhLjVX1F-TRmwfq5w1vuvtbIr9-dgUeVMrvXp5PRmIpM5qg-g9beMrITVw3iBRHYaJkLeDrFmcARFg3iKG8G9KbbrAkwCkL4kgPEA_BGiFz49KhJEGD_WSPhRQNjbX2F-rzKvyFIruMI3O-zTIg3zpFRuQMY2aEfKTU6K-ScJiqSxudRubjet-xXq5E03pM8vHV6Mr21y8BqhSOri90WexSl2jj6ahmLCxJdUbA&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSrfDaSjT6khfHPvk9WED6vj1D4D7KX77XrNb98U3olQcxtlpyA365M3uDjA4Cy9S4N2xzWV15cV331jDGxFX5LdOI2Aw)

*SSL_alert_type_string()* returns a one letter string indicating the type of the alert specified by **value** .

*SSL_alert_type_string_long()* returns a string indicating the type of the alert specified by **value** .

*SSL_alert_desc_string()* returns a two letter string as a short form describing the reason of the alert specified by **value** .

*SSL_alert_desc_string_long()* returns a string describing the reason of the alert specified by **value** .

## Notes

When one side of an SSL/TLS communication wants to inform the peer about a special situation, it sends an alert. The alert is sent as a special message and does not influence the normal data stream (unless its contents results in the communication being canceled).

A warning alert is sent, when a non-fatal error condition occurs. The "close notify" alert is sent as a warning alert. Other examples for non-fatal errors are certificate errors ("certificate expired", "unsupported certificate"), for which a warning alert may be sent. (The sending party may however decide to send a fatal error.) The receiving side may cancel the connection on reception of a warning alert on it discretion.

Several alert messages must be sent as fatal alert messages as specified by the TLS RFC . A fatal alert always leads to a connection abort.

## Return Values

The following strings can occur for *SSL_alert_type_string()* or *SSL_alert_type_string_long()* :

"W"/"warning"
"F"/"fatal"
"U"/"unknown"
: This indicates that no support is available for this alert type. Probably **value** does not contain a correct alert message.

The following strings can occur for *SSL_alert_desc_string()* or *SSL_alert_desc_string_long()* :
" CN "/"close notify"
: The connection shall be closed. This is a warning alert.

" UM "/"unexpected message"
: An inappropriate message was received. This alert is always fatal and should never be observed in communication between proper implementations.

" BM "/"bad record mac"
: This alert is returned if a record is received with an incorrect MAC . This message is always fatal.

" DF "/"decompression failure"
: The decompression function received improper input (e.g. data that would expand to excessive length). This message is always fatal.

" HF "/"handshake failure"
: Reception of a handshake_failure alert message indicates that the sender was unable to negotiate an acceptable set of security parameters given the options available. This is a fatal error.

" NC "/"no certificate"
: A client, that was asked to send a certificate, does not send a certificate (SSLv3 only).

" BC "/"bad certificate"
: A certificate was corrupt, contained signatures that did not verify correctly, etc

" UC "/"unsupported certificate"
: A certificate was of an unsupported type.

" CR "/"certificate revoked"
: A certificate was revoked by its signer.

" CE "/"certificate expired"
: A certificate has expired or is not currently valid.

" CU "/"certificate unknown"
: Some other (unspecified) issue arose in processing the certificate, rendering it unacceptable.

" IP "/"illegal parameter"
: A field in the handshake was out of range or inconsistent with other fields. This is always fatal.

" DC "/"decryption failed"
: A TLSCiphertext decrypted in an invalid way: either it wasn't an even multiple of the block length or its padding values, when checked, weren't correct. This message is always fatal.

" RO "/"record overflow"
: A TLSCiphertext record was received which had a length more than 2^14+2048 bytes, or a record decrypted to a TLSCompressed record with more than 2^14+1024 bytes. This message is always fatal.

" CA "/"unknown CA "
: A valid certificate chain or partial chain was received, but the certificate was not accepted because the CA certificate could not be located or couldn't be matched with a known, trusted CA . This message is always fatal.

" AD "/"access denied"
: A valid certificate was received, but when access control was applied, the sender decided not to proceed with negotiation. This message is always fatal.

" DE "/"decode error"
: A message could not be decoded because some field was out of the specified range or the length of the message was incorrect. This message is always fatal.

" CY "/"decrypt error"
: A handshake cryptographic operation failed, including being unable to correctly verify a signature, decrypt a key exchange, or validate a finished message.

" ER "/"export restriction"
: A negotiation not in compliance with export restrictions was detected; for example, attempting to transfer a 1024 bit ephemeral RSA key for the RSA_EXPORT handshake method. This message is always fatal.

" PV "/"protocol version"
: The protocol version the client has attempted to negotiate is recognized, but not supported. (For example, old protocol versions might be avoided for security reasons). This message is always fatal.

" IS "/"insufficient security"
: Returned instead of handshake_failure when a negotiation has failed specifically because the server requires ciphers more secure than those supported by the client. This message is always fatal.

" IE "/"internal error"
: An internal error unrelated to the peer or the correctness of the protocol makes it impossible to continue (such as a memory allocation failure). This message is always fatal.

" US "/"user canceled"
: This handshake is being canceled for some reason unrelated to a protocol failure. If the user cancels an operation after the handshake is complete, just closing the connection by sending a close_notify is more appropriate. This alert should be followed by a close_notify. This message is generally a warning.

" NR "/"no renegotiation"
: Sent by the client in response to a hello request or by the server in response to a client hello after initial handshaking. Either of these would normally lead to renegotiation; when that is not appropriate, the recipient should respond with this alert; at that point, the original requester can decide whether to proceed with the connection. One case where this would be appropriate would be where a server has spawned a process to satisfy a request; the process might receive security parameters (key length, authentication, etc.) at startup and it might be difficult to communicate changes to these parameters after that point. This message is always a warning.

" UK "/"unknown"
: This indicates that no description is available for this alert type. Probably **value** does not contain a correct alert message.

## See Also

**[ssl](https://linux.die.net/man/3/ssl)** (3), **[ssl_ctx_set_info_callback](https://linux.die.net/man/3/ssl_ctx_set_info_callback)** (3)