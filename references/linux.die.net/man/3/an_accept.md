---
title: an_accept(3) - Linux man page
source: "https://linux.die.net/man/3/an_accept"
---

# an_accept(3) - Linux man page

## Name

an_accept - accept a connection on a proxy-capable socket

## Synopsis

**#include <antinat.h>**

**int an_accept(ANCONN** *s* **, struct sockaddr *** *addr* **, int** *socklen* **);**

## Description

The ***an_accept** (3)* function is used to accept an incoming connection on a socket that was created earlier and switched into listen mode using the ***[an_listen](https://linux.die.net/man/3/an_listen)** (3)* call. For proxy-based connections, only one incoming connection is allowed on any listening socket. Accepting a connection will use the primary socket for communication and will not create any other socket.

*s* is a socket previously created with ***[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)* , bound with the ***[an_bind_tohostname](https://linux.die.net/man/3/an_bind_tohostname)** (3)* or ***[an_bind_tosockaddr](https://linux.die.net/man/3/an_bind_tosockaddr)** (3)* calls, and placed into listen mode with ***[an_listen](https://linux.die.net/man/3/an_listen)** (3)* .

Similar to **accept** , addr is filled in with the address of the connecting entity and socklen contains the length of addr. If addr is NULL then this data is not returned, but may be retrieved later with a call to ***[an_getpeername](https://linux.die.net/man/3/an_getpeername)** (3)* .

## Notes

Although there is planned support for non-blocking sockets in a future release, this call should be considered a blocking call. A non-blocking socket will be silently (and temporarily) changed to a blocking one to process the connection.

## Return Value

This call returns **AN_ERROR_SUCCESS** to indicate successful completion.

## Errors

**AN_ERROR_INVALIDARG**
: The socket handle is invalid.

**AN_ERROR_NETWORK**
: Could not read information from the network; a network error occurred.

**AN_ERROR_NOMEM**
: There was not enough space to store the resulting socket information into the *addr* buffer.

**AN_ERROR_NOTSUPPORTED**
: This call cannot be made on the type of socket, or cannot return socket information for this type of connection.

**AN_ERROR_ORDER**
: This call must be called after a prior successful call to ***[an_bind_tosockaddr](https://linux.die.net/man/3/an_bind_tosockaddr)** (3)* or ***[an_bind_tohostname](https://linux.die.net/man/3/an_bind_tohostname)** (3)* .

**AN_ERROR_PROXY**
: The proxy failed to successfully process the incoming connection.

## See Also

**accept** , ***[an_bind_tohostname](https://linux.die.net/man/3/an_bind_tohostname)** (3)* , ***[an_bind_tosockaddr](https://linux.die.net/man/3/an_bind_tosockaddr)** (3)* , ***[an_getpeername](https://linux.die.net/man/3/an_getpeername)** (3)* , ***[an_listen](https://linux.die.net/man/3/an_listen)** (3)* , ***[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)*

## Author

Malcolm Smith <[malxau@users.sourceforge.net](mailto:malxau@users.sourceforge.net)>

## Referenced By

**[an_close](https://linux.die.net/man/3/an_close)** (3), **[an_recv](https://linux.die.net/man/3/an_recv)** (3), **[an_send](https://linux.die.net/man/3/an_send)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVI5rzHNdS6vr2-fc8UwbkxyihV755ua4OG9bNHKFExgQ0PtvNoX0zgOBIQcO0yacRW7YIVQo0cuHSfvPIaoEcIKH0xRVtGVQrFyuPmYryXQcrEo9XFRqmM0HySgLHGnYVwJs9Res5ofX_0uJ-dBNT58leUPke_UL2586Jvaq1Msqi7HhKWSnpvWOnLxtS_igFoIxNOeN7rAI6tAX8lddiNLtRRxEJLXXI3YSCAUI_PUnSpHi9UBeqOL4xFSfluGRrk_aoinzYQz3fy7lXkB9utssx1vQTDrWjufzZH9z8ltwqQgf5fql73swYOHRSERDryXKc4keh5YEG87RoQb0FcOyAH0JLviFdjczsl3bUWDC6rEG7ZP6QwVUWP54vu-Z0p4KfMiIDBj6HVnl5xf1LDtiTpQV6fGWCO0LOGHXHZ-krvWoumEeB-PgNLaT-4sMkvbBCSqXbeymdjXhfKNax4Jj3xPg41FCMrCV44navU8EhEEaGYL9VZVU8cnoTodxKhvjJ2gq3gnNEpE5bOvlBzn4WTWPL8Uhu36nRLBNRicngD6O93Lc4cLClslBHPN87a8FSfbcDOXzscq2uTyCjBjY0CxWThQLwHx-eC3cxo1UWEmRRSGRB-9-qaPzQY_5t7qaqf_ALYiGhaW7Du3Yn7dKh-5teIktfdY3XQDiSIdxsS2p--OqFl_IgxG_igtJ7mfftZJnKPintDuLseXp78cKIM-IJZSJbHbDBuwATCud8fs8YdhqZDomRa4nJU0fR1ahi7-S5TRJLEI0EgLifkY3Yb8fElHnAbul1FtiIp0VEuHFfS511izfZMdHTsDcEwFIREtRsAUGTws9FSnkuy9GzGmmHakUvT5QSph6FVnlWuY2wRdX-r6vr6uctMfCOgmqeo2r1ZUaI7_ao2tR5Zm8BA2PtaaC89m_XNeH7ShSofwy5FHPIbh_CInaMdqlfGfrbGFFsH-dqrrW0nQyeneq7eg7MX3bCTYc70o6vdNxVbmPaFkdCo1DO8Jf32pZHtFEJqROhrBbTVU7kiDOt72ihTqWWO7ZNHQvuDiGruDe3jJNZONPToshWfRJvtVF6Fmo9PBKgDFqYb1IbrE7ih4PgcYwsuGTkmuBTNeo0zDWwsKQCfkZ78vzeCUwfeMlF7zTzsnocakOGpq7jw-b5uKxln3fRz9r87n89dBFryqKCjBCEWmSPemJnXv449FumZhVcBP9VN5waH-uZ5-vILDH9VAjHi-5ThSuzG6W9oCZ0eBS9EtEUCwTVrohRixXzBhbk6SX844tZzm_lLz-Xt3SddHS8QQu-fkhGtmPtSioJtEWYP9gUtX7SKBiGDPvd-u1kaNb0UWxdfjJdC_rqat6rCjtTelFuJpo75Kp64KI4kFxRuwFBL5_FFNO0yyImI6G5ea4LIwkJTbLOnEQchjXkYTIxKcLQMKHdvz9is2UUtjj9t3lyNBLhxAF9eqNdcMNougB1Rke1-VopB9_3RWy8eClGOJkLH1vioRbo6YpC9NzF9YsxbFWtxYINq0q_Iw9tlq_R1EAVvMotHbMEmpvzLq8178ryegt5mm-WaGCNohQh-f9ahdeWmsCfbhv-6_WZe5h-c_DWCW3Q5c-QhaaKhZZ1HkzYdLz-52LepfR48VfxfXSBDgvi4uoXJfQ-qBAp2Dk6SVV18U_qq0BtUmjo1x_XcAw6JkjmmWdRaPZ5AV-Q9oGqCd9UGSx4PkOv1tPyp106yCVj5AM1LlZqvFLtm_4416j7DiXjVqjhDL6zIOD6349j_borVzc22wmAv5dOX5i6O7yqnnHzZGWfDmEEbn3QwgUVVD5rLZzz16sOxhV53b9rgQPTiDqCsQzDoBZhHGigj8AHXSJmV-nUHKH6f-d1riLHrwOSUDYJwGKOUE4J2lQXC795Bg7edCQ5KbaN39_wzai-Flib3-XqRmnNZM501v5h0FsQnG_uwfhHY_-B8T-mavNcLNLYuIIsxmUVgT5ZueCEbHwwGqRlxxOFT4DYDlIDVr48Flf-gShu11eTIn8qBnmIa25n8N988AkFlYUKd6QQxA_5nmOSYZUiR6SeJoXtyIQ6NHXleso7k8tnDvk9vn54RRUZ2TE67-ETfydDqWwPyDJ3E3ypkZNPR1TOve8oyfVRlFjKTf91Q3LfRZ5VrPMV_T7rUuj-fuePvVo4HL8eN-UBY-Xozqo5-o67e1KNweE6tOgIwJYLokmCc7Pm7l_gMs0aNTmoE4Dt-Pd4Q0jnu5a9rEdaV8AolgZcXw1vdZt4giO-wN_buqhuGH_WIzMTNlOYn-WIhhYfr1DhyQRmtaJgLNkbHqFIqxcSgT3mZZ_-MBOy58aGhv6aByNzALtfyh6K37pvQyCfgFf8Nty2GLgPrUcpKWk-Z7N3gb9Iijg-q9pL1OBf7GfEz7DT_qwkNifPd9L2nXIqThimHz7mVV2O6ESfkyUSICH2AWLHZX3HQ7OZK9b1JW2KOWB3QCA9gkbCiaxmuwRK657ZGG7DNsfj3WqExc6ymxArzJ7zSwT6oSv8E4aa9JvLVKg&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQhi1aWjgLw95PgG622a6VxvOVw5XMC1r7yF-vv8DPt4ZxjQzWkWA2ZnDaRFGGOTBpSk49CvOfpteOGvyk59mZEpdF9tA)