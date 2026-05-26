---
title: frexp(3) - Linux man page
source: "https://linux.die.net/man/3/frexp"
---

# frexp(3) - Linux man page

## Name

frexp, frexpf, frexpl - convert floating-point number to fractional and integral components

## Synopsis

```
#include <math.h>

double frexp(double   x  , int *  exp  );
float frexpf(float   x  , int *  exp  );
long double frexpl(long double   x  , int *  exp  );
```

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**frexpf** (), **frexpl** ():
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

The **frexp** () function is used to split the number *x* into a normalized fraction and an exponent which is stored in *exp* .

## Return Value

The **frexp** () function returns the normalized fraction. If the argument *x* is not zero, the normalized fraction is *x* times a power of two, and its absolute value is always in the range 1/2 (inclusive) to 1 (exclusive), that is, [0.5,1).

If *x* is zero, then the normalized fraction is zero and zero is stored in *exp* .

If *x* is a NaN, a NaN is returned, and the value of **exp* is unspecified.

If *x* is positive infinity (negative infinity), positive infinity (negative infinity) is returned, and the value of **exp* is unspecified.

## Errors

No errors occur.

## Conforming To

C99, POSIX.1-2001. The variant returning *double* also conforms to SVr4, 4.3BSD, C89.

## Example

The program below produces results such as the following:

```
$  ./a.out 2560
     frexp(2560, &e) = 0.625: 0.625 * 2^12 = 2560
    $  ./a.out -4
     frexp(-4, &e) = -0.5: -0.5 * 2^3 = -4
```

**Program source**

```
#include <math.h>
#include <float.h>
#include <stdio.h>
#include <stdlib.h>

int
main(int argc, char *argv[])
{
    double x, r;
    int exp;

   x = strtod(argv[1], NULL);
    r = frexp(x, &exp);

   printf("frexp(%g, &e) = %g: %g * %d^%d = %g\n",
           x, r, r, FLT_RADIX, exp, x);
    exit(EXIT_SUCCESS);
}
```

## See Also

