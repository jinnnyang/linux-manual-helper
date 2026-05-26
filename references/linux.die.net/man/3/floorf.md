---
title: floorf(3) - Linux man page
source: "https://linux.die.net/man/3/floorf"
---

# floorf(3) - Linux man page

## Name

floor, floorf, floorl - largest integral value not greater than argument

## Synopsis

```
#include <math.h>

double floor(double   x  );
float floorf(float   x  );
long double floorl(long double   x  );
```

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**floorf** (), **floorl** ():
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-CqrphpXLNZ5kYdewBFgFeFJBfzK9TSswnFamiNHjoI4ZXvwtjG5DG9AisoL3PpyOrkTZ4kF3VP-9HlrUftrspJphL0xol0NxvkNFy8PLEmaLaq_Vc)[![Advertisement](https://s0.2mdn.net/simgad/1610342236209154600)](https://ad.doubleclick.net/pcs/click?xai=AKAOjstD7QG_VT0MdpOmYk48EHmW0CR78JjPxjH_btkPPHw-uyl44EoTV6pEfx1shAZhG_YEUexlA-qoR5MC1rZ_UO8uXx9sE_n_Sk5BI2ucirHjNpbREtd9ZoxLE4KfRcLF-nWd-z9GpR3yJZhhrFQp_BQNQYB6F2-7v94ue_K5DIc5Q8ifdEwz3zSRbaGnYa92XBA1xVLHW6R3ciYLfVbTX3El8fFeYECkDLkKnGWvaZq5ejdZD4W8Vv4UnI8n5NXi4wzzS68synhrQmDJ88KxpU__EixqPN28I4GghaJis5WOIyK47lJhfyIhNPSCDI0tzvAgtPKG60A3FIvAbaY8wnmEHU02OAzsGVjzrA5NPrM18swY82A8TxEP6LVQvGPqbXu2RGB1UZQACA9AhMQgl8ta0_TPyNsDsMzPIpYvMI40ooT-_Wi2k0aEA8p02jD6VaJGpMASepMOlkNGpIXP1yLA5jwAKw1o74lMEY9x42Xjfwu6DaWpUYnoeCuS51NAmZoU-P5Km_35Cav1zs3BpX4DtQ3dWUud5dLLvinVzT1cSrZhmgr5zJDvFyEUP8zdkfjV8FK3u65kbvR3t3DWhnkf01-ojvGgW--osecdfqNQkHOIW0imqwcrqWBgkOFLWPJgFMdiGr0dGLs5a9z7aB1AN6kzWdQo92LoRZUP-cwCYi_VDfQe8AcpnTODUQfUbh546mf3enuXvDElN0U-lhK7ON1Hwb1urnYjv5mkr86ugSjIBxK4lnIOAemd7OR6lFP3HBlMXSQfg7qkC6G_x_5VG2r0AGtcIFrOMv0RsMgOiuc56nka1uMFSxW-nnt2IxOlqTb_7tLey1RD7zVV-0EH-pvnIvRbIUVqFiFN7UnuIhhr4T4sXfwj4R61e4UiWWL66QFk9EosEQJVBiuP2bW0cEX08QzLdzZ3ToIGy7Cbdc6ALQAvR54lNmaqz5zbtP_xuoiC51pePEi6epObbkmWv4rzmakWywS1WAuK5EtOwMidZNT5ZUKEMo9LB5YU2J-3FETRcWAJyFB7ndKYW-1AFCriSyE8W76-zZAn70KwfDb7Vc7CqzUEzKp1IaCh4gcYnO8ve_k8-SJe_b7_vrllI2k_tgosSG3bwFwqX_tHsHYXHqm-konrekyBCfKxibGFHj8w01ez3L94aqdj5Cs70XerjMkPpPUyBNBXLDNvXhFQiQ0joPJd4-1jAxNN2LVfxZNmWRZb5rAVVDY4DVodbQZdK2PZALN0NQOeewsgmxAHKevAjkhUoHymNunJOtMui18mHsnXNxVyEQd0RKocNbvdbhJRZt5aIMQA_jv_dzPrfB1TzgmoNgiC_-OXl12QddVXaow214pIt9kNm1mocvCpxXI9TmirqxosApH7ce_xGi2ua9Ed5YB_Fb9ggPCZOKI9xZ3BuGPMcyzGDsX1cH2uCLAjMj8v0fuDhPujwpuXJZKUB1GHhHmZGQouwM-7mX7xcBpa4No4H0G7L019IOTXYtd2PJPQZRWyMKaj11Pe5-yYmWcCEezLCIsobGp4IT1pyEm9iyT0dPg6wpwfziWvXo5i7yWRh5bpakekknM9nEgFoePOykgS8R1nS6n6UsHKAxR1NkBvK6GCm0PcBIGfy-fSv7gD99PN454&sai=AMfl-YTywZjWwJA2Fh4fHVPUjY0TnbzkreHJSyLBrSGdugcYhxtfTZ3S9a_8A7iUo9ucTiZZwuAXdd8UL0cb5EZx7_LlEA5b5EjXgRPO1G-jVHaLOWp0ONyRoy3v1m4Qoz40tBpXyajbbJa3TUJppKhjgadqs1IgDCKsM4ZmUKanMn2XMILjdzB-ouHjrFy58V6fIo2jO5gnWR5Wbl3ZOflnMC4IwzBoimKlWspKzSlbbCL7l3eQIXNXn4QNk72NjQQjRjEiz8WLiNYTmGq1uPeKmVSWTj2OsswEp4bRJHcgZzPnLzXUrzn4ifRv9W65wZKoXlwXOcolla56i2DpwcVYyOfs0u2nQ4xeqb6aldR0D2tEYE8efbDj0ilGuyKBcrinNOcUHE6jU11BymwMqXmpLqtxsrYD6CNfGsq2V8rzWT2OcuX4Y-TIP550O8EOqJVgCEn_PVQOpbw2_KKCAiJ1vlTfb7X2_2cuz34MfGEuTq1FpybvieWq4zGKL-jEqiPO6icxcZEIcTmFhe2rH4yxdRJcYojjt2oEjq1LW8Kw4dgTOgg1Hj26vlydVMLM0Kg2P4XursJtcQ5IKo148fMvC9Z6gSf5iz8TCAaWJCDvrkaGzIL1LL4awndDKZmV_2q6KgdqRXEQ6ZYrWOT2Ks_Zodkf6PNX9xej6AjhErboBcQ1Y_I1l_onAgrEGas0thzVtLXI2PzleGjO_UKfee9A9BfuVxF5WBiRwkzfCahplZlLqG7QKjhyLoRJIAeL&sig=Cg0ArKJSzAhPmDcYp2WO&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaXRuc2xlZXAuY29t&urlfix=1&adurl=https://www.sitnsleep.com/search%3Fq%3Dbeautyrest%2520black%26rows%3D1200%26start%3D0%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23822624595)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXjg782KjntvK-478Sv9F2rON35Lgh3eKHertW0OwB1ajK2mYtq6MyjG6KW8mYFq5KJmTsuJSJ7uJ2uaxcM9BB2d_m_nJvHuFruefinEH5a1RtEe4R8jAA1ijvB5Il7hWkKdfZNJ7kGSd3j7kZgQrD2FAaam3nAz2cgPU-B2ainkAH1wH4JCnyBdVcNviBKDK0Cr7glQehKjhZGgZ8FEReQw1wxdYpNVfm_WYCEs8lWpRPSmvgUJsYkJyG4CAgZ7txKSbF1JAlMEJ84RWa5L_JjqZ71CfL2jILdUC1i6NhTfaVkBN_alyWTIi2CQR0SOPU0japVlUEUiRIlS2pgMZBaDyYZsy5hHtM30aC1sHebx4kJpN7vzkq9_XwB1HQYuurGKYJuPe2K7UVdAjt5jZaAPd6dNGx8mnvujrxQT9ypedDBR-sPCQsq2z1DMXzD-H2TXcWPXE9zsoxKpBgpU7gMZsmH3ELf4BY6G03OeF20qefA6P4kKcqkQkdsePDXrICNHhKtauAPT3yxMciictDAAleWy95fEoQHwTqC24yXG_SvRGeGf89paFV7WHH5zAyHYpqL1c9yHt_8-08YSRcbpCYZ-CZMhe-qnlWqALO9vVQu7_UrcZe5Ht6XOo_cFWbxtZ3GO1KFN_ki9Qss7fV5SG77Qtps5fUIF9OT97djFJszogdJBc98npASG0TNu0NdoVfqg6LZ9aS5NEl1AEaMjhq5nXt9Jnc6a3KtgtgKqsDuCYGt-e5qKiDtEPSllYRcVzPJeqYyl8k6kKEjWsjjiYPHxtn9WI6HsxHKlpnMkQwyBE1a6Wjyf-Vs0FGsKE2OJC1-5djkoyOa1jiUyHxm2g6RbbWsqQ3seoL9YDgWg4JPLTU-w3JTf9TnidZZPqdf5PTNK-PPupPEO6Ds7j-WDzq5jwwvpXwSaYiPrhHen6pSz-iFM9e_dLI7Z993BA27vpcD5PymOxwhghY2zank-U7mLC-weRafY6hN3mmZT9BgvR6opnh9Atxjo04FVn-76ebskAAwjg7VVXF805iSTym0WGsQVzKNnwrNqUwJl9COImORvG6lGg932Qd2p8dARonpJvx-7rYU1vmr2ySvVQ94hNtd-vyYPSjBU9QE0BpvVprITlJqTo9L5o1VOp2Ldw9n9Yq7D7v_kjlWv7b0FG_4XlPZFDk0dNUVkAQ5HPXfBmchv8z41p_wdglMVNieRgmAEe4YCAi6Oz0ZzHpO470SN7OtvzZRn9z6KTMWm_ezS1D_Rd73bfu-fZN0xGF0aL0dFXbVUx4dReVepxAPOx-9pHJMZzwh9mYU6KWPleB2YVHZUaKi1qU6VVfp8V5smxH8V-kC00FPEye0372TJ6l0RDJJKCaY16ZVLsAHOXsuVzzwHaaw1R3Xt8OzKBMunoazvaTuxEhpE6apimeJyn3GunfD0uHFrQgjLUzcaQKA-HKzI7XvNeCCWs-jj2TlykXTXGE5eq8-laas1N6p6PBLSA0-FONsV2Oo76fGRizTM0ohpQN7vrLNn6uJoVadhOvX2jUc8lCRwpBmB5mIxvyaozyvqmRxqYqXcFNu6YWJDSJRv7tX25FkTgditZ7d0bn2ts0gWZbZOGFYNsxfdCwkpWnELbVfVVoc9rQMQrtTa01i9ur_cSu_mXOlfnGwaD1ZbNaDWq4z3XJtuTsn8gymFR-3StwYYjteGO9cNa9Y6gQj6mvDTAcJQbkPiJYAUlpZ3hP28qSRfR4kep2Ugo-7w3nm3dJ3LNoWC8SqnzQIKR1DldANZ8WrbQ_SREx-_fMF2pqpPPpQQ946ojnbVoT0dUBt-jpeKF_zMUmtZBEGlOs8NSVUtEf0daGraXbtkvnnOOdE0A7m-FXxkHDQM7jCZUfXZ_QKz1OG6x8YqVJWN3W1NhrVWxsG7rQbG1oZvxUbWzEGGj78I5zXmIjHdbSKgBmHRcKdTRsuKbX_6vuldyuhOM-j65Apybt_QQNZfjFA-fruR8-SqCMULSQKsu4l8DkJul3B6Q7V8hyDVx16WQtg54ezTzrlOTfbMmo55w2OE0jAb-d74UaHqob7RQU8RgLEhhTKN3uyWOsIqMSRe_wXDv-7yxvGO5_0sxuMNgirslqhneGWTSFgwbInA2wsUMcymGk639QG4vjeV01swCA0cfT5hSbv18k11244O7b4OwJDjsovQU73o-X9VCB-R100qKdm2vARsSeyX3gGGXMnWs_7m061-COX47uUIdDd5al-9kCynGk8QLi00lFHaMBqEHKXGuluv6lPkXLneAk)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSpTW3wKaNuHe3GAyUCWGcggObH1PbHx8HpxuNnwhJ5YYCOf0fiDoKnD624SHIBuoGJajkHkbcJ8dHAVjw1mk4p-IVgiQ)

These functions return the largest integral value that is not greater than *x* .

For example, *floor(0.5)* is 0.0, and *floor(-0.5)* is -1.0.

## Return Value

These functions return the floor of *x* .

If *x* is integral, +0, -0, NaN, or an infinity, *x* itself is returned.

## Errors

No errors occur. POSIX.1-2001 documents a range error for overflows, but see NOTES.

## Conforming To

C99, POSIX.1-2001. The variant returning *double* also conforms to SVr4, 4.3BSD, C89.

## Notes

SUSv2 and POSIX.1-2001 contain text about overflow (which might set *errno* to **ERANGE** , or raise an **FE_OVERFLOW** exception). In practice, the result cannot overflow on any current machine, so this error-handling stuff is just nonsense. (More precisely, overflow can happen only when the maximum value of the exponent is smaller than the number of mantissa bits. For the IEEE-754 standard 32-bit and 64-bit floating-point numbers the maximum value of the exponent is 128 (respectively, 1024), and the number of mantissa bits is 24 (respectively, 53).)

## See Also

**[ceil](https://linux.die.net/man/3/ceil)** (3), **[lrint](https://linux.die.net/man/3/lrint)** (3), **[nearbyint](https://linux.die.net/man/3/nearbyint)** (3), **[rint](https://linux.die.net/man/3/rint)** (3), **[round](https://linux.die.net/man/3/round)** (3), **[trunc](https://linux.die.net/man/3/trunc)** (3)