# Devirtualized pseudocode — chain driver_1403b2db6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b2db6` |
| seed | `0xd6c2f767948810fc` |
| insns_emulated | `4000` |
| expected_insns | `1085` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaf80689b3eafe367` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1024 |
| raw mem_writes | 6803 |
| stmts after lifting | 7827 |
| constant-only writes before fold | 6973 |
| constant-only writes after fold  | 6973 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 6415 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0xaf80689b3eafcd1d
   rcx = 0xffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xaf80689b3eafe369
```

## CSE common sub-expressions

```
    t1 = (v2826 & v2824)
    t2 = (0x28 + v2805)
    t3 = (v2835 & v2824)
    t4 = (v2844 >> 0x21)
    t5 = zext<?>(v2861)
    t6 = (v2862 << 0x21)
    t7 = (v2870 | v2837)
    t8 = (v2818 - v2884)
    t9 = (v2923 + v3290)
   t10 = (v3306 + v3298)
   t11 = (v3308 + v3286)
   t12 = (v2884 + v3324)
   t13 = (v3411 + v3290)
   t14 = (v3418 - v3324)
   t15 = (v3434 + v3426)
   t16 = (v3339 + v3444)
   t17 = (v3512 + v3290)
   t18 = (v3519 - v3324)
   t19 = (v3527 - v3444)
   t20 = (v3543 + v3535)
   t21 = (v4930 ^ v4926)
   t22 = (v4932 * v4926)
   t23 = (v4943 >> 0x3c)
   t24 = (v4952 >> 0x20)
   t25 = (v4954 >> (zext<64>(extract<7:0>(v4945)) & 0x3f))
   t26 = (v4970 ^ v4968)
   t27 = (v4974 * v4968)
   t28 = (v4985 >> 0x3c)
   t29 = (v4994 >> 0x20)
   t30 = (v4996 >> (zext<64>(extract<7:0>(v4987)) & 0x3f))
   t31 = (v4961 ^ v4939)
   t32 = (v5010 * v4926)
   t33 = (v5003 ^ v4981)
   t34 = (v5021 * v4968)
   t35 = (v5034 ^ v5032)
   t36 = (v5036 * v5032)
   t37 = (v5047 >> 0x3c)
   t38 = (v5056 >> 0x20)
   t39 = (v5058 >> (zext<64>(extract<7:0>(v5049)) & 0x3f))
   t40 = (v5065 ^ v5043)
   t41 = (v5072 * v5032)
   t42 = (v5079 ^ v5028)
   t43 = (v5092 ^ v5090)
   t44 = (v5094 * v5090)
   t45 = (v5105 >> 0x3c)
   t46 = (v5114 >> 0x20)
   t47 = (v5116 >> (zext<64>(extract<7:0>(v5107)) & 0x3f))
   t48 = (v5130 ^ v5083)
   t49 = (v5123 ^ v5101)
   t50 = (v5139 * v5090)
   t51 = (v5146 ^ v5028)
   t52 = (v5157 ^ v5150)
   t53 = (v5017 ^ v5028)
   t54 = (v5184 + v5166)
   t55 = (v5159 | v5132)
   t56 = concat(0x0, ((v5206 == 1) ? 0x1 : 0x0))
   t57 = (v5212 ^ v5210)
   t58 = (v5214 * v5210)
   t59 = (v5225 >> 0x3c)
   t60 = (v5234 >> 0x20)
   t61 = (v5236 >> (zext<64>(extract<7:0>(v5227)) & 0x3f))
   t62 = (v5243 ^ v5221)
   t63 = (v5250 * v5210)
   t64 = (v5257 ^ v5028)
   t65 = concat(0x0, ((v5276 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v5282)
   t67 = (v5309 ^ v5307)
   t68 = (v5311 * v5307)
   t69 = (v5322 >> 0x3c)
   t70 = (v5331 >> 0x20)
   t71 = (v5333 >> (zext<64>(extract<7:0>(v5324)) & 0x3f))
   t72 = (v5340 ^ v5318)
   t73 = (v5356 ^ v5354)
   t74 = (v5358 * v5354)
   t75 = (v5369 >> 0x3c)
   t76 = (v5378 >> 0x20)
   t77 = (v5380 >> (zext<64>(extract<7:0>(v5371)) & 0x3f))
   t78 = (v5347 * v5307)
   t79 = (v5387 ^ v5365)
   t80 = (v5398 * v5354)
   t81 = (v5394 ^ v5405)
   t82 = (v5418 ^ v5416)
   t83 = (v5420 * v5416)
   t84 = (v5431 >> 0x3c)
   t85 = (v5440 >> 0x20)
   t86 = (v5442 >> (zext<64>(extract<7:0>(v5433)) & 0x3f))
   t87 = (v5456 ^ v5409)
   t88 = (v5449 ^ v5427)
   t89 = (v5465 * v5416)
   t90 = (v5472 ^ v5405)
   t91 = (v5483 ^ v5476)
   t92 = (v5485 | v5458)
   t93 = (v5305 ^ v5499)
   t94 = (v5501 * v5499)
   t95 = (v5512 >> 0x3c)
   t96 = (v5521 >> 0x20)
   t97 = (v5523 >> (zext<64>(extract<7:0>(v5514)) & 0x3f))
   t98 = (v5530 ^ v5508)
   t99 = (v5537 * v5499)
  t100 = (v5544 ^ v5405)
  t101 = (v5555 ^ v5548)
  t102 = (v5186 * v5290)
  t103 = (v5607 - v5564)
  t104 = (v5557 | v5492)
  t105 = concat(0x0, ((v5633 == 0) ? 0x1 : 0x0))
  t106 = zext<?>(v5686)
  t107 = zext<?>(v5694)
  t108 = (v5617 + v5564)
  t109 = (v5750 - v5742)
  t110 = (v5760 + v5752)
  t111 = (v5762 * v5695)
  t112 = (v5770 + v5742)
  t113 = (v6054 - v5816)
  t114 = (v6276 - v5816)
  t115 = (v6294 - v6077)
  t116 = (v6350 + v6302)
  t117 = (v6594 + v5816)
  t118 = (v6604 - v6596)
  t119 = (v6705 - v5816)
  t120 = (v6723 - v6077)
  t121 = (v6739 - v6627)
  t122 = (v6755 + v6747)
  t123 = (v6596 + v6139)
  t124 = (v6765 + v6627)
  t125 = (v6781 + v6773)
  t126 = (v6861 * v6840)
  t127 = -(v6868)
  t128 = (v6895 + v6887)
  t129 = (v6955 + v6905)
  t130 = (v6963 - v6907)
  t131 = (v6979 + v6907)
  t132 = (v6987 + v7028)
  t133 = (v7066 - v7064)
  t134 = (v7097 | v6859)
  t135 = (v7068 * v7104)
  t136 = (v7113 + v7064)
  t137 = (v7282 * v7104)
  t138 = (v7290 + v7275)
  t139 = -(v7443)
  t140 = (v7437 - v7443)
  t141 = (v7457 - v7453)
  t142 = (v7473 + v7465)
  t143 = (v7475 * v7111)
  t144 = (v7485 + v7453)
  t145 = (v7489 + v7443)
  t146 = (v7443 * v7433)
  t147 = (v7499 - v7489)
  t148 = -(v7489)
  t149 = (v7497 + v7523)
  t150 = (v7503 - v7523)
  t151 = (v7511 - v7523)
  t152 = (v7575 + v7557)
  t153 = (v7275 + v7688)
  t154 = (v7275 & v7688)
  t155 = (v7690 - v7692)
  t156 = (v7699 & v7709)
  t157 = (v7718 >> 0x25)
  t158 = zext<?>(v7738)
  t159 = zext<?>(v7754)
  t160 = (v7701 & v7709)
  t161 = zext<?>(v7778)
  t162 = (v7779 << 0x25)
  t163 = (v7787 | v7763)
  t164 = (v7801 - v7794)
  t165 = (v7803 * v7104)
  t166 = (v7811 + v7794)
  t167 = (v7845 - v7838)
  t168 = (v7855 + v7847)
  t169 = (v7857 * v7104)
  t170 = (v7867 + v7875)
  t171 = (v7907 - v7900)
  t172 = (v7917 + v7909)
  t173 = (v7919 * v7104)
  t174 = (v7933 + v7927)
  t175 = (v7964 * v7972)
  t176 = (v7978 - v7974)
  t177 = (v7988 + v7980)
  t178 = (v7990 * v7483)
  t179 = (v7998 + v7974)
  t180 = (v8010 - v8002)
  t181 = (v8020 + v8012)
  t182 = (v8030 * v7972)
  t183 = (v8032 + v8036)
  t184 = (v8036 - v8002)
  t185 = (v8046 + v6705)
  t186 = (v8074 + v8066)
  t187 = (v8002 + v7962)
  t188 = (v8100 + v8092)
  t189 = (v8137 + v5166)
  t190 = (v8164 * v7972)
  t191 = (v8170 + v8166)
  t192 = (v8166 - v8180)
  t193 = (v8184 + v8192)
  t194 = (v8194 * v7483)
  t195 = (v8184 - v8196)
  t196 = (v8208 + v8200)
  t197 = (v8200 - v8218)
  t198 = (v8192 + v8222)
  t199 = (v8250 + v8242)
  t200 = (v8242 - v8260)
  t201 = (v8272 + v8264)
  t202 = (v8038 + v8180)
  t203 = (v8286 + v8196)
  t204 = (v8294 + v8218)
  t205 = (v8310 + v8260)
  t206 = (v8334 + v8326)
  t207 = (v8336 + v6795)
  t208 = extract<63:56>(v2048)
  t209 = extract<55:48>(v2048)
  t210 = extract<47:40>(v2048)
  t211 = extract<39:32>(v2048)
  t212 = extract<31:24>(v2048)
  t213 = extract<23:16>(v2048)
  t214 = extract<15:8>(v2048)
  t215 = extract<63:56>(v2050)
  t216 = extract<55:48>(v2050)
  t217 = extract<47:40>(v2050)
  t218 = extract<39:32>(v2050)
  t219 = extract<31:24>(v2050)
  t220 = extract<23:16>(v2050)
  t221 = extract<15:8>(v2050)
  t222 = extract<63:56>(v2054)
  t223 = extract<55:48>(v2054)
  t224 = extract<47:40>(v2054)
  t225 = extract<39:32>(v2054)
  t226 = extract<31:24>(v2054)
  t227 = extract<23:16>(v2054)
  t228 = extract<15:8>(v2054)
  t229 = extract<63:56>(v2058)
  t230 = extract<55:48>(v2058)
  t231 = extract<47:40>(v2058)
  t232 = extract<39:32>(v2058)
  t233 = extract<31:24>(v2058)
  t234 = extract<23:16>(v2058)
  t235 = extract<15:8>(v2058)
  t236 = extract<63:56>(v2056)
  t237 = extract<55:48>(v2056)
  t238 = extract<47:40>(v2056)
  t239 = extract<39:32>(v2056)
  t240 = extract<31:24>(v2056)
  t241 = extract<23:16>(v2056)
  t242 = extract<15:8>(v2056)
  t243 = extract<63:56>(v2051)
  t244 = extract<55:48>(v2051)
  t245 = extract<47:40>(v2051)
  t246 = extract<39:32>(v2051)
  t247 = extract<31:24>(v2051)
  t248 = extract<23:16>(v2051)
  t249 = extract<15:8>(v2051)
  t250 = extract<63:56>(v2053)
  t251 = extract<55:48>(v2053)
  t252 = extract<47:40>(v2053)
  t253 = extract<39:32>(v2053)
  t254 = extract<31:24>(v2053)
  t255 = extract<23:16>(v2053)
  t256 = extract<15:8>(v2053)
  t257 = extract<63:56>(v2055)
  t258 = extract<55:48>(v2055)
  t259 = extract<47:40>(v2055)
  t260 = extract<39:32>(v2055)
  t261 = extract<31:24>(v2055)
  t262 = extract<23:16>(v2055)
  t263 = extract<15:8>(v2055)
  t264 = extract<63:56>(v2057)
  t265 = extract<55:48>(v2057)
  t266 = extract<47:40>(v2057)
  t267 = extract<39:32>(v2057)
  t268 = extract<31:24>(v2057)
  t269 = extract<23:16>(v2057)
  t270 = extract<15:8>(v2057)
  t271 = extract<63:56>(v2403)
  t272 = extract<55:48>(v2403)
  t273 = extract<47:40>(v2403)
  t274 = extract<39:32>(v2403)
  t275 = extract<31:24>(v2403)
  t276 = extract<23:16>(v2403)
  t277 = extract<15:8>(v2403)
  t278 = extract<63:56>(v2059)
  t279 = extract<55:48>(v2059)
  t280 = extract<47:40>(v2059)
  t281 = extract<39:32>(v2059)
  t282 = extract<31:24>(v2059)
  t283 = extract<23:16>(v2059)
  t284 = extract<15:8>(v2059)
  t285 = extract<63:56>(v2049)
  t286 = extract<55:48>(v2049)
  t287 = extract<47:40>(v2049)
  t288 = extract<39:32>(v2049)
  t289 = extract<31:24>(v2049)
  t290 = extract<23:16>(v2049)
  t291 = extract<15:8>(v2049)
  t292 = extract<63:56>(v2805)
  t293 = extract<55:48>(v2805)
  t294 = extract<47:40>(v2805)
  t295 = extract<39:32>(v2805)
  t296 = extract<31:24>(v2805)
  t297 = extract<23:16>(v2805)
  t298 = extract<15:8>(v2805)
  t299 = (v2837 - v2828)
  t300 = (extract<31:0>(v2846) + zext<?>(v2855))
  t301 = extract<63:56>(v3448)
  t302 = extract<55:48>(v3448)
  t303 = extract<47:40>(v3448)
  t304 = extract<39:32>(v3448)
  t305 = extract<31:24>(v3448)
  t306 = extract<23:16>(v3448)
  t307 = extract<15:8>(v3448)
  t308 = extract<63:56>(v3691)
  t309 = extract<55:48>(v3691)
  t310 = extract<47:40>(v3691)
  t311 = extract<39:32>(v3691)
  t312 = extract<31:24>(v3691)
  t313 = extract<23:16>(v3691)
  t314 = extract<15:8>(v3691)
  t315 = extract<63:56>(v5166)
  t316 = extract<55:48>(v5166)
  t317 = extract<47:40>(v5166)
  t318 = extract<39:32>(v5166)
  t319 = extract<31:24>(v5166)
  t320 = extract<23:16>(v5166)
  t321 = extract<15:8>(v5166)
  t322 = (v5261 - v5268)
  t323 = (extract<31:0>(v5280) & extract<31:0>(v5208))
  t324 = extract<63:56>(v5283)
  t325 = extract<55:48>(v5283)
  t326 = extract<47:40>(v5283)
  t327 = extract<39:32>(v5283)
  t328 = extract<31:24>(v5282)
  t329 = extract<23:16>(v5282)
  t330 = extract<15:8>(v5282)
  t331 = (extract<31:0>(v5635) & 0x1)
  t332 = (v5686 & 0x1)
  t333 = extract<63:56>(v5695)
  t334 = extract<55:48>(v5695)
  t335 = extract<47:40>(v5695)
  t336 = extract<39:32>(v5695)
  t337 = extract<31:24>(v5694)
  t338 = extract<23:16>(v5694)
  t339 = extract<15:8>(v5694)
  t340 = extract<63:56>(v6152)
  t341 = extract<55:48>(v6152)
  t342 = extract<47:40>(v6152)
  t343 = extract<39:32>(v6152)
  t344 = extract<31:24>(v6152)
  t345 = extract<23:16>(v6152)
  t346 = extract<15:8>(v6152)
  t347 = extract<63:56>(v6165)
  t348 = extract<55:48>(v6165)
  t349 = extract<47:40>(v6165)
  t350 = extract<39:32>(v6165)
  t351 = extract<31:24>(v6165)
  t352 = extract<23:16>(v6165)
  t353 = extract<15:8>(v6165)
  t354 = extract<63:56>(v6178)
  t355 = extract<55:48>(v6178)
  t356 = extract<47:40>(v6178)
  t357 = extract<39:32>(v6178)
  t358 = extract<31:24>(v6178)
  t359 = extract<23:16>(v6178)
  t360 = extract<15:8>(v6178)
  t361 = extract<63:56>(v6191)
  t362 = extract<55:48>(v6191)
  t363 = extract<47:40>(v6191)
  t364 = extract<39:32>(v6191)
  t365 = extract<31:24>(v6191)
  t366 = extract<23:16>(v6191)
  t367 = extract<15:8>(v6191)
  t368 = extract<63:56>(v6204)
  t369 = extract<55:48>(v6204)
  t370 = extract<47:40>(v6204)
  t371 = extract<39:32>(v6204)
  t372 = extract<31:24>(v6204)
  t373 = extract<23:16>(v6204)
  t374 = extract<15:8>(v6204)
  t375 = extract<63:56>(v6217)
  t376 = extract<55:48>(v6217)
  t377 = extract<47:40>(v6217)
  t378 = extract<39:32>(v6217)
  t379 = extract<31:24>(v6217)
  t380 = extract<23:16>(v6217)
  t381 = extract<15:8>(v6217)
  t382 = extract<63:56>(v6795)
  t383 = extract<55:48>(v6795)
  t384 = extract<47:40>(v6795)
  t385 = extract<39:32>(v6795)
  t386 = extract<31:24>(v6795)
  t387 = extract<23:16>(v6795)
  t388 = extract<15:8>(v6795)
  t389 = extract<63:56>(v7032)
  t390 = extract<55:48>(v7032)
  t391 = extract<47:40>(v7032)
  t392 = extract<39:32>(v7032)
  t393 = extract<31:24>(v7032)
  t394 = extract<23:16>(v7032)
  t395 = extract<15:8>(v7032)
  t396 = extract<63:56>(v7117)
  t397 = extract<55:48>(v7117)
  t398 = extract<47:40>(v7117)
  t399 = extract<39:32>(v7117)
  t400 = extract<31:24>(v7117)
  t401 = extract<23:16>(v7117)
  t402 = extract<15:8>(v7117)
  t403 = extract<63:56>(v7294)
  t404 = extract<55:48>(v7294)
  t405 = extract<47:40>(v7294)
  t406 = extract<39:32>(v7294)
  t407 = extract<31:24>(v7294)
  t408 = extract<23:16>(v7294)
  t409 = extract<15:8>(v7294)
  t410 = extract<63:56>(v7579)
  t411 = extract<55:48>(v7579)
  t412 = extract<47:40>(v7579)
  t413 = extract<39:32>(v7579)
  t414 = extract<31:24>(v7579)
  t415 = extract<23:16>(v7579)
  t416 = extract<15:8>(v7579)
  t417 = (0x30000 & extract<31:0>(v7722))
  t418 = (v7711 - v7681)
  t419 = ((0x30000 + extract<31:0>(v7722)) + zext<?>(v7748))
  t420 = (v7711 - v7763)
  t421 = (v7754 - (v7738 + zext<?>(v7772)))
  t422 = extract<63:56>(v7815)
  t423 = extract<55:48>(v7815)
  t424 = extract<47:40>(v7815)
  t425 = extract<39:32>(v7815)
  t426 = extract<31:24>(v7815)
  t427 = extract<23:16>(v7815)
  t428 = extract<15:8>(v7815)
  t429 = extract<63:56>(v7879)
  t430 = extract<55:48>(v7879)
  t431 = extract<47:40>(v7879)
  t432 = extract<39:32>(v7879)
  t433 = extract<31:24>(v7879)
  t434 = extract<23:16>(v7879)
  t435 = extract<15:8>(v7879)
  t436 = extract<63:56>(v7941)
  t437 = extract<55:48>(v7941)
  t438 = extract<47:40>(v7941)
  t439 = extract<39:32>(v7941)
  t440 = extract<31:24>(v7941)
  t441 = extract<23:16>(v7941)
  t442 = extract<15:8>(v7941)
  t443 = extract<63:56>(v8116)
  t444 = extract<55:48>(v8116)
  t445 = extract<47:40>(v8116)
  t446 = extract<39:32>(v8116)
  t447 = extract<31:24>(v8116)
  t448 = extract<23:16>(v8116)
  t449 = extract<15:8>(v8116)
  t450 = extract<63:56>(v8145)
  t451 = extract<55:48>(v8145)
  t452 = extract<47:40>(v8145)
  t453 = extract<39:32>(v8145)
  t454 = extract<31:24>(v8145)
  t455 = extract<23:16>(v8145)
  t456 = extract<15:8>(v8145)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f1742: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bc3bfb: mov rbp, rsp
    rbp = v2770;

    // 0x140bc3c05: mov rcx, r12
    rcx = v2673;

    // 0x140bc3c0c: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x140bc3c1b: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140bc3c23: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x140bc3c2b: mov rbx, qword ptr [rcx + 0x198]
    rbx = v2731;

    // 0x140bc3c3c: mov rdx, rdi
    rdx = v2805;

    // 0x140bc3c3f: and rdx, rcx
    rdx = t1;

    // 0x140bc3c42: lea rsi, [rdi + 0x28]
    rsi = t2;

    // 0x140bc3c46: and rsi, rcx
    rsi = t3;

    // 0x140bc3c49: mov rcx, rdi
    rcx = v2805;

    // 0x140bc3c4c: shr rcx, 0x21
    rcx = t4;

    // 0x140bc3c53: adc ecx, 0
    rcx = t5;

    // 0x140bc3c56: shl rcx, 0x21
    rcx = t6;

    // 0x140bc3c5a: or rcx, rsi
    rcx = t7;

    // 0x140bc3c5d: mov r8, rcx
    r8 = v2877;

    // 0x140bc3c83: mov r14, rdx
    r14 = v2917;

    // 0x140bc3cbb: mov r9, r12
    r9 = v2820;

    // 0x140bc3cbe: xor r9, rdx
    r9 = v2966;

    // 0x140bc3cc5: mov rcx, r9
    rcx = v2977;

    // 0x140bc3ccc: mov rsi, r9
    rsi = v2977;

    // 0x140bc3ce3: mov r10, r12
    r10 = v2820;

    // 0x140bc3ce6: xor r10, r9
    r10 = v3013;

    // 0x140bc3ced: mov rcx, r10
    rcx = v3024;

    // 0x140bc3cf4: mov r15, r10
    r15 = v3024;

    // 0x140bc3d28: mov r9, r12
    r9 = v2820;

    // 0x140bc3d2b: xor r9, rsi
    r9 = v3094;

    // 0x140bc3d32: mov rcx, r9
    rcx = v3105;

    // 0x140bc3d39: mov r10, r9
    r10 = v3105;

    // 0x140bc3d40: shr r10, cl
    r10 = v3120;

    // 0x140bc3d71: mov r9, r12
    r9 = v2820;

    // 0x140bc3d74: xor r9, rsi
    r9 = v3184;

    // 0x140bc3d7b: mov rcx, r9
    rcx = v3195;

    // 0x140bc3d82: mov r10, r9
    r10 = v3195;

    // 0x140bc3dba: imul rdx, r11
    rdx = v2958;

    // 0x140bc3dbe: sub rax, r8
    rax = t8;

    // 0x140bc3dc1: add rdi, rax
    rdi = t9;

    // 0x140bc3dce: add rcx, rdi
    rcx = t10;

    // 0x140bc3dd1: add rcx, rdx
    rcx = t11;

    // 0x140bc3dd4: imul rcx, r14
    rcx = v3316;

    // 0x140bc3ddc: add r8, rcx
    r8 = t12;

    // 0x140bc3e0c: mov rdi, rsi
    rdi = v3394;

    // 0x140bc3e20: add rdx, rax
    rdx = t13;

    // 0x140bc3e23: sub rdx, rcx
    rdx = t14;

    // 0x140bc3e30: add rsi, rdx
    rsi = t15;

    // 0x140bc3e33: imul rsi, rdi
    rsi = v3436;

    // 0x140bc3e37: add r8, rsi
    r8 = t16;

    // 0x140bc3e51: mov r15, rdi
    r15 = v3484;

    // 0x140bc3e69: add rdx, rax
    rdx = t17;

    // 0x140bc3e6c: sub rdx, rcx
    rdx = t18;

    // 0x140bc3e6f: sub rdx, rsi
    rdx = t19;

    // 0x140bc3e7c: add rax, rdx
    rax = t20;

    // 0x140bc3e7f: mov rsi, rax
    rsi = v3545;

    // 0x140bc3e8f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x140bc3e93: mov rcx, qword ptr [rcx + 0xc0]
    rcx = v2390;

    // 0x140bc3ea1: sub rcx, r12
    rcx = v3566;

    // 0x140bc3eb9: mov rcx, r12
    rcx = v2820;

    // 0x140bc3ebf: mov r13, r12
    r13 = v2820;

    // 0x140bc3ed0: mov rdx, r11
    rdx = v3632;

    // 0x140bc3ee9: mov rax, rdi
    rax = v3660;

    // 0x140bc3ef0: add rax, r8
    rax = v3645;

    // 0x140bc3ef3: mov r10, rax
    r10 = v3673;

    // 0x140bc3ef6: add rax, rdx
    rax = v3638;

    // 0x140bc3ef9: imul rsi, r15
    rsi = v3553;

    // 0x140bc3f01: mov rcx, r12
    rcx = v2820;

    // 0x140bc3f0e: imul r9, r14
    r9 = v3597;

    // 0x140bc3f19: add r9, r12
    r9 = v3727;

    // 0x140bc3f20: mov r9, r12
    r9 = v2820;

    // 0x140bc3f5f: mov r14, rax
    r14 = v3683;

    // 0x140bc3fb8: mov r15, r9
    r15 = v3769;

    // 0x140bc3fdc: mov r11, rbx
    r11 = v3780;

    // 0x140bc4039: or rsi, rcx
    rsi = v4216;

    // 0x140bc4040: mov rax, qword ptr [rbp - 8]
    rax = v3731;

    // 0x140bc4048: imul rcx, qword ptr [rbp - 0x18]
    rcx = v4243;

    // 0x140bc405d: mov rdx, r9
    rdx = v3769;

    // 0x140bc4063: mov r14, r9
    r14 = v3769;

    // 0x140bc4066: mov rax, r9
    rax = v3769;

    // 0x140bc407b: mov rdi, rcx
    rdi = v4325;

    // 0x140bc4089: mov r10, r11
    r10 = v4338;

    // 0x140bc4097: add r10, rbx
    r10 = v4351;

    // 0x140bc409a: mov rsi, r10
    rsi = v4355;

    // 0x140bc409d: add r10, rdi
    r10 = v4331;

    // 0x140bc40b3: mov r12, r10
    r12 = v4365;

    // 0x140bc4109: add rdx, r14
    rdx = v4491;

    // 0x140bc411b: add r14, r11
    r14 = v4507;

    // 0x140bc411e: add r14, rdx
    r14 = v4499;

    // 0x140bc4125: add rcx, r14
    rcx = v4533;

    // 0x140bc4128: mov rdx, r8
    rdx = v4382;

    // 0x140bc41e8: mov r15, qword ptr [rbp - 8]
    r15 = v4266;

    // 0x140bc41ef: imul r15, qword ptr [rbp - 0x38]
    r15 = v4906;

    // 0x140bc4202: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2805;

    // 0x140bc4209: mov rsi, rdx
    rsi = v4928;

    // 0x140bc420c: xor rsi, rax
    rsi = t21;

    // 0x140bc420f: imul rsi, rax
    rsi = t22;

    // 0x140bc4213: mov rcx, rsi
    rcx = v4939;

    // 0x140bc4216: shr rcx, 0x3c
    rcx = t23;

    // 0x140bc421a: mov r9, rsi
    r9 = v4939;

    // 0x140bc421d: shr r9, 0x20
    r9 = t24;

    // 0x140bc4221: shr r9, cl
    r9 = t25;

    // 0x140bc422e: mov r8, rdx
    r8 = v4928;

    // 0x140bc4231: mov r10, rdx
    r10 = v4928;

    // 0x140bc4234: xor r8, rdi
    r8 = t26;

    // 0x140bc4237: imul r8, rdi
    r8 = t27;

    // 0x140bc423b: mov rcx, r8
    rcx = v4981;

    // 0x140bc423e: shr rcx, 0x3c
    rcx = t28;

    // 0x140bc4242: mov rdx, r8
    rdx = v4981;

    // 0x140bc4245: shr rdx, 0x20
    rdx = t29;

    // 0x140bc4249: shr rdx, cl
    rdx = t30;

    // 0x140bc424c: xor r9, rsi
    r9 = t31;

    // 0x140bc424f: imul r9, rax
    r9 = t32;

    // 0x140bc4253: xor rdx, r8
    rdx = t33;

    // 0x140bc4256: imul rdx, rdi
    rdx = t34;

    // 0x140bc4264: mov rdi, r10
    rdi = v4972;

    // 0x140bc4267: xor rdi, rsi
    rdi = t35;

    // 0x140bc426a: imul rdi, rsi
    rdi = t36;

    // 0x140bc426e: mov rcx, rdi
    rcx = v5043;

    // 0x140bc4271: shr rcx, 0x3c
    rcx = t37;

    // 0x140bc4275: mov rax, rdi
    rax = v5043;

    // 0x140bc4278: shr rax, 0x20
    rax = t38;

    // 0x140bc427c: shr rax, cl
    rax = t39;

    // 0x140bc427f: xor rax, rdi
    rax = t40;

    // 0x140bc4282: imul rax, rsi
    rax = t41;

    // 0x140bc4286: xor rax, rdx
    rax = t42;

    // 0x140bc4293: mov rdi, r10
    rdi = v4972;

    // 0x140bc4296: xor rdi, rsi
    rdi = t43;

    // 0x140bc4299: imul rdi, rsi
    rdi = t44;

    // 0x140bc429d: mov rcx, rdi
    rcx = v5101;

    // 0x140bc42a0: shr rcx, 0x3c
    rcx = t45;

    // 0x140bc42a4: mov r8, rdi
    r8 = v5101;

    // 0x140bc42a7: shr r8, 0x20
    r8 = t46;

    // 0x140bc42ab: shr r8, cl
    r8 = t47;

    // 0x140bc42b8: xor rcx, rax
    rcx = t48;

    // 0x140bc42bb: xor r8, rdi
    r8 = t49;

    // 0x140bc42be: imul r8, rsi
    r8 = t50;

    // 0x140bc42c2: xor r8, rdx
    r8 = t51;

    // 0x140bc42cf: xor rdi, r8
    rdi = t52;

    // 0x140bc42d2: xor r9, rdx
    r9 = t53;

    // 0x140bc42e6: add rax, r9
    rax = t54;

    // 0x140bc42eb: or rdi, rcx
    rdi = t55;

    // 0x140bc42ee: sete sil
    rsi = t56;

    // 0x140bc42fc: mov r8, r10
    r8 = v4972;

    // 0x140bc42ff: xor r8, rdi
    r8 = t57;

    // 0x140bc4302: imul r8, rdi
    r8 = t58;

    // 0x140bc4306: mov rcx, r8
    rcx = v5221;

    // 0x140bc4309: shr rcx, 0x3c
    rcx = t59;

    // 0x140bc430d: mov r9, r8
    r9 = v5221;

    // 0x140bc4310: shr r9, 0x20
    r9 = t60;

    // 0x140bc4314: shr r9, cl
    r9 = t61;

    // 0x140bc4317: xor r9, r8
    r9 = t62;

    // 0x140bc431a: imul r9, rdi
    r9 = t63;

    // 0x140bc431e: xor r9, rdx
    r9 = t64;

    // 0x140bc4333: sete cl
    rcx = t65;

    // 0x140bc4336: and ecx, esi
    rcx = t66;

    // 0x140bc4338: mov r11, rcx
    r11 = v5283;

    // 0x140bc4342: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2673;

    // 0x140bc4346: mov rdi, qword ptr [rbx + 0x50]
    rdi = v2054;

    // 0x140bc4354: mov rdx, rdi
    rdx = v5305;

    // 0x140bc4357: xor rdx, r8
    rdx = t67;

    // 0x140bc435a: imul rdx, r8
    rdx = t68;

    // 0x140bc435e: mov rcx, rdx
    rcx = v5318;

    // 0x140bc4361: shr rcx, 0x3c
    rcx = t69;

    // 0x140bc4365: mov rsi, rdx
    rsi = v5318;

    // 0x140bc4368: shr rsi, 0x20
    rsi = t70;

    // 0x140bc436c: shr rsi, cl
    rsi = t71;

    // 0x140bc436f: xor rsi, rdx
    rsi = t72;

    // 0x140bc437c: mov r10, rdi
    r10 = v5305;

    // 0x140bc437f: xor r10, r9
    r10 = t73;

    // 0x140bc4382: imul r10, r9
    r10 = t74;

    // 0x140bc4386: mov rcx, r10
    rcx = v5365;

    // 0x140bc4389: shr rcx, 0x3c
    rcx = t75;

    // 0x140bc438d: mov rdx, r10
    rdx = v5365;

    // 0x140bc4390: shr rdx, 0x20
    rdx = t76;

    // 0x140bc4394: shr rdx, cl
    rdx = t77;

    // 0x140bc4397: imul rsi, r8
    rsi = t78;

    // 0x140bc439b: xor rdx, r10
    rdx = t79;

    // 0x140bc439e: imul rdx, r9
    rdx = t80;

    // 0x140bc43a2: xor rsi, rdx
    rsi = t81;

    // 0x140bc43af: mov r9, rdi
    r9 = v5305;

    // 0x140bc43b2: xor r9, r8
    r9 = t82;

    // 0x140bc43b5: imul r9, r8
    r9 = t83;

    // 0x140bc43b9: mov rcx, r9
    rcx = v5427;

    // 0x140bc43bc: shr rcx, 0x3c
    rcx = t84;

    // 0x140bc43c0: mov r10, r9
    r10 = v5427;

    // 0x140bc43c3: shr r10, 0x20
    r10 = t85;

    // 0x140bc43c7: shr r10, cl
    r10 = t86;

    // 0x140bc43d4: xor rcx, rsi
    rcx = t87;

    // 0x140bc43d7: xor r10, r9
    r10 = t88;

    // 0x140bc43da: imul r10, r8
    r10 = t89;

    // 0x140bc43de: xor r10, rdx
    r10 = t90;

    // 0x140bc43eb: xor rsi, r10
    rsi = t91;

    // 0x140bc43ee: or rsi, rcx
    rsi = t92;

    // 0x140bc43fb: xor rdi, r8
    rdi = t93;

    // 0x140bc43fe: imul rdi, r8
    rdi = t94;

    // 0x140bc4402: mov rcx, rdi
    rcx = v5508;

    // 0x140bc4405: shr rcx, 0x3c
    rcx = t95;

    // 0x140bc4409: mov r9, rdi
    r9 = v5508;

    // 0x140bc440c: shr r9, 0x20
    r9 = t96;

    // 0x140bc4410: shr r9, cl
    r9 = t97;

    // 0x140bc4413: xor r9, rdi
    r9 = t98;

    // 0x140bc4416: imul r9, r8
    r9 = t99;

    // 0x140bc441a: xor r9, rdx
    r9 = t100;

    // 0x140bc4427: xor rcx, r9
    rcx = t101;

    // 0x140bc442a: imul rax, r11
    rax = t102;

    // 0x140bc442e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2822;

    // 0x140bc443e: mov r11, rdx
    r11 = v5568;

    // 0x140bc4441: mov r9, qword ptr [rbp - 0x48]
    r9 = v2919;

    // 0x140bc4456: sub rdx, rax
    rdx = t103;

    // 0x140bc4459: imul rdx, rdi
    rdx = v5609;

    // 0x140bc4460: or rcx, rsi
    rcx = t104;

    // 0x140bc4463: setne r8b
    r8 = t105;

    // 0x140bc4478: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3769;

    // 0x140bc447c: xor rdi, rsi
    rdi = v5646;

    // 0x140bc4483: mov rcx, rdi
    rcx = v5657;

    // 0x140bc448a: mov r9, rdi
    r9 = v5657;

    // 0x140bc4491: shr r9, cl
    r9 = v5672;

    // 0x140bc4494: and r8d, r10d
    r8 = t106;

    // 0x140bc4497: and r8d, dword ptr [rbp - 0x20]
    r8 = t107;

    // 0x140bc44b1: add rdx, rax
    rdx = t108;

    // 0x140bc44b4: mov rax, r9
    rax = v5724;

    // 0x140bc44b7: sub rax, rdx
    rax = t109;

    // 0x140bc44c4: add r12, rax
    r12 = t110;

    // 0x140bc44c7: imul r12, r8
    r12 = t111;

    // 0x140bc44d9: mov rsi, r13
    rsi = v5774;

    // 0x140bc44e3: mov rcx, rsi
    rcx = v5787;

    // 0x140bc44ea: mov r9, rsi
    r9 = v5787;

    // 0x140bc44f4: add r12, rdx
    r12 = t112;

    // 0x140bc4508: mov rdx, r13
    rdx = v5774;

    // 0x140bc4512: mov rcx, rdx
    rcx = v5846;

    // 0x140bc4519: mov rsi, rdx
    rsi = v5846;

    // 0x140bc4544: mov rdi, r13
    rdi = v5774;

    // 0x140bc454e: mov rcx, rdi
    rcx = v5913;

    // 0x140bc4555: mov rdx, rdi
    rdx = v5913;

    // 0x140bc4573: mov rdi, r13
    rdi = v5774;

    // 0x140bc457d: mov rcx, rdi
    rcx = v5971;

    // 0x140bc4584: mov r10, rdi
    r10 = v5971;

    // 0x140bc45b5: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3394;

    // 0x140bc45c8: sub r14, r12
    r14 = t113;

    // 0x140bc45d2: imul r14, rdx
    r14 = v6056;

    // 0x140bc45de: mov rax, rdx
    rax = v6095;

    // 0x140bc45eb: mov rdx, r13
    rdx = v5774;

    // 0x140bc45f5: mov rcx, rdx
    rcx = v6110;

    // 0x140bc45fc: mov r8, rdx
    r8 = v6110;

    // 0x140bc4606: mov rdi, qword ptr [rbx]
    rdi = v2710;

    // 0x140bc460d: mov rdi, qword ptr [rbx + 8]
    rdi = v2048;

    // 0x140bc4618: mov rdi, qword ptr [rbx + 0x30]
    rdi = v2050;

    // 0x140bc4623: mov rdi, qword ptr [rbx + 0xf8]
    rdi = v2053;

    // 0x140bc4631: mov rdi, qword ptr [rbx + 0x100]
    rdi = v2055;

    // 0x140bc463c: mov rdi, qword ptr [rbx + 0x150]
    rdi = v2403;

    // 0x140bc464a: mov rdi, qword ptr [rbx + 0x170]
    rdi = v2049;

    // 0x140bc4655: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3448;

    // 0x140bc4659: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3691;

    // 0x140bc4663: mov rdi, rax
    rdi = v6245;

    // 0x140bc4678: sub r8, r12
    r8 = t114;

    // 0x140bc467b: sub r8, r14
    r8 = t115;

    // 0x140bc4688: mov r9, r13
    r9 = v5774;

    // 0x140bc4692: mov rcx, r9
    rcx = v6321;

    // 0x140bc4699: mov rax, r9
    rax = v6321;

    // 0x140bc46ad: add r15, r8
    r15 = t116;

    // 0x140bc46c1: mov r9, r13
    r9 = v5774;

    // 0x140bc46cb: mov rcx, r9
    rcx = v6382;

    // 0x140bc46d2: mov rdx, r9
    rdx = v6382;

    // 0x140bc46f0: mov r8, r13
    r8 = v5774;

    // 0x140bc46fa: mov rcx, r8
    rcx = v6440;

    // 0x140bc4701: mov r9, r8
    r9 = v6440;

    // 0x140bc473c: mov rsi, r13
    rsi = v5774;

    // 0x140bc4746: mov rcx, rsi
    rcx = v6523;

    // 0x140bc474d: mov r9, rsi
    r9 = v6523;

    // 0x140bc4772: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3484;

    // 0x140bc477c: lea rax, [r14 + r15]
    rax = v6077;

    // 0x140bc4780: add rax, r12
    rax = t117;

    // 0x140bc478d: sub rsi, rax
    rsi = t118;

    // 0x140bc4798: imul rsi, r9
    rsi = v6606;

    // 0x140bc47b0: mov rbx, r13
    rbx = v5774;

    // 0x140bc47ba: mov rcx, rbx
    rcx = v6658;

    // 0x140bc47c1: mov r9, rbx
    r9 = v6658;

    // 0x140bc47dc: sub r9, r12
    r9 = t119;

    // 0x140bc47df: sub r9, r14
    r9 = t120;

    // 0x140bc47e2: sub r9, r15
    r9 = v6731;

    // 0x140bc47e5: sub r9, rsi
    r9 = t121;

    // 0x140bc47f2: add rdx, r9
    rdx = t122;

    // 0x140bc47f5: add rax, qword ptr [rbp - 0x10]
    rax = t123;

    // 0x140bc47f9: add rax, rsi
    rax = t124;

    // 0x140bc4806: add r15, rax
    r15 = t125;

    // 0x140bc480d: add r15, rdx
    r15 = v6783;

    // 0x140bc4824: mov r8, qword ptr [rbp - 0x80]
    r8 = v3769;

    // 0x140bc4828: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6152;

    // 0x140bc482f: sub rdx, r8
    rdx = v6838;

    // 0x140bc4838: mov rcx, rax
    rcx = v6850;

    // 0x140bc483b: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5695;

    // 0x140bc4842: or rcx, r10
    rcx = v6859;

    // 0x140bc4845: imul rcx, rdx
    rcx = t126;

    // 0x140bc4849: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6245;

    // 0x140bc484d: mov rsi, rbx
    rsi = v6872;

    // 0x140bc4850: mov r14, qword ptr [rbp - 0x20]
    r14 = v6064;

    // 0x140bc4854: or rsi, r14
    rsi = v6876;

    // 0x140bc4857: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3708;

    // 0x140bc485e: sub rdi, rcx
    rdi = t127;

    // 0x140bc4861: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6191;

    // 0x140bc4865: add rdx, rdi
    rdx = t128;

    // 0x140bc4868: mov r9, rdi
    r9 = v6887;

    // 0x140bc486b: imul rdx, rsi
    rdx = v6897;

    // 0x140bc4880: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2822;

    // 0x140bc4893: or rdi, rsi
    rdi = v6937;

    // 0x140bc4896: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4590;

    // 0x140bc48a1: add rsi, rdi
    rsi = v6939;

    // 0x140bc48a4: add rsi, r9
    rsi = t129;

    // 0x140bc48a7: sub rsi, rdx
    rsi = t130;

    // 0x140bc48aa: add rcx, r8
    rcx = v6868;

    // 0x140bc48ad: add rcx, rdx
    rcx = t131;

    // 0x140bc48b7: mov rdi, r11
    rdi = v6687;

    // 0x140bc48ba: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6614;

    // 0x140bc48be: or rdi, rdx
    rdi = v7008;

    // 0x140bc48c5: imul rsi, rdi
    rsi = v6971;

    // 0x140bc48c9: add rcx, rsi
    rcx = t132;

    // 0x140bc48cc: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x140bc48d9: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6178;

    // 0x140bc48e0: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6165;

    // 0x140bc48e7: sub rcx, rsi
    rcx = t133;

    // 0x140bc48ea: or rax, rdx
    rax = v7008;

    // 0x140bc48f0: or rax, rbx
    rax = v7083;

    // 0x140bc48f3: or rax, r11
    rax = v7090;

    // 0x140bc48f6: or rax, r10
    rax = t134;

    // 0x140bc48f9: mov rbx, r10
    rbx = v6859;

    // 0x140bc48fc: imul rcx, rax
    rcx = t135;

    // 0x140bc4900: add rcx, rsi
    rcx = t136;

    // 0x140bc4912: mov rdx, r13
    rdx = v5774;

    // 0x140bc491b: mov rcx, r13
    rcx = v5774;

    // 0x140bc4928: or rdx, rsi
    rdx = v7172;

    // 0x140bc4932: or rcx, rdx
    rcx = v7181;

    // 0x140bc4935: mov r15, qword ptr [rbp - 0x40]
    r15 = v6816;

    // 0x140bc494d: or rsi, rdi
    rsi = v7211;

    // 0x140bc4958: lea r14, [rdx + rcx]
    r14 = v7195;

    // 0x140bc4968: imul r13, rax
    r13 = t137;

    // 0x140bc496c: add r13, rdx
    r13 = t138;

    // 0x140bc497e: mov r11, r8
    r11 = v6836;

    // 0x140bc4981: mov rdi, r8
    rdi = v6836;

    // 0x140bc4984: xor rdi, rsi
    rdi = v7313;

    // 0x140bc498b: mov rcx, rdi
    rcx = v7326;

    // 0x140bc4992: mov r8, rdi
    r8 = v7326;

    // 0x140bc49a9: mov r9, r11
    r9 = v7315;

    // 0x140bc49ac: xor r9, rdi
    r9 = v7362;

    // 0x140bc49b3: mov rcx, r9
    rcx = v7373;

    // 0x140bc49ba: mov r10, r9
    r10 = v7373;

    // 0x140bc49f1: mov rcx, r11
    rcx = v7315;

    // 0x140bc49f4: mov r9, qword ptr [rbp - 0x88]
    r9 = v2805;

    // 0x140bc49fb: sub rcx, r9
    rcx = t139;

    // 0x140bc49fe: imul rcx, qword ptr [rbp - 8]
    rcx = v7445;

    // 0x140bc4a03: sub rdi, r9
    rdi = t140;

    // 0x140bc4a06: sub rdi, rcx
    rdi = t141;

    // 0x140bc4a13: add r8, rdi
    r8 = t142;

    // 0x140bc4a16: mov r10, rbx
    r10 = v7111;

    // 0x140bc4a19: imul r8, rbx
    r8 = t143;

    // 0x140bc4a1d: add r8, rcx
    r8 = t144;

    // 0x140bc4a20: lea rcx, [r8 + r9]
    rcx = t145;

    // 0x140bc4a24: imul r9, rsi
    r9 = t146;

    // 0x140bc4a28: sub r9, r8
    r9 = t147;

    // 0x140bc4a2b: neg r8
    r8 = t148;

    // 0x140bc4a2e: mov rsi, r8
    rsi = v7511;

    // 0x140bc4a31: mov r13, qword ptr [rbp - 0x20]
    r13 = v6064;

    // 0x140bc4a35: imul rsi, r13
    rsi = v7519;

    // 0x140bc4a39: add rcx, rsi
    rcx = t149;

    // 0x140bc4a3c: sub r9, rsi
    r9 = t150;

    // 0x140bc4a3f: sub r8, rsi
    r8 = t151;

    // 0x140bc4a42: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6245;

    // 0x140bc4a4a: add rcx, r9
    rcx = v7527;

    // 0x140bc4a4d: sub r8, r9
    r8 = v7543;

    // 0x140bc4a50: mov r9, qword ptr [rbp - 0x68]
    r9 = v7010;

    // 0x140bc4a54: imul r8, r9
    r8 = v7565;

    // 0x140bc4a58: add r8, rcx
    r8 = t152;

    // 0x140bc4a63: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3364;

    // 0x140bc4a6a: or rcx, r15
    rcx = v7204;

    // 0x140bc4a6d: or rcx, rbx
    rcx = v7551;

    // 0x140bc4a70: mov rsi, r11
    rsi = v7315;

    // 0x140bc4a73: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4223;

    // 0x140bc4a7e: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4886;

    // 0x140bc4a88: sub r8, rsi
    r8 = v7632;

    // 0x140bc4a8b: imul r8, r9
    r8 = v7640;

    // 0x140bc4a8f: add r8, rsi
    r8 = v7648;

    // 0x140bc4aaa: mov r9, qword ptr [rbp - 0x30]
    r9 = v6191;

    // 0x140bc4aae: lea rsi, [rdx + r9]
    rsi = t153;

    // 0x140bc4ab2: and rdx, r9
    rdx = t154;

    // 0x140bc4ab5: mov rdi, rsi
    rdi = v7690;

    // 0x140bc4ab8: sub rsi, rdx
    rsi = t155;

    // 0x140bc4ac5: and rdi, rdx
    rdi = t156;

    // 0x140bc4ac8: mov r8, r9
    r8 = v7688;

    // 0x140bc4acb: mov r11, r9
    r11 = v7688;

    // 0x140bc4ace: shr r8, 0x25
    r8 = t157;

    // 0x140bc4ad8: and r9d, r8d
    r9 = t158;

    // 0x140bc4ade: adc r14d, r8d
    r14 = t159;

    // 0x140bc4ae1: and rsi, rdx
    rsi = t160;

    // 0x140bc4ae7: sbb r14d, r9d
    r14 = t161;

    // 0x140bc4aea: shl r14, 0x25
    r14 = t162;

    // 0x140bc4aee: or r14, rsi
    r14 = t163;

    // 0x140bc4af1: mov rcx, r11
    rcx = v7720;

    // 0x140bc4af4: sub rcx, r14
    rcx = t164;

    // 0x140bc4af7: imul rcx, rax
    rcx = t165;

    // 0x140bc4afb: add rcx, r14
    rcx = t166;

    // 0x140bc4b10: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2822;

    // 0x140bc4b17: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v6204;

    // 0x140bc4b1e: sub rsi, rcx
    rsi = t167;

    // 0x140bc4b2b: add rdx, rsi
    rdx = t168;

    // 0x140bc4b3b: imul rdx, rax
    rdx = t169;

    // 0x140bc4b3f: add rsi, rdx
    rsi = t170;

    // 0x140bc4b57: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6217;

    // 0x140bc4b5b: sub rsi, rcx
    rsi = t171;

    // 0x140bc4b68: add rdx, rsi
    rdx = t172;

    // 0x140bc4b6b: imul rdx, rax
    rdx = t173;

    // 0x140bc4b7c: add rax, rdx
    rax = t174;

    // 0x140bc4b91: mov r9, qword ptr [rbp - 0x10]
    r9 = v6139;

    // 0x140bc4b98: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5283;

    // 0x140bc4b9f: imul rax, r8
    rax = t175;

    // 0x140bc4ba3: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5724;

    // 0x140bc4ba7: sub rdx, rax
    rdx = t176;

    // 0x140bc4bb4: add rcx, rdx
    rcx = t177;

    // 0x140bc4bb7: imul rcx, r10
    rcx = t178;

    // 0x140bc4bbb: add rcx, rax
    rcx = t179;

    // 0x140bc4bbe: mov rax, qword ptr [rbp - 0x58]
    rax = v6276;

    // 0x140bc4bc2: sub rax, rcx
    rax = t180;

    // 0x140bc4bcf: add rdx, rax
    rdx = t181;

    // 0x140bc4bdc: imul rax, r8
    rax = t182;

    // 0x140bc4be0: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3566;

    // 0x140bc4be7: add rax, rsi
    rax = t183;

    // 0x140bc4bea: sub rsi, rcx
    rsi = t184;

    // 0x140bc4bed: add rsi, qword ptr [rbp - 0x38]
    rsi = t185;

    // 0x140bc4bf5: sub rsi, rdx
    rsi = v8054;

    // 0x140bc4c02: add rdi, rsi
    rdi = t186;

    // 0x140bc4c05: add rcx, r9
    rcx = t187;

    // 0x140bc4c08: add rcx, rdx
    rcx = v8084;

    // 0x140bc4c15: add rdx, rcx
    rdx = t188;

    // 0x140bc4c18: mov r15, qword ptr [rbp - 0xb0]
    r15 = v6687;

    // 0x140bc4c23: add rdx, rdi
    rdx = v8102;

    // 0x140bc4c3b: add rcx, qword ptr [rbp - 0xf0]
    rcx = t189;

    // 0x140bc4c54: imul rcx, r8
    rcx = t190;

    // 0x140bc4c62: add rdx, rcx
    rdx = t191;

    // 0x140bc4c65: imul rdx, qword ptr [rbp - 8]
    rdx = v8172;

    // 0x140bc4c6a: sub rcx, rdx
    rcx = t192;

    // 0x140bc4c77: lea rdi, [rcx + rsi]
    rdi = t193;

    // 0x140bc4c7b: imul rdi, r10
    rdi = t194;

    // 0x140bc4c7f: sub rcx, rdi
    rcx = t195;

    // 0x140bc4c8c: add r8, rcx
    r8 = t196;

    // 0x140bc4c8f: imul r8, r13
    r8 = v8210;

    // 0x140bc4c93: sub rcx, r8
    rcx = t197;

    // 0x140bc4c96: add rsi, rcx
    rsi = t198;

    // 0x140bc4c9d: sub rcx, rsi
    rcx = v8222;

    // 0x140bc4caa: add r9, rcx
    r9 = t199;

    // 0x140bc4cad: imul r9, qword ptr [rbp - 0x18]
    r9 = v8252;

    // 0x140bc4cb2: sub rcx, r9
    rcx = t200;

    // 0x140bc4cbf: add r10, rcx
    r10 = t201;

    // 0x140bc4cc6: add rax, rdx
    rax = t202;

    // 0x140bc4cc9: add rax, rdi
    rax = t203;

    // 0x140bc4ccc: add rax, r8
    rax = t204;

    // 0x140bc4ccf: add rax, rsi
    rax = v8302;

    // 0x140bc4cd2: add rax, r9
    rax = t205;

    // 0x140bc4cd5: add rax, r10
    rax = v8318;

    // 0x140bc4ce2: add rcx, rax
    rcx = t206;

    // 0x140bc4ce5: add rcx, qword ptr [rbp - 0xb8]
    rcx = t207;

    // 0x140bc4cf3: pop rbp
    rbp = v2057;

    // 0x14042d500: mov rsp, r12
    rsp = v7040;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7032;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7117;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7294;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7579;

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
    rax = v7660;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7815;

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
    rbx = v7879;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7941;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042d510: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t208;
    *(uint8_t*)0x7fff001fee4e = t209;
    *(uint8_t*)0x7fff001fee4d = t210;
    *(uint8_t*)0x7fff001fee4c = t211;
    *(uint8_t*)0x7fff001fee4b = t212;
    *(uint8_t*)0x7fff001fee4a = t213;
    *(uint8_t*)0x7fff001fee49 = t214;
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
    *(uint8_t*)0x7fff001fee77 = t215;
    *(uint8_t*)0x7fff001fee76 = t216;
    *(uint8_t*)0x7fff001fee75 = t217;
    *(uint8_t*)0x7fff001fee74 = t218;
    *(uint8_t*)0x7fff001fee73 = t219;
    *(uint8_t*)0x7fff001fee72 = t220;
    *(uint8_t*)0x7fff001fee71 = t221;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t222;
    *(uint8_t*)0x7fff001fee96 = t223;
    *(uint8_t*)0x7fff001fee95 = t224;
    *(uint8_t*)0x7fff001fee94 = t225;
    *(uint8_t*)0x7fff001fee93 = t226;
    *(uint8_t*)0x7fff001fee92 = t227;
    *(uint8_t*)0x7fff001fee91 = t228;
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
    *(uint8_t*)0x7fff001feecf = t229;
    *(uint8_t*)0x7fff001feece = t230;
    *(uint8_t*)0x7fff001feecd = t231;
    *(uint8_t*)0x7fff001feecc = t232;
    *(uint8_t*)0x7fff001feecb = t233;
    *(uint8_t*)0x7fff001feeca = t234;
    *(uint8_t*)0x7fff001feec9 = t235;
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
    *(uint8_t*)0x7fff001fee27 = t236;
    *(uint8_t*)0x7fff001fee26 = t237;
    *(uint8_t*)0x7fff001fee25 = t238;
    *(uint8_t*)0x7fff001fee24 = t239;
    *(uint8_t*)0x7fff001fee23 = t240;
    *(uint8_t*)0x7fff001fee22 = t241;
    *(uint8_t*)0x7fff001fee21 = t242;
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
    *(uint8_t*)0x7fff001fef2f = t243;
    *(uint8_t*)0x7fff001fef2e = t244;
    *(uint8_t*)0x7fff001fef2d = t245;
    *(uint8_t*)0x7fff001fef2c = t246;
    *(uint8_t*)0x7fff001fef2b = t247;
    *(uint8_t*)0x7fff001fef2a = t248;
    *(uint8_t*)0x7fff001fef29 = t249;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t250;
    *(uint8_t*)0x7fff001fef3e = t251;
    *(uint8_t*)0x7fff001fef3d = t252;
    *(uint8_t*)0x7fff001fef3c = t253;
    *(uint8_t*)0x7fff001fef3b = t254;
    *(uint8_t*)0x7fff001fef3a = t255;
    *(uint8_t*)0x7fff001fef39 = t256;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t257;
    *(uint8_t*)0x7fff001fef46 = t258;
    *(uint8_t*)0x7fff001fef45 = t259;
    *(uint8_t*)0x7fff001fef44 = t260;
    *(uint8_t*)0x7fff001fef43 = t261;
    *(uint8_t*)0x7fff001fef42 = t262;
    *(uint8_t*)0x7fff001fef41 = t263;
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
    *(uint8_t*)0x7fff001fef67 = t264;
    *(uint8_t*)0x7fff001fef66 = t265;
    *(uint8_t*)0x7fff001fef65 = t266;
    *(uint8_t*)0x7fff001fef64 = t267;
    *(uint8_t*)0x7fff001fef63 = t268;
    *(uint8_t*)0x7fff001fef62 = t269;
    *(uint8_t*)0x7fff001fef61 = t270;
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
    *(uint8_t*)0x7fff001fef97 = t271;
    *(uint8_t*)0x7fff001fef96 = t272;
    *(uint8_t*)0x7fff001fef95 = t273;
    *(uint8_t*)0x7fff001fef94 = t274;
    *(uint8_t*)0x7fff001fef93 = t275;
    *(uint8_t*)0x7fff001fef92 = t276;
    *(uint8_t*)0x7fff001fef91 = t277;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t278;
    *(uint8_t*)0x7fff001fef9e = t279;
    *(uint8_t*)0x7fff001fef9d = t280;
    *(uint8_t*)0x7fff001fef9c = t281;
    *(uint8_t*)0x7fff001fef9b = t282;
    *(uint8_t*)0x7fff001fef9a = t283;
    *(uint8_t*)0x7fff001fef99 = t284;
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
    *(uint8_t*)0x7fff001fefb7 = t285;
    *(uint8_t*)0x7fff001fefb6 = t286;
    *(uint8_t*)0x7fff001fefb5 = t287;
    *(uint8_t*)0x7fff001fefb4 = t288;
    *(uint8_t*)0x7fff001fefb3 = t289;
    *(uint8_t*)0x7fff001fefb2 = t290;
    *(uint8_t*)0x7fff001fefb1 = t291;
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

    // 0x1403b2dcd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f1753: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f1764: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140bc3bfa: push rbp
    *(uint8_t*)0x7fff001fee37 = t264;
    *(uint8_t*)0x7fff001fee36 = t265;
    *(uint8_t*)0x7fff001fee35 = t266;
    *(uint8_t*)0x7fff001fee34 = t267;
    *(uint8_t*)0x7fff001fee33 = t268;
    *(uint8_t*)0x7fff001fee32 = t269;
    *(uint8_t*)0x7fff001fee31 = t270;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bc3c08: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x140bc3c14: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t292;
    *(uint8_t*)0x7fff001fedae = t293;
    *(uint8_t*)0x7fff001fedad = t294;
    *(uint8_t*)0x7fff001fedac = t295;
    *(uint8_t*)0x7fff001fedab = t296;
    *(uint8_t*)0x7fff001fedaa = t297;
    *(uint8_t*)0x7fff001feda9 = t298;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x140bc3c50: cmp rsi, rdx
    *(bytes<0>*)<sym> = t299;

    // 0x140bc3c53: adc ecx, 0
    *(bytes<0>*)<sym> = t300;

    // 0x140bc3c6a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xaf59af803f3ee779;

    // 0x140bc3c7d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xaf59af803f3ee77a;

    // 0x140bc3d18: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc3d4d: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3064;

    // 0x140bc3d5d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc3d8f: mov dword ptr [rbp - 0x50], r13d
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x140bc3da7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc3db2: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x140bc3dd8: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2919;

    // 0x140bc3deb: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x508a9ee7da00348d;

    // 0x140bc3df2: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3364;

    // 0x140bc3e05: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x508a9ee7da00348e;

    // 0x140bc3e0f: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3394;

    // 0x140bc3e3a: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t301;
    *(uint8_t*)0x7fff001fee0e = t302;
    *(uint8_t*)0x7fff001fee0d = t303;
    *(uint8_t*)0x7fff001fee0c = t304;
    *(uint8_t*)0x7fff001fee0b = t305;
    *(uint8_t*)0x7fff001fee0a = t306;
    *(uint8_t*)0x7fff001fee09 = t307;
    *(uint64_t*)0x7fff001fee08 = v3448;

    // 0x140bc3e4a: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x36328e1eb7c021b8;

    // 0x140bc3e54: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3484;

    // 0x140bc3e62: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0xd6;
    *(uint8_t*)0x7fff001fedbe = 0x24;
    *(uint8_t*)0x7fff001fedbd = 0x47;
    *(uint8_t*)0x7fff001fedbc = 0x3;
    *(uint8_t*)0x7fff001fedbb = 0x82;
    *(uint8_t*)0x7fff001fedba = 0x8a;
    *(uint8_t*)0x7fff001fedb9 = 0x3e;
    *(uint64_t*)0x7fff001fedb8 = v2822;

    // 0x140bc3e9a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3566;

    // 0x140bc3ede: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3645;

    // 0x140bc3efd: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t308;
    *(uint8_t*)0x7fff001fedde = t309;
    *(uint8_t*)0x7fff001feddd = t310;
    *(uint8_t*)0x7fff001feddc = t311;
    *(uint8_t*)0x7fff001feddb = t312;
    *(uint8_t*)0x7fff001fedda = t313;
    *(uint8_t*)0x7fff001fedd9 = t314;
    *(uint64_t*)0x7fff001fedd8 = v3691;

    // 0x140bc3f07: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3708;

    // 0x140bc3f15: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3731;

    // 0x140bc3f1c: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3750;

    // 0x140bc3f77: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc3f7d: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x21f5952;

    // 0x140bc3fe6: cmp qword ptr [rbp - 0x60], r10
    *(bytes<0>*)<sym> = v3645;

    // 0x140bc3ff3: cmp r10, rbx
    *(bytes<0>*)<sym> = v3773;

    // 0x140bc4004: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x11d27909;

    // 0x140bc400f: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc4019: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc403c: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x4;
    *(uint8_t*)0x7fff001fedd6 = 0x74;
    *(uint8_t*)0x7fff001fedd5 = 0x9e;
    *(uint8_t*)0x7fff001fedd4 = 0x42;
    *(uint8_t*)0x7fff001fedd3 = 0x42;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0x59;
    *(uint64_t*)0x7fff001fedd0 = v4223;

    // 0x140bc4054: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4266;

    // 0x140bc4069: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3769;

    // 0x140bc40b6: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4365;

    // 0x140bc40ea: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc40f4: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc4131: cmp rbx, rsi
    *(bytes<0>*)<sym> = v4351;

    // 0x140bc4137: cmp r8, rsi
    *(bytes<0>*)<sym> = v4382;

    // 0x140bc4177: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4590;

    // 0x140bc418f: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc41a1: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc41a9: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc41ae: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc41e1: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0xaf;
    *(uint8_t*)0x7fff001fed56 = 0x80;
    *(uint8_t*)0x7fff001fed55 = 0x68;
    *(uint8_t*)0x7fff001fed54 = 0x9b;
    *(uint8_t*)0x7fff001fed53 = 0x3e;
    *(uint8_t*)0x7fff001fed52 = 0xaf;
    *(uint8_t*)0x7fff001fed51 = 0xcd;
    *(uint64_t*)0x7fff001fed50 = v4886;

    // 0x140bc42d5: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t315;
    *(uint8_t*)0x7fff001fed46 = t316;
    *(uint8_t*)0x7fff001fed45 = t317;
    *(uint8_t*)0x7fff001fed44 = t318;
    *(uint8_t*)0x7fff001fed43 = t319;
    *(uint8_t*)0x7fff001fed42 = t320;
    *(uint8_t*)0x7fff001fed41 = t321;
    *(uint64_t*)0x7fff001fed40 = v5166;

    // 0x140bc432b: cmp r9, rcx
    *(bytes<0>*)<sym> = t322;

    // 0x140bc4336: and ecx, esi
    *(bytes<0>*)<sym> = t323;

    // 0x140bc433b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t324;
    *(uint8_t*)0x7fff001fed5e = t325;
    *(uint8_t*)0x7fff001fed5d = t326;
    *(uint8_t*)0x7fff001fed5c = t327;
    *(uint8_t*)0x7fff001fed5b = t328;
    *(uint8_t*)0x7fff001fed5a = t329;
    *(uint8_t*)0x7fff001fed59 = t330;
    *(uint64_t*)0x7fff001fed58 = v5283;

    // 0x140bc4448: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5589;

    // 0x140bc4494: and r8d, r10d
    *(bytes<0>*)<sym> = t331;

    // 0x140bc4497: and r8d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t332;

    // 0x140bc449b: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t333;
    *(uint8_t*)0x7fff001fed8e = t334;
    *(uint8_t*)0x7fff001fed8d = t335;
    *(uint8_t*)0x7fff001fed8c = t336;
    *(uint8_t*)0x7fff001fed8b = t337;
    *(uint8_t*)0x7fff001fed8a = t338;
    *(uint8_t*)0x7fff001fed89 = t339;
    *(uint64_t*)0x7fff001fed88 = v5695;

    // 0x140bc44ad: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x8f;
    *(uint8_t*)0x7fff001fede6 = 0xab;
    *(uint8_t*)0x7fff001fede5 = 0xd9;
    *(uint8_t*)0x7fff001fede4 = 0x92;
    *(uint8_t*)0x7fff001fede3 = 0xc9;
    *(uint8_t*)0x7fff001fede2 = 0xf;
    *(uint8_t*)0x7fff001fede1 = 0xe6;
    *(uint64_t*)0x7fff001fede0 = v5724;

    // 0x140bc45ce: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6064;

    // 0x140bc4609: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0xd6;
    *(uint8_t*)0x7fff001fee26 = 0x8a;
    *(uint8_t*)0x7fff001fee25 = 0xce;
    *(uint8_t*)0x7fff001fee24 = 0xc;
    *(uint8_t*)0x7fff001fee23 = 0xfd;
    *(uint8_t*)0x7fff001fee22 = 0x6;
    *(uint8_t*)0x7fff001fee21 = 0x45;
    *(uint64_t*)0x7fff001fee20 = v6139;

    // 0x140bc4611: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t340;
    *(uint8_t*)0x7fff001feda6 = t341;
    *(uint8_t*)0x7fff001feda5 = t342;
    *(uint8_t*)0x7fff001feda4 = t343;
    *(uint8_t*)0x7fff001feda3 = t344;
    *(uint8_t*)0x7fff001feda2 = t345;
    *(uint8_t*)0x7fff001feda1 = t346;
    *(uint64_t*)0x7fff001feda0 = v6152;

    // 0x140bc461c: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t347;
    *(uint8_t*)0x7fff001fed96 = t348;
    *(uint8_t*)0x7fff001fed95 = t349;
    *(uint8_t*)0x7fff001fed94 = t350;
    *(uint8_t*)0x7fff001fed93 = t351;
    *(uint8_t*)0x7fff001fed92 = t352;
    *(uint8_t*)0x7fff001fed91 = t353;
    *(uint64_t*)0x7fff001fed90 = v6165;

    // 0x140bc462a: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t354;
    *(uint8_t*)0x7fff001fed9e = t355;
    *(uint8_t*)0x7fff001fed9d = t356;
    *(uint8_t*)0x7fff001fed9c = t357;
    *(uint8_t*)0x7fff001fed9b = t358;
    *(uint8_t*)0x7fff001fed9a = t359;
    *(uint8_t*)0x7fff001fed99 = t360;
    *(uint64_t*)0x7fff001fed98 = v6178;

    // 0x140bc4638: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t361;
    *(uint8_t*)0x7fff001fee06 = t362;
    *(uint8_t*)0x7fff001fee05 = t363;
    *(uint8_t*)0x7fff001fee04 = t364;
    *(uint8_t*)0x7fff001fee03 = t365;
    *(uint8_t*)0x7fff001fee02 = t366;
    *(uint8_t*)0x7fff001fee01 = t367;
    *(uint64_t*)0x7fff001fee00 = v6191;

    // 0x140bc4643: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t368;
    *(uint8_t*)0x7fff001fed6e = t369;
    *(uint8_t*)0x7fff001fed6d = t370;
    *(uint8_t*)0x7fff001fed6c = t371;
    *(uint8_t*)0x7fff001fed6b = t372;
    *(uint8_t*)0x7fff001fed6a = t373;
    *(uint8_t*)0x7fff001fed69 = t374;
    *(uint64_t*)0x7fff001fed68 = v6204;

    // 0x140bc4651: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t375;
    *(uint8_t*)0x7fff001fedee = t376;
    *(uint8_t*)0x7fff001feded = t377;
    *(uint8_t*)0x7fff001fedec = t378;
    *(uint8_t*)0x7fff001fedeb = t379;
    *(uint8_t*)0x7fff001fedea = t380;
    *(uint8_t*)0x7fff001fede9 = t381;
    *(uint64_t*)0x7fff001fede8 = v6217;

    // 0x140bc465d: mov qword ptr [rdi + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0xaf;
    *(uint8_t*)0x7fff001ff00e = 0x80;
    *(uint8_t*)0x7fff001ff00d = 0x68;
    *(uint8_t*)0x7fff001ff00c = 0x9b;
    *(uint8_t*)0x7fff001ff00b = 0x3e;
    *(uint8_t*)0x7fff001ff00a = 0xaf;
    *(uint8_t*)0x7fff001ff009 = 0xcd;
    *(uint64_t*)0x7fff001ff008 = v4918;

    // 0x140bc4666: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6245;

    // 0x140bc4674: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xbe;
    *(uint8_t*)0x7fff001fedde = 0xea;
    *(uint8_t*)0x7fff001feddd = 0x83;
    *(uint8_t*)0x7fff001feddc = 0xc8;
    *(uint8_t*)0x7fff001feddb = 0x1;
    *(uint8_t*)0x7fff001fedda = 0x4e;
    *(uint8_t*)0x7fff001fedd9 = 0x60;
    *(uint64_t*)0x7fff001fedd8 = v6276;

    // 0x140bc4794: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6614;

    // 0x140bc47d8: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xe8;
    *(uint8_t*)0x7fff001fedfe = 0xa1;
    *(uint8_t*)0x7fff001fedfd = 0x1f;
    *(uint8_t*)0x7fff001fedfc = 0xf6;
    *(uint8_t*)0x7fff001fedfb = 0x24;
    *(uint8_t*)0x7fff001fedfa = 0xb3;
    *(uint8_t*)0x7fff001fedf9 = 0x58;
    *(uint64_t*)0x7fff001fedf8 = v6705;

    // 0x140bc4810: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t382;
    *(uint8_t*)0x7fff001fed7e = t383;
    *(uint8_t*)0x7fff001fed7d = t384;
    *(uint8_t*)0x7fff001fed7c = t385;
    *(uint8_t*)0x7fff001fed7b = t386;
    *(uint8_t*)0x7fff001fed7a = t387;
    *(uint8_t*)0x7fff001fed79 = t388;
    *(uint64_t*)0x7fff001fed78 = v6795;

    // 0x140bc481d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6816;

    // 0x140bc48b0: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6687;

    // 0x140bc48c1: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7010;

    // 0x140bc48d0: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t382;
    *(uint8_t*)0x7fff001fee46 = t383;
    *(uint8_t*)0x7fff001fee45 = t384;
    *(uint8_t*)0x7fff001fee44 = t385;
    *(uint8_t*)0x7fff001fee43 = t386;
    *(uint8_t*)0x7fff001fee42 = t387;
    *(uint8_t*)0x7fff001fee41 = t388;
    *(uint64_t*)0x7fff001fee40 = v6795;

    // 0x140bc48d4: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t389;
    *(uint8_t*)0x7fff001fee4e = t390;
    *(uint8_t*)0x7fff001fee4d = t391;
    *(uint8_t*)0x7fff001fee4c = t392;
    *(uint8_t*)0x7fff001fee4b = t393;
    *(uint8_t*)0x7fff001fee4a = t394;
    *(uint8_t*)0x7fff001fee49 = t395;
    *(uint64_t*)0x7fff001fee48 = v7032;

    // 0x140bc4903: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t396;
    *(uint8_t*)0x7fff001fee76 = t397;
    *(uint8_t*)0x7fff001fee75 = t398;
    *(uint8_t*)0x7fff001fee74 = t399;
    *(uint8_t*)0x7fff001fee73 = t400;
    *(uint8_t*)0x7fff001fee72 = t401;
    *(uint8_t*)0x7fff001fee71 = t402;
    *(uint64_t*)0x7fff001fee70 = v7117;

    // 0x140bc4952: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc496f: mov qword ptr [r12 + 0x48], r13
    *(uint8_t*)0x7fff001fee8f = t403;
    *(uint8_t*)0x7fff001fee8e = t404;
    *(uint8_t*)0x7fff001fee8d = t405;
    *(uint8_t*)0x7fff001fee8c = t406;
    *(uint8_t*)0x7fff001fee8b = t407;
    *(uint8_t*)0x7fff001fee8a = t408;
    *(uint8_t*)0x7fff001fee89 = t409;
    *(uint64_t*)0x7fff001fee88 = v7294;

    // 0x140bc4a5b: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t410;
    *(uint8_t*)0x7fff001feece = t411;
    *(uint8_t*)0x7fff001feecd = t412;
    *(uint8_t*)0x7fff001feecc = t413;
    *(uint8_t*)0x7fff001feecb = t414;
    *(uint8_t*)0x7fff001feeca = t415;
    *(uint8_t*)0x7fff001feec9 = t416;
    *(uint64_t*)0x7fff001feec8 = v7579;

    // 0x140bc4a95: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0xaf;
    *(uint8_t*)0x7fff001fef36 = 0x80;
    *(uint8_t*)0x7fff001fef35 = 0x68;
    *(uint8_t*)0x7fff001fef34 = 0x9b;
    *(uint8_t*)0x7fff001fef33 = 0x3e;
    *(uint8_t*)0x7fff001fef32 = 0xaf;
    *(uint8_t*)0x7fff001fef31 = 0xcd;
    *(uint64_t*)0x7fff001fef30 = v7660;

    // 0x140bc4ad8: and r9d, r8d
    *(bytes<0>*)<sym> = t417;

    // 0x140bc4adb: cmp rdi, rcx
    *(bytes<0>*)<sym> = t418;

    // 0x140bc4ade: adc r14d, r8d
    *(bytes<0>*)<sym> = t419;

    // 0x140bc4ae4: cmp rdi, rsi
    *(bytes<0>*)<sym> = t420;

    // 0x140bc4ae7: sbb r14d, r9d
    *(bytes<0>*)<sym> = t421;

    // 0x140bc4afe: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t422;
    *(uint8_t*)0x7fff001fef46 = t423;
    *(uint8_t*)0x7fff001fef45 = t424;
    *(uint8_t*)0x7fff001fef44 = t425;
    *(uint8_t*)0x7fff001fef43 = t426;
    *(uint8_t*)0x7fff001fef42 = t427;
    *(uint8_t*)0x7fff001fef41 = t428;
    *(uint64_t*)0x7fff001fef40 = v7815;

    // 0x140bc4b42: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t429;
    *(uint8_t*)0x7fff001fef96 = t430;
    *(uint8_t*)0x7fff001fef95 = t431;
    *(uint8_t*)0x7fff001fef94 = t432;
    *(uint8_t*)0x7fff001fef93 = t433;
    *(uint8_t*)0x7fff001fef92 = t434;
    *(uint8_t*)0x7fff001fef91 = t435;
    *(uint64_t*)0x7fff001fef90 = v7879;

    // 0x140bc4b7f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t436;
    *(uint8_t*)0x7fff001fefb6 = t437;
    *(uint8_t*)0x7fff001fefb5 = t438;
    *(uint8_t*)0x7fff001fefb4 = t439;
    *(uint8_t*)0x7fff001fefb3 = t440;
    *(uint8_t*)0x7fff001fefb2 = t441;
    *(uint8_t*)0x7fff001fefb1 = t442;
    *(uint64_t*)0x7fff001fefb0 = v7941;

    // 0x140bc4c26: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t443;
    *(uint8_t*)0x7fff001fefde = t444;
    *(uint8_t*)0x7fff001fefdd = t445;
    *(uint8_t*)0x7fff001fefdc = t446;
    *(uint8_t*)0x7fff001fefdb = t447;
    *(uint8_t*)0x7fff001fefda = t448;
    *(uint8_t*)0x7fff001fefd9 = t449;
    *(uint64_t*)0x7fff001fefd8 = v8116;

    // 0x140bc4c42: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t450;
    *(uint8_t*)0x7fff001fefe6 = t451;
    *(uint8_t*)0x7fff001fefe5 = t452;
    *(uint8_t*)0x7fff001fefe4 = t453;
    *(uint8_t*)0x7fff001fefe3 = t454;
    *(uint8_t*)0x7fff001fefe2 = t455;
    *(uint8_t*)0x7fff001fefe1 = t456;
    *(uint64_t*)0x7fff001fefe0 = v8145;

    // 0x14042d503: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xd5;
    *(uint64_t*)0x7fff001fee38 = 0x14042d508;

    // 0x14042d510: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xd5;
    *(uint64_t*)0x7fff001feff8 = 0x14042d514;

    // 0xaf80689b3eafe367: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = 0x4e;
```
