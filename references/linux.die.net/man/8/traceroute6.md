---
title: traceroute6(8) - Linux man page
source: "https://linux.die.net/man/8/traceroute6"
---

# traceroute6(8) - Linux man page

## Name

traceroute - print the route packets trace to network host

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNOWE1fWV9HdHBRREZRazlSQWdkaXhjSFVRGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiazszw-v____8BMJrOzPACOAFAAUgAUAEStQcKpgdodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN0Zm16VThxcHBCTURJVUFaRUdZakJSeGxzbVE3Z1d1LVBtUHVFRUM1WU53MllaMmJzclB2eUFhUDBWTGxsS2NFNU03MFhpNEctUndYa0JuV2VhaXVEX0ZxaXEwSERqMmNQNWs4TDZkT0VFMk5CZUlrTU53NVh3Y3ZZZDZ5bF9aMDEzX1NGbXlCNlR5cTA3TWRCUFNtZElST283dlFnQzFxNTdYcTk1c2xQWlN4c0E2RnR5MnI5WjN0MzdreFF3ZDVDbU5QS1ZPRDlzeEFmTTF6cWd1OVEmc2FpPUFNZmwtWVR4WnVnZXV3aWwwM0RpUXc3SzUxTGk3SUVoeW9ZS3dlY3FOdE50azU3Z040UkZBSlNfTHdCSTh1UzlsRnplZHdUbEJBNmRONmpib29LZkJnVjltWFRGa1lHMWpYUDhRQjJ0TXFhQU9tdHRVZVZQWXMyeks1Ujg5TXNKRVhhQmNvbWZiazFnSzlrcG1uMlc1cEFoZllsdldMMWxCZXJhYjRVQVRvVEVhVXNpblpHXzhfd0h4OFd3UDBKVFJGeElGSmRjZlRYUVcwOWRWNlJ4NkpNTjdHY0lGYXVtNUhRUkRxSjVDVUtzSTFxaWxHYUFBR0luclNrUjltR3dmMWhCQndva0lGaDRoZUZSdFhwSkxnMkhoSGN0MUdiX056LWVsYXNnM1JQQzFaRFUxYmwySjk4ZWw0Ny0zTW5kanJSUWdadms0U0VVJnNpZz1DZzBBcktKU3pQSkFKbHZMOTJFd0VBRSZjaWQ9Q0FRUzBRRUFCYXVnZlJ1LXB0cC1NdkhFNEpmNU1IaTJjSG8yX3NLektrM1o3ZFBRTUw4eW1xUnFWZDJ1eFdRNF96SllKNjhlTlhEQ2UxNkc2ekVPcUloaTVPOV9Pd2xxYVZnRi1aemJoMDRHSS1zOTdnWFhvM2VCUXVqY0Z2ajJSTkdsY3VKRjJZNFN4SmpLUTN6WUpadXFwSmhudFk5T3lkeWFIaUpGSWR2dFZTS2diQlk5RE9Kd1J6MExUVmR3ZWpKbE1jZzl1RWdBY2NIbVYtcWRYS18wbl9udVFTODF3NnN3UDZsSnJVVU93UFZPdk92VjMzQWdnTXJGbFl0eVhEWDdZUG9wLWF1OTRyeXZPTXFFbkVxZFYybm5meGdCEgAaACABKAAwBDgAGh4KGkNOWE1fWV9HdHBRREZRazlSQWdkaXhjSFVREAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="noir-square" lang="zh-cn" data-creative-load-listener="">[加速网速 流畅  
体验](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CwLpXcJQEatXUFYn6kPIPi6-ciAWEv_CChwGvkY6R8RXL8evh2g4QASCHifUBYJ3B3oHYBaAB0Ov-sQHIAQGpAgwFqlm1prM-qAMByAPLBKoE6QFP0LNdhjWJ3SL2J9XxlvJVQlHwE3E3tu7U00UESb6aH9r1moWgdgCh-sjXD9JmZWcHhJfRTg3KYabIY1OemvkBFGFI9AV9oEx2f7kHNxpOUUHEKvrKfEC9AUD2AxMz99POfhfU336m1hIP7vywM-bNnH3b_EdpXKbqIbUDB749lYrYAxpfwQsrTPJnaT8a2eB67bFzeUimQLhgq7lMRVaqTdoG1RBlteZU41yVU40U3eIRHgTvVdy-bR2FYZ7F5ZbqXDgEASXAX5aUUYdL-TvoR2kakWt34nrDdYq8zLFMgn9VFBIICGgMwMAEn-uK-8sFiAX5yq3wV4AHmJSBzgKoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WM60_Y_GtpQDsQnJw7EaBN7R8IAKAZgLAcgLAaIMCCoGCgSW4rECqg0CQ07IDQHqDRMI5tH9j8a2lAMVCT1ECB2LFwdR8A0CiA4JsA757IbwGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAg0vBAEgoxODYyNzc5NjQyGAGyGAkSArtPGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI1cz9j8a2lAMVCT1ECB2LFwdREAEYASAAEgIIRPD_BwE&num=1&cid=CAQS0QEABaugfRu-ptp-MvHE4Jf5MHi2cHo2_sKzKk3Z7dPQML8ymqRqVd2uxWQ4_zJYJ68eNXDCe16G6zEOqIhi5O9_OwlqaVgF-Zzbh04GI-s97gXXo3eBQujcFvj2RNGlcuJF2Y4SxJjKQ3zYJZuqpJhntY9OydyaHiJFIdvtVSKgbBY9DOJwRz0LTVdwejJlMcg9uEgAccHmV-qdXK_0n_nuQS81w6swP6lJrUUOwPVOvOvV33AggMrFlYtyXDX7YPop-au94ryvOMqEnEqdV2nnfxgB&sig=AOD64_1yEETpwQag5VjIquQAizHvilZuoA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://iproyal.cn/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3Dpmax_ch%26utm_term%3Dall_pages%26utm_device%3Ddesk%26utm_term%3D%26utm_campaign%3D%255BCo:WW%255D%255B%255BT:1%255D%255BLN:CH%255D%255BCT:Pmax%255D%26utm_source%3Dadwords%26utm_medium%3Dppc%26hsa_acc%3D3719166282%26hsa_cam%3D23589484732%26hsa_grp%3D%26hsa_ad%3D%26hsa_src%3Dx%26hsa_tgt%3D%26hsa_kw%3D%26hsa_mt%3D%26hsa_net%3Dadwords%26hsa_ver%3D3%26gad_source%3D5%26gad_campaignid%3D23589512569%26gclid%3DEAIaIQobChMI1cz9j8a2lAMVCT1ECB2LFwdREAEYASAAEgIIRPD_BwE)[我们的合作伙伴遍布全球,资深技术  
团队24/7实时服务,全球195个国家  
拥有超过3400万IP,](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CwLpXcJQEatXUFYn6kPIPi6-ciAWEv_CChwGvkY6R8RXL8evh2g4QASCHifUBYJ3B3oHYBaAB0Ov-sQHIAQGpAgwFqlm1prM-qAMByAPLBKoE6QFP0LNdhjWJ3SL2J9XxlvJVQlHwE3E3tu7U00UESb6aH9r1moWgdgCh-sjXD9JmZWcHhJfRTg3KYabIY1OemvkBFGFI9AV9oEx2f7kHNxpOUUHEKvrKfEC9AUD2AxMz99POfhfU336m1hIP7vywM-bNnH3b_EdpXKbqIbUDB749lYrYAxpfwQsrTPJnaT8a2eB67bFzeUimQLhgq7lMRVaqTdoG1RBlteZU41yVU40U3eIRHgTvVdy-bR2FYZ7F5ZbqXDgEASXAX5aUUYdL-TvoR2kakWt34nrDdYq8zLFMgn9VFBIICGgMwMAEn-uK-8sFiAX5yq3wV4AHmJSBzgKoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WM60_Y_GtpQDsQnJw7EaBN7R8IAKAZgLAcgLAaIMCCoGCgSW4rECqg0CQ07IDQHqDRMI5tH9j8a2lAMVCT1ECB2LFwdR8A0CiA4JsA757IbwGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAg0vBAEgoxODYyNzc5NjQyGAGyGAkSArtPGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI1cz9j8a2lAMVCT1ECB2LFwdREAEYASAAEgIIRPD_BwE&num=1&cid=CAQS0QEABaugfRu-ptp-MvHE4Jf5MHi2cHo2_sKzKk3Z7dPQML8ymqRqVd2uxWQ4_zJYJ68eNXDCe16G6zEOqIhi5O9_OwlqaVgF-Zzbh04GI-s97gXXo3eBQujcFvj2RNGlcuJF2Y4SxJjKQ3zYJZuqpJhntY9OydyaHiJFIdvtVSKgbBY9DOJwRz0LTVdwejJlMcg9uEgAccHmV-qdXK_0n_nuQS81w6swP6lJrUUOwPVOvOvV33AggMrFlYtyXDX7YPop-au94ryvOMqEnEqdV2nnfxgB&sig=AOD64_1yEETpwQag5VjIquQAizHvilZuoA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://iproyal.cn/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3Dpmax_ch%26utm_term%3Dall_pages%26utm_device%3Ddesk%26utm_term%3D%26utm_campaign%3D%255BCo:WW%255D%255B%255BT:1%255D%255BLN:CH%255D%255BCT:Pmax%255D%26utm_source%3Dadwords%26utm_medium%3Dppc%26hsa_acc%3D3719166282%26hsa_cam%3D23589484732%26hsa_grp%3D%26hsa_ad%3D%26hsa_src%3Dx%26hsa_tgt%3D%26hsa_kw%3D%26hsa_mt%3D%26hsa_net%3Dadwords%26hsa_ver%3D3%26gad_source%3D5%26gad_campaignid%3D23589512569%26gclid%3DEAIaIQobChMI1cz9j8a2lAMVCT1ECB2LFwdREAEYASAAEgIIRPD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CwLpXcJQEatXUFYn6kPIPi6-ciAWEv_CChwGvkY6R8RXL8evh2g4QASCHifUBYJ3B3oHYBaAB0Ov-sQHIAQGpAgwFqlm1prM-qAMByAPLBKoE6QFP0LNdhjWJ3SL2J9XxlvJVQlHwE3E3tu7U00UESb6aH9r1moWgdgCh-sjXD9JmZWcHhJfRTg3KYabIY1OemvkBFGFI9AV9oEx2f7kHNxpOUUHEKvrKfEC9AUD2AxMz99POfhfU336m1hIP7vywM-bNnH3b_EdpXKbqIbUDB749lYrYAxpfwQsrTPJnaT8a2eB67bFzeUimQLhgq7lMRVaqTdoG1RBlteZU41yVU40U3eIRHgTvVdy-bR2FYZ7F5ZbqXDgEASXAX5aUUYdL-TvoR2kakWt34nrDdYq8zLFMgn9VFBIICGgMwMAEn-uK-8sFiAX5yq3wV4AHmJSBzgKoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WM60_Y_GtpQDsQnJw7EaBN7R8IAKAZgLAcgLAaIMCCoGCgSW4rECqg0CQ07IDQHqDRMI5tH9j8a2lAMVCT1ECB2LFwdR8A0CiA4JsA757IbwGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAg0vBAEgoxODYyNzc5NjQyGAGyGAkSArtPGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI1cz9j8a2lAMVCT1ECB2LFwdREAEYASAAEgIIRPD_BwE&num=1&cid=CAQS0QEABaugfRu-ptp-MvHE4Jf5MHi2cHo2_sKzKk3Z7dPQML8ymqRqVd2uxWQ4_zJYJ68eNXDCe16G6zEOqIhi5O9_OwlqaVgF-Zzbh04GI-s97gXXo3eBQujcFvj2RNGlcuJF2Y4SxJjKQ3zYJZuqpJhntY9OydyaHiJFIdvtVSKgbBY9DOJwRz0LTVdwejJlMcg9uEgAccHmV-qdXK_0n_nuQS81w6swP6lJrUUOwPVOvOvV33AggMrFlYtyXDX7YPop-au94ryvOMqEnEqdV2nnfxgB&sig=AOD64_1yEETpwQag5VjIquQAizHvilZuoA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://iproyal.cn/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3Dpmax_ch%26utm_term%3Dall_pages%26utm_device%3Ddesk%26utm_term%3D%26utm_campaign%3D%255BCo:WW%255D%255B%255BT:1%255D%255BLN:CH%255D%255BCT:Pmax%255D%26utm_source%3Dadwords%26utm_medium%3Dppc%26hsa_acc%3D3719166282%26hsa_cam%3D23589484732%26hsa_grp%3D%26hsa_ad%3D%26hsa_src%3Dx%26hsa_tgt%3D%26hsa_kw%3D%26hsa_mt%3D%26hsa_net%3Dadwords%26hsa_ver%3D3%26gad_source%3D5%26gad_campaignid%3D23589512569%26gclid%3DEAIaIQobChMI1cz9j8a2lAMVCT1ECB2LFwdREAEYASAAEgIIRPD_BwE)[IPRoyal](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CwLpXcJQEatXUFYn6kPIPi6-ciAWEv_CChwGvkY6R8RXL8evh2g4QASCHifUBYJ3B3oHYBaAB0Ov-sQHIAQGpAgwFqlm1prM-qAMByAPLBKoE6QFP0LNdhjWJ3SL2J9XxlvJVQlHwE3E3tu7U00UESb6aH9r1moWgdgCh-sjXD9JmZWcHhJfRTg3KYabIY1OemvkBFGFI9AV9oEx2f7kHNxpOUUHEKvrKfEC9AUD2AxMz99POfhfU336m1hIP7vywM-bNnH3b_EdpXKbqIbUDB749lYrYAxpfwQsrTPJnaT8a2eB67bFzeUimQLhgq7lMRVaqTdoG1RBlteZU41yVU40U3eIRHgTvVdy-bR2FYZ7F5ZbqXDgEASXAX5aUUYdL-TvoR2kakWt34nrDdYq8zLFMgn9VFBIICGgMwMAEn-uK-8sFiAX5yq3wV4AHmJSBzgKoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WM60_Y_GtpQDsQnJw7EaBN7R8IAKAZgLAcgLAaIMCCoGCgSW4rECqg0CQ07IDQHqDRMI5tH9j8a2lAMVCT1ECB2LFwdR8A0CiA4JsA757IbwGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAg0vBAEgoxODYyNzc5NjQyGAGyGAkSArtPGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI1cz9j8a2lAMVCT1ECB2LFwdREAEYASAAEgIIRPD_BwE&num=1&cid=CAQS0QEABaugfRu-ptp-MvHE4Jf5MHi2cHo2_sKzKk3Z7dPQML8ymqRqVd2uxWQ4_zJYJ68eNXDCe16G6zEOqIhi5O9_OwlqaVgF-Zzbh04GI-s97gXXo3eBQujcFvj2RNGlcuJF2Y4SxJjKQ3zYJZuqpJhntY9OydyaHiJFIdvtVSKgbBY9DOJwRz0LTVdwejJlMcg9uEgAccHmV-qdXK_0n_nuQS81w6swP6lJrUUOwPVOvOvV33AggMrFlYtyXDX7YPop-au94ryvOMqEnEqdV2nnfxgB&sig=AOD64_1yEETpwQag5VjIquQAizHvilZuoA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://iproyal.cn/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3Dpmax_ch%26utm_term%3Dall_pages%26utm_device%3Ddesk%26utm_term%3D%26utm_campaign%3D%255BCo:WW%255D%255B%255BT:1%255D%255BLN:CH%255D%255BCT:Pmax%255D%26utm_source%3Dadwords%26utm_medium%3Dppc%26hsa_acc%3D3719166282%26hsa_cam%3D23589484732%26hsa_grp%3D%26hsa_ad%3D%26hsa_src%3Dx%26hsa_tgt%3D%26hsa_kw%3D%26hsa_mt%3D%26hsa_net%3Dadwords%26hsa_ver%3D3%26gad_source%3D5%26gad_campaignid%3D23589512569%26gclid%3DEAIaIQobChMI1cz9j8a2lAMVCT1ECB2LFwdREAEYASAAEgIIRPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVjzIdiYU5o1cun_IGsIZW0-ZvCnRfLL0UvswngEU9uqbU8jCB5fRGBzlXvz2W-EGm_52G2yJNmL_xt1N6PeQlIAYZWoa62ulM0Gxcu_z6b-gb8x7CkG2JU2cky_1kXfHMfbduFP7wAAJwyYaxvpDs1lUx7A-K8NNoXKpMyriI8ZRvaGD1bNXwZY-TV62FzI_tTIw5ZvmFm3UJ5SE190Xa_f3rVuo4GT3ILWvjcYfUE1fcEJde4aP3ZduJDFdKB5_BqzH7rh6Tm0lEAPboYwLk2hfUSUtUN4fmxbPcsdVwsBsr-0mZfZY6ADNCQrmM4Ohl85xAJtNq_oL2KJ0Pq6cdeQLJrV4vN2wNtza7PD-Y_iGI9Z5a_4o6lDzPiHy9_LMvdPFf_7Dyj_u60zoGDlD7mRu6a-r3H7DzkTV-TpTbWp8baNM7dkIbuvvWr8tZXbwnt7i6y8txDwC1WcnGltMNzsjVwmw8-_ygjbziC_dmNYCCEeI1OjB7Iuv9Qdjm1VxzXLaCAX1lae6y_GiYOFi05CrUdhxDdTmM1JGzp4G4C0lFAbiRm-8nycnS0GzfYkn8uoTbdb9kn3B9HvN7XO4cUB7a_AdF1DY771NAqnCWRtK4NfIGbwWkHncwSPcj2M4CwK-Dz7wCHsDqwkSCKuJ1jivh6sS53cqGuwy80uidPGKabL-1zMjVQPbnWpOtubzQwJo1fOHMssCJji9iQhfdaWSSI_Z1YXACySfIrd4LDWmzSpm9ENYqlT3SGfpNJL1C5IW2W5DZpvAuda61Z9uz1ivzZJjE85o0XzgGIUKSzxYfCS8uz-kUr5Vr_j8czZWsEIA0eNxGHKLIeoTL4Ta2LZgaZBHNKhiT0jHvL4dy-pmMJrNIHlGEe2o0ykC0aagZ9aOARDWkRT9FNF-RZ_5rYex-eT_QXEpczz3FI7YE1aZ1NpCw_346UjKuVc5v-Osiq5q3mzwt2aPioTHNmXhmV9-U3-TbzOc9q5hIiywFTYOjCB3DOhiCPyULSzSGlDdfxlwXahHtsB9TUAWdv-Kwa7Wck39lVEjppbX0FJgtbyPPgWV4wEGWi2XRkdwNu5NuA2CfWsvjg793JeaDeQ55C0oAwvNXiwKOgUBvlXHfWO0TRfu-fOswpQV_sVCfxnzPX1glAopzOaMTWNRZczQOFxWmE7d7vGacV-ftNsveuqMgeLfqBeD1goxmVRw87Zc_89aTbfdzvp3AmsD3eI44aV3KrpLsxBDIiEtOL3_zpZrRgUZ67dlObNlQ_o_yCyPkuVKtVXp_AD3cNI2ZVuuDKsjB2MUhNu1HczqV3Qb_43-k1tjuicbEAJ_bH4CoDmy4CMnZMu54Qt9eGDjbC2G2iSgjjUPcFIZ0IocPkYmY3YT_M2m1iP1V1GYRvs7B2qqeu5JoK7gPZzcIZpoIAho40EO9KK85oVBrNPTLe-IxHueMh7ZEMPJ967v3zGq7iaiyh4nvQUojlK8eZ0NglZQ_F19ri6rNpXMJQ4nLuep-4SS87uuOvU6fGS4l5uCIP27Ok-2TR_bCu9wwIF65DEd5PeKoTb-BGrdF_fmqH6lgIR9o2z_Ei80QeDa30v0O6d3T6WI5AWJr9V21x7eVqpa8pj3KOw_N91rGSBucWSJNcx--mbq-mJS1mENNwx3yHIPkVCwDpwjkz8bcYIykJFw6xO-reoS3_-MUkT5fw-j5UT8iFTOWcq5zl-mK9yyFInfjn414U5AIMwGvixIfvf_XuccU8zRzfZVXAFMbSshWf4IWvYzLj440Ee6CkbPoy2wjTVt2UhPzminrBwATm3N2YThrN22OrzyWuYBzsr3MSLiNGAoj14btw89OOUV13fsJ1810RGy0XOu9WzeUG-SzKl3SrqlxPYpiHVsalHZklBdTP_SUwwgS0qw54ngU3aEUii6MeGFojvbllSJv4wkSich63w2ZF97vhfu_M7YkSQ0eTYh6lifqj40-Lp5E1UJXSiY9TWTWxw9B_jcc9oCDg8QLN3XnbzMP1pYysqtId61TahJp7tV3MWA62ak6jgHLVvt9NWtGVW0dv309azAm5A5Ip7gMzqot8zillgy6oYjJGvloD9RarVkOhmArA9gLXVkOZCJJCvvh91WNjWIrjVj7xzsALGLoLt25DMXIdN8tSKU8WE-BEt4G-t13XMdBxcsfIablawh6FW-jxu-A1dNrP9povi8BxQl7Mi0GQOiI_SLkpL0XTEvBQW8IZGaqu6geAobwqxkE2hiHflonBrjW1JifbNd0NqqWr0rNFptHgSezYSrdiGVKK6OGzsGfQdaU2cBjZSvQ72QcbSWtmMgoeAFS41a583ZLPaMvu-Ak74w4785njjcIUpXXR91Q0XfZAy05j9__dHLp7rFu8YR8bfOImLGz_Ny9_1PZotMMJvhAOdJJHUmKqEEbvDu5BFOKL6DFDdhDE9jIaYz2NKfNXFx6mTUNfLvWxDjEqgw&opi=122715837)

**traceroute** [ **-46dFITUnreAV** ] [ **-f first_ttl** ] [ **-g gate,...** ]

: [ **-i device** ] [ **-m max_ttl** ] [ **-p port** ] [ **-s src_addr** ]
: [ **-q nqueries** ] [ **-N squeries** ] [ **-t tos** ]
: [ **-l flow_label** ] [ **-w waittime** ] [ **-z sendwait** ]
: [ **-UL** ] [ **-P proto** ] [ **--sport=port** ] [ **-M method** ] [ **-O mod_options** ]
: [ **--mtu** ] [ **--back** ]
: **host** [ **packet_len** ]

**traceroute6** [ *options* ]

## Description

*traceroute* tracks the route packets taken from an IP network on their way to a given host. It utilizes the IP protocol's time to live (TTL) field and attempts to elicit an ICMP TIME_EXCEEDED response from each gateway along the path to the host.

*traceroute6* is equivalent to *traceroute* **-6**

The only required parameter is the name or IP address of the destination **host** . The optional **packet_len** 'gth is the total size of the probing packet (default 60 bytes for IPv4 and 80 for IPv6). The specified size can be ignored in some situations or increased up to a minimal value.

This program attempts to trace the route an IP packet would follow to some internet host by launching probe packets with a small ttl (time to live) then listening for an ICMP "time exceeded" reply from a gateway. We start our probes with a ttl of one and increase by one until we get an ICMP "port unreachable" (or TCP reset), which means we got to the "host", or hit a max (which defaults to 30 hops). Three probes (by default) are sent at each ttl setting and a line is printed showing the ttl, address of the gateway and round trip time of each probe. The address can be followed by additional information when requested. If the probe answers come from different gateways, the address of each responding system will be printed. If there is no response within a 5.0 seconds (default), an "*" (asterisk) is printed for that probe.

After the trip time, some additional annotation can be printed: **!H** , **!N** , or **!P** (host, network or protocol unreachable), **!S** (source route failed), **!F** (fragmentation needed), **!X** (communication administratively prohibited), **!V** (host precedence violation), **!C** (precedence cutoff in effect), or **!<num>** (ICMP unreachable code <num>). If almost all the probes result in some kind of unreachable, traceroute will give up and exit.

We don't want the destination host to process the UDP probe packets, so the destination port is set to an unlikely value (you can change it with the **-p** flag). There is no such a problem for ICMP or TCP tracerouting (for TCP we use half-open technique, which prevents our probes to be seen by applications on the destination host).

In the modern network environment the traditional traceroute methods can not be always applicable, because of widespread use of firewalls. Such firewalls filter the "unlikely" UDP ports, or even ICMP echoes. To solve this, some additional tracerouting methods are implemented (including tcp), see **LIST OF AVAILABLE METHODS** below. Such methods try to use particular protocol and source/destination port, in order to bypass firewalls (to be seen by firewalls just as a start of allowed type of a network session).

## Options

**--help**

Print help info and exit.

**-4** , **-6**

Explicitly force IPv4 or IPv6 traceouting. By default, the program will try to resolve the name given, and choose the appropriate protocol automatically. If resolving a host name returns both IPv4 and IPv6 addresses, *traceroute* will use IPv4.

**-I**

Use ICMP ECHO for probes

**-T**

Use TCP SYN for probes

**-d**

Enable socket level debugging (when the Linux kernel supports it)

**-F**

Do not fragment probe packets. (For IPv4 it also sets DF bit, which tells intermediate routers not to fragment remotely as well).
: 
  Varying the size of the probing packet by the **packet_len** command line parameter, you can manually obtain information about the MTU of individual network hops. The **--mtu** option (see below) tries to do this automatically.
  
  Note, that non-fragmented features (like **-F** or **--mtu** ) work properly since the Linux kernel 2.6.22 only. Before that version, IPv6 was always fragmented, IPv4 could use the once the discovered final mtu only (from the route cache), which can be less than the actual mtu of a device.

**-f** *first_ttl*
: Specifies with what TTL to start. Defaults to 1.

**-g** *gateway*
: Tells traceroute to add an IP source routing option to the outgoing packet that tells the network to route the packet through the specified *gateway* (most routers have disabled source routing for security reasons). In general, several *gateway* 's is allowed (comma separated). For IPv6, the form of *num* **,** *addr* **,** *addr...* is allowed, where *num* is a route header type (default is type 2). Note the type 0 route header is now deprecated (rfc5095).

**-i** *interface*
: Specifies the interface through which *traceroute* should send packets. By default, the interface is selected according to the routing table.

**-m** *max_ttl*
: Specifies the maximum number of hops (max time-to-live value) *traceroute* will probe. The default is 30.

**-N** *squeries*
: Specifies the number of probe packets sent out simultaneously. Sending several probes concurrently can speed up *traceroute* considerably. The default value is 16.  
  Note that some routers and hosts can use ICMP rate throttling. In such a situation specifying too large number can lead to loss of some responses.

**-n**

Do not try to map IP addresses to host names when displaying them.
**-p** *port*
: For UDP tracing, specifies the destination port base *traceroute* will use (the destination port number will be incremented by each probe).  
  For ICMP tracing, specifies the initial icmp sequence value (incremented by each probe too).  
  For TCP specifies just the (constant) destination port to connect.

**-t** *tos*

For IPv4, set the Type of Service (TOS) and Precedence value. Useful values are 16 (low delay) and 8 (high throughput). Note that in order to use some TOS precendence values, you have to be super user.
: For IPv6, set the Traffic Control value.

**-w** *waittime*
: Set the time (in seconds) to wait for a response to a probe (default 5.0 sec).

**-q** *nqueries*
: Sets the number of probe packets per hop. The default is 3.

**-r**

Bypass the normal routing tables and send directly to a host on an attached network. If the host is not on a directly-attached network, an error is returned. This option can be used to ping a local host through an interface that has no route through it.
**-s** *source_addr*
: Chooses an alternative source address. Note that you must select the address of one of the interfaces. By default, the address of the outgoing interface is used.

**-z** *sendwait*
: Minimal time interval between probes (default 0). If the value is more than 10, then it specifies a number in milliseconds, else it is a number of seconds (float point values allowed too). Useful when some routers use rate-limit for icmp messages.

**-e**

Show ICMP extensions (rfc4884). The general form is *CLASS* **/** *TYPE* **:** followed by a hexadecimal dump. The MPLS (rfc4950) is shown parsed, in a form: **MPLS:L=** *label* **,E=** *exp_use* **,S=** *stack_bottom* **,T=** *TTL* (more objects separated by **/** ).

