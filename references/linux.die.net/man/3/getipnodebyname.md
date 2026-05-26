---
title: "getipnodebyname(3): network hostnames/addresses - Linux man page"
source: "https://linux.die.net/man/3/getipnodebyname"
---

# getipnodebyname(3) - Linux man page

## Name

getipnodebyname, getipnodebyaddr, freehostent - get network hostnames and addresses

## Synopsis

```
#include <sys/types.h>
#include <sys/socket.h>
#include <netdb.h>

struct hostent *getipnodebyname(const char *  name  , int   af  ,
                                int   flags  , int *  error_num  );

struct hostent *getipnodebyaddr(const void *  addr  , size_t   len  ,
                                int   af  , int *  error_num  );

void freehostent(struct hostent *  ip  );
```

## Description

These functions are deprecated (and unavailable in glibc). Use **[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3) and **[getnameinfo](https://linux.die.net/man/3/getnameinfo)** (3) instead.

The **getipnodebyname** () and **getipnodebyaddr** () functions return the names and addresses of a network host. These functions return a pointer to the following structure:

: 
  ```
  struct hostent {
      char  *h_name;
      char **h_aliases;
      int    h_addrtype;
      int    h_length;
      char **h_addr_list;
  };
  ```

These functions replace the **[gethostbyname](https://linux.die.net/man/3/gethostbyname)** (3) and **[gethostbyaddr](https://linux.die.net/man/3/gethostbyaddr)** (3) functions, which could only access the IPv4 network address family. The **getipnodebyname** () and **getipnodebyaddr** () functions can access multiple network address families.

Unlike the **gethostby** functions, these functions return pointers to dynamically allocated memory. The **freehostent** () function is used to release the dynamically allocated memory after the caller no longer needs the *hostent* structure.

**getipnodebyname() arguments**

The **getipnodebyname** () function looks up network addresses for the host specified by the *name* argument. The *af* argument specifies one of the following values:
**AF_INET**
: The *name* argument points to a dotted-quad IPv4 address or a name of an IPv4 network host.

**AF_INET6**
: The *name* argument points to a hexadecimal IPv6 address or a name of an IPv6 network host.

The *flags* argument specifies additional options. More than one option can be specified by bitwise OR-ing them together. *flags* should be set to 0 if no options are desired.
**AI_V4MAPPED**
: This flag is used with **AF_INET6** to request a query for IPv4 addresses instead of IPv6 addresses; the IPv4 addresses will be mapped to IPv6 addresses.

**AI_ALL**

This flag is used with **AI_V4MAPPED** to request a query for both IPv4 and IPv6 addresses. Any IPv4 address found will be mapped to an IPv6 address.
**AI_ADDRCONFIG**
: This flag is used with **AF_INET6** to further request that queries for IPv6 addresses should not be made unless the system has at least one IPv6 address assigned to a network interface, and that queries for IPv4 addresses should not be made unless the system has at least one IPv4 address assigned to a network interface. This flag may be used by itself or with the **AI_V4MAPPED** flag.

**AI_DEFAULT**
: This flag is equivalent to **(AI_ADDRCONFIG | AI_V4MAPPED)** .

**getipnodebyaddr() arguments**

The **getipnodebyaddr** () function looks up the name of the host whose network address is specified by the *addr* argument. The *af* argument specifies one of the following values:
**AF_INET**
: The *addr* argument points to a *struct in_addr* and *len* must be set to *sizeof(struct in_addr)* .

**AF_INET6**
: The *addr* argument points to a *struct in6_addr* and *len* must be set to *sizeof(struct in6_addr)* .

## Return Value

A NULL pointer is returned if an error occurred, and *error_num* will contain an error code from the following list:

**HOST_NOT_FOUND**
: The hostname or network address was not found.

**NO_ADDRESS**
: The domain name server recognized the network address or name, but no answer was returned. This can happen if the network host has only IPv4 addresses and a request has been made for IPv6 information only, or vice versa.

**NO_RECOVERY**
: The domain name server returned a permanent failure response.

**TRY_AGAIN**
: The domain name server returned a temporary failure response. You might have better luck next time.

A successful query returns a pointer to a *hostent* structure that contains the following fields:
*h_name*

This is the official name of this network host.
*h_aliases*
: This is an array of pointers to unofficial aliases for the same host. The array is terminated by a NULL pointer.

*h_addrtype*
: This is a copy of the *af* argument to **getipnodebyname** () or **getipnodebyaddr** (). *h_addrtype* will always be **AF_INET** if the *af* argument was **AF_INET** . *h_addrtype* will always be **AF_INET6** if the *af* argument was **AF_INET6** .

*h_length*
: This field will be set to *sizeof(struct in_addr)* if *h_addrtype* is **AF_INET** , and to *sizeof(struct in6_addr)* if *h_addrtype* is **AF_INET6** .

*h_addr_list*
: This is an array of one or more pointers to network address structures for the network host. The array is terminated by a NULL pointer.

## Conforming To

RFC 2553.

## Notes

These functions were present in glibc 2.1.91-95, but were removed again. Several UNIX-like systems support them, but all call them deprecated.

## See Also

**[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3), **[getnameinfo](https://linux.die.net/man/3/getnameinfo)** (3), **[inet_ntop](https://linux.die.net/man/3/inet_ntop)** (3), **[inet_pton](https://linux.die.net/man/3/inet_pton)** (3)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=d60ec1264d3111d08a36cf95b245e17c&acid=35131&data=lCOgPvpYRi9QA09M2vg9ZCCiGiTKmMSJ7kIp9InuDGXqcuQ0JXce71j5Rk7vVd2MUyRNZ2aadJ8X-Zdo8YnUTwSgKp0iA-KXGQr9Uj2H67ScHY7HHqeHhsNMtVzOe8Beb-5yqHDUmEL8r1laZqdyeXDdiJAT1Emcinr4dxyk6usYd5mYS_FzaUz5kqmP9-D5PiY2MfKLoExauLvYm0eJQHZq9IcIJGwYQYtv1x3amzvtrmeOZHNkxhGQ9J5rZYo8dUxjcqSI8jxtx_Rfyj6B8YlA6Qa5_QnJG56XLg9bcAS7UgQ6IZqanbnmpih1GlX9Z-67Qsdes69Hdna4K9M-OLa8xxSIziCzzeSsSvghFvPY12oG-7PlVPrsZcXE6PWVYGw5OD7-JLAl9rT28SUb39MF_Y3zXOgWnYs8_WGJQddtzasnv0DhawSSUNZMFKdjHU5W7vbnOX4JhcYvoXYZkQaBju3nCCL7LpGWkoj5wRmOkjyxwCYM5ylFM-8yRS-lGTwJKELgCRRWBTHkFhd-SC-xOMsI7zC4c3vgVfEAnL9mUaEGLh9Zb9yY5qKSdRfMFHqOrIMQtlzO1jr1QQCigp4d75dK1M5GZueSn_t6lFoMUJRzjKLkYQZu1zcoTh0Gc8ySlsUvT96MLPoZdLLAAFLb7tZl4U1k9Oxc7fTtv_fYi0-tFMggHaQJQa_fxh1fgOfI8uMDt4R4oE6dR6KFNCvSXNo0kYbIMkyuBe7TOJB7Yzr_dajgYrWDea0eQasOVhhokCtEtfT_d7p8BXab23zJmVFryJjrVvOtXf1Z2z4V-lcdULzSabpnrPN9MqSuFIiQR4BkSgeERZmfpGb0OWtctbB36cVqotJ1XCBAwXpu-M39cmsOYYRWwR2G2Ce-hSuxsbt9k7-frW9JGHrEk2rjAtwl5E1acGCyBBMf4OtvM7XALejkEd1BGIRkuBKCeuroArVypgRKHP_6ABlQiokV4oY4dJcNDJp8-ulGNM5XTt3l8gYAOcxKNSjY6Uh0On7EGq9AjXNtenRQ0Xhkgc_ZgKeb4HNZhWPblHdygHG5up8SQIIac78YehgB176SAigNXIqhpAat8ot1GcKubCjJOtLzGOot1KIkA3tPZdwO_ROAhrxB7NFkvp8o5gkOW2BJwogF4xQlM1xMeuX1zArKtcFBo9bgi2oAhVbce8uGaR4OEQutFG7s6fp13T-oVBYNzHbkHQnzllND9joEslXqAZ_U2xW29oJzzo_zDSc-wpdyh9JUtrVDYHi57iRnGfDK5B8DmDZbgPFR19-tjg9Zh3lkKGO00E6rq6pTqonI1XZDemQMfnZHge93cK07OsHBBquxCOlRZHfSu_8cx5fEUSLyg9xlW2tQI_OKmh7kVyu58OjFgPbFeEN3pgzaG-c84cQnvFL65fLLru9up9USrNr7AbWRY0crP6-EmWHhtkP9C1v6wRDOCy_7R9rTFOfGXAdS5cz_sGTC0gsZvkg_8hirQEYorSCwaPbn43SW_ilBz15t8HGIbQYlK-KWtlhUwFrgqaa8LPqSJzylt87_S6Fq8h1_9NJtVBys3MLsGjKr4c_OGBnoxljXQZEJfHmHQUqs6syMwO-LW1TSI4Ai6jrW-3KHanPV7MqAHdxrQPS1eq3l3e6ekPnBFHQlAG5cic8GpwA-4mliGfqTruLIz6I8qcxjQw-jClntwD3xbvng1B6xlPkhsU3evhkgrbe5RGxGVtv0taB5SmdnMdUm7A0Pf75lnN8xnhfx2OksoktJwSbjBX6mtGvSxb2qXh351GuzHTBLCzJX56gJqPBp3lQVWf77KSsbxCz_mEINIXoaLK1AVnJjyXPaum1LVXJplvmq2bs3aqarmNNvb-jOq-Haww6Zvndf_ddUR3nWHr2Y7QxR5P651wpC_oCXES2sG8G8uqvDbfswDwt1adxyOHzzOFBHaF1fVUcwWTOe41-x2wXaTmREfZnktJ1ZDh5xB5zQu7HsQjQCcTxOlX6swT7uotUVljxYy6Zh8kHyWYYNkSelAgbJc1-gJJvsfjwX9QoMaL2bmnpMMCAhJ8r2GUlpSUeVAlr5gLkVsxZj7eBNeRapSWbO_KfYr7j-VuYnYjEgcUL0GllI9gFwg40qMPXDRWV4Qul0C7075X4gnuuexPc7tYJRwI2BJZkfdp8cEJAVM-_smI5f15SBqal1-YkdR-QBxqdZnATvrbUAv9owMIRb4O0nrjmMoxQn10h9Ho-2kOmdhK7n2-5gHw&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.028455&tid=102&gprice=vqUeDITnDRFh_GMjmDrBho927hZTtDFOEoE_6dzBFb8&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCoeRlcHwCaq2aG9fIkPIPoYSviAiltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSLAk_Q6TwHg59Df6vDwoA55RULbOzUFUzgUC06fLAef9g3LuKA5J4VVryScy_wYBCz4eIm4Cl3KvczxQKWJmqr5w7nHNOPr8y0Gmxg0g6u_uYk32mWNfPek7Gl7UMi0cm1Syx6B3b43NAZJ_lB8UBSVDLYaHVD8yVykM6loOa3OSPcpSTfKgRLXcr67X3GxT0t7rZq9MFC-Wn-s_3VzWLh3eYIaxVQh0gFi-6E0lRIq6dab8_fgRvSfYmQxjBuJXb9ac1QRtIJLV3V7V1d8UOeedNNE8pGtpiXTxfnnpQlJV3ArMfjkKNLU5QwSaaSqOyoDNDSC9QhuqcsEl3XYsYkda9d2hfK7HeYuAtOCYAG1OqakpDN7ZndAaAGIagHk9ixAqgHlNixAqgHldixAqgHpr4bqAeW2BuoB6qbsQKoB_-esQKoB9-fsQKoB62-sQKoB7_TsQLYBwDSCC4IgGEQATIIioKAgICAgAg6D4BAgMCAgICAqIACqIOQEEi9_cE6WNDyqvrGspQD-gsCCAGADAGqDQJVU-oNEwiqnav6xrKUAxVXJEQIHSHCC4GIDgnQFQGAFwGyFxAYDCoKOTI0NjQ0NTY0NFABqhgXCTiJQWAF4NVAEgo5MjQ2NDQ1NjQ0GAE%26num%3D1%26sig%3DAOD64_22RCkxAGGgpYM6h_yK99noUhgzWw%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=d60ec1264d3111d08a36cf95b245e17c&acid=35131&data=HsR8Q3o8T2oYHqO3P2-OlCA-A-n8wzr6IbiD29OJ5cSrub_TlY2DovrQxq84FMCBHb2E5XyciNo4zTPYA5gYB-pUtnwWHiI-V7_h8TZJ5dz0I_4ZTalvJllAhs2wCwahBJCbyP0vLnHTjw-DGa-nHSgt2GoIyHqVJ9l4Ga-pumbNbkkBz3OzrrQFrv1JkEalVhLbKqONJGOcMbdpICE9HSgf6T11X4xNptVnypqCXKmfcNTfmo76EFFtylybE1OTjxbp__oEj8ChK--1XB4dS3lpXvp2LGucRpuXSKmetRbUb4fCo4JTVEwIT9DTi2dCAhk5mUavkVysNsKGN2P86WLPQ9IKYX4a78nnZ5H4z7w6QmJuotTXAxwS4Mpbs4ZJioS1R9wc8duCiGXK_GHl26yvJzChYt72hhBp9pLj9F2KKiszc9A0snOE7F1vWoPT47hS_STyE7Cc4A4ns-ifD_eFj6aLq22VwYjgNQJm8F6Dv3hx6ahX-jd6le2mAQFflKPgiZFcuzL1JFjOazwykQtG9wV435Ds0v115y1eBz5K6weZKZOE8qWROsmlGCceHhaOEthluzQqDIg5NrNBuVnbC2b_yEtWpf3epHDSePCazYXdOf3BohAozoWvIESauBjnpgzmyBgv6hVyWZdbOmvI6YBPTHCbPxbs8PDKxAwJ07F4RTGhN_c6-OrN7zApO39SgZHNO_5He1-8BsrzwdsB1wq1vxb2qcU_oqEGzawKaaQy17GRMiCkLNOzTvqnf287OaXnnde2oJ7OGcyPtxMFwpJFtFC-3h1Hu-OA1LwzCaz5TanesOPb1SACg94rllDriebQGFYu_U6lNPL7v8730CqzrjYwnRAiE_rh7YayMHGVbzNyAQiTmfpw5MlwXVHpiL1S-7OWEIqZLPiIlW_r7X4vFw9mkL6i9oq9uZ5z91JKfVVwZzrUQA-wK7i9V1ArBy14tKXbsCoAADXnq7iiDGb6BZ19jiUQoXUFIAaFPlR6c45qG5C_D40zJjt9sDnVlvKx3RshIizifzeaI1pb9iREorNZPVKGAzfP4sbSr3MwPCLc4fB4RJLlxvUaE9Q0Z4B0Fwo7arclHyI0PDDCmaKah7pWMW3a3iLRkUCYfMZ8cAEHJJ5sEqh5lTaslNWs2ZIfyAW2E-Unb2SojQJY0skvRfaKqna7Zl22VCs2MsqBjua9Yff_9xW2FkX3ptyYngz6gAAcFbPe-eggE6ayjt1S6t4hN2xO5uJki2UIiXRZ9UifmYGhoTBzty33jkyKhmOLI9EPvBbcK8Ph1fD9hvEQOUbRvM-8alGiPfQ7pV2aBvEJtKWPAvoeVjUdHbcM1gYrvSG67Ez2RZOn59o8FlOVW-ooAeBkLree7hwc_HylMlANLhbZvImmyLXriOFqXLbUKKhCArg08-GFlECrZkcwSJOjLOX9hEb5pzP0-18eHK7ahGALB0g0yVCNFMXcYTRDUC3Sy8gvCw6ZyvcgMqlz3RMp-8v6EraWVcgAAfmkHCwGH9SY271BUuis0mGevSETuTihvzIPIOkxmJGnzH-ITlbUrnwblBdQp6lQHR3fkctjC00TuZBJ58_fmeO2obMjM77JCwD7BIVe5ZOlppqncru06r6yDgTGg9ONUK9rAbd76qVCuQ2A1hsQKebfyRyCe4DkBotKrcv3xBu6j0c9JDD3Npg8vANxfrAcfK9sZd6569wEdgaDvVUQ3a4FRZGRm6s_VOKZSkjO5g&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.028455&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQe5HpxlCaqR89_PrFcU_V3xmvNkGWnnhLjGj-UwK9sQydJJlsPMjHbN8T65bKHAREGUOdZZi4pReJV9eO1nCSpK0KJIw)