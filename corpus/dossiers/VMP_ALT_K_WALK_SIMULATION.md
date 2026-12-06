# EAC driver — alt-pool K-schedule walk simulation (Stage 32)

Static simulation of chain-walks over the 9,566 alt-pool (K1,K2,K3) triples extracted in Stage 18. We enumerate over candidate dispatcher base values, K-formula shapes, and initial-VIP assumptions and rank each combination by how many chains terminate at a VMP LONG handler.

## Inputs

- Alt first-handler seed VAs (unique post-call anchor targets): **12674**
- Alt handlers with K-triple extracted: **9566**
- VMP LONG handler VAs: **161**
- Candidate bases: 5
- Candidate K-formula shapes: 7
- Candidate VIP initializers: 2
- Total combinations searched: 70
- Search depth (hops): 10
- Winner re-walk depth: 50

## Candidate-base × formula × termination matrix

For each triple (base, formula, VIP-mode):

- **long**      = seed chains that touch a VMP LONG handler
- **stepped**   = seed chains that advanced at least one hop
  (i.e. formula produced a VA inside the alt or LONG set)
- **off_graph** = chains terminated because computed next_va was NOT in alt or LONG set

| Base | Formula | VIP | chains_long | chains_stepped | chains_off_graph | chains_cycled | chains_max_hops |
|---|---|---|---:|---:|---:|---:|---:|
| `image_base_0x140000000` | `K3^K1^VIP^base` | `vip=seed_va-base` | 0 | 2 | 9564 | 2 | 0 |
| `alt_dispatcher_0x14038d2b0` | `K3+K1+VIP+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `alt_dispatcher_0x14038d2b0` | `K3+K1+VIP+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `alt_dispatcher_0x14038d2b0` | `K3+K2+VIP+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `alt_dispatcher_0x14038d2b0` | `K3+K2+VIP+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `alt_dispatcher_0x14038d2b0` | `K1+K2+VIP+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `alt_dispatcher_0x14038d2b0` | `K1+K2+VIP+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `alt_dispatcher_0x14038d2b0` | `K1+K2+K3+VIP+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `alt_dispatcher_0x14038d2b0` | `K1+K2+K3+VIP+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `alt_dispatcher_0x14038d2b0` | `K3+(K1*VIP)+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `alt_dispatcher_0x14038d2b0` | `K3+(K1*VIP)+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `alt_dispatcher_0x14038d2b0` | `K3^K1^VIP^base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `alt_dispatcher_0x14038d2b0` | `K3^K1^VIP^base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `alt_dispatcher_0x14038d2b0` | `K1^K2^K3^VIP^base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `alt_dispatcher_0x14038d2b0` | `K1^K2^K3^VIP^base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `alt_sub_dispatcher_0x14038d3bb` | `K3+K1+VIP+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `alt_sub_dispatcher_0x14038d3bb` | `K3+K1+VIP+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `alt_sub_dispatcher_0x14038d3bb` | `K3+K2+VIP+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `alt_sub_dispatcher_0x14038d3bb` | `K3+K2+VIP+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `alt_sub_dispatcher_0x14038d3bb` | `K1+K2+VIP+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `alt_sub_dispatcher_0x14038d3bb` | `K1+K2+VIP+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `alt_sub_dispatcher_0x14038d3bb` | `K1+K2+K3+VIP+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `alt_sub_dispatcher_0x14038d3bb` | `K1+K2+K3+VIP+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `alt_sub_dispatcher_0x14038d3bb` | `K3+(K1*VIP)+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `alt_sub_dispatcher_0x14038d3bb` | `K3+(K1*VIP)+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `alt_sub_dispatcher_0x14038d3bb` | `K3^K1^VIP^base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `alt_sub_dispatcher_0x14038d3bb` | `K3^K1^VIP^base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `alt_sub_dispatcher_0x14038d3bb` | `K1^K2^K3^VIP^base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `alt_sub_dispatcher_0x14038d3bb` | `K1^K2^K3^VIP^base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `primary_dispatcher_0x140003dc3` | `K3+K1+VIP+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `primary_dispatcher_0x140003dc3` | `K3+K1+VIP+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `primary_dispatcher_0x140003dc3` | `K3+K2+VIP+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `primary_dispatcher_0x140003dc3` | `K3+K2+VIP+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `primary_dispatcher_0x140003dc3` | `K1+K2+VIP+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `primary_dispatcher_0x140003dc3` | `K1+K2+VIP+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `primary_dispatcher_0x140003dc3` | `K1+K2+K3+VIP+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `primary_dispatcher_0x140003dc3` | `K1+K2+K3+VIP+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `primary_dispatcher_0x140003dc3` | `K3+(K1*VIP)+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `primary_dispatcher_0x140003dc3` | `K3+(K1*VIP)+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `primary_dispatcher_0x140003dc3` | `K3^K1^VIP^base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `primary_dispatcher_0x140003dc3` | `K3^K1^VIP^base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `primary_dispatcher_0x140003dc3` | `K1^K2^K3^VIP^base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `primary_dispatcher_0x140003dc3` | `K1^K2^K3^VIP^base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `anon_exec_section_0x14038d000` | `K3+K1+VIP+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `anon_exec_section_0x14038d000` | `K3+K1+VIP+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `anon_exec_section_0x14038d000` | `K3+K2+VIP+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `anon_exec_section_0x14038d000` | `K3+K2+VIP+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `anon_exec_section_0x14038d000` | `K1+K2+VIP+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `anon_exec_section_0x14038d000` | `K1+K2+VIP+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `anon_exec_section_0x14038d000` | `K1+K2+K3+VIP+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `anon_exec_section_0x14038d000` | `K1+K2+K3+VIP+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `anon_exec_section_0x14038d000` | `K3+(K1*VIP)+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `anon_exec_section_0x14038d000` | `K3+(K1*VIP)+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `anon_exec_section_0x14038d000` | `K3^K1^VIP^base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `anon_exec_section_0x14038d000` | `K3^K1^VIP^base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `anon_exec_section_0x14038d000` | `K1^K2^K3^VIP^base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `anon_exec_section_0x14038d000` | `K1^K2^K3^VIP^base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `image_base_0x140000000` | `K3+K1+VIP+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `image_base_0x140000000` | `K3+K1+VIP+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `image_base_0x140000000` | `K3+K2+VIP+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `image_base_0x140000000` | `K3+K2+VIP+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `image_base_0x140000000` | `K1+K2+VIP+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `image_base_0x140000000` | `K1+K2+VIP+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `image_base_0x140000000` | `K1+K2+K3+VIP+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `image_base_0x140000000` | `K1+K2+K3+VIP+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `image_base_0x140000000` | `K3+(K1*VIP)+base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `image_base_0x140000000` | `K3+(K1*VIP)+base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |
| `image_base_0x140000000` | `K3^K1^VIP^base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `image_base_0x140000000` | `K1^K2^K3^VIP^base` | `vip=0` | 0 | 0 | 9566 | 0 | 0 |
| `image_base_0x140000000` | `K1^K2^K3^VIP^base` | `vip=seed_va-base` | 0 | 0 | 9566 | 0 | 0 |

## Winning combination

- **base**:    `image_base_0x140000000` = `0x140000000`
- **formula**: `K3^K1^VIP^base`
- **VIP mode**: `vip=seed_va-base`
- chains reaching LONG (depth 10): 0 of 9566
- chains reaching LONG (depth 50): 0 of 9566
- max chain length observed at depth 50: 2

## Chain-length distribution (winner, deep walk)

| Chain length | Count |
|---:|---:|
| 1 | 9564 |
| 2 | 2 |

## 100 sample chains (winner, max 50 hops)

Each row: seed VA, termination reason, reached_LONG, path.
Paths marked `[LONG]` for VAs in the 161-LONG set.

- **seed #1** `0x14000ad87` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000ad87
- **seed #2** `0x14000aedd` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000aedd
- **seed #3** `0x14000af5b` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000af5b
- **seed #4** `0x14000b044` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000b044
- **seed #5** `0x14000b085` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000b085
- **seed #6** `0x14000b107` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000b107
- **seed #7** `0x14000b15a` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000b15a
- **seed #8** `0x14000b19b` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000b19b
- **seed #9** `0x14000b359` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000b359
- **seed #10** `0x14000b4d9` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000b4d9
- **seed #11** `0x14000b51a` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000b51a
- **seed #12** `0x14000b55b` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000b55b
- **seed #13** `0x14000b796` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000b796
- **seed #14** `0x14000b82a` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000b82a
- **seed #15** `0x14000b89b` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000b89b
- **seed #16** `0x14000b91d` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000b91d
- **seed #17** `0x14000b9d5` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000b9d5
- **seed #18** `0x14000ba69` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000ba69
- **seed #19** `0x14000e5db` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000e5db
- **seed #20** `0x14000e7c0` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000e7c0
- **seed #21** `0x14000e854` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000e854
- **seed #22** `0x14000e895` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000e895
- **seed #23** `0x14000e920` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000e920
- **seed #24** `0x14000e9be` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000e9be
- **seed #25** `0x14000e9ff` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000e9ff
- **seed #26** `0x14000ea7a` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000ea7a
- **seed #27** `0x14000ed51` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000ed51
- **seed #28** `0x14000eda4` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000eda4
- **seed #29** `0x14000ee47` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000ee47
- **seed #30** `0x14000f00e` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000f00e
- **seed #31** `0x14000f073` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000f073
- **seed #32** `0x14000f0dd` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000f0dd
- **seed #33** `0x14000f15f` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000f15f
- **seed #34** `0x14000f1a0` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000f1a0
- **seed #35** `0x14000f1f3` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000f1f3
- **seed #36** `0x14000f788` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000f788
- **seed #37** `0x14000f8d9` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000f8d9
- **seed #38** `0x14000f950` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14000f950
- **seed #39** `0x140010021` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140010021
- **seed #40** `0x140010098` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140010098
- **seed #41** `0x140010279` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140010279
- **seed #42** `0x140010374` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140010374
- **seed #43** `0x140010695` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140010695
- **seed #44** `0x140010746` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140010746
- **seed #45** `0x140012293` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140012293
- **seed #46** `0x140012379` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140012379
- **seed #47** `0x1400123fb` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x1400123fb
- **seed #48** `0x1400125dd` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x1400125dd
- **seed #49** `0x140012630` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140012630
- **seed #50** `0x1400127d4` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x1400127d4
- **seed #51** `0x14001292e` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14001292e
- **seed #52** `0x140012988` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140012988
- **seed #53** `0x140012a61` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140012a61
- **seed #54** `0x140012aa2` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140012aa2
- **seed #55** `0x140012b9d` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140012b9d
- **seed #56** `0x140012d62` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140012d62
- **seed #57** `0x140012dfd` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140012dfd
- **seed #58** `0x140012e45` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140012e45
- **seed #59** `0x140012f63` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140012f63
- **seed #60** `0x140012fd1` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140012fd1
- **seed #61** `0x1400130b6` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x1400130b6
- **seed #62** `0x140013123` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140013123
- **seed #63** `0x1400131d2` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x1400131d2
- **seed #64** `0x140013239` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140013239
- **seed #65** `0x140013ac3` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140013ac3
- **seed #66** `0x140014d3b` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140014d3b
- **seed #67** `0x140014ebe` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140014ebe
- **seed #68** `0x140014eff` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140014eff
- **seed #69** `0x140015253` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140015253
- **seed #70** `0x140015725` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140015725
- **seed #71** `0x14001579c` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14001579c
- **seed #72** `0x140015894` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140015894
- **seed #73** `0x140015b4b` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140015b4b
- **seed #74** `0x140015c1e` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140015c1e
- **seed #75** `0x140015ca0` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140015ca0
- **seed #76** `0x140015d0a` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140015d0a
- **seed #77** `0x140015d5d` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140015d5d
- **seed #78** `0x140015e2f` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140015e2f
- **seed #79** `0x140016386` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140016386
- **seed #80** `0x1400163f4` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x1400163f4
- **seed #81** `0x140016459` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140016459
- **seed #82** `0x1400164db` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x1400164db
- **seed #83** `0x1400168b4` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x1400168b4
- **seed #84** `0x140016936` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140016936
- **seed #85** `0x140016b36` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140016b36
- **seed #86** `0x140016b77` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140016b77
- **seed #87** `0x140016bb8` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140016bb8
- **seed #88** `0x140016c09` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140016c09
- **seed #89** `0x140016d70` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140016d70
- **seed #90** `0x140016de7` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140016de7
- **seed #91** `0x140016ffe` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140016ffe
- **seed #92** `0x1400183b3` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x1400183b3
- **seed #93** `0x1400184a3` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x1400184a3
- **seed #94** `0x1400184f3` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x1400184f3
- **seed #95** `0x1400185f8` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x1400185f8
- **seed #96** `0x140018656` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140018656
- **seed #97** `0x140018896` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x140018896
- **seed #98** `0x1400188d7` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x1400188d7
- **seed #99** `0x14001894c` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14001894c
- **seed #100** `0x14001899f` | reason=`off_graph` | reached_LONG=`False` | len=1
    - path: 0x14001899f

## Methodology notes

1. Alt first-handler seed VAs come from the 9-byte anchor `48 83 e4 f0 48 83 ec 08 e9 rel32` observed universally at alt-dispatcher call-sites (Stage 8).
2. (K1,K2,K3) are the LAST three `movabs r64, imm64` immediates in each handler body preceding `jmp reg`. This mirrors the primary-pool K-formula shape documented in `PRIMARY_K_FORMULA_SOLVED.md`.
3. `next_va` is computed for each candidate (base,formula) and checked against the alt-set (9566) ∪ LONG-set (161). If neither, the chain terminates `off_graph`.
4. VIP is either 0 (static) or `cur_va - base` (dynamic — re-derived from the current handler VA each hop).
5. Score = chains-reaching-LONG × 1e7 + chains-stepped. Winner is the top (base,formula,vip) by that score.
