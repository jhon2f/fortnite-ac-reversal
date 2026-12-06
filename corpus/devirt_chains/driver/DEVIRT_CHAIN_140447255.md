# Devirtualized pseudocode — chain driver_140447255

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140447255` |
| seed | `0xebadd156cfd13fbe` |
| insns_emulated | `4000` |
| expected_insns | `888` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3f2f58633fec5c19` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 833 |
| raw mem_writes | 7180 |
| stmts after lifting | 8013 |
| constant-only writes before fold | 7370 |
| constant-only writes after fold  | 7370 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 6702 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x3f2f58633fec4445
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x3f2f58633fec5c1b
```

## CSE common sub-expressions

```
    t1 = (v4815 ^ v4811)
    t2 = (v4817 * v4811)
    t3 = (v4828 >> 0x3c)
    t4 = (v4837 >> 0x20)
    t5 = (v4839 >> (zext<64>(extract<7:0>(v4830)) & 0x3f))
    t6 = (v4846 ^ v4824)
    t7 = (v4861 * v4811)
    t8 = (v4872 ^ v4534)
    t9 = (v4876 * v4534)
   t10 = (v4887 >> 0x3c)
   t11 = (v4896 >> 0x20)
   t12 = (v4898 >> (zext<64>(extract<7:0>(v4889)) & 0x3f))
   t13 = (v4905 ^ v4883)
   t14 = (v4912 * v4534)
   t15 = (v4919 ^ v4868)
   t16 = concat(0x0, ((v4994 == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v4998)
   t18 = (v5010 ^ v5008)
   t19 = (v5012 * v5008)
   t20 = (v5023 >> 0x3c)
   t21 = (v5032 >> 0x20)
   t22 = (v5034 >> (zext<64>(extract<7:0>(v5025)) & 0x3f))
   t23 = (v5041 ^ v5019)
   t24 = (v5048 * v5008)
   t25 = (v5055 ^ v4868)
   t26 = concat(0x0, ((v5081 == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v5085)
   t28 = (v5097 ^ v5095)
   t29 = (v5099 * v5095)
   t30 = (v5110 >> 0x3c)
   t31 = (v5119 >> 0x20)
   t32 = (v5121 >> (zext<64>(extract<7:0>(v5112)) & 0x3f))
   t33 = (v5128 ^ v5106)
   t34 = (v5135 * v5095)
   t35 = (v5142 ^ v4868)
   t36 = concat(0x0, ((v5168 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v5181)
   t38 = (v5218 ^ v5216)
   t39 = (v5220 * v5216)
   t40 = (v5231 >> 0x3c)
   t41 = (v5240 >> 0x20)
   t42 = (v5242 >> (zext<64>(extract<7:0>(v5233)) & 0x3f))
   t43 = (v5249 ^ v5227)
   t44 = (v5256 * v5216)
   t45 = (v5263 ^ v4868)
   t46 = (v5316 + v5308)
   t47 = (v5869 - v5871)
   t48 = -(v5871)
   t49 = (v5958 - v5960)
   t50 = (v6008 & v6018)
   t51 = (v6043 >> 0x29)
   t52 = zext<?>(v6054)
   t53 = zext<?>(v6070)
   t54 = zext<?>(v6094)
   t55 = (v6095 << 0x29)
   t56 = (v6117 - v5997)
   t57 = (v6110 - v6191)
   t58 = concat(extract<63:8>(v6444), 0x1)
   t59 = -(v6556)
   t60 = zext<?>(v6658)
   t61 = zext<?>(v6661)
   t62 = zext<?>(v6678)
   t63 = (v6697 + v5267)
   t64 = zext<?>(v6767)
   t65 = zext<?>(v6770)
   t66 = (v6705 >> 0x20)
   t67 = zext<?>(v6879)
   t68 = extract<63:56>(v2048)
   t69 = extract<55:48>(v2048)
   t70 = extract<47:40>(v2048)
   t71 = extract<39:32>(v2048)
   t72 = extract<31:24>(v2048)
   t73 = extract<23:16>(v2048)
   t74 = extract<15:8>(v2048)
   t75 = extract<63:56>(v2050)
   t76 = extract<55:48>(v2050)
   t77 = extract<47:40>(v2050)
   t78 = extract<39:32>(v2050)
   t79 = extract<31:24>(v2050)
   t80 = extract<23:16>(v2050)
   t81 = extract<15:8>(v2050)
   t82 = extract<63:56>(v2054)
   t83 = extract<55:48>(v2054)
   t84 = extract<47:40>(v2054)
   t85 = extract<39:32>(v2054)
   t86 = extract<31:24>(v2054)
   t87 = extract<23:16>(v2054)
   t88 = extract<15:8>(v2054)
   t89 = extract<63:56>(v2058)
   t90 = extract<55:48>(v2058)
   t91 = extract<47:40>(v2058)
   t92 = extract<39:32>(v2058)
   t93 = extract<31:24>(v2058)
   t94 = extract<23:16>(v2058)
   t95 = extract<15:8>(v2058)
   t96 = extract<63:56>(v2056)
   t97 = extract<55:48>(v2056)
   t98 = extract<47:40>(v2056)
   t99 = extract<39:32>(v2056)
  t100 = extract<31:24>(v2056)
  t101 = extract<23:16>(v2056)
  t102 = extract<15:8>(v2056)
  t103 = extract<63:56>(v2051)
  t104 = extract<55:48>(v2051)
  t105 = extract<47:40>(v2051)
  t106 = extract<39:32>(v2051)
  t107 = extract<31:24>(v2051)
  t108 = extract<23:16>(v2051)
  t109 = extract<15:8>(v2051)
  t110 = extract<63:56>(v2053)
  t111 = extract<55:48>(v2053)
  t112 = extract<47:40>(v2053)
  t113 = extract<39:32>(v2053)
  t114 = extract<31:24>(v2053)
  t115 = extract<23:16>(v2053)
  t116 = extract<15:8>(v2053)
  t117 = extract<63:56>(v2055)
  t118 = extract<55:48>(v2055)
  t119 = extract<47:40>(v2055)
  t120 = extract<39:32>(v2055)
  t121 = extract<31:24>(v2055)
  t122 = extract<23:16>(v2055)
  t123 = extract<15:8>(v2055)
  t124 = extract<63:56>(v2057)
  t125 = extract<55:48>(v2057)
  t126 = extract<47:40>(v2057)
  t127 = extract<39:32>(v2057)
  t128 = extract<31:24>(v2057)
  t129 = extract<23:16>(v2057)
  t130 = extract<15:8>(v2057)
  t131 = extract<63:56>(v2403)
  t132 = extract<55:48>(v2403)
  t133 = extract<47:40>(v2403)
  t134 = extract<39:32>(v2403)
  t135 = extract<31:24>(v2403)
  t136 = extract<23:16>(v2403)
  t137 = extract<15:8>(v2403)
  t138 = extract<63:56>(v2059)
  t139 = extract<55:48>(v2059)
  t140 = extract<47:40>(v2059)
  t141 = extract<39:32>(v2059)
  t142 = extract<31:24>(v2059)
  t143 = extract<23:16>(v2059)
  t144 = extract<15:8>(v2059)
  t145 = extract<63:56>(v2049)
  t146 = extract<55:48>(v2049)
  t147 = extract<47:40>(v2049)
  t148 = extract<39:32>(v2049)
  t149 = extract<31:24>(v2049)
  t150 = extract<23:16>(v2049)
  t151 = extract<15:8>(v2049)
  t152 = extract<63:56>(v2805)
  t153 = extract<55:48>(v2805)
  t154 = extract<47:40>(v2805)
  t155 = extract<39:32>(v2805)
  t156 = extract<31:24>(v2805)
  t157 = extract<23:16>(v2805)
  t158 = extract<15:8>(v2805)
  t159 = extract<63:56>(v2983)
  t160 = extract<55:48>(v2983)
  t161 = extract<47:40>(v2983)
  t162 = extract<39:32>(v2983)
  t163 = extract<31:24>(v2983)
  t164 = extract<23:16>(v2983)
  t165 = extract<15:8>(v2983)
  t166 = extract<63:56>(v2996)
  t167 = extract<55:48>(v2996)
  t168 = extract<47:40>(v2996)
  t169 = extract<39:32>(v2996)
  t170 = extract<31:24>(v2996)
  t171 = extract<23:16>(v2996)
  t172 = extract<15:8>(v2996)
  t173 = extract<63:56>(v3011)
  t174 = extract<55:48>(v3011)
  t175 = extract<47:40>(v3011)
  t176 = extract<39:32>(v3011)
  t177 = extract<31:24>(v3011)
  t178 = extract<23:16>(v3011)
  t179 = extract<15:8>(v3011)
  t180 = extract<63:56>(v3026)
  t181 = extract<55:48>(v3026)
  t182 = extract<47:40>(v3026)
  t183 = extract<39:32>(v3026)
  t184 = extract<31:24>(v3026)
  t185 = extract<23:16>(v3026)
  t186 = extract<15:8>(v3026)
  t187 = extract<63:56>(v3039)
  t188 = extract<55:48>(v3039)
  t189 = extract<47:40>(v3039)
  t190 = extract<39:32>(v3039)
  t191 = extract<31:24>(v3039)
  t192 = extract<23:16>(v3039)
  t193 = extract<15:8>(v3039)
  t194 = extract<63:56>(v3052)
  t195 = extract<55:48>(v3052)
  t196 = extract<47:40>(v3052)
  t197 = extract<39:32>(v3052)
  t198 = extract<31:24>(v3052)
  t199 = extract<23:16>(v3052)
  t200 = extract<15:8>(v3052)
  t201 = (v4972 - v4979)
  t202 = extract<31:0>(v4996)
  t203 = ((v4994 == 1) ? 0x1 : 0x0)
  t204 = (v5059 - v5066)
  t205 = extract<31:0>(v5083)
  t206 = ((v5081 == 1) ? 0x1 : 0x0)
  t207 = (v5146 - v5153)
  t208 = ((v5168 == 1) ? 0x1 : 0x0)
  t209 = extract<31:0>(v5170)
  t210 = (v5085 & v4998)
  t211 = extract<63:56>(v5267)
  t212 = extract<55:48>(v5267)
  t213 = extract<47:40>(v5267)
  t214 = extract<39:32>(v5267)
  t215 = extract<31:24>(v5267)
  t216 = extract<23:16>(v5267)
  t217 = extract<15:8>(v5267)
  t218 = extract<63:56>(v5974)
  t219 = extract<55:48>(v5974)
  t220 = extract<47:40>(v5974)
  t221 = extract<39:32>(v5974)
  t222 = extract<31:24>(v5974)
  t223 = extract<23:16>(v5974)
  t224 = extract<15:8>(v5974)
  t225 = extract<31:0>(v6045)
  t226 = (extract<31:0>(v6045) + zext<?>(v6064))
  t227 = (v6070 - (v6054 + zext<?>(v6088)))
  t228 = extract<63:56>(v5950)
  t229 = extract<55:48>(v5950)
  t230 = extract<47:40>(v5950)
  t231 = extract<39:32>(v5950)
  t232 = extract<31:24>(v5950)
  t233 = extract<23:16>(v5950)
  t234 = extract<15:8>(v5950)
  t235 = extract<63:56>(v6444)
  t236 = extract<55:48>(v6444)
  t237 = extract<47:40>(v6444)
  t238 = extract<39:32>(v6444)
  t239 = extract<31:24>(v6444)
  t240 = extract<23:16>(v6444)
  t241 = extract<15:8>(v6444)
  t242 = extract<63:56>(v6131)
  t243 = extract<55:48>(v6131)
  t244 = extract<47:40>(v6131)
  t245 = extract<39:32>(v6131)
  t246 = extract<31:24>(v6131)
  t247 = extract<23:16>(v6131)
  t248 = extract<15:8>(v6131)
  t249 = extract<63:56>(v6205)
  t250 = extract<55:48>(v6205)
  t251 = extract<47:40>(v6205)
  t252 = extract<39:32>(v6205)
  t253 = extract<31:24>(v6205)
  t254 = extract<23:16>(v6205)
  t255 = extract<15:8>(v6205)
  t256 = extract<63:56>(v6537)
  t257 = extract<55:48>(v6537)
  t258 = extract<47:40>(v6537)
  t259 = extract<39:32>(v6537)
  t260 = extract<31:24>(v6537)
  t261 = extract<23:16>(v6537)
  t262 = extract<15:8>(v6537)
  t263 = extract<63:56>(v6572)
  t264 = extract<55:48>(v6572)
  t265 = extract<47:40>(v6572)
  t266 = extract<39:32>(v6572)
  t267 = extract<31:24>(v6572)
  t268 = extract<23:16>(v6572)
  t269 = extract<15:8>(v6572)
  t270 = (v6658 & extract<31:0>(v5170))
  t271 = extract<31:0>(v6705)
  t272 = (v6767 - 0xd84a1efb)
  t273 = (extract<31:0>(v6872) - 0x570b761d)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400262ec: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407ea533: mov rbp, rsp
    rbp = v2770;

    // 0x1407ea53d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1407ea548: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1407ea554: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1407ea563: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1407ea57d: mov rdi, rcx
    rdi = v2850;

    // 0x1407ea5cc: mov r10, rdi
    r10 = v2852;

    // 0x1407ea605: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1407ea611: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1407ea61a: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1407ea622: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1407ea631: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1407ea639: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1407ea648: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1407ea654: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1407ea6b3: sub rax, rcx
    rax = v3156;

    // 0x1407ea6c6: add r9, rcx
    r9 = v3182;

    // 0x1407ea6cd: add r9, rdx
    r9 = v3190;

    // 0x1407ea6d9: mov rcx, rdi
    rcx = v3024;

    // 0x1407ea6e0: mov rbx, rdi
    rbx = v3024;

    // 0x1407ea6f4: mov r14, rsi
    r14 = v3259;

    // 0x1407ea70d: add r14, rax
    r14 = v3283;

    // 0x1407ea717: mov rdx, r13
    rdx = v3306;

    // 0x1407ea71e: add rdx, r14
    rdx = v3298;

    // 0x1407ea72e: mov r9, rdx
    r9 = v3319;

    // 0x1407ea764: mov r11, r9
    r11 = v3338;

    // 0x1407ea7c0: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3024;

    // 0x1407ea7c4: mov rax, rbx
    rax = v3586;

    // 0x1407ea81f: or r10, rax
    r10 = v3744;

    // 0x1407ea82c: mov r14, qword ptr [rbp - 0x20]
    r14 = v2831;

    // 0x1407ea83d: mov r11, r10
    r11 = v3760;

    // 0x1407ea851: mov r15, rbx
    r15 = v3586;

    // 0x1407ea854: mov rsi, rbx
    rsi = v3586;

    // 0x1407ea857: xor rsi, rdx
    rsi = v3807;

    // 0x1407ea85e: mov rcx, rsi
    rcx = v3820;

    // 0x1407ea865: mov rdi, rsi
    rdi = v3820;

    // 0x1407ea883: mov r10, rdi
    r10 = v3866;

    // 0x1407ea890: mov rsi, r15
    rsi = v3809;

    // 0x1407ea893: xor rsi, rax
    rsi = v3872;

    // 0x1407ea89a: mov rcx, rsi
    rcx = v3883;

    // 0x1407ea8a1: mov rdx, rsi
    rdx = v3883;

    // 0x1407ea8b5: mov r8, r15
    r8 = v3809;

    // 0x1407ea8b8: xor r8, rdi
    r8 = v3912;

    // 0x1407ea8bf: mov rcx, r8
    rcx = v3923;

    // 0x1407ea8c6: mov r9, r8
    r9 = v3923;

    // 0x1407ea8f8: mov rsi, r15
    rsi = v3809;

    // 0x1407ea8fb: xor rsi, rax
    rsi = v3990;

    // 0x1407ea902: mov rcx, rsi
    rcx = v4001;

    // 0x1407ea909: mov r8, rsi
    r8 = v4001;

    // 0x1407ea92a: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2852;

    // 0x1407ea935: add rbx, r11
    rbx = v3794;

    // 0x1407ea969: mov r8, r15
    r8 = v3809;

    // 0x1407ea96c: xor r8, rdi
    r8 = v4126;

    // 0x1407ea973: mov rcx, r8
    rcx = v4137;

    // 0x1407ea97a: mov r9, r8
    r9 = v4137;

    // 0x1407ea9a0: mov r10, rdx
    r10 = v4201;

    // 0x1407ea9ad: mov r8, r15
    r8 = v3809;

    // 0x1407ea9b0: xor r8, rdx
    r8 = v4205;

    // 0x1407ea9b7: mov rcx, r8
    rcx = v4216;

    // 0x1407ea9be: mov rdi, r8
    rdi = v4216;

    // 0x1407ea9e0: mov rsi, r15
    rsi = v3809;

    // 0x1407ea9e3: xor rsi, rdx
    rsi = v4274;

    // 0x1407ea9ea: mov rcx, rsi
    rcx = v4285;

    // 0x1407ea9f1: mov rbx, rsi
    rbx = v4285;

    // 0x1407eaa06: mov rcx, r14
    rcx = v3769;

    // 0x1407eaa13: mov r10, r14
    r10 = v3769;

    // 0x1407eaa16: mov r9, qword ptr [rbp - 0x80]
    r9 = v3093;

    // 0x1407eaa1a: mov rcx, rdx
    rcx = v4344;

    // 0x1407eaa2e: sub rdx, rax
    rdx = v4370;

    // 0x1407eaa61: mov rdi, r15
    rdi = v3809;

    // 0x1407eaa64: xor rdi, rsi
    rdi = v4429;

    // 0x1407eaa6b: mov rcx, rdi
    rcx = v4440;

    // 0x1407eaa72: mov r8, rdi
    r8 = v4440;

    // 0x1407eaab5: mov r11, r15
    r11 = v3809;

    // 0x1407eaab8: mov r8, r15
    r8 = v3809;

    // 0x1407eaabb: xor r8, rsi
    r8 = v4534;

    // 0x1407eaac2: mov rcx, r8
    rcx = v4547;

    // 0x1407eaac9: mov r9, r8
    r9 = v4547;

    // 0x1407eab06: mov r9, r11
    r9 = v4536;

    // 0x1407eab09: xor r9, r8
    r9 = v4632;

    // 0x1407eab10: mov rcx, r9
    rcx = v4643;

    // 0x1407eab17: mov r11, r9
    r11 = v4643;

    // 0x1407eab3e: add rdx, rax
    rdx = v4325;

    // 0x1407eab41: mov rax, r11
    rax = v4710;

    // 0x1407eab44: sub rax, rdx
    rax = v4736;

    // 0x1407eab90: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2996;

    // 0x1407eab94: mov r8, rbx
    r8 = v4813;

    // 0x1407eab97: xor r8, rdi
    r8 = t1;

    // 0x1407eab9a: imul r8, rdi
    r8 = t2;

    // 0x1407eab9e: mov rcx, r8
    rcx = v4824;

    // 0x1407eaba1: shr rcx, 0x3c
    rcx = t3;

    // 0x1407eaba5: mov rax, r8
    rax = v4824;

    // 0x1407eaba8: shr rax, 0x20
    rax = t4;

    // 0x1407eabac: shr rax, cl
    rax = t5;

    // 0x1407eabaf: add r15, rdx
    r15 = v4728;

    // 0x1407eabb2: xor rax, r8
    rax = t6;

    // 0x1407eabb5: imul rax, rdi
    rax = t7;

    // 0x1407eabb9: mov rdx, rbx
    rdx = v4813;

    // 0x1407eabbc: mov r11, rbx
    r11 = v4813;

    // 0x1407eabbf: xor rdx, rsi
    rdx = t8;

    // 0x1407eabc2: imul rdx, rsi
    rdx = t9;

    // 0x1407eabc6: mov rcx, rdx
    rcx = v4883;

    // 0x1407eabc9: shr rcx, 0x3c
    rcx = t10;

    // 0x1407eabcd: mov rdi, rdx
    rdi = v4883;

    // 0x1407eabd0: shr rdi, 0x20
    rdi = t11;

    // 0x1407eabd4: shr rdi, cl
    rdi = t12;

    // 0x1407eabd7: xor rdi, rdx
    rdi = t13;

    // 0x1407eabda: imul rdi, rsi
    rdi = t14;

    // 0x1407eabe1: mov r12, r10
    r12 = v4346;

    // 0x1407eabf8: sub rdx, r15
    rdx = v4943;

    // 0x1407eac06: mov r9, rdx
    r9 = v4966;

    // 0x1407eac09: xor rdi, rax
    rdi = t15;

    // 0x1407eac1b: sete dl
    rdx = t16;

    // 0x1407eac1e: mov r8d, edx
    r8 = t17;

    // 0x1407eac2e: mov rsi, r11
    rsi = v4874;

    // 0x1407eac31: xor rsi, rdx
    rsi = t18;

    // 0x1407eac34: imul rsi, rdx
    rsi = t19;

    // 0x1407eac38: mov rcx, rsi
    rcx = v5019;

    // 0x1407eac3b: shr rcx, 0x3c
    rcx = t20;

    // 0x1407eac3f: mov rdi, rsi
    rdi = v5019;

    // 0x1407eac42: shr rdi, 0x20
    rdi = t21;

    // 0x1407eac46: shr rdi, cl
    rdi = t22;

    // 0x1407eac49: xor rdi, rsi
    rdi = t23;

    // 0x1407eac4c: imul rdi, rdx
    rdi = t24;

    // 0x1407eac50: xor rdi, rax
    rdi = t25;

    // 0x1407eac62: sete dl
    rdx = t26;

    // 0x1407eac65: mov r10d, edx
    r10 = t27;

    // 0x1407eac75: mov rsi, r11
    rsi = v4874;

    // 0x1407eac78: xor rsi, rdx
    rsi = t28;

    // 0x1407eac7b: imul rsi, rdx
    rsi = t29;

    // 0x1407eac7f: mov rcx, rsi
    rcx = v5106;

    // 0x1407eac82: shr rcx, 0x3c
    rcx = t30;

    // 0x1407eac86: mov rdi, rsi
    rdi = v5106;

    // 0x1407eac89: shr rdi, 0x20
    rdi = t31;

    // 0x1407eac8d: shr rdi, cl
    rdi = t32;

    // 0x1407eac90: xor rdi, rsi
    rdi = t33;

    // 0x1407eac93: imul rdi, rdx
    rdi = t34;

    // 0x1407eac97: xor rdi, rax
    rdi = t35;

    // 0x1407eaca9: sete dl
    rdx = t36;

    // 0x1407eacaf: mov ecx, r10d
    rcx = t27;

    // 0x1407eacb2: and ecx, r8d
    rcx = t37;

    // 0x1407eacb9: mov rbx, rdx
    rbx = v5196;

    // 0x1407eacca: mov rsi, r11
    rsi = v4874;

    // 0x1407eaccd: xor rsi, rdx
    rsi = t38;

    // 0x1407eacd0: imul rsi, rdx
    rsi = t39;

    // 0x1407eacd4: mov rcx, rsi
    rcx = v5227;

    // 0x1407eacd7: shr rcx, 0x3c
    rcx = t40;

    // 0x1407eacdb: mov rdi, rsi
    rdi = v5227;

    // 0x1407eacde: shr rdi, 0x20
    rdi = t41;

    // 0x1407eace2: shr rdi, cl
    rdi = t42;

    // 0x1407eace5: xor rdi, rsi
    rdi = t43;

    // 0x1407eace8: imul rdi, rdx
    rdi = t44;

    // 0x1407eacec: xor rdi, rax
    rdi = t45;

    // 0x1407eacf6: mov rax, rdi
    rax = v5267;

    // 0x1407eacf9: sub rax, r15
    rax = v5285;

    // 0x1407eacfc: mov r8, r9
    r8 = v4970;

    // 0x1407ead06: sub rax, r9
    rax = v5287;

    // 0x1407ead13: add r9, rax
    r9 = t46;

    // 0x1407ead20: mov rax, qword ptr [rbp - 0x88]
    rax = v3078;

    // 0x1407ead27: mov r10, rax
    r10 = v5328;

    // 0x1407ead2a: xor r10, rsi
    r10 = v5326;

    // 0x1407ead31: mov rcx, r10
    rcx = v5339;

    // 0x1407ead38: mov rdx, r10
    rdx = v5339;

    // 0x1407ead3f: shr rdx, cl
    rdx = v5354;

    // 0x1407ead4c: mov r14, rax
    r14 = v5328;

    // 0x1407ead4f: xor r14, r11
    r14 = v5368;

    // 0x1407ead56: mov rcx, r14
    rcx = v5379;

    // 0x1407ead5d: mov rdi, r14
    rdi = v5379;

    // 0x1407ead8f: mov r14, rax
    r14 = v5328;

    // 0x1407ead92: mov rsi, rax
    rsi = v5328;

    // 0x1407ead95: xor rsi, rdx
    rsi = v5446;

    // 0x1407ead9c: mov rcx, rsi
    rcx = v5459;

    // 0x1407eada3: mov r10, rsi
    r10 = v5459;

    // 0x1407eadd2: add rdx, r15
    rdx = v4853;

    // 0x1407eaddf: sub rsi, rdx
    rsi = v5538;

    // 0x1407eae02: mov rax, r14
    rax = v5448;

    // 0x1407eae05: mov r8, r14
    r8 = v5448;

    // 0x1407eae08: xor rax, r11
    rax = v5574;

    // 0x1407eae0f: mov rcx, rax
    rcx = v5587;

    // 0x1407eae16: mov r14, rax
    r14 = v5587;

    // 0x1407eae2a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3202;

    // 0x1407eae2e: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4063;

    // 0x1407eae6b: xor r8, rax
    r8 = v5686;

    // 0x1407eae72: mov rcx, r8
    rcx = v5695;

    // 0x1407eae79: mov r12, r8
    r12 = v5695;

    // 0x1407eae8d: sub r12, r15
    r12 = v5735;

    // 0x1407eae90: sub r12, qword ptr [rbp - 0xa8]
    r12 = v5742;

    // 0x1407eae97: sub r12, r9
    r12 = v5750;

    // 0x1407eae9a: sub r12, rsi
    r12 = v5758;

    // 0x1407eaeaa: add rdx, qword ptr [rbp - 0x98]
    rdx = v2792;

    // 0x1407eaeb1: add rdx, rsi
    rdx = v5784;

    // 0x1407eaec5: add rcx, rax
    rcx = v5802;

    // 0x1407eaecc: mov rax, qword ptr [rbp - 0x28]
    rax = v4953;

    // 0x1407eaed0: or rax, qword ptr [rbp - 0x70]
    rax = v4352;

    // 0x1407eaed4: mov r15, qword ptr [rbp - 0x58]
    r15 = v5196;

    // 0x1407eaed8: or rax, r15
    rax = v5842;

    // 0x1407eaedb: mov r12, qword ptr [rbp - 0x60]
    r12 = v4245;

    // 0x1407eaedf: mov rdx, r12
    rdx = v5851;

    // 0x1407eaee2: or rdx, qword ptr [rbp - 0x10]
    rdx = v4681;

    // 0x1407eaee6: or rdx, rax
    rdx = v5844;

    // 0x1407eaee9: mov rax, qword ptr [rbp - 0x118]
    rax = v2805;

    // 0x1407eaef0: mov r14, qword ptr [rbp - 0x90]
    r14 = v3026;

    // 0x1407eaef7: sub rax, r14
    rax = t47;

    // 0x1407eaefe: or r13, qword ptr [rbp - 0xb0]
    r13 = v5548;

    // 0x1407eaf05: mov rax, qword ptr [rbp - 0x20]
    rax = v2831;

    // 0x1407eaf11: mov r10, qword ptr [rbp - 0x108]
    r10 = v3065;

    // 0x1407eaf18: mov rax, r10
    rax = v5911;

    // 0x1407eaf1e: sub rax, r14
    rax = t48;

    // 0x1407eaf21: sub rax, rdx
    rax = v5922;

    // 0x1407eaf24: add rdx, r14
    rdx = v5871;

    // 0x1407eaf2b: add rax, rdx
    rax = v5938;

    // 0x1407eaf2e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3039;

    // 0x1407eaf32: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2983;

    // 0x1407eaf39: sub rcx, rdx
    rcx = t49;

    // 0x1407eaf40: add rcx, rdx
    rcx = v5960;

    // 0x1407eaf47: mov r14, r10
    r14 = v5911;

    // 0x1407eaf4a: mov rcx, r10
    rcx = v5911;

    // 0x1407eaf4d: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2996;

    // 0x1407eaf51: or rcx, rbx
    rcx = v5997;

    // 0x1407eaf54: lea rdx, [r10 + rbx]
    rdx = v5997;

    // 0x1407eaf58: mov rsi, rdx
    rsi = v6006;

    // 0x1407eaf68: mov rdi, r10
    rdi = v5911;

    // 0x1407eaf6e: and rsi, rcx
    rsi = t50;

    // 0x1407eaf75: mov r8, rbx
    r8 = v5997;

    // 0x1407eaf78: shr r8, 0x29
    r8 = t51;

    // 0x1407eaf7f: or r9d, r8d
    r9 = t52;

    // 0x1407eaf85: adc r14d, r8d
    r14 = t53;

    // 0x1407eaf8e: sbb r14d, r9d
    r14 = t54;

    // 0x1407eaf91: shl r14, 0x29
    r14 = t55;

    // 0x1407eaf95: or r14, rdx
    r14 = v6103;

    // 0x1407eaf98: mov r11, r14
    r11 = v6110;

    // 0x1407eaf9b: sub r11, rbx
    r11 = t56;

    // 0x1407eafa2: add r11, rbx
    r11 = v5997;

    // 0x1407eafae: or rsi, qword ptr [rbp - 0xc0]
    rsi = v4777;

    // 0x1407eafb5: or rsi, r15
    rsi = v6150;

    // 0x1407eafb8: or rsi, r13
    rsi = v6157;

    // 0x1407eafc5: imul rdi, rsi
    rdi = v6171;

    // 0x1407eafd6: imul rsi, qword ptr [rbp - 0x120]
    rsi = v3009;

    // 0x1407eafde: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3011;

    // 0x1407eafe5: sub r14, rdx
    r14 = t57;

    // 0x1407eafec: add r14, rdx
    r14 = v6191;

    // 0x1407eafef: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4681;

    // 0x1407eaff3: or rcx, qword ptr [rbp - 0x70]
    rcx = v4352;

    // 0x1407eaffb: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3760;

    // 0x1407eb002: mov r8, rdx
    r8 = v6233;

    // 0x1407eb025: add r8, rdx
    r8 = v6233;

    // 0x1407eb02e: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3024;

    // 0x1407eb036: add r10, rdi
    r10 = v6261;

    // 0x1407eb03d: add r8, r10
    r8 = v6253;

    // 0x1407eb04e: add r9, rdi
    r9 = v6261;

    // 0x1407eb051: sub r9, r10
    r9 = v6308;

    // 0x1407eb054: add rdi, rdx
    rdi = v6261;

    // 0x1407eb057: sub rdi, r10
    rdi = v6324;

    // 0x1407eb05a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4953;

    // 0x1407eb062: add r8, r9
    r8 = v6294;

    // 0x1407eb065: sub rdi, r9
    rdi = v6332;

    // 0x1407eb068: mov r10, r13
    r10 = v5885;

    // 0x1407eb06b: or r10, r15
    r10 = v5842;

    // 0x1407eb072: add rdi, r8
    rdi = v6346;

    // 0x1407eb075: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4603;

    // 0x1407eb083: mov r15, qword ptr [rbp - 0x90]
    r15 = v3026;

    // 0x1407eb08a: sub r15, rdx
    r15 = v6392;

    // 0x1407eb09b: mov r12, qword ptr [rbp - 0x130]
    r12 = v2673;

    // 0x1407eb0a2: mov r9, qword ptr [rbp - 0x18]
    r9 = v5814;

    // 0x1407eb0af: mov rax, qword ptr [rbp - 0x30]
    rax = v5974;

    // 0x1407eb0d5: setne al
    rax = t58;

    // 0x1407eb0d8: or al, r8b
    rax = t58;

    // 0x1407eb0db: and al, bl
    rax = t58;

    // 0x1407eb0e0: or rax, rcx
    rax = v6517;

    // 0x1407eb0e3: or rax, r10
    rax = v6519;

    // 0x1407eb0e6: imul rax, r15
    rax = v6394;

    // 0x1407eb0ea: add rax, rdx
    rax = v6533;

    // 0x1407eb0f5: mov rax, qword ptr [rbp - 0x138]
    rax = v3052;

    // 0x1407eb0fc: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3078;

    // 0x1407eb103: sub rcx, rax
    rcx = t59;

    // 0x1407eb10a: add rcx, rax
    rcx = v6556;

    // 0x1407eb11f: mov r10, qword ptr [rbp - 0x98]
    r10 = v2792;

    // 0x1407eb130: mov r8, qword ptr [rbp - 0x20]
    r8 = v2831;

    // 0x1407eb13c: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3093;

    // 0x1407eb152: mov edi, dword ptr [rbp - 0x3c]
    rdi = t60;

    // 0x1407eb155: and edi, dword ptr [rbp - 0x38]
    rdi = t61;

    // 0x1407eb15d: mov r15d, dword ptr [rbp - 0x40]
    r15 = t62;

    // 0x1407eb174: add rdi, qword ptr [rbp - 0xc8]
    rdi = t63;

    // 0x1407eb181: mov r14, r8
    r14 = v6611;

    // 0x1407eb1a4: mov r9d, edi
    r9 = t64;

    // 0x1407eb1a7: sub r9d, ebx
    r9 = t65;

    // 0x1407eb1ad: sub r9d, r8d
    r9 = t65;

    // 0x1407eb1c3: mov r8, r14
    r8 = v6722;

    // 0x1407eb1e9: shr rdi, 0x20
    rdi = t66;

    // 0x1407eb1ed: sub edi, r8d
    rdi = t67;

    // 0x1407eb1f3: sub edi, ecx
    rdi = t67;

    // 0x1407eb20e: mov rdi, r10
    rdi = v6593;

    // 0x1407eb231: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2818;

    // 0x1407eb29d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4245;

    // 0x1407eb2af: add rax, rcx
    rax = v7131;

    // 0x1407eb2b7: sub rcx, rax
    rcx = v7127;

    // 0x1407eb2c4: add rdx, rcx
    rdx = v7153;

    // 0x1407eb2da: sub rcx, rdx
    rcx = v7145;

    // 0x1407eb2dd: add rsi, rcx
    rsi = v7167;

    // 0x1407eb2e5: sub rcx, rsi
    rcx = v7173;

    // 0x1407eb2f2: add r8, rcx
    r8 = v7201;

    // 0x1407eb2f9: add rdi, r9
    rdi = v6980;

    // 0x1407eb2fc: add rdi, rax
    rdi = v7215;

    // 0x1407eb2ff: add rdi, rdx
    rdi = v7223;

    // 0x1407eb302: add rdi, rsi
    rdi = v7231;

    // 0x1407eb305: add rdi, r8
    rdi = v7239;

    // 0x1407eb320: pop rbp
    rbp = v2057;

    // 0x1404269df: mov rsp, r12
    rsp = v6418;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5950;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6444;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6131;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6205;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6375;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6537;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6572;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404269ef: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t68;
    *(uint8_t*)0x7fff001fee4e = t69;
    *(uint8_t*)0x7fff001fee4d = t70;
    *(uint8_t*)0x7fff001fee4c = t71;
    *(uint8_t*)0x7fff001fee4b = t72;
    *(uint8_t*)0x7fff001fee4a = t73;
    *(uint8_t*)0x7fff001fee49 = t74;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t75;
    *(uint8_t*)0x7fff001fee76 = t76;
    *(uint8_t*)0x7fff001fee75 = t77;
    *(uint8_t*)0x7fff001fee74 = t78;
    *(uint8_t*)0x7fff001fee73 = t79;
    *(uint8_t*)0x7fff001fee72 = t80;
    *(uint8_t*)0x7fff001fee71 = t81;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t82;
    *(uint8_t*)0x7fff001fee96 = t83;
    *(uint8_t*)0x7fff001fee95 = t84;
    *(uint8_t*)0x7fff001fee94 = t85;
    *(uint8_t*)0x7fff001fee93 = t86;
    *(uint8_t*)0x7fff001fee92 = t87;
    *(uint8_t*)0x7fff001fee91 = t88;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t89;
    *(uint8_t*)0x7fff001feece = t90;
    *(uint8_t*)0x7fff001feecd = t91;
    *(uint8_t*)0x7fff001feecc = t92;
    *(uint8_t*)0x7fff001feecb = t93;
    *(uint8_t*)0x7fff001feeca = t94;
    *(uint8_t*)0x7fff001feec9 = t95;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t96;
    *(uint8_t*)0x7fff001fee26 = t97;
    *(uint8_t*)0x7fff001fee25 = t98;
    *(uint8_t*)0x7fff001fee24 = t99;
    *(uint8_t*)0x7fff001fee23 = t100;
    *(uint8_t*)0x7fff001fee22 = t101;
    *(uint8_t*)0x7fff001fee21 = t102;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t103;
    *(uint8_t*)0x7fff001fef2e = t104;
    *(uint8_t*)0x7fff001fef2d = t105;
    *(uint8_t*)0x7fff001fef2c = t106;
    *(uint8_t*)0x7fff001fef2b = t107;
    *(uint8_t*)0x7fff001fef2a = t108;
    *(uint8_t*)0x7fff001fef29 = t109;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t110;
    *(uint8_t*)0x7fff001fef3e = t111;
    *(uint8_t*)0x7fff001fef3d = t112;
    *(uint8_t*)0x7fff001fef3c = t113;
    *(uint8_t*)0x7fff001fef3b = t114;
    *(uint8_t*)0x7fff001fef3a = t115;
    *(uint8_t*)0x7fff001fef39 = t116;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t117;
    *(uint8_t*)0x7fff001fef46 = t118;
    *(uint8_t*)0x7fff001fef45 = t119;
    *(uint8_t*)0x7fff001fef44 = t120;
    *(uint8_t*)0x7fff001fef43 = t121;
    *(uint8_t*)0x7fff001fef42 = t122;
    *(uint8_t*)0x7fff001fef41 = t123;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t124;
    *(uint8_t*)0x7fff001fef66 = t125;
    *(uint8_t*)0x7fff001fef65 = t126;
    *(uint8_t*)0x7fff001fef64 = t127;
    *(uint8_t*)0x7fff001fef63 = t128;
    *(uint8_t*)0x7fff001fef62 = t129;
    *(uint8_t*)0x7fff001fef61 = t130;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t131;
    *(uint8_t*)0x7fff001fef96 = t132;
    *(uint8_t*)0x7fff001fef95 = t133;
    *(uint8_t*)0x7fff001fef94 = t134;
    *(uint8_t*)0x7fff001fef93 = t135;
    *(uint8_t*)0x7fff001fef92 = t136;
    *(uint8_t*)0x7fff001fef91 = t137;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t138;
    *(uint8_t*)0x7fff001fef9e = t139;
    *(uint8_t*)0x7fff001fef9d = t140;
    *(uint8_t*)0x7fff001fef9c = t141;
    *(uint8_t*)0x7fff001fef9b = t142;
    *(uint8_t*)0x7fff001fef9a = t143;
    *(uint8_t*)0x7fff001fef99 = t144;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t145;
    *(uint8_t*)0x7fff001fefb6 = t146;
    *(uint8_t*)0x7fff001fefb5 = t147;
    *(uint8_t*)0x7fff001fefb4 = t148;
    *(uint8_t*)0x7fff001fefb3 = t149;
    *(uint8_t*)0x7fff001fefb2 = t150;
    *(uint8_t*)0x7fff001fefb1 = t151;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14044726c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400262fd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14002630e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1407ea532: push rbp
    *(uint8_t*)0x7fff001fee37 = t124;
    *(uint8_t*)0x7fff001fee36 = t125;
    *(uint8_t*)0x7fff001fee35 = t126;
    *(uint8_t*)0x7fff001fee34 = t127;
    *(uint8_t*)0x7fff001fee33 = t128;
    *(uint8_t*)0x7fff001fee32 = t129;
    *(uint8_t*)0x7fff001fee31 = t130;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407ea541: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x61;
    *(uint8_t*)0x7fff001fed9e = 0xe;
    *(uint8_t*)0x7fff001fed9d = 0xf6;
    *(uint8_t*)0x7fff001fed9c = 0x24;
    *(uint8_t*)0x7fff001fed9b = 0xd1;
    *(uint8_t*)0x7fff001fed9a = 0x4d;
    *(uint8_t*)0x7fff001fed99 = 0x63;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1407ea54d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t152;
    *(uint8_t*)0x7fff001fed1e = t153;
    *(uint8_t*)0x7fff001fed1d = t154;
    *(uint8_t*)0x7fff001fed1c = t155;
    *(uint8_t*)0x7fff001fed1b = t156;
    *(uint8_t*)0x7fff001fed1a = t157;
    *(uint8_t*)0x7fff001fed19 = t158;
    *(uint64_t*)0x7fff001fed18 = v2805;

    // 0x1407ea55c: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x1407ea577: cmp r11, rax
    *(bytes<0>*)<sym> = 0x96f9e86f7dbc6b18;

    // 0x1407ea5cf: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2852;

    // 0x1407ea5ed: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xf2d57abccb397e15;

    // 0x1407ea5f0: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1407ea5fe: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xf2d57abccb397e16;

    // 0x1407ea601: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x41;
    *(uint8_t*)0x7fff001fee16 = 0x4a;
    *(uint8_t*)0x7fff001fee15 = 0xcd;
    *(uint8_t*)0x7fff001fee14 = 0x59;
    *(uint8_t*)0x7fff001fee13 = 0xfe;
    *(uint8_t*)0x7fff001fee12 = 0x8e;
    *(uint8_t*)0x7fff001fee11 = 0x1e;
    *(uint64_t*)0x7fff001fee10 = v2831;

    // 0x1407ea60a: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t159;
    *(uint8_t*)0x7fff001fed26 = t160;
    *(uint8_t*)0x7fff001fed25 = t161;
    *(uint8_t*)0x7fff001fed24 = t162;
    *(uint8_t*)0x7fff001fed23 = t163;
    *(uint8_t*)0x7fff001fed22 = t164;
    *(uint8_t*)0x7fff001fed21 = t165;
    *(uint64_t*)0x7fff001fed20 = v2983;

    // 0x1407ea616: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t166;
    *(uint8_t*)0x7fff001fedbe = t167;
    *(uint8_t*)0x7fff001fedbd = t168;
    *(uint8_t*)0x7fff001fedbc = t169;
    *(uint8_t*)0x7fff001fedbb = t170;
    *(uint8_t*)0x7fff001fedba = t171;
    *(uint8_t*)0x7fff001fedb9 = t172;
    *(uint64_t*)0x7fff001fedb8 = v2996;

    // 0x1407ea62a: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t173;
    *(uint8_t*)0x7fff001fed0e = t174;
    *(uint8_t*)0x7fff001fed0d = t175;
    *(uint8_t*)0x7fff001fed0c = t176;
    *(uint8_t*)0x7fff001fed0b = t177;
    *(uint8_t*)0x7fff001fed0a = t178;
    *(uint8_t*)0x7fff001fed09 = t179;
    *(uint64_t*)0x7fff001fed08 = v3011;

    // 0x1407ea641: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t180;
    *(uint8_t*)0x7fff001feda6 = t181;
    *(uint8_t*)0x7fff001feda5 = t182;
    *(uint8_t*)0x7fff001feda4 = t183;
    *(uint8_t*)0x7fff001feda3 = t184;
    *(uint8_t*)0x7fff001feda2 = t185;
    *(uint8_t*)0x7fff001feda1 = t186;
    *(uint64_t*)0x7fff001feda0 = v3026;

    // 0x1407ea650: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t187;
    *(uint8_t*)0x7fff001fee06 = t188;
    *(uint8_t*)0x7fff001fee05 = t189;
    *(uint8_t*)0x7fff001fee04 = t190;
    *(uint8_t*)0x7fff001fee03 = t191;
    *(uint8_t*)0x7fff001fee02 = t192;
    *(uint8_t*)0x7fff001fee01 = t193;
    *(uint64_t*)0x7fff001fee00 = v3039;

    // 0x1407ea65c: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t194;
    *(uint8_t*)0x7fff001fecfe = t195;
    *(uint8_t*)0x7fff001fecfd = t196;
    *(uint8_t*)0x7fff001fecfc = t197;
    *(uint8_t*)0x7fff001fecfb = t198;
    *(uint8_t*)0x7fff001fecfa = t199;
    *(uint8_t*)0x7fff001fecf9 = t200;
    *(uint64_t*)0x7fff001fecf8 = v3052;

    // 0x1407ea667: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3065;

    // 0x1407ea672: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3078;

    // 0x1407ea681: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3093;

    // 0x1407ea685: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v3009;

    // 0x1407ea6d0: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3202;

    // 0x1407ea6dc: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3024;

    // 0x1407ea6fb: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x1407ea709: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3283;

    // 0x1407ea778: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407ea77f: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x3fec4445;

    // 0x1407ea7cf: cmp qword ptr [rbp - 0x10], r14
    *(bytes<0>*)<sym> = v3283;

    // 0x1407ea7da: cmp r14, r9
    *(bytes<0>*)<sym> = v3329;

    // 0x1407ea7e6: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407ea7f1: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407ea803: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x7e5eb0c6;

    // 0x1407ea840: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x3f;
    *(uint8_t*)0x7fff001fed46 = 0x2f;
    *(uint8_t*)0x7fff001fed45 = 0x58;
    *(uint8_t*)0x7fff001fed44 = 0x63;
    *(uint8_t*)0x7fff001fed43 = 0x3f;
    *(uint8_t*)0x7fff001fed42 = 0xec;
    *(uint8_t*)0x7fff001fed41 = 0x44;
    *(uint64_t*)0x7fff001fed40 = v3760;

    // 0x1407ea938: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x3f;
    *(uint8_t*)0x7fff001fed66 = 0x2f;
    *(uint8_t*)0x7fff001fed65 = 0x58;
    *(uint8_t*)0x7fff001fed64 = 0x63;
    *(uint8_t*)0x7fff001fed63 = 0x3f;
    *(uint8_t*)0x7fff001fed62 = 0xec;
    *(uint8_t*)0x7fff001fed61 = 0x44;
    *(uint64_t*)0x7fff001fed60 = v4063;

    // 0x1407ea942: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0xe;
    *(uint8_t*)0x7fff001fed36 = 0x40;
    *(uint8_t*)0x7fff001fed35 = 0x66;
    *(uint8_t*)0x7fff001fed34 = 0x31;
    *(uint8_t*)0x7fff001fed33 = 0xf6;
    *(uint8_t*)0x7fff001fed32 = 0x51;
    *(uint8_t*)0x7fff001fed31 = 0x1b;
    *(uint64_t*)0x7fff001fed30 = v4082;

    // 0x1407ea99a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3bad61cb62f3463f;

    // 0x1407ea9cb: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4245;

    // 0x1407eaa0e: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0xf2;

    // 0x1407eaa20: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4352;

    // 0x1407eaa47: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0xd6;
    *(uint8_t*)0x7fff001fed4e = 0xf8;
    *(uint8_t*)0x7fff001fed4d = 0x27;
    *(uint8_t*)0x7fff001fed4c = 0xe0;
    *(uint8_t*)0x7fff001fed4b = 0xda;
    *(uint8_t*)0x7fff001fed4a = 0x5b;
    *(uint8_t*)0x7fff001fed49 = 0xdf;
    *(uint64_t*)0x7fff001fed48 = v4400;

    // 0x1407eaa54: mov dword ptr [rbp - 0x4c], ecx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x1407eaa9b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x96;
    *(uint8_t*)0x7fff001fed56 = 0xa9;
    *(uint8_t*)0x7fff001fed55 = 0xca;
    *(uint8_t*)0x7fff001fed54 = 0xdf;
    *(uint8_t*)0x7fff001fed53 = 0x12;
    *(uint8_t*)0x7fff001fed52 = 0xec;
    *(uint8_t*)0x7fff001fed51 = 0x4b;
    *(uint64_t*)0x7fff001fed50 = v4505;

    // 0x1407eaaa8: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1407eaaec: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x82;
    *(uint8_t*)0x7fff001fed5e = 0xb3;
    *(uint8_t*)0x7fff001fed5d = 0xf3;
    *(uint8_t*)0x7fff001fed5c = 0xd8;
    *(uint8_t*)0x7fff001fed5b = 0xa5;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0xe1;
    *(uint64_t*)0x7fff001fed58 = v4603;

    // 0x1407eaaf9: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1407eab29: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4681;

    // 0x1407eab37: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x37;
    *(uint8_t*)0x7fff001fed3e = 0x3e;
    *(uint8_t*)0x7fff001fed3d = 0xa4;
    *(uint8_t*)0x7fff001fed3c = 0x5a;
    *(uint8_t*)0x7fff001fed3b = 0x54;
    *(uint8_t*)0x7fff001fed3a = 0xb3;
    *(uint8_t*)0x7fff001fed39 = 0x71;
    *(uint64_t*)0x7fff001fed38 = v4710;

    // 0x1407eab64: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc775da9e291ef35b;

    // 0x1407eab6a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4777;

    // 0x1407eab7d: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc775da9e291ef35c;

    // 0x1407eabea: mov dword ptr [rbp - 0x34], r9d
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x1407eabfe: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4953;

    // 0x1407eac18: cmp rdi, rcx
    *(bytes<0>*)<sym> = t201;

    // 0x1407eac1e: mov r8d, edx
    *(bytes<0>*)<sym> = t202;

    // 0x1407eac21: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = t203;
    *(uint32_t*)0x7fff001fedf0 = t202;

    // 0x1407eac5f: cmp rdi, rcx
    *(bytes<0>*)<sym> = t204;

    // 0x1407eac65: mov r10d, edx
    *(bytes<0>*)<sym> = t205;

    // 0x1407eac68: mov dword ptr [rbp - 0x3c], edx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = t206;
    *(uint32_t*)0x7fff001fedf4 = t205;

    // 0x1407eaca6: cmp rdi, rcx
    *(bytes<0>*)<sym> = t207;

    // 0x1407eacac: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf8 = t208;
    *(uint32_t*)0x7fff001fedf8 = t209;

    // 0x1407eacb2: and ecx, r8d
    *(bytes<0>*)<sym> = t210;

    // 0x1407eacbc: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5196;

    // 0x1407eacef: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t211;
    *(uint8_t*)0x7fff001fed6e = t212;
    *(uint8_t*)0x7fff001fed6d = t213;
    *(uint8_t*)0x7fff001fed6c = t214;
    *(uint8_t*)0x7fff001fed6b = t215;
    *(uint8_t*)0x7fff001fed6a = t216;
    *(uint8_t*)0x7fff001fed69 = t217;
    *(uint64_t*)0x7fff001fed68 = v5267;

    // 0x1407eacff: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4970;

    // 0x1407eade6: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5548;

    // 0x1407eae35: mov qword ptr [rcx + rbx], r10
    *(uint8_t*)0x7fff001ff00f = 0x3f;
    *(uint8_t*)0x7fff001ff00e = 0x2f;
    *(uint8_t*)0x7fff001ff00d = 0x58;
    *(uint8_t*)0x7fff001ff00c = 0x63;
    *(uint8_t*)0x7fff001ff00b = 0x3f;
    *(uint8_t*)0x7fff001ff00a = 0xec;
    *(uint8_t*)0x7fff001ff009 = 0x44;
    *(uint64_t*)0x7fff001ff008 = v5620;

    // 0x1407eae53: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa684cf8a41e60859;

    // 0x1407eaec8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x7;
    *(uint8_t*)0x7fff001fee1e = 0x73;
    *(uint8_t*)0x7fff001fee1d = 0x79;
    *(uint8_t*)0x7fff001fee1c = 0x55;
    *(uint8_t*)0x7fff001fee1b = 0xaa;
    *(uint8_t*)0x7fff001fee1a = 0x4f;
    *(uint8_t*)0x7fff001fee19 = 0x18;
    *(uint64_t*)0x7fff001fee18 = v5814;

    // 0x1407eaf43: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t218;
    *(uint8_t*)0x7fff001fee06 = t219;
    *(uint8_t*)0x7fff001fee05 = t220;
    *(uint8_t*)0x7fff001fee04 = t221;
    *(uint8_t*)0x7fff001fee03 = t222;
    *(uint8_t*)0x7fff001fee02 = t223;
    *(uint8_t*)0x7fff001fee01 = t224;
    *(uint64_t*)0x7fff001fee00 = v5974;

    // 0x1407eaf7f: or r9d, r8d
    *(bytes<0>*)<sym> = t225;

    // 0x1407eaf82: cmp rsi, rdi
    *(bytes<0>*)<sym> = v6029;

    // 0x1407eaf85: adc r14d, r8d
    *(bytes<0>*)<sym> = t226;

    // 0x1407eaf8b: cmp rsi, rdx
    *(bytes<0>*)<sym> = v6029;

    // 0x1407eaf8e: sbb r14d, r9d
    *(bytes<0>*)<sym> = t227;

    // 0x1407eaff7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6215;

    // 0x1407eb0a6: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0x7;
    *(uint8_t*)0x7fff001fee46 = 0x73;
    *(uint8_t*)0x7fff001fee45 = 0x79;
    *(uint8_t*)0x7fff001fee44 = 0x55;
    *(uint8_t*)0x7fff001fee43 = 0xaa;
    *(uint8_t*)0x7fff001fee42 = 0x4f;
    *(uint8_t*)0x7fff001fee41 = 0x18;
    *(uint64_t*)0x7fff001fee40 = v6420;

    // 0x1407eb0aa: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t228;
    *(uint8_t*)0x7fff001fee4e = t229;
    *(uint8_t*)0x7fff001fee4d = t230;
    *(uint8_t*)0x7fff001fee4c = t231;
    *(uint8_t*)0x7fff001fee4b = t232;
    *(uint8_t*)0x7fff001fee4a = t233;
    *(uint8_t*)0x7fff001fee49 = t234;
    *(uint64_t*)0x7fff001fee48 = v5950;

    // 0x1407eb0b3: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t235;
    *(uint8_t*)0x7fff001fee76 = t236;
    *(uint8_t*)0x7fff001fee75 = t237;
    *(uint8_t*)0x7fff001fee74 = t238;
    *(uint8_t*)0x7fff001fee73 = t239;
    *(uint8_t*)0x7fff001fee72 = t240;
    *(uint8_t*)0x7fff001fee71 = t241;
    *(uint64_t*)0x7fff001fee70 = v6444;

    // 0x1407eb0b8: mov qword ptr [r12 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t242;
    *(uint8_t*)0x7fff001fee96 = t243;
    *(uint8_t*)0x7fff001fee95 = t244;
    *(uint8_t*)0x7fff001fee94 = t245;
    *(uint8_t*)0x7fff001fee93 = t246;
    *(uint8_t*)0x7fff001fee92 = t247;
    *(uint8_t*)0x7fff001fee91 = t248;
    *(uint64_t*)0x7fff001fee90 = v6131;

    // 0x1407eb0bd: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6187;

    // 0x1407eb0c5: mov qword ptr [r12 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t249;
    *(uint8_t*)0x7fff001fef2e = t250;
    *(uint8_t*)0x7fff001fef2d = t251;
    *(uint8_t*)0x7fff001fef2c = t252;
    *(uint8_t*)0x7fff001fef2b = t253;
    *(uint8_t*)0x7fff001fef2a = t254;
    *(uint8_t*)0x7fff001fef29 = t255;
    *(uint64_t*)0x7fff001fef28 = v6205;

    // 0x1407eb0cd: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x3f;
    *(uint8_t*)0x7fff001fef36 = 0x2f;
    *(uint8_t*)0x7fff001fef35 = 0x58;
    *(uint8_t*)0x7fff001fef34 = 0x63;
    *(uint8_t*)0x7fff001fef33 = 0x3f;
    *(uint8_t*)0x7fff001fef32 = 0xec;
    *(uint8_t*)0x7fff001fef31 = 0x44;
    *(uint64_t*)0x7fff001fef30 = v6375;

    // 0x1407eb0ed: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t256;
    *(uint8_t*)0x7fff001fef46 = t257;
    *(uint8_t*)0x7fff001fef45 = t258;
    *(uint8_t*)0x7fff001fef44 = t259;
    *(uint8_t*)0x7fff001fef43 = t260;
    *(uint8_t*)0x7fff001fef42 = t261;
    *(uint8_t*)0x7fff001fef41 = t262;
    *(uint64_t*)0x7fff001fef40 = v6537;

    // 0x1407eb10d: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t263;
    *(uint8_t*)0x7fff001fefb6 = t264;
    *(uint8_t*)0x7fff001fefb5 = t265;
    *(uint8_t*)0x7fff001fefb4 = t266;
    *(uint8_t*)0x7fff001fefb3 = t267;
    *(uint8_t*)0x7fff001fefb2 = t268;
    *(uint8_t*)0x7fff001fefb1 = t269;
    *(uint64_t*)0x7fff001fefb0 = v6572;

    // 0x1407eb152: mov edi, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = t205;

    // 0x1407eb155: and edi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t270;

    // 0x1407eb15d: mov r15d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t202;

    // 0x1407eb1a4: mov r9d, edi
    *(bytes<0>*)<sym> = t271;

    // 0x1407eb1a7: sub r9d, ebx
    *(bytes<0>*)<sym> = t272;

    // 0x1407eb1b7: mov dword ptr [r12 + 0x198], r9d
    *(uint8_t*)0x7fff001fefdb = 0xd8;
    *(uint8_t*)0x7fff001fefda = 0x4a;
    *(uint8_t*)0x7fff001fefd9 = 0x1e;
    *(uint32_t*)0x7fff001fefd8 = 0xd84a1efb;

    // 0x1407eb1ed: sub edi, r8d
    *(bytes<0>*)<sym> = t273;

    // 0x1407eb1fc: mov dword ptr [r12 + 0x19c], edi
    *(uint8_t*)0x7fff001fefdf = 0x57;
    *(uint8_t*)0x7fff001fefde = 0xb;
    *(uint8_t*)0x7fff001fefdd = 0x76;
    *(uint8_t*)0x7fff001fefdc = 0x1d;
    *(uint32_t*)0x7fff001fefdc = 0x570b761d;

    // 0x1407eb229: mov dword ptr [r12 + 0x1a0], edx
    *(uint8_t*)0x7fff001fefe3 = 0x7f;
    *(uint8_t*)0x7fff001fefe2 = 0x98;
    *(uint8_t*)0x7fff001fefe1 = 0x7;
    *(uint8_t*)0x7fff001fefe0 = 0x60;
    *(uint32_t*)0x7fff001fefe0 = 0x7f980760;

    // 0x1407eb273: mov dword ptr [r12 + 0x1a4], ecx
    *(uint8_t*)0x7fff001fefe7 = 0x40;
    *(uint8_t*)0x7fff001fefe6 = 0x47;
    *(uint8_t*)0x7fff001fefe5 = 0x17;
    *(uint8_t*)0x7fff001fefe4 = 0xa0;
    *(uint32_t*)0x7fff001fefe4 = 0x404717a0;

    // 0x1407eb28b: mov dword ptr [r12 + 0x1a8], esi
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint8_t*)0x7fff001fefe8 = 0x1;
    *(uint32_t*)0x7fff001fefe8 = 0x1;

    // 0x1404269e2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x69;
    *(uint64_t*)0x7fff001fee38 = 0x1404269e7;

    // 0x1404269ef: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x69;
    *(uint64_t*)0x7fff001feff8 = 0x1404269f3;

    // 0x3f2f58633fec5c19: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = 0x57;
```
