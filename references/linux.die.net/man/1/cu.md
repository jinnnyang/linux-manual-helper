---
title: "cu(1): Call up another system - Linux man page"
source: "https://linux.die.net/man/1/cu"
---

# cu(1) - Linux man page

## Name

cu - Call up another system

## Synopsis

**cu** [ options ] [ system | phone | "dir" ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=COUQjWY4BatWUPMmO_tMPjeSIwA-e4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByAPLBKoE3gFP0B3ak1LqsFxdytYwy8plJ8KEYbqOC8wnQHEhdUypRnAI158T-GjB2xr-rWmxG5iQyTPASvE33IxJWnSehwkweqkr9CdE4mJ0AyWdg6bcLGDOBxDxOozqfgcexVx9WSKvuAxR_tp7Y08kZroWannpQMR5sUtZCBCUwOo2J2YJJgoXZPpxOfSPFHROqLlbmfD-zSf5ykOPNJITWRP8d2KBH6wZBKSoD0L8D1sYLtkZ1icU0HpWWLp_SZmRn_3OYH1n8zHDGm7vqWhBM7RYMDOGA3VcFLl4aVXTUqrg3nbABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliBsu7y47CUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjmq_Ly47CUAxVJh38EHQ0yAvjwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOf4QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIlaXy8uOwlAMVSYd_BB0NMgL4EAEYASAAEgIdTfD_BwE&num=1&cid=CAQS0gEABaugfQrkY8tJoQN9-HOdNbS6xO7t3TaqOrjBvxaRmxMh5VcLawF66fpUEMAEEU2YEBZjFz0ojXnnsZNMj-o_QQHpMcQz2GhZiIecVh8YD2RGVVTMEk9PMq-TVcwOE5MfOiGcLup35UWzMoFYS5QtaV6oII3mM0y5WrTrTb2Vde6_nC6MMgucaraoOxtycsKaWs-JbSc9nGsagxASSaJTImVbXoTG0PJ1AnFSQ_qtkd2CCakWqBKmYdRt9WBl36UU35H5JEWg9NIpzgfyHhE1Zv4YAQ&sig=AOD64_0zR-ir78oGUtQ_D0hr4ozas9ojsw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIlaXy8uOwlAMVSYd_BB0NMgL4EAEYASAAEgIdTfD_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=COUQjWY4BatWUPMmO_tMPjeSIwA-e4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByAPLBKoE3gFP0B3ak1LqsFxdytYwy8plJ8KEYbqOC8wnQHEhdUypRnAI158T-GjB2xr-rWmxG5iQyTPASvE33IxJWnSehwkweqkr9CdE4mJ0AyWdg6bcLGDOBxDxOozqfgcexVx9WSKvuAxR_tp7Y08kZroWannpQMR5sUtZCBCUwOo2J2YJJgoXZPpxOfSPFHROqLlbmfD-zSf5ykOPNJITWRP8d2KBH6wZBKSoD0L8D1sYLtkZ1icU0HpWWLp_SZmRn_3OYH1n8zHDGm7vqWhBM7RYMDOGA3VcFLl4aVXTUqrg3nbABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliBsu7y47CUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjmq_Ly47CUAxVJh38EHQ0yAvjwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOf4QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIlaXy8uOwlAMVSYd_BB0NMgL4EAEYASAAEgIdTfD_BwE&num=1&cid=CAQS0gEABaugfQrkY8tJoQN9-HOdNbS6xO7t3TaqOrjBvxaRmxMh5VcLawF66fpUEMAEEU2YEBZjFz0ojXnnsZNMj-o_QQHpMcQz2GhZiIecVh8YD2RGVVTMEk9PMq-TVcwOE5MfOiGcLup35UWzMoFYS5QtaV6oII3mM0y5WrTrTb2Vde6_nC6MMgucaraoOxtycsKaWs-JbSc9nGsagxASSaJTImVbXoTG0PJ1AnFSQ_qtkd2CCakWqBKmYdRt9WBl36UU35H5JEWg9NIpzgfyHhE1Zv4YAQ&sig=AOD64_0zR-ir78oGUtQ_D0hr4ozas9ojsw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIlaXy8uOwlAMVSYd_BB0NMgL4EAEYASAAEgIdTfD_BwE)[天翼云-安全隔离版OpenClaw部署服务,低  
至8.8元/月](https://www.googleadservices.com/pagead/aclk?sa=L&ai=COUQjWY4BatWUPMmO_tMPjeSIwA-e4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByAPLBKoE3gFP0B3ak1LqsFxdytYwy8plJ8KEYbqOC8wnQHEhdUypRnAI158T-GjB2xr-rWmxG5iQyTPASvE33IxJWnSehwkweqkr9CdE4mJ0AyWdg6bcLGDOBxDxOozqfgcexVx9WSKvuAxR_tp7Y08kZroWannpQMR5sUtZCBCUwOo2J2YJJgoXZPpxOfSPFHROqLlbmfD-zSf5ykOPNJITWRP8d2KBH6wZBKSoD0L8D1sYLtkZ1icU0HpWWLp_SZmRn_3OYH1n8zHDGm7vqWhBM7RYMDOGA3VcFLl4aVXTUqrg3nbABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliBsu7y47CUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjmq_Ly47CUAxVJh38EHQ0yAvjwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOf4QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIlaXy8uOwlAMVSYd_BB0NMgL4EAEYASAAEgIdTfD_BwE&num=1&cid=CAQS0gEABaugfQrkY8tJoQN9-HOdNbS6xO7t3TaqOrjBvxaRmxMh5VcLawF66fpUEMAEEU2YEBZjFz0ojXnnsZNMj-o_QQHpMcQz2GhZiIecVh8YD2RGVVTMEk9PMq-TVcwOE5MfOiGcLup35UWzMoFYS5QtaV6oII3mM0y5WrTrTb2Vde6_nC6MMgucaraoOxtycsKaWs-JbSc9nGsagxASSaJTImVbXoTG0PJ1AnFSQ_qtkd2CCakWqBKmYdRt9WBl36UU35H5JEWg9NIpzgfyHhE1Zv4YAQ&sig=AOD64_0zR-ir78oGUtQ_D0hr4ozas9ojsw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIlaXy8uOwlAMVSYd_BB0NMgL4EAEYASAAEgIdTfD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=COUQjWY4BatWUPMmO_tMPjeSIwA-e4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByAPLBKoE3gFP0B3ak1LqsFxdytYwy8plJ8KEYbqOC8wnQHEhdUypRnAI158T-GjB2xr-rWmxG5iQyTPASvE33IxJWnSehwkweqkr9CdE4mJ0AyWdg6bcLGDOBxDxOozqfgcexVx9WSKvuAxR_tp7Y08kZroWannpQMR5sUtZCBCUwOo2J2YJJgoXZPpxOfSPFHROqLlbmfD-zSf5ykOPNJITWRP8d2KBH6wZBKSoD0L8D1sYLtkZ1icU0HpWWLp_SZmRn_3OYH1n8zHDGm7vqWhBM7RYMDOGA3VcFLl4aVXTUqrg3nbABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliBsu7y47CUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjmq_Ly47CUAxVJh38EHQ0yAvjwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOf4QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIlaXy8uOwlAMVSYd_BB0NMgL4EAEYASAAEgIdTfD_BwE&num=1&cid=CAQS0gEABaugfQrkY8tJoQN9-HOdNbS6xO7t3TaqOrjBvxaRmxMh5VcLawF66fpUEMAEEU2YEBZjFz0ojXnnsZNMj-o_QQHpMcQz2GhZiIecVh8YD2RGVVTMEk9PMq-TVcwOE5MfOiGcLup35UWzMoFYS5QtaV6oII3mM0y5WrTrTb2Vde6_nC6MMgucaraoOxtycsKaWs-JbSc9nGsagxASSaJTImVbXoTG0PJ1AnFSQ_qtkd2CCakWqBKmYdRt9WBl36UU35H5JEWg9NIpzgfyHhE1Zv4YAQ&sig=AOD64_0zR-ir78oGUtQ_D0hr4ozas9ojsw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIlaXy8uOwlAMVSYd_BB0NMgL4EAEYASAAEgIdTfD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=COUQjWY4BatWUPMmO_tMPjeSIwA-e4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByAPLBKoE3gFP0B3ak1LqsFxdytYwy8plJ8KEYbqOC8wnQHEhdUypRnAI158T-GjB2xr-rWmxG5iQyTPASvE33IxJWnSehwkweqkr9CdE4mJ0AyWdg6bcLGDOBxDxOozqfgcexVx9WSKvuAxR_tp7Y08kZroWannpQMR5sUtZCBCUwOo2J2YJJgoXZPpxOfSPFHROqLlbmfD-zSf5ykOPNJITWRP8d2KBH6wZBKSoD0L8D1sYLtkZ1icU0HpWWLp_SZmRn_3OYH1n8zHDGm7vqWhBM7RYMDOGA3VcFLl4aVXTUqrg3nbABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliBsu7y47CUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjmq_Ly47CUAxVJh38EHQ0yAvjwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOf4QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIlaXy8uOwlAMVSYd_BB0NMgL4EAEYASAAEgIdTfD_BwE&num=1&cid=CAQS0gEABaugfQrkY8tJoQN9-HOdNbS6xO7t3TaqOrjBvxaRmxMh5VcLawF66fpUEMAEEU2YEBZjFz0ojXnnsZNMj-o_QQHpMcQz2GhZiIecVh8YD2RGVVTMEk9PMq-TVcwOE5MfOiGcLup35UWzMoFYS5QtaV6oII3mM0y5WrTrTb2Vde6_nC6MMgucaraoOxtycsKaWs-JbSc9nGsagxASSaJTImVbXoTG0PJ1AnFSQ_qtkd2CCakWqBKmYdRt9WBl36UU35H5JEWg9NIpzgfyHhE1Zv4YAQ&sig=AOD64_0zR-ir78oGUtQ_D0hr4ozas9ojsw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIlaXy8uOwlAMVSYd_BB0NMgL4EAEYASAAEgIdTfD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=COUQjWY4BatWUPMmO_tMPjeSIwA-e4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByAPLBKoE3gFP0B3ak1LqsFxdytYwy8plJ8KEYbqOC8wnQHEhdUypRnAI158T-GjB2xr-rWmxG5iQyTPASvE33IxJWnSehwkweqkr9CdE4mJ0AyWdg6bcLGDOBxDxOozqfgcexVx9WSKvuAxR_tp7Y08kZroWannpQMR5sUtZCBCUwOo2J2YJJgoXZPpxOfSPFHROqLlbmfD-zSf5ykOPNJITWRP8d2KBH6wZBKSoD0L8D1sYLtkZ1icU0HpWWLp_SZmRn_3OYH1n8zHDGm7vqWhBM7RYMDOGA3VcFLl4aVXTUqrg3nbABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliBsu7y47CUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjmq_Ly47CUAxVJh38EHQ0yAvjwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOf4QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIlaXy8uOwlAMVSYd_BB0NMgL4EAEYASAAEgIdTfD_BwE&num=1&cid=CAQS0gEABaugfQrkY8tJoQN9-HOdNbS6xO7t3TaqOrjBvxaRmxMh5VcLawF66fpUEMAEEU2YEBZjFz0ojXnnsZNMj-o_QQHpMcQz2GhZiIecVh8YD2RGVVTMEk9PMq-TVcwOE5MfOiGcLup35UWzMoFYS5QtaV6oII3mM0y5WrTrTb2Vde6_nC6MMgucaraoOxtycsKaWs-JbSc9nGsagxASSaJTImVbXoTG0PJ1AnFSQ_qtkd2CCakWqBKmYdRt9WBl36UU35H5JEWg9NIpzgfyHhE1Zv4YAQ&sig=AOD64_0zR-ir78oGUtQ_D0hr4ozas9ojsw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIlaXy8uOwlAMVSYd_BB0NMgL4EAEYASAAEgIdTfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXK2ZNhYC4xWN0G1Nzquq2pi1lBMpUoT24uKSL8ycgCv_XKYRSoQcL35aksHA7YN5GqBFLPONwl41GYHGgyvtX8rwBgSEcNIBM-Nm1mr7ex4l5iBz0fm1S8c7bCLNv0a3rDRMluuz7sp7H1l9WO_X7G28fsYGHh_fgNpg1d8NCdcGC-jeF0kCG5H_IU-G1j01u5boYZLY4lNl51u6QvWHk4v4iPo7JBB9IvXmdSr57mYKDpEZGX6gBy2OWOsaikSSHuCh3qsafrFVgUWPW-QkOm72Te31qDN1Q48s4xZSuB4LB-YZcGNvmUrDPczCu-nd2dIeqL6ReLonfknsOOnypthfAnqfnaFVUEcalE2N3mjaq7BZqizZCqzAgDCSCLTvvrnejpu9kQw5GcbC98zBFQu7faVRz5Y0zu7GM4AZT0lTBi0RL1yhmG9HnAZ3-Jc-BGwe1xHRtW7ULHh50a6jxVTzDnCO0_UhbHZ-iFuIGqNFTV4zMpkfUCSdY9FrZYPHpznKAIbazzbsIzcerhHl8un8O-xD6fbFSwX4MU2Ar-UA7JhgW2Jgvu4JihwKL288Qxzgvn21P3o3EmXEufa3GQhNDYsuxe2WbvlfU2ytHQQ1UfMAkDyWFZf3TBgU7s9O6mD3glwdDwgw755ToCKohZ340UBarNXfOq68N1Yw8Xqn22vdHm8QDDvh4LQeIwHzYk4oHR-cfsItISN0FkMAtPAhZnAN89tqEoRx0-mNK3WPsaOqpBKYwGKRgQbX3mfm4NUSTscp5X_giAgQSuglxyu2PCN22D_UxDFYrZdfHoKac2u-YJwI1iQ5Y6x6N1lHdZW8MQbDwJs9gJVw_ux-DY2xRmUGYpEVQ1EQPpKDhH3A5NN2DHT-jY1Ej1wo3wR0CDvWPueYzwlM7UTBDkRNra1bFO53yz8hAS5qkWQeNyDEWuU7H59DY4hDGZgjuB85e-twXtNaQBHI6APmwaqNG6g0r0Aa1PrS7ewF8Sh52T4JwVROkClj8SkTyRx9gPsFwCvRPY27VFvDBf6kMFaWYW7-EoHJdEUFcSsuG_3doZZ5EqdiOf4bYvwtBvN2ioaSPv3N5Mv8zBFLrwp_OHGyUIH5462xC9eKYqYXMS2WClg75JnQWhVaiphHCFXbxeXmVkAENW5kad3Usuofrz-ndQI7IkKBB5tm-xgLw8JKBObY5Uia8o4zTsK6-RTQa9w5spqJAMdF4xghLk4OlyH0xEhi_b4tX2ZDYqOMWKepGdLlVSwzjoK8Xxy7auUyMDgUiaL6TPUBV_-zryn8o8SlcOUMKTH54IkPZK1mdZD0aUzFnDPs1wfhRsbvJHTCLfY0rs_nDuZ4ds41443SZZNxvQsJgztOL2fxji9JAiMm7ScDH7lXmAuqzk4nkcHY-QYIM2H8xdOLa5LGG21BjVExkFOaBz80wv4Ba9sKMoP-A-2wwcXqMEyChPAMxjuy_3s5urhyg3_X8S6X3bLYvlCU6g7I_Q69nsipUyH0SUDqsO7nwBEFIVNcxVxaGgbsS36hb5NX6QFmuVRGf2Wgem43G4FChsPIAFnhc8lhDs_gN8Mf1Es0UYkLcpwwptEG7-8UCCJlCRgXITbCZklmNfHYv0b64a70_G1SqVmHAtc33ApzwCRjADIy65MZ4Fd_-L3maglGLNLg2NXrjR8QvqAoXiNr_LMqEDGjcK_zIagm0HNuOw3BzUJCjFd7FlT5kuR4mNycwI1AwNpYQVxfnWiYtjkHUtP3ATQHNtE42kp0EBqEI4oLoVs9E8h2goAS7dZr-uq6DJDWh1XIHG225mxRoLE8ScFyL7jEE6CH22Kr1tzb4X6TEueeZfB_7Q-M6PhDLmrzpmPXrvkh68nvOcCIvvYQD46Og4peV7KPa7-N30Dezxp3lsAwB2jpQfHnIlAtwlQx0iOnbC_NFRb0yyNCCw5cC2_aaVR2tMty5DgYmy2iXATMicfsnF3fHP9WtOzm-kDStB3EhCHMYb8Xty3sdBS1hvslC406SnEEi9ZAdYK9beLOlI3FU_eROuKdPCbocw34BKJPhcEoft1reCyGhtJbgr0s4mNvfcAaj5nrtg_5boQ3aqtP7SKONV4R7CTXdh90W1udTDtURMC4cR6GCsvJpDDGyIemtYpCntzU1EwmzCW9vA9JA9daYQboF5FMHmmBZJyq5IfGjFStnMh-m2FBjh9VZ8py9eKqVXiahTXrwSpgx1SeaVXJrq2ejKt3caaC1Wn7lmf8BgYr9VVpSHpGPVpfhdzXeKTeSGC7iMpY_Rd0UTcwU_9dHETa4O6P5KIYZso1SwkdX1lX2pmop14tLFxezXU-PLtUT7dNVJfZwNOgENbAbyIET1uHRgRq7zsCDawPlyJ3GF0SiwlSJ7gUdlZ71RjxEvLMJKGxFuBw&opi=122715837)

The *cu* command is used to call up another system and act as a dial in terminal. It can also do simple file transfers with no error checking.

*cu* takes a single argument, besides the options. If the argument is the string "dir" cu will make a direct connection to the port. This may only be used by users with write access to the port, as it permits reprogramming the modem.

Otherwise, if the argument begins with a digit, it is taken to be a phone number to call. Otherwise, it is taken to be the name of a system to call. The **-z** or **--system** option may be used to name a system beginning with a digit, and the **-c** or **--phone** option may be used to name a phone number that does not begin with a digit.

*cu* locates a port to use in the UUCP configuration files. If a simple system name is given, it will select a port appropriate for that system. The **-p, --port, -l, --line, -s** and **--speed** options may be used to control the port selection.

When a connection is made to the remote system, *cu* forks into two processes. One reads from the port and writes to the terminal, while the other reads from the terminal and writes to the port.

*cu* provides several commands that may be used during the conversation. The commands all begin with an escape character, initially **~** (tilde). The escape character is only recognized at the beginning of a line. To send an escape character to the remote system at the start of a line, it must be entered twice. All commands are either a single character or a word beginning with **%** (percent sign).

*cu* recognizes the following commands:

**~.**

Terminate the conversation.
**~! command**
: Run command in a shell. If command is empty, starts up a shell.

**~$ command**
: Run command, sending the standard output to the remote system.

**~| command**
: Run command, taking the standard input from the remote system.

**~+ command**
: Run command, taking the standard input from the remote system and sending the standard output to the remote system.

**~#, ~%break**
: Send a break signal, if possible.

**~c directory, ~%cd directory**
: Change the local directory.

**~> file**
: Send a file to the remote system. This just dumps the file over the communication line. It is assumed that the remote system is expecting it.

**~<**

Receive a file from the remote system. This prompts for the local file name and for the remote command to execute to begin the file transfer. It continues accepting data until the contents of the **eofread** variable are seen.
**~p from to, ~%put from to**
: Send a file to a remote Unix system. This runs the appropriate commands on the remote system.

**~t from to, ~%take from to**
: Retrieve a file from a remote Unix system. This runs the appropriate commands on the remote system.

**~s variable value**
: Set a *cu* variable to the given value. If value is not given, the variable is set to **true.**

**~! variable**
: Set a *cu* variable to **false.**

**~z**

Suspend the cu session. This is only supported on some systems. On systems for which ^Z may be used to suspend a job, **~^Z** will also suspend the session.
**~%nostop**
: Turn off XON/XOFF handling.

**~%stop**
: Turn on XON/XOFF handling.

**~v**

List all the variables and their values.

**~?**

List all commands.
*cu* also supports several variables. They may be listed with the **~v** command, and set with the **~s** or **~!** commands.
**escape**
: The escape character. Initially **~** (tilde).

**delay**
: If this variable is true, *cu* will delay for a second after recognizing the escape character before printing the name of the local system. The default is true.

**eol**

The list of characters which are considered to finish a line. The escape character is only recognized after one of these is seen. The default is carriage return, ^U, ^C, ^O, ^D, ^S, ^Q, ^R.
**binary**
: Whether to transfer binary data when sending a file. If this is false, then newlines in the file being sent are converted to carriage returns. The default is false.

**binary-prefix**
: A string used before sending a binary character in a file transfer, if the **binary** variable is true. The default is ^V.

**echo-check**
: Whether to check file transfers by examining what the remote system echoes back. This probably doesn't work very well. The default is false.

**echonl**
: The character to look for after sending each line in a file. The default is carriage return.

**timeout**
: The timeout to use, in seconds, when looking for a character, either when doing echo checking or when looking for the **echonl** character. The default is 30.

**kill**

The character to use delete a line if the echo check fails. The default is ^U.
**resend**
: The number of times to resend a line if the echo check continues to fail. The default is 10.

**eofwrite**
: The string to write after sending a file with the **~>** command. The default is ^D.

**eofread**
: The string to look for when receiving a file with the **~<** command. The default is $, which is intended to be a typical shell prompt.

**verbose**
: Whether to print accumulated information during a file transfer. The default is true.

## Options

The following options may be given to *cu.*

**-e, --parity=even**
: Use even parity.

**-o, --parity=odd**
: Use odd parity.

**--parity=none**
: Use no parity. No parity is also used if both **-e** and **-o** are given.

**-h, --halfduplex**
: Echo characters locally (half-duplex mode).

**--nostop**
: Turn off XON/XOFF handling (it is on by default).

**-E char, --escape char**
: Set the escape character. Initially **~** (tilde). To eliminate the escape character, use **-E ''.**

**-z system, --system system**
: The system to call.

**-c phone-number, --phone phone-number**
: The phone number to call.

**-p port, --port port**
: Name the port to use.

**-a port**
: Equivalent to **--port port.**

**-l line, --line line**
: Name the line to use by giving a device name. This may be used to dial out on ports that are not listed in the UUCP configuration files. Write access to the device is required.

**-s speed, --speed speed**
: The speed (baud rate) to use.

**-#**

Where # is a number, equivalent to **--speed #.**
**-n, --prompt**
: Prompt for the phone number to use.

**-d**

Enter debugging mode. Equivalent to **--debug all.**
**-x type, --debug type**
: 
  Turn on particular debugging types. The following types are recognized: abnormal, chat, handshake, uucp-proto, proto, port, config, spooldir, execute, incoming, outgoing. Only abnormal, chat, handshake, port, config, incoming and outgoing are meaningful for *cu.*
  
  Multiple types may be given, separated by commas, and the **--debug** option may appear multiple times. A number may also be given, which will turn on that many types from the foregoing list; for example, **--debug 2** is equivalent to **--debug abnormal,chat. --debug all** may be used to turn on all debugging options.

**-I file, --config file**
: Set configuration file to use. This option may not be available, depending upon how *cu* was compiled.

**-v, --version**
: Report version information and exit.

**--help**
: Print a help message and exit.

## Bugs

This program does not work very well.

## Author

Ian Lance Taylor <[ian@airs.com](mailto:ian@airs.com)>

## Referenced By

**[rz](https://linux.die.net/man/1/rz)** (1), **[sz](https://linux.die.net/man/1/sz)** (1)