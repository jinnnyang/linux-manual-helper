---
title: "an_bind_tosockaddr(3): bind to incoming address - Linux man page"
source: "https://linux.die.net/man/3/an_bind_tosockaddr"
---

# an_bind_tosockaddr(3) - Linux man page

## Name

an_bind_tosockaddr - bind to an incoming address

## Synopsis

**#include <antinat.h>**

**int an_bind_tosockaddr(ANCONN** *s* **, struct sockaddr *** *address* **, int** *length* **);**

## Description

The ***an_bind_tosockaddr** (3)* function is used allow incoming connections from the specified address. In order to accept any incoming connection, ***[an_listen](https://linux.die.net/man/3/an_listen)** (3)* must be called on the bound socket. For proxy-based connections, only one incoming connection is allowed on any listening socket. Accepting a connection will use the primary socket for communication and will not create any other socket.

*s* is a socket previously created with ***[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)* call.

*address* is a filled out sockaddr structure, containing an address family, address, and port that an incoming connection should be allowed from.

*length* is the length of the sockaddr structure, as determined by sizeof.

## Notes

Although there is planned support for non-blocking sockets in a future release, this call should be considered a blocking call. A non-blocking socket will be silently (and temporarily) changed to a blocking one to process the connection.

## Return Value

This call returns **AN_ERROR_SUCCESS** to indicate successful completion.

## Errors

**AN_ERROR_AUTH**
: The proxy would not accept the authentication credentials that were supplied to it.

**AN_ERROR_INVALIDARG**
: The socket handle is invalid, or the address structure doesn't point to anything.

**AN_ERROR_NAMERESOLVE**
: Could not resolve the proxy hostname into an address.

**AN_ERROR_NOTSUPPORTED**
: This call cannot be made on the type of socket, or cannot return socket information for this type of connection.

**AN_ERROR_ORDER**
: This call must be called without having performed any operation on the socket other than ***[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)* .

**AN_ERROR_NETWORK**
: Could not read information from the network; a network error occurred.

**AN_ERROR_PROXY**
: The proxy failed to successfully process the incoming connection.

## See Also

***[an_accept](https://linux.die.net/man/3/an_accept)** (3)* , ***[an_bind_tohostname](https://linux.die.net/man/3/an_bind_tohostname)** (3)* , ***[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)*

## Author

Malcolm Smith <[malxau@users.sourceforge.net](mailto:malxau@users.sourceforge.net)>

## Referenced By

**[an_gethostbyname](https://linux.die.net/man/3/an_gethostbyname)** (3), **[an_getsockname](https://linux.die.net/man/3/an_getsockname)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWg0xF7Adfdgy0rmr8N6Z79CdVdF0_5Y2Sru1moH0Ev4iq8SgmnIZ4KNpehIZDYdX_t2shSkf5owauYEbm_03v_ZxWPUJiZPIdBhKUO2UfCw6p31tb1ZC0UTqDICFUKNWqKy9nYxd8xE0V8qAK4vLNQ-cYXu2XP48oSCap7bSdXWfD8mKDodQbb4nJ9NrKym6odA0K9GW2AdwPDKKEQa3yvm9m5AxFDK9V0WrP9LMaHdBPWxUtrtTAr7B7Ctg-wg1Az7xLzhi2u-j1ipS6FSJSHaz2bqvE7Q4onLmVYso9ZXxMS_IlQeSpImzeY2dy9ExmG3qNFfjnn_-j7MXmWgRYui6h8_GQOvMB5XrPZFcPWmW_eH6QQ-Xjmn87lcW0Di9GKkGnpngwhadGHoyV_U_E_UavMA04nvYueBBveTjxiSgOZwgA8OiMzZvRUy1_k4YhU4lzldxoJKoaBlGobZm6DH-vqubIJ7QJ1RJqj-cnQECN4aY1ctOXJh950H6XkoZzREqBSuS1vbwh2NJDcd2LegJH8PhOVP3z59bDFSxXsdYmE9uwadhIE1P2IMrlAgIrD6OvzRyQojEWiwBEox32w7C8xfoq7mGvtPLMYr0-9zBl8RYNg9K62y4K9pOFg8D62yxfJshP7j5TSnKxJ2EJZjjzjKQqllcFY20_JqDBbC80M_QfybMrHfoVXdNLYXXYnMKgetTi1G-iG_5G9XMKHpwLsgkVnV5sBdoWC3y_GexnwaPaMCp1eG1CvfhO_gVxiUYEwEGtNlEC37RfM2dZJKsVfhrOfPfHOb1MVAccFF6gjy5XRxEAXDk3l0zFel6M6ERXI1ZOkoK5MGpE5x02IGdbDklcw6RBz9BTq06ZpLoAOh8oLS6nsThDQOimH7AJQvVoCp6E-Ih_pu8Sde4QvbQLnYMYDAY_JwcduDKDDXj_EErEEkfmLeYtcY67qUC8kLmEiFZmWXAa6gegMM97AjcPaXKChwgVcOrg1mgnbgZ-gWIoTe_Gnt6IzO6aa0kb12CY-MhmGLcv-WU0am69gegMg71yRajqDPQzPFkUTY5IH1_mAWiP6KXYmgO8XEeC0CXfqs6KIVqAL2Wuxj0y2Cj_-0fD5C19eTACfB3T3sZqt_9hOvL7IJogZFt6ukRW4joX2NLCSO0NU3CWIua9eo7lBUhxva0VfvUsgVE2f0c_B8tfdhkLFkbjtHQVy-3rLpUzTJ3s3G7J-vBn0YCyTor2TTAWQtdZqYd3jLF26P6yq9tfPCLmn0iS6VmezbNhac7KfVMUeGzZFrbf-B6_dfO_xEXLQY12l-5k_WqzkaUBJgxIyRjThNaaT0irLYPPFMdN4cyrrxU3IPCHcq1OZLj6YoY4sPCqSDaEGspm8PUGML9fJtpf5pnUbOZq6fztQsEdkQn97uvWk_zr0bWksMdab6tP1_SEMhIWHTFHWipIm3rI9H6qmxU_z033ko4aCx2sjk1ZbPy_ifO18idmnxQMiSefB3vwcaP378UiQnE3FbBe1T9siLQIk52t67jjUC5kz4Lo-mL8sWVoE4xkvpppLDRLFgRTBBk1x9A568jT_SGNMR04K32QWPz_hWEU8T9rVb6ol7svCS0TP_G8ZNXVbFYRx4-1bXERbNxANCEAGXEnO6eBh3kbczKR-SZRrwG6tcQ_IHZU4CwUNwqzmIgKhL5xOog4Sni7Vw66yOE5JIRzsfeKITuUzGsMvHM9ZeUz4tVStA0rLqIlDTWe0VOT2SQ_KlfoU9AFel2t8sbnXooDneSXzenfkoMPIK0QSABedFNPYjsQ5DY-iT85nRWXhcRfOCH-vWjQc8yATjRCQLognz4izKPwIDRnsfG0OSskseUGzuA47ZAI26Htw8kWIJo_8-ugtQ4TXW6UZolLmpcJ0f3AdGJMNP6Bh9wT-GmscjX6iCJqHofsCx-GZ4-At7Z9WN7IpCZo9EWeGTFYKyUXUQtbuLjyg7MmZ7EPjkEQkbSqKWr9eQNu5WNdgRjx2MTBMNjZ23A8nA7LoiS4go7jabwLbA6PjQS02HWvr9nBzzIXRS4RevaiNYgPThLSPxG7FIlCTdH9y4yoc1kyjY5IVIHSJNIWjUl62opozBt_nt0ui2WZTDIGjrDO0IUYO_DREd_JWQJDyEhOIVwGHnclffBtLL-zxUfJB0Cw02EroRKYf86Y1nKIB1TbR_lftrC1sn1HZ1XKa-pSRqFmKa85LgUdfAWI0oirr7MeX1Cu5JNuArjB2BYzTR7ws7m4XQPA1q9Z5_ckIeBk__5ztd98GxCHg5-rOZbKGcjN7OQLl9gPDq0qogI8buP2dBk_L8pH2lcKLt46_bpp38Jfv3TV_AhBcNcNbdTjr8g8KQEF3DzoE0Hu1f6hmPpyoVg4KqxGwfLxUKSyDoBtG2xmj-r5cPGe0PyE8_n9nEr155B7zz6Yq594-IkEkSZQmpQS2P6le0f3CL6iun_nwcv1T_U8F4f7JECoR9yh26JdN1U-byRJrqyDkFvcEqO58kU58zOioROL-lbU3mTWPw5D68m2FcHA&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSb2bfKuPOIpFUAkDu8hUNLyDN8QENu220RFIGHxzf260EObZOiSDlRxbuZefCevARCQYoWks20KDER-sikqCKYQkA0BA)