---
title: pmcd_wait(1) - Linux man page
source: "https://linux.die.net/man/1/pmcd_wait"
---

# pmcd_wait(1) - Linux man page

## Name

**pmcd_wait** - wait for PMCD to accept client connections

## Synopsis

**$PCP_BINADM_DIR/pmcd_wait** [ **-h** *host* ] [ **-t** *interval* ] [ **-v** ]

## Description

**pmcd_wait** waits for the Performance Metrics Collector Daemon (PMCD) to be running and accepting client connections.

Unless directed to another host by the **-h** option, **pmcd_wait** will try to contact **[pmcd](https://linux.die.net/man/1/pmcd)** (1) on the local host.

**pmcd_wait** will timeout and abandon the attempt to connect to **pmcd** after 60 seconds. This default timeout interval may be changed using the **-t** option, where the *interval* argument follows the syntax described in **[pcpintro](https://linux.die.net/man/1/pcpintro)** (1) and in the simplest form may be an unsigned integer (the implied units in this case are seconds).

On successful connection to **pmcd** an exit status of zero is returned.

If an error or timeout occurs, then a non-zero exit status is returned as described below.

The other options are as follows:

**-v**

This option turns the verbose mode on. With the verbose mode off (which is the default), no output will be generated. With verbose mode on, error messages will be output on *stderr* .

## Pcp Environment

Environment variables with the prefix **PCP_** are used to parameterize the file and directory names used by PCP. On each installation, the file */etc/pcp.conf* contains the local values for these variables. The **$PCP_CONF** variable may be used to specify an alternative configuration file, as described in **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4).

## See Also

**[pcpintro](https://linux.die.net/man/1/pcpintro)** (1), **[pmcd](https://linux.die.net/man/1/pmcd)** (1), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4) and **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4).

## Diagnostics

Error messages will be output to *stderr* only if the verbose mode is on.

The following exit status codes are returned:

**0**

**pmcd_wait** was able to successfully connect to **pmcd** within the timeout period.

**1**

A usage error occurred, use **-v** for more details.

**2**

No connection was made in the timeout interval. This will happen if **pmcd** is running but takes too long to complete the client connection, or if **pmcd** is not running and all connection attempts in the timeout interval failed with the error ECONNREFUSED.

**3**

A U NIX error occurred, use **-v** for more details.

**4**

A PCP error occurred, use **-v** for more details.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV523iQ9jjRn_PXtpVqHr574krZDasFSV7wbti0K9KahHQsH9pFpJhOGSJpc6a7H0Rg7aWn4nTLzdzUgc0Lq1u38Ctfu7gzksKBB_k1vOaBb8cejQA9YKLJJQPgR4naoR6llFja7Dof5gTtFPdcylHsgoaLELmt0IZrlKt6hlyiZq5NDXp1CtMxOGeJlWepy-efG0vfw2EQrNHqOV5gCIrPghww7Ir_r4ACb8C8ThPyD6_7OU0xl2WWn6O1SbmUk3Z64gaBCrUEYsxX9I4CAnhQ2WiECj1547ze0zYoowCWIFQls_zSN_-gKzBqpR-JlwV7hhwh8XFx6L6gm8a6spXlREPTwBmfXFczWqCA1oWu46KLJjdesaf4iM_XvCGTsqivP7t7xmvF8ImgjAeEutknXXgYqvJ19U3GK3JZqHWaghHcPEnAsHHPIU3MKu69Wrmcusigbmu1H61gGT2_US5BPCGDrhSRMV84MuppnqvZBpMX9O6cih-Aa8S6dVkdNojnku0vNEGDdb1m-TZ8hOzmuPJwkNta_CqmHSyKZNuf9gWKxMJCPDj7SIxPTWfCBiGzmEEVAR7d-_TwH0A3AyJVYjKRJ0HIoxZ3Eb04G8U74eYH23I7mRstX_C5YPPC1oHRffnXNxt_ojqF07Gj9CxgNvtudpn2sUT9pYC4Zn5qoaOChBQ6UXsEUt8Rx3yPZNJg8FSd0Yv-bQdZHFtjQ7Qgf9hloRSea6aJGyhpeYgsVlhI9T_5CNOHTDwU4C9w-KFBOSEh16ytXCbZ7EXt0RgcCWA1Wufhn2rWhbWIckf5Y4T1Nqo2_hwKqP-gW13I3QII2xCjPTXvlY6KbAyQrTY2uYbzdtTcDHlRrhhsyje2hNA1BLWCHu_Mpb2nMYKhHjZe74pZIX6aZjV2TutUXNgvUkXFDX_wmulq72dSwPwYpGcNcpOIHphjm2P00phtU-uynuneaSd3yZGVQ5SUqa-C00KSYunEyjWh2e3M8LYo7lSj2s4gJOKKj8K8e6lY7_S-d9lOKSHQe6zoUbS9C-mXF2XC2oSLxQbAccFDgw8d_79cWU7zjcmVQwrmQFi6Itxjl7Wfd-kjr6TvrFcWdTRO0yTWIRwl-dppd1o5Ppmgdd6mv62JfmgttOlveKyThD9PgglcvnD4lMpOYVzvSBw-V6JTNwIDddoCf-xT8ABxAy0K0A6Gbpzwnt69uzrUWFYFJ4KjcbRHU_smZjY0wBICCpyeHIUgPTNcx9hC2wDxJgi_-v82xEe60o4HrvNwdCLqihBSk_YGOMN83ui7uzJdxXKgHcAKPe2t6Vqr0CqBC4CQkUUIq9movqWBrx6rs4KsgIcrsreNDNptbJlcI1LK7NMf4faj5V_hxEJVySxaGmicCFE2LyiNX6UyJtuU6VroAFktInGvgUzg0WwKWiICGWRimFR-NKyencvHbgeIl_k5lA_WurkG-7-bumz6vgqjUM1cDt8LwBroq7vEnhm1CQELrCcYdmkcjgzbZnKqb8qqaxxl15yzxvq0QoF1e6R1fd_J_BRxeAbwKiiTMaMzOT885Q3NbSEd_xdk-_PL7h3EF3GMqmgsSqWJyR5ELp_cxwcEAlGly5rvmjU8szn18sie5AejwtyZKFFmd_IDOXoZt91B5a0zEyv7MC-DLbwo8VK43MBaNLaWmzU55e8EWZsdt9RlnlKJNKT1BC-jsh9PoA34gll_vYdOY-P1x0XnFam8iij2dsGLD3uFoHp8Nmk5bXTGl4DA5jobgpEipEPmcSNeuH5EQw-X_5Qpv4srlIlrXenqiQNM4ccsyiSCK1KMDniipjVDgBYtjXHx85MA4rwYwm23g40WBjX7S5ZmwJhSOspLqKKS_cYLTQCP2l4XDD5IkaFE4-KD1Y9meZwbfMRB6FElnL7ovvx3unCXjC0jZ5nwMS48Q5V82YTtBNM1Bg-EoMCLfhuoIX5HdIKPbFq9awFO6z_S4Fgz9yoQSYOxIAnaUvnJiDagwwm9fDjyIE3AjqnxMgwy_4Uaepofs5daeLotmnV1uOKjW1e1DyO3luZos9gHw6jNA_RFtY0Sqh2-XwFW8IQcwD4llO09WiKrjAksOJeTD9hUG7A8zc7ImlmJtASnLxGvL4nADMlvBD5T1qmi0ee8jFQQlqHBdRoBRtsKGHmCPfChT0bOBaYrL5U4FI-lR_p8l2srPQWaMGOCHPmaXPeWownqE2LhUF_vjcAK1D2Tg597VS-FebDvqFy9t55sYLQMkUX9aIdqpCfPPM0Zils_6IMxTW64MudrkUo5SzPbqcGx9fGholrW4zIfrBLGfblWBJpQExeIuTXQdk0cEpo4pW6BwxhQkzgG6M5N_r6XVbXzoMZWFg2y3Y8pBjpsgvb1wytqOflet1NphTmNvhAoWRmZgdJz3aPXm7IqfwTTdJLhxHmcTFS7g_dHY9-BKDQcOaYfkXUPFZ6KyedJiUkCkev5qVK5vavRFtr3zjfvlbqTWL_kmy6n5U2NcUs&opi=122715837)Learn moreReplayLearn more