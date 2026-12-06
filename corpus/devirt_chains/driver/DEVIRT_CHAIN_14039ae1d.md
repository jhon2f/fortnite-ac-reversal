# Devirtualized pseudocode — chain driver_14039ae1d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039ae1d` |
| seed | `0x1e8e6144a6ce7682` |
| insns_emulated | `3408` |
| expected_insns | `1049` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x11f2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 999 |
| raw mem_writes | 5755 |
| stmts after lifting | 2244 |
| constant-only writes before fold | 1094 |
| constant-only writes after fold  | 1094 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 549 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.65 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x11f4
```

## CSE common sub-expressions

```
    t1 = (v2861 + v2844)
    t2 = (v2911 - v2901)
    t3 = (v2921 + v2913)
    t4 = (v2933 + v2901)
    t5 = (0x10 + v2931)
    t6 = (v3190 & v3188)
    t7 = (v3175 >> 0x21)
    t8 = zext<?>(v3223)
    t9 = (v3224 << 0x21)
   t10 = (v3192 + v3241)
   t11 = (v3249 - v2971)
   t12 = (v3257 + v3232)
   t13 = (v3296 - v3273)
   t14 = (v3312 + v3273)
   t15 = (v3320 + v3328)
   t16 = (v4001 & v3997)
   t17 = zext<?>(v4032)
   t18 = zext<?>(v4035)
   t19 = (v4043 >> 0x27)
   t20 = zext<?>(v4144)
   t21 = (v4157 >> 0x19)
   t22 = zext<?>(v4182)
   t23 = zext<?>(v4190)
   t24 = (v4198 >> 0x1a)
   t25 = zext<?>(v4227)
   t26 = zext<?>(v4230)
   t27 = zext<?>(v4282)
   t28 = zext<?>(v4306)
   t29 = (v4298 << 0x1a)
   t30 = (v4191 | v4314)
   t31 = (v4351 >> 0x33)
   t32 = (v4030 >> 0x34)
   t33 = concat(0x0, (((~(v4390) & ~(v4394)) == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v4429)
   t35 = zext<?>(v4508)
   t36 = zext<?>(v4517)
   t37 = (v4534 & v4321)
   t38 = (v4526 << 0x34)
   t39 = (v4536 | v4543)
   t40 = (v4586 + v4550)
   t41 = (v4586 + v3012)
   t42 = (v4602 - v4598)
   t43 = (v4598 + v4576)
   t44 = (v4626 + v4618)
   t45 = (v4652 ^ v4648)
   t46 = (v4654 * v4648)
   t47 = (v4665 >> 0x3c)
   t48 = (v4674 >> 0x20)
   t49 = (v4676 >> (zext<64>(extract<7:0>(v4667)) & 0x3f))
   t50 = (v4683 ^ v4661)
   t51 = (v4699 ^ v4697)
   t52 = (v4701 * v4697)
   t53 = (v4712 >> 0x3c)
   t54 = (v4721 >> 0x20)
   t55 = (v4723 >> (zext<64>(extract<7:0>(v4714)) & 0x3f))
   t56 = (v4690 * v4648)
   t57 = (v4730 ^ v4708)
   t58 = (v4741 * v4697)
   t59 = (v4748 ^ v4737)
   t60 = (v4761 ^ v4759)
   t61 = (v4765 * v4759)
   t62 = (v4776 >> 0x3c)
   t63 = (v4785 >> 0x20)
   t64 = (v4787 >> (zext<64>(extract<7:0>(v4778)) & 0x3f))
   t65 = (v4801 + v4752)
   t66 = (v4794 ^ v4772)
   t67 = (v4811 * v4759)
   t68 = (v4818 ^ v4737)
   t69 = (v4829 ^ v4822)
   t70 = (v4840 ^ v4838)
   t71 = (v4842 * v4838)
   t72 = (v4853 >> 0x3c)
   t73 = (v4862 >> 0x20)
   t74 = (v4864 >> (zext<64>(extract<7:0>(v4855)) & 0x3f))
   t75 = (v4871 ^ v4849)
   t76 = (v4878 * v4838)
   t77 = (v4885 ^ v4737)
   t78 = (v4896 ^ v4889)
   t79 = (v4898 | v4831)
   t80 = concat(0x0, ((v4917 == 1) ? 0x1 : 0x0))
   t81 = (v4923 ^ v4921)
   t82 = (v4925 * v4921)
   t83 = (v4936 >> 0x3c)
   t84 = (v4945 >> 0x20)
   t85 = (v4947 >> (zext<64>(extract<7:0>(v4938)) & 0x3f))
   t86 = (v4954 ^ v4932)
   t87 = (v4961 * v4921)
   t88 = (v4968 ^ v4737)
   t89 = concat(0x0, ((v4987 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4993)
   t91 = (v5018 ^ v5014)
   t92 = (v5020 * v5014)
   t93 = (v5031 >> 0x3c)
   t94 = (v5040 >> 0x20)
   t95 = (v5042 >> (zext<64>(extract<7:0>(v5033)) & 0x3f))
   t96 = (v5049 ^ v5027)
   t97 = (v5065 ^ v5063)
   t98 = (v5067 * v5063)
   t99 = (v5078 >> 0x3c)
  t100 = (v5087 >> 0x20)
  t101 = (v5089 >> (zext<64>(extract<7:0>(v5080)) & 0x3f))
  t102 = (v5056 * v5014)
  t103 = (v5096 ^ v5074)
  t104 = (v5107 * v5063)
  t105 = (v5103 ^ v5114)
  t106 = (v5127 ^ v5125)
  t107 = (v5129 * v5125)
  t108 = (v5140 >> 0x3c)
  t109 = (v5149 >> 0x20)
  t110 = (v5151 >> (zext<64>(extract<7:0>(v5142)) & 0x3f))
  t111 = (v5165 ^ v5118)
  t112 = (v5158 ^ v5136)
  t113 = (v5187 * v5125)
  t114 = (v5194 ^ v5114)
  t115 = (v5205 ^ v5198)
  t116 = (v5229 ^ v5227)
  t117 = (v5231 * v5227)
  t118 = (v5242 >> 0x3c)
  t119 = (v5251 >> 0x20)
  t120 = (v5253 >> (zext<64>(extract<7:0>(v5244)) & 0x3f))
  t121 = (v5260 ^ v5238)
  t122 = (v5267 * v5227)
  t123 = (v5274 ^ v5114)
  t124 = (v5285 ^ v5278)
  t125 = (v4803 * v5001)
  t126 = (v5324 - v5307)
  t127 = (v5351 | v5174)
  t128 = (v5353 | v5294)
  t129 = concat(0x0, ((v5372 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v5416)
  t131 = zext<?>(v5424)
  t132 = (v5347 + v5307)
  t133 = (v5480 - v5472)
  t134 = (v5490 + v5482)
  t135 = (v5492 * v5425)
  t136 = (v5500 + v5472)
  t137 = (v5786 - v5504)
  t138 = (v5935 - v5504)
  t139 = (v5937 - v5809)
  t140 = (v5955 ^ v5953)
  t141 = (v5957 * v5953)
  t142 = (v5968 >> 0x3c)
  t143 = (v5977 >> 0x20)
  t144 = (v5979 >> (zext<64>(extract<7:0>(v5970)) & 0x3f))
  t145 = (v5993 + v5945)
  t146 = (v5986 ^ v5964)
  t147 = (v6003 * v5953)
  t148 = (v6016 ^ v6014)
  t149 = (v6018 * v6014)
  t150 = (v6029 >> 0x3c)
  t151 = (v6038 >> 0x20)
  t152 = (v6040 >> (zext<64>(extract<7:0>(v6031)) & 0x3f))
  t153 = (v6047 ^ v6025)
  t154 = (v6054 * v6014)
  t155 = (v6061 ^ v6010)
  t156 = (v6074 ^ v6072)
  t157 = (v6076 * v6072)
  t158 = (v6087 >> 0x3c)
  t159 = (v6096 >> 0x20)
  t160 = (v6098 >> (zext<64>(extract<7:0>(v6089)) & 0x3f))
  t161 = (v6112 ^ v6065)
  t162 = (v6105 ^ v6083)
  t163 = (v6121 * v6072)
  t164 = (v6128 ^ v6010)
  t165 = (v6139 ^ v6132)
  t166 = (v6141 | v6114)
  t167 = (v6157 ^ v6155)
  t168 = (v6161 * v6155)
  t169 = (v6172 >> 0x3c)
  t170 = (v6181 >> 0x20)
  t171 = (v6183 >> (zext<64>(extract<7:0>(v6174)) & 0x3f))
  t172 = (v6190 ^ v6168)
  t173 = (v6197 * v6155)
  t174 = (v6204 ^ v6010)
  t175 = (v6215 ^ v6208)
  t176 = (v6241 + v5504)
  t177 = (v6251 - v6243)
  t178 = (v6217 | v6148)
  t179 = concat(0x0, ((v6290 == 1) ? 0x1 : 0x0))
  t180 = (v6298 ^ v6296)
  t181 = (v6300 * v6296)
  t182 = (v6311 >> 0x3c)
  t183 = (v6320 >> 0x20)
  t184 = (v6322 >> (zext<64>(extract<7:0>(v6313)) & 0x3f))
  t185 = (v6329 ^ v6307)
  t186 = (v6343 * v6296)
  t187 = (v6350 ^ v6010)
  t188 = (v6361 - v5504)
  t189 = (v6363 - v5809)
  t190 = (v6395 + v6387)
  t191 = (v6243 + v2792)
  t192 = (v6421 + v6413)
  t193 = (v6494 * v6496)
  t194 = (v6510 - v6502)
  t195 = (v6498 + v6522)
  t196 = (v6486 - v6526)
  t197 = (v6542 - v6502)
  t198 = (v6502 + v6522)
  t199 = (v6544 - v6522)
  t200 = (v6570 * v6534)
  t201 = (v6552 + v6572)
  t202 = (v6560 - v6572)
  t203 = (v6534 - v6572)
  t204 = (v6576 + v6624)
  t205 = (v6636 - v6624)
  t206 = (v6496 | v6520)
  t207 = (v6689 | v6680)
  t208 = (v6732 - v6734)
  t209 = (v6725 | v6568)
  t210 = (v6736 * v6744)
  t211 = (v6751 + v6734)
  t212 = (v6785 ^ v3012)
  t213 = (v6800 * v6793)
  t214 = (v6802 - v6806)
  t215 = (v6793 - v6806)
  t216 = (v6856 * v6858)
  t217 = (v6680 | v6568)
  t218 = (v6881 | v6604)
  t219 = (v6883 * v6866)
  t220 = (v6896 - v6892)
  t221 = (v6866 - v6892)
  t222 = (v7065 * v6744)
  t223 = (v6874 * v7119)
  t224 = (v7100 + v7127)
  t225 = (v7117 - v7131)
  t226 = (v7147 * v7149)
  t227 = (v7149 + v7139)
  t228 = (v7151 + v7139)
  t229 = (v7119 - v7127)
  t230 = (v7163 - v7179)
  t231 = (v7171 - v7179)
  t232 = (v7179 + v7131)
  t233 = (v7229 + v7221)
  t234 = (v7255 - v7262)
  t235 = (v7272 + v7264)
  t236 = (v7294 | v5207)
  t237 = (v7309 * v7311)
  t238 = (v7296 | v5167)
  t239 = concat(0xb641c7fbd87119, ((v7331 == 0) ? 0x1 : 0x0))
  t240 = concat(extract<63:8>(v7243), 0x0)
  t241 = (v7495 * v7493)
  t242 = (v7497 + v7313)
  t243 = (v7489 * v7509)
  t244 = (v7515 * v7487)
  t245 = (v7487 * v7493)
  t246 = (v7517 + v7511)
  t247 = (v7521 + v7511)
  t248 = (v7588 - v7586)
  t249 = (v7614 + v7586)
  t250 = (v7668 * v7670)
  t251 = (v7708 | v7727)
  t252 = (v7729 * v7719)
  t253 = (v6354 - v7785)
  t254 = (v7825 + v7817)
  t255 = (v7886 * v7699)
  t256 = (v7892 * v7699)
  t257 = (v7898 + v7894)
  t258 = (v7894 - v7908)
  t259 = (v7920 + v7912)
  t260 = (v7922 * v7727)
  t261 = (v7912 - v7930)
  t262 = (v7942 + v7934)
  t263 = (v7934 - v7952)
  t264 = (v7964 + v7956)
  t265 = (v7986 + v7978)
  t266 = (v8008 + v8000)
  t267 = (v7888 + v2971)
  t268 = (v8022 + v7908)
  t269 = (v8030 + v7930)
  t270 = (v8038 + v7952)
  t271 = (v8078 + v8070)
  t272 = (v8080 + v6465)
  t273 = extract<63:56>(v2048)
  t274 = extract<55:48>(v2048)
  t275 = extract<47:40>(v2048)
  t276 = extract<39:32>(v2048)
  t277 = extract<31:24>(v2048)
  t278 = extract<23:16>(v2048)
  t279 = extract<15:8>(v2048)
  t280 = extract<63:56>(v2050)
  t281 = extract<55:48>(v2050)
  t282 = extract<47:40>(v2050)
  t283 = extract<39:32>(v2050)
  t284 = extract<31:24>(v2050)
  t285 = extract<23:16>(v2050)
  t286 = extract<15:8>(v2050)
  t287 = extract<63:56>(v2054)
  t288 = extract<55:48>(v2054)
  t289 = extract<47:40>(v2054)
  t290 = extract<39:32>(v2054)
  t291 = extract<31:24>(v2054)
  t292 = extract<23:16>(v2054)
  t293 = extract<15:8>(v2054)
  t294 = extract<63:56>(v2058)
  t295 = extract<55:48>(v2058)
  t296 = extract<47:40>(v2058)
  t297 = extract<39:32>(v2058)
  t298 = extract<31:24>(v2058)
  t299 = extract<23:16>(v2058)
  t300 = extract<15:8>(v2058)
  t301 = extract<63:56>(v2056)
  t302 = extract<55:48>(v2056)
  t303 = extract<47:40>(v2056)
  t304 = extract<39:32>(v2056)
  t305 = extract<31:24>(v2056)
  t306 = extract<23:16>(v2056)
  t307 = extract<15:8>(v2056)
  t308 = extract<63:56>(v2051)
  t309 = extract<55:48>(v2051)
  t310 = extract<47:40>(v2051)
  t311 = extract<39:32>(v2051)
  t312 = extract<31:24>(v2051)
  t313 = extract<23:16>(v2051)
  t314 = extract<15:8>(v2051)
  t315 = extract<63:56>(v2053)
  t316 = extract<55:48>(v2053)
  t317 = extract<47:40>(v2053)
  t318 = extract<39:32>(v2053)
  t319 = extract<31:24>(v2053)
  t320 = extract<23:16>(v2053)
  t321 = extract<15:8>(v2053)
  t322 = extract<63:56>(v2055)
  t323 = extract<55:48>(v2055)
  t324 = extract<47:40>(v2055)
  t325 = extract<39:32>(v2055)
  t326 = extract<31:24>(v2055)
  t327 = extract<23:16>(v2055)
  t328 = extract<15:8>(v2055)
  t329 = extract<63:56>(v2057)
  t330 = extract<55:48>(v2057)
  t331 = extract<47:40>(v2057)
  t332 = extract<39:32>(v2057)
  t333 = extract<31:24>(v2057)
  t334 = extract<23:16>(v2057)
  t335 = extract<15:8>(v2057)
  t336 = extract<63:56>(v2403)
  t337 = extract<55:48>(v2403)
  t338 = extract<47:40>(v2403)
  t339 = extract<39:32>(v2403)
  t340 = extract<31:24>(v2403)
  t341 = extract<23:16>(v2403)
  t342 = extract<15:8>(v2403)
  t343 = extract<63:56>(v2059)
  t344 = extract<55:48>(v2059)
  t345 = extract<47:40>(v2059)
  t346 = extract<39:32>(v2059)
  t347 = extract<31:24>(v2059)
  t348 = extract<23:16>(v2059)
  t349 = extract<15:8>(v2059)
  t350 = extract<63:56>(v2049)
  t351 = extract<55:48>(v2049)
  t352 = extract<47:40>(v2049)
  t353 = extract<39:32>(v2049)
  t354 = extract<31:24>(v2049)
  t355 = extract<23:16>(v2049)
  t356 = extract<15:8>(v2049)
  t357 = extract<63:56>(v2805)
  t358 = extract<55:48>(v2805)
  t359 = extract<47:40>(v2805)
  t360 = extract<39:32>(v2805)
  t361 = extract<31:24>(v2805)
  t362 = extract<23:16>(v2805)
  t363 = extract<15:8>(v2805)
  t364 = extract<63:56>(v2818)
  t365 = extract<55:48>(v2818)
  t366 = extract<47:40>(v2818)
  t367 = extract<39:32>(v2818)
  t368 = extract<31:24>(v2818)
  t369 = extract<23:16>(v2818)
  t370 = extract<15:8>(v2818)
  t371 = extract<63:56>(v2844)
  t372 = extract<55:48>(v2844)
  t373 = extract<47:40>(v2844)
  t374 = extract<39:32>(v2844)
  t375 = extract<31:24>(v2844)
  t376 = extract<23:16>(v2844)
  t377 = extract<15:8>(v2844)
  t378 = extract<63:56>(v2945)
  t379 = extract<55:48>(v2945)
  t380 = extract<47:40>(v2945)
  t381 = extract<39:32>(v2945)
  t382 = extract<31:24>(v2945)
  t383 = extract<23:16>(v2945)
  t384 = extract<15:8>(v2945)
  t385 = extract<63:56>(v2973)
  t386 = extract<55:48>(v2973)
  t387 = extract<47:40>(v2973)
  t388 = extract<39:32>(v2973)
  t389 = extract<31:24>(v2973)
  t390 = extract<23:16>(v2973)
  t391 = extract<15:8>(v2973)
  t392 = extract<63:56>(v2999)
  t393 = extract<55:48>(v2999)
  t394 = extract<47:40>(v2999)
  t395 = extract<39:32>(v2999)
  t396 = extract<31:24>(v2999)
  t397 = extract<23:16>(v2999)
  t398 = extract<15:8>(v2999)
  t399 = extract<63:56>(v3012)
  t400 = extract<55:48>(v3012)
  t401 = extract<47:40>(v3012)
  t402 = extract<39:32>(v3012)
  t403 = extract<31:24>(v3012)
  t404 = extract<23:16>(v3012)
  t405 = extract<15:8>(v3012)
  t406 = extract<63:56>(v3038)
  t407 = extract<55:48>(v3038)
  t408 = extract<47:40>(v3038)
  t409 = extract<39:32>(v3038)
  t410 = extract<31:24>(v3038)
  t411 = extract<23:16>(v3038)
  t412 = extract<15:8>(v3038)
  t413 = extract<63:56>(v3051)
  t414 = extract<55:48>(v3051)
  t415 = extract<47:40>(v3051)
  t416 = extract<39:32>(v3051)
  t417 = extract<31:24>(v3051)
  t418 = extract<23:16>(v3051)
  t419 = extract<15:8>(v3051)
  t420 = extract<63:56>(v3064)
  t421 = extract<55:48>(v3064)
  t422 = extract<47:40>(v3064)
  t423 = extract<39:32>(v3064)
  t424 = extract<31:24>(v3064)
  t425 = extract<23:16>(v3064)
  t426 = extract<15:8>(v3064)
  t427 = extract<63:56>(v2931)
  t428 = extract<55:48>(v2931)
  t429 = extract<47:40>(v2931)
  t430 = extract<39:32>(v2931)
  t431 = extract<31:24>(v2931)
  t432 = extract<23:16>(v2931)
  t433 = extract<15:8>(v2931)
  t434 = (v3192 - 0x10)
  t435 = (extract<31:0>(v3208) + zext<?>(v3217))
  t436 = extract<31:0>(v4030)
  t437 = (v4032 & 0x3ffffff)
  t438 = (v4144 & 0x3ffffff)
  t439 = extract<31:0>(v4200)
  t440 = (extract<31:0>(v4200) & 0x3ffffff)
  t441 = (v4227 & 0x3ffffff)
  t442 = (0x3ffffff & v4227)
  t443 = (v4230 - v4282)
  t444 = extract<31:0>(v4396)
  t445 = extract<31:0>(v4374)
  t446 = (v4508 + v4429)
  t447 = extract<63:56>(v4550)
  t448 = extract<55:48>(v4550)
  t449 = extract<47:40>(v4550)
  t450 = extract<39:32>(v4550)
  t451 = extract<31:24>(v4550)
  t452 = extract<23:16>(v4550)
  t453 = extract<15:8>(v4550)
  t454 = (v4972 - v4979)
  t455 = (extract<31:0>(v4991) & extract<31:0>(v4919))
  t456 = extract<63:56>(v4994)
  t457 = extract<55:48>(v4994)
  t458 = extract<47:40>(v4994)
  t459 = extract<39:32>(v4994)
  t460 = extract<31:24>(v4993)
  t461 = extract<23:16>(v4993)
  t462 = extract<15:8>(v4993)
  t463 = extract<63:56>(v5167)
  t464 = extract<55:48>(v5167)
  t465 = extract<47:40>(v5167)
  t466 = extract<39:32>(v5167)
  t467 = extract<31:24>(v5167)
  t468 = extract<23:16>(v5167)
  t469 = extract<15:8>(v5167)
  t470 = extract<63:56>(v5207)
  t471 = extract<55:48>(v5207)
  t472 = extract<47:40>(v5207)
  t473 = extract<39:32>(v5207)
  t474 = extract<31:24>(v5207)
  t475 = extract<23:16>(v5207)
  t476 = extract<15:8>(v5207)
  t477 = extract<63:56>(v5287)
  t478 = extract<55:48>(v5287)
  t479 = extract<47:40>(v5287)
  t480 = extract<39:32>(v5287)
  t481 = extract<31:24>(v5287)
  t482 = extract<23:16>(v5287)
  t483 = extract<15:8>(v5287)
  t484 = (extract<31:0>(v5374) | 0x1)
  t485 = (v5416 & 0x1)
  t486 = extract<63:56>(v5425)
  t487 = extract<55:48>(v5425)
  t488 = extract<47:40>(v5425)
  t489 = extract<39:32>(v5425)
  t490 = extract<31:24>(v5424)
  t491 = extract<23:16>(v5424)
  t492 = extract<15:8>(v5424)
  t493 = extract<63:56>(v4640)
  t494 = extract<55:48>(v4640)
  t495 = extract<47:40>(v4640)
  t496 = extract<39:32>(v4640)
  t497 = extract<31:24>(v4640)
  t498 = extract<23:16>(v4640)
  t499 = extract<15:8>(v4640)
  t500 = extract<63:56>(v6465)
  t501 = extract<55:48>(v6465)
  t502 = extract<47:40>(v6465)
  t503 = extract<39:32>(v6465)
  t504 = extract<31:24>(v6465)
  t505 = extract<23:16>(v6465)
  t506 = extract<15:8>(v6465)
  t507 = extract<63:56>(v6661)
  t508 = extract<55:48>(v6661)
  t509 = extract<47:40>(v6661)
  t510 = extract<39:32>(v6661)
  t511 = extract<31:24>(v6661)
  t512 = extract<23:16>(v6661)
  t513 = extract<15:8>(v6661)
  t514 = extract<63:56>(v6755)
  t515 = extract<55:48>(v6755)
  t516 = extract<47:40>(v6755)
  t517 = extract<39:32>(v6755)
  t518 = extract<31:24>(v6755)
  t519 = extract<23:16>(v6755)
  t520 = extract<15:8>(v6755)
  t521 = extract<63:56>(v7077)
  t522 = extract<55:48>(v7077)
  t523 = extract<47:40>(v7077)
  t524 = extract<39:32>(v7077)
  t525 = extract<31:24>(v7077)
  t526 = extract<23:16>(v7077)
  t527 = extract<15:8>(v7077)
  t528 = extract<63:56>(v7346)
  t529 = extract<55:48>(v7346)
  t530 = extract<47:40>(v7346)
  t531 = extract<39:32>(v7346)
  t532 = extract<31:24>(v7346)
  t533 = extract<23:16>(v7346)
  t534 = extract<15:8>(v7346)
  t535 = extract<63:56>(v7359)
  t536 = extract<55:48>(v7359)
  t537 = extract<47:40>(v7359)
  t538 = extract<39:32>(v7359)
  t539 = extract<31:24>(v7359)
  t540 = extract<23:16>(v7359)
  t541 = extract<15:8>(v7359)
  t542 = extract<63:56>(v7372)
  t543 = extract<55:48>(v7372)
  t544 = extract<47:40>(v7372)
  t545 = extract<39:32>(v7372)
  t546 = extract<31:24>(v7372)
  t547 = extract<23:16>(v7372)
  t548 = extract<15:8>(v7372)
  t549 = extract<63:56>(v6848)
  t550 = extract<55:48>(v6848)
  t551 = extract<47:40>(v6848)
  t552 = extract<39:32>(v6848)
  t553 = extract<31:24>(v6848)
  t554 = extract<23:16>(v6848)
  t555 = extract<15:8>(v6848)
  t556 = extract<63:56>(v6952)
  t557 = extract<55:48>(v6952)
  t558 = extract<47:40>(v6952)
  t559 = extract<39:32>(v6952)
  t560 = extract<31:24>(v6952)
  t561 = extract<23:16>(v6952)
  t562 = extract<15:8>(v6952)
  t563 = extract<63:56>(v7407)
  t564 = extract<55:48>(v7407)
  t565 = extract<47:40>(v7407)
  t566 = extract<39:32>(v7407)
  t567 = extract<31:24>(v7407)
  t568 = extract<23:16>(v7407)
  t569 = extract<15:8>(v7407)
  t570 = extract<63:56>(v7243)
  t571 = extract<55:48>(v7243)
  t572 = extract<47:40>(v7243)
  t573 = extract<39:32>(v7243)
  t574 = extract<31:24>(v7243)
  t575 = extract<23:16>(v7243)
  t576 = extract<15:8>(v7243)
  t577 = extract<63:56>(v7286)
  t578 = extract<55:48>(v7286)
  t579 = extract<47:40>(v7286)
  t580 = extract<39:32>(v7286)
  t581 = extract<31:24>(v7286)
  t582 = extract<23:16>(v7286)
  t583 = extract<15:8>(v7286)
  t584 = extract<63:56>(v7567)
  t585 = extract<55:48>(v7567)
  t586 = extract<47:40>(v7567)
  t587 = extract<39:32>(v7567)
  t588 = extract<31:24>(v7567)
  t589 = extract<23:16>(v7567)
  t590 = extract<15:8>(v7567)
  t591 = extract<63:56>(v7618)
  t592 = extract<55:48>(v7618)
  t593 = extract<47:40>(v7618)
  t594 = extract<39:32>(v7618)
  t595 = extract<31:24>(v7618)
  t596 = extract<23:16>(v7618)
  t597 = extract<15:8>(v7618)
  t598 = extract<63:56>(v7680)
  t599 = extract<55:48>(v7680)
  t600 = extract<47:40>(v7680)
  t601 = extract<39:32>(v7680)
  t602 = extract<31:24>(v7680)
  t603 = extract<23:16>(v7680)
  t604 = extract<15:8>(v7680)
  t605 = extract<63:56>(v7740)
  t606 = extract<55:48>(v7740)
  t607 = extract<47:40>(v7740)
  t608 = extract<39:32>(v7740)
  t609 = extract<31:24>(v7740)
  t610 = extract<23:16>(v7740)
  t611 = extract<15:8>(v7740)
  t612 = extract<7:0>(v8154)
  t613 = (0x2 * extract<7:0>(v8154))
  t614 = (0x3 * extract<7:0>(v8154))
  t615 = (0x4 * extract<7:0>(v8154))
  t616 = (0x5 * extract<7:0>(v8154))
  t617 = (0x6 * extract<7:0>(v8154))
  t618 = (0x7 * extract<7:0>(v8154))
  t619 = (0x8 * extract<7:0>(v8154))
  t620 = (0x9 * extract<7:0>(v8154))
  t621 = (0xa * extract<7:0>(v8154))
  t622 = (0xb * extract<7:0>(v8154))
  t623 = (0xc * extract<7:0>(v8154))
  t624 = (0xd * extract<7:0>(v8154))
  t625 = (0xe * extract<7:0>(v8154))
  t626 = (0xf * extract<7:0>(v8154))
  t627 = (0x10 * extract<7:0>(v8154))
  t628 = (0x11 * extract<7:0>(v8154))
  t629 = (0x12 * extract<7:0>(v8154))
  t630 = (0x13 * extract<7:0>(v8154))
  t631 = (0x14 * extract<7:0>(v8154))
  t632 = (0x15 * extract<7:0>(v8154))
  t633 = (0x16 * extract<7:0>(v8154))
  t634 = (0x17 * extract<7:0>(v8154))
  t635 = (0x18 * extract<7:0>(v8154))
  t636 = (0x19 * extract<7:0>(v8154))
  t637 = (0x1a * extract<7:0>(v8154))
  t638 = (0x1b * extract<7:0>(v8154))
  t639 = (0x1c * extract<7:0>(v8154))
  t640 = (0x1d * extract<7:0>(v8154))
  t641 = (0x1e * extract<7:0>(v8154))
  t642 = (0x1f * extract<7:0>(v8154))
  t643 = (0x20 * extract<7:0>(v8154))
  t644 = (0x21 * extract<7:0>(v8154))
  t645 = (0x22 * extract<7:0>(v8154))
  t646 = (0x23 * extract<7:0>(v8154))
  t647 = (0x24 * extract<7:0>(v8154))
  t648 = (0x25 * extract<7:0>(v8154))
  t649 = (0x26 * extract<7:0>(v8154))
  t650 = (0x27 * extract<7:0>(v8154))
  t651 = (0x28 * extract<7:0>(v8154))
  t652 = (0x29 * extract<7:0>(v8154))
  t653 = (0x2a * extract<7:0>(v8154))
  t654 = (0x2b * extract<7:0>(v8154))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141180952: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14132002a: mov rbp, rsp
    rbp = v2770;

    // 0x141320034: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14132003f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141320048: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14132005d: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x14132006c: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1413200a6: add rax, r8
    rax = t1;

    // 0x1413200b0: mov rdx, rcx
    rdx = v2909;

    // 0x1413200b3: sub rdx, rax
    rdx = t2;

    // 0x1413200c0: add rsi, rdx
    rsi = t3;

    // 0x1413200c3: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x1413200c8: imul rsi, r15
    rsi = v2923;

    // 0x1413200cc: add rsi, rax
    rsi = t4;

    // 0x1413200cf: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1413200db: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1413200e7: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1413200ef: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1413200fb: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141320107: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141320116: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141320131: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141320140: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x14132014f: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141320183: mov rsi, rcx
    rsi = v3101;

    // 0x141320196: imul rdi, r15
    rdi = v3121;

    // 0x1413201bc: mov r8, r10
    r8 = v2931;

    // 0x1413201c6: lea rdx, [r10 + 0x10]
    rdx = t5;

    // 0x1413201d4: and rsi, rdx
    rsi = t6;

    // 0x1413201e4: shr r8, 0x21
    r8 = t7;

    // 0x1413201ec: adc r8d, 0
    r8 = t8;

    // 0x1413201f0: shl r8, 0x21
    r8 = t9;

    // 0x141320201: add rsi, rdi
    rsi = t10;

    // 0x141320204: sub rsi, r9
    rsi = t11;

    // 0x141320207: add rsi, r8
    rsi = t12;

    // 0x14132020a: imul rsi, r15
    rsi = v3265;

    // 0x141320225: sub rdi, rsi
    rdi = t13;

    // 0x14132022b: add rdx, rsi
    rdx = t14;

    // 0x14132022e: imul rdi, r13
    rdi = v3304;

    // 0x141320236: add rdx, rdi
    rdx = t15;

    // 0x14132027c: mov r8, r9
    r8 = v3353;

    // 0x14132027f: mov rbx, r9
    rbx = v3353;

    // 0x141320282: xor r8, rdi
    r8 = v3400;

    // 0x141320289: mov rcx, r8
    rcx = v3413;

    // 0x141320290: mov rdx, r8
    rdx = v3413;

    // 0x1413202a7: mov r10, rbx
    r10 = v3404;

    // 0x1413202aa: xor r10, r9
    r10 = v3449;

    // 0x1413202b1: mov rcx, r10
    rcx = v3460;

    // 0x1413202b8: mov r8, r10
    r8 = v3460;

    // 0x1413202da: mov r9, rbx
    r9 = v3404;

    // 0x1413202e4: xor r9, rdi
    r9 = v3511;

    // 0x1413202eb: mov rcx, r9
    rcx = v3533;

    // 0x1413202f2: mov r10, r9
    r10 = v3533;

    // 0x141320333: or r8, rcx
    r8 = v3564;

    // 0x14132034b: mov r9, rbx
    r9 = v3404;

    // 0x14132034e: xor r9, r8
    r9 = v3645;

    // 0x141320355: mov rcx, r9
    rcx = v3656;

    // 0x14132035c: mov r10, r9
    r10 = v3656;

    // 0x1413203a2: imul r11, rdx
    r11 = v3392;

    // 0x1413203ad: imul rcx, r15
    rcx = v3767;

    // 0x1413203d2: imul rdx, r13
    rdx = v3811;

    // 0x14132041c: add rax, rdi
    rax = v3904;

    // 0x141320451: imul rcx, r15
    rcx = v3974;

    // 0x141320463: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2844;

    // 0x14132046a: mov rax, rsi
    rax = v3999;

    // 0x14132046d: and rax, rcx
    rax = t16;

    // 0x141320470: mov r8, qword ptr [rbp - 0x48]
    r8 = v2986;

    // 0x14132047a: mov rdi, rax
    rdi = v4019;

    // 0x14132047d: mov r11, rdx
    r11 = v4020;

    // 0x141320486: mov r10, qword ptr [rbp - 0x90]
    r10 = v3038;

    // 0x14132048d: mov r15d, r10d
    r15 = t17;

    // 0x141320490: and r15d, r14d
    r15 = t18;

    // 0x141320493: mov rax, rsi
    rax = v3999;

    // 0x141320496: mov rcx, rsi
    rcx = v3999;

    // 0x141320499: shr rax, 0x27
    rax = t19;

    // 0x14132049d: mov rsi, r8
    rsi = v4010;

    // 0x1413204a3: mov r8, rax
    r8 = v4056;

    // 0x1413204a6: mov r9, rdx
    r9 = v4057;

    // 0x1413204a9: mov rdx, rsi
    rdx = v4054;

    // 0x1413204b0: mov rax, rcx
    rax = v4045;

    // 0x1413204b6: add rax, r8
    rax = v4061;

    // 0x1413204c5: add rax, rdi
    rax = v4024;

    // 0x1413204d2: lea esi, [rax + r10]
    rsi = t20;

    // 0x1413204d6: mov r13d, esi
    r13 = t20;

    // 0x1413204d9: sub esi, ecx
    rsi = t20;

    // 0x1413204db: mov rcx, r10
    rcx = v4030;

    // 0x1413204de: shr rcx, 0x19
    rcx = t21;

    // 0x1413204e2: mov rdi, rax
    rdi = v4111;

    // 0x1413204eb: and r13d, r14d
    r13 = t22;

    // 0x1413204ee: and esi, r14d
    rsi = t23;

    // 0x1413204f1: mov rcx, r10
    rcx = v4030;

    // 0x1413204f4: shr rcx, 0x1a
    rcx = t24;

    // 0x1413204ff: mov r12, rax
    r12 = v4111;

    // 0x141320506: lea r9d, [r12 + rcx]
    r9 = t25;

    // 0x14132050a: and ecx, r14d
    rcx = t26;

    // 0x141320521: add r9d, r8d
    r9 = t25;

    // 0x141320524: mov r13d, r9d
    r13 = t25;

    // 0x141320527: and r13d, r14d
    r13 = t27;

    // 0x14132052a: sub r9d, edi
    r9 = t25;

    // 0x14132052d: sub r9d, r15d
    r9 = t25;

    // 0x141320530: and r14d, r9d
    r14 = t28;

    // 0x141320533: shl r9, 0x1a
    r9 = t29;

    // 0x141320537: or rsi, r9
    rsi = t30;

    // 0x14132053d: mov r9, rax
    r9 = v4111;

    // 0x141320547: mov rdx, r10
    rdx = v4030;

    // 0x14132054a: shr rdx, 0x33
    rdx = t31;

    // 0x141320554: shr r10, 0x34
    r10 = t32;

    // 0x14132055d: seta al
    rax = t33;

    // 0x141320572: or ecx, eax
    rcx = t34;

    // 0x141320597: add r9d, r10d
    r9 = t35;

    // 0x14132059a: add r9d, ecx
    r9 = t36;

    // 0x14132059d: sub r9d, r8d
    r9 = t36;

    // 0x1413205aa: and rax, rsi
    rax = t37;

    // 0x1413205ad: shl r9, 0x34
    r9 = t38;

    // 0x1413205b1: or rax, r9
    rax = t39;

    // 0x1413205d3: lea rdx, [rcx + rax]
    rdx = t40;

    // 0x1413205d7: mov r13, qword ptr [rbp - 0x40]
    r13 = v3294;

    // 0x1413205db: imul rdx, r13
    rdx = v4594;

    // 0x1413205df: add rcx, qword ptr [rbp - 0x68]
    rcx = t41;

    // 0x1413205e3: sub rcx, rdx
    rcx = t42;

    // 0x1413205e6: add rdx, rbx
    rdx = t43;

    // 0x1413205f3: add rax, rdx
    rax = t44;

    // 0x1413205fb: add rax, rcx
    rax = v4628;

    // 0x141320608: mov r10, qword ptr [rbp - 0x88]
    r10 = v2999;

    // 0x14132060f: mov rdi, r10
    rdi = v4650;

    // 0x141320612: xor rdi, rdx
    rdi = t45;

    // 0x141320615: imul rdi, rdx
    rdi = t46;

    // 0x141320619: mov rcx, rdi
    rcx = v4661;

    // 0x14132061c: shr rcx, 0x3c
    rcx = t47;

    // 0x141320620: mov rsi, rdi
    rsi = v4661;

    // 0x141320623: shr rsi, 0x20
    rsi = t48;

    // 0x141320627: shr rsi, cl
    rsi = t49;

    // 0x14132062a: xor rsi, rdi
    rsi = t50;

    // 0x141320637: mov r9, r10
    r9 = v4650;

    // 0x14132063a: xor r9, r8
    r9 = t51;

    // 0x14132063d: imul r9, r8
    r9 = t52;

    // 0x141320641: mov rcx, r9
    rcx = v4708;

    // 0x141320644: shr rcx, 0x3c
    rcx = t53;

    // 0x141320648: mov rdi, r9
    rdi = v4708;

    // 0x14132064b: shr rdi, 0x20
    rdi = t54;

    // 0x14132064f: shr rdi, cl
    rdi = t55;

    // 0x141320652: imul rsi, rdx
    rsi = t56;

    // 0x141320656: xor rdi, r9
    rdi = t57;

    // 0x141320659: imul rdi, r8
    rdi = t58;

    // 0x14132065d: xor rdi, rsi
    rdi = t59;

    // 0x14132066a: mov r9, r10
    r9 = v4650;

    // 0x14132066d: mov r11, r10
    r11 = v4650;

    // 0x141320670: xor r9, r8
    r9 = t60;

    // 0x141320673: imul r9, r8
    r9 = t61;

    // 0x141320677: mov rcx, r9
    rcx = v4772;

    // 0x14132067a: shr rcx, 0x3c
    rcx = t62;

    // 0x14132067e: mov r10, r9
    r10 = v4772;

    // 0x141320681: shr r10, 0x20
    r10 = t63;

    // 0x141320685: shr r10, cl
    r10 = t64;

    // 0x141320692: add rdx, rdi
    rdx = t65;

    // 0x141320695: xor r10, r9
    r10 = t66;

    // 0x141320698: imul r10, r8
    r10 = t67;

    // 0x14132069c: xor r10, rsi
    r10 = t68;

    // 0x1413206a9: xor r8, r10
    r8 = t69;

    // 0x1413206b6: mov r9, r11
    r9 = v4763;

    // 0x1413206b9: xor r9, rdi
    r9 = t70;

    // 0x1413206bc: imul r9, rdi
    r9 = t71;

    // 0x1413206c0: mov rcx, r9
    rcx = v4849;

    // 0x1413206c3: shr rcx, 0x3c
    rcx = t72;

    // 0x1413206c7: mov r10, r9
    r10 = v4849;

    // 0x1413206ca: shr r10, 0x20
    r10 = t73;

    // 0x1413206ce: shr r10, cl
    r10 = t74;

    // 0x1413206d1: xor r10, r9
    r10 = t75;

    // 0x1413206d4: imul r10, rdi
    r10 = t76;

    // 0x1413206d8: xor r10, rsi
    r10 = t77;

    // 0x1413206e5: xor rcx, r10
    rcx = t78;

    // 0x1413206ea: or rcx, r8
    rcx = t79;

    // 0x1413206ed: sete dil
    rdi = t80;

    // 0x1413206fb: mov r9, r11
    r9 = v4763;

    // 0x1413206fe: xor r9, r8
    r9 = t81;

    // 0x141320701: imul r9, r8
    r9 = t82;

    // 0x141320705: mov rcx, r9
    rcx = v4932;

    // 0x141320708: shr rcx, 0x3c
    rcx = t83;

    // 0x14132070c: mov r10, r9
    r10 = v4932;

    // 0x14132070f: shr r10, 0x20
    r10 = t84;

    // 0x141320713: shr r10, cl
    r10 = t85;

    // 0x141320716: xor r10, r9
    r10 = t86;

    // 0x141320719: imul r10, r8
    r10 = t87;

    // 0x14132071d: xor r10, rsi
    r10 = t88;

    // 0x141320732: sete cl
    rcx = t89;

    // 0x141320735: and ecx, edi
    rcx = t90;

    // 0x141320737: mov r14, rcx
    r14 = v4994;

    // 0x141320748: mov r12, qword ptr [rbp - 0x80]
    r12 = v2945;

    // 0x14132074c: mov rsi, r12
    rsi = v5016;

    // 0x14132074f: xor rsi, r8
    rsi = t91;

    // 0x141320752: imul rsi, r8
    rsi = t92;

    // 0x141320756: mov rcx, rsi
    rcx = v5027;

    // 0x141320759: shr rcx, 0x3c
    rcx = t93;

    // 0x14132075d: mov rdi, rsi
    rdi = v5027;

    // 0x141320760: shr rdi, 0x20
    rdi = t94;

    // 0x141320764: shr rdi, cl
    rdi = t95;

    // 0x141320767: xor rdi, rsi
    rdi = t96;

    // 0x141320774: mov r10, r12
    r10 = v5016;

    // 0x141320777: xor r10, r9
    r10 = t97;

    // 0x14132077a: imul r10, r9
    r10 = t98;

    // 0x14132077e: mov rcx, r10
    rcx = v5074;

    // 0x141320781: shr rcx, 0x3c
    rcx = t99;

    // 0x141320785: mov rsi, r10
    rsi = v5074;

    // 0x141320788: shr rsi, 0x20
    rsi = t100;

    // 0x14132078c: shr rsi, cl
    rsi = t101;

    // 0x14132078f: imul rdi, r8
    rdi = t102;

    // 0x141320793: xor rsi, r10
    rsi = t103;

    // 0x141320796: imul rsi, r9
    rsi = t104;

    // 0x14132079a: xor rdi, rsi
    rdi = t105;

    // 0x1413207a7: mov r9, r12
    r9 = v5016;

    // 0x1413207aa: xor r9, r8
    r9 = t106;

    // 0x1413207ad: imul r9, r8
    r9 = t107;

    // 0x1413207b1: mov rcx, r9
    rcx = v5136;

    // 0x1413207b4: shr rcx, 0x3c
    rcx = t108;

    // 0x1413207b8: mov r10, r9
    r10 = v5136;

    // 0x1413207bb: shr r10, 0x20
    r10 = t109;

    // 0x1413207bf: shr r10, cl
    r10 = t110;

    // 0x1413207cc: xor rcx, rdi
    rcx = t111;

    // 0x1413207cf: mov rbx, rcx
    rbx = v5167;

    // 0x1413207d9: xor r10, r9
    r10 = t112;

    // 0x1413207dc: imul r10, r8
    r10 = t113;

    // 0x1413207e0: xor r10, rsi
    r10 = t114;

    // 0x1413207ed: xor rcx, r10
    rcx = t115;

    // 0x1413207f0: mov r10, rcx
    r10 = v5207;

    // 0x141320804: mov r8, r12
    r8 = v5016;

    // 0x141320807: xor r8, rdi
    r8 = t116;

    // 0x14132080a: imul r8, rdi
    r8 = t117;

    // 0x14132080e: mov rcx, r8
    rcx = v5238;

    // 0x141320811: shr rcx, 0x3c
    rcx = t118;

    // 0x141320815: mov r9, r8
    r9 = v5238;

    // 0x141320818: shr r9, 0x20
    r9 = t119;

    // 0x14132081c: shr r9, cl
    r9 = t120;

    // 0x14132081f: xor r9, r8
    r9 = t121;

    // 0x141320822: imul r9, rdi
    r9 = t122;

    // 0x141320826: xor r9, rsi
    r9 = t123;

    // 0x141320833: xor rcx, r9
    rcx = t124;

    // 0x141320836: mov rdi, rcx
    rdi = v5287;

    // 0x141320840: imul rdx, r14
    rdx = t125;

    // 0x141320844: mov r11, qword ptr [rbp - 0x20]
    r11 = v2899;

    // 0x14132084b: mov r15, qword ptr [rbp - 0x78]
    r15 = v2857;

    // 0x14132085c: sub rsi, rdx
    rsi = t126;

    // 0x141320866: imul rsi, rcx
    rsi = v5326;

    // 0x14132086a: mov rcx, r10
    rcx = v5214;

    // 0x14132086d: or rcx, rbx
    rcx = t127;

    // 0x141320873: or rcx, rdi
    rcx = t128;

    // 0x141320876: sete r9b
    r9 = t129;

    // 0x141320884: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3404;

    // 0x14132088b: xor r8, rdi
    r8 = v5376;

    // 0x141320892: mov rcx, r8
    rcx = v5387;

    // 0x141320899: mov r10, r8
    r10 = v5387;

    // 0x1413208a3: or r9d, dword ptr [rbp - 0x38]
    r9 = t130;

    // 0x1413208a7: and r9d, r11d
    r9 = t131;

    // 0x1413208c0: add rsi, rdx
    rsi = t132;

    // 0x1413208c3: mov rcx, r10
    rcx = v5454;

    // 0x1413208c6: sub rcx, rsi
    rcx = t133;

    // 0x1413208d3: add r14, rcx
    r14 = t134;

    // 0x1413208d6: imul r14, r9
    r14 = t135;

    // 0x1413208da: add r14, rsi
    r14 = t136;

    // 0x1413208e7: mov r8, qword ptr [rbp - 0x48]
    r8 = v2986;

    // 0x1413208eb: mov r9, r8
    r9 = v5514;

    // 0x1413208ee: xor r9, rsi
    r9 = v5512;

    // 0x1413208f5: mov rcx, r9
    rcx = v5525;

    // 0x1413208fc: mov rdi, r9
    rdi = v5525;

    // 0x141320910: mov r11, r8
    r11 = v5514;

    // 0x141320913: xor r11, r10
    r11 = v5554;

    // 0x14132091a: mov rcx, r11
    rcx = v5565;

    // 0x141320921: mov rdx, r11
    rdx = v5565;

    // 0x141320953: mov r9, r8
    r9 = v5514;

    // 0x141320956: xor r9, rdi
    r9 = v5632;

    // 0x14132095d: mov rcx, r9
    rcx = v5643;

    // 0x141320964: mov r10, r9
    r10 = v5643;

    // 0x14132098f: mov r10, r8
    r10 = v5514;

    // 0x141320992: xor r10, r9
    r10 = v5699;

    // 0x141320999: mov rcx, r10
    rcx = v5710;

    // 0x1413209a0: mov r11, r10
    r11 = v5710;

    // 0x1413209c4: mov r10, r13
    r10 = v4596;

    // 0x1413209cd: mov r13, r15
    r13 = v5315;

    // 0x1413209da: sub rsi, r14
    rsi = t137;

    // 0x1413209e5: imul rsi, r9
    rsi = v5788;

    // 0x1413209f3: mov rbx, r9
    rbx = v5827;

    // 0x141320a00: mov r9, r8
    r9 = v5514;

    // 0x141320a03: xor r9, rdi
    r9 = v5831;

    // 0x141320a0a: mov rcx, r9
    rcx = v5842;

    // 0x141320a11: mov r15, r9
    r15 = v5842;

    // 0x141320a25: mov r11, qword ptr [rbp - 0x30]
    r11 = v3916;

    // 0x141320a30: mov r8, rbx
    r8 = v5886;

    // 0x141320a45: mov rdx, r15
    rdx = v5917;

    // 0x141320a48: sub rdx, r14
    rdx = t138;

    // 0x141320a4b: sub rdx, rsi
    rdx = t139;

    // 0x141320a58: mov r11, r12
    r11 = v5016;

    // 0x141320a5b: xor r11, rdi
    r11 = t140;

    // 0x141320a5e: imul r11, rdi
    r11 = t141;

    // 0x141320a62: mov rcx, r11
    rcx = v5964;

    // 0x141320a65: shr rcx, 0x3c
    rcx = t142;

    // 0x141320a69: mov r9, r11
    r9 = v5964;

    // 0x141320a6c: shr r9, 0x20
    r9 = t143;

    // 0x141320a70: shr r9, cl
    r9 = t144;

    // 0x141320a7d: add rax, rdx
    rax = t145;

    // 0x141320a80: xor r9, r11
    r9 = t146;

    // 0x141320a83: imul r9, rdi
    r9 = t147;

    // 0x141320a91: mov r11, r12
    r11 = v5016;

    // 0x141320a94: xor r11, rdi
    r11 = t148;

    // 0x141320a97: imul r11, rdi
    r11 = t149;

    // 0x141320a9b: mov rcx, r11
    rcx = v6025;

    // 0x141320a9e: shr rcx, 0x3c
    rcx = t150;

    // 0x141320aa2: mov rdx, r11
    rdx = v6025;

    // 0x141320aa5: shr rdx, 0x20
    rdx = t151;

    // 0x141320aa9: shr rdx, cl
    rdx = t152;

    // 0x141320aac: xor rdx, r11
    rdx = t153;

    // 0x141320aaf: imul rdx, rdi
    rdx = t154;

    // 0x141320ab3: xor rdx, r9
    rdx = t155;

    // 0x141320ac0: mov r11, r12
    r11 = v5016;

    // 0x141320ac3: xor r11, rdi
    r11 = t156;

    // 0x141320ac6: imul r11, rdi
    r11 = t157;

    // 0x141320aca: mov rcx, r11
    rcx = v6083;

    // 0x141320acd: shr rcx, 0x3c
    rcx = t158;

    // 0x141320ad1: mov rbx, r11
    rbx = v6083;

    // 0x141320ad4: shr rbx, 0x20
    rbx = t159;

    // 0x141320ad8: shr rbx, cl
    rbx = t160;

    // 0x141320ae5: xor rcx, rdx
    rcx = t161;

    // 0x141320ae8: xor rbx, r11
    rbx = t162;

    // 0x141320aeb: imul rbx, rdi
    rbx = t163;

    // 0x141320aef: xor rbx, r9
    rbx = t164;

    // 0x141320afc: xor rdx, rbx
    rdx = t165;

    // 0x141320aff: or rdx, rcx
    rdx = t166;

    // 0x141320b0c: mov r11, r12
    r11 = v5016;

    // 0x141320b0f: mov r15, r12
    r15 = v5016;

    // 0x141320b12: xor r11, rdi
    r11 = t167;

    // 0x141320b15: imul r11, rdi
    r11 = t168;

    // 0x141320b19: mov rcx, r11
    rcx = v6168;

    // 0x141320b1c: shr rcx, 0x3c
    rcx = t169;

    // 0x141320b20: mov rbx, r11
    rbx = v6168;

    // 0x141320b23: shr rbx, 0x20
    rbx = t170;

    // 0x141320b27: shr rbx, cl
    rbx = t171;

    // 0x141320b2a: xor rbx, r11
    rbx = t172;

    // 0x141320b2d: imul rbx, rdi
    rbx = t173;

    // 0x141320b31: xor rbx, r9
    rbx = t174;

    // 0x141320b3e: xor rcx, rbx
    rcx = t175;

    // 0x141320b45: mov r12, qword ptr [rbp - 0x18]
    r12 = v3840;

    // 0x141320b4c: mov r8, r13
    r8 = v5784;

    // 0x141320b52: lea rdi, [rsi + rax]
    rdi = v5809;

    // 0x141320b56: add rdi, r14
    rdi = t176;

    // 0x141320b63: sub r11, rdi
    r11 = t177;

    // 0x141320b75: or rcx, rdx
    rcx = t178;

    // 0x141320b78: sete r10b
    r10 = t179;

    // 0x141320b7c: mov rbx, r10
    rbx = v6292;

    // 0x141320b89: mov r13, r15
    r13 = v6159;

    // 0x141320b8c: xor r13, rdx
    r13 = t180;

    // 0x141320b8f: imul r13, rdx
    r13 = t181;

    // 0x141320b93: mov rcx, r13
    rcx = v6307;

    // 0x141320b96: shr rcx, 0x3c
    rcx = t182;

    // 0x141320b9a: mov r15, r13
    r15 = v6307;

    // 0x141320b9d: shr r15, 0x20
    r15 = t183;

    // 0x141320ba1: shr r15, cl
    r15 = t184;

    // 0x141320ba7: xor r15, r13
    r15 = t185;

    // 0x141320baa: imul r15, rdx
    r15 = t186;

    // 0x141320bae: xor r15, r9
    r15 = t187;

    // 0x141320bb1: mov rcx, r15
    rcx = v6354;

    // 0x141320bb4: sub rcx, r14
    rcx = t188;

    // 0x141320bb7: sub rcx, rsi
    rcx = t189;

    // 0x141320bba: sub rcx, rax
    rcx = v6371;

    // 0x141320bbd: sub rcx, r11
    rcx = v6379;

    // 0x141320bca: add rax, rcx
    rax = t190;

    // 0x141320bcd: add rdi, qword ptr [rbp - 0xc8]
    rdi = t191;

    // 0x141320bd4: add rdi, r11
    rdi = v6405;

    // 0x141320be1: add rcx, rdi
    rcx = t192;

    // 0x141320be4: mov rdx, rcx
    rdx = v6423;

    // 0x141320beb: mov r11, r8
    r11 = v6232;

    // 0x141320bf7: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3162;

    // 0x141320c01: add rdx, rax
    rdx = v6431;

    // 0x141320c08: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2805;

    // 0x141320c0c: sub rsi, rdi
    rsi = v6484;

    // 0x141320c0f: mov rax, rsi
    rax = v6486;

    // 0x141320c12: mov r10, qword ptr [rbp - 0x10]
    r10 = v4994;

    // 0x141320c16: imul rax, r10
    rax = t193;

    // 0x141320c1a: add rdi, rax
    rdi = v6498;

    // 0x141320c1d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2831;

    // 0x141320c24: sub rcx, rdi
    rcx = t194;

    // 0x141320c27: mov r12, qword ptr [rbp - 0x70]
    r12 = v5334;

    // 0x141320c2b: imul rcx, r12
    rcx = v6512;

    // 0x141320c2f: add rax, rcx
    rax = t195;

    // 0x141320c32: sub rsi, rax
    rsi = t196;

    // 0x141320c35: mov rax, qword ptr [rbp - 0xa8]
    rax = v2931;

    // 0x141320c3c: sub rax, rdi
    rax = t197;

    // 0x141320c3f: add rdi, rcx
    rdi = t198;

    // 0x141320c42: sub rax, rcx
    rax = t199;

    // 0x141320c45: mov r13, qword ptr [rbp - 0x38]
    r13 = v5425;

    // 0x141320c49: mov rcx, r13
    rcx = v6568;

    // 0x141320c4c: imul rcx, rsi
    rcx = t200;

    // 0x141320c50: add rdi, rcx
    rdi = t201;

    // 0x141320c53: sub rax, rcx
    rax = t202;

    // 0x141320c56: sub rsi, rcx
    rsi = t203;

    // 0x141320c59: mov r9, qword ptr [rbp - 0x20]
    r9 = v5886;

    // 0x141320c5d: mov rcx, r9
    rcx = v6600;

    // 0x141320c60: mov r8, qword ptr [rbp - 0x28]
    r8 = v5796;

    // 0x141320c64: or rcx, r8
    rcx = v6604;

    // 0x141320c6e: imul rax, rcx
    rax = v6584;

    // 0x141320c72: add rdi, rax
    rdi = t204;

    // 0x141320c75: mov rcx, rsi
    rcx = v6592;

    // 0x141320c78: sub rcx, rax
    rcx = t205;

    // 0x141320c7b: mov rsi, rbx
    rsi = v6336;

    // 0x141320c7e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6261;

    // 0x141320c82: or rbx, rdx
    rbx = v6648;

    // 0x141320c89: add rcx, rdi
    rcx = v6628;

    // 0x141320c90: or r10, r12
    r10 = t206;

    // 0x141320c93: mov rax, rdx
    rax = v6648;

    // 0x141320c96: or rax, r8
    rax = v6604;

    // 0x141320c99: or rax, r10
    rax = t207;

    // 0x141320c9c: mov rdi, rsi
    rdi = v6646;

    // 0x141320ca6: or rdi, r9
    rdi = v6600;

    // 0x141320ca9: mov r14, r9
    r14 = v6600;

    // 0x141320cac: or rdi, rax
    rdi = v6696;

    // 0x141320caf: mov rax, qword ptr [rbp - 0x58]
    rax = v2818;

    // 0x141320cb3: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3051;

    // 0x141320cba: sub rax, rcx
    rax = t208;

    // 0x141320cbd: or rdi, r13
    rdi = t209;

    // 0x141320cc0: imul rax, rdi
    rax = t210;

    // 0x141320cc4: add rax, rcx
    rax = t211;

    // 0x141320ce5: xor r11, qword ptr [rbp - 0x68]
    r11 = t212;

    // 0x141320cf3: imul rax, r11
    rax = t213;

    // 0x141320cf7: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2931;

    // 0x141320cfe: sub rax, rcx
    rax = t214;

    // 0x141320d01: sub r11, rcx
    r11 = t215;

    // 0x141320d08: sub r11, rax
    r11 = v6816;

    // 0x141320d0f: add r11, rax
    r11 = v6824;

    // 0x141320d12: add r11, rcx
    r11 = v6806;

    // 0x141320d1f: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2945;

    // 0x141320d23: imul r12, rsi
    r12 = t216;

    // 0x141320d27: mov rax, qword ptr [rbp - 0x128]
    rax = v3079;

    // 0x141320d2e: sub rsi, rax
    rsi = v6858;

    // 0x141320d31: or r10, r13
    r10 = t217;

    // 0x141320d34: mov r13, r10
    r13 = v6874;

    // 0x141320d37: or r13, r8
    r13 = t218;

    // 0x141320d3a: mov r9, r8
    r9 = v6604;

    // 0x141320d3d: imul r13, rsi
    r13 = t219;

    // 0x141320d41: sub r12, rax
    r12 = v6860;

    // 0x141320d44: add rax, r13
    rax = v6892;

    // 0x141320d47: sub r12, r13
    r12 = t220;

    // 0x141320d4a: sub rsi, r13
    rsi = t221;

    // 0x141320d51: add rax, r12
    rax = v6904;

    // 0x141320d54: sub rsi, r12
    rsi = v6920;

    // 0x141320d5b: add rsi, rax
    rsi = v6932;

    // 0x141320d5e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3162;

    // 0x141320d65: mov rdx, r8
    rdx = v6960;

    // 0x141320d86: and rcx, r14
    rcx = v6984;

    // 0x141320da3: or rax, r8
    rax = v7018;

    // 0x141320da6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2973;

    // 0x141320daa: sub rcx, rax
    rcx = v7063;

    // 0x141320dad: imul rcx, rdi
    rcx = t222;

    // 0x141320db1: add rcx, rax
    rcx = v7073;

    // 0x141320dc2: mov r8, qword ptr [rbp - 0x78]
    r8 = v2857;

    // 0x141320dc9: mov r12, qword ptr [rbp - 0x48]
    r12 = v2986;

    // 0x141320ddd: imul r10, r12
    r10 = t223;

    // 0x141320de1: add rdi, r10
    rdi = t224;

    // 0x141320de4: sub rax, rdi
    rax = t225;

    // 0x141320df1: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4550;

    // 0x141320df8: imul rcx, rdx
    rcx = t226;

    // 0x141320dfc: add rdx, rax
    rdx = t227;

    // 0x141320dff: add rcx, rax
    rcx = t228;

    // 0x141320e02: sub r12, r10
    r12 = t229;

    // 0x141320e05: imul rdx, r9
    rdx = v7155;

    // 0x141320e09: sub rcx, rdx
    rcx = t230;

    // 0x141320e0c: sub r12, rdx
    r12 = t231;

    // 0x141320e0f: add rdx, rdi
    rdx = t232;

    // 0x141320e12: mov r14, qword ptr [rbp - 0x20]
    r14 = v5886;

    // 0x141320e1a: sub r12, rcx
    r12 = v7191;

    // 0x141320e1d: add rdx, rcx
    rdx = v7199;

    // 0x141320e2a: add rcx, rdx
    rcx = t233;

    // 0x141320e31: add rcx, r12
    rcx = v7231;

    // 0x141320e3e: mov rdx, r8
    rdx = v7098;

    // 0x141320e44: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2999;

    // 0x141320e4b: sub rax, rdi
    rax = t234;

    // 0x141320e58: add r13, rax
    r13 = t235;

    // 0x141320e5f: add r13, rdi
    r13 = v7262;

    // 0x141320e62: mov r12, qword ptr [rbp - 0xe0]
    r12 = v5287;

    // 0x141320e69: or r12, qword ptr [rbp - 0xe8]
    r12 = t236;

    // 0x141320e82: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2844;

    // 0x141320e89: imul r9, rdi
    r9 = t237;

    // 0x141320e94: or r12, qword ptr [rbp - 0xf0]
    r12 = t238;

    // 0x141320e9b: setne dl
    rdx = t239;

    // 0x141320e9e: mov r12, qword ptr [rbp - 0x118]
    r12 = v3705;

    // 0x141320ea5: or r12, qword ptr [rbp - 0x120]
    r12 = v3625;

    // 0x141320eac: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x141320eb3: mov r10, qword ptr [rbp - 0x18]
    r10 = v6465;

    // 0x141320ebb: mov r10, qword ptr [rbp - 0x50]
    r10 = v6661;

    // 0x141320ec4: mov r10, qword ptr [rbp - 0x58]
    r10 = v6755;

    // 0x141320eda: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7077;

    // 0x141320ef6: setne cl
    rcx = t240;

    // 0x141320ef9: and cl, dl
    rcx = t240;

    // 0x141320efb: or cl, r8b
    rcx = t240;

    // 0x141320f09: mov rdx, rcx
    rdx = v7469;

    // 0x141320f0c: mov r13, qword ptr [rbp - 0x28]
    r13 = v5796;

    // 0x141320f10: or rdx, r13
    rdx = v7478;

    // 0x141320f13: mov r8, rdi
    r8 = v7311;

    // 0x141320f16: imul rdx, rdi
    rdx = v7311;

    // 0x141320f24: mov r11, rdx
    r11 = v7489;

    // 0x141320f27: imul r11, rsi
    r11 = t241;

    // 0x141320f2b: add r11, r9
    r11 = t242;

    // 0x141320f38: imul rdx, rdi
    rdx = t243;

    // 0x141320f46: imul rdi, r8
    rdi = t244;

    // 0x141320f4a: imul r8, rsi
    r8 = t245;

    // 0x141320f4e: add rdi, rdx
    rdi = t246;

    // 0x141320f51: add r8, rdx
    r8 = t247;

    // 0x141320f54: mov rdx, r8
    rdx = v7533;

    // 0x141320f5b: add r11, rdi
    r11 = v7501;

    // 0x141320f5e: sub rdx, rdi
    rdx = v7541;

    // 0x141320f65: add rdx, r11
    rdx = v7547;

    // 0x141320f70: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2831;

    // 0x141320f77: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3012;

    // 0x141320f7b: sub rsi, rdx
    rsi = t248;

    // 0x141320f7e: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v6606;

    // 0x141320f85: or rdi, rbx
    rdi = v7598;

    // 0x141320f88: or rcx, rdi
    rcx = v7600;

    // 0x141320f8b: imul rcx, rsi
    rcx = v7590;

    // 0x141320f8f: add rcx, rdx
    rcx = t249;

    // 0x141320fa4: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3025;

    // 0x141320fb3: add rcx, rdx
    rcx = v7639;

    // 0x141320fc8: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3038;

    // 0x141320fcf: imul rcx, rdx
    rcx = t250;

    // 0x141320fd7: add rcx, rdx
    rcx = v7670;

    // 0x141320fe2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4994;

    // 0x141320fe8: or rax, rdi
    rax = v7600;

    // 0x141320feb: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3064;

    // 0x141320ff2: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3404;

    // 0x141320ff9: sub rcx, rdx
    rcx = v7715;

    // 0x141320ffc: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5425;

    // 0x141321000: or rax, rdi
    rax = t251;

    // 0x141321003: imul rax, rcx
    rax = t252;

    // 0x141321007: add rax, rdx
    rax = v7736;

    // 0x141321012: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5454;

    // 0x141321019: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5917;

    // 0x141321031: add rax, rcx
    rax = v7759;

    // 0x141321041: mov r10, qword ptr [rbp - 0x30]
    r10 = v6261;

    // 0x141321049: sub r15, rax
    r15 = t253;

    // 0x14132104c: sub r15, rcx
    r15 = v7809;

    // 0x141321059: add rdx, r15
    rdx = t254;

    // 0x141321063: add rax, rcx
    rax = v7835;

    // 0x141321073: mov r11, qword ptr [rbp - 0xd8]
    r11 = v6646;

    // 0x14132107e: add rcx, rdx
    rcx = v7853;

    // 0x141321093: imul rax, rsi
    rax = t255;

    // 0x1413210a1: imul rdx, rsi
    rdx = t256;

    // 0x1413210af: add rcx, rdx
    rcx = t257;

    // 0x1413210b2: imul rcx, qword ptr [rbp - 0x70]
    rcx = v7900;

    // 0x1413210b7: sub rdx, rcx
    rdx = t258;

    // 0x1413210c4: add rsi, rdx
    rsi = t259;

    // 0x1413210c7: imul rsi, rdi
    rsi = t260;

    // 0x1413210cb: sub rdx, rsi
    rdx = t261;

    // 0x1413210d8: add rdi, rdx
    rdi = t262;

    // 0x1413210db: imul rdi, r13
    rdi = v7944;

    // 0x1413210df: sub rdx, rdi
    rdx = t263;

    // 0x1413210ec: add r8, rdx
    r8 = t264;

    // 0x1413210f3: sub rdx, r8
    rdx = v7956;

    // 0x141321100: add r9, rdx
    r9 = t265;

    // 0x141321107: sub rdx, r9
    rdx = v7978;

    // 0x141321114: add r10, rdx
    r10 = t266;

    // 0x14132111b: add rax, qword ptr [rbp - 0xc0]
    rax = t267;

    // 0x141321122: add rax, rcx
    rax = t268;

    // 0x141321125: add rax, rsi
    rax = t269;

    // 0x141321128: add rax, rdi
    rax = t270;

    // 0x14132112b: add rax, r8
    rax = v8046;

    // 0x14132112e: add rax, r9
    rax = v8054;

    // 0x141321131: add rax, r10
    rax = v8062;

    // 0x14132113e: add rcx, rax
    rcx = t271;

    // 0x141321141: add rcx, qword ptr [rbp - 0x18]
    rcx = t272;

    // 0x14132114c: pop rbp
    rbp = v2057;

    // 0x140397017: mov rsp, r12
    rsp = v7344;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7359;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7372;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6848;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6952;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7407;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7243;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7286;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7567;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7618;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7649;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7680;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7740;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140397027: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t273;
    *(uint8_t*)0x7fff001fee4e = t274;
    *(uint8_t*)0x7fff001fee4d = t275;
    *(uint8_t*)0x7fff001fee4c = t276;
    *(uint8_t*)0x7fff001fee4b = t277;
    *(uint8_t*)0x7fff001fee4a = t278;
    *(uint8_t*)0x7fff001fee49 = t279;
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
    *(uint8_t*)0x7fff001fee77 = t280;
    *(uint8_t*)0x7fff001fee76 = t281;
    *(uint8_t*)0x7fff001fee75 = t282;
    *(uint8_t*)0x7fff001fee74 = t283;
    *(uint8_t*)0x7fff001fee73 = t284;
    *(uint8_t*)0x7fff001fee72 = t285;
    *(uint8_t*)0x7fff001fee71 = t286;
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
    *(uint8_t*)0x7fff001fee97 = t287;
    *(uint8_t*)0x7fff001fee96 = t288;
    *(uint8_t*)0x7fff001fee95 = t289;
    *(uint8_t*)0x7fff001fee94 = t290;
    *(uint8_t*)0x7fff001fee93 = t291;
    *(uint8_t*)0x7fff001fee92 = t292;
    *(uint8_t*)0x7fff001fee91 = t293;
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
    *(uint8_t*)0x7fff001feecf = t294;
    *(uint8_t*)0x7fff001feece = t295;
    *(uint8_t*)0x7fff001feecd = t296;
    *(uint8_t*)0x7fff001feecc = t297;
    *(uint8_t*)0x7fff001feecb = t298;
    *(uint8_t*)0x7fff001feeca = t299;
    *(uint8_t*)0x7fff001feec9 = t300;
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
    *(uint8_t*)0x7fff001fee27 = t301;
    *(uint8_t*)0x7fff001fee26 = t302;
    *(uint8_t*)0x7fff001fee25 = t303;
    *(uint8_t*)0x7fff001fee24 = t304;
    *(uint8_t*)0x7fff001fee23 = t305;
    *(uint8_t*)0x7fff001fee22 = t306;
    *(uint8_t*)0x7fff001fee21 = t307;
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
    *(uint8_t*)0x7fff001fef2f = t308;
    *(uint8_t*)0x7fff001fef2e = t309;
    *(uint8_t*)0x7fff001fef2d = t310;
    *(uint8_t*)0x7fff001fef2c = t311;
    *(uint8_t*)0x7fff001fef2b = t312;
    *(uint8_t*)0x7fff001fef2a = t313;
    *(uint8_t*)0x7fff001fef29 = t314;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t315;
    *(uint8_t*)0x7fff001fef3e = t316;
    *(uint8_t*)0x7fff001fef3d = t317;
    *(uint8_t*)0x7fff001fef3c = t318;
    *(uint8_t*)0x7fff001fef3b = t319;
    *(uint8_t*)0x7fff001fef3a = t320;
    *(uint8_t*)0x7fff001fef39 = t321;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t322;
    *(uint8_t*)0x7fff001fef46 = t323;
    *(uint8_t*)0x7fff001fef45 = t324;
    *(uint8_t*)0x7fff001fef44 = t325;
    *(uint8_t*)0x7fff001fef43 = t326;
    *(uint8_t*)0x7fff001fef42 = t327;
    *(uint8_t*)0x7fff001fef41 = t328;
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
    *(uint8_t*)0x7fff001fef67 = t329;
    *(uint8_t*)0x7fff001fef66 = t330;
    *(uint8_t*)0x7fff001fef65 = t331;
    *(uint8_t*)0x7fff001fef64 = t332;
    *(uint8_t*)0x7fff001fef63 = t333;
    *(uint8_t*)0x7fff001fef62 = t334;
    *(uint8_t*)0x7fff001fef61 = t335;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t336;
    *(uint8_t*)0x7fff001fef96 = t337;
    *(uint8_t*)0x7fff001fef95 = t338;
    *(uint8_t*)0x7fff001fef94 = t339;
    *(uint8_t*)0x7fff001fef93 = t340;
    *(uint8_t*)0x7fff001fef92 = t341;
    *(uint8_t*)0x7fff001fef91 = t342;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t343;
    *(uint8_t*)0x7fff001fef9e = t344;
    *(uint8_t*)0x7fff001fef9d = t345;
    *(uint8_t*)0x7fff001fef9c = t346;
    *(uint8_t*)0x7fff001fef9b = t347;
    *(uint8_t*)0x7fff001fef9a = t348;
    *(uint8_t*)0x7fff001fef99 = t349;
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
    *(uint8_t*)0x7fff001fefb7 = t350;
    *(uint8_t*)0x7fff001fefb6 = t351;
    *(uint8_t*)0x7fff001fefb5 = t352;
    *(uint8_t*)0x7fff001fefb4 = t353;
    *(uint8_t*)0x7fff001fefb3 = t354;
    *(uint8_t*)0x7fff001fefb2 = t355;
    *(uint8_t*)0x7fff001fefb1 = t356;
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

    // 0x14039ae34: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141180963: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141180974: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141320029: push rbp
    *(uint8_t*)0x7fff001fee37 = t329;
    *(uint8_t*)0x7fff001fee36 = t330;
    *(uint8_t*)0x7fff001fee35 = t331;
    *(uint8_t*)0x7fff001fee34 = t332;
    *(uint8_t*)0x7fff001fee33 = t333;
    *(uint8_t*)0x7fff001fee32 = t334;
    *(uint8_t*)0x7fff001fee31 = t335;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141320038: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x95;
    *(uint8_t*)0x7fff001fed6e = 0x5b;
    *(uint8_t*)0x7fff001fed6d = 0xc7;
    *(uint8_t*)0x7fff001fed6c = 0x14;
    *(uint8_t*)0x7fff001fed6b = 0xba;
    *(uint8_t*)0x7fff001fed6a = 0x54;
    *(uint8_t*)0x7fff001fed69 = 0x81;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x141320044: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t357;
    *(uint8_t*)0x7fff001fede6 = t358;
    *(uint8_t*)0x7fff001fede5 = t359;
    *(uint8_t*)0x7fff001fede4 = t360;
    *(uint8_t*)0x7fff001fede3 = t361;
    *(uint8_t*)0x7fff001fede2 = t362;
    *(uint8_t*)0x7fff001fede1 = t363;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x14132004d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t364;
    *(uint8_t*)0x7fff001fedde = t365;
    *(uint8_t*)0x7fff001feddd = t366;
    *(uint8_t*)0x7fff001feddc = t367;
    *(uint8_t*)0x7fff001feddb = t368;
    *(uint8_t*)0x7fff001fedda = t369;
    *(uint8_t*)0x7fff001fedd9 = t370;
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x141320056: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v2831;

    // 0x141320065: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t371;
    *(uint8_t*)0x7fff001fed9e = t372;
    *(uint8_t*)0x7fff001fed9d = t373;
    *(uint8_t*)0x7fff001fed9c = t374;
    *(uint8_t*)0x7fff001fed9b = t375;
    *(uint8_t*)0x7fff001fed9a = t376;
    *(uint8_t*)0x7fff001fed99 = t377;
    *(uint64_t*)0x7fff001fed98 = v2844;

    // 0x14132008b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x871992c65ed5945b;

    // 0x14132008e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14132009f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x871992c65ed5945c;

    // 0x1413200d7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t378;
    *(uint8_t*)0x7fff001fedb6 = t379;
    *(uint8_t*)0x7fff001fedb5 = t380;
    *(uint8_t*)0x7fff001fedb4 = t381;
    *(uint8_t*)0x7fff001fedb3 = t382;
    *(uint8_t*)0x7fff001fedb2 = t383;
    *(uint8_t*)0x7fff001fedb1 = t384;
    *(uint64_t*)0x7fff001fedb0 = v2945;

    // 0x1413200e3: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2958;

    // 0x1413200f7: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t385;
    *(uint8_t*)0x7fff001fedd6 = t386;
    *(uint8_t*)0x7fff001fedd5 = t387;
    *(uint8_t*)0x7fff001fedd4 = t388;
    *(uint8_t*)0x7fff001fedd3 = t389;
    *(uint8_t*)0x7fff001fedd2 = t390;
    *(uint8_t*)0x7fff001fedd1 = t391;
    *(uint64_t*)0x7fff001fedd0 = v2973;

    // 0x141320103: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2986;

    // 0x14132010f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t392;
    *(uint8_t*)0x7fff001fedae = t393;
    *(uint8_t*)0x7fff001fedad = t394;
    *(uint8_t*)0x7fff001fedac = t395;
    *(uint8_t*)0x7fff001fedab = t396;
    *(uint8_t*)0x7fff001fedaa = t397;
    *(uint8_t*)0x7fff001feda9 = t398;
    *(uint64_t*)0x7fff001feda8 = v2999;

    // 0x14132011e: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t399;
    *(uint8_t*)0x7fff001fedce = t400;
    *(uint8_t*)0x7fff001fedcd = t401;
    *(uint8_t*)0x7fff001fedcc = t402;
    *(uint8_t*)0x7fff001fedcb = t403;
    *(uint8_t*)0x7fff001fedca = t404;
    *(uint8_t*)0x7fff001fedc9 = t405;
    *(uint64_t*)0x7fff001fedc8 = v3012;

    // 0x14132012a: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3025;

    // 0x141320139: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t406;
    *(uint8_t*)0x7fff001feda6 = t407;
    *(uint8_t*)0x7fff001feda5 = t408;
    *(uint8_t*)0x7fff001feda4 = t409;
    *(uint8_t*)0x7fff001feda3 = t410;
    *(uint8_t*)0x7fff001feda2 = t411;
    *(uint8_t*)0x7fff001feda1 = t412;
    *(uint64_t*)0x7fff001feda0 = v3038;

    // 0x141320148: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t413;
    *(uint8_t*)0x7fff001fed26 = t414;
    *(uint8_t*)0x7fff001fed25 = t415;
    *(uint8_t*)0x7fff001fed24 = t416;
    *(uint8_t*)0x7fff001fed23 = t417;
    *(uint8_t*)0x7fff001fed22 = t418;
    *(uint8_t*)0x7fff001fed21 = t419;
    *(uint64_t*)0x7fff001fed20 = v3051;

    // 0x141320157: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t420;
    *(uint8_t*)0x7fff001fecfe = t421;
    *(uint8_t*)0x7fff001fecfd = t422;
    *(uint8_t*)0x7fff001fecfc = t423;
    *(uint8_t*)0x7fff001fecfb = t424;
    *(uint8_t*)0x7fff001fecfa = t425;
    *(uint8_t*)0x7fff001fecf9 = t426;
    *(uint64_t*)0x7fff001fecf8 = v3064;

    // 0x14132016c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3079;

    // 0x14132019d: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v2971;

    // 0x1413201b5: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3162;

    // 0x1413201bf: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t427;
    *(uint8_t*)0x7fff001fed8e = t428;
    *(uint8_t*)0x7fff001fed8d = t429;
    *(uint8_t*)0x7fff001fed8c = t430;
    *(uint8_t*)0x7fff001fed8b = t431;
    *(uint8_t*)0x7fff001fed8a = t432;
    *(uint8_t*)0x7fff001fed89 = t433;
    *(uint64_t*)0x7fff001fed88 = v2931;

    // 0x1413201e8: cmp rsi, 0x10
    *(bytes<0>*)<sym> = t434;

    // 0x1413201ec: adc r8d, 0
    *(bytes<0>*)<sym> = t435;

    // 0x14132021b: cmp r14, r8
    *(bytes<0>*)<sym> = 0x331cba147e6f7b46;

    // 0x141320232: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3294;

    // 0x1413202dd: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3404;

    // 0x141320313: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3489;

    // 0x141320336: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3625;

    // 0x14132037d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3705;

    // 0x14132038e: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3727;

    // 0x1413203a9: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2899;

    // 0x1413203e3: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xcffe636a773671e2;

    // 0x1413203ea: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3840;

    // 0x14132041f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3916;

    // 0x14132042d: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0xaf;
    *(uint8_t*)0x7fff001fedbe = 0x6a;
    *(uint8_t*)0x7fff001fedbd = 0xba;
    *(uint8_t*)0x7fff001fedbc = 0x67;
    *(uint8_t*)0x7fff001fedbb = 0x33;
    *(uint8_t*)0x7fff001fedba = 0x21;
    *(uint8_t*)0x7fff001fedb9 = 0x24;
    *(uint64_t*)0x7fff001fedb8 = v2857;

    // 0x141320455: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3982;

    // 0x14132048d: mov r15d, r10d
    *(bytes<0>*)<sym> = t436;

    // 0x141320490: and r15d, r14d
    *(bytes<0>*)<sym> = t437;

    // 0x1413204d2: lea esi, [rax + r10]
    *(bytes<0>*)<sym> = t436;

    // 0x1413204eb: and r13d, r14d
    *(bytes<0>*)<sym> = t438;

    // 0x1413204ee: and esi, r14d
    *(bytes<0>*)<sym> = t438;

    // 0x1413204f8: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x141320506: lea r9d, [r12 + rcx]
    *(bytes<0>*)<sym> = t439;

    // 0x14132050a: and ecx, r14d
    *(bytes<0>*)<sym> = t440;

    // 0x141320510: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14132051a: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141320527: and r13d, r14d
    *(bytes<0>*)<sym> = t441;

    // 0x141320530: and r14d, r9d
    *(bytes<0>*)<sym> = t442;

    // 0x14132055a: cmp ecx, r13d
    *(bytes<0>*)<sym> = t443;

    // 0x141320565: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141320572: or ecx, eax
    *(bytes<0>*)<sym> = t444;

    // 0x141320576: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141320584: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141320597: add r9d, r10d
    *(bytes<0>*)<sym> = t445;

    // 0x14132059a: add r9d, ecx
    *(bytes<0>*)<sym> = t446;

    // 0x1413205b4: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t447;
    *(uint8_t*)0x7fff001fed36 = t448;
    *(uint8_t*)0x7fff001fed35 = t449;
    *(uint8_t*)0x7fff001fed34 = t450;
    *(uint8_t*)0x7fff001fed33 = t451;
    *(uint8_t*)0x7fff001fed32 = t452;
    *(uint8_t*)0x7fff001fed31 = t453;
    *(uint64_t*)0x7fff001fed30 = v4550;

    // 0x14132072a: cmp r10, rcx
    *(bytes<0>*)<sym> = t454;

    // 0x141320735: and ecx, edi
    *(bytes<0>*)<sym> = t455;

    // 0x14132073a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t456;
    *(uint8_t*)0x7fff001fee26 = t457;
    *(uint8_t*)0x7fff001fee25 = t458;
    *(uint8_t*)0x7fff001fee24 = t459;
    *(uint8_t*)0x7fff001fee23 = t460;
    *(uint8_t*)0x7fff001fee22 = t461;
    *(uint8_t*)0x7fff001fee21 = t462;
    *(uint64_t*)0x7fff001fee20 = v4994;

    // 0x1413207d2: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t463;
    *(uint8_t*)0x7fff001fed46 = t464;
    *(uint8_t*)0x7fff001fed45 = t465;
    *(uint8_t*)0x7fff001fed44 = t466;
    *(uint8_t*)0x7fff001fed43 = t467;
    *(uint8_t*)0x7fff001fed42 = t468;
    *(uint8_t*)0x7fff001fed41 = t469;
    *(uint64_t*)0x7fff001fed40 = v5167;

    // 0x1413207f3: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t470;
    *(uint8_t*)0x7fff001fed4e = t471;
    *(uint8_t*)0x7fff001fed4d = t472;
    *(uint8_t*)0x7fff001fed4c = t473;
    *(uint8_t*)0x7fff001fed4b = t474;
    *(uint8_t*)0x7fff001fed4a = t475;
    *(uint8_t*)0x7fff001fed49 = t476;
    *(uint64_t*)0x7fff001fed48 = v5207;

    // 0x141320839: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t477;
    *(uint8_t*)0x7fff001fed56 = t478;
    *(uint8_t*)0x7fff001fed55 = t479;
    *(uint8_t*)0x7fff001fed54 = t480;
    *(uint8_t*)0x7fff001fed53 = t481;
    *(uint8_t*)0x7fff001fed52 = t482;
    *(uint8_t*)0x7fff001fed51 = t483;
    *(uint64_t*)0x7fff001fed50 = v5287;

    // 0x141320862: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5334;

    // 0x1413208a3: or r9d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t484;

    // 0x1413208a7: and r9d, r11d
    *(bytes<0>*)<sym> = t485;

    // 0x1413208aa: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t486;
    *(uint8_t*)0x7fff001fedfe = t487;
    *(uint8_t*)0x7fff001fedfd = t488;
    *(uint8_t*)0x7fff001fedfc = t489;
    *(uint8_t*)0x7fff001fedfb = t490;
    *(uint8_t*)0x7fff001fedfa = t491;
    *(uint8_t*)0x7fff001fedf9 = t492;
    *(uint64_t*)0x7fff001fedf8 = v5425;

    // 0x1413208b9: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x59;
    *(uint8_t*)0x7fff001fed3e = 0xcd;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0xad;
    *(uint8_t*)0x7fff001fed3b = 0x59;
    *(uint8_t*)0x7fff001fed3a = 0xf8;
    *(uint8_t*)0x7fff001fed39 = 0x53;
    *(uint64_t*)0x7fff001fed38 = v5454;

    // 0x1413209e1: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5796;

    // 0x141320a29: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0x7fff001ff00f = t493;
    *(uint8_t*)0x7fff001ff00e = t494;
    *(uint8_t*)0x7fff001ff00d = t495;
    *(uint8_t*)0x7fff001ff00c = t496;
    *(uint8_t*)0x7fff001ff00b = t497;
    *(uint8_t*)0x7fff001ff00a = t498;
    *(uint8_t*)0x7fff001ff009 = t499;
    *(uint64_t*)0x7fff001ff008 = v4640;

    // 0x141320a33: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5886;

    // 0x141320a41: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x64;
    *(uint8_t*)0x7fff001fedf6 = 0x1d;
    *(uint8_t*)0x7fff001fedf5 = 0x5c;
    *(uint8_t*)0x7fff001fedf4 = 0xad;
    *(uint8_t*)0x7fff001fedf3 = 0xd1;
    *(uint8_t*)0x7fff001fedf2 = 0x2c;
    *(uint8_t*)0x7fff001fedf1 = 0x7c;
    *(uint64_t*)0x7fff001fedf0 = v5917;

    // 0x141320b6a: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6261;

    // 0x141320c04: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t500;
    *(uint8_t*)0x7fff001fee1e = t501;
    *(uint8_t*)0x7fff001fee1d = t502;
    *(uint8_t*)0x7fff001fee1c = t503;
    *(uint8_t*)0x7fff001fee1b = t504;
    *(uint8_t*)0x7fff001fee1a = t505;
    *(uint8_t*)0x7fff001fee19 = t506;
    *(uint64_t*)0x7fff001fee18 = v6465;

    // 0x141320c67: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6606;

    // 0x141320c8c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t507;
    *(uint8_t*)0x7fff001fede6 = t508;
    *(uint8_t*)0x7fff001fede5 = t509;
    *(uint8_t*)0x7fff001fede4 = t510;
    *(uint8_t*)0x7fff001fede3 = t511;
    *(uint8_t*)0x7fff001fede2 = t512;
    *(uint8_t*)0x7fff001fede1 = t513;
    *(uint64_t*)0x7fff001fede0 = v6661;

    // 0x141320c9f: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6646;

    // 0x141320cc7: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t514;
    *(uint8_t*)0x7fff001fedde = t515;
    *(uint8_t*)0x7fff001feddd = t516;
    *(uint8_t*)0x7fff001feddc = t517;
    *(uint8_t*)0x7fff001feddb = t518;
    *(uint8_t*)0x7fff001fedda = t519;
    *(uint8_t*)0x7fff001fedd9 = t520;
    *(uint64_t*)0x7fff001fedd8 = v6755;

    // 0x141320d8b: cmp rcx, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x141320d96: cmp rcx, r8
    *(bytes<0>*)<sym> = v6986;

    // 0x141320db4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t521;
    *(uint8_t*)0x7fff001fedd6 = t522;
    *(uint8_t*)0x7fff001fedd5 = t523;
    *(uint8_t*)0x7fff001fedd4 = t524;
    *(uint8_t*)0x7fff001fedd3 = t525;
    *(uint8_t*)0x7fff001fedd2 = t526;
    *(uint8_t*)0x7fff001fedd1 = t527;
    *(uint64_t*)0x7fff001fedd0 = v7077;

    // 0x141320eb7: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t528;
    *(uint8_t*)0x7fff001fee46 = t529;
    *(uint8_t*)0x7fff001fee45 = t530;
    *(uint8_t*)0x7fff001fee44 = t531;
    *(uint8_t*)0x7fff001fee43 = t532;
    *(uint8_t*)0x7fff001fee42 = t533;
    *(uint8_t*)0x7fff001fee41 = t534;
    *(uint64_t*)0x7fff001fee40 = v7346;

    // 0x141320ebf: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t535;
    *(uint8_t*)0x7fff001fee4e = t536;
    *(uint8_t*)0x7fff001fee4d = t537;
    *(uint8_t*)0x7fff001fee4c = t538;
    *(uint8_t*)0x7fff001fee4b = t539;
    *(uint8_t*)0x7fff001fee4a = t540;
    *(uint8_t*)0x7fff001fee49 = t541;
    *(uint64_t*)0x7fff001fee48 = v7359;

    // 0x141320ec8: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t542;
    *(uint8_t*)0x7fff001fee76 = t543;
    *(uint8_t*)0x7fff001fee75 = t544;
    *(uint8_t*)0x7fff001fee74 = t545;
    *(uint8_t*)0x7fff001fee73 = t546;
    *(uint8_t*)0x7fff001fee72 = t547;
    *(uint8_t*)0x7fff001fee71 = t548;
    *(uint64_t*)0x7fff001fee70 = v7372;

    // 0x141320ecd: mov qword ptr [r12 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t549;
    *(uint8_t*)0x7fff001fee96 = t550;
    *(uint8_t*)0x7fff001fee95 = t551;
    *(uint8_t*)0x7fff001fee94 = t552;
    *(uint8_t*)0x7fff001fee93 = t553;
    *(uint8_t*)0x7fff001fee92 = t554;
    *(uint8_t*)0x7fff001fee91 = t555;
    *(uint64_t*)0x7fff001fee90 = v6848;

    // 0x141320ed2: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t556;
    *(uint8_t*)0x7fff001feece = t557;
    *(uint8_t*)0x7fff001feecd = t558;
    *(uint8_t*)0x7fff001feecc = t559;
    *(uint8_t*)0x7fff001feecb = t560;
    *(uint8_t*)0x7fff001feeca = t561;
    *(uint8_t*)0x7fff001feec9 = t562;
    *(uint64_t*)0x7fff001feec8 = v6952;

    // 0x141320ede: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t563;
    *(uint8_t*)0x7fff001fef2e = t564;
    *(uint8_t*)0x7fff001fef2d = t565;
    *(uint8_t*)0x7fff001fef2c = t566;
    *(uint8_t*)0x7fff001fef2b = t567;
    *(uint8_t*)0x7fff001fef2a = t568;
    *(uint8_t*)0x7fff001fef29 = t569;
    *(uint64_t*)0x7fff001fef28 = v7407;

    // 0x141320ee6: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t570;
    *(uint8_t*)0x7fff001fef36 = t571;
    *(uint8_t*)0x7fff001fef35 = t572;
    *(uint8_t*)0x7fff001fef34 = t573;
    *(uint8_t*)0x7fff001fef33 = t574;
    *(uint8_t*)0x7fff001fef32 = t575;
    *(uint8_t*)0x7fff001fef31 = t576;
    *(uint64_t*)0x7fff001fef30 = v7243;

    // 0x141320eee: mov qword ptr [r12 + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t577;
    *(uint8_t*)0x7fff001fef3e = t578;
    *(uint8_t*)0x7fff001fef3d = t579;
    *(uint8_t*)0x7fff001fef3c = t580;
    *(uint8_t*)0x7fff001fef3b = t581;
    *(uint8_t*)0x7fff001fef3a = t582;
    *(uint8_t*)0x7fff001fef39 = t583;
    *(uint64_t*)0x7fff001fef38 = v7286;

    // 0x141320f68: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t584;
    *(uint8_t*)0x7fff001fef46 = t585;
    *(uint8_t*)0x7fff001fef45 = t586;
    *(uint8_t*)0x7fff001fef44 = t587;
    *(uint8_t*)0x7fff001fef43 = t588;
    *(uint8_t*)0x7fff001fef42 = t589;
    *(uint8_t*)0x7fff001fef41 = t590;
    *(uint64_t*)0x7fff001fef40 = v7567;

    // 0x141320f92: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t591;
    *(uint8_t*)0x7fff001fef66 = t592;
    *(uint8_t*)0x7fff001fef65 = t593;
    *(uint8_t*)0x7fff001fef64 = t594;
    *(uint8_t*)0x7fff001fef63 = t595;
    *(uint8_t*)0x7fff001fef62 = t596;
    *(uint8_t*)0x7fff001fef61 = t597;
    *(uint64_t*)0x7fff001fef60 = v7618;

    // 0x141320fb6: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7649;

    // 0x141320fda: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t598;
    *(uint8_t*)0x7fff001fef96 = t599;
    *(uint8_t*)0x7fff001fef95 = t600;
    *(uint8_t*)0x7fff001fef94 = t601;
    *(uint8_t*)0x7fff001fef93 = t602;
    *(uint8_t*)0x7fff001fef92 = t603;
    *(uint8_t*)0x7fff001fef91 = t604;
    *(uint64_t*)0x7fff001fef90 = v7680;

    // 0x14132100a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t605;
    *(uint8_t*)0x7fff001fefb6 = t606;
    *(uint8_t*)0x7fff001fefb5 = t607;
    *(uint8_t*)0x7fff001fefb4 = t608;
    *(uint8_t*)0x7fff001fefb3 = t609;
    *(uint8_t*)0x7fff001fefb2 = t610;
    *(uint8_t*)0x7fff001fefb1 = t611;
    *(uint64_t*)0x7fff001fefb0 = v7740;

    // 0x141321081: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x60;
    *(uint8_t*)0x7fff001fefde = 0xa7;
    *(uint8_t*)0x7fff001fefdd = 0xa5;
    *(uint8_t*)0x7fff001fefdc = 0x65;
    *(uint8_t*)0x7fff001fefdb = 0x4e;
    *(uint8_t*)0x7fff001fefda = 0x4c;
    *(uint8_t*)0x7fff001fefd9 = 0xc1;
    *(uint64_t*)0x7fff001fefd8 = v7867;

    // 0x14039701a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x70;
    *(uint64_t*)0x7fff001fee38 = 0x14039701f;

    // 0x140397027: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x70;
    *(uint64_t*)0x7fff001feff8 = 0x14039702b;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;
```
