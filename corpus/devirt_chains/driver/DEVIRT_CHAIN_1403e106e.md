# Devirtualized pseudocode — chain driver_1403e106e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e106e` |
| seed | `0x5e497eee53805dd` |
| insns_emulated | `3406` |
| expected_insns | `930` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x74ed77ed19d47f7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 882 |
| raw mem_writes | 5950 |
| stmts after lifting | 2088 |
| constant-only writes before fold | 1089 |
| constant-only writes after fold  | 1089 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 561 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.69 |

## Final register state (meta.final_regs)

```
   rax = 0x74ed77ed19d351b
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x74ed77ed19d47f9
```

## CSE common sub-expressions

```
    t1 = (v2822 * v2805)
    t2 = concat(extract<63:8>(v2403), 0x0)
    t3 = (v2830 + v2807)
    t4 = (v2891 * v2805)
    t5 = (v2893 + v2884)
    t6 = (v2897 - v2830)
    t7 = (v2913 + v2905)
    t8 = (v2880 + v2923)
    t9 = (v2923 + v2807)
   t10 = (v2990 - v2830)
   t11 = (v2992 - v2978)
   t12 = zext<?>(v3019)
   t13 = concat(extract<63:8>(v3020), 0x1)
   t14 = (v3012 + v2965)
   t15 = (v2988 - v3029)
   t16 = (v3045 + v3037)
   t17 = (v3057 + v3029)
   t18 = (v3315 + v2050)
   t19 = (v3353 * v3366)
   t20 = (v3368 + v2729)
   t21 = (v4187 * v4174)
   t22 = (v4195 ^ v4193)
   t23 = (v4197 * v4193)
   t24 = (v4208 >> 0x3c)
   t25 = (v4217 >> 0x20)
   t26 = (v4219 >> (zext<64>(extract<7:0>(v4210)) & 0x3f))
   t27 = (v4235 ^ v4233)
   t28 = (v4239 * v4233)
   t29 = (v4250 >> 0x3c)
   t30 = (v4259 >> 0x20)
   t31 = (v4261 >> (zext<64>(extract<7:0>(v4252)) & 0x3f))
   t32 = (v4226 ^ v4204)
   t33 = (v4275 * v4193)
   t34 = (v4268 ^ v4246)
   t35 = (v4286 * v4233)
   t36 = (v4282 ^ v4293)
   t37 = (v4304 ^ v4297)
   t38 = (v4315 ^ v4313)
   t39 = (v4317 * v4313)
   t40 = (v4328 >> 0x3c)
   t41 = (v4337 >> 0x20)
   t42 = (v4339 >> (zext<64>(extract<7:0>(v4330)) & 0x3f))
   t43 = (v4346 ^ v4324)
   t44 = (v4353 * v4313)
   t45 = (v4360 ^ v4293)
   t46 = (v4371 ^ v4364)
   t47 = (v4373 | v4306)
   t48 = concat(extract<63:8>(v4306), ((v4423 == 1) ? 0x1 : 0x0))
   t49 = (v4440 ^ v4427)
   t50 = (v4442 * v4427)
   t51 = (v4453 >> 0x3c)
   t52 = (v4462 >> 0x20)
   t53 = (v4464 >> (zext<64>(extract<7:0>(v4455)) & 0x3f))
   t54 = (v4471 ^ v4449)
   t55 = (v4478 * v4427)
   t56 = concat(0x0, (0x1 & ((v4423 == 1) ? 0x1 : 0x0)))
   t57 = (v4485 ^ v4293)
   t58 = concat(0x0, ((v4511 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v4518)
   t60 = zext<?>(v4521)
   t61 = (v4544 ^ v4542)
   t62 = (v4546 * v4542)
   t63 = (v4557 >> 0x3c)
   t64 = (v4566 >> 0x20)
   t65 = (v4568 >> (zext<64>(extract<7:0>(v4559)) & 0x3f))
   t66 = (v4575 ^ v4553)
   t67 = (v4582 * v4542)
   t68 = (v4589 ^ v4293)
   t69 = (v4619 - v4611)
   t70 = (v4629 + v4621)
   t71 = (v4631 * v4529)
   t72 = (v4643 + v4611)
   t73 = (v4943 - v4685)
   t74 = (v5055 - v4685)
   t75 = (v5062 - v4966)
   t76 = (v5091 + v5083)
   t77 = (v5105 ^ v5101)
   t78 = (v5107 * v5101)
   t79 = (v5118 >> 0x3c)
   t80 = (v5127 >> 0x20)
   t81 = (v5129 >> (zext<64>(extract<7:0>(v5120)) & 0x3f))
   t82 = (v5145 ^ v5143)
   t83 = (v5147 * v5143)
   t84 = (v5158 >> 0x3c)
   t85 = (v5167 >> 0x20)
   t86 = (v5169 >> (zext<64>(extract<7:0>(v5160)) & 0x3f))
   t87 = (v5136 ^ v5114)
   t88 = (v5183 * v5101)
   t89 = (v5176 ^ v5154)
   t90 = (v5194 * v5143)
   t91 = (v5201 ^ v5190)
   t92 = (v5212 ^ v5205)
   t93 = (v5223 ^ v5221)
   t94 = (v5225 * v5221)
   t95 = (v5236 >> 0x3c)
   t96 = (v5245 >> 0x20)
   t97 = (v5247 >> (zext<64>(extract<7:0>(v5238)) & 0x3f))
   t98 = (v5254 ^ v5232)
   t99 = (v5261 * v5221)
  t100 = (v5268 ^ v5190)
  t101 = (v5279 ^ v5272)
  t102 = (v5303 + v5070)
  t103 = (v5313 - v5305)
  t104 = (v5281 | v5214)
  t105 = concat(extract<63:8>(v5070), ((v5345 == 1) ? 0x1 : 0x0))
  t106 = concat(extract<63:8>(v5070), 0x0)
  t107 = (v5358 ^ v5356)
  t108 = (v5360 * v5356)
  t109 = (v5371 >> 0x3c)
  t110 = (v5380 >> 0x20)
  t111 = (v5382 >> (zext<64>(extract<7:0>(v5373)) & 0x3f))
  t112 = (v5389 ^ v5367)
  t113 = (v5396 * v5356)
  t114 = (v5403 ^ v5190)
  t115 = concat(0x0, ((v5422 == 1) ? 0x1 : 0x0))
  t116 = (v5103 ^ v5550)
  t117 = (v5552 * v5550)
  t118 = (v5563 >> 0x3c)
  t119 = (v5572 >> 0x20)
  t120 = (v5574 >> (zext<64>(extract<7:0>(v5565)) & 0x3f))
  t121 = (v5581 ^ v5559)
  t122 = (v5588 * v5550)
  t123 = (v5595 ^ v5190)
  t124 = (v5599 - v4685)
  t125 = (v5606 - v4966)
  t126 = (v5638 + v5630)
  t127 = (v5305 + v5426)
  t128 = (v5656 + v5670)
  t129 = (v5764 * v5736)
  t130 = (v5772 - v5766)
  t131 = (v5736 - v5766)
  t132 = (v5780 + v5817)
  t133 = (v5796 - v5817)
  t134 = (v5943 | v5755)
  t135 = (v5959 * v5950)
  t136 = (v5961 + v5890)
  t137 = (v5903 * v5950)
  t138 = (v5984 + v5890)
  t139 = (v6007 * v5950)
  t140 = (v6013 + v6009)
  t141 = (v6015 * v2805)
  t142 = (v6141 * v5950)
  t143 = (v5757 * v6195)
  t144 = (v6174 + v6203)
  t145 = (v6215 - v6207)
  t146 = (v6217 + v6193)
  t147 = (v6195 - v6203)
  t148 = (v6237 - v6233)
  t149 = (v6233 + v6207)
  t150 = (v6261 + v6253)
  t151 = (v6294 * v4174)
  t152 = (v6296 * v5950)
  t153 = (v6300 + v4237)
  t154 = (v6314 * v6316)
  t155 = (v6329 | v5957)
  t156 = (v6336 * v6316)
  t157 = (v6349 * v6343)
  t158 = (v6356 + v6318)
  t159 = (v6343 * v6312)
  t160 = (v6368 + v3372)
  t161 = (v6896 & 0xffffffffffffff00)
  t162 = (v6892 | v6898)
  t163 = (v6914 * v6905)
  t164 = (v6905 * v6928)
  t165 = (v7014 + v6894)
  t166 = (v6936 + v7073)
  t167 = (v7063 - v7073)
  t168 = (v7048 | v7093)
  t169 = (v7085 * v7095)
  t170 = (v7102 + v7077)
  t171 = (v7129 * v5950)
  t172 = (v7164 * v7093)
  t173 = (v7178 + v7172)
  t174 = (v7207 + v4593)
  t175 = (v7278 * v7093)
  t176 = (v7260 - v7286)
  t177 = (v7298 + v7290)
  t178 = (v7290 - v7308)
  t179 = (v7320 + v7312)
  t180 = (v7342 + v7334)
  t181 = (v7364 + v7286)
  t182 = (v7372 + v7308)
  t183 = (v7404 + v7396)
  t184 = (v7406 + v5680)
  t185 = extract<63:56>(v2048)
  t186 = extract<55:48>(v2048)
  t187 = extract<47:40>(v2048)
  t188 = extract<39:32>(v2048)
  t189 = extract<31:24>(v2048)
  t190 = extract<23:16>(v2048)
  t191 = extract<15:8>(v2048)
  t192 = extract<63:56>(v2050)
  t193 = extract<55:48>(v2050)
  t194 = extract<47:40>(v2050)
  t195 = extract<39:32>(v2050)
  t196 = extract<31:24>(v2050)
  t197 = extract<23:16>(v2050)
  t198 = extract<15:8>(v2050)
  t199 = extract<63:56>(v2054)
  t200 = extract<55:48>(v2054)
  t201 = extract<47:40>(v2054)
  t202 = extract<39:32>(v2054)
  t203 = extract<31:24>(v2054)
  t204 = extract<23:16>(v2054)
  t205 = extract<15:8>(v2054)
  t206 = extract<63:56>(v2058)
  t207 = extract<55:48>(v2058)
  t208 = extract<47:40>(v2058)
  t209 = extract<39:32>(v2058)
  t210 = extract<31:24>(v2058)
  t211 = extract<23:16>(v2058)
  t212 = extract<15:8>(v2058)
  t213 = extract<63:56>(v2056)
  t214 = extract<55:48>(v2056)
  t215 = extract<47:40>(v2056)
  t216 = extract<39:32>(v2056)
  t217 = extract<31:24>(v2056)
  t218 = extract<23:16>(v2056)
  t219 = extract<15:8>(v2056)
  t220 = extract<63:56>(v2051)
  t221 = extract<55:48>(v2051)
  t222 = extract<47:40>(v2051)
  t223 = extract<39:32>(v2051)
  t224 = extract<31:24>(v2051)
  t225 = extract<23:16>(v2051)
  t226 = extract<15:8>(v2051)
  t227 = extract<63:56>(v2053)
  t228 = extract<55:48>(v2053)
  t229 = extract<47:40>(v2053)
  t230 = extract<39:32>(v2053)
  t231 = extract<31:24>(v2053)
  t232 = extract<23:16>(v2053)
  t233 = extract<15:8>(v2053)
  t234 = extract<63:56>(v2055)
  t235 = extract<55:48>(v2055)
  t236 = extract<47:40>(v2055)
  t237 = extract<39:32>(v2055)
  t238 = extract<31:24>(v2055)
  t239 = extract<23:16>(v2055)
  t240 = extract<15:8>(v2055)
  t241 = extract<63:56>(v2057)
  t242 = extract<55:48>(v2057)
  t243 = extract<47:40>(v2057)
  t244 = extract<39:32>(v2057)
  t245 = extract<31:24>(v2057)
  t246 = extract<23:16>(v2057)
  t247 = extract<15:8>(v2057)
  t248 = extract<63:56>(v2403)
  t249 = extract<55:48>(v2403)
  t250 = extract<47:40>(v2403)
  t251 = extract<39:32>(v2403)
  t252 = extract<31:24>(v2403)
  t253 = extract<23:16>(v2403)
  t254 = extract<15:8>(v2403)
  t255 = extract<63:56>(v2059)
  t256 = extract<55:48>(v2059)
  t257 = extract<47:40>(v2059)
  t258 = extract<39:32>(v2059)
  t259 = extract<31:24>(v2059)
  t260 = extract<23:16>(v2059)
  t261 = extract<15:8>(v2059)
  t262 = extract<63:56>(v2049)
  t263 = extract<55:48>(v2049)
  t264 = extract<47:40>(v2049)
  t265 = extract<39:32>(v2049)
  t266 = extract<31:24>(v2049)
  t267 = extract<23:16>(v2049)
  t268 = extract<15:8>(v2049)
  t269 = extract<63:56>(v2805)
  t270 = extract<55:48>(v2805)
  t271 = extract<47:40>(v2805)
  t272 = extract<39:32>(v2805)
  t273 = extract<31:24>(v2805)
  t274 = extract<23:16>(v2805)
  t275 = extract<15:8>(v2805)
  t276 = extract<63:56>(v2927)
  t277 = extract<55:48>(v2927)
  t278 = extract<47:40>(v2927)
  t279 = extract<39:32>(v2927)
  t280 = extract<31:24>(v2927)
  t281 = extract<23:16>(v2927)
  t282 = extract<15:8>(v2927)
  t283 = extract<63:56>(v2965)
  t284 = extract<55:48>(v2965)
  t285 = extract<47:40>(v2965)
  t286 = extract<39:32>(v2965)
  t287 = extract<31:24>(v2965)
  t288 = extract<23:16>(v2965)
  t289 = extract<15:8>(v2965)
  t290 = extract<31:0>(v2855)
  t291 = extract<63:56>(v3061)
  t292 = extract<55:48>(v3061)
  t293 = extract<47:40>(v3061)
  t294 = extract<39:32>(v3061)
  t295 = extract<31:24>(v3061)
  t296 = extract<23:16>(v3061)
  t297 = extract<15:8>(v3061)
  t298 = extract<63:56>(v3319)
  t299 = extract<55:48>(v3319)
  t300 = extract<47:40>(v3319)
  t301 = extract<39:32>(v3319)
  t302 = extract<31:24>(v3319)
  t303 = extract<23:16>(v3319)
  t304 = extract<15:8>(v3319)
  t305 = extract<63:56>(v3338)
  t306 = extract<55:48>(v3338)
  t307 = extract<47:40>(v3338)
  t308 = extract<39:32>(v3338)
  t309 = extract<31:24>(v3338)
  t310 = extract<23:16>(v3338)
  t311 = extract<15:8>(v3338)
  t312 = extract<63:56>(v3353)
  t313 = extract<55:48>(v3353)
  t314 = extract<47:40>(v3353)
  t315 = extract<39:32>(v3353)
  t316 = extract<31:24>(v3353)
  t317 = extract<23:16>(v3353)
  t318 = extract<15:8>(v3353)
  t319 = extract<63:56>(v3372)
  t320 = extract<55:48>(v3372)
  t321 = extract<47:40>(v3372)
  t322 = extract<39:32>(v3372)
  t323 = extract<31:24>(v3372)
  t324 = extract<23:16>(v3372)
  t325 = extract<15:8>(v3372)
  t326 = extract<63:56>(v4174)
  t327 = extract<55:48>(v4174)
  t328 = extract<47:40>(v4174)
  t329 = extract<39:32>(v4174)
  t330 = extract<31:24>(v4174)
  t331 = extract<23:16>(v4174)
  t332 = extract<15:8>(v4174)
  t333 = extract<63:56>(v4237)
  t334 = extract<55:48>(v4237)
  t335 = extract<47:40>(v4237)
  t336 = extract<39:32>(v4237)
  t337 = extract<31:24>(v4237)
  t338 = extract<23:16>(v4237)
  t339 = extract<15:8>(v4237)
  t340 = (v4496 - v4503)
  t341 = (0x1 & ((v4423 == 1) ? 0x1 : 0x0))
  t342 = zext<?>(v4517)
  t343 = (extract<31:0>(v4515) & v4518)
  t344 = extract<63:56>(v4522)
  t345 = extract<55:48>(v4522)
  t346 = extract<47:40>(v4522)
  t347 = extract<39:32>(v4522)
  t348 = extract<31:24>(v4521)
  t349 = extract<23:16>(v4521)
  t350 = extract<15:8>(v4521)
  t351 = extract<63:56>(v4593)
  t352 = extract<55:48>(v4593)
  t353 = extract<47:40>(v4593)
  t354 = extract<39:32>(v4593)
  t355 = extract<31:24>(v4593)
  t356 = extract<23:16>(v4593)
  t357 = extract<15:8>(v4593)
  t358 = extract<63:56>(v4685)
  t359 = extract<55:48>(v4685)
  t360 = extract<47:40>(v4685)
  t361 = extract<39:32>(v4685)
  t362 = extract<31:24>(v4685)
  t363 = extract<23:16>(v4685)
  t364 = extract<15:8>(v4685)
  t365 = (v5407 - v5414)
  t366 = extract<63:56>(v5441)
  t367 = extract<55:48>(v5441)
  t368 = extract<47:40>(v5441)
  t369 = extract<39:32>(v5441)
  t370 = extract<31:24>(v5441)
  t371 = extract<23:16>(v5441)
  t372 = extract<15:8>(v5441)
  t373 = extract<63:56>(v5454)
  t374 = extract<55:48>(v5454)
  t375 = extract<47:40>(v5454)
  t376 = extract<39:32>(v5454)
  t377 = extract<31:24>(v5454)
  t378 = extract<23:16>(v5454)
  t379 = extract<15:8>(v5454)
  t380 = extract<63:56>(v5467)
  t381 = extract<55:48>(v5467)
  t382 = extract<47:40>(v5467)
  t383 = extract<39:32>(v5467)
  t384 = extract<31:24>(v5467)
  t385 = extract<23:16>(v5467)
  t386 = extract<15:8>(v5467)
  t387 = extract<63:56>(v5680)
  t388 = extract<55:48>(v5680)
  t389 = extract<47:40>(v5680)
  t390 = extract<39:32>(v5680)
  t391 = extract<31:24>(v5680)
  t392 = extract<23:16>(v5680)
  t393 = extract<15:8>(v5680)
  t394 = extract<63:56>(v5867)
  t395 = extract<55:48>(v5867)
  t396 = extract<47:40>(v5867)
  t397 = extract<39:32>(v5867)
  t398 = extract<31:24>(v5867)
  t399 = extract<23:16>(v5867)
  t400 = extract<15:8>(v5867)
  t401 = extract<63:56>(v5965)
  t402 = extract<55:48>(v5965)
  t403 = extract<47:40>(v5965)
  t404 = extract<39:32>(v5965)
  t405 = extract<31:24>(v5965)
  t406 = extract<23:16>(v5965)
  t407 = extract<15:8>(v5965)
  t408 = extract<63:56>(v5988)
  t409 = extract<55:48>(v5988)
  t410 = extract<47:40>(v5988)
  t411 = extract<39:32>(v5988)
  t412 = extract<31:24>(v5988)
  t413 = extract<23:16>(v5988)
  t414 = extract<15:8>(v5988)
  t415 = extract<63:56>(v6023)
  t416 = extract<55:48>(v6023)
  t417 = extract<47:40>(v6023)
  t418 = extract<39:32>(v6023)
  t419 = extract<31:24>(v6023)
  t420 = extract<23:16>(v6023)
  t421 = extract<15:8>(v6023)
  t422 = extract<63:56>(v6153)
  t423 = extract<55:48>(v6153)
  t424 = extract<47:40>(v6153)
  t425 = extract<39:32>(v6153)
  t426 = extract<31:24>(v6153)
  t427 = extract<23:16>(v6153)
  t428 = extract<15:8>(v6153)
  t429 = extract<63:56>(v6792)
  t430 = extract<55:48>(v6792)
  t431 = extract<47:40>(v6792)
  t432 = extract<39:32>(v6792)
  t433 = extract<31:24>(v6792)
  t434 = extract<23:16>(v6792)
  t435 = extract<15:8>(v6792)
  t436 = extract<63:56>(v6805)
  t437 = extract<55:48>(v6805)
  t438 = extract<47:40>(v6805)
  t439 = extract<39:32>(v6805)
  t440 = extract<31:24>(v6805)
  t441 = extract<23:16>(v6805)
  t442 = extract<15:8>(v6805)
  t443 = extract<63:56>(v6818)
  t444 = extract<55:48>(v6818)
  t445 = extract<47:40>(v6818)
  t446 = extract<39:32>(v6818)
  t447 = extract<31:24>(v6818)
  t448 = extract<23:16>(v6818)
  t449 = extract<15:8>(v6818)
  t450 = extract<63:56>(v6831)
  t451 = extract<55:48>(v6831)
  t452 = extract<47:40>(v6831)
  t453 = extract<39:32>(v6831)
  t454 = extract<31:24>(v6831)
  t455 = extract<23:16>(v6831)
  t456 = extract<15:8>(v6831)
  t457 = extract<63:56>(v6844)
  t458 = extract<55:48>(v6844)
  t459 = extract<47:40>(v6844)
  t460 = extract<39:32>(v6844)
  t461 = extract<31:24>(v6844)
  t462 = extract<23:16>(v6844)
  t463 = extract<15:8>(v6844)
  t464 = extract<63:56>(v6857)
  t465 = extract<55:48>(v6857)
  t466 = extract<47:40>(v6857)
  t467 = extract<39:32>(v6857)
  t468 = extract<31:24>(v6857)
  t469 = extract<23:16>(v6857)
  t470 = extract<15:8>(v6857)
  t471 = extract<63:56>(v6286)
  t472 = extract<55:48>(v6286)
  t473 = extract<47:40>(v6286)
  t474 = extract<39:32>(v6286)
  t475 = extract<31:24>(v6286)
  t476 = extract<23:16>(v6286)
  t477 = extract<15:8>(v6286)
  t478 = extract<63:56>(v6304)
  t479 = extract<55:48>(v6304)
  t480 = extract<47:40>(v6304)
  t481 = extract<39:32>(v6304)
  t482 = extract<31:24>(v6304)
  t483 = extract<23:16>(v6304)
  t484 = extract<15:8>(v6304)
  t485 = extract<63:56>(v6384)
  t486 = extract<55:48>(v6384)
  t487 = extract<47:40>(v6384)
  t488 = extract<39:32>(v6384)
  t489 = extract<31:24>(v6384)
  t490 = extract<23:16>(v6384)
  t491 = extract<15:8>(v6384)
  t492 = extract<63:56>(v7106)
  t493 = extract<55:48>(v7106)
  t494 = extract<47:40>(v7106)
  t495 = extract<39:32>(v7106)
  t496 = extract<31:24>(v7106)
  t497 = extract<23:16>(v7106)
  t498 = extract<15:8>(v7106)
  t499 = extract<63:56>(v7141)
  t500 = extract<55:48>(v7141)
  t501 = extract<47:40>(v7141)
  t502 = extract<39:32>(v7141)
  t503 = extract<31:24>(v7141)
  t504 = extract<23:16>(v7141)
  t505 = extract<15:8>(v7141)
  t506 = extract<63:56>(v7186)
  t507 = extract<55:48>(v7186)
  t508 = extract<47:40>(v7186)
  t509 = extract<39:32>(v7186)
  t510 = extract<31:24>(v7186)
  t511 = extract<23:16>(v7186)
  t512 = extract<15:8>(v7186)
  t513 = extract<63:56>(v7215)
  t514 = extract<55:48>(v7215)
  t515 = extract<47:40>(v7215)
  t516 = extract<39:32>(v7215)
  t517 = extract<31:24>(v7215)
  t518 = extract<23:16>(v7215)
  t519 = extract<15:8>(v7215)
  t520 = extract<7:0>(v7480)
  t521 = (0x2 * extract<7:0>(v7480))
  t522 = (0x3 * extract<7:0>(v7480))
  t523 = (0x4 * extract<7:0>(v7480))
  t524 = (0x5 * extract<7:0>(v7480))
  t525 = (0x6 * extract<7:0>(v7480))
  t526 = (0x7 * extract<7:0>(v7480))
  t527 = (0x8 * extract<7:0>(v7480))
  t528 = (0x9 * extract<7:0>(v7480))
  t529 = (0xa * extract<7:0>(v7480))
  t530 = (0xb * extract<7:0>(v7480))
  t531 = (0xc * extract<7:0>(v7480))
  t532 = (0xd * extract<7:0>(v7480))
  t533 = (0xe * extract<7:0>(v7480))
  t534 = (0xf * extract<7:0>(v7480))
  t535 = (0x10 * extract<7:0>(v7480))
  t536 = (0x11 * extract<7:0>(v7480))
  t537 = (0x12 * extract<7:0>(v7480))
  t538 = (0x13 * extract<7:0>(v7480))
  t539 = (0x14 * extract<7:0>(v7480))
  t540 = (0x15 * extract<7:0>(v7480))
  t541 = (0x16 * extract<7:0>(v7480))
  t542 = (0x17 * extract<7:0>(v7480))
  t543 = (0x18 * extract<7:0>(v7480))
  t544 = (0x19 * extract<7:0>(v7480))
  t545 = (0x1a * extract<7:0>(v7480))
  t546 = (0x1b * extract<7:0>(v7480))
  t547 = (0x1c * extract<7:0>(v7480))
  t548 = (0x1d * extract<7:0>(v7480))
  t549 = (0x1e * extract<7:0>(v7480))
  t550 = (0x1f * extract<7:0>(v7480))
  t551 = (0x20 * extract<7:0>(v7480))
  t552 = (0x21 * extract<7:0>(v7480))
  t553 = (0x22 * extract<7:0>(v7480))
  t554 = (0x23 * extract<7:0>(v7480))
  t555 = (0x24 * extract<7:0>(v7480))
  t556 = (0x25 * extract<7:0>(v7480))
  t557 = (0x26 * extract<7:0>(v7480))
  t558 = (0x27 * extract<7:0>(v7480))
  t559 = (0x28 * extract<7:0>(v7480))
  t560 = (0x29 * extract<7:0>(v7480))
  t561 = (0x2a * extract<7:0>(v7480))
  t562 = (0x2b * extract<7:0>(v7480))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a833b3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142c27bde: mov rbp, rsp
    rbp = v2783;

    // 0x142c27be8: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x142c27bf0: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x142c27bf8: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x142c27c1a: imul rcx, r8
    rcx = t1;

    // 0x142c27c2f: setb bl
    rbx = t2;

    // 0x142c27c48: lea r9, [rcx + rax]
    r9 = t3;

    // 0x142c27c63: imul rsi, r8
    rsi = t4;

    // 0x142c27c67: add rsi, rdx
    rsi = t5;

    // 0x142c27c6a: sub rsi, rcx
    rsi = t6;

    // 0x142c27c77: add rdx, rsi
    rdx = t7;

    // 0x142c27c7a: imul rdx, rdi
    rdx = v2915;

    // 0x142c27c7e: add r9, rdx
    r9 = t8;

    // 0x142c27c99: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x142c27ca5: add rdx, rax
    rdx = t9;

    // 0x142c27caf: mov rsi, rax
    rsi = v2986;

    // 0x142c27cb2: mov r8, rax
    r8 = v2986;

    // 0x142c27cb5: sub r8, rcx
    r8 = t10;

    // 0x142c27cb8: sub r8, rdx
    r8 = t11;

    // 0x142c27cbb: mov r14, r8
    r14 = v3000;

    // 0x142c27ccb: mov edx, ebx
    rdx = t12;

    // 0x142c27ccd: or dl, r9b
    rdx = t13;

    // 0x142c27cd0: add rcx, r10
    rcx = t14;

    // 0x142c27cd3: sub rsi, rcx
    rsi = t15;

    // 0x142c27ce0: add r8, rsi
    r8 = t16;

    // 0x142c27ce6: imul r8, rdx
    r8 = v3047;

    // 0x142c27cea: add r8, rcx
    r8 = t17;

    // 0x142c27cf1: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142c27d09: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x142c27d14: mov rsi, rax
    rsi = v3101;

    // 0x142c27d27: imul r8, rdx
    r8 = v3121;

    // 0x142c27d3f: mov rbx, r11
    rbx = v2809;

    // 0x142c27d55: imul rsi, rdx
    rsi = v3181;

    // 0x142c27d97: imul rdx, rdi
    rdx = v3250;

    // 0x142c27dab: imul r11, r9
    r11 = v3289;

    // 0x142c27dc1: mov rax, r13
    rax = v3309;

    // 0x142c27dc8: add rax, qword ptr [r12 + 0x30]
    rax = t18;

    // 0x142c27dd1: imul r14, r9
    r14 = v3008;

    // 0x142c27dd9: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x142c27df2: imul rax, rcx
    rax = t19;

    // 0x142c27df6: add rax, qword ptr [r12 + 0x198]
    rax = t20;

    // 0x142c27e17: mov r15, rcx
    r15 = v3408;

    // 0x142c27e1e: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x142c27e26: mov rsi, r14
    rsi = v3423;

    // 0x142c27e37: mov rax, rsi
    rax = v3427;

    // 0x142c27e3d: mov rcx, rax
    rcx = v3438;

    // 0x142c27e9a: add rax, rcx
    rax = v3443;

    // 0x142c27ead: add r8, r8
    r8 = v3561;

    // 0x142c27eba: add rcx, rax
    rcx = v3576;

    // 0x142c27ebd: mov r11, rcx
    r11 = v3578;

    // 0x142c27ec0: sub rcx, r8
    rcx = v3578;

    // 0x142c27ed0: mov r15, rax
    r15 = v3543;

    // 0x142c27ee4: mov r8, rax
    r8 = v3543;

    // 0x142c27f1e: mov rax, r15
    rax = v3723;

    // 0x142c27f3e: imul rcx, r9
    rcx = v3761;

    // 0x142c27f56: mov r8, r14
    r8 = v3423;

    // 0x142c27f59: xor r8, rax
    r8 = v3802;

    // 0x142c27f60: mov rcx, r8
    rcx = v3813;

    // 0x142c27f67: mov rsi, r8
    rsi = v3813;

    // 0x142c27f7b: mov r10, r14
    r10 = v3423;

    // 0x142c27f7e: xor r14, r11
    r14 = v3842;

    // 0x142c27f85: mov rcx, r14
    rcx = v3853;

    // 0x142c27f8c: mov rdx, r14
    rdx = v3853;

    // 0x142c27fbe: mov r8, r10
    r8 = v3844;

    // 0x142c27fc1: xor r8, rsi
    r8 = v3921;

    // 0x142c27fc8: mov rcx, r8
    rcx = v3932;

    // 0x142c27fcf: mov r11, r8
    r11 = v3932;

    // 0x142c27ffa: mov r11, r10
    r11 = v3844;

    // 0x142c28004: xor r11, rsi
    r11 = v3988;

    // 0x142c2800b: mov rcx, r11
    rcx = v4010;

    // 0x142c28012: mov r14, r11
    r14 = v4010;

    // 0x142c28046: mov r11, r10
    r11 = v3844;

    // 0x142c28049: xor r11, r8
    r11 = v4082;

    // 0x142c28050: mov rcx, r11
    rcx = v4093;

    // 0x142c28057: mov r14, r11
    r14 = v4093;

    // 0x142c28082: mov r10, rcx
    r10 = v4154;

    // 0x142c2808c: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x142c280a5: imul rdx, rcx
    rdx = t21;

    // 0x142c280b3: mov r11, rdx
    r11 = v4189;

    // 0x142c280b6: xor r11, r8
    r11 = t22;

    // 0x142c280b9: imul r11, r8
    r11 = t23;

    // 0x142c280bd: mov rcx, r11
    rcx = v4204;

    // 0x142c280c0: shr rcx, 0x3c
    rcx = t24;

    // 0x142c280c4: mov rsi, r11
    rsi = v4204;

    // 0x142c280c7: shr rsi, 0x20
    rsi = t25;

    // 0x142c280cb: shr rsi, cl
    rsi = t26;

    // 0x142c280d8: mov r15, rdx
    r15 = v4189;

    // 0x142c280db: mov r12, rdx
    r12 = v4189;

    // 0x142c280de: xor r15, r14
    r15 = t27;

    // 0x142c280e1: imul r15, r14
    r15 = t28;

    // 0x142c280e5: mov rcx, r15
    rcx = v4246;

    // 0x142c280e8: shr rcx, 0x3c
    rcx = t29;

    // 0x142c280ec: mov rdx, r15
    rdx = v4246;

    // 0x142c280ef: shr rdx, 0x20
    rdx = t30;

    // 0x142c280f3: shr rdx, cl
    rdx = t31;

    // 0x142c280f6: xor rsi, r11
    rsi = t32;

    // 0x142c280f9: imul rsi, r8
    rsi = t33;

    // 0x142c280fd: xor rdx, r15
    rdx = t34;

    // 0x142c28100: imul rdx, r14
    rdx = t35;

    // 0x142c28104: xor rsi, rdx
    rsi = t36;

    // 0x142c28111: xor r8, rsi
    r8 = t37;

    // 0x142c2811e: mov r11, r12
    r11 = v4237;

    // 0x142c28121: xor r11, rsi
    r11 = t38;

    // 0x142c28124: imul r11, rsi
    r11 = t39;

    // 0x142c28128: mov rcx, r11
    rcx = v4324;

    // 0x142c2812b: shr rcx, 0x3c
    rcx = t40;

    // 0x142c2812f: mov r14, r11
    r14 = v4324;

    // 0x142c28132: shr r14, 0x20
    r14 = t41;

    // 0x142c28136: shr r14, cl
    r14 = t42;

    // 0x142c28139: xor r14, r11
    r14 = t43;

    // 0x142c2813c: imul r14, rsi
    r14 = t44;

    // 0x142c28140: xor r14, rdx
    r14 = t45;

    // 0x142c2814d: xor rcx, r14
    rcx = t46;

    // 0x142c2816b: sub rsi, rax
    rsi = v4404;

    // 0x142c2816e: imul rsi, r10
    rsi = v4406;

    // 0x142c28172: or rcx, r8
    rcx = t47;

    // 0x142c28175: sete r8b
    r8 = t48;

    // 0x142c2818a: mov r14, r12
    r14 = v4237;

    // 0x142c2818d: xor r14, r11
    r14 = t49;

    // 0x142c28190: imul r14, r11
    r14 = t50;

    // 0x142c28194: mov rcx, r14
    rcx = v4449;

    // 0x142c28197: shr rcx, 0x3c
    rcx = t51;

    // 0x142c2819b: mov r15, r14
    r15 = v4449;

    // 0x142c2819e: shr r15, 0x20
    r15 = t52;

    // 0x142c281a2: shr r15, cl
    r15 = t53;

    // 0x142c281a5: xor r15, r14
    r15 = t54;

    // 0x142c281a8: imul r15, r11
    r15 = t55;

    // 0x142c281ac: and dil, r8b
    rdi = t56;

    // 0x142c281af: xor r15, rdx
    r15 = t57;

    // 0x142c281c5: sete r8b
    r8 = t58;

    // 0x142c281c9: movzx ecx, dil
    rcx = t59;

    // 0x142c281cd: and r8d, ecx
    r8 = t60;

    // 0x142c281d0: mov r11, r8
    r11 = v4522;

    // 0x142c281e1: mov r8, r12
    r8 = v4237;

    // 0x142c281e4: xor r8, rdi
    r8 = t61;

    // 0x142c281e7: imul r8, rdi
    r8 = t62;

    // 0x142c281eb: mov rcx, r8
    rcx = v4553;

    // 0x142c281ee: shr rcx, 0x3c
    rcx = t63;

    // 0x142c281f2: mov r10, r8
    r10 = v4553;

    // 0x142c281f5: shr r10, 0x20
    r10 = t64;

    // 0x142c281f9: shr r10, cl
    r10 = t65;

    // 0x142c281fc: xor r10, r8
    r10 = t66;

    // 0x142c281ff: imul r10, rdi
    r10 = t67;

    // 0x142c28203: xor r10, rdx
    r10 = t68;

    // 0x142c2820d: add rsi, rax
    rsi = v4414;

    // 0x142c28210: mov rax, r10
    rax = v4593;

    // 0x142c28213: sub rax, rsi
    rax = t69;

    // 0x142c28220: add rcx, rax
    rcx = t70;

    // 0x142c28223: imul rcx, r11
    rcx = t71;

    // 0x142c28227: mov r8, rcx
    r8 = v4639;

    // 0x142c28234: mov rdx, r13
    rdx = v3309;

    // 0x142c2823e: mov rcx, rdx
    rcx = v4656;

    // 0x142c28245: mov rdi, rdx
    rdi = v4656;

    // 0x142c2824f: add r8, rsi
    r8 = t72;

    // 0x142c28263: mov rsi, r13
    rsi = v3309;

    // 0x142c2826d: mov rcx, rsi
    rcx = v4715;

    // 0x142c28274: mov rax, rsi
    rax = v4715;

    // 0x142c2829f: mov r11, r13
    r11 = v3309;

    // 0x142c282a9: mov rcx, r11
    rcx = v4782;

    // 0x142c282b0: mov rsi, r11
    rsi = v4782;

    // 0x142c282b7: shr rsi, cl
    rsi = v4797;

    // 0x142c282ce: mov r11, r13
    r11 = v3309;

    // 0x142c282df: mov rcx, r11
    rcx = v4851;

    // 0x142c282e6: mov r14, r11
    r14 = v4851;

    // 0x142c2832a: sub r10, r8
    r10 = t73;

    // 0x142c28335: imul r10, rsi
    r10 = v4945;

    // 0x142c28342: mov rdi, rsi
    rdi = v4984;

    // 0x142c28356: mov rcx, r13
    rcx = v4997;

    // 0x142c2835d: mov r11, r13
    r11 = v4997;

    // 0x142c28378: sub r11, r8
    r11 = t74;

    // 0x142c2837b: mov r13, r8
    r13 = v4685;

    // 0x142c28385: sub r11, r10
    r11 = t75;

    // 0x142c28392: add r14, r11
    r14 = t76;

    // 0x142c2839f: mov r12, qword ptr [rbp - 0x18]
    r12 = v2965;

    // 0x142c283a3: mov rsi, r12
    rsi = v5103;

    // 0x142c283a6: xor rsi, rax
    rsi = t77;

    // 0x142c283a9: imul rsi, rax
    rsi = t78;

    // 0x142c283ad: mov rcx, rsi
    rcx = v5114;

    // 0x142c283b0: shr rcx, 0x3c
    rcx = t79;

    // 0x142c283b4: mov rdx, rsi
    rdx = v5114;

    // 0x142c283b7: shr rdx, 0x20
    rdx = t80;

    // 0x142c283bb: shr rdx, cl
    rdx = t81;

    // 0x142c283c8: mov r11, r12
    r11 = v5103;

    // 0x142c283cb: xor r11, r9
    r11 = t82;

    // 0x142c283ce: imul r11, r9
    r11 = t83;

    // 0x142c283d2: mov rcx, r11
    rcx = v5154;

    // 0x142c283d5: shr rcx, 0x3c
    rcx = t84;

    // 0x142c283d9: mov r15, r11
    r15 = v5154;

    // 0x142c283dc: shr r15, 0x20
    r15 = t85;

    // 0x142c283e0: shr r15, cl
    r15 = t86;

    // 0x142c283e3: xor rdx, rsi
    rdx = t87;

    // 0x142c283e6: imul rdx, rax
    rdx = t88;

    // 0x142c283ea: xor r15, r11
    r15 = t89;

    // 0x142c283ed: imul r15, r9
    r15 = t90;

    // 0x142c283f1: xor r15, rdx
    r15 = t91;

    // 0x142c283fe: xor rsi, r15
    rsi = t92;

    // 0x142c2840b: mov r9, r12
    r9 = v5103;

    // 0x142c2840e: xor r9, rax
    r9 = t93;

    // 0x142c28411: imul r9, rax
    r9 = t94;

    // 0x142c28415: mov rcx, r9
    rcx = v5232;

    // 0x142c28418: shr rcx, 0x3c
    rcx = t95;

    // 0x142c2841c: mov r11, r9
    r11 = v5232;

    // 0x142c2841f: shr r11, 0x20
    r11 = t96;

    // 0x142c28423: shr r11, cl
    r11 = t97;

    // 0x142c28426: xor r11, r9
    r11 = t98;

    // 0x142c28429: imul r11, rax
    r11 = t99;

    // 0x142c2842d: xor r11, rdx
    r11 = t100;

    // 0x142c2843a: xor rcx, r11
    rcx = t101;

    // 0x142c28444: mov rax, qword ptr [rbp - 8]
    rax = v3408;

    // 0x142c2844b: lea r8, [r10 + r14]
    r8 = v4966;

    // 0x142c2844f: add r8, r13
    r8 = t102;

    // 0x142c2845c: sub rdi, r8
    rdi = t103;

    // 0x142c2846b: or rcx, rsi
    rcx = t104;

    // 0x142c2846e: sete r13b
    r13 = t105;

    // 0x142c28472: and r13b, al
    r13 = t106;

    // 0x142c2847f: mov r9, r12
    r9 = v5103;

    // 0x142c28482: xor r9, rsi
    r9 = t107;

    // 0x142c28485: imul r9, rsi
    r9 = t108;

    // 0x142c28489: mov rcx, r9
    rcx = v5367;

    // 0x142c2848c: shr rcx, 0x3c
    rcx = t109;

    // 0x142c28490: mov r11, r9
    r11 = v5367;

    // 0x142c28493: shr r11, 0x20
    r11 = t110;

    // 0x142c28497: shr r11, cl
    r11 = t111;

    // 0x142c2849a: xor r11, r9
    r11 = t112;

    // 0x142c2849d: imul r11, rsi
    r11 = t113;

    // 0x142c284a1: xor r11, rdx
    r11 = t114;

    // 0x142c284b1: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x142c284b8: mov r15, qword ptr [rcx]
    r15 = v2710;

    // 0x142c284c2: mov r9, qword ptr [rcx + 8]
    r9 = v2048;

    // 0x142c284c6: mov rax, qword ptr [rcx + 0xe8]
    rax = v2051;

    // 0x142c284d1: mov rax, qword ptr [rcx + 0x120]
    rax = v2057;

    // 0x142c284dc: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x142c284ea: mov rax, qword ptr [rbp - 0x10]
    rax = v2927;

    // 0x142c284ee: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3338;

    // 0x142c28506: mov rax, qword ptr [rbp - 0x38]
    rax = v3061;

    // 0x142c2851c: mov rax, qword ptr [rbp - 0x30]
    rax = v3141;

    // 0x142c2852e: mov rax, qword ptr [rbp - 0x28]
    rax = v3212;

    // 0x142c2853f: sete bl
    rbx = t115;

    // 0x142c28552: xor r12, r13
    r12 = t116;

    // 0x142c28555: imul r12, r13
    r12 = t117;

    // 0x142c28559: mov rcx, r12
    rcx = v5559;

    // 0x142c2855c: shr rcx, 0x3c
    rcx = t118;

    // 0x142c28560: mov rax, r12
    rax = v5559;

    // 0x142c28563: shr rax, 0x20
    rax = t119;

    // 0x142c28567: shr rax, cl
    rax = t120;

    // 0x142c2856a: xor rax, r12
    rax = t121;

    // 0x142c2856d: imul rax, r13
    rax = t122;

    // 0x142c28571: xor rax, rdx
    rax = t123;

    // 0x142c28574: sub rax, qword ptr [rbp - 0x90]
    rax = t124;

    // 0x142c2857b: sub rax, r10
    rax = t125;

    // 0x142c2857e: sub rax, r14
    rax = v5614;

    // 0x142c28581: sub rax, rdi
    rax = v5622;

    // 0x142c2858e: add rcx, rax
    rcx = t126;

    // 0x142c28591: add r8, r15
    r8 = t127;

    // 0x142c28594: add r8, rdi
    r8 = v5648;

    // 0x142c28597: mov r15, rbx
    r15 = v5543;

    // 0x142c285a8: add r8, rax
    r8 = t128;

    // 0x142c285ab: add r8, rcx
    r8 = v5672;

    // 0x142c285b2: mov rax, qword ptr [rbp - 0x70]
    rax = v3162;

    // 0x142c285be: mov rdx, r11
    rdx = v5518;

    // 0x142c285c9: sub r9, rdx
    r9 = v5439;

    // 0x142c285d4: mov rsi, r8
    rsi = v5746;

    // 0x142c285d7: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4522;

    // 0x142c285db: or rsi, rcx
    rsi = v5755;

    // 0x142c285de: mov rdi, rsi
    rdi = v5757;

    // 0x142c285e1: imul rdi, r9
    rdi = t129;

    // 0x142c285e5: mov r10, qword ptr [rbp - 0x80]
    r10 = v5454;

    // 0x142c285e9: sub r10, rdx
    r10 = v5770;

    // 0x142c285ec: add rdx, rdi
    rdx = v5766;

    // 0x142c285ef: sub r10, rdi
    r10 = t130;

    // 0x142c285f2: sub r9, rdi
    r9 = t131;

    // 0x142c285f5: mov r12, qword ptr [rbp - 0x50]
    r12 = v5026;

    // 0x142c285f9: mov rbx, r12
    rbx = v5804;

    // 0x142c285fc: mov r14, qword ptr [rbp - 0x60]
    r14 = v4953;

    // 0x142c28600: or rbx, r14
    rbx = v5808;

    // 0x142c28603: imul r10, rbx
    r10 = v5788;

    // 0x142c28607: add rdx, r10
    rdx = t132;

    // 0x142c2860a: sub r9, r10
    r9 = t133;

    // 0x142c2860d: mov rax, r15
    rax = v5664;

    // 0x142c28610: mov r13, r15
    r13 = v5664;

    // 0x142c28617: mov r10, qword ptr [rbp - 0x58]
    r10 = v5323;

    // 0x142c2861b: or rax, r10
    rax = v5852;

    // 0x142c28622: mov r15, rax
    r15 = v5854;

    // 0x142c28625: add r9, rdx
    r9 = v5821;

    // 0x142c28636: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3309;

    // 0x142c28652: mov r9, r10
    r9 = v5852;

    // 0x142c28655: or r9, r14
    r9 = v5808;

    // 0x142c2865c: mov rdx, r8
    rdx = v5746;

    // 0x142c2865f: or rdx, r9
    rdx = v5909;

    // 0x142c28662: or rdx, r12
    rdx = v5929;

    // 0x142c28665: or rdx, r13
    rdx = v5936;

    // 0x142c28668: or rdx, rcx
    rdx = t134;

    // 0x142c2866b: mov r12, rcx
    r12 = v5755;

    // 0x142c2866e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3319;

    // 0x142c28672: imul rcx, rdx
    rcx = t135;

    // 0x142c28676: add rcx, rdi
    rcx = t136;

    // 0x142c2867d: imul rax, rdx
    rax = t137;

    // 0x142c28681: add rax, rdi
    rax = t138;

    // 0x142c28692: imul rdi, rdx
    rdi = t139;

    // 0x142c286a0: add rax, rdi
    rax = t140;

    // 0x142c286a3: imul rax, qword ptr [rbp - 0x48]
    rax = t141;

    // 0x142c286ac: mov rdi, r11
    rdi = v5518;

    // 0x142c286cd: and rcx, r9
    rcx = v6060;

    // 0x142c286ea: or rax, r11
    rax = v6094;

    // 0x142c286ed: mov rcx, qword ptr [rbp - 8]
    rcx = v5441;

    // 0x142c286f1: sub rcx, rax
    rcx = v6139;

    // 0x142c286f4: imul rcx, rdx
    rcx = t142;

    // 0x142c286f8: add rcx, rax
    rcx = v6149;

    // 0x142c2870d: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3844;

    // 0x142c28714: mov rcx, r10
    rcx = v6181;

    // 0x142c28727: imul rsi, rcx
    rsi = t143;

    // 0x142c2872b: add rax, rsi
    rax = t144;

    // 0x142c2872e: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3723;

    // 0x142c28735: sub r9, rax
    r9 = t145;

    // 0x142c28738: add r9, rdi
    r9 = t146;

    // 0x142c2873b: imul r9, rbx
    r9 = v6225;

    // 0x142c2873f: sub rcx, rsi
    rcx = t147;

    // 0x142c28742: sub rcx, r9
    rcx = t148;

    // 0x142c28745: add r9, rax
    r9 = t149;

    // 0x142c28752: add r14, r9
    r14 = t150;

    // 0x142c2875d: add r14, rcx
    r14 = v6263;

    // 0x142c2876a: imul rsi, qword ptr [rbp - 0xc0]
    rsi = t151;

    // 0x142c28772: imul rsi, rdx
    rsi = t152;

    // 0x142c28776: add rsi, qword ptr [rbp - 0xb8]
    rsi = t153;

    // 0x142c2878b: mov rax, qword ptr [rbp - 0x108]
    rax = v3353;

    // 0x142c28792: imul rdi, rax
    rdi = t154;

    // 0x142c28796: or r8, qword ptr [rbp - 0x60]
    r8 = v4953;

    // 0x142c2879a: or r8, qword ptr [rbp - 0x50]
    r8 = v6322;

    // 0x142c2879e: or r8, r12
    r8 = t155;

    // 0x142c287a1: imul r8, rax
    r8 = t156;

    // 0x142c287b2: imul rax, r8
    rax = t157;

    // 0x142c287b6: add rax, rdi
    rax = t158;

    // 0x142c287b9: imul r8, rcx
    r8 = t159;

    // 0x142c287bd: add r8, qword ptr [rbp - 0x110]
    r8 = t160;

    // 0x142c287c8: add r8, rax
    r8 = v6360;

    // 0x142c287cb: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5484;

    // 0x142c287de: mov rax, r10
    rax = v6181;

    // 0x142c28803: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3492;

    // 0x142c2880a: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3519;

    // 0x142c28811: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3783;

    // 0x142c2882f: mov r13, rax
    r13 = v6512;

    // 0x142c28832: xor r13, r10
    r13 = v6519;

    // 0x142c28839: mov rcx, r13
    rcx = v6530;

    // 0x142c28840: mov rdi, r13
    rdi = v6530;

    // 0x142c28854: mov r11, rax
    r11 = v6512;

    // 0x142c28857: xor r11, r9
    r11 = v6559;

    // 0x142c2885e: mov rcx, r11
    rcx = v6570;

    // 0x142c28865: mov r12, r11
    r12 = v6570;

    // 0x142c28897: mov r11, rax
    r11 = v6512;

    // 0x142c2889a: xor r11, r10
    r11 = v6637;

    // 0x142c288a1: mov rcx, r11
    rcx = v6648;

    // 0x142c288a8: mov r12, r11
    r12 = v6648;

    // 0x142c288c9: or r10, r9
    r10 = v6630;

    // 0x142c288d6: xor rax, r9
    rax = v6711;

    // 0x142c288dd: mov rcx, rax
    rcx = v6720;

    // 0x142c288e4: mov r11, rax
    r11 = v6720;

    // 0x142c28907: or rcx, r10
    rcx = v6704;

    // 0x142c2890a: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x142c28911: mov rax, qword ptr [rbp - 0x10]
    rax = v5680;

    // 0x142c28919: mov rax, qword ptr [rbp - 0x40]
    rax = v5867;

    // 0x142c28922: mov rax, qword ptr [rbp - 0x68]
    rax = v5965;

    // 0x142c2892b: mov rax, qword ptr [rbp - 0x18]
    rax = v5988;

    // 0x142c28934: mov rax, qword ptr [rbp - 0x48]
    rax = v6023;

    // 0x142c28940: mov rax, qword ptr [rbp - 8]
    rax = v6153;

    // 0x142c28960: mov r14, qword ptr [rbp - 0x80]
    r14 = v5454;

    // 0x142c28964: mov rax, r14
    rax = v6894;

    // 0x142c28967: and rax, 0xffffffffffffff00
    rax = t161;

    // 0x142c2896d: or rdi, rax
    rdi = t162;

    // 0x142c2897e: imul r9, rdi
    r9 = t163;

    // 0x142c28982: mov rcx, rdi
    rcx = v6905;

    // 0x142c28985: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4154;

    // 0x142c289a2: add rsi, r9
    rsi = v6916;

    // 0x142c289a5: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5501;

    // 0x142c289a9: mov r9, rbx
    r9 = v6944;

    // 0x142c289b9: add r15, rbx
    r15 = v6944;

    // 0x142c289d1: imul rdi, r10
    rdi = t164;

    // 0x142c289d9: add rcx, rdi
    rcx = v7006;

    // 0x142c289e0: add rbx, r15
    rbx = v6965;

    // 0x142c289e3: mov rax, qword ptr [rbp - 0x58]
    rax = v5909;

    // 0x142c289e7: mov r9, qword ptr [rbp - 0x50]
    r9 = v5026;

    // 0x142c289eb: or rax, r9
    rax = v7037;

    // 0x142c289ee: or rax, qword ptr [rbp - 0x30]
    rax = v7041;

    // 0x142c289f2: add rbx, rcx
    rbx = v7014;

    // 0x142c289f5: add rcx, r14
    rcx = t165;

    // 0x142c289f8: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4386;

    // 0x142c289ff: imul rbx, rdi
    rbx = v7055;

    // 0x142c28a03: add rsi, rbx
    rsi = t166;

    // 0x142c28a06: sub rcx, rbx
    rcx = t167;

    // 0x142c28a09: mov r8, qword ptr [rbp - 0x78]
    r8 = v4522;

    // 0x142c28a0d: or rax, r8
    rax = t168;

    // 0x142c28a10: imul rcx, rax
    rcx = t169;

    // 0x142c28a14: add rcx, rsi
    rcx = t170;

    // 0x142c28a1f: mov rax, qword ptr [rbp - 0xb0]
    rax = v5467;

    // 0x142c28a26: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5524;

    // 0x142c28a2a: sub rax, rcx
    rax = v7125;

    // 0x142c28a2d: imul rax, rdx
    rax = t171;

    // 0x142c28a31: add rax, rcx
    rax = v7137;

    // 0x142c28a46: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5426;

    // 0x142c28a50: imul rax, r8
    rax = t172;

    // 0x142c28a61: add rcx, rax
    rcx = t173;

    // 0x142c28a79: add rax, qword ptr [rbp - 0xd8]
    rax = t174;

    // 0x142c28aae: add rcx, rdx
    rcx = v7246;

    // 0x142c28ab1: imul rcx, rdi
    rcx = v7248;

    // 0x142c28acc: imul rsi, r8
    rsi = t175;

    // 0x142c28ad0: sub rdx, rsi
    rdx = t176;

    // 0x142c28add: add rdi, rdx
    rdi = t177;

    // 0x142c28ae0: imul rdi, qword ptr [rbp - 0x60]
    rdi = v7300;

    // 0x142c28ae5: sub rdx, rdi
    rdx = t178;

    // 0x142c28af2: add r8, rdx
    r8 = t179;

    // 0x142c28af9: sub rdx, r8
    rdx = v7312;

    // 0x142c28b06: add r9, rdx
    r9 = t180;

    // 0x142c28b0e: add rax, qword ptr [rbp - 0x118]
    rax = v3099;

    // 0x142c28b18: add rax, rsi
    rax = t181;

    // 0x142c28b1b: add rax, rdi
    rax = t182;

    // 0x142c28b1e: add rax, r8
    rax = v7380;

    // 0x142c28b21: add rax, r9
    rax = v7388;

    // 0x142c28b2e: add rcx, rax
    rcx = t183;

    // 0x142c28b31: add rcx, qword ptr [rbp - 0x10]
    rcx = t184;

    // 0x142c28b3c: pop rbp
    rbp = v2057;

    // 0x1403bd920: mov rsp, r12
    rsp = v6790;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6805;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6818;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6831;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6844;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6857;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6286;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6304;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6384;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7106;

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
    rdx = v7141;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bd930: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t185;
    *(uint8_t*)0x7fff001fee4e = t186;
    *(uint8_t*)0x7fff001fee4d = t187;
    *(uint8_t*)0x7fff001fee4c = t188;
    *(uint8_t*)0x7fff001fee4b = t189;
    *(uint8_t*)0x7fff001fee4a = t190;
    *(uint8_t*)0x7fff001fee49 = t191;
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
    *(uint8_t*)0x7fff001fee77 = t192;
    *(uint8_t*)0x7fff001fee76 = t193;
    *(uint8_t*)0x7fff001fee75 = t194;
    *(uint8_t*)0x7fff001fee74 = t195;
    *(uint8_t*)0x7fff001fee73 = t196;
    *(uint8_t*)0x7fff001fee72 = t197;
    *(uint8_t*)0x7fff001fee71 = t198;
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
    *(uint8_t*)0x7fff001fee97 = t199;
    *(uint8_t*)0x7fff001fee96 = t200;
    *(uint8_t*)0x7fff001fee95 = t201;
    *(uint8_t*)0x7fff001fee94 = t202;
    *(uint8_t*)0x7fff001fee93 = t203;
    *(uint8_t*)0x7fff001fee92 = t204;
    *(uint8_t*)0x7fff001fee91 = t205;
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
    *(uint8_t*)0x7fff001feecf = t206;
    *(uint8_t*)0x7fff001feece = t207;
    *(uint8_t*)0x7fff001feecd = t208;
    *(uint8_t*)0x7fff001feecc = t209;
    *(uint8_t*)0x7fff001feecb = t210;
    *(uint8_t*)0x7fff001feeca = t211;
    *(uint8_t*)0x7fff001feec9 = t212;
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
    *(uint8_t*)0x7fff001fee27 = t213;
    *(uint8_t*)0x7fff001fee26 = t214;
    *(uint8_t*)0x7fff001fee25 = t215;
    *(uint8_t*)0x7fff001fee24 = t216;
    *(uint8_t*)0x7fff001fee23 = t217;
    *(uint8_t*)0x7fff001fee22 = t218;
    *(uint8_t*)0x7fff001fee21 = t219;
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
    *(uint8_t*)0x7fff001fef2f = t220;
    *(uint8_t*)0x7fff001fef2e = t221;
    *(uint8_t*)0x7fff001fef2d = t222;
    *(uint8_t*)0x7fff001fef2c = t223;
    *(uint8_t*)0x7fff001fef2b = t224;
    *(uint8_t*)0x7fff001fef2a = t225;
    *(uint8_t*)0x7fff001fef29 = t226;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t227;
    *(uint8_t*)0x7fff001fef3e = t228;
    *(uint8_t*)0x7fff001fef3d = t229;
    *(uint8_t*)0x7fff001fef3c = t230;
    *(uint8_t*)0x7fff001fef3b = t231;
    *(uint8_t*)0x7fff001fef3a = t232;
    *(uint8_t*)0x7fff001fef39 = t233;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t234;
    *(uint8_t*)0x7fff001fef46 = t235;
    *(uint8_t*)0x7fff001fef45 = t236;
    *(uint8_t*)0x7fff001fef44 = t237;
    *(uint8_t*)0x7fff001fef43 = t238;
    *(uint8_t*)0x7fff001fef42 = t239;
    *(uint8_t*)0x7fff001fef41 = t240;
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
    *(uint8_t*)0x7fff001fef67 = t241;
    *(uint8_t*)0x7fff001fef66 = t242;
    *(uint8_t*)0x7fff001fef65 = t243;
    *(uint8_t*)0x7fff001fef64 = t244;
    *(uint8_t*)0x7fff001fef63 = t245;
    *(uint8_t*)0x7fff001fef62 = t246;
    *(uint8_t*)0x7fff001fef61 = t247;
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
    *(uint8_t*)0x7fff001fef97 = t248;
    *(uint8_t*)0x7fff001fef96 = t249;
    *(uint8_t*)0x7fff001fef95 = t250;
    *(uint8_t*)0x7fff001fef94 = t251;
    *(uint8_t*)0x7fff001fef93 = t252;
    *(uint8_t*)0x7fff001fef92 = t253;
    *(uint8_t*)0x7fff001fef91 = t254;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t255;
    *(uint8_t*)0x7fff001fef9e = t256;
    *(uint8_t*)0x7fff001fef9d = t257;
    *(uint8_t*)0x7fff001fef9c = t258;
    *(uint8_t*)0x7fff001fef9b = t259;
    *(uint8_t*)0x7fff001fef9a = t260;
    *(uint8_t*)0x7fff001fef99 = t261;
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
    *(uint8_t*)0x7fff001fefb7 = t262;
    *(uint8_t*)0x7fff001fefb6 = t263;
    *(uint8_t*)0x7fff001fefb5 = t264;
    *(uint8_t*)0x7fff001fefb4 = t265;
    *(uint8_t*)0x7fff001fefb3 = t266;
    *(uint8_t*)0x7fff001fefb2 = t267;
    *(uint8_t*)0x7fff001fefb1 = t268;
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

    // 0x1403e1085: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a833c4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a833d2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141a833e7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142c27bdd: push rbp
    *(uint8_t*)0x7fff001fee37 = t241;
    *(uint8_t*)0x7fff001fee36 = t242;
    *(uint8_t*)0x7fff001fee35 = t243;
    *(uint8_t*)0x7fff001fee34 = t244;
    *(uint8_t*)0x7fff001fee33 = t245;
    *(uint8_t*)0x7fff001fee32 = t246;
    *(uint8_t*)0x7fff001fee31 = t247;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142c27c1e: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t269;
    *(uint8_t*)0x7fff001fedee = t270;
    *(uint8_t*)0x7fff001feded = t271;
    *(uint8_t*)0x7fff001fedec = t272;
    *(uint8_t*)0x7fff001fedeb = t273;
    *(uint8_t*)0x7fff001fedea = t274;
    *(uint8_t*)0x7fff001fede9 = t275;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x142c27c2c: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xa52b18483de25f83;

    // 0x142c27c41: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xa52b18483de25f84;

    // 0x142c27c81: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t276;
    *(uint8_t*)0x7fff001fee26 = t277;
    *(uint8_t*)0x7fff001fee25 = t278;
    *(uint8_t*)0x7fff001fee24 = t279;
    *(uint8_t*)0x7fff001fee23 = t280;
    *(uint8_t*)0x7fff001fee22 = t281;
    *(uint8_t*)0x7fff001fee21 = t282;
    *(uint64_t*)0x7fff001fee20 = v2927;

    // 0x142c27c92: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x4d76d446fa113a96;

    // 0x142c27ca1: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t283;
    *(uint8_t*)0x7fff001fee1e = t284;
    *(uint8_t*)0x7fff001fee1d = t285;
    *(uint8_t*)0x7fff001fee1c = t286;
    *(uint8_t*)0x7fff001fee1b = t287;
    *(uint8_t*)0x7fff001fee1a = t288;
    *(uint8_t*)0x7fff001fee19 = t289;
    *(uint64_t*)0x7fff001fee18 = v2965;

    // 0x142c27ccb: mov edx, ebx
    *(bytes<0>*)<sym> = t290;

    // 0x142c27ced: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t291;
    *(uint8_t*)0x7fff001fedfe = t292;
    *(uint8_t*)0x7fff001fedfd = t293;
    *(uint8_t*)0x7fff001fedfc = t294;
    *(uint8_t*)0x7fff001fedfb = t295;
    *(uint8_t*)0x7fff001fedfa = t296;
    *(uint8_t*)0x7fff001fedf9 = t297;
    *(uint64_t*)0x7fff001fedf8 = v3061;

    // 0x142c27d31: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3141;

    // 0x142c27d5c: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v3099;

    // 0x142c27d66: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3212;

    // 0x142c27dcd: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t298;
    *(uint8_t*)0x7fff001fedce = t299;
    *(uint8_t*)0x7fff001fedcd = t300;
    *(uint8_t*)0x7fff001fedcc = t301;
    *(uint8_t*)0x7fff001fedcb = t302;
    *(uint8_t*)0x7fff001fedca = t303;
    *(uint8_t*)0x7fff001fedc9 = t304;
    *(uint64_t*)0x7fff001fedc8 = v3319;

    // 0x142c27dd5: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t305;
    *(uint8_t*)0x7fff001fee16 = t306;
    *(uint8_t*)0x7fff001fee15 = t307;
    *(uint8_t*)0x7fff001fee14 = t308;
    *(uint8_t*)0x7fff001fee13 = t309;
    *(uint8_t*)0x7fff001fee12 = t310;
    *(uint8_t*)0x7fff001fee11 = t311;
    *(uint64_t*)0x7fff001fee10 = v3338;

    // 0x142c27de1: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t312;
    *(uint8_t*)0x7fff001fed2e = t313;
    *(uint8_t*)0x7fff001fed2d = t314;
    *(uint8_t*)0x7fff001fed2c = t315;
    *(uint8_t*)0x7fff001fed2b = t316;
    *(uint8_t*)0x7fff001fed2a = t317;
    *(uint8_t*)0x7fff001fed29 = t318;
    *(uint64_t*)0x7fff001fed28 = v3353;

    // 0x142c27dfe: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t319;
    *(uint8_t*)0x7fff001fed26 = t320;
    *(uint8_t*)0x7fff001fed25 = t321;
    *(uint8_t*)0x7fff001fed24 = t322;
    *(uint8_t*)0x7fff001fed23 = t323;
    *(uint8_t*)0x7fff001fed22 = t324;
    *(uint8_t*)0x7fff001fed21 = t325;
    *(uint64_t*)0x7fff001fed20 = v3372;

    // 0x142c27e11: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfaf3fd83c04a4874;

    // 0x142c27e1a: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3408;

    // 0x142c27e78: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v3492;

    // 0x142c27e86: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3519;

    // 0x142c27ec9: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x142c27ef6: cmp r11, r8
    *(bytes<0>*)<sym> = v3648;

    // 0x142c27f00: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c27f14: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x7;
    *(uint8_t*)0x7fff001fed56 = 0x4e;
    *(uint8_t*)0x7fff001fed55 = 0xd7;
    *(uint8_t*)0x7fff001fed54 = 0x7e;
    *(uint8_t*)0x7fff001fed53 = 0xd1;
    *(uint8_t*)0x7fff001fed52 = 0x9d;
    *(uint8_t*)0x7fff001fed51 = 0x35;
    *(uint64_t*)0x7fff001fed50 = v3723;

    // 0x142c27f45: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x7;
    *(uint8_t*)0x7fff001fed46 = 0x4e;
    *(uint8_t*)0x7fff001fed45 = 0xd7;
    *(uint8_t*)0x7fff001fed44 = 0x7e;
    *(uint8_t*)0x7fff001fed43 = 0xd1;
    *(uint8_t*)0x7fff001fed42 = 0x9d;
    *(uint8_t*)0x7fff001fed41 = 0x35;
    *(uint64_t*)0x7fff001fed40 = v3783;

    // 0x142c27ffd: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3844;

    // 0x142c28075: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfad6692de94ef13a;

    // 0x142c28085: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4154;

    // 0x142c28094: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t326;
    *(uint8_t*)0x7fff001fed76 = t327;
    *(uint8_t*)0x7fff001fed75 = t328;
    *(uint8_t*)0x7fff001fed74 = t329;
    *(uint8_t*)0x7fff001fed73 = t330;
    *(uint8_t*)0x7fff001fed72 = t331;
    *(uint8_t*)0x7fff001fed71 = t332;
    *(uint64_t*)0x7fff001fed70 = v4174;

    // 0x142c2815a: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4386;

    // 0x142c28183: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t333;
    *(uint8_t*)0x7fff001fed7e = t334;
    *(uint8_t*)0x7fff001fed7d = t335;
    *(uint8_t*)0x7fff001fed7c = t336;
    *(uint8_t*)0x7fff001fed7b = t337;
    *(uint8_t*)0x7fff001fed7a = t338;
    *(uint8_t*)0x7fff001fed79 = t339;
    *(uint64_t*)0x7fff001fed78 = v4237;

    // 0x142c281bc: cmp r15, rcx
    *(bytes<0>*)<sym> = t340;

    // 0x142c281c9: movzx ecx, dil
    *(bytes<0>*)<sym> = t341;
    *(bytes<0>*)<sym> = t342;

    // 0x142c281cd: and r8d, ecx
    *(bytes<0>*)<sym> = t343;

    // 0x142c281d3: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t344;
    *(uint8_t*)0x7fff001fedbe = t345;
    *(uint8_t*)0x7fff001fedbd = t346;
    *(uint8_t*)0x7fff001fedbc = t347;
    *(uint8_t*)0x7fff001fedbb = t348;
    *(uint8_t*)0x7fff001fedba = t349;
    *(uint8_t*)0x7fff001fedb9 = t350;
    *(uint64_t*)0x7fff001fedb8 = v4522;

    // 0x142c28206: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t351;
    *(uint8_t*)0x7fff001fed5e = t352;
    *(uint8_t*)0x7fff001fed5d = t353;
    *(uint8_t*)0x7fff001fed5c = t354;
    *(uint8_t*)0x7fff001fed5b = t355;
    *(uint8_t*)0x7fff001fed5a = t356;
    *(uint8_t*)0x7fff001fed59 = t357;
    *(uint64_t*)0x7fff001fed58 = v4593;

    // 0x142c282d1: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v3309;

    // 0x142c28317: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0xd4;
    *(uint8_t*)0x7fff001fedc6 = 0x66;
    *(uint8_t*)0x7fff001fedc5 = 0xcb;
    *(uint8_t*)0x7fff001fedc4 = 0xb9;
    *(uint8_t*)0x7fff001fedc3 = 0xad;
    *(uint8_t*)0x7fff001fedc2 = 0x54;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v3162;

    // 0x142c28331: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4953;

    // 0x142c2836a: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5026;

    // 0x142c2837e: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t358;
    *(uint8_t*)0x7fff001feda6 = t359;
    *(uint8_t*)0x7fff001feda5 = t360;
    *(uint8_t*)0x7fff001feda4 = t361;
    *(uint8_t*)0x7fff001feda3 = t362;
    *(uint8_t*)0x7fff001feda2 = t363;
    *(uint8_t*)0x7fff001feda1 = t364;
    *(uint64_t*)0x7fff001feda0 = v4685;

    // 0x142c28463: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v5323;

    // 0x142c284ae: cmp r11, rcx
    *(bytes<0>*)<sym> = t365;

    // 0x142c284bb: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x94;
    *(uint8_t*)0x7fff001fed8e = 0x6e;
    *(uint8_t*)0x7fff001fed8d = 0xae;
    *(uint8_t*)0x7fff001fed8c = 0x1a;
    *(uint8_t*)0x7fff001fed8b = 0xe0;
    *(uint8_t*)0x7fff001fed8a = 0x94;
    *(uint8_t*)0x7fff001fed89 = 0x1f;
    *(uint64_t*)0x7fff001fed88 = v5426;

    // 0x142c284cd: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t366;
    *(uint8_t*)0x7fff001fee2e = t367;
    *(uint8_t*)0x7fff001fee2d = t368;
    *(uint8_t*)0x7fff001fee2c = t369;
    *(uint8_t*)0x7fff001fee2b = t370;
    *(uint8_t*)0x7fff001fee2a = t371;
    *(uint8_t*)0x7fff001fee29 = t372;
    *(uint64_t*)0x7fff001fee28 = v5441;

    // 0x142c284d8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t373;
    *(uint8_t*)0x7fff001fedb6 = t374;
    *(uint8_t*)0x7fff001fedb5 = t375;
    *(uint8_t*)0x7fff001fedb4 = t376;
    *(uint8_t*)0x7fff001fedb3 = t377;
    *(uint8_t*)0x7fff001fedb2 = t378;
    *(uint8_t*)0x7fff001fedb1 = t379;
    *(uint64_t*)0x7fff001fedb0 = v5454;

    // 0x142c284e3: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t380;
    *(uint8_t*)0x7fff001fed86 = t381;
    *(uint8_t*)0x7fff001fed85 = t382;
    *(uint8_t*)0x7fff001fed84 = t383;
    *(uint8_t*)0x7fff001fed83 = t384;
    *(uint8_t*)0x7fff001fed82 = t385;
    *(uint8_t*)0x7fff001fed81 = t386;
    *(uint64_t*)0x7fff001fed80 = v5467;

    // 0x142c284f5: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5484;

    // 0x142c2850e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5501;

    // 0x142c28536: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5524;

    // 0x142c285ae: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t387;
    *(uint8_t*)0x7fff001fee26 = t388;
    *(uint8_t*)0x7fff001fee25 = t389;
    *(uint8_t*)0x7fff001fee24 = t390;
    *(uint8_t*)0x7fff001fee23 = t391;
    *(uint8_t*)0x7fff001fee22 = t392;
    *(uint8_t*)0x7fff001fee21 = t393;
    *(uint64_t*)0x7fff001fee20 = v5680;

    // 0x142c28613: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5664;

    // 0x142c28628: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t394;
    *(uint8_t*)0x7fff001fedf6 = t395;
    *(uint8_t*)0x7fff001fedf5 = t396;
    *(uint8_t*)0x7fff001fedf4 = t397;
    *(uint8_t*)0x7fff001fedf3 = t398;
    *(uint8_t*)0x7fff001fedf2 = t399;
    *(uint8_t*)0x7fff001fedf1 = t400;
    *(uint64_t*)0x7fff001fedf0 = v5867;

    // 0x142c28658: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5909;

    // 0x142c28679: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t401;
    *(uint8_t*)0x7fff001fedce = t402;
    *(uint8_t*)0x7fff001fedcd = t403;
    *(uint8_t*)0x7fff001fedcc = t404;
    *(uint8_t*)0x7fff001fedcb = t405;
    *(uint8_t*)0x7fff001fedca = t406;
    *(uint8_t*)0x7fff001fedc9 = t407;
    *(uint64_t*)0x7fff001fedc8 = v5965;

    // 0x142c28684: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t408;
    *(uint8_t*)0x7fff001fee1e = t409;
    *(uint8_t*)0x7fff001fee1d = t410;
    *(uint8_t*)0x7fff001fee1c = t411;
    *(uint8_t*)0x7fff001fee1b = t412;
    *(uint8_t*)0x7fff001fee1a = t413;
    *(uint8_t*)0x7fff001fee19 = t414;
    *(uint64_t*)0x7fff001fee18 = v5988;

    // 0x142c286a8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t415;
    *(uint8_t*)0x7fff001fedee = t416;
    *(uint8_t*)0x7fff001feded = t417;
    *(uint8_t*)0x7fff001fedec = t418;
    *(uint8_t*)0x7fff001fedeb = t419;
    *(uint8_t*)0x7fff001fedea = t420;
    *(uint8_t*)0x7fff001fede9 = t421;
    *(uint64_t*)0x7fff001fede8 = v6023;

    // 0x142c286d2: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c286dd: cmp rcx, r11
    *(bytes<0>*)<sym> = v6062;

    // 0x142c286fb: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t422;
    *(uint8_t*)0x7fff001fee2e = t423;
    *(uint8_t*)0x7fff001fee2d = t424;
    *(uint8_t*)0x7fff001fee2c = t425;
    *(uint8_t*)0x7fff001fee2b = t426;
    *(uint8_t*)0x7fff001fee2a = t427;
    *(uint8_t*)0x7fff001fee29 = t428;
    *(uint64_t*)0x7fff001fee28 = v6153;

    // 0x142c28755: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5865;

    // 0x142c287f1: cmp ecx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x142c287fc: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c28818: mov qword ptr [rdi + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0x7;
    *(uint8_t*)0x7fff001ff00e = 0x4e;
    *(uint8_t*)0x7fff001ff00d = 0xd7;
    *(uint8_t*)0x7fff001ff00c = 0x7e;
    *(uint8_t*)0x7fff001ff00b = 0xd1;
    *(uint8_t*)0x7fff001ff00a = 0x9d;
    *(uint8_t*)0x7fff001ff009 = 0x35;
    *(uint64_t*)0x7fff001ff008 = v6484;

    // 0x142c28915: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t429;
    *(uint8_t*)0x7fff001fee46 = t430;
    *(uint8_t*)0x7fff001fee45 = t431;
    *(uint8_t*)0x7fff001fee44 = t432;
    *(uint8_t*)0x7fff001fee43 = t433;
    *(uint8_t*)0x7fff001fee42 = t434;
    *(uint8_t*)0x7fff001fee41 = t435;
    *(uint64_t*)0x7fff001fee40 = v6792;

    // 0x142c2891d: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t436;
    *(uint8_t*)0x7fff001fee4e = t437;
    *(uint8_t*)0x7fff001fee4d = t438;
    *(uint8_t*)0x7fff001fee4c = t439;
    *(uint8_t*)0x7fff001fee4b = t440;
    *(uint8_t*)0x7fff001fee4a = t441;
    *(uint8_t*)0x7fff001fee49 = t442;
    *(uint64_t*)0x7fff001fee48 = v6805;

    // 0x142c28926: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t443;
    *(uint8_t*)0x7fff001fee76 = t444;
    *(uint8_t*)0x7fff001fee75 = t445;
    *(uint8_t*)0x7fff001fee74 = t446;
    *(uint8_t*)0x7fff001fee73 = t447;
    *(uint8_t*)0x7fff001fee72 = t448;
    *(uint8_t*)0x7fff001fee71 = t449;
    *(uint64_t*)0x7fff001fee70 = v6818;

    // 0x142c2892f: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t450;
    *(uint8_t*)0x7fff001fee8e = t451;
    *(uint8_t*)0x7fff001fee8d = t452;
    *(uint8_t*)0x7fff001fee8c = t453;
    *(uint8_t*)0x7fff001fee8b = t454;
    *(uint8_t*)0x7fff001fee8a = t455;
    *(uint8_t*)0x7fff001fee89 = t456;
    *(uint64_t*)0x7fff001fee88 = v6831;

    // 0x142c28938: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t457;
    *(uint8_t*)0x7fff001feece = t458;
    *(uint8_t*)0x7fff001feecd = t459;
    *(uint8_t*)0x7fff001feecc = t460;
    *(uint8_t*)0x7fff001feecb = t461;
    *(uint8_t*)0x7fff001feeca = t462;
    *(uint8_t*)0x7fff001feec9 = t463;
    *(uint64_t*)0x7fff001feec8 = v6844;

    // 0x142c28944: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t464;
    *(uint8_t*)0x7fff001fef2e = t465;
    *(uint8_t*)0x7fff001fef2d = t466;
    *(uint8_t*)0x7fff001fef2c = t467;
    *(uint8_t*)0x7fff001fef2b = t468;
    *(uint8_t*)0x7fff001fef2a = t469;
    *(uint8_t*)0x7fff001fef29 = t470;
    *(uint64_t*)0x7fff001fef28 = v6857;

    // 0x142c2894c: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t471;
    *(uint8_t*)0x7fff001fef36 = t472;
    *(uint8_t*)0x7fff001fef35 = t473;
    *(uint8_t*)0x7fff001fef34 = t474;
    *(uint8_t*)0x7fff001fef33 = t475;
    *(uint8_t*)0x7fff001fef32 = t476;
    *(uint8_t*)0x7fff001fef31 = t477;
    *(uint64_t*)0x7fff001fef30 = v6286;

    // 0x142c28954: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t478;
    *(uint8_t*)0x7fff001fef3e = t479;
    *(uint8_t*)0x7fff001fef3d = t480;
    *(uint8_t*)0x7fff001fef3c = t481;
    *(uint8_t*)0x7fff001fef3b = t482;
    *(uint8_t*)0x7fff001fef3a = t483;
    *(uint8_t*)0x7fff001fef39 = t484;
    *(uint64_t*)0x7fff001fef38 = v6304;

    // 0x142c289c3: cmp r15, r9
    *(bytes<0>*)<sym> = v6965;

    // 0x142c289c9: mov qword ptr [r12 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t485;
    *(uint8_t*)0x7fff001fef46 = t486;
    *(uint8_t*)0x7fff001fef45 = t487;
    *(uint8_t*)0x7fff001fef44 = t488;
    *(uint8_t*)0x7fff001fef43 = t489;
    *(uint8_t*)0x7fff001fef42 = t490;
    *(uint8_t*)0x7fff001fef41 = t491;
    *(uint64_t*)0x7fff001fef40 = v6384;

    // 0x142c28a17: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t492;
    *(uint8_t*)0x7fff001fef66 = t493;
    *(uint8_t*)0x7fff001fef65 = t494;
    *(uint8_t*)0x7fff001fef64 = t495;
    *(uint8_t*)0x7fff001fef63 = t496;
    *(uint8_t*)0x7fff001fef62 = t497;
    *(uint8_t*)0x7fff001fef61 = t498;
    *(uint64_t*)0x7fff001fef60 = v7106;

    // 0x142c28a34: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t499;
    *(uint8_t*)0x7fff001fefb6 = t500;
    *(uint8_t*)0x7fff001fefb5 = t501;
    *(uint8_t*)0x7fff001fefb4 = t502;
    *(uint8_t*)0x7fff001fefb3 = t503;
    *(uint8_t*)0x7fff001fefb2 = t504;
    *(uint8_t*)0x7fff001fefb1 = t505;
    *(uint64_t*)0x7fff001fefb0 = v7141;

    // 0x142c28a64: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t506;
    *(uint8_t*)0x7fff001fefde = t507;
    *(uint8_t*)0x7fff001fefdd = t508;
    *(uint8_t*)0x7fff001fefdc = t509;
    *(uint8_t*)0x7fff001fefdb = t510;
    *(uint8_t*)0x7fff001fefda = t511;
    *(uint8_t*)0x7fff001fefd9 = t512;
    *(uint64_t*)0x7fff001fefd8 = v7186;

    // 0x142c28a80: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t513;
    *(uint8_t*)0x7fff001fefe6 = t514;
    *(uint8_t*)0x7fff001fefe5 = t515;
    *(uint8_t*)0x7fff001fefe4 = t516;
    *(uint8_t*)0x7fff001fefe3 = t517;
    *(uint8_t*)0x7fff001fefe2 = t518;
    *(uint8_t*)0x7fff001fefe1 = t519;
    *(uint64_t*)0x7fff001fefe0 = v7215;

    // 0x1403bd923: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xd9;
    *(uint64_t*)0x7fff001fee38 = 0x1403bd928;

    // 0x1403bd930: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xd9;
    *(uint64_t*)0x7fff001feff8 = 0x1403bd934;

    // 0x74ed77ed19d351b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t520;
    *(uint8_t*)0x74ed77ed19d351b = t520;

    // 0x74ed77ed19d351d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t521;
    *(uint8_t*)0x74ed77ed19d351b = t521;

    // 0x74ed77ed19d351f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t522;
    *(uint8_t*)0x74ed77ed19d351b = t522;

    // 0x74ed77ed19d3521: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t523;
    *(uint8_t*)0x74ed77ed19d351b = t523;

    // 0x74ed77ed19d3523: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t524;
    *(uint8_t*)0x74ed77ed19d351b = t524;

    // 0x74ed77ed19d3525: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t525;
    *(uint8_t*)0x74ed77ed19d351b = t525;

    // 0x74ed77ed19d3527: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t526;
    *(uint8_t*)0x74ed77ed19d351b = t526;

    // 0x74ed77ed19d3529: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t527;
    *(uint8_t*)0x74ed77ed19d351b = t527;

    // 0x74ed77ed19d352b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t528;
    *(uint8_t*)0x74ed77ed19d351b = t528;

    // 0x74ed77ed19d352d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t529;
    *(uint8_t*)0x74ed77ed19d351b = t529;

    // 0x74ed77ed19d352f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t530;
    *(uint8_t*)0x74ed77ed19d351b = t530;

    // 0x74ed77ed19d3531: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t531;
    *(uint8_t*)0x74ed77ed19d351b = t531;

    // 0x74ed77ed19d3533: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t532;
    *(uint8_t*)0x74ed77ed19d351b = t532;

    // 0x74ed77ed19d3535: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t533;
    *(uint8_t*)0x74ed77ed19d351b = t533;

    // 0x74ed77ed19d3537: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t534;
    *(uint8_t*)0x74ed77ed19d351b = t534;

    // 0x74ed77ed19d3539: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t535;
    *(uint8_t*)0x74ed77ed19d351b = t535;

    // 0x74ed77ed19d353b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t536;
    *(uint8_t*)0x74ed77ed19d351b = t536;

    // 0x74ed77ed19d353d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t537;
    *(uint8_t*)0x74ed77ed19d351b = t537;

    // 0x74ed77ed19d353f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t538;
    *(uint8_t*)0x74ed77ed19d351b = t538;

    // 0x74ed77ed19d3541: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t539;
    *(uint8_t*)0x74ed77ed19d351b = t539;

    // 0x74ed77ed19d3543: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t540;
    *(uint8_t*)0x74ed77ed19d351b = t540;

    // 0x74ed77ed19d3545: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t541;
    *(uint8_t*)0x74ed77ed19d351b = t541;

    // 0x74ed77ed19d3547: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t542;
    *(uint8_t*)0x74ed77ed19d351b = t542;

    // 0x74ed77ed19d3549: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t543;
    *(uint8_t*)0x74ed77ed19d351b = t543;

    // 0x74ed77ed19d354b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t544;
    *(uint8_t*)0x74ed77ed19d351b = t544;

    // 0x74ed77ed19d354d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t545;
    *(uint8_t*)0x74ed77ed19d351b = t545;

    // 0x74ed77ed19d354f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t546;
    *(uint8_t*)0x74ed77ed19d351b = t546;

    // 0x74ed77ed19d3551: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t547;
    *(uint8_t*)0x74ed77ed19d351b = t547;

    // 0x74ed77ed19d3553: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t548;
    *(uint8_t*)0x74ed77ed19d351b = t548;

    // 0x74ed77ed19d3555: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t549;
    *(uint8_t*)0x74ed77ed19d351b = t549;

    // 0x74ed77ed19d3557: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t550;
    *(uint8_t*)0x74ed77ed19d351b = t550;

    // 0x74ed77ed19d3559: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t551;
    *(uint8_t*)0x74ed77ed19d351b = t551;

    // 0x74ed77ed19d355b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t552;
    *(uint8_t*)0x74ed77ed19d351b = t552;

    // 0x74ed77ed19d355d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t553;
    *(uint8_t*)0x74ed77ed19d351b = t553;

    // 0x74ed77ed19d355f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t554;
    *(uint8_t*)0x74ed77ed19d351b = t554;

    // 0x74ed77ed19d3561: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t555;
    *(uint8_t*)0x74ed77ed19d351b = t555;

    // 0x74ed77ed19d3563: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t556;
    *(uint8_t*)0x74ed77ed19d351b = t556;

    // 0x74ed77ed19d3565: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t557;
    *(uint8_t*)0x74ed77ed19d351b = t557;

    // 0x74ed77ed19d3567: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t558;
    *(uint8_t*)0x74ed77ed19d351b = t558;

    // 0x74ed77ed19d3569: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t559;
    *(uint8_t*)0x74ed77ed19d351b = t559;

    // 0x74ed77ed19d356b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t560;
    *(uint8_t*)0x74ed77ed19d351b = t560;

    // 0x74ed77ed19d356d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t561;
    *(uint8_t*)0x74ed77ed19d351b = t561;

    // 0x74ed77ed19d356f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t562;
    *(uint8_t*)0x74ed77ed19d351b = t562;
```
