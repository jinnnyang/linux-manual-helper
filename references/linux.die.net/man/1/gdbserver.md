---
title: "gdbserver(1): Remote Server for GNU Debugger - Linux man page"
source: "https://linux.die.net/man/1/gdbserver"
---

# gdbserver(1) - Linux man page

## Name

gdbserver - Remote Server for the GNU Debugger

## Synopsis

**gdbserver**

: tty prog [ **args...** ]

**gdbserver** tty **--attach** PID

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[Now Withdraw  
Without Waiting](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CaMfbA6UBatmJBbGCm9cPvrGQ8QmSs-f6hgHo27LC7BWI1Yim1TIQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTgAU_Q3yw7ers9PNStFmOlGXkegetLMf2kIJJ1wzydGRH3l0LTyyMc5nhx57mdjfzqZK2vH1rpI2wvyJE0U01dkt6prVJuibcGKHowy-T6UbNsEQZuVrIw10sMIiOZJdwynWJzmHDQTxOe2hrt31f4sHPhxi75Q7nrMKHAaw2tKPu0ZEs2ehIqwpT1gPT8FDIXhcXmq88fYdOHK6NxA9P3nnMHHZB15l1uC77HRRNuA1Obdk5Mb_a69Ru5_sS3gdmO6UUaRbWJ0bnDirDQRX2lRLiJ1EVcMAKfra-WjpH84x14wATc36OJ1QWIBcKhg5JXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4J-FwfmwlAOxCVZ0Dz651jongAoBmAsByAsBqg0CSlDIDQHqDRMI7J6JwfmwlAMVMcHmBB2-GCSe8A0CiA4JsA7Hj4DzGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAADg2fpAEgoxODYyNzc5NjQyGAGyGAkSAu9OGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMImZeJwfmwlAMVMcHmBB2-GCSeEAEYASAAEgIBofD_BwE&num=1&cid=CAQShwIABaugfdUjNkOOuSB7TNgPwyAWF3DZvwcmCU8vsUmuPlWwb7853koWoHdwh396QWt7W8wmP0zp869_e80w0_tnXSUufEyz7MtMxe62sUv67zZYh3TRnNM0ZcNKGBqQG_SGDGWHAui1tsQQ5-rb7EAv9Ng9U7ai5OhkLD_KXNB4q3asPS0GOhsOK7_1uP53Il9UjjOiJIgtZkjjk-VOFrpogPP64FHZTJ_hfM0AwIPv8_8svYXIB9QXrNeoDVg3EFYQKAHFz4oF3wQveSFgZTubyCs6yZBjB8tUF8U0vDji13A-QSji9_c7H6AV8q-6GWa9W0hWZbhSOsigwdI2UPQLmgOXlshufxgB&sig=AOD64_2UDxa6oicgZBtFiIKn2XfhTSxmvA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMImZeJwfmwlAMVMcHmBB2-GCSeEAEYASAAEgIBofD_BwE)[Try our 40% off challenge. End of day  
drawdown, use a trade copier, & no  
activation fee.](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CaMfbA6UBatmJBbGCm9cPvrGQ8QmSs-f6hgHo27LC7BWI1Yim1TIQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTgAU_Q3yw7ers9PNStFmOlGXkegetLMf2kIJJ1wzydGRH3l0LTyyMc5nhx57mdjfzqZK2vH1rpI2wvyJE0U01dkt6prVJuibcGKHowy-T6UbNsEQZuVrIw10sMIiOZJdwynWJzmHDQTxOe2hrt31f4sHPhxi75Q7nrMKHAaw2tKPu0ZEs2ehIqwpT1gPT8FDIXhcXmq88fYdOHK6NxA9P3nnMHHZB15l1uC77HRRNuA1Obdk5Mb_a69Ru5_sS3gdmO6UUaRbWJ0bnDirDQRX2lRLiJ1EVcMAKfra-WjpH84x14wATc36OJ1QWIBcKhg5JXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4J-FwfmwlAOxCVZ0Dz651jongAoBmAsByAsBqg0CSlDIDQHqDRMI7J6JwfmwlAMVMcHmBB2-GCSe8A0CiA4JsA7Hj4DzGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAADg2fpAEgoxODYyNzc5NjQyGAGyGAkSAu9OGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMImZeJwfmwlAMVMcHmBB2-GCSeEAEYASAAEgIBofD_BwE&num=1&cid=CAQShwIABaugfdUjNkOOuSB7TNgPwyAWF3DZvwcmCU8vsUmuPlWwb7853koWoHdwh396QWt7W8wmP0zp869_e80w0_tnXSUufEyz7MtMxe62sUv67zZYh3TRnNM0ZcNKGBqQG_SGDGWHAui1tsQQ5-rb7EAv9Ng9U7ai5OhkLD_KXNB4q3asPS0GOhsOK7_1uP53Il9UjjOiJIgtZkjjk-VOFrpogPP64FHZTJ_hfM0AwIPv8_8svYXIB9QXrNeoDVg3EFYQKAHFz4oF3wQveSFgZTubyCs6yZBjB8tUF8U0vDji13A-QSji9_c7H6AV8q-6GWa9W0hWZbhSOsigwdI2UPQLmgOXlshufxgB&sig=AOD64_2UDxa6oicgZBtFiIKn2XfhTSxmvA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMImZeJwfmwlAMVMcHmBB2-GCSeEAEYASAAEgIBofD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CaMfbA6UBatmJBbGCm9cPvrGQ8QmSs-f6hgHo27LC7BWI1Yim1TIQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTgAU_Q3yw7ers9PNStFmOlGXkegetLMf2kIJJ1wzydGRH3l0LTyyMc5nhx57mdjfzqZK2vH1rpI2wvyJE0U01dkt6prVJuibcGKHowy-T6UbNsEQZuVrIw10sMIiOZJdwynWJzmHDQTxOe2hrt31f4sHPhxi75Q7nrMKHAaw2tKPu0ZEs2ehIqwpT1gPT8FDIXhcXmq88fYdOHK6NxA9P3nnMHHZB15l1uC77HRRNuA1Obdk5Mb_a69Ru5_sS3gdmO6UUaRbWJ0bnDirDQRX2lRLiJ1EVcMAKfra-WjpH84x14wATc36OJ1QWIBcKhg5JXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4J-FwfmwlAOxCVZ0Dz651jongAoBmAsByAsBqg0CSlDIDQHqDRMI7J6JwfmwlAMVMcHmBB2-GCSe8A0CiA4JsA7Hj4DzGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAADg2fpAEgoxODYyNzc5NjQyGAGyGAkSAu9OGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMImZeJwfmwlAMVMcHmBB2-GCSeEAEYASAAEgIBofD_BwE&num=1&cid=CAQShwIABaugfdUjNkOOuSB7TNgPwyAWF3DZvwcmCU8vsUmuPlWwb7853koWoHdwh396QWt7W8wmP0zp869_e80w0_tnXSUufEyz7MtMxe62sUv67zZYh3TRnNM0ZcNKGBqQG_SGDGWHAui1tsQQ5-rb7EAv9Ng9U7ai5OhkLD_KXNB4q3asPS0GOhsOK7_1uP53Il9UjjOiJIgtZkjjk-VOFrpogPP64FHZTJ_hfM0AwIPv8_8svYXIB9QXrNeoDVg3EFYQKAHFz4oF3wQveSFgZTubyCs6yZBjB8tUF8U0vDji13A-QSji9_c7H6AV8q-6GWa9W0hWZbhSOsigwdI2UPQLmgOXlshufxgB&sig=AOD64_2UDxa6oicgZBtFiIKn2XfhTSxmvA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMImZeJwfmwlAMVMcHmBB2-GCSeEAEYASAAEgIBofD_BwE)[Take Profit Trader](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CaMfbA6UBatmJBbGCm9cPvrGQ8QmSs-f6hgHo27LC7BWI1Yim1TIQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTgAU_Q3yw7ers9PNStFmOlGXkegetLMf2kIJJ1wzydGRH3l0LTyyMc5nhx57mdjfzqZK2vH1rpI2wvyJE0U01dkt6prVJuibcGKHowy-T6UbNsEQZuVrIw10sMIiOZJdwynWJzmHDQTxOe2hrt31f4sHPhxi75Q7nrMKHAaw2tKPu0ZEs2ehIqwpT1gPT8FDIXhcXmq88fYdOHK6NxA9P3nnMHHZB15l1uC77HRRNuA1Obdk5Mb_a69Ru5_sS3gdmO6UUaRbWJ0bnDirDQRX2lRLiJ1EVcMAKfra-WjpH84x14wATc36OJ1QWIBcKhg5JXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4J-FwfmwlAOxCVZ0Dz651jongAoBmAsByAsBqg0CSlDIDQHqDRMI7J6JwfmwlAMVMcHmBB2-GCSe8A0CiA4JsA7Hj4DzGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAADg2fpAEgoxODYyNzc5NjQyGAGyGAkSAu9OGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMImZeJwfmwlAMVMcHmBB2-GCSeEAEYASAAEgIBofD_BwE&num=1&cid=CAQShwIABaugfdUjNkOOuSB7TNgPwyAWF3DZvwcmCU8vsUmuPlWwb7853koWoHdwh396QWt7W8wmP0zp869_e80w0_tnXSUufEyz7MtMxe62sUv67zZYh3TRnNM0ZcNKGBqQG_SGDGWHAui1tsQQ5-rb7EAv9Ng9U7ai5OhkLD_KXNB4q3asPS0GOhsOK7_1uP53Il9UjjOiJIgtZkjjk-VOFrpogPP64FHZTJ_hfM0AwIPv8_8svYXIB9QXrNeoDVg3EFYQKAHFz4oF3wQveSFgZTubyCs6yZBjB8tUF8U0vDji13A-QSji9_c7H6AV8q-6GWa9W0hWZbhSOsigwdI2UPQLmgOXlshufxgB&sig=AOD64_2UDxa6oicgZBtFiIKn2XfhTSxmvA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMImZeJwfmwlAMVMcHmBB2-GCSeEAEYASAAEgIBofD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV8vBUapPAtMa_flOB55PzOAP1MnjT9Q5lVZx2rVJn9xClPw1N731iqfqHFWIXs7gypn_AHK0CdfvJmGejjYOB_NjmXo_gHj2oUEojieRLrEXUeFutlruvqKlo1_4l1QWvI7fyBE5MrMf9YhirxLgW0Qx19VjYn8FP3zH7sbvBgwGFVAs5zif2Pxtq5iJQYIxgLszVQWF-pmTfxxzNZDLw8xn_z6BYLBLq2MDmI4_ysT1ggXg7wb1StPMKMABx57y8qd0VcXkou9OpiRBx_UuvYNH2rgANOt2RKliSeDLcS7RQ3mPnm7xNs7arMa9NEq7c6UnSh1BfFC6uI9vJp46pGh7bjTG70KR6cVCczS0JibEfkoqmfMF4vhsJNOCPe1ZqelX0zEONxN_QcBbqQFFfA6h7tjyLoW7U1xQWS0XQZzeLPXYDluKdBsrQQVVUWNIUt92gfBB6XUdES7EQGNtS5aVWVk-sArp0hUtnn5zJ93wKyCzFXNysHF8spBXmCmYH7YJlGaI0xG7r7p42RX8XFV38y_3Rdw4X8p8QtWKlRgc7qb_A7HJhTQ-JzhIcmwFnEL9Jmv1barXA9bNYMNZh_yEihHENI9CcLkGm7_VLJiMdpMvd81Sjgq9n2HRY643GcLxAEpLehQDXbE3x-u6mRr6qtcwbtTymVwbj4eCL9D0caq0WuW3enb7dhJvZYSNhirH_wmA0banVZcKD_bxWYxEkBDrWgSL1K3nXnUHDOau-dw7m0z-qWtss3marZFu1xXS5i-YYrrydYqAvNrhgl4CCQnT3m_pzni_kZi_Rj3fR-2pX-JCKh2LGtMm5d9HDZORbxZOlWllj3d9obrTxTPjy4jwxji9sgrN0YLBt_PSVER5vAlgd_zTD2zGyYfLT8YJju-8C072Rs6NNdd777kQ5FhUiD4j-9qFCz7pSbsn3xKVd8xkJ5KRaK6KWw_fY23BRlncBNHtYxSVc8BTj1EkozH997TwaChLZGKjgVUHRUe6fwOMT2hPER-yK8WwO3bofWM2Nnd4OKdVbZORltthB_adt4tsgXEJH_P3G7hbVa0JCq2ieJtLFjC_LW4lOoWdclIT2YblXGGrULW1sj3MCfDNRXu7wE1h0WXbS0kRdFd_xkHrwH-USmlLoZLVqHopcom3HNeT5VixluHraNsvWcD8lhw3Cmx4To8SwBB8o34ynvj-pT3pWsU4sJZ2lAFzlfKwPvehsHCv6Yoa_VEYUPhfqdtPe0K4OwiJ1SFUrrdqyetKz8N7wmqFlBDxwDPIREebsKiXp19W1AIJm69aQFeXtX8cLRzmhcjvL--sJlJDWBCpBINMlvb84KnFzXWC-OrWGAvj170fpvgOznD0UcIBU13K1ktUj6D2TNCH9XPPg07vFGveQzHjwG27EH7Dm-nGnaeP28d70YqdfZ_plfxxWsq2PPZvY8TQYqieXEfByECmvklaeMELXk8LW4L7B5hHH9umR7ieDe8_NBG5X1rW4e1TQPNoddRSUxfbAUTgzOetZoQ4xu6eYTuIvlowLLBityoOtZPYpu6plOUOCt2UFoC1-ExJO8JxLNaGFvw9SMyT2xZiQXKNibjoRN1C_09ER-FP4jJflMxuo9Uk38vYJv_iVr1GsP_1wBNrWw2_eo2pO2ptvDZGJ7NLeUqFG7y_8qMQFhJtXGbAEORy9aSZFhnMi74kI7wo47imIup5HHYt8CM2c53GY6np6-D_qU9lCVWKn-aI3AC78gf7ux0oDHYCGejZVeAApcwtXPjSGaXiLqYx-2HODOsOHde7k_n8Hvz78Hveq9_6PXLigt9sLiKk3I4K9GdOPm9M-Out2xIYsl66japCYE_kLGn0LObDadWhYtIWgqrtR0yvQZXg0ozW607yJeH4lQfbZMfTpY-WKFQnBqOMFD5oFRobNim3qpgUTO1n-o5BvwoGJ2o_rbufMYPIo3Gh0vwjOtGnLNnySIcTt749I6Lhs1aAEOxx0qItTtYaIoGBm8RyhqXs2fUTIU0FWvURhTn4vVuvoJU95QMFU97tcMO41SGm6MoiME9D4xYxIY4WtqAI-NMaTqQrtgn7kaSN8_Bsxi-WUcJrSS9u63nmkToTa5PLulUhRR5_gW7A3-x0DpBz5KmO4LpziskeqltPexHKbwHBoge526pftJFOn_XGgszkjmJCHnGblvS_HTFRU3J3Pz34zPaDiCKiw0m4pWp5NtKr-JLV2pPL93MmDWkdRrhYLEOeO-EskO8Vc481dkCI5KgbcDiviobAblnXJhkeK7Zj60xNeOQW5aE6CP8Q3-NsTqgkWyJt2Ew7Yl_ZkGEavgqhdl76rnO957XW6UKHvgFp-5b799cn7TnQvhVGMrtLFTbH1HnSahRrSOyvpo3PaV0duc3FMfGJVmYy-n3N-IMExZgUFDRR5idJ6S8eTo89Vz0cF5p3q6h_Ct81mhi6I38FG5ULKM_OtofdRhTZNvKrIt6LmJYELvLm-JWjIjrWlUkvMlOrssPLDSoV1YlBEd5PmJ3u8_eINVtkekdErwKiKPprqLVlFYIWbAeT26WgI85Jiu5skm4UFwODZzJzBsh1nYaQwvons_31CFP2QvhbnlW0NxFvzBRG_cDdCgyPCKG9Q98K8vn9CBRwKBy_4b_qJXy4sE3SEU3w8RaqwVMSUk58TW99ELZ1Sgqmj0gNg5IZH_cqABCe2Js32c649eZIex1tssW_4gzAaF6wh7jkJHDeLg3Ns8l22Y_-hNIqwHUEmF7nn7X4Lo-5Pqd1zoTn9Ghw41vatpS35lZa7g7Hzw2W6mI8iTJSEpMSZP5H69_CghKgccaSISDIld3pjJ5PH0LeX1h2KqoZPiSbJgdSnwqmefHkKq-KXXwH7hxogLX6rUbnrGMmU2c65gyLF2s1bH66R6YQI&opi=122715837)

