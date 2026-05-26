---
title: "config_socks(1): Enable/configure SOCKS - Linux man page"
source: "https://linux.die.net/man/1/config_socks"
---

# config_socks(1) - Linux man page

## Name

config:socks - Enable and configure SOCKS.

## Synopsis

config:socks [options]

## Description

You use the config:socks command to enable the SOCKS option and configure SOCKS parameters, including default servers, version, and port values.

## Options

The following options are supported for the config:socks command:

**status <on | off>**

Enables (on) or disables (off) the SOCKS option. (The default value is disabled.)

**version <integer>**

Specifies the SOCKS version number.

**default-servers <string>**

Specifies the IP address of the SOCKS server.

**accept <on | off>**

Specifies whether SOCKS accept is on or off.

**accept-port <integer>**

Specifies the port used by the proxy to communicate with the SOCKS server. (The default value is 1080.)

## Examples

**Example 1. Enabling the SOCKS option**

```
traffic_shell> config:socks mode on
traffic_shell>
```

**Example 2. Specifying the SOCKS server IP address**

```
traffic_shell> config:socks server-ip 209.1.1.1
traffic_shell>
```

**Example 3. Specifying the port used by the proxy to communicate with the SOCKS server**

```
traffic_shell> config:socks port 1080
traffic_shell>
```

**Example 4. Specifying the timeout duration for the proxy to wait for a SOCKS server response**

```
traffic_shell> config:socks timeout 100
traffic_shell>
```

## See Also

show:socks

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUaMnNid8j4GWuoehWV9KtQAIJKqGxCLFDIf9uDmFWYY809Z51mk1lpy3F9GLf-IgXlluL98_if-uUGpeQ25InTimwfQX3e-zYN82pEVuHJhAia-CpoMsSWBA7S3WZWIo4G9YpeXWrWPihsf6b3C8sgMGcXJNjnow-yj6OOgB-Z7VqLgrVkqls2aErneFCPs3rwadCPVbfyMTotda36SWnJfZtov8zJDZ853btZMXKLxgbXspRuYNxIvXQIMQ4fis2yIr8Jau6Wdh19rrWK-CfhTXIB1DDE2Su4bnuHyUOvyIKW7B6kh3yha6xstcI4yO1z1I6BPG93UQke4r5AmB-GGy1h3wyL8pqyjYzSgMfc_QY8TqrZ_q34O1K8wUfMu1esPRGBGhKypttx5m4yK8_lxY5CfN0ttsh50dFiVPOFczw1AXgdFzqLD8Vli2L87oQY-X3yZZ8ChOQT2bAIs8_DqdoK7Zc3ThO3_a0bB8T2zfvB5EygYeysFqn-X85-2Wjut9rzh8zvNJd0Eu1gIo9c6FYf6JnHlFwggH4dKWXojlKe3bkYMn6Ktf4wTtVVUdJ8XFMJgmoat9sNiBYXQ0sbslqd6h0vg6z2_wAAclDycC71L2fDChRjB1rk5mhVV9OOwiXRJ1_9zaTPZu0cXGOtiE07nEFwLlgvMPilRt_8qOEl2Z6V2KrDYGF-sMxAts91Tku_1NFRrEuM5d-sWdUGCpzeyKFv7YGKTkacKAJbllbNiQ7LxYGSshWmZG6ln3b3CjS1Z66lJAgPMLoY_R4wZqJkrk6ZRwJ_RaHfVc94NmFPS-8Pt-RAMquuVtwtnIBDTcHSX0HAEKRyk5KqwMeGRcczGwHjfSSD9G-9LF1kwa9-H8PGaMAOoDHYy9cc9AUl55S7l2GY7e2xOTpch7ly4pYhy46sxT1D6jRTpsad1ya2SBWlQYn6SGhu8WqJsQqMX6RhNlCCyAdLbRTKF84ClvHKwARP4ghnNM7fj3YonK_k9qYyo2DQjJ6as-ABDM1M_4TxIBURVpmqIxTlz3SCsitz6gu8UH1XOZ_X47S8NzdOOcL8qa8R_jkodqaZAXMQud47x6cpY5spdmnOUyfVUwwvIebvsrD3Frc_fWRNLYy8oN7ivFtjvhr2i9rjdLfZwyE_GaGxwzIa1NBDge8qlzxGQ2ZVmL1oExR9ymkCUyUji42BiFrfqzy9MMmnUKmtX358OxJlIv1TIde8zWPh8KyCZeOyzju2lMNpLCBjbFkM0To9wgj0OUDfBmL5W71kf5ZEuCCE5-Yd1LbstWjMm3ZhTJAEiZBiwklvasC1suYwAIyh8Xm7LfXU6obZkQWmXXs5BIFxDd6ZJsz2MunjIXLfHEHRxHh8Sf8ipCdHlUlB7yrwHNaRPkS66hbpgmWB03l-MqnqPZg0pRRywOv8bCW7M-ItZ2ewNGPH-J9PFEFfckg3bbJGwLV3tJP9jZAoXTXJ0Tf6_0ZP_Xbkn7x5x0qoKr_6J12NulUBxKpxaw6HCIXQLDeDq2pz67FKfd2u0KzQ8eZndzS26A0-pqB5tssHKknbXsHHY2PNMZNhmmEYl9OZ8CEZ8O4PmVpA8Am6mK80gkDsRdOsmXER_nYbBM7NYHou0cL5l1IzMFkN8Klh-ilC5xL80kcTfNRitNsgOUiWFx7qfxrlfgi_kuEkpc4IvT0KT_hPszwvjZpslpPLNxis1P2Jtxwcnbwd8GqZlxFpwt4qeRcIZndItbOmgKDyEtJ0VNciSsn4AK8f3pWUo1qwVvUvD4aMtfLaW5PwGMeoxpaZvaUjItVRsbCLuYM9mrTOPtnpuHvCLKSuxLUg4gI6TmH9cEWqBGGMuTG0Em7FOCTpHc9tnzB0izzE5I0PHVozbjFhXkRPw01ogqpdHTMgLr1g18KChuH8Wk72XcytytjquKIz0gsAd7CEB3oW1eTZ9EG0WWYA2b15hrfWZJ4MCnEy-tPN3iBB4Nd7MfcUk0mVOnN1v3lV4YF-1XfaojJwzqtowqqfgRZs6BmZ0JOctGX_9wglyK5Lr4jmCc4tWOv22VGEbcP0j6svI5VFYp5Sl9nt9uHAw4c2EY9qVlwlucg0Iz0EaTL2N33tf8ptocOL9MXgDDXlZEK5VpLWSJ_i2qBmDMIBWezTjIvUS-tVPqUg0EwxpHpoo-REMnqurN7-IRc02B8LGqd30E3xvKd6skRsdbiH-DvO0Ucik-ivVv-b3Jl1dsYtk0cwLOVCi8NJnozlP4erxCoC_td5O1J8lnFXH-RwlaNiGfaZBqfEi7Ta1wRhUJbb3Z6CTkF2OzR3055bW_AUQOLp6Mtfv2lhMp_h8BnkXwVAq1z9AVhVZMCuZdF_z1kf7Yn-gHdP-i0EQtAc8ycetXqjYH_sMvyqC-U0VqACK0H9Yg-HJsHBZtAIDrbej4y3ee-uN-zE1ueLki2V5c8n1UOR-vM8MOre-yPKaMZF&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRnV5ohGVdrZo-rQSeQkI0zMSZstQ0A8bpYGgK3YS83m_VOPcLvq_3Lr8ezve5QSqmbYgDawINdPwSECFLUM2clsxNggA)