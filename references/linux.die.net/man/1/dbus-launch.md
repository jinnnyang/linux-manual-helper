---
title: dbus-launch(1) - Linux man page
source: "https://linux.die.net/man/1/dbus-launch"
---

# dbus-launch(1) - Linux man page

## Name

dbus-launch - Utility to start a message bus from a shell script

## Synopsis

**dbus-launch [--version] [--sh-syntax] [--csh-syntax] [--auto-syntax] [--exit-with-session] [--autolaunch=MACHINEID] [--config-file=FILENAME] [PROGRAM] [ARGS...]**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CLyeG1o8BasfKCcyZtdEPksqA6Qae4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCtp0J1rC_gz6oAwHIA8sEqgThAU_QlqiUnV_ThpjeMAl_dhVvQpIOBXK7Gvg2eLjn5J7It-q1TC3-vx0Ypfg7vE9BBdasv19fYeHOrMH0frGdulKdyKE0fKnoYorEuz5i3UDCAGNJw0r2taxiox5duUSBf_wfFXnTHJ3WgM4I-SRXhmrilA_lmlxO3fXb_cRzRE7GRRRXQkHYIpHQoglRRr5Fa4H84iTixX5zhDnXQVCW5QxXdqZ8MVR9T5IEgVEaTJrDPZywfvNoVVDy14OjnfPyAZvkaJQenzF3JXIMW5ni6yAYrruVIxGIrQftRtJYcqNhUcAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WPnHkajlsJQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCLaTlqjlsJQDFcxMLQQdEiUgbfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIx42WqOWwlAMVzEwtBB0SJSBtEAEYASAAEgJXJ_D_BwE&num=1&cid=CAQS0gEABaugfQMwAaOzcs1imnha6Ps-E6hZN3fEiIia7ev9BcjhwtrRQeDn4k7n304kL1lUsCV7-KZfDlx5qhKbw7rn_uh-PIgySTZyHwBVEPGKiiSOc9Zg_k7H6QFu4G5zzNcFi3Z8WB3u3usYsAuVbOc9OI2Qi_Ucqb643q0K1A7wCJsotDF7s5samvVbvK7_nYa9pm6qnw9yFk_x3V_9fzipG-WkOyQIZfQdzFLzP7dLyme91vf0bI04TFQDJONFSBB76hivnwa_NtrYqViQ3dw7ymAYAQ&sig=AOD64_2Ti2H0t91CNr7QQBfw-ReN9AJVng&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIx42WqOWwlAMVzEwtBB0SJSBtEAEYASAAEgJXJ_D_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CLyeG1o8BasfKCcyZtdEPksqA6Qae4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCtp0J1rC_gz6oAwHIA8sEqgThAU_QlqiUnV_ThpjeMAl_dhVvQpIOBXK7Gvg2eLjn5J7It-q1TC3-vx0Ypfg7vE9BBdasv19fYeHOrMH0frGdulKdyKE0fKnoYorEuz5i3UDCAGNJw0r2taxiox5duUSBf_wfFXnTHJ3WgM4I-SRXhmrilA_lmlxO3fXb_cRzRE7GRRRXQkHYIpHQoglRRr5Fa4H84iTixX5zhDnXQVCW5QxXdqZ8MVR9T5IEgVEaTJrDPZywfvNoVVDy14OjnfPyAZvkaJQenzF3JXIMW5ni6yAYrruVIxGIrQftRtJYcqNhUcAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WPnHkajlsJQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCLaTlqjlsJQDFcxMLQQdEiUgbfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIx42WqOWwlAMVzEwtBB0SJSBtEAEYASAAEgJXJ_D_BwE&num=1&cid=CAQS0gEABaugfQMwAaOzcs1imnha6Ps-E6hZN3fEiIia7ev9BcjhwtrRQeDn4k7n304kL1lUsCV7-KZfDlx5qhKbw7rn_uh-PIgySTZyHwBVEPGKiiSOc9Zg_k7H6QFu4G5zzNcFi3Z8WB3u3usYsAuVbOc9OI2Qi_Ucqb643q0K1A7wCJsotDF7s5samvVbvK7_nYa9pm6qnw9yFk_x3V_9fzipG-WkOyQIZfQdzFLzP7dLyme91vf0bI04TFQDJONFSBB76hivnwa_NtrYqViQ3dw7ymAYAQ&sig=AOD64_2Ti2H0t91CNr7QQBfw-ReN9AJVng&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIx42WqOWwlAMVzEwtBB0SJSBtEAEYASAAEgJXJ_D_BwE)[天翼云-安全隔离版OpenClaw部署服务,低  
至8.8元/月](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CLyeG1o8BasfKCcyZtdEPksqA6Qae4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCtp0J1rC_gz6oAwHIA8sEqgThAU_QlqiUnV_ThpjeMAl_dhVvQpIOBXK7Gvg2eLjn5J7It-q1TC3-vx0Ypfg7vE9BBdasv19fYeHOrMH0frGdulKdyKE0fKnoYorEuz5i3UDCAGNJw0r2taxiox5duUSBf_wfFXnTHJ3WgM4I-SRXhmrilA_lmlxO3fXb_cRzRE7GRRRXQkHYIpHQoglRRr5Fa4H84iTixX5zhDnXQVCW5QxXdqZ8MVR9T5IEgVEaTJrDPZywfvNoVVDy14OjnfPyAZvkaJQenzF3JXIMW5ni6yAYrruVIxGIrQftRtJYcqNhUcAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WPnHkajlsJQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCLaTlqjlsJQDFcxMLQQdEiUgbfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIx42WqOWwlAMVzEwtBB0SJSBtEAEYASAAEgJXJ_D_BwE&num=1&cid=CAQS0gEABaugfQMwAaOzcs1imnha6Ps-E6hZN3fEiIia7ev9BcjhwtrRQeDn4k7n304kL1lUsCV7-KZfDlx5qhKbw7rn_uh-PIgySTZyHwBVEPGKiiSOc9Zg_k7H6QFu4G5zzNcFi3Z8WB3u3usYsAuVbOc9OI2Qi_Ucqb643q0K1A7wCJsotDF7s5samvVbvK7_nYa9pm6qnw9yFk_x3V_9fzipG-WkOyQIZfQdzFLzP7dLyme91vf0bI04TFQDJONFSBB76hivnwa_NtrYqViQ3dw7ymAYAQ&sig=AOD64_2Ti2H0t91CNr7QQBfw-ReN9AJVng&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIx42WqOWwlAMVzEwtBB0SJSBtEAEYASAAEgJXJ_D_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CLyeG1o8BasfKCcyZtdEPksqA6Qae4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCtp0J1rC_gz6oAwHIA8sEqgThAU_QlqiUnV_ThpjeMAl_dhVvQpIOBXK7Gvg2eLjn5J7It-q1TC3-vx0Ypfg7vE9BBdasv19fYeHOrMH0frGdulKdyKE0fKnoYorEuz5i3UDCAGNJw0r2taxiox5duUSBf_wfFXnTHJ3WgM4I-SRXhmrilA_lmlxO3fXb_cRzRE7GRRRXQkHYIpHQoglRRr5Fa4H84iTixX5zhDnXQVCW5QxXdqZ8MVR9T5IEgVEaTJrDPZywfvNoVVDy14OjnfPyAZvkaJQenzF3JXIMW5ni6yAYrruVIxGIrQftRtJYcqNhUcAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WPnHkajlsJQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCLaTlqjlsJQDFcxMLQQdEiUgbfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIx42WqOWwlAMVzEwtBB0SJSBtEAEYASAAEgJXJ_D_BwE&num=1&cid=CAQS0gEABaugfQMwAaOzcs1imnha6Ps-E6hZN3fEiIia7ev9BcjhwtrRQeDn4k7n304kL1lUsCV7-KZfDlx5qhKbw7rn_uh-PIgySTZyHwBVEPGKiiSOc9Zg_k7H6QFu4G5zzNcFi3Z8WB3u3usYsAuVbOc9OI2Qi_Ucqb643q0K1A7wCJsotDF7s5samvVbvK7_nYa9pm6qnw9yFk_x3V_9fzipG-WkOyQIZfQdzFLzP7dLyme91vf0bI04TFQDJONFSBB76hivnwa_NtrYqViQ3dw7ymAYAQ&sig=AOD64_2Ti2H0t91CNr7QQBfw-ReN9AJVng&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIx42WqOWwlAMVzEwtBB0SJSBtEAEYASAAEgJXJ_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CLyeG1o8BasfKCcyZtdEPksqA6Qae4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCtp0J1rC_gz6oAwHIA8sEqgThAU_QlqiUnV_ThpjeMAl_dhVvQpIOBXK7Gvg2eLjn5J7It-q1TC3-vx0Ypfg7vE9BBdasv19fYeHOrMH0frGdulKdyKE0fKnoYorEuz5i3UDCAGNJw0r2taxiox5duUSBf_wfFXnTHJ3WgM4I-SRXhmrilA_lmlxO3fXb_cRzRE7GRRRXQkHYIpHQoglRRr5Fa4H84iTixX5zhDnXQVCW5QxXdqZ8MVR9T5IEgVEaTJrDPZywfvNoVVDy14OjnfPyAZvkaJQenzF3JXIMW5ni6yAYrruVIxGIrQftRtJYcqNhUcAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WPnHkajlsJQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCLaTlqjlsJQDFcxMLQQdEiUgbfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIx42WqOWwlAMVzEwtBB0SJSBtEAEYASAAEgJXJ_D_BwE&num=1&cid=CAQS0gEABaugfQMwAaOzcs1imnha6Ps-E6hZN3fEiIia7ev9BcjhwtrRQeDn4k7n304kL1lUsCV7-KZfDlx5qhKbw7rn_uh-PIgySTZyHwBVEPGKiiSOc9Zg_k7H6QFu4G5zzNcFi3Z8WB3u3usYsAuVbOc9OI2Qi_Ucqb643q0K1A7wCJsotDF7s5samvVbvK7_nYa9pm6qnw9yFk_x3V_9fzipG-WkOyQIZfQdzFLzP7dLyme91vf0bI04TFQDJONFSBB76hivnwa_NtrYqViQ3dw7ymAYAQ&sig=AOD64_2Ti2H0t91CNr7QQBfw-ReN9AJVng&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIx42WqOWwlAMVzEwtBB0SJSBtEAEYASAAEgJXJ_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CLyeG1o8BasfKCcyZtdEPksqA6Qae4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCtp0J1rC_gz6oAwHIA8sEqgThAU_QlqiUnV_ThpjeMAl_dhVvQpIOBXK7Gvg2eLjn5J7It-q1TC3-vx0Ypfg7vE9BBdasv19fYeHOrMH0frGdulKdyKE0fKnoYorEuz5i3UDCAGNJw0r2taxiox5duUSBf_wfFXnTHJ3WgM4I-SRXhmrilA_lmlxO3fXb_cRzRE7GRRRXQkHYIpHQoglRRr5Fa4H84iTixX5zhDnXQVCW5QxXdqZ8MVR9T5IEgVEaTJrDPZywfvNoVVDy14OjnfPyAZvkaJQenzF3JXIMW5ni6yAYrruVIxGIrQftRtJYcqNhUcAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WPnHkajlsJQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCLaTlqjlsJQDFcxMLQQdEiUgbfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIx42WqOWwlAMVzEwtBB0SJSBtEAEYASAAEgJXJ_D_BwE&num=1&cid=CAQS0gEABaugfQMwAaOzcs1imnha6Ps-E6hZN3fEiIia7ev9BcjhwtrRQeDn4k7n304kL1lUsCV7-KZfDlx5qhKbw7rn_uh-PIgySTZyHwBVEPGKiiSOc9Zg_k7H6QFu4G5zzNcFi3Z8WB3u3usYsAuVbOc9OI2Qi_Ucqb643q0K1A7wCJsotDF7s5samvVbvK7_nYa9pm6qnw9yFk_x3V_9fzipG-WkOyQIZfQdzFLzP7dLyme91vf0bI04TFQDJONFSBB76hivnwa_NtrYqViQ3dw7ymAYAQ&sig=AOD64_2Ti2H0t91CNr7QQBfw-ReN9AJVng&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIx42WqOWwlAMVzEwtBB0SJSBtEAEYASAAEgJXJ_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXgzqJXgYriLL3pwPI25GjfU0yU57ExipoeM8IEOtIE0rNakDC7qOAqB5fAylo0J3ouBMF7Gbw4AAvYFce54WRRE_PEFy4ApMeTBQd4F5pJvM-VJtCKR-8RmDQWVtZrJVKFy-bqx4RRBQ9Nx9PZ_eWM3nTqHIl8N8FY4PpS3DebZIt81QMi1JsOo40CMa5w5k3TdQKzbBef0iQmb7lN0ZiUyPtaVSfr0sOrfVy_0nAnazMSCdrI1ywsfRYwyD-G7n2hwHwZKBUpkB67zITl6eA0JndPgEXOawH6nu_C5cX9rKd094jNULyAwg-jR5kvnQjDHHPwHZRr0teO1tsiB-LmJMO4xTWDO6WDfSY72tEb0yyJ_p7YHnjqW242HH9PejAGympsKy3_qYekYuPETwBCRA0LJ7jeNZxrchc-_7jtKcf7-4VUR4DAGSWiZl5Eg7VDZmYyanGQ_VRSZkM1y5iJdZlfcUx4PyFLTJpmFUU6VBKdrLOBgLHNhVIi7uJ0XZiIVAQNQwXa2NjvgM8NnqsZkquYQMriR_6bCoXIm_E4PetoUHGydaAtaTCD9cM7P1qPHhZRO-UrcbalUv7sSwxRew_1-LWuf6db4Tacax3aT03k-56x6_xW6rts-d4wEHRHIDOV6DLmmi544-5nYef7qiLQjBMgC-oIk0QjYjgKBGMwFpjJRN1s-Nq3H21tE4IjEDhGX5oGFFJ203XlYYcQfjZnSqbOtwfoVxLKi2sH7M7T9rAng5wHUbOv-vinTHgUS9WDDDCamaH7QLT23vNkv6SZ2-hvV_93PlFyk9l44_XBGg8xAOWBJbp7MYEifXlgp8oES4GtRWlex7CX33v8wsL2z_YeVfwGahsjX2jNpw244cJhYxrlIAR_q9ZmV1b92qRjWVRRimePvy9zbZhHRStK0vCzYous4dHWL_7HNoMbu-eLo4XTuapFBIg4I9D9QPENc9U37MMYoJkNP33LtUonYVldoyq_-p-MmwGfOu_Hegl0HabPMA-SS_xKOBS16R9lSEjgkYUZuNvkHV0E1sctIGztaQdBYZUNwtVW2W_Xwn0Rtpq6zqLS7hpzm12USn5TXQHkCXF8vQIr0RTEEIX0JczLQAj3NWCrHnsXlyoJIxO8xtpg7zsyWAd0CE7rjWIl_wUmq5FBwMUoelI84dMf7qJ9cL86D-JDRT2H5Fp8hyAK6vIqSjxT-517-u7SC46nyN0z49ZivIoKqY3JlUQglPdjVLyAsIr4QheOVvh_GZe4WiF3IUmo9tr_Q02nquynl0B3C7sHTeXfMcxkPsmgp5WfonW01ESc9zLwKbzsZGzKgGnlxeTMKRNzy7xhzKplYxRcE7z9A4PWuHrZLJCxJrqIeF1kW9Im_x6cwiWNBpH3ObmrDuoIKXZd-BYn8V0_QPs-ygYRdfJwi9qd-GAaZ-1XVxPyG0_j82Of0QFIp2SJK6exrmWViBqLXl-BaTMs9IkbSrO5x08nNrG6kh8VxEJg1l044Tr9GGEH0EJxMgBM35iaR5v_9HT5c30O0YhDSdHwx1dCXfzqiFDRGJpUjtiy_k7RCsixQX1fR3khFYdfJ2tehj91ZBvQ6nUJbc9jkRtH9i2BuA5EAnW055RBWWcin_Cxe9D1Pd0juVDhYse6lDxBXEO8mEmhj5bH5AiRaarzR08OnpC_1zgci4coABQNyXvSyYl7TM1gUqV77jfl1dk0x0MYq1sriviDhu_dTLxh_ASPZX_QC1iuq-bar-k-TlFUeR0niMf3Fv99vJ-4FZXAufr2sfxohavBb7QjPWXI8_8hIE0vuSTF0ejaJOmtS5hheTEY-lSOhkq4CSbqb1MOqONF7mfxqGCz32DgfVK5piqeuXpWB4OzxnIA50QG8LD2Hy5zQLjqRGsXVE5BCVYif6VjKhmMxjVu2nr0pbxjp1OviqdAJtj3hcrJsIuhC0XhqjF_dHLoZtCOLoSuPMibC_OvlXlkU36bKBfvhfin59duUxwX5pSiXsGaaiaK1XKiqziQVGoaTtWQhUPj9H4N5SKvEFZapblF511upQibUssSvOKZ3OLhVLJ6YP2HhG-RRMP_SJX7zcDqasonlVZ5Sh-OQU_yc1zTxLDBMNpM9VbqpnyK-yyGaj3Myxa0gns_4nSVAWpxrgp7yPOjt9dKuT-dmW24bxtyiMu1dnSyz_46-ISwHfRbCjHzdEUmSD7XpH2MWGkAgHfRAqqpaS3UKuz8aNJxrzoBtH0fvh0t3XcjxLsT_g6VHjSSbcFYN5vpKCoKMDYTD5e5p6Gputlin-O1Hdx6jAdDTKFFPH_895L5BglExnQP50Gvtes_lA6rAusTzETARXRs2y0o_JXTz1EnZhCLIBl7-wD6gB9XshmD_S_5GI6VZj81vO7QrzXHD4BPLnPATooNoRVU22g&opi=122715837)

