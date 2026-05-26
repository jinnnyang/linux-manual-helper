---
title: "snmp_sess_timeout(3): session functions - Linux man page"
source: "https://linux.die.net/man/3/snmp_sess_timeout"
---

# snmp_sess_timeout(3) - Linux man page

## Name

snmp_sess_init, snmp_sess_open, snmp_sess_session, snmp_sess_send, snmp_sess_async_send, snmp_sess_select_info, snmp_sess_read, snmp_sess_timeout, snmp_sess_close, snmp_sess_error - session functions

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4se2ZbcCauOaHu6qur8PwajvsAif5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE5wFP0DO_Fr1xOvSM_5cx0KmhHo-nW5rKGn5hdSYbtEp6fq5__kj36T3gv1Zrpk1qh7k3ll8_v5cdAdZTX-Belgf6FTIueet-flwyGDw5NHJGnOUJz6MwoDR2e2BQKmeN2nFw12ABW8ObcCcIjBN3_qqxlqTlOZSsrnqByfd1EUAjTDw4-8KFYPtGOZpOGvpfAdeOzPi3HpRh2KpeGT9LFRNvRTe78olBGwpaAP19xjr83L7_QkimwbYiJus78Ic5DlE8yawdeQJt69JkkI7vsksxHGImYmhwDldC-0C98uDg6pUIosBU74vABMH0pcflBYgFuszL4ViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliTxaGX_7KUA7EJCwUgJBVzo_-ACgGYCwHICwGqDQJDTsgNAeoNEwi-56GX_7KUAxVule4BHUHUG4bwDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIo-Ghl_-ylAMVbpXuAR1B1BuGEAEYASAAEgLVmvD_BwE&num=1&cid=CAQS0gEABaugfQEhgRYlu8tl9sulNaCmj014wFp6OJelqtJ9TULATJZVEvV9RUdwRseZYwh9tAw9zyDSsSEHNZujWTwR6b_vZcI-_fCh8KQOyHLmWi7LpiEGo8zF2kiZPy5fGJpAk5Iu6EiB3n1L_S-MZcl6tThSw68HfV2krolQU5UK1JuUBW7VXGeSPxUypuTJ25rIn8W8xVY9R9VsSMBnyKfwqNJmgQsaY2-D93sQr94AosxRV0MhXp3VwwdiPv0K_e4Tq0aPRzaWUKfaq5EAESMJXy0YAQ&sig=AOD64_21WLmVE1bh1y2l9O0bBztqFNs64g&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIo-Ghl_-ylAMVbpXuAR1B1BuGEAEYASAAEgLVmvD_BwE)[9.9元囤算力，  
Token一站式  
调用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4se2ZbcCauOaHu6qur8PwajvsAif5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE5wFP0DO_Fr1xOvSM_5cx0KmhHo-nW5rKGn5hdSYbtEp6fq5__kj36T3gv1Zrpk1qh7k3ll8_v5cdAdZTX-Belgf6FTIueet-flwyGDw5NHJGnOUJz6MwoDR2e2BQKmeN2nFw12ABW8ObcCcIjBN3_qqxlqTlOZSsrnqByfd1EUAjTDw4-8KFYPtGOZpOGvpfAdeOzPi3HpRh2KpeGT9LFRNvRTe78olBGwpaAP19xjr83L7_QkimwbYiJus78Ic5DlE8yawdeQJt69JkkI7vsksxHGImYmhwDldC-0C98uDg6pUIosBU74vABMH0pcflBYgFuszL4ViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliTxaGX_7KUA7EJCwUgJBVzo_-ACgGYCwHICwGqDQJDTsgNAeoNEwi-56GX_7KUAxVule4BHUHUG4bwDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIo-Ghl_-ylAMVbpXuAR1B1BuGEAEYASAAEgLVmvD_BwE&num=1&cid=CAQS0gEABaugfQEhgRYlu8tl9sulNaCmj014wFp6OJelqtJ9TULATJZVEvV9RUdwRseZYwh9tAw9zyDSsSEHNZujWTwR6b_vZcI-_fCh8KQOyHLmWi7LpiEGo8zF2kiZPy5fGJpAk5Iu6EiB3n1L_S-MZcl6tThSw68HfV2krolQU5UK1JuUBW7VXGeSPxUypuTJ25rIn8W8xVY9R9VsSMBnyKfwqNJmgQsaY2-D93sQr94AosxRV0MhXp3VwwdiPv0K_e4Tq0aPRzaWUKfaq5EAESMJXy0YAQ&sig=AOD64_21WLmVE1bh1y2l9O0bBztqFNs64g&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIo-Ghl_-ylAMVbpXuAR1B1BuGEAEYASAAEgLVmvD_BwE)[打开](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4se2ZbcCauOaHu6qur8PwajvsAif5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE5wFP0DO_Fr1xOvSM_5cx0KmhHo-nW5rKGn5hdSYbtEp6fq5__kj36T3gv1Zrpk1qh7k3ll8_v5cdAdZTX-Belgf6FTIueet-flwyGDw5NHJGnOUJz6MwoDR2e2BQKmeN2nFw12ABW8ObcCcIjBN3_qqxlqTlOZSsrnqByfd1EUAjTDw4-8KFYPtGOZpOGvpfAdeOzPi3HpRh2KpeGT9LFRNvRTe78olBGwpaAP19xjr83L7_QkimwbYiJus78Ic5DlE8yawdeQJt69JkkI7vsksxHGImYmhwDldC-0C98uDg6pUIosBU74vABMH0pcflBYgFuszL4ViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliTxaGX_7KUA7EJCwUgJBVzo_-ACgGYCwHICwGqDQJDTsgNAeoNEwi-56GX_7KUAxVule4BHUHUG4bwDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIo-Ghl_-ylAMVbpXuAR1B1BuGEAEYASAAEgLVmvD_BwE&num=1&cid=CAQS0gEABaugfQEhgRYlu8tl9sulNaCmj014wFp6OJelqtJ9TULATJZVEvV9RUdwRseZYwh9tAw9zyDSsSEHNZujWTwR6b_vZcI-_fCh8KQOyHLmWi7LpiEGo8zF2kiZPy5fGJpAk5Iu6EiB3n1L_S-MZcl6tThSw68HfV2krolQU5UK1JuUBW7VXGeSPxUypuTJ25rIn8W8xVY9R9VsSMBnyKfwqNJmgQsaY2-D93sQr94AosxRV0MhXp3VwwdiPv0K_e4Tq0aPRzaWUKfaq5EAESMJXy0YAQ&sig=AOD64_21WLmVE1bh1y2l9O0bBztqFNs64g&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIo-Ghl_-ylAMVbpXuAR1B1BuGEAEYASAAEgLVmvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4se2ZbcCauOaHu6qur8PwajvsAif5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE5wFP0DO_Fr1xOvSM_5cx0KmhHo-nW5rKGn5hdSYbtEp6fq5__kj36T3gv1Zrpk1qh7k3ll8_v5cdAdZTX-Belgf6FTIueet-flwyGDw5NHJGnOUJz6MwoDR2e2BQKmeN2nFw12ABW8ObcCcIjBN3_qqxlqTlOZSsrnqByfd1EUAjTDw4-8KFYPtGOZpOGvpfAdeOzPi3HpRh2KpeGT9LFRNvRTe78olBGwpaAP19xjr83L7_QkimwbYiJus78Ic5DlE8yawdeQJt69JkkI7vsksxHGImYmhwDldC-0C98uDg6pUIosBU74vABMH0pcflBYgFuszL4ViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliTxaGX_7KUA7EJCwUgJBVzo_-ACgGYCwHICwGqDQJDTsgNAeoNEwi-56GX_7KUAxVule4BHUHUG4bwDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIo-Ghl_-ylAMVbpXuAR1B1BuGEAEYASAAEgLVmvD_BwE&num=1&cid=CAQS0gEABaugfQEhgRYlu8tl9sulNaCmj014wFp6OJelqtJ9TULATJZVEvV9RUdwRseZYwh9tAw9zyDSsSEHNZujWTwR6b_vZcI-_fCh8KQOyHLmWi7LpiEGo8zF2kiZPy5fGJpAk5Iu6EiB3n1L_S-MZcl6tThSw68HfV2krolQU5UK1JuUBW7VXGeSPxUypuTJ25rIn8W8xVY9R9VsSMBnyKfwqNJmgQsaY2-D93sQr94AosxRV0MhXp3VwwdiPv0K_e4Tq0aPRzaWUKfaq5EAESMJXy0YAQ&sig=AOD64_21WLmVE1bh1y2l9O0bBztqFNs64g&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIo-Ghl_-ylAMVbpXuAR1B1BuGEAEYASAAEgLVmvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4se2ZbcCauOaHu6qur8PwajvsAif5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE5wFP0DO_Fr1xOvSM_5cx0KmhHo-nW5rKGn5hdSYbtEp6fq5__kj36T3gv1Zrpk1qh7k3ll8_v5cdAdZTX-Belgf6FTIueet-flwyGDw5NHJGnOUJz6MwoDR2e2BQKmeN2nFw12ABW8ObcCcIjBN3_qqxlqTlOZSsrnqByfd1EUAjTDw4-8KFYPtGOZpOGvpfAdeOzPi3HpRh2KpeGT9LFRNvRTe78olBGwpaAP19xjr83L7_QkimwbYiJus78Ic5DlE8yawdeQJt69JkkI7vsksxHGImYmhwDldC-0C98uDg6pUIosBU74vABMH0pcflBYgFuszL4ViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliTxaGX_7KUA7EJCwUgJBVzo_-ACgGYCwHICwGqDQJDTsgNAeoNEwi-56GX_7KUAxVule4BHUHUG4bwDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIo-Ghl_-ylAMVbpXuAR1B1BuGEAEYASAAEgLVmvD_BwE&num=1&cid=CAQS0gEABaugfQEhgRYlu8tl9sulNaCmj014wFp6OJelqtJ9TULATJZVEvV9RUdwRseZYwh9tAw9zyDSsSEHNZujWTwR6b_vZcI-_fCh8KQOyHLmWi7LpiEGo8zF2kiZPy5fGJpAk5Iu6EiB3n1L_S-MZcl6tThSw68HfV2krolQU5UK1JuUBW7VXGeSPxUypuTJ25rIn8W8xVY9R9VsSMBnyKfwqNJmgQsaY2-D93sQr94AosxRV0MhXp3VwwdiPv0K_e4Tq0aPRzaWUKfaq5EAESMJXy0YAQ&sig=AOD64_21WLmVE1bh1y2l9O0bBztqFNs64g&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIo-Ghl_-ylAMVbpXuAR1B1BuGEAEYASAAEgLVmvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX_tvGl9-KznwNoJR64aOE72ZUT2xBwlVxsCOuZbrVahnmwXfSfXeAr4WsQdbBZNNHdoSscYu4_pHxH7NHfBTlJENykjpQWhAG1cuW4UYzow8d_PxRClDm4iHN2s7SLTjNKn1cQrIbJW9lubEO7fncsBfWKeZAHSOfT383iHCUI9AEIDzGCq9h0h-Sc-EcQe6JG1yD4cZCkI2zHZcZ91cyWKxtq9Qk_pnglq87x6N9SzQU-NaNnj9GjchkCK5bvJqZRVAOCxge6IzbmtnUasndXOCwUup7du-RlRNwJTNipdPhWbuIM26r_d_VJ-TrLcuRjrvL6YuilIWFPwrM7Eqx3TuRvDg4URXB5Bs7lxrYiXhX10a2aFi2TtsSN4lH1luRxkyWVrVCk6ANW1XjgecclkdZerXqwpi7XdkoNbDgJq47435Uxo9b_9_Ml-ErV1o8FIpqL9asbo08Rlx_vnhY238aKOKiG8T7EPaCBBz71wsiUtEbltESlgCJP4D6_nR2ZoCK6EWoqddL8GO8RDsJe0NqNi8a7uM0IdEbv6TRXSX-sGLFIDrdYT9-Bb5dEt6Y2-jnggEY1xtlvdSgLinKPQW5r3ADX5KLjLEFTKoIQkEJcbxvETMxzEJN316bjSLlx_DK2lTofi_wy59shgR0IzNejjdJasjh2zjmxhefZNsmdiZM6BYdE1V_Xckq0kckAFgrI2gqH7mDjjakPQzORZrx4zUBdqx5-Xd4SADhxdrJgGFIFQAAqBMhoTgobGRAq9BpnH7288xgBZ82c37jN3bUzfWYcdtsdsX5uCNBM46FFXNv6M2cqX_hIvqt4q4cSSKyelWJq0uhq9dZ7yYxOiuxatSt2mQ1haUco6KxnQ8a6cV8oevJmf8dWxmiqEw2IOCbBB3PrXiqZPDB1Wz27LXRZjr-TTuC4ci0xxTB8d6bWt8WeKj47_pYuatRQOmYZDyxh9Q-QxRzkuRJYdLabRMYVzxKT2RjnC-l6YoScF_JP3mxIo8kD3tP53T-P0Jt9JmJVQG6KGcpIn3gi279Vym5EsuSRsR-RtsjMLDs1mH3kAea8IeAd2C1kuH7YrGT3U6_JtLJHoec5NpraSf5tKdN-69_FYiK4P-VPn0Wrww9CuL_9e9rut99KVU7YhOl9IEyGVil50f4xZzPuay8yzHH2BNuFlqbz4enMZhbWsUzhdv4R4KHXFfNxCqI5poVNTltQzDmcNUhQ7JcFaasNN1QH9skbUt5dMAEhEeYWLpbSjuo1mIvl6kH6PjYbu48G5cA5RBQQvhrVPZxLHn4AmHkgKTdyZtJDbNtUp9RuOKhvjCLmoc9Oc4Fd3hQV1MESwh6DXVI0ZJ51lZhInGiUWkD-rEeHixdz60j4ba5xmsRR5UsqgF-mph30UjQBJVsgdIaVAy9AL5TExUxUWXKthQA5P0v5w_kGV0CDcxsf7-wzPTSejNGmA9KfZL1Mna9QgigO1L_gTL6iZzdGuGNbUNpv9d00bbXx_lOE3rZcMicrGDfhR9EeaSr-MQk7QkMTx5hr_jBuhqweTW-1GTqXrjXDvRqo8MJQAmD6SzWNSMf6603q-fmvXCcndDU2I8NrBoFMMv2OYqVSduYCEpxXN10xxXPKsk4jLRVC6o_TGQzxowWeWQ0PAh4js2nwXShJrwBvth9RniUbkJQZNe-a9UNhQaFVHFMS76MxMrLKvvQtTp1zLhArQRR-Fz0QxgRXoddtUhMaCIsQfV0Qf34RuaM3_m2Zq_F1WLVSSQfje8qDNfoOoUWC_UlBqJkrrd3O1pq1g78fM4kUH_w7ETLyGCr6aQblieBbQT4jKSk4gzxBsK_5YlhutSfgKjfZ90xO-c9FmcVi022v3xHo5twFOpsM0hSzPQ_q0PQoZHyq5WPmoxHwAfsSr6VnuGgxqfg9Y1i35IZzqBfiS6p6wFXGm1zivlMqWMlOsbb5D9_jiT4_BXXj9NmcrPu8dh2WzItmy5AV9w0Nur0P3IfeSVfLTa_moDmlDuWOzJKpfI8O_5ITIM78pLM1bULSnO_JyAbGry-jRXFwSEyZq3mXrBLfUzwcIlN3b9D1X7q3an6PZqDlk3RsGdxzt8bDS4v5ojISwNwyDCt-w88ZV0Ipx9yvZlZod-oElXWgD9RUP7v4OCiZOnccWRoVrKnHfPmWrqt2RZ40lenVWayFbcBp9D0qoTckV2dVgqEcJ2e-DRX2Ki_Huxc_fh-qbYPlqv4KB9_Qo70elvbUoPncjI6jHj6t33htjX1XBRFwI-_lnfebc7GGSxoAGZsGzSgI0lp9rLl8u5JoqPYIh5t50wX-s7X8nciNHyYpv6hKdXKrLVM9pE-vqKeqEI8JaVp61ePsZ3C-R_jd9wlKzNRvw-5jU9mhI5PdrFtOAANjUlFsE8oNQCpHEjTPiNeK&opi=122715837)

