# Devirtualized pseudocode — chain driver_140491b8e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140491b8e` |
| seed | `0x62a6c8ad901a2853` |
| insns_emulated | `3963` |
| expected_insns | `1049` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25c10` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1036 |
| raw mem_writes | 6836 |
| stmts after lifting | 2326 |
| constant-only writes before fold | 1147 |
| constant-only writes after fold  | 1147 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 592 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.25 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25c12
```

## CSE common sub-expressions

```
    t1 = (v2861 + v2844)
    t2 = (v2911 - v2901)
    t3 = (v2921 + v2913)
    t4 = (0x10 + v2931)
    t5 = (v3190 & v3188)
    t6 = (v3175 >> 0x21)
    t7 = zext<?>(v3223)
    t8 = (v3224 << 0x21)
    t9 = (v3192 + v3241)
   t10 = (v3249 - v2971)
   t11 = (v3257 + v3232)
   t12 = (v4001 & v3997)
   t13 = zext<?>(v4032)
   t14 = zext<?>(v4035)
   t15 = (v4043 >> 0x27)
   t16 = zext<?>(v4144)
   t17 = (v4157 >> 0x19)
   t18 = zext<?>(v4182)
   t19 = zext<?>(v4190)
   t20 = (v4198 >> 0x1a)
   t21 = zext<?>(v4227)
   t22 = zext<?>(v4230)
   t23 = zext<?>(v4282)
   t24 = zext<?>(v4306)
   t25 = (v4298 << 0x1a)
   t26 = (v4191 | v4314)
   t27 = (v4351 >> 0x33)
   t28 = (v4030 >> 0x34)
   t29 = concat(0x0, (((~(v4390) & ~(v4394)) == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v4429)
   t31 = zext<?>(v4508)
   t32 = zext<?>(v4517)
   t33 = (v4534 & v4321)
   t34 = (v4526 << 0x34)
   t35 = (v4536 | v4543)
   t36 = (v4586 + v4550)
   t37 = (v4586 + v3012)
   t38 = (v4652 ^ v4648)
   t39 = (v4654 * v4648)
   t40 = (v4665 >> 0x3c)
   t41 = (v4674 >> 0x20)
   t42 = (v4676 >> (zext<64>(extract<7:0>(v4667)) & 0x3f))
   t43 = (v4683 ^ v4661)
   t44 = (v4699 ^ v4697)
   t45 = (v4701 * v4697)
   t46 = (v4712 >> 0x3c)
   t47 = (v4721 >> 0x20)
   t48 = (v4723 >> (zext<64>(extract<7:0>(v4714)) & 0x3f))
   t49 = (v4690 * v4648)
   t50 = (v4730 ^ v4708)
   t51 = (v4741 * v4697)
   t52 = (v4748 ^ v4737)
   t53 = (v4761 ^ v4759)
   t54 = (v4765 * v4759)
   t55 = (v4776 >> 0x3c)
   t56 = (v4785 >> 0x20)
   t57 = (v4787 >> (zext<64>(extract<7:0>(v4778)) & 0x3f))
   t58 = (v4801 + v4752)
   t59 = (v4794 ^ v4772)
   t60 = (v4811 * v4759)
   t61 = (v4818 ^ v4737)
   t62 = (v4829 ^ v4822)
   t63 = (v4840 ^ v4838)
   t64 = (v4842 * v4838)
   t65 = (v4853 >> 0x3c)
   t66 = (v4862 >> 0x20)
   t67 = (v4864 >> (zext<64>(extract<7:0>(v4855)) & 0x3f))
   t68 = (v4871 ^ v4849)
   t69 = (v4878 * v4838)
   t70 = (v4885 ^ v4737)
   t71 = (v4896 ^ v4889)
   t72 = (v4898 | v4831)
   t73 = concat(0x0, ((v4917 == 1) ? 0x1 : 0x0))
   t74 = (v4923 ^ v4921)
   t75 = (v4925 * v4921)
   t76 = (v4936 >> 0x3c)
   t77 = (v4945 >> 0x20)
   t78 = (v4947 >> (zext<64>(extract<7:0>(v4938)) & 0x3f))
   t79 = (v4954 ^ v4932)
   t80 = (v4961 * v4921)
   t81 = (v4968 ^ v4737)
   t82 = concat(0x0, ((v4987 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v4993)
   t84 = (v5018 ^ v5014)
   t85 = (v5020 * v5014)
   t86 = (v5031 >> 0x3c)
   t87 = (v5040 >> 0x20)
   t88 = (v5042 >> (zext<64>(extract<7:0>(v5033)) & 0x3f))
   t89 = (v5049 ^ v5027)
   t90 = (v5065 ^ v5063)
   t91 = (v5067 * v5063)
   t92 = (v5078 >> 0x3c)
   t93 = (v5087 >> 0x20)
   t94 = (v5089 >> (zext<64>(extract<7:0>(v5080)) & 0x3f))
   t95 = (v5056 * v5014)
   t96 = (v5096 ^ v5074)
   t97 = (v5107 * v5063)
   t98 = (v5103 ^ v5114)
   t99 = (v5127 ^ v5125)
  t100 = (v5129 * v5125)
  t101 = (v5140 >> 0x3c)
  t102 = (v5149 >> 0x20)
  t103 = (v5151 >> (zext<64>(extract<7:0>(v5142)) & 0x3f))
  t104 = (v5165 ^ v5118)
  t105 = (v5158 ^ v5136)
  t106 = (v5187 * v5125)
  t107 = (v5194 ^ v5114)
  t108 = (v5205 ^ v5198)
  t109 = (v5229 ^ v5227)
  t110 = (v5231 * v5227)
  t111 = (v5242 >> 0x3c)
  t112 = (v5251 >> 0x20)
  t113 = (v5253 >> (zext<64>(extract<7:0>(v5244)) & 0x3f))
  t114 = (v5260 ^ v5238)
  t115 = (v5267 * v5227)
  t116 = (v5274 ^ v5114)
  t117 = (v5285 ^ v5278)
  t118 = (v4803 * v5001)
  t119 = (v5324 - v5307)
  t120 = (v5351 | v5174)
  t121 = (v5353 | v5294)
  t122 = concat(0x0, ((v5372 == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v5416)
  t124 = (v5479 - v5471)
  t125 = (v5489 + v5481)
  t126 = (v5785 - v5503)
  t127 = (v5934 - v5503)
  t128 = (v5954 ^ v5952)
  t129 = (v5956 * v5952)
  t130 = (v5967 >> 0x3c)
  t131 = (v5976 >> 0x20)
  t132 = (v5978 >> (zext<64>(extract<7:0>(v5969)) & 0x3f))
  t133 = (v5992 + v5944)
  t134 = (v5985 ^ v5963)
  t135 = (v6002 * v5952)
  t136 = (v6015 ^ v6013)
  t137 = (v6017 * v6013)
  t138 = (v6028 >> 0x3c)
  t139 = (v6037 >> 0x20)
  t140 = (v6039 >> (zext<64>(extract<7:0>(v6030)) & 0x3f))
  t141 = (v6046 ^ v6024)
  t142 = (v6053 * v6013)
  t143 = (v6060 ^ v6009)
  t144 = (v6073 ^ v6071)
  t145 = (v6075 * v6071)
  t146 = (v6086 >> 0x3c)
  t147 = (v6095 >> 0x20)
  t148 = (v6097 >> (zext<64>(extract<7:0>(v6088)) & 0x3f))
  t149 = (v6111 ^ v6064)
  t150 = (v6104 ^ v6082)
  t151 = (v6120 * v6071)
  t152 = (v6127 ^ v6009)
  t153 = (v6138 ^ v6131)
  t154 = (v6140 | v6113)
  t155 = (v6156 ^ v6154)
  t156 = (v6160 * v6154)
  t157 = (v6171 >> 0x3c)
  t158 = (v6180 >> 0x20)
  t159 = (v6182 >> (zext<64>(extract<7:0>(v6173)) & 0x3f))
  t160 = (v6189 ^ v6167)
  t161 = (v6196 * v6154)
  t162 = (v6203 ^ v6009)
  t163 = (v6214 ^ v6207)
  t164 = (v6250 - v6242)
  t165 = (v6216 | v6147)
  t166 = concat(0x0, ((v6289 == 1) ? 0x1 : 0x0))
  t167 = (v6297 ^ v6295)
  t168 = (v6299 * v6295)
  t169 = (v6310 >> 0x3c)
  t170 = (v6319 >> 0x20)
  t171 = (v6321 >> (zext<64>(extract<7:0>(v6312)) & 0x3f))
  t172 = (v6328 ^ v6306)
  t173 = (v6342 * v6295)
  t174 = (v6349 ^ v6009)
  t175 = (v6360 - v5503)
  t176 = (v6394 + v6386)
  t177 = (v6242 + v2792)
  t178 = (v6420 + v6412)
  t179 = (v6493 * v6495)
  t180 = (v6509 - v6501)
  t181 = (v6485 - v6525)
  t182 = (v6541 - v6501)
  t183 = (v6731 - v6733)
  t184 = (v6735 * v6743)
  t185 = (v6750 + v6733)
  t186 = (v6784 ^ v3012)
  t187 = (v6799 * v6792)
  t188 = (v6801 - v6805)
  t189 = (v6792 - v6805)
  t190 = (v6855 * v6857)
  t191 = (v6882 * v6865)
  t192 = (v6895 - v6891)
  t193 = (v6865 - v6891)
  t194 = (v7064 * v6743)
  t195 = (v6873 * v7118)
  t196 = (v7099 + v7126)
  t197 = (v7116 - v7130)
  t198 = (v7146 * v7148)
  t199 = (v7148 + v7138)
  t200 = (v7150 + v7138)
  t201 = (v7118 - v7126)
  t202 = (v7228 + v7220)
  t203 = (v7254 - v7261)
  t204 = (v7271 + v7263)
  t205 = (v7293 | v5207)
  t206 = (v7308 * v7310)
  t207 = (v7295 | v5167)
  t208 = concat(0xb641c7fbd87119, ((v7330 == 0) ? 0x1 : 0x0))
  t209 = concat(extract<63:8>(v7242), 0x0)
  t210 = concat(extract<63:8>(v7242), 0x1)
  t211 = (v7494 * v7492)
  t212 = (v7496 + v7312)
  t213 = (v7488 * v7508)
  t214 = (v7514 * v7486)
  t215 = (v7486 * v7492)
  t216 = (v7516 + v7510)
  t217 = (v7520 + v7510)
  t218 = (v7587 - v7585)
  t219 = (v7613 + v7585)
  t220 = (v7667 * v7669)
  t221 = zext<?>(v7700)
  t222 = (v7729 * v7719)
  t223 = (v6353 - v7785)
  t224 = (v7825 + v7817)
  t225 = (v7886 * v7698)
  t226 = (v7892 * v7698)
  t227 = (v7898 + v7894)
  t228 = (v7920 + v7912)
  t229 = (v7942 + v7934)
  t230 = (v7964 + v7956)
  t231 = (v7986 + v7978)
  t232 = (v8008 + v8000)
  t233 = (v7888 + v2971)
  t234 = (v8078 + v8070)
  t235 = (v8080 + v6464)
  t236 = (v8262 * v8260)
  t237 = (v8268 >> 0x20)
  t238 = (v8277 >> 0x3c)
  t239 = (v8270 >> (zext<64>(extract<7:0>(v8279)) & 0x3f))
  t240 = (v8286 ^ v8264)
  t241 = (v8295 * v8260)
  t242 = (v8302 ^ v8256)
  t243 = (v8258 << 0x30)
  t244 = (v8313 | v8152)
  t245 = (v8327 * v8306)
  t246 = -(v8329)
  t247 = (v8345 * v8306)
  t248 = (v8351 ^ v8256)
  t249 = (v8353 ^ v8347)
  t250 = (v8367 * v8306)
  t251 = (v8373 - v8369)
  t252 = extract<63:56>(v2048)
  t253 = extract<55:48>(v2048)
  t254 = extract<47:40>(v2048)
  t255 = extract<39:32>(v2048)
  t256 = extract<31:24>(v2048)
  t257 = extract<23:16>(v2048)
  t258 = extract<15:8>(v2048)
  t259 = extract<63:56>(v2050)
  t260 = extract<55:48>(v2050)
  t261 = extract<47:40>(v2050)
  t262 = extract<39:32>(v2050)
  t263 = extract<31:24>(v2050)
  t264 = extract<23:16>(v2050)
  t265 = extract<15:8>(v2050)
  t266 = extract<63:56>(v2054)
  t267 = extract<55:48>(v2054)
  t268 = extract<47:40>(v2054)
  t269 = extract<39:32>(v2054)
  t270 = extract<31:24>(v2054)
  t271 = extract<23:16>(v2054)
  t272 = extract<15:8>(v2054)
  t273 = extract<63:56>(v2058)
  t274 = extract<55:48>(v2058)
  t275 = extract<47:40>(v2058)
  t276 = extract<39:32>(v2058)
  t277 = extract<31:24>(v2058)
  t278 = extract<23:16>(v2058)
  t279 = extract<15:8>(v2058)
  t280 = extract<63:56>(v2056)
  t281 = extract<55:48>(v2056)
  t282 = extract<47:40>(v2056)
  t283 = extract<39:32>(v2056)
  t284 = extract<31:24>(v2056)
  t285 = extract<23:16>(v2056)
  t286 = extract<15:8>(v2056)
  t287 = extract<63:56>(v2051)
  t288 = extract<55:48>(v2051)
  t289 = extract<47:40>(v2051)
  t290 = extract<39:32>(v2051)
  t291 = extract<31:24>(v2051)
  t292 = extract<23:16>(v2051)
  t293 = extract<15:8>(v2051)
  t294 = extract<63:56>(v2053)
  t295 = extract<55:48>(v2053)
  t296 = extract<47:40>(v2053)
  t297 = extract<39:32>(v2053)
  t298 = extract<31:24>(v2053)
  t299 = extract<23:16>(v2053)
  t300 = extract<15:8>(v2053)
  t301 = extract<63:56>(v2055)
  t302 = extract<55:48>(v2055)
  t303 = extract<47:40>(v2055)
  t304 = extract<39:32>(v2055)
  t305 = extract<31:24>(v2055)
  t306 = extract<23:16>(v2055)
  t307 = extract<15:8>(v2055)
  t308 = extract<63:56>(v2057)
  t309 = extract<55:48>(v2057)
  t310 = extract<47:40>(v2057)
  t311 = extract<39:32>(v2057)
  t312 = extract<31:24>(v2057)
  t313 = extract<23:16>(v2057)
  t314 = extract<15:8>(v2057)
  t315 = extract<63:56>(v2403)
  t316 = extract<55:48>(v2403)
  t317 = extract<47:40>(v2403)
  t318 = extract<39:32>(v2403)
  t319 = extract<31:24>(v2403)
  t320 = extract<23:16>(v2403)
  t321 = extract<15:8>(v2403)
  t322 = extract<63:56>(v2059)
  t323 = extract<55:48>(v2059)
  t324 = extract<47:40>(v2059)
  t325 = extract<39:32>(v2059)
  t326 = extract<31:24>(v2059)
  t327 = extract<23:16>(v2059)
  t328 = extract<15:8>(v2059)
  t329 = extract<63:56>(v2049)
  t330 = extract<55:48>(v2049)
  t331 = extract<47:40>(v2049)
  t332 = extract<39:32>(v2049)
  t333 = extract<31:24>(v2049)
  t334 = extract<23:16>(v2049)
  t335 = extract<15:8>(v2049)
  t336 = extract<63:56>(v2805)
  t337 = extract<55:48>(v2805)
  t338 = extract<47:40>(v2805)
  t339 = extract<39:32>(v2805)
  t340 = extract<31:24>(v2805)
  t341 = extract<23:16>(v2805)
  t342 = extract<15:8>(v2805)
  t343 = extract<63:56>(v2818)
  t344 = extract<55:48>(v2818)
  t345 = extract<47:40>(v2818)
  t346 = extract<39:32>(v2818)
  t347 = extract<31:24>(v2818)
  t348 = extract<23:16>(v2818)
  t349 = extract<15:8>(v2818)
  t350 = extract<63:56>(v2844)
  t351 = extract<55:48>(v2844)
  t352 = extract<47:40>(v2844)
  t353 = extract<39:32>(v2844)
  t354 = extract<31:24>(v2844)
  t355 = extract<23:16>(v2844)
  t356 = extract<15:8>(v2844)
  t357 = extract<63:56>(v2945)
  t358 = extract<55:48>(v2945)
  t359 = extract<47:40>(v2945)
  t360 = extract<39:32>(v2945)
  t361 = extract<31:24>(v2945)
  t362 = extract<23:16>(v2945)
  t363 = extract<15:8>(v2945)
  t364 = extract<63:56>(v2973)
  t365 = extract<55:48>(v2973)
  t366 = extract<47:40>(v2973)
  t367 = extract<39:32>(v2973)
  t368 = extract<31:24>(v2973)
  t369 = extract<23:16>(v2973)
  t370 = extract<15:8>(v2973)
  t371 = extract<63:56>(v2999)
  t372 = extract<55:48>(v2999)
  t373 = extract<47:40>(v2999)
  t374 = extract<39:32>(v2999)
  t375 = extract<31:24>(v2999)
  t376 = extract<23:16>(v2999)
  t377 = extract<15:8>(v2999)
  t378 = extract<63:56>(v3012)
  t379 = extract<55:48>(v3012)
  t380 = extract<47:40>(v3012)
  t381 = extract<39:32>(v3012)
  t382 = extract<31:24>(v3012)
  t383 = extract<23:16>(v3012)
  t384 = extract<15:8>(v3012)
  t385 = extract<63:56>(v3038)
  t386 = extract<55:48>(v3038)
  t387 = extract<47:40>(v3038)
  t388 = extract<39:32>(v3038)
  t389 = extract<31:24>(v3038)
  t390 = extract<23:16>(v3038)
  t391 = extract<15:8>(v3038)
  t392 = extract<63:56>(v3051)
  t393 = extract<55:48>(v3051)
  t394 = extract<47:40>(v3051)
  t395 = extract<39:32>(v3051)
  t396 = extract<31:24>(v3051)
  t397 = extract<23:16>(v3051)
  t398 = extract<15:8>(v3051)
  t399 = extract<63:56>(v3064)
  t400 = extract<55:48>(v3064)
  t401 = extract<47:40>(v3064)
  t402 = extract<39:32>(v3064)
  t403 = extract<31:24>(v3064)
  t404 = extract<23:16>(v3064)
  t405 = extract<15:8>(v3064)
  t406 = extract<63:56>(v2931)
  t407 = extract<55:48>(v2931)
  t408 = extract<47:40>(v2931)
  t409 = extract<39:32>(v2931)
  t410 = extract<31:24>(v2931)
  t411 = extract<23:16>(v2931)
  t412 = extract<15:8>(v2931)
  t413 = (v3192 - 0x10)
  t414 = (extract<31:0>(v3208) + zext<?>(v3217))
  t415 = extract<31:0>(v4030)
  t416 = (v4032 & 0x3ffffff)
  t417 = (v4144 & 0x3ffffff)
  t418 = extract<31:0>(v4200)
  t419 = (extract<31:0>(v4200) & 0x3ffffff)
  t420 = (v4227 & 0x3ffffff)
  t421 = (0x3ffffff & v4227)
  t422 = (v4230 - v4282)
  t423 = extract<31:0>(v4396)
  t424 = extract<31:0>(v4374)
  t425 = (v4508 + v4429)
  t426 = extract<63:56>(v4550)
  t427 = extract<55:48>(v4550)
  t428 = extract<47:40>(v4550)
  t429 = extract<39:32>(v4550)
  t430 = extract<31:24>(v4550)
  t431 = extract<23:16>(v4550)
  t432 = extract<15:8>(v4550)
  t433 = (v4972 - v4979)
  t434 = (extract<31:0>(v4991) & extract<31:0>(v4919))
  t435 = extract<63:56>(v4994)
  t436 = extract<55:48>(v4994)
  t437 = extract<47:40>(v4994)
  t438 = extract<39:32>(v4994)
  t439 = extract<31:24>(v4993)
  t440 = extract<23:16>(v4993)
  t441 = extract<15:8>(v4993)
  t442 = extract<63:56>(v5167)
  t443 = extract<55:48>(v5167)
  t444 = extract<47:40>(v5167)
  t445 = extract<39:32>(v5167)
  t446 = extract<31:24>(v5167)
  t447 = extract<23:16>(v5167)
  t448 = extract<15:8>(v5167)
  t449 = extract<63:56>(v5207)
  t450 = extract<55:48>(v5207)
  t451 = extract<47:40>(v5207)
  t452 = extract<39:32>(v5207)
  t453 = extract<31:24>(v5207)
  t454 = extract<23:16>(v5207)
  t455 = extract<15:8>(v5207)
  t456 = extract<63:56>(v5287)
  t457 = extract<55:48>(v5287)
  t458 = extract<47:40>(v5287)
  t459 = extract<39:32>(v5287)
  t460 = extract<31:24>(v5287)
  t461 = extract<23:16>(v5287)
  t462 = extract<15:8>(v5287)
  t463 = (extract<31:0>(v5374) | 0x1)
  t464 = extract<63:56>(v6464)
  t465 = extract<55:48>(v6464)
  t466 = extract<47:40>(v6464)
  t467 = extract<39:32>(v6464)
  t468 = extract<31:24>(v6464)
  t469 = extract<23:16>(v6464)
  t470 = extract<15:8>(v6464)
  t471 = extract<63:56>(v6660)
  t472 = extract<55:48>(v6660)
  t473 = extract<47:40>(v6660)
  t474 = extract<39:32>(v6660)
  t475 = extract<31:24>(v6660)
  t476 = extract<23:16>(v6660)
  t477 = extract<15:8>(v6660)
  t478 = extract<63:56>(v6754)
  t479 = extract<55:48>(v6754)
  t480 = extract<47:40>(v6754)
  t481 = extract<39:32>(v6754)
  t482 = extract<31:24>(v6754)
  t483 = extract<23:16>(v6754)
  t484 = extract<15:8>(v6754)
  t485 = extract<63:56>(v7076)
  t486 = extract<55:48>(v7076)
  t487 = extract<47:40>(v7076)
  t488 = extract<39:32>(v7076)
  t489 = extract<31:24>(v7076)
  t490 = extract<23:16>(v7076)
  t491 = extract<15:8>(v7076)
  t492 = extract<63:56>(v7345)
  t493 = extract<55:48>(v7345)
  t494 = extract<47:40>(v7345)
  t495 = extract<39:32>(v7345)
  t496 = extract<31:24>(v7345)
  t497 = extract<23:16>(v7345)
  t498 = extract<15:8>(v7345)
  t499 = extract<63:56>(v7358)
  t500 = extract<55:48>(v7358)
  t501 = extract<47:40>(v7358)
  t502 = extract<39:32>(v7358)
  t503 = extract<31:24>(v7358)
  t504 = extract<23:16>(v7358)
  t505 = extract<15:8>(v7358)
  t506 = extract<63:56>(v7371)
  t507 = extract<55:48>(v7371)
  t508 = extract<47:40>(v7371)
  t509 = extract<39:32>(v7371)
  t510 = extract<31:24>(v7371)
  t511 = extract<23:16>(v7371)
  t512 = extract<15:8>(v7371)
  t513 = extract<63:56>(v6847)
  t514 = extract<55:48>(v6847)
  t515 = extract<47:40>(v6847)
  t516 = extract<39:32>(v6847)
  t517 = extract<31:24>(v6847)
  t518 = extract<23:16>(v6847)
  t519 = extract<15:8>(v6847)
  t520 = extract<63:56>(v6951)
  t521 = extract<55:48>(v6951)
  t522 = extract<47:40>(v6951)
  t523 = extract<39:32>(v6951)
  t524 = extract<31:24>(v6951)
  t525 = extract<23:16>(v6951)
  t526 = extract<15:8>(v6951)
  t527 = extract<63:56>(v7406)
  t528 = extract<55:48>(v7406)
  t529 = extract<47:40>(v7406)
  t530 = extract<39:32>(v7406)
  t531 = extract<31:24>(v7406)
  t532 = extract<23:16>(v7406)
  t533 = extract<15:8>(v7406)
  t534 = extract<63:56>(v7242)
  t535 = extract<55:48>(v7242)
  t536 = extract<47:40>(v7242)
  t537 = extract<39:32>(v7242)
  t538 = extract<31:24>(v7242)
  t539 = extract<23:16>(v7242)
  t540 = extract<15:8>(v7242)
  t541 = extract<63:56>(v7285)
  t542 = extract<55:48>(v7285)
  t543 = extract<47:40>(v7285)
  t544 = extract<39:32>(v7285)
  t545 = extract<31:24>(v7285)
  t546 = extract<23:16>(v7285)
  t547 = extract<15:8>(v7285)
  t548 = extract<63:56>(v7566)
  t549 = extract<55:48>(v7566)
  t550 = extract<47:40>(v7566)
  t551 = extract<39:32>(v7566)
  t552 = extract<31:24>(v7566)
  t553 = extract<23:16>(v7566)
  t554 = extract<15:8>(v7566)
  t555 = extract<63:56>(v7617)
  t556 = extract<55:48>(v7617)
  t557 = extract<47:40>(v7617)
  t558 = extract<39:32>(v7617)
  t559 = extract<31:24>(v7617)
  t560 = extract<23:16>(v7617)
  t561 = extract<15:8>(v7617)
  t562 = extract<63:56>(v7679)
  t563 = extract<55:48>(v7679)
  t564 = extract<47:40>(v7679)
  t565 = extract<39:32>(v7679)
  t566 = extract<31:24>(v7679)
  t567 = extract<23:16>(v7679)
  t568 = extract<15:8>(v7679)
  t569 = (0x1 & v4993)
  t570 = extract<63:56>(v7740)
  t571 = extract<55:48>(v7740)
  t572 = extract<47:40>(v7740)
  t573 = extract<39:32>(v7740)
  t574 = extract<31:24>(v7740)
  t575 = extract<23:16>(v7740)
  t576 = extract<15:8>(v7740)
  t577 = extract<63:56>(v8134)
  t578 = extract<55:48>(v8134)
  t579 = extract<47:40>(v8134)
  t580 = extract<39:32>(v8134)
  t581 = extract<31:24>(v8134)
  t582 = extract<23:16>(v8134)
  t583 = extract<15:8>(v8134)
  t584 = extract<63:56>(v8142)
  t585 = extract<55:48>(v8142)
  t586 = extract<47:40>(v8142)
  t587 = extract<39:32>(v8142)
  t588 = extract<31:24>(v8142)
  t589 = extract<23:16>(v8142)
  t590 = extract<15:8>(v8142)
  t591 = extract<63:56>(v8174)
  t592 = extract<55:48>(v8174)
  t593 = extract<47:40>(v8174)
  t594 = extract<39:32>(v8174)
  t595 = extract<31:24>(v8174)
  t596 = extract<23:16>(v8174)
  t597 = extract<15:8>(v8174)
  t598 = extract<63:56>(v8172)
  t599 = extract<55:48>(v8172)
  t600 = extract<47:40>(v8172)
  t601 = extract<39:32>(v8172)
  t602 = extract<31:24>(v8172)
  t603 = extract<23:16>(v8172)
  t604 = extract<15:8>(v8172)
  t605 = extract<7:0>(v8320)
  t606 = (0x2 * extract<7:0>(v8320))
  t607 = (0x3 * extract<7:0>(v8320))
  t608 = (0x4 * extract<7:0>(v8320))
  t609 = (0x5 * extract<7:0>(v8320))
  t610 = (0x6 * extract<7:0>(v8320))
  t611 = (0x7 * extract<7:0>(v8320))
  t612 = (0x8 * extract<7:0>(v8320))
  t613 = (0x9 * extract<7:0>(v8320))
  t614 = (0xa * extract<7:0>(v8320))
  t615 = (0xb * extract<7:0>(v8320))
  t616 = (0xc * extract<7:0>(v8320))
  t617 = (0xd * extract<7:0>(v8320))
  t618 = (0xe * extract<7:0>(v8320))
  t619 = (0xf * extract<7:0>(v8320))
  t620 = (0x10 * extract<7:0>(v8320))
  t621 = (0x11 * extract<7:0>(v8320))
  t622 = (0x12 * extract<7:0>(v8320))
  t623 = (0x13 * extract<7:0>(v8320))
  t624 = (0x14 * extract<7:0>(v8320))
  t625 = (0x15 * extract<7:0>(v8320))
  t626 = (0x16 * extract<7:0>(v8320))
  t627 = (0x17 * extract<7:0>(v8320))
  t628 = (0x18 * extract<7:0>(v8320))
  t629 = (0x19 * extract<7:0>(v8320))
  t630 = (0x1a * extract<7:0>(v8320))
  t631 = (0x1b * extract<7:0>(v8320))
  t632 = (0x1c * extract<7:0>(v8320))
  t633 = (0x1d * extract<7:0>(v8320))
  t634 = (0x1e * extract<7:0>(v8320))
  t635 = (0x1f * extract<7:0>(v8320))
  t636 = (0x20 * extract<7:0>(v8320))
  t637 = (0x21 * extract<7:0>(v8320))
  t638 = (0x22 * extract<7:0>(v8320))
  t639 = (0x23 * extract<7:0>(v8320))
  t640 = (0x24 * extract<7:0>(v8320))
  t641 = (0x25 * extract<7:0>(v8320))
  t642 = (0x26 * extract<7:0>(v8320))
  t643 = (0x27 * extract<7:0>(v8320))
  t644 = (0x28 * extract<7:0>(v8320))
  t645 = (0x29 * extract<7:0>(v8320))
  t646 = (0x2a * extract<7:0>(v8320))
  t647 = (0x2b * extract<7:0>(v8320))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141afb4ee: mov rax, qword ptr [r12]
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

    // 0x1413200cc: add rsi, rax
    rsi = v2901;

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

    // 0x1413201a4: add rdx, rdi
    rdx = v3133;

    // 0x1413201bc: mov r8, r10
    r8 = v2931;

    // 0x1413201c6: lea rdx, [r10 + 0x10]
    rdx = t4;

    // 0x1413201d4: and rsi, rdx
    rsi = t5;

    // 0x1413201e4: shr r8, 0x21
    r8 = t6;

    // 0x1413201ec: adc r8d, 0
    r8 = t7;

    // 0x1413201f0: shl r8, 0x21
    r8 = t8;

    // 0x141320201: add rsi, rdi
    rsi = t9;

    // 0x141320204: sub rsi, r9
    rsi = t10;

    // 0x141320207: add rsi, r8
    rsi = t11;

    // 0x141320225: sub rdi, rsi
    rdi = v3296;

    // 0x14132022b: add rdx, rsi
    rdx = v3312;

    // 0x141320236: add rdx, rdi
    rdx = v3320;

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

    // 0x1413203be: lea rdi, [rax + rcx]
    rdi = v3611;

    // 0x1413203fe: sub rsi, rdx
    rsi = v3862;

    // 0x141320412: add rax, rcx
    rax = v3888;

    // 0x141320415: add rax, rdx
    rax = v3896;

    // 0x14132041c: add rax, rdi
    rax = v3904;

    // 0x141320463: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2844;

    // 0x14132046a: mov rax, rsi
    rax = v3999;

    // 0x14132046d: and rax, rcx
    rax = t12;

    // 0x141320470: mov r8, qword ptr [rbp - 0x48]
    r8 = v2986;

    // 0x14132047a: mov rdi, rax
    rdi = v4019;

    // 0x14132047d: mov r11, rdx
    r11 = v4020;

    // 0x141320486: mov r10, qword ptr [rbp - 0x90]
    r10 = v3038;

    // 0x14132048d: mov r15d, r10d
    r15 = t13;

    // 0x141320490: and r15d, r14d
    r15 = t14;

    // 0x141320493: mov rax, rsi
    rax = v3999;

    // 0x141320496: mov rcx, rsi
    rcx = v3999;

    // 0x141320499: shr rax, 0x27
    rax = t15;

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
    rsi = t16;

    // 0x1413204d6: mov r13d, esi
    r13 = t16;

    // 0x1413204d9: sub esi, ecx
    rsi = t16;

    // 0x1413204db: mov rcx, r10
    rcx = v4030;

    // 0x1413204de: shr rcx, 0x19
    rcx = t17;

    // 0x1413204e2: mov rdi, rax
    rdi = v4111;

    // 0x1413204eb: and r13d, r14d
    r13 = t18;

    // 0x1413204ee: and esi, r14d
    rsi = t19;

    // 0x1413204f1: mov rcx, r10
    rcx = v4030;

    // 0x1413204f4: shr rcx, 0x1a
    rcx = t20;

    // 0x1413204ff: mov r12, rax
    r12 = v4111;

    // 0x141320506: lea r9d, [r12 + rcx]
    r9 = t21;

    // 0x14132050a: and ecx, r14d
    rcx = t22;

    // 0x141320521: add r9d, r8d
    r9 = t21;

    // 0x141320524: mov r13d, r9d
    r13 = t21;

    // 0x141320527: and r13d, r14d
    r13 = t23;

    // 0x14132052a: sub r9d, edi
    r9 = t21;

    // 0x14132052d: sub r9d, r15d
    r9 = t21;

    // 0x141320530: and r14d, r9d
    r14 = t24;

    // 0x141320533: shl r9, 0x1a
    r9 = t25;

    // 0x141320537: or rsi, r9
    rsi = t26;

    // 0x14132053d: mov r9, rax
    r9 = v4111;

    // 0x141320547: mov rdx, r10
    rdx = v4030;

    // 0x14132054a: shr rdx, 0x33
    rdx = t27;

    // 0x141320554: shr r10, 0x34
    r10 = t28;

    // 0x14132055d: seta al
    rax = t29;

    // 0x141320572: or ecx, eax
    rcx = t30;

    // 0x141320597: add r9d, r10d
    r9 = t31;

    // 0x14132059a: add r9d, ecx
    r9 = t32;

    // 0x14132059d: sub r9d, r8d
    r9 = t32;

    // 0x1413205aa: and rax, rsi
    rax = t33;

    // 0x1413205ad: shl r9, 0x34
    r9 = t34;

    // 0x1413205b1: or rax, r9
    rax = t35;

    // 0x1413205c2: add rbx, qword ptr [rbp - 0x10]
    rbx = v4568;

    // 0x1413205d3: lea rdx, [rcx + rax]
    rdx = t36;

    // 0x1413205d7: mov r13, qword ptr [rbp - 0x40]
    r13 = v3294;

    // 0x1413205df: add rcx, qword ptr [rbp - 0x68]
    rcx = t37;

    // 0x1413205e3: sub rcx, rdx
    rcx = v4602;

    // 0x1413205e6: add rdx, rbx
    rdx = v4576;

    // 0x1413205fb: add rax, rcx
    rax = v4628;

    // 0x141320608: mov r10, qword ptr [rbp - 0x88]
    r10 = v2999;

    // 0x14132060f: mov rdi, r10
    rdi = v4650;

    // 0x141320612: xor rdi, rdx
    rdi = t38;

    // 0x141320615: imul rdi, rdx
    rdi = t39;

    // 0x141320619: mov rcx, rdi
    rcx = v4661;

    // 0x14132061c: shr rcx, 0x3c
    rcx = t40;

    // 0x141320620: mov rsi, rdi
    rsi = v4661;

    // 0x141320623: shr rsi, 0x20
    rsi = t41;

    // 0x141320627: shr rsi, cl
    rsi = t42;

    // 0x14132062a: xor rsi, rdi
    rsi = t43;

    // 0x141320637: mov r9, r10
    r9 = v4650;

    // 0x14132063a: xor r9, r8
    r9 = t44;

    // 0x14132063d: imul r9, r8
    r9 = t45;

    // 0x141320641: mov rcx, r9
    rcx = v4708;

    // 0x141320644: shr rcx, 0x3c
    rcx = t46;

    // 0x141320648: mov rdi, r9
    rdi = v4708;

    // 0x14132064b: shr rdi, 0x20
    rdi = t47;

    // 0x14132064f: shr rdi, cl
    rdi = t48;

    // 0x141320652: imul rsi, rdx
    rsi = t49;

    // 0x141320656: xor rdi, r9
    rdi = t50;

    // 0x141320659: imul rdi, r8
    rdi = t51;

    // 0x14132065d: xor rdi, rsi
    rdi = t52;

    // 0x14132066a: mov r9, r10
    r9 = v4650;

    // 0x14132066d: mov r11, r10
    r11 = v4650;

    // 0x141320670: xor r9, r8
    r9 = t53;

    // 0x141320673: imul r9, r8
    r9 = t54;

    // 0x141320677: mov rcx, r9
    rcx = v4772;

    // 0x14132067a: shr rcx, 0x3c
    rcx = t55;

    // 0x14132067e: mov r10, r9
    r10 = v4772;

    // 0x141320681: shr r10, 0x20
    r10 = t56;

    // 0x141320685: shr r10, cl
    r10 = t57;

    // 0x141320692: add rdx, rdi
    rdx = t58;

    // 0x141320695: xor r10, r9
    r10 = t59;

    // 0x141320698: imul r10, r8
    r10 = t60;

    // 0x14132069c: xor r10, rsi
    r10 = t61;

    // 0x1413206a9: xor r8, r10
    r8 = t62;

    // 0x1413206b6: mov r9, r11
    r9 = v4763;

    // 0x1413206b9: xor r9, rdi
    r9 = t63;

    // 0x1413206bc: imul r9, rdi
    r9 = t64;

    // 0x1413206c0: mov rcx, r9
    rcx = v4849;

    // 0x1413206c3: shr rcx, 0x3c
    rcx = t65;

    // 0x1413206c7: mov r10, r9
    r10 = v4849;

    // 0x1413206ca: shr r10, 0x20
    r10 = t66;

    // 0x1413206ce: shr r10, cl
    r10 = t67;

    // 0x1413206d1: xor r10, r9
    r10 = t68;

    // 0x1413206d4: imul r10, rdi
    r10 = t69;

    // 0x1413206d8: xor r10, rsi
    r10 = t70;

    // 0x1413206e5: xor rcx, r10
    rcx = t71;

    // 0x1413206ea: or rcx, r8
    rcx = t72;

    // 0x1413206ed: sete dil
    rdi = t73;

    // 0x1413206fb: mov r9, r11
    r9 = v4763;

    // 0x1413206fe: xor r9, r8
    r9 = t74;

    // 0x141320701: imul r9, r8
    r9 = t75;

    // 0x141320705: mov rcx, r9
    rcx = v4932;

    // 0x141320708: shr rcx, 0x3c
    rcx = t76;

    // 0x14132070c: mov r10, r9
    r10 = v4932;

    // 0x14132070f: shr r10, 0x20
    r10 = t77;

    // 0x141320713: shr r10, cl
    r10 = t78;

    // 0x141320716: xor r10, r9
    r10 = t79;

    // 0x141320719: imul r10, r8
    r10 = t80;

    // 0x14132071d: xor r10, rsi
    r10 = t81;

    // 0x141320732: sete cl
    rcx = t82;

    // 0x141320735: and ecx, edi
    rcx = t83;

    // 0x141320737: mov r14, rcx
    r14 = v4994;

    // 0x141320748: mov r12, qword ptr [rbp - 0x80]
    r12 = v2945;

    // 0x14132074c: mov rsi, r12
    rsi = v5016;

    // 0x14132074f: xor rsi, r8
    rsi = t84;

    // 0x141320752: imul rsi, r8
    rsi = t85;

    // 0x141320756: mov rcx, rsi
    rcx = v5027;

    // 0x141320759: shr rcx, 0x3c
    rcx = t86;

    // 0x14132075d: mov rdi, rsi
    rdi = v5027;

    // 0x141320760: shr rdi, 0x20
    rdi = t87;

    // 0x141320764: shr rdi, cl
    rdi = t88;

    // 0x141320767: xor rdi, rsi
    rdi = t89;

    // 0x141320774: mov r10, r12
    r10 = v5016;

    // 0x141320777: xor r10, r9
    r10 = t90;

    // 0x14132077a: imul r10, r9
    r10 = t91;

    // 0x14132077e: mov rcx, r10
    rcx = v5074;

    // 0x141320781: shr rcx, 0x3c
    rcx = t92;

    // 0x141320785: mov rsi, r10
    rsi = v5074;

    // 0x141320788: shr rsi, 0x20
    rsi = t93;

    // 0x14132078c: shr rsi, cl
    rsi = t94;

    // 0x14132078f: imul rdi, r8
    rdi = t95;

    // 0x141320793: xor rsi, r10
    rsi = t96;

    // 0x141320796: imul rsi, r9
    rsi = t97;

    // 0x14132079a: xor rdi, rsi
    rdi = t98;

    // 0x1413207a7: mov r9, r12
    r9 = v5016;

    // 0x1413207aa: xor r9, r8
    r9 = t99;

    // 0x1413207ad: imul r9, r8
    r9 = t100;

    // 0x1413207b1: mov rcx, r9
    rcx = v5136;

    // 0x1413207b4: shr rcx, 0x3c
    rcx = t101;

    // 0x1413207b8: mov r10, r9
    r10 = v5136;

    // 0x1413207bb: shr r10, 0x20
    r10 = t102;

    // 0x1413207bf: shr r10, cl
    r10 = t103;

    // 0x1413207cc: xor rcx, rdi
    rcx = t104;

    // 0x1413207cf: mov rbx, rcx
    rbx = v5167;

    // 0x1413207d9: xor r10, r9
    r10 = t105;

    // 0x1413207dc: imul r10, r8
    r10 = t106;

    // 0x1413207e0: xor r10, rsi
    r10 = t107;

    // 0x1413207ed: xor rcx, r10
    rcx = t108;

    // 0x1413207f0: mov r10, rcx
    r10 = v5207;

    // 0x141320804: mov r8, r12
    r8 = v5016;

    // 0x141320807: xor r8, rdi
    r8 = t109;

    // 0x14132080a: imul r8, rdi
    r8 = t110;

    // 0x14132080e: mov rcx, r8
    rcx = v5238;

    // 0x141320811: shr rcx, 0x3c
    rcx = t111;

    // 0x141320815: mov r9, r8
    r9 = v5238;

    // 0x141320818: shr r9, 0x20
    r9 = t112;

    // 0x14132081c: shr r9, cl
    r9 = t113;

    // 0x14132081f: xor r9, r8
    r9 = t114;

    // 0x141320822: imul r9, rdi
    r9 = t115;

    // 0x141320826: xor r9, rsi
    r9 = t116;

    // 0x141320833: xor rcx, r9
    rcx = t117;

    // 0x141320836: mov rdi, rcx
    rdi = v5287;

    // 0x141320840: imul rdx, r14
    rdx = t118;

    // 0x141320844: mov r11, qword ptr [rbp - 0x20]
    r11 = v2899;

    // 0x14132084b: mov r15, qword ptr [rbp - 0x78]
    r15 = v2857;

    // 0x14132085c: sub rsi, rdx
    rsi = t119;

    // 0x14132086a: mov rcx, r10
    rcx = v5214;

    // 0x14132086d: or rcx, rbx
    rcx = t120;

    // 0x141320873: or rcx, rdi
    rcx = t121;

    // 0x141320876: sete r9b
    r9 = t122;

    // 0x141320884: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3404;

    // 0x14132088b: xor r8, rdi
    r8 = v5376;

    // 0x141320892: mov rcx, r8
    rcx = v5387;

    // 0x141320899: mov r10, r8
    r10 = v5387;

    // 0x1413208a3: or r9d, dword ptr [rbp - 0x38]
    r9 = t123;

    // 0x1413208c0: add rsi, rdx
    rsi = v5307;

    // 0x1413208c3: mov rcx, r10
    rcx = v5453;

    // 0x1413208c6: sub rcx, rsi
    rcx = t124;

    // 0x1413208d3: add r14, rcx
    r14 = t125;

    // 0x1413208da: add r14, rsi
    r14 = v5471;

    // 0x1413208e7: mov r8, qword ptr [rbp - 0x48]
    r8 = v2986;

    // 0x1413208eb: mov r9, r8
    r9 = v5513;

    // 0x1413208ee: xor r9, rsi
    r9 = v5511;

    // 0x1413208f5: mov rcx, r9
    rcx = v5524;

    // 0x1413208fc: mov rdi, r9
    rdi = v5524;

    // 0x141320910: mov r11, r8
    r11 = v5513;

    // 0x141320913: xor r11, r10
    r11 = v5553;

    // 0x14132091a: mov rcx, r11
    rcx = v5564;

    // 0x141320921: mov rdx, r11
    rdx = v5564;

    // 0x141320953: mov r9, r8
    r9 = v5513;

    // 0x141320956: xor r9, rdi
    r9 = v5631;

    // 0x14132095d: mov rcx, r9
    rcx = v5642;

    // 0x141320964: mov r10, r9
    r10 = v5642;

    // 0x14132098f: mov r10, r8
    r10 = v5513;

    // 0x141320992: xor r10, r9
    r10 = v5698;

    // 0x141320999: mov rcx, r10
    rcx = v5709;

    // 0x1413209a0: mov r11, r10
    r11 = v5709;

    // 0x1413209c4: mov r10, r13
    r10 = v4596;

    // 0x1413209cd: mov r13, r15
    r13 = v5315;

    // 0x1413209da: sub rsi, r14
    rsi = t126;

    // 0x1413209f3: mov rbx, r9
    rbx = v5826;

    // 0x141320a00: mov r9, r8
    r9 = v5513;

    // 0x141320a03: xor r9, rdi
    r9 = v5830;

    // 0x141320a0a: mov rcx, r9
    rcx = v5841;

    // 0x141320a11: mov r15, r9
    r15 = v5841;

    // 0x141320a25: mov r11, qword ptr [rbp - 0x30]
    r11 = v3916;

    // 0x141320a30: mov r8, rbx
    r8 = v5885;

    // 0x141320a45: mov rdx, r15
    rdx = v5916;

    // 0x141320a48: sub rdx, r14
    rdx = t127;

    // 0x141320a4b: sub rdx, rsi
    rdx = v5936;

    // 0x141320a58: mov r11, r12
    r11 = v5016;

    // 0x141320a5b: xor r11, rdi
    r11 = t128;

    // 0x141320a5e: imul r11, rdi
    r11 = t129;

    // 0x141320a62: mov rcx, r11
    rcx = v5963;

    // 0x141320a65: shr rcx, 0x3c
    rcx = t130;

    // 0x141320a69: mov r9, r11
    r9 = v5963;

    // 0x141320a6c: shr r9, 0x20
    r9 = t131;

    // 0x141320a70: shr r9, cl
    r9 = t132;

    // 0x141320a7d: add rax, rdx
    rax = t133;

    // 0x141320a80: xor r9, r11
    r9 = t134;

    // 0x141320a83: imul r9, rdi
    r9 = t135;

    // 0x141320a91: mov r11, r12
    r11 = v5016;

    // 0x141320a94: xor r11, rdi
    r11 = t136;

    // 0x141320a97: imul r11, rdi
    r11 = t137;

    // 0x141320a9b: mov rcx, r11
    rcx = v6024;

    // 0x141320a9e: shr rcx, 0x3c
    rcx = t138;

    // 0x141320aa2: mov rdx, r11
    rdx = v6024;

    // 0x141320aa5: shr rdx, 0x20
    rdx = t139;

    // 0x141320aa9: shr rdx, cl
    rdx = t140;

    // 0x141320aac: xor rdx, r11
    rdx = t141;

    // 0x141320aaf: imul rdx, rdi
    rdx = t142;

    // 0x141320ab3: xor rdx, r9
    rdx = t143;

    // 0x141320ac0: mov r11, r12
    r11 = v5016;

    // 0x141320ac3: xor r11, rdi
    r11 = t144;

    // 0x141320ac6: imul r11, rdi
    r11 = t145;

    // 0x141320aca: mov rcx, r11
    rcx = v6082;

    // 0x141320acd: shr rcx, 0x3c
    rcx = t146;

    // 0x141320ad1: mov rbx, r11
    rbx = v6082;

    // 0x141320ad4: shr rbx, 0x20
    rbx = t147;

    // 0x141320ad8: shr rbx, cl
    rbx = t148;

    // 0x141320ae5: xor rcx, rdx
    rcx = t149;

    // 0x141320ae8: xor rbx, r11
    rbx = t150;

    // 0x141320aeb: imul rbx, rdi
    rbx = t151;

    // 0x141320aef: xor rbx, r9
    rbx = t152;

    // 0x141320afc: xor rdx, rbx
    rdx = t153;

    // 0x141320aff: or rdx, rcx
    rdx = t154;

    // 0x141320b0c: mov r11, r12
    r11 = v5016;

    // 0x141320b0f: mov r15, r12
    r15 = v5016;

    // 0x141320b12: xor r11, rdi
    r11 = t155;

    // 0x141320b15: imul r11, rdi
    r11 = t156;

    // 0x141320b19: mov rcx, r11
    rcx = v6167;

    // 0x141320b1c: shr rcx, 0x3c
    rcx = t157;

    // 0x141320b20: mov rbx, r11
    rbx = v6167;

    // 0x141320b23: shr rbx, 0x20
    rbx = t158;

    // 0x141320b27: shr rbx, cl
    rbx = t159;

    // 0x141320b2a: xor rbx, r11
    rbx = t160;

    // 0x141320b2d: imul rbx, rdi
    rbx = t161;

    // 0x141320b31: xor rbx, r9
    rbx = t162;

    // 0x141320b3e: xor rcx, rbx
    rcx = t163;

    // 0x141320b45: mov r12, qword ptr [rbp - 0x18]
    r12 = v3840;

    // 0x141320b4c: mov r8, r13
    r8 = v5783;

    // 0x141320b56: add rdi, r14
    rdi = v5503;

    // 0x141320b63: sub r11, rdi
    r11 = t164;

    // 0x141320b75: or rcx, rdx
    rcx = t165;

    // 0x141320b78: sete r10b
    r10 = t166;

    // 0x141320b7c: mov rbx, r10
    rbx = v6291;

    // 0x141320b89: mov r13, r15
    r13 = v6158;

    // 0x141320b8c: xor r13, rdx
    r13 = t167;

    // 0x141320b8f: imul r13, rdx
    r13 = t168;

    // 0x141320b93: mov rcx, r13
    rcx = v6306;

    // 0x141320b96: shr rcx, 0x3c
    rcx = t169;

    // 0x141320b9a: mov r15, r13
    r15 = v6306;

    // 0x141320b9d: shr r15, 0x20
    r15 = t170;

    // 0x141320ba1: shr r15, cl
    r15 = t171;

    // 0x141320ba7: xor r15, r13
    r15 = t172;

    // 0x141320baa: imul r15, rdx
    r15 = t173;

    // 0x141320bae: xor r15, r9
    r15 = t174;

    // 0x141320bb1: mov rcx, r15
    rcx = v6353;

    // 0x141320bb4: sub rcx, r14
    rcx = t175;

    // 0x141320bb7: sub rcx, rsi
    rcx = v6362;

    // 0x141320bba: sub rcx, rax
    rcx = v6370;

    // 0x141320bbd: sub rcx, r11
    rcx = v6378;

    // 0x141320bca: add rax, rcx
    rax = t176;

    // 0x141320bcd: add rdi, qword ptr [rbp - 0xc8]
    rdi = t177;

    // 0x141320bd4: add rdi, r11
    rdi = v6404;

    // 0x141320be1: add rcx, rdi
    rcx = t178;

    // 0x141320be4: mov rdx, rcx
    rdx = v6422;

    // 0x141320beb: mov r11, r8
    r11 = v6231;

    // 0x141320bf7: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3162;

    // 0x141320c01: add rdx, rax
    rdx = v6430;

    // 0x141320c08: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2805;

    // 0x141320c0c: sub rsi, rdi
    rsi = v6483;

    // 0x141320c0f: mov rax, rsi
    rax = v6485;

    // 0x141320c12: mov r10, qword ptr [rbp - 0x10]
    r10 = v4994;

    // 0x141320c16: imul rax, r10
    rax = t179;

    // 0x141320c1a: add rdi, rax
    rdi = v6497;

    // 0x141320c1d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2831;

    // 0x141320c24: sub rcx, rdi
    rcx = t180;

    // 0x141320c27: mov r12, qword ptr [rbp - 0x70]
    r12 = v5334;

    // 0x141320c2f: add rax, rcx
    rax = v6497;

    // 0x141320c32: sub rsi, rax
    rsi = t181;

    // 0x141320c35: mov rax, qword ptr [rbp - 0xa8]
    rax = v2931;

    // 0x141320c3c: sub rax, rdi
    rax = t182;

    // 0x141320c3f: add rdi, rcx
    rdi = v6501;

    // 0x141320c42: sub rax, rcx
    rax = v6543;

    // 0x141320c45: mov r13, qword ptr [rbp - 0x38]
    r13 = v5424;

    // 0x141320c49: mov rcx, r13
    rcx = v6567;

    // 0x141320c50: add rdi, rcx
    rdi = v6551;

    // 0x141320c53: sub rax, rcx
    rax = v6559;

    // 0x141320c56: sub rsi, rcx
    rsi = v6533;

    // 0x141320c59: mov r9, qword ptr [rbp - 0x20]
    r9 = v5885;

    // 0x141320c5d: mov rcx, r9
    rcx = v6599;

    // 0x141320c60: mov r8, qword ptr [rbp - 0x28]
    r8 = v5795;

    // 0x141320c64: or rcx, r8
    rcx = v6603;

    // 0x141320c72: add rdi, rax
    rdi = v6575;

    // 0x141320c75: mov rcx, rsi
    rcx = v6591;

    // 0x141320c78: sub rcx, rax
    rcx = v6635;

    // 0x141320c7b: mov rsi, rbx
    rsi = v6335;

    // 0x141320c7e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6260;

    // 0x141320c82: or rbx, rdx
    rbx = v6647;

    // 0x141320c89: add rcx, rdi
    rcx = v6627;

    // 0x141320c90: or r10, r12
    r10 = v6495;

    // 0x141320c93: mov rax, rdx
    rax = v6647;

    // 0x141320c96: or rax, r8
    rax = v6603;

    // 0x141320c99: or rax, r10
    rax = v6679;

    // 0x141320c9c: mov rdi, rsi
    rdi = v6645;

    // 0x141320ca6: or rdi, r9
    rdi = v6599;

    // 0x141320ca9: mov r14, r9
    r14 = v6599;

    // 0x141320cac: or rdi, rax
    rdi = v6695;

    // 0x141320caf: mov rax, qword ptr [rbp - 0x58]
    rax = v2818;

    // 0x141320cb3: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3051;

    // 0x141320cba: sub rax, rcx
    rax = t183;

    // 0x141320cbd: or rdi, r13
    rdi = v6724;

    // 0x141320cc0: imul rax, rdi
    rax = t184;

    // 0x141320cc4: add rax, rcx
    rax = t185;

    // 0x141320ce5: xor r11, qword ptr [rbp - 0x68]
    r11 = t186;

    // 0x141320cf3: imul rax, r11
    rax = t187;

    // 0x141320cf7: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2931;

    // 0x141320cfe: sub rax, rcx
    rax = t188;

    // 0x141320d01: sub r11, rcx
    r11 = t189;

    // 0x141320d08: sub r11, rax
    r11 = v6815;

    // 0x141320d0f: add r11, rax
    r11 = v6823;

    // 0x141320d12: add r11, rcx
    r11 = v6805;

    // 0x141320d1f: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2945;

    // 0x141320d23: imul r12, rsi
    r12 = t190;

    // 0x141320d27: mov rax, qword ptr [rbp - 0x128]
    rax = v3079;

    // 0x141320d2e: sub rsi, rax
    rsi = v6857;

    // 0x141320d31: or r10, r13
    r10 = v6679;

    // 0x141320d34: mov r13, r10
    r13 = v6873;

    // 0x141320d37: or r13, r8
    r13 = v6880;

    // 0x141320d3a: mov r9, r8
    r9 = v6603;

    // 0x141320d3d: imul r13, rsi
    r13 = t191;

    // 0x141320d41: sub r12, rax
    r12 = v6859;

    // 0x141320d44: add rax, r13
    rax = v6891;

    // 0x141320d47: sub r12, r13
    r12 = t192;

    // 0x141320d4a: sub rsi, r13
    rsi = t193;

    // 0x141320d51: add rax, r12
    rax = v6903;

    // 0x141320d54: sub rsi, r12
    rsi = v6919;

    // 0x141320d5b: add rsi, rax
    rsi = v6931;

    // 0x141320d5e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3162;

    // 0x141320d65: mov rdx, r8
    rdx = v6959;

    // 0x141320d86: and rcx, r14
    rcx = v6983;

    // 0x141320da3: or rax, r8
    rax = v7017;

    // 0x141320da6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2973;

    // 0x141320daa: sub rcx, rax
    rcx = v7062;

    // 0x141320dad: imul rcx, rdi
    rcx = t194;

    // 0x141320db1: add rcx, rax
    rcx = v7072;

    // 0x141320dc2: mov r8, qword ptr [rbp - 0x78]
    r8 = v2857;

    // 0x141320dc9: mov r12, qword ptr [rbp - 0x48]
    r12 = v2986;

    // 0x141320ddd: imul r10, r12
    r10 = t195;

    // 0x141320de1: add rdi, r10
    rdi = t196;

    // 0x141320de4: sub rax, rdi
    rax = t197;

    // 0x141320df1: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4550;

    // 0x141320df8: imul rcx, rdx
    rcx = t198;

    // 0x141320dfc: add rdx, rax
    rdx = t199;

    // 0x141320dff: add rcx, rax
    rcx = t200;

    // 0x141320e02: sub r12, r10
    r12 = t201;

    // 0x141320e09: sub rcx, rdx
    rcx = v7162;

    // 0x141320e0c: sub r12, rdx
    r12 = v7170;

    // 0x141320e0f: add rdx, rdi
    rdx = v7130;

    // 0x141320e12: mov r14, qword ptr [rbp - 0x20]
    r14 = v5885;

    // 0x141320e1a: sub r12, rcx
    r12 = v7190;

    // 0x141320e1d: add rdx, rcx
    rdx = v7198;

    // 0x141320e2a: add rcx, rdx
    rcx = t202;

    // 0x141320e31: add rcx, r12
    rcx = v7230;

    // 0x141320e3e: mov rdx, r8
    rdx = v7097;

    // 0x141320e44: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2999;

    // 0x141320e4b: sub rax, rdi
    rax = t203;

    // 0x141320e58: add r13, rax
    r13 = t204;

    // 0x141320e5f: add r13, rdi
    r13 = v7261;

    // 0x141320e62: mov r12, qword ptr [rbp - 0xe0]
    r12 = v5287;

    // 0x141320e69: or r12, qword ptr [rbp - 0xe8]
    r12 = t205;

    // 0x141320e82: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2844;

    // 0x141320e89: imul r9, rdi
    r9 = t206;

    // 0x141320e94: or r12, qword ptr [rbp - 0xf0]
    r12 = t207;

    // 0x141320e9b: setne dl
    rdx = t208;

    // 0x141320e9e: mov r12, qword ptr [rbp - 0x118]
    r12 = v3705;

    // 0x141320ea5: or r12, qword ptr [rbp - 0x120]
    r12 = v3625;

    // 0x141320eac: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x141320eb3: mov r10, qword ptr [rbp - 0x18]
    r10 = v6464;

    // 0x141320ebb: mov r10, qword ptr [rbp - 0x50]
    r10 = v6660;

    // 0x141320ec4: mov r10, qword ptr [rbp - 0x58]
    r10 = v6754;

    // 0x141320eda: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7076;

    // 0x141320ef6: setne cl
    rcx = t209;

    // 0x141320ef9: and cl, dl
    rcx = t209;

    // 0x141320efb: or cl, r8b
    rcx = t210;

    // 0x141320f09: mov rdx, rcx
    rdx = v7468;

    // 0x141320f0c: mov r13, qword ptr [rbp - 0x28]
    r13 = v5795;

    // 0x141320f10: or rdx, r13
    rdx = v7475;

    // 0x141320f13: mov r8, rdi
    r8 = v7310;

    // 0x141320f16: imul rdx, rdi
    rdx = v7310;

    // 0x141320f24: mov r11, rdx
    r11 = v7488;

    // 0x141320f27: imul r11, rsi
    r11 = t211;

    // 0x141320f2b: add r11, r9
    r11 = t212;

    // 0x141320f38: imul rdx, rdi
    rdx = t213;

    // 0x141320f46: imul rdi, r8
    rdi = t214;

    // 0x141320f4a: imul r8, rsi
    r8 = t215;

    // 0x141320f4e: add rdi, rdx
    rdi = t216;

    // 0x141320f51: add r8, rdx
    r8 = t217;

    // 0x141320f54: mov rdx, r8
    rdx = v7532;

    // 0x141320f5b: add r11, rdi
    r11 = v7500;

    // 0x141320f5e: sub rdx, rdi
    rdx = v7540;

    // 0x141320f65: add rdx, r11
    rdx = v7546;

    // 0x141320f70: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2831;

    // 0x141320f77: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3012;

    // 0x141320f7b: sub rsi, rdx
    rsi = t218;

    // 0x141320f7e: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v6605;

    // 0x141320f85: or rdi, rbx
    rdi = v6649;

    // 0x141320f88: or rcx, rdi
    rcx = v7468;

    // 0x141320f8b: imul rcx, rsi
    rcx = v7589;

    // 0x141320f8f: add rcx, rdx
    rcx = t219;

    // 0x141320fa4: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3025;

    // 0x141320fb3: add rcx, rdx
    rcx = v7638;

    // 0x141320fc8: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3038;

    // 0x141320fcf: imul rcx, rdx
    rcx = t220;

    // 0x141320fd7: add rcx, rdx
    rcx = v7669;

    // 0x141320fe2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4994;

    // 0x141320fe6: and eax, esi
    rax = t221;

    // 0x141320fe8: or rax, rdi
    rax = v7701;

    // 0x141320feb: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3064;

    // 0x141320ff2: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3404;

    // 0x141320ff9: sub rcx, rdx
    rcx = v7715;

    // 0x141320ffc: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5424;

    // 0x141321000: or rax, rdi
    rax = v7708;

    // 0x141321003: imul rax, rcx
    rax = t222;

    // 0x141321007: add rax, rdx
    rax = v7736;

    // 0x141321012: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5453;

    // 0x141321019: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5916;

    // 0x141321031: add rax, rcx
    rax = v7759;

    // 0x141321041: mov r10, qword ptr [rbp - 0x30]
    r10 = v6260;

    // 0x141321049: sub r15, rax
    r15 = t223;

    // 0x14132104c: sub r15, rcx
    r15 = v7809;

    // 0x141321059: add rdx, r15
    rdx = t224;

    // 0x141321063: add rax, rcx
    rax = v7835;

    // 0x141321073: mov r11, qword ptr [rbp - 0xd8]
    r11 = v6645;

    // 0x14132107e: add rcx, rdx
    rcx = v7853;

    // 0x141321093: imul rax, rsi
    rax = t225;

    // 0x1413210a1: imul rdx, rsi
    rdx = t226;

    // 0x1413210af: add rcx, rdx
    rcx = t227;

    // 0x1413210b7: sub rdx, rcx
    rdx = v7894;

    // 0x1413210c4: add rsi, rdx
    rsi = t228;

    // 0x1413210cb: sub rdx, rsi
    rdx = v7912;

    // 0x1413210d8: add rdi, rdx
    rdi = t229;

    // 0x1413210df: sub rdx, rdi
    rdx = v7934;

    // 0x1413210ec: add r8, rdx
    r8 = t230;

    // 0x1413210f3: sub rdx, r8
    rdx = v7956;

    // 0x141321100: add r9, rdx
    r9 = t231;

    // 0x141321107: sub rdx, r9
    rdx = v7978;

    // 0x141321114: add r10, rdx
    r10 = t232;

    // 0x14132111b: add rax, qword ptr [rbp - 0xc0]
    rax = t233;

    // 0x141321122: add rax, rcx
    rax = v8022;

    // 0x141321125: add rax, rsi
    rax = v8030;

    // 0x141321128: add rax, rdi
    rax = v8038;

    // 0x14132112b: add rax, r8
    rax = v8046;

    // 0x14132112e: add rax, r9
    rax = v8054;

    // 0x141321131: add rax, r10
    rax = v8062;

    // 0x14132113e: add rcx, rax
    rcx = t234;

    // 0x141321141: add rcx, qword ptr [rbp - 0x18]
    rcx = t235;

    // 0x14132114c: pop rbp
    rbp = v2057;

    // 0x1403e47e9: mov rsp, r12
    rsp = v7343;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7358;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7371;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6847;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6951;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7406;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7242;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7285;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7566;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7617;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7648;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7679;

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

    // 0x14014ff78: mov rsi, r8
    rsi = v8128;

    // 0x14014ff7b: mov rax, rcx
    rax = v8122;

    // 0x14014ff88: mov r10, rsi
    r10 = v8256;

    // 0x14014ff8b: imul r10, r8
    r10 = t236;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8264;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t237;

    // 0x14014ff96: mov rcx, r10
    rcx = v8264;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t238;

    // 0x14014ff9d: shr rbx, cl
    rbx = t239;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8178;

    // 0x14014ffa3: xor rbx, r10
    rbx = t240;

    // 0x14014ffa6: imul rbx, r8
    rbx = t241;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t242;

    // 0x14014ffad: shl rax, 0x30
    rax = t243;

    // 0x14014ffb1: or rax, r9
    rax = t244;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t245;

    // 0x14014ffc9: neg rcx
    rcx = t246;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t247;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t248;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t249;

    // 0x14014fff8: imul rdx, rbx
    rdx = t250;

    // 0x140150003: sub r9, rdx
    r9 = t251;

    // 0x140150006: mov rdx, rax
    rdx = v8320;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t252;
    *(uint8_t*)0x7fff001fee4e = t253;
    *(uint8_t*)0x7fff001fee4d = t254;
    *(uint8_t*)0x7fff001fee4c = t255;
    *(uint8_t*)0x7fff001fee4b = t256;
    *(uint8_t*)0x7fff001fee4a = t257;
    *(uint8_t*)0x7fff001fee49 = t258;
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
    *(uint8_t*)0x7fff001fee77 = t259;
    *(uint8_t*)0x7fff001fee76 = t260;
    *(uint8_t*)0x7fff001fee75 = t261;
    *(uint8_t*)0x7fff001fee74 = t262;
    *(uint8_t*)0x7fff001fee73 = t263;
    *(uint8_t*)0x7fff001fee72 = t264;
    *(uint8_t*)0x7fff001fee71 = t265;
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
    *(uint8_t*)0x7fff001fee97 = t266;
    *(uint8_t*)0x7fff001fee96 = t267;
    *(uint8_t*)0x7fff001fee95 = t268;
    *(uint8_t*)0x7fff001fee94 = t269;
    *(uint8_t*)0x7fff001fee93 = t270;
    *(uint8_t*)0x7fff001fee92 = t271;
    *(uint8_t*)0x7fff001fee91 = t272;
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
    *(uint8_t*)0x7fff001feecf = t273;
    *(uint8_t*)0x7fff001feece = t274;
    *(uint8_t*)0x7fff001feecd = t275;
    *(uint8_t*)0x7fff001feecc = t276;
    *(uint8_t*)0x7fff001feecb = t277;
    *(uint8_t*)0x7fff001feeca = t278;
    *(uint8_t*)0x7fff001feec9 = t279;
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
    *(uint8_t*)0x7fff001fee27 = t280;
    *(uint8_t*)0x7fff001fee26 = t281;
    *(uint8_t*)0x7fff001fee25 = t282;
    *(uint8_t*)0x7fff001fee24 = t283;
    *(uint8_t*)0x7fff001fee23 = t284;
    *(uint8_t*)0x7fff001fee22 = t285;
    *(uint8_t*)0x7fff001fee21 = t286;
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
    *(uint8_t*)0x7fff001fef2f = t287;
    *(uint8_t*)0x7fff001fef2e = t288;
    *(uint8_t*)0x7fff001fef2d = t289;
    *(uint8_t*)0x7fff001fef2c = t290;
    *(uint8_t*)0x7fff001fef2b = t291;
    *(uint8_t*)0x7fff001fef2a = t292;
    *(uint8_t*)0x7fff001fef29 = t293;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t294;
    *(uint8_t*)0x7fff001fef3e = t295;
    *(uint8_t*)0x7fff001fef3d = t296;
    *(uint8_t*)0x7fff001fef3c = t297;
    *(uint8_t*)0x7fff001fef3b = t298;
    *(uint8_t*)0x7fff001fef3a = t299;
    *(uint8_t*)0x7fff001fef39 = t300;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t301;
    *(uint8_t*)0x7fff001fef46 = t302;
    *(uint8_t*)0x7fff001fef45 = t303;
    *(uint8_t*)0x7fff001fef44 = t304;
    *(uint8_t*)0x7fff001fef43 = t305;
    *(uint8_t*)0x7fff001fef42 = t306;
    *(uint8_t*)0x7fff001fef41 = t307;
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
    *(uint8_t*)0x7fff001fef67 = t308;
    *(uint8_t*)0x7fff001fef66 = t309;
    *(uint8_t*)0x7fff001fef65 = t310;
    *(uint8_t*)0x7fff001fef64 = t311;
    *(uint8_t*)0x7fff001fef63 = t312;
    *(uint8_t*)0x7fff001fef62 = t313;
    *(uint8_t*)0x7fff001fef61 = t314;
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
    *(uint8_t*)0x7fff001fef97 = t315;
    *(uint8_t*)0x7fff001fef96 = t316;
    *(uint8_t*)0x7fff001fef95 = t317;
    *(uint8_t*)0x7fff001fef94 = t318;
    *(uint8_t*)0x7fff001fef93 = t319;
    *(uint8_t*)0x7fff001fef92 = t320;
    *(uint8_t*)0x7fff001fef91 = t321;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t322;
    *(uint8_t*)0x7fff001fef9e = t323;
    *(uint8_t*)0x7fff001fef9d = t324;
    *(uint8_t*)0x7fff001fef9c = t325;
    *(uint8_t*)0x7fff001fef9b = t326;
    *(uint8_t*)0x7fff001fef9a = t327;
    *(uint8_t*)0x7fff001fef99 = t328;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t329;
    *(uint8_t*)0x7fff001fefb6 = t330;
    *(uint8_t*)0x7fff001fefb5 = t331;
    *(uint8_t*)0x7fff001fefb4 = t332;
    *(uint8_t*)0x7fff001fefb3 = t333;
    *(uint8_t*)0x7fff001fefb2 = t334;
    *(uint8_t*)0x7fff001fefb1 = t335;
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

    // 0x140491ba5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141afb4ff: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141afb510: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141320029: push rbp
    *(uint8_t*)0x7fff001fee37 = t308;
    *(uint8_t*)0x7fff001fee36 = t309;
    *(uint8_t*)0x7fff001fee35 = t310;
    *(uint8_t*)0x7fff001fee34 = t311;
    *(uint8_t*)0x7fff001fee33 = t312;
    *(uint8_t*)0x7fff001fee32 = t313;
    *(uint8_t*)0x7fff001fee31 = t314;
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
    *(uint8_t*)0x7fff001fede7 = t336;
    *(uint8_t*)0x7fff001fede6 = t337;
    *(uint8_t*)0x7fff001fede5 = t338;
    *(uint8_t*)0x7fff001fede4 = t339;
    *(uint8_t*)0x7fff001fede3 = t340;
    *(uint8_t*)0x7fff001fede2 = t341;
    *(uint8_t*)0x7fff001fede1 = t342;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x14132004d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t343;
    *(uint8_t*)0x7fff001fedde = t344;
    *(uint8_t*)0x7fff001feddd = t345;
    *(uint8_t*)0x7fff001feddc = t346;
    *(uint8_t*)0x7fff001feddb = t347;
    *(uint8_t*)0x7fff001fedda = t348;
    *(uint8_t*)0x7fff001fedd9 = t349;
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
    *(uint8_t*)0x7fff001fed9f = t350;
    *(uint8_t*)0x7fff001fed9e = t351;
    *(uint8_t*)0x7fff001fed9d = t352;
    *(uint8_t*)0x7fff001fed9c = t353;
    *(uint8_t*)0x7fff001fed9b = t354;
    *(uint8_t*)0x7fff001fed9a = t355;
    *(uint8_t*)0x7fff001fed99 = t356;
    *(uint64_t*)0x7fff001fed98 = v2844;

    // 0x14132008b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf25533aa0db3120b;

    // 0x14132008e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14132009f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf25533aa0db3120c;

    // 0x1413200d7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t357;
    *(uint8_t*)0x7fff001fedb6 = t358;
    *(uint8_t*)0x7fff001fedb5 = t359;
    *(uint8_t*)0x7fff001fedb4 = t360;
    *(uint8_t*)0x7fff001fedb3 = t361;
    *(uint8_t*)0x7fff001fedb2 = t362;
    *(uint8_t*)0x7fff001fedb1 = t363;
    *(uint64_t*)0x7fff001fedb0 = v2945;

    // 0x1413200e3: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2958;

    // 0x1413200f7: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t364;
    *(uint8_t*)0x7fff001fedd6 = t365;
    *(uint8_t*)0x7fff001fedd5 = t366;
    *(uint8_t*)0x7fff001fedd4 = t367;
    *(uint8_t*)0x7fff001fedd3 = t368;
    *(uint8_t*)0x7fff001fedd2 = t369;
    *(uint8_t*)0x7fff001fedd1 = t370;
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
    *(uint8_t*)0x7fff001fedaf = t371;
    *(uint8_t*)0x7fff001fedae = t372;
    *(uint8_t*)0x7fff001fedad = t373;
    *(uint8_t*)0x7fff001fedac = t374;
    *(uint8_t*)0x7fff001fedab = t375;
    *(uint8_t*)0x7fff001fedaa = t376;
    *(uint8_t*)0x7fff001feda9 = t377;
    *(uint64_t*)0x7fff001feda8 = v2999;

    // 0x14132011e: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t378;
    *(uint8_t*)0x7fff001fedce = t379;
    *(uint8_t*)0x7fff001fedcd = t380;
    *(uint8_t*)0x7fff001fedcc = t381;
    *(uint8_t*)0x7fff001fedcb = t382;
    *(uint8_t*)0x7fff001fedca = t383;
    *(uint8_t*)0x7fff001fedc9 = t384;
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
    *(uint8_t*)0x7fff001feda7 = t385;
    *(uint8_t*)0x7fff001feda6 = t386;
    *(uint8_t*)0x7fff001feda5 = t387;
    *(uint8_t*)0x7fff001feda4 = t388;
    *(uint8_t*)0x7fff001feda3 = t389;
    *(uint8_t*)0x7fff001feda2 = t390;
    *(uint8_t*)0x7fff001feda1 = t391;
    *(uint64_t*)0x7fff001feda0 = v3038;

    // 0x141320148: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t392;
    *(uint8_t*)0x7fff001fed26 = t393;
    *(uint8_t*)0x7fff001fed25 = t394;
    *(uint8_t*)0x7fff001fed24 = t395;
    *(uint8_t*)0x7fff001fed23 = t396;
    *(uint8_t*)0x7fff001fed22 = t397;
    *(uint8_t*)0x7fff001fed21 = t398;
    *(uint64_t*)0x7fff001fed20 = v3051;

    // 0x141320157: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t399;
    *(uint8_t*)0x7fff001fecfe = t400;
    *(uint8_t*)0x7fff001fecfd = t401;
    *(uint8_t*)0x7fff001fecfc = t402;
    *(uint8_t*)0x7fff001fecfb = t403;
    *(uint8_t*)0x7fff001fecfa = t404;
    *(uint8_t*)0x7fff001fecf9 = t405;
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
    *(uint8_t*)0x7fff001fed8f = t406;
    *(uint8_t*)0x7fff001fed8e = t407;
    *(uint8_t*)0x7fff001fed8d = t408;
    *(uint8_t*)0x7fff001fed8c = t409;
    *(uint8_t*)0x7fff001fed8b = t410;
    *(uint8_t*)0x7fff001fed8a = t411;
    *(uint8_t*)0x7fff001fed89 = t412;
    *(uint64_t*)0x7fff001fed88 = v2931;

    // 0x1413201e8: cmp rsi, 0x10
    *(bytes<0>*)<sym> = t413;

    // 0x1413201ec: adc r8d, 0
    *(bytes<0>*)<sym> = t414;

    // 0x14132021b: cmp r14, r8
    *(bytes<0>*)<sym> = 0x9e585af82d4cf8f6;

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
    *(bytes<0>*)<sym> = 0x3b3a044e2613ef92;

    // 0x1413203ea: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3840;

    // 0x14132041f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3916;

    // 0x14132042d: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x1a;
    *(uint8_t*)0x7fff001fedbe = 0xa6;
    *(uint8_t*)0x7fff001fedbd = 0x5b;
    *(uint8_t*)0x7fff001fedbc = 0x4a;
    *(uint8_t*)0x7fff001fedbb = 0xe1;
    *(uint8_t*)0x7fff001fedba = 0xfe;
    *(uint8_t*)0x7fff001fedb9 = 0xa1;
    *(uint64_t*)0x7fff001fedb8 = v2857;

    // 0x141320455: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3982;

    // 0x14132048d: mov r15d, r10d
    *(bytes<0>*)<sym> = t415;

    // 0x141320490: and r15d, r14d
    *(bytes<0>*)<sym> = t416;

    // 0x1413204d2: lea esi, [rax + r10]
    *(bytes<0>*)<sym> = t415;

    // 0x1413204eb: and r13d, r14d
    *(bytes<0>*)<sym> = t417;

    // 0x1413204ee: and esi, r14d
    *(bytes<0>*)<sym> = t417;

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
    *(bytes<0>*)<sym> = t418;

    // 0x14132050a: and ecx, r14d
    *(bytes<0>*)<sym> = t419;

    // 0x141320510: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14132051a: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141320527: and r13d, r14d
    *(bytes<0>*)<sym> = t420;

    // 0x141320530: and r14d, r9d
    *(bytes<0>*)<sym> = t421;

    // 0x14132055a: cmp ecx, r13d
    *(bytes<0>*)<sym> = t422;

    // 0x141320565: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141320572: or ecx, eax
    *(bytes<0>*)<sym> = t423;

    // 0x141320576: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141320584: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141320597: add r9d, r10d
    *(bytes<0>*)<sym> = t424;

    // 0x14132059a: add r9d, ecx
    *(bytes<0>*)<sym> = t425;

    // 0x1413205b4: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t426;
    *(uint8_t*)0x7fff001fed36 = t427;
    *(uint8_t*)0x7fff001fed35 = t428;
    *(uint8_t*)0x7fff001fed34 = t429;
    *(uint8_t*)0x7fff001fed33 = t430;
    *(uint8_t*)0x7fff001fed32 = t431;
    *(uint8_t*)0x7fff001fed31 = t432;
    *(uint64_t*)0x7fff001fed30 = v4550;

    // 0x14132072a: cmp r10, rcx
    *(bytes<0>*)<sym> = t433;

    // 0x141320735: and ecx, edi
    *(bytes<0>*)<sym> = t434;

    // 0x14132073a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t435;
    *(uint8_t*)0x7fff001fee26 = t436;
    *(uint8_t*)0x7fff001fee25 = t437;
    *(uint8_t*)0x7fff001fee24 = t438;
    *(uint8_t*)0x7fff001fee23 = t439;
    *(uint8_t*)0x7fff001fee22 = t440;
    *(uint8_t*)0x7fff001fee21 = t441;
    *(uint64_t*)0x7fff001fee20 = v4994;

    // 0x1413207d2: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t442;
    *(uint8_t*)0x7fff001fed46 = t443;
    *(uint8_t*)0x7fff001fed45 = t444;
    *(uint8_t*)0x7fff001fed44 = t445;
    *(uint8_t*)0x7fff001fed43 = t446;
    *(uint8_t*)0x7fff001fed42 = t447;
    *(uint8_t*)0x7fff001fed41 = t448;
    *(uint64_t*)0x7fff001fed40 = v5167;

    // 0x1413207f3: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t449;
    *(uint8_t*)0x7fff001fed4e = t450;
    *(uint8_t*)0x7fff001fed4d = t451;
    *(uint8_t*)0x7fff001fed4c = t452;
    *(uint8_t*)0x7fff001fed4b = t453;
    *(uint8_t*)0x7fff001fed4a = t454;
    *(uint8_t*)0x7fff001fed49 = t455;
    *(uint64_t*)0x7fff001fed48 = v5207;

    // 0x141320839: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t456;
    *(uint8_t*)0x7fff001fed56 = t457;
    *(uint8_t*)0x7fff001fed55 = t458;
    *(uint8_t*)0x7fff001fed54 = t459;
    *(uint8_t*)0x7fff001fed53 = t460;
    *(uint8_t*)0x7fff001fed52 = t461;
    *(uint8_t*)0x7fff001fed51 = t462;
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
    *(bytes<0>*)<sym> = t463;

    // 0x1413208aa: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5424;

    // 0x1413208b9: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x59;
    *(uint8_t*)0x7fff001fed3e = 0xcd;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0xad;
    *(uint8_t*)0x7fff001fed3b = 0x59;
    *(uint8_t*)0x7fff001fed3a = 0xf8;
    *(uint8_t*)0x7fff001fed39 = 0x53;
    *(uint64_t*)0x7fff001fed38 = v5453;

    // 0x1413209e1: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5795;

    // 0x141320a29: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4640;

    // 0x141320a33: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5885;

    // 0x141320a41: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x64;
    *(uint8_t*)0x7fff001fedf6 = 0x1d;
    *(uint8_t*)0x7fff001fedf5 = 0x5c;
    *(uint8_t*)0x7fff001fedf4 = 0xad;
    *(uint8_t*)0x7fff001fedf3 = 0xd1;
    *(uint8_t*)0x7fff001fedf2 = 0x2c;
    *(uint8_t*)0x7fff001fedf1 = 0x7c;
    *(uint64_t*)0x7fff001fedf0 = v5916;

    // 0x141320b6a: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6260;

    // 0x141320c04: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t464;
    *(uint8_t*)0x7fff001fee1e = t465;
    *(uint8_t*)0x7fff001fee1d = t466;
    *(uint8_t*)0x7fff001fee1c = t467;
    *(uint8_t*)0x7fff001fee1b = t468;
    *(uint8_t*)0x7fff001fee1a = t469;
    *(uint8_t*)0x7fff001fee19 = t470;
    *(uint64_t*)0x7fff001fee18 = v6464;

    // 0x141320c67: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6605;

    // 0x141320c8c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t471;
    *(uint8_t*)0x7fff001fede6 = t472;
    *(uint8_t*)0x7fff001fede5 = t473;
    *(uint8_t*)0x7fff001fede4 = t474;
    *(uint8_t*)0x7fff001fede3 = t475;
    *(uint8_t*)0x7fff001fede2 = t476;
    *(uint8_t*)0x7fff001fede1 = t477;
    *(uint64_t*)0x7fff001fede0 = v6660;

    // 0x141320c9f: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6645;

    // 0x141320cc7: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t478;
    *(uint8_t*)0x7fff001fedde = t479;
    *(uint8_t*)0x7fff001feddd = t480;
    *(uint8_t*)0x7fff001feddc = t481;
    *(uint8_t*)0x7fff001feddb = t482;
    *(uint8_t*)0x7fff001fedda = t483;
    *(uint8_t*)0x7fff001fedd9 = t484;
    *(uint64_t*)0x7fff001fedd8 = v6754;

    // 0x141320d8b: cmp rcx, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x141320d96: cmp rcx, r8
    *(bytes<0>*)<sym> = v6985;

    // 0x141320db4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t485;
    *(uint8_t*)0x7fff001fedd6 = t486;
    *(uint8_t*)0x7fff001fedd5 = t487;
    *(uint8_t*)0x7fff001fedd4 = t488;
    *(uint8_t*)0x7fff001fedd3 = t489;
    *(uint8_t*)0x7fff001fedd2 = t490;
    *(uint8_t*)0x7fff001fedd1 = t491;
    *(uint64_t*)0x7fff001fedd0 = v7076;

    // 0x141320eb7: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t492;
    *(uint8_t*)0x7fff001fee46 = t493;
    *(uint8_t*)0x7fff001fee45 = t494;
    *(uint8_t*)0x7fff001fee44 = t495;
    *(uint8_t*)0x7fff001fee43 = t496;
    *(uint8_t*)0x7fff001fee42 = t497;
    *(uint8_t*)0x7fff001fee41 = t498;
    *(uint64_t*)0x7fff001fee40 = v7345;

    // 0x141320ebf: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t499;
    *(uint8_t*)0x7fff001fee4e = t500;
    *(uint8_t*)0x7fff001fee4d = t501;
    *(uint8_t*)0x7fff001fee4c = t502;
    *(uint8_t*)0x7fff001fee4b = t503;
    *(uint8_t*)0x7fff001fee4a = t504;
    *(uint8_t*)0x7fff001fee49 = t505;
    *(uint64_t*)0x7fff001fee48 = v7358;

    // 0x141320ec8: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t506;
    *(uint8_t*)0x7fff001fee76 = t507;
    *(uint8_t*)0x7fff001fee75 = t508;
    *(uint8_t*)0x7fff001fee74 = t509;
    *(uint8_t*)0x7fff001fee73 = t510;
    *(uint8_t*)0x7fff001fee72 = t511;
    *(uint8_t*)0x7fff001fee71 = t512;
    *(uint64_t*)0x7fff001fee70 = v7371;

    // 0x141320ecd: mov qword ptr [r12 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t513;
    *(uint8_t*)0x7fff001fee96 = t514;
    *(uint8_t*)0x7fff001fee95 = t515;
    *(uint8_t*)0x7fff001fee94 = t516;
    *(uint8_t*)0x7fff001fee93 = t517;
    *(uint8_t*)0x7fff001fee92 = t518;
    *(uint8_t*)0x7fff001fee91 = t519;
    *(uint64_t*)0x7fff001fee90 = v6847;

    // 0x141320ed2: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t520;
    *(uint8_t*)0x7fff001feece = t521;
    *(uint8_t*)0x7fff001feecd = t522;
    *(uint8_t*)0x7fff001feecc = t523;
    *(uint8_t*)0x7fff001feecb = t524;
    *(uint8_t*)0x7fff001feeca = t525;
    *(uint8_t*)0x7fff001feec9 = t526;
    *(uint64_t*)0x7fff001feec8 = v6951;

    // 0x141320ede: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t527;
    *(uint8_t*)0x7fff001fef2e = t528;
    *(uint8_t*)0x7fff001fef2d = t529;
    *(uint8_t*)0x7fff001fef2c = t530;
    *(uint8_t*)0x7fff001fef2b = t531;
    *(uint8_t*)0x7fff001fef2a = t532;
    *(uint8_t*)0x7fff001fef29 = t533;
    *(uint64_t*)0x7fff001fef28 = v7406;

    // 0x141320ee6: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t534;
    *(uint8_t*)0x7fff001fef36 = t535;
    *(uint8_t*)0x7fff001fef35 = t536;
    *(uint8_t*)0x7fff001fef34 = t537;
    *(uint8_t*)0x7fff001fef33 = t538;
    *(uint8_t*)0x7fff001fef32 = t539;
    *(uint8_t*)0x7fff001fef31 = t540;
    *(uint64_t*)0x7fff001fef30 = v7242;

    // 0x141320eee: mov qword ptr [r12 + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t541;
    *(uint8_t*)0x7fff001fef3e = t542;
    *(uint8_t*)0x7fff001fef3d = t543;
    *(uint8_t*)0x7fff001fef3c = t544;
    *(uint8_t*)0x7fff001fef3b = t545;
    *(uint8_t*)0x7fff001fef3a = t546;
    *(uint8_t*)0x7fff001fef39 = t547;
    *(uint64_t*)0x7fff001fef38 = v7285;

    // 0x141320f68: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t548;
    *(uint8_t*)0x7fff001fef46 = t549;
    *(uint8_t*)0x7fff001fef45 = t550;
    *(uint8_t*)0x7fff001fef44 = t551;
    *(uint8_t*)0x7fff001fef43 = t552;
    *(uint8_t*)0x7fff001fef42 = t553;
    *(uint8_t*)0x7fff001fef41 = t554;
    *(uint64_t*)0x7fff001fef40 = v7566;

    // 0x141320f92: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t555;
    *(uint8_t*)0x7fff001fef66 = t556;
    *(uint8_t*)0x7fff001fef65 = t557;
    *(uint8_t*)0x7fff001fef64 = t558;
    *(uint8_t*)0x7fff001fef63 = t559;
    *(uint8_t*)0x7fff001fef62 = t560;
    *(uint8_t*)0x7fff001fef61 = t561;
    *(uint64_t*)0x7fff001fef60 = v7617;

    // 0x141320fb6: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7648;

    // 0x141320fda: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t562;
    *(uint8_t*)0x7fff001fef96 = t563;
    *(uint8_t*)0x7fff001fef95 = t564;
    *(uint8_t*)0x7fff001fef94 = t565;
    *(uint8_t*)0x7fff001fef93 = t566;
    *(uint8_t*)0x7fff001fef92 = t567;
    *(uint8_t*)0x7fff001fef91 = t568;
    *(uint64_t*)0x7fff001fef90 = v7679;

    // 0x141320fe6: and eax, esi
    *(bytes<0>*)<sym> = t569;

    // 0x14132100a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t570;
    *(uint8_t*)0x7fff001fefb6 = t571;
    *(uint8_t*)0x7fff001fefb5 = t572;
    *(uint8_t*)0x7fff001fefb4 = t573;
    *(uint8_t*)0x7fff001fefb3 = t574;
    *(uint8_t*)0x7fff001fefb2 = t575;
    *(uint8_t*)0x7fff001fefb1 = t576;
    *(uint64_t*)0x7fff001fefb0 = v7740;

    // 0x141321081: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7867;

    // 0x1403e47ec: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x47;
    *(uint64_t*)0x7fff001fee38 = 0x1403e47f1;

    // 0x1403e47f9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x47;
    *(uint64_t*)0x7fff001feff8 = 0x1403e47fd;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t577;
    *(uint8_t*)0x7fff001feff6 = t578;
    *(uint8_t*)0x7fff001feff5 = t579;
    *(uint8_t*)0x7fff001feff4 = t580;
    *(uint8_t*)0x7fff001feff3 = t581;
    *(uint8_t*)0x7fff001feff2 = t582;
    *(uint8_t*)0x7fff001feff1 = t583;
    *(uint64_t*)0x7fff001feff0 = v8134;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t584;
    *(uint8_t*)0x7fff001fefee = t585;
    *(uint8_t*)0x7fff001fefed = t586;
    *(uint8_t*)0x7fff001fefec = t587;
    *(uint8_t*)0x7fff001fefeb = t588;
    *(uint8_t*)0x7fff001fefea = t589;
    *(uint8_t*)0x7fff001fefe9 = t590;
    *(uint64_t*)0x7fff001fefe8 = v8142;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t591;
    *(uint8_t*)0x7fff001fefe6 = t592;
    *(uint8_t*)0x7fff001fefe5 = t593;
    *(uint8_t*)0x7fff001fefe4 = t594;
    *(uint8_t*)0x7fff001fefe3 = t595;
    *(uint8_t*)0x7fff001fefe2 = t596;
    *(uint8_t*)0x7fff001fefe1 = t597;
    *(uint64_t*)0x7fff001fefe0 = v8174;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t598;
    *(uint8_t*)0x7fff001fefde = t599;
    *(uint8_t*)0x7fff001fefdd = t600;
    *(uint8_t*)0x7fff001fefdc = t601;
    *(uint8_t*)0x7fff001fefdb = t602;
    *(uint8_t*)0x7fff001fefda = t603;
    *(uint8_t*)0x7fff001fefd9 = t604;
    *(uint64_t*)0x7fff001fefd8 = v8172;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;
```
