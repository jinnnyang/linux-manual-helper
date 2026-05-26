---
title: "dksignal(3): portable signal handling - Linux man page"
source: "https://linux.die.net/man/3/dksignal"
---

# dksignal(3) - Linux man page

## Name

dksignal - portable signal handling

## Synopsis

```
#include <dksignal.h>

dk_signal_ret_t my_handler(int signo)
{
  dksignal_refresh(signo, handler);
  /* ... real signal processing ... */
}

typedef dk_signal_ret_t dk_signal_fct_t(int signo);

typedef dk_signal_fct_t *dk_signal_disp_t;

int dksignal_available(void);

dk_signal_disp_t dksignal_set(int signo, dk_signal_disp_t newfct);
```

## Description

On Unix there are different signal handling mechanisms available:

• *signal()*
Primitive signal handling. This mechanism has two drawback:
: + Arrival of a new signal while a signal handler is running interrupts the signal handler.
: + Before the signal handler is activated, the signal disposition is set to the default. The signal handler must re-activate itself in order to receive the same signal again. Even if the signal handler re-activates itself as first instruction there is a little timing window in which signals are not caught properly.

• *sigset()*
The *sigset()* mechanism installs permanent signal handlers, so there is no such race condition as shown for the *signal()* mechanism. If another signal arrives while a signal handler is running, the running signal handler is finished before running the signal handler for the next signal.
• POSIX signal handling
A yet more powerfull mechanism to handle signals.
Portable source code must be able to use all three mechanisms, programs should issue a warning if the *signal()* mechanism is used.

If possible the dksignal module uses *sigset()* or POSIX *sigaction()* , if none of this is available *signal()* is used.

The *my_handler()* function is an example for a signal handler function.

The *dksignal_refres()* macro re-activates the signal handler if the *signal()* mechanism is in use. If *sigset()* or *sigaction()* is used the macro does nothing.

The *dk_signal_ret_t* is the return type of signal handlers, this is either *void* or *int* .

The *dk_signal_fct_t* is the function type for signal handlers.

The *dk_signal_disp_t* is a type to store pointers to signal handler functions.

The *dksignal_set()* function establishes a new signal handler for the given signal number. A pointer to the old signal disposition is returned. This can be used to re-establish the old signal disposition before exiting the program.

The *dksignal_available()* function shows which signal processing mechanism is in use. It returns 0 for *signal()* (the program should issue a warning in this case), 1 for *sigset()* and 2 for *sigaction()* .

## Author

Dirk Krause

## Copyright And License

Copyright © 2001-2008, Dirk Krause All rights reserved.

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

```
* Redistributions of source code must retain the above
  copyright notice, this list of conditions and the
  following disclaimer.

* Redistributions in binary form must reproduce the above
  copyright notice, this list of conditions and the following
  disclaimer in the documentation and/or other materials
  provided with the distribution.

* Neither the name of the Dirk Krause nor the names of
  contributors may be used to endorse or promote products
  derived from this software without specific prior written
  permission.
```

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS " AS IS " AND ANY EXPRESS OR IMPLIED WARRANTIES , INCLUDING , BUT NOT LIMITED TO , THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED . IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT , INDIRECT , INCIDENTAL , SPECIAL , EXEMPLARY , OR CONSEQUENTIAL DAMAGES ( INCLUDING , BUT NOT LIMITED TO , PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES ; LOSS OF USE , DATA , OR PROFITS ; OR BUSINESS INTERRUPTION ) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY , WHETHER IN CONTRACT , STRICT LIABILITY , OR TORT ( INCLUDING NEGLIGENCE OR OTHERWISE ) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE , EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE .

## Referenced By

