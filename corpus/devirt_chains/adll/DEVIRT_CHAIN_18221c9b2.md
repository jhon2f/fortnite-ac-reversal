# Devirtualized pseudocode — chain adll_18221c9b2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221c9b2` |
| seed | `0xc6800c5f1fc61b75` |
| insns_emulated | `878` |
| expected_insns | `787` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 776 |
| raw mem_writes | 1051 |
| stmts after lifting | 1827 |
| constant-only writes before fold | 1074 |
| constant-only writes after fold  | 1074 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 487 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xb8320f03b27461f0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2839 - v2833)
    t2 = (v3157 - v2805)
    t3 = (v2837 - v3719)
    t4 = (v3721 - v3748)
    t5 = (v3765 + v3755)
    t6 = (v3763 + v3719)
    t7 = (v3797 ^ v3793)
    t8 = (v3799 * v3793)
    t9 = (v3810 >> 0x3c)
   t10 = (v3819 >> 0x20)
   t11 = (v3821 >> (zext<64>(extract<7:0>(v3812)) & 0x3f))
   t12 = (v3828 ^ v3806)
   t13 = (v3854 * v3793)
   t14 = (v3867 ^ v3865)
   t15 = (v3871 * v3865)
   t16 = (v3882 >> 0x3c)
   t17 = (v3891 >> 0x20)
   t18 = (v3893 >> (zext<64>(extract<7:0>(v3884)) & 0x3f))
   t19 = (v3900 ^ v3878)
   t20 = (v3907 * v3865)
   t21 = (v3861 ^ v3914)
   t22 = (v3925 + v3918)
   t23 = (v3937 ^ v3935)
   t24 = (v3939 * v3935)
   t25 = (v3950 >> 0x3c)
   t26 = (v3959 >> 0x20)
   t27 = (v3961 >> (zext<64>(extract<7:0>(v3952)) & 0x3f))
   t28 = (v3968 ^ v3946)
   t29 = (v3975 * v3935)
   t30 = (v3982 ^ v3914)
   t31 = concat(0x0, ((v4027 == 1) ? 0x1 : 0x0))
   t32 = (v4033 ^ v4031)
   t33 = (v4035 * v4031)
   t34 = (v4046 >> 0x3c)
   t35 = (v4055 >> 0x20)
   t36 = (v4057 >> (zext<64>(extract<7:0>(v4048)) & 0x3f))
   t37 = (v4064 ^ v4042)
   t38 = (v4071 * v4031)
   t39 = (v4078 ^ v3914)
   t40 = concat(0x0, ((v4097 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v4103)
   t42 = (v4122 ^ v4120)
   t43 = (v4124 * v4120)
   t44 = (v4135 >> 0x3c)
   t45 = (v4144 >> 0x20)
   t46 = (v4146 >> (zext<64>(extract<7:0>(v4137)) & 0x3f))
   t47 = (v4153 ^ v4131)
   t48 = (v4160 * v4120)
   t49 = (v4167 ^ v3914)
   t50 = concat(0x0, ((v4193 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v4495)
   t52 = (v3927 * v4496)
   t53 = (v4549 - v4514)
   t54 = (v4559 + v4514)
   t55 = (v4698 - v4690)
   t56 = (v4708 + v4700)
   t57 = (v4734 ^ v4730)
   t58 = (v4736 * v4730)
   t59 = (v4747 >> 0x3c)
   t60 = (v4756 >> 0x20)
   t61 = (v4758 >> (zext<64>(extract<7:0>(v4749)) & 0x3f))
   t62 = (v4774 ^ v4772)
   t63 = (v4776 * v4772)
   t64 = (v4787 >> 0x3c)
   t65 = (v4796 >> 0x20)
   t66 = (v4798 >> (zext<64>(extract<7:0>(v4789)) & 0x3f))
   t67 = (v4765 ^ v4743)
   t68 = (v4812 * v4730)
   t69 = (v4805 ^ v4783)
   t70 = (v4823 * v4772)
   t71 = (v4830 ^ v4819)
   t72 = (v4841 ^ v4834)
   t73 = (v4852 ^ v4850)
   t74 = (v4854 * v4850)
   t75 = (v4865 >> 0x3c)
   t76 = (v4874 >> 0x20)
   t77 = (v4876 >> (zext<64>(extract<7:0>(v4867)) & 0x3f))
   t78 = (v4883 ^ v4861)
   t79 = (v4890 * v4850)
   t80 = (v4897 ^ v4819)
   t81 = (v4908 ^ v4901)
   t82 = (v4928 - v4722)
   t83 = (v4910 | v4843)
   t84 = concat(extract<63:8>(v4843), ((v4960 == 1) ? 0x1 : 0x0))
   t85 = (v4966 ^ v4964)
   t86 = (v4968 * v4964)
   t87 = (v4979 >> 0x3c)
   t88 = (v4988 >> 0x20)
   t89 = (v4990 >> (zext<64>(extract<7:0>(v4981)) & 0x3f))
   t90 = concat(extract<63:8>(v4843), 0x0)
   t91 = (v4997 ^ v4975)
   t92 = (v5011 * v4964)
   t93 = (v5018 ^ v4819)
   t94 = concat(0x0, ((v5037 == 1) ? 0x1 : 0x0))
   t95 = (v5073 ^ v5071)
   t96 = (v5075 * v5071)
   t97 = (v5086 >> 0x3c)
   t98 = (v5095 >> 0x20)
   t99 = (v5097 >> (zext<64>(extract<7:0>(v5088)) & 0x3f))
  t100 = (v5104 ^ v5082)
  t101 = (v5111 * v5071)
  t102 = (v5118 ^ v4819)
  t103 = (v5122 - v4722)
  t104 = (v5185 + v5137)
  t105 = (v5376 - v5368)
  t106 = (v5538 - v4722)
  t107 = (v5577 + v5569)
  t108 = (v5368 + v2792)
  t109 = (v5603 + v5595)
  t110 = (v5667 - v5669)
  t111 = zext<?>(v5742)
  t112 = zext<?>(v5750)
  t113 = zext<?>(v5774)
  t114 = zext<?>(v5791)
  t115 = (v5799 * v5671)
  t116 = (v5808 + v5669)
  t117 = (v5844 * v5846)
  t118 = (v5852 + v5848)
  t119 = (v5848 - v5864)
  t120 = (v5876 + v5868)
  t121 = (v5899 - v5901)
  t122 = (v5911 * v5903)
  t123 = -(v5901)
  t124 = (v5917 - v5913)
  t125 = (v5933 + v5913)
  t126 = (v5901 + v5937)
  t127 = (v5903 - v5937)
  t128 = -(v5937)
  t129 = (v6103 * v5846)
  t130 = (v6111 - v6105)
  t131 = (v6127 + v6105)
  t132 = (v6095 - v6131)
  t133 = -(v6131)
  t134 = (v6266 * v5846)
  t135 = (v6274 - v6272)
  t136 = (v5846 * v6276)
  t137 = (v6288 - v6272)
  t138 = (v6290 - v6284)
  t139 = (v6306 + v6284)
  t140 = (v6272 + v6310)
  t141 = (v6276 - v6310)
  t142 = -(v6310)
  t143 = (v6468 + v6460)
  t144 = (v6570 + v6562)
  t145 = (v6592 + v6584)
  t146 = (v6614 + v6606)
  t147 = (v6268 + v3023)
  t148 = (v6628 + v5864)
  t149 = (v6684 + v6676)
  t150 = (v6686 + v5619)
  t151 = (v6846 * v6844)
  t152 = (v6852 >> 0x20)
  t153 = (v6861 >> 0x3c)
  t154 = (v6854 >> (zext<64>(extract<7:0>(v6863)) & 0x3f))
  t155 = (v6870 ^ v6848)
  t156 = (v6877 * v6844)
  t157 = (v6884 ^ v6736)
  t158 = (v6895 * v6888)
  t159 = (v6901 ^ v6897)
  t160 = (v6888 * v6918)
  t161 = (v6924 ^ v6920)
  t162 = (v6943 * v6842)
  t163 = extract<127:64>((zext<?>(v6943) * zext<?>(v6842)))
  t164 = extract<63:0>(bvudiv(concat(v6946, v6945), zext<?>(v6746)))
  t165 = extract<63:0>(bvurem(concat(v6946, v6945), zext<?>(v6746)))
  t166 = extract<63:56>(v2056)
  t167 = extract<55:48>(v2056)
  t168 = extract<47:40>(v2056)
  t169 = extract<39:32>(v2056)
  t170 = extract<31:24>(v2056)
  t171 = extract<23:16>(v2056)
  t172 = extract<15:8>(v2056)
  t173 = extract<63:56>(v2055)
  t174 = extract<55:48>(v2055)
  t175 = extract<47:40>(v2055)
  t176 = extract<39:32>(v2055)
  t177 = extract<31:24>(v2055)
  t178 = extract<23:16>(v2055)
  t179 = extract<15:8>(v2055)
  t180 = extract<63:56>(v2049)
  t181 = extract<55:48>(v2049)
  t182 = extract<47:40>(v2049)
  t183 = extract<39:32>(v2049)
  t184 = extract<31:24>(v2049)
  t185 = extract<23:16>(v2049)
  t186 = extract<15:8>(v2049)
  t187 = extract<63:56>(v2053)
  t188 = extract<55:48>(v2053)
  t189 = extract<47:40>(v2053)
  t190 = extract<39:32>(v2053)
  t191 = extract<31:24>(v2053)
  t192 = extract<23:16>(v2053)
  t193 = extract<15:8>(v2053)
  t194 = extract<63:56>(v2054)
  t195 = extract<55:48>(v2054)
  t196 = extract<47:40>(v2054)
  t197 = extract<39:32>(v2054)
  t198 = extract<31:24>(v2054)
  t199 = extract<23:16>(v2054)
  t200 = extract<15:8>(v2054)
  t201 = extract<63:56>(v2050)
  t202 = extract<55:48>(v2050)
  t203 = extract<47:40>(v2050)
  t204 = extract<39:32>(v2050)
  t205 = extract<31:24>(v2050)
  t206 = extract<23:16>(v2050)
  t207 = extract<15:8>(v2050)
  t208 = extract<63:56>(v2059)
  t209 = extract<55:48>(v2059)
  t210 = extract<47:40>(v2059)
  t211 = extract<39:32>(v2059)
  t212 = extract<31:24>(v2059)
  t213 = extract<23:16>(v2059)
  t214 = extract<15:8>(v2059)
  t215 = extract<63:56>(v2058)
  t216 = extract<55:48>(v2058)
  t217 = extract<47:40>(v2058)
  t218 = extract<39:32>(v2058)
  t219 = extract<31:24>(v2058)
  t220 = extract<23:16>(v2058)
  t221 = extract<15:8>(v2058)
  t222 = extract<63:56>(v2057)
  t223 = extract<55:48>(v2057)
  t224 = extract<47:40>(v2057)
  t225 = extract<39:32>(v2057)
  t226 = extract<31:24>(v2057)
  t227 = extract<23:16>(v2057)
  t228 = extract<15:8>(v2057)
  t229 = extract<63:56>(v2048)
  t230 = extract<55:48>(v2048)
  t231 = extract<47:40>(v2048)
  t232 = extract<39:32>(v2048)
  t233 = extract<31:24>(v2048)
  t234 = extract<23:16>(v2048)
  t235 = extract<15:8>(v2048)
  t236 = extract<63:56>(v2051)
  t237 = extract<55:48>(v2051)
  t238 = extract<47:40>(v2051)
  t239 = extract<39:32>(v2051)
  t240 = extract<31:24>(v2051)
  t241 = extract<23:16>(v2051)
  t242 = extract<15:8>(v2051)
  t243 = extract<63:56>(v2820)
  t244 = extract<55:48>(v2820)
  t245 = extract<47:40>(v2820)
  t246 = extract<39:32>(v2820)
  t247 = extract<31:24>(v2820)
  t248 = extract<23:16>(v2820)
  t249 = extract<15:8>(v2820)
  t250 = extract<63:56>(v2930)
  t251 = extract<55:48>(v2930)
  t252 = extract<47:40>(v2930)
  t253 = extract<39:32>(v2930)
  t254 = extract<31:24>(v2930)
  t255 = extract<23:16>(v2930)
  t256 = extract<15:8>(v2930)
  t257 = extract<63:56>(v2943)
  t258 = extract<55:48>(v2943)
  t259 = extract<47:40>(v2943)
  t260 = extract<39:32>(v2943)
  t261 = extract<31:24>(v2943)
  t262 = extract<23:16>(v2943)
  t263 = extract<15:8>(v2943)
  t264 = extract<63:56>(v2956)
  t265 = extract<55:48>(v2956)
  t266 = extract<47:40>(v2956)
  t267 = extract<39:32>(v2956)
  t268 = extract<31:24>(v2956)
  t269 = extract<23:16>(v2956)
  t270 = extract<15:8>(v2956)
  t271 = extract<63:56>(v2969)
  t272 = extract<55:48>(v2969)
  t273 = extract<47:40>(v2969)
  t274 = extract<39:32>(v2969)
  t275 = extract<31:24>(v2969)
  t276 = extract<23:16>(v2969)
  t277 = extract<15:8>(v2969)
  t278 = extract<63:56>(v2982)
  t279 = extract<55:48>(v2982)
  t280 = extract<47:40>(v2982)
  t281 = extract<39:32>(v2982)
  t282 = extract<31:24>(v2982)
  t283 = extract<23:16>(v2982)
  t284 = extract<15:8>(v2982)
  t285 = extract<63:56>(v2995)
  t286 = extract<55:48>(v2995)
  t287 = extract<47:40>(v2995)
  t288 = extract<39:32>(v2995)
  t289 = extract<31:24>(v2995)
  t290 = extract<23:16>(v2995)
  t291 = extract<15:8>(v2995)
  t292 = extract<63:56>(v3008)
  t293 = extract<55:48>(v3008)
  t294 = extract<47:40>(v3008)
  t295 = extract<39:32>(v3008)
  t296 = extract<31:24>(v3008)
  t297 = extract<23:16>(v3008)
  t298 = extract<15:8>(v3008)
  t299 = extract<63:56>(v3835)
  t300 = extract<55:48>(v3835)
  t301 = extract<47:40>(v3835)
  t302 = extract<39:32>(v3835)
  t303 = extract<31:24>(v3835)
  t304 = extract<23:16>(v3835)
  t305 = extract<15:8>(v3835)
  t306 = (v4005 - v4012)
  t307 = (v4082 - v4089)
  t308 = (extract<31:0>(v4101) & extract<31:0>(v4029))
  t309 = extract<31:24>(v4103)
  t310 = extract<23:16>(v4103)
  t311 = extract<15:8>(v4103)
  t312 = extract<7:0>(v4103)
  t313 = (v4171 - v4178)
  t314 = ((v4193 == 1) ? 0x1 : 0x0)
  t315 = extract<31:0>(v4195)
  t316 = (v4103 & extract<31:0>(v4195))
  t317 = extract<63:56>(v4496)
  t318 = extract<55:48>(v4496)
  t319 = extract<47:40>(v4496)
  t320 = extract<39:32>(v4496)
  t321 = extract<31:24>(v4495)
  t322 = extract<23:16>(v4495)
  t323 = extract<15:8>(v4495)
  t324 = (v5022 - v5029)
  t325 = extract<63:56>(v5619)
  t326 = extract<55:48>(v5619)
  t327 = extract<47:40>(v5619)
  t328 = extract<39:32>(v5619)
  t329 = extract<31:24>(v5619)
  t330 = extract<23:16>(v5619)
  t331 = extract<15:8>(v5619)
  t332 = (0xc6 & extract<31:0>(v4195))
  t333 = (v5742 & v4103)
  t334 = (v5750 & 0x1)
  t335 = (0xc7 & v5774)
  t336 = extract<63:56>(v5627)
  t337 = extract<55:48>(v5627)
  t338 = extract<47:40>(v5627)
  t339 = extract<39:32>(v5627)
  t340 = extract<31:24>(v5627)
  t341 = extract<23:16>(v5627)
  t342 = extract<15:8>(v5627)
  t343 = extract<63:56>(v5812)
  t344 = extract<55:48>(v5812)
  t345 = extract<47:40>(v5812)
  t346 = extract<39:32>(v5812)
  t347 = extract<31:24>(v5812)
  t348 = extract<23:16>(v5812)
  t349 = extract<15:8>(v5812)
  t350 = extract<63:56>(v6072)
  t351 = extract<55:48>(v6072)
  t352 = extract<47:40>(v6072)
  t353 = extract<39:32>(v6072)
  t354 = extract<31:24>(v6072)
  t355 = extract<23:16>(v6072)
  t356 = extract<15:8>(v6072)
  t357 = extract<63:56>(v6247)
  t358 = extract<55:48>(v6247)
  t359 = extract<47:40>(v6247)
  t360 = extract<39:32>(v6247)
  t361 = extract<31:24>(v6247)
  t362 = extract<23:16>(v6247)
  t363 = extract<15:8>(v6247)
  t364 = extract<63:56>(v6430)
  t365 = extract<55:48>(v6430)
  t366 = extract<47:40>(v6430)
  t367 = extract<39:32>(v6430)
  t368 = extract<31:24>(v6430)
  t369 = extract<23:16>(v6430)
  t370 = extract<15:8>(v6430)
  t371 = extract<63:56>(v6772)
  t372 = extract<55:48>(v6772)
  t373 = extract<47:40>(v6772)
  t374 = extract<39:32>(v6772)
  t375 = extract<31:24>(v6772)
  t376 = extract<23:16>(v6772)
  t377 = extract<15:8>(v6772)
  t378 = extract<63:56>(v6762)
  t379 = extract<55:48>(v6762)
  t380 = extract<47:40>(v6762)
  t381 = extract<39:32>(v6762)
  t382 = extract<31:24>(v6762)
  t383 = extract<23:16>(v6762)
  t384 = extract<15:8>(v6762)
  t385 = extract<63:56>(v6728)
  t386 = extract<55:48>(v6728)
  t387 = extract<47:40>(v6728)
  t388 = extract<39:32>(v6728)
  t389 = extract<31:24>(v6728)
  t390 = extract<23:16>(v6728)
  t391 = extract<15:8>(v6728)
  t392 = (v6784 & v6903)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822c0738: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822ec50c: mov rbp, rsp
    rbp = v2770;

    // 0x1822ec516: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1822ec51e: mov rdx, qword ptr [r12 + 8]
    rdx = v2056;

    // 0x1822ec52c: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x1822ec538: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1822ec53d: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1822ec54c: mov r9, rcx
    r9 = v2837;

    // 0x1822ec54f: sub r9, rsi
    r9 = t1;

    // 0x1822ec5a8: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x1822ec5b1: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x1822ec5ba: mov rax, qword ptr [r12 + 0x68]
    rax = v2050;

    // 0x1822ec5c6: mov rax, qword ptr [r12 + 0x118]
    rax = v2058;

    // 0x1822ec5d5: mov rax, qword ptr [r12 + 0x130]
    rax = v2057;

    // 0x1822ec5e1: mov rax, qword ptr [r12 + 0x160]
    rax = v2048;

    // 0x1822ec5f0: mov rax, qword ptr [r12 + 0x168]
    rax = v2051;

    // 0x1822ec5ff: mov rax, qword ptr [r12 + 0x188]
    rax = v2598;

    // 0x1822ec607: mov r8, qword ptr [r12 + 0x190]
    r8 = v2652;

    // 0x1822ec637: or rsi, r11
    rsi = v3042;

    // 0x1822ec657: mov r9, rcx
    r9 = v2837;

    // 0x1822ec67f: mov rsi, rcx
    rsi = v2837;

    // 0x1822ec682: sub rsi, rdx
    rsi = t2;

    // 0x1822ec69a: mov r9, rcx
    r9 = v2837;

    // 0x1822ec6a0: mov rsi, r9
    rsi = v3193;

    // 0x1822ec6ba: add rdx, r11
    rdx = v3225;

    // 0x1822ec716: imul r8, r13
    r8 = v3312;

    // 0x1822ec77b: sub rbx, rsi
    rbx = v3427;

    // 0x1822ec78f: mov r10, qword ptr [rbp - 0x78]
    r10 = v3023;

    // 0x1822ec796: add r8, rsi
    r8 = v3466;

    // 0x1822ec7a1: add r8, r12
    r8 = v3474;

    // 0x1822ec7fa: imul rsi, r13
    rsi = v3594;

    // 0x1822ec832: sub rax, r9
    rax = v3654;

    // 0x1822ec845: add rsi, r9
    rsi = v3680;

    // 0x1822ec84c: add rsi, rbx
    rsi = v3688;

    // 0x1822ec853: mov r13, qword ptr [rbp - 0x20]
    r13 = v2943;

    // 0x1822ec857: sub rcx, r13
    rcx = t3;

    // 0x1822ec85a: mov rax, r14
    rax = v2924;

    // 0x1822ec875: sub rcx, rax
    rcx = t4;

    // 0x1822ec878: mov r10, rax
    r10 = v3748;

    // 0x1822ec885: add rax, rcx
    rax = t5;

    // 0x1822ec88c: mov rsi, rdx
    rsi = v3775;

    // 0x1822ec893: add r10, r13
    r10 = t6;

    // 0x1822ec8a0: mov r14, qword ptr [rbp - 0x10]
    r14 = v2982;

    // 0x1822ec8a4: mov r12, r14
    r12 = v3795;

    // 0x1822ec8a7: xor r12, rdi
    r12 = t7;

    // 0x1822ec8aa: imul r12, rdi
    r12 = t8;

    // 0x1822ec8ae: mov rcx, r12
    rcx = v3806;

    // 0x1822ec8b1: shr rcx, 0x3c
    rcx = t9;

    // 0x1822ec8b5: mov rbx, r12
    rbx = v3806;

    // 0x1822ec8b8: shr rbx, 0x20
    rbx = t10;

    // 0x1822ec8bc: shr rbx, cl
    rbx = t11;

    // 0x1822ec8bf: add r10, rax
    r10 = v3785;

    // 0x1822ec8c9: xor rbx, r12
    rbx = t12;

    // 0x1822ec8cc: imul rbx, rdi
    rbx = t13;

    // 0x1822ec8da: mov r12, r14
    r12 = v3795;

    // 0x1822ec8dd: mov rdx, r14
    rdx = v3795;

    // 0x1822ec8e0: xor r12, rdi
    r12 = t14;

    // 0x1822ec8e3: imul r12, rdi
    r12 = t15;

    // 0x1822ec8e7: mov rcx, r12
    rcx = v3878;

    // 0x1822ec8ea: shr rcx, 0x3c
    rcx = t16;

    // 0x1822ec8ee: mov rax, r12
    rax = v3878;

    // 0x1822ec8f1: shr rax, 0x20
    rax = t17;

    // 0x1822ec8f5: shr rax, cl
    rax = t18;

    // 0x1822ec8f8: xor rax, r12
    rax = t19;

    // 0x1822ec8fb: imul rax, rdi
    rax = t20;

    // 0x1822ec8ff: xor rbx, rax
    rbx = t21;

    // 0x1822ec90c: add r14, rbx
    r14 = t22;

    // 0x1822ec919: mov r12, rdx
    r12 = v3869;

    // 0x1822ec91c: xor r12, rbx
    r12 = t23;

    // 0x1822ec91f: imul r12, rbx
    r12 = t24;

    // 0x1822ec923: mov rcx, r12
    rcx = v3946;

    // 0x1822ec926: shr rcx, 0x3c
    rcx = t25;

    // 0x1822ec92a: mov r13, r12
    r13 = v3946;

    // 0x1822ec92d: shr r13, 0x20
    r13 = t26;

    // 0x1822ec931: shr r13, cl
    r13 = t27;

    // 0x1822ec934: xor r13, r12
    r13 = t28;

    // 0x1822ec937: imul r13, rbx
    r13 = t29;

    // 0x1822ec93b: add rsi, qword ptr [rbp - 0x70]
    rsi = v3556;

    // 0x1822ec943: xor r13, rax
    r13 = t30;

    // 0x1822ec955: sete bl
    rbx = t31;

    // 0x1822ec962: mov r10, rdx
    r10 = v3869;

    // 0x1822ec965: xor r10, r12
    r10 = t32;

    // 0x1822ec968: imul r10, r12
    r10 = t33;

    // 0x1822ec96c: mov rcx, r10
    rcx = v4042;

    // 0x1822ec96f: shr rcx, 0x3c
    rcx = t34;

    // 0x1822ec973: mov r13, r10
    r13 = v4042;

    // 0x1822ec976: shr r13, 0x20
    r13 = t35;

    // 0x1822ec97a: shr r13, cl
    r13 = t36;

    // 0x1822ec97d: xor r13, r10
    r13 = t37;

    // 0x1822ec980: imul r13, r12
    r13 = t38;

    // 0x1822ec984: xor r13, rax
    r13 = t39;

    // 0x1822ec999: sete cl
    rcx = t40;

    // 0x1822ec99c: and ecx, ebx
    rcx = t41;

    // 0x1822ec99e: mov r11d, ecx
    r11 = t41;

    // 0x1822ec9ae: mov rbx, rdx
    rbx = v3869;

    // 0x1822ec9b1: xor rbx, r10
    rbx = t42;

    // 0x1822ec9b4: imul rbx, r10
    rbx = t43;

    // 0x1822ec9b8: mov rcx, rbx
    rcx = v4131;

    // 0x1822ec9bb: shr rcx, 0x3c
    rcx = t44;

    // 0x1822ec9bf: mov r12, rbx
    r12 = v4131;

    // 0x1822ec9c2: shr r12, 0x20
    r12 = t45;

    // 0x1822ec9c6: shr r12, cl
    r12 = t46;

    // 0x1822ec9c9: xor r12, rbx
    r12 = t47;

    // 0x1822ec9cc: imul r12, r10
    r12 = t48;

    // 0x1822ec9d0: xor r12, rax
    r12 = t49;

    // 0x1822ec9e3: sete r9b
    r9 = t50;

    // 0x1822ec9f5: mov r8, qword ptr [rbp - 0x68]
    r8 = v2807;

    // 0x1822ec9f9: mov rax, r8
    rax = v4206;

    // 0x1822eca03: mov rcx, rax
    rcx = v4217;

    // 0x1822eca0a: mov rbx, rax
    rbx = v4217;

    // 0x1822eca21: mov r13, r8
    r13 = v4206;

    // 0x1822eca2b: mov rcx, r13
    rcx = v4264;

    // 0x1822eca32: mov rdx, r13
    rdx = v4264;

    // 0x1822eca54: mov r12, r8
    r12 = v4206;

    // 0x1822eca5e: mov rcx, r12
    rcx = v4326;

    // 0x1822eca65: mov r13, r12
    r13 = v4326;

    // 0x1822ecaab: mov rbx, r8
    rbx = v4206;

    // 0x1822ecab5: mov rcx, rbx
    rcx = v4424;

    // 0x1822ecabc: mov r13, rbx
    r13 = v4424;

    // 0x1822ecac3: shr r13, cl
    r13 = v4439;

    // 0x1822ecadd: mov r10, rax
    r10 = v4473;

    // 0x1822ecae7: mov eax, r11d
    rax = t41;

    // 0x1822ecaea: and eax, r9d
    rax = t51;

    // 0x1822ecaf4: imul r14, rax
    r14 = t52;

    // 0x1822ecb02: mov r9, qword ptr [rbp - 0x40]
    r9 = v2899;

    // 0x1822ecb1a: sub r13, r14
    r13 = t53;

    // 0x1822ecb1d: imul r13, rax
    r13 = v4551;

    // 0x1822ecb2c: mov rbx, rax
    rbx = v4584;

    // 0x1822ecb40: mov rcx, r8
    rcx = v4597;

    // 0x1822ecb47: mov r11, r8
    r11 = v4597;

    // 0x1822ecb5b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3497;

    // 0x1822ecb5f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3986;

    // 0x1822ecb7c: add r13, r14
    r13 = t54;

    // 0x1822ecb7f: mov rcx, r11
    rcx = v4672;

    // 0x1822ecb82: sub rcx, r13
    rcx = t55;

    // 0x1822ecb8f: add rax, rcx
    rax = t56;

    // 0x1822ecb96: add rax, r13
    rax = v4690;

    // 0x1822ecba3: mov r11, qword ptr [rbp - 0x10]
    r11 = v2982;

    // 0x1822ecba7: mov r9, r11
    r9 = v4732;

    // 0x1822ecbaa: xor r9, rdx
    r9 = t57;

    // 0x1822ecbad: imul r9, rdx
    r9 = t58;

    // 0x1822ecbb1: mov rcx, r9
    rcx = v4743;

    // 0x1822ecbb4: shr rcx, 0x3c
    rcx = t59;

    // 0x1822ecbb8: mov rdi, r9
    rdi = v4743;

    // 0x1822ecbbb: shr rdi, 0x20
    rdi = t60;

    // 0x1822ecbbf: shr rdi, cl
    rdi = t61;

    // 0x1822ecbcc: mov r10, r11
    r10 = v4732;

    // 0x1822ecbcf: xor r10, r8
    r10 = t62;

    // 0x1822ecbd2: imul r10, r8
    r10 = t63;

    // 0x1822ecbd6: mov rcx, r10
    rcx = v4783;

    // 0x1822ecbd9: shr rcx, 0x3c
    rcx = t64;

    // 0x1822ecbdd: mov r14, r10
    r14 = v4783;

    // 0x1822ecbe0: shr r14, 0x20
    r14 = t65;

    // 0x1822ecbe4: shr r14, cl
    r14 = t66;

    // 0x1822ecbe7: xor rdi, r9
    rdi = t67;

    // 0x1822ecbea: imul rdi, rdx
    rdi = t68;

    // 0x1822ecbee: xor r14, r10
    r14 = t69;

    // 0x1822ecbf1: imul r14, r8
    r14 = t70;

    // 0x1822ecbf5: xor r14, rdi
    r14 = t71;

    // 0x1822ecc02: xor rdx, r14
    rdx = t72;

    // 0x1822ecc0f: mov r9, r11
    r9 = v4732;

    // 0x1822ecc12: xor r9, r8
    r9 = t73;

    // 0x1822ecc15: imul r9, r8
    r9 = t74;

    // 0x1822ecc19: mov rcx, r9
    rcx = v4861;

    // 0x1822ecc1c: shr rcx, 0x3c
    rcx = t75;

    // 0x1822ecc20: mov r10, r9
    r10 = v4861;

    // 0x1822ecc23: shr r10, 0x20
    r10 = t76;

    // 0x1822ecc27: shr r10, cl
    r10 = t77;

    // 0x1822ecc2a: xor r10, r9
    r10 = t78;

    // 0x1822ecc2d: imul r10, r8
    r10 = t79;

    // 0x1822ecc31: xor r10, rdi
    r10 = t80;

    // 0x1822ecc3e: xor rcx, r10
    rcx = t81;

    // 0x1822ecc44: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2880;

    // 0x1822ecc55: sub r9, rax
    r9 = t82;

    // 0x1822ecc64: or rcx, rdx
    rcx = t83;

    // 0x1822ecc67: sete dl
    rdx = t84;

    // 0x1822ecc74: mov r10, r11
    r10 = v4732;

    // 0x1822ecc77: xor r10, r8
    r10 = t85;

    // 0x1822ecc7a: imul r10, r8
    r10 = t86;

    // 0x1822ecc7e: mov rcx, r10
    rcx = v4975;

    // 0x1822ecc81: shr rcx, 0x3c
    rcx = t87;

    // 0x1822ecc85: mov r14, r10
    r14 = v4975;

    // 0x1822ecc88: shr r14, 0x20
    r14 = t88;

    // 0x1822ecc8c: shr r14, cl
    r14 = t89;

    // 0x1822ecc8f: and dl, bl
    rdx = t90;

    // 0x1822ecc91: xor r14, r10
    r14 = t91;

    // 0x1822ecc94: imul r14, r8
    r14 = t92;

    // 0x1822ecc98: xor r14, rdi
    r14 = t93;

    // 0x1822eccb2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3700;

    // 0x1822eccbe: sete sil
    rsi = t94;

    // 0x1822eccc7: mov r13, rsi
    r13 = v5051;

    // 0x1822eccd8: mov r8, r11
    r8 = v4732;

    // 0x1822eccdb: xor r8, rsi
    r8 = t95;

    // 0x1822eccde: imul r8, rsi
    r8 = t96;

    // 0x1822ecce2: mov rcx, r8
    rcx = v5082;

    // 0x1822ecce5: shr rcx, 0x3c
    rcx = t97;

    // 0x1822ecce9: mov rdx, r8
    rdx = v5082;

    // 0x1822eccec: shr rdx, 0x20
    rdx = t98;

    // 0x1822eccf0: shr rdx, cl
    rdx = t99;

    // 0x1822eccf3: xor rdx, r8
    rdx = t100;

    // 0x1822eccf6: imul rdx, rsi
    rdx = t101;

    // 0x1822eccfa: xor rdx, rdi
    rdx = t102;

    // 0x1822eccfd: sub rdx, rax
    rdx = t103;

    // 0x1822ecd00: sub rdx, r9
    rdx = v5129;

    // 0x1822ecd0d: mov r8, rbx
    r8 = v5043;

    // 0x1822ecd10: xor r8, rsi
    r8 = v5145;

    // 0x1822ecd17: mov rcx, r8
    rcx = v5156;

    // 0x1822ecd1e: mov r10, r8
    r10 = v5156;

    // 0x1822ecd32: add rdi, rdx
    rdi = t104;

    // 0x1822ecd46: mov r8, rbx
    r8 = v5043;

    // 0x1822ecd49: xor r8, rdx
    r8 = v5206;

    // 0x1822ecd50: mov rcx, r8
    rcx = v5217;

    // 0x1822ecd57: mov rsi, r8
    rsi = v5217;

    // 0x1822ecd75: mov r14, rbx
    r14 = v5043;

    // 0x1822ecd78: xor r14, rdx
    r14 = v5264;

    // 0x1822ecd7f: mov rcx, r14
    rcx = v5275;

    // 0x1822ecd86: mov r8, r14
    r8 = v5275;

    // 0x1822ecdb8: mov r13, qword ptr [rbp - 0x38]
    r13 = v3416;

    // 0x1822ecdcb: add r8, rax
    r8 = v4722;

    // 0x1822ecdd8: sub r10, r8
    r10 = t105;

    // 0x1822ecdf0: mov r11, rbx
    r11 = v5043;

    // 0x1822ecdf3: xor r11, rdx
    r11 = v5399;

    // 0x1822ecdfa: mov rcx, r11
    rcx = v5410;

    // 0x1822ece01: mov r15, r11
    r15 = v5410;

    // 0x1822ece3d: mov r14, rbx
    r14 = v5043;

    // 0x1822ece40: xor r14, r11
    r14 = v5487;

    // 0x1822ece47: mov rcx, r14
    rcx = v5498;

    // 0x1822ece4e: mov r15, r14
    r15 = v5498;

    // 0x1822ece62: sub r15, rax
    r15 = t106;

    // 0x1822ece65: sub r15, r9
    r15 = v5545;

    // 0x1822ece68: sub r15, rdi
    r15 = v5553;

    // 0x1822ece6b: sub r15, r10
    r15 = v5561;

    // 0x1822ece78: add rax, r15
    rax = t107;

    // 0x1822ece7b: add r8, qword ptr [rbp - 0x80]
    r8 = t108;

    // 0x1822ece7f: add r8, r10
    r8 = v5587;

    // 0x1822ece8c: add rcx, r8
    rcx = t109;

    // 0x1822ece8f: mov r15, rdx
    r15 = v5480;

    // 0x1822ece96: add rcx, rax
    rcx = v5605;

    // 0x1822ece99: mov r13, rcx
    r13 = v5619;

    // 0x1822ecea0: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4473;

    // 0x1822ecebc: mov rax, qword ptr [rbp - 0x50]
    rax = v2930;

    // 0x1822ecec0: mov r11, qword ptr [rbp - 0x68]
    r11 = v2807;

    // 0x1822ecec4: sub rax, r11
    rax = t110;

    // 0x1822eced5: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3731;

    // 0x1822ecedc: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2943;

    // 0x1822ecee0: mov rdx, qword ptr [rdx + rdi]
    rdx = v3149;

    // 0x1822ecef2: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3835;

    // 0x1822ecf0f: and r9d, dword ptr [rbp - 0x5c]
    r9 = t111;

    // 0x1822ecf13: and r9d, dword ptr [rbp - 0x60]
    r9 = t112;

    // 0x1822ecf21: and r9d, ecx
    r9 = t113;

    // 0x1822ecf24: or r9d, dword ptr [rbp - 0x18]
    r9 = t113;

    // 0x1822ecf2c: and ecx, r9d
    rcx = t114;

    // 0x1822ecf2f: or ecx, r15d
    rcx = t114;

    // 0x1822ecf32: mov rdx, r15
    rdx = v5613;

    // 0x1822ecf35: imul rcx, rax
    rcx = t115;

    // 0x1822ecf39: add rcx, r11
    rcx = t116;

    // 0x1822ecf3c: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x1822ecf51: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4496;

    // 0x1822ecf58: imul r10, rdi
    r10 = t117;

    // 0x1822ecf66: add r9, r10
    r9 = t118;

    // 0x1822ecf69: mov rax, qword ptr [rbp - 0xa0]
    rax = v4531;

    // 0x1822ecf70: imul r9, rax
    r9 = v5854;

    // 0x1822ecf74: sub r10, r9
    r10 = t119;

    // 0x1822ecf81: add rsi, r10
    rsi = t120;

    // 0x1822ecf84: mov r12, qword ptr [rbp - 0x40]
    r12 = v4643;

    // 0x1822ecf8c: or r12, rax
    r12 = v5862;

    // 0x1822ecf8f: mov rax, qword ptr [rbp - 0xd8]
    rax = v2956;

    // 0x1822ecf96: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2969;

    // 0x1822ecf9d: sub rax, rcx
    rax = t121;

    // 0x1822ecfa0: mov r14, rdi
    r14 = v5846;

    // 0x1822ecfa3: imul r14, rax
    r14 = t122;

    // 0x1822ecfa7: sub r8, rcx
    r8 = t123;

    // 0x1822ecfaa: sub r8, r14
    r8 = t124;

    // 0x1822ecfad: imul r8, r12
    r8 = v5925;

    // 0x1822ecfb1: add r8, r14
    r8 = t125;

    // 0x1822ecfb4: add rcx, r8
    rcx = t126;

    // 0x1822ecfb7: sub rax, r8
    rax = t127;

    // 0x1822ecfba: neg r8
    r8 = t128;

    // 0x1822ecfbd: mov r14, r8
    r14 = v5961;

    // 0x1822ecfc0: mov r11, qword ptr [rbp - 0x30]
    r11 = v4938;

    // 0x1822ecfc8: add rcx, r14
    rcx = v5945;

    // 0x1822ecfcb: sub rax, r14
    rax = v5953;

    // 0x1822ecfce: sub r8, r14
    r8 = v5961;

    // 0x1822ecfd1: mov r14, rax
    r14 = v5985;

    // 0x1822ecfd4: mov r15, qword ptr [rbp - 0x18]
    r15 = v5051;

    // 0x1822ecfdc: add rcx, r14
    rcx = v5977;

    // 0x1822ecfdf: sub r8, r14
    r8 = v5993;

    // 0x1822ecfe2: sub rax, r14
    rax = v5985;

    // 0x1822ecfe5: mov r13, qword ptr [rbp - 0x10]
    r13 = v5353;

    // 0x1822ecfed: add rcx, r8
    rcx = v6009;

    // 0x1822ecff0: sub rax, r8
    rax = v6025;

    // 0x1822ecff3: mov r14, rdx
    r14 = v5806;

    // 0x1822ecffe: add rax, rcx
    rax = v6039;

    // 0x1822ed001: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2673;

    // 0x1822ed009: mov rax, qword ptr [rbp - 0xe0]
    rax = v2995;

    // 0x1822ed010: sub rax, rbx
    rax = v6093;

    // 0x1822ed013: mov r8, rax
    r8 = v6095;

    // 0x1822ed016: imul r8, rdi
    r8 = t129;

    // 0x1822ed01a: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3252;

    // 0x1822ed021: sub rcx, rbx
    rcx = v6109;

    // 0x1822ed024: sub rcx, r8
    rcx = t130;

    // 0x1822ed027: imul rcx, r12
    rcx = v6119;

    // 0x1822ed02b: add rcx, r8
    rcx = t131;

    // 0x1822ed02e: add rbx, rcx
    rbx = v6131;

    // 0x1822ed031: sub rax, rcx
    rax = t132;

    // 0x1822ed034: neg rcx
    rcx = t133;

    // 0x1822ed037: mov r8, rcx
    r8 = v6155;

    // 0x1822ed03e: add rbx, r8
    rbx = v6139;

    // 0x1822ed041: sub rax, r8
    rax = v6147;

    // 0x1822ed044: sub rcx, r8
    rcx = v6155;

    // 0x1822ed047: mov r8, rax
    r8 = v6177;

    // 0x1822ed04e: add rbx, r8
    rbx = v6169;

    // 0x1822ed051: sub rcx, r8
    rcx = v6185;

    // 0x1822ed054: sub rax, r8
    rax = v6177;

    // 0x1822ed05b: add rbx, rcx
    rbx = v6199;

    // 0x1822ed05e: sub rax, rcx
    rax = v6215;

    // 0x1822ed065: add rax, rbx
    rax = v6227;

    // 0x1822ed079: imul r8, rdi
    r8 = t134;

    // 0x1822ed07d: mov r14, qword ptr [rbp - 0xf0]
    r14 = v2820;

    // 0x1822ed084: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3008;

    // 0x1822ed08b: sub rbx, r14
    rbx = t135;

    // 0x1822ed08e: imul rdi, rbx
    rdi = t136;

    // 0x1822ed092: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5699;

    // 0x1822ed096: sub rdx, r14
    rdx = t137;

    // 0x1822ed099: sub rdx, rdi
    rdx = t138;

    // 0x1822ed09c: imul rdx, r12
    rdx = v6298;

    // 0x1822ed0a0: add rdx, rdi
    rdx = t139;

    // 0x1822ed0a3: add r14, rdx
    r14 = t140;

    // 0x1822ed0a6: sub rbx, rdx
    rbx = t141;

    // 0x1822ed0a9: neg rdx
    rdx = t142;

    // 0x1822ed0ac: mov r12, rdx
    r12 = v6334;

    // 0x1822ed0b3: add r14, r12
    r14 = v6318;

    // 0x1822ed0b6: sub rbx, r12
    rbx = v6326;

    // 0x1822ed0b9: sub rdx, r12
    rdx = v6334;

    // 0x1822ed0bc: mov rax, rbx
    rax = v6356;

    // 0x1822ed0bf: mov rcx, r15
    rcx = v6003;

    // 0x1822ed0c6: add r14, rax
    r14 = v6348;

    // 0x1822ed0c9: sub rdx, rax
    rdx = v6364;

    // 0x1822ed0cc: sub rbx, rax
    rbx = v6356;

    // 0x1822ed0d3: add r14, rdx
    r14 = v6380;

    // 0x1822ed0d6: sub rbx, rdx
    rbx = v6396;

    // 0x1822ed0d9: mov r15, qword ptr [rbp - 0x28]
    r15 = v5806;

    // 0x1822ed0e1: add rbx, r14
    rbx = v6408;

    // 0x1822ed0e4: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x1822ed0f0: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5722;

    // 0x1822ed0f7: sub r10, rsi
    r10 = v5868;

    // 0x1822ed104: add rax, r10
    rax = t143;

    // 0x1822ed10b: or r11, r13
    r11 = v6033;

    // 0x1822ed10e: or r11, rcx
    r11 = v6374;

    // 0x1822ed111: or r11, rbx
    r11 = v6453;

    // 0x1822ed114: or r11, r15
    r11 = v6424;

    // 0x1822ed11f: add r11, qword ptr [rbp - 0x70]
    r11 = v3556;

    // 0x1822ed145: sub r10, rax
    r10 = v6460;

    // 0x1822ed152: add rdi, r10
    rdi = t144;

    // 0x1822ed159: sub r10, rdi
    r10 = v6562;

    // 0x1822ed166: add r11, r10
    r11 = t145;

    // 0x1822ed16d: sub r10, r11
    r10 = v6584;

    // 0x1822ed17a: add rbx, r10
    rbx = t146;

    // 0x1822ed181: add r8, qword ptr [rbp - 0x78]
    r8 = t147;

    // 0x1822ed185: add r8, r9
    r8 = t148;

    // 0x1822ed188: add r8, rsi
    r8 = v6636;

    // 0x1822ed18b: add r8, rax
    r8 = v6644;

    // 0x1822ed18e: add r8, rdi
    r8 = v6652;

    // 0x1822ed191: add r8, r11
    r8 = v6660;

    // 0x1822ed194: add r8, rbx
    r8 = v6668;

    // 0x1822ed1a1: add rax, r8
    rax = t149;

    // 0x1822ed1a4: add rax, qword ptr [rbp - 0x38]
    rax = t150;

    // 0x1822ed1af: pop rbp
    rbp = v2057;

    // 0x18221dc3d: mov rsp, r12
    rsp = v6438;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v2056;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v5812;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6072;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v6247;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6430;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v6514;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v6782;

    // 0x18005c632: mov rsi, rdx
    rsi = v6736;

    // 0x18005c635: imul rsi, r11
    rsi = t151;

    // 0x18005c639: mov rax, rsi
    rax = v6848;

    // 0x18005c63c: shr rax, 0x20
    rax = t152;

    // 0x18005c640: mov rcx, rsi
    rcx = v6848;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t153;

    // 0x18005c647: shr rax, cl
    rax = t154;

    // 0x18005c64a: xor rax, rsi
    rax = t155;

    // 0x18005c64d: imul rax, r11
    rax = t156;

    // 0x18005c651: xor rax, rdx
    rax = t157;

    // 0x18005c65e: imul rdx, rax
    rdx = t158;

    // 0x18005c66c: xor rcx, rdx
    rcx = t159;

    // 0x18005c67e: imul rax, rdx
    rax = t160;

    // 0x18005c68c: xor rsi, rax
    rsi = t161;

    // 0x18005c68f: mov r11, rcx
    r11 = v6903;

    // 0x18005c697: mov rax, r11
    rax = v6933;

    // 0x18005c69a: mul r10
    rax = t162;
    rdx = t163;

    // 0x18005c69d: div r8
    rax = t164;
    rdx = t165;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t166;
    *(uint8_t*)0x7fff001fee4e = t167;
    *(uint8_t*)0x7fff001fee4d = t168;
    *(uint8_t*)0x7fff001fee4c = t169;
    *(uint8_t*)0x7fff001fee4b = t170;
    *(uint8_t*)0x7fff001fee4a = t171;
    *(uint8_t*)0x7fff001fee49 = t172;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t173;
    *(uint8_t*)0x7fff001fee6e = t174;
    *(uint8_t*)0x7fff001fee6d = t175;
    *(uint8_t*)0x7fff001fee6c = t176;
    *(uint8_t*)0x7fff001fee6b = t177;
    *(uint8_t*)0x7fff001fee6a = t178;
    *(uint8_t*)0x7fff001fee69 = t179;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t180;
    *(uint8_t*)0x7fff001fee76 = t181;
    *(uint8_t*)0x7fff001fee75 = t182;
    *(uint8_t*)0x7fff001fee74 = t183;
    *(uint8_t*)0x7fff001fee73 = t184;
    *(uint8_t*)0x7fff001fee72 = t185;
    *(uint8_t*)0x7fff001fee71 = t186;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t187;
    *(uint8_t*)0x7fff001fee7e = t188;
    *(uint8_t*)0x7fff001fee7d = t189;
    *(uint8_t*)0x7fff001fee7c = t190;
    *(uint8_t*)0x7fff001fee7b = t191;
    *(uint8_t*)0x7fff001fee7a = t192;
    *(uint8_t*)0x7fff001fee79 = t193;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t194;
    *(uint8_t*)0x7fff001fee96 = t195;
    *(uint8_t*)0x7fff001fee95 = t196;
    *(uint8_t*)0x7fff001fee94 = t197;
    *(uint8_t*)0x7fff001fee93 = t198;
    *(uint8_t*)0x7fff001fee92 = t199;
    *(uint8_t*)0x7fff001fee91 = t200;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t201;
    *(uint8_t*)0x7fff001feeae = t202;
    *(uint8_t*)0x7fff001feead = t203;
    *(uint8_t*)0x7fff001feeac = t204;
    *(uint8_t*)0x7fff001feeab = t205;
    *(uint8_t*)0x7fff001feeaa = t206;
    *(uint8_t*)0x7fff001feea9 = t207;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t208;
    *(uint8_t*)0x7fff001fef1e = t209;
    *(uint8_t*)0x7fff001fef1d = t210;
    *(uint8_t*)0x7fff001fef1c = t211;
    *(uint8_t*)0x7fff001fef1b = t212;
    *(uint8_t*)0x7fff001fef1a = t213;
    *(uint8_t*)0x7fff001fef19 = t214;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t215;
    *(uint8_t*)0x7fff001fef5e = t216;
    *(uint8_t*)0x7fff001fef5d = t217;
    *(uint8_t*)0x7fff001fef5c = t218;
    *(uint8_t*)0x7fff001fef5b = t219;
    *(uint8_t*)0x7fff001fef5a = t220;
    *(uint8_t*)0x7fff001fef59 = t221;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t222;
    *(uint8_t*)0x7fff001fef76 = t223;
    *(uint8_t*)0x7fff001fef75 = t224;
    *(uint8_t*)0x7fff001fef74 = t225;
    *(uint8_t*)0x7fff001fef73 = t226;
    *(uint8_t*)0x7fff001fef72 = t227;
    *(uint8_t*)0x7fff001fef71 = t228;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t229;
    *(uint8_t*)0x7fff001fefa6 = t230;
    *(uint8_t*)0x7fff001fefa5 = t231;
    *(uint8_t*)0x7fff001fefa4 = t232;
    *(uint8_t*)0x7fff001fefa3 = t233;
    *(uint8_t*)0x7fff001fefa2 = t234;
    *(uint8_t*)0x7fff001fefa1 = t235;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t236;
    *(uint8_t*)0x7fff001fefae = t237;
    *(uint8_t*)0x7fff001fefad = t238;
    *(uint8_t*)0x7fff001fefac = t239;
    *(uint8_t*)0x7fff001fefab = t240;
    *(uint8_t*)0x7fff001fefaa = t241;
    *(uint8_t*)0x7fff001fefa9 = t242;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t166;
    *(uint8_t*)0x7fff001fee26 = t167;
    *(uint8_t*)0x7fff001fee25 = t168;
    *(uint8_t*)0x7fff001fee24 = t169;
    *(uint8_t*)0x7fff001fee23 = t170;
    *(uint8_t*)0x7fff001fee22 = t171;
    *(uint8_t*)0x7fff001fee21 = t172;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221c9c9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822c0749: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822c075a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822ec50b: push rbp
    *(uint8_t*)0x7fff001fee37 = t222;
    *(uint8_t*)0x7fff001fee36 = t223;
    *(uint8_t*)0x7fff001fee35 = t224;
    *(uint8_t*)0x7fff001fee34 = t225;
    *(uint8_t*)0x7fff001fee33 = t226;
    *(uint8_t*)0x7fff001fee32 = t227;
    *(uint8_t*)0x7fff001fee31 = t228;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822ec51a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xd3;
    *(uint8_t*)0x7fff001fedb6 = 0x68;
    *(uint8_t*)0x7fff001fedb5 = 0x62;
    *(uint8_t*)0x7fff001fedb4 = 0xed;
    *(uint8_t*)0x7fff001fedb3 = 0x6f;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xb7;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1822ec528: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x4;
    *(uint64_t*)0x7fff001fedc8 = v2807;

    // 0x1822ec531: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t243;
    *(uint8_t*)0x7fff001fed46 = t244;
    *(uint8_t*)0x7fff001fed45 = t245;
    *(uint8_t*)0x7fff001fed44 = t246;
    *(uint8_t*)0x7fff001fed43 = t247;
    *(uint8_t*)0x7fff001fed42 = t248;
    *(uint8_t*)0x7fff001fed41 = t249;
    *(uint64_t*)0x7fff001fed40 = v2820;

    // 0x1822ec55c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xda3173644ce4595f;

    // 0x1822ec56f: cmp r15, rax
    *(bytes<0>*)<sym> = 0xda3173644ce45960;

    // 0x1822ec583: cmp r15, rax
    *(bytes<0>*)<sym> = 0x20b076a8d9718640;

    // 0x1822ec594: cmp r15, rax
    *(bytes<0>*)<sym> = 0x20b076a8d971863f;

    // 0x1822ec59a: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1822ec5ad: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t250;
    *(uint8_t*)0x7fff001fede6 = t251;
    *(uint8_t*)0x7fff001fede5 = t252;
    *(uint8_t*)0x7fff001fede4 = t253;
    *(uint8_t*)0x7fff001fede3 = t254;
    *(uint8_t*)0x7fff001fede2 = t255;
    *(uint8_t*)0x7fff001fede1 = t256;
    *(uint64_t*)0x7fff001fede0 = v2930;

    // 0x1822ec5b6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t257;
    *(uint8_t*)0x7fff001fee16 = t258;
    *(uint8_t*)0x7fff001fee15 = t259;
    *(uint8_t*)0x7fff001fee14 = t260;
    *(uint8_t*)0x7fff001fee13 = t261;
    *(uint8_t*)0x7fff001fee12 = t262;
    *(uint8_t*)0x7fff001fee11 = t263;
    *(uint64_t*)0x7fff001fee10 = v2943;

    // 0x1822ec5bf: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t264;
    *(uint8_t*)0x7fff001fed5e = t265;
    *(uint8_t*)0x7fff001fed5d = t266;
    *(uint8_t*)0x7fff001fed5c = t267;
    *(uint8_t*)0x7fff001fed5b = t268;
    *(uint8_t*)0x7fff001fed5a = t269;
    *(uint8_t*)0x7fff001fed59 = t270;
    *(uint64_t*)0x7fff001fed58 = v2956;

    // 0x1822ec5ce: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t271;
    *(uint8_t*)0x7fff001fed66 = t272;
    *(uint8_t*)0x7fff001fed65 = t273;
    *(uint8_t*)0x7fff001fed64 = t274;
    *(uint8_t*)0x7fff001fed63 = t275;
    *(uint8_t*)0x7fff001fed62 = t276;
    *(uint8_t*)0x7fff001fed61 = t277;
    *(uint64_t*)0x7fff001fed60 = v2969;

    // 0x1822ec5dd: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t278;
    *(uint8_t*)0x7fff001fee26 = t279;
    *(uint8_t*)0x7fff001fee25 = t280;
    *(uint8_t*)0x7fff001fee24 = t281;
    *(uint8_t*)0x7fff001fee23 = t282;
    *(uint8_t*)0x7fff001fee22 = t283;
    *(uint8_t*)0x7fff001fee21 = t284;
    *(uint64_t*)0x7fff001fee20 = v2982;

    // 0x1822ec5e9: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t285;
    *(uint8_t*)0x7fff001fed56 = t286;
    *(uint8_t*)0x7fff001fed55 = t287;
    *(uint8_t*)0x7fff001fed54 = t288;
    *(uint8_t*)0x7fff001fed53 = t289;
    *(uint8_t*)0x7fff001fed52 = t290;
    *(uint8_t*)0x7fff001fed51 = t291;
    *(uint64_t*)0x7fff001fed50 = v2995;

    // 0x1822ec5f8: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t292;
    *(uint8_t*)0x7fff001fed4e = t293;
    *(uint8_t*)0x7fff001fed4d = t294;
    *(uint8_t*)0x7fff001fed4c = t295;
    *(uint8_t*)0x7fff001fed4b = t296;
    *(uint8_t*)0x7fff001fed4a = t297;
    *(uint8_t*)0x7fff001fed49 = t298;
    *(uint64_t*)0x7fff001fed48 = v3008;

    // 0x1822ec60f: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xbd;
    *(uint64_t*)0x7fff001fedb8 = v3023;

    // 0x1822ec62c: cmp r11, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822ec661: mov qword ptr [r9 + rsi], r11
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x37;
    *(uint64_t*)0x18 = v3105;

    // 0x1822ec689: mov qword ptr [rsi + rdx], r9
    *(uint8_t*)0x7 = 0x4c;
    *(uint8_t*)0x6 = 0xb;
    *(uint8_t*)0x5 = 0xf8;
    *(uint8_t*)0x4 = 0x42;
    *(uint8_t*)0x3 = 0x13;
    *(uint8_t*)0x2 = 0x8f;
    *(uint8_t*)0x1 = 0x1d;
    *(uint64_t*)0x0 = v3149;

    // 0x1822ec6d7: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0xcc;
    *(uint8_t*)0x7fff001fed6a = 0x21;
    *(uint8_t*)0x7fff001fed69 = 0x58;
    *(uint64_t*)0x7fff001fed68 = v3252;

    // 0x1822ec6e8: mov qword ptr [rsi + rdx], r8
    *(uint8_t*)0x1821d3747 = 0x0;
    *(uint8_t*)0x1821d3746 = 0x0;
    *(uint8_t*)0x1821d3745 = 0x0;
    *(uint8_t*)0x1821d3744 = 0x0;
    *(uint8_t*)0x1821d3743 = 0xcc;
    *(uint8_t*)0x1821d3742 = 0x21;
    *(uint8_t*)0x1821d3741 = 0x58;
    *(uint64_t*)0x1821d3740 = v3252;

    // 0x1822ec71a: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2899;

    // 0x1822ec73e: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2880;

    // 0x1822ec750: cmp r15, rbx
    *(bytes<0>*)<sym> = 0x929dbbeccd0f2ec5;

    // 0x1822ec753: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1822ec764: cmp r15, rbx
    *(bytes<0>*)<sym> = 0x929dbbeccd0f2ec6;

    // 0x1822ec77e: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x1822ec79d: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3416;

    // 0x1822ec7a4: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3497;

    // 0x1822ec7c5: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0xff;
    *(uint8_t*)0x7fff001fed75 = 0xff;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x5e;
    *(uint8_t*)0x7fff001fed72 = 0x85;
    *(uint8_t*)0x7fff001fed71 = 0x61;
    *(uint64_t*)0x7fff001fed70 = v3535;

    // 0x1822ec7d9: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0xa1;
    *(uint8_t*)0x7fff001fedc2 = 0x7a;
    *(uint8_t*)0x7fff001fedc1 = 0x9e;
    *(uint64_t*)0x7fff001fedc0 = v3556;

    // 0x1822ec84f: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3700;

    // 0x1822ec861: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3731;

    // 0x1822ec8c2: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t299;
    *(uint8_t*)0x7fff001fed86 = t300;
    *(uint8_t*)0x7fff001fed85 = t301;
    *(uint8_t*)0x7fff001fed84 = t302;
    *(uint8_t*)0x7fff001fed83 = t303;
    *(uint8_t*)0x7fff001fed82 = t304;
    *(uint8_t*)0x7fff001fed81 = t305;
    *(uint64_t*)0x7fff001fed80 = v3835;

    // 0x1822ec93f: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3986;

    // 0x1822ec952: cmp r13, rcx
    *(bytes<0>*)<sym> = t306;

    // 0x1822ec991: cmp r13, rcx
    *(bytes<0>*)<sym> = t307;

    // 0x1822ec99c: and ecx, ebx
    *(bytes<0>*)<sym> = t308;

    // 0x1822ec9a1: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = t309;
    *(uint8_t*)0x7fff001fedd2 = t310;
    *(uint8_t*)0x7fff001fedd1 = t311;
    *(uint8_t*)0x7fff001fedd0 = t312;
    *(uint32_t*)0x7fff001fedd0 = v4103;

    // 0x1822ec9e0: cmp r12, rax
    *(bytes<0>*)<sym> = t313;

    // 0x1822ec9e7: mov dword ptr [rbp - 0x5c], r9d
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = t314;
    *(uint32_t*)0x7fff001fedd4 = t315;

    // 0x1822eca7c: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x28;
    *(uint8_t*)0x7fff001feda6 = 0x33;
    *(uint8_t*)0x7fff001feda5 = 0x16;
    *(uint8_t*)0x7fff001feda4 = 0x3e;
    *(uint8_t*)0x7fff001feda3 = 0x25;
    *(uint8_t*)0x7fff001feda2 = 0x11;
    *(uint8_t*)0x7fff001feda1 = 0xbc;
    *(uint64_t*)0x7fff001feda0 = v4357;

    // 0x1822eca9a: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x7a;
    *(uint8_t*)0x7fff001fed9e = 0x9b;
    *(uint8_t*)0x7fff001fed9d = 0xd0;
    *(uint8_t*)0x7fff001fed9c = 0x2c;
    *(uint8_t*)0x7fff001fed9b = 0xcd;
    *(uint8_t*)0x7fff001fed9a = 0x5;
    *(uint8_t*)0x7fff001fed99 = 0x3f;
    *(uint64_t*)0x7fff001fed98 = v4395;

    // 0x1822ecae0: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xb;
    *(uint8_t*)0x7fff001fedae = 0xa2;
    *(uint8_t*)0x7fff001fedad = 0x8b;
    *(uint8_t*)0x7fff001fedac = 0x83;
    *(uint8_t*)0x7fff001fedab = 0xe0;
    *(uint8_t*)0x7fff001fedaa = 0xca;
    *(uint8_t*)0x7fff001feda9 = 0x83;
    *(uint64_t*)0x7fff001feda8 = v4473;

    // 0x1822ecaea: and eax, r9d
    *(bytes<0>*)<sym> = t316;

    // 0x1822ecaed: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t317;
    *(uint8_t*)0x7fff001fed8e = t318;
    *(uint8_t*)0x7fff001fed8d = t319;
    *(uint8_t*)0x7fff001fed8c = t320;
    *(uint8_t*)0x7fff001fed8b = t321;
    *(uint8_t*)0x7fff001fed8a = t322;
    *(uint8_t*)0x7fff001fed89 = t323;
    *(uint64_t*)0x7fff001fed88 = v4496;

    // 0x1822ecb09: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4531;

    // 0x1822ecb63: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x1821d374f = 0x0;
    *(uint8_t*)0x1821d374e = 0x0;
    *(uint8_t*)0x1821d374d = 0x0;
    *(uint8_t*)0x1821d374c = 0x0;
    *(uint8_t*)0x1821d374b = 0xa1;
    *(uint8_t*)0x1821d374a = 0x7a;
    *(uint8_t*)0x1821d3749 = 0x9e;
    *(uint64_t*)0x1821d3748 = v4630;

    // 0x1822ecb6a: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4643;

    // 0x1822ecb78: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x6;
    *(uint8_t*)0x7fff001fedee = 0x6c;
    *(uint8_t*)0x7fff001feded = 0xd8;
    *(uint8_t*)0x7fff001fedec = 0xfc;
    *(uint8_t*)0x7fff001fedeb = 0xe9;
    *(uint8_t*)0x7fff001fedea = 0x75;
    *(uint8_t*)0x7fff001fede9 = 0x3c;
    *(uint64_t*)0x7fff001fede8 = v4672;

    // 0x1822ecc5c: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4938;

    // 0x1822ecca5: cmp r14, rcx
    *(bytes<0>*)<sym> = t324;

    // 0x1822eccca: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5051;

    // 0x1822ecdc3: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5353;

    // 0x1822ece22: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8bafee33dfd986bc;

    // 0x1822ece9c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t325;
    *(uint8_t*)0x7fff001fedfe = t326;
    *(uint8_t*)0x7fff001fedfd = t327;
    *(uint8_t*)0x7fff001fedfc = t328;
    *(uint8_t*)0x7fff001fedfb = t329;
    *(uint8_t*)0x7fff001fedfa = t330;
    *(uint8_t*)0x7fff001fedf9 = t331;
    *(uint64_t*)0x7fff001fedf8 = v5619;

    // 0x1822ecee4: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x4c;
    *(uint8_t*)0x7fff001fede6 = 0xb;
    *(uint8_t*)0x7fff001fede5 = 0xf8;
    *(uint8_t*)0x7fff001fede4 = 0x42;
    *(uint8_t*)0x7fff001fede3 = 0x13;
    *(uint8_t*)0x7fff001fede2 = 0x8f;
    *(uint8_t*)0x7fff001fede1 = 0x1d;
    *(uint64_t*)0x7fff001fede0 = v5699;

    // 0x1822ecf08: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5722;

    // 0x1822ecf0f: and r9d, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t332;

    // 0x1822ecf13: and r9d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t333;

    // 0x1822ecf1e: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x1822ecf21: and r9d, ecx
    *(bytes<0>*)<sym> = t334;

    // 0x1822ecf2c: and ecx, r9d
    *(bytes<0>*)<sym> = t335;

    // 0x1822ecf40: mov qword ptr [rax], r13
    *(uint8_t*)0x7fff001fee47 = t336;
    *(uint8_t*)0x7fff001fee46 = t337;
    *(uint8_t*)0x7fff001fee45 = t338;
    *(uint8_t*)0x7fff001fee44 = t339;
    *(uint8_t*)0x7fff001fee43 = t340;
    *(uint8_t*)0x7fff001fee42 = t341;
    *(uint8_t*)0x7fff001fee41 = t342;
    *(uint64_t*)0x7fff001fee40 = v5627;

    // 0x1822ecf43: mov qword ptr [rax + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t343;
    *(uint8_t*)0x7fff001fee76 = t344;
    *(uint8_t*)0x7fff001fee75 = t345;
    *(uint8_t*)0x7fff001fee74 = t346;
    *(uint8_t*)0x7fff001fee73 = t347;
    *(uint8_t*)0x7fff001fee72 = t348;
    *(uint8_t*)0x7fff001fee71 = t349;
    *(uint64_t*)0x7fff001fee70 = v5812;

    // 0x1822ecff6: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5806;

    // 0x1822ed005: mov qword ptr [rdx + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = t350;
    *(uint8_t*)0x7fff001feeae = t351;
    *(uint8_t*)0x7fff001feead = t352;
    *(uint8_t*)0x7fff001feeac = t353;
    *(uint8_t*)0x7fff001feeab = t354;
    *(uint8_t*)0x7fff001feeaa = t355;
    *(uint8_t*)0x7fff001feea9 = t356;
    *(uint64_t*)0x7fff001feea8 = v6072;

    // 0x1822ed068: mov qword ptr [rdx + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t357;
    *(uint8_t*)0x7fff001fefa6 = t358;
    *(uint8_t*)0x7fff001fefa5 = t359;
    *(uint8_t*)0x7fff001fefa4 = t360;
    *(uint8_t*)0x7fff001fefa3 = t361;
    *(uint8_t*)0x7fff001fefa2 = t362;
    *(uint8_t*)0x7fff001fefa1 = t363;
    *(uint64_t*)0x7fff001fefa0 = v6247;

    // 0x1822ed0e8: mov qword ptr [r12 + 0x168], rbx
    *(uint8_t*)0x7fff001fefaf = t364;
    *(uint8_t*)0x7fff001fefae = t365;
    *(uint8_t*)0x7fff001fefad = t366;
    *(uint8_t*)0x7fff001fefac = t367;
    *(uint8_t*)0x7fff001fefab = t368;
    *(uint8_t*)0x7fff001fefaa = t369;
    *(uint8_t*)0x7fff001fefa9 = t370;
    *(uint64_t*)0x7fff001fefa8 = v6430;

    // 0x1822ed123: mov qword ptr [r12 + 0x188], r11
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0xa1;
    *(uint8_t*)0x7fff001fefca = 0x7a;
    *(uint8_t*)0x7fff001fefc9 = 0x9e;
    *(uint64_t*)0x7fff001fefc8 = v6514;

    // 0x1822ed13d: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0xca;
    *(uint8_t*)0x7fff001fefde = 0xc4;
    *(uint8_t*)0x7fff001fefdd = 0x58;
    *(uint8_t*)0x7fff001fefdc = 0x68;
    *(uint8_t*)0x7fff001fefdb = 0xab;
    *(uint8_t*)0x7fff001fefda = 0x63;
    *(uint8_t*)0x7fff001fefd9 = 0x72;
    *(uint64_t*)0x7fff001fefd8 = v6543;

    // 0x18221dc40: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xdc;
    *(uint64_t*)0x7fff001fee38 = 0x18221dc45;

    // 0x18221dc4d: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xdc;
    *(uint64_t*)0x7fff001feff8 = 0x18221dc52;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t371;
    *(uint8_t*)0x7fff001feff6 = t372;
    *(uint8_t*)0x7fff001feff5 = t373;
    *(uint8_t*)0x7fff001feff4 = t374;
    *(uint8_t*)0x7fff001feff3 = t375;
    *(uint8_t*)0x7fff001feff2 = t376;
    *(uint8_t*)0x7fff001feff1 = t377;
    *(uint64_t*)0x7fff001feff0 = v6772;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t378;
    *(uint8_t*)0x7fff001fefee = t379;
    *(uint8_t*)0x7fff001fefed = t380;
    *(uint8_t*)0x7fff001fefec = t381;
    *(uint8_t*)0x7fff001fefeb = t382;
    *(uint8_t*)0x7fff001fefea = t383;
    *(uint8_t*)0x7fff001fefe9 = t384;
    *(uint64_t*)0x7fff001fefe8 = v6762;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t385;
    *(uint8_t*)0x7fff001fefe6 = t386;
    *(uint8_t*)0x7fff001fefe5 = t387;
    *(uint8_t*)0x7fff001fefe4 = t388;
    *(uint8_t*)0x7fff001fefe3 = t389;
    *(uint8_t*)0x7fff001fefe2 = t390;
    *(uint8_t*)0x7fff001fefe1 = t391;
    *(uint64_t*)0x7fff001fefe0 = v6728;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v6784;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t392;
```