The *dbus-launch* command is used to start a session bus instance of *dbus-daemon* from a shell script. It would normally be called from a user's login scripts. Unlike the daemon itself, *dbus-launch* exits, so backticks or the $() construct can be used to read information from *dbus-launch* .

With no arguments, *dbus-launch* will launch a session bus instance and print the address and pid of that instance to standard output.

You may specify a program to be run; in this case, *dbus-launch* will launch a session bus instance, set the appropriate environment variables so the specified program can find the bus, and then execute the specified program, with the specified arguments. See below for examples.

If you launch a program, *dbus-launch* will not print the information about the new bus to standard output.

When *dbus-launch* prints bus information to standard output, by default it is in a simple key-value pairs format. However, you may request several alternate syntaxes using the --sh-syntax, --csh-syntax, --binary-syntax, or --auto-syntax options. Several of these cause *dbus-launch* to emit shell code to set up the environment.

With the --auto-syntax option, *dbus-launch* looks at the value of the SHELL environment variable to determine which shell syntax should be used. If SHELL ends in "csh", then csh-compatible code is emitted; otherwise Bourne shell code is emitted. Instead of passing --auto-syntax, you may explicity specify a particular one by using --sh-syntax for Bourne syntax, or --csh-syntax for csh syntax. In scripts, it's more robust to avoid --auto-syntax and you hopefully know which shell your script is written in.