**-A**

Perform AS path lookups in routing registries and print results directly after the corresponding addresses.

**-V**

Print the version and exit.
There is a couple of additional options, intended for an advanced usage (another trace methods etc.):
**--sport** = *port*
: Chooses the source port to use. Implies **-N 1** . Normally source ports (if applicable) are chosen by the system.

**-M** *method*
: Use specified method for traceroute operations. Default traditional udp method has name *default* , icmp ( **-I** ) and tcp ( **-T** ) have names *icmp* and *tcp* respectively.  
  Method-specific options can be passed by **-O** . Most methods have their simple shortcuts, ( **-I** means **-M icmp** , etc).

**-O** *option*
: Specifies some method-specific option. Several options are separated by comma (or use several **-O** on cmdline). Each method may have its own specific options, or many not have them at all. To print information about available options, use **-O help** .

**-U**

Use UDP to particular destination port for tracerouting (instead of increasing the port per each probe). Default port is 53 (dns).

**-UL**

Use UDPLITE for tracerouting (default port is 53).
**-P** *protocol*
: Use raw packet of specified protocol for tracerouting. Default protocol is 253 (rfc3692).

**--mtu**

Discover MTU along the path being traced. Implies **-F -N 1** . New *mtu* is printed once in a form of **F=** *NUM* at the first probe of a hop which requires such *mtu* to be reached. (Actually, the correspond "frag needed" icmp message normally is sent by the previous hop).
: Note, that some routers might cache once the seen information on a fragmentation. Thus you can receive the final mtu from a closer hop. Try to specify an unusual *tos* by **-t** , this can help for one attempt (then it can be cached there as well).  
  See **-F** option for more info.

