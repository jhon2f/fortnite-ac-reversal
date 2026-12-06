# Devirtualized pseudocode — chain driver_1403c65d9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c65d9` |
| seed | `0x1187671ef404d724` |
| insns_emulated | `3667` |
| expected_insns | `1245` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1270` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1168 |
| raw mem_writes | 6059 |
| stmts after lifting | 2591 |
| constant-only writes before fold | 1208 |
| constant-only writes after fold  | 1208 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 648 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.77 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1272
```

## CSE common sub-expressions

```
    t1 = (v2951 * v2403)
    t2 = (v2965 + v2053)
    t3 = (v3228 & v3226)
    t4 = (v3248 & v3226)
    t5 = (v2959 >> 0x23)
    t6 = zext<?>(v3281)
    t7 = (v3282 << 0x23)
    t8 = (v3290 | v3250)
    t9 = (v3306 ^ v3304)
   t10 = (v3308 * v3304)
   t11 = (v3319 >> 0x3c)
   t12 = (v3328 >> 0x20)
   t13 = (v3330 >> (zext<64>(extract<7:0>(v3321)) & 0x3f))
   t14 = (v3337 ^ v3315)
   t15 = (v3344 * v3304)
   t16 = (v3357 ^ v3355)
   t17 = (v3359 * v3355)
   t18 = (v3370 >> 0x3c)
   t19 = (v3379 >> 0x20)
   t20 = (v3381 >> (zext<64>(extract<7:0>(v3372)) & 0x3f))
   t21 = (v3388 ^ v3366)
   t22 = (v3395 * v3355)
   t23 = (v3351 ^ v3402)
   t24 = (v3413 ^ v3406)
   t25 = (v3424 ^ v3422)
   t26 = (v3426 * v3422)
   t27 = (v3437 >> 0x3c)
   t28 = (v3446 >> 0x20)
   t29 = (v3448 >> (zext<64>(extract<7:0>(v3439)) & 0x3f))
   t30 = (v3455 ^ v3433)
   t31 = (v3462 * v3422)
   t32 = (v3469 ^ v3402)
   t33 = (v3491 ^ v3473)
   t34 = (v3493 | v3415)
   t35 = concat(0x0, ((v3512 == 1) ? 0x1 : 0x0))
   t36 = (v3518 ^ v3516)
   t37 = (v3520 * v3516)
   t38 = (v3531 >> 0x3c)
   t39 = (v3540 >> 0x20)
   t40 = (v3542 >> (zext<64>(extract<7:0>(v3533)) & 0x3f))
   t41 = (v3549 ^ v3527)
   t42 = (v3556 * v3516)
   t43 = (v3563 ^ v3402)
   t44 = concat(0x0, ((v3582 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v3588)
   t46 = (v3218 * v3589)
   t47 = (v3623 - v3596)
   t48 = (v3639 + v3596)
   t49 = (v3649 + v3659)
   t50 = (v3713 * v3600)
   t51 = (v3725 - v3721)
   t52 = (v3695 + v2805)
   t53 = (v3766 - v3711)
   t54 = (v3774 - v3721)
   t55 = (v3790 + v3721)
   t56 = (v3782 - v3741)
   t57 = (v3798 + v3741)
   t58 = zext<?>(v4279)
   t59 = (v4294 >> 0x16)
   t60 = zext<?>(v4356)
   t61 = zext<?>(v4364)
   t62 = (v4372 >> 0x17)
   t63 = zext<?>(v4401)
   t64 = concat(0x0, (((~(v4419) & ~(v4423)) == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v4455)
   t66 = zext<?>(v4466)
   t67 = zext<?>(v4490)
   t68 = (v4482 << 0x17)
   t69 = (v4365 | v4498)
   t70 = (v4512 >> 0x2d)
   t71 = (v4537 >> 0x2e)
   t72 = concat(0x0, (((~(v4562) & ~(v4566)) == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v4570)
   t74 = concat(0x0, ((v4591 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v4595)
   t76 = zext<?>(v4603)
   t77 = zext<?>(v4731)
   t78 = zext<?>(v4740)
   t79 = (v4757 & v4505)
   t80 = (v4749 << 0x2e)
   t81 = (v4759 | v4766)
   t82 = (v3297 ^ v4791)
   t83 = (v4793 * v4791)
   t84 = (v4804 >> 0x3c)
   t85 = (v4813 >> 0x20)
   t86 = (v4815 >> (zext<64>(extract<7:0>(v4806)) & 0x3f))
   t87 = (v4822 ^ v4800)
   t88 = (v4836 * v4791)
   t89 = (v4880 ^ v3402)
   t90 = (v5051 + v4891)
   t91 = (v5053 * v3589)
   t92 = (v5244 - v5061)
   t93 = (v5254 + v5246)
   t94 = (v5272 ^ v5268)
   t95 = (v5274 * v5268)
   t96 = (v5285 >> 0x3c)
   t97 = (v5294 >> 0x20)
   t98 = (v5296 >> (zext<64>(extract<7:0>(v5287)) & 0x3f))
   t99 = (v5303 ^ v5281)
  t100 = (v5318 * v5268)
  t101 = (v5331 ^ v5329)
  t102 = (v5333 * v5329)
  t103 = (v5344 >> 0x3c)
  t104 = (v5353 >> 0x20)
  t105 = (v5355 >> (zext<64>(extract<7:0>(v5346)) & 0x3f))
  t106 = (v5362 ^ v5340)
  t107 = (v5369 * v5329)
  t108 = (v5325 ^ v5376)
  t109 = (v5387 ^ v5380)
  t110 = (v5398 ^ v5396)
  t111 = (v5400 * v5396)
  t112 = (v5411 >> 0x3c)
  t113 = (v5420 >> 0x20)
  t114 = (v5422 >> (zext<64>(extract<7:0>(v5413)) & 0x3f))
  t115 = (v5429 ^ v5407)
  t116 = (v5436 * v5396)
  t117 = (v5443 ^ v5376)
  t118 = (v5454 ^ v5447)
  t119 = (v5487 - v5310)
  t120 = (v5456 | v5389)
  t121 = concat(extract<63:8>(v5503), ((v5508 == 1) ? 0x1 : 0x0))
  t122 = (v5514 ^ v5512)
  t123 = (v5516 * v5512)
  t124 = (v5527 >> 0x3c)
  t125 = (v5536 >> 0x20)
  t126 = (v5538 >> (zext<64>(extract<7:0>(v5529)) & 0x3f))
  t127 = (v5545 ^ v5523)
  t128 = (v5552 * v5512)
  t129 = concat(0x0, (0x1 & ((v5508 == 1) ? 0x1 : 0x0)))
  t130 = (v5559 ^ v5376)
  t131 = concat(0x0, ((v5594 == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v5601)
  t133 = (v5606 ^ v5604)
  t134 = (v5608 * v5604)
  t135 = (v5619 >> 0x3c)
  t136 = (v5615 >> 0x20)
  t137 = (v5630 >> (zext<64>(extract<7:0>(v5623)) & 0x3f))
  t138 = zext<?>(v5644)
  t139 = (v5637 ^ v5621)
  t140 = (v5663 * v5604)
  t141 = (v5670 ^ v5376)
  t142 = (v5692 - v5310)
  t143 = (v5694 - v5501)
  t144 = (v5721 + v5713)
  t145 = (v5723 * v5645)
  t146 = (v5501 + v5731)
  t147 = (v5735 + v5310)
  t148 = (v5756 - v5748)
  t149 = (v5794 * v3079)
  t150 = zext<?>(v5802)
  t151 = zext<?>(v5805)
  t152 = zext<?>(v5815)
  t153 = zext<?>(v5818)
  t154 = (v5837 >> 0x1d)
  t155 = zext<?>(v5846)
  t156 = zext<?>(v5849)
  t157 = zext<?>(v5882)
  t158 = zext<?>(v5891)
  t159 = (v5883 << 0x1d)
  t160 = (v5819 | v5899)
  t161 = (v5796 >> 0x3a)
  t162 = concat(extract<63:8>(v5892), 0x0)
  t163 = concat(0x0, extract<7:0>(v5929))
  t164 = (v5995 & v5906)
  t165 = zext<?>(v6005)
  t166 = (v6006 << 0x3a)
  t167 = (v5997 | v6008)
  t168 = (v6036 ^ v6034)
  t169 = (v6038 * v6034)
  t170 = (v6049 >> 0x3c)
  t171 = (v6058 >> 0x20)
  t172 = (v6060 >> (zext<64>(extract<7:0>(v6051)) & 0x3f))
  t173 = (v6067 ^ v6045)
  t174 = (v6085 * v6034)
  t175 = (v6098 ^ v6096)
  t176 = (v6100 * v6096)
  t177 = (v6111 >> 0x3c)
  t178 = (v6120 >> 0x20)
  t179 = (v6122 >> (zext<64>(extract<7:0>(v6113)) & 0x3f))
  t180 = (v6129 ^ v6107)
  t181 = (v6136 * v6096)
  t182 = (v6092 ^ v6143)
  t183 = (v6154 ^ v6147)
  t184 = (v6165 ^ v6163)
  t185 = (v6167 * v6163)
  t186 = (v6178 >> 0x3c)
  t187 = (v6187 >> 0x20)
  t188 = (v6189 >> (zext<64>(extract<7:0>(v6180)) & 0x3f))
  t189 = (v6196 ^ v6174)
  t190 = (v6203 * v6163)
  t191 = (v6210 ^ v6143)
  t192 = (v6221 ^ v6214)
  t193 = (v6223 | v6156)
  t194 = concat(0xd971cd97398d44, ((v6235 == 1) ? 0x1 : 0x0))
  t195 = (v6241 ^ v6239)
  t196 = (v6243 * v6239)
  t197 = (v6254 >> 0x3c)
  t198 = (v6263 >> 0x20)
  t199 = (v6265 >> (zext<64>(extract<7:0>(v6256)) & 0x3f))
  t200 = (v6272 ^ v6250)
  t201 = (v6279 * v6239)
  t202 = (v6286 ^ v6143)
  t203 = concat(0x0, ((v6319 == 1) ? 0x1 : 0x0))
  t204 = (v6325 ^ v6323)
  t205 = (v6327 * v6323)
  t206 = (v6338 >> 0x3c)
  t207 = (v6347 >> 0x20)
  t208 = (v6349 >> (zext<64>(extract<7:0>(v6340)) & 0x3f))
  t209 = (v6356 ^ v6334)
  t210 = (v6383 * v6323)
  t211 = (v6390 ^ v6143)
  t212 = (v6412 - v5310)
  t213 = (v6414 - v6422)
  t214 = (v6424 - v5731)
  t215 = (v6448 + v6440)
  t216 = (v6815 - v5310)
  t217 = (v6817 - v6422)
  t218 = (v6825 - v5731)
  t219 = (v6857 + v6849)
  t220 = (v5310 + v2792)
  t221 = (v6867 + v5735)
  t222 = (v6891 + v6905)
  t223 = (v6970 * v6949)
  t224 = -(v6977)
  t225 = (v7018 - v6977)
  t226 = (v7088 * v7090)
  t227 = (v7126 * v7124)
  t228 = (v7132 * v7090)
  t229 = (v7110 + v7169)
  t230 = (v7159 - v7169)
  t231 = (v7181 * v7205)
  t232 = (v7234 + v7173)
  t233 = (v7451 | v3589)
  t234 = (v7458 | v7189)
  t235 = (v7434 * v7485)
  t236 = (v7503 + v7424)
  t237 = (v7535 * v7546)
  t238 = (v7552 * v7542)
  t239 = (v7558 * v7542)
  t240 = (v7564 - v7548)
  t241 = (v7572 - v7548)
  t242 = zext<?>(v7647)
  t243 = zext<?>(v7652)
  t244 = zext<?>(v7661)
  t245 = (v7670 * v7662)
  t246 = (v7678 ^ v7676)
  t247 = (v7680 * v7676)
  t248 = (v7691 >> 0x3c)
  t249 = (v7700 >> 0x20)
  t250 = (v7702 >> (zext<64>(extract<7:0>(v7693)) & 0x3f))
  t251 = zext<?>(v7716)
  t252 = (v6015 ^ v7724)
  t253 = (v7726 * v7724)
  t254 = (v7737 >> 0x3c)
  t255 = (v7746 >> 0x20)
  t256 = (v7748 >> (zext<64>(extract<7:0>(v7739)) & 0x3f))
  t257 = zext<?>(v7762)
  t258 = zext<?>(v7767)
  t259 = zext<?>(v7775)
  t260 = zext<?>(v7780)
  t261 = (v7672 - v7645)
  t262 = zext<?>(v7804)
  t263 = zext<?>(v7812)
  t264 = zext<?>(v7820)
  t265 = zext<?>(v7823)
  t266 = zext<?>(v7834)
  t267 = zext<?>(v7843)
  t268 = zext<?>(v7853)
  t269 = zext<?>(v7863)
  t270 = zext<?>(v7873)
  t271 = concat(0x0, (((~(v7890) & ~(v7894)) == 1) ? 0x1 : 0x0))
  t272 = zext<?>(v7898)
  t273 = zext<?>(v7907)
  t274 = zext<?>(v7916)
  t275 = zext<?>(v7924)
  t276 = zext<?>(v7932)
  t277 = zext<?>(v7940)
  t278 = zext<?>(v7948)
  t279 = zext<?>(v7956)
  t280 = concat(0x0, (((~(v7974) & ~(v7978)) == 1) ? 0x1 : 0x0))
  t281 = concat(0x0, ((v8055 == 1) ? 0x1 : 0x0))
  t282 = zext<?>(v8059)
  t283 = zext<?>(v8067)
  t284 = zext<?>(v8075)
  t285 = zext<?>(v8084)
  t286 = zext<?>(v8092)
  t287 = zext<?>(v8100)
  t288 = (v8108 * v8101)
  t289 = (v8114 * v8116)
  t290 = (v8110 - v8122)
  t291 = (v8226 * v8222)
  t292 = (v8214 + v8228)
  t293 = (v8240 * v8224)
  t294 = (v8246 * v8224)
  t295 = (v8242 + v8259)
  t296 = (v8253 - v8259)
  t297 = (v8271 * v8279)
  t298 = (v8281 + v8263)
  t299 = (v8304 + v4884)
  t300 = (v8306 * v8326)
  t301 = (v8332 * v8326)
  t302 = (v8338 * v8326)
  t303 = -(v8385)
  t304 = (v8397 * v8279)
  t305 = (v8405 + v8389)
  t306 = (v8434 + v2969)
  t307 = (v8436 * v7485)
  t308 = (v8450 + v8444)
  t309 = (v8477 * v8479)
  t310 = (v8487 * v7465)
  t311 = (v8499 - v8495)
  t312 = (v8546 + v8328)
  t313 = (v8567 - v8548)
  t314 = (v8591 - v8583)
  t315 = (v8601 + v8593)
  t316 = (v8603 * v8611)
  t317 = (v8630 - v8583)
  t318 = (v8632 - v8613)
  t319 = (v8654 - v8617)
  t320 = (v8656 - v8613)
  t321 = (v8680 + v8672)
  t322 = (v8690 + v8340)
  t323 = (v8712 + v8704)
  t324 = (v8704 - v8722)
  t325 = (v8734 + v8726)
  t326 = (v8736 * v8611)
  t327 = (v8726 - v8744)
  t328 = (v8756 + v8748)
  t329 = (v8758 + 0x9018)
  t330 = (v8801 + v8793)
  t331 = (v8835 * v8815)
  t332 = (v8924 * v3176)
  t333 = (v8956 - v8583)
  t334 = (v8958 - v8613)
  t335 = (v8992 + v8990)
  t336 = (v9002 + v8613)
  t337 = (v9034 + v9026)
  t338 = (v9104 + v9096)
  t339 = (v8334 + v2820)
  t340 = (v9126 + v8722)
  t341 = (v9134 + v8744)
  t342 = (v9166 + v6915)
  t343 = (v9182 + v9174)
  t344 = extract<63:56>(v2048)
  t345 = extract<55:48>(v2048)
  t346 = extract<47:40>(v2048)
  t347 = extract<39:32>(v2048)
  t348 = extract<31:24>(v2048)
  t349 = extract<23:16>(v2048)
  t350 = extract<15:8>(v2048)
  t351 = extract<63:56>(v2050)
  t352 = extract<55:48>(v2050)
  t353 = extract<47:40>(v2050)
  t354 = extract<39:32>(v2050)
  t355 = extract<31:24>(v2050)
  t356 = extract<23:16>(v2050)
  t357 = extract<15:8>(v2050)
  t358 = extract<63:56>(v2054)
  t359 = extract<55:48>(v2054)
  t360 = extract<47:40>(v2054)
  t361 = extract<39:32>(v2054)
  t362 = extract<31:24>(v2054)
  t363 = extract<23:16>(v2054)
  t364 = extract<15:8>(v2054)
  t365 = extract<63:56>(v2058)
  t366 = extract<55:48>(v2058)
  t367 = extract<47:40>(v2058)
  t368 = extract<39:32>(v2058)
  t369 = extract<31:24>(v2058)
  t370 = extract<23:16>(v2058)
  t371 = extract<15:8>(v2058)
  t372 = extract<63:56>(v2056)
  t373 = extract<55:48>(v2056)
  t374 = extract<47:40>(v2056)
  t375 = extract<39:32>(v2056)
  t376 = extract<31:24>(v2056)
  t377 = extract<23:16>(v2056)
  t378 = extract<15:8>(v2056)
  t379 = extract<63:56>(v2051)
  t380 = extract<55:48>(v2051)
  t381 = extract<47:40>(v2051)
  t382 = extract<39:32>(v2051)
  t383 = extract<31:24>(v2051)
  t384 = extract<23:16>(v2051)
  t385 = extract<15:8>(v2051)
  t386 = extract<63:56>(v2053)
  t387 = extract<55:48>(v2053)
  t388 = extract<47:40>(v2053)
  t389 = extract<39:32>(v2053)
  t390 = extract<31:24>(v2053)
  t391 = extract<23:16>(v2053)
  t392 = extract<15:8>(v2053)
  t393 = extract<63:56>(v2055)
  t394 = extract<55:48>(v2055)
  t395 = extract<47:40>(v2055)
  t396 = extract<39:32>(v2055)
  t397 = extract<31:24>(v2055)
  t398 = extract<23:16>(v2055)
  t399 = extract<15:8>(v2055)
  t400 = extract<63:56>(v2057)
  t401 = extract<55:48>(v2057)
  t402 = extract<47:40>(v2057)
  t403 = extract<39:32>(v2057)
  t404 = extract<31:24>(v2057)
  t405 = extract<23:16>(v2057)
  t406 = extract<15:8>(v2057)
  t407 = extract<63:56>(v2403)
  t408 = extract<55:48>(v2403)
  t409 = extract<47:40>(v2403)
  t410 = extract<39:32>(v2403)
  t411 = extract<31:24>(v2403)
  t412 = extract<23:16>(v2403)
  t413 = extract<15:8>(v2403)
  t414 = extract<63:56>(v2059)
  t415 = extract<55:48>(v2059)
  t416 = extract<47:40>(v2059)
  t417 = extract<39:32>(v2059)
  t418 = extract<31:24>(v2059)
  t419 = extract<23:16>(v2059)
  t420 = extract<15:8>(v2059)
  t421 = extract<63:56>(v2049)
  t422 = extract<55:48>(v2049)
  t423 = extract<47:40>(v2049)
  t424 = extract<39:32>(v2049)
  t425 = extract<31:24>(v2049)
  t426 = extract<23:16>(v2049)
  t427 = extract<15:8>(v2049)
  t428 = extract<63:56>(v2805)
  t429 = extract<55:48>(v2805)
  t430 = extract<47:40>(v2805)
  t431 = extract<39:32>(v2805)
  t432 = extract<31:24>(v2805)
  t433 = extract<23:16>(v2805)
  t434 = extract<15:8>(v2805)
  t435 = extract<63:56>(v2969)
  t436 = extract<55:48>(v2969)
  t437 = extract<47:40>(v2969)
  t438 = extract<39:32>(v2969)
  t439 = extract<31:24>(v2969)
  t440 = extract<23:16>(v2969)
  t441 = extract<15:8>(v2969)
  t442 = extract<63:56>(v2988)
  t443 = extract<55:48>(v2988)
  t444 = extract<47:40>(v2988)
  t445 = extract<39:32>(v2988)
  t446 = extract<31:24>(v2988)
  t447 = extract<23:16>(v2988)
  t448 = extract<15:8>(v2988)
  t449 = extract<63:56>(v3014)
  t450 = extract<55:48>(v3014)
  t451 = extract<47:40>(v3014)
  t452 = extract<39:32>(v3014)
  t453 = extract<31:24>(v3014)
  t454 = extract<23:16>(v3014)
  t455 = extract<15:8>(v3014)
  t456 = extract<63:56>(v3027)
  t457 = extract<55:48>(v3027)
  t458 = extract<47:40>(v3027)
  t459 = extract<39:32>(v3027)
  t460 = extract<31:24>(v3027)
  t461 = extract<23:16>(v3027)
  t462 = extract<15:8>(v3027)
  t463 = extract<63:56>(v3040)
  t464 = extract<55:48>(v3040)
  t465 = extract<47:40>(v3040)
  t466 = extract<39:32>(v3040)
  t467 = extract<31:24>(v3040)
  t468 = extract<23:16>(v3040)
  t469 = extract<15:8>(v3040)
  t470 = extract<63:56>(v3066)
  t471 = extract<55:48>(v3066)
  t472 = extract<47:40>(v3066)
  t473 = extract<39:32>(v3066)
  t474 = extract<31:24>(v3066)
  t475 = extract<23:16>(v3066)
  t476 = extract<15:8>(v3066)
  t477 = extract<63:56>(v3079)
  t478 = extract<55:48>(v3079)
  t479 = extract<47:40>(v3079)
  t480 = extract<39:32>(v3079)
  t481 = extract<31:24>(v3079)
  t482 = extract<23:16>(v3079)
  t483 = extract<15:8>(v3079)
  t484 = extract<63:56>(v3105)
  t485 = extract<55:48>(v3105)
  t486 = extract<47:40>(v3105)
  t487 = extract<39:32>(v3105)
  t488 = extract<31:24>(v3105)
  t489 = extract<23:16>(v3105)
  t490 = extract<15:8>(v3105)
  t491 = extract<63:56>(v3176)
  t492 = extract<55:48>(v3176)
  t493 = extract<47:40>(v3176)
  t494 = extract<39:32>(v3176)
  t495 = extract<31:24>(v3176)
  t496 = extract<23:16>(v3176)
  t497 = extract<15:8>(v3176)
  t498 = extract<31:0>(v3266)
  t499 = extract<63:56>(v3402)
  t500 = extract<55:48>(v3402)
  t501 = extract<47:40>(v3402)
  t502 = extract<39:32>(v3402)
  t503 = extract<31:24>(v3402)
  t504 = extract<23:16>(v3402)
  t505 = extract<15:8>(v3402)
  t506 = (v3567 - v3574)
  t507 = (extract<31:0>(v3586) & extract<31:0>(v3514))
  t508 = extract<63:56>(v3589)
  t509 = extract<55:48>(v3589)
  t510 = extract<47:40>(v3589)
  t511 = extract<39:32>(v3589)
  t512 = extract<31:24>(v3588)
  t513 = extract<23:16>(v3588)
  t514 = extract<15:8>(v3588)
  t515 = extract<63:56>(v3663)
  t516 = extract<55:48>(v3663)
  t517 = extract<47:40>(v3663)
  t518 = extract<39:32>(v3663)
  t519 = extract<31:24>(v3663)
  t520 = extract<23:16>(v3663)
  t521 = extract<15:8>(v3663)
  t522 = extract<31:0>(v4262)
  t523 = (v4279 & 0x7fffff)
  t524 = extract<31:0>(v4376)
  t525 = -(v4356)
  t526 = (v4401 + extract<31:0>(v4425))
  t527 = (v4455 & 0x7fffff)
  t528 = (0x7fffff & v4455)
  t529 = -(v4466)
  t530 = (extract<31:0>(v4376) + extract<31:0>(v4425))
  t531 = (v4570 & 0x7fffff)
  t532 = (extract<31:0>(v4593) & extract<31:0>(v4425))
  t533 = (v4595 | extract<31:0>(v4568))
  t534 = extract<31:0>(v4539)
  t535 = (v4731 + v4603)
  t536 = extract<63:56>(v4773)
  t537 = extract<55:48>(v4773)
  t538 = extract<47:40>(v4773)
  t539 = extract<39:32>(v4773)
  t540 = extract<31:24>(v4773)
  t541 = extract<23:16>(v4773)
  t542 = extract<15:8>(v4773)
  t543 = extract<63:56>(v4884)
  t544 = extract<55:48>(v4884)
  t545 = extract<47:40>(v4884)
  t546 = extract<39:32>(v4884)
  t547 = extract<31:24>(v4884)
  t548 = extract<23:16>(v4884)
  t549 = extract<15:8>(v4884)
  t550 = (v5572 - v5579)
  t551 = (0x1 & ((v5508 == 1) ? 0x1 : 0x0))
  t552 = zext<?>(v5600)
  t553 = (extract<31:0>(v5598) & v5601)
  t554 = extract<63:56>(v5645)
  t555 = extract<55:48>(v5645)
  t556 = extract<47:40>(v5645)
  t557 = extract<39:32>(v5645)
  t558 = extract<31:24>(v5644)
  t559 = extract<23:16>(v5644)
  t560 = extract<15:8>(v5644)
  t561 = extract<63:56>(v5674)
  t562 = extract<55:48>(v5674)
  t563 = extract<47:40>(v5674)
  t564 = extract<39:32>(v5674)
  t565 = extract<31:24>(v5674)
  t566 = extract<23:16>(v5674)
  t567 = extract<15:8>(v5674)
  t568 = extract<63:56>(v5501)
  t569 = extract<55:48>(v5501)
  t570 = extract<47:40>(v5501)
  t571 = extract<39:32>(v5501)
  t572 = extract<31:24>(v5501)
  t573 = extract<23:16>(v5501)
  t574 = extract<15:8>(v5501)
  t575 = extract<63:56>(v5735)
  t576 = extract<55:48>(v5735)
  t577 = extract<47:40>(v5735)
  t578 = extract<39:32>(v5735)
  t579 = extract<31:24>(v5735)
  t580 = extract<23:16>(v5735)
  t581 = extract<15:8>(v5735)
  t582 = extract<31:0>(v5796)
  t583 = (v5802 & 0x1fffffff)
  t584 = (v5815 & 0x1fffffff)
  t585 = extract<31:0>(v5839)
  t586 = (v5846 & 0x1fffffff)
  t587 = (0x1fffffff & v5882)
  t588 = extract<7:0>(v5929)
  t589 = zext<?>(v6004)
  t590 = (v6297 - v6304)
  t591 = extract<63:56>(v6394)
  t592 = extract<55:48>(v6394)
  t593 = extract<47:40>(v6394)
  t594 = extract<39:32>(v6394)
  t595 = extract<31:24>(v6394)
  t596 = extract<23:16>(v6394)
  t597 = extract<15:8>(v6394)
  t598 = extract<63:56>(v6915)
  t599 = extract<55:48>(v6915)
  t600 = extract<47:40>(v6915)
  t601 = extract<39:32>(v6915)
  t602 = extract<31:24>(v6915)
  t603 = extract<23:16>(v6915)
  t604 = extract<15:8>(v6915)
  t605 = extract<63:56>(v7205)
  t606 = extract<55:48>(v7205)
  t607 = extract<47:40>(v7205)
  t608 = extract<39:32>(v7205)
  t609 = extract<63:56>(v7189)
  t610 = extract<55:48>(v7189)
  t611 = extract<47:40>(v7189)
  t612 = extract<39:32>(v7189)
  t613 = extract<63:56>(v7377)
  t614 = extract<55:48>(v7377)
  t615 = extract<47:40>(v7377)
  t616 = extract<39:32>(v7377)
  t617 = extract<31:24>(v7377)
  t618 = extract<23:16>(v7377)
  t619 = extract<15:8>(v7377)
  t620 = extract<63:56>(v7465)
  t621 = extract<55:48>(v7465)
  t622 = extract<47:40>(v7465)
  t623 = extract<39:32>(v7465)
  t624 = extract<31:24>(v7465)
  t625 = extract<23:16>(v7465)
  t626 = extract<15:8>(v7465)
  t627 = extract<63:56>(v7485)
  t628 = extract<55:48>(v7485)
  t629 = extract<47:40>(v7485)
  t630 = extract<39:32>(v7485)
  t631 = extract<31:24>(v7485)
  t632 = extract<23:16>(v7485)
  t633 = extract<15:8>(v7485)
  t634 = (extract<31:0>(v7645) * 0x3c4080c9)
  t635 = (0x2506d1c0 + v7647)
  t636 = (v7652 + 0x475678a7)
  t637 = (extract<31:0>(v7687) ^ extract<31:0>(v7709))
  t638 = (0x8b4b2b33 * v7716)
  t639 = (extract<31:0>(v7733) ^ extract<31:0>(v7755))
  t640 = (0x136362a5 * v7767)
  t641 = (v7775 ^ v7762)
  t642 = (v7647 & 0x7ff)
  t643 = (v7780 ^ 0xb720a43f)
  t644 = extract<31:0>((v7813 + v7648))
  t645 = (v7820 + 0x4ca46037)
  t646 = (v7812 + 0x4ca46037)
  t647 = (v7823 & 0x7ff)
  t648 = (v7647 >> 0xb)
  t649 = (v7853 & 0x7ff)
  t650 = (v7834 >> 0xb)
  t651 = (extract<15:0>(v7804) - extract<15:0>(v7843))
  t652 = (v7873 + extract<31:0>(v7896))
  t653 = (v7853 + v7898)
  t654 = (0x7ff & v7907)
  t655 = (v7907 << 0xb)
  t656 = (v7924 | v7843)
  t657 = (v7647 >> 0x16)
  t658 = (v7834 >> 0x16)
  t659 = (v7948 + v7940)
  t660 = (extract<15:0>(v7863) - extract<15:0>(v7916))
  t661 = extract<63:56>(v7982)
  t662 = extract<55:48>(v7982)
  t663 = extract<47:40>(v7982)
  t664 = extract<39:32>(v7982)
  t665 = extract<31:24>(v7982)
  t666 = extract<23:16>(v7982)
  t667 = extract<15:8>(v7982)
  t668 = extract<63:56>(v7080)
  t669 = extract<55:48>(v7080)
  t670 = extract<47:40>(v7080)
  t671 = extract<39:32>(v7080)
  t672 = extract<31:24>(v7080)
  t673 = extract<23:16>(v7080)
  t674 = extract<15:8>(v7080)
  t675 = extract<63:56>(v7238)
  t676 = extract<55:48>(v7238)
  t677 = extract<47:40>(v7238)
  t678 = extract<39:32>(v7238)
  t679 = extract<31:24>(v7238)
  t680 = extract<23:16>(v7238)
  t681 = extract<15:8>(v7238)
  t682 = extract<63:56>(v7507)
  t683 = extract<55:48>(v7507)
  t684 = extract<47:40>(v7507)
  t685 = extract<39:32>(v7507)
  t686 = extract<31:24>(v7507)
  t687 = extract<23:16>(v7507)
  t688 = extract<15:8>(v7507)
  t689 = extract<63:56>(v7628)
  t690 = extract<55:48>(v7628)
  t691 = extract<47:40>(v7628)
  t692 = extract<39:32>(v7628)
  t693 = extract<31:24>(v7628)
  t694 = extract<23:16>(v7628)
  t695 = extract<15:8>(v7628)
  t696 = (v7898 & 0x7ff)
  t697 = (extract<31:0>(v8057) & extract<31:0>(v7896))
  t698 = (v8059 | extract<31:0>(v8028))
  t699 = (v8067 + v7956)
  t700 = (v8075 << 0x16)
  t701 = (v7932 & 0x3fffff)
  t702 = (v8092 | v8084)
  t703 = extract<63:56>(v8174)
  t704 = extract<55:48>(v8174)
  t705 = extract<47:40>(v8174)
  t706 = extract<39:32>(v8174)
  t707 = extract<31:24>(v8174)
  t708 = extract<23:16>(v8174)
  t709 = extract<15:8>(v8174)
  t710 = extract<63:56>(v8285)
  t711 = extract<55:48>(v8285)
  t712 = extract<47:40>(v8285)
  t713 = extract<39:32>(v8285)
  t714 = extract<31:24>(v8285)
  t715 = extract<23:16>(v8285)
  t716 = extract<15:8>(v8285)
  t717 = extract<63:56>(v8409)
  t718 = extract<55:48>(v8409)
  t719 = extract<47:40>(v8409)
  t720 = extract<39:32>(v8409)
  t721 = extract<31:24>(v8409)
  t722 = extract<23:16>(v8409)
  t723 = extract<15:8>(v8409)
  t724 = extract<63:56>(v8458)
  t725 = extract<55:48>(v8458)
  t726 = extract<47:40>(v8458)
  t727 = extract<39:32>(v8458)
  t728 = extract<31:24>(v8458)
  t729 = extract<23:16>(v8458)
  t730 = extract<15:8>(v8458)
  t731 = extract<63:56>(v8527)
  t732 = extract<55:48>(v8527)
  t733 = extract<47:40>(v8527)
  t734 = extract<39:32>(v8527)
  t735 = extract<31:24>(v8527)
  t736 = extract<23:16>(v8527)
  t737 = extract<15:8>(v8527)
  t738 = extract<63:56>(v8548)
  t739 = extract<55:48>(v8548)
  t740 = extract<47:40>(v8548)
  t741 = extract<39:32>(v8548)
  t742 = extract<31:24>(v8548)
  t743 = extract<23:16>(v8548)
  t744 = extract<15:8>(v8548)
  t745 = extract<63:56>(v8583)
  t746 = extract<55:48>(v8583)
  t747 = extract<47:40>(v8583)
  t748 = extract<39:32>(v8583)
  t749 = extract<31:24>(v8583)
  t750 = extract<23:16>(v8583)
  t751 = extract<15:8>(v8583)
  t752 = extract<63:56>(v8861)
  t753 = extract<55:48>(v8861)
  t754 = extract<47:40>(v8861)
  t755 = extract<39:32>(v8861)
  t756 = extract<31:24>(v8861)
  t757 = extract<23:16>(v8861)
  t758 = extract<15:8>(v8861)
  t759 = extract<63:56>(v8935)
  t760 = extract<55:48>(v8935)
  t761 = extract<47:40>(v8935)
  t762 = extract<39:32>(v8935)
  t763 = extract<31:24>(v8935)
  t764 = extract<23:16>(v8935)
  t765 = extract<15:8>(v8935)
  t766 = extract<63:56>(v9048)
  t767 = extract<55:48>(v9048)
  t768 = extract<47:40>(v9048)
  t769 = extract<39:32>(v9048)
  t770 = extract<31:24>(v9048)
  t771 = extract<23:16>(v9048)
  t772 = extract<15:8>(v9048)
  t773 = extract<7:0>(v9250)
  t774 = (0x2 * extract<7:0>(v9250))
  t775 = (0x3 * extract<7:0>(v9250))
  t776 = (0x4 * extract<7:0>(v9250))
  t777 = (0x5 * extract<7:0>(v9250))
  t778 = (0x6 * extract<7:0>(v9250))
  t779 = (0x7 * extract<7:0>(v9250))
  t780 = (0x8 * extract<7:0>(v9250))
  t781 = (0x9 * extract<7:0>(v9250))
  t782 = (0xa * extract<7:0>(v9250))
  t783 = (0xb * extract<7:0>(v9250))
  t784 = (0xc * extract<7:0>(v9250))
  t785 = (0xd * extract<7:0>(v9250))
  t786 = (0xe * extract<7:0>(v9250))
  t787 = (0xf * extract<7:0>(v9250))
  t788 = (0x10 * extract<7:0>(v9250))
  t789 = (0x11 * extract<7:0>(v9250))
  t790 = (0x12 * extract<7:0>(v9250))
  t791 = (0x13 * extract<7:0>(v9250))
  t792 = (0x14 * extract<7:0>(v9250))
  t793 = (0x15 * extract<7:0>(v9250))
  t794 = (0x16 * extract<7:0>(v9250))
  t795 = (0x17 * extract<7:0>(v9250))
  t796 = (0x18 * extract<7:0>(v9250))
  t797 = (0x19 * extract<7:0>(v9250))
  t798 = (0x1a * extract<7:0>(v9250))
  t799 = (0x1b * extract<7:0>(v9250))
  t800 = (0x1c * extract<7:0>(v9250))
  t801 = (0x1d * extract<7:0>(v9250))
  t802 = (0x1e * extract<7:0>(v9250))
  t803 = (0x1f * extract<7:0>(v9250))
  t804 = (0x20 * extract<7:0>(v9250))
  t805 = (0x21 * extract<7:0>(v9250))
  t806 = (0x22 * extract<7:0>(v9250))
  t807 = (0x23 * extract<7:0>(v9250))
  t808 = (0x24 * extract<7:0>(v9250))
  t809 = (0x25 * extract<7:0>(v9250))
  t810 = (0x26 * extract<7:0>(v9250))
  t811 = (0x27 * extract<7:0>(v9250))
  t812 = (0x28 * extract<7:0>(v9250))
  t813 = (0x29 * extract<7:0>(v9250))
  t814 = (0x2a * extract<7:0>(v9250))
  t815 = (0x2b * extract<7:0>(v9250))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142358ce9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406aee84: mov rbp, rsp
    rbp = v2770;

    // 0x1406aee8e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1406aee99: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1406aeea2: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1406aeeaa: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1406aeeb2: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1406aeeeb: mov rax, rsi
    rax = v2864;

    // 0x1406aef03: mov rdx, rdi
    rdx = v2892;

    // 0x1406aef16: imul rsi, rax
    rsi = v2912;

    // 0x1406aef3a: imul r15, qword ptr [r12 + 0x150]
    r15 = t1;

    // 0x1406aef51: add rdx, qword ptr [r12 + 0xf8]
    rdx = t2;

    // 0x1406aef60: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1406aef75: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1406aef81: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1406aef8d: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1406aef9c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1406aefab: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1406aefba: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1406aefd8: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1406aefe4: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1406af026: add rsi, rcx
    rsi = v3118;

    // 0x1406af062: mov rcx, r15
    rcx = v2959;

    // 0x1406af065: and rcx, r10
    rcx = t3;

    // 0x1406af06f: lea r9, [r15 + rbx]
    r9 = v2959;

    // 0x1406af073: and r9, r10
    r9 = t4;

    // 0x1406af076: mov r10, rbx
    r10 = v3122;

    // 0x1406af07d: shr r15, 0x23
    r15 = t5;

    // 0x1406af084: adc r15d, r10d
    r15 = t6;

    // 0x1406af087: shl r15, 0x23
    r15 = t7;

    // 0x1406af08b: or r15, r9
    r15 = t8;

    // 0x1406af098: mov rbx, r15
    rbx = v3297;

    // 0x1406af09b: xor rbx, r10
    rbx = t9;

    // 0x1406af09e: imul rbx, r10
    rbx = t10;

    // 0x1406af0a2: mov rcx, rbx
    rcx = v3315;

    // 0x1406af0a5: shr rcx, 0x3c
    rcx = t11;

    // 0x1406af0a9: mov r9, rbx
    r9 = v3315;

    // 0x1406af0ac: shr r9, 0x20
    r9 = t12;

    // 0x1406af0b0: shr r9, cl
    r9 = t13;

    // 0x1406af0b3: xor r9, rbx
    r9 = t14;

    // 0x1406af0b6: imul r9, r10
    r9 = t15;

    // 0x1406af0c4: mov rbx, r15
    rbx = v3297;

    // 0x1406af0c7: xor rbx, r10
    rbx = t16;

    // 0x1406af0ca: imul rbx, r10
    rbx = t17;

    // 0x1406af0ce: mov rcx, rbx
    rcx = v3366;

    // 0x1406af0d1: shr rcx, 0x3c
    rcx = t18;

    // 0x1406af0d5: mov rax, rbx
    rax = v3366;

    // 0x1406af0d8: shr rax, 0x20
    rax = t19;

    // 0x1406af0dc: shr rax, cl
    rax = t20;

    // 0x1406af0df: xor rax, rbx
    rax = t21;

    // 0x1406af0e2: imul rax, r10
    rax = t22;

    // 0x1406af0e6: xor r9, rax
    r9 = t23;

    // 0x1406af0f3: xor r10, r9
    r10 = t24;

    // 0x1406af100: mov rbx, r15
    rbx = v3297;

    // 0x1406af103: xor rbx, r9
    rbx = t25;

    // 0x1406af106: imul rbx, r9
    rbx = t26;

    // 0x1406af10a: mov rcx, rbx
    rcx = v3433;

    // 0x1406af10d: shr rcx, 0x3c
    rcx = t27;

    // 0x1406af111: mov r14, rbx
    r14 = v3433;

    // 0x1406af114: shr r14, 0x20
    r14 = t28;

    // 0x1406af118: shr r14, cl
    r14 = t29;

    // 0x1406af11b: xor r14, rbx
    r14 = t30;

    // 0x1406af11e: imul r14, r9
    r14 = t31;

    // 0x1406af122: xor r14, rax
    r14 = t32;

    // 0x1406af133: xor rcx, r14
    rcx = t33;

    // 0x1406af138: or rcx, r10
    rcx = t34;

    // 0x1406af13b: sete bl
    rbx = t35;

    // 0x1406af148: mov r10, r15
    r10 = v3297;

    // 0x1406af14b: xor r10, r9
    r10 = t36;

    // 0x1406af14e: imul r10, r9
    r10 = t37;

    // 0x1406af152: mov rcx, r10
    rcx = v3527;

    // 0x1406af155: shr rcx, 0x3c
    rcx = t38;

    // 0x1406af159: mov r14, r10
    r14 = v3527;

    // 0x1406af15c: shr r14, 0x20
    r14 = t39;

    // 0x1406af160: shr r14, cl
    r14 = t40;

    // 0x1406af163: xor r14, r10
    r14 = t41;

    // 0x1406af166: imul r14, r9
    r14 = t42;

    // 0x1406af16a: xor r14, rax
    r14 = t43;

    // 0x1406af17f: sete cl
    rcx = t44;

    // 0x1406af182: and ecx, ebx
    rcx = t45;

    // 0x1406af184: imul rsi, rcx
    rsi = t46;

    // 0x1406af188: mov r10, rcx
    r10 = v3589;

    // 0x1406af19c: sub rdx, rsi
    rdx = t47;

    // 0x1406af1a2: mov r9, r13
    r9 = v2818;

    // 0x1406af1a5: add r11, rsi
    r11 = t48;

    // 0x1406af1a8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2864;

    // 0x1406af1ac: imul rdx, rsi
    rdx = v3631;

    // 0x1406af1b0: add r11, rdx
    r11 = t49;

    // 0x1406af1c1: mov rax, qword ptr [rbp - 8]
    rax = v2822;

    // 0x1406af1d8: mov r11, qword ptr [rbp - 0xe8]
    r11 = v2820;

    // 0x1406af1e2: imul r8, r10
    r8 = t50;

    // 0x1406af1e9: sub rdi, r8
    rdi = t51;

    // 0x1406af1ec: imul rdi, rsi
    rdi = v3733;

    // 0x1406af1ff: mov r10, rax
    r10 = v3684;

    // 0x1406af206: add rcx, qword ptr [rbp - 0x20]
    rcx = t52;

    // 0x1406af20a: sub rcx, r11
    rcx = t53;

    // 0x1406af20d: sub rcx, r8
    rcx = t54;

    // 0x1406af213: add r13, r8
    r13 = t55;

    // 0x1406af216: sub rcx, rdi
    rcx = t56;

    // 0x1406af219: add r13, rdi
    r13 = t57;

    // 0x1406af224: add r13, rcx
    r13 = v3814;

    // 0x1406af234: mov rax, r14
    rax = v3615;

    // 0x1406af257: add rdx, rcx
    rdx = v3889;

    // 0x1406af28f: mov rcx, r14
    rcx = v3615;

    // 0x1406af2a9: add rsi, rdx
    rsi = v3987;

    // 0x1406af2e8: mov rsi, r10
    rsi = v3762;

    // 0x1406af2eb: mov rdx, r14
    rdx = v3615;

    // 0x1406af318: mov rbx, rsi
    rbx = v4072;

    // 0x1406af33a: mov rdi, rcx
    rdi = v4152;

    // 0x1406af33d: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3053;

    // 0x1406af344: mov rax, rsi
    rax = v4162;

    // 0x1406af347: mov rcx, r10
    rcx = v4096;

    // 0x1406af351: add rdi, rdx
    rdi = v4160;

    // 0x1406af35b: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3001;

    // 0x1406af378: add rax, rsi
    rax = v4233;

    // 0x1406af37b: add rdi, rax
    rdi = v4244;

    // 0x1406af380: mov rax, qword ptr [rbp - 0xd8]
    rax = v3066;

    // 0x1406af38b: lea r11d, [rdi + rax]
    r11 = t58;

    // 0x1406af38f: mov rdx, rax
    rdx = v4262;

    // 0x1406af392: mov eax, r11d
    rax = t58;

    // 0x1406af395: sub r11d, ecx
    r11 = t58;

    // 0x1406af398: mov r14, rdx
    r14 = v4282;

    // 0x1406af39b: mov rsi, rdx
    rsi = v4282;

    // 0x1406af39e: shr r14, 0x16
    r14 = t59;

    // 0x1406af3a2: mov rcx, rdi
    rcx = v4252;

    // 0x1406af3c8: and eax, edx
    rax = t60;

    // 0x1406af3ca: and r11d, edx
    r11 = t61;

    // 0x1406af3cd: mov r9, rsi
    r9 = v4296;

    // 0x1406af3d0: mov rcx, rsi
    rcx = v4296;

    // 0x1406af3d3: shr r9, 0x17
    r9 = t62;

    // 0x1406af3d7: mov rsi, rdi
    rsi = v4252;

    // 0x1406af3e4: add esi, r9d
    rsi = t63;

    // 0x1406af3ec: seta bl
    rbx = t64;

    // 0x1406af400: add esi, ebx
    rsi = t65;

    // 0x1406af402: mov r8d, esi
    r8 = t65;

    // 0x1406af405: and r8d, edx
    r8 = t66;

    // 0x1406af408: sub esi, r14d
    rsi = t65;

    // 0x1406af40b: sub esi, r12d
    rsi = t65;

    // 0x1406af40e: and edx, esi
    rdx = t67;

    // 0x1406af410: shl rsi, 0x17
    rsi = t68;

    // 0x1406af414: or r11, rsi
    r11 = t69;

    // 0x1406af417: mov rsi, rcx
    rsi = v4374;

    // 0x1406af41a: shr rsi, 0x2d
    rsi = t70;

    // 0x1406af41e: mov rax, rdi
    rax = v4252;

    // 0x1406af427: mov rdi, rcx
    rdi = v4374;

    // 0x1406af42a: shr rdi, 0x2e
    rdi = t71;

    // 0x1406af437: seta cl
    rcx = t72;

    // 0x1406af43a: add r9d, ebx
    r9 = t73;

    // 0x1406af447: sete r10b
    r10 = t74;

    // 0x1406af44b: and r10d, ebx
    r10 = t75;

    // 0x1406af44e: or r10d, ecx
    r10 = t76;

    // 0x1406af460: mov r8, qword ptr [rbp - 0x68]
    r8 = v3663;

    // 0x1406af491: mov r8, qword ptr [rbp - 0x40]
    r8 = v3897;

    // 0x1406af495: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3935;

    // 0x1406af4b9: add eax, edi
    rax = t77;

    // 0x1406af4bb: add eax, r10d
    rax = t78;

    // 0x1406af4be: sub eax, edx
    rax = t78;

    // 0x1406af4ca: and rcx, r11
    rcx = t79;

    // 0x1406af4cd: shl rax, 0x2e
    rax = t80;

    // 0x1406af4d1: or rcx, rax
    rcx = t81;

    // 0x1406af4e2: xor r15, rdx
    r15 = t82;

    // 0x1406af4e5: imul r15, rdx
    r15 = t83;

    // 0x1406af4e9: mov rcx, r15
    rcx = v4800;

    // 0x1406af4ec: shr rcx, 0x3c
    rcx = t84;

    // 0x1406af4f0: mov rax, r15
    rax = v4800;

    // 0x1406af4f3: shr rax, 0x20
    rax = t85;

    // 0x1406af4f7: shr rax, cl
    rax = t86;

    // 0x1406af4fa: xor rax, r15
    rax = t87;

    // 0x1406af4fd: mov r9, rax
    r9 = v4829;

    // 0x1406af50a: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3122;

    // 0x1406af511: mov rdi, r8
    rdi = v4840;

    // 0x1406af514: xor rdi, rsi
    rdi = v4838;

    // 0x1406af51b: mov rcx, rdi
    rcx = v4851;

    // 0x1406af522: mov rax, rdi
    rax = v4851;

    // 0x1406af52c: imul r9, rdx
    r9 = t88;

    // 0x1406af530: xor r9, qword ptr [rbp - 0x48]
    r9 = t89;

    // 0x1406af534: mov r10, r9
    r10 = v4884;

    // 0x1406af54f: mov rsi, r8
    rsi = v4840;

    // 0x1406af552: xor rsi, rdx
    rsi = v4915;

    // 0x1406af559: mov rcx, rsi
    rcx = v4926;

    // 0x1406af560: mov rdi, rsi
    rdi = v4926;

    // 0x1406af57e: mov rsi, r8
    rsi = v4840;

    // 0x1406af581: mov r9, r8
    r9 = v4840;

    // 0x1406af584: xor rsi, rdx
    rsi = v4973;

    // 0x1406af58b: mov rcx, rsi
    rcx = v4986;

    // 0x1406af592: mov r8, rsi
    r8 = v4986;

    // 0x1406af5ca: add r8, r10
    r8 = t90;

    // 0x1406af5cd: imul r8, qword ptr [rbp - 0x38]
    r8 = t91;

    // 0x1406af5e4: mov rsi, r9
    rsi = v4977;

    // 0x1406af5e7: mov r10, r9
    r10 = v4977;

    // 0x1406af5ea: xor rsi, rdx
    rsi = v5081;

    // 0x1406af5f1: mov rcx, rsi
    rcx = v5094;

    // 0x1406af5f8: mov r9, rsi
    r9 = v5094;

    // 0x1406af623: mov r9, rcx
    r9 = v5155;

    // 0x1406af634: mov rdx, r10
    rdx = v5085;

    // 0x1406af637: xor rdx, rax
    rdx = v5175;

    // 0x1406af63e: mov rcx, rdx
    rcx = v5186;

    // 0x1406af645: mov rsi, rdx
    rsi = v5186;

    // 0x1406af660: mov rax, rsi
    rax = v5226;

    // 0x1406af663: sub rax, r8
    rax = t92;

    // 0x1406af670: add r10, rax
    r10 = t93;

    // 0x1406af681: mov r11, qword ptr [rbp - 0x30]
    r11 = v3105;

    // 0x1406af685: mov rsi, r11
    rsi = v5270;

    // 0x1406af688: xor rsi, rdx
    rsi = t94;

    // 0x1406af68b: imul rsi, rdx
    rsi = t95;

    // 0x1406af68f: mov rcx, rsi
    rcx = v5281;

    // 0x1406af692: shr rcx, 0x3c
    rcx = t96;

    // 0x1406af696: mov rax, rsi
    rax = v5281;

    // 0x1406af699: shr rax, 0x20
    rax = t97;

    // 0x1406af69d: shr rax, cl
    rax = t98;

    // 0x1406af6a0: add r10, r8
    r10 = v5061;

    // 0x1406af6a3: xor rax, rsi
    rax = t99;

    // 0x1406af6a6: imul rax, rdx
    rax = t100;

    // 0x1406af6b4: mov rsi, r11
    rsi = v5270;

    // 0x1406af6b7: xor rsi, rdx
    rsi = t101;

    // 0x1406af6ba: imul rsi, rdx
    rsi = t102;

    // 0x1406af6be: mov rcx, rsi
    rcx = v5340;

    // 0x1406af6c1: shr rcx, 0x3c
    rcx = t103;

    // 0x1406af6c5: mov rdi, rsi
    rdi = v5340;

    // 0x1406af6c8: shr rdi, 0x20
    rdi = t104;

    // 0x1406af6cc: shr rdi, cl
    rdi = t105;

    // 0x1406af6cf: xor rdi, rsi
    rdi = t106;

    // 0x1406af6d2: imul rdi, rdx
    rdi = t107;

    // 0x1406af6d6: xor rax, rdi
    rax = t108;

    // 0x1406af6e3: xor rdx, rax
    rdx = t109;

    // 0x1406af6f0: mov rsi, r11
    rsi = v5270;

    // 0x1406af6f3: xor rsi, rax
    rsi = t110;

    // 0x1406af6f6: imul rsi, rax
    rsi = t111;

    // 0x1406af6fa: mov rcx, rsi
    rcx = v5407;

    // 0x1406af6fd: shr rcx, 0x3c
    rcx = t112;

    // 0x1406af701: mov r8, rsi
    r8 = v5407;

    // 0x1406af704: shr r8, 0x20
    r8 = t113;

    // 0x1406af708: shr r8, cl
    r8 = t114;

    // 0x1406af70b: xor r8, rsi
    r8 = t115;

    // 0x1406af70e: imul r8, rax
    r8 = t116;

    // 0x1406af712: xor r8, rdi
    r8 = t117;

    // 0x1406af71f: xor rax, r8
    rax = t118;

    // 0x1406af722: mov r9, qword ptr [rbp - 8]
    r9 = v2822;

    // 0x1406af729: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2864;

    // 0x1406af73d: sub rsi, r10
    rsi = t119;

    // 0x1406af740: imul rsi, rcx
    rsi = v5489;

    // 0x1406af744: mov r14, rsi
    r14 = v5497;

    // 0x1406af747: or rax, rdx
    rax = t120;

    // 0x1406af74a: sete al
    rax = t121;

    // 0x1406af757: mov rsi, r11
    rsi = v5270;

    // 0x1406af75a: xor rsi, rdx
    rsi = t122;

    // 0x1406af75d: imul rsi, rdx
    rsi = t123;

    // 0x1406af761: mov rcx, rsi
    rcx = v5523;

    // 0x1406af764: shr rcx, 0x3c
    rcx = t124;

    // 0x1406af768: mov r8, rsi
    r8 = v5523;

    // 0x1406af76b: shr r8, 0x20
    r8 = t125;

    // 0x1406af76f: shr r8, cl
    r8 = t126;

    // 0x1406af772: xor r8, rsi
    r8 = t127;

    // 0x1406af775: imul r8, rdx
    r8 = t128;

    // 0x1406af779: mov rdx, rbx
    rdx = v5467;

    // 0x1406af77c: and dl, al
    rdx = t129;

    // 0x1406af77e: xor r8, rdi
    r8 = t130;

    // 0x1406af790: sete cl
    rcx = t131;

    // 0x1406af793: mov rsi, rcx
    rsi = v5596;

    // 0x1406af796: movzx eax, dl
    rax = t132;

    // 0x1406af7a3: mov r8, r11
    r8 = v5270;

    // 0x1406af7a6: xor r8, rdx
    r8 = t133;

    // 0x1406af7a9: imul r8, rdx
    r8 = t134;

    // 0x1406af7ad: mov rcx, r8
    rcx = v5615;

    // 0x1406af7b0: mov r11, r8
    r11 = v5615;

    // 0x1406af7b3: shr rcx, 0x3c
    rcx = t135;

    // 0x1406af7b7: shr r8, 0x20
    r8 = t136;

    // 0x1406af7bb: shr r8, cl
    r8 = t137;

    // 0x1406af7be: and esi, eax
    rsi = t138;

    // 0x1406af7c4: xor r8, r11
    r8 = t139;

    // 0x1406af7c7: imul r8, rdx
    r8 = t140;

    // 0x1406af7cb: xor r8, rdi
    r8 = t141;

    // 0x1406af7d5: mov rax, r8
    rax = v5674;

    // 0x1406af7d8: sub rax, r10
    rax = t142;

    // 0x1406af7e2: sub rax, r14
    rax = t143;

    // 0x1406af7ef: add rdi, rax
    rdi = t144;

    // 0x1406af7f2: imul rdi, rsi
    rdi = t145;

    // 0x1406af7f6: lea rax, [r14 + rdi]
    rax = t146;

    // 0x1406af801: add rax, r10
    rax = t147;

    // 0x1406af80e: sub r13, rax
    r13 = t148;

    // 0x1406af811: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3764;

    // 0x1406af82f: imul rax, qword ptr [rbp - 0xf0]
    rax = t149;

    // 0x1406af83c: mov r9d, eax
    r9 = t150;

    // 0x1406af83f: and r9d, ebx
    r9 = t151;

    // 0x1406af842: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4645;

    // 0x1406af849: lea ecx, [rdx + rax]
    rcx = t152;

    // 0x1406af84c: and ecx, ebx
    rcx = t153;

    // 0x1406af84e: mov r8, rdx
    r8 = v5813;

    // 0x1406af851: mov r15, rdx
    r15 = v5813;

    // 0x1406af858: mov r11, rax
    r11 = v5796;

    // 0x1406af85b: shr r11, 0x1d
    r11 = t154;

    // 0x1406af85f: mov r14d, r11d
    r14 = t155;

    // 0x1406af862: and r14d, ebx
    r14 = t156;

    // 0x1406af870: add r11d, r8d
    r11 = t157;

    // 0x1406af873: and ebx, r11d
    rbx = t158;

    // 0x1406af876: shl r11, 0x1d
    r11 = t159;

    // 0x1406af87a: or rcx, r11
    rcx = t160;

    // 0x1406af87d: mov r9, r15
    r9 = v5828;

    // 0x1406af884: shr rax, 0x3a
    rax = t161;

    // 0x1406af888: add al, r9b
    rax = v5922;

    // 0x1406af88e: seta bl
    rbx = t162;

    // 0x1406af89b: mov r11, qword ptr [rbp - 0x28]
    r11 = v3995;

    // 0x1406af89f: mov r14, qword ptr [rbp - 0x88]
    r14 = v4044;

    // 0x1406af8ba: add dl, al
    rdx = t163;

    // 0x1406af8c6: and r12, rcx
    r12 = t164;

    // 0x1406af8c9: movzx eax, dl
    rax = t165;

    // 0x1406af8cc: shl rax, 0x3a
    rax = t166;

    // 0x1406af8d0: or r12, rax
    r12 = t167;

    // 0x1406af8d3: mov rax, qword ptr [rbp - 0xd0]
    rax = v3647;

    // 0x1406af8da: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4096;

    // 0x1406af8eb: mov r11, r12
    r11 = v6015;

    // 0x1406af8ee: xor r11, r8
    r11 = t168;

    // 0x1406af8f1: imul r11, r8
    r11 = t169;

    // 0x1406af8f5: mov rcx, r11
    rcx = v6045;

    // 0x1406af8f8: shr rcx, 0x3c
    rcx = t170;

    // 0x1406af8fc: mov rdx, r11
    rdx = v6045;

    // 0x1406af8ff: shr rdx, 0x20
    rdx = t171;

    // 0x1406af903: shr rdx, cl
    rdx = t172;

    // 0x1406af906: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4133;

    // 0x1406af910: xor rdx, r11
    rdx = t173;

    // 0x1406af913: imul rdx, r8
    rdx = t174;

    // 0x1406af921: mov r11, r12
    r11 = v6015;

    // 0x1406af924: xor r11, r8
    r11 = t175;

    // 0x1406af927: imul r11, r8
    r11 = t176;

    // 0x1406af92b: mov rcx, r11
    rcx = v6107;

    // 0x1406af92e: shr rcx, 0x3c
    rcx = t177;

    // 0x1406af932: mov rax, r11
    rax = v6107;

    // 0x1406af935: shr rax, 0x20
    rax = t178;

    // 0x1406af939: shr rax, cl
    rax = t179;

    // 0x1406af93c: xor rax, r11
    rax = t180;

    // 0x1406af93f: imul rax, r8
    rax = t181;

    // 0x1406af943: xor rdx, rax
    rdx = t182;

    // 0x1406af950: xor r8, rdx
    r8 = t183;

    // 0x1406af95d: mov r11, r12
    r11 = v6015;

    // 0x1406af960: xor r11, rdx
    r11 = t184;

    // 0x1406af963: imul r11, rdx
    r11 = t185;

    // 0x1406af967: mov rcx, r11
    rcx = v6174;

    // 0x1406af96a: shr rcx, 0x3c
    rcx = t186;

    // 0x1406af96e: mov rbx, r11
    rbx = v6174;

    // 0x1406af971: shr rbx, 0x20
    rbx = t187;

    // 0x1406af975: shr rbx, cl
    rbx = t188;

    // 0x1406af978: xor rbx, r11
    rbx = t189;

    // 0x1406af97b: imul rbx, rdx
    rbx = t190;

    // 0x1406af97f: xor rbx, rax
    rbx = t191;

    // 0x1406af98c: xor rcx, rbx
    rcx = t192;

    // 0x1406af98f: or rcx, r8
    rcx = t193;

    // 0x1406af992: sete dl
    rdx = t194;

    // 0x1406af99f: mov r11, r12
    r11 = v6015;

    // 0x1406af9a2: xor r11, r8
    r11 = t195;

    // 0x1406af9a5: imul r11, r8
    r11 = t196;

    // 0x1406af9a9: mov rcx, r11
    rcx = v6250;

    // 0x1406af9ac: shr rcx, 0x3c
    rcx = t197;

    // 0x1406af9b0: mov rbx, r11
    rbx = v6250;

    // 0x1406af9b3: shr rbx, 0x20
    rbx = t198;

    // 0x1406af9b7: shr rbx, cl
    rbx = t199;

    // 0x1406af9ba: xor rbx, r11
    rbx = t200;

    // 0x1406af9bd: imul rbx, r8
    rbx = t201;

    // 0x1406af9c4: xor rbx, rax
    rbx = t202;

    // 0x1406af9d6: sete sil
    rsi = t203;

    // 0x1406af9e4: mov r11, r12
    r11 = v6015;

    // 0x1406af9e7: xor r11, r8
    r11 = t204;

    // 0x1406af9ea: imul r11, r8
    r11 = t205;

    // 0x1406af9ee: mov rcx, r11
    rcx = v6334;

    // 0x1406af9f1: shr rcx, 0x3c
    rcx = t206;

    // 0x1406af9f5: mov r14, r11
    r14 = v6334;

    // 0x1406af9f8: shr r14, 0x20
    r14 = t207;

    // 0x1406af9fc: shr r14, cl
    r14 = t208;

    // 0x1406afa08: xor r14, r11
    r14 = t209;

    // 0x1406afa0b: imul r14, r8
    r14 = t210;

    // 0x1406afa0f: xor r14, rax
    r14 = t211;

    // 0x1406afa19: mov rcx, r14
    rcx = v6394;

    // 0x1406afa1c: sub rcx, r10
    rcx = t212;

    // 0x1406afa1f: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v5501;

    // 0x1406afa26: sub rcx, rbx
    rcx = t213;

    // 0x1406afa29: sub rcx, rdi
    rcx = t214;

    // 0x1406afa2c: sub rcx, r13
    rcx = v6432;

    // 0x1406afa39: add rax, rcx
    rax = t215;

    // 0x1406afa46: mov r9, r15
    r9 = v5828;

    // 0x1406afa49: mov rdx, r15
    rdx = v5828;

    // 0x1406afa4c: xor rdx, r11
    rdx = v6458;

    // 0x1406afa53: mov rcx, rdx
    rcx = v6471;

    // 0x1406afa5a: mov r8, rdx
    r8 = v6471;

    // 0x1406afa71: xor r15, r14
    r15 = v6507;

    // 0x1406afa78: mov rcx, r15
    rcx = v6516;

    // 0x1406afa7f: mov rdx, r15
    rdx = v6516;

    // 0x1406afaa1: mov r14, r9
    r14 = v6460;

    // 0x1406afaa4: xor r14, r11
    r14 = v6567;

    // 0x1406afaab: mov rcx, r14
    rcx = v6578;

    // 0x1406afab2: mov r15, r14
    r15 = v6578;

    // 0x1406afaf9: mov r14, r9
    r14 = v6460;

    // 0x1406afafc: xor r14, r11
    r14 = v6663;

    // 0x1406afb03: mov rcx, r14
    rcx = v6674;

    // 0x1406afb0a: mov r15, r14
    r15 = v6674;

    // 0x1406afb3a: mov r14, rsi
    r14 = v6737;

    // 0x1406afb47: mov r11, r9
    r11 = v6460;

    // 0x1406afb4a: xor r11, r8
    r11 = v6746;

    // 0x1406afb51: mov rcx, r11
    rcx = v6757;

    // 0x1406afb58: mov rsi, r11
    rsi = v6757;

    // 0x1406afb70: mov rcx, rsi
    rcx = v6797;

    // 0x1406afb73: sub rcx, r10
    rcx = t216;

    // 0x1406afb76: sub rcx, rbx
    rcx = t217;

    // 0x1406afb79: sub rcx, rdi
    rcx = t218;

    // 0x1406afb7c: sub rcx, r13
    rcx = v6833;

    // 0x1406afb7f: sub rcx, rax
    rcx = v6841;

    // 0x1406afb8c: add rdx, rcx
    rdx = t219;

    // 0x1406afb8f: add r10, qword ptr [rbp - 0xa8]
    r10 = t220;

    // 0x1406afb96: add r10, qword ptr [rbp - 0x100]
    r10 = t221;

    // 0x1406afb9d: add r10, r13
    r10 = v6875;

    // 0x1406afba0: add r10, rax
    r10 = v6883;

    // 0x1406afba7: mov rbx, r14
    rbx = v6744;

    // 0x1406afbb4: add r10, rax
    r10 = t222;

    // 0x1406afbb7: add r10, rdx
    r10 = v6907;

    // 0x1406afbbe: mov rax, qword ptr [rbp - 8]
    rax = v2822;

    // 0x1406afbc7: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3157;

    // 0x1406afbce: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2805;

    // 0x1406afbd2: add rdx, rcx
    rdx = v6947;

    // 0x1406afbdd: mov r13, r14
    r13 = v6959;

    // 0x1406afbe0: mov r8, qword ptr [rbp - 0x18]
    r8 = v5645;

    // 0x1406afbe4: or r13, r8
    r13 = v6968;

    // 0x1406afbe7: imul r13, rdx
    r13 = t223;

    // 0x1406afbef: sub rax, r13
    rax = t224;

    // 0x1406afbf2: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6365;

    // 0x1406afbf6: mov rcx, rdi
    rcx = v6991;

    // 0x1406afbf9: mov r15, qword ptr [rbp - 0x30]
    r15 = v5777;

    // 0x1406afbfd: or rcx, r15
    rcx = v6995;

    // 0x1406afc15: mov rax, rdx
    rax = v6949;

    // 0x1406afc18: sub rax, r13
    rax = t225;

    // 0x1406afc1b: sub rax, rcx
    rax = v7020;

    // 0x1406afc1e: add r13, rsi
    r13 = v6977;

    // 0x1406afc21: mov r11, rsi
    r11 = v7010;

    // 0x1406afc28: add r13, rcx
    r13 = v7036;

    // 0x1406afc33: add r13, rax
    r13 = v7057;

    // 0x1406afc40: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2988;

    // 0x1406afc47: imul rcx, rsi
    rcx = t226;

    // 0x1406afc4b: mov r9, qword ptr [rbp - 0x48]
    r9 = v5155;

    // 0x1406afc4f: mov rdx, r9
    rdx = v7096;

    // 0x1406afc64: add rax, rcx
    rax = v7092;

    // 0x1406afc7f: mov rdx, rsi
    rdx = v7090;

    // 0x1406afc82: imul rdx, r10
    rdx = t227;

    // 0x1406afc89: imul r10, rsi
    r10 = t228;

    // 0x1406afc8d: add rdx, r11
    rdx = v7128;

    // 0x1406afc90: add rdx, rcx
    rdx = v7143;

    // 0x1406afc93: add r10, rcx
    r10 = v7139;

    // 0x1406afc96: mov r11, qword ptr [rbp - 0x40]
    r11 = v5469;

    // 0x1406afc9a: imul rdx, r11
    rdx = v7151;

    // 0x1406afc9e: add rax, rdx
    rax = t229;

    // 0x1406afca1: sub r10, rdx
    r10 = t230;

    // 0x1406afca4: or rdi, r8
    rdi = v6968;

    // 0x1406afca7: mov rdx, r15
    rdx = v6995;

    // 0x1406afcaa: or rdx, rbx
    rdx = v6903;

    // 0x1406afcad: or rdx, rdi
    rdx = v7189;

    // 0x1406afcb8: imul r10, rdx
    r10 = t231;

    // 0x1406afcbc: add r10, rax
    r10 = t232;

    // 0x1406afcc9: mov r8, qword ptr [rbp - 0x108]
    r8 = v4630;

    // 0x1406afcd0: mov rcx, r8
    rcx = v7248;

    // 0x1406afcd6: add rcx, rcx
    rcx = v7252;

    // 0x1406afcd9: add rax, r8
    rax = v7246;

    // 0x1406afcdc: mov rdx, rax
    rdx = v7267;

    // 0x1406afcdf: sub rax, rcx
    rax = v7267;

    // 0x1406afce2: mov rsi, r8
    rsi = v7248;

    // 0x1406afcf8: mov rcx, r8
    rcx = v7248;

    // 0x1406afd0a: mov rbx, r8
    rbx = v7326;

    // 0x1406afd2a: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4773;

    // 0x1406afd2e: mov rbx, qword ptr [rbp - 0x110]
    rbx = v4186;

    // 0x1406afd69: mov rdx, r11
    rdx = v7167;

    // 0x1406afd6c: or rdx, r15
    rdx = v7442;

    // 0x1406afd6f: or rdx, r9
    rdx = v7444;

    // 0x1406afd72: or rdx, qword ptr [rbp - 0x38]
    rdx = t233;

    // 0x1406afd76: or rdx, rdi
    rdx = t234;

    // 0x1406afd80: mov r8, qword ptr [rbp - 0x10]
    r8 = v6903;

    // 0x1406afd84: or rdx, r8
    rdx = v7465;

    // 0x1406afd8e: imul rbx, rdx
    rbx = t235;

    // 0x1406afd92: add rbx, rax
    rbx = t236;

    // 0x1406afd95: or r14, r15
    r14 = v6995;

    // 0x1406afd9c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5645;

    // 0x1406afda0: or rsi, r14
    rsi = v7533;

    // 0x1406afda3: mov rax, qword ptr [rbp - 0x128]
    rax = v3014;

    // 0x1406afdaa: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3157;

    // 0x1406afdb1: lea rcx, [rdi + rax]
    rcx = v7542;

    // 0x1406afdb5: imul rsi, rcx
    rsi = t237;

    // 0x1406afdc3: imul rcx, rax
    rcx = t238;

    // 0x1406afdd1: imul rdx, rax
    rdx = t239;

    // 0x1406afdd5: add rcx, rdi
    rcx = v7554;

    // 0x1406afdd8: add rdx, rdi
    rdx = v7560;

    // 0x1406afddb: sub rcx, rsi
    rcx = t240;

    // 0x1406afde3: sub rdx, rsi
    rdx = t241;

    // 0x1406afde6: sub rdx, rcx
    rdx = v7592;

    // 0x1406afde9: add rsi, qword ptr [rbp - 0x20]
    rsi = v7548;

    // 0x1406afded: add rsi, rcx
    rsi = v7608;

    // 0x1406afdf4: add rsi, rdx
    rsi = v7616;

    // 0x1406afdf7: mov rcx, qword ptr [rbp - 8]
    rcx = v2822;

    // 0x1406afe01: mov rax, qword ptr [rbp - 0x70]
    rax = v3027;

    // 0x1406afe05: imul edi, eax, 0x3c4080c9
    rdi = t242;

    // 0x1406afe0b: add ecx, edi
    rcx = t243;

    // 0x1406afe0d: add ecx, 0x475678a7
    rcx = t244;

    // 0x1406afe1d: imul r8, rcx
    r8 = t245;

    // 0x1406afe2b: mov r15, r12
    r15 = v6015;

    // 0x1406afe2e: xor r15, r11
    r15 = t246;

    // 0x1406afe31: imul r15, r11
    r15 = t247;

    // 0x1406afe35: mov rcx, r15
    rcx = v7687;

    // 0x1406afe38: shr rcx, 0x3c
    rcx = t248;

    // 0x1406afe3c: mov r14, r15
    r14 = v7687;

    // 0x1406afe3f: shr r14, 0x20
    r14 = t249;

    // 0x1406afe43: shr r14, cl
    r14 = t250;

    // 0x1406afe46: xor r15d, r14d
    r15 = t251;

    // 0x1406afe53: xor r12, r14
    r12 = t252;

    // 0x1406afe56: imul r12, r14
    r12 = t253;

    // 0x1406afe5a: mov rcx, r12
    rcx = v7733;

    // 0x1406afe5d: shr rcx, 0x3c
    rcx = t254;

    // 0x1406afe61: mov r9, r12
    r9 = v7733;

    // 0x1406afe64: shr r9, 0x20
    r9 = t255;

    // 0x1406afe68: shr r9, cl
    r9 = t256;

    // 0x1406afe6b: imul r11d, r15d
    r11 = t257;

    // 0x1406afe6f: xor r12d, r9d
    r12 = t258;

    // 0x1406afe72: imul r14d, r12d
    r14 = t259;

    // 0x1406afe76: xor r14d, r11d
    r14 = t260;

    // 0x1406afe79: sub r8, rax
    r8 = t261;

    // 0x1406afe87: mov r12d, edi
    r12 = t242;

    // 0x1406afe8a: and r12d, r11d
    r12 = t262;

    // 0x1406afe8d: xor r14d, 0xb720a43f
    r14 = t263;

    // 0x1406afe94: lea eax, [r14 + rdi]
    rax = t264;

    // 0x1406afe98: add eax, 0x4ca46037
    rax = t265;

    // 0x1406afe9d: mov r9d, r14d
    r9 = t263;

    // 0x1406afea0: add r9d, 0x4ca46037
    r9 = t266;

    // 0x1406afea7: and eax, r11d
    rax = t267;

    // 0x1406afeaa: mov ecx, edi
    rcx = t242;

    // 0x1406afeac: shr ecx, 0xb
    rcx = t268;

    // 0x1406afeaf: mov edx, ecx
    rdx = t268;

    // 0x1406afeb1: and edx, r11d
    rdx = t269;

    // 0x1406afeb4: mov r15d, r9d
    r15 = t266;

    // 0x1406afeb7: shr r15d, 0xb
    r15 = t270;

    // 0x1406afec2: seta r14b
    r14 = t271;

    // 0x1406afec6: add r15d, r14d
    r15 = t272;

    // 0x1406afec9: add ecx, r15d
    rcx = t273;

    // 0x1406afecc: and r11d, ecx
    r11 = t274;

    // 0x1406afecf: shl ecx, 0xb
    rcx = t275;

    // 0x1406afed2: or ecx, eax
    rcx = t276;

    // 0x1406afed4: shr edi, 0x16
    rdi = t277;

    // 0x1406afed7: shr r9d, 0x16
    r9 = t278;

    // 0x1406afedb: add r9d, edi
    r9 = t279;

    // 0x1406afee4: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2673;

    // 0x1406afeeb: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6915;

    // 0x1406afefe: seta al
    rax = t280;

    // 0x1406aff05: mov r13, rdx
    r13 = v7980;

    // 0x1406aff11: sete dl
    rdx = t281;

    // 0x1406aff14: and edx, r14d
    rdx = t282;

    // 0x1406aff17: or edx, eax
    rdx = t283;

    // 0x1406aff19: add edx, r9d
    rdx = t284;

    // 0x1406aff1c: shl edx, 0x16
    rdx = t285;

    // 0x1406aff1f: and ecx, 0x3fffff
    rcx = t286;

    // 0x1406aff25: or ecx, edx
    rcx = t287;

    // 0x1406aff31: imul rax, rcx
    rax = t288;

    // 0x1406aff3f: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3027;

    // 0x1406aff43: imul rcx, rdx
    rcx = t289;

    // 0x1406aff47: add rdx, r8
    rdx = v8116;

    // 0x1406aff4a: sub rcx, r8
    rcx = v8118;

    // 0x1406aff4d: sub rax, rdx
    rax = t290;

    // 0x1406aff50: mov r12, qword ptr [rbp - 0x28]
    r12 = v6365;

    // 0x1406aff58: add rdx, rax
    rdx = v8122;

    // 0x1406aff5b: sub rcx, rax
    rcx = v8130;

    // 0x1406aff5e: mov r14, qword ptr [rbp - 0x10]
    r14 = v6903;

    // 0x1406aff66: add rcx, rdx
    rcx = v8152;

    // 0x1406aff7e: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3647;

    // 0x1406aff9f: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3040;

    // 0x1406affa6: mov rdx, rsi
    rdx = v8224;

    // 0x1406affa9: imul rdx, rax
    rdx = t291;

    // 0x1406affad: add rcx, rdx
    rcx = t292;

    // 0x1406affba: imul rdx, rsi
    rdx = t293;

    // 0x1406affc1: imul rax, rsi
    rax = t294;

    // 0x1406affc5: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5469;

    // 0x1406affc9: imul rcx, rbx
    rcx = v8232;

    // 0x1406affcd: add rdx, rcx
    rdx = t295;

    // 0x1406affd0: sub rax, rcx
    rax = t296;

    // 0x1406affd3: mov r10, qword ptr [rbp - 0x78]
    r10 = v7205;

    // 0x1406affd7: imul rax, r10
    rax = t297;

    // 0x1406affdb: add rax, rdx
    rax = t298;

    // 0x1406affef: add r15, qword ptr [rbp - 0x120]
    r15 = t299;

    // 0x1406afff6: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3053;

    // 0x1406afffd: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4645;

    // 0x1406b0004: sub rcx, rsi
    rcx = v8314;

    // 0x1406b0007: mov rax, qword ptr [rbp - 0x38]
    rax = v3589;

    // 0x1406b000b: imul r15, rax
    r15 = t300;

    // 0x1406b0019: imul r8, rax
    r8 = t301;

    // 0x1406b0027: imul rdx, rax
    rdx = t302;

    // 0x1406b002b: mov r9, qword ptr [rbp - 0x48]
    r9 = v5155;

    // 0x1406b002f: or rax, r9
    rax = v8326;

    // 0x1406b0036: add rsi, rax
    rsi = v8353;

    // 0x1406b0039: sub rcx, rax
    rcx = v8318;

    // 0x1406b003c: mov rax, rcx
    rax = v8365;

    // 0x1406b003f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4773;

    // 0x1406b0043: sub rcx, rsi
    rcx = v8375;

    // 0x1406b0046: imul rcx, rbx
    rcx = v8377;

    // 0x1406b004a: add rsi, rcx
    rsi = v8385;

    // 0x1406b004d: sub rax, rcx
    rax = t303;

    // 0x1406b0050: imul rax, r10
    rax = t304;

    // 0x1406b0054: add rax, rsi
    rax = t305;

    // 0x1406b0076: add rsi, qword ptr [rbp - 0x138]
    rsi = t306;

    // 0x1406b007d: imul rsi, qword ptr [rbp - 0x90]
    rsi = t307;

    // 0x1406b0092: add rdi, rsi
    rdi = t308;

    // 0x1406b00a6: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3066;

    // 0x1406b00ad: imul rax, rsi
    rax = t309;

    // 0x1406b00b1: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3122;

    // 0x1406b00b8: sub rsi, rcx
    rsi = v8479;

    // 0x1406b00bb: imul rsi, qword ptr [rbp - 0x98]
    rsi = t310;

    // 0x1406b00c3: sub rax, rcx
    rax = v8481;

    // 0x1406b00c6: sub rax, rsi
    rax = t311;

    // 0x1406b00cd: add rax, rsi
    rax = v8495;

    // 0x1406b00d0: add rax, rcx
    rax = v8519;

    // 0x1406b00da: mov rax, qword ptr [rbp - 0xa8]
    rax = v2792;

    // 0x1406b00e1: add rax, r15
    rax = t312;

    // 0x1406b00f2: sub rdi, rax
    rdi = t313;

    // 0x1406b00f9: mov rcx, r9
    rcx = v8344;

    // 0x1406b00fc: add r15, rdi
    r15 = v8328;

    // 0x1406b00ff: mov rax, qword ptr [rbp - 0x118]
    rax = v5674;

    // 0x1406b0106: sub rax, r15
    rax = t314;

    // 0x1406b0113: add r10, rax
    r10 = t315;

    // 0x1406b0116: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5645;

    // 0x1406b011a: imul r10, rsi
    r10 = t316;

    // 0x1406b011e: mov r9, r15
    r9 = v8583;

    // 0x1406b012f: sub r13, r15
    r13 = t317;

    // 0x1406b0132: sub r13, r10
    r13 = t318;

    // 0x1406b0135: mov r15, qword ptr [rbp - 0x30]
    r15 = v5777;

    // 0x1406b013d: mov rax, qword ptr [rbp - 0x88]
    rax = v6394;

    // 0x1406b0144: sub rax, r9
    rax = t319;

    // 0x1406b0147: sub rax, r10
    rax = t320;

    // 0x1406b014a: sub rax, r13
    rax = v8664;

    // 0x1406b0157: add r9, rax
    r9 = t321;

    // 0x1406b0164: add r14, rdx
    r14 = t322;

    // 0x1406b016b: sub rdx, r14
    rdx = v8340;

    // 0x1406b0178: add r11, rdx
    r11 = t323;

    // 0x1406b017b: imul r11, rbx
    r11 = v8714;

    // 0x1406b017f: sub rdx, r11
    rdx = t324;

    // 0x1406b018c: add rbx, rdx
    rbx = t325;

    // 0x1406b018f: imul rbx, rsi
    rbx = t326;

    // 0x1406b0193: sub rdx, rbx
    rdx = t327;

    // 0x1406b01a0: add rax, rdx
    rax = t328;

    // 0x1406b01a3: add rax, 0x9018
    rax = t329;

    // 0x1406b01b5: sub rdx, rax
    rdx = v8748;

    // 0x1406b01c2: add rsi, rdx
    rsi = t330;

    // 0x1406b01c9: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3079;

    // 0x1406b01e2: add rax, r15
    rax = v8815;

    // 0x1406b01ef: imul rcx, r15
    rcx = t331;

    // 0x1406b0201: add r15, rcx
    r15 = v8837;

    // 0x1406b0204: mov r12, qword ptr [rbp - 0x10]
    r12 = v6903;

    // 0x1406b020c: add r15, rax
    r15 = v8827;

    // 0x1406b020f: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2673;

    // 0x1406b0227: mov r15, qword ptr [rbp - 0x148]
    r15 = v3092;

    // 0x1406b0236: add rax, r15
    rax = v8884;

    // 0x1406b0240: mov rax, qword ptr [rbp - 0x58]
    rax = v7515;

    // 0x1406b0244: or rax, r12
    rax = v8855;

    // 0x1406b0247: mov r15, r12
    r15 = v8855;

    // 0x1406b024a: or rax, qword ptr [rbp - 0x60]
    rax = v7189;

    // 0x1406b024e: imul rax, qword ptr [rbp - 0x140]
    rax = t332;

    // 0x1406b0256: add rax, qword ptr [rbp - 0x20]
    rax = v8931;

    // 0x1406b025a: mov r12, rcx
    r12 = v8869;

    // 0x1406b0264: mov rax, qword ptr [rbp - 0x80]
    rax = v6797;

    // 0x1406b0268: sub rax, qword ptr [rbp - 0x70]
    rax = t333;

    // 0x1406b026c: sub rax, r10
    rax = t334;

    // 0x1406b026f: sub rax, r13
    rax = v8966;

    // 0x1406b0272: sub rax, r9
    rax = v8974;

    // 0x1406b0275: mov rcx, rax
    rcx = v8982;

    // 0x1406b0282: add rax, rcx
    rax = t335;

    // 0x1406b0285: add rdi, qword ptr [rbp - 8]
    rdi = v8548;

    // 0x1406b0289: add rdi, r10
    rdi = t336;

    // 0x1406b028c: add rdi, r13
    rdi = v9010;

    // 0x1406b028f: add rdi, r9
    rdi = v9018;

    // 0x1406b029c: add rcx, rdi
    rcx = t337;

    // 0x1406b02a3: add rcx, rax
    rcx = v9036;

    // 0x1406b02ce: sub rdx, rsi
    rdx = v8793;

    // 0x1406b02db: add rax, rdx
    rax = t338;

    // 0x1406b02e2: add r8, qword ptr [rbp - 0xe8]
    r8 = t339;

    // 0x1406b02e9: add r8, r14
    r8 = v9118;

    // 0x1406b02ec: add r8, r11
    r8 = t340;

    // 0x1406b02ef: add r8, rbx
    r8 = t341;

    // 0x1406b02f2: add r8, qword ptr [rbp - 0x38]
    r8 = v9142;

    // 0x1406b02f6: add r8, rsi
    r8 = v9150;

    // 0x1406b02f9: add r8, rax
    r8 = v9158;

    // 0x1406b02fc: add r8, qword ptr [rbp - 0x50]
    r8 = t342;

    // 0x1406b030a: add rax, r8
    rax = t343;

    // 0x1406b0314: pop rbp
    rbp = v2057;

    // 0x14043c416: mov rsp, r12
    rsp = v8943;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7080;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7238;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7507;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7628;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8174;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8285;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8409;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8458;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8527;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8861;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8894;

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
    rdx = v8935;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043c426: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t344;
    *(uint8_t*)0x7fff001fee4e = t345;
    *(uint8_t*)0x7fff001fee4d = t346;
    *(uint8_t*)0x7fff001fee4c = t347;
    *(uint8_t*)0x7fff001fee4b = t348;
    *(uint8_t*)0x7fff001fee4a = t349;
    *(uint8_t*)0x7fff001fee49 = t350;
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
    *(uint8_t*)0x7fff001fee77 = t351;
    *(uint8_t*)0x7fff001fee76 = t352;
    *(uint8_t*)0x7fff001fee75 = t353;
    *(uint8_t*)0x7fff001fee74 = t354;
    *(uint8_t*)0x7fff001fee73 = t355;
    *(uint8_t*)0x7fff001fee72 = t356;
    *(uint8_t*)0x7fff001fee71 = t357;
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
    *(uint8_t*)0x7fff001fee97 = t358;
    *(uint8_t*)0x7fff001fee96 = t359;
    *(uint8_t*)0x7fff001fee95 = t360;
    *(uint8_t*)0x7fff001fee94 = t361;
    *(uint8_t*)0x7fff001fee93 = t362;
    *(uint8_t*)0x7fff001fee92 = t363;
    *(uint8_t*)0x7fff001fee91 = t364;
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
    *(uint8_t*)0x7fff001feecf = t365;
    *(uint8_t*)0x7fff001feece = t366;
    *(uint8_t*)0x7fff001feecd = t367;
    *(uint8_t*)0x7fff001feecc = t368;
    *(uint8_t*)0x7fff001feecb = t369;
    *(uint8_t*)0x7fff001feeca = t370;
    *(uint8_t*)0x7fff001feec9 = t371;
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
    *(uint8_t*)0x7fff001fee27 = t372;
    *(uint8_t*)0x7fff001fee26 = t373;
    *(uint8_t*)0x7fff001fee25 = t374;
    *(uint8_t*)0x7fff001fee24 = t375;
    *(uint8_t*)0x7fff001fee23 = t376;
    *(uint8_t*)0x7fff001fee22 = t377;
    *(uint8_t*)0x7fff001fee21 = t378;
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
    *(uint8_t*)0x7fff001fef2f = t379;
    *(uint8_t*)0x7fff001fef2e = t380;
    *(uint8_t*)0x7fff001fef2d = t381;
    *(uint8_t*)0x7fff001fef2c = t382;
    *(uint8_t*)0x7fff001fef2b = t383;
    *(uint8_t*)0x7fff001fef2a = t384;
    *(uint8_t*)0x7fff001fef29 = t385;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t386;
    *(uint8_t*)0x7fff001fef3e = t387;
    *(uint8_t*)0x7fff001fef3d = t388;
    *(uint8_t*)0x7fff001fef3c = t389;
    *(uint8_t*)0x7fff001fef3b = t390;
    *(uint8_t*)0x7fff001fef3a = t391;
    *(uint8_t*)0x7fff001fef39 = t392;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t393;
    *(uint8_t*)0x7fff001fef46 = t394;
    *(uint8_t*)0x7fff001fef45 = t395;
    *(uint8_t*)0x7fff001fef44 = t396;
    *(uint8_t*)0x7fff001fef43 = t397;
    *(uint8_t*)0x7fff001fef42 = t398;
    *(uint8_t*)0x7fff001fef41 = t399;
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
    *(uint8_t*)0x7fff001fef67 = t400;
    *(uint8_t*)0x7fff001fef66 = t401;
    *(uint8_t*)0x7fff001fef65 = t402;
    *(uint8_t*)0x7fff001fef64 = t403;
    *(uint8_t*)0x7fff001fef63 = t404;
    *(uint8_t*)0x7fff001fef62 = t405;
    *(uint8_t*)0x7fff001fef61 = t406;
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
    *(uint8_t*)0x7fff001fef97 = t407;
    *(uint8_t*)0x7fff001fef96 = t408;
    *(uint8_t*)0x7fff001fef95 = t409;
    *(uint8_t*)0x7fff001fef94 = t410;
    *(uint8_t*)0x7fff001fef93 = t411;
    *(uint8_t*)0x7fff001fef92 = t412;
    *(uint8_t*)0x7fff001fef91 = t413;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t414;
    *(uint8_t*)0x7fff001fef9e = t415;
    *(uint8_t*)0x7fff001fef9d = t416;
    *(uint8_t*)0x7fff001fef9c = t417;
    *(uint8_t*)0x7fff001fef9b = t418;
    *(uint8_t*)0x7fff001fef9a = t419;
    *(uint8_t*)0x7fff001fef99 = t420;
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
    *(uint8_t*)0x7fff001fefb7 = t421;
    *(uint8_t*)0x7fff001fefb6 = t422;
    *(uint8_t*)0x7fff001fefb5 = t423;
    *(uint8_t*)0x7fff001fefb4 = t424;
    *(uint8_t*)0x7fff001fefb3 = t425;
    *(uint8_t*)0x7fff001fefb2 = t426;
    *(uint8_t*)0x7fff001fefb1 = t427;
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

    // 0x1403c65f0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142358cfa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142358d0b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1406aee83: push rbp
    *(uint8_t*)0x7fff001fee37 = t400;
    *(uint8_t*)0x7fff001fee36 = t401;
    *(uint8_t*)0x7fff001fee35 = t402;
    *(uint8_t*)0x7fff001fee34 = t403;
    *(uint8_t*)0x7fff001fee33 = t404;
    *(uint8_t*)0x7fff001fee32 = t405;
    *(uint8_t*)0x7fff001fee31 = t406;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406aee92: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xe8;
    *(uint8_t*)0x7fff001fed8e = 0xd8;
    *(uint8_t*)0x7fff001fed8d = 0x7b;
    *(uint8_t*)0x7fff001fed8c = 0x3c;
    *(uint8_t*)0x7fff001fed8b = 0xf1;
    *(uint8_t*)0x7fff001fed8a = 0xc0;
    *(uint8_t*)0x7fff001fed89 = 0x92;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x1406aee9e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t428;
    *(uint8_t*)0x7fff001fee16 = t429;
    *(uint8_t*)0x7fff001fee15 = t430;
    *(uint8_t*)0x7fff001fee14 = t431;
    *(uint8_t*)0x7fff001fee13 = t432;
    *(uint8_t*)0x7fff001fee12 = t433;
    *(uint8_t*)0x7fff001fee11 = t434;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x1406aeed1: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7a39c99c1aa27b;

    // 0x1406aeee4: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7a39c99c1aa27c;

    // 0x1406aeeee: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2864;

    // 0x1406aeef9: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v2820;

    // 0x1406aef59: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t435;
    *(uint8_t*)0x7fff001fecfe = t436;
    *(uint8_t*)0x7fff001fecfd = t437;
    *(uint8_t*)0x7fff001fecfc = t438;
    *(uint8_t*)0x7fff001fecfb = t439;
    *(uint8_t*)0x7fff001fecfa = t440;
    *(uint8_t*)0x7fff001fecf9 = t441;
    *(uint64_t*)0x7fff001fecf8 = v2969;

    // 0x1406aef65: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t442;
    *(uint8_t*)0x7fff001fed9e = t443;
    *(uint8_t*)0x7fff001fed9d = t444;
    *(uint8_t*)0x7fff001fed9c = t445;
    *(uint8_t*)0x7fff001fed9b = t446;
    *(uint8_t*)0x7fff001fed9a = t447;
    *(uint8_t*)0x7fff001fed99 = t448;
    *(uint64_t*)0x7fff001fed98 = v2988;

    // 0x1406aef71: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3001;

    // 0x1406aef7a: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t449;
    *(uint8_t*)0x7fff001fed0e = t450;
    *(uint8_t*)0x7fff001fed0d = t451;
    *(uint8_t*)0x7fff001fed0c = t452;
    *(uint8_t*)0x7fff001fed0b = t453;
    *(uint8_t*)0x7fff001fed0a = t454;
    *(uint8_t*)0x7fff001fed09 = t455;
    *(uint64_t*)0x7fff001fed08 = v3014;

    // 0x1406aef89: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t456;
    *(uint8_t*)0x7fff001fedc6 = t457;
    *(uint8_t*)0x7fff001fedc5 = t458;
    *(uint8_t*)0x7fff001fedc4 = t459;
    *(uint8_t*)0x7fff001fedc3 = t460;
    *(uint8_t*)0x7fff001fedc2 = t461;
    *(uint8_t*)0x7fff001fedc1 = t462;
    *(uint64_t*)0x7fff001fedc0 = v3027;

    // 0x1406aef95: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t463;
    *(uint8_t*)0x7fff001fed06 = t464;
    *(uint8_t*)0x7fff001fed05 = t465;
    *(uint8_t*)0x7fff001fed04 = t466;
    *(uint8_t*)0x7fff001fed03 = t467;
    *(uint8_t*)0x7fff001fed02 = t468;
    *(uint8_t*)0x7fff001fed01 = t469;
    *(uint64_t*)0x7fff001fed00 = v3040;

    // 0x1406aefa4: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3053;

    // 0x1406aefb3: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t470;
    *(uint8_t*)0x7fff001fed5e = t471;
    *(uint8_t*)0x7fff001fed5d = t472;
    *(uint8_t*)0x7fff001fed5c = t473;
    *(uint8_t*)0x7fff001fed5b = t474;
    *(uint8_t*)0x7fff001fed5a = t475;
    *(uint8_t*)0x7fff001fed59 = t476;
    *(uint64_t*)0x7fff001fed58 = v3066;

    // 0x1406aefc2: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t477;
    *(uint8_t*)0x7fff001fed46 = t478;
    *(uint8_t*)0x7fff001fed45 = t479;
    *(uint8_t*)0x7fff001fed44 = t480;
    *(uint8_t*)0x7fff001fed43 = t481;
    *(uint8_t*)0x7fff001fed42 = t482;
    *(uint8_t*)0x7fff001fed41 = t483;
    *(uint64_t*)0x7fff001fed40 = v3079;

    // 0x1406aefd1: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3092;

    // 0x1406aefe0: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t484;
    *(uint8_t*)0x7fff001fee06 = t485;
    *(uint8_t*)0x7fff001fee05 = t486;
    *(uint8_t*)0x7fff001fee04 = t487;
    *(uint8_t*)0x7fff001fee03 = t488;
    *(uint8_t*)0x7fff001fee02 = t489;
    *(uint8_t*)0x7fff001fee01 = t490;
    *(uint64_t*)0x7fff001fee00 = v3105;

    // 0x1406af004: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2822;

    // 0x1406af00b: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3137;

    // 0x1406af01f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3157;

    // 0x1406af029: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t491;
    *(uint8_t*)0x7fff001fecf6 = t492;
    *(uint8_t*)0x7fff001fecf5 = t493;
    *(uint8_t*)0x7fff001fecf4 = t494;
    *(uint8_t*)0x7fff001fecf3 = t495;
    *(uint8_t*)0x7fff001fecf2 = t496;
    *(uint8_t*)0x7fff001fecf1 = t497;
    *(uint64_t*)0x7fff001fecf0 = v3176;

    // 0x1406af068: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3122;

    // 0x1406af081: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406af084: adc r15d, r10d
    *(bytes<0>*)<sym> = t498;

    // 0x1406af125: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t499;
    *(uint8_t*)0x7fff001fedee = t500;
    *(uint8_t*)0x7fff001feded = t501;
    *(uint8_t*)0x7fff001fedec = t502;
    *(uint8_t*)0x7fff001fedeb = t503;
    *(uint8_t*)0x7fff001fedea = t504;
    *(uint8_t*)0x7fff001fede9 = t505;
    *(uint64_t*)0x7fff001fede8 = v3402;

    // 0x1406af177: cmp r14, rcx
    *(bytes<0>*)<sym> = t506;

    // 0x1406af182: and ecx, ebx
    *(bytes<0>*)<sym> = t507;

    // 0x1406af18b: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t508;
    *(uint8_t*)0x7fff001fedfe = t509;
    *(uint8_t*)0x7fff001fedfd = t510;
    *(uint8_t*)0x7fff001fedfc = t511;
    *(uint8_t*)0x7fff001fedfb = t512;
    *(uint8_t*)0x7fff001fedfa = t513;
    *(uint8_t*)0x7fff001fedf9 = t514;
    *(uint64_t*)0x7fff001fedf8 = v3589;

    // 0x1406af1b3: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t515;
    *(uint8_t*)0x7fff001fedce = t516;
    *(uint8_t*)0x7fff001fedcd = t517;
    *(uint8_t*)0x7fff001fedcc = t518;
    *(uint8_t*)0x7fff001fedcb = t519;
    *(uint8_t*)0x7fff001fedca = t520;
    *(uint8_t*)0x7fff001fedc9 = t521;
    *(uint64_t*)0x7fff001fedc8 = v3663;

    // 0x1406af1fc: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xedcd464760a08b18;

    // 0x1406af21c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3764;

    // 0x1406af25a: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3897;

    // 0x1406af27b: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3935;

    // 0x1406af2ac: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3995;

    // 0x1406af2ca: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v3647;

    // 0x1406af2d4: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4044;

    // 0x1406af32f: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4133;

    // 0x1406af34a: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v4096;

    // 0x1406af354: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0xc3;
    *(uint8_t*)0x7fff001fed26 = 0xda;
    *(uint8_t*)0x7fff001fed25 = 0x8a;
    *(uint8_t*)0x7fff001fed24 = 0x1b;
    *(uint8_t*)0x7fff001fed23 = 0xd6;
    *(uint8_t*)0x7fff001fed22 = 0x55;
    *(uint8_t*)0x7fff001fed21 = 0xb0;
    *(uint64_t*)0x7fff001fed20 = v4186;

    // 0x1406af38b: lea r11d, [rdi + rax]
    *(bytes<0>*)<sym> = t522;

    // 0x1406af3ba: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1406af3c8: and eax, edx
    *(bytes<0>*)<sym> = t523;

    // 0x1406af3ca: and r11d, edx
    *(bytes<0>*)<sym> = t523;

    // 0x1406af3e4: add esi, r9d
    *(bytes<0>*)<sym> = t524;

    // 0x1406af3e9: cmp r8d, eax
    *(bytes<0>*)<sym> = t525;

    // 0x1406af3ef: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1406af3f9: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406af400: add esi, ebx
    *(bytes<0>*)<sym> = t526;

    // 0x1406af405: and r8d, edx
    *(bytes<0>*)<sym> = t527;

    // 0x1406af40e: and edx, esi
    *(bytes<0>*)<sym> = t528;

    // 0x1406af434: cmp r10d, r8d
    *(bytes<0>*)<sym> = t529;

    // 0x1406af43a: add r9d, ebx
    *(bytes<0>*)<sym> = t530;

    // 0x1406af440: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t531;

    // 0x1406af44b: and r10d, ebx
    *(bytes<0>*)<sym> = t532;

    // 0x1406af44e: or r10d, ecx
    *(bytes<0>*)<sym> = t533;

    // 0x1406af453: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406af468: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4630;

    // 0x1406af47d: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4645;

    // 0x1406af49c: mov qword ptr [rdx + r8], r9
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf0;
    *(uint64_t*)0x7fff001ff030 = v4664;

    // 0x1406af4a8: test r14d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406af4b9: add eax, edi
    *(bytes<0>*)<sym> = t534;

    // 0x1406af4bb: add eax, r10d
    *(bytes<0>*)<sym> = t535;

    // 0x1406af4d4: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t536;
    *(uint8_t*)0x7fff001fedce = t537;
    *(uint8_t*)0x7fff001fedcd = t538;
    *(uint8_t*)0x7fff001fedcc = t539;
    *(uint8_t*)0x7fff001fedcb = t540;
    *(uint8_t*)0x7fff001fedca = t541;
    *(uint8_t*)0x7fff001fedc9 = t542;
    *(uint64_t*)0x7fff001fedc8 = v4773;

    // 0x1406af537: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t543;
    *(uint8_t*)0x7fff001fed16 = t544;
    *(uint8_t*)0x7fff001fed15 = t545;
    *(uint8_t*)0x7fff001fed14 = t546;
    *(uint8_t*)0x7fff001fed13 = t547;
    *(uint8_t*)0x7fff001fed12 = t548;
    *(uint8_t*)0x7fff001fed11 = t549;
    *(uint64_t*)0x7fff001fed10 = v4884;

    // 0x1406af616: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x96bd3fd5156383d3;

    // 0x1406af626: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5155;

    // 0x1406af659: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0xbc;
    *(uint8_t*)0x7fff001fed96 = 0x1d;
    *(uint8_t*)0x7fff001fed95 = 0x5c;
    *(uint8_t*)0x7fff001fed94 = 0x72;
    *(uint8_t*)0x7fff001fed93 = 0x3f;
    *(uint8_t*)0x7fff001fed92 = 0xae;
    *(uint8_t*)0x7fff001fed91 = 0x10;
    *(uint64_t*)0x7fff001fed90 = v5226;

    // 0x1406af72f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5469;

    // 0x1406af78d: cmp r8, rax
    *(bytes<0>*)<sym> = t550;

    // 0x1406af796: movzx eax, dl
    *(bytes<0>*)<sym> = t551;
    *(bytes<0>*)<sym> = t552;

    // 0x1406af7be: and esi, eax
    *(bytes<0>*)<sym> = t553;

    // 0x1406af7c0: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t554;
    *(uint8_t*)0x7fff001fee1e = t555;
    *(uint8_t*)0x7fff001fee1d = t556;
    *(uint8_t*)0x7fff001fee1c = t557;
    *(uint8_t*)0x7fff001fee1b = t558;
    *(uint8_t*)0x7fff001fee1a = t559;
    *(uint8_t*)0x7fff001fee19 = t560;
    *(uint64_t*)0x7fff001fee18 = v5645;

    // 0x1406af7ce: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t561;
    *(uint8_t*)0x7fff001fed1e = t562;
    *(uint8_t*)0x7fff001fed1d = t563;
    *(uint8_t*)0x7fff001fed1c = t564;
    *(uint8_t*)0x7fff001fed1b = t565;
    *(uint8_t*)0x7fff001fed1a = t566;
    *(uint8_t*)0x7fff001fed19 = t567;
    *(uint64_t*)0x7fff001fed18 = v5674;

    // 0x1406af7db: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t568;
    *(uint8_t*)0x7fff001fed3e = t569;
    *(uint8_t*)0x7fff001fed3d = t570;
    *(uint8_t*)0x7fff001fed3c = t571;
    *(uint8_t*)0x7fff001fed3b = t572;
    *(uint8_t*)0x7fff001fed3a = t573;
    *(uint8_t*)0x7fff001fed39 = t574;
    *(uint64_t*)0x7fff001fed38 = v5501;

    // 0x1406af7fa: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t575;
    *(uint8_t*)0x7fff001fed36 = t576;
    *(uint8_t*)0x7fff001fed35 = t577;
    *(uint8_t*)0x7fff001fed34 = t578;
    *(uint8_t*)0x7fff001fed33 = t579;
    *(uint8_t*)0x7fff001fed32 = t580;
    *(uint8_t*)0x7fff001fed31 = t581;
    *(uint64_t*)0x7fff001fed30 = v5735;

    // 0x1406af81d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5777;

    // 0x1406af83c: mov r9d, eax
    *(bytes<0>*)<sym> = t582;

    // 0x1406af83f: and r9d, ebx
    *(bytes<0>*)<sym> = t583;

    // 0x1406af849: lea ecx, [rdx + rax]
    *(bytes<0>*)<sym> = t582;

    // 0x1406af84c: and ecx, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x1406af85f: mov r14d, r11d
    *(bytes<0>*)<sym> = t585;

    // 0x1406af862: and r14d, ebx
    *(bytes<0>*)<sym> = t586;

    // 0x1406af867: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406af870: add r11d, r8d
    *(bytes<0>*)<sym> = t585;

    // 0x1406af873: and ebx, r11d
    *(bytes<0>*)<sym> = t587;

    // 0x1406af88b: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406af8a6: mov qword ptr [r9 + r11], r14
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x7f;
    *(uint8_t*)0x7fff001ff02c = 0xff;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x1f;
    *(uint8_t*)0x7fff001ff029 = 0xf0;
    *(uint64_t*)0x7fff001ff028 = v5951;

    // 0x1406af8aa: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406af8c9: movzx eax, dl
    *(bytes<0>*)<sym> = t588;
    *(bytes<0>*)<sym> = t589;

    // 0x1406af90d: mov dword ptr [rcx + rax], ebx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x0;

    // 0x1406af9d3: cmp rbx, rcx
    *(bytes<0>*)<sym> = t590;

    // 0x1406afa04: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6365;

    // 0x1406afa12: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t591;
    *(uint8_t*)0x7fff001fedae = t592;
    *(uint8_t*)0x7fff001fedad = t593;
    *(uint8_t*)0x7fff001fedac = t594;
    *(uint8_t*)0x7fff001fedab = t595;
    *(uint8_t*)0x7fff001fedaa = t596;
    *(uint8_t*)0x7fff001feda9 = t597;
    *(uint64_t*)0x7fff001feda8 = v6394;

    // 0x1406afb28: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc7ef9fe09e34f0c3;

    // 0x1406afb6c: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xf9;
    *(uint8_t*)0x7fff001fedb6 = 0x22;
    *(uint8_t*)0x7fff001fedb5 = 0x1b;
    *(uint8_t*)0x7fff001fedb4 = 0x59;
    *(uint8_t*)0x7fff001fedb3 = 0x82;
    *(uint8_t*)0x7fff001fedb2 = 0x82;
    *(uint8_t*)0x7fff001fedb1 = 0x28;
    *(uint64_t*)0x7fff001fedb0 = v6797;

    // 0x1406afbba: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t598;
    *(uint8_t*)0x7fff001fede6 = t599;
    *(uint8_t*)0x7fff001fede5 = t600;
    *(uint8_t*)0x7fff001fede4 = t601;
    *(uint8_t*)0x7fff001fede3 = t602;
    *(uint8_t*)0x7fff001fede2 = t603;
    *(uint8_t*)0x7fff001fede1 = t604;
    *(uint64_t*)0x7fff001fede0 = v6915;

    // 0x1406afc24: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7010;

    // 0x1406afc2f: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6903;

    // 0x1406afcb0: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t605;
    *(uint8_t*)0x7fff001fedbe = t606;
    *(uint8_t*)0x7fff001fedbd = t607;
    *(uint8_t*)0x7fff001fedbc = t608;
    *(uint8_t*)0x7fff001fedbb = t558;
    *(uint8_t*)0x7fff001fedba = t559;
    *(uint8_t*)0x7fff001fedb9 = t560;
    *(uint64_t*)0x7fff001fedb8 = v7205;

    // 0x1406afcb4: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t609;
    *(uint8_t*)0x7fff001fedd6 = t610;
    *(uint8_t*)0x7fff001fedd5 = t611;
    *(uint8_t*)0x7fff001fedd4 = t612;
    *(uint8_t*)0x7fff001fedd3 = t558;
    *(uint8_t*)0x7fff001fedd2 = t559;
    *(uint8_t*)0x7fff001fedd1 = t560;
    *(uint64_t*)0x7fff001fedd0 = v7189;

    // 0x1406afd10: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406afd1a: cmp rdx, rsi
    *(bytes<0>*)<sym> = v7296;

    // 0x1406afd35: mov qword ptr [rdx + rbx], rsi
    *(uint8_t*)0x7fff001ff00f = t613;
    *(uint8_t*)0x7fff001ff00e = t614;
    *(uint8_t*)0x7fff001ff00d = t615;
    *(uint8_t*)0x7fff001ff00c = t616;
    *(uint8_t*)0x7fff001ff00b = t617;
    *(uint8_t*)0x7fff001ff00a = t618;
    *(uint8_t*)0x7fff001ff009 = t619;
    *(uint64_t*)0x7fff001ff008 = v7377;

    // 0x1406afd79: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t620;
    *(uint8_t*)0x7fff001fed9e = t621;
    *(uint8_t*)0x7fff001fed9d = t622;
    *(uint8_t*)0x7fff001fed9c = t623;
    *(uint8_t*)0x7fff001fed9b = t624;
    *(uint8_t*)0x7fff001fed9a = t625;
    *(uint8_t*)0x7fff001fed99 = t626;
    *(uint64_t*)0x7fff001fed98 = v7465;

    // 0x1406afd87: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t627;
    *(uint8_t*)0x7fff001feda6 = t628;
    *(uint8_t*)0x7fff001feda5 = t629;
    *(uint8_t*)0x7fff001feda4 = t630;
    *(uint8_t*)0x7fff001feda3 = t631;
    *(uint8_t*)0x7fff001feda2 = t632;
    *(uint8_t*)0x7fff001feda1 = t633;
    *(uint64_t*)0x7fff001feda0 = v7485;

    // 0x1406afd98: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7515;

    // 0x1406afe05: imul edi, eax, 0x3c4080c9
    *(bytes<0>*)<sym> = t634;

    // 0x1406afe0b: add ecx, edi
    *(bytes<0>*)<sym> = t635;

    // 0x1406afe0d: add ecx, 0x475678a7
    *(bytes<0>*)<sym> = t636;

    // 0x1406afe46: xor r15d, r14d
    *(bytes<0>*)<sym> = t637;

    // 0x1406afe6b: imul r11d, r15d
    *(bytes<0>*)<sym> = t638;

    // 0x1406afe6f: xor r12d, r9d
    *(bytes<0>*)<sym> = t639;

    // 0x1406afe72: imul r14d, r12d
    *(bytes<0>*)<sym> = t640;

    // 0x1406afe76: xor r14d, r11d
    *(bytes<0>*)<sym> = t641;

    // 0x1406afe8a: and r12d, r11d
    *(bytes<0>*)<sym> = t642;

    // 0x1406afe8d: xor r14d, 0xb720a43f
    *(bytes<0>*)<sym> = t643;

    // 0x1406afe94: lea eax, [r14 + rdi]
    *(bytes<0>*)<sym> = t644;

    // 0x1406afe98: add eax, 0x4ca46037
    *(bytes<0>*)<sym> = t645;

    // 0x1406afea0: add r9d, 0x4ca46037
    *(bytes<0>*)<sym> = t646;

    // 0x1406afea7: and eax, r11d
    *(bytes<0>*)<sym> = t647;

    // 0x1406afeac: shr ecx, 0xb
    *(bytes<0>*)<sym> = t648;

    // 0x1406afeb1: and edx, r11d
    *(bytes<0>*)<sym> = t649;

    // 0x1406afeb7: shr r15d, 0xb
    *(bytes<0>*)<sym> = t650;

    // 0x1406afebe: cmp r12w, ax
    *(bytes<0>*)<sym> = t651;

    // 0x1406afec6: add r15d, r14d
    *(bytes<0>*)<sym> = t652;

    // 0x1406afec9: add ecx, r15d
    *(bytes<0>*)<sym> = t653;

    // 0x1406afecc: and r11d, ecx
    *(bytes<0>*)<sym> = t654;

    // 0x1406afecf: shl ecx, 0xb
    *(bytes<0>*)<sym> = t655;

    // 0x1406afed2: or ecx, eax
    *(bytes<0>*)<sym> = t656;

    // 0x1406afed4: shr edi, 0x16
    *(bytes<0>*)<sym> = t657;

    // 0x1406afed7: shr r9d, 0x16
    *(bytes<0>*)<sym> = t658;

    // 0x1406afedb: add r9d, edi
    *(bytes<0>*)<sym> = t659;

    // 0x1406afee0: cmp dx, r11w
    *(bytes<0>*)<sym> = t660;

    // 0x1406afeef: mov qword ptr [rdx], rdi
    *(uint8_t*)0x7fff001fee47 = t661;
    *(uint8_t*)0x7fff001fee46 = t662;
    *(uint8_t*)0x7fff001fee45 = t663;
    *(uint8_t*)0x7fff001fee44 = t664;
    *(uint8_t*)0x7fff001fee43 = t665;
    *(uint8_t*)0x7fff001fee42 = t666;
    *(uint8_t*)0x7fff001fee41 = t667;
    *(uint64_t*)0x7fff001fee40 = v7982;

    // 0x1406afef2: mov qword ptr [rdx + 8], r13
    *(uint8_t*)0x7fff001fee4f = t668;
    *(uint8_t*)0x7fff001fee4e = t669;
    *(uint8_t*)0x7fff001fee4d = t670;
    *(uint8_t*)0x7fff001fee4c = t671;
    *(uint8_t*)0x7fff001fee4b = t672;
    *(uint8_t*)0x7fff001fee4a = t673;
    *(uint8_t*)0x7fff001fee49 = t674;
    *(uint64_t*)0x7fff001fee48 = v7080;

    // 0x1406afef6: mov qword ptr [rdx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t675;
    *(uint8_t*)0x7fff001fee76 = t676;
    *(uint8_t*)0x7fff001fee75 = t677;
    *(uint8_t*)0x7fff001fee74 = t678;
    *(uint8_t*)0x7fff001fee73 = t679;
    *(uint8_t*)0x7fff001fee72 = t680;
    *(uint8_t*)0x7fff001fee71 = t681;
    *(uint64_t*)0x7fff001fee70 = v7238;

    // 0x1406afefa: mov qword ptr [rdx + 0x48], rbx
    *(uint8_t*)0x7fff001fee8f = t682;
    *(uint8_t*)0x7fff001fee8e = t683;
    *(uint8_t*)0x7fff001fee8d = t684;
    *(uint8_t*)0x7fff001fee8c = t685;
    *(uint8_t*)0x7fff001fee8b = t686;
    *(uint8_t*)0x7fff001fee8a = t687;
    *(uint8_t*)0x7fff001fee89 = t688;
    *(uint64_t*)0x7fff001fee88 = v7507;

    // 0x1406aff01: mov qword ptr [rdx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t689;
    *(uint8_t*)0x7fff001fee96 = t690;
    *(uint8_t*)0x7fff001fee95 = t691;
    *(uint8_t*)0x7fff001fee94 = t692;
    *(uint8_t*)0x7fff001fee93 = t693;
    *(uint8_t*)0x7fff001fee92 = t694;
    *(uint8_t*)0x7fff001fee91 = t695;
    *(uint64_t*)0x7fff001fee90 = v7628;

    // 0x1406aff0a: test r15d, 0x7ff
    *(bytes<0>*)<sym> = t696;

    // 0x1406aff14: and edx, r14d
    *(bytes<0>*)<sym> = t697;

    // 0x1406aff17: or edx, eax
    *(bytes<0>*)<sym> = t698;

    // 0x1406aff19: add edx, r9d
    *(bytes<0>*)<sym> = t699;

    // 0x1406aff1c: shl edx, 0x16
    *(bytes<0>*)<sym> = t700;

    // 0x1406aff1f: and ecx, 0x3fffff
    *(bytes<0>*)<sym> = t701;

    // 0x1406aff25: or ecx, edx
    *(bytes<0>*)<sym> = t702;

    // 0x1406aff69: mov qword ptr [r13 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t703;
    *(uint8_t*)0x7fff001feece = t704;
    *(uint8_t*)0x7fff001feecd = t705;
    *(uint8_t*)0x7fff001feecc = t706;
    *(uint8_t*)0x7fff001feecb = t707;
    *(uint8_t*)0x7fff001feeca = t708;
    *(uint8_t*)0x7fff001feec9 = t709;
    *(uint64_t*)0x7fff001feec8 = v8174;

    // 0x1406affde: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t710;
    *(uint8_t*)0x7fff001fef2e = t711;
    *(uint8_t*)0x7fff001fef2d = t712;
    *(uint8_t*)0x7fff001fef2c = t713;
    *(uint8_t*)0x7fff001fef2b = t714;
    *(uint8_t*)0x7fff001fef2a = t715;
    *(uint8_t*)0x7fff001fef29 = t716;
    *(uint64_t*)0x7fff001fef28 = v8285;

    // 0x1406b0057: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t717;
    *(uint8_t*)0x7fff001fef36 = t718;
    *(uint8_t*)0x7fff001fef35 = t719;
    *(uint8_t*)0x7fff001fef34 = t720;
    *(uint8_t*)0x7fff001fef33 = t721;
    *(uint8_t*)0x7fff001fef32 = t722;
    *(uint8_t*)0x7fff001fef31 = t723;
    *(uint64_t*)0x7fff001fef30 = v8409;

    // 0x1406b0095: mov qword ptr [r13 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t724;
    *(uint8_t*)0x7fff001fef3e = t725;
    *(uint8_t*)0x7fff001fef3d = t726;
    *(uint8_t*)0x7fff001fef3c = t727;
    *(uint8_t*)0x7fff001fef3b = t728;
    *(uint8_t*)0x7fff001fef3a = t729;
    *(uint8_t*)0x7fff001fef39 = t730;
    *(uint64_t*)0x7fff001fef38 = v8458;

    // 0x1406b00d3: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t731;
    *(uint8_t*)0x7fff001fef46 = t732;
    *(uint8_t*)0x7fff001fef45 = t733;
    *(uint8_t*)0x7fff001fef44 = t734;
    *(uint8_t*)0x7fff001fef43 = t735;
    *(uint8_t*)0x7fff001fef42 = t736;
    *(uint8_t*)0x7fff001fef41 = t737;
    *(uint64_t*)0x7fff001fef40 = v8527;

    // 0x1406b00e4: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t738;
    *(uint8_t*)0x7fff001fee2e = t739;
    *(uint8_t*)0x7fff001fee2d = t740;
    *(uint8_t*)0x7fff001fee2c = t741;
    *(uint8_t*)0x7fff001fee2b = t742;
    *(uint8_t*)0x7fff001fee2a = t743;
    *(uint8_t*)0x7fff001fee29 = t744;
    *(uint64_t*)0x7fff001fee28 = v8548;

    // 0x1406b0121: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t745;
    *(uint8_t*)0x7fff001fedc6 = t746;
    *(uint8_t*)0x7fff001fedc5 = t747;
    *(uint8_t*)0x7fff001fedc4 = t748;
    *(uint8_t*)0x7fff001fedc3 = t749;
    *(uint8_t*)0x7fff001fedc2 = t750;
    *(uint8_t*)0x7fff001fedc1 = t751;
    *(uint64_t*)0x7fff001fedc0 = v8583;

    // 0x1406b01ad: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8774;

    // 0x1406b0216: mov qword ptr [rcx + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t752;
    *(uint8_t*)0x7fff001fef66 = t753;
    *(uint8_t*)0x7fff001fef65 = t754;
    *(uint8_t*)0x7fff001fef64 = t755;
    *(uint8_t*)0x7fff001fef63 = t756;
    *(uint8_t*)0x7fff001fef62 = t757;
    *(uint8_t*)0x7fff001fef61 = t758;
    *(uint64_t*)0x7fff001fef60 = v8861;

    // 0x1406b0239: mov qword ptr [rcx + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8894;

    // 0x1406b025d: mov qword ptr [rcx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t759;
    *(uint8_t*)0x7fff001fefb6 = t760;
    *(uint8_t*)0x7fff001fefb5 = t761;
    *(uint8_t*)0x7fff001fefb4 = t762;
    *(uint8_t*)0x7fff001fefb3 = t763;
    *(uint8_t*)0x7fff001fefb2 = t764;
    *(uint8_t*)0x7fff001fefb1 = t765;
    *(uint64_t*)0x7fff001fefb0 = v8935;

    // 0x1406b02a6: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t766;
    *(uint8_t*)0x7fff001fefde = t767;
    *(uint8_t*)0x7fff001fefdd = t768;
    *(uint8_t*)0x7fff001fefdc = t769;
    *(uint8_t*)0x7fff001fefdb = t770;
    *(uint8_t*)0x7fff001fefda = t771;
    *(uint8_t*)0x7fff001fefd9 = t772;
    *(uint64_t*)0x7fff001fefd8 = v9048;

    // 0x1406b02c6: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xec;
    *(uint8_t*)0x7fff001fefe6 = 0x13;
    *(uint8_t*)0x7fff001fefe5 = 0xc4;
    *(uint8_t*)0x7fff001fefe4 = 0x19;
    *(uint8_t*)0x7fff001fefe3 = 0x1c;
    *(uint8_t*)0x7fff001fefe2 = 0x3e;
    *(uint8_t*)0x7fff001fefe1 = 0x4c;
    *(uint64_t*)0x7fff001fefe0 = v9077;

    // 0x14043c419: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x14043c41e;

    // 0x14043c426: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x14043c42a;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;
```
