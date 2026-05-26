---
title: parent(3) - Linux man page
source: "https://linux.die.net/man/3/parent"
---

# parent(3) - Linux man page

## Name

parent - Establish an ISA relationship with base classes at compile time

## Synopsis

```
package Baz;
use parent qw(Foo Bar);
```

## Description

Allows you to both load one or more modules, while setting up inheritance from those modules at the same time. Mostly similar in effect to

```
package Baz;
BEGIN {
    require Foo;
    require Bar;
    push @ISA, qw(Foo Bar);
}
```

By default, every base class needs to live in a file of its own. If you want to have a subclass and its parent class in the same file, you can tell "parent" not to load any modules by using the "-norequire" switch:

```
package Foo;
sub exclaim { "I CAN HAS PERL" }

package DoesNotLoadFooBar;
use parent -norequire, 'Foo', 'Bar';
# will not go looking for Foo.pm or Bar.pm
```

This is equivalent to the following code:

```
package Foo;
sub exclaim { "I CAN HAS PERL" }

package DoesNotLoadFooBar;
push @DoesNotLoadFooBar::ISA, 'Foo';
```

This is also helpful for the case where a package lives within a differently named file:

```
package MyHash;
use Tie::Hash;
use parent -norequire, 'Tie::StdHash';
```

This is equivalent to the following code:

```
package MyHash;
require Tie::Hash;
push @ISA, 'Tie::StdHash';
```

If you want to load a subclass from a file that "require" would not consider an eligible filename (that is, it does not end in either ".pm" or ".pmc"), use the following code:

```
package MySecondPlugin;
require './plugins/custom.plugin'; # contains Plugin::Custom
use parent -norequire, 'Plugin::Custom';
```

## Diagnostics

Class 'Foo' tried to inherit from itself

: 
  Attempting to inherit from yourself generates a warning.
  
  ```
  use Foo;
  use parent 'Foo';
  ```

## History

This module was forked from base to remove the cruft that had accumulated in it.

## Caveats

## See Also

base

## Authors And Contributors

Rafaeel Garcia-Suarez, Bart Lateur, Max Maischein, Anno Siegel, Michael Schwern

## Maintainer

Max Maischein " [corion@cpan.org](mailto:corion@cpan.org) "

Copyright © 2007 Max Maischein "<[corion@cpan.org](mailto:corion@cpan.org)>" Based on the idea of "base.pm", which was introduced with Perl 5.004_04.

## License

