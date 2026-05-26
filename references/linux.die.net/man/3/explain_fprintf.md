---
title: "explain_fprintf(3): explain fprintf errors - Linux man page"
source: "https://linux.die.net/man/3/explain_fprintf"
---

# explain_fprintf(3) - Linux man page

## Name

explain_fprintf - explain **[fprintf](https://linux.die.net/man/3/fprintf)** (3) errors

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4719595567788508527)](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C61zBJ2QCaszzFb71jeYP9LCx0QbSqLOEhwHuxpb45hWxjPqg5wgQASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgT3AU_QjmHYex8qYEIr3rd6sRFdQ5LMG3D2ahoTbTCILNUnOxkKI7-i8_E2en6jI77Cvl2lMmL2DCOaPgymh8VQSBX62EAX0Aj4RXC5Di9x9_-hVD_6c2DxHQ65CEKDSPBm-jfzOgw5GyWZJ0jg2GfaZIGEirEJTut9SpNnuINivaRFw4pcvfYSXPcPkgsWqGofTBzOB8Bcf3UrT_4CHwvvjTghXPg9RVVr-UScFyKVBpWFJd0nFIAtdhb5JnY3bhGkruK69L5kBDxwryFu-6qkMusHw-h9ILXd-raCLvf2AfjWs1BSzxQ3iOBKGJ6-3Ap3gdaLm-2L4NvABLzn5pbZBYgFhI7P1legBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj7iublr7KUA7EJVqm4zBkGu5iACgGYCwHICwGiDAOQAQGqDQJKUMgNAeoNEwjFp-blr7KUAxW-esMGHXRYLGrwDQKIDgnYEwvQFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAgE7rQBIKMTg2Mjc3OTY0MhgBshgJEgKqUxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIjKPm5a-ylAMVvnrDBh10WCxqEAEYASAAEgLo-vD_BwE&num=1&cid=CAQS0gEABaugfd-2EWXVWb-mle2TEVAqxUHG0LZy4bVK2pQUu3GzgqI65grzK2PMgfLCk70Qy8pBvQnzrBLHben6AjZ8fllPy8jSBXFqOIdV_2wIoWcefonEQIengyH9IiZeoZyKyeSEruDu56XbN-aqRWoHoAvu7Ko5DOybZ8HqrVdQY5zWuSB2xjPRkDkCZLl_XaWJH9h4ZynRoVzlGeMlwxUwykjgUxLyDsmlEijtjy6taW1VosOd-D1D6dHh1uMaun_vkiiJPx-rgCKHG3hTiZOQjuIYAQ&sig=AOD64_2P-IPK48gFHhTpQC30VdiQZyiknQ&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737269180%26utm_campaign%3D23535535876%26utm_content%3D805129866430%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martarts)_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMIjKPm5a-ylAMVvnrDBh10WCxqEAEYASAAEgLo-vD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUeMXp9dMQQWzF8Wj58UhzfLSpNcYR0mFKJgRxQepOW-ThBXKwZiaTsPzTkeQnNytgfRzpP10AgLhdhXOxtk76C4SDCMfoaK5EKnsqn6yPqi72BYekzTqJDXBRur974h655LUR0qvvQpITIAp6rRgqMaYG_nsQTQtxEdVT-2IoYXGNellZ8MyFqCoGJY9szQmq4tyd1Dxz5X_5Qd3MaOcUE81EAMe9_s0QiLtTo63TpDfCrdfgMgBJwAO1I8J67uvq9wWC6NdlnVy9C4WUgrHGgDgfJ3zhqYB9wkJAn7uNl5gjnxFKRySgGhRcWrDxFNAARJUi7nWCEFlFpXeBSmP4g7Rrf7uKgayVgrIMz74bjEh9NJZ0Q3UiKYxqFLKHl1lvlLWu-td0-N760IIBFexC3KPMVH7LfKNLqUy1dc4srmbCXZ6u3_AleaPNuU1QSQ91meX3WjtfDyCsqwt_3MPnYNCAyte2KVLXSRQB62TEy5mikzXhosPiZ3HXXcGZqf1FkGbbbTYDy8S0mEI8mk34tIpKuqME_FfPzDJmukYxky-tN6sn_N3M8TzrkNuPuctGERn-JWtMOeCJv1Z2GYjZ8HjRXLonfSs8Z8rlYVXunG3EcdKrSqii64_QIA9nlesn6Jhwy_dORvoZUHCnfiT-H0IUITyvo3MoLEWJ25t6yDZ8ryUaRsFzFlk78YYeR8NntLawm63ZoHfq6gmJ8OzDl1nl1XCX7mWY77_jAtpyLS-AWIrhAbe2N6nWdWJVl5HL6q4_Lpw24Uo3q_nh1glFm0YgoY5MLUzP8duEAXN42OjZq4yL7jEzKm5CLKRwIV37_6XFjXwqm6WUde9XvLd-YGyhtcJV4RdIjKKu8ZPQduovStB089WIwC9xNplPS0Ufw1A02dpmW4hBltFzritJsrXwfQIp3O3kGXkt0tAt0SE-U6fmKoacGD7ZwJ7kjee9OlMgYwPgN90btKxe8Fqf16FgXAFsbxNcPpXjfCiKXCO_olQFuX60i7jCi7R5dAuDeV8d5SUWJQhNXQ7OYdlXbdVKmsYTB0HtbtFQLWuTobz5G40xPnvUfZCZXcprou8mihfC9tcREKCbYB-B2Aa-26M_KBlQTKC_8RD6bLCZ-k5ygKaHgV6JtkvHPOCIJxRFkEfE0w8RrJfuOg3wRnk3fwukcZo7Wvp18Tqm4uxHvAecPctfX4ZdHJZ4JDy20DVy_CEsTB9NnsxVcN_B4tNGJV7Y8hIjY-gE4GOXv5MAy1NBNlQgTnYEPvhaVEQP8MwweFu_LxRTDt0TRbqnjC3uUK9vepfft-zgEMhfq2EIaUr3eEN4QNmZcqcHdB9FZ-1qjfKfUvB24w-aBz_7hU8xDWb2XPLr5IeCH9s4g6EIJJMPsevPbkvF83uGFecbzTCvn2_ioEc1LRqq0Fn0TiaNQc0nOGTc6m-GXTR8GzWleaQYRO62D9AYMd3A_riQrTiSOwAnYwe6ORcdpbi2oqKXzzvuR1rvsARrm7f6om-sXpqawanhLCAUXbDgskNyGn-ga6KJ-KoOzXRFF1_kXmQdAgVpZ_GZscBaVuFPNznrOr8wmOmDdco6fsd2Ti1e8FjwRzUIuHxZUBNzaNFUrhXCzl8SSTWw6EOPO_DabY4Ob4PjIK0f0LhuTqeYVf_-8GFFhzJRkOBs4c-p7mNYZjcJGV7lNuNf1Y_abArVkBBsYzrGqjh-PGuc3DpojkDoneKMemNRIgySyYn0T-U_qehmTogHNwZQ-o6gAPtARSxiQ5htIfBUpJQT3uRBdSYBwVKUC-IDCiuYlrbBPIpa1_Ojj_ClhI9tRW363_JnD8OoIbJi-xUgsD1cKbIh6kqFEjaYycqB0lZMnGG4IOIYHl6zGwPSedmMazgtajj7xIxK8e9FuKeFCuVNtN_iy2WF_3-j72bf7yWMlKsGss3ZSZ7lOXSxzWYfomzQouhJBud6jUE_jFIbNvSOwTkHW6maKEFXVZl2rcruf6Zb3rQnmDBlJraLZ52vC0ENZWzzPTI3Ri6TSIdSyRm4J-A0l9qMfQzMn3kw2GAKcV-myTumllH45-icTxz0R0oidwDGPpQgFRYNPtIMhr_nKPc2ZkPxskn1zsrf9VOLcVy2w00IRpePNQBcbiX2m0738D4287Kp1133qXi3rlpvJodoZucwpxYWGJevTWKemUWd-kCCFV3bZTIE8MVjcxPpkFt_gnoxCp3uyrNA1U5XExlMEEfyYkdmqVwTGlFoFAEkmj187I6kKSR0gfL2jcOPjhWT_7-YLxZRhO_R_1Uyr47CDasac9puj5VPSZKTdmM2fPtPjpUN19RQmbdFeqvY41-5piOjOtPc8dq6Q6REYyekRPtKmAoGm_3SFPMh3MF27-r_3IjaAut8ApQuEpAu5paVrvUFoPAvcVegQCreuLfxQLvKqXbTslgkGk6BfWA&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS9sWT1NRxZssE-OflQVkuhymZHpQyj6J2DfM75uA6cDG0nUyRcFfJ1S5PVzAsxWciJ5B5inZER1g8bG1wXRq5CkVCkQg)

