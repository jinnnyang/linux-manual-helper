---
title: config_data(1) - Linux man page
source: "https://linux.die.net/man/1/config_data"
---

# config_data(1) - Linux man page

## Name

config_data - Query or change configuration of Perl modules

## Synopsis

```
# Get config/feature values
config_data --module Foo::Bar --feature bazzable
config_data --module Foo::Bar --config magic_number

# Set config/feature values
config_data --module Foo::Bar --set_feature bazzable=1
config_data --module Foo::Bar --set_config magic_number=42

# Print a usage message
config_data --help
```

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX5BeuSePFpokg5zo5jmrngIsHijOOHwRuRwom7ouV6b7ZsdF0klzrUJYOYZuDZTsuxQsovSoY1jNQOZWKGZVqMvB3T16fJkC01RLZCgGHhvxVsjQaohhbGB-R_bbyhI9d6zUfE1OReDF1WpvKvtr1uz1xKzDLC4t3hAnf-w7EZY_JubG8S5b1UmENS8zgaBOaGY5LygB7ETykoVyIFTpztxYPhugIk8CeYk7uAxhj_futT98hmQmh3ZRHrtE_hVefWEZ0DgneWmm7Er0lo3sIdCRDi132Xoky4-2AQ-pvAQT5A9euWMeCcjyNTiY-tgtOmFz6SqMluSuUwDxvvwXZ2n6Hpl8bFP23WfJrOHokUVpQQGwwwFFw7dSoqZB77Q4OdAzTFopcta3zp0ZBluWeyMUGGt5R4PTPJOToc8i3aZAApgl5fGNS-R6kzfJ6sv55TbLICVAIzL3rYZduTvV11AhqHVQGPcXHD4JJzRlrjq8aWWDXS7FywO5fprYdDM1sAria3Tg-IItEv0ZvIoLJeJSeFDRqkbWqbNAGel-mhE6HoBSSbZOmJhzzT6WL5dwQAzZXV3o8ZduUFbYqcrRtVHbiAMWMeC3ItFEtBhIzlWjDFS3EO-Qebuoz-IjDTTRvM7sMlEsgSJSafT1frH6Q2Rm6S4uahfxIcsYZuy0djo7CjG3mHEnH8SStWL_FrjTG-I6qpocdIGuiS-6rG8_WEsmrCc0dAN4q3K8RYjw81xkFo3mZUIZ7M5sNuXpMoOZ8ktf5XPxAaMcx4iw06TaPxw_ITFV1pC9AdrzmMMPT8zESpPZsVhyHqLWpc3FUltUiuoc3dDLoicjjT8aJL8KD-UXd3CypURdveKdg5I0aAXQC2S5ASWMs6-eKHOPgWA_jbVBu8LDVS915B8qfJDjgb6XMz1h5GGVbc5-5ZxgM3VY-UeFK6QNeGlb8PE4oe9y2DALV-aL35xjww8a3lhNiZYrjf_P2jrXymuIXsEr9f3gkqatHV1xAtLPJg8EGcgpaLSTQTfCr2_kvx8cnOHxi0gg2BgjjLyFE6GitzkivZ_CJNcYH3B8JGy19iH4WgZto22RL_eof7NLiZWRJNIhqWOAC7THmt0S49OSz4j9qvNESOge_wTpP1Ydi2n4_jQn6YqOdIpbagRisZDkBir5fUWJFl6YWqIVfQtrWy3yWtaRB0veN7ARD4ngvppqCL7NzSHygHkIJV9R3Nskd-9ylsHT9hpmjPTbnLJckeavfhsxq6sLo0NobVuJ7OE1dpUek3d1zgyThXspiycTDDaLRZl0YE9gPY20rFC1YZRE4ZTZ9_ll04vf4Qh5xWUIOo-7_22mbPijgY3oaLAsVc7-ggpbTVrdBV8eHXW9qaqsvn88zD7XthZmlxV5ui94A_uMRDUm-s4DuPwYY8MybyoPJG1WcWmpCeR90fBBneyxghLLMKF9eP7f17wCc7aXuV8OoI_SVn9ju5cclvBAV4wGrhD9vzxt5SJcG1hilQ4N4o4TmZbVsj-6ERFOcItPS_cxcpClvTQQeg-BGanW3KIXwsqrRpRFcOQBHbUpGmgkVy2AwTlKN_X1bEK9thu2Ayq2J1y44AG4PujQ0-C5XeWoo8vfVP8rtZlcXKDLR1PSoL3iheVaPhNyPRp4orscIF6dfN_M2zmcjCBV7FQQkmnP6oqaNXx-Dmf5fKE4Uwxbt9oUCXSciMelLwhLaaVJdM6SG1E0JWbB0uJux8oF8fFtRZ2U0bqj_QOOF-QhsivCJVdhEX1MRSbrkXuKQCdyXat31DKYkyUWIry3Js0N6HXoI3h-bCXxsGETSYHCisiIsesgMloDoaKZv1WQtWyzcognQC2YTgLqBSuOMj6pYQ8zEWUsM2UsD67s3t5p98yhaGrFehxWCstydv-7Y4JM-cXk6D2535LaRW89ge2YZ48BVYm6o0EVujBqZtLvh68P0rqlodrpNmIB241BQffzW9mGn9krneMhDDCB5u3jM84mE6-QlkiwP_n6GZxrTLeUQxBVA8rpm8AKrckChKajYE0ptPEzaARD3tR1NS8_-GZ8St2JM28rRccHdhw05WNlcQDwKmCZhoxon9pst23yRDR8TP3F_CJOBsWT4XW2XwEvvPVKxykLE9kzqdP23JdsekX1V9kB-6M79vEe86_cP_joy8wdA0LrgW4EjvDGUftRk6TY7ktBDEc-1E6VgI41LRkllAU9f6lbSUMRZuGV4yZ_SHupPR4laIxlObaMY2qRkC5I8VMfBapuOuzZXSWN9YpmMykBgQlPxvMo3tzLD4J0VRKpb9M7IR_MPcmAJaYMG1sFQj2zMQ7wa0pYazCKhkUjkWwevPAg_4BWoa7WpAQdWiPot8TBj4Z8NHoVMWErMsmDT5ZGPGJXP5Z6sxbEu1T5SI22IsrxAs_DwUoAur866mzI_XLTG8Ek0KYpeg0wl8s6XI6WitTk79zz6ZZzVTwKBJO0bs2PXjG9ePQrtFv5a0rtZcyVPcHogTJztQ5Kl6r6cSDLPms9S9KE3T&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQyE4B-4igZ_kqiJ2wJAF1AKhYS4hpZLinWr8cZ5dcCP9U7RrLQaopD4RukezzZ8LU0tjd7qbJpmc0Yhb8vt7BHo2zmng)

