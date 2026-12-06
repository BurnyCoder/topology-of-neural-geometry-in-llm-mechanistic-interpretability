H1 (co-primary): Method A: 0/3 datasets pass, Method B: 0/3 datasets pass

| dataset | method | p raw | p Holm | pass | hole_resolvable | traversal | a_loop | b_align | c_wind1 | d_top10 |
|---|---|---|---|---|---|---|---|---|---|---|
| R5a_llama_weekdays | A | 1.000 | 1.000 | no | no | no | - | - | - | - |
| R5a_llama_weekdays | B | 1.000 | 1.000 | no | - | - | no | no | no | no |
| R5b_llama_months | A | 1.000 | 1.000 | no | no | no | - | - | - | - |
| R5b_llama_months | B | 1.000 | 1.000 | no | - | - | yes | no | no | no |
| R2_grokking_WE | A | 1.000 | 1.000 | no | no | no | - | - | - | - |
| R2_grokking_WE | B | 1.0e-05 | 6.0e-05 | no | - | - | yes | yes | yes | no |

H2 (specificity):

| method | ordinal sets passing (of 6) | init controls passing (of 3) | C1 controls passing (of 20) | C1 rate 95% CI | falsified |
|---|---|---|---|---|---|
| A | 0 | 0 | 0 | [0.00, 0.17] | no |
| B | 0 | 0 | 0 | [0.00, 0.17] | no |

H3 (R5c day phase): Method A: fail, Method B: fail

H4 balanced accuracy (cyclic vs ordinal): hole_only_A 0.500, conj_A 0.500, conj_B 0.500; exact McNemar: hole_only_A vs conj_A p = 1.000, hole_only_A vs conj_B p = 1.000, conj_A vs conj_B p = 1.000

Exploratory alignment and cohesion tests (BH q-values across all planned tests, plus measured-only q_bh_available):

| id | method | variable | available | R | p | q_bh | q_bh_available | winding | loop | kind |
|---|---|---|---|---|---|---|---|---|---|---|
| R7_llama_colors | B | hue | yes | 0.949 | 1.0e-05 | 6.8e-05 | 1.3e-05 | -1.000 | yes | - |
| R7_llama_colors | A | hue | yes | 0.984 | 1.0e-05 | 6.8e-05 | 1.3e-05 | 1.000 | - | hole |
| R5b_llama_months_means | A | month | yes | 0.927 | 1.0e-05 | 6.8e-05 | 1.3e-05 | 1.000 | - | axial winding (descriptive) |
| R6_llama_years | A | value mod 10 | yes | 0.561 | 0.002 | 0.008 | 0.002 | 0.000 | - | hole |
| R6_llama_years | A | value mod 100 | yes | 0.365 | 1.0e-05 | 6.8e-05 | 1.3e-05 | 0.000 | - | hole |
| R5a_llama_weekdays_means | B | day of week | no | - | — (unavailable) | 1.000 | - | - | no | - |
| R5a_llama_weekdays_means | A | day of week | no | - | — (unavailable) | 1.000 | - | - | - | no hole |
| R5b_llama_months_means | B | month | no | - | — (unavailable) | 1.000 | - | - | yes | - |
| C3_grokking_WE_memorised | B | residue (max over k) | no | - | — (unavailable) | 1.000 | - | - | no | - |
| C3_grokking_WE_memorised | A | residue (max over k) | no | - | — (unavailable) | 1.000 | - | - | - | no hole |
| C3_gpt2_wpos_init | B | value in 7 bins | no | - | — (unavailable) | 1.000 | - | - | no | - |
| C3_gpt2_wpos_init | A | value in 7 bins | no | - | — (unavailable) | 1.000 | - | - | - | no hole |
| C3_gpt2_wpos_init | B | value in 12 bins | no | - | — (unavailable) | 1.000 | - | - | no | - |
| C3_gpt2_wpos_init | A | value in 12 bins | no | - | — (unavailable) | 1.000 | - | - | - | no hole |
| C3_llama_counting_init | B | value in 7 bins | no | - | — (unavailable) | 1.000 | - | - | no | - |
| C3_llama_counting_init | A | value in 7 bins | no | - | — (unavailable) | 1.000 | - | - | - | no hole |
| C3_llama_counting_init | B | value in 12 bins | no | - | — (unavailable) | 1.000 | - | - | no | - |
| C3_llama_counting_init | A | value in 12 bins | no | - | — (unavailable) | 1.000 | - | - | - | no hole |
| R6_llama_years | B | value mod 10 | no | - | — (unavailable) | 1.000 | - | - | no | - |
| R6_llama_years | B | value mod 100 | no | - | — (unavailable) | 1.000 | - | - | no | - |
| R8a_llama_temperature | B | value mod 10 | no | - | — (unavailable) | 1.000 | - | - | no | - |
| R8a_llama_temperature | A | value mod 10 | no | - | — (unavailable) | 1.000 | - | - | - | no hole |
| R8b_llama_age | B | value mod 10 | no | - | — (unavailable) | 1.000 | - | - | no | - |
| R8b_llama_age | A | value mod 10 | no | - | — (unavailable) | 1.000 | - | - | - | no hole |
| R5c_llama_days_time | B | time of day | no | - | — (unavailable) | 1.000 | - | - | yes | - |
| R5c_llama_days_time | A | time of day | no | - | — (unavailable) | 1.000 | - | - | - | no hole |
| Exp4_cyclic_cohesion | B | cyclic group cohesion | yes | - | 1.000 | 1.000 | - | - | - | - |
