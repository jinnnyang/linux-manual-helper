---
title: des_read_password(3) - Linux man page
source: "https://linux.die.net/man/3/des_read_password"
---

# des_read_password(3) - Linux man page

## Name

des_read_password, des_read_2passwords, des_read_pw_string, des_read_pw - Compatibility user interface functions

## Synopsis

```
#include <openssl/des_old.h>

int des_read_password(DES_cblock *key,const char *prompt,int verify);
int des_read_2passwords(DES_cblock *key1,DES_cblock *key2,
       const char *prompt,int verify);

int des_read_pw_string(char *buf,int length,const char *prompt,int verify);
int des_read_pw(char *buf,char *buff,int size,const char *prompt,int verify);
```

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWta10beKJ5UokatLBPHkGFbbmFrQ7ylQSe8nHIJuJd8e4AW6a4D51wRslw99WJuX_2uBQj0QDdWvd_aHwxOl2ssXA3wsM9sRCb5KSG-5N8E6rKx-jDNvNt-zei-QuifuuQ4o-ZGbseTn8BVsIvpOHWuEj1WPafwNgvbiRHJLuq2akJRkUHzJrb5vzUNYNpH5QUEnFxC8LGbyot648sdI4mA5UG4_AieUdaeY1ADNLmE2gr8SUuhgb_mjVCiJMi4yZofnVG6a_DjYcr8dB5ESA3GCGf-o4lDPgz7BUGjLObmbknvig8uCxZ2QGNY4k6bEk6OUkEZ9Pv0688DhjQN1mu8HJ7dk2VSsFNt8vrgp_RwBh3RKttO0a0qIYUV0L8Wqyim9x8bUyr3vMAOxFAQN8BQF9j7iZlOq1xXXjedomazaflmwEKt5KWYygOPe960b-YBDZyYDFO8I-ty7xU93qMhEDokKwIgjcgavIlQFR4oi16obqcD5cpQeAViKdCv0-NWIwhHZbuRfkrys5GzCRlf8Vm-JjkC7u7T2BR51jhXWzHlZRbkOcg_3W6lq9Sp-329Uesd2-8sKeU8Fc4JrsgaBBS7WwfB4W1SWlebF9V85yzjxTg2hIwR8rmv3mJHa4KS5pgFIljyedFlkSAoaQOzhnklGkrKP4-uMtfQJMpvTCo_OqvA09LRy6FhZXJNwKey3C_thxSwMsJ34m8bSGP8aKRzGrH9R1TJplAa-yZ0L6QsElfCUxSLw9FQ78hiQE2ETrrvhYIhK8K9upPPdmwRYabCEq3kSN3aKDJvHezLdA1GvUGpvmOItd6MuyNLbp3IAZ2MU-CYUTB9B8HmERpjcOQ2LznTn-t9fdVZZgTyWBEBEgJyDQEXk0mVNtuW2Qp1DQN-ShMXRNq1-fC7RUA5BD1eOjhQZ1-sE6YLDCOXDdwOxWgtxjCGGwTa7OE72wkY6zU91mz1m69fi-pnxvWaaMXAZrqsvoteIx1uV9YAijlu91W9Bs_E8T2cR-eUMdWiPb6U7DduYW9oIFZtk8d4LcwAab6g-f_Xz5ddd5PF8Bwzbw2_bLjm6WSkH-RLksMQKy1xA4s9z5HTBEgiKIwBvX_cWR2B23lfxgSoWgpNqfHtn3MZkRD_gqJBrUWCOo2gppjD1UNLnKcId-RHZIQB_B8IHyTl83EtHEwP_7Hs_i7PGNdoS--hlIi4bDwQff6gud6nas06XShlBFdBWtjgrPS450BQxR0N3tEPsyPWOMYWjLhLqV1SNCk2FmSS4aPYNzSU71e6AEA-4DTQhwr6UibrWO2O3Kn0vU_u9nA_MaPJy3bJx83L4oJ4RCiaiVQr6uYCrEgwyOTBzKCBEkS1h5qVzHIM1ylohSbHLxyrHkQ0gdSPKTtuXAV9aJ4_ReB1EfOkNzqiR84GPGw8PI4WuWPWh0ZGkvHwiFed3r4XAGjmHxolVHQzhIYse5BfCPy44ctP_vGZ5HIy5vu2gOOrdEUAsy8KAHougbjlFDYRPaGzOLNSa5EdM85Llr4H4d2NolxeP9WB-GwKuE0wUIDtXrgBfVJDmiDQvrTexZ1_cmX9EgrebrrAIIJh0y16J-i8xhPujAYJgwxSlvl2_ex6rsgvWA9BvP8MNYysmfaR1Va1-JYcIphn8fnX4OKp08-UfAIvV4oxnEdzGfAJKH83Tiv3049WmLOnt44e6GCowmXAoWMf9N9nmfi8z-NfvQ4Rmpo56xQPnKKh3Pte_YTLxUpg9u_ZsNMjQGcNLjIveEku-IoQkjKMIuUShc6oLMeVTfKgytpTi2PQBS6ikur8BWiKklU8xTV8vIssRLqb_vitoj0d5jkB9PhGD3s1l9Og_FMqdueFOk1CesEU0Eqy48Aw-r8dqwjCiH4vcr3EeAPWOhUa1_yRQHOF06VWPDLCoHcLx8WvvxvOhVIJQFwfAkpQPLrn-Xhy6GzmG_YdmJSuoY5ARuxZp9FGovUOcpNP7hk7R1HT7UYwXGyg29HwYx_AFfVz2DO0P4TNLubAwI08V-iUXb-lfWxmUbUsJQZECfrrNyVGUkMIUj0dyEGIRyDH_80z9sJ8ojtZTVKTXF63kt0wJ5eKk16C02M9OdnVyDifUl68Csf14-p8kjj7v3OPhCIDrrEm2pNsoW7j7NWo2mG-ROF8I8dET5cy4JNRRPQ64CZB7hMTIw496rsqqmZEtJujGGIhUib0_aB6idV6CjJLEKNqEjyG28SprniRxHgNV3tQ2CR2n3KbeRVBpKTz8lXx2AnhOyIRVIPqPnwVh86MDkmlN8y0Dr6Jt_xrSIR_33i_ibqR90TWYsQj1bYXu2fhRoU6ExVlrdAgC11IGoLD021DTpuFhJejUZRhYdIKJSqSg7BJYFW4L3q6YQFb3oVqib8bVvx0d8VWs4CaIcAfKPWE_CDSkJgo4ezLV6wq8tft4G1daweY9_AJsLnsdsTUuDznrIlBFhva9m1n9_m25vdjIcWBESWgyLaSlZalqkPHw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRmiTDpF1e-8O5K1_GTABGRZtIdplPjbpC-wO0c9YO0e9I5wuENX5U7C2slw0E9t-sLr4oyqKgEby6JvWy0BbAB5NKqwA)

