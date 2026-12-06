# Devirtualized pseudocode — chain bdll_1803c6797

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c6797` |
| seed | `0x985ebb658ee296eb` |
| insns_emulated | `4000` |
| expected_insns | `2437` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfebfde31737ecdfa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1119 |
| raw mem_writes | 6708 |
| stmts after lifting | 7827 |
| constant-only writes before fold | 6932 |
| constant-only writes after fold  | 6932 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 6313 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xc95caafe40ff0a90
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xfebfde31737ecdfc
```

## CSE common sub-expressions

```
    t1 = (v2798 + v2840)
    t2 = (v2861 - v2853)
    t3 = (v2871 + v2863)
    t4 = (v2925 ^ v2923)
    t5 = (v2927 * v2923)
    t6 = (v2938 >> 0x3c)
    t7 = (v2947 >> 0x20)
    t8 = zext<?>(v2958)
    t9 = (v2951 >> (zext<64>(extract<7:0>(v2940)) & 0x3f))
   t10 = (v2961 ^ v2934)
   t11 = (v2968 * v2923)
   t12 = (v2983 ^ v2981)
   t13 = (v2987 * v2981)
   t14 = (v2998 >> 0x3c)
   t15 = (v3007 >> 0x20)
   t16 = zext<?>(v3018)
   t17 = (v3011 >> (zext<64>(extract<7:0>(v3000)) & 0x3f))
   t18 = (v3021 ^ v2994)
   t19 = (v3028 * v2981)
   t20 = (v3035 ^ v2979)
   t21 = (v3046 ^ v3039)
   t22 = (v3070 ^ v3068)
   t23 = (v3083 * v3068)
   t24 = (v3094 >> 0x3c)
   t25 = (v3103 >> 0x20)
   t26 = zext<?>(v3114)
   t27 = (v3107 >> (zext<64>(extract<7:0>(v3096)) & 0x3f))
   t28 = (v3117 ^ v3090)
   t29 = (v3124 * v3068)
   t30 = (v3131 ^ v2979)
   t31 = (v3153 ^ v3135)
   t32 = (v3155 | v3055)
   t33 = concat(0x0, ((v3185 == 1) ? 0x1 : 0x0))
   t34 = (v3191 ^ v3189)
   t35 = (v3193 * v3189)
   t36 = (v3204 >> 0x3c)
   t37 = (v3213 >> 0x20)
   t38 = zext<?>(v3224)
   t39 = (v3217 >> (zext<64>(extract<7:0>(v3206)) & 0x3f))
   t40 = (v3227 ^ v3200)
   t41 = (v3234 * v3189)
   t42 = (v3241 ^ v2979)
   t43 = (v3252 ^ v3245)
   t44 = concat(0x0, ((v3259 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v3276)
   t46 = (v3295 * v3277)
   t47 = (v3297 + v2234)
   t48 = (v4268 * v3333)
   t49 = (v4270 - v3884)
   t50 = (v4417 ^ v4415)
   t51 = (v4419 * v4415)
   t52 = (v4430 >> 0x3c)
   t53 = (v4439 >> 0x20)
   t54 = zext<?>(v4450)
   t55 = (v4443 >> (zext<64>(extract<7:0>(v4432)) & 0x3f))
   t56 = (v4453 ^ v4426)
   t57 = (v4483 * v4415)
   t58 = (v4490 ^ v2979)
   t59 = (v4543 + v4494)
   t60 = (v4545 * v3277)
   t61 = (v4564 - v4571)
   t62 = (v4583 + v4575)
   t63 = (v4593 + v4571)
   t64 = (v4834 - v4645)
   t65 = (v5054 - v4645)
   t66 = (v5085 + v5064)
   t67 = (v5507 - v4645)
   t68 = (v5533 + v5525)
   t69 = (v5545 * v3346)
   t70 = (v5553 ^ v5551)
   t71 = (v5555 * v5551)
   t72 = (v5566 >> 0x3c)
   t73 = (v5575 >> 0x4)
   t74 = zext<?>(v5586)
   t75 = (v5579 >> (zext<64>(extract<7:0>(v5568)) & 0x3f))
   t76 = (v5589 ^ v5562)
   t77 = (v5596 * v5551)
   t78 = (v5609 ^ v5607)
   t79 = (v5611 * v5607)
   t80 = (v5622 >> 0x3c)
   t81 = (v5631 >> 0x4)
   t82 = zext<?>(v5642)
   t83 = (v5635 >> (zext<64>(extract<7:0>(v5624)) & 0x3f))
   t84 = (v5645 ^ v5618)
   t85 = (v5652 * v5607)
   t86 = (v5603 ^ v5659)
   t87 = (v5670 ^ v5663)
   t88 = (v5694 ^ v5692)
   t89 = (v5696 * v5692)
   t90 = (v5707 >> 0x3c)
   t91 = (v5716 >> 0x4)
   t92 = zext<?>(v5727)
   t93 = (v5720 >> (zext<64>(extract<7:0>(v5709)) & 0x3f))
   t94 = (v5730 ^ v5703)
   t95 = (v5737 * v5692)
   t96 = (v5744 ^ v5659)
   t97 = (v5755 ^ v5748)
   t98 = (v5779 | v5757)
   t99 = concat(extract<63:8>(v5703), ((v5786 == 1) ? 0x1 : 0x0))
  t100 = (v5792 ^ v5790)
  t101 = (v5794 * v5790)
  t102 = (v5805 >> 0x3c)
  t103 = (v5814 >> 0x4)
  t104 = zext<?>(v5825)
  t105 = (v5818 >> (zext<64>(extract<7:0>(v5807)) & 0x3f))
  t106 = (v5828 ^ v5801)
  t107 = (v5835 * v5790)
  t108 = concat(extract<63:8>(v5703), 0x0)
  t109 = (v5842 ^ v5659)
  t110 = (v5862 ^ v5855)
  t111 = concat(0x0, ((v5876 == 1) ? 0x1 : 0x0))
  t112 = (v5547 ^ v5880)
  t113 = (v5882 * v5880)
  t114 = (v5893 >> 0x3c)
  t115 = (v5902 >> 0x4)
  t116 = zext<?>(v5913)
  t117 = (v5906 >> (zext<64>(extract<7:0>(v5895)) & 0x3f))
  t118 = (v5916 ^ v5889)
  t119 = (v5943 * v5880)
  t120 = (v5950 ^ v5659)
  t121 = (v5972 - v4645)
  t122 = (v6010 + v6002)
  t123 = (v6084 - v4645)
  t124 = (v6135 + v6127)
  t125 = (v4645 + v3320)
  t126 = (v6210 * v3333)
  t127 = (v6212 + v2985)
  t128 = (v5871 | v5757)
  t129 = (v6224 | v5672)
  t130 = concat(0xb2d25a32c6b965, ((v6236 == 0) ? 0x1 : 0x0))
  t131 = concat(0xb2d25a32c6b965, (((v6236 == 0) ? 0x1 : 0x0) | 0x1))
  t132 = zext<?>(v6555)
  t133 = (v6558 * v6216)
  t134 = -(v6565)
  t135 = (v6565 + v4270)
  t136 = (v6771 - v6755)
  t137 = (v6797 | v3048)
  t138 = (v6799 | v3155)
  t139 = (0x207d2 + (v6813 + v6202))
  t140 = concat(0x0, ((v6811 == 0) ? 0x1 : 0x0))
  t141 = (v7196 - v6755)
  t142 = (v7293 - v7300)
  t143 = (v7310 + v7302)
  t144 = (v7320 * v7322)
  t145 = (v7322 | v3858)
  t146 = (v7328 * v7312)
  t147 = (v7335 + v7300)
  t148 = (v7300 * v7341)
  t149 = -(v7339)
  t150 = (v7343 - v7515)
  t151 = (v7611 - v7613)
  t152 = (v7615 - v7604)
  t153 = (v7633 + v7631)
  t154 = (v7897 + v5954)
  t155 = (v7924 + v7324)
  t156 = (v7324 - v7934)
  t157 = (v7946 + v7938)
  t158 = (v7970 + v7960)
  t159 = (v7992 + v7984)
  t160 = (v7934 + v3301)
  t161 = (v8038 + v8030)
  t162 = (v8040 + v6815)
  t163 = extract<63:56>(v2059)
  t164 = extract<55:48>(v2059)
  t165 = extract<47:40>(v2059)
  t166 = extract<39:32>(v2059)
  t167 = extract<31:24>(v2059)
  t168 = extract<23:16>(v2059)
  t169 = extract<15:8>(v2059)
  t170 = extract<63:56>(v2050)
  t171 = extract<55:48>(v2050)
  t172 = extract<47:40>(v2050)
  t173 = extract<39:32>(v2050)
  t174 = extract<31:24>(v2050)
  t175 = extract<23:16>(v2050)
  t176 = extract<15:8>(v2050)
  t177 = extract<63:56>(v2056)
  t178 = extract<55:48>(v2056)
  t179 = extract<47:40>(v2056)
  t180 = extract<39:32>(v2056)
  t181 = extract<31:24>(v2056)
  t182 = extract<23:16>(v2056)
  t183 = extract<15:8>(v2056)
  t184 = extract<63:56>(v2048)
  t185 = extract<55:48>(v2048)
  t186 = extract<47:40>(v2048)
  t187 = extract<39:32>(v2048)
  t188 = extract<31:24>(v2048)
  t189 = extract<23:16>(v2048)
  t190 = extract<15:8>(v2048)
  t191 = extract<63:56>(v2049)
  t192 = extract<55:48>(v2049)
  t193 = extract<47:40>(v2049)
  t194 = extract<39:32>(v2049)
  t195 = extract<31:24>(v2049)
  t196 = extract<23:16>(v2049)
  t197 = extract<15:8>(v2049)
  t198 = extract<63:56>(v2055)
  t199 = extract<55:48>(v2055)
  t200 = extract<47:40>(v2055)
  t201 = extract<39:32>(v2055)
  t202 = extract<31:24>(v2055)
  t203 = extract<23:16>(v2055)
  t204 = extract<15:8>(v2055)
  t205 = extract<63:56>(v2054)
  t206 = extract<55:48>(v2054)
  t207 = extract<47:40>(v2054)
  t208 = extract<39:32>(v2054)
  t209 = extract<31:24>(v2054)
  t210 = extract<23:16>(v2054)
  t211 = extract<15:8>(v2054)
  t212 = extract<63:56>(v2051)
  t213 = extract<55:48>(v2051)
  t214 = extract<47:40>(v2051)
  t215 = extract<39:32>(v2051)
  t216 = extract<31:24>(v2051)
  t217 = extract<23:16>(v2051)
  t218 = extract<15:8>(v2051)
  t219 = extract<63:56>(v2247)
  t220 = extract<55:48>(v2247)
  t221 = extract<47:40>(v2247)
  t222 = extract<39:32>(v2247)
  t223 = extract<31:24>(v2247)
  t224 = extract<23:16>(v2247)
  t225 = extract<15:8>(v2247)
  t226 = extract<63:56>(v2058)
  t227 = extract<55:48>(v2058)
  t228 = extract<47:40>(v2058)
  t229 = extract<39:32>(v2058)
  t230 = extract<31:24>(v2058)
  t231 = extract<23:16>(v2058)
  t232 = extract<15:8>(v2058)
  t233 = extract<63:56>(v2053)
  t234 = extract<55:48>(v2053)
  t235 = extract<47:40>(v2053)
  t236 = extract<39:32>(v2053)
  t237 = extract<31:24>(v2053)
  t238 = extract<23:16>(v2053)
  t239 = extract<15:8>(v2053)
  t240 = extract<63:56>(v2057)
  t241 = extract<55:48>(v2057)
  t242 = extract<47:40>(v2057)
  t243 = extract<39:32>(v2057)
  t244 = extract<31:24>(v2057)
  t245 = extract<23:16>(v2057)
  t246 = extract<15:8>(v2057)
  t247 = extract<63:56>(v2840)
  t248 = extract<55:48>(v2840)
  t249 = extract<47:40>(v2840)
  t250 = extract<39:32>(v2840)
  t251 = extract<31:24>(v2840)
  t252 = extract<23:16>(v2840)
  t253 = extract<15:8>(v2840)
  t254 = extract<31:0>(v2940)
  t255 = extract<31:0>(v3000)
  t256 = extract<63:56>(v3048)
  t257 = extract<55:48>(v3048)
  t258 = extract<47:40>(v3048)
  t259 = extract<39:32>(v3048)
  t260 = extract<31:24>(v3048)
  t261 = extract<23:16>(v3048)
  t262 = extract<15:8>(v3048)
  t263 = extract<63:56>(v2985)
  t264 = extract<55:48>(v2985)
  t265 = extract<47:40>(v2985)
  t266 = extract<39:32>(v2985)
  t267 = extract<31:24>(v2985)
  t268 = extract<23:16>(v2985)
  t269 = extract<15:8>(v2985)
  t270 = extract<31:0>(v3096)
  t271 = extract<63:56>(v2979)
  t272 = extract<55:48>(v2979)
  t273 = extract<47:40>(v2979)
  t274 = extract<39:32>(v2979)
  t275 = extract<31:24>(v2979)
  t276 = extract<23:16>(v2979)
  t277 = extract<15:8>(v2979)
  t278 = extract<63:56>(v3155)
  t279 = extract<55:48>(v3155)
  t280 = extract<47:40>(v3155)
  t281 = extract<39:32>(v3155)
  t282 = extract<31:24>(v3155)
  t283 = extract<23:16>(v3155)
  t284 = extract<15:8>(v3155)
  t285 = extract<31:0>(v3206)
  t286 = extract<63:56>(v3254)
  t287 = extract<55:48>(v3254)
  t288 = extract<47:40>(v3254)
  t289 = extract<39:32>(v3254)
  t290 = extract<31:24>(v3254)
  t291 = extract<23:16>(v3254)
  t292 = extract<15:8>(v3254)
  t293 = (extract<31:0>(v3274) & extract<31:0>(v3187))
  t294 = extract<63:56>(v3277)
  t295 = extract<55:48>(v3277)
  t296 = extract<47:40>(v3277)
  t297 = extract<39:32>(v3277)
  t298 = extract<31:24>(v3276)
  t299 = extract<23:16>(v3276)
  t300 = extract<15:8>(v3276)
  t301 = extract<63:56>(v3301)
  t302 = extract<55:48>(v3301)
  t303 = extract<47:40>(v3301)
  t304 = extract<39:32>(v3301)
  t305 = extract<31:24>(v3301)
  t306 = extract<23:16>(v3301)
  t307 = extract<15:8>(v3301)
  t308 = extract<63:56>(v3333)
  t309 = extract<55:48>(v3333)
  t310 = extract<47:40>(v3333)
  t311 = extract<39:32>(v3333)
  t312 = extract<31:24>(v3333)
  t313 = extract<23:16>(v3333)
  t314 = extract<15:8>(v3333)
  t315 = extract<63:56>(v3346)
  t316 = extract<55:48>(v3346)
  t317 = extract<47:40>(v3346)
  t318 = extract<39:32>(v3346)
  t319 = extract<31:24>(v3346)
  t320 = extract<23:16>(v3346)
  t321 = extract<15:8>(v3346)
  t322 = extract<63:56>(v3372)
  t323 = extract<55:48>(v3372)
  t324 = extract<47:40>(v3372)
  t325 = extract<39:32>(v3372)
  t326 = extract<31:24>(v3372)
  t327 = extract<23:16>(v3372)
  t328 = extract<15:8>(v3372)
  t329 = extract<63:56>(v3918)
  t330 = extract<55:48>(v3918)
  t331 = extract<47:40>(v3918)
  t332 = extract<39:32>(v3918)
  t333 = extract<31:24>(v3918)
  t334 = extract<23:16>(v3918)
  t335 = extract<15:8>(v3918)
  t336 = extract<63:56>(v3984)
  t337 = extract<55:48>(v3984)
  t338 = extract<47:40>(v3984)
  t339 = extract<39:32>(v3984)
  t340 = extract<31:24>(v3984)
  t341 = extract<23:16>(v3984)
  t342 = extract<15:8>(v3984)
  t343 = extract<63:56>(v4270)
  t344 = extract<55:48>(v4270)
  t345 = extract<47:40>(v4270)
  t346 = extract<39:32>(v4270)
  t347 = extract<31:24>(v4270)
  t348 = extract<23:16>(v4270)
  t349 = extract<15:8>(v4270)
  t350 = extract<31:0>(v4432)
  t351 = extract<31:0>(v5568)
  t352 = extract<31:0>(v5624)
  t353 = extract<63:56>(v5672)
  t354 = extract<55:48>(v5672)
  t355 = extract<47:40>(v5672)
  t356 = extract<39:32>(v5672)
  t357 = extract<31:24>(v5672)
  t358 = extract<23:16>(v5672)
  t359 = extract<15:8>(v5672)
  t360 = extract<31:0>(v5709)
  t361 = extract<63:56>(v5757)
  t362 = extract<55:48>(v5757)
  t363 = extract<47:40>(v5757)
  t364 = extract<39:32>(v5757)
  t365 = extract<31:24>(v5757)
  t366 = extract<23:16>(v5757)
  t367 = extract<15:8>(v5757)
  t368 = extract<31:0>(v5807)
  t369 = extract<31:0>(v5895)
  t370 = extract<63:56>(v5954)
  t371 = extract<55:48>(v5954)
  t372 = extract<47:40>(v5954)
  t373 = extract<39:32>(v5954)
  t374 = extract<31:24>(v5954)
  t375 = extract<23:16>(v5954)
  t376 = extract<15:8>(v5954)
  t377 = (((v6236 == 0) ? 0x1 : 0x0) | 0x1)
  t378 = zext<?>(v6554)
  t379 = extract<63:56>(v6815)
  t380 = extract<55:48>(v6815)
  t381 = extract<47:40>(v6815)
  t382 = extract<39:32>(v6815)
  t383 = extract<31:24>(v6815)
  t384 = extract<23:16>(v6815)
  t385 = extract<15:8>(v6815)
  t386 = extract<63:56>(v6606)
  t387 = extract<55:48>(v6606)
  t388 = extract<47:40>(v6606)
  t389 = extract<39:32>(v6606)
  t390 = extract<31:24>(v6606)
  t391 = extract<23:16>(v6606)
  t392 = extract<15:8>(v6606)
  t393 = extract<63:56>(v7581)
  t394 = extract<55:48>(v7581)
  t395 = extract<47:40>(v7581)
  t396 = extract<39:32>(v7581)
  t397 = extract<31:24>(v7581)
  t398 = extract<23:16>(v7581)
  t399 = extract<15:8>(v7581)
  t400 = extract<63:56>(v7905)
  t401 = extract<55:48>(v7905)
  t402 = extract<47:40>(v7905)
  t403 = extract<39:32>(v7905)
  t404 = extract<31:24>(v7905)
  t405 = extract<23:16>(v7905)
  t406 = extract<15:8>(v7905)
  t407 = extract<63:56>(v8104)
  t408 = extract<55:48>(v8104)
  t409 = extract<47:40>(v8104)
  t410 = extract<39:32>(v8104)
  t411 = extract<31:24>(v8104)
  t412 = extract<23:16>(v8104)
  t413 = extract<15:8>(v8104)
  t414 = extract<63:56>(v8108)
  t415 = extract<55:48>(v8108)
  t416 = extract<47:40>(v8108)
  t417 = extract<39:32>(v8108)
  t418 = extract<31:24>(v8108)
  t419 = extract<23:16>(v8108)
  t420 = extract<15:8>(v8108)
  t421 = extract<63:56>(v8082)
  t422 = extract<55:48>(v8082)
  t423 = extract<47:40>(v8082)
  t424 = extract<39:32>(v8082)
  t425 = extract<31:24>(v8082)
  t426 = extract<23:16>(v8082)
  t427 = extract<15:8>(v8082)
  t428 = extract<63:56>(v8116)
  t429 = extract<55:48>(v8116)
  t430 = extract<47:40>(v8116)
  t431 = extract<39:32>(v8116)
  t432 = extract<31:24>(v8116)
  t433 = extract<23:16>(v8116)
  t434 = extract<15:8>(v8116)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801d3da7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805ef327: mov rbp, rsp
    rbp = v2770;

    // 0x1805ef331: mov r10, qword ptr [r12 + 8]
    r10 = v2059;

    // 0x1805ef336: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1805ef36f: mov rdi, rsi
    rdi = v2836;

    // 0x1805ef372: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1805ef381: add rax, rcx
    rax = t1;

    // 0x1805ef388: sub rcx, rax
    rcx = t2;

    // 0x1805ef395: add rsi, rcx
    rsi = t3;

    // 0x1805ef39c: mov r15, rdi
    r15 = v2838;

    // 0x1805ef3a3: add rsi, rax
    rsi = v2853;

    // 0x1805ef3bb: mov r9, r10
    r9 = v2792;

    // 0x1805ef3be: xor r9, r8
    r9 = t4;

    // 0x1805ef3c1: imul r9, r8
    r9 = t5;

    // 0x1805ef3c5: mov rax, r9
    rax = v2934;

    // 0x1805ef3c8: shr rax, 0x3c
    rax = t6;

    // 0x1805ef3cc: mov rdx, r9
    rdx = v2934;

    // 0x1805ef3d2: shr rdx, cl
    rdx = t7;

    // 0x1805ef3d5: mov ecx, eax
    rcx = t8;

    // 0x1805ef3d7: shr rdx, cl
    rdx = t9;

    // 0x1805ef3da: xor rdx, r9
    rdx = t10;

    // 0x1805ef3dd: imul rdx, r8
    rdx = t11;

    // 0x1805ef3e1: mov rdi, rdx
    rdi = v2975;

    // 0x1805ef3ee: mov r9, r10
    r9 = v2792;

    // 0x1805ef3f1: mov rdx, r10
    rdx = v2792;

    // 0x1805ef3f4: xor r9, r8
    r9 = t12;

    // 0x1805ef3f7: imul r9, r8
    r9 = t13;

    // 0x1805ef3fb: mov rax, r9
    rax = v2994;

    // 0x1805ef3fe: shr rax, 0x3c
    rax = t14;

    // 0x1805ef402: mov r10, r9
    r10 = v2994;

    // 0x1805ef408: shr r10, cl
    r10 = t15;

    // 0x1805ef40b: mov ecx, eax
    rcx = t16;

    // 0x1805ef40d: shr r10, cl
    r10 = t17;

    // 0x1805ef410: xor r10, r9
    r10 = t18;

    // 0x1805ef413: imul r10, r8
    r10 = t19;

    // 0x1805ef417: xor r10, rdi
    r10 = t20;

    // 0x1805ef424: xor rax, r10
    rax = t21;

    // 0x1805ef427: mov r11, rax
    r11 = v3048;

    // 0x1805ef43b: mov r9, rdx
    r9 = v2985;

    // 0x1805ef442: xor r9, r8
    r9 = t22;

    // 0x1805ef445: imul r9, r8
    r9 = t23;

    // 0x1805ef449: mov rax, r9
    rax = v3090;

    // 0x1805ef44c: shr rax, 0x3c
    rax = t24;

    // 0x1805ef450: mov r10, r9
    r10 = v3090;

    // 0x1805ef456: shr r10, cl
    r10 = t25;

    // 0x1805ef459: mov ecx, eax
    rcx = t26;

    // 0x1805ef45b: shr r10, cl
    r10 = t27;

    // 0x1805ef45e: xor r10, r9
    r10 = t28;

    // 0x1805ef461: imul r10, r8
    r10 = t29;

    // 0x1805ef465: xor r10, rdi
    r10 = t30;

    // 0x1805ef476: xor rax, r10
    rax = t31;

    // 0x1805ef482: or rax, r11
    rax = t32;

    // 0x1805ef485: sete bl
    rbx = t33;

    // 0x1805ef492: mov r9, rdx
    r9 = v2985;

    // 0x1805ef495: xor r9, r8
    r9 = t34;

    // 0x1805ef498: imul r9, r8
    r9 = t35;

    // 0x1805ef49c: mov rax, r9
    rax = v3200;

    // 0x1805ef49f: shr rax, 0x3c
    rax = t36;

    // 0x1805ef4a3: mov r10, r9
    r10 = v3200;

    // 0x1805ef4a9: shr r10, cl
    r10 = t37;

    // 0x1805ef4ac: mov ecx, eax
    rcx = t38;

    // 0x1805ef4ae: shr r10, cl
    r10 = t39;

    // 0x1805ef4b1: xor r10, r9
    r10 = t40;

    // 0x1805ef4b4: imul r10, r8
    r10 = t41;

    // 0x1805ef4b8: xor r10, rdi
    r10 = t42;

    // 0x1805ef4c5: xor rax, r10
    rax = t43;

    // 0x1805ef4d4: sete cl
    rcx = t44;

    // 0x1805ef4d7: and ecx, ebx
    rcx = t45;

    // 0x1805ef4ea: imul rax, rcx
    rax = t46;

    // 0x1805ef4ee: add rax, qword ptr [r12 + 0x50]
    rax = t47;

    // 0x1805ef4fa: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1805ef505: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1805ef50e: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1805ef51d: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1805ef52c: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1805ef53b: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1805ef56a: mov rcx, rdi
    rcx = v3422;

    // 0x1805ef587: add rax, rsi
    rax = v3456;

    // 0x1805ef5a3: mov rsi, r8
    rsi = v3359;

    // 0x1805ef5d0: mov rbx, r11
    rbx = v3400;

    // 0x1805ef5d3: xor rbx, r10
    rbx = v3526;

    // 0x1805ef5da: mov rax, rbx
    rax = v3537;

    // 0x1805ef5e1: mov r14, rbx
    r14 = v3537;

    // 0x1805ef600: mov rbx, r11
    rbx = v3400;

    // 0x1805ef603: xor rbx, r10
    rbx = v3581;

    // 0x1805ef60a: mov rax, rbx
    rax = v3592;

    // 0x1805ef611: mov r15, rbx
    r15 = v3592;

    // 0x1805ef647: mov rbx, r11
    rbx = v3400;

    // 0x1805ef64a: xor rbx, r10
    rbx = v3663;

    // 0x1805ef651: mov rax, rbx
    rax = v3674;

    // 0x1805ef658: mov r15, rbx
    r15 = v3674;

    // 0x1805ef686: or rax, rdx
    rax = v3645;

    // 0x1805ef696: mov r15, r11
    r15 = v3400;

    // 0x1805ef699: xor r15, r10
    r15 = v3761;

    // 0x1805ef6a0: mov rax, r15
    rax = v3772;

    // 0x1805ef6ab: mov r12, r15
    r12 = v3772;

    // 0x1805ef6e1: imul r8, rax
    r8 = v3518;

    // 0x1805ef6e5: mov rbx, rax
    rbx = v3858;

    // 0x1805ef6ec: mov rax, rdi
    rax = v3422;

    // 0x1805ef6ef: mov r15, r9
    r15 = v3487;

    // 0x1805ef6f5: mov rcx, rax
    rcx = v3886;

    // 0x1805ef6fe: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2838;

    // 0x1805ef706: mov r9, qword ptr [rbp - 0x18]
    r9 = v2985;

    // 0x1805ef718: mov r10, qword ptr [rbp - 0x38]
    r10 = v2794;

    // 0x1805ef72f: imul rsi, rbx
    rsi = v3952;

    // 0x1805ef73d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3372;

    // 0x1805ef777: mov r8, r12
    r8 = v4033;

    // 0x1805ef77a: xor r8, rax
    r8 = v4035;

    // 0x1805ef781: mov rsi, r8
    rsi = v4046;

    // 0x1805ef793: mov r10, r8
    r10 = v4046;

    // 0x1805ef7a7: mov rbx, r10
    rbx = v4103;

    // 0x1805ef7b4: mov r8, r12
    r8 = v4033;

    // 0x1805ef7b7: xor r8, rax
    r8 = v4109;

    // 0x1805ef7be: mov rsi, r8
    rsi = v4120;

    // 0x1805ef7c5: mov r10, r8
    r10 = v4120;

    // 0x1805ef7dc: mov rdx, rbx
    rdx = v4107;

    // 0x1805ef7f6: mov r10, r12
    r10 = v4033;

    // 0x1805ef7f9: xor r10, r8
    r10 = v4182;

    // 0x1805ef800: mov rsi, r10
    rsi = v4193;

    // 0x1805ef807: mov rbx, r10
    rbx = v4193;

    // 0x1805ef840: imul r9, qword ptr [rbp - 0x20]
    r9 = t48;

    // 0x1805ef849: sub r9, r15
    r9 = t49;

    // 0x1805ef865: mov r8, r12
    r8 = v4033;

    // 0x1805ef868: xor r8, rax
    r8 = v4319;

    // 0x1805ef86f: mov rsi, r8
    rsi = v4330;

    // 0x1805ef876: mov r10, r8
    r10 = v4330;

    // 0x1805ef8a4: mov rdx, rax
    rdx = v4395;

    // 0x1805ef8b5: mov r10, qword ptr [rbp - 0x18]
    r10 = v2985;

    // 0x1805ef8b9: xor r10, rax
    r10 = t50;

    // 0x1805ef8bc: imul r10, rax
    r10 = t51;

    // 0x1805ef8c0: mov rsi, r10
    rsi = v4426;

    // 0x1805ef8c3: shr rsi, 0x3c
    rsi = t52;

    // 0x1805ef8c7: mov r8, r10
    r8 = v4426;

    // 0x1805ef8cd: shr r8, cl
    r8 = t53;

    // 0x1805ef8d0: mov ecx, esi
    rcx = t54;

    // 0x1805ef8d2: shr r8, cl
    r8 = t55;

    // 0x1805ef8d9: add r9, r15
    r9 = v4295;

    // 0x1805ef8e0: xor r8, r10
    r8 = t56;

    // 0x1805ef8e3: imul r8, rax
    r8 = t57;

    // 0x1805ef8e7: xor r8, qword ptr [rbp - 0x28]
    r8 = t58;

    // 0x1805ef8f5: xor r11, rax
    r11 = v4501;

    // 0x1805ef8fc: mov rsi, r11
    rsi = v4510;

    // 0x1805ef903: mov rdi, r11
    rdi = v4510;

    // 0x1805ef91b: add rsi, r8
    rsi = t59;

    // 0x1805ef928: imul rsi, qword ptr [rbp - 0x98]
    rsi = t60;

    // 0x1805ef930: sub rdi, rsi
    rdi = t61;

    // 0x1805ef93d: add r15, rdi
    r15 = t62;

    // 0x1805ef940: imul r15, qword ptr [rbp - 0x68]
    r15 = v4585;

    // 0x1805ef94f: mov r13, r12
    r13 = v4033;

    // 0x1805ef952: mov rax, r12
    rax = v4033;

    // 0x1805ef955: xor rax, r8
    rax = v4597;

    // 0x1805ef95c: mov rdx, rax
    rdx = v4610;

    // 0x1805ef963: mov rdi, rax
    rdi = v4610;

    // 0x1805ef975: add r15, rsi
    r15 = t63;

    // 0x1805ef982: mov r10, r12
    r10 = v4033;

    // 0x1805ef985: xor r10, r9
    r10 = v4653;

    // 0x1805ef98c: mov rdx, r10
    rdx = v4664;

    // 0x1805ef993: mov rsi, r10
    rsi = v4664;

    // 0x1805ef9bc: mov r8, r12
    r8 = v4033;

    // 0x1805ef9bf: xor r8, rax
    r8 = v4726;

    // 0x1805ef9c6: mov rdx, r8
    rdx = v4737;

    // 0x1805ef9cd: mov r9, r8
    r9 = v4737;

    // 0x1805ef9ff: mov r12, qword ptr [rbp - 0x48]
    r12 = v2838;

    // 0x1805efa03: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4464;

    // 0x1805efa1f: sub rdi, r15
    rdi = t64;

    // 0x1805efa2d: mov r11, rdi
    r11 = v4857;

    // 0x1805efa40: mov r8, r13
    r8 = v4599;

    // 0x1805efa43: xor r8, rdi
    r8 = v4872;

    // 0x1805efa4a: mov rdx, r8
    rdx = v4883;

    // 0x1805efa51: mov r9, r8
    r9 = v4883;

    // 0x1805efa5c: shr r9, cl
    r9 = v4900;

    // 0x1805efa69: mov rbx, r12
    rbx = v4806;

    // 0x1805efa89: mov r10, rcx
    r10 = v4959;

    // 0x1805efa9d: mov rdi, r13
    rdi = v4599;

    // 0x1805efaa0: xor rdi, rax
    rdi = v4979;

    // 0x1805efaa7: mov rdx, rdi
    rdx = v4990;

    // 0x1805efaae: mov r8, rdi
    r8 = v4990;

    // 0x1805efad0: mov rax, r8
    rax = v5036;

    // 0x1805efad3: sub rax, r15
    rax = t65;

    // 0x1805efad6: sub rax, r11
    rax = v5056;

    // 0x1805efad9: mov r14, r11
    r14 = v4861;

    // 0x1805efaed: add rcx, rax
    rcx = t66;

    // 0x1805efaf0: mov r11, rcx
    r11 = v5087;

    // 0x1805efafd: mov rdi, r13
    rdi = v4599;

    // 0x1805efb00: xor rdi, rax
    rdi = v5097;

    // 0x1805efb07: mov rdx, rdi
    rdx = v5108;

    // 0x1805efb0e: mov rsi, rdi
    rsi = v5108;

    // 0x1805efb2d: mov rdi, r13
    rdi = v4599;

    // 0x1805efb30: xor rdi, rax
    rdi = v5152;

    // 0x1805efb37: mov rdx, rdi
    rdx = v5163;

    // 0x1805efb3e: mov r8, rdi
    r8 = v5163;

    // 0x1805efb6d: mov r8, r13
    r8 = v4599;

    // 0x1805efb70: xor r8, rdi
    r8 = v5223;

    // 0x1805efb77: mov rdx, r8
    rdx = v5234;

    // 0x1805efb7e: mov r9, r8
    r9 = v5234;

    // 0x1805efbbe: mov r8, r13
    r8 = v4599;

    // 0x1805efbc5: xor r8, rdi
    r8 = v5318;

    // 0x1805efbcc: mov rdx, r8
    rdx = v5340;

    // 0x1805efbd3: mov r9, r8
    r9 = v5340;

    // 0x1805efc07: mov r9, rcx
    r9 = v5414;

    // 0x1805efc18: mov rdi, r13
    rdi = v4599;

    // 0x1805efc1b: xor rdi, rax
    rdi = v5434;

    // 0x1805efc22: mov rdx, rdi
    rdx = v5445;

    // 0x1805efc29: mov r8, rdi
    r8 = v5445;

    // 0x1805efc48: mov rax, r8
    rax = v5489;

    // 0x1805efc4b: sub rax, r15
    rax = t67;

    // 0x1805efc4e: sub rax, r14
    rax = v5509;

    // 0x1805efc51: sub rax, r11
    rax = v5517;

    // 0x1805efc5e: add rbx, rax
    rbx = t68;

    // 0x1805efc6f: imul r8, qword ptr [rbp - 0x88]
    r8 = t69;

    // 0x1805efc81: mov rdi, r8
    rdi = v5547;

    // 0x1805efc84: xor rdi, rsi
    rdi = t70;

    // 0x1805efc87: imul rdi, rsi
    rdi = t71;

    // 0x1805efc8b: mov rdx, rdi
    rdx = v5562;

    // 0x1805efc8e: shr rdx, 0x3c
    rdx = t72;

    // 0x1805efc92: mov rax, rdi
    rax = v5562;

    // 0x1805efc98: shr rax, cl
    rax = t73;

    // 0x1805efc9b: mov ecx, edx
    rcx = t74;

    // 0x1805efc9d: shr rax, cl
    rax = t75;

    // 0x1805efca0: xor rax, rdi
    rax = t76;

    // 0x1805efca3: imul rax, rsi
    rax = t77;

    // 0x1805efcb1: mov rdi, r8
    rdi = v5547;

    // 0x1805efcb4: xor rdi, rsi
    rdi = t78;

    // 0x1805efcb7: imul rdi, rsi
    rdi = t79;

    // 0x1805efcbb: mov rdx, rdi
    rdx = v5618;

    // 0x1805efcbe: shr rdx, 0x3c
    rdx = t80;

    // 0x1805efcc2: mov r13, rdi
    r13 = v5618;

    // 0x1805efcc8: shr r13, cl
    r13 = t81;

    // 0x1805efccb: mov ecx, edx
    rcx = t82;

    // 0x1805efccd: shr r13, cl
    r13 = t83;

    // 0x1805efcd0: xor r13, rdi
    r13 = t84;

    // 0x1805efcd3: imul r13, rsi
    r13 = t85;

    // 0x1805efcd7: xor rax, r13
    rax = t86;

    // 0x1805efce4: xor rcx, rax
    rcx = t87;

    // 0x1805efce7: mov rsi, rcx
    rsi = v5672;

    // 0x1805efcfb: mov rdi, r8
    rdi = v5547;

    // 0x1805efcfe: xor rdi, rax
    rdi = t88;

    // 0x1805efd01: imul rdi, rax
    rdi = t89;

    // 0x1805efd05: mov rdx, rdi
    rdx = v5703;

    // 0x1805efd08: shr rdx, 0x3c
    rdx = t90;

    // 0x1805efd0c: mov r10, rdi
    r10 = v5703;

    // 0x1805efd12: shr r10, cl
    r10 = t91;

    // 0x1805efd15: mov ecx, edx
    rcx = t92;

    // 0x1805efd17: shr r10, cl
    r10 = t93;

    // 0x1805efd1a: xor r10, rdi
    r10 = t94;

    // 0x1805efd1d: imul r10, rax
    r10 = t95;

    // 0x1805efd21: xor r10, r13
    r10 = t96;

    // 0x1805efd2e: xor rcx, r10
    rcx = t97;

    // 0x1805efd3c: mov rax, rsi
    rax = v5679;

    // 0x1805efd3f: or rax, rcx
    rax = t98;

    // 0x1805efd42: sete dil
    rdi = t99;

    // 0x1805efd50: mov rdx, r8
    rdx = v5547;

    // 0x1805efd53: xor rdx, rax
    rdx = t100;

    // 0x1805efd56: imul rdx, rax
    rdx = t101;

    // 0x1805efd5a: mov rsi, rdx
    rsi = v5801;

    // 0x1805efd5d: shr rsi, 0x3c
    rsi = t102;

    // 0x1805efd61: mov r10, rdx
    r10 = v5801;

    // 0x1805efd67: shr r10, cl
    r10 = t103;

    // 0x1805efd6a: mov ecx, esi
    rcx = t104;

    // 0x1805efd6c: shr r10, cl
    r10 = t105;

    // 0x1805efd6f: xor r10, rdx
    r10 = t106;

    // 0x1805efd72: imul r10, rax
    r10 = t107;

    // 0x1805efd76: mov r11, qword ptr [rbp - 0x48]
    r11 = v2838;

    // 0x1805efd7a: and dil, r11b
    rdi = t108;

    // 0x1805efd7d: xor r10, r13
    r10 = t109;

    // 0x1805efd8d: xor rax, r10
    rax = t110;

    // 0x1805efd90: sete r9b
    r9 = t111;

    // 0x1805efd9e: xor r8, rsi
    r8 = t112;

    // 0x1805efda1: imul r8, rsi
    r8 = t113;

    // 0x1805efda5: mov rdx, r8
    rdx = v5889;

    // 0x1805efda8: shr rdx, 0x3c
    rdx = t114;

    // 0x1805efdac: mov r14, r8
    r14 = v5889;

    // 0x1805efdb2: shr r14, cl
    r14 = t115;

    // 0x1805efdb5: mov ecx, edx
    rcx = t116;

    // 0x1805efdb7: shr r14, cl
    r14 = t117;

    // 0x1805efdc8: xor r14, r8
    r14 = t118;

    // 0x1805efdcb: imul r14, rsi
    r14 = t119;

    // 0x1805efdcf: xor r14, r13
    r14 = t120;

    // 0x1805efdd9: mov rcx, r14
    rcx = v5954;

    // 0x1805efddc: sub rcx, r15
    rcx = t121;

    // 0x1805efddf: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4861;

    // 0x1805efde6: sub rcx, r8
    rcx = v5974;

    // 0x1805efde9: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5294;

    // 0x1805efdf0: sub rcx, rsi
    rcx = v5984;

    // 0x1805efdf3: sub rcx, rbx
    rcx = v5994;

    // 0x1805efe00: add r14, rcx
    r14 = t122;

    // 0x1805efe03: mov r13, qword ptr [rbp - 0x30]
    r13 = v4395;

    // 0x1805efe14: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4599;

    // 0x1805efe18: xor rdi, r11
    rdi = v6029;

    // 0x1805efe1f: mov rdx, rdi
    rdx = v6040;

    // 0x1805efe26: mov r10, rdi
    r10 = v6040;

    // 0x1805efe46: sub r10, r15
    r10 = t123;

    // 0x1805efe49: sub r10, r8
    r10 = v6095;

    // 0x1805efe4c: sub r10, rsi
    r10 = v6103;

    // 0x1805efe4f: sub r10, rbx
    r10 = v6111;

    // 0x1805efe52: sub r10, r14
    r10 = v6119;

    // 0x1805efe5f: add rcx, r10
    rcx = t124;

    // 0x1805efe62: add r15, qword ptr [rbp - 0xa0]
    r15 = t125;

    // 0x1805efe69: add r15, r8
    r15 = v6145;

    // 0x1805efe6c: add r15, rsi
    r15 = v6153;

    // 0x1805efe6f: add r15, rbx
    r15 = v6161;

    // 0x1805efe72: add r15, r14
    r15 = v6169;

    // 0x1805efe79: mov r14, r13
    r14 = v6022;

    // 0x1805efe80: add r15, rcx
    r15 = v6177;

    // 0x1805efe8d: imul rsi, qword ptr [rbp - 0x20]
    rsi = t126;

    // 0x1805efe92: add rsi, qword ptr [rbp - 0x18]
    rsi = t127;

    // 0x1805efe96: or rax, qword ptr [rbp - 0xa8]
    rax = t128;

    // 0x1805efe9d: or rax, qword ptr [rbp - 0xb0]
    rax = t129;

    // 0x1805efea8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4810;

    // 0x1805efeb0: setne r11b
    r11 = t130;

    // 0x1805efebe: mov r8, rdi
    r8 = v6242;

    // 0x1805efec1: xor r8, rax
    r8 = v6246;

    // 0x1805efec8: mov rdx, r8
    rdx = v6257;

    // 0x1805efecf: mov r9, r8
    r9 = v6257;

    // 0x1805efeea: mov rbx, rdi
    rbx = v6242;

    // 0x1805efeed: xor rbx, r10
    rbx = v6297;

    // 0x1805efef4: mov rdx, rbx
    rdx = v6308;

    // 0x1805efefb: mov r8, rbx
    r8 = v6308;

    // 0x1805eff24: mov r10, rdi
    r10 = v6242;

    // 0x1805eff27: xor r10, rax
    r10 = v6365;

    // 0x1805eff2e: mov rdx, r10
    rdx = v6376;

    // 0x1805eff35: mov rbx, r10
    rbx = v6376;

    // 0x1805eff67: or r11b, byte ptr [rbp - 2]
    r11 = t131;

    // 0x1805eff7d: xor rdi, r9
    rdi = v6468;

    // 0x1805eff84: mov rdx, rdi
    rdx = v6477;

    // 0x1805eff8b: mov r10, rdi
    r10 = v6477;

    // 0x1805effb7: movzx eax, r11b
    rax = t132;

    // 0x1805effbb: or rax, rdx
    rax = v6556;

    // 0x1805effbe: imul rax, rsi
    rax = t133;

    // 0x1805effca: mov rcx, rsi
    rcx = v6569;

    // 0x1805effcd: sub rcx, rax
    rcx = t134;

    // 0x1805effd0: add rax, qword ptr [rbp - 0x78]
    rax = t135;

    // 0x1805effd8: add rcx, rax
    rcx = v6594;

    // 0x1805effdb: mov rax, qword ptr [rbp - 0x38]
    rax = v2794;

    // 0x1805effeb: mov r8, qword ptr [rbp - 0x80]
    r8 = v3474;

    // 0x1805f0006: add rax, r8
    rax = v6640;

    // 0x1805f0009: mov rdi, rax
    rdi = v6642;

    // 0x1805f000c: sub rax, rdx
    rax = v6642;

    // 0x1805f0019: mov rdx, r8
    rdx = v6620;

    // 0x1805f0022: mov rsi, r8
    rsi = v6620;

    // 0x1805f0050: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3836;

    // 0x1805f0057: or rdx, qword ptr [rbp - 0x108]
    rdx = v3645;

    // 0x1805f005e: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3333;

    // 0x1805f0062: sub rdi, rsi
    rdi = t136;

    // 0x1805f0067: or rdx, qword ptr [rbp - 0x110]
    rdx = v3727;

    // 0x1805f0071: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3254;

    // 0x1805f0078: or rdx, qword ptr [rbp - 0x120]
    rdx = t137;

    // 0x1805f007f: or rdx, qword ptr [rbp - 0x128]
    rdx = t138;

    // 0x1805f0090: lea r8, [rdx + r15 + 0x207d2]
    r8 = t139;

    // 0x1805f009c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2673;

    // 0x1805f00ad: setne r14b
    r14 = t140;

    // 0x1805f00b8: or r14, qword ptr [rbp - 0x28]
    r14 = v4844;

    // 0x1805f00c0: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4006;

    // 0x1805f00c7: mov r12, r10
    r12 = v6885;

    // 0x1805f00ee: mov r8, qword ptr [rbp - 0x58]
    r8 = v4599;

    // 0x1805f00f2: mov rax, r8
    rax = v6932;

    // 0x1805f00f5: xor rax, r11
    rax = v6930;

    // 0x1805f00fc: mov rdi, rax
    rdi = v6943;

    // 0x1805f0103: mov rdx, rax
    rdx = v6943;

    // 0x1805f0111: or r15, rbx
    r15 = v6898;

    // 0x1805f011e: xor r8, rbx
    r8 = v6983;

    // 0x1805f0125: mov r9, r8
    r9 = v6992;

    // 0x1805f012c: mov rdi, r8
    rdi = v6992;

    // 0x1805f0166: mov r8, rbx
    r8 = v7065;

    // 0x1805f0176: add r10, rbx
    r10 = v7065;

    // 0x1805f0186: mov rdi, r15
    rdi = v6976;

    // 0x1805f018d: lea rcx, [r14 + rsi]
    rcx = v6755;

    // 0x1805f0194: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4959;

    // 0x1805f019f: add rcx, rdi
    rcx = v7107;

    // 0x1805f01b3: add rdi, r14
    rdi = v6881;

    // 0x1805f01ba: sub rdx, rdi
    rdx = v7176;

    // 0x1805f01c0: mov rax, qword ptr [rbp - 0x78]
    rax = v4270;

    // 0x1805f01c4: sub rax, rsi
    rax = t141;

    // 0x1805f01c7: sub rax, rdi
    rax = v7198;

    // 0x1805f01cf: add rcx, rdx
    rcx = v7123;

    // 0x1805f01d2: sub rax, rdx
    rax = v7206;

    // 0x1805f01d5: mov rdx, rax
    rdx = v7226;

    // 0x1805f01d8: add rax, qword ptr [rbp - 0x10]
    rax = v7226;

    // 0x1805f01dc: mov r11, qword ptr [rbp - 0xc8]
    r11 = v5925;

    // 0x1805f01e7: add rcx, rdx
    rcx = v7218;

    // 0x1805f01ea: sub rax, rdx
    rax = v7236;

    // 0x1805f01f2: add rax, rcx
    rax = v7250;

    // 0x1805f01f5: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2673;

    // 0x1805f020b: mov r9, qword ptr [rbp - 0x88]
    r9 = v3346;

    // 0x1805f0212: sub rdx, r9
    rdx = t142;

    // 0x1805f021f: add rcx, rdx
    rcx = t143;

    // 0x1805f022c: mov r12, qword ptr [rbp - 0x98]
    r12 = v3277;

    // 0x1805f0233: imul rdx, r12
    rdx = t144;

    // 0x1805f0237: or r12, qword ptr [rbp - 0x68]
    r12 = t145;

    // 0x1805f023b: imul r12, rcx
    r12 = t146;

    // 0x1805f023f: lea r14, [r12 + r9]
    r14 = t147;

    // 0x1805f024d: imul r9, rax
    r9 = t148;

    // 0x1805f026d: mov rax, qword ptr [rbp - 0x28]
    rax = v4844;

    // 0x1805f027f: add rsi, r10
    rsi = v7365;

    // 0x1805f0289: mov rcx, r13
    rcx = v7117;

    // 0x1805f0290: or rcx, rax
    rcx = v7359;

    // 0x1805f0293: mov r8, qword ptr [rbp - 0x40]
    r8 = v3385;

    // 0x1805f0297: sub r15, r8
    r15 = v7349;

    // 0x1805f02b0: sub r8, r15
    r8 = v7414;

    // 0x1805f02b3: mov rax, qword ptr [rbp - 0x30]
    rax = v6022;

    // 0x1805f02b7: mov rdi, rax
    rdi = v7426;

    // 0x1805f02ba: or rdi, r11
    rdi = v7244;

    // 0x1805f02bd: sub rbx, r13
    rbx = v7353;

    // 0x1805f02c0: mov r15, qword ptr [rbp - 0x50]
    r15 = v5414;

    // 0x1805f02c8: sub r8, rbx
    r8 = v7418;

    // 0x1805f02d3: or rdi, r15
    rdi = v7445;

    // 0x1805f02d6: or rdi, rcx
    rdi = v7389;

    // 0x1805f02d9: or rcx, r15
    rcx = v7445;

    // 0x1805f02e6: mov r15, qword ptr [rbp - 0x58]
    r15 = v4599;

    // 0x1805f02ee: sub r8, r14
    r8 = t149;

    // 0x1805f02f5: add r12, r8
    r12 = v7335;

    // 0x1805f02f8: sub r9, r12
    r9 = t150;

    // 0x1805f02fb: mov r12, r11
    r12 = v7244;

    // 0x1805f0302: sub r15, r14
    r15 = t149;

    // 0x1805f0305: sub r15, r9
    r15 = v7537;

    // 0x1805f0308: sub r15, r8
    r15 = v7545;

    // 0x1805f030b: add r8, r14
    r8 = v7339;

    // 0x1805f030e: add r8, r9
    r8 = v7561;

    // 0x1805f0315: add r8, r15
    r8 = v7569;

    // 0x1805f0318: mov r11, qword ptr [rbp - 0x60]
    r11 = v2673;

    // 0x1805f0331: mov r9, qword ptr [rbp - 0x90]
    r9 = v3372;

    // 0x1805f0338: mov r15, qword ptr [rbp - 0x130]
    r15 = v3359;

    // 0x1805f033f: sub r9, r15
    r9 = t151;

    // 0x1805f0342: sub r9, r8
    r9 = t152;

    // 0x1805f0345: mov r14, r9
    r14 = v7623;

    // 0x1805f0352: add r9, r14
    r9 = t153;

    // 0x1805f0355: mov rax, qword ptr [rbp - 0x18]
    rax = v6856;

    // 0x1805f0359: or rax, rdi
    rax = v7481;

    // 0x1805f0370: add r9, rax
    r9 = v7666;

    // 0x1805f037a: mov r8, qword ptr [rbp - 0x140]
    r8 = v2840;

    // 0x1805f0381: mov rax, qword ptr [rbp - 0x80]
    rax = v3474;

    // 0x1805f0385: sub r8, rax
    r8 = v7693;

    // 0x1805f038c: add r8, rax
    r8 = v7695;

    // 0x1805f0396: add r13, rbx
    r13 = v7447;

    // 0x1805f0399: mov rax, qword ptr [rbp - 0x40]
    rax = v7459;

    // 0x1805f039d: add rax, r13
    rax = v7728;

    // 0x1805f03c7: sub r10, rsi
    r10 = v7361;

    // 0x1805f03ca: add rdi, r10
    rdi = v7765;

    // 0x1805f03d2: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3320;

    // 0x1805f03d9: sub r10, rdi
    r10 = v7773;

    // 0x1805f03ec: add rax, r9
    rax = v7793;

    // 0x1805f03ef: add rax, rsi
    rax = v7821;

    // 0x1805f03f2: add rax, rdi
    rax = v7829;

    // 0x1805f0402: mov rdi, r12
    rdi = v7531;

    // 0x1805f0409: add rsi, r8
    rsi = v7847;

    // 0x1805f040c: mov r12, r11
    r12 = v7589;

    // 0x1805f0434: add rax, qword ptr [rbp - 0xe0]
    rax = t154;

    // 0x1805f044c: add rax, rdx
    rax = t155;

    // 0x1805f044f: imul rax, qword ptr [rbp - 0x68]
    rax = v7926;

    // 0x1805f0454: sub rdx, rax
    rdx = t156;

    // 0x1805f0461: add rsi, rdx
    rsi = t157;

    // 0x1805f0468: sub rdx, rsi
    rdx = v7938;

    // 0x1805f046b: mov r8, rsi
    r8 = v7956;

    // 0x1805f0478: add rcx, rdx
    rcx = t158;

    // 0x1805f047f: sub rdx, rcx
    rdx = v7960;

    // 0x1805f048c: add rsi, rdx
    rsi = t159;

    // 0x1805f0494: add rax, qword ptr [rbp - 0x138]
    rax = t160;

    // 0x1805f049b: add rax, r8
    rax = v8006;

    // 0x1805f049e: add rax, rcx
    rax = v8014;

    // 0x1805f04a1: add rax, rsi
    rax = v8022;

    // 0x1805f04ae: add rcx, rax
    rcx = t161;

    // 0x1805f04b1: add rcx, qword ptr [rbp - 0x20]
    rcx = t162;

    // 0x1805f04bc: pop rbp
    rbp = v2057;

    // 0x18039f34c: mov rsp, r12
    rsp = v7869;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6606;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7270;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7581;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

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
    rsi = v7674;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7709;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7738;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8098;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8096;

    // 0x180185aad: mov rdx, rcx
    rdx = v8096;

    // 0x180185ab4: mov r15, rdx
    r15 = v8248;

    // 0x180185abb: mov rcx, rdx
    rcx = v8248;

    // 0x180185acc: xor r15, rbx
    r15 = 0xc900a072f669ebf0;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b5a: xor r8, rax
    r8 = 0x9f08f70b9d856639;

    // 0x180185b67: imul rax, r15
    rax = 0xc95caafe40ff0a90;

    // 0x180185b72: sub r9, rax
    r9 = 0xfebfde31737eb84a;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t163;
    *(uint8_t*)0x7fff001fee4e = t164;
    *(uint8_t*)0x7fff001fee4d = t165;
    *(uint8_t*)0x7fff001fee4c = t166;
    *(uint8_t*)0x7fff001fee4b = t167;
    *(uint8_t*)0x7fff001fee4a = t168;
    *(uint8_t*)0x7fff001fee49 = t169;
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
    *(uint8_t*)0x7fff001fee7f = t170;
    *(uint8_t*)0x7fff001fee7e = t171;
    *(uint8_t*)0x7fff001fee7d = t172;
    *(uint8_t*)0x7fff001fee7c = t173;
    *(uint8_t*)0x7fff001fee7b = t174;
    *(uint8_t*)0x7fff001fee7a = t175;
    *(uint8_t*)0x7fff001fee79 = t176;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t177;
    *(uint8_t*)0x7fff001fee26 = t178;
    *(uint8_t*)0x7fff001fee25 = t179;
    *(uint8_t*)0x7fff001fee24 = t180;
    *(uint8_t*)0x7fff001fee23 = t181;
    *(uint8_t*)0x7fff001fee22 = t182;
    *(uint8_t*)0x7fff001fee21 = t183;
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
    *(uint8_t*)0x7fff001feebf = t184;
    *(uint8_t*)0x7fff001feebe = t185;
    *(uint8_t*)0x7fff001feebd = t186;
    *(uint8_t*)0x7fff001feebc = t187;
    *(uint8_t*)0x7fff001feebb = t188;
    *(uint8_t*)0x7fff001feeba = t189;
    *(uint8_t*)0x7fff001feeb9 = t190;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t191;
    *(uint8_t*)0x7fff001feec6 = t192;
    *(uint8_t*)0x7fff001feec5 = t193;
    *(uint8_t*)0x7fff001feec4 = t194;
    *(uint8_t*)0x7fff001feec3 = t195;
    *(uint8_t*)0x7fff001feec2 = t196;
    *(uint8_t*)0x7fff001feec1 = t197;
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
    *(uint8_t*)0x7fff001feee7 = t198;
    *(uint8_t*)0x7fff001feee6 = t199;
    *(uint8_t*)0x7fff001feee5 = t200;
    *(uint8_t*)0x7fff001feee4 = t201;
    *(uint8_t*)0x7fff001feee3 = t202;
    *(uint8_t*)0x7fff001feee2 = t203;
    *(uint8_t*)0x7fff001feee1 = t204;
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
    *(uint8_t*)0x7fff001feeff = t205;
    *(uint8_t*)0x7fff001feefe = t206;
    *(uint8_t*)0x7fff001feefd = t207;
    *(uint8_t*)0x7fff001feefc = t208;
    *(uint8_t*)0x7fff001feefb = t209;
    *(uint8_t*)0x7fff001feefa = t210;
    *(uint8_t*)0x7fff001feef9 = t211;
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
    *(uint8_t*)0x7fff001fef0f = t212;
    *(uint8_t*)0x7fff001fef0e = t213;
    *(uint8_t*)0x7fff001fef0d = t214;
    *(uint8_t*)0x7fff001fef0c = t215;
    *(uint8_t*)0x7fff001fef0b = t216;
    *(uint8_t*)0x7fff001fef0a = t217;
    *(uint8_t*)0x7fff001fef09 = t218;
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
    *(uint8_t*)0x7fff001fef37 = t219;
    *(uint8_t*)0x7fff001fef36 = t220;
    *(uint8_t*)0x7fff001fef35 = t221;
    *(uint8_t*)0x7fff001fef34 = t222;
    *(uint8_t*)0x7fff001fef33 = t223;
    *(uint8_t*)0x7fff001fef32 = t224;
    *(uint8_t*)0x7fff001fef31 = t225;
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
    *(uint8_t*)0x7fff001fef67 = t226;
    *(uint8_t*)0x7fff001fef66 = t227;
    *(uint8_t*)0x7fff001fef65 = t228;
    *(uint8_t*)0x7fff001fef64 = t229;
    *(uint8_t*)0x7fff001fef63 = t230;
    *(uint8_t*)0x7fff001fef62 = t231;
    *(uint8_t*)0x7fff001fef61 = t232;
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
    *(uint8_t*)0x7fff001fef7f = t233;
    *(uint8_t*)0x7fff001fef7e = t234;
    *(uint8_t*)0x7fff001fef7d = t235;
    *(uint8_t*)0x7fff001fef7c = t236;
    *(uint8_t*)0x7fff001fef7b = t237;
    *(uint8_t*)0x7fff001fef7a = t238;
    *(uint8_t*)0x7fff001fef79 = t239;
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
    *(uint8_t*)0x7fff001fefbf = t240;
    *(uint8_t*)0x7fff001fefbe = t241;
    *(uint8_t*)0x7fff001fefbd = t242;
    *(uint8_t*)0x7fff001fefbc = t243;
    *(uint8_t*)0x7fff001fefbb = t244;
    *(uint8_t*)0x7fff001fefba = t245;
    *(uint8_t*)0x7fff001fefb9 = t246;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c67ae: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801d3db8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801d3dc9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805ef326: push rbp
    *(uint8_t*)0x7fff001fee37 = t240;
    *(uint8_t*)0x7fff001fee36 = t241;
    *(uint8_t*)0x7fff001fee35 = t242;
    *(uint8_t*)0x7fff001fee34 = t243;
    *(uint8_t*)0x7fff001fee33 = t244;
    *(uint8_t*)0x7fff001fee32 = t245;
    *(uint8_t*)0x7fff001fee31 = t246;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805ef355: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf5f8e25b2c0cfd2f;

    // 0x1805ef358: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1805ef368: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf5f8e25b2c0cfd30;

    // 0x1805ef37a: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t247;
    *(uint8_t*)0x7fff001fecf6 = t248;
    *(uint8_t*)0x7fff001fecf5 = t249;
    *(uint8_t*)0x7fff001fecf4 = t250;
    *(uint8_t*)0x7fff001fecf3 = t251;
    *(uint8_t*)0x7fff001fecf2 = t252;
    *(uint8_t*)0x7fff001fecf1 = t253;
    *(uint64_t*)0x7fff001fecf0 = v2840;

    // 0x1805ef39f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2838;

    // 0x1805ef3d5: mov ecx, eax
    *(bytes<0>*)<sym> = t254;

    // 0x1805ef40b: mov ecx, eax
    *(bytes<0>*)<sym> = t255;

    // 0x1805ef42a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t256;
    *(uint8_t*)0x7fff001fed16 = t257;
    *(uint8_t*)0x7fff001fed15 = t258;
    *(uint8_t*)0x7fff001fed14 = t259;
    *(uint8_t*)0x7fff001fed13 = t260;
    *(uint8_t*)0x7fff001fed12 = t261;
    *(uint8_t*)0x7fff001fed11 = t262;
    *(uint64_t*)0x7fff001fed10 = v3048;

    // 0x1805ef43e: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t263;
    *(uint8_t*)0x7fff001fee1e = t264;
    *(uint8_t*)0x7fff001fee1d = t265;
    *(uint8_t*)0x7fff001fee1c = t266;
    *(uint8_t*)0x7fff001fee1b = t267;
    *(uint8_t*)0x7fff001fee1a = t268;
    *(uint8_t*)0x7fff001fee19 = t269;
    *(uint64_t*)0x7fff001fee18 = v2985;

    // 0x1805ef459: mov ecx, eax
    *(bytes<0>*)<sym> = t270;

    // 0x1805ef468: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t271;
    *(uint8_t*)0x7fff001fee0e = t272;
    *(uint8_t*)0x7fff001fee0d = t273;
    *(uint8_t*)0x7fff001fee0c = t274;
    *(uint8_t*)0x7fff001fee0b = t275;
    *(uint8_t*)0x7fff001fee0a = t276;
    *(uint8_t*)0x7fff001fee09 = t277;
    *(uint64_t*)0x7fff001fee08 = v2979;

    // 0x1805ef479: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t278;
    *(uint8_t*)0x7fff001fed0e = t279;
    *(uint8_t*)0x7fff001fed0d = t280;
    *(uint8_t*)0x7fff001fed0c = t281;
    *(uint8_t*)0x7fff001fed0b = t282;
    *(uint8_t*)0x7fff001fed0a = t283;
    *(uint8_t*)0x7fff001fed09 = t284;
    *(uint64_t*)0x7fff001fed08 = v3155;

    // 0x1805ef4ac: mov ecx, eax
    *(bytes<0>*)<sym> = t285;

    // 0x1805ef4c8: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t286;
    *(uint8_t*)0x7fff001fed1e = t287;
    *(uint8_t*)0x7fff001fed1d = t288;
    *(uint8_t*)0x7fff001fed1c = t289;
    *(uint8_t*)0x7fff001fed1b = t290;
    *(uint8_t*)0x7fff001fed1a = t291;
    *(uint8_t*)0x7fff001fed19 = t292;
    *(uint64_t*)0x7fff001fed18 = v3254;

    // 0x1805ef4d7: and ecx, ebx
    *(bytes<0>*)<sym> = t293;

    // 0x1805ef4d9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t294;
    *(uint8_t*)0x7fff001fed9e = t295;
    *(uint8_t*)0x7fff001fed9d = t296;
    *(uint8_t*)0x7fff001fed9c = t297;
    *(uint8_t*)0x7fff001fed9b = t298;
    *(uint8_t*)0x7fff001fed9a = t299;
    *(uint8_t*)0x7fff001fed99 = t300;
    *(uint64_t*)0x7fff001fed98 = v3277;

    // 0x1805ef4f3: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t301;
    *(uint8_t*)0x7fff001fecfe = t302;
    *(uint8_t*)0x7fff001fecfd = t303;
    *(uint8_t*)0x7fff001fecfc = t304;
    *(uint8_t*)0x7fff001fecfb = t305;
    *(uint8_t*)0x7fff001fecfa = t306;
    *(uint8_t*)0x7fff001fecf9 = t307;
    *(uint64_t*)0x7fff001fecf8 = v3301;

    // 0x1805ef4fe: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x29;
    *(uint8_t*)0x7fff001fed96 = 0x79;
    *(uint8_t*)0x7fff001fed95 = 0xa4;
    *(uint8_t*)0x7fff001fed94 = 0x17;
    *(uint8_t*)0x7fff001fed93 = 0xce;
    *(uint8_t*)0x7fff001fed92 = 0x44;
    *(uint8_t*)0x7fff001fed91 = 0x93;
    *(uint64_t*)0x7fff001fed90 = v3320;

    // 0x1805ef50a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t308;
    *(uint8_t*)0x7fff001fee16 = t309;
    *(uint8_t*)0x7fff001fee15 = t310;
    *(uint8_t*)0x7fff001fee14 = t311;
    *(uint8_t*)0x7fff001fee13 = t312;
    *(uint8_t*)0x7fff001fee12 = t313;
    *(uint8_t*)0x7fff001fee11 = t314;
    *(uint64_t*)0x7fff001fee10 = v3333;

    // 0x1805ef516: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t315;
    *(uint8_t*)0x7fff001fedae = t316;
    *(uint8_t*)0x7fff001fedad = t317;
    *(uint8_t*)0x7fff001fedac = t318;
    *(uint8_t*)0x7fff001fedab = t319;
    *(uint8_t*)0x7fff001fedaa = t320;
    *(uint8_t*)0x7fff001feda9 = t321;
    *(uint64_t*)0x7fff001feda8 = v3346;

    // 0x1805ef525: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v3359;

    // 0x1805ef534: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t322;
    *(uint8_t*)0x7fff001feda6 = t323;
    *(uint8_t*)0x7fff001feda5 = t324;
    *(uint8_t*)0x7fff001feda4 = t325;
    *(uint8_t*)0x7fff001feda3 = t326;
    *(uint8_t*)0x7fff001feda2 = t327;
    *(uint8_t*)0x7fff001feda1 = t328;
    *(uint64_t*)0x7fff001feda0 = v3372;

    // 0x1805ef543: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3385;

    // 0x1805ef55f: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x79;
    *(uint8_t*)0x7fff001fedfe = 0xef;
    *(uint8_t*)0x7fff001fedfd = 0xcd;
    *(uint8_t*)0x7fff001fedfc = 0x45;
    *(uint8_t*)0x7fff001fedfb = 0x2c;
    *(uint8_t*)0x7fff001fedfa = 0xe5;
    *(uint8_t*)0x7fff001fedf9 = 0xb4;
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x1805ef598: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3474;

    // 0x1805ef636: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3645;

    // 0x1805ef67d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3727;

    // 0x1805ef6a7: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x1805ef6d0: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3836;

    // 0x1805ef6e8: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3858;

    // 0x1805ef70a: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001ff08f = t329;
    *(uint8_t*)0x7fff001ff08e = t330;
    *(uint8_t*)0x7fff001ff08d = t331;
    *(uint8_t*)0x7fff001ff08c = t332;
    *(uint8_t*)0x7fff001ff08b = t333;
    *(uint8_t*)0x7fff001ff08a = t334;
    *(uint8_t*)0x7fff001ff089 = t335;
    *(uint64_t*)0x7fff001ff088 = v3918;

    // 0x1805ef744: mov qword ptr [rax + rsi], rcx
    *(uint8_t*)0x7fff001ff077 = t336;
    *(uint8_t*)0x7fff001ff076 = t337;
    *(uint8_t*)0x7fff001ff075 = t338;
    *(uint8_t*)0x7fff001ff074 = t339;
    *(uint8_t*)0x7fff001ff073 = t340;
    *(uint8_t*)0x7fff001ff072 = t341;
    *(uint8_t*)0x7fff001ff071 = t342;
    *(uint64_t*)0x7fff001ff070 = v3984;

    // 0x1805ef75a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4006;

    // 0x1805ef80c: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x4;

    // 0x1805ef822: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xd3;
    *(uint8_t*)0x7fff001fed66 = 0x3f;
    *(uint8_t*)0x7fff001fed65 = 0x6a;
    *(uint8_t*)0x7fff001fed64 = 0x1f;
    *(uint8_t*)0x7fff001fed63 = 0xf1;
    *(uint8_t*)0x7fff001fed62 = 0x69;
    *(uint8_t*)0x7fff001fed61 = 0xe2;
    *(uint64_t*)0x7fff001fed60 = v4171;

    // 0x1805ef845: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t343;
    *(uint8_t*)0x7fff001fedbe = t344;
    *(uint8_t*)0x7fff001fedbd = t345;
    *(uint8_t*)0x7fff001fedbc = t346;
    *(uint8_t*)0x7fff001fedbb = t347;
    *(uint8_t*)0x7fff001fedba = t348;
    *(uint8_t*)0x7fff001fedb9 = t349;
    *(uint64_t*)0x7fff001fedb8 = v4270;

    // 0x1805ef897: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6569b21fdfb42fa;

    // 0x1805ef8a7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4395;

    // 0x1805ef8d0: mov ecx, esi
    *(bytes<0>*)<sym> = t350;

    // 0x1805ef8dc: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4464;

    // 0x1805efa0b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4810;

    // 0x1805efa25: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4844;

    // 0x1805efa79: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5c301815559510fa;

    // 0x1805efa8c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4959;

    // 0x1805efac9: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x8;
    *(uint8_t*)0x7fff001fed46 = 0x60;
    *(uint8_t*)0x7fff001fed45 = 0xdc;
    *(uint8_t*)0x7fff001fed44 = 0x8;
    *(uint8_t*)0x7fff001fed43 = 0x57;
    *(uint8_t*)0x7fff001fed42 = 0xb9;
    *(uint8_t*)0x7fff001fed41 = 0xae;
    *(uint64_t*)0x7fff001fed40 = v5036;

    // 0x1805efadc: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4861;

    // 0x1805efba7: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5294;

    // 0x1805efbc1: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4599;

    // 0x1805efbf7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x57d10f56aab842d2;

    // 0x1805efc0a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5414;

    // 0x1805efc41: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x70;
    *(uint8_t*)0x7fff001fed4e = 0xbd;
    *(uint8_t*)0x7fff001fed4d = 0x46;
    *(uint8_t*)0x7fff001fed4c = 0xa0;
    *(uint8_t*)0x7fff001fed4b = 0x7a;
    *(uint8_t*)0x7fff001fed4a = 0x75;
    *(uint8_t*)0x7fff001fed49 = 0x4d;
    *(uint64_t*)0x7fff001fed48 = v5489;

    // 0x1805efc9b: mov ecx, edx
    *(bytes<0>*)<sym> = t351;

    // 0x1805efccb: mov ecx, edx
    *(bytes<0>*)<sym> = t352;

    // 0x1805efcea: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t353;
    *(uint8_t*)0x7fff001fed86 = t354;
    *(uint8_t*)0x7fff001fed85 = t355;
    *(uint8_t*)0x7fff001fed84 = t356;
    *(uint8_t*)0x7fff001fed83 = t357;
    *(uint8_t*)0x7fff001fed82 = t358;
    *(uint8_t*)0x7fff001fed81 = t359;
    *(uint64_t*)0x7fff001fed80 = v5672;

    // 0x1805efd15: mov ecx, edx
    *(bytes<0>*)<sym> = t360;

    // 0x1805efd31: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t361;
    *(uint8_t*)0x7fff001fed8e = t362;
    *(uint8_t*)0x7fff001fed8d = t363;
    *(uint8_t*)0x7fff001fed8c = t364;
    *(uint8_t*)0x7fff001fed8b = t365;
    *(uint8_t*)0x7fff001fed8a = t366;
    *(uint8_t*)0x7fff001fed89 = t367;
    *(uint64_t*)0x7fff001fed88 = v5757;

    // 0x1805efd6a: mov ecx, esi
    *(bytes<0>*)<sym> = t368;

    // 0x1805efdb5: mov ecx, edx
    *(bytes<0>*)<sym> = t369;

    // 0x1805efdc1: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5925;

    // 0x1805efdd2: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t370;
    *(uint8_t*)0x7fff001fed56 = t371;
    *(uint8_t*)0x7fff001fed55 = t372;
    *(uint8_t*)0x7fff001fed54 = t373;
    *(uint8_t*)0x7fff001fed53 = t374;
    *(uint8_t*)0x7fff001fed52 = t375;
    *(uint8_t*)0x7fff001fed51 = t376;
    *(uint64_t*)0x7fff001fed50 = v5954;

    // 0x1805efe7c: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6022;

    // 0x1805effaf: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4aa678b50a50ad2c;

    // 0x1805effb7: movzx eax, r11b
    *(bytes<0>*)<sym> = t377;
    *(bytes<0>*)<sym> = t378;

    // 0x1805effc6: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6569;

    // 0x1805f0034: cmp rdi, rdx
    *(bytes<0>*)<sym> = v6671;

    // 0x1805f003d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805f0098: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t379;
    *(uint8_t*)0x7fff001fee16 = t380;
    *(uint8_t*)0x7fff001fee15 = t381;
    *(uint8_t*)0x7fff001fee14 = t382;
    *(uint8_t*)0x7fff001fee13 = t383;
    *(uint8_t*)0x7fff001fee12 = t384;
    *(uint8_t*)0x7fff001fee11 = t385;
    *(uint64_t*)0x7fff001fee10 = v6815;

    // 0x1805f00a0: mov qword ptr [rdx], r8
    *(uint8_t*)0x7fff001fee47 = t379;
    *(uint8_t*)0x7fff001fee46 = t380;
    *(uint8_t*)0x7fff001fee45 = t381;
    *(uint8_t*)0x7fff001fee44 = t382;
    *(uint8_t*)0x7fff001fee43 = t383;
    *(uint8_t*)0x7fff001fee42 = t384;
    *(uint8_t*)0x7fff001fee41 = t385;
    *(uint64_t*)0x7fff001fee40 = v6815;

    // 0x1805f00a3: mov qword ptr [rdx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t386;
    *(uint8_t*)0x7fff001fee4e = t387;
    *(uint8_t*)0x7fff001fee4d = t388;
    *(uint8_t*)0x7fff001fee4c = t389;
    *(uint8_t*)0x7fff001fee4b = t390;
    *(uint8_t*)0x7fff001fee4a = t391;
    *(uint8_t*)0x7fff001fee49 = t392;
    *(uint64_t*)0x7fff001fee48 = v6606;

    // 0x1805f00b4: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6856;

    // 0x1805f00d5: cmp rbx, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805f01a6: cmp r10, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805f01f9: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0xea;
    *(uint8_t*)0x7fff001feebe = 0xe5;
    *(uint8_t*)0x7fff001feebd = 0xb;
    *(uint8_t*)0x7fff001feebc = 0xb2;
    *(uint8_t*)0x7fff001feebb = 0x36;
    *(uint8_t*)0x7fff001feeba = 0x37;
    *(uint8_t*)0x7fff001feeb9 = 0x90;
    *(uint64_t*)0x7fff001feeb8 = v7270;

    // 0x1805f02cf: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7459;

    // 0x1805f031c: mov qword ptr [r11 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t393;
    *(uint8_t*)0x7fff001feec6 = t394;
    *(uint8_t*)0x7fff001feec5 = t395;
    *(uint8_t*)0x7fff001feec4 = t396;
    *(uint8_t*)0x7fff001feec3 = t397;
    *(uint8_t*)0x7fff001feec2 = t398;
    *(uint8_t*)0x7fff001feec1 = t399;
    *(uint64_t*)0x7fff001feec0 = v7581;

    // 0x1805f0373: mov qword ptr [r11 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf0;
    *(uint64_t*)0x7fff001fef60 = v7674;

    // 0x1805f038f: mov qword ptr [r11 + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v7709;

    // 0x1805f03a0: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7738;

    // 0x1805f040f: mov qword ptr [r11 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v7861;

    // 0x1805f0420: mov qword ptr [r11 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7882;

    // 0x1805f043b: mov qword ptr [r11 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t400;
    *(uint8_t*)0x7fff001fefee = t401;
    *(uint8_t*)0x7fff001fefed = t402;
    *(uint8_t*)0x7fff001fefec = t403;
    *(uint8_t*)0x7fff001fefeb = t404;
    *(uint8_t*)0x7fff001fefea = t405;
    *(uint8_t*)0x7fff001fefe9 = t406;
    *(uint64_t*)0x7fff001fefe8 = v7905;

    // 0x18039f34f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf3;
    *(uint64_t*)0x7fff001fee38 = 0x18039f354;

    // 0x18039f35c: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xf3;
    *(uint64_t*)0x7fff001feff8 = 0x18039f361;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t407;
    *(uint8_t*)0x7fff001feff6 = t408;
    *(uint8_t*)0x7fff001feff5 = t409;
    *(uint8_t*)0x7fff001feff4 = t410;
    *(uint8_t*)0x7fff001feff3 = t411;
    *(uint8_t*)0x7fff001feff2 = t412;
    *(uint8_t*)0x7fff001feff1 = t413;
    *(uint64_t*)0x7fff001feff0 = v8104;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t414;
    *(uint8_t*)0x7fff001fefee = t415;
    *(uint8_t*)0x7fff001fefed = t416;
    *(uint8_t*)0x7fff001fefec = t417;
    *(uint8_t*)0x7fff001fefeb = t418;
    *(uint8_t*)0x7fff001fefea = t419;
    *(uint8_t*)0x7fff001fefe9 = t420;
    *(uint64_t*)0x7fff001fefe8 = v8108;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8118;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x7f;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x1f;
    *(uint8_t*)0x7fff001fefd9 = 0xf0;
    *(uint64_t*)0x7fff001fefd8 = v8124;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t421;
    *(uint8_t*)0x7fff001fefd6 = t422;
    *(uint8_t*)0x7fff001fefd5 = t423;
    *(uint8_t*)0x7fff001fefd4 = t424;
    *(uint8_t*)0x7fff001fefd3 = t425;
    *(uint8_t*)0x7fff001fefd2 = t426;
    *(uint8_t*)0x7fff001fefd1 = t427;
    *(uint64_t*)0x7fff001fefd0 = v8082;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t428;
    *(uint8_t*)0x7fff001fefce = t429;
    *(uint8_t*)0x7fff001fefcd = t430;
    *(uint8_t*)0x7fff001fefcc = t431;
    *(uint8_t*)0x7fff001fefcb = t432;
    *(uint8_t*)0x7fff001fefca = t433;
    *(uint8_t*)0x7fff001fefc9 = t434;
    *(uint64_t*)0x7fff001fefc8 = v8116;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xfebfde31737ecdfa: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = 0x10;
```