**#include <net-snmp/session_api.h>**

**void snmp_sess_init(struct snmp_session *** *session* **);**

**void *snmp_sess_open(struct snmp_session *** *session* **);**

**struct snmp_session *snmp_sess_session(void *** *handle* **);**

**int snmp_sess_send(void *** *handle* **, struct snmp_pdu *** *pdu* **);**

**int snmp_sess_async_send(void *** *handle* **,  
struct snmp_pdu *** *pdu* **,  
snmp_callback** *callback* **,  
void *** *callbackData* **);**

**int snmp_sess_select_info(void *** *handle* **,  
int *** *numfds* **, fd_set *** *fdset* **,  
struct timeval *** *timeout* **,  
int *** *block* **);**

**int snmp_sess_read(void *** *handle* **, fd_set *** *fdset* **);**

**void snmp_sess_timeout(void *** *handle* **);**

**int snmp_sess_close(void *** *handle* **);**

**void snmp_sess_error(void *** *handle* **, int *** *pcliberr* **,  
int *** *psnmperr* **, char **** *pperrstring* **);**

## Description

These functions define a subset of the API that can be used to manage single SNMP sessions in a multi-threaded application. Except for **snmp_sess_session()** , these functions are single session versions of the traditional SNMP library API.

Note that these functions use an opaque pointer ( *handle* in the above prototypes) to identify a single session in lieu of a *session* pointer (as in the traditional API).

