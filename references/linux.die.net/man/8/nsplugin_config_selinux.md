---
title: nsplugin_config_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/nsplugin_config_selinux"
---

# nsplugin_config_selinux(8) - Linux man page

## Name

nsplugin_config_selinux - Security Enhanced Linux Policy for the nsplugin_config processes

## Description

Security-Enhanced Linux secures the nsplugin_config processes via flexible mandatory access control.

The nsplugin_config processes execute with the nsplugin_config_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep nsplugin_config_t**

## Entrypoints

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-CrpS4eBei32egu3dfllWA35ldviJNyA2y_3F6V9jsewkxOabhQj-rVT6vaJ0lR9qzxcPkpdfQ4tJkTszSIVrkHbh46B0r26B8ePdMuh9y3Hdc7yE0)[![Advertisement](https://s0.2mdn.net/simgad/3186243243671837807)](https://ad.doubleclick.net/pcs/click?xai=AKAOjstEPHlXV7OjikuzZjgvaQ6OiuN02G_Zhl2oeCG8jocJI9EiAI4xE6PzQff3E3QmyjRA0TgKK-JHCJyDYjQO0HcFcaMVKUPBKsP6WoeuacA5vaRHNIEbGwplOlpj77ADtQonKV97ovehgky3WoynZKMfNrZdeOCFVR6vZtpn1FTU4Els4gxGN9lvoVI1iSczcdZR5Kpg-kYDHveGIJWnWiG8pKeS_E0-XnpolvqleRMcHWTvoEnevEjCD2l5SbwCxtx50QN4xgfucQXtBBbp4x8JNs7d0DwFjmipvveQg_vDfoFAMbM8ZzKc9cID9bZnz1oADCBDGMoaH30E48Lu34HDkTuj5yebogg80MmvJQrkPEjP4bV91DbeINNB1UYr0Gm_pMQKdqWXDz4OwPHUD7_L7yWl1rh1ztUHFHq6AXHI51QmEnacrywbdL8b_U3BGhCqb_K7XAm9DfnnKJTcbRWMeH0WdsizlfN1oK_eg5jKpcZ4qQPrEYomM-lHTt2Q2XiHnraBJV67meDwhP4TxPvYrdRKIihf8Hmi46Ck9Qh0QhUGGDpa71PgCE521ygc_OJHlu95WzLQ7znKUtYExoCGRLpl-W9ZQxXj6VbKPgh7_zWoCPvqf3xzLxolSwNJti0k1z4Ozq6Zl_AJgGrRC-MkC2g4odA-K8In6RsVZxdv_2wZDlZl4qxzyErx3TlrqzxiiHllA9HpA93MDbG6NVDBJmNw0y5dqruxAz-p5zRq5QvfhaGMmtLNCRgvUldQWXcJZmGTNU2bfOFXcsbkmHrTbHa9yaPPyEyArG8MuV2XN1GwIKcGVmMy4xar4KBtzk_5EMryvJbIKjoDY_HgqtzRBnVy14jQiLZp11d-XJ2QD_joFJGf1Sphj-pmBWZV-UAVhznRvQNpsOgyw8vykWmtzsq3YajPmhDcnlS2CVWboeCWIHOyOt9nRCSkF2e-rjyRxB0-7xMzbxZ8VgjOwhKHZGMBg4on8VaOtdi-pc1St3lLvYf10LsmCr_pnDqxmTrVWxyTFMgYHu2hy1SiccpJxMVhCiq3LCJ5T-6W_xDgrGq5egIQvo4ARke37fuFzP5QgM2BPmZGVtzQgl40Xj-Dgr1hcTztDwSEwc56Jv-ZiCbaE8X9ifxvEWYnWUElnDYCyo4oAbTOHKBJkEbFFQjm51MF4yVlM9eUozImxN8IkBKt9l0Qxbr_sJnXrOU68mE7JvRQ0coFJsWecZ84Y9DL8pY8hxN3X4s3hy11_Hoxfn8cH3LZTYW50CG_pDpCv0v36QAexhVsKkDTPEBZw__Cg5oF4b-zqFVaFpfsCXKFHPBLcT6MOk90gXQpi01p2e8e_JRf0aG0pPw45pTdE38g1AtxWH0c5t7rh57lPSlPSglFdI5vmN4NrTwnmCnvGXPUb8V066pzZqSgPPCiLi65dlTFu4vJLTnp7Eu5K-G_Sk4pqnsTJJ_-y6Jq9U1WYAIySvKTD3OvNKCrmhDjUvvwEBS652pgHaTxlzsWy8vAbykwwVxYtbOgZ6256Uy_LedN8FwwHOTpO5CztmglTI1J0bJoYSWfkYoCNe_b-49h-bYhQIDk3vvjzBeuxQofrZkdknU8eZOeMBJDWh5rzK5asAV2Wlem5JM5cFokFnh24pA9ypC67fyGkDWwiBwRVcxL0B5hYHaRaWYvBxPeubpni3baO5IxsgC_u-Es3lCT_cM&sai=AMfl-YTdpV9jmJDlaVCbQ8aroBIVUf8rY7AHySEUFZZ-bfm46V7fsSUSiQP_SNa-xIEjSihypDPNUJVmUALo9AVobVCzgy4fYd6k75oOYHhBByjADz31KHVhY9_7ik0c2j6-7ND4AJ-OGoWCiqGxisM6zt_eIYxEzXp1nTLkzO8pv2fETz1D5Cs7-Y7EFb72jUQAUsWPIIjs050nFGUm-jbzOeWssOYE-Uh_3y4098gNJMpLO-zM_dT3eqbRfTFazoFTY2E54GEx-sSAhei36IQzr1CiqmpmhGi5ySw5bGLHPjflOs-RsfvQYDjLD9lrPFq_FIUrj7xvkrQ2fA4gCBwDE3wpGkbP2ynxdVJ66P9YM1vTLKPBrglw-k9CbOxivi6FUj5x31kj7yaVIWSCawgyqab0Qu65ahkRD8PZUb3PtP8oICDYuivmcqYZAzBC1381SbPGbBkHDioBejgO1inYVfKp6cgs5UVOF_tmkbtxgMdeOIsL_4ql0EgQ5qwKwt4JbAEyWCDUY5IZrNxf-mgtkp_nrARy8qsVKCU2R63zYoImu7Ht31tSDLUnZf8OT1XqIXewoZDZgmmmdcbT-K1pUEP3N6b4o3Gfg_72FPVE3rg92FGJ1gWrhqIF0tXbW-NeWh3NsoMJDgowp_7-RpHQE5U2X69WHolbV23Aq0LOZMM2FHR0sbuS2xmyRwEWRIiQQJF6AeP_WocjF57elWECzoxPTlUwpflm019q5EeuIkRxQPkewqRFSuDqWVeYDCs&sig=Cg0ArKJSzGpUoUuN50pq&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU1P6FTINSNdpvGSJPw348ZUGTOJPXWxevsrwEvbhzZcMFQqV7lfTscuZ4zpwO9C1mmfJHngrnZ8jT4qv7BEexM-nPZN7CRQbMnbSPmcusevsSm1irdMkmNLHRutlVVII5mR9CSKyCxbEYqWPKOlW2tiSiZlY34Vt-aOIk_RA25szBwXKfJYc4BqWXQ5L4AIvtDOSFIpVdpJosxMaf-Y-tSAwjOR1G_rTL_hTvaDa3eEZO2EGrP2ANgMapo7ahtwysarphZQMxbj45h3UXlMUNVQgX_zg9Urq4-elLk5TBv7hdsEBjvPKU53p-04VhHMYnOg_p38jkDGMmn_hEWAyzFrYIEaEN20IzS4TxnJpMgaLU9ZNKuI6fA8G8At6MsHIlEQdgiPYP14RWZsD9_IzOCWlFoDajEy6RLrYxG_fPWUlIGCJ147Gq0GdKxmqi2UFmbRimfAn6KFzX13ojFrOVaWS_q4QxV1Mqwku4fN8th2pjjSbXYCGlPJIgbB8_EGSVlrwtaf5zStaMt2kJnuO2oEVCsKuRJ9WDd74Us9nFoTBsCLZhJrubTu3Migi0euGaoeLInzwYwFA8GvUVTiZurvfwwHPmlgtEFVI72kKvdw7oGnDlTqZDpCfN_YVYvEODAJakM3QFZAD9EHyoAKQugBBMw-Y1iSI98rtBrWTt6XDT-HEN1k8VOlhXIh5aHdQx7SkER8kslOUfbBklzP23uZAr3N0_pTClUpiyoFcGt0ae7TXo3cjuaqzImtTMuSBcKMcK06LCxuwIJf85V2O4APnoLiSvJ1WlzcsnCsYF3TYTuohyg8wIMRW-_dBz3fnIpRHoNbgEWUdWFQwgQIfEh-fGExUctfQ3A2nmpHvJ3JrugTSeGwurYKlgftpInLyuOAcO-uVZDvhXA6iYym9TQY30Yqu7l-4EVnnQ0_P4c-f2JDfrqYHHDN_SolFEjitqTEwUpewX4SFudElDppFs_Sk6tG-J9-lKeJ4J2V0qTG6MgVc3xOsE_pirmnQ-2i_zCBDE_a7DxEfzFMjGX2rRX_2Qtyba4xPhIDLNR-AAqJMGbRNjPcNeVBvnEMeNEofsVfbcIxO6xEIwUJOi0ndNduhgZph5P0us8Rfu6gdDie4E1QvVZZ3uvDe4_kZ1hPZxGlF8cj4ijXzuJFncooXGfiNXd_JxcctFMaVr2hADPGec5YBSzxYk59Td64O_r56AwoNvxj2rEWYf0dmP7b8qw-C3bu2B_iwzb-rUCYkbA3O45w8UOGB6qk5xwah67iMXhTzmO2Nf2YBB81tuzBxpZk6uRO2qY3RYJYnTlhhfmlyfv7Wm07HUQxCeesUBksHuiW3RQ2uoNiujgZvAeRgWMubllezjJvhBn_I9UYP-wQL-iblht3prRIhDUo4UKY3hlTOvCHMGqOcLpfBXqbOTohlMfBVMyUNx1ienNt_vJDLdV8b67JxiBTnAJfCmRBq2X0hzItuWl-Mh7bjXrpNHQiYoYE8qQY9T2kcoSgTjwZqakXCVm9l1S6C3u0IsRc6MXfG0cRtG7wNAmY_AypGZJ7qCukYXwp7Y-O7i9EBeqizF83Oks87OAl5EMR4TxBEnm31w5ax6UIDILOWd3E62UtX9HhjpsmTaTFNJnaWx_PEScENvjtcUc8ysOezA1aVnTQhxzfqKpYWOQNuFarmPjwnnUYkU5SxYuD_f5-O8bg0s89A4sGKV2M3-wHKNXmBMZl38ar9qEgPwP5Sm5frHNt-HWp2FsXbxfLj_vi4hJfA8Q7Nsu6-gGBQwK-b8DtqrzYBwr0QEYdEQ8a1oGK0oOCqEN_aNDCFdFb4-v0JvLg2qf1wYe8Ivr6CY1X6RANoEymLJ25I4gdLm6GDMwg_XUTdHgaZC62n84BKAZPDZhdWPEr5TQ8LoCG89LrzqfOfp4g7Tnz88uR_BADkZitUEM-3DCIqDH34QHUMIi7y_cNXVKbamieobiaAQxDzfF6h_r3quHRw6huDg7S85aKZoEkq3q-iO1kxhe-S2bnT8CYqQaGqeITj_WWr1qL5lUrk2rxFUOwi824ZhjLZgL9R2xikkcZSbOLJ7L9J2CKFsSbLUyYyYbXJ1fTatWhDDC_yJW5SDwYIjQyiMsDfhkSANcqktOZc8RbYR37srFEpI9SB1-1tNCw4CGei7O8U9vaEYlzbqbyuftxYXqYoZqoN8lQ2PSs43VS6IxC3I2kBxGZrmHiUL44tXDNvteejPFF_2lBr8TJts8vScJNubl65z-c_q3zgzqkfL41eqs7CHPcdvtKZS9zMHH02rsAejfNkiRKnQo4jf2Lvk1QesrF7aQEiBw1ZFzAZfcTeEYy0pk-RJmWEu4B4AlNeXO-35s-3TMSxCvqes)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQyNHfFPYJrjmPzOo7Bcox0n9RKlnNtpCrT8itMBbn9GRSRCwhOp0mE-TbB3m9tXfWOIqn_3vUmcRZvjCXulY3rPI4Low)

The nsplugin_config_t SELinux type can be entered via the "nsplugin_config_exec_t" file type. The default entrypoint paths for the nsplugin_config_t domain are the following:"

/usr/ **lib** (64)?/nspluginwrapper/plugin-config

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux nsplugin_config policy is very flexible allowing users to setup their nsplugin_config processes in as secure a method as possible.

The following process types are defined for nsplugin_config:

**nsplugin_config_t**

Note: **semanage permissive -a nsplugin_config_t**

can be used to make the process type nsplugin_config_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux nsplugin_config policy is very flexible allowing users to setup their nsplugin_config processes in as secure a method as possible.

The following file types are defined for nsplugin_config:

**nsplugin_config_exec_t**

- Set files with the nsplugin_config_exec_t type, if you want to transition an executable to the nsplugin_config_t domain.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type nsplugin_config_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**initrc_tmp_t**

**mnt_t**

/mnt(/[^/]*)

/mnt(/[^/]*)?

/rhev(/[^/]*)?

/media(/[^/]*)

/media(/[^/]*)?

/etc/rhgb(/.*)?

/media/.hal-.*

/net

/afs

/misc

/rhev

**mozilla_home_t**

/home/[^/]*/.java(/.*)?

/home/[^/]*/.galeon(/.*)?

/home/[^/]*/.mozilla(/.*)?

/home/[^/]*/.phoenix(/.*)?

/home/[^/]*/.netscape(/.*)?

/home/[^/]*/.thunderbird(/.*)?

**nfs_t**

**nsplugin_home_t**

/home/[^/]*/.adobe(/.*)?

/home/[^/]*/.macromedia(/.*)?

/home/[^/]*/.gcjwebplugin(/.*)?

/home/[^/]*/.icedteaplugin(/.*)?

**nsplugin_rw_t**

/usr/ **lib** (64)?/mozilla/plugins-wrapped(/.*)?

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

**user_fonts_cache_t**

/home/[^/]*/.fonts/auto(/.*)?

/home/[^/]*/.fontconfig(/.*)?

/home/[^/]*/.fonts.cache-.*

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **nsplugin_config** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[nsplugin_selinux](https://linux.die.net/man/8/nsplugin_selinux)** (8), **[nsplugin_selinux](https://linux.die.net/man/8/nsplugin_selinux)** (8)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVDvwiVCrtVVgtMSS7ltcNe-60cbl7BIPMiqSbjQBwyA7fLzt3V35SYHe0D7kPyPiZ1P_vpddIicvr5QV_0fBJ_36Ucwo8AC8PBE7xJbWf4hKM2EW4ZDlAo6fBsFaZDRgCGATt5F3KatlOQQQut9uQxEptma80SgO5d9axfIc6rQ8VOrt-6yb4NQeJ4xCuBB8K286zjlFJn6CqlMMsGL9tgymo0ihpmFnpwONrdWdmjwVAkyfGIWoATniI6ux1x5l-Efnn-SrGnFV91tD1QCnZKHZBIHNWNZ3XhNc0Vl1gcGbUk9PF_olTBQ79ojNx2_amc-HRJhiQugekKdGFdNYR-aiRtJ3CKxZab75eGFRoFBA8e_yvw4p68gKdY6TlUk3EBC5qzo0ZsSt0zNQJUfPv3u2LW9Qb1SwsqnbJi_zSUDF07XmpNkPIe_gpNjXV0UPxzsNUb4pnzirnm6Ek7-Z64bjWjqxHarZA9P7LYrZSUv8ykrysxuytE8GwfYAcjlWVZHIHgHS-MFjKNENtVw9CNPz036B6xd8jRuuQ7x6L3rM3F2fp66AcHOZiVnD6MCvflUbd9ChIO80_6-TkDAU1cMj9H-VHVDp5arLOoouIKBexffy2HPWYRtHrsUpOaIuuqz5m7jWxVn5J-hc-208o_P7MveXgfLwC9KR0ZGhRuXHokDNeajg72DZt_cohtrUHK1ywe45DZTzsWnv5mxFDSMC6JmBBwDl0C6sGRZB8cPoA7HYvWBKB85PvSjmdhkAUX9u9b06biWhYaTIUSS5JeCHF322hw5BNBgeAfoleTTbU9S8j-XKPWoJHIetoLVfqMqHIDJf9jta0AcA8W-ngxTkzFusRECzj00-D6_HadrYjqr5xggA3tYncQp31mrI0A7uQFE_bNuZ_AwB4TblHjUqi--P4DsWIuoP6HgP1enm84k5KIgMfRVblaUbrQFmTuJp_WQBl56jjiWfEjllBcwNZYvOInV55Aokq65K9ABYceaQ2bqOp53C56mOgBHQOSaufE6_UVrTTK4yX3UuxjlOYlK6ldvbNKHTRt42tpFYZM0fxSyjbeGIH1uewVFmDcpI-DiK9ffrL_WVBN3OBUQdIY3YC0eE8VXMmpc79ufKos918Ep6wzhHekpNBHwLdke-Q-BpqEcOyGt2omgn7nY6c_gdVVub1K-MlqVIzUMlvWXdUp5oLI3-CmAFkOcnBx-yLzbjQMkvk2sDy1rF8EqNI-M8-5olFzAN3yJF_s3haaEeGjRzxUhnsG5GyOAfjOPKfvXLfZO7MycdLDHand0Ic4WvU3BnZrdwRATdE007_niMN9WgApTe3kTcTWM0quz6udiUUuLk8gvH2z3r0hrnRazE18WQlZud4QxPBC35n3T5Ymy6ujZhu1utMfhE2N-426rL3szpcTPT_JXP8nIvIlrdTggf_5PKnJvXEUiml8DUeVqdQwQVL074STA9V5fCoMAVl0HSxTU5fcW-n4wLfZWsekRGYos-DHHEiqyoWRsLSagLufc79GixZtxUu1_AVkHq0IJ2TsZMnHOI8odjY2tjPGPFNfyf1_AP4lQDAaGnSYjAKexCwwjiqD2oio6cGm65tGl5ZEaXlMz55EmCCe7BBKpRnGuvQ72YdjUTuknty9fUyTrw6fiU5iUsI9S6x1paOUBZWz0x0ei02lJO3VW3Dal6XoDzbjRuCI9u3fKs0qIQmwWBOjJJ7Ic0KfufGpjz1_2hHbkoiSidCujEbqLIJE8WFEerhchoKnj1-NuqMfq9hwDmfss2talgj0dYy_2w4E07sCeu_eNZO746gnQO8DWozLtPjqjypmqu1oF73-yIbTHmrJzmZExxMD_zaR4Of6SIdpEIOMFIkY87beHrKSLE9-I0A6BBbKaMCMEMsFg_0xP60V0kp3o1b9KEyXG34boT7vl8sfVQoPBSkAFdGBkAxQcwFi0KRuRrbE8zSW5YD7194YjtEj9SfD9CCznXQ-unCCml571jmGcS3ww053hdg0B8mX4U7tzv0EGMqZr6XBPxo00nW1V81jPXmwmC_EVslJs9Djj_UJKs2bfWGpMClKLuQZeMBxQppbr71wMRwq-DDoH9LZwtct1lkRGBgSYoiLN8-0EK48FhjV_neukYWI73dmAxdCHHTEHfbLGKoWoDJyLTZrBhk7TNSk2koao6NVzPOiMlGfEk1Etvc7xUJf48pNTGG0lbFWkZ4_C2C3y2-wFPLlSbidjlnnZB3kMWvKTdLiq0Vkc8DKEroXojxsRdG_YH9-BJyCZlxuxFJDgb01oJXY1V5j-9nTd8RfDMSjsvWYoFmCvb-7HbYGospFV3SHGQ6qdJb3Wkv7frj_i4wjIXYMdhUF4fcLY-Cvlg3y2Th8Tr-YganQeCLzMb_A_E6i_WMC38jZVZn4wj3QkI-nmbAsCMSxYe0aTTGbojLinaoirskhogKkX9GItmvqgUoMnxTRacEDYxP5k2jZ7erwdkOulmfMkknV&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaReM1aEKgfFwYCIRNaxZe0-gTELOzVlp02jHvl_kWAkeWSYnaozsKQNZY7qONyDnKbphQaVpeVx16DgFzzy6TKFFNKwVA)