This module is released under the same terms as Perl itself.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXCxOPEH6THSYxsB-YSuqad8Iu6sHaQoTP4YBg_wuSmRQJheyAOIdNS4OSp7HDP7u2gABk4z9CW7H46cDIMCkVomw_8dXW01rDPSIUPpGlj3FNWJvO0qmNuhpdub9OV0F0c6RE9it-7AW4_sS7Co6ngUONP8pMLJC6BeGM0KMqBVna5yaTksEzjnm5NsDitYYbq5NMNmim6mv00BniOZAlDFsO9aPWhm2bc8Z0rSo_KGANZ8zUQKMxYK82e6gY_GM1EPKPu1nkfqmLHvTxpJJCBrEb05SBLgC-fVnUXBk6x-E8ygCQMSNycB-_ycy-scgdYNi7v-eQCEVdGacJGyz7gXXe8ZeLxc7BPdJaXbkknTZjV5XbpiBxLN61rb1k8_hNEqVS8lJ5lplI_PqOmd8dUnUwQBDszIbg0R8-s6AEj3guW2Ocy1ZKxNrsDJmG4XkMr0dbM2OAYIWCqNNtjLOwSsnRc_yTHca90B0dyhlZ0GRuIb1Mr9u3SwFisaOWGb509bJFtAOuqu5ief0d0UDeSd7OpV_m5_wsnTqgcYcmbaTJNfRTbIVqHqALt4Mhn6O0lI0NPBszXYnJxrSTn-fnH2LQAZRzVa0mSj3hbSoI0NSVSVwUehJkB2CJGYjELyFx3GzuE511pebEPPGVoY5nbaeyprZhQI3gzgN0FztsWfYnv3tkA79wsHP25LfHiYk2F9ekvFGIDtQxXIJNuyq7_UN0KgMlJyISYrYfzHw-8uRUGPV9c6APb4lzD4v2EvSKy7hc2eGw29HUvBCH2kSoZ4_iQR0-c6CNhhxF-pLHJPIl7BgxaKdiXSY4wvuHbw5-sQ8F9fqwySlhaEWZtETlUadvQkk5-K_bDzY_W0ofgs7GObT2HFA8gujwo_epICL7rgW7kuPmaZFILfed-m1h4P0UdZj4oCn7acqNTwaxry2Jws7t0xt7JQAM9Qg858Rtry3BRIdMg_wdOFM0XpGQe29yhBqtWWSNKIgvPSrF2lUfS5o057cFs4Tp8GzfLu6mKhwSyfgfDxu20m95WkItmx2nTXefWwGbLq_VZEejN-n5Ew0l-Kl_Xn7VIBIAvpEB-i1LuDnP8jiuYc_dqxNnfhuKyB6lfUoVXuM_JUk0j8gJfzUsc_JNNOLyFZ6QgiVw57trkTVnfu7I1ukpn5SmosNsn2G1D78nSeXQpDSte-8ONTxM1-Hngn2i0Qbzy09h5zF_nDLuiIQJoxMFCMy0yrIn5v__OFF8nYuVJDHesYqWnv50aCzYjSwlaoTcLSkiG5FWA7-EW9S_FKUaJp3NW9Atm4InA1tBjH2KUQTxFFHo3A9ZKFvfoafy213fxEu4FwkG6fKRlRLqJyhvYtsj6VFBUDWbGj_SWFn-prtqe64KyHru0zyeZELiSDJeXcigjsrLFkS6BX6_djghDI8S0Fsd1zNdfOJ47GsC4OrgiuyHTTctnLcYo1I-LjFi5Tv2qeaj0wLVwIT4VKzI0hwWxeLc_KeaMtJDTWc7Wtpjx3ryEZUEKyMbj3iroHxPIGlQ6gE4k06SgvLg6Z6IVDz_1j7nUeWoXhqaxOxkwjANAE1apned8XzTxr_hSdjBYTvSz0kTQuojZOdACSnvPBI5qLlpEDZ94NKSOaJ17ew0jazZCsmpceB_-KoH2K3xrOQwLWn60zmw0sY7xWTzoNzey3jzobWZqwsNjxOUxP6ecITpUkxVGRddtvY_g8ZTo799K8rJd9md6wL_bBPEp1TuofEkqrNs3D-w8SXWSjrWW54DnlMvTIn6ulzpxdpj2yik-OZiDoa1aqAFm6JEdSijg5lA-OsoAuZrtmKt8K_6G5IvHIWntyC9S4yZG49LLWJ-drHhCC0O27wYG9-DDH3JP_zywkCQYj42HaUykR5kxfx4Uhq67TUleL5X2BCQoLdK1ZzR_M6_8SpY4kZroNkOHKrz7zPqR-ahNnRj8-m49ISMeJAN2HxNgwW6VkctRJQVYbtUv4EDfIhZA-rn18rNT37-Qdijm4a7onFl5u7ow2b8Hmw6OTx-Yb3U8FfNEZLFb5UctlFAb4emw72C8cgSQtw9TTS3sBbC3kIYcULRgQmB7PJadh2fCe0gAleUoocWz_mvspjWcYjTgUlePwMeAmjuykASVHUISDNQAguDkPxedqddKwn7fwGRaGEFqWUhTqwnIaB_YS1cL8MVFIygEFIi_onidirXDYj81HM0jJ2R4PoIjHQkjw6eDkdaiSQyBT9t_ChUpK9Rev96MqAQVhiTvbMZiUyWvnKPQy2PZ0HlnY9ZWDND_OpC3HnZNaHPilLrd2S8LexWDLUJvGkIeABE8iGD8wa2xnSTnQiz5FW_3x5rqixBOrEbjb2jv0cLuOFjZyvETkTbZ4_kG3bluBBescPoRYHsBYtmvYx2ZlkE3rtRqirnMv1WvegRaipR8ckp-H_LQHliShKnwqjZGCy3M4KgAgYbGSchFm5exAFk1L9TcF6NXyCHGxf1BXubbpNo22WG7KXKZMDj2JfGikgVUEcPeQG0H44VYu_Wb0NIPI_zg-zAsd-cl7ZMM2b_h0-9qgHCAS_z2usyXZg9_ofZPcLyrgxJbeins0MKba2deLPggTzRylYOZyNvvqIFLDQwfMEHbBQ_rMn0g8SHUEtvTLTVo6Qnq1SMtmU5LNNAQyWca4BotCJlHwovTPTQqecHkGQVbmXhzkPRBw40BuIpXYknVc3H-ik8S6reqMQH-kHaBDYKCu6mUrHBcQ86a_DuFl6IHFSuZCSbNPwdIiGu13fT-xHdmnXaZdr5UwAyGaOTl7ogDilqJiYTrbQk21DrsqJy1Ad2lE3-Wqaa7O_8aSqMkJxBbHGosGqY&opi=122715837)Learn moreReplayLearn more