The DES library contained a few routines to prompt for passwords. These aren't necessarely dependent on DES , and have therefore become part of the UI compatibility library.

*des_read_pw()* writes the string specified by *prompt* to standard output turns echo off and reads an input string from the terminal. The string is returned in *buf* , which must have spac for at least *size* bytes. If *verify* is set, the user is asked for the password twice and unless the two copies match, an error is returned. The second password is stored in *buff* , which must therefore also be at least *size* bytes. A return code of -1 indicates a system error, 1 failure due to use interaction, and 0 is success. All other functions described here use *des_read_pw()* to do the work.

*des_read_pw_string()* is a variant of *des_read_pw()* that provides a buffer for you if *verify* is set.

*des_read_password()* calls *des_read_pw()* and converts the password to a DES key by calling *DES_string_to_key()* ; *des_read_2password()* operates in the same way as *des_read_password()* except that it generates two keys by using the *DES_string_to_2key()* function.

## Notes

*des_read_pw_string()* is available in the MIT Kerberos library as well, and is also available under the name *EVP_read_pw_string()* .

## See Also

**[ui](https://linux.die.net/man/3/ui)** (3), **ui_create** (3)

## Author

Richard Levitte ([richard@levitte.org](mailto:richard@levitte.org)) for the OpenSSL project ([http://www.openssl.org](http://www.openssl.org/)).