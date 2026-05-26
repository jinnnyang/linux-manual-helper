---
title: ssl_get_current_cipher(3) - Linux man page
source: "https://linux.die.net/man/3/ssl_get_current_cipher"
---

# ssl_get_current_cipher(3) - Linux man page

## Name

SSL_get_current_cipher, SSL_get_cipher, SSL_get_cipher_name, SSL_get_cipher_bits, SSL_get_cipher_version - get SSL_CIPHER of a connection

## Synopsis

```
#include <openssl/ssl.h>

SSL_CIPHER *SSL_get_current_cipher(const SSL *ssl);
#define  SSL_get_cipher (s) \
               SSL_CIPHER_get_name( SSL_get_current_cipher (s))
#define  SSL_get_cipher_name (s) \
               SSL_CIPHER_get_name( SSL_get_current_cipher (s))
#define SSL_get_cipher_bits(s,np) \
               SSL_CIPHER_get_bits( SSL_get_current_cipher (s),np)
#define  SSL_get_cipher_version (s) \
               SSL_CIPHER_get_version( SSL_get_current_cipher (s))
```

## Description

*SSL_get_current_cipher()* returns a pointer to an SSL_CIPHER object containing the description of the actually used cipher of a connection established with the **ssl** object.

*SSL_get_cipher()* and *SSL_get_cipher_name()* are identical macros to obtain the name of the currently used cipher. *SSL_get_cipher_bits()* is a macro to obtain the number of secret/algorithm bits used and *SSL_get_cipher_version()* returns the protocol name. See **[ssl_cipher_get_name](https://linux.die.net/man/3/ssl_cipher_get_name)** (3) for more details.

## Return Values

*SSL_get_current_cipher()* returns the cipher actually used or NULL , when no session has been established.

## See Also

**[ssl](https://linux.die.net/man/3/ssl)** (3), **[ssl_cipher_get_name](https://linux.die.net/man/3/ssl_cipher_get_name)** (3)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWNyxmMZLxrdaRdg3lkPpkKbEuQS_gvEVTT0lscjFEDzeg3jUjvLlASu2yKE4gcZYO7PBItV3LlLaksaauqxPetF1Qhrgs2IohvoORwW4TtTnARcoCVdA6JfUuuMBnzSCvwM-Mc8Q-3GqrfJcCgg4gADovYMTBq3lvAziXZn1DWsAbnYuQmBbp7zSWF82gRL1yjOy1sa1uMR_oA99UOLD0VwvbYOZMLdLIleICV3NSWeCVVHpgv4KQG1jecJjDGnCdOgHYVoWIqTPE5gn7mvUtGDPmZMHm-yk73LZHSrIHIX0fo9nr3YaVI1Ag-TeFgcYW7tWNgv68zI7wTBBDlr35qZ9hqTIvLCea8RFHxQD2KC2KjpFixNt1qJc8fPAGeNkrJAnrRu4U4xKKYG3QTZjmZWvkNEFcvH5vs6-w0ZpsIitelsaQG70dFPvQ3njfzNm2hkpo8V1kSfDp-oAflN3zP_lnskFm4_3VWbYBW1ONiThjXigwDZDxJUx2ZAmFSxb1CpalyB2PhZzuyMt5_smQvgOScVefqdV_n8BqrbZiJbos4DMmdu7Rf5RvCsNvsQjL_6mhHfP6vJArgBDb12UKW56JKG-vS8au6Cz6GqLFwKo_BLc4UNvwrLZUSiYdazclYj6EPzTHEnGOZeoLz1L1-5f_JpKgHalGNq_d-hYNgHyaYi-IbpemzX_KiRul3zQ71R2E9t9os5pgentUb8mzczED_aZ5kS97GzFQ36b5u05zkn3iUuKhDFU8UKQVEGHTz5fqBHc43hu0ORzX04AmvHbvvAHDX6nmAyVCbOj1Wn-D_BQZTHYi0CuHKy7cOOY5-5Zs_eOmFMydrXaOdL57LvOJwT4kRTWKeY_ubpdoS4e6hZn8sUBwW7C0VFJvaFtmaA5GjgtgdSTHqphQ8E0asHWhx19GA6vS4gDvB5FBrw5Nj9eIZKht4IKyPD4fElYve_YOLRibcfoJkLpClqDpIo0-XJhfwV3887IEXBz1u-oFdtGq6TOsIa_CrN1nZ0x1nIEIBz28kzWqmecJ7gRBH4u3Z5HYOGPX-XTD9NhkQ9g1Z4gs3fSbfb7wHNkNCsPSi3tk9E6tTz3k_jUUo7Rqzknd-R6IXSXysY7QNqMonH7rZP5r7Yix1G8tqeetMQs9JV60lYNV0gqsMs-ofPKC5m6zcdeSTN0cScFPz3_8DJygdTTtNXWR0Zi8sAqdJkxZOzupwQJHNhCjogL5czAG39MQncnb6_yD1GNciXbuVZBOLO9IFBx9U622sHVnx6sftK2snN06eYMn7yqedDM_wS1YoYT06xSNp6rVxaSIArCiFJ3vKfu2qeLXDMTKVOfIlsnFDK_BzisC8j6cC-Fr46cleZBzUcPIEq7BFT8mYuHwF777yqCtnNJGjDHfBLsLjJpJwwWUtg6BBwWL5SbCAbfjUBfkGGPGrX5ebFP3FZFZa9VZ7v9-LRYuSeXBQv5j1BZwgqeSPb5O-KoQpRt6e4kY7Fyam6EEkBs229j_BAJTieLGYUw6I5eQ9xm2IUmGvOdgLPPvobPt-0fLbkX9wX_8dkHK2NxcbsMJ9iE-jbSJKA0IFTVJQHiCYVIojrOpZdPnXw-ysiQpRq_UMy5-oncCkCYG1wEA71kZw7U0DV0SIVsK57_1x0RoNxD4akqCkZUI9Tebde0Xz7hoXCEADixVAbKzSaQM4NKzfH59rXx0QfBrkrC38PJoV4gBVJy5mCSeP3rqJhRvI3zzVtKt8YVVaxT9kEkoVya_t4B4X9k8skkCdm78ThNZ1LrmwREXZgVJLKvj0C8JIv0ylBz0j4IC90Sj0TUO5CVJWPVk7n2_1yeoKRkuCTaL6qrixnk_e37Vo5XicMehAztvQXLKTLTt5UV_htOKfTB2XFVq2pGXCiOmXCKBSrZFLwbvmHdyffGYdmeV02MS1TUI5QweqxjQz6zwFs90GtwGaJhkDIGoelyHaNOuWk_0Jyz7MDH07WZPwGvHVQD8jM0LX6xO6Of1kRwOsPLzSD-V0I54IhpGxaa2dh2MR2aQSLiVL9NiX1borVtwFrcyCz1xniQp4Q5cfuEJqW4jEJ6wpXh7kjDLgzyLUYJ9TqBV9rzbowEOMy1DDLRMggAyk4-wM_82WWQWxLG0C3KYRWRxhmd-NUAk_8QEUmk0AUGpn5AFuK4u7MF2bbr2Gj04xukQKR_ppTtEQg-SYQZNjtlnp6edCUbC0mT32EWKRi-GyCzvLSwhp9dgCuC3EJGc76SkNdoAjwSVS-JnhllUJUToF_kNdZHfpKT5uaWyaDT-RniyBwLJDdmgal32gInsDXF0WdHCr0DV9t3ftYa5fz3MMPVCxhNN7GHEy6Kwmc53oCk2CYe0eTm6Nv0nITqwiAvtvot10oFt36N4mO0CAv9USEvB8pfEhqwvMkkN2DV397OT-gzGP9ZNlTOYO5QMH13MoA1slyyG85uKTNDpfB1cNmWGOTXSuoa2m7a_IQnVDrWWJhkrRMydNuqvTOR8-iGg7gAw0XBMh-wk_dg&opi=122715837)Learn moreReplayLearn more