**--back**

Print the number of backward hops when it seems different with the forward direction. This number is guessed in assumption that remote hops send reply packets with initial ttl set to either 64, or 128 or 255 (which seems a common practice). It is printed as a negate value in a form of '-NUM' .

## List Of Available Methods

In general, a particular traceroute method may have to be chosen by **-M name** , but most of the methods have their simple cmdline switches (you can see them after the method name, if present).

**default**

The traditional, ancient method of tracerouting. Used by default.

Probe packets are udp datagrams with so-called "unlikely" destination ports. The "unlikely" port of the first probe is 33434, then for each next probe it is incremented by one. Since the ports are expected to be unused, the destination host normally returns "icmp unreach port" as a final response. (Nobody knows what happens when some application listens for such ports, though).

This method is allowed for unprivileged users.

**icmp -I**

Most usual method for now, which uses icmp echo packets for probes.  
If you can **[ping](https://linux.die.net/man/8/ping)** (8) the destination host, icmp tracerouting is applicable as well.

**tcp -T**

Well-known modern method, intended to bypass firewalls.  
Uses the constant destination port (default is 80, http).

If some filters are present in the network path, then most probably any "unlikely" udp ports (as for *default* method) or even icmp echoes (as for *icmp* ) are filtered, and whole tracerouting will just stop at such a firewall. To bypass a network filter, we have to use only allowed protocol/port combinations. If we trace for some, say, mailserver, then more likely **-T -p 25** can reach it, even when **-I** can not.

This method uses well-known "half-open technique", which prevents applications on the destination host from seeing our probes at all. Normally, a tcp syn is sent. For non-listened ports we receive tcp reset, and all is done. For active listening ports we receive tcp syn+ack, but answer by tcp reset (instead of expected tcp ack), this way the remote tcp session is dropped even without the application ever taking notice.

There is a couple of options for *tcp* method:
**syn,ack,fin,rst,psh,urg,ece,cwr**
: Sets specified tcp flags for probe packet, in any combination.

**flags** = *num*
: Sets the flags field in the tcp header exactly to *num* .

**ecn**

Send syn packet with tcp flags ECE and CWR (for Explicit Congestion Notification, rfc3168)
**sack,timestamps,window_scaling**
: Use the corresponding tcp header option in the outgoing probe packet.

**sysctl**

Use current sysctl ( */proc/sys/net/** ) setting for the tcp header options above and **ecn** . Always set by default, if nothing else specified.
**mss** = *num*
: Use value of *num* for maxseg tcp header option (when **syn** ).

Default options is **syn,sysctl** .

**tcpconn**

An initial implementation of tcp method, simple using **[connect](https://linux.die.net/man/2/connect)** (2) call, which does full tcp session opening. Not recommended for normal use, because a destination application is always affected (and can be confused).

**udp -U**

Use udp datagram with constant destination port (default 53, dns).  
Intended to bypass firewall as well.

Note, that unlike in *tcp* method, the correspond application on the destination host **always** receive our probes (with random data), and most can easily be confused by them. Most cases it will not respond to our packets though, so we will never see the final hop in the trace. (Fortunately, it seems that at least dns servers replies with something angry).

This method is allowed for unprivileged users.

**udplite -UL**

Use udplite datagram for probes (with constant destination port, default 53).

This method is allowed for unprivileged users.  
Options:
**coverage** = *num*
: Set udplite send coverage to *num* .

**raw -P proto**

Send raw packet of protocol *proto* .  
No protocol-specific headers are used, just IP header only.  
Implies **-N 1** .  
Options:
**protocol** = *proto*
: Use IP protocol *proto* (default 253).

## Notes

To speed up work, normally several probes are sent simultaneously. On the other hand, it creates a "storm of packages", especially in the reply direction. Routers can throttle the rate of icmp responses, and some of replies can be lost. To avoid this, decrease the number of simultaneous probes, or even set it to 1 (like in initial traceroute implementation), i.e. **-N 1**

The final (target) host can drop some of the simultaneous probes, and might even answer only the latest ones. It can lead to extra "looks like expired" hops near the final hop. We use a smart algorithm to auto-detect such a situation, but if it cannot help in your case, just use **-N 1** too.

For even greater stability you can slow down the program's work by **-z** option, for example use **-z 0.5** for half-second pause between probes.

If some hops report nothing for every method, the last chance to obtain something is to use **ping -R** command (IPv4, and for nearest 8 hops only).

## See Also

**[ping](https://linux.die.net/man/8/ping)** (8), **[ping6](https://linux.die.net/man/8/ping6)** (8), ****[tcpdump](https://linux.die.net/man/8/tcpdump)** (8), netstat** (8)

## Referenced By

**[tcptraceroute6](https://linux.die.net/man/8/tcptraceroute6)** (8), **[tracepath](https://linux.die.net/man/8/tracepath)** (8)