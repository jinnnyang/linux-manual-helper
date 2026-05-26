---
title: pmdabonding(1) - Linux man page
source: "https://linux.die.net/man/1/pmdabonding"
---

# pmdabonding(1) - Linux man page

## Name

pmdabonding - Linux bonded interface performance metrics domain agent (PMDA)

## Description

**pmdabonding** is a Performance Metrics Domain Agent ( PMDA ) which exports metric values from bonded network interfaces in the Linux kernel.

## Installation

If you want access to the names and values for the bonding performance metrics, do the following as root:

```
# cd $PCP_PMDAS_DIR/bonding
# ./Install
```

If you want to undo the installation, do the following as root:

```
# cd $PCP_PMDAS_DIR/bonding
# ./Remove
```

**pmdabonding** is launched by **[pmcd](https://linux.die.net/man/1/pmcd)** (1) and should never be executed directly. The Install and Remove scripts notify **[pmcd](https://linux.die.net/man/1/pmcd)** (1) when the agent is installed or removed.

## Files

$PCP_PMDAS_DIR/bonding/Install

: installation script for the **pmdabonding** agent

$PCP_PMDAS_DIR/bonding/Remove
: undo installation script for the **pmdabonding** agent

$PCP_LOG_DIR/pmcd/bonding.log
: default log file for error messages from **pmdabonding**

## See Also

**[pmcd](https://linux.die.net/man/1/pmcd)** (1) and **[ifenslave](https://linux.die.net/man/8/ifenslave)** (8).

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX3P4frjRXW7Vw7qIXMrjN_SKsr97JsAHJclDIhjaofksloHvjyALcEYdl7kLVIBTuTw2ZkVQEhuwFd-aOKJMR3XL9SKgwtr8JcL438vBakS7uRsi-MnLBlYfTRVE2T4FsHQUlxemD6jC6-aDX4Fvm8sUG9eSwqFLGSivyzYuG0X82nHgq0FLEc4pi92qrlt0i0szVA34BP6icAC1VQXrCUahi0ZVSNdvGXVbLYDLFnsD_oylclsgMZODS_xZ4htX1AeL7Oe4Viwu3SqG-YCYegHIr9m06pI233JqRId5L_GDougBE_m6at__mfhLC23HNrGk6KOdaU1JtBCYbXNRpvR3blJC4ZLCmmONYE8LPREEBEdt-KGHytU1Bx1PMrSnhdyJIU7yvqQDYZ6Mt4TOh5SCmMUO5aa1DbyFBGt8GcwOZyRuSQU8fcj-hxMI_KmjfpFZCgocBqH5rPZswVHBVLCxnhlzbSdONdFA2LRF3dXTVJJs-rNzO7ZUB_B4nNr50pqqQRlyQjxjrWktfgVJNxyAqESjP0ji-zI9X2LY73GJRg9y3su3YmhPrXZ_YMDPaNms4Djj42tCEh1VMfXozanGoumv2ewe31oWLpvVOf7M3yDKvWo5KSAYmcCSthizVnfQY8uTdVtnVKwUON0E9pJ1ipInyxxIjjmfGaMYyGeqOEpTWtL8FWi_pxED-LJYavA9CimhfU0KDQPOKzZlY4yIinmAMrE2zrEAhd2AEMopnNjT-UU7d87dHTkkBgjVDwVtWVk1AXYMR7efWqFtsxSH4tT8JFocKVLcT-tZmTr820fR2eqzz2hboaioOzCLSJv5gB8UhoUjzZaevbzJmAl7b5w9FzyeX_c25duYZCV382syNsM5qVLy3rP_Icb-olDS9-CDkkww_OpdcjNC52OBcNRpe_DP68FKJWW_UKAG4QHPbRC7zg8iLNg7jAA0EbsSPWF3oVa9Oc9ngCIGZR6WAp3w_8NjyPML6a1BtE8pXk4CykBlrdRwSH094CTz9YBFrggB6cwFP4X9htgePYiThJT5wLI3ghVJk0XQiVwvTuQK0lb_HJ5rWmsP2KwEig5nm0ZMiVHLZRoggULnTteIO11GjNPFE8v9C67DE5vitJ5sths5tD2_dQ78Hh5orQGzTkITj34rVZxMwFChGI2Hu1qjck4end8BU70gN4Q7LK_LZwNz8Ybulzo0TQ7oIszXmZu8ajLcgVSHfeZjbjnBa4z83TRvpabTdqFhGmPYj_6q97OobmDpo-IPqKvqLi9qkUGHJOXERDAPsWPxgk002lecVeM9MNcM1TT6snYBWJYVGgYzMcYAEk02S6YDc9gEBo3PolU-dNULKaQl6w6jI2mqNqblsh-nGQ92hklVbYpVrdtPSiq-WYJWcjLckYtRHDPsfeokaryhDQOvMyEM8bVYoxHkTbGXt8ItuclPYcXFU1vLkt8-5zJ-YahSEVZGRrGFn9g8rBY-OkrlArUSYZvFteTyM4Z3u3vVC2QBFtYcT1R9Kuh9XNINZwGftUpA9mfgSye9nTDH-69R7eQp5qeJUINJq84KbR80pH9d9b8KUAXY33GnaWTG3-tdkknbHX0M7QfjSrOk-z52rAO7Cww1M7mKe9MWZhcgpuvxPoB84b8A4yxPFUvSV7AmMpD9zm43khN6t4a1MSGrlamxyP3Xi0LbKmpKNSBCfsA77URS1bnl9AnmnvjlCY8khJA4mCd9hnSE04TzVmTvQwFTPmvnE3z2lx1bgXNHtC1aIe_qFmrelQyBIAAFp_fhfHKT_ePM6T26tdXDKTj5nEqgSzbz3m9bNdzSH1PUFr7HR-uS4weEvn2zOTUziu_OBtnpbOaqtqivg1fmTzjU_p25hIh1ph9lfvSQC1o2M5pRIjeay4NMWReMw51s0UH9JZdtL27uvwDeQD1QBn8lvCQ6PLLkVOG6UsR4ShrWme3kvESODkdVEa2bsdeiZgbiA0EFVnC_trXWAk-Bd13XX5wUNn2OnvVT9nEZY6Rs0hsHgL7-BEBrNmUfIwKlHh1vQcAbCKhEV-K4cpGWOLzi17n5CP3Wzay1CEMwI2BRCduhhETvEPntKZGIGwPJ_7s2xymoU0_oXmVhljEfgCr_4E4HZmdHcq-5FW0Zy_UBCFUzBsqB9E--fjg3R8ys6YYqpzx-ZX_y6r1hlblFWRQx4a-fN0K4bHfJ9MfNj_YEI1_Xr2NUxJMgQqSy2O8EzzlsshraUcGYpYmB5jDLmDGF3FWenJPDOwuSXwyHzqdEHj0bPNFvKbs3GaATdRXSumkFVsl7yTiVzKownI5GISm9vRisAld2GMCgSKZGFfFfX-n7UmK48ikFG1Rc-DD_fqXWN7CW3VvosUeEWbo7iJoret0dkygdSHMvq4RI1_Z17Fz02ydrh-iRPGfXfhslxYlRsi-qpIfD9AcxAMjKIbmnfXoLKYrfnFqzJItrcu1sJ1RracATrA_-aYnBHJH7qgdlHj3wy7WPRDNCLIIcAQhUM&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQBUjCarlhIUH5xh9D2yzINRoT97efyUdBHb6xyck1VZgNy-BWRDRBDFSIxusNGsh8EAwOtEwqNxjtJjZBPZvmr_s15uA)