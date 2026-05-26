---
title: "bn_mod(3): arithmetic operations on BIGNUMs - Linux man page"
source: "https://linux.die.net/man/3/bn_mod"
---

# bn_mod(3) - Linux man page

## Name

BN_add, BN_sub, BN_mul, BN_sqr, BN_div, BN_mod, BN_nnmod, BN_mod_add, BN_mod_sub, BN_mod_mul, BN_mod_sqr, BN_exp, BN_mod_exp, BN_gcd - arithmetic operations on BIGNUMs

## Synopsis

```
#include <openssl/bn.h>

int BN_add(BIGNUM *r, const BIGNUM *a, const BIGNUM *b);

int BN_sub(BIGNUM *r, const BIGNUM *a, const BIGNUM *b);

int BN_mul(BIGNUM *r, BIGNUM *a, BIGNUM *b, BN_CTX *ctx);

int BN_sqr(BIGNUM *r, BIGNUM *a, BN_CTX *ctx);

int BN_div(BIGNUM *dv, BIGNUM *rem, const BIGNUM *a, const BIGNUM *d,
        BN_CTX *ctx);

int BN_mod(BIGNUM *rem, const BIGNUM *a, const BIGNUM *m, BN_CTX *ctx);

int BN_nnmod(BIGNUM *r, const BIGNUM *a, const BIGNUM *m, BN_CTX *ctx);

int BN_mod_add(BIGNUM *r, BIGNUM *a, BIGNUM *b, const BIGNUM *m,
        BN_CTX *ctx);

int BN_mod_sub(BIGNUM *r, BIGNUM *a, BIGNUM *b, const BIGNUM *m,
        BN_CTX *ctx);

int BN_mod_mul(BIGNUM *r, BIGNUM *a, BIGNUM *b, const BIGNUM *m,
        BN_CTX *ctx);

int BN_mod_sqr(BIGNUM *r, BIGNUM *a, const BIGNUM *m, BN_CTX *ctx);

int BN_exp(BIGNUM *r, BIGNUM *a, BIGNUM *p, BN_CTX *ctx);

int BN_mod_exp(BIGNUM *r, BIGNUM *a, const BIGNUM *p,
        const BIGNUM *m, BN_CTX *ctx);

int BN_gcd(BIGNUM *r, BIGNUM *a, BIGNUM *b, BN_CTX *ctx);
```

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW_by8Wl-4KOVrP7Dy8la80b1N-sEvNeRguka_hLvoa8NSoRiApSbo7BgWA6IN4IZDyJyL6ZK35A-b_fbfgC2UUzcnzjy512CQnetsoogElvFhiyztaTjPmGOw9dGeSjCpmkZCpNDdS7h47m9p4e4-XO2z4Ol0skFUs6cH3aG1_38qL382nwyladPSsYzGQzj-1h4kqUNyeh9mt_bR9jEaB7Na0KEnuSVHCxE4VfPeW33LYDN_h2jdE_XKf0bI0YmtX0O1xU_DymQCNWwPrq6BbzyGI5cG0JNEWrVuBgO5OZ7ZiUYnZlhoFUIwiDhjNzASrkUB2Lo0qewVy-7qUHfpSxcWmX3XkSkGmnzHCpmAg6AhKrYix_wdEkipJPLVbarllBWWvMQGchJJQdaeZIgw8SFqRvx2CA873x4YGxe6QTGC-6ByYc7axJkKVXs20vLDie94Nz878CU6SvjsTFpj7yzcY5NBJikXhy-SnrMlbecfHSE6zvtP_fn7AfVXWqXFH2vL08avKkgzei2c1nVCoarp831F_HVXJ0PF-NVp7G_RVs_8RMWa7BnKZ9WImdyRC4p6FHQSaqHvVszHC0K560pgHO8_1vTa-dd6rUULOIuM1BpGKo1rqcG9QrvDnW2KF14OFvs1LDs34yZf1y6zsKNMPHxLD8fNn-hoHFBIhpk0LhozZVNL2Qqst2IvFNOcfzZlftjulqN-6FJQmeHvvLMeUMwY1BiYk7OlJSMaG2K3SeIJnGkJjYBiSfBVra4ri6rmF3Lf2JRFShf63qD6FDg9xeFGU9uFzcq1jguUZHCqQ-6tVYNrcKF4ohnDsMOsaRGaicHo-251vpOzFzZMYhV8tBDPvqLFged-vUZObfTggZULvNBUJcRURddXJ2dxQe_Rd96F5A7YX7Xy6e5tSyO1FwE1F2jWnv25QRtDMvlA8TSGqh8sQQsyeKQUVrWU1uYa4tM5InAOgxu6vY-GEzp7GcYrLTeEB_dq_n34ojkHeV4xRRM2J7NdOkUMsjsKlAgcCPaOrhruZKemp0lJweediV0vCEAWSnqKlmPYil9etJLjEQNabDSKAFsPTe3_Qf_ymhAc-o3KSI0x4zxoftC8-UqyROnWs90dRCKqMFpW_lO6HKgdNCM_AHvaSJ2scynWvhyU-PnypvJ_qEAltdGcZnSYNjloUQqasGYNG9FtWVCRod4ZI8xGM7OuefSqinQ70TIZdNkv9Tm1oe-xxToFLDKAAHOnOnJYrDg9o2Hti7_apx0IPW3kUHUioLhe4-yRs0_HXuMQlV0xJOxXuirazF9KAFaBujGrf5ozGndPIwez-J-ncCZBts54bdGd_25WabdfvuXUuLA5bvG3zHYQua7zC9SzdyHNIWD0EHIlt5cw10H815HlQq3rIXi_WKnsWRxTCZAYoU1xq2INiGkg97FvuvGoC70G_SQ_-N87srFrC8yYkwrQ2vx0R2QxqwDqqxrGNIhrodHczQc8s-gvawB_RJEWI6OQ8Ta6-XxAQKMnWMwOsRiy6zWa2ukSvQKR3FbhXL4pedeU0ETUMsOWwKasLdWexDL-P0XBqw5bagARkOysgi1KxJe9UTd1EO6Jk6o44BivZTPzdFukwtItAZAoSs9vI4LQvPxPLJ4oLl5G67Pi0_cTPWhz6NIf-_eS3lOMOUjcX37bdMx2BjvaoCRlKMyoWHb46CZkNC8hzszlHLJipjvDE4JtTnE_5E4qBrqKyLzzSYU0C_WgEdz3_bS7M_srAm5DLbZ_HMNhMyHOzzR7Ajh2Ck6AgFZeN8Zx7_j-nfic1pV_VOBvMjnTCMzuxvHwDSQ9MtBopZ_8fwRPvm-xZe1H7-Owt6SOAquc7LHwf6bYIkKO2DdEzN5rWmkHrcfSsSU5tPnpj1LhtV-y7BvARcAwt8IrOLpZ1yzsJ8tlg0uIGKhO7CsrHuxnGjA9RIV9Qo9wL4vJ_ZTwyZ4R7MfE_B8M03zyj7L4wT3xsD-P68BH67Tt9hPk3XAdrQmEI5wQMZlHKqBze5Y8I9ipxcbtwP8aOWaRSLJk8PCiiNzSb41kKf8STXtV0hH2CaZJqUJc4bMnnrRkbeba5bZd0qFxMg4IuzutuSS3IKzrwfAVy5fbMjwSMvjmRdJkhAq1yDWYsZhOPzYFOgeCxPIUsXwlKISbcKWkgprakBLbVtnhX0VMKmv8C5FUIJgQe5vSU-deA1cqsfxFxGJaHoOTfHVPyfcQl1dsilYkRbgzamZABaaeiHV7YIKdSyXwzQMN8UJmBXWwtsDpxNzJOMn8wOWBZc5diVG-vaGI4gRr65TEAQIVEwUWDicFw_P93-SJr28nv9kpqQNhIzkDvUbIz11QPfv9L5xJamEzImuCUBZXvJn_G6rmw6bC807YIuwo8ZqnEluu8KnDyuZSrEo9xFlk5ifLMiEm6NRC1_TKCG7Kif11ppWJ6fFcLOVZCwrYTl5zC7qx1nid3-1DxPWTzNtmN7DCnVpq1ufo4RnT1eCDZh_Jnz6OaWvomaceTW6Ep_71NjK09-I1tEBs8LBBPs-1j9W1X_XAUGe5bTak2rNs7xoVGnuc5E6YdOlmHnSoI84BVPEmpOtjgAm8EPbHQHsmhQkOg6Bsdl8WYmvT9R4J42WJjRKMsnMgTvJ-lbiRnKidCxzVW4BAjR5wL4w3MoHpgyito0zH-blG5nZMCM2qOQ9t-A8wcZxwbAnwk-AnG0KxNdj-8WP7uZa0W_J8kvjpoo0Ruv9brI8_eu6pKK1qZ42_VKU00UCb4fcWfjnk&opi=122715837)Learn moreReplayLearn more

