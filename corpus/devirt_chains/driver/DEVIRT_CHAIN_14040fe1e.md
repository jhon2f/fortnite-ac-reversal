# Devirtualized pseudocode — chain driver_14040fe1e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040fe1e` |
| seed | `0xa2331ae2afe83320` |
| insns_emulated | `4000` |
| expected_insns | `676` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9c12299769f16fab` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 646 |
| raw mem_writes | 7505 |
| stmts after lifting | 8151 |
| constant-only writes before fold | 7481 |
| constant-only writes after fold  | 7481 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 6945 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x9c12299769f1562f
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x9c12299769f16fad
```

## CSE common sub-expressions

```
    t1 = (v3045 ^ v3043)
    t2 = (v3047 * v3043)
    t3 = (v3058 >> 0x3c)
    t4 = (v3067 >> 0x20)
    t5 = (v3069 >> (zext<64>(extract<7:0>(v3060)) & 0x3f))
    t6 = (v3076 ^ v3054)
    t7 = (v3083 * v3043)
    t8 = (v3096 ^ v3094)
    t9 = (v3100 * v3094)
   t10 = (v3111 >> 0x3c)
   t11 = (v3120 >> 0x20)
   t12 = (v3122 >> (zext<64>(extract<7:0>(v3113)) & 0x3f))
   t13 = (v3129 ^ v3107)
   t14 = (v3136 * v3094)
   t15 = (v3090 ^ v3143)
   t16 = (v3174 ^ v3167)
   t17 = concat(0x0, ((v3188 == 0) ? 0x1 : 0x0))
   t18 = (v3229 ^ v3216)
   t19 = (v3231 * v3216)
   t20 = (v3242 >> 0x3c)
   t21 = (v3251 >> 0x20)
   t22 = (v3253 >> (zext<64>(extract<7:0>(v3244)) & 0x3f))
   t23 = (v3260 ^ v3238)
   t24 = (v3267 * v3216)
   t25 = (v3274 ^ v3143)
   t26 = (v3298 ^ v3278)
   t27 = concat(0x0, ((v3312 == 0) ? 0x1 : 0x0))
   t28 = (v3329 ^ v3327)
   t29 = (v3331 * v3327)
   t30 = (v3342 >> 0x3c)
   t31 = (v3351 >> 0x20)
   t32 = (v3353 >> (zext<64>(extract<7:0>(v3344)) & 0x3f))
   t33 = (v3360 ^ v3338)
   t34 = (v3367 * v3327)
   t35 = (v3374 ^ v3285)
   t36 = concat(0x0, ((v3407 == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, ((v3407 == 0) ? 0x1 : 0x0))
   t38 = (v3325 | v4092)
   t39 = (v4163 | v3203)
   t40 = (v4165 | v3422)
   t41 = (v4179 | v4145)
   t42 = (v4193 * v4186)
   t43 = (v4199 + v4195)
   t44 = (v4209 * v2051)
   t45 = (v4512 ^ v4508)
   t46 = (v4514 * v4508)
   t47 = (v4525 >> 0x3c)
   t48 = (v4534 >> 0x20)
   t49 = (v4536 >> (zext<64>(extract<7:0>(v4527)) & 0x3f))
   t50 = (v4543 ^ v4521)
   t51 = (v4564 * v4508)
   t52 = (v4577 ^ v4575)
   t53 = (v4579 * v4575)
   t54 = (v4590 >> 0x3c)
   t55 = (v4599 >> 0x20)
   t56 = (v4601 >> (zext<64>(extract<7:0>(v4592)) & 0x3f))
   t57 = (v4608 ^ v4586)
   t58 = (v4615 * v4575)
   t59 = (v4571 ^ v4622)
   t60 = (v4635 ^ v4633)
   t61 = (v4637 * v4633)
   t62 = (v4648 >> 0x3c)
   t63 = (v4657 >> 0x20)
   t64 = (v4659 >> (zext<64>(extract<7:0>(v4650)) & 0x3f))
   t65 = (v4673 + v4626)
   t66 = (v4666 ^ v4644)
   t67 = (v4683 * v4633)
   t68 = (v4690 ^ v4622)
   t69 = (v4703 ^ v4701)
   t70 = (v4705 * v4701)
   t71 = (v4716 >> 0x3c)
   t72 = (v4725 >> 0x20)
   t73 = (v4727 >> (zext<64>(extract<7:0>(v4718)) & 0x3f))
   t74 = (v4741 ^ v4694)
   t75 = (v4734 ^ v4712)
   t76 = (v4750 * v4701)
   t77 = (v4757 ^ v4622)
   t78 = (v4768 ^ v4761)
   t79 = (v4770 | v4743)
   t80 = concat(0x0, ((v4789 == 1) ? 0x1 : 0x0))
   t81 = (v4506 ^ v4879)
   t82 = (v4881 * v4879)
   t83 = (v4892 >> 0x3c)
   t84 = (v4901 >> 0x20)
   t85 = (v4903 >> (zext<64>(extract<7:0>(v4894)) & 0x3f))
   t86 = (v4910 ^ v4888)
   t87 = (v4928 * v4879)
   t88 = (v4935 ^ v4622)
   t89 = concat(0x0, ((v4961 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4965)
   t91 = (v4966 * v4675)
   t92 = (v4979 - v4973)
   t93 = (v4993 | v3183)
   t94 = concat(extract<63:8>(v4894), ((v5000 == 1) ? 0x1 : 0x0))
   t95 = concat(0x0, (0x1 & ((v5000 == 1) ? 0x1 : 0x0)))
   t96 = zext<?>(v5014)
   t97 = zext<?>(v5019)
   t98 = (v5038 * v4186)
   t99 = (v5044 + v5040)
  t100 = (v5046 * v5054)
  t101 = (v5054 ^ v5071)
  t102 = (v5073 * v5071)
  t103 = (v5084 >> 0x3c)
  t104 = (v5093 >> 0x20)
  t105 = (v5095 >> (zext<64>(extract<7:0>(v5086)) & 0x3f))
  t106 = (v5102 ^ v5080)
  t107 = (v5109 * v5071)
  t108 = (v5116 ^ v3143)
  t109 = (v4989 + v4973)
  t110 = (v5135 + v5120)
  t111 = (v5120 - v5127)
  t112 = (v5164 + v5156)
  t113 = (v5166 * v5020)
  t114 = (v5174 + v5127)
  t115 = (v5266 - v5178)
  t116 = (v5282 - v5178)
  t117 = (v5284 - v5278)
  t118 = (v5340 + v5292)
  t119 = (v5374 + v5178)
  t120 = (v5361 - v5178)
  t121 = (v5384 - v5278)
  t122 = (v5408 - v5376)
  t123 = (v5400 - v5418)
  t124 = (v5430 + v5422)
  t125 = (v5376 + v4808)
  t126 = (v5440 + v5418)
  t127 = (v5456 + v5448)
  t128 = (v5478 | v3422)
  t129 = (v5480 | v4094)
  t130 = (v5496 * v5498)
  t131 = (v5504 * v5498)
  t132 = (v5517 * v5511)
  t133 = (v5519 + v5500)
  t134 = (v5498 * v5515)
  t135 = (v5511 * v5494)
  t136 = (v5535 + v5541)
  t137 = (v5559 + v5523)
  t138 = (v5698 * v5696)
  t139 = (v4808 + v5700)
  t140 = (v5710 - v5706)
  t141 = (v5740 * v5696)
  t142 = (v5734 - v5748)
  t143 = (v5760 + v5752)
  t144 = (v5788 | v5696)
  t145 = (v5804 - v5802)
  t146 = (v5795 * v5806)
  t147 = (v5814 + v5802)
  t148 = (v5259 - v5708)
  t149 = (v5850 - v5720)
  t150 = (v5866 + v5858)
  t151 = (v5720 + v5706)
  t152 = (v5884 + v5876)
  t153 = (v5752 - v5770)
  t154 = (v5946 + v5938)
  t155 = (v5968 + v5960)
  t156 = (v5960 - v5978)
  t157 = (v5990 + v5982)
  t158 = (v5748 + v4306)
  t159 = (v6004 + v5770)
  t160 = (v6020 + v5978)
  t161 = (v6044 + v6036)
  t162 = (v6046 + v5470)
  t163 = extract<63:56>(v2048)
  t164 = extract<55:48>(v2048)
  t165 = extract<47:40>(v2048)
  t166 = extract<39:32>(v2048)
  t167 = extract<31:24>(v2048)
  t168 = extract<23:16>(v2048)
  t169 = extract<15:8>(v2048)
  t170 = extract<63:56>(v2050)
  t171 = extract<55:48>(v2050)
  t172 = extract<47:40>(v2050)
  t173 = extract<39:32>(v2050)
  t174 = extract<31:24>(v2050)
  t175 = extract<23:16>(v2050)
  t176 = extract<15:8>(v2050)
  t177 = extract<63:56>(v2054)
  t178 = extract<55:48>(v2054)
  t179 = extract<47:40>(v2054)
  t180 = extract<39:32>(v2054)
  t181 = extract<31:24>(v2054)
  t182 = extract<23:16>(v2054)
  t183 = extract<15:8>(v2054)
  t184 = extract<63:56>(v2058)
  t185 = extract<55:48>(v2058)
  t186 = extract<47:40>(v2058)
  t187 = extract<39:32>(v2058)
  t188 = extract<31:24>(v2058)
  t189 = extract<23:16>(v2058)
  t190 = extract<15:8>(v2058)
  t191 = extract<63:56>(v2056)
  t192 = extract<55:48>(v2056)
  t193 = extract<47:40>(v2056)
  t194 = extract<39:32>(v2056)
  t195 = extract<31:24>(v2056)
  t196 = extract<23:16>(v2056)
  t197 = extract<15:8>(v2056)
  t198 = extract<63:56>(v2051)
  t199 = extract<55:48>(v2051)
  t200 = extract<47:40>(v2051)
  t201 = extract<39:32>(v2051)
  t202 = extract<31:24>(v2051)
  t203 = extract<23:16>(v2051)
  t204 = extract<15:8>(v2051)
  t205 = extract<63:56>(v2053)
  t206 = extract<55:48>(v2053)
  t207 = extract<47:40>(v2053)
  t208 = extract<39:32>(v2053)
  t209 = extract<31:24>(v2053)
  t210 = extract<23:16>(v2053)
  t211 = extract<15:8>(v2053)
  t212 = extract<63:56>(v2055)
  t213 = extract<55:48>(v2055)
  t214 = extract<47:40>(v2055)
  t215 = extract<39:32>(v2055)
  t216 = extract<31:24>(v2055)
  t217 = extract<23:16>(v2055)
  t218 = extract<15:8>(v2055)
  t219 = extract<63:56>(v2057)
  t220 = extract<55:48>(v2057)
  t221 = extract<47:40>(v2057)
  t222 = extract<39:32>(v2057)
  t223 = extract<31:24>(v2057)
  t224 = extract<23:16>(v2057)
  t225 = extract<15:8>(v2057)
  t226 = extract<63:56>(v2403)
  t227 = extract<55:48>(v2403)
  t228 = extract<47:40>(v2403)
  t229 = extract<39:32>(v2403)
  t230 = extract<31:24>(v2403)
  t231 = extract<23:16>(v2403)
  t232 = extract<15:8>(v2403)
  t233 = extract<63:56>(v2059)
  t234 = extract<55:48>(v2059)
  t235 = extract<47:40>(v2059)
  t236 = extract<39:32>(v2059)
  t237 = extract<31:24>(v2059)
  t238 = extract<23:16>(v2059)
  t239 = extract<15:8>(v2059)
  t240 = extract<63:56>(v2049)
  t241 = extract<55:48>(v2049)
  t242 = extract<47:40>(v2049)
  t243 = extract<39:32>(v2049)
  t244 = extract<31:24>(v2049)
  t245 = extract<23:16>(v2049)
  t246 = extract<15:8>(v2049)
  t247 = extract<63:56>(v3183)
  t248 = extract<55:48>(v3183)
  t249 = extract<47:40>(v3183)
  t250 = extract<39:32>(v3183)
  t251 = extract<31:24>(v3183)
  t252 = extract<23:16>(v3183)
  t253 = extract<15:8>(v3183)
  t254 = extract<63:56>(v3098)
  t255 = extract<55:48>(v3098)
  t256 = extract<47:40>(v3098)
  t257 = extract<39:32>(v3098)
  t258 = extract<31:24>(v3098)
  t259 = extract<23:16>(v3098)
  t260 = extract<15:8>(v3098)
  t261 = extract<63:56>(v3143)
  t262 = extract<55:48>(v3143)
  t263 = extract<47:40>(v3143)
  t264 = extract<39:32>(v3143)
  t265 = extract<31:24>(v3143)
  t266 = extract<23:16>(v3143)
  t267 = extract<15:8>(v3143)
  t268 = extract<63:56>(v3307)
  t269 = extract<55:48>(v3307)
  t270 = extract<47:40>(v3307)
  t271 = extract<39:32>(v3307)
  t272 = extract<31:24>(v3307)
  t273 = extract<23:16>(v3307)
  t274 = extract<15:8>(v3307)
  t275 = (v3378 - v3385)
  t276 = extract<63:56>(v4094)
  t277 = extract<55:48>(v4094)
  t278 = extract<47:40>(v4094)
  t279 = extract<39:32>(v4094)
  t280 = extract<31:24>(v4094)
  t281 = extract<23:16>(v4094)
  t282 = extract<15:8>(v4094)
  t283 = extract<63:56>(v4285)
  t284 = extract<55:48>(v4285)
  t285 = extract<47:40>(v4285)
  t286 = extract<39:32>(v4285)
  t287 = extract<31:24>(v4285)
  t288 = extract<23:16>(v4285)
  t289 = extract<15:8>(v4285)
  t290 = extract<63:56>(v4810)
  t291 = extract<55:48>(v4810)
  t292 = extract<47:40>(v4810)
  t293 = extract<39:32>(v4810)
  t294 = extract<31:24>(v4810)
  t295 = extract<23:16>(v4810)
  t296 = extract<15:8>(v4810)
  t297 = extract<63:56>(v4823)
  t298 = extract<55:48>(v4823)
  t299 = extract<47:40>(v4823)
  t300 = extract<39:32>(v4823)
  t301 = extract<31:24>(v4823)
  t302 = extract<23:16>(v4823)
  t303 = extract<15:8>(v4823)
  t304 = extract<63:56>(v4836)
  t305 = extract<55:48>(v4836)
  t306 = extract<47:40>(v4836)
  t307 = extract<39:32>(v4836)
  t308 = extract<31:24>(v4836)
  t309 = extract<23:16>(v4836)
  t310 = extract<15:8>(v4836)
  t311 = (v4939 - v4946)
  t312 = (extract<31:0>(v4963) & extract<31:0>(v4877))
  t313 = (0x1 & ((v5000 == 1) ? 0x1 : 0x0))
  t314 = zext<?>(v5013)
  t315 = (extract<31:0>(v5017) & v5014)
  t316 = extract<63:56>(v5020)
  t317 = extract<55:48>(v5020)
  t318 = extract<47:40>(v5020)
  t319 = extract<39:32>(v5020)
  t320 = extract<31:24>(v5019)
  t321 = extract<23:16>(v5019)
  t322 = extract<15:8>(v5019)
  t323 = extract<63:56>(v5056)
  t324 = extract<55:48>(v5056)
  t325 = extract<47:40>(v5056)
  t326 = extract<39:32>(v5056)
  t327 = extract<31:24>(v5056)
  t328 = extract<23:16>(v5056)
  t329 = extract<15:8>(v5056)
  t330 = extract<63:56>(v5137)
  t331 = extract<55:48>(v5137)
  t332 = extract<47:40>(v5137)
  t333 = extract<39:32>(v5137)
  t334 = extract<31:24>(v5137)
  t335 = extract<23:16>(v5137)
  t336 = extract<15:8>(v5137)
  t337 = extract<63:56>(v5470)
  t338 = extract<55:48>(v5470)
  t339 = extract<47:40>(v5470)
  t340 = extract<39:32>(v5470)
  t341 = extract<31:24>(v5470)
  t342 = extract<23:16>(v5470)
  t343 = extract<15:8>(v5470)
  t344 = extract<63:56>(v5563)
  t345 = extract<55:48>(v5563)
  t346 = extract<47:40>(v5563)
  t347 = extract<39:32>(v5563)
  t348 = extract<31:24>(v5563)
  t349 = extract<23:16>(v5563)
  t350 = extract<15:8>(v5563)
  t351 = extract<63:56>(v5653)
  t352 = extract<55:48>(v5653)
  t353 = extract<47:40>(v5653)
  t354 = extract<39:32>(v5653)
  t355 = extract<31:24>(v5653)
  t356 = extract<23:16>(v5653)
  t357 = extract<15:8>(v5653)
  t358 = extract<63:56>(v5672)
  t359 = extract<55:48>(v5672)
  t360 = extract<47:40>(v5672)
  t361 = extract<39:32>(v5672)
  t362 = extract<31:24>(v5672)
  t363 = extract<23:16>(v5672)
  t364 = extract<15:8>(v5672)
  t365 = extract<63:56>(v5818)
  t366 = extract<55:48>(v5818)
  t367 = extract<47:40>(v5818)
  t368 = extract<39:32>(v5818)
  t369 = extract<31:24>(v5818)
  t370 = extract<23:16>(v5818)
  t371 = extract<15:8>(v5818)
  t372 = extract<63:56>(v5837)
  t373 = extract<55:48>(v5837)
  t374 = extract<47:40>(v5837)
  t375 = extract<39:32>(v5837)
  t376 = extract<31:24>(v5837)
  t377 = extract<23:16>(v5837)
  t378 = extract<15:8>(v5837)
  t379 = extract<63:56>(v5898)
  t380 = extract<55:48>(v5898)
  t381 = extract<47:40>(v5898)
  t382 = extract<39:32>(v5898)
  t383 = extract<31:24>(v5898)
  t384 = extract<23:16>(v5898)
  t385 = extract<15:8>(v5898)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428803d3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413be727: mov rbp, rsp
    rbp = v2783;

    // 0x1413be731: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1413be739: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x1413be799: imul rax, rdi
    rax = v2898;

    // 0x1413be7b7: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x1413be7df: imul rax, rdx
    rax = v2980;

    // 0x1413be817: mov r10, r11
    r10 = v2951;

    // 0x1413be81a: xor r10, r9
    r10 = t1;

    // 0x1413be81d: imul r10, r9
    r10 = t2;

    // 0x1413be821: mov rcx, r10
    rcx = v3054;

    // 0x1413be824: shr rcx, 0x3c
    rcx = t3;

    // 0x1413be828: mov r8, r10
    r8 = v3054;

    // 0x1413be82b: shr r8, 0x20
    r8 = t4;

    // 0x1413be82f: shr r8, cl
    r8 = t5;

    // 0x1413be832: xor r8, r10
    r8 = t6;

    // 0x1413be835: imul r8, r9
    r8 = t7;

    // 0x1413be843: mov r10, r11
    r10 = v2951;

    // 0x1413be846: mov r14, r11
    r14 = v2951;

    // 0x1413be849: xor r10, r9
    r10 = t8;

    // 0x1413be84c: imul r10, r9
    r10 = t9;

    // 0x1413be850: mov rcx, r10
    rcx = v3107;

    // 0x1413be853: shr rcx, 0x3c
    rcx = t10;

    // 0x1413be857: mov rsi, r10
    rsi = v3107;

    // 0x1413be85a: shr rsi, 0x20
    rsi = t11;

    // 0x1413be85e: shr rsi, cl
    rsi = t12;

    // 0x1413be861: xor rsi, r10
    rsi = t13;

    // 0x1413be864: imul rsi, r9
    rsi = t14;

    // 0x1413be870: xor r8, rsi
    r8 = t15;

    // 0x1413be87f: xor rcx, r8
    rcx = t16;

    // 0x1413be889: setne al
    rax = t17;

    // 0x1413be88c: mov r11, rax
    r11 = v3201;

    // 0x1413be8a4: mov r9, r14
    r9 = v3098;

    // 0x1413be8a7: xor r9, r8
    r9 = t18;

    // 0x1413be8aa: imul r9, r8
    r9 = t19;

    // 0x1413be8ae: mov rcx, r9
    rcx = v3238;

    // 0x1413be8b1: shr rcx, 0x3c
    rcx = t20;

    // 0x1413be8b5: mov r10, r9
    r10 = v3238;

    // 0x1413be8b8: shr r10, 0x20
    r10 = t21;

    // 0x1413be8bc: shr r10, cl
    r10 = t22;

    // 0x1413be8bf: xor r10, r9
    r10 = t23;

    // 0x1413be8c2: imul r10, r8
    r10 = t24;

    // 0x1413be8c6: xor r10, rsi
    r10 = t25;

    // 0x1413be8c9: mov r15, rsi
    r15 = v3143;

    // 0x1413be8df: xor rax, r10
    rax = t26;

    // 0x1413be8e9: setne sil
    rsi = t27;

    // 0x1413be8f7: mov r9, r14
    r9 = v3098;

    // 0x1413be8fa: xor r9, r8
    r9 = t28;

    // 0x1413be8fd: imul r9, r8
    r9 = t29;

    // 0x1413be901: mov rcx, r9
    rcx = v3338;

    // 0x1413be904: shr rcx, 0x3c
    rcx = t30;

    // 0x1413be908: mov r10, r9
    r10 = v3338;

    // 0x1413be90b: shr r10, 0x20
    r10 = t31;

    // 0x1413be90f: shr r10, cl
    r10 = t32;

    // 0x1413be912: xor r10, r9
    r10 = t33;

    // 0x1413be915: imul r10, r8
    r10 = t34;

    // 0x1413be919: xor r10, r15
    r10 = t35;

    // 0x1413be92e: sete al
    rax = t36;

    // 0x1413be935: setne r9b
    r9 = t37;

    // 0x1413be93d: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1413be94f: mov r10, r13
    r10 = v3435;

    // 0x1413be952: xor r10, r9
    r10 = v3437;

    // 0x1413be959: mov rcx, r10
    rcx = v3448;

    // 0x1413be960: mov r8, r10
    r8 = v3448;

    // 0x1413be974: mov rax, r13
    rax = v3435;

    // 0x1413be977: xor rax, r14
    rax = v3477;

    // 0x1413be97e: mov rcx, rax
    rcx = v3488;

    // 0x1413be985: mov r15, rax
    r15 = v3488;

    // 0x1413be9b7: mov r10, r13
    r10 = v3435;

    // 0x1413be9ba: xor r10, r8
    r10 = v3555;

    // 0x1413be9c1: mov rcx, r10
    rcx = v3566;

    // 0x1413be9c8: mov r14, r10
    r14 = v3566;

    // 0x1413bea09: mov r10, r13
    r10 = v3435;

    // 0x1413bea0c: xor r10, r9
    r10 = v3655;

    // 0x1413bea13: mov rcx, r10
    rcx = v3666;

    // 0x1413bea1a: mov r14, r10
    r14 = v3666;

    // 0x1413bea4d: mov r14, rdi
    r14 = v3736;

    // 0x1413bea66: mov r8, rax
    r8 = v3756;

    // 0x1413bea69: mov r10, rax
    r10 = v3756;

    // 0x1413bea73: mov rcx, r8
    rcx = v3771;

    // 0x1413bea7a: mov rax, r8
    rax = v3771;

    // 0x1413bea87: mov r15, rax
    r15 = v3800;

    // 0x1413bea94: mov rax, r10
    rax = v3762;

    // 0x1413bea9e: mov rcx, r10
    rcx = v3820;

    // 0x1413beaa5: mov r8, r10
    r8 = v3820;

    // 0x1413beac7: mov r9, rax
    r9 = v3811;

    // 0x1413bead8: mov rcx, r9
    rcx = v3893;

    // 0x1413beadf: mov r10, r9
    r10 = v3893;

    // 0x1413beae6: shr r10, cl
    r10 = v3908;

    // 0x1413beb21: mov r9, rax
    r9 = v3811;

    // 0x1413beb2b: mov rcx, r9
    rcx = v3987;

    // 0x1413beb32: mov r10, r9
    r10 = v3987;

    // 0x1413beb53: mov r10, qword ptr [rbp - 0x18]
    r10 = v2938;

    // 0x1413beb5a: mov r9, rbx
    r9 = v2807;

    // 0x1413beb77: or rsi, rcx
    rsi = t38;

    // 0x1413beb84: mov rdx, r10
    rdx = v4043;

    // 0x1413beb93: or rax, rcx
    rax = v4132;

    // 0x1413beb9a: mov rbx, rsi
    rbx = v4094;

    // 0x1413beb9d: or rbx, r11
    rbx = t39;

    // 0x1413beba0: or rbx, qword ptr [rbp - 0x68]
    rbx = t40;

    // 0x1413beba4: or rbx, r14
    rbx = v4172;

    // 0x1413beba7: or rbx, rax
    rbx = t41;

    // 0x1413bebb4: imul rcx, rbx
    rcx = t42;

    // 0x1413bebc2: add rax, rcx
    rax = t43;

    // 0x1413bebc5: mov r10, rax
    r10 = v4201;

    // 0x1413bebe6: imul r8, rdx
    r8 = v4230;

    // 0x1413bebf1: mov rcx, r13
    rcx = v3435;

    // 0x1413bec02: mov rax, rcx
    rax = v4255;

    // 0x1413bec08: mov rsi, rax
    rsi = v4266;

    // 0x1413bec10: imul r10, qword ptr [r12 + 0xe8]
    r10 = t44;

    // 0x1413bec27: imul rax, qword ptr [rbp - 0x48]
    rax = v4300;

    // 0x1413bec4f: mov rax, r13
    rax = v4327;

    // 0x1413bec55: mov r11, rdx
    r11 = v4339;

    // 0x1413bec58: add rax, rsi
    rax = v4271;

    // 0x1413bec68: lea rsi, [rax + r10]
    rsi = v4361;

    // 0x1413bec6f: add r10, r10
    r10 = v4365;

    // 0x1413bec72: mov rdi, rsi
    rdi = v4363;

    // 0x1413bec75: sub rsi, r10
    rsi = v4363;

    // 0x1413bec78: mov r10, rax
    r10 = v4345;

    // 0x1413bec86: mov r10, rax
    r10 = v4345;

    // 0x1413becb6: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1413becc8: mov r15, r12
    r15 = v2673;

    // 0x1413beccb: mov r12, rdx
    r12 = v4506;

    // 0x1413becce: xor r12, rdi
    r12 = t45;

    // 0x1413becd1: imul r12, rdi
    r12 = t46;

    // 0x1413becd5: mov rcx, r12
    rcx = v4521;

    // 0x1413becd8: shr rcx, 0x3c
    rcx = t47;

    // 0x1413becdc: mov r10, r12
    r10 = v4521;

    // 0x1413becdf: shr r10, 0x20
    r10 = t48;

    // 0x1413bece3: shr r10, cl
    r10 = t49;

    // 0x1413beced: xor r10, r12
    r10 = t50;

    // 0x1413becf0: imul r10, rdi
    r10 = t51;

    // 0x1413becfe: mov r12, rdx
    r12 = v4506;

    // 0x1413bed01: xor r12, rdi
    r12 = t52;

    // 0x1413bed04: imul r12, rdi
    r12 = t53;

    // 0x1413bed08: mov rcx, r12
    rcx = v4586;

    // 0x1413bed0b: shr rcx, 0x3c
    rcx = t54;

    // 0x1413bed0f: mov rsi, r12
    rsi = v4586;

    // 0x1413bed12: shr rsi, 0x20
    rsi = t55;

    // 0x1413bed16: shr rsi, cl
    rsi = t56;

    // 0x1413bed19: xor rsi, r12
    rsi = t57;

    // 0x1413bed1c: imul rsi, rdi
    rsi = t58;

    // 0x1413bed20: xor r10, rsi
    r10 = t59;

    // 0x1413bed2d: mov rax, rdx
    rax = v4506;

    // 0x1413bed30: xor rax, r13
    rax = t60;

    // 0x1413bed33: imul rax, r13
    rax = t61;

    // 0x1413bed37: mov rcx, rax
    rcx = v4644;

    // 0x1413bed3a: shr rcx, 0x3c
    rcx = t62;

    // 0x1413bed3e: mov r12, rax
    r12 = v4644;

    // 0x1413bed41: shr r12, 0x20
    r12 = t63;

    // 0x1413bed45: shr r12, cl
    r12 = t64;

    // 0x1413bed52: add rdi, r10
    rdi = t65;

    // 0x1413bed55: xor r12, rax
    r12 = t66;

    // 0x1413bed58: imul r12, r13
    r12 = t67;

    // 0x1413bed5c: xor r12, rsi
    r12 = t68;

    // 0x1413bed69: mov r10, rdx
    r10 = v4506;

    // 0x1413bed6c: xor r10, rax
    r10 = t69;

    // 0x1413bed6f: imul r10, rax
    r10 = t70;

    // 0x1413bed73: mov rcx, r10
    rcx = v4712;

    // 0x1413bed76: shr rcx, 0x3c
    rcx = t71;

    // 0x1413bed7a: mov r13, r10
    r13 = v4712;

    // 0x1413bed7d: shr r13, 0x20
    r13 = t72;

    // 0x1413bed81: shr r13, cl
    r13 = t73;

    // 0x1413bed8e: xor rcx, r12
    rcx = t74;

    // 0x1413bed91: xor r13, r10
    r13 = t75;

    // 0x1413bed94: imul r13, rax
    r13 = t76;

    // 0x1413bed98: xor r13, rsi
    r13 = t77;

    // 0x1413beda5: xor rax, r13
    rax = t78;

    // 0x1413bedab: or rax, rcx
    rax = t79;

    // 0x1413bedb5: mov rax, qword ptr [rbp - 0x28]
    rax = v2906;

    // 0x1413bedc1: mov r10, qword ptr [r15]
    r10 = v2710;

    // 0x1413bedc4: mov rcx, qword ptr [r15 + 8]
    rcx = v2048;

    // 0x1413bedcc: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2054;

    // 0x1413bedd4: mov rcx, qword ptr [r15 + 0x100]
    rcx = v2055;

    // 0x1413beddf: mov rcx, qword ptr [r15 + 0x198]
    rcx = v2729;

    // 0x1413beded: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2988;

    // 0x1413bedf9: sete r12b
    r12 = t80;

    // 0x1413bee07: xor rdx, rax
    rdx = t81;

    // 0x1413bee0a: imul rdx, rax
    rdx = t82;

    // 0x1413bee0e: mov rcx, rdx
    rcx = v4888;

    // 0x1413bee11: shr rcx, 0x3c
    rcx = t83;

    // 0x1413bee15: mov r13, rdx
    r13 = v4888;

    // 0x1413bee18: shr r13, 0x20
    r13 = t84;

    // 0x1413bee1c: shr r13, cl
    r13 = t85;

    // 0x1413bee23: xor r13, rdx
    r13 = t86;

    // 0x1413bee26: imul r13, rax
    r13 = t87;

    // 0x1413bee2a: xor r13, rsi
    r13 = t88;

    // 0x1413bee3d: sete r8b
    r8 = t89;

    // 0x1413bee41: and r8d, r12d
    r8 = t90;

    // 0x1413bee44: imul r8, rdi
    r8 = t91;

    // 0x1413bee52: mov rsi, r14
    rsi = v4977;

    // 0x1413bee55: sub rsi, r8
    rsi = t92;

    // 0x1413bee58: imul rsi, qword ptr [rbp - 0x48]
    rsi = v4981;

    // 0x1413bee5d: mov rax, qword ptr [rbp - 0x98]
    rax = v3307;

    // 0x1413bee64: or rax, qword ptr [rbp - 0xa8]
    rax = t93;

    // 0x1413bee6b: sete cl
    rcx = t94;

    // 0x1413bee71: and al, cl
    rax = t95;

    // 0x1413bee73: movzx ecx, al
    rcx = t96;

    // 0x1413bee76: mov rax, qword ptr [rbp - 0x50]
    rax = v3409;

    // 0x1413bee7a: and eax, ecx
    rax = t97;

    // 0x1413bee8a: imul rcx, rbx
    rcx = t98;

    // 0x1413bee98: add rdi, rcx
    rdi = t99;

    // 0x1413bee9b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3098;

    // 0x1413bee9f: imul rdi, rdx
    rdi = t100;

    // 0x1413beeb1: xor rdx, rdi
    rdx = t101;

    // 0x1413beeb4: imul rdx, rdi
    rdx = t102;

    // 0x1413beeb8: mov rcx, rdx
    rcx = v5080;

    // 0x1413beebb: shr rcx, 0x3c
    rcx = t103;

    // 0x1413beebf: mov rbx, rdx
    rbx = v5080;

    // 0x1413beec2: shr rbx, 0x20
    rbx = t104;

    // 0x1413beec6: shr rbx, cl
    rbx = t105;

    // 0x1413beec9: xor rbx, rdx
    rbx = t106;

    // 0x1413beecc: imul rbx, rdi
    rbx = t107;

    // 0x1413beed0: xor rbx, qword ptr [rbp - 0xe0]
    rbx = t108;

    // 0x1413beed7: add rsi, r8
    rsi = t109;

    // 0x1413beee4: add rcx, rbx
    rcx = t110;

    // 0x1413beeeb: sub rbx, rsi
    rbx = t111;

    // 0x1413beef8: add r8, rbx
    r8 = t112;

    // 0x1413beefb: imul r8, rax
    r8 = t113;

    // 0x1413beeff: add r8, rsi
    r8 = t114;

    // 0x1413bef02: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3435;

    // 0x1413bef09: sub r11, rdx
    r11 = v4557;

    // 0x1413bef0c: mov r12, qword ptr [rbp - 0x58]
    r12 = v4145;

    // 0x1413bef10: imul r11, r12
    r11 = v5188;

    // 0x1413bef14: add r11, rdx
    r11 = v5198;

    // 0x1413bef21: xor rdx, rbx
    rdx = v5210;

    // 0x1413bef28: mov rcx, rdx
    rcx = v5219;

    // 0x1413bef2f: mov rsi, rdx
    rsi = v5219;

    // 0x1413bef51: sub rdx, r8
    rdx = t115;

    // 0x1413bef58: imul rdx, rbx
    rdx = v5268;

    // 0x1413bef5c: mov r13, rsi
    r13 = v5259;

    // 0x1413bef5f: sub r13, r8
    r13 = t116;

    // 0x1413bef62: sub r13, rdx
    r13 = t117;

    // 0x1413bef6f: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3811;

    // 0x1413bef7d: mov rcx, rdi
    rcx = v5311;

    // 0x1413bef84: mov rax, rdi
    rax = v5311;

    // 0x1413bef98: add rcx, r13
    rcx = t118;

    // 0x1413befa9: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3736;

    // 0x1413befb4: lea rdi, [rdx + rcx]
    rdi = v5278;

    // 0x1413befb8: add rdi, r8
    rdi = t119;

    // 0x1413befbb: sub rax, r8
    rax = t120;

    // 0x1413befbe: sub rax, rdx
    rax = t121;

    // 0x1413befc1: sub rax, rcx
    rax = v5392;

    // 0x1413befce: sub rcx, rdi
    rcx = t122;

    // 0x1413befd1: imul rcx, qword ptr [rbp - 0x60]
    rcx = v5410;

    // 0x1413befd6: sub rax, rcx
    rax = t123;

    // 0x1413befe3: add rdx, rax
    rdx = t124;

    // 0x1413befe6: add rdi, r10
    rdi = t125;

    // 0x1413befe9: add rdi, rcx
    rdi = t126;

    // 0x1413beff6: add r15, rdi
    r15 = t127;

    // 0x1413beffe: add r15, rdx
    r15 = v5458;

    // 0x1413bf001: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3201;

    // 0x1413bf008: or r9, qword ptr [rbp - 0x68]
    r9 = t128;

    // 0x1413bf00c: or r9, qword ptr [rbp - 0xc0]
    r9 = t129;

    // 0x1413bf021: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4810;

    // 0x1413bf025: imul rdx, rcx
    rdx = t130;

    // 0x1413bf029: or r9, r13
    r9 = v5487;

    // 0x1413bf02c: imul r9, rcx
    r9 = t131;

    // 0x1413bf03e: imul r8, r9
    r8 = t132;

    // 0x1413bf042: add r8, rdx
    r8 = t133;

    // 0x1413bf045: imul rcx, rdi
    rcx = t134;

    // 0x1413bf049: imul r9, rax
    r9 = t135;

    // 0x1413bf04d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4864;

    // 0x1413bf051: add rcx, rdi
    rcx = v5531;

    // 0x1413bf054: add r9, rcx
    r9 = t136;

    // 0x1413bf057: mov rcx, r12
    rcx = v5196;

    // 0x1413bf05a: imul r9, r12
    r9 = v5549;

    // 0x1413bf05e: add r9, r8
    r9 = t137;

    // 0x1413bf061: mov r12, qword ptr [rbp - 0x78]
    r12 = v4510;

    // 0x1413bf08a: add rdx, qword ptr [rbp - 0x80]
    rdx = v4823;

    // 0x1413bf08e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2807;

    // 0x1413bf09f: or rdi, qword ptr [rbp - 0xe8]
    rdi = v2826;

    // 0x1413bf0a6: or rdi, r13
    rdi = v5368;

    // 0x1413bf0a9: or rdi, rcx
    rdi = v5557;

    // 0x1413bf0ac: imul rdi, rdx
    rdi = v5607;

    // 0x1413bf0b0: add rdi, rax
    rdi = v5649;

    // 0x1413bf0b8: mov rax, qword ptr [rbp - 0x18]
    rax = v4285;

    // 0x1413bf0cc: mov r9, qword ptr [rbp - 0x50]
    r9 = v5020;

    // 0x1413bf0d0: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5137;

    // 0x1413bf0d4: imul rdx, r9
    rdx = t138;

    // 0x1413bf0d8: mov rcx, r10
    rcx = v4808;

    // 0x1413bf0db: lea rax, [r10 + rdx]
    rax = t139;

    // 0x1413bf0df: mov r10, rdx
    r10 = v5700;

    // 0x1413bf0ec: sub r8, rax
    r8 = t140;

    // 0x1413bf0ef: imul r8, rbx
    r8 = v5712;

    // 0x1413bf0fa: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3149;

    // 0x1413bf0fe: imul r14, rdi
    r14 = v5724;

    // 0x1413bf10f: imul rdx, r9
    rdx = t141;

    // 0x1413bf113: sub r14, rdx
    r14 = t142;

    // 0x1413bf120: add r11, r14
    r11 = t143;

    // 0x1413bf123: imul r11, rbx
    r11 = v5762;

    // 0x1413bf12a: or rbx, r13
    rbx = v5774;

    // 0x1413bf12d: or rbx, qword ptr [rbp - 0x58]
    rbx = v5781;

    // 0x1413bf131: or rbx, r9
    rbx = t144;

    // 0x1413bf134: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4849;

    // 0x1413bf13b: mov r9, qword ptr [rbp - 0x28]
    r9 = v4836;

    // 0x1413bf13f: sub r9, rdi
    r9 = t145;

    // 0x1413bf142: imul rbx, r9
    rbx = t146;

    // 0x1413bf146: add rbx, rdi
    rbx = t147;

    // 0x1413bf151: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5056;

    // 0x1413bf15d: sub rsi, r10
    rsi = t148;

    // 0x1413bf160: sub rsi, r8
    rsi = t149;

    // 0x1413bf16d: add rdi, rsi
    rdi = t150;

    // 0x1413bf170: add r8, rax
    r8 = t151;

    // 0x1413bf17d: add rax, r8
    rax = t152;

    // 0x1413bf184: add rax, rdi
    rax = v5886;

    // 0x1413bf1a4: sub r14, r11
    r14 = t153;

    // 0x1413bf1b1: add rax, r14
    rax = t154;

    // 0x1413bf1b8: sub r14, rax
    r14 = v5938;

    // 0x1413bf1c5: add rsi, r14
    rsi = t155;

    // 0x1413bf1c8: imul rsi, qword ptr [rbp - 0x60]
    rsi = v5970;

    // 0x1413bf1cd: sub r14, rsi
    r14 = t156;

    // 0x1413bf1da: add rdi, r14
    rdi = t157;

    // 0x1413bf1e2: add rdx, qword ptr [rbp - 0x38]
    rdx = t158;

    // 0x1413bf1e6: add rdx, r11
    rdx = t159;

    // 0x1413bf1e9: add rdx, rax
    rdx = v6012;

    // 0x1413bf1ec: add rdx, rsi
    rdx = t160;

    // 0x1413bf1ef: add rdx, rdi
    rdx = v6028;

    // 0x1413bf1fc: add rax, rdx
    rax = t161;

    // 0x1413bf1ff: add rax, r15
    rax = t162;

    // 0x1413bf209: pop rbp
    rbp = v2057;

    // 0x14038e13f: mov rsp, r12
    rsp = v5571;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5563;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5653;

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
    r9 = v5672;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5202;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5818;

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
    rdi = v5837;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038e14f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t163;
    *(uint8_t*)0x7fff001fee4e = t164;
    *(uint8_t*)0x7fff001fee4d = t165;
    *(uint8_t*)0x7fff001fee4c = t166;
    *(uint8_t*)0x7fff001fee4b = t167;
    *(uint8_t*)0x7fff001fee4a = t168;
    *(uint8_t*)0x7fff001fee49 = t169;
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
    *(uint8_t*)0x7fff001fee77 = t170;
    *(uint8_t*)0x7fff001fee76 = t171;
    *(uint8_t*)0x7fff001fee75 = t172;
    *(uint8_t*)0x7fff001fee74 = t173;
    *(uint8_t*)0x7fff001fee73 = t174;
    *(uint8_t*)0x7fff001fee72 = t175;
    *(uint8_t*)0x7fff001fee71 = t176;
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
    *(uint8_t*)0x7fff001fee97 = t177;
    *(uint8_t*)0x7fff001fee96 = t178;
    *(uint8_t*)0x7fff001fee95 = t179;
    *(uint8_t*)0x7fff001fee94 = t180;
    *(uint8_t*)0x7fff001fee93 = t181;
    *(uint8_t*)0x7fff001fee92 = t182;
    *(uint8_t*)0x7fff001fee91 = t183;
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
    *(uint8_t*)0x7fff001feecf = t184;
    *(uint8_t*)0x7fff001feece = t185;
    *(uint8_t*)0x7fff001feecd = t186;
    *(uint8_t*)0x7fff001feecc = t187;
    *(uint8_t*)0x7fff001feecb = t188;
    *(uint8_t*)0x7fff001feeca = t189;
    *(uint8_t*)0x7fff001feec9 = t190;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t191;
    *(uint8_t*)0x7fff001fee26 = t192;
    *(uint8_t*)0x7fff001fee25 = t193;
    *(uint8_t*)0x7fff001fee24 = t194;
    *(uint8_t*)0x7fff001fee23 = t195;
    *(uint8_t*)0x7fff001fee22 = t196;
    *(uint8_t*)0x7fff001fee21 = t197;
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
    *(uint8_t*)0x7fff001fef2f = t198;
    *(uint8_t*)0x7fff001fef2e = t199;
    *(uint8_t*)0x7fff001fef2d = t200;
    *(uint8_t*)0x7fff001fef2c = t201;
    *(uint8_t*)0x7fff001fef2b = t202;
    *(uint8_t*)0x7fff001fef2a = t203;
    *(uint8_t*)0x7fff001fef29 = t204;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t205;
    *(uint8_t*)0x7fff001fef3e = t206;
    *(uint8_t*)0x7fff001fef3d = t207;
    *(uint8_t*)0x7fff001fef3c = t208;
    *(uint8_t*)0x7fff001fef3b = t209;
    *(uint8_t*)0x7fff001fef3a = t210;
    *(uint8_t*)0x7fff001fef39 = t211;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t212;
    *(uint8_t*)0x7fff001fef46 = t213;
    *(uint8_t*)0x7fff001fef45 = t214;
    *(uint8_t*)0x7fff001fef44 = t215;
    *(uint8_t*)0x7fff001fef43 = t216;
    *(uint8_t*)0x7fff001fef42 = t217;
    *(uint8_t*)0x7fff001fef41 = t218;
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
    *(uint8_t*)0x7fff001fef67 = t219;
    *(uint8_t*)0x7fff001fef66 = t220;
    *(uint8_t*)0x7fff001fef65 = t221;
    *(uint8_t*)0x7fff001fef64 = t222;
    *(uint8_t*)0x7fff001fef63 = t223;
    *(uint8_t*)0x7fff001fef62 = t224;
    *(uint8_t*)0x7fff001fef61 = t225;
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
    *(uint8_t*)0x7fff001fef97 = t226;
    *(uint8_t*)0x7fff001fef96 = t227;
    *(uint8_t*)0x7fff001fef95 = t228;
    *(uint8_t*)0x7fff001fef94 = t229;
    *(uint8_t*)0x7fff001fef93 = t230;
    *(uint8_t*)0x7fff001fef92 = t231;
    *(uint8_t*)0x7fff001fef91 = t232;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t233;
    *(uint8_t*)0x7fff001fef9e = t234;
    *(uint8_t*)0x7fff001fef9d = t235;
    *(uint8_t*)0x7fff001fef9c = t236;
    *(uint8_t*)0x7fff001fef9b = t237;
    *(uint8_t*)0x7fff001fef9a = t238;
    *(uint8_t*)0x7fff001fef99 = t239;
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
    *(uint8_t*)0x7fff001fefb7 = t240;
    *(uint8_t*)0x7fff001fefb6 = t241;
    *(uint8_t*)0x7fff001fefb5 = t242;
    *(uint8_t*)0x7fff001fefb4 = t243;
    *(uint8_t*)0x7fff001fefb3 = t244;
    *(uint8_t*)0x7fff001fefb2 = t245;
    *(uint8_t*)0x7fff001fefb1 = t246;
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

    // 0x14040fe35: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428803e4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428803f2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142880407: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1413be726: push rbp
    *(uint8_t*)0x7fff001fee37 = t219;
    *(uint8_t*)0x7fff001fee36 = t220;
    *(uint8_t*)0x7fff001fee35 = t221;
    *(uint8_t*)0x7fff001fee34 = t222;
    *(uint8_t*)0x7fff001fee33 = t223;
    *(uint8_t*)0x7fff001fee32 = t224;
    *(uint8_t*)0x7fff001fee31 = t225;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413be74d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x48d61ebfce68922b;

    // 0x1413be754: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2826;

    // 0x1413be767: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x48d61ebfce68922c;

    // 0x1413be788: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2869;

    // 0x1413be79d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2906;

    // 0x1413be7ad: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x2f2d5006c8725abc;

    // 0x1413be7b3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2938;

    // 0x1413be7e3: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2988;

    // 0x1413be7f1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x89a5297267d7ffcb;

    // 0x1413be804: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x89a5297267d7ffcc;

    // 0x1413be80a: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x1413be86c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3149;

    // 0x1413be882: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t247;
    *(uint8_t*)0x7fff001fed8e = t248;
    *(uint8_t*)0x7fff001fed8d = t249;
    *(uint8_t*)0x7fff001fed8c = t250;
    *(uint8_t*)0x7fff001fed8b = t251;
    *(uint8_t*)0x7fff001fed8a = t252;
    *(uint8_t*)0x7fff001fed89 = t253;
    *(uint64_t*)0x7fff001fed88 = v3183;

    // 0x1413be88f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3201;

    // 0x1413be8a0: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t254;
    *(uint8_t*)0x7fff001fedf6 = t255;
    *(uint8_t*)0x7fff001fedf5 = t256;
    *(uint8_t*)0x7fff001fedf4 = t257;
    *(uint8_t*)0x7fff001fedf3 = t258;
    *(uint8_t*)0x7fff001fedf2 = t259;
    *(uint8_t*)0x7fff001fedf1 = t260;
    *(uint64_t*)0x7fff001fedf0 = v3098;

    // 0x1413be8cc: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t261;
    *(uint8_t*)0x7fff001fed56 = t262;
    *(uint8_t*)0x7fff001fed55 = t263;
    *(uint8_t*)0x7fff001fed54 = t264;
    *(uint8_t*)0x7fff001fed53 = t265;
    *(uint8_t*)0x7fff001fed52 = t266;
    *(uint8_t*)0x7fff001fed51 = t267;
    *(uint64_t*)0x7fff001fed50 = v3143;

    // 0x1413be8e2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t268;
    *(uint8_t*)0x7fff001fed9e = t269;
    *(uint8_t*)0x7fff001fed9d = t270;
    *(uint8_t*)0x7fff001fed9c = t271;
    *(uint8_t*)0x7fff001fed9b = t272;
    *(uint8_t*)0x7fff001fed9a = t273;
    *(uint8_t*)0x7fff001fed99 = t274;
    *(uint64_t*)0x7fff001fed98 = v3307;

    // 0x1413be92b: cmp r10, rcx
    *(bytes<0>*)<sym> = t275;

    // 0x1413be931: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3409;

    // 0x1413be939: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3422;

    // 0x1413be9dc: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0xad;
    *(uint8_t*)0x7fff001fed5e = 0xa;
    *(uint8_t*)0x7fff001fed5d = 0xd8;
    *(uint8_t*)0x7fff001fed5c = 0x76;
    *(uint8_t*)0x7fff001fed5b = 0x10;
    *(uint8_t*)0x7fff001fed5a = 0x70;
    *(uint8_t*)0x7fff001fed59 = 0x26;
    *(uint64_t*)0x7fff001fed58 = v3535;

    // 0x1413be9f5: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1413bea3b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xea803beea2728c48;

    // 0x1413bea50: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3736;

    // 0x1413beaca: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v3811;

    // 0x1413beafd: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x31;
    *(uint8_t*)0x7fff001fed6e = 0x27;
    *(uint8_t*)0x7fff001fed6d = 0x9e;
    *(uint8_t*)0x7fff001fed6c = 0xf;
    *(uint8_t*)0x7fff001fed6b = 0x47;
    *(uint8_t*)0x7fff001fed6a = 0x50;
    *(uint8_t*)0x7fff001fed69 = 0x63;
    *(uint64_t*)0x7fff001fed68 = v3849;

    // 0x1413beb5d: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0xce;
    *(uint8_t*)0x7fff001fed7e = 0xeb;
    *(uint8_t*)0x7fff001fed7d = 0xd8;
    *(uint8_t*)0x7fff001fed7c = 0x77;
    *(uint8_t*)0x7fff001fed7b = 0x4f;
    *(uint8_t*)0x7fff001fed7a = 0xb1;
    *(uint8_t*)0x7fff001fed79 = 0x73;
    *(uint64_t*)0x7fff001fed78 = v2807;

    // 0x1413beb7a: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t276;
    *(uint8_t*)0x7fff001fed76 = t277;
    *(uint8_t*)0x7fff001fed75 = t278;
    *(uint8_t*)0x7fff001fed74 = t279;
    *(uint8_t*)0x7fff001fed73 = t280;
    *(uint8_t*)0x7fff001fed72 = t281;
    *(uint8_t*)0x7fff001fed71 = t282;
    *(uint64_t*)0x7fff001fed70 = v4094;

    // 0x1413beb87: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4112;

    // 0x1413beb8f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4132;

    // 0x1413beb96: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4145;

    // 0x1413bebea: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3435;

    // 0x1413bec19: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t283;
    *(uint8_t*)0x7fff001fee1e = t284;
    *(uint8_t*)0x7fff001fee1d = t285;
    *(uint8_t*)0x7fff001fee1c = t286;
    *(uint8_t*)0x7fff001fee1b = t287;
    *(uint8_t*)0x7fff001fee1a = t288;
    *(uint8_t*)0x7fff001fee19 = t289;
    *(uint64_t*)0x7fff001fee18 = v4285;

    // 0x1413bec34: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x11;
    *(uint8_t*)0x7fff001fedfe = 0x74;
    *(uint8_t*)0x7fff001fedfd = 0xfb;
    *(uint8_t*)0x7fff001fedfc = 0xea;
    *(uint8_t*)0x7fff001fedfb = 0xbf;
    *(uint8_t*)0x7fff001fedfa = 0xa4;
    *(uint8_t*)0x7fff001fedf9 = 0x89;
    *(uint64_t*)0x7fff001fedf8 = v4306;

    // 0x1413bec9d: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413beca5: cmp rdi, r10
    *(bytes<0>*)<sym> = v4422;

    // 0x1413bedbd: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v4510;

    // 0x1413bedc8: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t290;
    *(uint8_t*)0x7fff001fedc6 = t291;
    *(uint8_t*)0x7fff001fedc5 = t292;
    *(uint8_t*)0x7fff001fedc4 = t293;
    *(uint8_t*)0x7fff001fedc3 = t294;
    *(uint8_t*)0x7fff001fedc2 = t295;
    *(uint8_t*)0x7fff001fedc1 = t296;
    *(uint64_t*)0x7fff001fedc0 = v4810;

    // 0x1413bedd0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t297;
    *(uint8_t*)0x7fff001fedb6 = t298;
    *(uint8_t*)0x7fff001fedb5 = t299;
    *(uint8_t*)0x7fff001fedb4 = t300;
    *(uint8_t*)0x7fff001fedb3 = t301;
    *(uint8_t*)0x7fff001fedb2 = t302;
    *(uint8_t*)0x7fff001fedb1 = t303;
    *(uint64_t*)0x7fff001fedb0 = v4823;

    // 0x1413beddb: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t304;
    *(uint8_t*)0x7fff001fee0e = t305;
    *(uint8_t*)0x7fff001fee0d = t306;
    *(uint8_t*)0x7fff001fee0c = t307;
    *(uint8_t*)0x7fff001fee0b = t308;
    *(uint8_t*)0x7fff001fee0a = t309;
    *(uint8_t*)0x7fff001fee09 = t310;
    *(uint64_t*)0x7fff001fee08 = v4836;

    // 0x1413bede6: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xbd;
    *(uint8_t*)0x7fff001fedae = 0xbb;
    *(uint8_t*)0x7fff001fedad = 0xe3;
    *(uint8_t*)0x7fff001fedac = 0x76;
    *(uint8_t*)0x7fff001fedab = 0x8c;
    *(uint8_t*)0x7fff001fedaa = 0xe6;
    *(uint8_t*)0x7fff001feda9 = 0x57;
    *(uint64_t*)0x7fff001feda8 = v4849;

    // 0x1413bedf5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4864;

    // 0x1413bee1f: mov qword ptr [r8 + r9], r11
    *(uint8_t*)0x7fff001ff00f = 0x9c;
    *(uint8_t*)0x7fff001ff00e = 0x12;
    *(uint8_t*)0x7fff001ff00d = 0x29;
    *(uint8_t*)0x7fff001ff00c = 0x97;
    *(uint8_t*)0x7fff001ff00b = 0x69;
    *(uint8_t*)0x7fff001ff00a = 0xf1;
    *(uint8_t*)0x7fff001ff009 = 0x56;
    *(uint64_t*)0x7fff001ff008 = v4557;

    // 0x1413bee3a: cmp r13, rax
    *(bytes<0>*)<sym> = t311;

    // 0x1413bee41: and r8d, r12d
    *(bytes<0>*)<sym> = t312;

    // 0x1413bee73: movzx ecx, al
    *(bytes<0>*)<sym> = t313;
    *(bytes<0>*)<sym> = t314;

    // 0x1413bee7a: and eax, ecx
    *(bytes<0>*)<sym> = t315;

    // 0x1413bee7c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t316;
    *(uint8_t*)0x7fff001fede6 = t317;
    *(uint8_t*)0x7fff001fede5 = t318;
    *(uint8_t*)0x7fff001fede4 = t319;
    *(uint8_t*)0x7fff001fede3 = t320;
    *(uint8_t*)0x7fff001fede2 = t321;
    *(uint8_t*)0x7fff001fede1 = t322;
    *(uint64_t*)0x7fff001fede0 = v5020;

    // 0x1413beea3: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t323;
    *(uint8_t*)0x7fff001fee16 = t324;
    *(uint8_t*)0x7fff001fee15 = t325;
    *(uint8_t*)0x7fff001fee14 = t326;
    *(uint8_t*)0x7fff001fee13 = t327;
    *(uint8_t*)0x7fff001fee12 = t328;
    *(uint8_t*)0x7fff001fee11 = t329;
    *(uint64_t*)0x7fff001fee10 = v5056;

    // 0x1413beee7: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t330;
    *(uint8_t*)0x7fff001fedf6 = t331;
    *(uint8_t*)0x7fff001fedf5 = t332;
    *(uint8_t*)0x7fff001fedf4 = t333;
    *(uint8_t*)0x7fff001fedf3 = t334;
    *(uint8_t*)0x7fff001fedf2 = t335;
    *(uint8_t*)0x7fff001fedf1 = t336;
    *(uint64_t*)0x7fff001fedf0 = v5137;

    // 0x1413bf065: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t337;
    *(uint8_t*)0x7fff001fee46 = t338;
    *(uint8_t*)0x7fff001fee45 = t339;
    *(uint8_t*)0x7fff001fee44 = t340;
    *(uint8_t*)0x7fff001fee43 = t341;
    *(uint8_t*)0x7fff001fee42 = t342;
    *(uint8_t*)0x7fff001fee41 = t343;
    *(uint64_t*)0x7fff001fee40 = v5470;

    // 0x1413bf069: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t344;
    *(uint8_t*)0x7fff001fee4e = t345;
    *(uint8_t*)0x7fff001fee4d = t346;
    *(uint8_t*)0x7fff001fee4c = t347;
    *(uint8_t*)0x7fff001fee4b = t348;
    *(uint8_t*)0x7fff001fee4a = t349;
    *(uint8_t*)0x7fff001fee49 = t350;
    *(uint64_t*)0x7fff001fee48 = v5563;

    // 0x1413bf0b3: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t351;
    *(uint8_t*)0x7fff001fee96 = t352;
    *(uint8_t*)0x7fff001fee95 = t353;
    *(uint8_t*)0x7fff001fee94 = t354;
    *(uint8_t*)0x7fff001fee93 = t355;
    *(uint8_t*)0x7fff001fee92 = t356;
    *(uint8_t*)0x7fff001fee91 = t357;
    *(uint64_t*)0x7fff001fee90 = v5653;

    // 0x1413bf0bc: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t358;
    *(uint8_t*)0x7fff001fef2e = t359;
    *(uint8_t*)0x7fff001fef2d = t360;
    *(uint8_t*)0x7fff001fef2c = t361;
    *(uint8_t*)0x7fff001fef2b = t362;
    *(uint8_t*)0x7fff001fef2a = t363;
    *(uint8_t*)0x7fff001fef29 = t364;
    *(uint64_t*)0x7fff001fef28 = v5672;

    // 0x1413bf0c4: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x9c;
    *(uint8_t*)0x7fff001fef36 = 0x12;
    *(uint8_t*)0x7fff001fef35 = 0x29;
    *(uint8_t*)0x7fff001fef34 = 0x97;
    *(uint8_t*)0x7fff001fef33 = 0x69;
    *(uint8_t*)0x7fff001fef32 = 0xf1;
    *(uint8_t*)0x7fff001fef31 = 0x56;
    *(uint64_t*)0x7fff001fef30 = v5202;

    // 0x1413bf149: mov qword ptr [r12 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t365;
    *(uint8_t*)0x7fff001fef46 = t366;
    *(uint8_t*)0x7fff001fef45 = t367;
    *(uint8_t*)0x7fff001fef44 = t368;
    *(uint8_t*)0x7fff001fef43 = t369;
    *(uint8_t*)0x7fff001fef42 = t370;
    *(uint8_t*)0x7fff001fef41 = t371;
    *(uint64_t*)0x7fff001fef40 = v5818;

    // 0x1413bf155: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t372;
    *(uint8_t*)0x7fff001fef9e = t373;
    *(uint8_t*)0x7fff001fef9d = t374;
    *(uint8_t*)0x7fff001fef9c = t375;
    *(uint8_t*)0x7fff001fef9b = t376;
    *(uint8_t*)0x7fff001fef9a = t377;
    *(uint8_t*)0x7fff001fef99 = t378;
    *(uint64_t*)0x7fff001fef98 = v5837;

    // 0x1413bf187: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t379;
    *(uint8_t*)0x7fff001fefde = t380;
    *(uint8_t*)0x7fff001fefdd = t381;
    *(uint8_t*)0x7fff001fefdc = t382;
    *(uint8_t*)0x7fff001fefdb = t383;
    *(uint8_t*)0x7fff001fefda = t384;
    *(uint8_t*)0x7fff001fefd9 = t385;
    *(uint64_t*)0x7fff001fefd8 = v5898;

    // 0x1413bf19c: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xf4;
    *(uint8_t*)0x7fff001fefe6 = 0x3c;
    *(uint8_t*)0x7fff001fefe5 = 0xd1;
    *(uint8_t*)0x7fff001fefe4 = 0x5b;
    *(uint8_t*)0x7fff001fefe3 = 0xba;
    *(uint8_t*)0x7fff001fefe2 = 0x31;
    *(uint8_t*)0x7fff001fefe1 = 0x1c;
    *(uint64_t*)0x7fff001fefe0 = v5919;

    // 0x14038e142: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xe1;
    *(uint64_t*)0x7fff001fee38 = 0x14038e147;

    // 0x14038e14f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xe1;
    *(uint64_t*)0x7fff001feff8 = 0x14038e153;

    // 0x9c12299769f16fab: add byte ptr [rax], al
    *(uint8_t*)0x9c12299769f1562f = 0x11;
```