The "config_data" tool provides a command-line interface to the configuration of Perl modules. By "configuration", we mean something akin to "user preferences" or "local settings". This is a formalization and abstraction of the systems that people like Andreas Koenig ("CPAN::Config"), Jon Swartz ("HTML::Mason::Config"), Andy Wardley ("Template::Config"), and Larry Wall (perl's own Config.pm) have developed independently.

The configuration system emplyed here was developed in the context of "Module::Build". Under this system, configuration information for a module "Foo", for example, is stored in a module called "Foo::ConfigData") (I would have called it "Foo::Config", but that was taken by all those other systems mentioned in the previous paragraph...). These "...::ConfigData" modules contain the configuration data, as well as publically accessible methods for querying and setting (yes, actually re-writing) the configuration data. The "config_data" script (whose docs you are currently reading) is merely a front-end for those methods. If you wish, you may create alternate front-ends.

The two types of data that may be stored are called "config" values and "feature" values. A "config" value may be any perl scalar, including references to complex data structures. It must, however, be serializable using "Data::Dumper". A "feature" is a boolean (1 or 0) value.

## Usage

This script functions as a basic getter/setter wrapper around the configuration of a single module. On the command line, specify which module's configuration you're interested in, and pass options to get or set "config" or "feature" values. The following options are supported:

module
: Specifies the name of the module to configure (required).

feature
: When passed the name of a "feature", shows its value. The value will be 1 if the feature is enabled, 0 if the feature is not enabled, or empty if the feature is unknown. When no feature name is supplied, the names and values of all known features will be shown.

config
: When passed the name of a "config" entry, shows its value. The value will be displayed using "Data::Dumper" (or similar) as perl code. When no config name is supplied, the names and values of all known config entries will be shown.

set_feature
: Sets the given "feature" to the given boolean value. Specify the value as either 1 or 0.

set_config
: Sets the given "config" entry to the given value.

eval
: If the "--eval" option is used, the values in "set_config" will be evaluated as perl code before being stored. This allows moderately complicated data structures to be stored. For really complicated structures, you probably shouldn't use this command-line interface, just use the Perl API instead.

help
: Prints a help message, including a few examples, and exits.

## Author

Ken Williams, [kwilliams@cpan.org](mailto:kwilliams@cpan.org)

## Copyright

Copyright © 1999, Ken Williams. All rights reserved.

This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.

## See Also