See [http://www.freedesktop.org/software/dbus/](http://www.freedesktop.org/software/dbus/) for more information about D-Bus. See also the man page for *dbus-daemon* .

Here is an example of how to use *dbus-launch* with an sh-compatible shell to start the per-session bus daemon:

```
## test for an existing bus daemon, just to be safe
if test -z "$DBUS_SESSION_BUS_ADDRESS" ; then
    ## if not found, launch a new one
    eval 'dbus-launch --sh-syntax --exit-with-session'
    echo "D-Bus per-session daemon address is: $DBUS_SESSION_BUS_ADDRESS"
fi
```

You might run something like that in your login scripts.

Another way to use *dbus-launch* is to run your main session program, like so:

```
dbus-launch gnome-session
```

The above would likely be appropriate for ~/.xsession or ~/.Xclients.

## Automatic Launching

If DBUS_SESSION_BUS_ADDRESS is not set for a process that tries to use D-Bus, by default the process will attempt to invoke dbus-launch with the --autolaunch option to start up a new session bus or find the existing bus address on the X display or in a file in ~/.dbus/session-bus/

Whenever an autolaunch occurs, the application that had to start a new bus will be in its own little world; it can effectively end up starting a whole new session if it tries to use a lot of bus services. This can be suboptimal or even totally broken, depending on the app and what it tries to do.

There are two common reasons for autolaunch. One is ssh to a remote machine. The ideal fix for that would be forwarding of DBUS_SESSION_BUS_ADDRESS in the same way that DISPLAY is forwarded. In the meantime, you can edit the session.conf config file to have your session bus listen on TCP, and manually set DBUS_SESSION_BUS_ADDRESS, if you like.

The second common reason for autolaunch is an su to another user, and display of X applications running as the second user on the display belonging to the first user. Perhaps the ideal fix in this case would be to allow the second user to connect to the session bus of the first user, just as they can connect to the first user's display. However, a mechanism for that has not been coded.

You can always avoid autolaunch by manually setting DBUS_SESSION_BUS_ADDRESS. Autolaunch happens because the default address if none is set is "autolaunch:", so if any other address is set there will be no autolaunch. You can however include autolaunch in an explicit session bus address as a fallback, for example DBUS_SESSION_BUS_ADDRESS="something:,autolaunch:" - in that case if the first address doesn't work, processes will autolaunch. (The bus address variable contains a comma-separated list of addresses to try.)

The --autolaunch option is considered an internal implementation detail of libdbus, and in fact there are plans to change it. There's no real reason to use it outside of the libdbus implementation anyhow.

## Options

The following options are supported:

*--auto-syntax*
: 
  Choose --csh-syntax or --sh-syntax based on the SHELL environment variable.
  
  *--binary-syntax* Write to stdout a nul-terminated bus address, then the bus PID as a binary integer of size sizeof(pid_t), then the bus X window ID as a binary integer of size *sizeof(long)* . Integers are in the machine's byte order, not network byte order or any other canonical byte order.

*--close-stderr*
: Close the standard error output stream before starting the D-Bus daemon. This is useful if you want to capture dbus-launch error messages but you don't want dbus-daemon to keep the stream open to your application.

*--config-file=FILENAME*
: Pass --config-file=FILENAME to the bus daemon, instead of passing it the --session argument. See the man page for dbus-daemon

*--csh-syntax*
: Emit csh compatible code to set up environment variables.

*--exit-with-session*
: If this option is provided, a persistent "babysitter" process will be created that watches stdin for HUP and tries to connect to the X server. If this process gets a HUP on stdin or loses its X connection, it kills the message bus daemon.

*--autolaunch=MACHINEID*
: This option implies that *dbus-launch* should scan for a previously-started session and reuse the values found there. If no session is found, it will start a new session. The --exit-with-session option is implied if --autolaunch is given. This option is for the exclusive use of libdbus, you do not want to use it manually. It may change in the future.

*--sh-syntax*
: Emit Bourne-shell compatible code to set up environment variables.

*--version*
: Print the version of dbus-launch

## Author

See [http://www.freedesktop.org/software/dbus/doc/AUTHORS](http://www.freedesktop.org/software/dbus/doc/AUTHORS)

## Bugs

Please send bug reports to the D-Bus mailing list or bug tracker, see [http://www.freedesktop.org/software/dbus/](http://www.freedesktop.org/software/dbus/)