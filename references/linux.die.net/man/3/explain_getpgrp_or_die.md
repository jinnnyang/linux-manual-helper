---
title: explain_getpgrp_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_getpgrp_or_die"
---

# explain_getpgrp_or_die(3) - Linux man page

## Name

explain_getpgrp_or_die - get process group and report errors

## Synopsis

#include <libexplain/getpgrp.h>  
pid_t explain_getpgrp_or_die(pid_t pid);  
pid_t explain_getpgrp_on_error(pid_t pid);

## Description

The **explain_getpgrp_or_die** function is used to call the **[getpgrp](https://linux.die.net/man/2/getpgrp)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_getpgrp](https://linux.die.net/man/3/explain_getpgrp)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_getpgrp_on_error** function is used to call the **[getpgrp](https://linux.die.net/man/2/getpgrp)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_getpgrp](https://linux.die.net/man/3/explain_getpgrp)** (3) function, but still returns to the caller.

*pid*

The pid, exactly as to be passed to the **[getpgrp](https://linux.die.net/man/2/getpgrp)** (2) system call.

**API Inconsistencies**

**Note:** the **[getpgrp](https://linux.die.net/man/2/getpgrp)** (2) function has two implementations. The POSIX.1 version has no arguments, while the BSD version has one argument. For simplicity of implementation, the argument list seen here includes the *pid* argument.

The POSIX.1 getpgid() semanatics can be obtained by calling **getpgrp** (0) on BSD systems, and this is the API for libexplain, even on systems that do not use the BSD API.

## Return Value

The **explain_getpgrp_or_die** function only returns on success, see **[getpgrp](https://linux.die.net/man/2/getpgrp)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_getpgrp_on_error** function always returns the value return by the wrapped **[getpgrp](https://linux.die.net/man/2/getpgrp)** (2) system call.

## Example

The **explain_getpgrp_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  pid_t result = explain_getpgrp_or_die(pid);
  ```

## See Also

**[getpgrp](https://linux.die.net/man/2/getpgrp)** (2)

: get process group

**[explain_getpgrp](https://linux.die.net/man/3/explain_getpgrp)** (3)
: explain **[getpgrp](https://linux.die.net/man/2/getpgrp)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2011 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVfhjO1EYmVt4nnkGqVfCqNN8eogf88QH6rZuTRdRsJfIu4zevxBf0ZZPLjuRkFJA0FG9LRTQpky2tncsi-c0MKHK1WrkFaymcy_K6AB2zWyBh5YG-UACJNURjETKZL8Vh516EjpATspdMJWN2J1QgNwEbZ6yasHWn3-SQkHpcq8iMV1cfgpBdtC2Iq8krefIkiDXdHXDNkIK1-brYM8WC_TLfpRi2wqNCd9HuoU4qBObaNltZxVI2O1PG49bJ_mTQwDMp1vNwvvZFBJztr-5VJtp76gY0ECijvcxi9NQGpbsrhIYuufrBXIiU4rGxFPGwbhlTJ5GNz6FjVtk4WYRb80GplX27zC9Zr3b0dJ6_G1QkvN1v2fgFdOPFeIRqncTu5dvXr_pNBuxzOrnsZXVf0wNAUXRLKfusYVtBl7zL0XHiPRZd3abzIt8_ObRL41F6QBk-xjSu9VlfskSjgbfslIBsGcI1CjqypH6qBpBvY2wsAFfG0rHn61BrMfLNgnQJPPPz7pZYhUl1EcXCNSceq2CmSAkenUADYh5EJJNRmZc2l0ZsvSMrYGAhAMXZ1LAI0D-kEjqr8jlca_1ETfQmZAdcgkSNm02bGhqVRuQApaiuMGEdYdeVk4V0TXtlRHd0-7Zg5ke2WLI96iAA0lEZ4RiHNeD32qxyNyxnD038itY9kSMlEueKFdpDWzouQuWF9nXAAUV4Aa5S9VCTqyHdwus4IxbOXiOAPCq4EfUs2AgUA27NQ_u5DaXPsKMg6ABXpwoX55dWPRHE5NkGBQwxLbUISjQVvVApfwqA0757ArXeeV7RZ5ykR2qOp1bsx1a8V8e5-BbjBaz0p547XlK4U-FFbYnrlstTjoFVqHa1hq1L8gWZbxLE7M_v0uyrjdICfCS20ywPb2Mc3Ul7zjIcg-34eRDx0ZZczvS7KvhFuLa2mXeDCpkK3oCwrMfxzyZ2OlG5SQmCW4YxWuN_5UXWHSCnpFOPI7h1JZthn2FfC-Kf3-_ir9hFYHpcEIE7YHboOI5xEo-X54HJ7qLtrQ1S8teX5LnKfv5OYYnhqQq_uy6vs6Vguy_-XzDMYjzqoYIplOZbybjaV96npv-YzOP9qvfOKHLpDlV1No1PDX26dphWfuPSlCtY3hoTpOLcNGOYi8XH_lLhd3wqNOBPk0FSbXR4ZgO4_LJn-cleSMnFVZcyH7BlDQ3VR4GxTrVeY-LP7Afk123ttXfyEFWHzmlyPkyLBMOxPuFISnkFtEYyv79okQjLS2Zg1J3nMm6qGTr5m38lGl6hT_UJiBtwDPnEb5A5k2ch_xnDdaMPgSWMxIjSlJIDXzfpInHn-lc-oKScOGC4WrggNxUUI1rZ6p16jI94X5TCIk3PiehaOi5n72lw82qm-EAY7duWseB-mIW4ZeI8Tnr0vxjSbfjN6EwPBoklb7VsDS21xOtpBHezsGbLG6fI4GYL5pEu07GRfIBXB2V7_sHhwi7K4EoxbAx70KmQCBXm2IpydsnmWL9Aw4VIILQnw_lSrtLB6880qlgMyj2lRbfMGfjyKy7P8O7rv9_Tzen6TKamssoxqAKaWWEfgm7QwtJCMRbEq-17xcDPHF5hbyzP0SD3tGaX42FSoFknQqBeAAG_X9SxdE1atACdomOaEbJmvu733B5CY8bVoQgdNji66SSrJHvN17PAN2IdQe0LACiduNKKEODR8oP1-izPEwwcYILyQXa9rsgkO8wklm5q4p154ma8Lyzjz-NtwyLNTAdGDM4d5ulfRL3HTKoL3Rqeau49kZUBTzYaUIbRifd1VOT6yFq3qUX7XL2DQMGP_D10_HCBLgl6yFL6HFGGxFnuQbvjVOoIlVFoc7muBd11W8pqsEex2A7Uo8ZZVuqGJbUJz-1SdT9INtnEHHb8jQwT-v7CVkHu_Vy1ahIfTN4P95L5LxjsyWbM6VWg85mpZbCXD082kslttV8x-4-BTmDCNtKG-dbCuJiAEbnmpb0h9oTeCLIdi24hT6d4ADgnX_BPQPxUEEMZk8qQZdUQG09mhmjAC2N2psKyKB_q_baLRDnFk7E1skijEGSvKPqCQ3kWdHEc4BtQVVEstwEvZys668iBBB5MDeefGnOF-aMZ1LGz8UTUgnVrghO8o5h3uRNBRQR98i-DU4-_zSpAcorG5Po7sWJMjEra8K7aaHRyxqDHMdFLNCYT_WG5fB2ry583pphIgVOtREkRm7uj80F7-J-F9bH47938yRg5uE-w5BZrDDehfho5-ux58-rfJVmzmpGjQywYyX9ij6tlS68jLXz6_Gx_Yhnw13ABJfZn5DzkmH9gkpoevDlsA7mV92KpGbSNuts8k0y5KaEmSf0R5HYOt4G_sb7EETEC1_LUqQvq4Mq7E6UF-dBPY3w6aOPaWtxG9eF-ZnY6MMxTyj6oJXcih6Us4CxzkSdL2cBgq_hny-t6S1nSw0AcIp02CO6TxPWtCeNbfJ7DbeH7uHRClr3XObIu-YXxIJ8VIUGmzNw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRMwFjclqTDqJZaMWeaWxmEoQKLL9oSxnQY84nYjWLyZTTCgnJ7UE9_eX8QEIUsa0kQsJebid6zuZhx9ZEeq3_jGShKYQ)