*BN_add()* adds *a* and *b* and places the result in *r* ("r=a+b"). *r* may be the same **BIGNUM** as *a* or *b* .

*BN_sub()* subtracts *b* from *a* and places the result in *r* ("r=a-b").

*BN_mul()* multiplies *a* and *b* and places the result in *r* ("r=a*b"). *r* may be the same **BIGNUM** as *a* or *b* . For multiplication by powers of 2, use **[bn_lshift](https://linux.die.net/man/3/bn_lshift)** (3).

*BN_sqr()* takes the square of *a* and places the result in *r* ("r=a^2"). *r* and *a* may be the same **BIGNUM** . This function is faster than BN_mul(r,a,a).

*BN_div()* divides *a* by *d* and places the result in *dv* and the remainder in *rem* ("dv=a/d, rem=a%d"). Either of *dv* and *rem* may be **NULL** , in which case the respective value is not returned. The result is rounded towards zero; thus if *a* is negative, the remainder will be zero or negative. For division by powers of 2, use **[bn_rshift](https://linux.die.net/man/3/bn_rshift)** (3).

*BN_mod()* corresponds to *BN_div()* with *dv* set to **NULL** .

*BN_nnmod()* reduces *a* modulo *m* and places the non-negative remainder in *r* .

*BN_mod_add()* adds *a* to *b* modulo *m* and places the non-negative result in *r* .

*BN_mod_sub()* subtracts *b* from *a* modulo *m* and places the non-negative result in *r* .

*BN_mod_mul()* multiplies *a* by *b* and finds the non-negative remainder respective to modulus *m* ("r=(a*b) mod m"). *r* may be the same **BIGNUM** as *a* or *b* . For more efficient algorithms for repeated computations using the same modulus, see **[bn_mod_mul_montgomery](https://linux.die.net/man/3/bn_mod_mul_montgomery)** (3) and **[bn_mod_mul_reciprocal](https://linux.die.net/man/3/bn_mod_mul_reciprocal)** (3).

*BN_mod_sqr()* takes the square of *a* modulo **m** and places the result in *r* .

*BN_exp()* raises *a* to the *p* -th power and places the result in *r* ("r=a^p"). This function is faster than repeated applications of *BN_mul()* .

*BN_mod_exp()* computes *a* to the *p* -th power modulo *m* ("r=a^p % m"). This function uses less time and space than *BN_exp()* .

*BN_gcd()* computes the greatest common divisor of *a* and *b* and places the result in *r* . *r* may be the same **BIGNUM** as *a* or *b* .

For all functions, *ctx* is a previously allocated **BN_CTX** used for temporary variables; see **[bn_ctx_new](https://linux.die.net/man/3/bn_ctx_new)** (3).

Unless noted otherwise, the result **BIGNUM** must be different from the arguments.

## Return Values

For all functions, 1 is returned for success, 0 on error. The return value should always be checked (e.g., "if (!BN_add(r,a,b)) goto err;"). The error codes can be obtained by **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3).

## See Also

**[bn](https://linux.die.net/man/3/bn)** (3), **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3), **[bn_ctx_new](https://linux.die.net/man/3/bn_ctx_new)** (3), **[bn_add_word](https://linux.die.net/man/3/bn_add_word)** (3), **[bn_set_bit](https://linux.die.net/man/3/bn_set_bit)** (3)

## History

*BN_add()* , *BN_sub()* , *BN_sqr()* , *BN_div()* , *BN_mod()* , *BN_mod_mul()* , *BN_mod_exp()* and *BN_gcd()* are available in all versions of SSLeay and OpenSSL. The *ctx* argument to *BN_mul()* was added in SSLeay 0.9.1b. *BN_exp()* appeared in SSLeay 0.9.0. *BN_nnmod()* , *BN_mod_add()* , *BN_mod_sub()* , and *BN_mod_sqr()* were added in OpenSSL 0.9.7.