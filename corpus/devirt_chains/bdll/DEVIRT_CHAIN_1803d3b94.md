# Devirtualized pseudocode — chain bdll_1803d3b94

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d3b94` |
| seed | `0x1968f5118e03417f` |
| insns_emulated | `936` |
| expected_insns | `844` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 839 |
| raw mem_writes | 996 |
| stmts after lifting | 1835 |
| constant-only writes before fold | 1091 |
| constant-only writes after fold  | 1091 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 527 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xda5924888b08f8da
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2861 - v2898)
    t2 = (v2846 - v2898)
    t3 = (v4096 - v2898)
    t4 = (v4108 + v4098)
    t5 = (v4123 + v4115)
    t6 = (v4152 + v4098)
    t7 = (v2898 + v4180)
    t8 = (v4159 - v4180)
    t9 = (v4251 + v4203)
   t10 = (v4610 ^ v4606)
   t11 = (v4612 * v4606)
   t12 = (v4623 >> 0x3c)
   t13 = (v4632 >> 0x20)
   t14 = (v4634 >> (zext<64>(extract<7:0>(v4625)) & 0x3f))
   t15 = (v4641 ^ v4619)
   t16 = (v4657 ^ v4655)
   t17 = (v4659 * v4655)
   t18 = (v4670 >> 0x3c)
   t19 = (v4679 >> 0x20)
   t20 = (v4681 >> (zext<64>(extract<7:0>(v4672)) & 0x3f))
   t21 = (v4648 * v4606)
   t22 = (v4688 ^ v4666)
   t23 = (v4699 * v4655)
   t24 = (v4706 ^ v4695)
   t25 = (v4719 ^ v4717)
   t26 = (v4721 * v4717)
   t27 = (v4732 >> 0x3c)
   t28 = (v4741 >> 0x20)
   t29 = (v4743 >> (zext<64>(extract<7:0>(v4734)) & 0x3f))
   t30 = (v4757 ^ v4710)
   t31 = (v4750 ^ v4728)
   t32 = (v4766 * v4717)
   t33 = (v4773 ^ v4695)
   t34 = (v4784 ^ v4777)
   t35 = (v4786 | v4759)
   t36 = concat(0x0, ((v4840 == 1) ? 0x1 : 0x0))
   t37 = (v4846 ^ v4844)
   t38 = (v4848 * v4844)
   t39 = (v4859 >> 0x3c)
   t40 = (v4868 >> 0x20)
   t41 = (v4870 >> (zext<64>(extract<7:0>(v4861)) & 0x3f))
   t42 = concat(0x0, (((v4840 == 1) ? 0x1 : 0x0) & 0x1))
   t43 = (v4877 ^ v4855)
   t44 = (v4891 * v4844)
   t45 = (v4898 ^ v4695)
   t46 = concat(0x0, ((v4917 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4924)
   t48 = zext<?>(v4927)
   t49 = (v4608 ^ v4948)
   t50 = (v4950 * v4948)
   t51 = (v4961 >> 0x3c)
   t52 = (v4970 >> 0x20)
   t53 = (v4972 >> (zext<64>(extract<7:0>(v4963)) & 0x3f))
   t54 = (v4979 ^ v4957)
   t55 = (v4986 * v4948)
   t56 = (v4993 ^ v4695)
   t57 = (v5023 - v5015)
   t58 = (v5033 + v5025)
   t59 = (v5035 * v4935)
   t60 = (v5043 + v5015)
   t61 = (v5275 - v5087)
   t62 = (v5474 - v5087)
   t63 = (v5481 - v5298)
   t64 = (v5497 + v5489)
   t65 = (v5718 + v5087)
   t66 = (v5728 - v5720)
   t67 = (v5895 - v5087)
   t68 = (v5902 - v5298)
   t69 = (v5918 - v5738)
   t70 = (v5934 + v5926)
   t71 = (v5720 + v2792)
   t72 = (v5944 + v5738)
   t73 = (v5960 + v5952)
   t74 = (v5982 - v5984)
   t75 = concat(extract<63:8>(v5926), 0x6c)
   t76 = (v6021 * v5986)
   t77 = -(v5984)
   t78 = (v5984 + v6023)
   t79 = (v6027 - v6023)
   t80 = (v5986 - v6023)
   t81 = (v6035 + v6063)
   t82 = (v6051 - v6063)
   t83 = (v6043 - v6063)
   t84 = (v6099 + v6127)
   t85 = (v6123 - v6127)
   t86 = concat(extract<63:8>(v5087), 0x0)
   t87 = zext<?>(v6185)
   t88 = concat(extract<63:8>(v5087), 0x6c)
   t89 = concat(extract<63:8>(v6186), 0x6c)
   t90 = zext<?>(v6206)
   t91 = zext<?>(v6223)
   t92 = (v6231 - v6233)
   t93 = zext<?>(v6243)
   t94 = (v6251 * v6235)
   t95 = (v6258 + v6233)
   t96 = (v6293 * v6285)
   t97 = (v6301 - v6295)
   t98 = (v6295 + v6327)
   t99 = (v6285 - v6331)
  t100 = (v6349 - v6309)
  t101 = (v6309 + v6339)
  t102 = (v6351 - v6339)
  t103 = (v6385 + v6383)
  t104 = (v6395 + v6411)
  t105 = (v6423 - v6411)
  t106 = (v6456 - v6458)
  t107 = (v6014 * v6460)
  t108 = (v6472 - v6458)
  t109 = (v6458 + v6468)
  t110 = (v6474 - v6468)
  t111 = (v6460 - v6468)
  t112 = (v6482 + v6508)
  t113 = (v6498 - v6508)
  t114 = (v6490 - v6508)
  t115 = (v6544 + v6568)
  t116 = (v6580 - v6568)
  t117 = (v6748 - v6746)
  t118 = (v6758 + v6750)
  t119 = (v6760 * v6788)
  t120 = (v6780 + v6790)
  t121 = (v6851 * v6788)
  t122 = (v6841 - v6859)
  t123 = (v6871 + v6863)
  t124 = (v6863 - v6881)
  t125 = (v6893 + v6885)
  t126 = (v6915 + v6907)
  t127 = (v6907 - v6925)
  t128 = (v6949 + v6859)
  t129 = (v6957 + v6881)
  t130 = (v6973 + v6925)
  t131 = (v6997 + v6989)
  t132 = (v6999 + v5974)
  t133 = (v7161 * v7159)
  t134 = (v7167 >> 0x20)
  t135 = (v7176 >> 0x3c)
  t136 = (v7169 >> (zext<64>(extract<7:0>(v7178)) & 0x3f))
  t137 = (v7185 ^ v7163)
  t138 = (v7192 * v7159)
  t139 = (v7199 ^ v7157)
  t140 = (v7210 * v7203)
  t141 = (v7216 ^ v7212)
  t142 = (v7203 * v7233)
  t143 = (v7239 ^ v7235)
  t144 = (v7258 * v7155)
  t145 = extract<127:64>((zext<?>(v7258) * zext<?>(v7155)))
  t146 = extract<63:0>(bvudiv(concat(v7261, v7260), zext<?>(v7047)))
  t147 = extract<63:0>(bvurem(concat(v7261, v7260), zext<?>(v7047)))
  t148 = extract<63:56>(v2059)
  t149 = extract<55:48>(v2059)
  t150 = extract<47:40>(v2059)
  t151 = extract<39:32>(v2059)
  t152 = extract<31:24>(v2059)
  t153 = extract<23:16>(v2059)
  t154 = extract<15:8>(v2059)
  t155 = extract<63:56>(v2050)
  t156 = extract<55:48>(v2050)
  t157 = extract<47:40>(v2050)
  t158 = extract<39:32>(v2050)
  t159 = extract<31:24>(v2050)
  t160 = extract<23:16>(v2050)
  t161 = extract<15:8>(v2050)
  t162 = extract<63:56>(v2056)
  t163 = extract<55:48>(v2056)
  t164 = extract<47:40>(v2056)
  t165 = extract<39:32>(v2056)
  t166 = extract<31:24>(v2056)
  t167 = extract<23:16>(v2056)
  t168 = extract<15:8>(v2056)
  t169 = extract<63:56>(v2048)
  t170 = extract<55:48>(v2048)
  t171 = extract<47:40>(v2048)
  t172 = extract<39:32>(v2048)
  t173 = extract<31:24>(v2048)
  t174 = extract<23:16>(v2048)
  t175 = extract<15:8>(v2048)
  t176 = extract<63:56>(v2049)
  t177 = extract<55:48>(v2049)
  t178 = extract<47:40>(v2049)
  t179 = extract<39:32>(v2049)
  t180 = extract<31:24>(v2049)
  t181 = extract<23:16>(v2049)
  t182 = extract<15:8>(v2049)
  t183 = extract<63:56>(v2055)
  t184 = extract<55:48>(v2055)
  t185 = extract<47:40>(v2055)
  t186 = extract<39:32>(v2055)
  t187 = extract<31:24>(v2055)
  t188 = extract<23:16>(v2055)
  t189 = extract<15:8>(v2055)
  t190 = extract<63:56>(v2054)
  t191 = extract<55:48>(v2054)
  t192 = extract<47:40>(v2054)
  t193 = extract<39:32>(v2054)
  t194 = extract<31:24>(v2054)
  t195 = extract<23:16>(v2054)
  t196 = extract<15:8>(v2054)
  t197 = extract<63:56>(v2051)
  t198 = extract<55:48>(v2051)
  t199 = extract<47:40>(v2051)
  t200 = extract<39:32>(v2051)
  t201 = extract<31:24>(v2051)
  t202 = extract<23:16>(v2051)
  t203 = extract<15:8>(v2051)
  t204 = extract<63:56>(v2247)
  t205 = extract<55:48>(v2247)
  t206 = extract<47:40>(v2247)
  t207 = extract<39:32>(v2247)
  t208 = extract<31:24>(v2247)
  t209 = extract<23:16>(v2247)
  t210 = extract<15:8>(v2247)
  t211 = extract<63:56>(v2058)
  t212 = extract<55:48>(v2058)
  t213 = extract<47:40>(v2058)
  t214 = extract<39:32>(v2058)
  t215 = extract<31:24>(v2058)
  t216 = extract<23:16>(v2058)
  t217 = extract<15:8>(v2058)
  t218 = extract<63:56>(v2053)
  t219 = extract<55:48>(v2053)
  t220 = extract<47:40>(v2053)
  t221 = extract<39:32>(v2053)
  t222 = extract<31:24>(v2053)
  t223 = extract<23:16>(v2053)
  t224 = extract<15:8>(v2053)
  t225 = extract<63:56>(v2057)
  t226 = extract<55:48>(v2057)
  t227 = extract<47:40>(v2057)
  t228 = extract<39:32>(v2057)
  t229 = extract<31:24>(v2057)
  t230 = extract<23:16>(v2057)
  t231 = extract<15:8>(v2057)
  t232 = extract<63:56>(v2805)
  t233 = extract<55:48>(v2805)
  t234 = extract<47:40>(v2805)
  t235 = extract<39:32>(v2805)
  t236 = extract<31:24>(v2805)
  t237 = extract<23:16>(v2805)
  t238 = extract<15:8>(v2805)
  t239 = extract<63:56>(v2820)
  t240 = extract<55:48>(v2820)
  t241 = extract<47:40>(v2820)
  t242 = extract<39:32>(v2820)
  t243 = extract<31:24>(v2820)
  t244 = extract<23:16>(v2820)
  t245 = extract<15:8>(v2820)
  t246 = extract<63:56>(v2833)
  t247 = extract<55:48>(v2833)
  t248 = extract<47:40>(v2833)
  t249 = extract<39:32>(v2833)
  t250 = extract<31:24>(v2833)
  t251 = extract<23:16>(v2833)
  t252 = extract<15:8>(v2833)
  t253 = extract<63:56>(v2848)
  t254 = extract<55:48>(v2848)
  t255 = extract<47:40>(v2848)
  t256 = extract<39:32>(v2848)
  t257 = extract<31:24>(v2848)
  t258 = extract<23:16>(v2848)
  t259 = extract<15:8>(v2848)
  t260 = extract<63:56>(v2914)
  t261 = extract<55:48>(v2914)
  t262 = extract<47:40>(v2914)
  t263 = extract<39:32>(v2914)
  t264 = extract<31:24>(v2914)
  t265 = extract<23:16>(v2914)
  t266 = extract<15:8>(v2914)
  t267 = extract<63:56>(v2927)
  t268 = extract<55:48>(v2927)
  t269 = extract<47:40>(v2927)
  t270 = extract<39:32>(v2927)
  t271 = extract<31:24>(v2927)
  t272 = extract<23:16>(v2927)
  t273 = extract<15:8>(v2927)
  t274 = extract<63:56>(v2940)
  t275 = extract<55:48>(v2940)
  t276 = extract<47:40>(v2940)
  t277 = extract<39:32>(v2940)
  t278 = extract<31:24>(v2940)
  t279 = extract<23:16>(v2940)
  t280 = extract<15:8>(v2940)
  t281 = extract<63:56>(v2966)
  t282 = extract<55:48>(v2966)
  t283 = extract<47:40>(v2966)
  t284 = extract<39:32>(v2966)
  t285 = extract<31:24>(v2966)
  t286 = extract<23:16>(v2966)
  t287 = extract<15:8>(v2966)
  t288 = extract<63:56>(v4184)
  t289 = extract<55:48>(v4184)
  t290 = extract<47:40>(v4184)
  t291 = extract<39:32>(v4184)
  t292 = extract<31:24>(v4184)
  t293 = extract<23:16>(v4184)
  t294 = extract<15:8>(v4184)
  t295 = extract<63:56>(v4459)
  t296 = extract<55:48>(v4459)
  t297 = extract<47:40>(v4459)
  t298 = extract<39:32>(v4459)
  t299 = extract<31:24>(v4459)
  t300 = extract<23:16>(v4459)
  t301 = extract<15:8>(v4459)
  t302 = (v4902 - v4909)
  t303 = (((v4840 == 1) ? 0x1 : 0x0) & 0x1)
  t304 = zext<?>(v4923)
  t305 = (extract<31:0>(v4921) & v4924)
  t306 = extract<63:56>(v4928)
  t307 = extract<55:48>(v4928)
  t308 = extract<47:40>(v4928)
  t309 = extract<39:32>(v4928)
  t310 = extract<31:24>(v4927)
  t311 = extract<23:16>(v4927)
  t312 = extract<15:8>(v4927)
  t313 = extract<63:56>(v4997)
  t314 = extract<55:48>(v4997)
  t315 = extract<47:40>(v4997)
  t316 = extract<39:32>(v4997)
  t317 = extract<31:24>(v4997)
  t318 = extract<23:16>(v4997)
  t319 = extract<15:8>(v4997)
  t320 = extract<63:56>(v5974)
  t321 = extract<55:48>(v5974)
  t322 = extract<47:40>(v5974)
  t323 = extract<39:32>(v5974)
  t324 = extract<31:24>(v5974)
  t325 = extract<23:16>(v5974)
  t326 = extract<15:8>(v5974)
  t327 = extract<63:56>(v6151)
  t328 = extract<55:48>(v6151)
  t329 = extract<47:40>(v6151)
  t330 = extract<39:32>(v6151)
  t331 = extract<31:24>(v6151)
  t332 = extract<23:16>(v6151)
  t333 = extract<15:8>(v6151)
  t334 = extract<31:0>(v5996)
  t335 = (v4927 & 0x6c)
  t336 = (0x6c & v6206)
  t337 = (v6223 & 0x1)
  t338 = extract<63:56>(v6262)
  t339 = extract<55:48>(v6262)
  t340 = extract<47:40>(v6262)
  t341 = extract<39:32>(v6262)
  t342 = extract<31:24>(v6262)
  t343 = extract<23:16>(v6262)
  t344 = extract<15:8>(v6262)
  t345 = extract<63:56>(v6437)
  t346 = extract<55:48>(v6437)
  t347 = extract<47:40>(v6437)
  t348 = extract<39:32>(v6437)
  t349 = extract<31:24>(v6437)
  t350 = extract<23:16>(v6437)
  t351 = extract<15:8>(v6437)
  t352 = extract<63:56>(v6594)
  t353 = extract<55:48>(v6594)
  t354 = extract<47:40>(v6594)
  t355 = extract<39:32>(v6594)
  t356 = extract<31:24>(v6594)
  t357 = extract<23:16>(v6594)
  t358 = extract<15:8>(v6594)
  t359 = extract<63:56>(v6794)
  t360 = extract<55:48>(v6794)
  t361 = extract<47:40>(v6794)
  t362 = extract<39:32>(v6794)
  t363 = extract<31:24>(v6794)
  t364 = extract<23:16>(v6794)
  t365 = extract<15:8>(v6794)
  t366 = extract<63:56>(v7083)
  t367 = extract<55:48>(v7083)
  t368 = extract<47:40>(v7083)
  t369 = extract<39:32>(v7083)
  t370 = extract<31:24>(v7083)
  t371 = extract<23:16>(v7083)
  t372 = extract<15:8>(v7083)
  t373 = extract<63:56>(v7041)
  t374 = extract<55:48>(v7041)
  t375 = extract<47:40>(v7041)
  t376 = extract<39:32>(v7041)
  t377 = extract<31:24>(v7041)
  t378 = extract<23:16>(v7041)
  t379 = extract<15:8>(v7041)
  t380 = extract<63:56>(v7075)
  t381 = extract<55:48>(v7075)
  t382 = extract<47:40>(v7075)
  t383 = extract<39:32>(v7075)
  t384 = extract<31:24>(v7075)
  t385 = extract<23:16>(v7075)
  t386 = extract<15:8>(v7075)
  t387 = (v7069 & v7218)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18013ecb3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180abab1b: mov rbp, rsp
    rbp = v2770;

    // 0x180abab25: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180abab2d: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180abab39: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x180abab3e: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180abab4a: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180abab59: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180abab61: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180abab6d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180abab75: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180ababa8: sub rdx, r8
    rdx = t1;

    // 0x180ababab: imul rdx, rsi
    rdx = v2900;

    // 0x180ababaf: mov r14, rsi
    r14 = v2896;

    // 0x180ababb2: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180ababc1: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180ababd0: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180ababdf: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180ababeb: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180abac07: mov rdx, r15
    rdx = v2979;

    // 0x180abac18: mov r9, rdx
    r9 = v3018;

    // 0x180abac1f: or rdi, r9
    rdi = v2985;

    // 0x180abac22: mov r9, r15
    r9 = v2979;

    // 0x180abac4e: add rdx, rdi
    rdx = v3093;

    // 0x180abac51: imul rdx, r14
    rdx = v3101;

    // 0x180abac84: mov r9, r15
    r9 = v2979;

    // 0x180abac9e: or rsi, r9
    rsi = v3157;

    // 0x180abaca1: mov r9, r15
    r9 = v2979;

    // 0x180abacc8: add rdi, rsi
    rdi = v3262;

    // 0x180abad05: imul r10, rcx
    r10 = v3306;

    // 0x180abad51: imul rdi, rcx
    rdi = v3403;

    // 0x180abad58: sub rax, r8
    rax = t2;

    // 0x180abad5b: imul rax, r14
    rax = v3433;

    // 0x180abad63: mov rdx, r11
    rdx = v2818;

    // 0x180abad96: imul rax, r14
    rax = v3485;

    // 0x180abadf2: imul rdx, rcx
    rdx = v3524;

    // 0x180abadf6: imul r9, rcx
    r9 = v3571;

    // 0x180abae4e: imul rdx, rax
    rdx = v3696;

    // 0x180abae76: imul rdi, r14
    rdi = v3746;

    // 0x180abaea4: imul r9, rcx
    r9 = v3785;

    // 0x180abaed3: mov r10, qword ptr [rbp - 0x40]
    r10 = v2953;

    // 0x180abaed7: sub rsi, r10
    rsi = v3854;

    // 0x180abaeda: imul rsi, r14
    rsi = v3875;

    // 0x180abaef2: sub rdi, r10
    rdi = v3889;

    // 0x180abaf05: add rsi, r10
    rsi = v3883;

    // 0x180abaf08: imul r9, rcx
    r9 = v3925;

    // 0x180abaf47: imul rdi, rax
    rdi = v3994;

    // 0x180abaf4b: mov rsi, r8
    rsi = v2898;

    // 0x180abaf71: imul r9, r14
    r9 = v4045;

    // 0x180abaf89: mov rax, qword ptr [rbp - 0x18]
    rax = v2966;

    // 0x180abaf8d: sub rax, r8
    rax = t3;

    // 0x180abaf9d: add rdx, rax
    rdx = t4;

    // 0x180abafaa: add rdi, rdx
    rdi = t5;

    // 0x180abafb1: mov rdx, r14
    rdx = v2912;

    // 0x180abafb4: imul rdx, rax
    rdx = v4098;

    // 0x180abafc5: add rsi, rax
    rsi = t6;

    // 0x180abafc8: mov rax, qword ptr [rdx + r8]
    rax = v3425;

    // 0x180abafd3: imul rdi, r14
    rdi = v4125;

    // 0x180abafd7: add r8, rdi
    r8 = t7;

    // 0x180abafde: sub rsi, rdi
    rsi = t8;

    // 0x180abafeb: mov r9, r10
    r9 = v3873;

    // 0x180abafee: xor r9, rdi
    r9 = v4211;

    // 0x180abaff5: mov rcx, r9
    rcx = v4222;

    // 0x180abaffc: mov rdx, r9
    rdx = v4222;

    // 0x180abb010: add rax, rsi
    rax = t9;

    // 0x180abb013: mov r8, rax
    r8 = v4253;

    // 0x180abb027: mov rdi, r10
    rdi = v3873;

    // 0x180abb02a: mov rax, r10
    rax = v3873;

    // 0x180abb02d: xor rdi, rsi
    rdi = v4274;

    // 0x180abb034: mov rcx, rdi
    rcx = v4287;

    // 0x180abb03b: mov rbx, rdi
    rbx = v4287;

    // 0x180abb04f: xor r10, r9
    r10 = v4316;

    // 0x180abb056: mov rcx, r10
    rcx = v4325;

    // 0x180abb05d: mov r11, r10
    r11 = v4325;

    // 0x180abb08f: mov rdi, rax
    rdi = v4278;

    // 0x180abb092: xor rdi, rsi
    rdi = v4392;

    // 0x180abb099: mov rcx, rdi
    rcx = v4403;

    // 0x180abb0a0: mov r10, rdi
    r10 = v4403;

    // 0x180abb0c1: imul r8, qword ptr [rbp - 0x38]
    r8 = v4261;

    // 0x180abb0f1: xor rax, r9
    rax = v4518;

    // 0x180abb0f8: mov rcx, rax
    rcx = v4527;

    // 0x180abb0ff: mov r11, rax
    r11 = v4527;

    // 0x180abb138: mov r8, qword ptr [rbp - 0x30]
    r8 = v2848;

    // 0x180abb13c: mov r9, r8
    r9 = v4608;

    // 0x180abb13f: xor r9, rdi
    r9 = t10;

    // 0x180abb142: imul r9, rdi
    r9 = t11;

    // 0x180abb146: mov rcx, r9
    rcx = v4619;

    // 0x180abb149: shr rcx, 0x3c
    rcx = t12;

    // 0x180abb14d: mov rdx, r9
    rdx = v4619;

    // 0x180abb150: shr rdx, 0x20
    rdx = t13;

    // 0x180abb154: shr rdx, cl
    rdx = t14;

    // 0x180abb157: xor rdx, r9
    rdx = t15;

    // 0x180abb164: mov r11, r8
    r11 = v4608;

    // 0x180abb167: xor r11, r10
    r11 = t16;

    // 0x180abb16a: imul r11, r10
    r11 = t17;

    // 0x180abb16e: mov rcx, r11
    rcx = v4666;

    // 0x180abb171: shr rcx, 0x3c
    rcx = t18;

    // 0x180abb175: mov r9, r11
    r9 = v4666;

    // 0x180abb178: shr r9, 0x20
    r9 = t19;

    // 0x180abb17c: shr r9, cl
    r9 = t20;

    // 0x180abb17f: imul rdx, rdi
    rdx = t21;

    // 0x180abb183: xor r9, r11
    r9 = t22;

    // 0x180abb186: imul r9, r10
    r9 = t23;

    // 0x180abb18a: xor r9, rdx
    r9 = t24;

    // 0x180abb197: mov r10, r8
    r10 = v4608;

    // 0x180abb19a: xor r10, rdi
    r10 = t25;

    // 0x180abb19d: imul r10, rdi
    r10 = t26;

    // 0x180abb1a1: mov rcx, r10
    rcx = v4728;

    // 0x180abb1a4: shr rcx, 0x3c
    rcx = t27;

    // 0x180abb1a8: mov r11, r10
    r11 = v4728;

    // 0x180abb1ab: shr r11, 0x20
    r11 = t28;

    // 0x180abb1af: shr r11, cl
    r11 = t29;

    // 0x180abb1bc: xor rcx, r9
    rcx = t30;

    // 0x180abb1bf: xor r11, r10
    r11 = t31;

    // 0x180abb1c2: imul r11, rdi
    r11 = t32;

    // 0x180abb1c6: xor r11, rdx
    r11 = t33;

    // 0x180abb1d3: xor rdi, r11
    rdi = t34;

    // 0x180abb1da: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3675;

    // 0x180abb1ed: sub r9, r14
    r9 = v4808;

    // 0x180abb1f7: imul r9, rax
    r9 = v4810;

    // 0x180abb1fb: or rdi, rcx
    rdi = t35;

    // 0x180abb1fe: sete bl
    rbx = t36;

    // 0x180abb20b: mov r10, r8
    r10 = v4608;

    // 0x180abb20e: xor r10, rdi
    r10 = t37;

    // 0x180abb211: imul r10, rdi
    r10 = t38;

    // 0x180abb215: mov rcx, r10
    rcx = v4855;

    // 0x180abb218: shr rcx, 0x3c
    rcx = t39;

    // 0x180abb21c: mov r11, r10
    r11 = v4855;

    // 0x180abb21f: shr r11, 0x20
    r11 = t40;

    // 0x180abb223: shr r11, cl
    r11 = t41;

    // 0x180abb226: and bl, sil
    rbx = t42;

    // 0x180abb229: xor r11, r10
    r11 = t43;

    // 0x180abb22c: imul r11, rdi
    r11 = t44;

    // 0x180abb230: xor r11, rdx
    r11 = t45;

    // 0x180abb245: sete cl
    rcx = t46;

    // 0x180abb248: movzx eax, bl
    rax = t47;

    // 0x180abb24b: and ecx, eax
    rcx = t48;

    // 0x180abb24d: mov rsi, rcx
    rsi = v4928;

    // 0x180abb25e: xor r8, rax
    r8 = t49;

    // 0x180abb261: imul r8, rax
    r8 = t50;

    // 0x180abb265: mov rcx, r8
    rcx = v4957;

    // 0x180abb268: shr rcx, 0x3c
    rcx = t51;

    // 0x180abb26c: mov r11, r8
    r11 = v4957;

    // 0x180abb26f: shr r11, 0x20
    r11 = t52;

    // 0x180abb273: shr r11, cl
    r11 = t53;

    // 0x180abb276: xor r11, r8
    r11 = t54;

    // 0x180abb279: imul r11, rax
    r11 = t55;

    // 0x180abb27d: xor r11, rdx
    r11 = t56;

    // 0x180abb284: add r9, r14
    r9 = v4831;

    // 0x180abb287: mov rax, r11
    rax = v4997;

    // 0x180abb28a: sub rax, r9
    rax = t57;

    // 0x180abb297: add rbx, rax
    rbx = t58;

    // 0x180abb29a: imul rbx, rsi
    rbx = t59;

    // 0x180abb2a8: mov rdx, r15
    rdx = v2979;

    // 0x180abb2ab: xor rdx, rax
    rdx = v5047;

    // 0x180abb2b2: mov rcx, rdx
    rcx = v5058;

    // 0x180abb2b9: mov rsi, rdx
    rsi = v5058;

    // 0x180abb2c3: add rbx, r9
    rbx = t60;

    // 0x180abb2d7: mov r9, r15
    r9 = v2979;

    // 0x180abb2da: xor r9, rdx
    r9 = v5106;

    // 0x180abb2e1: mov rcx, r9
    rcx = v5117;

    // 0x180abb2e8: mov rax, r9
    rax = v5117;

    // 0x180abb313: mov r9, r15
    r9 = v2979;

    // 0x180abb316: xor r9, rsi
    r9 = v5173;

    // 0x180abb31d: mov rcx, r9
    rcx = v5184;

    // 0x180abb324: mov r10, r9
    r10 = v5184;

    // 0x180abb353: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2912;

    // 0x180abb368: sub r12, rbx
    r12 = t61;

    // 0x180abb373: imul r12, rsi
    r12 = v5277;

    // 0x180abb38a: mov r14, r15
    r14 = v2979;

    // 0x180abb38d: xor r14, rsi
    r14 = v5318;

    // 0x180abb394: mov rcx, r14
    rcx = v5329;

    // 0x180abb39b: mov r10, r14
    r10 = v5329;

    // 0x180abb3be: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4184;

    // 0x180abb3c2: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4459;

    // 0x180abb3ce: mov rdi, rsi
    rdi = v5399;

    // 0x180abb3db: xor r15, rsi
    r15 = v5403;

    // 0x180abb3e2: mov rcx, r15
    rcx = v5412;

    // 0x180abb3e9: mov r10, r15
    r10 = v5412;

    // 0x180abb3f8: mov r8, rdi
    r8 = v5443;

    // 0x180abb409: sub r10, rbx
    r10 = t62;

    // 0x180abb40c: sub r10, r12
    r10 = t63;

    // 0x180abb419: add r11, r10
    r11 = t64;

    // 0x180abb426: mov r15, r9
    r15 = v5397;

    // 0x180abb429: xor r15, r10
    r15 = v5507;

    // 0x180abb430: mov rcx, r15
    rcx = v5518;

    // 0x180abb437: mov rdx, r15
    rdx = v5518;

    // 0x180abb44b: mov rax, r9
    rax = v5397;

    // 0x180abb44e: xor rax, rdi
    rax = v5547;

    // 0x180abb455: mov rcx, rax
    rcx = v5558;

    // 0x180abb45c: mov rsi, rax
    rsi = v5558;

    // 0x180abb48e: mov rdx, r9
    rdx = v5397;

    // 0x180abb491: xor rdx, rax
    rdx = v5625;

    // 0x180abb498: mov rcx, rdx
    rcx = v5636;

    // 0x180abb49f: mov rdi, rdx
    rdi = v5636;

    // 0x180abb4c4: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3144;

    // 0x180abb4d3: lea rdx, [r12 + r11]
    rdx = v5298;

    // 0x180abb4d7: add rdx, rbx
    rdx = t65;

    // 0x180abb4e4: sub r13, rdx
    r13 = t66;

    // 0x180abb4e7: imul r13, rdi
    r13 = v5730;

    // 0x180abb4fd: mov r8, r9
    r8 = v5397;

    // 0x180abb500: xor r8, rdi
    r8 = v5758;

    // 0x180abb507: mov rcx, r8
    rcx = v5769;

    // 0x180abb50e: mov r10, r8
    r10 = v5769;

    // 0x180abb515: shr r10, cl
    r10 = v5784;

    // 0x180abb546: mov rdi, r9
    rdi = v5397;

    // 0x180abb549: xor rdi, rax
    rdi = v5844;

    // 0x180abb550: mov rcx, rdi
    rcx = v5855;

    // 0x180abb557: mov r8, rdi
    r8 = v5855;

    // 0x180abb56b: sub r8, rbx
    r8 = t67;

    // 0x180abb56e: sub r8, r12
    r8 = t68;

    // 0x180abb571: sub r8, r11
    r8 = v5910;

    // 0x180abb574: sub r8, r13
    r8 = t69;

    // 0x180abb581: add rax, r8
    rax = t70;

    // 0x180abb584: add rdx, qword ptr [rbp - 0x48]
    rdx = t71;

    // 0x180abb588: add rdx, r13
    rdx = t72;

    // 0x180abb595: add r15, rdx
    r15 = t73;

    // 0x180abb59c: add r15, rax
    r15 = v5962;

    // 0x180abb59f: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2805;

    // 0x180abb5a6: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2848;

    // 0x180abb5aa: sub rdi, rdx
    rdi = t74;

    // 0x180abb5b0: mov r8b, byte ptr [rbp - 1]
    r8 = t75;

    // 0x180abb5bd: or eax, dword ptr [rbp - 0x10]
    rax = t48;

    // 0x180abb5c0: mov rsi, rax
    rsi = v6014;

    // 0x180abb5c3: imul rsi, rdi
    rsi = t76;

    // 0x180abb5c7: sub r9, rdx
    r9 = t77;

    // 0x180abb5ca: add rdx, rsi
    rdx = t78;

    // 0x180abb5cd: sub r9, rsi
    r9 = t79;

    // 0x180abb5d0: sub rdi, rsi
    rdi = t80;

    // 0x180abb5d3: mov rsi, r9
    rsi = v6043;

    // 0x180abb5d6: mov r11, qword ptr [rbp - 0x50]
    r11 = v5285;

    // 0x180abb5da: imul rsi, r11
    rsi = v6059;

    // 0x180abb5de: add rdx, rsi
    rdx = t81;

    // 0x180abb5e1: sub rdi, rsi
    rdi = t82;

    // 0x180abb5e4: sub r9, rsi
    r9 = t83;

    // 0x180abb5e7: mov rsi, rdi
    rsi = v6075;

    // 0x180abb5ea: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5443;

    // 0x180abb5f2: add rdx, rsi
    rdx = v6067;

    // 0x180abb5f5: sub r9, rsi
    r9 = v6083;

    // 0x180abb5f8: sub rdi, rsi
    rdi = v6075;

    // 0x180abb5fb: mov rsi, rdi
    rsi = v6115;

    // 0x180abb5fe: mov r10, qword ptr [rbp - 0x28]
    r10 = v5705;

    // 0x180abb602: imul r9, r10
    r9 = v6107;

    // 0x180abb606: add rdx, r9
    rdx = t84;

    // 0x180abb609: sub rsi, r9
    rsi = t85;

    // 0x180abb610: add rsi, rdx
    rsi = v6131;

    // 0x180abb613: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x180abb620: mov bl, byte ptr [rbp - 3]
    rbx = t86;

    // 0x180abb623: mov edx, r8d
    rdx = t87;

    // 0x180abb626: or bl, r8b
    rbx = t88;

    // 0x180abb629: or dl, byte ptr [rbp - 4]
    rdx = t89;

    // 0x180abb630: mov esi, eax
    rsi = t48;

    // 0x180abb632: and esi, r13d
    rsi = t90;

    // 0x180abb635: or esi, ecx
    rsi = t90;

    // 0x180abb63a: and edi, esi
    rdi = t91;

    // 0x180abb63c: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2820;

    // 0x180abb643: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2940;

    // 0x180abb64a: sub rsi, r8
    rsi = t92;

    // 0x180abb64d: and edi, 1
    rdi = t93;

    // 0x180abb650: or edi, r14d
    rdi = t93;

    // 0x180abb653: imul rdi, rsi
    rdi = t94;

    // 0x180abb657: add rdi, r8
    rdi = t95;

    // 0x180abb65f: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2833;

    // 0x180abb666: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4083;

    // 0x180abb66a: sub r9, rdi
    r9 = v6281;

    // 0x180abb66d: mov rsi, rax
    rsi = v6014;

    // 0x180abb670: imul rsi, r9
    rsi = t96;

    // 0x180abb674: mov r8, qword ptr [rbp - 0x90]
    r8 = v3581;

    // 0x180abb67b: sub r8, rdi
    r8 = v6299;

    // 0x180abb67e: add rdi, rsi
    rdi = v6295;

    // 0x180abb681: sub r8, rsi
    r8 = t97;

    // 0x180abb684: mov rbx, r11
    rbx = v6061;

    // 0x180abb687: imul r8, r11
    r8 = v6317;

    // 0x180abb68b: add rsi, r8
    rsi = t98;

    // 0x180abb68e: mov r11, r8
    r11 = v6327;

    // 0x180abb691: sub r9, rsi
    r9 = t99;

    // 0x180abb694: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3543;

    // 0x180abb69b: sub r8, rdi
    r8 = t100;

    // 0x180abb69e: lea rsi, [rdi + r11]
    rsi = t101;

    // 0x180abb6a2: sub r8, r11
    r8 = t102;

    // 0x180abb6a5: mov rdi, r9
    rdi = v6341;

    // 0x180abb6ac: sub r8, rdi
    r8 = v6361;

    // 0x180abb6af: mov r11, r8
    r11 = v6375;

    // 0x180abb6bc: add r8, r11
    r8 = t103;

    // 0x180abb6bf: add rsi, rdi
    rsi = v6359;

    // 0x180abb6c2: sub r9, rdi
    r9 = v6341;

    // 0x180abb6c5: imul r8, r10
    r8 = v6387;

    // 0x180abb6c9: add rsi, r8
    rsi = t104;

    // 0x180abb6cc: mov rdi, r9
    rdi = v6403;

    // 0x180abb6cf: sub rdi, r8
    rdi = t105;

    // 0x180abb6d6: add rdi, rsi
    rdi = v6415;

    // 0x180abb6e1: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2914;

    // 0x180abb6e8: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2927;

    // 0x180abb6ef: sub rdi, rsi
    rdi = t106;

    // 0x180abb6f2: imul rax, rdi
    rax = t107;

    // 0x180abb6f6: mov r8, qword ptr [rbp - 0x88]
    r8 = v4167;

    // 0x180abb6fd: sub r8, rsi
    r8 = t108;

    // 0x180abb700: add rsi, rax
    rsi = t109;

    // 0x180abb703: sub r8, rax
    r8 = t110;

    // 0x180abb706: sub rdi, rax
    rdi = t111;

    // 0x180abb709: mov rax, r8
    rax = v6490;

    // 0x180abb70c: imul rax, rbx
    rax = v6506;

    // 0x180abb710: add rsi, rax
    rsi = t112;

    // 0x180abb713: sub rdi, rax
    rdi = t113;

    // 0x180abb716: sub r8, rax
    r8 = t114;

    // 0x180abb719: mov rax, rdi
    rax = v6520;

    // 0x180abb71c: mov r11, rcx
    r11 = v6093;

    // 0x180abb723: add rsi, rax
    rsi = v6512;

    // 0x180abb726: sub r8, rax
    r8 = v6528;

    // 0x180abb729: sub rdi, rax
    rdi = v6520;

    // 0x180abb72c: imul r8, r10
    r8 = v6552;

    // 0x180abb730: add rsi, r8
    rsi = t115;

    // 0x180abb733: mov rax, rdi
    rax = v6560;

    // 0x180abb736: sub rax, r8
    rax = t116;

    // 0x180abb73d: add rax, rsi
    rax = v6572;

    // 0x180abb748: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3834;

    // 0x180abb74f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2953;

    // 0x180abb763: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3889;

    // 0x180abb773: or rdx, rcx
    rdx = v6093;

    // 0x180abb77a: sub rsi, rdx
    rsi = v6637;

    // 0x180abb77d: mov rdi, rsi
    rdi = v6665;

    // 0x180abb78d: sub rax, rdx
    rax = v6627;

    // 0x180abb790: add rdx, qword ptr [rbp - 0xb0]
    rdx = v3854;

    // 0x180abb797: imul rsi, r10
    rsi = v6677;

    // 0x180abb79b: mov rcx, r10
    rcx = v6125;

    // 0x180abb7a8: add rdx, rax
    rdx = v6715;

    // 0x180abb7b3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4474;

    // 0x180abb7b7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4997;

    // 0x180abb7bb: sub rsi, rdx
    rsi = t117;

    // 0x180abb7c8: add rax, rsi
    rax = t118;

    // 0x180abb7cf: mov rsi, rdx
    rsi = v6768;

    // 0x180abb7df: mov r8, qword ptr [rbp - 0x10]
    r8 = v4928;

    // 0x180abb7e3: imul rax, r8
    rax = t119;

    // 0x180abb7e7: add rdx, rax
    rdx = t120;

    // 0x180abb7fc: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4588;

    // 0x180abb81c: add rsi, rdx
    rsi = v6827;

    // 0x180abb81f: imul rsi, qword ptr [rbp - 0x70]
    rsi = v6829;

    // 0x180abb834: imul rdi, r8
    rdi = t121;

    // 0x180abb838: sub rdx, rdi
    rdx = t122;

    // 0x180abb845: add r8, rdx
    r8 = t123;

    // 0x180abb848: imul r8, rbx
    r8 = v6873;

    // 0x180abb84c: sub rdx, r8
    rdx = t124;

    // 0x180abb859: add r9, rdx
    r9 = t125;

    // 0x180abb860: sub rdx, r9
    rdx = v6885;

    // 0x180abb86d: add r10, rdx
    r10 = t126;

    // 0x180abb870: imul r10, rcx
    r10 = v6917;

    // 0x180abb874: sub rdx, r10
    rdx = t127;

    // 0x180abb87b: add rax, qword ptr [rbp - 0xb8]
    rax = v2818;

    // 0x180abb885: add rax, rdi
    rax = t128;

    // 0x180abb888: add rax, r8
    rax = t129;

    // 0x180abb88b: add rax, r9
    rax = v6965;

    // 0x180abb88e: add rax, r10
    rax = t130;

    // 0x180abb891: add rax, rdx
    rax = v6981;

    // 0x180abb89e: add rdx, rax
    rdx = t131;

    // 0x180abb8a1: add rdx, r15
    rdx = t132;

    // 0x180abb8ab: pop rbp
    rbp = v2057;

    // 0x1803af2fa: mov rsp, r12
    rsp = v6159;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6151;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6262;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6437;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6594;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6727;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7057;

    // 0x18014a178: mov rax, rcx
    rax = v7055;

    // 0x18014a185: mov rsi, rcx
    rsi = v7055;

    // 0x18014a188: imul rsi, r11
    rsi = t133;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7163;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t134;

    // 0x18014a193: mov rcx, rsi
    rcx = v7163;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t135;

    // 0x18014a19a: shr rdx, cl
    rdx = t136;

    // 0x18014a19d: xor rdx, rsi
    rdx = t137;

    // 0x18014a1a0: imul rdx, r11
    rdx = t138;

    // 0x18014a1a4: xor rdx, rax
    rdx = t139;

    // 0x18014a1b1: imul rax, rdx
    rax = t140;

    // 0x18014a1bf: xor rcx, rax
    rcx = t141;

    // 0x18014a1d1: imul rdx, rax
    rdx = t142;

    // 0x18014a1df: xor rsi, rdx
    rsi = t143;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7218;

    // 0x18014a1ea: mov rax, r11
    rax = v7248;

    // 0x18014a1ed: mul r10
    rax = t144;
    rdx = t145;

    // 0x18014a1f0: div r8
    rax = t146;
    rdx = t147;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t148;
    *(uint8_t*)0x7fff001fee4e = t149;
    *(uint8_t*)0x7fff001fee4d = t150;
    *(uint8_t*)0x7fff001fee4c = t151;
    *(uint8_t*)0x7fff001fee4b = t152;
    *(uint8_t*)0x7fff001fee4a = t153;
    *(uint8_t*)0x7fff001fee49 = t154;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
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

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t155;
    *(uint8_t*)0x7fff001fee7e = t156;
    *(uint8_t*)0x7fff001fee7d = t157;
    *(uint8_t*)0x7fff001fee7c = t158;
    *(uint8_t*)0x7fff001fee7b = t159;
    *(uint8_t*)0x7fff001fee7a = t160;
    *(uint8_t*)0x7fff001fee79 = t161;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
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

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t162;
    *(uint8_t*)0x7fff001fee26 = t163;
    *(uint8_t*)0x7fff001fee25 = t164;
    *(uint8_t*)0x7fff001fee24 = t165;
    *(uint8_t*)0x7fff001fee23 = t166;
    *(uint8_t*)0x7fff001fee22 = t167;
    *(uint8_t*)0x7fff001fee21 = t168;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t169;
    *(uint8_t*)0x7fff001feebe = t170;
    *(uint8_t*)0x7fff001feebd = t171;
    *(uint8_t*)0x7fff001feebc = t172;
    *(uint8_t*)0x7fff001feebb = t173;
    *(uint8_t*)0x7fff001feeba = t174;
    *(uint8_t*)0x7fff001feeb9 = t175;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t176;
    *(uint8_t*)0x7fff001feec6 = t177;
    *(uint8_t*)0x7fff001feec5 = t178;
    *(uint8_t*)0x7fff001feec4 = t179;
    *(uint8_t*)0x7fff001feec3 = t180;
    *(uint8_t*)0x7fff001feec2 = t181;
    *(uint8_t*)0x7fff001feec1 = t182;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t183;
    *(uint8_t*)0x7fff001feee6 = t184;
    *(uint8_t*)0x7fff001feee5 = t185;
    *(uint8_t*)0x7fff001feee4 = t186;
    *(uint8_t*)0x7fff001feee3 = t187;
    *(uint8_t*)0x7fff001feee2 = t188;
    *(uint8_t*)0x7fff001feee1 = t189;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t190;
    *(uint8_t*)0x7fff001feefe = t191;
    *(uint8_t*)0x7fff001feefd = t192;
    *(uint8_t*)0x7fff001feefc = t193;
    *(uint8_t*)0x7fff001feefb = t194;
    *(uint8_t*)0x7fff001feefa = t195;
    *(uint8_t*)0x7fff001feef9 = t196;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t197;
    *(uint8_t*)0x7fff001fef0e = t198;
    *(uint8_t*)0x7fff001fef0d = t199;
    *(uint8_t*)0x7fff001fef0c = t200;
    *(uint8_t*)0x7fff001fef0b = t201;
    *(uint8_t*)0x7fff001fef0a = t202;
    *(uint8_t*)0x7fff001fef09 = t203;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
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

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t204;
    *(uint8_t*)0x7fff001fef36 = t205;
    *(uint8_t*)0x7fff001fef35 = t206;
    *(uint8_t*)0x7fff001fef34 = t207;
    *(uint8_t*)0x7fff001fef33 = t208;
    *(uint8_t*)0x7fff001fef32 = t209;
    *(uint8_t*)0x7fff001fef31 = t210;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t211;
    *(uint8_t*)0x7fff001fef66 = t212;
    *(uint8_t*)0x7fff001fef65 = t213;
    *(uint8_t*)0x7fff001fef64 = t214;
    *(uint8_t*)0x7fff001fef63 = t215;
    *(uint8_t*)0x7fff001fef62 = t216;
    *(uint8_t*)0x7fff001fef61 = t217;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t218;
    *(uint8_t*)0x7fff001fef7e = t219;
    *(uint8_t*)0x7fff001fef7d = t220;
    *(uint8_t*)0x7fff001fef7c = t221;
    *(uint8_t*)0x7fff001fef7b = t222;
    *(uint8_t*)0x7fff001fef7a = t223;
    *(uint8_t*)0x7fff001fef79 = t224;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t225;
    *(uint8_t*)0x7fff001fefbe = t226;
    *(uint8_t*)0x7fff001fefbd = t227;
    *(uint8_t*)0x7fff001fefbc = t228;
    *(uint8_t*)0x7fff001fefbb = t229;
    *(uint8_t*)0x7fff001fefba = t230;
    *(uint8_t*)0x7fff001fefb9 = t231;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803d3bab: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18013ecc4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18013ecd5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180abab1a: push rbp
    *(uint8_t*)0x7fff001fee37 = t225;
    *(uint8_t*)0x7fff001fee36 = t226;
    *(uint8_t*)0x7fff001fee35 = t227;
    *(uint8_t*)0x7fff001fee34 = t228;
    *(uint8_t*)0x7fff001fee33 = t229;
    *(uint8_t*)0x7fff001fee32 = t230;
    *(uint8_t*)0x7fff001fee31 = t231;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180abab29: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x7c;
    *(uint8_t*)0x7fff001fedee = 0xf0;
    *(uint8_t*)0x7fff001feded = 0x8d;
    *(uint8_t*)0x7fff001fedec = 0xe9;
    *(uint8_t*)0x7fff001fedeb = 0x97;
    *(uint8_t*)0x7fff001fedea = 0xfc;
    *(uint8_t*)0x7fff001fede9 = 0x95;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x180abab32: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t232;
    *(uint8_t*)0x7fff001fed76 = t233;
    *(uint8_t*)0x7fff001fed75 = t234;
    *(uint8_t*)0x7fff001fed74 = t235;
    *(uint8_t*)0x7fff001fed73 = t236;
    *(uint8_t*)0x7fff001fed72 = t237;
    *(uint8_t*)0x7fff001fed71 = t238;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x180abab43: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t239;
    *(uint8_t*)0x7fff001fed66 = t240;
    *(uint8_t*)0x7fff001fed65 = t241;
    *(uint8_t*)0x7fff001fed64 = t242;
    *(uint8_t*)0x7fff001fed63 = t243;
    *(uint8_t*)0x7fff001fed62 = t244;
    *(uint8_t*)0x7fff001fed61 = t245;
    *(uint64_t*)0x7fff001fed60 = v2820;

    // 0x180abab52: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t246;
    *(uint8_t*)0x7fff001fed5e = t247;
    *(uint8_t*)0x7fff001fed5d = t248;
    *(uint8_t*)0x7fff001fed5c = t249;
    *(uint8_t*)0x7fff001fed5b = t250;
    *(uint8_t*)0x7fff001fed5a = t251;
    *(uint8_t*)0x7fff001fed59 = t252;
    *(uint64_t*)0x7fff001fed58 = v2833;

    // 0x180abab69: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t253;
    *(uint8_t*)0x7fff001fee06 = t254;
    *(uint8_t*)0x7fff001fee05 = t255;
    *(uint8_t*)0x7fff001fee04 = t256;
    *(uint8_t*)0x7fff001fee03 = t257;
    *(uint8_t*)0x7fff001fee02 = t258;
    *(uint8_t*)0x7fff001fee01 = t259;
    *(uint64_t*)0x7fff001fee00 = v2848;

    // 0x180abab87: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6c2ee5ab5dc66bb3;

    // 0x180abab8a: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x180abab9a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6c2ee5ab5dc66bb4;

    // 0x180ababba: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t260;
    *(uint8_t*)0x7fff001fed4e = t261;
    *(uint8_t*)0x7fff001fed4d = t262;
    *(uint8_t*)0x7fff001fed4c = t263;
    *(uint8_t*)0x7fff001fed4b = t264;
    *(uint8_t*)0x7fff001fed4a = t265;
    *(uint8_t*)0x7fff001fed49 = t266;
    *(uint64_t*)0x7fff001fed48 = v2914;

    // 0x180ababc9: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t267;
    *(uint8_t*)0x7fff001fed56 = t268;
    *(uint8_t*)0x7fff001fed55 = t269;
    *(uint8_t*)0x7fff001fed54 = t270;
    *(uint8_t*)0x7fff001fed53 = t271;
    *(uint8_t*)0x7fff001fed52 = t272;
    *(uint8_t*)0x7fff001fed51 = t273;
    *(uint64_t*)0x7fff001fed50 = v2927;

    // 0x180ababd8: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t274;
    *(uint8_t*)0x7fff001fed6e = t275;
    *(uint8_t*)0x7fff001fed6d = t276;
    *(uint8_t*)0x7fff001fed6c = t277;
    *(uint8_t*)0x7fff001fed6b = t278;
    *(uint8_t*)0x7fff001fed6a = t279;
    *(uint8_t*)0x7fff001fed69 = t280;
    *(uint64_t*)0x7fff001fed68 = v2940;

    // 0x180ababe7: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2953;

    // 0x180ababf3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t281;
    *(uint8_t*)0x7fff001fee1e = t282;
    *(uint8_t*)0x7fff001fee1d = t283;
    *(uint8_t*)0x7fff001fee1c = t284;
    *(uint8_t*)0x7fff001fee1b = t285;
    *(uint8_t*)0x7fff001fee1a = t286;
    *(uint8_t*)0x7fff001fee19 = t287;
    *(uint64_t*)0x7fff001fee18 = v2966;

    // 0x180abac10: cmp edi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180abac29: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180abac5f: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x2147d43c6aa2451;

    // 0x180abac62: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180abac72: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x2147d43c6aa2452;

    // 0x180abac91: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x18;

    // 0x180abaca8: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180abad16: mov qword ptr [rdi + rdx], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0x8;
    *(uint64_t*)0x18 = v3336;

    // 0x180abad5f: mov qword ptr [rax + r8], rsi
    *(uint8_t*)0x7 = 0xa7;
    *(uint8_t*)0x6 = 0x4d;
    *(uint8_t*)0x5 = 0x80;
    *(uint8_t*)0x4 = 0xaa;
    *(uint8_t*)0x3 = 0x9c;
    *(uint8_t*)0x2 = 0x75;
    *(uint8_t*)0x1 = 0x68;
    *(uint64_t*)0x0 = v3425;

    // 0x180abadc4: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x10;
    *(uint8_t*)0x7fff001fed8e = 0xa8;
    *(uint8_t*)0x7fff001fed8d = 0x92;
    *(uint8_t*)0x7fff001fed8c = 0xa2;
    *(uint8_t*)0x7fff001fed8b = 0xf0;
    *(uint8_t*)0x7fff001fed8a = 0xc3;
    *(uint8_t*)0x7fff001fed89 = 0xf8;
    *(uint64_t*)0x7fff001fed88 = v3543;

    // 0x180abade8: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0xb7;
    *(uint8_t*)0x7fff001feda6 = 0xd7;
    *(uint8_t*)0x7fff001feda5 = 0xf2;
    *(uint8_t*)0x7fff001feda4 = 0xe0;
    *(uint8_t*)0x7fff001feda3 = 0xb7;
    *(uint8_t*)0x7fff001feda2 = 0x22;
    *(uint8_t*)0x7fff001feda1 = 0x98;
    *(uint64_t*)0x7fff001feda0 = v3581;

    // 0x180abadfd: mov qword ptr [rdx + rax], r9
    *(uint8_t*)0x180330faf = 0x0;
    *(uint8_t*)0x180330fae = 0x0;
    *(uint8_t*)0x180330fad = 0x0;
    *(uint8_t*)0x180330fac = 0x0;
    *(uint8_t*)0x180330fab = 0xc7;
    *(uint8_t*)0x180330faa = 0x85;
    *(uint8_t*)0x180330fa9 = 0xa7;
    *(uint64_t*)0x180330fa8 = v3616;

    // 0x180abae18: cmp r13, rax
    *(bytes<0>*)<sym> = 0x79b8a03b42b8c0eb;

    // 0x180abae1b: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180abae2b: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x79b8a03b42b8c0ec;

    // 0x180abae52: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3675;

    // 0x180abaea0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3144;

    // 0x180abaeb8: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x39;
    *(uint8_t*)0x7fff001fed9e = 0xcc;
    *(uint8_t*)0x7fff001fed9d = 0x80;
    *(uint8_t*)0x7fff001fed9c = 0x2e;
    *(uint8_t*)0x7fff001fed9b = 0xb1;
    *(uint8_t*)0x7fff001fed9a = 0x7a;
    *(uint8_t*)0x7fff001fed99 = 0x8c;
    *(uint64_t*)0x7fff001fed98 = v3834;

    // 0x180abaecc: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0xc8;
    *(uint8_t*)0x7fff001fed86 = 0xa7;
    *(uint8_t*)0x7fff001fed85 = 0xf1;
    *(uint8_t*)0x7fff001fed84 = 0x20;
    *(uint8_t*)0x7fff001fed83 = 0x4c;
    *(uint8_t*)0x7fff001fed82 = 0x57;
    *(uint8_t*)0x7fff001fed81 = 0x43;
    *(uint64_t*)0x7fff001fed80 = v3854;

    // 0x180abaeeb: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x2b;
    *(uint8_t*)0x7fff001fed96 = 0x86;
    *(uint8_t*)0x7fff001fed95 = 0x66;
    *(uint8_t*)0x7fff001fed94 = 0x46;
    *(uint8_t*)0x7fff001fed93 = 0x7b;
    *(uint8_t*)0x7fff001fed92 = 0xf7;
    *(uint8_t*)0x7fff001fed91 = 0x3b;
    *(uint64_t*)0x7fff001fed90 = v3889;

    // 0x180abaf19: mov qword ptr [rsi + rdx], r9
    *(uint8_t*)0x180330fb7 = 0x0;
    *(uint8_t*)0x180330fb6 = 0x0;
    *(uint8_t*)0x180330fb5 = 0x0;
    *(uint8_t*)0x180330fb4 = 0x0;
    *(uint8_t*)0x180330fb3 = 0xd8;
    *(uint8_t*)0x180330fb2 = 0x6a;
    *(uint8_t*)0x180330fb1 = 0xd8;
    *(uint64_t*)0x180330fb0 = v3945;

    // 0x180abaf51: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v2818;

    // 0x180abaf85: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4083;

    // 0x180abafad: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2912;

    // 0x180abafcc: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xa7;
    *(uint8_t*)0x7fff001fedae = 0x4d;
    *(uint8_t*)0x7fff001fedad = 0x80;
    *(uint8_t*)0x7fff001fedac = 0xaa;
    *(uint8_t*)0x7fff001fedab = 0x9c;
    *(uint8_t*)0x7fff001fedaa = 0x75;
    *(uint8_t*)0x7fff001feda9 = 0x68;
    *(uint64_t*)0x7fff001feda8 = v4167;

    // 0x180abafda: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t288;
    *(uint8_t*)0x7fff001fee0e = t289;
    *(uint8_t*)0x7fff001fee0d = t290;
    *(uint8_t*)0x7fff001fee0c = t291;
    *(uint8_t*)0x7fff001fee0b = t292;
    *(uint8_t*)0x7fff001fee0a = t293;
    *(uint8_t*)0x7fff001fee09 = t294;
    *(uint64_t*)0x7fff001fee08 = v4184;

    // 0x180abb0c6: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t295;
    *(uint8_t*)0x7fff001fedd6 = t296;
    *(uint8_t*)0x7fff001fedd5 = t297;
    *(uint8_t*)0x7fff001fedd4 = t298;
    *(uint8_t*)0x7fff001fedd3 = t299;
    *(uint8_t*)0x7fff001fedd2 = t300;
    *(uint8_t*)0x7fff001fedd1 = t301;
    *(uint64_t*)0x7fff001fedd0 = v4459;

    // 0x180abb0cd: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0xc9;
    *(uint8_t*)0x7fff001fedb6 = 0x88;
    *(uint8_t*)0x7fff001fedb5 = 0x44;
    *(uint8_t*)0x7fff001fedb4 = 0x5d;
    *(uint8_t*)0x7fff001fedb3 = 0xb3;
    *(uint8_t*)0x7fff001fedb2 = 0x3c;
    *(uint8_t*)0x7fff001fedb1 = 0x4f;
    *(uint64_t*)0x7fff001fedb0 = v4474;

    // 0x180abb11d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd9cbe92a5d66feef;

    // 0x180abb12a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4588;

    // 0x180abb1f3: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4818;

    // 0x180abb23d: cmp r11, rax
    *(bytes<0>*)<sym> = t302;

    // 0x180abb248: movzx eax, bl
    *(bytes<0>*)<sym> = t303;
    *(bytes<0>*)<sym> = t304;

    // 0x180abb24b: and ecx, eax
    *(bytes<0>*)<sym> = t305;

    // 0x180abb250: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t306;
    *(uint8_t*)0x7fff001fee26 = t307;
    *(uint8_t*)0x7fff001fee25 = t308;
    *(uint8_t*)0x7fff001fee24 = t309;
    *(uint8_t*)0x7fff001fee23 = t310;
    *(uint8_t*)0x7fff001fee22 = t311;
    *(uint8_t*)0x7fff001fee21 = t312;
    *(uint64_t*)0x7fff001fee20 = v4928;

    // 0x180abb280: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t313;
    *(uint8_t*)0x7fff001fedce = t314;
    *(uint8_t*)0x7fff001fedcd = t315;
    *(uint8_t*)0x7fff001fedcc = t316;
    *(uint8_t*)0x7fff001fedcb = t317;
    *(uint8_t*)0x7fff001fedca = t318;
    *(uint8_t*)0x7fff001fedc9 = t319;
    *(uint64_t*)0x7fff001fedc8 = v4997;

    // 0x180abb34c: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x6c;

    // 0x180abb35a: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x180abb36f: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5285;

    // 0x180abb3bb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd15a55356e6c5c21;

    // 0x180abb3fb: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5443;

    // 0x180abb4cf: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5705;

    // 0x180abb52f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x131264b3d6a114c;

    // 0x180abb617: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t320;
    *(uint8_t*)0x7fff001fee46 = t321;
    *(uint8_t*)0x7fff001fee45 = t322;
    *(uint8_t*)0x7fff001fee44 = t323;
    *(uint8_t*)0x7fff001fee43 = t324;
    *(uint8_t*)0x7fff001fee42 = t325;
    *(uint8_t*)0x7fff001fee41 = t326;
    *(uint64_t*)0x7fff001fee40 = v5974;

    // 0x180abb61b: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t327;
    *(uint8_t*)0x7fff001fee7e = t328;
    *(uint8_t*)0x7fff001fee7d = t329;
    *(uint8_t*)0x7fff001fee7c = t330;
    *(uint8_t*)0x7fff001fee7b = t331;
    *(uint8_t*)0x7fff001fee7a = t332;
    *(uint8_t*)0x7fff001fee79 = t333;
    *(uint64_t*)0x7fff001fee78 = v6151;

    // 0x180abb623: mov edx, r8d
    *(bytes<0>*)<sym> = t334;

    // 0x180abb632: and esi, r13d
    *(bytes<0>*)<sym> = t335;

    // 0x180abb63a: and edi, esi
    *(bytes<0>*)<sym> = t336;

    // 0x180abb64d: and edi, 1
    *(bytes<0>*)<sym> = t337;

    // 0x180abb65a: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t338;
    *(uint8_t*)0x7fff001feebe = t339;
    *(uint8_t*)0x7fff001feebd = t340;
    *(uint8_t*)0x7fff001feebc = t341;
    *(uint8_t*)0x7fff001feebb = t342;
    *(uint8_t*)0x7fff001feeba = t343;
    *(uint8_t*)0x7fff001feeb9 = t344;
    *(uint64_t*)0x7fff001feeb8 = v6262;

    // 0x180abb6d9: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t345;
    *(uint8_t*)0x7fff001feec6 = t346;
    *(uint8_t*)0x7fff001feec5 = t347;
    *(uint8_t*)0x7fff001feec4 = t348;
    *(uint8_t*)0x7fff001feec3 = t349;
    *(uint8_t*)0x7fff001feec2 = t350;
    *(uint8_t*)0x7fff001feec1 = t351;
    *(uint64_t*)0x7fff001feec0 = v6437;

    // 0x180abb740: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t352;
    *(uint8_t*)0x7fff001fef0e = t353;
    *(uint8_t*)0x7fff001fef0d = t354;
    *(uint8_t*)0x7fff001fef0c = t355;
    *(uint8_t*)0x7fff001fef0b = t356;
    *(uint8_t*)0x7fff001fef0a = t357;
    *(uint8_t*)0x7fff001fef09 = t358;
    *(uint64_t*)0x7fff001fef08 = v6594;

    // 0x180abb7ab: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xd8;
    *(uint8_t*)0x7fff001fefb2 = 0x6a;
    *(uint8_t*)0x7fff001fefb1 = 0xd8;
    *(uint64_t*)0x7fff001fefb0 = v6727;

    // 0x180abb7ea: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t359;
    *(uint8_t*)0x7fff001fefde = t360;
    *(uint8_t*)0x7fff001fefdd = t361;
    *(uint8_t*)0x7fff001fefdc = t362;
    *(uint8_t*)0x7fff001fefdb = t363;
    *(uint8_t*)0x7fff001fefda = t364;
    *(uint8_t*)0x7fff001fefd9 = t365;
    *(uint64_t*)0x7fff001fefd8 = v6794;

    // 0x1803af2fd: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xf3;
    *(uint64_t*)0x7fff001fee38 = 0x1803af302;

    // 0x1803af30a: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xf3;
    *(uint64_t*)0x7fff001feff8 = 0x1803af30f;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t366;
    *(uint8_t*)0x7fff001feff6 = t367;
    *(uint8_t*)0x7fff001feff5 = t368;
    *(uint8_t*)0x7fff001feff4 = t369;
    *(uint8_t*)0x7fff001feff3 = t370;
    *(uint8_t*)0x7fff001feff2 = t371;
    *(uint8_t*)0x7fff001feff1 = t372;
    *(uint64_t*)0x7fff001feff0 = v7083;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t373;
    *(uint8_t*)0x7fff001fefee = t374;
    *(uint8_t*)0x7fff001fefed = t375;
    *(uint8_t*)0x7fff001fefec = t376;
    *(uint8_t*)0x7fff001fefeb = t377;
    *(uint8_t*)0x7fff001fefea = t378;
    *(uint8_t*)0x7fff001fefe9 = t379;
    *(uint64_t*)0x7fff001fefe8 = v7041;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t380;
    *(uint8_t*)0x7fff001fefe6 = t381;
    *(uint8_t*)0x7fff001fefe5 = t382;
    *(uint8_t*)0x7fff001fefe4 = t383;
    *(uint8_t*)0x7fff001fefe3 = t384;
    *(uint8_t*)0x7fff001fefe2 = t385;
    *(uint8_t*)0x7fff001fefe1 = t386;
    *(uint64_t*)0x7fff001fefe0 = v7075;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7069;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t387;
```
