# Devirtualized pseudocode — chain driver_1403c88f0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c88f0` |
| seed | `0xa146916ac5001194` |
| insns_emulated | `4000` |
| expected_insns | `1101` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x66f857819d400d81` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1033 |
| raw mem_writes | 6937 |
| stmts after lifting | 7970 |
| constant-only writes before fold | 7006 |
| constant-only writes after fold  | 7006 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 6320 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x66f857819d3ff757
   rcx = 0x2
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x66f857819d400d83
```

## CSE common sub-expressions

```
    t1 = (v2877 & v2875)
    t2 = (0xe8 + v2807)
    t3 = (v2886 & v2875)
    t4 = (v2895 >> 0x23)
    t5 = zext<?>(v2912)
    t6 = zext<?>(v2915)
    t7 = (v2916 << 0x23)
    t8 = (v2888 - v2931)
    t9 = (v2933 + v2924)
   t10 = (v3027 - v2949)
   t11 = (v3043 + v3035)
   t12 = (v3053 + v2949)
   t13 = (v3070 + v2795)
   t14 = (v3108 + 0xffffffffffffff80)
   t15 = -(v3070)
   t16 = (v2807 + v3360)
   t17 = (v3362 & v2875)
   t18 = zext<?>(v3379)
   t19 = zext<?>(v3382)
   t20 = (v3383 << 0x23)
   t21 = (v3391 | v3364)
   t22 = (v3414 - v3398)
   t23 = (v2807 + 0x418)
   t24 = (v3430 & v2875)
   t25 = zext<?>(v3453)
   t26 = (v3454 << 0x23)
   t27 = (v3502 | v3438)
   t28 = (v3687 - v3509)
   t29 = (v3817 - v3509)
   t30 = (v3509 + v3811)
   t31 = (v3819 - v3811)
   t32 = (v4717 ^ v4713)
   t33 = (v4719 * v4713)
   t34 = (v4730 >> 0x3c)
   t35 = (v4739 >> 0x20)
   t36 = (v4741 >> (zext<64>(extract<7:0>(v4732)) & 0x3f))
   t37 = (v4757 ^ v4755)
   t38 = (v4761 * v4755)
   t39 = (v4772 >> 0x3c)
   t40 = (v4781 >> 0x20)
   t41 = (v4783 >> (zext<64>(extract<7:0>(v4774)) & 0x3f))
   t42 = (v4748 ^ v4726)
   t43 = (v4797 * v4713)
   t44 = (v4790 ^ v4768)
   t45 = (v4808 * v4755)
   t46 = (v4815 ^ v4804)
   t47 = (v4826 + v4819)
   t48 = (v4838 ^ v4836)
   t49 = (v4840 * v4836)
   t50 = (v4851 >> 0x3c)
   t51 = (v4860 >> 0x20)
   t52 = (v4862 >> (zext<64>(extract<7:0>(v4853)) & 0x3f))
   t53 = (v4869 ^ v4847)
   t54 = (v4876 * v4836)
   t55 = (v4883 ^ v4804)
   t56 = (v4894 ^ v4887)
   t57 = (v4905 ^ v4903)
   t58 = (v4907 * v4903)
   t59 = (v4918 >> 0x3c)
   t60 = (v4927 >> 0x20)
   t61 = (v4929 >> (zext<64>(extract<7:0>(v4920)) & 0x3f))
   t62 = (v4936 ^ v4914)
   t63 = (v4943 * v4903)
   t64 = (v4950 ^ v4804)
   t65 = (v4961 ^ v4954)
   t66 = (v4963 | v4896)
   t67 = concat(0x0, ((v4982 == 1) ? 0x1 : 0x0))
   t68 = (v4988 ^ v4986)
   t69 = (v4990 * v4986)
   t70 = (v5001 >> 0x3c)
   t71 = (v5010 >> 0x20)
   t72 = (v5012 >> (zext<64>(extract<7:0>(v5003)) & 0x3f))
   t73 = (v5019 ^ v4997)
   t74 = (v5026 * v4986)
   t75 = (v5033 ^ v4804)
   t76 = concat(0x0, ((v5059 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v5063)
   t78 = (v5064 * v4828)
   t79 = (v5386 - v5071)
   t80 = (v5388 + 0xe59f2)
   t81 = (v5537 + v5071)
   t82 = (v5071 + v5417)
   t83 = (v5566 - v5558)
   t84 = (v5576 + v5568)
   t85 = (v5558 + v5694)
   t86 = (v5728 - v5720)
   t87 = (v6036 - v5720)
   t88 = (v6054 - v5755)
   t89 = (v6083 + v6075)
   t90 = (v6097 ^ v6093)
   t91 = (v6099 * v6093)
   t92 = (v6110 >> 0x3c)
   t93 = (v6119 >> 0x20)
   t94 = (v6121 >> (zext<64>(extract<7:0>(v6112)) & 0x3f))
   t95 = (v6159 + v5720)
   t96 = (v6180 - v6172)
   t97 = (v6128 ^ v6106)
   t98 = (v6190 * v6093)
   t99 = (v6203 ^ v6201)
  t100 = (v6205 * v6201)
  t101 = (v6216 >> 0x3c)
  t102 = (v6225 >> 0x20)
  t103 = (v6227 >> (zext<64>(extract<7:0>(v6218)) & 0x3f))
  t104 = (v6234 ^ v6212)
  t105 = (v6241 * v6201)
  t106 = (v6248 ^ v6197)
  t107 = concat(0x0, ((v6302 == 1) ? 0x1 : 0x0))
  t108 = (v6308 ^ v6306)
  t109 = (v6310 * v6306)
  t110 = (v6321 >> 0x3c)
  t111 = (v6330 >> 0x20)
  t112 = (v6332 >> (zext<64>(extract<7:0>(v6323)) & 0x3f))
  t113 = (v6339 ^ v6317)
  t114 = (v6356 * v6306)
  t115 = (v6363 ^ v6197)
  t116 = concat(0xebc17f31e294b9, ((v6382 == 1) ? 0x1 : 0x0))
  t117 = (v6392 ^ v6390)
  t118 = (v6394 * v6390)
  t119 = (v6405 >> 0x3c)
  t120 = (v6414 >> 0x20)
  t121 = (v6416 >> (zext<64>(extract<7:0>(v6407)) & 0x3f))
  t122 = (v6423 ^ v6401)
  t123 = (v6455 * v6390)
  t124 = zext<?>(v6466)
  t125 = concat(extract<63:8>(v6467), (((v6302 == 1) ? 0x1 : 0x0) & ((v6382 == 1) ? 0x1 : 0x0)))
  t126 = concat(extract<63:8>(v6467), 0x0)
  t127 = (v6462 ^ v6197)
  t128 = concat(0x0, ((v6505 == 1) ? 0x1 : 0x0))
  t129 = (v6095 ^ v6509)
  t130 = (v6511 * v6509)
  t131 = (v6522 >> 0x3c)
  t132 = (v6531 >> 0x20)
  t133 = (v6533 >> (zext<64>(extract<7:0>(v6524)) & 0x3f))
  t134 = (v6540 ^ v6518)
  t135 = (v6547 * v6509)
  t136 = (v6554 ^ v6197)
  t137 = (v6558 - v5720)
  t138 = (v6565 - v5755)
  t139 = (v6597 + v6589)
  t140 = (v5417 + v5539)
  t141 = (v6607 + v5694)
  t142 = (v6615 + v6159)
  t143 = (v6639 + v6631)
  t144 = (v6702 - v6694)
  t145 = (v6712 + v6704)
  t146 = (v6759 - v6746)
  t147 = (v6775 + v6767)
  t148 = (v6714 - v6746)
  t149 = (v6746 + v6694)
  t150 = (v6805 - v6821)
  t151 = (v6813 + v6821)
  t152 = (v6841 + v6833)
  t153 = concat(0x0, (((v6505 == 1) ? 0x1 : 0x0) & ((v6382 == 1) ? 0x1 : 0x0)))
  t154 = (v7103 & v7099)
  t155 = (v7105 * 0x2)
  t156 = (v7099 + v7101)
  t157 = (v7114 - v7112)
  t158 = (v7132 & v7134)
  t159 = (v7122 & v7134)
  t160 = (v7124 & v7134)
  t161 = (v7157 >> 0x23)
  t162 = (v7166 >> 0x22)
  t163 = zext<?>(v7177)
  t164 = concat(0x0, (((~(v7194) & ~(v7198)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v7202)
  t166 = zext<?>(v7266)
  t167 = zext<?>(v7275)
  t168 = zext<?>(v7284)
  t169 = (v7285 << 0x23)
  t170 = (v7293 | v7150)
  t171 = (v7307 - v7300)
  t172 = (v7327 - v7300)
  t173 = (v7334 - v7319)
  t174 = (v7350 + v7342)
  t175 = (v7319 + v7300)
  t176 = (v7370 + v7380)
  t177 = -(v7380)
  t178 = (v7168 - v7300)
  t179 = (v7463 + v7300)
  t180 = (v7513 - v7500)
  t181 = (v7529 + v7521)
  t182 = (v7549 + v7557)
  t183 = -(v7557)
  t184 = (v7717 - v7715)
  t185 = (v7752 - v7761)
  t186 = (v7811 + v7763)
  t187 = (v7907 + v7903)
  t188 = (v7899 - v7909)
  t189 = (v7925 + v7917)
  t190 = (v7909 + v7937)
  t191 = (v7937 + v7903)
  t192 = (v7968 - v7961)
  t193 = (v7970 + v7978)
  t194 = (v7992 - v7988)
  t195 = (v7994 - v7961)
  t196 = (v8002 + v7978)
  t197 = (v7980 - v8020)
  t198 = (v8024 - v7988)
  t199 = -(v7949)
  t200 = (v8059 + v7941)
  t201 = (v7988 + v7961)
  t202 = (v8082 + v8020)
  t203 = (v8098 + v8090)
  t204 = (v8201 + v5539)
  t205 = (v8366 + v6664)
  t206 = extract<63:56>(v2048)
  t207 = extract<55:48>(v2048)
  t208 = extract<47:40>(v2048)
  t209 = extract<39:32>(v2048)
  t210 = extract<31:24>(v2048)
  t211 = extract<23:16>(v2048)
  t212 = extract<15:8>(v2048)
  t213 = extract<63:56>(v2050)
  t214 = extract<55:48>(v2050)
  t215 = extract<47:40>(v2050)
  t216 = extract<39:32>(v2050)
  t217 = extract<31:24>(v2050)
  t218 = extract<23:16>(v2050)
  t219 = extract<15:8>(v2050)
  t220 = extract<63:56>(v2054)
  t221 = extract<55:48>(v2054)
  t222 = extract<47:40>(v2054)
  t223 = extract<39:32>(v2054)
  t224 = extract<31:24>(v2054)
  t225 = extract<23:16>(v2054)
  t226 = extract<15:8>(v2054)
  t227 = extract<63:56>(v2058)
  t228 = extract<55:48>(v2058)
  t229 = extract<47:40>(v2058)
  t230 = extract<39:32>(v2058)
  t231 = extract<31:24>(v2058)
  t232 = extract<23:16>(v2058)
  t233 = extract<15:8>(v2058)
  t234 = extract<63:56>(v2056)
  t235 = extract<55:48>(v2056)
  t236 = extract<47:40>(v2056)
  t237 = extract<39:32>(v2056)
  t238 = extract<31:24>(v2056)
  t239 = extract<23:16>(v2056)
  t240 = extract<15:8>(v2056)
  t241 = extract<63:56>(v2051)
  t242 = extract<55:48>(v2051)
  t243 = extract<47:40>(v2051)
  t244 = extract<39:32>(v2051)
  t245 = extract<31:24>(v2051)
  t246 = extract<23:16>(v2051)
  t247 = extract<15:8>(v2051)
  t248 = extract<63:56>(v2053)
  t249 = extract<55:48>(v2053)
  t250 = extract<47:40>(v2053)
  t251 = extract<39:32>(v2053)
  t252 = extract<31:24>(v2053)
  t253 = extract<23:16>(v2053)
  t254 = extract<15:8>(v2053)
  t255 = extract<63:56>(v2055)
  t256 = extract<55:48>(v2055)
  t257 = extract<47:40>(v2055)
  t258 = extract<39:32>(v2055)
  t259 = extract<31:24>(v2055)
  t260 = extract<23:16>(v2055)
  t261 = extract<15:8>(v2055)
  t262 = extract<63:56>(v2057)
  t263 = extract<55:48>(v2057)
  t264 = extract<47:40>(v2057)
  t265 = extract<39:32>(v2057)
  t266 = extract<31:24>(v2057)
  t267 = extract<23:16>(v2057)
  t268 = extract<15:8>(v2057)
  t269 = extract<63:56>(v2403)
  t270 = extract<55:48>(v2403)
  t271 = extract<47:40>(v2403)
  t272 = extract<39:32>(v2403)
  t273 = extract<31:24>(v2403)
  t274 = extract<23:16>(v2403)
  t275 = extract<15:8>(v2403)
  t276 = extract<63:56>(v2059)
  t277 = extract<55:48>(v2059)
  t278 = extract<47:40>(v2059)
  t279 = extract<39:32>(v2059)
  t280 = extract<31:24>(v2059)
  t281 = extract<23:16>(v2059)
  t282 = extract<15:8>(v2059)
  t283 = extract<63:56>(v2049)
  t284 = extract<55:48>(v2049)
  t285 = extract<47:40>(v2049)
  t286 = extract<39:32>(v2049)
  t287 = extract<31:24>(v2049)
  t288 = extract<23:16>(v2049)
  t289 = extract<15:8>(v2049)
  t290 = (v2888 - v2879)
  t291 = extract<31:0>(v2897)
  t292 = (v2912 + zext<?>(v2906))
  t293 = extract<63:56>(v3154)
  t294 = extract<55:48>(v3154)
  t295 = extract<47:40>(v3154)
  t296 = extract<39:32>(v3154)
  t297 = extract<31:24>(v3154)
  t298 = extract<23:16>(v3154)
  t299 = extract<15:8>(v3154)
  t300 = extract<63:56>(v3193)
  t301 = extract<55:48>(v3193)
  t302 = extract<47:40>(v3193)
  t303 = extract<39:32>(v3193)
  t304 = extract<31:24>(v3193)
  t305 = extract<23:16>(v3193)
  t306 = extract<15:8>(v3193)
  t307 = extract<63:56>(v3219)
  t308 = extract<55:48>(v3219)
  t309 = extract<47:40>(v3219)
  t310 = extract<39:32>(v3219)
  t311 = extract<31:24>(v3219)
  t312 = extract<23:16>(v3219)
  t313 = extract<15:8>(v3219)
  t314 = extract<63:56>(v3245)
  t315 = extract<55:48>(v3245)
  t316 = extract<47:40>(v3245)
  t317 = extract<39:32>(v3245)
  t318 = extract<31:24>(v3245)
  t319 = extract<23:16>(v3245)
  t320 = extract<15:8>(v3245)
  t321 = extract<63:56>(v3271)
  t322 = extract<55:48>(v3271)
  t323 = extract<47:40>(v3271)
  t324 = extract<39:32>(v3271)
  t325 = extract<31:24>(v3271)
  t326 = extract<23:16>(v3271)
  t327 = extract<15:8>(v3271)
  t328 = extract<63:56>(v3284)
  t329 = extract<55:48>(v3284)
  t330 = extract<47:40>(v3284)
  t331 = extract<39:32>(v3284)
  t332 = extract<31:24>(v3284)
  t333 = extract<23:16>(v3284)
  t334 = extract<15:8>(v3284)
  t335 = extract<63:56>(v3297)
  t336 = extract<55:48>(v3297)
  t337 = extract<47:40>(v3297)
  t338 = extract<39:32>(v3297)
  t339 = extract<31:24>(v3297)
  t340 = extract<23:16>(v3297)
  t341 = extract<15:8>(v3297)
  t342 = extract<63:56>(v3310)
  t343 = extract<55:48>(v3310)
  t344 = extract<47:40>(v3310)
  t345 = extract<39:32>(v3310)
  t346 = extract<31:24>(v3310)
  t347 = extract<23:16>(v3310)
  t348 = extract<15:8>(v3310)
  t349 = extract<63:56>(v3323)
  t350 = extract<55:48>(v3323)
  t351 = extract<47:40>(v3323)
  t352 = extract<39:32>(v3323)
  t353 = extract<31:24>(v3323)
  t354 = extract<23:16>(v3323)
  t355 = extract<15:8>(v3323)
  t356 = (v3364 - v3360)
  t357 = (v3379 + zext<?>(v3373))
  t358 = (v3438 - v2879)
  t359 = (extract<31:0>(v2897) + zext<?>(v3447))
  t360 = extract<63:56>(v4381)
  t361 = extract<55:48>(v4381)
  t362 = extract<47:40>(v4381)
  t363 = extract<39:32>(v4381)
  t364 = extract<31:24>(v4381)
  t365 = extract<23:16>(v4381)
  t366 = extract<15:8>(v4381)
  t367 = (v5037 - v5044)
  t368 = (extract<31:0>(v5061) & extract<31:0>(v4984))
  t369 = extract<63:56>(v5539)
  t370 = extract<55:48>(v5539)
  t371 = extract<47:40>(v5539)
  t372 = extract<39:32>(v5539)
  t373 = extract<31:24>(v5539)
  t374 = extract<23:16>(v5539)
  t375 = extract<15:8>(v5539)
  t376 = extract<63:56>(v5694)
  t377 = extract<55:48>(v5694)
  t378 = extract<47:40>(v5694)
  t379 = extract<39:32>(v5694)
  t380 = extract<31:24>(v5694)
  t381 = extract<23:16>(v5694)
  t382 = extract<15:8>(v5694)
  t383 = extract<63:56>(v5914)
  t384 = extract<55:48>(v5914)
  t385 = extract<47:40>(v5914)
  t386 = extract<39:32>(v5914)
  t387 = extract<31:24>(v5914)
  t388 = extract<23:16>(v5914)
  t389 = extract<15:8>(v5914)
  t390 = extract<63:56>(v5720)
  t391 = extract<55:48>(v5720)
  t392 = extract<47:40>(v5720)
  t393 = extract<39:32>(v5720)
  t394 = extract<31:24>(v5720)
  t395 = extract<23:16>(v5720)
  t396 = extract<15:8>(v5720)
  t397 = extract<63:56>(v5755)
  t398 = extract<55:48>(v5755)
  t399 = extract<47:40>(v5755)
  t400 = extract<39:32>(v5755)
  t401 = extract<31:24>(v5755)
  t402 = extract<23:16>(v5755)
  t403 = extract<15:8>(v5755)
  t404 = extract<63:56>(v6159)
  t405 = extract<55:48>(v6159)
  t406 = extract<47:40>(v6159)
  t407 = extract<39:32>(v6159)
  t408 = extract<31:24>(v6159)
  t409 = extract<23:16>(v6159)
  t410 = extract<15:8>(v6159)
  t411 = (v6280 - v6287)
  t412 = (v6367 - v6374)
  t413 = extract<31:0>(v6304)
  t414 = (v6483 - v6490)
  t415 = extract<63:56>(v6664)
  t416 = extract<55:48>(v6664)
  t417 = extract<47:40>(v6664)
  t418 = extract<39:32>(v6664)
  t419 = extract<31:24>(v6664)
  t420 = extract<23:16>(v6664)
  t421 = extract<15:8>(v6664)
  t422 = (extract<31:0>(v7170) & 0x1a80e726)
  t423 = (v7150 - v7143)
  t424 = (extract<31:0>(v7200) | v7177)
  t425 = (v7143 - v7136)
  t426 = extract<63:56>(v7220)
  t427 = extract<55:48>(v7220)
  t428 = extract<47:40>(v7220)
  t429 = extract<39:32>(v7220)
  t430 = extract<31:24>(v7220)
  t431 = extract<23:16>(v7220)
  t432 = extract<15:8>(v7220)
  t433 = extract<63:56>(v6862)
  t434 = extract<55:48>(v6862)
  t435 = extract<47:40>(v6862)
  t436 = extract<39:32>(v6862)
  t437 = extract<31:24>(v6862)
  t438 = extract<23:16>(v6862)
  t439 = extract<15:8>(v6862)
  t440 = (extract<31:0>(v7159) + zext<?>(v7212))
  t441 = (v7266 - v7202)
  t442 = (v7275 + 0x1d407393)
  t443 = extract<63:56>(v7404)
  t444 = extract<55:48>(v7404)
  t445 = extract<47:40>(v7404)
  t446 = extract<39:32>(v7404)
  t447 = extract<31:24>(v7404)
  t448 = extract<23:16>(v7404)
  t449 = extract<15:8>(v7404)
  t450 = extract<63:56>(v7467)
  t451 = extract<55:48>(v7467)
  t452 = extract<47:40>(v7467)
  t453 = extract<39:32>(v7467)
  t454 = extract<31:24>(v7467)
  t455 = extract<23:16>(v7467)
  t456 = extract<15:8>(v7467)
  t457 = extract<63:56>(v7581)
  t458 = extract<55:48>(v7581)
  t459 = extract<47:40>(v7581)
  t460 = extract<39:32>(v7581)
  t461 = extract<31:24>(v7581)
  t462 = extract<23:16>(v7581)
  t463 = extract<15:8>(v7581)
  t464 = extract<63:56>(v7731)
  t465 = extract<55:48>(v7731)
  t466 = extract<47:40>(v7731)
  t467 = extract<39:32>(v7731)
  t468 = extract<31:24>(v7731)
  t469 = extract<23:16>(v7731)
  t470 = extract<15:8>(v7731)
  t471 = extract<63:56>(v8063)
  t472 = extract<55:48>(v8063)
  t473 = extract<47:40>(v8063)
  t474 = extract<39:32>(v8063)
  t475 = extract<31:24>(v8063)
  t476 = extract<23:16>(v8063)
  t477 = extract<15:8>(v8063)
  t478 = extract<63:56>(v8108)
  t479 = extract<55:48>(v8108)
  t480 = extract<47:40>(v8108)
  t481 = extract<39:32>(v8108)
  t482 = extract<31:24>(v8108)
  t483 = extract<23:16>(v8108)
  t484 = extract<15:8>(v8108)
  t485 = extract<63:56>(v8209)
  t486 = extract<55:48>(v8209)
  t487 = extract<47:40>(v8209)
  t488 = extract<39:32>(v8209)
  t489 = extract<31:24>(v8209)
  t490 = extract<23:16>(v8209)
  t491 = extract<15:8>(v8209)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14018248c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140cf4ca5: mov rbp, rsp
    rbp = v2783;

    // 0x140cf4caf: mov r13, r12
    r13 = v2673;

    // 0x140cf4cb2: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x140cf4cba: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v2744;

    // 0x140cf4cd4: mov r15, rdx
    r15 = v2828;

    // 0x140cf4cf0: mov rsi, rdx
    rsi = v2860;

    // 0x140cf4d01: mov rcx, r8
    rcx = v2807;

    // 0x140cf4d04: and rcx, rbx
    rcx = t1;

    // 0x140cf4d07: lea r9, [r8 + 0xe8]
    r9 = t2;

    // 0x140cf4d0e: and r9, rbx
    r9 = t3;

    // 0x140cf4d11: mov rdi, r8
    rdi = v2807;

    // 0x140cf4d14: shr rdi, 0x23
    rdi = t4;

    // 0x140cf4d1b: mov eax, edi
    rax = t5;

    // 0x140cf4d1d: adc eax, 0
    rax = t6;

    // 0x140cf4d20: shl rax, 0x23
    rax = t7;

    // 0x140cf4d28: sub r9, rdx
    r9 = t8;

    // 0x140cf4d2b: add r9, rax
    r9 = t9;

    // 0x140cf4d2e: imul r9, rsi
    r9 = v2941;

    // 0x140cf4d57: mov r14, r10
    r14 = v2982;

    // 0x140cf4d67: mov rax, qword ptr [r13 + 0xa8]
    rax = v2315;

    // 0x140cf4d7c: sub r11, r9
    r11 = t10;

    // 0x140cf4d89: add r10, r11
    r10 = t11;

    // 0x140cf4d8c: imul r10, r14
    r10 = v3045;

    // 0x140cf4d90: mov rax, r14
    rax = v2984;

    // 0x140cf4d97: add r10, r9
    r10 = t12;

    // 0x140cf4db2: lea r9, [r10 + rbp]
    r9 = t13;

    // 0x140cf4db6: add r9, -0x80
    r9 = t14;

    // 0x140cf4dba: neg r10
    r10 = t15;

    // 0x140cf4dc8: mov r11, qword ptr [r13]
    r11 = v2710;

    // 0x140cf4dd3: mov r11, qword ptr [r13 + 8]
    r11 = v2048;

    // 0x140cf4df4: mov r11, qword ptr [r13 + 0x30]
    r11 = v2050;

    // 0x140cf4e07: mov r11, qword ptr [r13 + 0x50]
    r11 = v2054;

    // 0x140cf4e12: mov r11, qword ptr [r13 + 0xc0]
    r11 = v2390;

    // 0x140cf4e20: mov r11, qword ptr [r13 + 0xe8]
    r11 = v2051;

    // 0x140cf4e2e: mov r11, qword ptr [r13 + 0xf0]
    r11 = v2406;

    // 0x140cf4e39: mov r11, qword ptr [r13 + 0xf8]
    r11 = v2053;

    // 0x140cf4e44: mov r11, qword ptr [r13 + 0x100]
    r11 = v2055;

    // 0x140cf4e52: mov r11, qword ptr [r13 + 0x120]
    r11 = v2057;

    // 0x140cf4e60: mov r11, qword ptr [r13 + 0x150]
    r11 = v2403;

    // 0x140cf4e6e: mov r11, qword ptr [r13 + 0x170]
    r11 = v2049;

    // 0x140cf4e7c: mov r11, qword ptr [r13 + 0x198]
    r11 = v2729;

    // 0x140cf4e94: lea r10, [r8 + r9]
    r10 = t16;

    // 0x140cf4e98: and r10, rbx
    r10 = t17;

    // 0x140cf4e9e: mov r11d, edi
    r11 = t18;

    // 0x140cf4ea1: adc r11d, 0
    r11 = t19;

    // 0x140cf4ea5: shl r11, 0x23
    r11 = t20;

    // 0x140cf4ea9: or r11, r10
    r11 = t21;

    // 0x140cf4eac: mov r9, r15
    r9 = v2830;

    // 0x140cf4eaf: or r9, rax
    r9 = v3057;

    // 0x140cf4eb2: mov r10, rdx
    r10 = v2931;

    // 0x140cf4eb5: sub r10, r11
    r10 = t22;

    // 0x140cf4eb8: imul r10, r9
    r10 = v3416;

    // 0x140cf4ec0: add r8, 0x418
    r8 = t23;

    // 0x140cf4ec7: and r8, rbx
    r8 = t24;

    // 0x140cf4ecd: adc edi, 0
    rdi = t25;

    // 0x140cf4eda: mov r11, r14
    r11 = v3428;

    // 0x140cf4edd: xor r11, r10
    r11 = v3462;

    // 0x140cf4ee4: mov rcx, r11
    rcx = v3473;

    // 0x140cf4eeb: mov rbx, r11
    rbx = v3473;

    // 0x140cf4ef5: shl rdi, 0x23
    rdi = t26;

    // 0x140cf4ef9: or rdi, r8
    rdi = t27;

    // 0x140cf4f0d: mov r11, r14
    r11 = v3428;

    // 0x140cf4f10: xor r11, r10
    r11 = v3527;

    // 0x140cf4f17: mov rcx, r11
    rcx = v3538;

    // 0x140cf4f1e: mov r8, r11
    r8 = v3538;

    // 0x140cf4f3c: mov r11, r14
    r11 = v3428;

    // 0x140cf4f3f: mov r15, r14
    r15 = v3428;

    // 0x140cf4f49: xor r11, r10
    r11 = v3585;

    // 0x140cf4f50: mov rcx, r11
    rcx = v3609;

    // 0x140cf4f57: mov r14, r11
    r14 = v3609;

    // 0x140cf4f90: mov r8, r10
    r8 = v3685;

    // 0x140cf4f93: sub r8, rdi
    r8 = t28;

    // 0x140cf4f99: or r11, rcx
    r11 = v3640;

    // 0x140cf4fb1: xor r15, r11
    r15 = v3724;

    // 0x140cf4fb8: mov rcx, r15
    rcx = v3733;

    // 0x140cf4fbf: mov r13, r15
    r13 = v3733;

    // 0x140cf4ff2: imul r8, rcx
    r8 = v3689;

    // 0x140cf4ff6: mov r11, rcx
    r11 = v3804;

    // 0x140cf4ff9: mov rcx, rdx
    rcx = v2931;

    // 0x140cf4ffc: sub rcx, rdi
    rcx = t29;

    // 0x140cf4fff: add rdi, r8
    rdi = t30;

    // 0x140cf5002: sub rcx, r8
    rcx = t31;

    // 0x140cf5005: imul rcx, r9
    rcx = v3835;

    // 0x140cf5021: mov r15, qword ptr [rbp - 0x20]
    r15 = v2995;

    // 0x140cf5028: mov rdi, r10
    rdi = v3871;

    // 0x140cf503b: mov rax, qword ptr [rbp - 0x58]
    rax = v3008;

    // 0x140cf504f: imul r8, r11
    r8 = v3891;

    // 0x140cf5053: mov r9, r11
    r9 = v3815;

    // 0x140cf505d: mov r13, qword ptr [rbp - 0x18]
    r13 = v2860;

    // 0x140cf5061: imul rdi, r13
    rdi = v3936;

    // 0x140cf5085: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2984;

    // 0x140cf5089: imul r11, rbx
    r11 = v3977;

    // 0x140cf509d: mov r8, r15
    r8 = v3869;

    // 0x140cf50a3: mov rcx, rdx
    rcx = v4010;

    // 0x140cf50b6: mov r15, qword ptr [rbp - 0x78]
    r15 = v3095;

    // 0x140cf50c8: add r14, rdi
    r14 = v4053;

    // 0x140cf50f3: add rdi, rsi
    rdi = v4111;

    // 0x140cf512a: imul rdx, r9
    rdx = v4157;

    // 0x140cf5141: imul rdi, r13
    rdi = v4187;

    // 0x140cf5155: imul r9, rbx
    r9 = v4226;

    // 0x140cf5159: mov r8, qword ptr [rbp - 0x70]
    r8 = v3258;

    // 0x140cf515d: mov rsi, r8
    rsi = v4238;

    // 0x140cf516e: mov rax, rsi
    rax = v4242;

    // 0x140cf5174: mov rcx, rax
    rcx = v4253;

    // 0x140cf5181: add rdi, rdx
    rdi = v4254;

    // 0x140cf5191: mov rsi, rax
    rsi = v4282;

    // 0x140cf5198: sub rsi, rax
    rsi = v4291;

    // 0x140cf51a8: add rdx, rsi
    rdx = v4298;

    // 0x140cf51c2: mov r13, qword ptr [rbp - 0x88]
    r13 = v3847;

    // 0x140cf51c9: mov r8, qword ptr [rbp - 0x10]
    r8 = v3271;

    // 0x140cf51cd: sub r8, r13
    r8 = v4367;

    // 0x140cf51d0: imul r8, rbx
    r8 = v4369;

    // 0x140cf51d4: add r8, r13
    r8 = v4377;

    // 0x140cf5205: add rax, rcx
    rax = v4258;

    // 0x140cf521a: mov r8, rax
    r8 = v4453;

    // 0x140cf5231: lea rcx, [rax + rdi]
    rcx = v4473;

    // 0x140cf5235: mov r8, rcx
    r8 = v4506;

    // 0x140cf5238: sub rcx, r10
    rcx = v4506;

    // 0x140cf523e: mov r10, rax
    r10 = v4453;

    // 0x140cf5283: mov rax, r10
    rax = v4634;

    // 0x140cf52ae: imul rcx, rbx
    rcx = v4672;

    // 0x140cf52c6: mov r10, qword ptr [rbp - 0x90]
    r10 = v3323;

    // 0x140cf52cd: mov rsi, r10
    rsi = v4715;

    // 0x140cf52d0: xor rsi, rdx
    rsi = t32;

    // 0x140cf52d3: imul rsi, rdx
    rsi = t33;

    // 0x140cf52d7: mov rcx, rsi
    rcx = v4726;

    // 0x140cf52da: shr rcx, 0x3c
    rcx = t34;

    // 0x140cf52de: mov rax, rsi
    rax = v4726;

    // 0x140cf52e1: shr rax, 0x20
    rax = t35;

    // 0x140cf52e5: shr rax, cl
    rax = t36;

    // 0x140cf52f2: mov r8, r10
    r8 = v4715;

    // 0x140cf52f5: mov r15, r10
    r15 = v4715;

    // 0x140cf52f8: xor r8, rdi
    r8 = t37;

    // 0x140cf52fb: imul r8, rdi
    r8 = t38;

    // 0x140cf52ff: mov rcx, r8
    rcx = v4768;

    // 0x140cf5302: shr rcx, 0x3c
    rcx = t39;

    // 0x140cf5306: mov r10, r8
    r10 = v4768;

    // 0x140cf5309: shr r10, 0x20
    r10 = t40;

    // 0x140cf530d: shr r10, cl
    r10 = t41;

    // 0x140cf5310: xor rax, rsi
    rax = t42;

    // 0x140cf5313: imul rax, rdx
    rax = t43;

    // 0x140cf5317: xor r10, r8
    r10 = t44;

    // 0x140cf531a: imul r10, rdi
    r10 = t45;

    // 0x140cf531e: xor r10, rax
    r10 = t46;

    // 0x140cf532b: add rdx, r10
    rdx = t47;

    // 0x140cf5338: mov rdi, r15
    rdi = v4759;

    // 0x140cf533b: xor rdi, rsi
    rdi = t48;

    // 0x140cf533e: imul rdi, rsi
    rdi = t49;

    // 0x140cf5342: mov rcx, rdi
    rcx = v4847;

    // 0x140cf5345: shr rcx, 0x3c
    rcx = t50;

    // 0x140cf5349: mov r8, rdi
    r8 = v4847;

    // 0x140cf534c: shr r8, 0x20
    r8 = t51;

    // 0x140cf5350: shr r8, cl
    r8 = t52;

    // 0x140cf5353: xor r8, rdi
    r8 = t53;

    // 0x140cf5356: imul r8, rsi
    r8 = t54;

    // 0x140cf535a: xor r8, rax
    r8 = t55;

    // 0x140cf5367: xor rdi, r8
    rdi = t56;

    // 0x140cf5374: mov r8, r15
    r8 = v4759;

    // 0x140cf5377: xor r8, rsi
    r8 = t57;

    // 0x140cf537a: imul r8, rsi
    r8 = t58;

    // 0x140cf537e: mov rcx, r8
    rcx = v4914;

    // 0x140cf5381: shr rcx, 0x3c
    rcx = t59;

    // 0x140cf5385: mov r10, r8
    r10 = v4914;

    // 0x140cf5388: shr r10, 0x20
    r10 = t60;

    // 0x140cf538c: shr r10, cl
    r10 = t61;

    // 0x140cf538f: xor r10, r8
    r10 = t62;

    // 0x140cf5392: imul r10, rsi
    r10 = t63;

    // 0x140cf5396: xor r10, rax
    r10 = t64;

    // 0x140cf53a3: xor rcx, r10
    rcx = t65;

    // 0x140cf53a8: or rcx, rdi
    rcx = t66;

    // 0x140cf53ab: sete sil
    rsi = t67;

    // 0x140cf53b9: mov r8, r15
    r8 = v4759;

    // 0x140cf53bc: xor r8, rdi
    r8 = t68;

    // 0x140cf53bf: imul r8, rdi
    r8 = t69;

    // 0x140cf53c3: mov rcx, r8
    rcx = v4997;

    // 0x140cf53c6: shr rcx, 0x3c
    rcx = t70;

    // 0x140cf53ca: mov r10, r8
    r10 = v4997;

    // 0x140cf53cd: shr r10, 0x20
    r10 = t71;

    // 0x140cf53d1: shr r10, cl
    r10 = t72;

    // 0x140cf53d4: xor r10, r8
    r10 = t73;

    // 0x140cf53d7: imul r10, rdi
    r10 = t74;

    // 0x140cf53db: xor r10, rax
    r10 = t75;

    // 0x140cf53ee: sete r14b
    r14 = t76;

    // 0x140cf53f2: and r14d, esi
    r14 = t77;

    // 0x140cf53f5: imul r14, rdx
    r14 = t78;

    // 0x140cf5403: mov rax, r13
    rax = v4365;

    // 0x140cf5406: xor rax, rsi
    rax = v5075;

    // 0x140cf540d: mov rcx, rax
    rcx = v5086;

    // 0x140cf5414: mov rdx, rax
    rdx = v5086;

    // 0x140cf542b: mov r10, r13
    r10 = v4365;

    // 0x140cf542e: xor r10, rdi
    r10 = v5122;

    // 0x140cf5435: mov rcx, r10
    rcx = v5133;

    // 0x140cf543c: mov rax, r10
    rax = v5133;

    // 0x140cf545e: mov rdi, r13
    rdi = v4365;

    // 0x140cf5461: xor rdi, rsi
    rdi = v5184;

    // 0x140cf5468: mov rcx, rdi
    rcx = v5195;

    // 0x140cf546f: mov r10, rdi
    r10 = v5195;

    // 0x140cf5486: mov r9, rcx
    r9 = v5226;

    // 0x140cf54a7: mov r10, rcx
    r10 = v5266;

    // 0x140cf54bb: xor r13, rdx
    r13 = v5286;

    // 0x140cf54c2: mov rcx, r13
    rcx = v5295;

    // 0x140cf54c9: mov rdi, r13
    rdi = v5295;

    // 0x140cf54ea: mov rdx, rax
    rdx = v5344;

    // 0x140cf54f4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2860;

    // 0x140cf550b: sub r15, r14
    r15 = t79;

    // 0x140cf550e: add r15, 0xe59f2
    r15 = t80;

    // 0x140cf551f: imul r15, rax
    r15 = v5396;

    // 0x140cf5523: mov rax, r10
    rax = v5273;

    // 0x140cf5539: mov r8, rax
    r8 = v5448;

    // 0x140cf554a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3428;

    // 0x140cf5551: xor rdx, rax
    rdx = v5468;

    // 0x140cf5558: mov rcx, rdx
    rcx = v5479;

    // 0x140cf555f: mov rsi, rdx
    rsi = v5479;

    // 0x140cf557b: mov rax, qword ptr [rbp - 0xa8]
    rax = v3141;

    // 0x140cf5582: add rax, r14
    rax = t81;

    // 0x140cf5589: add r14, r15
    r14 = t82;

    // 0x140cf558c: mov rax, rsi
    rax = v5519;

    // 0x140cf558f: sub rax, r14
    rax = t83;

    // 0x140cf559c: add rsi, rax
    rsi = t84;

    // 0x140cf55a9: mov r13, qword ptr [rbp - 0x70]
    r13 = v3258;

    // 0x140cf55ad: mov rdi, r13
    rdi = v5588;

    // 0x140cf55b0: xor rdi, rdx
    rdi = v5586;

    // 0x140cf55b7: mov rcx, rdi
    rcx = v5599;

    // 0x140cf55be: mov rax, rdi
    rax = v5599;

    // 0x140cf55d2: mov r11, r13
    r11 = v5588;

    // 0x140cf55d5: mov r9, r13
    r9 = v5588;

    // 0x140cf55d8: xor r11, r10
    r11 = v5628;

    // 0x140cf55df: mov rcx, r11
    rcx = v5641;

    // 0x140cf55e6: mov rbx, r11
    rbx = v5641;

    // 0x140cf55fe: mov rdx, rsi
    rdx = v5578;

    // 0x140cf5601: imul rdx, r8
    rdx = v5692;

    // 0x140cf560c: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2984;

    // 0x140cf5615: add r14, rdx
    r14 = t85;

    // 0x140cf5622: sub rdx, r14
    rdx = t86;

    // 0x140cf562c: imul rdx, rcx
    rdx = v5730;

    // 0x140cf5630: mov r13, rdx
    r13 = v5751;

    // 0x140cf5653: mov rdi, r9
    rdi = v5632;

    // 0x140cf5656: xor rdi, rdx
    rdi = v5780;

    // 0x140cf565d: mov rcx, rdi
    rcx = v5791;

    // 0x140cf5664: mov r10, rdi
    r10 = v5791;

    // 0x140cf568a: mov r12, rdx
    r12 = v5855;

    // 0x140cf569e: mov rdi, r9
    rdi = v5632;

    // 0x140cf56a1: xor rdi, rdx
    rdi = v5870;

    // 0x140cf56a8: mov rcx, rdi
    rcx = v5881;

    // 0x140cf56af: mov r10, rdi
    r10 = v5881;

    // 0x140cf56b9: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4323;

    // 0x140cf56bd: mov r8, qword ptr [rbp - 0x40]
    r8 = v4350;

    // 0x140cf56c1: mov r11, qword ptr [rbp - 0x10]
    r11 = v4381;

    // 0x140cf56fa: xor r9, rdi
    r9 = v5987;

    // 0x140cf5701: mov rcx, r9
    rcx = v5996;

    // 0x140cf5708: mov r10, r9
    r10 = v5996;

    // 0x140cf5723: sub r10, r14
    r10 = t87;

    // 0x140cf5726: mov rdi, r13
    rdi = v5755;

    // 0x140cf5730: sub r10, r13
    r10 = t88;

    // 0x140cf573d: add r13, r10
    r13 = t89;

    // 0x140cf574a: mov r12, qword ptr [rbp - 0x138]
    r12 = v3310;

    // 0x140cf5751: mov rax, r12
    rax = v6095;

    // 0x140cf5754: xor rax, r10
    rax = t90;

    // 0x140cf5757: imul rax, r10
    rax = t91;

    // 0x140cf575b: mov rcx, rax
    rcx = v6106;

    // 0x140cf575e: shr rcx, 0x3c
    rcx = t92;

    // 0x140cf5762: mov rdx, rax
    rdx = v6106;

    // 0x140cf5765: shr rdx, 0x20
    rdx = t93;

    // 0x140cf5769: shr rdx, cl
    rdx = t94;

    // 0x140cf5779: lea rcx, [rdi + r13]
    rcx = v6062;

    // 0x140cf5784: add rcx, r14
    rcx = t95;

    // 0x140cf5791: sub r11, rcx
    r11 = t96;

    // 0x140cf5794: xor rdx, rax
    rdx = t97;

    // 0x140cf5797: imul rdx, r10
    rdx = t98;

    // 0x140cf57a5: mov r10, r12
    r10 = v6095;

    // 0x140cf57a8: xor r10, rax
    r10 = t99;

    // 0x140cf57ab: imul r10, rax
    r10 = t100;

    // 0x140cf57af: mov rcx, r10
    rcx = v6212;

    // 0x140cf57b2: shr rcx, 0x3c
    rcx = t101;

    // 0x140cf57b6: mov rbx, r10
    rbx = v6212;

    // 0x140cf57b9: shr rbx, 0x20
    rbx = t102;

    // 0x140cf57bd: shr rbx, cl
    rbx = t103;

    // 0x140cf57c0: xor rbx, r10
    rbx = t104;

    // 0x140cf57c3: imul rbx, rax
    rbx = t105;

    // 0x140cf57c7: mov r8, qword ptr [rbp - 0x78]
    r8 = v3095;

    // 0x140cf57dc: xor rbx, rdx
    rbx = t106;

    // 0x140cf57ef: sete r10b
    r10 = t107;

    // 0x140cf57fd: mov rax, r12
    rax = v6095;

    // 0x140cf5800: xor rax, rsi
    rax = t108;

    // 0x140cf5803: imul rax, rsi
    rax = t109;

    // 0x140cf5807: mov rcx, rax
    rcx = v6317;

    // 0x140cf580a: shr rcx, 0x3c
    rcx = t110;

    // 0x140cf580e: mov rbx, rax
    rbx = v6317;

    // 0x140cf5811: shr rbx, 0x20
    rbx = t111;

    // 0x140cf5815: shr rbx, cl
    rbx = t112;

    // 0x140cf5822: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3206;

    // 0x140cf5826: mov r14, qword ptr [rbp - 0x50]
    r14 = v4061;

    // 0x140cf582e: xor rbx, rax
    rbx = t113;

    // 0x140cf5831: imul rbx, rsi
    rbx = t114;

    // 0x140cf5835: xor rbx, rdx
    rbx = t115;

    // 0x140cf5845: sete al
    rax = t116;

    // 0x140cf5855: mov rsi, r12
    rsi = v6095;

    // 0x140cf5858: xor rsi, r9
    rsi = t117;

    // 0x140cf585b: imul rsi, r9
    rsi = t118;

    // 0x140cf585f: mov rcx, rsi
    rcx = v6401;

    // 0x140cf5862: shr rcx, 0x3c
    rcx = t119;

    // 0x140cf5866: mov rbx, rsi
    rbx = v6401;

    // 0x140cf5869: shr rbx, 0x20
    rbx = t120;

    // 0x140cf586d: shr rbx, cl
    rbx = t121;

    // 0x140cf587a: mov r14, qword ptr [rbp - 0x120]
    r14 = v4119;

    // 0x140cf5885: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4402;

    // 0x140cf588c: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4429;

    // 0x140cf5893: mov r14, qword ptr [rbp - 0xf8]
    r14 = v4694;

    // 0x140cf589e: xor rbx, rsi
    rbx = t122;

    // 0x140cf58a1: imul rbx, r9
    rbx = t123;

    // 0x140cf58a5: mov esi, r10d
    rsi = t124;

    // 0x140cf58a8: and sil, al
    rsi = t125;

    // 0x140cf58ab: and sil, r8b
    rsi = t126;

    // 0x140cf58ae: xor rbx, rdx
    rbx = t127;

    // 0x140cf58c1: sete r14b
    r14 = t128;

    // 0x140cf58cf: xor r12, rdi
    r12 = t129;

    // 0x140cf58d2: imul r12, rdi
    r12 = t130;

    // 0x140cf58d6: mov rcx, r12
    rcx = v6518;

    // 0x140cf58d9: shr rcx, 0x3c
    rcx = t131;

    // 0x140cf58dd: mov rbx, r12
    rbx = v6518;

    // 0x140cf58e0: shr rbx, 0x20
    rbx = t132;

    // 0x140cf58e4: shr rbx, cl
    rbx = t133;

    // 0x140cf58e7: xor rbx, r12
    rbx = t134;

    // 0x140cf58ea: imul rbx, rdi
    rbx = t135;

    // 0x140cf58ee: xor rbx, rdx
    rbx = t136;

    // 0x140cf58f1: sub rbx, qword ptr [rbp - 0xb8]
    rbx = t137;

    // 0x140cf58f8: sub rbx, qword ptr [rbp - 0xc0]
    rbx = t138;

    // 0x140cf58ff: sub rbx, r13
    rbx = v6573;

    // 0x140cf5902: sub rbx, r11
    rbx = v6581;

    // 0x140cf590f: add rcx, rbx
    rcx = t139;

    // 0x140cf5912: add r15, qword ptr [rbp - 0x38]
    r15 = t140;

    // 0x140cf5916: add r15, qword ptr [rbp - 0xd0]
    r15 = t141;

    // 0x140cf591d: add r15, qword ptr [rbp - 0xc8]
    r15 = t142;

    // 0x140cf5924: add r15, r11
    r15 = v6623;

    // 0x140cf5931: add rax, r15
    rax = t143;

    // 0x140cf593f: mov rdi, rdx
    rdi = v6651;

    // 0x140cf5942: add rax, rcx
    rax = v6641;

    // 0x140cf5953: mov r12, qword ptr [rbp - 0x60]
    r12 = v2809;

    // 0x140cf595e: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3154;

    // 0x140cf5965: sub rcx, rdx
    rcx = t144;

    // 0x140cf5972: add rax, rcx
    rax = t145;

    // 0x140cf5975: mov r15, qword ptr [rbp - 0x118]
    r15 = v4486;

    // 0x140cf597c: mov rcx, r15
    rcx = v6722;

    // 0x140cf597f: mov rbx, qword ptr [rbp - 0x150]
    rbx = v2828;

    // 0x140cf5986: or rcx, rbx
    rcx = v6726;

    // 0x140cf5989: mov rsi, rcx
    rsi = v6728;

    // 0x140cf598c: or rsi, qword ptr [rbp - 0x18]
    rsi = v5448;

    // 0x140cf5990: mov r8, rsi
    r8 = v6737;

    // 0x140cf5993: imul r8, rax
    r8 = v6714;

    // 0x140cf59a7: sub r9, r8
    r9 = t146;

    // 0x140cf59b4: add r11, r9
    r11 = t147;

    // 0x140cf59b7: mov r9, rdi
    r9 = v6662;

    // 0x140cf59ba: or r9, qword ptr [rbp - 0x40]
    r9 = v6263;

    // 0x140cf59c2: sub rax, r8
    rax = t148;

    // 0x140cf59c5: add r8, rdx
    r8 = t149;

    // 0x140cf59c8: imul r11, qword ptr [rbp - 0x28]
    r11 = v6777;

    // 0x140cf59cd: sub rax, r11
    rax = t150;

    // 0x140cf59d0: add r8, r11
    r8 = t151;

    // 0x140cf59dd: add r11, r8
    r11 = t152;

    // 0x140cf59e0: or r9, qword ptr [rbp - 0x10]
    r9 = v6137;

    // 0x140cf59e8: add r11, rax
    r11 = v6843;

    // 0x140cf59f1: mov rax, qword ptr [rbp - 0x68]
    rax = v2984;

    // 0x140cf59fc: or rax, rbx
    rax = v6890;

    // 0x140cf59ff: and r14b, byte ptr [rbp - 0x50]
    r14 = t153;

    // 0x140cf5a03: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3095;

    // 0x140cf5a0d: or rdx, rax
    rdx = v6897;

    // 0x140cf5a14: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5855;

    // 0x140cf5a1d: or rdi, rdx
    rdi = v6927;

    // 0x140cf5a27: or r10, rdi
    r10 = v6945;

    // 0x140cf5a2c: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3782;

    // 0x140cf5a33: or rdx, qword ptr [rbp - 0x148]
    rdx = v3704;

    // 0x140cf5a3d: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5344;

    // 0x140cf5a59: or rax, r10
    rax = v6961;

    // 0x140cf5a66: imul r8, rax
    r8 = v7025;

    // 0x140cf5a74: mul rdx
    rax = v7031;

    // 0x140cf5a77: add rdx, r8
    rdx = v7027;

    // 0x140cf5a94: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3180;

    // 0x140cf5a9f: mov r10, qword ptr [rbp - 0x168]
    r10 = v3167;

    // 0x140cf5aad: add rdx, r10
    rdx = v7074;

    // 0x140cf5ab0: add rdx, r8
    rdx = v7068;

    // 0x140cf5abd: mov r12, qword ptr [rbp - 0x170]
    r12 = v3219;

    // 0x140cf5ac4: mov r8, r12
    r8 = v7101;

    // 0x140cf5ac7: and r8, r10
    r8 = t154;

    // 0x140cf5aca: lea r8, [r15 + r8*2]
    r8 = t155;

    // 0x140cf5ace: add r10, r12
    r10 = t156;

    // 0x140cf5ad1: mov rbx, r10
    rbx = v7114;

    // 0x140cf5ad4: sub r10, r8
    r10 = t157;

    // 0x140cf5ad7: mov r14, r12
    r14 = v7101;

    // 0x140cf5ae4: and r14, r8
    r14 = t158;

    // 0x140cf5ae7: and rbx, r8
    rbx = t159;

    // 0x140cf5aea: and r10, r8
    r10 = t160;

    // 0x140cf5aed: mov r8, r12
    r8 = v7101;

    // 0x140cf5af0: shr r8, 0x23
    r8 = t161;

    // 0x140cf5af4: mov r15, r12
    r15 = v7101;

    // 0x140cf5af7: mov r13, r12
    r13 = v7101;

    // 0x140cf5afa: shr r15, 0x22
    r15 = t162;

    // 0x140cf5afe: and r15d, 0x1a80e726
    r15 = t163;

    // 0x140cf5b0b: seta r12b
    r12 = t164;

    // 0x140cf5b0f: or r12d, r15d
    r12 = t165;

    // 0x140cf5b15: mov rdi, qword ptr [rbp - 0x130]
    rdi = v2805;

    // 0x140cf5b1c: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6664;

    // 0x140cf5b2f: adc r8d, 0
    r8 = t166;

    // 0x140cf5b33: sub r8d, r12d
    r8 = t167;

    // 0x140cf5b36: add r8d, 0x1d407393
    r8 = t168;

    // 0x140cf5b3d: shl r8, 0x23
    r8 = t169;

    // 0x140cf5b41: or r8, r10
    r8 = t170;

    // 0x140cf5b44: mov r11, qword ptr [rbp - 0x178]
    r11 = v3193;

    // 0x140cf5b4b: sub r11, r8
    r11 = t171;

    // 0x140cf5b4e: mov rax, rsi
    rax = v6737;

    // 0x140cf5b51: imul rax, r11
    rax = v7309;

    // 0x140cf5b5f: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2809;

    // 0x140cf5b66: sub rdx, r8
    rdx = t172;

    // 0x140cf5b69: sub rdx, rax
    rdx = t173;

    // 0x140cf5b76: add r10, rdx
    r10 = t174;

    // 0x140cf5b79: mov rdx, r11
    rdx = v7309;

    // 0x140cf5b7f: add rax, r8
    rax = t175;

    // 0x140cf5b82: mov r14, qword ptr [rbp - 0x28]
    r14 = v5738;

    // 0x140cf5b86: imul r10, r14
    r10 = v7352;

    // 0x140cf5b8a: add rax, r10
    rax = t176;

    // 0x140cf5b8d: sub rdx, r10
    rdx = t177;

    // 0x140cf5b94: add rdx, rax
    rdx = v7384;

    // 0x140cf5b9b: sub r13, r8
    r13 = t178;

    // 0x140cf5b9e: or rcx, r14
    rcx = v7378;

    // 0x140cf5ba1: or rcx, qword ptr [rbp - 0x10]
    rcx = v7431;

    // 0x140cf5ba5: mov r11, qword ptr [rbp - 0x20]
    r11 = v6787;

    // 0x140cf5ba9: or rcx, r11
    rcx = v7438;

    // 0x140cf5bac: mov r10, qword ptr [rbp - 0x18]
    r10 = v5448;

    // 0x140cf5bb3: imul rcx, r13
    rcx = v7423;

    // 0x140cf5bb7: add rcx, r8
    rcx = t179;

    // 0x140cf5bbe: mov r12, qword ptr [rbp - 0x98]
    r12 = v3428;

    // 0x140cf5bc5: mov r8, qword ptr [rbp - 0x180]
    r8 = v3245;

    // 0x140cf5bcc: sub r8, r12
    r8 = v7488;

    // 0x140cf5bcf: mov rax, rsi
    rax = v6737;

    // 0x140cf5bd2: imul rax, r8
    rax = v7490;

    // 0x140cf5be3: sub rcx, r12
    rcx = v7506;

    // 0x140cf5be6: sub rcx, rax
    rcx = t180;

    // 0x140cf5bf3: add rdx, rcx
    rdx = t181;

    // 0x140cf5bf6: mov rcx, r8
    rcx = v7490;

    // 0x140cf5bfc: add rax, r12
    rax = v7500;

    // 0x140cf5bff: imul rdx, r14
    rdx = v7531;

    // 0x140cf5c03: add rax, rdx
    rax = t182;

    // 0x140cf5c06: sub rcx, rdx
    rcx = t183;

    // 0x140cf5c0d: add rcx, rax
    rcx = v7561;

    // 0x140cf5c17: mov r8, qword ptr [rbp - 0x70]
    r8 = v3258;

    // 0x140cf5c1b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3847;

    // 0x140cf5c22: sub rcx, r8
    rcx = v7602;

    // 0x140cf5c25: mov r13, qword ptr [rbp - 0x110]
    r13 = v5404;

    // 0x140cf5c3e: sub rax, rcx
    rax = v7620;

    // 0x140cf5c45: add rax, rcx
    rax = v7614;

    // 0x140cf5c4f: mov rdx, rax
    rdx = v7646;

    // 0x140cf5c52: sub rdx, r8
    rdx = v7654;

    // 0x140cf5c55: add rdx, qword ptr [rbp - 0x58]
    rdx = v4634;

    // 0x140cf5c59: imul rdx, r14
    rdx = v7664;

    // 0x140cf5c5d: add rcx, rdx
    rcx = v7672;

    // 0x140cf5c67: add rax, rcx
    rax = v7676;

    // 0x140cf5c71: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3284;

    // 0x140cf5c78: mov rax, qword ptr [rbp - 0x188]
    rax = v3336;

    // 0x140cf5c7f: sub rax, rcx
    rax = t184;

    // 0x140cf5c86: add rax, rcx
    rax = v7715;

    // 0x140cf5c9d: mov r14, rbx
    r14 = v7325;

    // 0x140cf5ca0: mov r15, qword ptr [rbp - 0x190]
    r15 = v3297;

    // 0x140cf5ca7: sub r11, r15
    r11 = t185;

    // 0x140cf5cb4: mov r10, r12
    r10 = v7486;

    // 0x140cf5cb7: xor r10, rdx
    r10 = v7771;

    // 0x140cf5cbe: mov rcx, r10
    rcx = v7782;

    // 0x140cf5cc5: mov r8, r10
    r8 = v7782;

    // 0x140cf5cd9: add rax, r11
    rax = t186;

    // 0x140cf5ce6: xor r12, r11
    r12 = v7821;

    // 0x140cf5ced: mov rcx, r12
    rcx = v7830;

    // 0x140cf5cf4: mov rbx, r12
    rbx = v7830;

    // 0x140cf5d2a: imul rax, r13
    rax = v7813;

    // 0x140cf5d2e: mov r11, r15
    r11 = v7761;

    // 0x140cf5d31: add r11, rax
    r11 = t187;

    // 0x140cf5d34: sub rdx, r11
    rdx = t188;

    // 0x140cf5d41: add rcx, rdx
    rcx = t189;

    // 0x140cf5d44: mov r12, qword ptr [rbp - 0x18]
    r12 = v5448;

    // 0x140cf5d48: imul rcx, r12
    rcx = v7927;

    // 0x140cf5d4c: add r11, rcx
    r11 = t190;

    // 0x140cf5d4f: add rcx, rax
    rcx = t191;

    // 0x140cf5d5c: mov r15, r14
    r15 = v7759;

    // 0x140cf5d62: mov r8, qword ptr [rbp - 0x90]
    r8 = v3323;

    // 0x140cf5d69: sub r8, rax
    r8 = t192;

    // 0x140cf5d76: add r8, rdx
    r8 = t193;

    // 0x140cf5d79: imul rsi, r8
    rsi = v7980;

    // 0x140cf5d7d: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3284;

    // 0x140cf5d84: sub r10, rsi
    r10 = t194;

    // 0x140cf5d87: sub r10, rax
    r10 = t195;

    // 0x140cf5d8a: add r10, rdx
    r10 = t196;

    // 0x140cf5d8d: mov r14, qword ptr [rbp - 0x28]
    r14 = v5738;

    // 0x140cf5d91: imul r10, r14
    r10 = v8010;

    // 0x140cf5d95: sub r8, r10
    r8 = t197;

    // 0x140cf5d98: sub r8, rsi
    r8 = t198;

    // 0x140cf5d9f: or r9, r14
    r9 = v8018;

    // 0x140cf5da2: neg rcx
    rcx = t199;

    // 0x140cf5da5: imul rcx, r9
    rcx = v8051;

    // 0x140cf5da9: add rcx, r11
    rcx = t200;

    // 0x140cf5db3: add rsi, rax
    rsi = t201;

    // 0x140cf5db6: add rsi, r10
    rsi = t202;

    // 0x140cf5dc3: add rax, rsi
    rax = t203;

    // 0x140cf5dc6: add rax, r8
    rax = v8100;

    // 0x140cf5ddd: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3141;

    // 0x140cf5e08: imul rcx, r12
    rcx = v8156;

    // 0x140cf5e20: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3232;

    // 0x140cf5e2a: add rax, qword ptr [rbp - 0x38]
    rax = t204;

    // 0x140cf5e3f: mov r8, r13
    r8 = v7612;

    // 0x140cf5e42: imul rax, r13
    rax = v8228;

    // 0x140cf5e50: imul r8, rcx
    r8 = v8236;

    // 0x140cf5e61: imul rcx, r12
    rcx = v8244;

    // 0x140cf5e75: imul rdx, r14
    rdx = v8266;

    // 0x140cf5e8e: sub r8, rsi
    r8 = v8278;

    // 0x140cf5e91: mov r10, r8
    r10 = v8300;

    // 0x140cf5eaf: add rax, rsi
    rax = v8340;

    // 0x140cf5eb2: add rax, r8
    rax = v8348;

    // 0x140cf5ec2: add rcx, qword ptr [rbp - 0x30]
    rcx = t205;

    // 0x140cf5ec6: mov r12, rdi
    r12 = v7218;

    // 0x140cf5ed0: pop rbp
    rbp = v2057;

    // 0x14043a09c: mov rsp, r12
    rsp = v8382;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6862;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7404;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7467;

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
    r9 = v7581;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7696;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7731;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8063;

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
    rdx = v8108;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043a0ac: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t206;
    *(uint8_t*)0x7fff001fee4e = t207;
    *(uint8_t*)0x7fff001fee4d = t208;
    *(uint8_t*)0x7fff001fee4c = t209;
    *(uint8_t*)0x7fff001fee4b = t210;
    *(uint8_t*)0x7fff001fee4a = t211;
    *(uint8_t*)0x7fff001fee49 = t212;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t213;
    *(uint8_t*)0x7fff001fee76 = t214;
    *(uint8_t*)0x7fff001fee75 = t215;
    *(uint8_t*)0x7fff001fee74 = t216;
    *(uint8_t*)0x7fff001fee73 = t217;
    *(uint8_t*)0x7fff001fee72 = t218;
    *(uint8_t*)0x7fff001fee71 = t219;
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
    *(uint8_t*)0x7fff001fee97 = t220;
    *(uint8_t*)0x7fff001fee96 = t221;
    *(uint8_t*)0x7fff001fee95 = t222;
    *(uint8_t*)0x7fff001fee94 = t223;
    *(uint8_t*)0x7fff001fee93 = t224;
    *(uint8_t*)0x7fff001fee92 = t225;
    *(uint8_t*)0x7fff001fee91 = t226;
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
    *(uint8_t*)0x7fff001feecf = t227;
    *(uint8_t*)0x7fff001feece = t228;
    *(uint8_t*)0x7fff001feecd = t229;
    *(uint8_t*)0x7fff001feecc = t230;
    *(uint8_t*)0x7fff001feecb = t231;
    *(uint8_t*)0x7fff001feeca = t232;
    *(uint8_t*)0x7fff001feec9 = t233;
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
    *(uint8_t*)0x7fff001fee27 = t234;
    *(uint8_t*)0x7fff001fee26 = t235;
    *(uint8_t*)0x7fff001fee25 = t236;
    *(uint8_t*)0x7fff001fee24 = t237;
    *(uint8_t*)0x7fff001fee23 = t238;
    *(uint8_t*)0x7fff001fee22 = t239;
    *(uint8_t*)0x7fff001fee21 = t240;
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
    *(uint8_t*)0x7fff001fef2f = t241;
    *(uint8_t*)0x7fff001fef2e = t242;
    *(uint8_t*)0x7fff001fef2d = t243;
    *(uint8_t*)0x7fff001fef2c = t244;
    *(uint8_t*)0x7fff001fef2b = t245;
    *(uint8_t*)0x7fff001fef2a = t246;
    *(uint8_t*)0x7fff001fef29 = t247;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t248;
    *(uint8_t*)0x7fff001fef3e = t249;
    *(uint8_t*)0x7fff001fef3d = t250;
    *(uint8_t*)0x7fff001fef3c = t251;
    *(uint8_t*)0x7fff001fef3b = t252;
    *(uint8_t*)0x7fff001fef3a = t253;
    *(uint8_t*)0x7fff001fef39 = t254;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t255;
    *(uint8_t*)0x7fff001fef46 = t256;
    *(uint8_t*)0x7fff001fef45 = t257;
    *(uint8_t*)0x7fff001fef44 = t258;
    *(uint8_t*)0x7fff001fef43 = t259;
    *(uint8_t*)0x7fff001fef42 = t260;
    *(uint8_t*)0x7fff001fef41 = t261;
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
    *(uint8_t*)0x7fff001fef67 = t262;
    *(uint8_t*)0x7fff001fef66 = t263;
    *(uint8_t*)0x7fff001fef65 = t264;
    *(uint8_t*)0x7fff001fef64 = t265;
    *(uint8_t*)0x7fff001fef63 = t266;
    *(uint8_t*)0x7fff001fef62 = t267;
    *(uint8_t*)0x7fff001fef61 = t268;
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
    *(uint8_t*)0x7fff001fef97 = t269;
    *(uint8_t*)0x7fff001fef96 = t270;
    *(uint8_t*)0x7fff001fef95 = t271;
    *(uint8_t*)0x7fff001fef94 = t272;
    *(uint8_t*)0x7fff001fef93 = t273;
    *(uint8_t*)0x7fff001fef92 = t274;
    *(uint8_t*)0x7fff001fef91 = t275;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t276;
    *(uint8_t*)0x7fff001fef9e = t277;
    *(uint8_t*)0x7fff001fef9d = t278;
    *(uint8_t*)0x7fff001fef9c = t279;
    *(uint8_t*)0x7fff001fef9b = t280;
    *(uint8_t*)0x7fff001fef9a = t281;
    *(uint8_t*)0x7fff001fef99 = t282;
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
    *(uint8_t*)0x7fff001fefb7 = t283;
    *(uint8_t*)0x7fff001fefb6 = t284;
    *(uint8_t*)0x7fff001fefb5 = t285;
    *(uint8_t*)0x7fff001fefb4 = t286;
    *(uint8_t*)0x7fff001fefb3 = t287;
    *(uint8_t*)0x7fff001fefb2 = t288;
    *(uint8_t*)0x7fff001fefb1 = t289;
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

    // 0x1403c8907: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14018249d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401824ab: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401824c0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140cf4ca4: push rbp
    *(uint8_t*)0x7fff001fee37 = t262;
    *(uint8_t*)0x7fff001fee36 = t263;
    *(uint8_t*)0x7fff001fee35 = t264;
    *(uint8_t*)0x7fff001fee34 = t265;
    *(uint8_t*)0x7fff001fee33 = t266;
    *(uint8_t*)0x7fff001fee32 = t267;
    *(uint8_t*)0x7fff001fee31 = t268;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140cf4cce: cmp r12, rax
    *(bytes<0>*)<sym> = 0x326d38286f09b613;

    // 0x140cf4cd7: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2828;

    // 0x140cf4cea: cmp r12, rax
    *(bytes<0>*)<sym> = 0x326d38286f09b614;

    // 0x140cf4cf3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2860;

    // 0x140cf4d18: cmp r9, rcx
    *(bytes<0>*)<sym> = t290;

    // 0x140cf4d1b: mov eax, edi
    *(bytes<0>*)<sym> = t291;

    // 0x140cf4d1d: adc eax, 0
    *(bytes<0>*)<sym> = t292;

    // 0x140cf4d3c: cmp r12, rax
    *(bytes<0>*)<sym> = 0x18090fbe44c02e07;

    // 0x140cf4d50: cmp r12, rax
    *(bytes<0>*)<sym> = 0x18090fbe44c02e08;

    // 0x140cf4d6e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2995;

    // 0x140cf4d75: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3008;

    // 0x140cf4d93: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2984;

    // 0x140cf4da7: cmp r12, r9
    *(bytes<0>*)<sym> = 0xa27de7bb86cb2408;

    // 0x140cf4dae: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3095;

    // 0x140cf4dc1: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2805;

    // 0x140cf4dcc: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0xba;
    *(uint8_t*)0x7fff001fed8e = 0xc7;
    *(uint8_t*)0x7fff001fed8d = 0x3c;
    *(uint8_t*)0x7fff001fed8c = 0x7e;
    *(uint8_t*)0x7fff001fed8b = 0xef;
    *(uint8_t*)0x7fff001fed8a = 0x49;
    *(uint8_t*)0x7fff001fed89 = 0xcb;
    *(uint64_t*)0x7fff001fed88 = v3141;

    // 0x140cf4dd7: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t293;
    *(uint8_t*)0x7fff001fecde = t294;
    *(uint8_t*)0x7fff001fecdd = t295;
    *(uint8_t*)0x7fff001fecdc = t296;
    *(uint8_t*)0x7fff001fecdb = t297;
    *(uint8_t*)0x7fff001fecda = t298;
    *(uint8_t*)0x7fff001fecd9 = t299;
    *(uint64_t*)0x7fff001fecd8 = v3154;

    // 0x140cf4de2: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3167;

    // 0x140cf4ded: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3180;

    // 0x140cf4df8: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = t300;
    *(uint8_t*)0x7fff001fecbe = t301;
    *(uint8_t*)0x7fff001fecbd = t302;
    *(uint8_t*)0x7fff001fecbc = t303;
    *(uint8_t*)0x7fff001fecbb = t304;
    *(uint8_t*)0x7fff001fecba = t305;
    *(uint8_t*)0x7fff001fecb9 = t306;
    *(uint64_t*)0x7fff001fecb8 = v3193;

    // 0x140cf4e03: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3206;

    // 0x140cf4e0b: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = t307;
    *(uint8_t*)0x7fff001fecc6 = t308;
    *(uint8_t*)0x7fff001fecc5 = t309;
    *(uint8_t*)0x7fff001fecc4 = t310;
    *(uint8_t*)0x7fff001fecc3 = t311;
    *(uint8_t*)0x7fff001fecc2 = t312;
    *(uint8_t*)0x7fff001fecc1 = t313;
    *(uint64_t*)0x7fff001fecc0 = v3219;

    // 0x140cf4e19: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3232;

    // 0x140cf4e27: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = t314;
    *(uint8_t*)0x7fff001fecb6 = t315;
    *(uint8_t*)0x7fff001fecb5 = t316;
    *(uint8_t*)0x7fff001fecb4 = t317;
    *(uint8_t*)0x7fff001fecb3 = t318;
    *(uint8_t*)0x7fff001fecb2 = t319;
    *(uint8_t*)0x7fff001fecb1 = t320;
    *(uint64_t*)0x7fff001fecb0 = v3245;

    // 0x140cf4e35: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3258;

    // 0x140cf4e40: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t321;
    *(uint8_t*)0x7fff001fee26 = t322;
    *(uint8_t*)0x7fff001fee25 = t323;
    *(uint8_t*)0x7fff001fee24 = t324;
    *(uint8_t*)0x7fff001fee23 = t325;
    *(uint8_t*)0x7fff001fee22 = t326;
    *(uint8_t*)0x7fff001fee21 = t327;
    *(uint64_t*)0x7fff001fee20 = v3271;

    // 0x140cf4e4b: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t328;
    *(uint8_t*)0x7fff001fed96 = t329;
    *(uint8_t*)0x7fff001fed95 = t330;
    *(uint8_t*)0x7fff001fed94 = t331;
    *(uint8_t*)0x7fff001fed93 = t332;
    *(uint8_t*)0x7fff001fed92 = t333;
    *(uint8_t*)0x7fff001fed91 = t334;
    *(uint64_t*)0x7fff001fed90 = v3284;

    // 0x140cf4e59: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = t335;
    *(uint8_t*)0x7fff001feca6 = t336;
    *(uint8_t*)0x7fff001feca5 = t337;
    *(uint8_t*)0x7fff001feca4 = t338;
    *(uint8_t*)0x7fff001feca3 = t339;
    *(uint8_t*)0x7fff001feca2 = t340;
    *(uint8_t*)0x7fff001feca1 = t341;
    *(uint64_t*)0x7fff001feca0 = v3297;

    // 0x140cf4e67: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t342;
    *(uint8_t*)0x7fff001fecfe = t343;
    *(uint8_t*)0x7fff001fecfd = t344;
    *(uint8_t*)0x7fff001fecfc = t345;
    *(uint8_t*)0x7fff001fecfb = t346;
    *(uint8_t*)0x7fff001fecfa = t347;
    *(uint8_t*)0x7fff001fecf9 = t348;
    *(uint64_t*)0x7fff001fecf8 = v3310;

    // 0x140cf4e75: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t349;
    *(uint8_t*)0x7fff001feda6 = t350;
    *(uint8_t*)0x7fff001feda5 = t351;
    *(uint8_t*)0x7fff001feda4 = t352;
    *(uint8_t*)0x7fff001feda3 = t353;
    *(uint8_t*)0x7fff001feda2 = t354;
    *(uint8_t*)0x7fff001feda1 = t355;
    *(uint64_t*)0x7fff001feda0 = v3323;

    // 0x140cf4e83: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = 0x2a;
    *(uint8_t*)0x7fff001fecae = 0x80;
    *(uint8_t*)0x7fff001fecad = 0x5b;
    *(uint8_t*)0x7fff001fecac = 0xa;
    *(uint8_t*)0x7fff001fecab = 0x61;
    *(uint8_t*)0x7fff001fecaa = 0xfe;
    *(uint8_t*)0x7fff001feca9 = 0xa8;
    *(uint64_t*)0x7fff001feca8 = v3336;

    // 0x140cf4e8a: mov qword ptr [r10 + r9], r14
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x60;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x4;
    *(uint64_t*)0x7fff001ff038 = v3206;

    // 0x140cf4e9b: cmp r10, r9
    *(bytes<0>*)<sym> = t356;

    // 0x140cf4e9e: mov r11d, edi
    *(bytes<0>*)<sym> = t291;

    // 0x140cf4ea1: adc r11d, 0
    *(bytes<0>*)<sym> = t357;

    // 0x140cf4eca: cmp r8, rcx
    *(bytes<0>*)<sym> = t358;

    // 0x140cf4ecd: adc edi, 0
    *(bytes<0>*)<sym> = t359;

    // 0x140cf4f42: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3428;

    // 0x140cf4f78: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3523;

    // 0x140cf4f9c: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3704;

    // 0x140cf4fe0: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3782;

    // 0x140cf500d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3847;

    // 0x140cf5056: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3815;

    // 0x140cf50cb: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0xf4;
    *(uint8_t*)0x7fff001fede6 = 0xe4;
    *(uint8_t*)0x7fff001fede5 = 0xfe;
    *(uint8_t*)0x7fff001fede4 = 0xee;
    *(uint8_t*)0x7fff001fede3 = 0x13;
    *(uint8_t*)0x7fff001fede2 = 0xcf;
    *(uint8_t*)0x7fff001fede1 = 0xc9;
    *(uint64_t*)0x7fff001fede0 = v4061;

    // 0x140cf50f6: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x28;
    *(uint8_t*)0x7fff001fed16 = 0xcc;
    *(uint8_t*)0x7fff001fed15 = 0xc3;
    *(uint8_t*)0x7fff001fed14 = 0x26;
    *(uint8_t*)0x7fff001fed13 = 0x64;
    *(uint8_t*)0x7fff001fed12 = 0x4c;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v4119;

    // 0x140cf51b3: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint64_t*)0x7fff001fede8 = v4323;

    // 0x140cf51be: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v4350;

    // 0x140cf51d7: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t360;
    *(uint8_t*)0x7fff001fee26 = t361;
    *(uint8_t*)0x7fff001fee25 = t362;
    *(uint8_t*)0x7fff001fee24 = t363;
    *(uint8_t*)0x7fff001fee23 = t364;
    *(uint8_t*)0x7fff001fee22 = t365;
    *(uint8_t*)0x7fff001fee21 = t366;
    *(uint64_t*)0x7fff001fee20 = v4381;

    // 0x140cf51e3: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v4402;

    // 0x140cf51f1: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4429;

    // 0x140cf5226: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4486;

    // 0x140cf5263: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf526b: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf5286: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x66;
    *(uint8_t*)0x7fff001fedde = 0xf8;
    *(uint8_t*)0x7fff001feddd = 0x57;
    *(uint8_t*)0x7fff001feddc = 0x81;
    *(uint8_t*)0x7fff001feddb = 0x9d;
    *(uint8_t*)0x7fff001fedda = 0x3f;
    *(uint8_t*)0x7fff001fedd9 = 0xf7;
    *(uint64_t*)0x7fff001fedd8 = v4634;

    // 0x140cf52b5: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x66;
    *(uint8_t*)0x7fff001fed3e = 0xf8;
    *(uint8_t*)0x7fff001fed3d = 0x57;
    *(uint8_t*)0x7fff001fed3c = 0x81;
    *(uint8_t*)0x7fff001fed3b = 0x9d;
    *(uint8_t*)0x7fff001fed3a = 0x3f;
    *(uint8_t*)0x7fff001fed39 = 0xf7;
    *(uint64_t*)0x7fff001fed38 = v4694;

    // 0x140cf53eb: cmp r10, rax
    *(bytes<0>*)<sym> = t367;

    // 0x140cf53f2: and r14d, esi
    *(bytes<0>*)<sym> = t368;

    // 0x140cf5489: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x6e;
    *(uint8_t*)0x7fff001fed4e = 0xc1;
    *(uint8_t*)0x7fff001fed4d = 0x7d;
    *(uint8_t*)0x7fff001fed4c = 0x25;
    *(uint8_t*)0x7fff001fed4b = 0x7;
    *(uint8_t*)0x7fff001fed4a = 0x25;
    *(uint8_t*)0x7fff001fed49 = 0x66;
    *(uint64_t*)0x7fff001fed48 = v5226;

    // 0x140cf54aa: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xe5;
    *(uint8_t*)0x7fff001fed46 = 0xb0;
    *(uint8_t*)0x7fff001fed45 = 0x88;
    *(uint8_t*)0x7fff001fed44 = 0xf7;
    *(uint8_t*)0x7fff001fed43 = 0x41;
    *(uint8_t*)0x7fff001fed42 = 0xf5;
    *(uint8_t*)0x7fff001fed41 = 0xd2;
    *(uint64_t*)0x7fff001fed40 = v5266;

    // 0x140cf54ed: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x81;
    *(uint8_t*)0x7fff001fed56 = 0xc3;
    *(uint8_t*)0x7fff001fed55 = 0x98;
    *(uint8_t*)0x7fff001fed54 = 0xba;
    *(uint8_t*)0x7fff001fed53 = 0x68;
    *(uint8_t*)0x7fff001fed52 = 0x59;
    *(uint8_t*)0x7fff001fed51 = 0x43;
    *(uint64_t*)0x7fff001fed50 = v5344;

    // 0x140cf54fa: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x78;
    *(uint8_t*)0x7fff001fedd6 = 0xd7;
    *(uint8_t*)0x7fff001fedd5 = 0x8c;
    *(uint8_t*)0x7fff001fedd4 = 0x37;
    *(uint8_t*)0x7fff001fedd3 = 0xd6;
    *(uint8_t*)0x7fff001fedd2 = 0x3e;
    *(uint8_t*)0x7fff001fedd1 = 0x98;
    *(uint64_t*)0x7fff001fedd0 = v2809;

    // 0x140cf5518: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5404;

    // 0x140cf553c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5448;

    // 0x140cf5574: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x7e;
    *(uint8_t*)0x7fff001fed0e = 0x96;
    *(uint8_t*)0x7fff001fed0d = 0xc5;
    *(uint8_t*)0x7fff001fed0c = 0xed;
    *(uint8_t*)0x7fff001fed0b = 0x2f;
    *(uint8_t*)0x7fff001fed0a = 0x1d;
    *(uint8_t*)0x7fff001fed09 = 0x44;
    *(uint64_t*)0x7fff001fed08 = v5519;

    // 0x140cf5585: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t369;
    *(uint8_t*)0x7fff001fedfe = t370;
    *(uint8_t*)0x7fff001fedfd = t371;
    *(uint8_t*)0x7fff001fedfc = t372;
    *(uint8_t*)0x7fff001fedfb = t373;
    *(uint8_t*)0x7fff001fedfa = t374;
    *(uint8_t*)0x7fff001fedf9 = t375;
    *(uint64_t*)0x7fff001fedf8 = v5539;

    // 0x140cf5605: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t376;
    *(uint8_t*)0x7fff001fed66 = t377;
    *(uint8_t*)0x7fff001fed65 = t378;
    *(uint8_t*)0x7fff001fed64 = t379;
    *(uint8_t*)0x7fff001fed63 = t380;
    *(uint8_t*)0x7fff001fed62 = t381;
    *(uint8_t*)0x7fff001fed61 = t382;
    *(uint64_t*)0x7fff001fed60 = v5694;

    // 0x140cf5628: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5738;

    // 0x140cf5640: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9543e04d81e251d1;

    // 0x140cf5646: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140cf5684: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9f09aaa86a2d59ed;

    // 0x140cf568d: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5855;

    // 0x140cf56c5: mov qword ptr [r8 + rcx], r11
    *(uint8_t*)0x7fff001ff037 = t383;
    *(uint8_t*)0x7fff001ff036 = t384;
    *(uint8_t*)0x7fff001ff035 = t385;
    *(uint8_t*)0x7fff001ff034 = t386;
    *(uint8_t*)0x7fff001ff033 = t387;
    *(uint8_t*)0x7fff001ff032 = t388;
    *(uint8_t*)0x7fff001ff031 = t389;
    *(uint64_t*)0x7fff001ff030 = v5914;

    // 0x140cf56e5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa775f0ecc058638f;

    // 0x140cf56ed: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x140cf571c: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t390;
    *(uint8_t*)0x7fff001fed7e = t391;
    *(uint8_t*)0x7fff001fed7d = t392;
    *(uint8_t*)0x7fff001fed7c = t393;
    *(uint8_t*)0x7fff001fed7b = t394;
    *(uint8_t*)0x7fff001fed7a = t395;
    *(uint8_t*)0x7fff001fed79 = t396;
    *(uint64_t*)0x7fff001fed78 = v5720;

    // 0x140cf5729: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t397;
    *(uint8_t*)0x7fff001fed76 = t398;
    *(uint8_t*)0x7fff001fed75 = t399;
    *(uint8_t*)0x7fff001fed74 = t400;
    *(uint8_t*)0x7fff001fed73 = t401;
    *(uint8_t*)0x7fff001fed72 = t402;
    *(uint8_t*)0x7fff001fed71 = t403;
    *(uint64_t*)0x7fff001fed70 = v5755;

    // 0x140cf5771: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6137;

    // 0x140cf577d: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t404;
    *(uint8_t*)0x7fff001fed6e = t405;
    *(uint8_t*)0x7fff001fed6d = t406;
    *(uint8_t*)0x7fff001fed6c = t407;
    *(uint8_t*)0x7fff001fed6b = t408;
    *(uint8_t*)0x7fff001fed6a = t409;
    *(uint8_t*)0x7fff001fed69 = t410;
    *(uint64_t*)0x7fff001fed68 = v6159;

    // 0x140cf57d4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6263;

    // 0x140cf57ec: cmp rbx, rax
    *(bytes<0>*)<sym> = t411;

    // 0x140cf582a: mov byte ptr [rcx + r14], dil
    *(uint8_t*)0x7fff001ff028 = 0x0;

    // 0x140cf5842: cmp rbx, rax
    *(bytes<0>*)<sym> = t412;

    // 0x140cf5881: mov byte ptr [rcx + r14], dil
    *(uint8_t*)0x7fff001ff020 = 0x0;

    // 0x140cf589a: mov qword ptr [rdi + rcx], r14
    *(uint8_t*)0x7fff001ff00f = 0x66;
    *(uint8_t*)0x7fff001ff00e = 0xf8;
    *(uint8_t*)0x7fff001ff00d = 0x57;
    *(uint8_t*)0x7fff001ff00c = 0x81;
    *(uint8_t*)0x7fff001ff00b = 0x9d;
    *(uint8_t*)0x7fff001ff00a = 0x3f;
    *(uint8_t*)0x7fff001ff009 = 0xf7;
    *(uint64_t*)0x7fff001ff008 = v6442;

    // 0x140cf58a5: mov esi, r10d
    *(bytes<0>*)<sym> = t413;

    // 0x140cf58be: cmp rbx, rcx
    *(bytes<0>*)<sym> = t414;

    // 0x140cf5945: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t415;
    *(uint8_t*)0x7fff001fee06 = t416;
    *(uint8_t*)0x7fff001fee05 = t417;
    *(uint8_t*)0x7fff001fee04 = t418;
    *(uint8_t*)0x7fff001fee03 = t419;
    *(uint8_t*)0x7fff001fee02 = t420;
    *(uint8_t*)0x7fff001fee01 = t421;
    *(uint64_t*)0x7fff001fee00 = v6664;

    // 0x140cf59be: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6787;

    // 0x140cf5afe: and r15d, 0x1a80e726
    *(bytes<0>*)<sym> = t422;

    // 0x140cf5b08: cmp r10, rbx
    *(bytes<0>*)<sym> = t423;

    // 0x140cf5b0f: or r12d, r15d
    *(bytes<0>*)<sym> = t424;

    // 0x140cf5b12: cmp rbx, r14
    *(bytes<0>*)<sym> = t425;

    // 0x140cf5b20: mov qword ptr [rdi], rbx
    *(uint8_t*)0x7fff001fee47 = t426;
    *(uint8_t*)0x7fff001fee46 = t427;
    *(uint8_t*)0x7fff001fee45 = t428;
    *(uint8_t*)0x7fff001fee44 = t429;
    *(uint8_t*)0x7fff001fee43 = t430;
    *(uint8_t*)0x7fff001fee42 = t431;
    *(uint8_t*)0x7fff001fee41 = t432;
    *(uint64_t*)0x7fff001fee40 = v7220;

    // 0x140cf5b23: mov qword ptr [rdi + 8], r11
    *(uint8_t*)0x7fff001fee4f = t433;
    *(uint8_t*)0x7fff001fee4e = t434;
    *(uint8_t*)0x7fff001fee4d = t435;
    *(uint8_t*)0x7fff001fee4c = t436;
    *(uint8_t*)0x7fff001fee4b = t437;
    *(uint8_t*)0x7fff001fee4a = t438;
    *(uint8_t*)0x7fff001fee49 = t439;
    *(uint64_t*)0x7fff001fee48 = v6862;

    // 0x140cf5b27: mov qword ptr [rdi + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7078;

    // 0x140cf5b2b: mov qword ptr [rdi + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7091;

    // 0x140cf5b2f: adc r8d, 0
    *(bytes<0>*)<sym> = t440;

    // 0x140cf5b33: sub r8d, r12d
    *(bytes<0>*)<sym> = t441;

    // 0x140cf5b36: add r8d, 0x1d407393
    *(bytes<0>*)<sym> = t442;

    // 0x140cf5b97: mov qword ptr [rdi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t443;
    *(uint8_t*)0x7fff001fee76 = t444;
    *(uint8_t*)0x7fff001fee75 = t445;
    *(uint8_t*)0x7fff001fee74 = t446;
    *(uint8_t*)0x7fff001fee73 = t447;
    *(uint8_t*)0x7fff001fee72 = t448;
    *(uint8_t*)0x7fff001fee71 = t449;
    *(uint64_t*)0x7fff001fee70 = v7404;

    // 0x140cf5bba: mov qword ptr [rdi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t450;
    *(uint8_t*)0x7fff001fee96 = t451;
    *(uint8_t*)0x7fff001fee95 = t452;
    *(uint8_t*)0x7fff001fee94 = t453;
    *(uint8_t*)0x7fff001fee93 = t454;
    *(uint8_t*)0x7fff001fee92 = t455;
    *(uint8_t*)0x7fff001fee91 = t456;
    *(uint64_t*)0x7fff001fee90 = v7467;

    // 0x140cf5c10: mov qword ptr [rdi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t457;
    *(uint8_t*)0x7fff001fef2e = t458;
    *(uint8_t*)0x7fff001fef2d = t459;
    *(uint8_t*)0x7fff001fef2c = t460;
    *(uint8_t*)0x7fff001fef2b = t461;
    *(uint8_t*)0x7fff001fef2a = t462;
    *(uint8_t*)0x7fff001fef29 = t463;
    *(uint64_t*)0x7fff001fef28 = v7581;

    // 0x140cf5c6a: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x66;
    *(uint8_t*)0x7fff001fef36 = 0xf8;
    *(uint8_t*)0x7fff001fef35 = 0x57;
    *(uint8_t*)0x7fff001fef34 = 0x81;
    *(uint8_t*)0x7fff001fef33 = 0x9d;
    *(uint8_t*)0x7fff001fef32 = 0x3f;
    *(uint8_t*)0x7fff001fef31 = 0xf7;
    *(uint64_t*)0x7fff001fef30 = v7696;

    // 0x140cf5c89: mov qword ptr [rdi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t464;
    *(uint8_t*)0x7fff001fef46 = t465;
    *(uint8_t*)0x7fff001fef45 = t466;
    *(uint8_t*)0x7fff001fef44 = t467;
    *(uint8_t*)0x7fff001fef43 = t468;
    *(uint8_t*)0x7fff001fef42 = t469;
    *(uint8_t*)0x7fff001fef41 = t470;
    *(uint64_t*)0x7fff001fef40 = v7731;

    // 0x140cf5dac: mov qword ptr [rdi + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t471;
    *(uint8_t*)0x7fff001fef66 = t472;
    *(uint8_t*)0x7fff001fef65 = t473;
    *(uint8_t*)0x7fff001fef64 = t474;
    *(uint8_t*)0x7fff001fef63 = t475;
    *(uint8_t*)0x7fff001fef62 = t476;
    *(uint8_t*)0x7fff001fef61 = t477;
    *(uint64_t*)0x7fff001fef60 = v8063;

    // 0x140cf5dc9: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t478;
    *(uint8_t*)0x7fff001fefb6 = t479;
    *(uint8_t*)0x7fff001fefb5 = t480;
    *(uint8_t*)0x7fff001fefb4 = t481;
    *(uint8_t*)0x7fff001fefb3 = t482;
    *(uint8_t*)0x7fff001fefb2 = t483;
    *(uint8_t*)0x7fff001fefb1 = t484;
    *(uint64_t*)0x7fff001fefb0 = v8108;

    // 0x140cf5e0f: mov qword ptr [rdi + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x49;
    *(uint8_t*)0x7fff001fefde = 0x3c;
    *(uint8_t*)0x7fff001fefdd = 0x1e;
    *(uint8_t*)0x7fff001fefdc = 0x2b;
    *(uint8_t*)0x7fff001fefdb = 0xd2;
    *(uint8_t*)0x7fff001fefda = 0x62;
    *(uint8_t*)0x7fff001fefd9 = 0x1c;
    *(uint64_t*)0x7fff001fefd8 = v8178;

    // 0x140cf5e2e: mov qword ptr [rdi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t485;
    *(uint8_t*)0x7fff001fefe6 = t486;
    *(uint8_t*)0x7fff001fefe5 = t487;
    *(uint8_t*)0x7fff001fefe4 = t488;
    *(uint8_t*)0x7fff001fefe3 = t489;
    *(uint8_t*)0x7fff001fefe2 = t490;
    *(uint8_t*)0x7fff001fefe1 = t491;
    *(uint64_t*)0x7fff001fefe0 = v8209;

    // 0x14043a09f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xa0;
    *(uint64_t*)0x7fff001fee38 = 0x14043a0a4;

    // 0x14043a0ac: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xa0;
    *(uint64_t*)0x7fff001feff8 = 0x14043a0b0;

    // 0x66f857819d400d81: add byte ptr [rax], al
    *(uint8_t*)0x66f857819d3ff757 = 0x7a;
```
