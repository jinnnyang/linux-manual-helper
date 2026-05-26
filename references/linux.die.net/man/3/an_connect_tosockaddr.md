---
title: an_connect_tosockaddr(3) - Linux man page
source: "https://linux.die.net/man/3/an_connect_tosockaddr"
---

# an_connect_tosockaddr(3) - Linux man page

## Name

an_connect_tosockaddr - connect to an outgoing address

## Synopsis

**#include <antinat.h>**

**int an_connect_tosockaddr(ANCONN** *s* **, struct sockaddr *** *address* **, int** *length* **);**

## Description

The ***an_connect_tosockaddr** (3)* function is used to connect to the specified address at the specified port. ***[an_connect_tohostname](https://linux.die.net/man/3/an_connect_tohostname)** (3)* should be used in preference to this function, because it allows name resolution to be deferred to the proxy where possible.

*s* is a socket previously created with ***[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)* call.

*address* is a filled out sockaddr structure, containing an address family, address, and port that a connection should be made to. This can also be a typecast sockaddr_in6 structure, if Antinat has been compiled with IPv6 support.

*length* is the length of the sockaddr structure, as determined by sizeof.

## Notes

Although there is planned support for non-blocking sockets in a future release, this call should be considered a blocking call. A non-blocking socket will be silently (and temporarily) changed to a blocking one to process the connection.

## Return Value

This call returns **AN_ERROR_SUCCESS** to indicate successful completion.

## Errors

**AN_ERROR_AUTH**
: The proxy would not accept the authentication credentials that were supplied to it.

**AN_ERROR_INVALIDARG**
: The socket handle or sockaddr structure is invalid; or structures of this length are not supported by the library.

**AN_ERROR_NAMERESOLVE**
: Could not resolve proxy hostname.

**AN_ERROR_NOTSUPPORTED**
: This call cannot be made on the type of socket, such as the authentication scheme required is not supported by this type of proxy, or the address type is not supported by this type of proxy.

**AN_ERROR_ORDER**
: This call must be called without a currently open connection, binding, listening, or accepting call.

**AN_ERROR_NETWORK**
: Could not read information from the network; a network error occurred.

**AN_ERROR_PROXY**
: The proxy failed to successfully process the connection.

## See Also

***[an_close](https://linux.die.net/man/3/an_close)** (3)* , ***[an_connect_tohostname](https://linux.die.net/man/3/an_connect_tohostname)** (3) **[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)*

## Author

Malcolm Smith <[malxau@users.sourceforge.net](mailto:malxau@users.sourceforge.net)>

## Referenced By

**[an_gethostbyname](https://linux.die.net/man/3/an_gethostbyname)** (3), **[an_getpeername](https://linux.die.net/man/3/an_getpeername)** (3), **[an_getsockname](https://linux.die.net/man/3/an_getsockname)** (3), **[an_recv](https://linux.die.net/man/3/an_recv)** (3), **[an_send](https://linux.die.net/man/3/an_send)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUI-ZsfZfWnHpFyvgJJFVZnvQU4ufIqe-1pzkGEj_iZ0L2yRSLRLmTzf7KOXs1vfDfsbkqsXdpEOrV4Lc9QAV5ZKdMdBZ7LrZkr8adXxIyj9GTOM_wuZ_HGbua1IRlQiR21C46jR1fJCa7WsSEq3-EBXyEfQf5EbACGGwbvKzSJz48GQcLMKvRko7If70se87saIc5wbfgD4v_XyvoNi-2PrugmqG1vBBm8fbq7GfGoy4Iy6pXGZj6Nr6HhpT_YjuvsLeyaAn5opWINqG_-D6lssiuScDbd8KfNndLHqqzDRL9PZUhJtjXidQdOVpVBFTPZlXOmDsmd8_lgDk2ScpPn3nDYyJsskgoZD3gwm9MbcJ9jyZCHeh1upZT0PAr97PxngSQfv5Alackox98vRdmbg3V92cmkgSn49xmfx90f11n-prXzcxagBEd1yES19_kcdqnQhq_xhxDCRQQKxGKi3Ghmj3fbp2RLZA-rP3bcxC0d31HYdSIbylE4yzlLjMKfZzJmjy5SSy1s8D9kavxUX6ATAWtLdr-VaTgv7vFZwJMCI_mE0uqhFWcwLk1VHTIpKkMw3ArEshu6kWBnfnPSjgguQk3GD_1tFJvmJsP7Qg8J-syvswrtfxhI9j_xizhr6bPKzt3iU89OHEqqfSocvv_LX00U4jVj8BDvpmhfZ1IPHOpzQ-jX6jBoO5vnFoZl86S82tjm10FWUotOxL8zyJ3KiDXmOtBUGmv9I4aDaF_W485-QhUiJaAmcIaR-eQYGVDG47vIfZIGC7kKBxnla-OQYZK7VxDwcLZcodcUj01iOWTEWEDVGpgDpooenWq4iXv6v1wGfyIXxm1QKImSFW6q5_w59-PjQNXLiCMGlaeXQuIm-Db1OrmEtnEPa4HOg6GGLR7CM81WfOIqUzX-29oP33D-MejcnPYajjAH2DwFxmPIn7fVpw-bb_tl7WzVlm7uMJZx74m8MrA8WsvegLsqN-ygipH3wJ5kU2O3jY68e0m3kgWx-zRm34SH-oBu5KSfGnECVngSaRyxsSRIWfM8narPZKhLM1Z05VEm9EQDd-L9q0d75TFUNe1i_eyhez1WkrSqyO0YPRN47tOJVT0vE2Uf2s62kHerlBGH6VVMRpkMJObOtgRAueGgp1HyzTcH0bkPg79EkL6llluKVZ8R3EMO-oPHRZacAE0MSopYKrI28JiMEoKbjJUWq9XXpAtbcvsp4m8GZw1uEhJv_4I8rZZ491SwlWT1zY1ypdEsjGJRi4QdYw_2gkuHSc4lfPYwY1xau4PhZ3XwXlh-IliYqcS5UfdlWcIkVgytjm7jmUYD3viENZ6nANhnfUvmTkO2yC8GOUApYbg5ERoDiyjwCp798cTE-To_rwTaGMW83_w-_ZX9vGm14ZAfHTFwWr4gS0MssraZashwOv33DUCrc3dyHvdBOBl4Om6pQriKAIWVeLIIQaWCjcmnojNS3pawelb_aiT0cdJbg3WTewm3PAutumgwPclNZkAHtN-UbQ0E2DiIS_WGzpPkbietWujkXtwSqjuW19csBI1xOvhjBjK70pcXzLOgq-L7Xs5sE9rb8e1IBluEKYpLtmmsVMYR0_fnaJG8BRtXMAwzZ1Roha2fkfk6Kg2IKSJfRALiGIkxZm58GhUp92xDtup3UD7H9x2UmLDUbDNpmSXEzmt2kWXUFCOKz09cpOd1YM8Olk2bcGhNzVURMIOj6WVOsYiCW7tixOkVQjkUYlQ3lgpstr3GdOEuHNgiAhzYHa1WPd-ZzW8cYnMxg7hK203B5LrvJc0CnM98AhZAgY6JLywLwSfcjgtCjfV9f2cRkSpak5dj-YXKj8b3BL_QS-Vit3HkRKY7lC7tp19tKPAun_Mlg-RX7dNVz82jnQjUu1xpU3SR-z3gopp4d2IDfw7iWcxgKoljwCATgmgYSguVHZryski6rTX_TyTf7Em1DPPRNNjZ9q77H1o9pvImSIArJ_NXLRR5nuX5PSmXh51pq61iOyEL0Jo_oHgeZFY_8of0yOixq6HP402ZX-SlThsqufZf6qRpOJf2i8HUi4_jbHV7_o6OXPT9j195Wazrd0Fx_7xsn7TYaEpfA_r2CM6_s8N6LkH94KCo_Nbr1mqmpA0Y_eg2onChzbjYhvQs-0lItBQt94Wk6PFpfnp3FfyfJVD-KeE5SZLd4K1typ_HiZyMtBbkpC2Vj26do_MT283OT-Cdf6BKbDco7pAy-M9X-Ir7lKMpEc0Q_1PcWI2sLEwH4tf6PD-P-aQbAJBDXuvfuscqFRB8WEdbAYqye5UwXRyHg42YoSdi6lcFNZ9tNqnDSNkGF6jd2VnDk-hQZ5kiFEkGrlV3APUj9cvLTcE-hVmEC4ZiE1wF1ujBwZ2PPIV6cvbjm23MhG1rRgJQ38twGonA3xJ26Vue8Juo1Zmqa_RoTdo1icw8yCiHsmlC03YO5zANZ_qOpyf50Aybl5v1mjunHBJ3ZUNsR8g65nvZgWpdPwQPMg1oAybGnPMz1s3kNGeV_ItyID_RmW2yRCa_H6uTNNM&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSNXskvc3LA0bVUi8HBEnLDWKg3PYwx_XIe0UzNq6T8ag8TNa9hcrbtqimM2uI3oqG4gWdvrU2HllLkt5TkdhcrTywzLA)