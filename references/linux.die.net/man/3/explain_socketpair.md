---
title: explain_socketpair(3) - Linux man page
source: "https://linux.die.net/man/3/explain_socketpair"
---

# explain_socketpair(3) - Linux man page

## Name

explain_socketpair - explain **[socketpair](https://linux.die.net/man/2/socketpair)** (2) errors

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/3204214269030233115)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CY-jcNWcCaoefM4OQ7OsPsObEkAfSqLOEhwGk8fWXyRUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE7wFP0BbWj3zM3r17JeKmpdH4DgTPMpiU9le-CQ4JRxxiRtw2duBw0v5Jajbts1zTk3ZzQgFUhXd6mmHujULku8YzVToOBY4x_Oi-UpUQHpxBygE2t5K_dp3IG618GdrMj-tY8gCOR58Fqj0u7w06Bu9qavhpK7JAgU6RTlsdT6-6Mqk-7IdRJ7QvrvGOgrMI1yzCQ4FB0cInNjKJbegBFpHcQ8Dccin3FM-zgojOgiTsx801aktsKJEW5Pi9NIaOR-v4TG0gkw_yJUdY-zQGVgPzML6_NUY77eBCHMsv3iN5aX1Ztt573HrgQh7ZQsNjQcAE_OTmltkFiAWEjs_WV6AGAoAH_MuNvwKoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNj389qyspQDsQlXKcyVnbTmiIAKAZgLAcgLAaIMDyoKCgiO37ECleKxApABAaoNAkpQyA0B6g0TCLWU9dqyspQDFQMIewcdMDMRcvANAogOCdgTC9AVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAACgbOtAEgoxODYyNzc5NjQyGAGyGAkSAotPGAIiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIx4312rKylAMVAwh7Bx0wMxFyEAEYASAAEgKaoPD_BwE&num=1&cid=CAQS9QEABaugfdR_aP8QJxWsUhKgXqUwra0D70BrO5IHS5rljvn9fUTTlI-GuICm_2pxjnfsgc506x0QhfW07JawjMQt7a4q2jAQnBOjqiHKox0oCuJf2HgOjn_eESDYc2SAh46VZp8rcoN_BE-p-IBysiVXf76KWFrzKuYsXlKFL-2lE-s3sbb0hClmz4ujA2PN-ZBd2gGm3sDTa2mxiwdzSrSVGSmppQfsiNW_YcDHnv31XyWLTymnCaRNCHtEt9W0BJa32Pfd9ZXHSfQGVhbyjyjYkpSBY1skVKVsxQvfQnKj1RcHqXDwLATGQXCYZtkS2_zLGt_7zBgB&sig=AOD64_0OHw1S4AibmjmtOjKlEhYSi2tKgA&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/default-261/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737268860%26utm_campaign%3D23535535876%26utm_content%3D803330621970%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(simple_workouts)_tm1(beginners)_tm2(workout)%26utm_adname%3DGAbestabv4AVGcb1v2AVGci1v1_v1_cYM_dST_pic_MM_tm1(beginners)_tm2(workout)_len_p(google)_aMs_gM_300x250_22-07-25%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMIx4312rKylAMVAwh7Bx0wMxFyEAEYASAAEgKaoPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWZPPz8Lg2jM9NgM5mo3M17u-dE6uVWV3Un2niQHXS_PfIFnkKRxy0o1bfA_1nxA8LPINt1rVIO2fuw6M9LFQ1XqaI0oRjYoym23uKkTZ3WOzDe9Un5Kv41253EqBLVSYn9Nfu9BqTbNGMuOUEP8HHm6cyEM5w-WZjfLgBbZNEXhRR92Tj7M5cupxgbHrdcNLTcViAF9r3flbROjUKUJg8J6QAxg1kQRk5NlKAHBwtcyOPxZ3ArZcKTZIYLEuGrsouwdR20Y5MxYhxUQupfLwAqckK4pczrQI5Zs8upDl-xrPvqj-XIUKJd55JPgnzMpgIRYoZYuCkvNybunZEQOrNWqjQ2iP3rAu1gOSpkf6_UDA_AJJdwtTR5YeshX7bXKdUeFtXH1A4Q2pjrSY2JoaENQGehjtfRHwJeiNmwsugme1uL-xkJL54R7TRHz0TfbjOaC5yaOfE_VtBqWDDCEvzewfkhI5tqMEsscUX4OJfCrMxpMeDdgtbsgfrU_NvablHeey6BifWHlLyRIcbkerq7HFPbxCCM-5dPoCyfAfeagK_G6vWC1JA4MZr--MhjxSOJFyxYuIuAL6m57yTFm0QV7I0BaVKI-XqYUqg-0Gye_JtOZG8wND49W7O4YzVm6V44qkroe_A6gI4g8BIANdBaDSVVRiY6OKSpgrlAdVYsx-kShO5dkx8qrSUBmbnAXj-4KSzXfX-N0bZMdWl9P5MrrwsOkY12LnivqfxyYV8xFbqOzmU5KQxdXHmTK0FqLQ45psJzt0S0r88ssuTOwLeWRlC9htrHGLlutR5jPwG_b_ns5_6GrYgN8jiFjQA23jYCQKXWxLmaSmWo64HN5oufoBFRLJFS8VfKQv8pK90K0yAQxXZUI_9A1NOLgcWNMkYic6Lur1-r8qcEZFC2MJ94xFDniRJ8KKV2673A3SsEzaw1HgYUxIvPFyp3V5Zs-e7h6Bcio7oqlCpo_TM2Ax_D6zTg4JVh-Vvq3nXC1Pk_D19W_qqcEFYtIqOJokxUkfkXagLqxQRal0G2MvBwS3Cw9mujzlDgVM96w6LxVbncZuZ9UxR_8eQd2I54EWhOYFpDust5ivDZctxy_8FKo4X7KaHuDDmssf9vEFkN-eVcvmjYRmsimRbI_Iddoq9sL2tQa4e4KIE1heQWBFcXyM7gh8scdoeV53zLcTOAgp4W1ugdBAiMT_S9Jn0PjVlrR7Ta5_yYYdeDMXQPlOpff1cYHAfr9m9OzecICxUxi09C4-dLz49UU4ox_AFYMK0FNfdhn3WGbSAIsqGjeus1hRpvCwmJQYhpWCwdZYhjsAoied2LA1L5by8h3N9RYRyNBuioxjoBvvo3hnXpm1PR6k-Rcct-_YLBiOGz-xXty526pyUPR4k9ammMPPRADiOO-xT5jI-5ZJ41hm4-DnoKsyi8fqYw0rdx167OW3KP3r9UJGDUOK-KafMis3E6YlEux-1cp8uduml2sP2wPIequaa1KwjVR6Y6ltm_-etW6HlJnNWqgWXYQuHEwg9tnjHzuqYIlA5ICb5ZzFUA-TrSNlfS_W_-u9YwGjG6ukGAzNHkAEPuNz4C6baApGHAp_MWEiyYV739s7PULdPStLC588YMz7Gn68coEDLvbeOMRjlYzQ1RHoAi64s2bgH1Jg7hLKO_XKLjwccs4lBBWGZdP7DBm5a2oy2-cQPuoMvhtGNhCpidisnXdrqaQdD2vGoFtMKPboTFG6cIc-Z5WVj9PICFMx0n4bswbclHorNYg4lvaMMRZM5Ag99yyCFSH0FUFEdBMdS0irwzAwK2YMPWNo9ha7VWmcjQYM09xjYU__cGmDQ2__M0ng5uYyV6DYikdSLSgxejlUHU1CtEbgdGPgImkbzYiW3Tflhhwb-2cOX0eYYvBmxLmDJq7h9tW5gt7jtMmhvInxIAv_yynbbcwUK7mZm2DJ9Lz6zKJ-rTDcKUggkpA1bc-LL8XXL9v9R79tcY7kh9UW3J8e7-U9UA81mU4q60uuox6no__TcXpmdY70W9UQMK5odtDeZOLnNClNivZZ8U2azNMb-8x_I5_zJWQhGKhMcxN3B5sOe85itOd2f1-D3Xa4NCBUDxptAWZNbi_JCXLrki53mko11LF-IybOR2Wjv4fVSjk9LK7FKI07L5Saho_B2lQNNVNUElPCjtS3YT9SARZRcrF1bf9DiW6TjLrwgWnrIINWWSowobZP-JYUe5SKn1EupWN6xEys5WTr02tLz0ge_8U-IySWLHBd3b-h5oaNte-Wg15_z09PQABUsUZ2AB6UXTiqu9SVaahg0ebEmckR2sKK3EL-DE0zgE01KB_vP-bQ1XF27iRoFVTJgETYsQSS-o3LzPDeXAQQOyt5WamFV1mEcBDkkOVHQZSvEX4fLquDcpBZqGhBmI35qfDzKObaTD_SqwKYhSben6Rxnsm_lrRN7CBpJ8yMZpWAMFmWJwasmbVUsVrWNq1saqHAhrtriS86n3&opi=122715837)