GDBSERVER is a program that allows you to run GDB on a different machine than the one which is running the program being debugged.

Usage (server (target) side):

First, you need to have a copy of the program you want to debug put onto the target system. The program can be stripped to save space if needed, as GDBserver doesn't care about symbols. All symbol handling is taken care of by the GDB running on the host system.

To use the server, you log on to the target system, and run the 'gdbserver' program. You must tell it (a) how to communicate with GDB, (b) the name of your program, and (c) its arguments. The general syntax is:

target> gdbserver COMM PROGRAM [ARGS ...]

For example, using a serial port, you might say:

target> gdbserver /dev/com1 emacs foo.txt

This tells gdbserver to debug emacs with an argument of foo.txt, and to communicate with GDB via /dev/com1. Gdbserver now waits patiently for the host GDB to communicate with it.

To use a TCP connection, you could say:

target> gdbserver host:2345 emacs foo.txt

This says pretty much the same thing as the last example, except that we are going to communicate with the host GDB via TCP. The 'host:2345' argument means that we are expecting to see a TCP connection from 'host' to local TCP port 2345. (Currently, the 'host' part is ignored.) You can choose any number you want for the port number as long as it does not conflict with any existing TCP ports on the target system. This same port number must be used in the host GDBs 'target remote' command, which will be described shortly. Note that if you chose a port number that conflicts with another service, gdbserver will print an error message and exit.