**[ldexp](https://linux.die.net/man/3/ldexp)** (3), **[modf](https://linux.die.net/man/3/modf)** (3)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4583505671926504123)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CMs4IO3ECat3jC6Tts8IPrs-ryA7q-9uEhwHhx4j1qRWl1Y-XjQ4QASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgTfAU_Qi5iUiV6QCVzAMVLmyxsLv5Oyu-G7noTEgo09soHVYdhca6LvXS7GQZh85QsCjIe-kK-yAD-JRLQMCGvJc1_zKJMw-VJiCKzIftr9DHZWllADf4PkhhjywwdrogH-o3xtdkPuwpAXZjCQSQTxNvLh09VVvOvhoQdgQzndtFHROWoV9lUw_qE0Dy2T-IM9FDLHPrWxp0WEhOHrgnjWYzZRaVJRMq2m_XA4IpsasVdfJQbWsazsx13Iq2cXeUx6b5AD46Xy-R2W8CVA-kJeT4Y1JwTt9gzDmFoYSMzPLTrABKPWnNnIBYgFmoPdk1egBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj81ZSivLKUA7EJVqm4zBkGu5iACgGYCwHICwGiDAsqBgoEluKxApABAaoNAkpQyA0B6g0TCNHwlaK8spQDFaT2TAIdrucK6fANAogOCdgTDdAVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjkyNDY0NDU2NDRQBroXAjgBqhgXCQAAAABgOPFAEgo5MjQ2NDQ1NjQ0GAGyGAkSAqpTGAIiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIne2VoryylAMVpPZMAh2u5wrpEAEYASAAEgIh1vD_BwE&num=1&cid=CAQS5AEABaugfRC589j2ImPx5D0HU8Wvq0Qhmp0XHKLrBMSwrSOyqsvV73nKcpPDRhBEwI6OZi05XBH_k9fQ7AI_oigxbhOuqiSVjqR7k1XW0jVNXObHPV_3XbQXOLBd4BgzSzeBpwj_EJKPmC1QhAebOOZqjW1SweLaVe4xp-8N51Jmvh13JLaKdDmKkO7qa3ufCxcdeoMIZPrGmbjUwMxrK_Fi0oaYcbdlw8hQ0kwtg7oI9lwxX-GXwvueSz3vyCapwpQsOtw8uEj4X9Hs2nmLnVoRJCWgeo9LLSDvA4d6RVh26buRSDMYAQ&sig=AOD64_3WzbpOXqdPIspjvnEXtq9OycKfgg&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D191313160995%26utm_campaign%3D23395254682%26utm_content%3D789432421671%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martial_arts)_tm1(taichi)_tm2(general)%26utm_adname%3DDaiquiriCLV1_v1_cYM_dRA_pic_MM_tm1(taichi)_tm2(general)_len_p(google)_aMs_gM_970x250_22-10-25%26gad_source%3D5%26gad_campaignid%3D23395254682%26gclid%3DEAIaIQobChMIne2VoryylAMVpPZMAh2u5wrpEAEYASAAEgIh1vD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX1WmNiU6lhWUwwfbNejvv9gTFu0kTrI-HKvztMZ7xlcDD4_UiwdOBoSl2gMLxO5B-1OQww6tOcMsfP9ENXNtey_wdPez5gX21F9yri-BFba9TQuFeRZ8a90GFjdtLuDv80wre18wA3CIrgHCZBTP2no8izcd7j4VKyAm-gxCge8at8rQQ0uxAl5saB2DhBJ_WuZT0r5z2MhwEqd42XE7vv4qDnWLC6y3uOjUVJTb0bnBoBbayW7b-D2hWzv0agULuTSkYtoKRbqlv3KuX7Of1xZE-SSlb6TaT382j5D0EALdjxkQUowFZMKoOPg-zJixgnEsP9CO_dK-k0c7357i0uRhksbNNF0h2dxMrFJhZW1wg3mPzA4nLsVv0TAk8Pk7vgdf_pBUTkKBzA5IK1IE1UG9poxY0Q0NKbPxL8MEkOLfQMmyHKVCT5h_Et05v94IyA_EBfGuIe-C-LMqTcrUhD4sPMO9JsEPX7kHhbZmLptcBb17WBjgXbuFwzjARZ9z92ong5N1IaMBOGLNPYzzpacRgrdcvdvUL4kowoYC027mqgBxcGXEVoxI-z-Bl2bTyE2u4yhgMWwctA-8lVfnsUvy-rptwimyA911kpoDHiWfBy_3LIYt6J2w3VuKTC0KlyTO8ocRWBVt4nDqlyDBFab0x0R18W0jCPuS-7Qkw6-wgFnhw2xKnxTgireUEt63jKhswbDCXyXwxvZ8s7A_MicfZWD8-k8J87ZoFMBTsYPBypmjULLQayK1xwrXyezwwgFzRZvASycT8JKYH30m1e2lDu9Qd75a9jr-LIIpcdhAkDov-MnsBlO49HT3QUZ18CvLL_6RPW8vhfkvoU_tkfuiV_pfALuW6VjpQUQo_0hPzGdbODz_x7B_Jq7lioXZfgnDGXGvnHdvedrSf5gD5wMQyriT-OXWtOWt6AViCSHONTboO16YXIFr7T6itll790NNG-ljHM9SYE5XDVFoC0HPh33qzEPw4jZ3OwS7vO9nmB7D48X8gZRoMclxDQhfWo64qZvwsF-6nvCYQI9pLrtzjVZLD2FJz83bFA0UDGkWGl5Mzyp_L9MrTvXmkqX_8gQYMgqmaREntKTc1Y--zYv8eBwf8OCxppS0nFGtxn8y9qARZVksKTohhWJTh_TBCVe2VBYNiG1Iy7aO4GcSxjlvlpTfdmOu9VAdp_7znXPqiwNjsdZ9j4vZ5OLbQc9h4RK1KZzDGCpfFAHM-AzNqGRqilIKxJkMocwTFw1y_NsEiIlVd2K7uleDlSS_DInp9iyeQY5Gd8t9_GO5i0QrCUHsTuQXPkIQe01w2p1gIMuolimFyG4fr4KxyiAfNRGei1LayOUviCYfi-3OM4wSFp1L2h2YF_HT-pa0Ec0-WDgxVfxTOUX-V5d-z7AH2unmx-C3DGw3NdQD1g4xWWFiJryk_OatBKad5SQOJb3EFBseFo3nF0pBcwYxHSJjBnSsXcoMKci6AAhNui6Mv3N2qegeQGkrNsI7zVVjbiIJ3o5mCLJ01zxfCDkEgYFlcM5EZug9h3M5s5k1aM3c6At_U1UtEvDS4YEeDkqWbRRBClgD4rUmMA-U9IHl0Ls5DbMOYMYcf_K54uryaJb6pARNDJdEqRrV6NwRO-CW6ehBN4h2ZTzvMn0i61-esU0Un7mwQjdjKtgq97H66t7zU5KUZI4Rho-0gQCJ1_x14hvikpuwaRoVj3oXu2CvAeyOWfJ4FRAsZg6YCPrEMAIPGTkiBTPJ8MGNtbK7VqFU0l2ud1R9zJ2qyUnozbobx9b4K8ool3pdX-OU9r7vwvmaZ0FPYqTTRmewZXiFSh6AaAo5BX_C0Bx88Voim3IK-_EQowNSRbX6AgOeOqYuEmXaompFQ_Wl2oD9VB_U1nDwunFMjgMKokKtqCv9oExfaY8JIVoEBfAKrN--vI-2BnxknjKAuL5tHXl3KKoW2g9VxUKP0_nj2n1bcrMxka1lWqHh4aN0RylRFEaUIPwhQE6nemC68qMYYElnnzyRVJ3pZGV8FMLu_lM0DW1P2C8HTSxV6TlF3XNWT3HtFiH1w4w0uh58qftdOqHW9ftYMNzyKqghuaMe0tlYqvtTEM17sM1nKltH9Jx4ao5rmucKZFwkGi_GOJ7M3_qjxtWPyBHKKTeigs6tuB4MKQJHRyM9wyjD8h-sYEe-6vj6Gi0OfMYnoUfy42rB3aNpYBb_lmBLC1TYt0jj_lOCSbA8rgfnix5v9AyXIJrAJRii5GrLGiHTYlwQmnFNjSS7KMvPTlfCEbarWOrfNSmNvk5mcg5urUo4CDoLqTIuL5IZJLOpU1p7Ld7PU3K-2I2qd3ZAXqmDC1BuZ3LBhLe1g0GupkKGLtipc1PXzTb5VYLGedawNGNfVBU9Nij6endKa_Nj-jCwG_Wh0cunf2mVYtjOwjkNxb_HHlZeOqGaDfoHz2YzvFEIeoXChVBRM9DqEm8IbraIdy2aXSA0wD841kr2rzZzRq-p8cN6bP7YjMsw7Oy8egzpiwR7eOakAstBdyA9ypMx8RDR9yj85kXYGwwCIWmZ-FnMpf738P6q5t09y7CoAnI8JicHMvpzyTHY3qezQ0FiiCAb-p1mYRrjAG25N8rpyIhLcXkqAj0lokfEHMx_A_FZI4oNq_OTewavpdePj2OnPIakTFSZtmZp_2LeRx0onoJ0Uce1hDgRjpdblZjvp9Xelkyix5rX2qdckeaWl09S_BnDgNkbGUdNUgb7j9VJgQ6iqeZyPg6JjJcQ&opi=122715837)