#include <libexplain/socketpair.h>  
const char *explain_socketpair(int domain, int type, int protocol, int *sv);  
const char *explain_errno_socketpair(int errnum, int domain, int type, int protocol, int *sv);  
void explain_message_socketpair(char *message, int message_size, int domain, int type, int protocol, int *sv);  
void explain_message_errno_socketpair(char *message, int message_size, int errnum, int domain, int type, int protocol, int *sv);

## Description

These functions may be used to obtain explanations for errors returned by the **[socketpair](https://linux.die.net/man/2/socketpair)** (2) system call.

**explain_socketpair**

const char *explain_socketpair(int domain, int type, int protocol, int *sv);

The **explain_socketpair** function is used to obtain an explanation of an error returned by the **[socketpair](https://linux.die.net/man/2/socketpair)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*domain*

The original domain, exactly as passed to the **[socketpair](https://linux.die.net/man/2/socketpair)** (2) system call.

*type*

The original type, exactly as passed to the **[socketpair](https://linux.die.net/man/2/socketpair)** (2) system call.
*protocol*
: The original protocol, exactly as passed to the **[socketpair](https://linux.die.net/man/2/socketpair)** (2) system call.

*sv*

The original sv, exactly as passed to the **[socketpair](https://linux.die.net/man/2/socketpair)** (2) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (socketpair(domain, type, protocol, sv) < 0)
  
  ```
  {
  ```
: fprintf(stderr, "%s\n", explain_socketpair(domain, type, protocol, sv));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_socketpair_or_die](https://linux.die.net/man/3/explain_socketpair_or_die)** (3) function.

**explain_errno_socketpair**

const char *explain_errno_socketpair(int errnum, int domain, int type, int protocol, int *sv);

The **explain_errno_socketpair** function is used to obtain an explanation of an error returned by the **[socketpair](https://linux.die.net/man/2/socketpair)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*domain*

The original domain, exactly as passed to the **[socketpair](https://linux.die.net/man/2/socketpair)** (2) system call.

*type*

The original type, exactly as passed to the **[socketpair](https://linux.die.net/man/2/socketpair)** (2) system call.
*protocol*
: The original protocol, exactly as passed to the **[socketpair](https://linux.die.net/man/2/socketpair)** (2) system call.

*sv*

The original sv, exactly as passed to the **[socketpair](https://linux.die.net/man/2/socketpair)** (2) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (socketpair(domain, type, protocol, sv) < 0)
  
  ```
  {
      int err = errno;
  ```
: fprintf(stderr, "%s\n", explain_errno_socketpair(err, domain, type, protocol, sv));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_socketpair_or_die](https://linux.die.net/man/3/explain_socketpair_or_die)** (3) function.

**explain_message_socketpair**

void explain_message_socketpair(char *message, int message_size, int domain, int type, int protocol, int *sv);

The **explain_message_socketpair** function is used to obtain an explanation of an error returned by the **[socketpair](https://linux.die.net/man/2/socketpair)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*domain*

The original domain, exactly as passed to the **[socketpair](https://linux.die.net/man/2/socketpair)** (2) system call.

*type*

The original type, exactly as passed to the **[socketpair](https://linux.die.net/man/2/socketpair)** (2) system call.
*protocol*
: The original protocol, exactly as passed to the **[socketpair](https://linux.die.net/man/2/socketpair)** (2) system call.

*sv*

The original sv, exactly as passed to the **[socketpair](https://linux.die.net/man/2/socketpair)** (2) system call.
**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (socketpair(domain, type, protocol, sv) < 0)
  
  ```
  {
      char message[3000];
  ```
  
  explain_message_socketpair(message, sizeof(message), domain, type, protocol, sv);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_socketpair_or_die](https://linux.die.net/man/3/explain_socketpair_or_die)** (3) function.

**explain_message_errno_socketpair**

void explain_message_errno_socketpair(char *message, int message_size, int errnum, int domain, int type, int protocol, int *sv);

The **explain_message_errno_socketpair** function is used to obtain an explanation of an error returned by the **[socketpair](https://linux.die.net/man/2/socketpair)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*domain*

The original domain, exactly as passed to the **[socketpair](https://linux.die.net/man/2/socketpair)** (2) system call.

*type*

The original type, exactly as passed to the **[socketpair](https://linux.die.net/man/2/socketpair)** (2) system call.
*protocol*
: The original protocol, exactly as passed to the **[socketpair](https://linux.die.net/man/2/socketpair)** (2) system call.

*sv*

The original sv, exactly as passed to the **[socketpair](https://linux.die.net/man/2/socketpair)** (2) system call.
**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (socketpair(domain, type, protocol, sv) < 0)
  
  ```
  {
      int err = errno;
      char message[3000];
  ```
  
  explain_message_errno_socketpair(message, sizeof(message), err, domain, type, protocol, sv);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_socketpair_or_die](https://linux.die.net/man/3/explain_socketpair_or_die)** (3) function.

## See Also

**[socketpair](https://linux.die.net/man/2/socketpair)** (2)

: create a pair of connected sockets

**[explain_socketpair_or_die](https://linux.die.net/man/3/explain_socketpair_or_die)** (3)
: create a pair of connected sockets and report errors

## Copyright

libexplain version 0.52  
Copyright © 2010 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)