**[dkport](https://linux.die.net/man/3/dkport)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWNGFJ0WEX22Ikojd0iiJgUDcas6NlY7_dZJR3vmBQqDntdVlyBVZHGsJkjCtnIku_gG02uIJBLmARekX95rsuIyptWHFBPJ4P8yL6t2JyO0boAy3EkWFLERRKkvUnbBQ3qlXAMg1EHNHYVAAwYUvY8jUdIUakHubl6aLNGle-2-S5Ydosk4GMinHGjc0letnXfefnsO6DpOMY_PRz1S6CodliLd1yzqJHCQ0k_8GGtfytndpJ1Af24tUlUqWFbd7I2R4M5iz9UneQSoP1RKfsmDqVxaFJJpp3_XmUylVJ8RCJnA9yGmyutlvzQ2u3DPyFY3ORMRRatcS0a0T3CzSgl_lVJZzj_HZBwJGObBbRCjxM9F5_RYbqCp7hJVhgVtFFA_ox5Nu8Ez94hwLYc6YJPx5QgIRQjBKipyvjKlZ861kHCKRA7OQk3oymWx-eYvlWLlY9B6bzB_2AWc58KkTdmW0iSt2qxoGyytTshRb9xgia8ywPh0NJtdot3GZakW3iYhQ1d-h43KObWydXn3Wh12G_UnBF025zqDRRzpiIbn_nqXKBl7bKRlUe42jmAYPLQmBrIA3ymttLCxCkuZjspK6tVC4QbH9dwdFXqb35cIipdycfkLZyAtcdfG7Pvl7rFZ7SwIQbQ8YwdHrTimT7C2BOM8R_RDYh7bpx77Kp-MuQHFirKoiLC36epDmUVUMckgNCCWkPHajpEQ9S2Ekgaz-WxngsyYhfPSF5ReC-q2TPPnszFVFJ20cJDEjY54T-_F9ZUPuIe7pahemRpJyyu62yTzXbBp9ESQpyLJUhwwEhl281dQcBMlw9sOjXmsWe1ebBWJsu4Z-3-fEGfkoPQB51DKMoQrgt-Q8euHXaLlGjvyd0veO0GSG2ajwqTo__i1V4oLhsPqgajwO37eM_MaoUrXvQKylxAv4ShrWOq_pbQZqChl7PzlyMEjOzCtSV_7Q3kqcYSrzeYZbSV3EUfp9laJpO6L_xAJNEVrGly4BZlTsRX7b9abY2eBZpLFkd6xPjWnLTI-4n5czL5SoPOLCqBAsVL4hK-1m88vR4GlU65tivGTqO1-_mugQU6VLDgp--Rk_dzacz8nzcXsQcR6qDF3kdma9w2J0z4zxFmeDaqo8vcfT3lNVboznab-zvaqpj-GU3ZhpGLuTT4seNyXkLYKIFFLm9ugDjcd78-zBUeRwGvT6vM19gjAxv2O4CJkl8923r7NYwm00GDekmP1NJJ0dqUWL_t8tPnIqXB4gJgkAZUAi51QLXFU1Unpg8zsEKyxam930aqkztvvGD8hzJKkXPWCO5GcnX_2omuHGGBwn-6apclj_xPvkx8ACWh2l0O_cWFo7x2EUEl7FRrWdYdqTuCaMo6FzR2Fn99YkjFVFvoEa_yXmMyxOw6V0yHpAYvCpY-MI9LLL7RuJbP-mz0Anc0mDr_c4lDdpB669z3IHzzBsUnK7VUzU8vEGMm4b49c5hpkfmIvv-hf2QsHQt1vXypy6dj2NNNoTrQFQtiw79JZ6edDupn5zRBloXtBy5DyTrSSRC-xLCLOP0kyBAysm9pTUi7xkxNUxtRv8Mgo8lUxZJItgdhYjaqxk_IVCvn2pQ3TRUCzA21Bh1unjAARXwwdK6N1JNRrerRPyFOY6plr-PN97XllVKk6SEMqY7NtQXrZC_yUiZHROu0ctysZNIIqdIErJrjJ1SKaiTEDkMfeMuTIj4Z8XFmO9Pv3wxsSTXGYbfUiCervYVx4wGalrtsqtXZulEtTNdL9YG7OC5EmijONmrW3Izy3gEPZYUPP3dvOLGQxpfV0y4a-ICC0FSFEjK1DctPKSxjRUvBRY8UdMyCPpzW5Oc5wqAQrCicSLk86gDzHMmCzFeDzaZslb3Kn3iklTF01fxX9Vl1LlndBfCohUSVL13vkjcpZq-mb2xHBdKsGAZkB0EXb6ehxhkxIJaW18nvCX-AIChQcegrClLWW-JKRwuoI11Dge5MwrTyaKCb8Zb9Zb7TWf_3EUn92l0GPDbHHOjyHE5VYI1WBzyjD-0a8Ee7MMiCFLsvrmzNVTpWk6iVKEW9oHfigZJrlfi8lhB7pq2_ZvUXe0P6ywkaW2SyTVKHVKwtJ_sUk0wMmRG_nimkWVtSDHP9jBC5srWGxII1ug0Aybjq-AZ5W3Y1T-vg7aK1AMBg2T6puvkpfTLTQfZVATJIVgsXdTgFvQ5fLb8GSaOOC90iS1j4ei2B0O3tVx2zGgymgPkwBSboe7Ot5bs_liU-S0c2k71DCGDRj2Tr1XX1hXZRi4I60av9D7fwWFZA-XDvNHPZVyO6UohZA58rY4xsawe7su6sYFqZ8hz5gz9iMk54d0VkYBUHjz-kE9izBwVKkA-HBky7a-TMjsdtc7nsXmggQbzG_od2rnyBl8ExakjKOB9g9umo00CFJMDERTcQtoiVa8PpKOp7Qxja1mcXSvlx-gRzwroGBdm7p3tnLBQ5KkwLDekVwqC0bfR3GKeZTzfNsqWvyg0M3vZ_8HGdsOwWhoogjyD6h-YcoX6s5Z77vtzZqPHnVmxRycB96a98v2_wNrGqeAmi2RKRqr2qdyndgU75UIx5nNF6Yun3dP-WCeeKn07vGpcdyUZi_fGPuf_zY_-NVhjk07Vnaic0wHaAOaXZxvgkBdh4EfPWX978vTaoe_u-cXp7Fnp6kTLZVQL-bxYjVJivlr3tQJl4gDPuLNR2VOqmQoJffsqOQ8TRAGKeqMashWfMttvV-01Y2wA4cZ05jHuHpi3Dp_tIyJC9NY7nwKPt24N9hrqHsCgxDALHlKmzX0hfSgAcZ0GfAT1DIdkKywBCajuO2roV0hbf_Gnof31Dkc_dp7iFuGIuC2q5MLoovIzWoocOhwoLBtQHc23DPKMDBenMB1MDVbQr5x5KA5IymYpn-dT4FnzF2Yw4UEDZjhPdLxmxwyedWjBBwgD9Hll5NVpXalSnDolMtz2lZL2KAXSt0-tCPdaapyN9wy4&opi=122715837)Learn moreReplayLearn more