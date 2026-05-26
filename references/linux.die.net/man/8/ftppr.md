---
title: "ftppr(8): FTP proxy gateway service - Linux man page"
source: "https://linux.die.net/man/8/ftppr"
---

# ftppr(8) - Linux man page

## Name

**ftppr** - FTP proxy gateway service

## Synopsis

**ftppr** [ **-d** ] *[* **-l** *[* **[** *@* **]** *logfile* **]]** *[* **-p** *port] [* **-i** *internal_ip] [* **-e** *external_ip] [* **-h** *default_ip[:port]]*

## Description

**ftppr** is FTP gateway service to allow internal users to access external FTP servers.

## Options

**-I**
: Inetd mode. Standalone service only.

**-d**
: Daemonise. Detach service from console and run in the background.

**-t**
: Be silenT. Do not log start/stop/accept error records.

**-u**
: Never look for username authentication.

**-e**
: External address. IP address of interface proxy should initiate connections from. By default system will deside which address to use in accordance with routing table.

**-i**
: Internal address. IP address proxy accepts connections to. By default connection to any interface is accepted. It's usually unsafe.

**-h**
: Default destination. It's used if targed address is not specified by user.

**-p**
: Port. Port proxy listens for incoming connections. Default is 21.

**-l**
: Log. By default logging is to stdout. If *logfile* is specified logging is to file. Under Unix, if ' *@* ' preceeds *logfile* , syslog is used for logging.

## Clients

You can use any FTP client, regardless of FTP proxy support. For client with FTP proxy support configure *internal_ip* and *port* in FTP proxy parameters. For clients without FTP proxy support use *internal_ip* and *port* as FTP server. Address of real FTP server must be configured as a part of FTP username. Format for username is *username* **@ *server* , where *server* is address of FTP server and *username* is user's login on this FTP server. Login itself may contain '@' sign. Only cleartext authentication is currently supported.**

## **Bugs**

Report all bugs to **[3proxy@security.nnov.ru](mailto:3proxy@security.nnov.ru)**

## See Also

