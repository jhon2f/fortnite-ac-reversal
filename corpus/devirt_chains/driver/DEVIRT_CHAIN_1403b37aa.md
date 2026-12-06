# Devirtualized pseudocode — chain driver_1403b37aa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b37aa` |
| seed | `0xc80b8a176f778a3f` |
| insns_emulated | `4000` |
| expected_insns | `926` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1788` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 874 |
| raw mem_writes | 7103 |
| stmts after lifting | 7977 |
| constant-only writes before fold | 7187 |
| constant-only writes after fold  | 7187 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 6585 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x178a
```

## CSE common sub-expressions

```
    t1 = (v2807 - v2792)
    t2 = (v2809 - v2798)
    t3 = (v2847 + v2839)
    t4 = (v2798 + v2792)
    t5 = (v2989 + v2985)
    t6 = (v3336 - v3410)
    t7 = (v3403 + v3412)
    t8 = (v3420 - v3394)
    t9 = (v3436 + v3428)
   t10 = (v3454 - v3452)
   t11 = (v3464 + v3456)
   t12 = (v3476 + v3412)
   t13 = (v3501 - v3394)
   t14 = (v3564 + v3556)
   t15 = (v3452 + v3410)
   t16 = (v4135 - v4126)
   t17 = (v4145 + v4137)
   t18 = concat(extract<63:8>(v4137), 0x1)
   t19 = (v4126 + v4170)
   t20 = (v4172 + v4166)
   t21 = (v4133 - v4201)
   t22 = (v4216 + v4208)
   t23 = (v4201 + v4170)
   t24 = (v4238 + v4226)
   t25 = (v4680 ^ v4676)
   t26 = (v4682 * v4676)
   t27 = (v4693 >> 0x3c)
   t28 = (v4702 >> 0x20)
   t29 = (v4704 >> (zext<64>(extract<7:0>(v4695)) & 0x3f))
   t30 = (v4711 ^ v4689)
   t31 = (v4727 ^ v4725)
   t32 = (v4729 * v4725)
   t33 = (v4740 >> 0x3c)
   t34 = (v4749 >> 0x20)
   t35 = (v4751 >> (zext<64>(extract<7:0>(v4742)) & 0x3f))
   t36 = (v4718 * v4676)
   t37 = (v4758 ^ v4736)
   t38 = (v4769 * v4725)
   t39 = (v4765 ^ v4776)
   t40 = (v4789 ^ v4787)
   t41 = (v4791 * v4787)
   t42 = (v4802 >> 0x3c)
   t43 = (v4811 >> 0x20)
   t44 = (v4813 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
   t45 = (v4827 ^ v4780)
   t46 = (v4820 ^ v4798)
   t47 = (v4836 * v4787)
   t48 = (v4843 ^ v4776)
   t49 = (v4854 ^ v4847)
   t50 = (v4856 | v4829)
   t51 = (v4872 ^ v4870)
   t52 = (v4874 * v4870)
   t53 = (v4885 >> 0x3c)
   t54 = (v4894 >> 0x20)
   t55 = (v4896 >> (zext<64>(extract<7:0>(v4887)) & 0x3f))
   t56 = (v4903 ^ v4881)
   t57 = (v4910 * v4870)
   t58 = (v4917 ^ v4776)
   t59 = (v4928 ^ v4921)
   t60 = (v4930 | v4863)
   t61 = concat(0x0, ((v5015 == 1) ? 0x1 : 0x0))
   t62 = (v5021 ^ v5019)
   t63 = (v5023 * v5019)
   t64 = (v5034 >> 0x3c)
   t65 = (v5043 >> 0x20)
   t66 = (v5045 >> (zext<64>(extract<7:0>(v5036)) & 0x3f))
   t67 = (v5052 ^ v5030)
   t68 = (v5066 * v5019)
   t69 = (v5073 ^ v4776)
   t70 = (v5113 + v5105)
   t71 = (v5137 ^ v5135)
   t72 = (v5139 * v5135)
   t73 = (v5150 >> 0x3c)
   t74 = (v5159 >> 0x20)
   t75 = (v5161 >> (zext<64>(extract<7:0>(v5152)) & 0x3f))
   t76 = (v5168 ^ v5146)
   t77 = (v5184 ^ v5182)
   t78 = (v5186 * v5182)
   t79 = (v5197 >> 0x3c)
   t80 = (v5206 >> 0x20)
   t81 = (v5208 >> (zext<64>(extract<7:0>(v5199)) & 0x3f))
   t82 = (v5175 * v5135)
   t83 = (v5215 ^ v5193)
   t84 = (v5226 * v5182)
   t85 = (v5233 ^ v5222)
   t86 = (v5246 ^ v5244)
   t87 = (v5248 * v5244)
   t88 = (v5259 >> 0x3c)
   t89 = (v5268 >> 0x20)
   t90 = (v5270 >> (zext<64>(extract<7:0>(v5261)) & 0x3f))
   t91 = (v5284 ^ v5237)
   t92 = (v5277 ^ v5255)
   t93 = (v5293 * v5244)
   t94 = (v5300 ^ v5222)
   t95 = (v5311 ^ v5304)
   t96 = (v5313 | v5286)
   t97 = (v5329 ^ v5327)
   t98 = (v5331 * v5327)
   t99 = (v5342 >> 0x3c)
  t100 = (v5351 >> 0x20)
  t101 = (v5353 >> (zext<64>(extract<7:0>(v5344)) & 0x3f))
  t102 = (v5360 ^ v5338)
  t103 = (v5367 * v5327)
  t104 = (v5374 ^ v5222)
  t105 = (v5385 ^ v5378)
  t106 = (v5387 | v5320)
  t107 = concat(0x0, ((v5444 == 1) ? 0x1 : 0x0))
  t108 = (v5456 ^ v5454)
  t109 = (v5458 * v5454)
  t110 = (v5469 >> 0x3c)
  t111 = (v5478 >> 0x20)
  t112 = (v5480 >> (zext<64>(extract<7:0>(v5471)) & 0x3f))
  t113 = (v5487 ^ v5465)
  t114 = (v5514 * v5454)
  t115 = (v5521 ^ v5222)
  t116 = (v5561 + v5553)
  t117 = -(v5790)
  t118 = (v6024 - v6017)
  t119 = (v6026 + v6034)
  t120 = (v6070 - v6066)
  t121 = (v6072 - v6017)
  t122 = (v6080 + v6034)
  t123 = (v6066 + v6017)
  t124 = (v6143 + v6135)
  t125 = concat(0x0, (0x1 | ((v5444 == 0) ? 0x1 : 0x0)))
  t126 = (v6205 * v6207)
  t127 = zext<?>(v6214)
  t128 = (v6215 * v6207)
  t129 = (v6221 * v6217)
  t130 = (v6223 + v6209)
  t131 = (v6235 * v6207)
  t132 = (v6217 * v6203)
  t133 = (v6241 + v6237)
  t134 = concat(extract<63:8>(v6515), 0x0)
  t135 = -(v6456)
  t136 = (v6990 - v6988)
  t137 = (v7000 + v6992)
  t138 = (v7048 - v7040)
  t139 = (v7058 + v7050)
  t140 = extract<63:56>(v2048)
  t141 = extract<55:48>(v2048)
  t142 = extract<47:40>(v2048)
  t143 = extract<39:32>(v2048)
  t144 = extract<31:24>(v2048)
  t145 = extract<23:16>(v2048)
  t146 = extract<15:8>(v2048)
  t147 = extract<63:56>(v2050)
  t148 = extract<55:48>(v2050)
  t149 = extract<47:40>(v2050)
  t150 = extract<39:32>(v2050)
  t151 = extract<31:24>(v2050)
  t152 = extract<23:16>(v2050)
  t153 = extract<15:8>(v2050)
  t154 = extract<63:56>(v2054)
  t155 = extract<55:48>(v2054)
  t156 = extract<47:40>(v2054)
  t157 = extract<39:32>(v2054)
  t158 = extract<31:24>(v2054)
  t159 = extract<23:16>(v2054)
  t160 = extract<15:8>(v2054)
  t161 = extract<63:56>(v2058)
  t162 = extract<55:48>(v2058)
  t163 = extract<47:40>(v2058)
  t164 = extract<39:32>(v2058)
  t165 = extract<31:24>(v2058)
  t166 = extract<23:16>(v2058)
  t167 = extract<15:8>(v2058)
  t168 = extract<63:56>(v2056)
  t169 = extract<55:48>(v2056)
  t170 = extract<47:40>(v2056)
  t171 = extract<39:32>(v2056)
  t172 = extract<31:24>(v2056)
  t173 = extract<23:16>(v2056)
  t174 = extract<15:8>(v2056)
  t175 = extract<63:56>(v2051)
  t176 = extract<55:48>(v2051)
  t177 = extract<47:40>(v2051)
  t178 = extract<39:32>(v2051)
  t179 = extract<31:24>(v2051)
  t180 = extract<23:16>(v2051)
  t181 = extract<15:8>(v2051)
  t182 = extract<63:56>(v2053)
  t183 = extract<55:48>(v2053)
  t184 = extract<47:40>(v2053)
  t185 = extract<39:32>(v2053)
  t186 = extract<31:24>(v2053)
  t187 = extract<23:16>(v2053)
  t188 = extract<15:8>(v2053)
  t189 = extract<63:56>(v2055)
  t190 = extract<55:48>(v2055)
  t191 = extract<47:40>(v2055)
  t192 = extract<39:32>(v2055)
  t193 = extract<31:24>(v2055)
  t194 = extract<23:16>(v2055)
  t195 = extract<15:8>(v2055)
  t196 = extract<63:56>(v2057)
  t197 = extract<55:48>(v2057)
  t198 = extract<47:40>(v2057)
  t199 = extract<39:32>(v2057)
  t200 = extract<31:24>(v2057)
  t201 = extract<23:16>(v2057)
  t202 = extract<15:8>(v2057)
  t203 = extract<63:56>(v2403)
  t204 = extract<55:48>(v2403)
  t205 = extract<47:40>(v2403)
  t206 = extract<39:32>(v2403)
  t207 = extract<31:24>(v2403)
  t208 = extract<23:16>(v2403)
  t209 = extract<15:8>(v2403)
  t210 = extract<63:56>(v2059)
  t211 = extract<55:48>(v2059)
  t212 = extract<47:40>(v2059)
  t213 = extract<39:32>(v2059)
  t214 = extract<31:24>(v2059)
  t215 = extract<23:16>(v2059)
  t216 = extract<15:8>(v2059)
  t217 = extract<63:56>(v2049)
  t218 = extract<55:48>(v2049)
  t219 = extract<47:40>(v2049)
  t220 = extract<39:32>(v2049)
  t221 = extract<31:24>(v2049)
  t222 = extract<23:16>(v2049)
  t223 = extract<15:8>(v2049)
  t224 = extract<63:56>(v2809)
  t225 = extract<55:48>(v2809)
  t226 = extract<47:40>(v2809)
  t227 = extract<39:32>(v2809)
  t228 = extract<31:24>(v2809)
  t229 = extract<23:16>(v2809)
  t230 = extract<15:8>(v2809)
  t231 = extract<63:56>(v2792)
  t232 = extract<55:48>(v2792)
  t233 = extract<47:40>(v2792)
  t234 = extract<39:32>(v2792)
  t235 = extract<31:24>(v2792)
  t236 = extract<23:16>(v2792)
  t237 = extract<15:8>(v2792)
  t238 = extract<63:56>(v3005)
  t239 = extract<55:48>(v3005)
  t240 = extract<47:40>(v3005)
  t241 = extract<39:32>(v3005)
  t242 = extract<31:24>(v3005)
  t243 = extract<23:16>(v3005)
  t244 = extract<15:8>(v3005)
  t245 = extract<63:56>(v3018)
  t246 = extract<55:48>(v3018)
  t247 = extract<47:40>(v3018)
  t248 = extract<39:32>(v3018)
  t249 = extract<31:24>(v3018)
  t250 = extract<23:16>(v3018)
  t251 = extract<15:8>(v3018)
  t252 = extract<63:56>(v3031)
  t253 = extract<55:48>(v3031)
  t254 = extract<47:40>(v3031)
  t255 = extract<39:32>(v3031)
  t256 = extract<31:24>(v3031)
  t257 = extract<23:16>(v3031)
  t258 = extract<15:8>(v3031)
  t259 = extract<63:56>(v3044)
  t260 = extract<55:48>(v3044)
  t261 = extract<47:40>(v3044)
  t262 = extract<39:32>(v3044)
  t263 = extract<31:24>(v3044)
  t264 = extract<23:16>(v3044)
  t265 = extract<15:8>(v3044)
  t266 = extract<63:56>(v3072)
  t267 = extract<55:48>(v3072)
  t268 = extract<47:40>(v3072)
  t269 = extract<39:32>(v3072)
  t270 = extract<31:24>(v3072)
  t271 = extract<23:16>(v3072)
  t272 = extract<15:8>(v3072)
  t273 = extract<63:56>(v3098)
  t274 = extract<55:48>(v3098)
  t275 = extract<47:40>(v3098)
  t276 = extract<39:32>(v3098)
  t277 = extract<31:24>(v3098)
  t278 = extract<23:16>(v3098)
  t279 = extract<15:8>(v3098)
  t280 = extract<63:56>(v3111)
  t281 = extract<55:48>(v3111)
  t282 = extract<47:40>(v3111)
  t283 = extract<39:32>(v3111)
  t284 = extract<31:24>(v3111)
  t285 = extract<23:16>(v3111)
  t286 = extract<15:8>(v3111)
  t287 = extract<63:56>(v3124)
  t288 = extract<55:48>(v3124)
  t289 = extract<47:40>(v3124)
  t290 = extract<39:32>(v3124)
  t291 = extract<31:24>(v3124)
  t292 = extract<23:16>(v3124)
  t293 = extract<15:8>(v3124)
  t294 = extract<63:56>(v4180)
  t295 = extract<55:48>(v4180)
  t296 = extract<47:40>(v4180)
  t297 = extract<39:32>(v4180)
  t298 = extract<31:24>(v4180)
  t299 = extract<23:16>(v4180)
  t300 = extract<15:8>(v4180)
  t301 = extract<63:56>(v4280)
  t302 = extract<55:48>(v4280)
  t303 = extract<47:40>(v4280)
  t304 = extract<39:32>(v4280)
  t305 = extract<31:24>(v4280)
  t306 = extract<23:16>(v4280)
  t307 = extract<15:8>(v4280)
  t308 = extract<63:56>(v5077)
  t309 = extract<55:48>(v5077)
  t310 = extract<47:40>(v5077)
  t311 = extract<39:32>(v5077)
  t312 = extract<31:24>(v5077)
  t313 = extract<23:16>(v5077)
  t314 = extract<15:8>(v5077)
  t315 = ((v5444 == 0) ? 0x1 : 0x0)
  t316 = extract<63:56>(v5525)
  t317 = extract<55:48>(v5525)
  t318 = extract<47:40>(v5525)
  t319 = extract<39:32>(v5525)
  t320 = extract<31:24>(v5525)
  t321 = extract<23:16>(v5525)
  t322 = extract<15:8>(v5525)
  t323 = extract<63:56>(v6168)
  t324 = extract<55:48>(v6168)
  t325 = extract<47:40>(v6168)
  t326 = extract<39:32>(v6168)
  t327 = extract<31:24>(v6168)
  t328 = extract<23:16>(v6168)
  t329 = extract<15:8>(v6168)
  t330 = (0x1 | ((v5444 == 0) ? 0x1 : 0x0))
  t331 = zext<?>(v6213)
  t332 = extract<63:56>(v6437)
  t333 = extract<55:48>(v6437)
  t334 = extract<47:40>(v6437)
  t335 = extract<39:32>(v6437)
  t336 = extract<31:24>(v6437)
  t337 = extract<23:16>(v6437)
  t338 = extract<15:8>(v6437)
  t339 = extract<63:56>(v6007)
  t340 = extract<55:48>(v6007)
  t341 = extract<47:40>(v6007)
  t342 = extract<39:32>(v6007)
  t343 = extract<31:24>(v6007)
  t344 = extract<23:16>(v6007)
  t345 = extract<15:8>(v6007)
  t346 = extract<63:56>(v6618)
  t347 = extract<55:48>(v6618)
  t348 = extract<47:40>(v6618)
  t349 = extract<39:32>(v6618)
  t350 = extract<31:24>(v6618)
  t351 = extract<23:16>(v6618)
  t352 = extract<15:8>(v6618)
  t353 = extract<63:56>(v6257)
  t354 = extract<55:48>(v6257)
  t355 = extract<47:40>(v6257)
  t356 = extract<39:32>(v6257)
  t357 = extract<31:24>(v6257)
  t358 = extract<23:16>(v6257)
  t359 = extract<15:8>(v6257)
  t360 = extract<63:56>(v6742)
  t361 = extract<55:48>(v6742)
  t362 = extract<47:40>(v6742)
  t363 = extract<39:32>(v6742)
  t364 = extract<31:24>(v6742)
  t365 = extract<23:16>(v6742)
  t366 = extract<15:8>(v6742)
  t367 = extract<63:56>(v7295)
  t368 = extract<55:48>(v7295)
  t369 = extract<47:40>(v7295)
  t370 = extract<39:32>(v7295)
  t371 = extract<31:24>(v7295)
  t372 = extract<23:16>(v7295)
  t373 = extract<15:8>(v7295)
  t374 = extract<63:56>(v7330)
  t375 = extract<55:48>(v7330)
  t376 = extract<47:40>(v7330)
  t377 = extract<39:32>(v7330)
  t378 = extract<31:24>(v7330)
  t379 = extract<23:16>(v7330)
  t380 = extract<15:8>(v7330)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401d2398: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141dbfa8e: mov rbp, rsp
    rbp = v2770;

    // 0x141dbfa98: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141dbfaa0: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141dbfabc: mov rdi, r14
    rdi = v2805;

    // 0x141dbfabf: sub rdi, rsi
    rdi = t1;

    // 0x141dbfaca: sub rdi, rax
    rdi = t2;

    // 0x141dbfad7: add r8, rdi
    r8 = t3;

    // 0x141dbfafd: mov rdx, rcx
    rdx = v2888;

    // 0x141dbfb1a: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141dbfb3b: mov rdi, rcx
    rdi = v2963;

    // 0x141dbfb3e: or rdi, rdx
    rdi = v2976;

    // 0x141dbfb41: imul r8, rdi
    r8 = v2849;

    // 0x141dbfb45: add rax, rsi
    rax = t4;

    // 0x141dbfb48: add rax, r8
    rax = t5;

    // 0x141dbfb4b: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141dbfb54: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141dbfb5d: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141dbfb66: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141dbfb75: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141dbfb81: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141dbfb89: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141dbfb95: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141dbfba4: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141dbfbb0: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141dbfbbf: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141dbfbf0: mov rax, r14
    rax = v2805;

    // 0x141dbfc06: imul rbx, rdi
    rbx = v3181;

    // 0x141dbfc45: mov rdi, r9
    rdi = v3246;

    // 0x141dbfc52: mov r12, rdi
    r12 = v3250;

    // 0x141dbfc6c: mov r8, rsi
    r8 = v3289;

    // 0x141dbfc72: add r15, r13
    r15 = v3302;

    // 0x141dbfc85: mov r13, rdx
    r13 = v3070;

    // 0x141dbfc96: add r10, r12
    r10 = v3357;

    // 0x141dbfcc8: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2792;

    // 0x141dbfccc: sub r13, rcx
    r13 = t6;

    // 0x141dbfccf: add r10, r13
    r10 = t7;

    // 0x141dbfcd2: sub r10, rbx
    r10 = t8;

    // 0x141dbfcdf: add r15, r10
    r15 = t9;

    // 0x141dbfce2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2920;

    // 0x141dbfcea: lea r10, [rbx + r15]
    r10 = v3394;

    // 0x141dbfcee: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2809;

    // 0x141dbfcf2: sub rdx, r10
    rdx = t10;

    // 0x141dbfcff: add r12, rdx
    r12 = t11;

    // 0x141dbfd1f: add rdx, r13
    rdx = t12;

    // 0x141dbfd22: sub rdx, rbx
    rdx = t13;

    // 0x141dbfd29: mov rbx, r8
    rbx = v3300;

    // 0x141dbfd30: add rdx, rax
    rdx = v3509;

    // 0x141dbfd33: sub rdx, r15
    rdx = v3534;

    // 0x141dbfd36: mov r13, qword ptr [rbp - 0x20]
    r13 = v2888;

    // 0x141dbfd3e: sub rdx, r12
    rdx = v3542;

    // 0x141dbfd4b: add rax, rdx
    rax = t14;

    // 0x141dbfd4e: add r10, rcx
    r10 = t15;

    // 0x141dbfd51: add r10, r12
    r10 = v3574;

    // 0x141dbfd54: mov r8, qword ptr [rbp - 0x10]
    r8 = v3224;

    // 0x141dbfd5c: add r10, rax
    r10 = v3582;

    // 0x141dbfd97: mov r15, rsi
    r15 = v3446;

    // 0x141dbfd9e: add rax, rdx
    rax = v3610;

    // 0x141dbfda4: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3057;

    // 0x141dbfddf: add rdx, rsi
    rdx = v3725;

    // 0x141dbfde6: sub rdx, r10
    rdx = v3733;

    // 0x141dbfdf9: add rax, r10
    rax = v3763;

    // 0x141dbfe00: mov r13, r8
    r13 = v3590;

    // 0x141dbfe03: add rax, rcx
    rax = v3771;

    // 0x141dbfe0b: mov rsi, r12
    rsi = v3606;

    // 0x141dbfe16: mov r9, r12
    r9 = v3606;

    // 0x141dbfe44: mov rdx, rcx
    rdx = v3880;

    // 0x141dbfe4b: or rsi, rdx
    rsi = v3890;

    // 0x141dbfe8e: or rcx, rdx
    rcx = v3999;

    // 0x141dbfe91: mov rsi, rcx
    rsi = v4006;

    // 0x141dbfeae: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3070;

    // 0x141dbfeb2: sub rcx, rsi
    rcx = v4034;

    // 0x141dbfeb5: mov r8, rsi
    r8 = v4013;

    // 0x141dbfed3: sub rsi, rdx
    rsi = v4074;

    // 0x141dbfee7: add rdi, r8
    rdi = v4044;

    // 0x141dbfeea: add rdi, rdx
    rdi = v4082;

    // 0x141dbfefa: mov r10, qword ptr [rbp - 0x28]
    r10 = v2809;

    // 0x141dbfefe: mov rcx, r10
    rcx = v4133;

    // 0x141dbff01: sub rcx, rsi
    rcx = t16;

    // 0x141dbff0e: add rdx, rcx
    rdx = t17;

    // 0x141dbff11: mov cl, byte ptr [rbp - 1]
    rcx = t18;

    // 0x141dbff14: or cl, r13b
    rcx = t18;

    // 0x141dbff1a: imul rdx, rcx
    rdx = v4147;

    // 0x141dbff1e: mov r8, qword ptr [rbp - 0x30]
    r8 = v2792;

    // 0x141dbff22: add rsi, r8
    rsi = t19;

    // 0x141dbff25: add rsi, rdx
    rsi = t20;

    // 0x141dbff3c: sub r10, rdx
    r10 = t21;

    // 0x141dbff49: add rsi, r10
    rsi = t22;

    // 0x141dbff4c: imul rsi, rcx
    rsi = v4218;

    // 0x141dbff50: add rdx, r8
    rdx = t23;

    // 0x141dbff53: mov rbx, rdx
    rbx = v4230;

    // 0x141dbff60: mov r8, r12
    r8 = v3606;

    // 0x141dbff63: xor r8, rdx
    r8 = v4240;

    // 0x141dbff6a: mov rcx, r8
    rcx = v4251;

    // 0x141dbff71: mov r10, r8
    r10 = v4251;

    // 0x141dbff7b: add rbx, rsi
    rbx = t24;

    // 0x141dbff8c: mov r15, r10
    r15 = v4306;

    // 0x141dbff99: mov r8, r12
    r8 = v3606;

    // 0x141dbff9c: xor r8, rsi
    r8 = v4312;

    // 0x141dbffa3: mov rcx, r8
    rcx = v4323;

    // 0x141dbffaa: mov rdx, r8
    rdx = v4323;

    // 0x141dbffc1: mov r10, r12
    r10 = v3606;

    // 0x141dbffc4: xor r10, r9
    r10 = v4359;

    // 0x141dbffcb: mov rcx, r10
    rcx = v4370;

    // 0x141dbffd2: mov r8, r10
    r8 = v4370;

    // 0x141dbfff4: mov r9, r12
    r9 = v3606;

    // 0x141dbfffe: xor r9, rsi
    r9 = v4421;

    // 0x141dc0005: mov rcx, r9
    rcx = v4443;

    // 0x141dc000c: mov r10, r9
    r10 = v4443;

    // 0x141dc007e: mov r9, r12
    r9 = v3606;

    // 0x141dc0081: xor r9, r8
    r9 = v4597;

    // 0x141dc0088: mov rcx, r9
    rcx = v4608;

    // 0x141dc008f: mov r10, r9
    r10 = v4608;

    // 0x141dc00c7: mov r15, qword ptr [rbp - 0x38]
    r15 = v3031;

    // 0x141dc00cb: mov rdx, r15
    rdx = v4678;

    // 0x141dc00ce: xor rdx, r10
    rdx = t25;

    // 0x141dc00d1: imul rdx, r10
    rdx = t26;

    // 0x141dc00d5: mov rcx, rdx
    rcx = v4689;

    // 0x141dc00d8: shr rcx, 0x3c
    rcx = t27;

    // 0x141dc00dc: mov r8, rdx
    r8 = v4689;

    // 0x141dc00df: shr r8, 0x20
    r8 = t28;

    // 0x141dc00e3: shr r8, cl
    r8 = t29;

    // 0x141dc00e6: xor r8, rdx
    r8 = t30;

    // 0x141dc00f3: mov rbx, r15
    rbx = v4678;

    // 0x141dc00f6: xor rbx, r9
    rbx = t31;

    // 0x141dc00f9: imul rbx, r9
    rbx = t32;

    // 0x141dc00fd: mov rcx, rbx
    rcx = v4736;

    // 0x141dc0100: shr rcx, 0x3c
    rcx = t33;

    // 0x141dc0104: mov rdx, rbx
    rdx = v4736;

    // 0x141dc0107: shr rdx, 0x20
    rdx = t34;

    // 0x141dc010b: shr rdx, cl
    rdx = t35;

    // 0x141dc010e: imul r8, r10
    r8 = t36;

    // 0x141dc0112: xor rdx, rbx
    rdx = t37;

    // 0x141dc0115: imul rdx, r9
    rdx = t38;

    // 0x141dc0119: xor r8, rdx
    r8 = t39;

    // 0x141dc0126: mov r10, r15
    r10 = v4678;

    // 0x141dc0129: xor r10, r9
    r10 = t40;

    // 0x141dc012c: imul r10, r9
    r10 = t41;

    // 0x141dc0130: mov rcx, r10
    rcx = v4798;

    // 0x141dc0133: shr rcx, 0x3c
    rcx = t42;

    // 0x141dc0137: mov rbx, r10
    rbx = v4798;

    // 0x141dc013a: shr rbx, 0x20
    rbx = t43;

    // 0x141dc013e: shr rbx, cl
    rbx = t44;

    // 0x141dc014b: xor rcx, r8
    rcx = t45;

    // 0x141dc014e: xor rbx, r10
    rbx = t46;

    // 0x141dc0151: imul rbx, r9
    rbx = t47;

    // 0x141dc0155: xor rbx, rdx
    rbx = t48;

    // 0x141dc0162: xor r10, rbx
    r10 = t49;

    // 0x141dc0165: or r10, rcx
    r10 = t50;

    // 0x141dc0172: mov r9, r15
    r9 = v4678;

    // 0x141dc0175: xor r9, r8
    r9 = t51;

    // 0x141dc0178: imul r9, r8
    r9 = t52;

    // 0x141dc017c: mov rcx, r9
    rcx = v4881;

    // 0x141dc017f: shr rcx, 0x3c
    rcx = t53;

    // 0x141dc0183: mov rbx, r9
    rbx = v4881;

    // 0x141dc0186: shr rbx, 0x20
    rbx = t54;

    // 0x141dc018a: shr rbx, cl
    rbx = t55;

    // 0x141dc018d: xor rbx, r9
    rbx = t56;

    // 0x141dc0190: imul rbx, r8
    rbx = t57;

    // 0x141dc0194: xor rbx, rdx
    rbx = t58;

    // 0x141dc01a1: xor rcx, rbx
    rcx = t59;

    // 0x141dc01af: mov r14, r11
    r14 = v2794;

    // 0x141dc01be: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2920;

    // 0x141dc01d3: sub r8, rsi
    r8 = v4989;

    // 0x141dc01dd: or rcx, r10
    rcx = t60;

    // 0x141dc01e0: sete r13b
    r13 = t61;

    // 0x141dc01ee: mov r10, r15
    r10 = v4678;

    // 0x141dc01f1: xor r10, r9
    r10 = t62;

    // 0x141dc01f4: imul r10, r9
    r10 = t63;

    // 0x141dc01f8: mov rcx, r10
    rcx = v5030;

    // 0x141dc01fb: shr rcx, 0x3c
    rcx = t64;

    // 0x141dc01ff: mov r11, r10
    r11 = v5030;

    // 0x141dc0202: shr r11, 0x20
    r11 = t65;

    // 0x141dc0206: shr r11, cl
    r11 = t66;

    // 0x141dc020c: xor r11, r10
    r11 = t67;

    // 0x141dc020f: imul r11, r9
    r11 = t68;

    // 0x141dc0213: xor r11, rdx
    r11 = t69;

    // 0x141dc021d: add r8, rsi
    r8 = v4937;

    // 0x141dc0220: mov rcx, r11
    rcx = v5077;

    // 0x141dc0223: sub rcx, r8
    rcx = v5103;

    // 0x141dc0230: add rbx, rcx
    rbx = t70;

    // 0x141dc0237: add rbx, r8
    rbx = v5095;

    // 0x141dc0244: mov r8, r15
    r8 = v4678;

    // 0x141dc0247: xor r8, rsi
    r8 = t71;

    // 0x141dc024a: imul r8, rsi
    r8 = t72;

    // 0x141dc024e: mov rcx, r8
    rcx = v5146;

    // 0x141dc0251: shr rcx, 0x3c
    rcx = t73;

    // 0x141dc0255: mov rdx, r8
    rdx = v5146;

    // 0x141dc0258: shr rdx, 0x20
    rdx = t74;

    // 0x141dc025c: shr rdx, cl
    rdx = t75;

    // 0x141dc025f: xor rdx, r8
    rdx = t76;

    // 0x141dc026c: mov r10, r15
    r10 = v4678;

    // 0x141dc026f: xor r10, r9
    r10 = t77;

    // 0x141dc0272: imul r10, r9
    r10 = t78;

    // 0x141dc0276: mov rcx, r10
    rcx = v5193;

    // 0x141dc0279: shr rcx, 0x3c
    rcx = t79;

    // 0x141dc027d: mov r8, r10
    r8 = v5193;

    // 0x141dc0280: shr r8, 0x20
    r8 = t80;

    // 0x141dc0284: shr r8, cl
    r8 = t81;

    // 0x141dc0287: imul rdx, rsi
    rdx = t82;

    // 0x141dc028b: xor r8, r10
    r8 = t83;

    // 0x141dc028e: imul r8, r9
    r8 = t84;

    // 0x141dc0292: xor r8, rdx
    r8 = t85;

    // 0x141dc029f: mov r9, r15
    r9 = v4678;

    // 0x141dc02a2: xor r9, rsi
    r9 = t86;

    // 0x141dc02a5: imul r9, rsi
    r9 = t87;

    // 0x141dc02a9: mov rcx, r9
    rcx = v5255;

    // 0x141dc02ac: shr rcx, 0x3c
    rcx = t88;

    // 0x141dc02b0: mov r10, r9
    r10 = v5255;

    // 0x141dc02b3: shr r10, 0x20
    r10 = t89;

    // 0x141dc02b7: shr r10, cl
    r10 = t90;

    // 0x141dc02c4: xor rcx, r8
    rcx = t91;

    // 0x141dc02c7: xor r10, r9
    r10 = t92;

    // 0x141dc02ca: imul r10, rsi
    r10 = t93;

    // 0x141dc02ce: xor r10, rdx
    r10 = t94;

    // 0x141dc02db: xor r8, r10
    r8 = t95;

    // 0x141dc02de: or r8, rcx
    r8 = t96;

    // 0x141dc02eb: mov r9, r15
    r9 = v4678;

    // 0x141dc02ee: xor r9, rsi
    r9 = t97;

    // 0x141dc02f1: imul r9, rsi
    r9 = t98;

    // 0x141dc02f5: mov rcx, r9
    rcx = v5338;

    // 0x141dc02f8: shr rcx, 0x3c
    rcx = t99;

    // 0x141dc02fc: mov r10, r9
    r10 = v5338;

    // 0x141dc02ff: shr r10, 0x20
    r10 = t100;

    // 0x141dc0303: shr r10, cl
    r10 = t101;

    // 0x141dc0306: xor r10, r9
    r10 = t102;

    // 0x141dc0309: imul r10, rsi
    r10 = t103;

    // 0x141dc030d: xor r10, rdx
    r10 = t104;

    // 0x141dc031a: xor rcx, r10
    rcx = t105;

    // 0x141dc031d: mov r10, qword ptr [rbp - 0x20]
    r10 = v2888;

    // 0x141dc0331: sub rsi, rbx
    rsi = v5405;

    // 0x141dc0343: or rcx, r8
    rcx = t106;

    // 0x141dc0346: sete r9b
    r9 = t107;

    // 0x141dc034a: mov r11, r9
    r11 = v5446;

    // 0x141dc035b: mov r9, r15
    r9 = v4678;

    // 0x141dc035e: xor r9, r8
    r9 = t108;

    // 0x141dc0361: imul r9, r8
    r9 = t109;

    // 0x141dc0365: mov rcx, r9
    rcx = v5465;

    // 0x141dc0368: shr rcx, 0x3c
    rcx = t110;

    // 0x141dc036c: mov r15, r9
    r15 = v5465;

    // 0x141dc036f: shr r15, 0x20
    r15 = t111;

    // 0x141dc0373: shr r15, cl
    r15 = t112;

    // 0x141dc0387: xor r15, r9
    r15 = t113;

    // 0x141dc038a: imul r15, r8
    r15 = t114;

    // 0x141dc038e: xor r15, rdx
    r15 = t115;

    // 0x141dc0395: mov rcx, r15
    rcx = v5525;

    // 0x141dc0398: sub rcx, rbx
    rcx = v5543;

    // 0x141dc039b: sub rcx, rsi
    rcx = v5545;

    // 0x141dc03a8: add rax, rcx
    rax = t116;

    // 0x141dc03ae: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3224;

    // 0x141dc03b4: mov r8, qword ptr [rbp - 0x40]
    r8 = v3300;

    // 0x141dc03bf: mov r15, r11
    r15 = v5507;

    // 0x141dc03cd: add rdx, rax
    rdx = v5591;

    // 0x141dc03da: sub rdi, rdx
    rdi = v5618;

    // 0x141dc03e4: mov r9, rcx
    r9 = v5628;

    // 0x141dc03e7: add rdx, rdi
    rdx = v5630;

    // 0x141dc03f4: sub rcx, rdx
    rcx = v5644;

    // 0x141dc03f7: add rbx, qword ptr [rbp - 0x88]
    rbx = v2933;

    // 0x141dc03fe: add rbx, rsi
    rbx = v5654;

    // 0x141dc0401: add rbx, rax
    rbx = v5662;

    // 0x141dc0404: add rbx, rdi
    rbx = v5670;

    // 0x141dc041c: mov r8, rdx
    r8 = v5696;

    // 0x141dc041f: add rax, rcx
    rax = v5688;

    // 0x141dc042f: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3379;

    // 0x141dc0436: mov rdx, r11
    rdx = v5740;

    // 0x141dc044c: mov rax, r11
    rax = v5740;

    // 0x141dc0452: mov rsi, r12
    rsi = v4669;

    // 0x141dc0455: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3005;

    // 0x141dc0479: mov rsi, rcx
    rsi = v5804;

    // 0x141dc047c: sub rsi, rdi
    rsi = t117;

    // 0x141dc047f: add rdx, rsi
    rdx = v5810;

    // 0x141dc0482: add rax, rsi
    rax = v5810;

    // 0x141dc0485: add r12, rdi
    r12 = v5790;

    // 0x141dc048d: sub rcx, rdx
    rcx = v5804;

    // 0x141dc0490: sub rax, rdx
    rax = v5826;

    // 0x141dc0493: add r12, rdx
    r12 = v5834;

    // 0x141dc04a1: or rdx, qword ptr [rbp - 0x58]
    rdx = v2963;

    // 0x141dc04a5: or r15, qword ptr [rbp - 0x18]
    r15 = v5415;

    // 0x141dc04a9: or rdx, r15
    rdx = v5890;

    // 0x141dc04ac: mov rdi, rdx
    rdi = v5904;

    // 0x141dc04ba: or r15, r13
    r15 = v5059;

    // 0x141dc04c1: mov rdx, rcx
    rdx = v5846;

    // 0x141dc04c8: sub rax, rdx
    rax = v5854;

    // 0x141dc04cb: sub rcx, rdx
    rcx = v5846;

    // 0x141dc04ce: add r12, rdx
    r12 = v5862;

    // 0x141dc04d5: sub rcx, rax
    rcx = v5967;

    // 0x141dc04d8: add r12, rax
    r12 = v5975;

    // 0x141dc04df: add r12, rcx
    r12 = v5995;

    // 0x141dc04ef: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3018;

    // 0x141dc04f3: sub rsi, rax
    rsi = t118;

    // 0x141dc0500: add rsi, rcx
    rsi = t119;

    // 0x141dc0503: or rdi, r13
    rdi = v5911;

    // 0x141dc0506: mov rdx, rdi
    rdx = v6044;

    // 0x141dc0509: mov r13, rdi
    r13 = v6044;

    // 0x141dc0510: imul rdx, rsi
    rdx = v6036;

    // 0x141dc0514: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3098;

    // 0x141dc0518: sub rdi, rdx
    rdi = t120;

    // 0x141dc051b: sub rdi, rax
    rdi = t121;

    // 0x141dc051e: add rdi, rcx
    rdi = t122;

    // 0x141dc052c: sub rsi, rdi
    rsi = v6036;

    // 0x141dc0532: add rdx, rax
    rdx = t123;

    // 0x141dc0535: add rdx, rdi
    rdx = v6127;

    // 0x141dc0542: add rax, rdx
    rax = t124;

    // 0x141dc054d: add rax, rsi
    rax = v6145;

    // 0x141dc055a: or al, byte ptr [rbp - 2]
    rax = t125;

    // 0x141dc056b: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3044;

    // 0x141dc0572: imul rdx, rsi
    rdx = t126;

    // 0x141dc0576: movzx r9d, al
    r9 = t127;

    // 0x141dc057a: imul r9, rsi
    r9 = t128;

    // 0x141dc0588: imul rax, r9
    rax = t129;

    // 0x141dc058c: add rax, rdx
    rax = t130;

    // 0x141dc0599: imul rdx, rsi
    rdx = t131;

    // 0x141dc059d: imul r9, rcx
    r9 = t132;

    // 0x141dc05a1: add r9, rdx
    r9 = t133;

    // 0x141dc05a8: add r9, rax
    r9 = v6227;

    // 0x141dc05ab: mov rax, r11
    rax = v5740;

    // 0x141dc05c5: and rsi, r8
    rsi = v6285;

    // 0x141dc05e4: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4180;

    // 0x141dc05f8: or rcx, r8
    rcx = v6319;

    // 0x141dc05fb: mov rdi, r11
    rdi = v5740;

    // 0x141dc0620: or r10, rax
    r10 = v6412;

    // 0x141dc0623: mov r15, qword ptr [rbp - 0x70]
    r15 = v3072;

    // 0x141dc0627: sub r15, rcx
    r15 = v6435;

    // 0x141dc062e: imul r15, r13
    r15 = v6437;

    // 0x141dc065f: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4280;

    // 0x141dc067d: seta sil
    rsi = t134;

    // 0x141dc0694: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2673;

    // 0x141dc069b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5704;

    // 0x141dc06a6: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6168;

    // 0x141dc06b5: mov r12, rdx
    r12 = v6592;

    // 0x141dc06d0: sub rdx, rcx
    rdx = v6654;

    // 0x141dc06d3: add rdx, rax
    rdx = v6671;

    // 0x141dc06d6: lea rax, [r15 + rcx]
    rax = v6456;

    // 0x141dc06da: sub rdx, r15
    rdx = t135;

    // 0x141dc06dd: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6437;

    // 0x141dc06e4: mov r13, qword ptr [rbp - 0x90]
    r13 = v5634;

    // 0x141dc06ef: add rax, rdx
    rax = v6694;

    // 0x141dc06f2: sub rcx, rdx
    rcx = v6706;

    // 0x141dc06f5: mov r10, qword ptr [rbp - 0x10]
    r10 = v5702;

    // 0x141dc06fd: add rcx, rax
    rcx = v6720;

    // 0x141dc0708: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4013;

    // 0x141dc070c: mov rdx, rsi
    rdx = v6761;

    // 0x141dc070f: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4669;

    // 0x141dc0736: add rax, rsi
    rax = v6761;

    // 0x141dc0739: sub rcx, rsi
    rcx = v6779;

    // 0x141dc0746: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4952;

    // 0x141dc076a: add rsi, rcx
    rsi = v6812;

    // 0x141dc076d: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3085;

    // 0x141dc0774: add rdi, rcx
    rdi = v6791;

    // 0x141dc0777: add rdx, rcx
    rdx = v6822;

    // 0x141dc077a: mov r9, qword ptr [rbp - 0x28]
    r9 = v4971;

    // 0x141dc0782: add rax, rsi
    rax = v6857;

    // 0x141dc0785: sub rdi, rsi
    rdi = v6839;

    // 0x141dc0788: sub rdx, rsi
    rdx = v6847;

    // 0x141dc078b: mov r11, qword ptr [rbp - 0x40]
    r11 = v5935;

    // 0x141dc0793: sub rdx, r11
    rdx = v6877;

    // 0x141dc07a3: add rax, r11
    rax = v6887;

    // 0x141dc07a6: mov rdx, rdi
    rdx = v6869;

    // 0x141dc07a9: sub rdx, r11
    rdx = v6917;

    // 0x141dc07b0: add rax, rcx
    rax = v6927;

    // 0x141dc07b3: sub rdx, rcx
    rdx = v6919;

    // 0x141dc07ba: add rdx, rax
    rdx = v6931;

    // 0x141dc07c5: mov rax, qword ptr [rbp - 0x50]
    rax = v5870;

    // 0x141dc07d2: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4553;

    // 0x141dc07d6: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5077;

    // 0x141dc07dd: sub rsi, rdx
    rsi = t136;

    // 0x141dc07ea: add rcx, rsi
    rcx = t137;

    // 0x141dc07ed: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5059;

    // 0x141dc07f8: add rcx, rdx
    rcx = v6988;

    // 0x141dc0808: mov r10, qword ptr [rbp - 0x18]
    r10 = v5415;

    // 0x141dc0810: add rdx, rcx
    rdx = v7016;

    // 0x141dc0813: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5525;

    // 0x141dc0817: sub rsi, rdx
    rsi = t138;

    // 0x141dc0824: add rcx, rsi
    rcx = t139;

    // 0x141dc0827: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5507;

    // 0x141dc0832: add rcx, rdx
    rcx = v7040;

    // 0x141dc0846: mov rdx, r8
    rdx = v6765;

    // 0x141dc0857: add rsi, r11
    rsi = v7098;

    // 0x141dc086c: sub r11, rsi
    r11 = v7094;

    // 0x141dc0879: add r8, r11
    r8 = v7126;

    // 0x141dc0880: sub r11, r8
    r11 = v7118;

    // 0x141dc0883: add rdi, r11
    rdi = v7112;

    // 0x141dc088a: sub r11, rdi
    r11 = v7140;

    // 0x141dc0897: add r9, r11
    r9 = v7168;

    // 0x141dc089e: sub r11, r9
    r11 = v7160;

    // 0x141dc08ab: add r10, r11
    r10 = v7190;

    // 0x141dc08b2: sub r11, r10
    r11 = v7182;

    // 0x141dc08b5: mov rbx, r11
    rbx = v7204;

    // 0x141dc08c2: add r11, rbx
    r11 = v7214;

    // 0x141dc08c8: mov r14, qword ptr [rbp - 0x10]
    r14 = v5702;

    // 0x141dc08cc: or rax, r14
    rax = v7224;

    // 0x141dc08e4: or r14, r13
    r14 = v6714;

    // 0x141dc08e7: or r14, r15
    r14 = v7010;

    // 0x141dc08ea: or r14, qword ptr [rbp - 0x58]
    r14 = v5904;

    // 0x141dc08ee: mov r15, qword ptr [rbp - 0x100]
    r15 = v3111;

    // 0x141dc08f5: mov r13, qword ptr [rbp - 0xf8]
    r13 = v3139;

    // 0x141dc08fc: sub r15, r13
    r15 = v7279;

    // 0x141dc08ff: imul r14, r15
    r14 = v7283;

    // 0x141dc0903: add r14, r13
    r14 = v7291;

    // 0x141dc090e: mov r14, qword ptr [rbp - 0x108]
    r14 = v3124;

    // 0x141dc0915: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3606;

    // 0x141dc091c: sub r14, r15
    r14 = v7314;

    // 0x141dc091f: imul rax, r14
    rax = v7318;

    // 0x141dc0923: add rax, r15
    rax = v7326;

    // 0x141dc0942: add rax, rbx
    rax = v7359;

    // 0x141dc094d: add rdx, qword ptr [rbp - 0x80]
    rdx = v3070;

    // 0x141dc0951: add rdx, rsi
    rdx = v7386;

    // 0x141dc0954: add rdx, r8
    rdx = v7394;

    // 0x141dc0957: add rdx, rdi
    rdx = v7402;

    // 0x141dc095a: add rdx, r9
    rdx = v7410;

    // 0x141dc095d: add rdx, r10
    rdx = v7418;

    // 0x141dc0960: add rdx, r11
    rdx = v7426;

    // 0x141dc097b: pop rbp
    rbp = v2057;

    // 0x140482fd4: mov rsp, r12
    rsp = v6642;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6007;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6618;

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
    rsi = v6257;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6742;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6951;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v7295;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7330;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140482fe4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t140;
    *(uint8_t*)0x7fff001fee4e = t141;
    *(uint8_t*)0x7fff001fee4d = t142;
    *(uint8_t*)0x7fff001fee4c = t143;
    *(uint8_t*)0x7fff001fee4b = t144;
    *(uint8_t*)0x7fff001fee4a = t145;
    *(uint8_t*)0x7fff001fee49 = t146;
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
    *(uint8_t*)0x7fff001fee77 = t147;
    *(uint8_t*)0x7fff001fee76 = t148;
    *(uint8_t*)0x7fff001fee75 = t149;
    *(uint8_t*)0x7fff001fee74 = t150;
    *(uint8_t*)0x7fff001fee73 = t151;
    *(uint8_t*)0x7fff001fee72 = t152;
    *(uint8_t*)0x7fff001fee71 = t153;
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
    *(uint8_t*)0x7fff001fee97 = t154;
    *(uint8_t*)0x7fff001fee96 = t155;
    *(uint8_t*)0x7fff001fee95 = t156;
    *(uint8_t*)0x7fff001fee94 = t157;
    *(uint8_t*)0x7fff001fee93 = t158;
    *(uint8_t*)0x7fff001fee92 = t159;
    *(uint8_t*)0x7fff001fee91 = t160;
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
    *(uint8_t*)0x7fff001feecf = t161;
    *(uint8_t*)0x7fff001feece = t162;
    *(uint8_t*)0x7fff001feecd = t163;
    *(uint8_t*)0x7fff001feecc = t164;
    *(uint8_t*)0x7fff001feecb = t165;
    *(uint8_t*)0x7fff001feeca = t166;
    *(uint8_t*)0x7fff001feec9 = t167;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t168;
    *(uint8_t*)0x7fff001fee26 = t169;
    *(uint8_t*)0x7fff001fee25 = t170;
    *(uint8_t*)0x7fff001fee24 = t171;
    *(uint8_t*)0x7fff001fee23 = t172;
    *(uint8_t*)0x7fff001fee22 = t173;
    *(uint8_t*)0x7fff001fee21 = t174;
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
    *(uint8_t*)0x7fff001fef2f = t175;
    *(uint8_t*)0x7fff001fef2e = t176;
    *(uint8_t*)0x7fff001fef2d = t177;
    *(uint8_t*)0x7fff001fef2c = t178;
    *(uint8_t*)0x7fff001fef2b = t179;
    *(uint8_t*)0x7fff001fef2a = t180;
    *(uint8_t*)0x7fff001fef29 = t181;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t182;
    *(uint8_t*)0x7fff001fef3e = t183;
    *(uint8_t*)0x7fff001fef3d = t184;
    *(uint8_t*)0x7fff001fef3c = t185;
    *(uint8_t*)0x7fff001fef3b = t186;
    *(uint8_t*)0x7fff001fef3a = t187;
    *(uint8_t*)0x7fff001fef39 = t188;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t189;
    *(uint8_t*)0x7fff001fef46 = t190;
    *(uint8_t*)0x7fff001fef45 = t191;
    *(uint8_t*)0x7fff001fef44 = t192;
    *(uint8_t*)0x7fff001fef43 = t193;
    *(uint8_t*)0x7fff001fef42 = t194;
    *(uint8_t*)0x7fff001fef41 = t195;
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
    *(uint8_t*)0x7fff001fef67 = t196;
    *(uint8_t*)0x7fff001fef66 = t197;
    *(uint8_t*)0x7fff001fef65 = t198;
    *(uint8_t*)0x7fff001fef64 = t199;
    *(uint8_t*)0x7fff001fef63 = t200;
    *(uint8_t*)0x7fff001fef62 = t201;
    *(uint8_t*)0x7fff001fef61 = t202;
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
    *(uint8_t*)0x7fff001fef97 = t203;
    *(uint8_t*)0x7fff001fef96 = t204;
    *(uint8_t*)0x7fff001fef95 = t205;
    *(uint8_t*)0x7fff001fef94 = t206;
    *(uint8_t*)0x7fff001fef93 = t207;
    *(uint8_t*)0x7fff001fef92 = t208;
    *(uint8_t*)0x7fff001fef91 = t209;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t210;
    *(uint8_t*)0x7fff001fef9e = t211;
    *(uint8_t*)0x7fff001fef9d = t212;
    *(uint8_t*)0x7fff001fef9c = t213;
    *(uint8_t*)0x7fff001fef9b = t214;
    *(uint8_t*)0x7fff001fef9a = t215;
    *(uint8_t*)0x7fff001fef99 = t216;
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
    *(uint8_t*)0x7fff001fefb7 = t217;
    *(uint8_t*)0x7fff001fefb6 = t218;
    *(uint8_t*)0x7fff001fefb5 = t219;
    *(uint8_t*)0x7fff001fefb4 = t220;
    *(uint8_t*)0x7fff001fefb3 = t221;
    *(uint8_t*)0x7fff001fefb2 = t222;
    *(uint8_t*)0x7fff001fefb1 = t223;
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

    // 0x1403b37c1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401d23a9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401d23ba: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141dbfa8d: push rbp
    *(uint8_t*)0x7fff001fee37 = t196;
    *(uint8_t*)0x7fff001fee36 = t197;
    *(uint8_t*)0x7fff001fee35 = t198;
    *(uint8_t*)0x7fff001fee34 = t199;
    *(uint8_t*)0x7fff001fee33 = t200;
    *(uint8_t*)0x7fff001fee32 = t201;
    *(uint8_t*)0x7fff001fee31 = t202;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141dbfac2: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t224;
    *(uint8_t*)0x7fff001fee0e = t225;
    *(uint8_t*)0x7fff001fee0d = t226;
    *(uint8_t*)0x7fff001fee0c = t227;
    *(uint8_t*)0x7fff001fee0b = t228;
    *(uint8_t*)0x7fff001fee0a = t229;
    *(uint8_t*)0x7fff001fee09 = t230;
    *(uint64_t*)0x7fff001fee08 = v2809;

    // 0x141dbfac6: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t231;
    *(uint8_t*)0x7fff001fee06 = t232;
    *(uint8_t*)0x7fff001fee05 = t233;
    *(uint8_t*)0x7fff001fee04 = t234;
    *(uint8_t*)0x7fff001fee03 = t235;
    *(uint8_t*)0x7fff001fee02 = t236;
    *(uint8_t*)0x7fff001fee01 = t237;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x141dbfae4: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x958ca600dde97b49;

    // 0x141dbfae7: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141dbfaf7: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x958ca600dde97b4a;

    // 0x141dbfb00: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2888;

    // 0x141dbfb10: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xdf51432cd91d4a74;

    // 0x141dbfb16: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2920;

    // 0x141dbfb1e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x98;
    *(uint8_t*)0x7fff001fedae = 0x73;
    *(uint8_t*)0x7fff001fedad = 0x8d;
    *(uint8_t*)0x7fff001fedac = 0x87;
    *(uint8_t*)0x7fff001fedab = 0xb8;
    *(uint8_t*)0x7fff001fedaa = 0x72;
    *(uint8_t*)0x7fff001feda9 = 0x6b;
    *(uint64_t*)0x7fff001feda8 = v2933;

    // 0x141dbfb31: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xdf51432cd91d4a73;

    // 0x141dbfb37: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2963;

    // 0x141dbfb50: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t238;
    *(uint8_t*)0x7fff001fede6 = t239;
    *(uint8_t*)0x7fff001fede5 = t240;
    *(uint8_t*)0x7fff001fede4 = t241;
    *(uint8_t*)0x7fff001fede3 = t242;
    *(uint8_t*)0x7fff001fede2 = t243;
    *(uint8_t*)0x7fff001fede1 = t244;
    *(uint64_t*)0x7fff001fede0 = v3005;

    // 0x141dbfb59: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t245;
    *(uint8_t*)0x7fff001fedd6 = t246;
    *(uint8_t*)0x7fff001fedd5 = t247;
    *(uint8_t*)0x7fff001fedd4 = t248;
    *(uint8_t*)0x7fff001fedd3 = t249;
    *(uint8_t*)0x7fff001fedd2 = t250;
    *(uint8_t*)0x7fff001fedd1 = t251;
    *(uint64_t*)0x7fff001fedd0 = v3018;

    // 0x141dbfb62: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t252;
    *(uint8_t*)0x7fff001fedfe = t253;
    *(uint8_t*)0x7fff001fedfd = t254;
    *(uint8_t*)0x7fff001fedfc = t255;
    *(uint8_t*)0x7fff001fedfb = t256;
    *(uint8_t*)0x7fff001fedfa = t257;
    *(uint8_t*)0x7fff001fedf9 = t258;
    *(uint64_t*)0x7fff001fedf8 = v3031;

    // 0x141dbfb6e: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t259;
    *(uint8_t*)0x7fff001fed56 = t260;
    *(uint8_t*)0x7fff001fed55 = t261;
    *(uint8_t*)0x7fff001fed54 = t262;
    *(uint8_t*)0x7fff001fed53 = t263;
    *(uint8_t*)0x7fff001fed52 = t264;
    *(uint8_t*)0x7fff001fed51 = t265;
    *(uint64_t*)0x7fff001fed50 = v3044;

    // 0x141dbfb7d: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3057;

    // 0x141dbfb91: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t266;
    *(uint8_t*)0x7fff001fedc6 = t267;
    *(uint8_t*)0x7fff001fedc5 = t268;
    *(uint8_t*)0x7fff001fedc4 = t269;
    *(uint8_t*)0x7fff001fedc3 = t270;
    *(uint8_t*)0x7fff001fedc2 = t271;
    *(uint8_t*)0x7fff001fedc1 = t272;
    *(uint64_t*)0x7fff001fedc0 = v3072;

    // 0x141dbfb9d: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3085;

    // 0x141dbfbac: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t273;
    *(uint8_t*)0x7fff001fedce = t274;
    *(uint8_t*)0x7fff001fedcd = t275;
    *(uint8_t*)0x7fff001fedcc = t276;
    *(uint8_t*)0x7fff001fedcb = t277;
    *(uint8_t*)0x7fff001fedca = t278;
    *(uint8_t*)0x7fff001fedc9 = t279;
    *(uint64_t*)0x7fff001fedc8 = v3098;

    // 0x141dbfbb8: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t280;
    *(uint8_t*)0x7fff001fed36 = t281;
    *(uint8_t*)0x7fff001fed35 = t282;
    *(uint8_t*)0x7fff001fed34 = t283;
    *(uint8_t*)0x7fff001fed33 = t284;
    *(uint8_t*)0x7fff001fed32 = t285;
    *(uint8_t*)0x7fff001fed31 = t286;
    *(uint64_t*)0x7fff001fed30 = v3111;

    // 0x141dbfbc7: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t287;
    *(uint8_t*)0x7fff001fed2e = t288;
    *(uint8_t*)0x7fff001fed2d = t289;
    *(uint8_t*)0x7fff001fed2c = t290;
    *(uint8_t*)0x7fff001fed2b = t291;
    *(uint8_t*)0x7fff001fed2a = t292;
    *(uint8_t*)0x7fff001fed29 = t293;
    *(uint64_t*)0x7fff001fed28 = v3124;

    // 0x141dbfbdc: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3139;

    // 0x141dbfc14: cmp r11, rax
    *(bytes<0>*)<sym> = 0x836149cd5059104f;

    // 0x141dbfc17: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x141dbfc27: cmp r11, rax
    *(bytes<0>*)<sym> = 0x836149cd50591050;

    // 0x141dbfc2d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3224;

    // 0x141dbfc4b: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x141dbfc88: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3070;

    // 0x141dbfca7: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3379;

    // 0x141dbfd2c: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3300;

    // 0x141dbfe31: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dbfe3a: cmp esi, r8d
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x141dbfe64: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dbfeb8: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4013;

    // 0x141dbff28: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t294;
    *(uint8_t*)0x7fff001fed76 = t295;
    *(uint8_t*)0x7fff001fed75 = t296;
    *(uint8_t*)0x7fff001fed74 = t297;
    *(uint8_t*)0x7fff001fed73 = t298;
    *(uint8_t*)0x7fff001fed72 = t299;
    *(uint8_t*)0x7fff001fed71 = t300;
    *(uint64_t*)0x7fff001fed70 = v4180;

    // 0x141dbff7e: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t301;
    *(uint8_t*)0x7fff001fed6e = t302;
    *(uint8_t*)0x7fff001fed6d = t303;
    *(uint8_t*)0x7fff001fed6c = t304;
    *(uint8_t*)0x7fff001fed6b = t305;
    *(uint8_t*)0x7fff001fed6a = t306;
    *(uint8_t*)0x7fff001fed69 = t307;
    *(uint64_t*)0x7fff001fed68 = v4280;

    // 0x141dbfff7: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3606;

    // 0x141dc0043: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0xe2;

    // 0x141dc0055: mov dword ptr [rbp - 0x74], esi
    *(uint8_t*)0x7fff001fedbf = 0xa7;
    *(uint8_t*)0x7fff001fedbe = 0xb6;
    *(uint8_t*)0x7fff001fedbd = 0x67;
    *(uint8_t*)0x7fff001fedbc = 0x1f;
    *(uint32_t*)0x7fff001fedbc = 0xa7b6671f;

    // 0x141dc005b: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x2a;
    *(uint8_t*)0x7fff001fee06 = 0x73;
    *(uint8_t*)0x7fff001fee05 = 0xba;
    *(uint8_t*)0x7fff001fee04 = 0xfd;
    *(uint8_t*)0x7fff001fee03 = 0x77;
    *(uint8_t*)0x7fff001fee02 = 0x60;
    *(uint8_t*)0x7fff001fee01 = 0x3e;
    *(uint64_t*)0x7fff001fee00 = v4553;

    // 0x141dc00ad: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9eb474443f3453b4;

    // 0x141dc01a8: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4669;

    // 0x141dc01b8: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0xb8;

    // 0x141dc01c5: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4971;

    // 0x141dc0216: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t308;
    *(uint8_t*)0x7fff001fed7e = t309;
    *(uint8_t*)0x7fff001fed7d = t310;
    *(uint8_t*)0x7fff001fed7c = t311;
    *(uint8_t*)0x7fff001fed7b = t312;
    *(uint8_t*)0x7fff001fed7a = t313;
    *(uint8_t*)0x7fff001fed79 = t314;
    *(uint64_t*)0x7fff001fed78 = v5077;

    // 0x141dc0338: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5415;

    // 0x141dc034d: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t315;
    *(uint8_t*)0x7fff001fee2e = t315;

    // 0x141dc0380: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4116;

    // 0x141dc0391: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t316;
    *(uint8_t*)0x7fff001fedfe = t317;
    *(uint8_t*)0x7fff001fedfd = t318;
    *(uint8_t*)0x7fff001fedfc = t319;
    *(uint8_t*)0x7fff001fedfb = t320;
    *(uint8_t*)0x7fff001fedfa = t321;
    *(uint8_t*)0x7fff001fedf9 = t322;
    *(uint64_t*)0x7fff001fedf8 = v5525;

    // 0x141dc03c2: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5507;

    // 0x141dc0422: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xe4;
    *(uint8_t*)0x7fff001fee16 = 0x73;
    *(uint8_t*)0x7fff001fee15 = 0x7c;
    *(uint8_t*)0x7fff001fee14 = 0xee;
    *(uint8_t*)0x7fff001fee13 = 0x66;
    *(uint8_t*)0x7fff001fee12 = 0x6f;
    *(uint8_t*)0x7fff001fee11 = 0x3;
    *(uint64_t*)0x7fff001fee10 = v5704;

    // 0x141dc043f: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0xc;
    *(uint8_t*)0x7fff001fed9e = 0xb;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x62;
    *(uint8_t*)0x7fff001fed9b = 0x22;
    *(uint8_t*)0x7fff001fed9a = 0xda;
    *(uint8_t*)0x7fff001fed99 = 0x60;
    *(uint64_t*)0x7fff001fed98 = v4952;

    // 0x141dc049a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5870;

    // 0x141dc04af: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5904;

    // 0x141dc04b3: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5059;

    // 0x141dc04bd: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5935;

    // 0x141dc050c: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6044;

    // 0x141dc0525: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5634;

    // 0x141dc0549: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5702;

    // 0x141dc0550: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t323;
    *(uint8_t*)0x7fff001fedce = t324;
    *(uint8_t*)0x7fff001fedcd = t325;
    *(uint8_t*)0x7fff001fedcc = t326;
    *(uint8_t*)0x7fff001fedcb = t327;
    *(uint8_t*)0x7fff001fedca = t328;
    *(uint8_t*)0x7fff001fedc9 = t329;
    *(uint64_t*)0x7fff001fedc8 = v6168;

    // 0x141dc0576: movzx r9d, al
    *(bytes<0>*)<sym> = t330;
    *(bytes<0>*)<sym> = t331;

    // 0x141dc05ca: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc05d5: cmp rsi, r8
    *(bytes<0>*)<sym> = v6287;

    // 0x141dc062a: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t332;
    *(uint8_t*)0x7fff001fedc6 = t333;
    *(uint8_t*)0x7fff001fedc5 = t334;
    *(uint8_t*)0x7fff001fedc4 = t335;
    *(uint8_t*)0x7fff001fedc3 = t336;
    *(uint8_t*)0x7fff001fedc2 = t337;
    *(uint8_t*)0x7fff001fedc1 = t338;
    *(uint64_t*)0x7fff001fedc0 = v6437;

    // 0x141dc0650: cmp edx, esi
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x141dc066a: mov dword ptr [rdx + rsi], r13d
    *(uint8_t*)0x7fff001fed1b = 0xa7;
    *(uint8_t*)0x7fff001fed1a = 0xb6;
    *(uint8_t*)0x7fff001fed19 = 0x67;
    *(uint8_t*)0x7fff001fed18 = 0x1f;
    *(uint32_t*)0x7fff001fed18 = 0xa7b6671f;

    // 0x141dc067a: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xfff80001;

    // 0x141dc0683: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x141dc0691: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x141dc069f: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001fee47 = 0xe4;
    *(uint8_t*)0x7fff001fee46 = 0x73;
    *(uint8_t*)0x7fff001fee45 = 0x7c;
    *(uint8_t*)0x7fff001fee44 = 0xee;
    *(uint8_t*)0x7fff001fee43 = 0x66;
    *(uint8_t*)0x7fff001fee42 = 0x6f;
    *(uint8_t*)0x7fff001fee41 = 0x3;
    *(uint64_t*)0x7fff001fee40 = v6594;

    // 0x141dc06a2: mov qword ptr [rdx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t339;
    *(uint8_t*)0x7fff001fee4e = t340;
    *(uint8_t*)0x7fff001fee4d = t341;
    *(uint8_t*)0x7fff001fee4c = t342;
    *(uint8_t*)0x7fff001fee4b = t343;
    *(uint8_t*)0x7fff001fee4a = t344;
    *(uint8_t*)0x7fff001fee49 = t345;
    *(uint64_t*)0x7fff001fee48 = v6007;

    // 0x141dc06aa: mov qword ptr [rdx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t346;
    *(uint8_t*)0x7fff001fee76 = t347;
    *(uint8_t*)0x7fff001fee75 = t348;
    *(uint8_t*)0x7fff001fee74 = t349;
    *(uint8_t*)0x7fff001fee73 = t350;
    *(uint8_t*)0x7fff001fee72 = t351;
    *(uint8_t*)0x7fff001fee71 = t352;
    *(uint64_t*)0x7fff001fee70 = v6618;

    // 0x141dc06ae: mov qword ptr [rdx + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t353;
    *(uint8_t*)0x7fff001feece = t354;
    *(uint8_t*)0x7fff001feecd = t355;
    *(uint8_t*)0x7fff001feecc = t356;
    *(uint8_t*)0x7fff001feecb = t357;
    *(uint8_t*)0x7fff001feeca = t358;
    *(uint8_t*)0x7fff001feec9 = t359;
    *(uint64_t*)0x7fff001feec8 = v6257;

    // 0x141dc0700: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t360;
    *(uint8_t*)0x7fff001fef2e = t361;
    *(uint8_t*)0x7fff001fef2d = t362;
    *(uint8_t*)0x7fff001fef2c = t363;
    *(uint8_t*)0x7fff001fef2b = t364;
    *(uint8_t*)0x7fff001fef2a = t365;
    *(uint8_t*)0x7fff001fef29 = t366;
    *(uint64_t*)0x7fff001fef28 = v6742;

    // 0x141dc07bd: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6951;

    // 0x141dc0906: mov qword ptr [r12 + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t367;
    *(uint8_t*)0x7fff001fef96 = t368;
    *(uint8_t*)0x7fff001fef95 = t369;
    *(uint8_t*)0x7fff001fef94 = t370;
    *(uint8_t*)0x7fff001fef93 = t371;
    *(uint8_t*)0x7fff001fef92 = t372;
    *(uint8_t*)0x7fff001fef91 = t373;
    *(uint64_t*)0x7fff001fef90 = v7295;

    // 0x141dc0926: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t374;
    *(uint8_t*)0x7fff001fefb6 = t375;
    *(uint8_t*)0x7fff001fefb5 = t376;
    *(uint8_t*)0x7fff001fefb4 = t377;
    *(uint8_t*)0x7fff001fefb3 = t378;
    *(uint8_t*)0x7fff001fefb2 = t379;
    *(uint8_t*)0x7fff001fefb1 = t380;
    *(uint64_t*)0x7fff001fefb0 = v7330;

    // 0x141dc0945: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x6f;
    *(uint8_t*)0x7fff001fefde = 0xa;
    *(uint8_t*)0x7fff001fefdd = 0xb8;
    *(uint8_t*)0x7fff001fefdc = 0x22;
    *(uint8_t*)0x7fff001fefdb = 0x62;
    *(uint8_t*)0x7fff001fefda = 0x47;
    *(uint8_t*)0x7fff001fefd9 = 0xfc;
    *(uint64_t*)0x7fff001fefd8 = v7367;

    // 0x140482fd7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x2f;
    *(uint64_t*)0x7fff001fee38 = 0x140482fdc;

    // 0x140482fe4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x2f;
    *(uint64_t*)0x7fff001feff8 = 0x140482fe8;

    // 0x1788: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
