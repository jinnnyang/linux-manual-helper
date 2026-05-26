---
title: an_connect_tohostname(3) - Linux man page
source: "https://linux.die.net/man/3/an_connect_tohostname"
---

# an_connect_tohostname(3) - Linux man page

## Name

an_connect_tohostname - connect to an outgoing address

## Synopsis

**#include <antinat.h>**

**int an_connect_tohostname(ANCONN** *s* **, const char *** *hostname* **, unsigned short** *port* **);**

## Description

The ***an_connect_tohostname** (3)* function is used to connect to the specified hostname at the specified port. This call should be used in preference to ***[an_connect_tosockaddr](https://linux.die.net/man/3/an_connect_tosockaddr)** (3)* because it allows name resolution to be deferred to the proxy where possible.

*s* is a socket previously created with ***[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)* call.

*hostname* is a hostname that a connection will be initiated to.

*port* is the port that a connection will be initiated to. This can be specified in host byte-order.

## Notes

Although there is planned support for non-blocking sockets in a future release, this call should be considered a blocking call. A non-blocking socket will be silently (and temporarily) changed to a blocking one to process the connection.

## Return Value

This call returns **AN_ERROR_SUCCESS** to indicate successful completion.

## Errors

**AN_ERROR_AUTH**
: The proxy would not accept the authentication credentials that were supplied to it.

**AN_ERROR_INVALIDARG**
: The socket handle or hostname is invalid.

**AN_ERROR_NAMERESOLVE**
: Could not resolve proxy hostname; for some types of proxy, the remote host also needs to be locally resolved, which could also generate this error.

**AN_ERROR_NOMEM**
: Could not allocate memory to translate hostname into address where the client will connect directly.

**AN_ERROR_NOTSUPPORTED**
: This call cannot be made on the type of socket, or cannot return socket information for this type of connection.

**AN_ERROR_ORDER**
: This call must be called without having performed any operation on the socket other than ***[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)* .

**AN_ERROR_NETWORK**
: Could not read information from the network; a network error occurred.

**AN_ERROR_PROXY**
: The proxy failed to successfully process the connection.

## See Also

***[an_close](https://linux.die.net/man/3/an_close)** (3)* , ***[an_connect_tosockaddr](https://linux.die.net/man/3/an_connect_tosockaddr)** (3) **[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)*

## Author

Malcolm Smith <[malxau@users.sourceforge.net](mailto:malxau@users.sourceforge.net)>

## Referenced By

**[an_gethostbyname](https://linux.die.net/man/3/an_gethostbyname)** (3), **[an_getpeername](https://linux.die.net/man/3/an_getpeername)** (3), **[an_getsockname](https://linux.die.net/man/3/an_getsockname)** (3), **[an_recv](https://linux.die.net/man/3/an_recv)** (3), **[an_send](https://linux.die.net/man/3/an_send)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUzkmYzhs0zUNuvOwknXoTHRsK933ddJVo9V7ZacW-jf7vzOM-1hEK0gN2xiU-v6S_Lc8vQsZPzABwJq5Q413HzuNTFFWkZ8e0uO9oaa0mTRAGMhMKOpz2J6GESHG5sXyrO76R_vMgOI1TCgWHJ2H0lR7n1CwF5nxEM78CXFIkdKKR6NFSMyUKcvmA1D29BXj9vmxGei5WIbupxjpdk4TSnYplqqyc2Tb8IJepZfi8PZBQgHh7tf0VTgS0asLpGXYo7e_E4MsK3yO5Zxt5CcyqGJfMD_dMmK4tGhHdVHcHELOEX-dMkeT_CIUxselrbcec0Cjn1u1F8PR9nOXhgZsuiLeUHlHDjwTNzcum-UJAHjuGFS6gog7ujQfXjxyXpXPJXIg-Zoztn6ElQGj5m62xHyc9EAdm0flLmnowHTQvyVEDxmknoB_ECRrromjRfPSfWxfMSyDjlqGtMQm5KZk7q0og_m0Y4MlEJVGXE4Eh_dRvmgwZq0JVEtgAdM7ElJBTkW_zLPx0GXIugWcXsKtE0baUbsOul9j120sbj-q-DK9Ez8YvqyrML1vyHgKGKre7ZtrJ3cHmxxzJTlQE7jgHAwFz9cf7aoxlqLaCI-Z1UWNkxGTL6oZ2S82rjQXoVYwptou1kf4O2a1ucSYaqL-UxHsyC4MA4-BbyzB8PYxKIJWMesU20WgWRzZ0mWPizyMLq3n6U2EeztcylL1dN_azrzoANsVfSHW5cuf1_KQWybvE2OvvWL9UH6AruK4IsvClX6T1UN_swHEdpitXskJzyftniyVzQKvqs8o1B0VUMjaYDjlWWM4SDMmUm4ZhFSiw0TPheeTso3pCEKtc1JgdYPvll3sF4yF3osNQRpV-3bgAdyqXAOAUqR4lhgGXOuAa4wZWr47DasB6Azn3AleASuOw7QlbmvEB_ltOm2vp-508GeKoA9EZ8PsyGWee3J7reoBQlvQa3qC8f1rZJmBp0eoTER2BkeZeumVobFIF2NIMjFuYKEUbAovFVYPhZ5AdFn9IlaKjdFhHDe9rtuQox5hDsFsHKbt0vldgoNtd-HKLEA9w_q3kGgC_6kJ_fQMzyim0CXrikBoGC1r0odIHUGHbdi_63BnAaErwzgYA9jzsA7ml-AkshCac1u-VstshqmN6o_20d8pE0CO3OsiCEul8jS74Skzh8joDqPMbUYZ7T0lq9DMZQbAXh7OL6ZOPswp0TLH_j10zPx7Uqy5OVzVin7lWRQca3Qg40zn9W645oO-HdtZlkmC9JbsEar19jVlzArAA_4NwzYv9tZ6HJAMKG1WDRIULpwnJqJPkHfH9I3X2YD0l-lyzi8_SGFcmtkTC_5KgqTAJDgNId5_XUB8IobEyKovgUu0igFDwQq-4o_elnk23__cz_N1aaPKVRtF-G-FR39tqBHNuiu-8E4D67waznGPLkb8R0hv1nyC46xbJjRGJeMU4WlQ2XkpHiNzRHKmihQTcx7Qrby_iye8kmbjq3fYXYIF3ewmI7z2y9qw2_AmNtNy9uab06T8C2AXgGomLj8k1EbzxND0RJNcUkxICYDX6WxWF0YepVgon9FIcJqtX4LG4WJQCSOAcRlD07rWtgoczW96J6CCn8wYEVfZdBN0k6bnbJmDFKlIpX3pQeU3R4cMps9zyZeAKohjjzqaNpRorvm6YXyBYPKXaY5yBalF8rfjSsSawNG7Cp9mPXTu_2X5Qssk0yq3-PMnduyfIOzfeHm01ZJM4WQlQHutFEL1ALfhKUPuUeGwQjTFZxgPkOTcG_laLIZXJMxZUEjVZMtUuBwT8O_VnHOzZEWTfDp_3Y3SJNYgXaH_5pZi9-skZ72kcCUPFrSJVBXQSRvfjsq-FODsp9Pro8I-EuPUrDfIKL1zf8n_f4oXOEjI-ZediUZ1edJHos5ptKON63b854WFYrdIpqBh5JOuRHbHZJMiiGkXqt_7NuySG1uwBLtMFTmjrZA9TWVUss0J2kl3MnDz-oUT847Ajo619Pr4hBuMQmOlIM3q25gF64RwbwaO8mfFWYuMejmAEYoybDV4d7lOyzUTg855RzvfiHtkJY923NY31oC3d2uvpvj1-ZQ2N2Mf9tzBtg15AeS6OMfbGhvb9NgkMqWh93p-CDgTKJCi6X-4cEOkYU7apYt3a7dr6kdEhiThljThNw7T3ogJoK_CAHMXf5FQWQ530otG05xBa2iuwHGVaM2KmvEVrcUV4qMHrcY9i49H-WAzX1L_BpoGx0hqoAThspBPK8RjDnjr28Oc27llimP4adLEVY2jJn9d1O0BLGifBNYR-04dilpZADNuHLv_tfuJBojvca1IAHPpZEHuXXTiBRWfKnLccVZ3tBPQD_HF64k2ODVM_SaDQGQjiTl6FbJkJd2qlmpzrY45tH3TWGNSWPifQXxfIC0tXelUv6-JKPDr8oD3z-1Gu_SM4DJ8AKTe0MohvR8-ZYcot6t6OnOReV8BTjKH2-RGzDBK9CQ-A3aLHEqzbybp2cByCFqKyqjmhBq7wMQxI9raGHJ8UFPa9bmomm-uY&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSB92UkdH93saRUdXhtUfapNnjwQha4YoQdM8zKYBV-qAWPJRqyB-0y7Jp_EMOY2qtwRn1kMCw-uxOwQ89MDcZdLp87MQ)