---
title: "envz_add(3): environment string support - Linux man page"
source: "https://linux.die.net/man/3/envz_add"
---

# envz_add(3) - Linux man page

## Name

envz_add, envz_entry, envz_get, envz_merge, envz_remove, envz_strip - environment string support

## Synopsis

```
#include <envz.h>

error_t envz_add(char **  envz  , size_t *  envz_len  ,
             const char *  name  , const char *  value  );

char *envz_entry(const char *  envz  , size_t *  envz_len  , const char *  name  );

char *envz_get(const char *  envz  , size_t *  envz_len  , const char *  name  );

error_t envz_merge(char **  envz  , size_t *  envz_len  ,
             const char *  envz2  , size_t   envz2_len  , int   override  );

void envz_remove(char **  envz  , size_t *  envz_len  , const char *  name  );

void envz_strip(char **  envz  , size_t *  envz_len  );
```

## Description

These functions are glibc-specific.

An argz vector is a pointer to a character buffer together with a length, see **[argz_add](https://linux.die.net/man/3/argz_add)** (3). An envz vector is a special argz vector, namely one where the strings have the form "name=value". Everything after the first '=' is considered to be the value. If there is no '=', the value is taken to be NULL. (While the value in case of a trailing '=' is the empty string "".)

These functions are for handling envz vectors.

**envz_add** () adds the string " *name* = *value* " (in case *value* is non-NULL) or " *name* " (in case *value* is NULL) to the envz vector ( **envz* , **envz_len* ) and updates **envz* and **envz_len* . If an entry with the same *name* existed, it is removed.

**envz_entry** () looks for *name* in the envz vector ( *envz* , *envz_len* ) and returns the entry if found, or NULL if not.

**envz_get** () looks for *name* in the envz vector ( *envz* , *envz_len* ) and returns the value if found, or NULL if not. (Note that the value can also be NULL, namely when there is an entry for *name* without '=' sign.)

**envz_merge** () adds each entry in *envz2* to **envz* , as if with **envz_add** (). If *override* is true, then values in *envz2* will supersede those with the same name in **envz* , otherwise not.

**envz_remove** () removes the entry for *name* from ( **envz* , **envz_len* ) if there was one.

**envz_strip** () removes all entries with value NULL.

## Return Value

All envz functions that do memory allocation have a return type of *error_t* , and return 0 for success, and **ENOMEM** if an allocation error occurs.

## Conforming To

These functions are a GNU extension. Handle with care.

## Example

```
#include <stdio.h>
#include <stdlib.h>
#include <envz.h>

int
main(int argc, char *argv[], char *envp[])
{
    int i, e_len = 0;
    char *str;

   for (i = 0; envp[i] != NULL; i++)
        e_len += strlen(envp[i]) + 1;

   str = envz_entry(*envp, e_len, "HOME");
    printf("%s\n", str);
    str = envz_get(*envp, e_len, "HOME");
    printf("%s\n", str);
    exit(EXIT_SUCCESS);
}
```

## See Also

**[argz_add](https://linux.die.net/man/3/argz_add)** (3)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUEeKrZMNFs9eYsvYiBAuSVqrN_Yt20bZjFSTw7L0QD5Qt6EzX6-aibx83yCuOtTPlN0iAw-joCPRAY2A9QYGeLMCAK0vyZpMUlygzmDGgYivKB44lGY22lHjIcLd2aaELqEtSP0_mQKpeXv0g6X5jYEhnHqZ5LcE1s5nRESmjFWZvPr28NOQP6pkZz0_4ZHn6WY4tvg_q_lxKnc5n5mb3AVuovDk6PIEpMTghFIqKVYq1c1VLfVcJAvKMIy_8TWEsrHzGXGsKWIvNQGG9v2UI_DD4lwBRusfOWrqpLSGqOZG61PhpnCusMfrtgfwdp3XIjSVmcykftLaPV49hkUNh4OY6_x9ptRmL7l7DZFuLNQHucCFMfPfhoMi-N-RJ2ncJD5VuM0EksTIMXENYy2TS8w9oX_vfPjCkX0Mb7jIUB7gu3_KU-DnhqEiLhsvbEZiaBQ6UKovi3L65ygygfzalCVri7TUQLgBjBB2IQv-7_6HKj-6-gurovsz1pLIKHiLUBR94zJC97aSIMITsnwZ13RjMqzZjKbgXTldk5aTpcYjdsMepn7WUA48al7bWgQbFS6Tkzu6Z_VRqE5AzqA-wmClp5p5zoVNFXqueKUcXY3HwGw4MZOh7DP2diKsMYNb9hhLI0zlSOL73-6CMBAJGDeMAdwbFSYmG64Leh2g6g4tR1BIMTQtqk1GrVH-wbeYl2OCda5IulCbGPhudgCZPw-SzrBDN2-U-EuTGI9aLIkdaq_llHD_oU4f_C9znikEgjS2rKRBSFsTckEnNCgAZQ8cx3_5cUBUnRjSZV4TQi0s-sjoxU4oTqr-WLlfwxd3u48yQ8XGpDcQDUCnlzZQpZ2GADyTBTXOZL0Ac5zGwXCwTCWyg4i7jc348jmrknyCWiHJFdJVfVJzRMG0xeVJ-pKNLB3gl-IEBEe2JNyBrqu8rfsRrYUGjHYvTmcsJBq6InpMexS8zepwXi-DEj7FFYN5net2CAwPg-Wr6DGwZKrU1sSlTzdiQDjMexRVyAIGkcixl_OqT9ZwK61a51BtfL2iAZeqvDZWrQwpZhSc6ouH8EeDRfnHWPmXDI_Jz-lezFN09oZCrFaYrCp-y5gMlzVJ9u5cG0--bIxLOhGN8-qrBfFjL4DYRd-FCEap2So3H5RVLXOpgYoVF1zBou5oUVs5vbMRw8tQWsQr0UFvfSmVhiAjBdUbYV-D8OeqFkY1xizPUaa5WPCvNp2YXCEy7fkRc2Iwrqc8vOEZ4gifW1i1C_7TjHaZimbXNaNP8z0yV1l_Tp8PSm9PGr_5eKrdH7RA3WdjQJiFRa0FPIDG7ies8MCdtcQvJlNEblqggp5jm9dvt8rWieaWlJaYxnUgL6mHcllpZitrHVWAdb7vcSG1jZATUo2gUZ__wpP0SbuKSFp5IcRqppnMAe8GJBMVZlycDWFtuCtnyuUUI-FQZlfWrnTT-oDkt3Z-gZqmXdzSCJHlvJBMNQ6F12-V-NQv7Jc_6JVDWSi96Eyv70dIwuu7GSldr3PL_aMJmgUiLl1GfoG-SVqawySkXZjoB500CqrxQVK4cwUUXpdGBCo_nJ9BOVTQos1qcp-RWeDb4VFlNK4GYID0VGPHSriRRw6jmlC74ZdoQYP-DT7OAs4eERrmJwhDeeeVYoCsPfaS2AhteWhh1YUcrYApi8HiGgbS8yCbM69YKHH5NvpH-KM1_Y3quij4ySetJT_VE3-vTx78xnrp64Ctt8w8pPcRUlGn2EeWzQkO1uaXsOIF_Zd0NeFaXjiJiuH06Op5c6NrMS_xF4_VSKUe-B6uD7s4aLPSSNXICH2Uslvcpnll0octd5jaGgeH923nf3ISkmyo0NcgoxvCbRGIdxlvB0FfgwAEAefM3dbUoNzgUh7owgH4NT5_Cb9obCvuSB02AoQ5FPzZ32snuNguUfVQ0_ZJwTQqrXF0tK90E2Lz4ROO22gwkdXRALD--w8hMQxCwChTi_dBMCkfxE3QSGWSKYp8NC-pMMl3TfmcaSaALTcVCeOrE4KZX1MF-NXSnVv5vsHQC4MtAwKgXv7w2oPl18XTSGEu9YVh3lpwHFxNQciBgoKXNqb2D9n0m78lnvt9Ctd_l_DBTzs_7LCkbF4CFZl8rd37CAgqoOaCk8K1pL11tn_d6ttsHgWGHouQaE_lVYkV6JMZNWimgk8iWNHRLf7ApzTJ7m2MUQ-xoPJEZdXDsUREi3-HevUw5BRguO3_Z7VLEtvHbyvfa7hfdPnJuZ4KCyVgtK6MhlG2Sz5lE9PoKRcsfPDBI8zbtwW5Y_B0GVHVDSqLQhHQHmYECx0IcDunzO37Paw2_J318k6XkjFgFHfCPZP3UXXHC69Z_-bdQxSN6UehQr_lJHcH4M1ZljUR49Rybb-vtt-U8nAuw8nm6Hsty9Q511_l9fHgpNtA8PuaCTsuarpQj_1YIb6fndvGXYJRIbBt1iOhffju2s_Z4eaY_QGtUL_aHiDT_VHbO9SO3WuD_qILiVy-dP-8o6ySwxhM1dYOqzDB3wZ8pfdLHLfI6CJu_SMwEGlUe0_VCybJsnmcrbgJP9Jtjw-RJAdjNO8ZVR32uR2o8lrNNqMbiwwiFeDU4HmZ01cZcuZo67Zq-goQSqOGfwgUUFcXixxFI6J8ObgzhqWy-zNM_8gwIqecuhA15ZDLncOpd1s6aHu_APa-TViMynX9BMv4SSDIoL6BtrrIKePDMYXnxIhjWPv6K6AccPF94bHpP0zQ0KLh2Nk-Isbr-GE5P3R-mwBBzMUFDWe4f4sHUvKe56bR8U8bNsm_F0sPcuovbdrPIwX0jEo6o-f01RJI2nZ7wYqeEyqMLWx5KuKTbW98nA1_gMqJSi8nT-318JuFqYg0HVHmnsTIxcJ8wmDOn2Imbd5AftDJt6Io0SDcfHPuSlb1bheA&opi=122715837)Learn moreReplayLearn more