---
title: "an_bind_tohostname(3): bind to incoming address - Linux man page"
source: "https://linux.die.net/man/3/an_bind_tohostname"
---

# an_bind_tohostname(3) - Linux man page

## Name

an_bind_tohostname - bind to an incoming address

## Synopsis

**#include <antinat.h>**

**int an_bind_tohostname(ANCONN** *s* **, const char *** *hostname* **, unsigned short** *port* **);**

## Description

The ***an_bind_tohostname** (3)* function is used allow incoming connections from the specified hostname. In order to accept any incoming connection, ***[an_listen](https://linux.die.net/man/3/an_listen)** (3)* must be called on the bound socket. For proxy-based connections, only one incoming connection is allowed on any listening socket. Accepting a connection will use the primary socket for communication and will not create any other socket.

*s* is a socket previously created with ***[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)* call.

*hostname* is a hostname that a connection will be allowed from.

*port* is the port that a connection will be allowed from. The antinat server ignores this value.

## Notes

Although there is planned support for non-blocking sockets in a future release, this call should be considered a blocking call. A non-blocking socket will be silently (and temporarily) changed to a blocking one to process the connection.

## Return Value

This call returns **AN_ERROR_SUCCESS** to indicate successful completion.

## Errors

**AN_ERROR_INVALIDARG**
: The socket handle or hostname is invalid.

**AN_ERROR_NAMERESOLVE**
: Could not resolve the proxy hostname. For some types of proxy, the remote client name will also need to be locally resolved, and could also generate this error.

**AN_ERROR_NOTSUPPORTED**
: This call cannot be made on the type of socket, or cannot return socket information for this type of connection.

**AN_ERROR_ORDER**
: This call must be called without having performed any operation on the socket other than ***[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)* .

**AN_ERROR_NETWORK**
: Could not read information from the network; a network error occurred.

**AN_ERROR_PROXY**
: The proxy failed to successfully process the incoming connection.

## See Also

***[an_accept](https://linux.die.net/man/3/an_accept)** (3)* , ***[an_bind_tosockaddr](https://linux.die.net/man/3/an_bind_tosockaddr)** (3)* , ***[an_listen](https://linux.die.net/man/3/an_listen)** (3)* , ***[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)*

## Author

Malcolm Smith <[malxau@users.sourceforge.net](mailto:malxau@users.sourceforge.net)>

## Referenced By

**[an_gethostbyname](https://linux.die.net/man/3/an_gethostbyname)** (3), **[an_getsockname](https://linux.die.net/man/3/an_getsockname)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUnSUxi_w0unML_LQAjBTNNvTtsfEA54xSFqiJZngpEx4eR5Mi_ydShkMOwsOvXCUtz8ZgC4_rguAkPI6_2XiwnCaeg15n02b4ijQc-T461Su2hhdKZbs6RDnJbwwHWM-3Q_L5KH7CVfxA7NTi8EkuDPMInR9AAKvTeR_jUSGtACWCxHPMwAoY9hyUeDtv3mNMceaQLrB5F3NjAncE4SaAMvoOyEah--IGLXEvu6YGI_VKmmtDubT1TrRmW0lBbCfWH5_XhrfZigUYO3d1KQmQpv8Tyk_eIT1NddPwn8xEo5J0FanO7ipOCoC5NLkBhQN8CNjQLfXWptUmk2a1L8prXr3XUzyaoDiou4BkvTm0C9eMv81qfxLH1z7DefMt2fjrPHRuvlbKG3IzkuyGY0RdJL5hF8Kt0uBkKB2m2pAP2Of7BB1x9A_4loBnpJcFuD1r0O5kqOZRZ3XKKR9oWO3ecBUcezmZty-5xKftaksVoynviH-shdr-5MvbeuxXrJo5gUZCFgTcIVnSZuip9_eHooiOH-eUBqb7Q9alZSXi7i7RMxvXA7k2zlNHQBzk77PLen6WZ9V777bhH-mxMMzQ6thxi0XIze3hK44krfrqP9T15_cVdgVzShKxsPrQAYWqvNrrvT1GKJ1vhH9gXvvZZBh0M1W9lOKk4WMlMIJG61iJR8vwJFjS2zll8cZt9IwvuRUYCGAQAkeI0watfAxN196j2l59jxHmGRe1PkPg-xn9PZzNSfHJHBVlzoEEiNF7cH2oUlSJ856t0qSt4TxoLg2lGW1nDzGQMhEwhybrBLh9DQ_XgFvUJckrmeKhDwHjSAd7oUOxJq97_oDY-ekQ6ww-dyU39CduqKV7tA4_EYW51zNd4pOfxH3gt9C-irRIRxgBuTdHIKF-IVf5FuJBPOVUn38N9o4F_oUfWf0roop4xKxsR64j0IjNBJjhgCnqVK9YAjnRp5CMEMlMrRkEmDSxyj9fugYqd8T8heqznr2VNEGdrICsqz2FIPAPntwk4hosp55HFycJA7-QJAky1X9_twMhKWvt0HLX9jY--nE9PuDVe6WR00oEMZ0hYpvIFcCx3M43iKX51dbndw_0o5n7rLAoUeBaRy1NCWowhXUB10egXQo6CA1hx0uGUAr0gMIHiDZ3g08sP5zrVqt5N3wXIsbsNmIUhRbcU66kFxuvlvh4a4qpDztJkK5cxHTahuzctCPvZfVBjR9o5D1G1ISqCyQ-kv1OjcxlQVHQ1-jwSlF4l-zV-ZCSl60P6La3vxzJuVAPG9Xfg_DxmowzJWueQXi_fPTW38QgK4nNl3jj9uCo0XuL9qdbTFdxveoG8J6BD1KGKAs_uJV_6CZs9SxHQY0hfeuK3S3jKwwl5lIS7adgli3kBCiUgOULDKeEROQvHDxrkcx8Wb_IP1KgslreEK1z-JL61wvjE-DIGs4uJMwsAALV1beKILRrUSU98aZ62LYW8-y9AD6j_ACUt2OdXms_29W1oeIig_Kvjq3mbarjR5rNJcPa1egq7_wtC_rxUiSLvPycT95NgEdJrI1bQYBZkfzFEMBf2QQY6E1DbbxhYrC4brqfL6eJwfYzPdl3gAcmDCg2x3WljFMvAXgLfjOB8DWWwxxvVA4w0n7Sm2kF8v1x7VniQu_R4rRqCnDyRrRaKSxonsrk9NNHPmq_hawVFnJKq7pThJl1VBlradIWqmzHgepeOX4GV1FHmOtZW5q2HQ9KDRaxMSEg5tE6sGlNyVhbrbwtXxhtJZR8XgAY8KWBZlDEdaUHPLTONAAmLE_nnLf9imduYFj5JZISfE0lv2bWUudDmMoA3J_K3QviZRPUNZ75oYwrcmXOliBm7tbxtJ0RHMhu5j3-gpVvwieFR02PKdR168cQwCF9xwDcaALMrkrG-6LoN96_lviw-blm490ijsykOpZ8I9TZ-CVgucMTxUNt_m0_0rkxRPSUw3wVrZ8DAPbPe1prphkf7ZbnOqCd5Lv2GQdr8xjLpaapJ__cBzKCNouWB01HwI0-hXnN8aAv0FeiJWaYlU1sSg1Av3KT77R5s7vwcboO0ENX2ymcZWwWeX6EMnXdSQR8gyxqaPct14L3WpSUaxHynAxjDabJX8wJaYyVjbIuOlBmro9a5w4Prr8OMgdUzbMYsNZ-yIHHFxsql_UujkE_vhQQiUtcbfwGN4lxh2_RC31mjw-Krcts0giF4wzBp9HLQcVRx-Q8mbRsN9wJB9hAYjHOymRP1gDxBFgIwRJBQF9jh2lE9E7EGSE6uW2Mteh0lDeBuwU6t6Z-DoD1lo_DOR66--Ne--0WNXW8BpNq0xlEXepWJwEIL_2mmMZ5LsEl0sFTUuQhIGmJsAUEK0dbJIAnLREvgkNU55vgqm73qqOMZYhkUCc4g-D5Xl64LXBLQ12-4zgqC7yUOMM_9W3x0d8foWCuiHX6ZGyBX9Jzbdvu8PgDoMeD9d4plljIUJ6T9FCOXChCHRqFoQvXHrG1lgwKs6Z8I-A-9NP90OP-YwNqSeOdZhm6WJwh0cBMbvORIMlQ&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTbhO5Ps01wtbfn0ypw-Ju428hHR63QoO-woiQTSvuU6nErz81K_tUPXWwP9dSPY9QOmk6KlotT5K_ub-X5Ql63ZYypdw)