On some targets, gdbserver can also attach to running programs. This is accomplished via the --attach argument. The syntax is:

target> gdbserver COMM --attach PID

PID is the process ID of a currently running process. It isn't necessary to point gdbserver at a binary for the running process.

Usage (host side):

You need an unstripped copy of the target program on your host system, since GDB needs to examine it's symbol tables and such. Start up GDB as you normally would, with the target program as the first argument. (You may need to use the --baud option if the serial line is running at anything except 9600 baud.) Ie: 'gdb TARGET-PROG', or 'gdb --baud BAUD TARGET-PROG'. After that, the only new command you need to know about is 'target remote'. It's argument is either a device name (usually a serial device, like '/dev/ttyb'), or a HOST:PORT descriptor. For example:

(gdb) target remote /dev/ttyb

communicates with the server via serial line /dev/ttyb, and:

(gdb) target remote the-target:2345

communicates via a TCP connection to port 2345 on host 'the-target', where you previously started up gdbserver with the same port number. Note that for TCP connections, you must start up gdbserver prior to using the 'target remote' command, otherwise you may get an error that looks something like 'Connection refused'.

## Options

You have to supply the name of the program to debug and the tty to communicate on; the remote GDB will do everything else. Any remaining arguments will be passed to the program verbatim.

## See Also

' **gdb** ' entry in **info** ; *Using GDB: A Guide to the GNU Source-Level Debugger* , Richard M. Stallman and Roland H. Pesch, July 1991.

## Copying

Copyright © 1993 Free Software Foundation, Inc.

Permission is granted to make and distribute verbatim copies of this manual provided the copyright notice and this permission notice are preserved on all copies.

Permission is granted to copy and distribute modified versions of this manual under the conditions for verbatim copying, provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one.

Permission is granted to copy and distribute translations of this manual into another language, under the above conditions for modified versions, except that this permission notice may be included in translations approved by the Free Software Foundation instead of in the original English.