*Module::Build* (3), **[perl](https://linux.die.net/man/1/perl)** (1).

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWtLMrs1nSQeSdwrpI_IXF1J8E8FJ8MbD0uSR8Xe76v3uoMff-x0ZJQoVvpY03Fl1cx-xuO-C7qkE6CjZv2d7me1w4bb-F9Te8Dk6fid1sxJLzKorbNJvj6zIHwdwpTYg6EnrLUVDoHsx373-fTGh-a9YD6zlJXqel_rR4w1nd6F-Tjmip4dgdqjrDebmJ-6gjKlEl39OhQ8WX28214MODOGvlwG9DXW6w2Ja2w9LjT1VORp2JSxNdeRbVdViiPpBFVqTk_8SEHRTXBEzi4LaLGVv-IL88-99HnCis2LMep9L3QXPGJ8MGASKULuQZSqNlNnNzpCCiHmnWEpcLd4WIJvP-pDhVomes2LG2x4EiwE979M2fZyLCwwXGGglYu8DnuTZHqMEakSqGRJGlpShsHe1uehp75_CA7aJM8GGIOC6E3w-BPTP37DDRePv8BwzOaBFTey6VKosw1kLkrfTMtU_AkABo5UMOaHUbMQ9bXCNmVcrWXzgIVcjqfJWq0XdS18N1hDfr_zMru9nLZ2G4DmoAoAfDpvEzKg0OJtuDLlE_lQL1OwYIe23lrM1aBULG6kBmgApnn8W1SypeHofqHBqu1E_Pw1QhU2JfCq_7ypJBhaY0GUdGGZ9aeBREuSIAGuPFheNyLAahp5Y4gM7n5W9ff19TXpJt1oIMYBAh-L4rk4jCnExmpVJMcwaWWpQoZaMXplQ9RiEQKoxlv8A2IXaB2wlVgPVuuXswkN9mTyMFsDnWiSpRMuM-4xdK4MLFgHoexFF6Q0HWs6391reOZ3LsCrzsT4Yw8fIh0Gb_2thXJSBCqiQyVpjNMoEFIaFzadSSPyUVa2xbGdF-rqClYSC2g5g5znaB49eB99Y6hFqqh8XM6Q_vL0bX3QqVceWTZYiWyY0Ff8yJDwWyLQwu-e4xvbLSc7_Kppf-5H9TR9LMLJ-z52p5w2vL86AWPM-RJfdecxh9SKlN6t74n_5oINnhAw8eX22m_hn0PcP_q9F9nXbirn23QLyi03bsdqHLguFncCSt7B8BS0AYxhwMOS6-seBj3re4EvluF-XO0oxb3ybnYKmMVnD55U1bwv4H9mY6IKkH70O1cBPBVWGx66b77aZ2kbOeBz0_pymX854DMvhEvghq51u1Bkp2xrKFazzqn62KjrvTc5BKJKLY71RTZTuvbH_9oAM5Ub5--p9J2EIWSgPmtFc-i6wyKC2s0Q8OenWQOVX79z6YOfuq2tX-UaLlHwAnPRLsCo43dcBbvCAwfYHY65ADEVnxDEU2yuAzi-3YTV_6u_CWj64x0yGANLv6Rshf5niAwxN4WyiObuEmVox4NFc26fFQTa-3vjx0MOKJfQnLvCwHgnt4oFzbPAA5KOgBXIOVPugh67MwQVo2pXji2u9pxJnCKlM1iQUeMv05jDhGU9WkAxlgV1HboZwQDUcBEXiWRe3-ouZys_5gjDwamJF5oxpiD-jSfNhSS6bvXM2xw4QgcZAA4W26EiXulT-HFHGjC6O0lhsm1SEy2GARqH3B1sZLgFW2_MYJO4IRC6Do3XxVJSMZPj_uipLDLEsCK4wW2SG9hyy9q0_HGKAofgEJ4iISKgTnxnw-OJLT4nDD21-NA7lsKq2RE_1aqZo9DBmMATD01DbapMIMvfuXvFTaMrXsN_1VqyOBpjwyGnmuYp7723g_scgEB6b-4AzuxAz7Ul6y1AB7SXWHiHtkZzELSSxzyzCeizrQgTsMKoYGGgfh5N4BjPRQseUEdRsPV8KeaVvHlY1E5nxz5pcwQWgbnTu-QmxuEPh-Kk1UGClV898bdTt7OaS3-iHsR4HSK76A1ovyGCzXhABC5GjoQwGz-d46SgBbEGAyyruX8S3XDUYKdoo2C6yArQScQuLgKcZzw2ImXZnST42i5_dBIaspO1hdU9AfFl9oe_T7kd8g-lt7EvnEUgyKWL7K1pYHAIpP7GBH8R5FBha6Hp7hrsd-rDaVRiXvTEUf4KUaCCxp18N9B9V_JIjS7tRSps830QmWhv6KVat7MDOUmDNgjqtFSMgwfP4428Rnhnu1g8c_kKMDa1-0c34IaUKsQhfhlStqds3koPaymIkdW61_M1yDHYqZB1ZWOLE6wTp5uRuq64EI-gHriWe0jdgsigqQr4TALi7I0qg7oNjGJwzxxMC43IRuymGLtLiVGlkNt5L0H97InwMlYJ4hg77saqPBO7ZVzOJctGu74JVeoYSbcVnPUgA9g4z2hBd3q3uW5QT-VBRixx1ZB-Un8Bbc6pkfhTXDc3DMoe5MM4Mj0iXRHRqNMK-FhOlfmjGkABtAwMEWrpLcVsQgWGROpczYbFBLGWTE1BwypUw9BLDCm4yybHxUyyZt9T0JYXxgsSRTwY7mhXxXjHXTXZPvrJG8qdvSLT_aQbzEqyXHAl6hc1x_vBMI0xn6g8NZaSDdM6guCGO4aQ-7oP4AB6PuGfFWDFJV1Zw-I2ao&opi=122715837)Learn moreReplayLearn more