**[3proxy](https://linux.die.net/man/8/3proxy)** (8), ***[proxy](https://linux.die.net/man/8/proxy)** (8)* , ***[pop3p](https://linux.die.net/man/8/pop3p)** (8)* , ***[socks](https://linux.die.net/man/8/socks)** (8)* , ***[tcppm](https://linux.die.net/man/8/tcppm)** (8)* , ***[udppm](https://linux.die.net/man/8/udppm)** (8)* , ***[syslogd](https://linux.die.net/man/8/syslogd)** (8)* ,  
[http://3proxy.ru/](http://3proxy.ru/)

## Authors

3proxy is designed by 3APA3A ( *[3APA3A@security.nnov.ru](mailto:3APA3A@security.nnov.ru)* ), Vladimir Dubrovin ( *[vlad@sandy.ru](mailto:vlad@sandy.ru)* )

## Referenced By

**[3proxy.cfg](https://linux.die.net/man/3/3proxy.cfg)** (3), **[icqpr](https://linux.die.net/man/8/icqpr)** (8), **[smtpp](https://linux.die.net/man/8/smtpp)** (8) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUWXYixzpv9z_K-4lwuabtKYzlFYXRHdDo5K7hyuUqBBkVsKQ0bV2gz88boTBoRhT3ZxqvILqAJBTjQem7H3YkYRilr3UDwfpNqXM1Ig4J-pSmR2swcrIE9putX8Wi8HPUmvVnG4ssIu2cna9Fko7WQGVR1oizU1XAcAAUZ3WJ_MknJNLci8yE8wYsXmwXbhhxf3mb0VV3aKkkUQQcpUhh3DmMtJY_TA1TesR2_G5ut7FteO57uAqN9FbLJB9qubw-pBrNvplSVHEzt9AHIKtcI7DLNSDUHZG9eCPPYjKObWczWzlp1xiiUlFlvzV3By7dKx9GYGavZtwKWIXQDHqp3CMJxS_2HR4-e9u_Gytj7lfOTJNanb44hVViqsGZYYtVp9l0jpcvIhjK3qIgYRlTwZcFyvkZY27E6gZ8LpcnLgkfo5rF4CZdZ7FhShJJVpf4WQANjKXJTKOOC4TmYXcPcDYCaD40LrwFJTjtrd-2x2a-gch0q6J7DIg3XPvP3wN1Pho0hUG4OX7SSd3_NUlulov76EiwR7JnuJ3rqtQSPpDOPCRYxWJw0qTxTKHqUOdZC0piRG7AonFdMLEj_RDoqQz7Ub4eS4m-s2s0wsu6J5Zu3JCNKqYxVjUaVraEwl9UwHImG8X5wpMfuKZfCYR7lVg9En93LnU1y-OZzIc3Ffb3L-4c26O7c7lWLr6YZwRyofjQRXe5aeRWWjXnySLfWbZkIdhB6uS69YcdjOsMaNrZe8p8AT-EyDinJp6lPTbxSKjY-oESOyM1O9KMqobL5MbTq7UVmwnY48VPoBtxYbqiTfDyFUPu_apSyGjc30Mifsf6VpxPXz8b19oSWwYAkcvtZ3YzmkfCn5_rKUzaX5tb4ynYGKOPCa3eflwvBxYm6cOHXkwTve3vZ7IqwWCea9VeicqG1FKnKFLRuqYX7ItNZUBxElo5vMWZQ7SNjpeT_S7p4OeSiCDWtIaeT_rNTxYtD-1lIOyWP1lu561hol3MvIBgNoqe4pQtb0BStlN1q58ibNBK58NTENeVssLzjlDgwLTqHgcnZ78hOr-Pb0ly6Y1zZCKzxHHK2nS4Uek5OsaT78-GiEvute8icnbtFa5K6qDCVkJZPEu77h-tvO-i2r4Wqu69OGrm9JU3nDBQmOrHvh_tT6SCRBaE_6ORLy1jc9lOj7Z5sI2KSAxOkR9_fZLnvG93u_0JNuuUZKT3ENrTrsT6cV0vUgB_L93M8zYGoOATb_6xsbYOA_Gnr2QvhIWgh5J35f5aL3c9wdl01tSGHtSmBpo5INdjk_jeZgyVCnHshnvK9EaStvic-I_9VGpsvmUa9K4k3iZNjZICeY5JWVgLa92aa0tytK9LbJ0lJvqYXTypIMirxvbanfOJzxCwYWlpf5bIEMXfvdop_k0NAvhjjmhGzJd5PBjMh-7TF6CL2MvzM4lOMJJFB-qIT0-JC6b8NvT9u47WGsSm44Gvo0yGjLSq4O8w_eXnebP3ZRbAcvIAIklQ-mAJ2of96zkMg8cWPAjQYX0PRJ3Fru4LkxC-AybUMsKDBVSHWGgKnmQrsgIajf-b63e93gbVQsoMS-G8VFI9cDOYYeScRl07ClskPjqgp2yAFFBuwN6vZNDYSsqvrzkfPvy7y0pAlt0fcFzJnvBY7DURh-QpmUx_kDsw5XMvrfrU2rej5EM6ZNIUgeTrYzyUgNYKJ35zDrMzxTEQttQRuCBK-NoO8tgMENKZzS9FU3fVywXfo_dJ85TRSBx9rylly7XDkCmn0IIpsFvFOzD2mGgSUEF-7fo7yKS2xHHQhomLJkizBUcTtEKOlsVvWEAiwSlG0_ajiVOk1u9_0cwyoZzPYMwJ9hy4ic3cIb5MaJEFaSswfeNozCVNqSSlsR8lGMsMRN4tUid87gI7NTs52OFoiI1-wpUEC4TiykQB6zFKf1z9wapme5sKBYN73fnh2B5WB8HRVOoPWNA4uPC-Qu-qrWjysNgUAuuHbZP7xU4y9asQC5qEzhSkcS7qp-ed6Xu56jYet7yt0cDINoRFpxcfPzUcpVch3lhAGMdauUuj-2x5NXZA3kyH83U7Dx0I4IFvbPfxtraggpOAzl1mDP56kZz6oxJ-Bz1d0jlJAaMB_Qzjfyq_w-D0Z7UHXiKHDJ0KqeyNRtcizK_C1wDxki9MNTj9ivJTboT5TyM509-p4bZSY7Gb_YTSmJJMT2Vl0gawZ-YTDErBsw_tH1wlvRBSoWDgDoESlRyn5yrA69_2M6PCYKXuatQUBQz_6Jjf0d75x9cWr12daXSP59746Q8_q6XYtysKy-nY8k4u1xoBjYdkhbev7iSyHtX5ayqwDSBkkU2-fKFCBw48R7i09aAYqRVtXohnAqkOWEHgMDCz24mXSgE1TO-HKSdVdOm1fq2iiLuRnqR_kACAuzDcNO066Mk2j5BVnMtxUNOQH5geTLLlRZ-pVSl97Jvtu7Uy7CZCYgcSJjqis1_6UTSN82eFtiwerK5lLjAj4T09YW8IuWvof3VQeEHUoZDCQ6iFxas4FNQhFzm_v8Hk7Fy9ff2wuyb44fesjDR9nCJftOk7pHZ5TaLCjIQ&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRLTjeecv7lrRisx9hyJI3wBEWra10oaERur5IJu1uxnTo5S-Hk_ahKVUZVmZ_ZeKUYu-W0TG2vRb6zZyxqAqukdUwxNQ)