# Devirtualized pseudocode — chain driver_140492547

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140492547` |
| seed | `0xe476004777aeedb6` |
| insns_emulated | `4000` |
| expected_insns | `920` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb9146189b363237b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 873 |
| raw mem_writes | 7119 |
| stmts after lifting | 7992 |
| constant-only writes before fold | 7293 |
| constant-only writes after fold  | 7293 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 6673 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0xb9146189b3630be7
   rcx = 0x14032df24
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb9146189b363237d
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2815)
    t2 = zext<?>(v2829)
    t3 = (v2859 * v2830)
    t4 = (v2976 - v2861)
    t5 = (v2996 + v2861)
    t6 = (v3004 + v2992)
    t7 = (v2830 | v3261)
    t8 = (v3247 * v3279)
    t9 = (v3290 + v3286)
   t10 = (v3838 ^ v3836)
   t11 = (v3840 * v3836)
   t12 = (v3851 >> 0x3c)
   t13 = (v3860 >> 0x20)
   t14 = (v3862 >> (zext<64>(extract<7:0>(v3853)) & 0x3f))
   t15 = (v3869 ^ v3847)
   t16 = (v3885 ^ v3883)
   t17 = (v3887 * v3883)
   t18 = (v3898 >> 0x3c)
   t19 = (v3907 >> 0x20)
   t20 = (v3909 >> (zext<64>(extract<7:0>(v3900)) & 0x3f))
   t21 = (v3876 * v3836)
   t22 = (v3916 ^ v3894)
   t23 = (v3927 * v3883)
   t24 = (v3934 ^ v3923)
   t25 = (v3947 ^ v3945)
   t26 = (v3949 * v3945)
   t27 = (v3960 >> 0x3c)
   t28 = (v3969 >> 0x20)
   t29 = (v3971 >> (zext<64>(extract<7:0>(v3962)) & 0x3f))
   t30 = (v3985 + v3938)
   t31 = (v3978 ^ v3956)
   t32 = (v3995 * v3945)
   t33 = (v4002 ^ v3923)
   t34 = (v4013 ^ v4006)
   t35 = (v4024 ^ v4022)
   t36 = (v4026 * v4022)
   t37 = (v4037 >> 0x3c)
   t38 = (v4046 >> 0x20)
   t39 = (v4048 >> (zext<64>(extract<7:0>(v4039)) & 0x3f))
   t40 = (v4055 ^ v4033)
   t41 = (v4062 * v4022)
   t42 = (v4069 ^ v3923)
   t43 = (v4080 ^ v4073)
   t44 = (v4082 | v4015)
   t45 = concat(0x0, ((v4124 == 1) ? 0x1 : 0x0))
   t46 = (v3100 ^ v4128)
   t47 = (v4130 * v4128)
   t48 = (v4141 >> 0x3c)
   t49 = (v4150 >> 0x20)
   t50 = (v4152 >> (zext<64>(extract<7:0>(v4143)) & 0x3f))
   t51 = (v4159 ^ v4137)
   t52 = (v4166 * v4128)
   t53 = (v4173 ^ v3923)
   t54 = concat(0x0, ((v4199 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4247)
   t56 = (v3987 * v4248)
   t57 = (v4356 - v4330)
   t58 = (v4628 ^ v4624)
   t59 = (v4630 * v4624)
   t60 = (v4641 >> 0x3c)
   t61 = (v4650 >> 0x20)
   t62 = (v4652 >> (zext<64>(extract<7:0>(v4643)) & 0x3f))
   t63 = (v4659 ^ v4637)
   t64 = (v4673 * v4624)
   t65 = (v4686 ^ v4684)
   t66 = (v4690 * v4684)
   t67 = (v4701 >> 0x3c)
   t68 = (v4710 >> 0x20)
   t69 = (v4712 >> (zext<64>(extract<7:0>(v4703)) & 0x3f))
   t70 = (v4719 ^ v4697)
   t71 = (v4726 * v4684)
   t72 = (v4733 ^ v4680)
   t73 = (v4744 ^ v4737)
   t74 = (v4755 ^ v4753)
   t75 = (v4757 * v4753)
   t76 = (v4768 >> 0x3c)
   t77 = (v4777 >> 0x20)
   t78 = (v4779 >> (zext<64>(extract<7:0>(v4770)) & 0x3f))
   t79 = (v4786 ^ v4764)
   t80 = (v4793 * v4753)
   t81 = (v4800 ^ v4680)
   t82 = (v4813 ^ v4811)
   t83 = (v4817 * v4811)
   t84 = (v4828 >> 0x3c)
   t85 = (v4837 >> 0x20)
   t86 = (v4839 >> (zext<64>(extract<7:0>(v4830)) & 0x3f))
   t87 = (v4853 ^ v4804)
   t88 = (v4855 | v4746)
   t89 = (v4846 ^ v4824)
   t90 = (v4869 * v4811)
   t91 = (v4876 ^ v4680)
   t92 = (v4887 ^ v4880)
   t93 = (v4896 - v4616)
   t94 = (v4354 - v4923)
   t95 = (v4954 - v4946)
   t96 = (v4889 | v4862)
   t97 = concat(0x0, ((v4993 == 1) ? 0x1 : 0x0))
   t98 = (v4999 ^ v4997)
   t99 = (v5001 * v4997)
  t100 = (v5012 >> 0x3c)
  t101 = (v5021 >> 0x20)
  t102 = (v5023 >> (zext<64>(extract<7:0>(v5014)) & 0x3f))
  t103 = (v5030 ^ v5008)
  t104 = (v5037 * v4997)
  t105 = (v5044 ^ v4680)
  t106 = (v5066 - v4616)
  t107 = (v5142 + v5092)
  t108 = (v5592 - v5584)
  t109 = (v4616 + v3012)
  t110 = (v5642 + v5634)
  t111 = (v5704 ^ v3087)
  t112 = (v5721 - v5728)
  t113 = (v5736 + v5744)
  t114 = (v5760 - v5728)
  t115 = (v5770 + v5744)
  t116 = (v5966 - v5970)
  t117 = (v6452 * v6454)
  t118 = (v6552 * v6550)
  t119 = (v6556 + v6456)
  t120 = (v6570 * v6454)
  t121 = (v6580 + v6572)
  t122 = (v6554 * v6450)
  t123 = (v6599 + v6587)
  t124 = (v6544 * v6550)
  t125 = (v6601 + v6595)
  t126 = (v6609 + v6595)
  t127 = (v6869 * v4248)
  t128 = (v6871 + v6875)
  t129 = (v6902 + v6894)
  t130 = (v6875 + v6927)
  t131 = (v6955 + v6947)
  t132 = (v6977 + v6969)
  t133 = (v6999 + v6991)
  t134 = (v7020 - v3087)
  t135 = (v7040 - v3102)
  t136 = (v7356 + v5048)
  t137 = (v7385 * v4248)
  t138 = (v7387 + v3059)
  t139 = (v7439 + v5674)
  t140 = (v7455 + v7447)
  t141 = extract<63:56>(v2048)
  t142 = extract<55:48>(v2048)
  t143 = extract<47:40>(v2048)
  t144 = extract<39:32>(v2048)
  t145 = extract<31:24>(v2048)
  t146 = extract<23:16>(v2048)
  t147 = extract<15:8>(v2048)
  t148 = extract<63:56>(v2050)
  t149 = extract<55:48>(v2050)
  t150 = extract<47:40>(v2050)
  t151 = extract<39:32>(v2050)
  t152 = extract<31:24>(v2050)
  t153 = extract<23:16>(v2050)
  t154 = extract<15:8>(v2050)
  t155 = extract<63:56>(v2054)
  t156 = extract<55:48>(v2054)
  t157 = extract<47:40>(v2054)
  t158 = extract<39:32>(v2054)
  t159 = extract<31:24>(v2054)
  t160 = extract<23:16>(v2054)
  t161 = extract<15:8>(v2054)
  t162 = extract<63:56>(v2058)
  t163 = extract<55:48>(v2058)
  t164 = extract<47:40>(v2058)
  t165 = extract<39:32>(v2058)
  t166 = extract<31:24>(v2058)
  t167 = extract<23:16>(v2058)
  t168 = extract<15:8>(v2058)
  t169 = extract<63:56>(v2056)
  t170 = extract<55:48>(v2056)
  t171 = extract<47:40>(v2056)
  t172 = extract<39:32>(v2056)
  t173 = extract<31:24>(v2056)
  t174 = extract<23:16>(v2056)
  t175 = extract<15:8>(v2056)
  t176 = extract<63:56>(v2051)
  t177 = extract<55:48>(v2051)
  t178 = extract<47:40>(v2051)
  t179 = extract<39:32>(v2051)
  t180 = extract<31:24>(v2051)
  t181 = extract<23:16>(v2051)
  t182 = extract<15:8>(v2051)
  t183 = extract<63:56>(v2053)
  t184 = extract<55:48>(v2053)
  t185 = extract<47:40>(v2053)
  t186 = extract<39:32>(v2053)
  t187 = extract<31:24>(v2053)
  t188 = extract<23:16>(v2053)
  t189 = extract<15:8>(v2053)
  t190 = extract<63:56>(v2055)
  t191 = extract<55:48>(v2055)
  t192 = extract<47:40>(v2055)
  t193 = extract<39:32>(v2055)
  t194 = extract<31:24>(v2055)
  t195 = extract<23:16>(v2055)
  t196 = extract<15:8>(v2055)
  t197 = extract<63:56>(v2057)
  t198 = extract<55:48>(v2057)
  t199 = extract<47:40>(v2057)
  t200 = extract<39:32>(v2057)
  t201 = extract<31:24>(v2057)
  t202 = extract<23:16>(v2057)
  t203 = extract<15:8>(v2057)
  t204 = extract<63:56>(v2403)
  t205 = extract<55:48>(v2403)
  t206 = extract<47:40>(v2403)
  t207 = extract<39:32>(v2403)
  t208 = extract<31:24>(v2403)
  t209 = extract<23:16>(v2403)
  t210 = extract<15:8>(v2403)
  t211 = extract<63:56>(v2059)
  t212 = extract<55:48>(v2059)
  t213 = extract<47:40>(v2059)
  t214 = extract<39:32>(v2059)
  t215 = extract<31:24>(v2059)
  t216 = extract<23:16>(v2059)
  t217 = extract<15:8>(v2059)
  t218 = extract<63:56>(v2049)
  t219 = extract<55:48>(v2049)
  t220 = extract<47:40>(v2049)
  t221 = extract<39:32>(v2049)
  t222 = extract<31:24>(v2049)
  t223 = extract<23:16>(v2049)
  t224 = extract<15:8>(v2049)
  t225 = extract<31:0>(v2057)
  t226 = (v2815 >> 0x1f)
  t227 = extract<63:56>(v2830)
  t228 = extract<55:48>(v2830)
  t229 = extract<47:40>(v2830)
  t230 = extract<39:32>(v2830)
  t231 = extract<31:24>(v2829)
  t232 = extract<23:16>(v2829)
  t233 = extract<15:8>(v2829)
  t234 = extract<63:56>(v3033)
  t235 = extract<55:48>(v3033)
  t236 = extract<47:40>(v3033)
  t237 = extract<39:32>(v3033)
  t238 = extract<31:24>(v3033)
  t239 = extract<23:16>(v3033)
  t240 = extract<15:8>(v3033)
  t241 = extract<63:56>(v3046)
  t242 = extract<55:48>(v3046)
  t243 = extract<47:40>(v3046)
  t244 = extract<39:32>(v3046)
  t245 = extract<31:24>(v3046)
  t246 = extract<23:16>(v3046)
  t247 = extract<15:8>(v3046)
  t248 = extract<63:56>(v3074)
  t249 = extract<55:48>(v3074)
  t250 = extract<47:40>(v3074)
  t251 = extract<39:32>(v3074)
  t252 = extract<31:24>(v3074)
  t253 = extract<23:16>(v3074)
  t254 = extract<15:8>(v3074)
  t255 = extract<63:56>(v3087)
  t256 = extract<55:48>(v3087)
  t257 = extract<47:40>(v3087)
  t258 = extract<39:32>(v3087)
  t259 = extract<31:24>(v3087)
  t260 = extract<23:16>(v3087)
  t261 = extract<15:8>(v3087)
  t262 = extract<63:56>(v3102)
  t263 = extract<55:48>(v3102)
  t264 = extract<47:40>(v3102)
  t265 = extract<39:32>(v3102)
  t266 = extract<31:24>(v3102)
  t267 = extract<23:16>(v3102)
  t268 = extract<15:8>(v3102)
  t269 = (v4177 - v4184)
  t270 = (extract<31:0>(v4203) & extract<31:0>(v4126))
  t271 = extract<63:56>(v4248)
  t272 = extract<55:48>(v4248)
  t273 = extract<47:40>(v4248)
  t274 = extract<39:32>(v4248)
  t275 = extract<31:24>(v4247)
  t276 = extract<23:16>(v4247)
  t277 = extract<15:8>(v4247)
  t278 = extract<63:56>(v5048)
  t279 = extract<55:48>(v5048)
  t280 = extract<47:40>(v5048)
  t281 = extract<39:32>(v5048)
  t282 = extract<31:24>(v5048)
  t283 = extract<23:16>(v5048)
  t284 = extract<15:8>(v5048)
  t285 = extract<63:56>(v5674)
  t286 = extract<55:48>(v5674)
  t287 = extract<47:40>(v5674)
  t288 = extract<39:32>(v5674)
  t289 = extract<31:24>(v5674)
  t290 = extract<23:16>(v5674)
  t291 = extract<15:8>(v5674)
  t292 = extract<63:56>(v6478)
  t293 = extract<55:48>(v6478)
  t294 = extract<47:40>(v6478)
  t295 = extract<39:32>(v6478)
  t296 = extract<31:24>(v6478)
  t297 = extract<23:16>(v6478)
  t298 = extract<15:8>(v6478)
  t299 = extract<63:56>(v5984)
  t300 = extract<55:48>(v5984)
  t301 = extract<47:40>(v5984)
  t302 = extract<39:32>(v5984)
  t303 = extract<31:24>(v5984)
  t304 = extract<23:16>(v5984)
  t305 = extract<15:8>(v5984)
  t306 = extract<63:56>(v6635)
  t307 = extract<55:48>(v6635)
  t308 = extract<47:40>(v6635)
  t309 = extract<39:32>(v6635)
  t310 = extract<31:24>(v6635)
  t311 = extract<23:16>(v6635)
  t312 = extract<15:8>(v6635)
  t313 = extract<63:56>(v6654)
  t314 = extract<55:48>(v6654)
  t315 = extract<47:40>(v6654)
  t316 = extract<39:32>(v6654)
  t317 = extract<31:24>(v6654)
  t318 = extract<23:16>(v6654)
  t319 = extract<15:8>(v6654)
  t320 = extract<63:56>(v7001)
  t321 = extract<55:48>(v7001)
  t322 = extract<47:40>(v7001)
  t323 = extract<39:32>(v7001)
  t324 = extract<31:24>(v7001)
  t325 = extract<23:16>(v7001)
  t326 = extract<15:8>(v7001)
  t327 = extract<63:56>(v7223)
  t328 = extract<55:48>(v7223)
  t329 = extract<47:40>(v7223)
  t330 = extract<39:32>(v7223)
  t331 = extract<31:24>(v7223)
  t332 = extract<23:16>(v7223)
  t333 = extract<15:8>(v7223)
  t334 = extract<63:56>(v7244)
  t335 = extract<55:48>(v7244)
  t336 = extract<47:40>(v7244)
  t337 = extract<39:32>(v7244)
  t338 = extract<31:24>(v7244)
  t339 = extract<23:16>(v7244)
  t340 = extract<15:8>(v7244)
  t341 = extract<63:56>(v7265)
  t342 = extract<55:48>(v7265)
  t343 = extract<47:40>(v7265)
  t344 = extract<39:32>(v7265)
  t345 = extract<31:24>(v7265)
  t346 = extract<23:16>(v7265)
  t347 = extract<15:8>(v7265)
  t348 = extract<63:56>(v7364)
  t349 = extract<55:48>(v7364)
  t350 = extract<47:40>(v7364)
  t351 = extract<39:32>(v7364)
  t352 = extract<31:24>(v7364)
  t353 = extract<23:16>(v7364)
  t354 = extract<15:8>(v7364)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141330db4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140633cfd: mov rbp, rsp
    rbp = v2791;

    // 0x140633d07: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140633d0f: mov r15d, dword ptr [r12 + 0x120]
    r15 = t1;

    // 0x140633d17: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v2752;

    // 0x140633d2c: shr r15d, 0x1f
    r15 = t2;

    // 0x140633d37: mov rcx, rdx
    rcx = v2837;

    // 0x140633d4e: imul r10, r15
    r10 = t3;

    // 0x140633d69: mov rbx, rdi
    rbx = v2893;

    // 0x140633d9a: or r11, rbx
    r11 = v2933;

    // 0x140633d9d: mov r13, rbx
    r13 = v2895;

    // 0x140633db1: sub r9, r10
    r9 = t4;

    // 0x140633db4: imul r9, r11
    r9 = v2984;

    // 0x140633dbb: add r8, r10
    r8 = t5;

    // 0x140633dbe: mov r10, qword ptr [r12]
    r10 = v2710;

    // 0x140633dc6: add r8, r9
    r8 = t6;

    // 0x140633dc9: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x140633dd2: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x140633ddb: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x140633de7: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140633def: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x140633dfb: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x140633e07: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x140633e0f: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x140633eb8: or r15, r9
    r15 = t7;

    // 0x140633ebb: imul rdx, r15
    rdx = t8;

    // 0x140633ec2: add rcx, rdx
    rcx = t9;

    // 0x140633ecc: sub r8, rcx
    r8 = v3306;

    // 0x140633ecf: add rbx, rcx
    rbx = v3212;

    // 0x140633ed6: add rbx, r8
    rbx = v3326;

    // 0x140633ee7: mov rax, r11
    rax = v3072;

    // 0x140633eff: mov rcx, rax
    rcx = v3381;

    // 0x140633f1c: mov rax, rsi
    rax = v3392;

    // 0x140633f2c: add rax, rcx
    rax = v3386;

    // 0x140633f67: mov rcx, rax
    rcx = v3420;

    // 0x140633f72: mov r11, rax
    r11 = v3420;

    // 0x140633fa9: mov r13, rax
    r13 = v3420;

    // 0x140634012: mov r15, qword ptr [rbp - 8]
    r15 = v2818;

    // 0x140634020: mov rbx, rcx
    rbx = v3779;

    // 0x140634041: mov rsi, r10
    rsi = v3100;

    // 0x140634044: xor rsi, rdx
    rsi = t10;

    // 0x140634047: imul rsi, rdx
    rsi = t11;

    // 0x14063404b: mov rcx, rsi
    rcx = v3847;

    // 0x14063404e: shr rcx, 0x3c
    rcx = t12;

    // 0x140634052: mov rax, rsi
    rax = v3847;

    // 0x140634055: shr rax, 0x20
    rax = t13;

    // 0x140634059: shr rax, cl
    rax = t14;

    // 0x14063405c: xor rax, rsi
    rax = t15;

    // 0x140634069: mov r9, r10
    r9 = v3100;

    // 0x14063406c: xor r9, r8
    r9 = t16;

    // 0x14063406f: imul r9, r8
    r9 = t17;

    // 0x140634073: mov rcx, r9
    rcx = v3894;

    // 0x140634076: shr rcx, 0x3c
    rcx = t18;

    // 0x14063407a: mov rsi, r9
    rsi = v3894;

    // 0x14063407d: shr rsi, 0x20
    rsi = t19;

    // 0x140634081: shr rsi, cl
    rsi = t20;

    // 0x140634084: imul rax, rdx
    rax = t21;

    // 0x140634088: xor rsi, r9
    rsi = t22;

    // 0x14063408b: imul rsi, r8
    rsi = t23;

    // 0x14063408f: xor rsi, rax
    rsi = t24;

    // 0x14063409c: mov r9, r10
    r9 = v3100;

    // 0x14063409f: xor r9, r8
    r9 = t25;

    // 0x1406340a2: imul r9, r8
    r9 = t26;

    // 0x1406340a6: mov rcx, r9
    rcx = v3956;

    // 0x1406340a9: shr rcx, 0x3c
    rcx = t27;

    // 0x1406340ad: mov r11, r9
    r11 = v3956;

    // 0x1406340b0: shr r11, 0x20
    r11 = t28;

    // 0x1406340b4: shr r11, cl
    r11 = t29;

    // 0x1406340c1: add rdx, rsi
    rdx = t30;

    // 0x1406340c4: xor r11, r9
    r11 = t31;

    // 0x1406340c7: imul r11, r8
    r11 = t32;

    // 0x1406340cb: xor r11, rax
    r11 = t33;

    // 0x1406340d8: xor rsi, r11
    rsi = t34;

    // 0x1406340e5: mov r9, r10
    r9 = v3100;

    // 0x1406340e8: xor r9, r8
    r9 = t35;

    // 0x1406340eb: imul r9, r8
    r9 = t36;

    // 0x1406340ef: mov rcx, r9
    rcx = v4033;

    // 0x1406340f2: shr rcx, 0x3c
    rcx = t37;

    // 0x1406340f6: mov r11, r9
    r11 = v4033;

    // 0x1406340f9: shr r11, 0x20
    r11 = t38;

    // 0x1406340fd: shr r11, cl
    r11 = t39;

    // 0x140634100: xor r11, r9
    r11 = t40;

    // 0x140634103: imul r11, r8
    r11 = t41;

    // 0x140634107: xor r11, rax
    r11 = t42;

    // 0x140634114: xor rcx, r11
    rcx = t43;

    // 0x14063411b: add r14, rbx
    r14 = v3813;

    // 0x140634127: or rcx, rsi
    rcx = t44;

    // 0x14063412a: sete bl
    rbx = t45;

    // 0x140634137: xor r10, rsi
    r10 = t46;

    // 0x14063413a: imul r10, rsi
    r10 = t47;

    // 0x14063413e: mov rcx, r10
    rcx = v4137;

    // 0x140634141: shr rcx, 0x3c
    rcx = t48;

    // 0x140634145: mov r8, r10
    r8 = v4137;

    // 0x140634148: shr r8, 0x20
    r8 = t49;

    // 0x14063414c: shr r8, cl
    r8 = t50;

    // 0x14063414f: xor r8, r10
    r8 = t51;

    // 0x140634152: imul r8, rsi
    r8 = t52;

    // 0x140634156: xor r8, rax
    r8 = t53;

    // 0x140634168: sete cl
    rcx = t54;

    // 0x14063416b: mov r10, rcx
    r10 = v4201;

    // 0x140634178: mov r9, qword ptr [rbp - 0x18]
    r9 = v3169;

    // 0x14063417c: mov r8, r9
    r8 = v4207;

    // 0x14063417f: xor r8, rax
    r8 = v4205;

    // 0x140634186: mov rcx, r8
    rcx = v4218;

    // 0x14063418d: mov rsi, r8
    rsi = v4218;

    // 0x140634197: and r10d, ebx
    r10 = t55;

    // 0x1406341b2: mov r8, r9
    r8 = v4207;

    // 0x1406341b5: mov r11, r9
    r11 = v4207;

    // 0x1406341b8: xor r8, rax
    r8 = v4277;

    // 0x1406341bf: mov rcx, r8
    rcx = v4290;

    // 0x1406341c6: mov r9, r8
    r9 = v4290;

    // 0x1406341d7: imul rdx, r10
    rdx = t56;

    // 0x1406341ee: mov r10, r13
    r10 = v4354;

    // 0x1406341f1: sub r10, rdx
    r10 = t57;

    // 0x1406341f8: mov rcx, r11
    rcx = v4281;

    // 0x140634227: mov r14, r11
    r14 = v4281;

    // 0x14063422a: xor r14, r9
    r14 = v4417;

    // 0x140634231: mov rcx, r14
    rcx = v4428;

    // 0x140634238: mov r8, r14
    r8 = v4428;

    // 0x140634256: mov r14, r11
    r14 = v4281;

    // 0x140634259: xor r14, r9
    r14 = v4475;

    // 0x140634260: mov rcx, r14
    rcx = v4486;

    // 0x140634267: mov r12, r14
    r12 = v4486;

    // 0x1406342b0: mov r14, rcx
    r14 = v4596;

    // 0x1406342ba: add r10, rdx
    r10 = v4330;

    // 0x1406342c7: mov r8, qword ptr [rbp - 0x38]
    r8 = v3074;

    // 0x1406342cb: mov rdx, r8
    rdx = v4626;

    // 0x1406342ce: xor rdx, rax
    rdx = t58;

    // 0x1406342d1: imul rdx, rax
    rdx = t59;

    // 0x1406342d5: mov rcx, rdx
    rcx = v4637;

    // 0x1406342d8: shr rcx, 0x3c
    rcx = t60;

    // 0x1406342dc: mov rsi, rdx
    rsi = v4637;

    // 0x1406342df: shr rsi, 0x20
    rsi = t61;

    // 0x1406342e3: shr rsi, cl
    rsi = t62;

    // 0x1406342ea: xor rsi, rdx
    rsi = t63;

    // 0x1406342ed: imul rsi, rax
    rsi = t64;

    // 0x1406342fb: mov rdx, r8
    rdx = v4626;

    // 0x1406342fe: mov r11, r8
    r11 = v4626;

    // 0x140634301: xor rdx, rax
    rdx = t65;

    // 0x140634304: imul rdx, rax
    rdx = t66;

    // 0x140634308: mov rcx, rdx
    rcx = v4697;

    // 0x14063430b: shr rcx, 0x3c
    rcx = t67;

    // 0x14063430f: mov r8, rdx
    r8 = v4697;

    // 0x140634312: shr r8, 0x20
    r8 = t68;

    // 0x140634316: shr r8, cl
    r8 = t69;

    // 0x140634319: xor r8, rdx
    r8 = t70;

    // 0x14063431c: imul r8, rax
    r8 = t71;

    // 0x140634320: xor r8, rsi
    r8 = t72;

    // 0x14063432d: xor rax, r8
    rax = t73;

    // 0x14063433a: mov r9, r11
    r9 = v4688;

    // 0x14063433d: xor r9, r8
    r9 = t74;

    // 0x140634340: imul r9, r8
    r9 = t75;

    // 0x140634344: mov rcx, r9
    rcx = v4764;

    // 0x140634347: shr rcx, 0x3c
    rcx = t76;

    // 0x14063434b: mov rdx, r9
    rdx = v4764;

    // 0x14063434e: shr rdx, 0x20
    rdx = t77;

    // 0x140634352: shr rdx, cl
    rdx = t78;

    // 0x140634355: xor rdx, r9
    rdx = t79;

    // 0x140634358: imul rdx, r8
    rdx = t80;

    // 0x14063435c: xor rdx, rsi
    rdx = t81;

    // 0x140634369: mov r9, r11
    r9 = v4688;

    // 0x14063436c: mov r12, r11
    r12 = v4688;

    // 0x14063436f: xor r9, r8
    r9 = t82;

    // 0x140634372: imul r9, r8
    r9 = t83;

    // 0x140634376: mov rcx, r9
    rcx = v4824;

    // 0x140634379: shr rcx, 0x3c
    rcx = t84;

    // 0x14063437d: mov rbx, r9
    rbx = v4824;

    // 0x140634380: shr rbx, 0x20
    rbx = t85;

    // 0x140634384: shr rbx, cl
    rbx = t86;

    // 0x140634391: xor rcx, rdx
    rcx = t87;

    // 0x140634394: or rcx, rax
    rcx = t88;

    // 0x140634397: xor rbx, r9
    rbx = t89;

    // 0x14063439a: imul rbx, r8
    rbx = t90;

    // 0x14063439e: xor rbx, rsi
    rbx = t91;

    // 0x1406343ab: xor rax, rbx
    rax = t92;

    // 0x1406343b8: sub r11, r10
    r11 = t93;

    // 0x1406343c7: lea rdi, [r10 + r11]
    rdi = v4616;

    // 0x1406343cb: sub r13, rdi
    r13 = t94;

    // 0x1406343d2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2895;

    // 0x1406343d9: add rdi, r13
    rdi = v4923;

    // 0x1406343e6: sub r9, rdi
    r9 = t95;

    // 0x1406343fa: or rax, rcx
    rax = t96;

    // 0x1406343fd: sete r15b
    r15 = t97;

    // 0x14063440b: mov rdx, r12
    rdx = v4815;

    // 0x14063440e: xor rdx, rax
    rdx = t98;

    // 0x140634411: imul rdx, rax
    rdx = t99;

    // 0x140634415: mov rcx, rdx
    rcx = v5008;

    // 0x140634418: shr rcx, 0x3c
    rcx = t100;

    // 0x14063441c: mov r8, rdx
    r8 = v5008;

    // 0x14063441f: shr r8, 0x20
    r8 = t101;

    // 0x140634423: shr r8, cl
    r8 = t102;

    // 0x140634426: xor r8, rdx
    r8 = t103;

    // 0x140634429: imul r8, rax
    r8 = t104;

    // 0x14063442d: xor r8, rsi
    r8 = t105;

    // 0x140634437: mov rdx, r8
    rdx = v5048;

    // 0x14063443a: sub rdx, r10
    rdx = t106;

    // 0x14063443d: sub rdx, r11
    rdx = v5068;

    // 0x140634440: sub rdx, r13
    rdx = v5076;

    // 0x140634443: sub rdx, r9
    rdx = v5084;

    // 0x140634450: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3115;

    // 0x140634454: mov r14, rsi
    r14 = v5102;

    // 0x14063445e: mov rcx, r14
    rcx = v5113;

    // 0x140634465: mov rax, r14
    rax = v5113;

    // 0x140634479: add r8, rdx
    r8 = t107;

    // 0x14063448d: mov r14, rsi
    r14 = v5102;

    // 0x140634497: mov rcx, r14
    rcx = v5174;

    // 0x14063449e: mov rdx, r14
    rdx = v5174;

    // 0x1406344bc: mov r14, rsi
    r14 = v5102;

    // 0x1406344c6: mov rcx, r14
    rcx = v5232;

    // 0x1406344cd: mov r12, r14
    r12 = v5232;

    // 0x1406344d4: shr r12, cl
    r12 = v5247;

    // 0x140634508: mov r14, rsi
    r14 = v5102;

    // 0x140634512: mov rcx, r14
    rcx = v5315;

    // 0x140634519: mov r12, r14
    r12 = v5315;

    // 0x14063453a: mov r12, qword ptr [rbp - 0x10]
    r12 = v2895;

    // 0x14063458b: mov r14, qword ptr [rbp - 8]
    r14 = v2818;

    // 0x1406345a7: add rdi, r9
    rdi = v4946;

    // 0x1406345aa: add rdi, r8
    rdi = v5576;

    // 0x1406345b7: sub rdx, rdi
    rdx = t108;

    // 0x1406345ba: add r10, qword ptr [rbp - 0x50]
    r10 = t109;

    // 0x1406345be: add r10, r11
    r10 = v5602;

    // 0x1406345c1: add r10, r13
    r10 = v5610;

    // 0x1406345c4: add r10, r9
    r10 = v5618;

    // 0x1406345c7: add r10, r8
    r10 = v5626;

    // 0x1406345d4: add rsi, r10
    rsi = t110;

    // 0x1406345e3: mov r9, rax
    r9 = v5661;

    // 0x1406345e6: add rsi, rdx
    rsi = v5644;

    // 0x140634614: xor rax, qword ptr [rbp - 0x70]
    rax = t111;

    // 0x14063461c: sub rax, rcx
    rax = t112;

    // 0x140634629: add rax, rdx
    rax = t113;

    // 0x14063462c: mov rsi, rax
    rsi = v5746;

    // 0x140634634: mov r8, qword ptr [rbp - 0x60]
    r8 = v3033;

    // 0x140634638: sub r8, rcx
    r8 = t114;

    // 0x14063463b: sub r8, rsi
    r8 = v5762;

    // 0x14063463e: add r8, rdx
    r8 = t115;

    // 0x140634641: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4596;

    // 0x14063464c: sub rax, rsi
    rax = v5746;

    // 0x14063464f: sub rax, rdx
    rax = v5792;

    // 0x140634657: mov rbx, r15
    rbx = v5373;

    // 0x14063465a: or rbx, qword ptr [rbp - 0x90]
    rbx = v4964;

    // 0x140634661: mov rdi, rbx
    rdi = v5814;

    // 0x140634664: or rdi, r9
    rdi = v5672;

    // 0x14063466b: sub r8, rdx
    r8 = v5778;

    // 0x14063466e: sub r8, rax
    r8 = v5841;

    // 0x140634675: add rsi, rcx
    rsi = v5728;

    // 0x140634678: add rsi, rdx
    rsi = v5861;

    // 0x14063467b: add rsi, rax
    rsi = v5869;

    // 0x14063468b: add rax, r8
    rax = v5887;

    // 0x140634692: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3169;

    // 0x14063469f: mov rsi, rcx
    rsi = v5914;

    // 0x1406346c7: mov rax, qword ptr [rbp - 0x30]
    rax = v3046;

    // 0x1406346cb: sub r10, rax
    r10 = t116;

    // 0x1406346d2: add r10, rax
    r10 = v5970;

    // 0x1406346eb: mov rcx, rdx
    rcx = v6027;

    // 0x1406346f2: or r15, rcx
    r15 = v6037;

    // 0x140634737: mov r15, rdi
    r15 = v6140;

    // 0x14063473e: or rax, r15
    rax = v6159;

    // 0x140634772: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3338;

    // 0x140634779: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4093;

    // 0x140634792: btr rax, 0x3f
    rax = v6166;

    // 0x140634797: or rax, rcx
    rax = v6276;

    // 0x1406347a8: mov rdx, rax
    rdx = v6286;

    // 0x1406347ab: mov rax, qword ptr [rbp - 0xd8]
    rax = v3779;

    // 0x1406347b5: mov r9, qword ptr [rbp - 0x28]
    r9 = v4336;

    // 0x1406347bd: add rdx, rax
    rdx = v6301;

    // 0x1406347c3: mov r13, qword ptr [rbp - 0x88]
    r13 = v4596;

    // 0x1406347ce: mov r11, qword ptr [rbp - 0x80]
    r11 = v4910;

    // 0x1406347d2: or rbx, r11
    rbx = v6339;

    // 0x1406347d5: mov rax, qword ptr [rbp - 0xf0]
    rax = v3072;

    // 0x1406347df: sub rax, rcx
    rax = v6350;

    // 0x1406347e6: mov rsi, rax
    rsi = v6366;

    // 0x1406347f3: mov r12, qword ptr [rbp - 0x48]
    r12 = v3115;

    // 0x1406347fe: add rdx, rcx
    rdx = v6317;

    // 0x140634801: sub rax, rcx
    rax = v6380;

    // 0x140634804: add rdx, rsi
    rdx = v6388;

    // 0x140634807: sub rax, rsi
    rax = v6396;

    // 0x14063480f: add rax, rdx
    rax = v6404;

    // 0x140634812: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2933;

    // 0x140634819: or rcx, r11
    rcx = v6432;

    // 0x140634823: mov r8, rcx
    r8 = v6441;

    // 0x140634834: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3074;

    // 0x140634838: imul rdx, rbx
    rdx = t117;

    // 0x14063483e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4555;

    // 0x14063484c: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2673;

    // 0x140634853: mov r15, qword ptr [rbp - 0x20]
    r15 = v5674;

    // 0x14063485a: mov r15, qword ptr [rbp - 0x60]
    r15 = v5895;

    // 0x140634871: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4404;

    // 0x14063487a: or rdi, r8
    rdi = v6448;

    // 0x14063487d: mov rax, rbx
    rax = v6454;

    // 0x140634880: imul rdi, rbx
    rdi = v6454;

    // 0x14063488e: mov r10, rdi
    r10 = v6546;

    // 0x140634891: mov r8, rdi
    r8 = v6546;

    // 0x140634894: imul r10, rsi
    r10 = t118;

    // 0x140634898: add r10, rdx
    r10 = t119;

    // 0x14063489b: mov r15, r10
    r15 = v6560;

    // 0x1406348a2: imul rdx, rbx
    rdx = t120;

    // 0x1406348b0: mov rbx, qword ptr [rbp - 8]
    rbx = v2818;

    // 0x1406348b7: add rdi, rdx
    rdi = t121;

    // 0x1406348ba: imul r8, rcx
    r8 = t122;

    // 0x1406348c8: add rcx, rdi
    rcx = t123;

    // 0x1406348cb: imul rax, rsi
    rax = t124;

    // 0x1406348cf: add rcx, r8
    rcx = t125;

    // 0x1406348d2: add rax, r8
    rax = t126;

    // 0x1406348d5: mov r10, qword ptr [rbp - 0x90]
    r10 = v4964;

    // 0x1406348e0: add r15, rcx
    r15 = v6568;

    // 0x1406348e7: sub rax, rcx
    rax = v6621;

    // 0x1406348f8: mov rax, qword ptr [rbp - 0x50]
    rax = v3012;

    // 0x1406348ff: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2895;

    // 0x140634918: mov rdi, rsi
    rdi = v6687;

    // 0x14063491d: mov rsi, r12
    rsi = v6374;

    // 0x140634922: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5373;

    // 0x14063492f: mov r12, rsi
    r12 = v6749;

    // 0x14063493a: mov rdx, rbx
    rdx = v6578;

    // 0x140634950: mov r14, qword ptr [rbp - 0x58]
    r14 = v3128;

    // 0x14063495b: mov rsi, r8
    rsi = v6743;

    // 0x140634965: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3059;

    // 0x140634983: imul rcx, qword ptr [rbp - 0x98]
    rcx = t127;

    // 0x140634995: lea rax, [rcx + r15]
    rax = t128;

    // 0x1406349a1: sub rcx, rax
    rcx = v6871;

    // 0x1406349ae: add rax, rcx
    rax = t129;

    // 0x1406349b9: sub rcx, rax
    rcx = v6894;

    // 0x1406349bc: add r15, rcx
    r15 = t130;

    // 0x1406349c3: sub rcx, r15
    rcx = v6927;

    // 0x1406349d0: add r9, rcx
    r9 = t131;

    // 0x1406349d7: sub rcx, r9
    rcx = v6947;

    // 0x1406349e4: add r11, rcx
    r11 = t132;

    // 0x1406349eb: sub rcx, r11
    rcx = v6969;

    // 0x1406349f8: add rax, rcx
    rax = t133;

    // 0x1406349ff: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3046;

    // 0x140634a03: sub rdi, qword ptr [rbp - 0x70]
    rdi = t134;

    // 0x140634a07: mov rax, qword ptr [rbp - 0x78]
    rax = v5672;

    // 0x140634a19: mov r13, qword ptr [rbp - 0x68]
    r13 = v3154;

    // 0x140634a21: sub rcx, qword ptr [rbp - 0xa8]
    rcx = t135;

    // 0x140634a44: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3141;

    // 0x140634a79: mov rdx, rsi
    rdx = v6828;

    // 0x140634a92: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7001;

    // 0x140634a9a: mov r13, rax
    r13 = v7030;

    // 0x140634a9d: or r13, rdx
    r13 = v7160;

    // 0x140634aa5: add r13, qword ptr [rbp - 0x18]
    r13 = v6635;

    // 0x140634aa9: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x140634ab7: add rdi, qword ptr [rbp - 0x70]
    rdi = v3087;

    // 0x140634abb: mov r13, rax
    r13 = v7231;

    // 0x140634ac5: add rcx, qword ptr [rbp - 0xa8]
    rcx = v3102;

    // 0x140634af2: mov rax, qword ptr [rbp - 0x68]
    rax = v7162;

    // 0x140634b11: add rax, qword ptr [rbp - 0xe0]
    rax = t136;

    // 0x140634b1f: mov r12, r13
    r12 = v7252;

    // 0x140634b2c: imul rax, qword ptr [rbp - 0x98]
    rax = t137;

    // 0x140634b34: add rax, qword ptr [rbp - 0x40]
    rax = t138;

    // 0x140634b38: add rax, qword ptr [rbp - 0x10]
    rax = v7391;

    // 0x140634b3c: add rax, qword ptr [rbp - 8]
    rax = v7399;

    // 0x140634b40: add rax, r15
    rax = v7407;

    // 0x140634b43: add rax, r9
    rax = v7415;

    // 0x140634b46: add rax, r11
    rax = v7423;

    // 0x140634b49: add rax, rsi
    rax = v7431;

    // 0x140634b4c: add rax, qword ptr [rbp - 0x20]
    rax = t139;

    // 0x140634b5a: add rcx, rax
    rcx = t140;

    // 0x140634b64: pop rbp
    rbp = v2057;

    // 0x140460190: mov rsp, r12
    rsp = v7383;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6491;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5984;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6424;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7223;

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
    rbx = v7244;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7265;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404601a0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t141;
    *(uint8_t*)0x7fff001fee4e = t142;
    *(uint8_t*)0x7fff001fee4d = t143;
    *(uint8_t*)0x7fff001fee4c = t144;
    *(uint8_t*)0x7fff001fee4b = t145;
    *(uint8_t*)0x7fff001fee4a = t146;
    *(uint8_t*)0x7fff001fee49 = t147;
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
    *(uint8_t*)0x7fff001fee77 = t148;
    *(uint8_t*)0x7fff001fee76 = t149;
    *(uint8_t*)0x7fff001fee75 = t150;
    *(uint8_t*)0x7fff001fee74 = t151;
    *(uint8_t*)0x7fff001fee73 = t152;
    *(uint8_t*)0x7fff001fee72 = t153;
    *(uint8_t*)0x7fff001fee71 = t154;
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
    *(uint8_t*)0x7fff001fee97 = t155;
    *(uint8_t*)0x7fff001fee96 = t156;
    *(uint8_t*)0x7fff001fee95 = t157;
    *(uint8_t*)0x7fff001fee94 = t158;
    *(uint8_t*)0x7fff001fee93 = t159;
    *(uint8_t*)0x7fff001fee92 = t160;
    *(uint8_t*)0x7fff001fee91 = t161;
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
    *(uint8_t*)0x7fff001feecf = t162;
    *(uint8_t*)0x7fff001feece = t163;
    *(uint8_t*)0x7fff001feecd = t164;
    *(uint8_t*)0x7fff001feecc = t165;
    *(uint8_t*)0x7fff001feecb = t166;
    *(uint8_t*)0x7fff001feeca = t167;
    *(uint8_t*)0x7fff001feec9 = t168;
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
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t169;
    *(uint8_t*)0x7fff001fee26 = t170;
    *(uint8_t*)0x7fff001fee25 = t171;
    *(uint8_t*)0x7fff001fee24 = t172;
    *(uint8_t*)0x7fff001fee23 = t173;
    *(uint8_t*)0x7fff001fee22 = t174;
    *(uint8_t*)0x7fff001fee21 = t175;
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
    *(uint8_t*)0x7fff001fef2f = t176;
    *(uint8_t*)0x7fff001fef2e = t177;
    *(uint8_t*)0x7fff001fef2d = t178;
    *(uint8_t*)0x7fff001fef2c = t179;
    *(uint8_t*)0x7fff001fef2b = t180;
    *(uint8_t*)0x7fff001fef2a = t181;
    *(uint8_t*)0x7fff001fef29 = t182;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t183;
    *(uint8_t*)0x7fff001fef3e = t184;
    *(uint8_t*)0x7fff001fef3d = t185;
    *(uint8_t*)0x7fff001fef3c = t186;
    *(uint8_t*)0x7fff001fef3b = t187;
    *(uint8_t*)0x7fff001fef3a = t188;
    *(uint8_t*)0x7fff001fef39 = t189;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t190;
    *(uint8_t*)0x7fff001fef46 = t191;
    *(uint8_t*)0x7fff001fef45 = t192;
    *(uint8_t*)0x7fff001fef44 = t193;
    *(uint8_t*)0x7fff001fef43 = t194;
    *(uint8_t*)0x7fff001fef42 = t195;
    *(uint8_t*)0x7fff001fef41 = t196;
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
    *(uint8_t*)0x7fff001fef67 = t197;
    *(uint8_t*)0x7fff001fef66 = t198;
    *(uint8_t*)0x7fff001fef65 = t199;
    *(uint8_t*)0x7fff001fef64 = t200;
    *(uint8_t*)0x7fff001fef63 = t201;
    *(uint8_t*)0x7fff001fef62 = t202;
    *(uint8_t*)0x7fff001fef61 = t203;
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
    *(uint8_t*)0x7fff001fef97 = t204;
    *(uint8_t*)0x7fff001fef96 = t205;
    *(uint8_t*)0x7fff001fef95 = t206;
    *(uint8_t*)0x7fff001fef94 = t207;
    *(uint8_t*)0x7fff001fef93 = t208;
    *(uint8_t*)0x7fff001fef92 = t209;
    *(uint8_t*)0x7fff001fef91 = t210;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t211;
    *(uint8_t*)0x7fff001fef9e = t212;
    *(uint8_t*)0x7fff001fef9d = t213;
    *(uint8_t*)0x7fff001fef9c = t214;
    *(uint8_t*)0x7fff001fef9b = t215;
    *(uint8_t*)0x7fff001fef9a = t216;
    *(uint8_t*)0x7fff001fef99 = t217;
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
    *(uint8_t*)0x7fff001fefb7 = t218;
    *(uint8_t*)0x7fff001fefb6 = t219;
    *(uint8_t*)0x7fff001fefb5 = t220;
    *(uint8_t*)0x7fff001fefb4 = t221;
    *(uint8_t*)0x7fff001fefb3 = t222;
    *(uint8_t*)0x7fff001fefb2 = t223;
    *(uint8_t*)0x7fff001fefb1 = t224;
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

    // 0x14049255e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141330dc5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141330dd0: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0xe574d8a5694ea49b11bcd4a524e5ead2;

    // 0x141330de6: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x140633cfc: push rbp
    *(uint8_t*)0x7fff001fee37 = t197;
    *(uint8_t*)0x7fff001fee36 = t198;
    *(uint8_t*)0x7fff001fee35 = t199;
    *(uint8_t*)0x7fff001fee34 = t200;
    *(uint8_t*)0x7fff001fee33 = t201;
    *(uint8_t*)0x7fff001fee32 = t202;
    *(uint8_t*)0x7fff001fee31 = t203;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140633d0f: mov r15d, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t225;

    // 0x140633d2c: shr r15d, 0x1f
    *(bytes<0>*)<sym> = t226;

    // 0x140633d52: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t227;
    *(uint8_t*)0x7fff001fee16 = t228;
    *(uint8_t*)0x7fff001fee15 = t229;
    *(uint8_t*)0x7fff001fee14 = t230;
    *(uint8_t*)0x7fff001fee13 = t231;
    *(uint8_t*)0x7fff001fee12 = t232;
    *(uint8_t*)0x7fff001fee11 = t233;
    *(uint64_t*)0x7fff001fee10 = v2830;

    // 0x140633d62: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xb09f5c3eac245f3e;

    // 0x140633d78: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xd2a914d85b3588ba;

    // 0x140633d8c: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xd2a914d85b3588b9;

    // 0x140633d93: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2933;

    // 0x140633da0: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2895;

    // 0x140633dc2: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0xe5;
    *(uint8_t*)0x7fff001fede6 = 0x7;
    *(uint8_t*)0x7fff001fede5 = 0xbf;
    *(uint8_t*)0x7fff001fede4 = 0x71;
    *(uint8_t*)0x7fff001fede3 = 0xc3;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0xf3;
    *(uint64_t*)0x7fff001fede0 = v3012;

    // 0x140633dce: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t234;
    *(uint8_t*)0x7fff001fedd6 = t235;
    *(uint8_t*)0x7fff001fedd5 = t236;
    *(uint8_t*)0x7fff001fedd4 = t237;
    *(uint8_t*)0x7fff001fedd3 = t238;
    *(uint8_t*)0x7fff001fedd2 = t239;
    *(uint8_t*)0x7fff001fedd1 = t240;
    *(uint64_t*)0x7fff001fedd0 = v3033;

    // 0x140633dd7: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t241;
    *(uint8_t*)0x7fff001fee06 = t242;
    *(uint8_t*)0x7fff001fee05 = t243;
    *(uint8_t*)0x7fff001fee04 = t244;
    *(uint8_t*)0x7fff001fee03 = t245;
    *(uint8_t*)0x7fff001fee02 = t246;
    *(uint8_t*)0x7fff001fee01 = t247;
    *(uint64_t*)0x7fff001fee00 = v3046;

    // 0x140633de3: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v3059;

    // 0x140633df7: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t248;
    *(uint8_t*)0x7fff001fedfe = t249;
    *(uint8_t*)0x7fff001fedfd = t250;
    *(uint8_t*)0x7fff001fedfc = t251;
    *(uint8_t*)0x7fff001fedfb = t252;
    *(uint8_t*)0x7fff001fedfa = t253;
    *(uint8_t*)0x7fff001fedf9 = t254;
    *(uint64_t*)0x7fff001fedf8 = v3074;

    // 0x140633e03: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t255;
    *(uint8_t*)0x7fff001fedc6 = t256;
    *(uint8_t*)0x7fff001fedc5 = t257;
    *(uint8_t*)0x7fff001fedc4 = t258;
    *(uint8_t*)0x7fff001fedc3 = t259;
    *(uint8_t*)0x7fff001fedc2 = t260;
    *(uint8_t*)0x7fff001fedc1 = t261;
    *(uint64_t*)0x7fff001fedc0 = v3087;

    // 0x140633e17: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t262;
    *(uint8_t*)0x7fff001fed8e = t263;
    *(uint8_t*)0x7fff001fed8d = t264;
    *(uint8_t*)0x7fff001fed8c = t265;
    *(uint8_t*)0x7fff001fed8b = t266;
    *(uint8_t*)0x7fff001fed8a = t267;
    *(uint8_t*)0x7fff001fed89 = t268;
    *(uint64_t*)0x7fff001fed88 = v3102;

    // 0x140633e26: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3115;

    // 0x140633e32: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3128;

    // 0x140633e3e: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x69;
    *(uint8_t*)0x7fff001fed2a = 0x4e;
    *(uint8_t*)0x7fff001fed29 = 0xa4;
    *(uint64_t*)0x7fff001fed28 = v3141;

    // 0x140633e4d: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3154;

    // 0x140633e5f: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3169;

    // 0x140633e6d: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v2818;

    // 0x140633eb1: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3261;

    // 0x140633ed9: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x98;
    *(uint8_t*)0x7fff001fed4e = 0x46;
    *(uint8_t*)0x7fff001fed4d = 0x53;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x5c;
    *(uint8_t*)0x7fff001fed4a = 0xe2;
    *(uint8_t*)0x7fff001fed49 = 0xe7;
    *(uint64_t*)0x7fff001fed48 = v3338;

    // 0x140633ee0: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3072;

    // 0x140633f46: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x140633f83: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140633f8a: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x3630be7;

    // 0x140633fc3: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140633fd2: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140633fe3: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x118626c;

    // 0x140634023: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xb9;
    *(uint8_t*)0x7fff001fed5e = 0x14;
    *(uint8_t*)0x7fff001fed5d = 0x61;
    *(uint8_t*)0x7fff001fed5c = 0x89;
    *(uint8_t*)0x7fff001fed5b = 0xb3;
    *(uint8_t*)0x7fff001fed5a = 0x63;
    *(uint8_t*)0x7fff001fed59 = 0xb;
    *(uint64_t*)0x7fff001fed58 = v3779;

    // 0x14063411e: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0xb9;
    *(uint8_t*)0x7fff001fed66 = 0x14;
    *(uint8_t*)0x7fff001fed65 = 0x61;
    *(uint8_t*)0x7fff001fed64 = 0x89;
    *(uint8_t*)0x7fff001fed63 = 0xb3;
    *(uint8_t*)0x7fff001fed62 = 0x63;
    *(uint8_t*)0x7fff001fed61 = 0xb;
    *(uint64_t*)0x7fff001fed60 = v4093;

    // 0x140634165: cmp r8, rax
    *(bytes<0>*)<sym> = t269;

    // 0x140634197: and r10d, ebx
    *(bytes<0>*)<sym> = t270;

    // 0x14063419a: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t271;
    *(uint8_t*)0x7fff001fed9e = t272;
    *(uint8_t*)0x7fff001fed9d = t273;
    *(uint8_t*)0x7fff001fed9c = t274;
    *(uint8_t*)0x7fff001fed9b = t275;
    *(uint8_t*)0x7fff001fed9a = t276;
    *(uint8_t*)0x7fff001fed99 = t277;
    *(uint64_t*)0x7fff001fed98 = v4248;

    // 0x1406341e0: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4336;

    // 0x140634216: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4404;

    // 0x14063427e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xb7;
    *(uint8_t*)0x7fff001fed76 = 0xe3;
    *(uint8_t*)0x7fff001fed75 = 0xef;
    *(uint8_t*)0x7fff001fed74 = 0x3d;
    *(uint8_t*)0x7fff001fed73 = 0x9e;
    *(uint8_t*)0x7fff001fed72 = 0xa8;
    *(uint8_t*)0x7fff001fed71 = 0xa7;
    *(uint64_t*)0x7fff001fed70 = v4517;

    // 0x14063429c: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x4b;
    *(uint8_t*)0x7fff001fed7e = 0x9b;
    *(uint8_t*)0x7fff001fed7d = 0xe8;
    *(uint8_t*)0x7fff001fed7c = 0x3b;
    *(uint8_t*)0x7fff001fed7b = 0xe;
    *(uint8_t*)0x7fff001fed7a = 0xa2;
    *(uint8_t*)0x7fff001fed79 = 0x5e;
    *(uint64_t*)0x7fff001fed78 = v4555;

    // 0x1406342b3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4596;

    // 0x1406343c3: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4910;

    // 0x1406343ec: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4964;

    // 0x140634430: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t278;
    *(uint8_t*)0x7fff001fed56 = t279;
    *(uint8_t*)0x7fff001fed55 = t280;
    *(uint8_t*)0x7fff001fed54 = t281;
    *(uint8_t*)0x7fff001fed53 = t282;
    *(uint8_t*)0x7fff001fed52 = t283;
    *(uint8_t*)0x7fff001fed51 = t284;
    *(uint64_t*)0x7fff001fed50 = v5048;

    // 0x140634545: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5373;

    // 0x14063456b: cmp ecx, 1
    *(bytes<0>*)<sym> = 0x2152d;

    // 0x140634572: cmp ebx, 8
    *(bytes<0>*)<sym> = 0x2152e;

    // 0x1406345e9: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t285;
    *(uint8_t*)0x7fff001fee16 = t286;
    *(uint8_t*)0x7fff001fee15 = t287;
    *(uint8_t*)0x7fff001fee14 = t288;
    *(uint8_t*)0x7fff001fee13 = t289;
    *(uint8_t*)0x7fff001fee12 = t290;
    *(uint8_t*)0x7fff001fee11 = t291;
    *(uint64_t*)0x7fff001fee10 = v5674;

    // 0x140634667: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5672;

    // 0x14063468e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x32;
    *(uint8_t*)0x7fff001fedd1 = 0xdf;
    *(uint64_t*)0x7fff001fedd0 = v5895;

    // 0x1406346d7: test edx, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1406346df: cmp r15d, edx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140634709: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140634747: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x140634759: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140634761: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140634780: mov qword ptr [rdi + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0xb9;
    *(uint8_t*)0x7fff001ff00e = 0x14;
    *(uint8_t*)0x7fff001ff00d = 0x61;
    *(uint8_t*)0x7fff001ff00c = 0x89;
    *(uint8_t*)0x7fff001ff00b = 0xb3;
    *(uint8_t*)0x7fff001ff00a = 0x63;
    *(uint8_t*)0x7fff001ff009 = 0xb;
    *(uint64_t*)0x7fff001ff008 = v6247;

    // 0x140634857: mov qword ptr [rdi], r15
    *(uint8_t*)0x7fff001fee47 = t292;
    *(uint8_t*)0x7fff001fee46 = t293;
    *(uint8_t*)0x7fff001fee45 = t294;
    *(uint8_t*)0x7fff001fee44 = t295;
    *(uint8_t*)0x7fff001fee43 = t296;
    *(uint8_t*)0x7fff001fee42 = t297;
    *(uint8_t*)0x7fff001fee41 = t298;
    *(uint64_t*)0x7fff001fee40 = v6478;

    // 0x14063485e: mov qword ptr [rdi + 8], r15
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x32;
    *(uint8_t*)0x7fff001fee49 = 0xdf;
    *(uint64_t*)0x7fff001fee48 = v6491;

    // 0x140634862: mov qword ptr [rdi + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t299;
    *(uint8_t*)0x7fff001fee76 = t300;
    *(uint8_t*)0x7fff001fee75 = t301;
    *(uint8_t*)0x7fff001fee74 = t302;
    *(uint8_t*)0x7fff001fee73 = t303;
    *(uint8_t*)0x7fff001fee72 = t304;
    *(uint8_t*)0x7fff001fee71 = t305;
    *(uint64_t*)0x7fff001fee70 = v5984;

    // 0x140634866: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xb9;
    *(uint8_t*)0x7fff001fef36 = 0x14;
    *(uint8_t*)0x7fff001fef35 = 0x61;
    *(uint8_t*)0x7fff001fef34 = 0x89;
    *(uint8_t*)0x7fff001fef33 = 0xb3;
    *(uint8_t*)0x7fff001fef32 = 0x63;
    *(uint8_t*)0x7fff001fef31 = 0xb;
    *(uint64_t*)0x7fff001fef30 = v6424;

    // 0x1406348e3: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t306;
    *(uint8_t*)0x7fff001fee1e = t307;
    *(uint8_t*)0x7fff001fee1d = t308;
    *(uint8_t*)0x7fff001fee1c = t309;
    *(uint8_t*)0x7fff001fee1b = t310;
    *(uint8_t*)0x7fff001fee1a = t311;
    *(uint8_t*)0x7fff001fee19 = t312;
    *(uint64_t*)0x7fff001fee18 = v6635;

    // 0x1406348ea: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t313;
    *(uint8_t*)0x7fff001fedfe = t314;
    *(uint8_t*)0x7fff001fedfd = t315;
    *(uint8_t*)0x7fff001fedfc = t316;
    *(uint8_t*)0x7fff001fedfb = t317;
    *(uint8_t*)0x7fff001fedfa = t318;
    *(uint8_t*)0x7fff001fedf9 = t319;
    *(uint64_t*)0x7fff001fedf8 = v6654;

    // 0x140634932: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x79;
    *(uint8_t*)0x7fff001fedea = 0x12;
    *(uint8_t*)0x7fff001fede9 = 0x44;
    *(uint64_t*)0x7fff001fede8 = v6749;

    // 0x140634961: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0xc6;
    *(uint8_t*)0x7fff001fedda = 0x89;
    *(uint8_t*)0x7fff001fedd9 = 0xa3;
    *(uint64_t*)0x7fff001fedd8 = v6830;

    // 0x14063499d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6879;

    // 0x1406349b5: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6912;

    // 0x1406349fb: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t320;
    *(uint8_t*)0x7fff001fee0e = t321;
    *(uint8_t*)0x7fff001fee0d = t322;
    *(uint8_t*)0x7fff001fee0c = t323;
    *(uint8_t*)0x7fff001fee0b = t324;
    *(uint8_t*)0x7fff001fee0a = t325;
    *(uint8_t*)0x7fff001fee09 = t326;
    *(uint64_t*)0x7fff001fee08 = v7001;

    // 0x140634a6b: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = 0x40;
    *(uint8_t*)0x7fff001fee02 = 0x40;
    *(uint8_t*)0x7fff001fee01 = 0xf;
    *(uint32_t*)0x7fff001fee00 = 0x40400ffc;

    // 0x140634a80: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7162;

    // 0x140634ab0: mov qword ptr [rax + 0x100], r13
    *(uint8_t*)0x7fff001fef47 = t327;
    *(uint8_t*)0x7fff001fef46 = t328;
    *(uint8_t*)0x7fff001fef45 = t329;
    *(uint8_t*)0x7fff001fef44 = t330;
    *(uint8_t*)0x7fff001fef43 = t331;
    *(uint8_t*)0x7fff001fef42 = t332;
    *(uint8_t*)0x7fff001fef41 = t333;
    *(uint64_t*)0x7fff001fef40 = v7223;

    // 0x140634abe: mov qword ptr [rax + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t334;
    *(uint8_t*)0x7fff001fef96 = t335;
    *(uint8_t*)0x7fff001fef95 = t336;
    *(uint8_t*)0x7fff001fef94 = t337;
    *(uint8_t*)0x7fff001fef93 = t338;
    *(uint8_t*)0x7fff001fef92 = t339;
    *(uint8_t*)0x7fff001fef91 = t340;
    *(uint64_t*)0x7fff001fef90 = v7244;

    // 0x140634acc: mov qword ptr [rax + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t341;
    *(uint8_t*)0x7fff001fefb6 = t342;
    *(uint8_t*)0x7fff001fefb5 = t343;
    *(uint8_t*)0x7fff001fefb4 = t344;
    *(uint8_t*)0x7fff001fefb3 = t345;
    *(uint8_t*)0x7fff001fefb2 = t346;
    *(uint8_t*)0x7fff001fefb1 = t347;
    *(uint64_t*)0x7fff001fefb0 = v7265;

    // 0x140634ad6: mov dword ptr [rax + 0x198], ebx
    *(uint8_t*)0x7fff001fefdb = 0x79;
    *(uint8_t*)0x7fff001fefda = 0x12;
    *(uint8_t*)0x7fff001fefd9 = 0x44;
    *(uint32_t*)0x7fff001fefd8 = 0x7912447f;

    // 0x140634ae0: mov dword ptr [rax + 0x19c], r10d
    *(uint8_t*)0x7fff001fefdf = 0xc6;
    *(uint8_t*)0x7fff001fefde = 0x89;
    *(uint8_t*)0x7fff001fefdd = 0xa3;
    *(uint8_t*)0x7fff001fefdc = 0x6c;
    *(uint32_t*)0x7fff001fefdc = 0xc689a36c;

    // 0x140634aeb: mov dword ptr [rax + 0x1a0], r14d
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x40;
    *(uint8_t*)0x7fff001fefe1 = 0xf;
    *(uint8_t*)0x7fff001fefe0 = 0xfc;
    *(uint32_t*)0x7fff001fefe0 = 0x40400ffc;

    // 0x140634afc: mov dword ptr [r13 + 0x1a4], r12d
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint32_t*)0x7fff001fefe4 = 0x1;

    // 0x140634b18: mov qword ptr [r13 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t348;
    *(uint8_t*)0x7fff001fefee = t349;
    *(uint8_t*)0x7fff001fefed = t350;
    *(uint8_t*)0x7fff001fefec = t351;
    *(uint8_t*)0x7fff001fefeb = t352;
    *(uint8_t*)0x7fff001fefea = t353;
    *(uint8_t*)0x7fff001fefe9 = t354;
    *(uint64_t*)0x7fff001fefe8 = v7364;

    // 0x140460193: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x1;
    *(uint64_t*)0x7fff001fee38 = 0x140460198;

    // 0x1404601a0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x1;
    *(uint64_t*)0x7fff001feff8 = 0x1404601a4;

    // 0xb9146189b363237b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = 0x2d;
```