**snmp_sess_init()** prepares a struct snmp_session that sources transport characteristics and common information that will be used for a set of SNMP transactions. After this structure is passed to **snmp_sess_open()** to create an SNMP session, the structure is no longer used. Instead the opaque pointer returned by **snmp_sess_open()** is used to refer to that session henceforth.

SNMP sessions that are created with **snmp_sess_open()** are not affected by, and SHOULD NOT BE USED WITH, **snmp_select_info()** , **snmp_read()** , **snmp_timeout()** nor **snmp_close()** . Rather the equivalent single session functions described here should be used.

**snmp_sess_init()** and **snmp_sess_open()** each take as input a pointer to a struct snmp_session object. This structure contains information for a set of transactions that will share similar transport characteristics. **snmp_sess_session()** takes the opaque session handle and returns a pointer to its associated struct snmp_session.

**snmp_sess_send()** and **snmp_sess_async_send()** each take a *pdu* parameter, which points to a struct snmp_pdu object containing information that describes a transaction that will be performed over an open session.

Consult snmp_api.h for the definitions of these structures.

**snmp_sess_select_info()** , **snmp_sess_read()** and **snmp_sess_timeout()** provide an interface for the use of the **[select](https://linux.die.net/man/2/select)** (2) system call so that SNMP transactions for a single session can occur asynchronously.

**snmp_sess_select_info()** is passed the information that would have been passed to **[select](https://linux.die.net/man/2/select)** (2) in the absence of SNMP. For example, this might include file descriptors associated with the main loop of a graphical application. This information is modified so that SNMP will get the service it requires from the call to **[select](https://linux.die.net/man/2/select)** (2). In this case, *numfds* , *fdset* and *timeout* correspond to the *nfds* , *readfds* and *timeout* arguments to **[select](https://linux.die.net/man/2/select)** (2) respectively. The only exception is that timeout must ALWAYS point to an allocated (but perhaps uninitialized) *struct timeval* (it cannot be NULL as for **[select](https://linux.die.net/man/2/select)** (2)). If *timeout* would have been passed as NULL, *block* is instead set to true, and *timeout* is treated as undefined. This same rule applies upon return from **snmp_select_info()** .

After calling **snmp_sess_select_info() , select** (2) should be called with the returned data. When it returns, **snmp_sess_read()** should then be called with the *fd_set* returned from **[select](https://linux.die.net/man/2/select)** (2). This will read any input from this session's SNMP socket. If **[select](https://linux.die.net/man/2/select)** (2) times out (that is, it returns zero), **snmp_sess_timeout()** should be called to see if a timeout has occurred on the SNMP session.

## Diagnostics

Error return status from **snmp_sess_open()** is indicated by return of a NULL pointer. Error return status from **snmp_sess_close()** and **snmp_sess_send()** is indicated by a return value of 0. A successful status will return 1.

Further information can be obtained by using **snmp_sess_error()** to see what type of error has occurred. This function returns the SNMP *snmp_errno* variable, the value of the system *errno* variable, and a string interpretation of both variables. The string must be freed after use by the caller.

For errors returned by **snmp_sess_open()** , use the corresponding function **snmp_error()** instead of **snmp_sess_error()** .

Consult snmp_api.h for the complete set of SNMP library error values. The SNMP library error value *snmperr* can be one of the following values:

SNMPERR_GENERR

A generic error occurred.

SNMPERR_BAD_LOCPORT

The local port was bad because it had already been allocated or permission was denied.

SNMPERR_BAD_ADDRESS

The host name or address given was not useable.

SNMPERR_BAD_SESSION

The specified session was not open.

SNMPERR_TOO_LONG

SNMPERR_NO_SOCKET

SNMPERR_V2_IN_V1

SNMPERR_V1_IN_V2

SNMPERR_BAD_REPEATERS

SNMPERR_BAD_REPETITIONS

SNMPERR_BAD_ASN1_BUILD

SNMPERR_BAD_SENDTO

SNMPERR_BAD_RCVFROM

SNMPERR_BAD_PARSE

SNMPERR_BAD_VERSION

SNMPERR_BAD_COMMUNITY

SNMPERR_NOAUTH_DESPRIV

SNMPERR_ABORT

SNMPERR_UNKNOWN_PDU

SNMPERR_TIMEOUT

## See Also

**[select](https://linux.die.net/man/2/select)** (2), **[snmp_api](https://linux.die.net/man/3/snmp_api)** (3), **snmp_api.h**