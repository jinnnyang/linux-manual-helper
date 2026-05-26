---
title: sslswamp(1) - Linux man page
source: "https://linux.die.net/man/1/sslswamp"
---

# sslswamp(1) - Linux man page

## Name

swamp - SSL/TLS load-tester based on OpenSSL

## Synopsis

**swamp** -connect <address> [options]

## Description

**swamp** is a utility that can be used to test and/or benchmark SSL/TLS servers. It is quite configurable and allows for various different characteristics of the server's behaviour to be tested.

## Options

**-connect** address

: 
  Configures the address to which **swamp** should connect for outgoing connections, using the syntax defined by the *libnal* API . For connecting to TCP/IP addresses, the syntax is illustrated below (you may use an explicit IP address or a host name);
  
  ```
  # swamp -connect IP:192.168.0.1:443
  # swamp -connect IP:www.localnet:443
  ```
  
  To connect to an SSL/TLS server on a unix domain socket, the syntax is;
  
  ```
  # swamp -connect UNIX:/path/to/some/socket
  ```

**-h** , **-help** , **-?**
: Any of these flags will cause **swamp** to display a brief usage summary to the console and exit cleanly. Any other flags are ignored.

## Bugs

This man page is utterly incomplete.

## See Also

**[nal_address_new](https://linux.die.net/man/2/nal_address_new)** (2)

: Information on the *libnal* network abstraction library used by swamp. This provides some information about the syntax used for **-connect** .

**[distcache](https://linux.die.net/man/8/distcache)** (8)
: Overview of the distcache architecture, of which swamp is a component.

[http://www.distcache.org/](http://www.distcache.org/)
: Distcache home page.

## Author

Swamp was designed and implemented by Geoff Thorpe. Steve Robb has contributed numerous tweaks and fixes along the way too. To consolidate resources and provide an improved framework for ongoing development, the swamp utility was made a component of the distcache project in 2003 (swamp happens to be the ideal tool for testing distcache's most common usage - secure web servers).

Home Page: [http://www.distcache.org](http://www.distcache.org/)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXp-VfLyKVVI4RZJzwG6e4wBtymgv7JBcEmxSfZgNeMSD_Fjvs1wuu9a59e_sDsc-_p8vcat51UD7FT5_cHT5lTsW4pB3e-lE_1AvCf2fYp5Pennz3ZfN4qk0rPZVx3RFqRtHOgiISJN8_Nuri4ztc_EKXvD2yRfsOGvZeBQu6PNyGRl-wbWSJMRMD_tFurqAbDSkJfJkslGdqC8UYh_wo_OqEKnQj2K2W3Nk5JSGFmv66JfXMl9hDk7D7TdGGx1u0L7MHwn4UpTAeA-IbCvrXw8ib2bWqt-xXz6yYeNXOiHMip-DnoWx4ldCDGlf55wZwZX7Th6FlBYZXWNcvX6VywUvIJkisnk3RhlDGQOEOe2EN2P0T2jkBy0nlKnd613nDETVPT230QsadR4tja0L01477ecqbOfyHKexf0r4BROJ0KnhOBSSwhD0cGDIqqHFmqEa1KQSxLYVMl8QgghKZO14WItlYQ-owlcWBaoSO2uv2C6DWUSfQ9wgndE654gP7ogrQCHul25GDBK5WMRG6Ay6LfaOkaXykTYQPgGhYtsl37I-6zCGeQPPGYCtAy8Tm60e5QXJxE-ny5HLltuEZ8gNlxrKeRZdqMxW5_bLOZIYz_WZlycCqiUC4Dk2-tJ6ntCfHJobm5w1JktRZ-aEqbODsXNEDJAduRneXOx0y3dchWKqH5cdGnuUcaIWVMfV-YXOUKJ3C-Nsv9NBV18ohU5ldT0qiuELfy5mpYUFNkuCRmdoHVWCqAICbrp3Lwox-_RjTc8wt2et5wIfbVRa5Xazan6ipEA3y2-Ne2dEJosgzt904vC4rZopFF_32ET7v-daCosZk7_wcyl-1c5mg0v4UISX4xNbD6hwY8HvWffYgnuqllqGgZkfkXU3ebUlS7BOr_vnUFrjuFpS-Iw_ni9NdTjlg1TWWrhb-VlofDjrMzo52ldAS_VwuU9fisc0lWZDXj0qyN00LulC-dA1ck7uD8MfyJVJBPiRKOZsrty8MPHOxIVZBUCv-YsZZxvIQ3rj69RVCsUe_OPiZUzja978zh9P107VAULIc9Jrif0NsK2I9YYkc6psBU0v-ZZmvs7nD-V8NSQ8ua9A9F7j_y5f3sft8gnCRu1Vu_FjXCP8Fyl5WvN7xhmYwknbDbath1sPO9lzrnl0_juWf6GptCDUxZCF9b9DKrjndFJNEtGk9txVcnK97PxDYE8rt5YdUde45E2cMB9DRBwD1JQkvr3vVUanZJbeHHSHrkBBn_o1-oghdKBVJOvXo1eGdmJBTNG3jrtV36_xzbPP31eXnuePkd9tUCmy3S8_kZKA6K4ILRF2GaZQpPR3VxukuJ8Dy-VSU0KyEPTQtgssRopADifhHeSUJBWooSusgTqMtDNp0ag02djBd3q1VL5ioKMT5FbqnDQHhiN-L7FmO6jo1ZsD3hogqB33gs3_gIxj5DW5GGL0qpu2taqx15aAk5RTrkdSVE9HaWiOuvLn_0njNV78ERjtwZypHS4oTTxbr0S9pbw1JSvnSajUnS0mL-eOVw-lQ0z2Hz0OLepKZckLLz2zJEwMCIUcUfOU0cOxvWK2j_Ejl1UnsmIdikXwoTELz2JyEZkVRNamrWOXlPPWmoRBOlGfNzP1HbZuoRp4JA1F8YutlEHL3Pyk8MZwKL976-vp_-DmHzl8qk-XnVQ_ANNj-bm1_dJ4VZA6aMoLCRrw_jHk_9Gf_buWfShlA9DaQ1Yjizw8aypSDajLyE3B5tC_4LoFSrP1YEBL-o9RE1_gclQ4q15oXTYjEUP8-tyYRMwQexDelg1BTlMoC3G74Clsa0D7G0IwnzJIJXQCU69_j9R0JkV8fBnDdTE9hWz6E6nHcjvgQc4BNWLfefcg8fdVcT3jphcwUB4bDtj3aKC_4RTgKODAUfmidMgzq2daHtUwjav7xMZrsLStX2PAVUl23bZTsCrwko8TV_RBGxN1xqu1nYo3HTELoeHXoOpR0GGl3oPxoxDunBgOmOQyg4m87Pxqbsiukowm7qQGSTLSiVq7U70Mi6ejBNgBdDkcU1nbxy5Nfg-TTFf8-z1xK9lBkDI-91a5BuMrjsEFBSv6UNbxc-bfbOdfBGJ0Hu15Rpe93jAwFmVQXWYHxIpQvNOp2luHf3rjxk3trkbhisMDKedfHpxP3c26e1Npbv0ITO_dZei4bnZ0QgQ7ACo9gQ95urTdQUfVmRy5lG9FYEgyioUS1c9ppbFtMiQTEe7749Mb9Pfs1JKSbH4suqlx5H4V9cZrCz4MzIwNfYBTzvGVdXKshsFOOQaQzXFlhoub00QOVyPW2I0_thkOtsZahYXAszaGIF3CGgaQyPGzNDfU0J84Jf5YeICjD5eSoXTj0_TrPY6yRS08fHkjka971m7EG9x9EQQ1ZtHmYDeFkO3Lccvd1lqWHlS6lvc2gQ1ggeDKHDMgGwrGcGgZqREIGpvR7EALjJmtkFmL0V_nTJG1Y8qPOR96WAwTgFIvPRexI&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQw_Lx58E6QDshKR6U_5ZV-t-XXuDkO_M912oMVOdQhmttaqSYl_fnKfVwdklW0HHhwPhCSaFL4OrX63zasVSedZwrPVA)