#include <libexplain/fprintf.h>  
const char *explain_fprintf(FILE *fp, const char *format, ...);  
const char *explain_errno_fprintf(int errnum, FILE *fp, const char *format, ...);  
void explain_message_fprintf(char *message, int message_size, FILE *fp, const char *format, ....);  
void explain_message_errno_fprintf(char *message, int message_size, int errnum, FILE *fp, const char *format, ...);

## Description

These functions may be used to obtain explanations for errors returned by the **[fprintf](https://linux.die.net/man/3/fprintf)** (3) system call.

**explain_fprintf**

const char *explain_fprintf(FILE *fp, const char *format, ...);

The **explain_fprintf** function is used to obtain an explanation of an error returned by the **[fprintf](https://linux.die.net/man/3/fprintf)** (3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*fp*

The original fp, exactly as passed to the **[fprintf](https://linux.die.net/man/3/fprintf)** (3) system call.

*format*

The original format, exactly as passed to the **[fprintf](https://linux.die.net/man/3/fprintf)** (3) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  errno = EINVAL;  
  int result = fprintf(fp, format, ...);  
  if (result < 0)
  
  ```
  {
  ```
: fprintf(stderr, "%s\n", explain_fprintf(fp, format, ...));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_fprintf_or_die](https://linux.die.net/man/3/explain_fprintf_or_die)** (3) function.

**explain_errno_fprintf**

const char *explain_errno_fprintf(int errnum, FILE *fp, const char *format, ...);

The **explain_errno_fprintf** function is used to obtain an explanation of an error returned by the **[fprintf](https://linux.die.net/man/3/fprintf)** (3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*fp*

The original fp, exactly as passed to the **[fprintf](https://linux.die.net/man/3/fprintf)** (3) system call.

*format*

The original format, exactly as passed to the **[fprintf](https://linux.die.net/man/3/fprintf)** (3) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  errno = EINVAL;  
  int result = fprintf(fp, format, ...);  
  if (result < 0)
  
  ```
  {
      int err = errno;
  ```
: fprintf(stderr, "%s\n", explain_errno_fprintf(err, fp, format, ...));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_fprintf_or_die](https://linux.die.net/man/3/explain_fprintf_or_die)** (3) function.

**explain_message_fprintf**

void explain_message_fprintf(char *message, int message_size, FILE *fp, const char *format, ...);

The **explain_message_fprintf** function is used to obtain an explanation of an error returned by the **[fprintf](https://linux.die.net/man/3/fprintf)** (3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*fp*

The original fp, exactly as passed to the **[fprintf](https://linux.die.net/man/3/fprintf)** (3) system call.

*format*

The original format, exactly as passed to the **[fprintf](https://linux.die.net/man/3/fprintf)** (3) system call.
**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  errno = EINVAL;  
  int result = fprintf(fp, format, ...);  
  if (result < 0)
  
  ```
  {
      char message[3000];
  ```
  
  explain_message_fprintf(message, sizeof(message), fp, format, ...);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_fprintf_or_die](https://linux.die.net/man/3/explain_fprintf_or_die)** (3) function.

**explain_message_errno_fprintf**

void explain_message_errno_fprintf(char *message, int message_size, int errnum, FILE *fp, const char *format, ...);

The **explain_message_errno_fprintf** function is used to obtain an explanation of an error returned by the **[fprintf](https://linux.die.net/man/3/fprintf)** (3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*fp*

The original fp, exactly as passed to the **[fprintf](https://linux.die.net/man/3/fprintf)** (3) system call.

*format*

The original format, exactly as passed to the **[fprintf](https://linux.die.net/man/3/fprintf)** (3) system call.
**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  errno = EINVAL;  
  int result = fprintf(fp, format, ...);  
  if (result < 0)
  
  ```
  {
      int err = errno;
      char message[3000];
  ```
  
  explain_message_errno_fprintf(message, sizeof(message), err, fp, format, ...);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_fprintf_or_die](https://linux.die.net/man/3/explain_fprintf_or_die)** (3) function.

## See Also

**[fprintf](https://linux.die.net/man/3/fprintf)** (3)

: formatted output conversion

**[explain_fprintf_or_die](https://linux.die.net/man/3/explain_fprintf_or_die)** (3)
: formatted output conversion and report errors

## Copyright

libexplain version 0.52  
Copyright © 2010 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)