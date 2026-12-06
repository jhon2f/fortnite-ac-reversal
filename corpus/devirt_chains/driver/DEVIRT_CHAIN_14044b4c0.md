# Devirtualized pseudocode — chain driver_14044b4c0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044b4c0` |
| seed | `0xbff841024ae5d30b` |
| insns_emulated | `3727` |
| expected_insns | `1046` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cef68` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1021 |
| raw mem_writes | 6404 |
| stmts after lifting | 2335 |
| constant-only writes before fold | 1090 |
| constant-only writes after fold  | 1090 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 541 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cef6a
```

## CSE common sub-expressions

```
    t1 = (v3043 ^ v3041)
    t2 = (v3045 * v3041)
    t3 = (v3056 >> 0x3c)
    t4 = (v3065 >> 0x20)
    t5 = (v3067 >> (zext<64>(extract<7:0>(v3058)) & 0x3f))
    t6 = (v3074 ^ v3052)
    t7 = (v3081 * v3041)
    t8 = (v3094 ^ v3092)
    t9 = (v3096 * v3092)
   t10 = (v3107 >> 0x3c)
   t11 = (v3116 >> 0x20)
   t12 = (v3118 >> (zext<64>(extract<7:0>(v3109)) & 0x3f))
   t13 = (v3125 ^ v3103)
   t14 = (v3132 * v3092)
   t15 = (v3088 ^ v3139)
   t16 = (v3152 ^ v3143)
   t17 = (v3163 ^ v3161)
   t18 = (v3176 * v3161)
   t19 = (v3187 >> 0x3c)
   t20 = (v3196 >> 0x20)
   t21 = (v3198 >> (zext<64>(extract<7:0>(v3189)) & 0x3f))
   t22 = (v3205 ^ v3183)
   t23 = (v3212 * v3161)
   t24 = (v3219 ^ v3150)
   t25 = (v3241 ^ v3223)
   t26 = (v3243 | v3154)
   t27 = concat(0x0, ((v3262 == 1) ? 0x1 : 0x0))
   t28 = (v3268 ^ v3266)
   t29 = (v3270 * v3266)
   t30 = (v3281 >> 0x3c)
   t31 = (v3290 >> 0x20)
   t32 = (v3292 >> (zext<64>(extract<7:0>(v3283)) & 0x3f))
   t33 = (v3299 ^ v3277)
   t34 = (v3306 * v3266)
   t35 = (v3313 ^ v3150)
   t36 = concat(0x0, ((v3332 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3338)
   t38 = (v3405 ^ v3403)
   t39 = (v3407 * v3403)
   t40 = (v3418 >> 0x3c)
   t41 = (v3427 >> 0x20)
   t42 = (v3429 >> (zext<64>(extract<7:0>(v3420)) & 0x3f))
   t43 = (v3436 ^ v3414)
   t44 = (v3454 * v3403)
   t45 = (v3467 ^ v3465)
   t46 = (v3469 * v3465)
   t47 = (v3480 >> 0x3c)
   t48 = (v3489 >> 0x20)
   t49 = (v3491 >> (zext<64>(extract<7:0>(v3482)) & 0x3f))
   t50 = (v3498 ^ v3476)
   t51 = (v3505 * v3465)
   t52 = (v3512 ^ v3461)
   t53 = (v3525 ^ v3523)
   t54 = (v3538 * v3523)
   t55 = (v3549 >> 0x3c)
   t56 = (v3558 >> 0x20)
   t57 = (v3560 >> (zext<64>(extract<7:0>(v3551)) & 0x3f))
   t58 = (v3574 ^ v3516)
   t59 = (v3567 ^ v3545)
   t60 = (v3583 * v3523)
   t61 = (v3590 ^ v3461)
   t62 = (v3612 ^ v3594)
   t63 = (v3614 | v3576)
   t64 = (v3630 ^ v3628)
   t65 = (v3632 * v3628)
   t66 = (v3643 >> 0x3c)
   t67 = (v3652 >> 0x20)
   t68 = (v3654 >> (zext<64>(extract<7:0>(v3645)) & 0x3f))
   t69 = (v3661 ^ v3639)
   t70 = (v3668 * v3628)
   t71 = (v3675 ^ v3461)
   t72 = (v3686 ^ v3679)
   t73 = (v3688 | v3621)
   t74 = concat(0x0, ((v3707 == 1) ? 0x1 : 0x0))
   t75 = (v4481 * v4489)
   t76 = (v4495 + v4491)
   t77 = (v4519 + v4511)
   t78 = (v4718 * v4489)
   t79 = (v4726 + v4732)
   t80 = (v4765 ^ v4763)
   t81 = (v4767 * v4763)
   t82 = (v4778 >> 0x3c)
   t83 = (v4787 >> 0x20)
   t84 = (v4789 >> (zext<64>(extract<7:0>(v4780)) & 0x3f))
   t85 = (v4805 ^ v4803)
   t86 = (v4807 * v4803)
   t87 = (v4818 >> 0x3c)
   t88 = (v4827 >> 0x20)
   t89 = (v4829 >> (zext<64>(extract<7:0>(v4820)) & 0x3f))
   t90 = (v4796 ^ v4774)
   t91 = (v4843 * v4763)
   t92 = (v4836 ^ v4814)
   t93 = (v4854 * v4803)
   t94 = (v4850 ^ v4861)
   t95 = (v4872 + v4865)
   t96 = (v4884 ^ v4882)
   t97 = (v4886 * v4882)
   t98 = (v4897 >> 0x3c)
   t99 = (v4906 >> 0x20)
  t100 = (v4908 >> (zext<64>(extract<7:0>(v4899)) & 0x3f))
  t101 = (v4915 ^ v4893)
  t102 = (v4922 * v4882)
  t103 = (v4929 ^ v4861)
  t104 = (v4940 ^ v4933)
  t105 = (v4951 ^ v4949)
  t106 = (v4953 * v4949)
  t107 = (v4964 >> 0x3c)
  t108 = (v4973 >> 0x20)
  t109 = (v4975 >> (zext<64>(extract<7:0>(v4966)) & 0x3f))
  t110 = (v4982 ^ v4960)
  t111 = (v4989 * v4949)
  t112 = (v4996 ^ v4861)
  t113 = (v5007 ^ v5000)
  t114 = (v5009 | v4942)
  t115 = concat(0x0, ((v5028 == 1) ? 0x1 : 0x0))
  t116 = (v4208 ^ v5032)
  t117 = (v5034 * v5032)
  t118 = (v5045 >> 0x3c)
  t119 = (v5054 >> 0x20)
  t120 = (v5056 >> (zext<64>(extract<7:0>(v5047)) & 0x3f))
  t121 = (v5063 ^ v5041)
  t122 = (v5070 * v5032)
  t123 = (v5077 ^ v4861)
  t124 = concat(0x0, ((v5096 == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v5102)
  t126 = (v4874 * v5110)
  t127 = (v5336 - v5312)
  t128 = (v5476 - v5483)
  t129 = (v5499 + v5491)
  t130 = (v5515 ^ v5513)
  t131 = (v5517 * v5513)
  t132 = (v5528 >> 0x3c)
  t133 = (v5537 >> 0x20)
  t134 = (v5539 >> (zext<64>(extract<7:0>(v5530)) & 0x3f))
  t135 = (v5546 ^ v5524)
  t136 = (v5561 * v5513)
  t137 = (v5568 ^ v3461)
  t138 = (v5601 - v5553)
  t139 = (v5572 - v5553)
  t140 = (v5633 ^ v5631)
  t141 = (v5635 * v5631)
  t142 = (v5646 >> 0x3c)
  t143 = (v5655 >> 0x20)
  t144 = (v5657 >> (zext<64>(extract<7:0>(v5648)) & 0x3f))
  t145 = (v5671 + v5623)
  t146 = (v5664 ^ v5642)
  t147 = (v5681 * v5631)
  t148 = (v5688 ^ v3150)
  t149 = (v5726 - v5553)
  t150 = (v5752 - v5718)
  t151 = (v5776 + v5768)
  t152 = (v5718 + v4117)
  t153 = (v5802 + v5794)
  t154 = zext<?>(v5837)
  t155 = zext<?>(v5842)
  t156 = zext<?>(v5850)
  t157 = zext<?>(v5859)
  t158 = zext<?>(v5864)
  t159 = (v5873 >> 0x1e)
  t160 = (v5882 >> 0x1e)
  t161 = zext<?>(v5891)
  t162 = zext<?>(v5901)
  t163 = zext<?>(v5904)
  t164 = zext<?>(v5912)
  t165 = zext<?>(v5920)
  t166 = (v5928 >> 0x1f)
  t167 = (v5937 >> 0x1f)
  t168 = zext<?>(v5946)
  t169 = zext<?>(v5949)
  t170 = zext<?>(v5957)
  t171 = concat(0x0, (((~(v5975) & ~(v5979)) == 1) ? 0x1 : 0x0))
  t172 = concat(0x0, (((~(v5992) & ~(v5996)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v6000)
  t174 = zext<?>(v6011)
  t175 = zext<?>(v6019)
  t176 = zext<?>(v6028)
  t177 = zext<?>(v6037)
  t178 = (v6029 << 0x1f)
  t179 = (v5921 | v6045)
  t180 = (v6059 >> 0x3d)
  t181 = (v6068 >> 0x3d)
  t182 = zext<?>(v6077)
  t183 = (v6085 >> 0x3e)
  t184 = (v6094 >> 0x3e)
  t185 = concat(extract<63:8>(v5950), (((~(v6105) & ~(v6109)) == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v6113)
  t187 = concat(extract<63:8>(v6114), ((v6127 == 1) ? 0x1 : 0x0))
  t188 = concat(0x0, ((((~(v5975) & ~(v5979)) == 1) ? 0x1 : 0x0) & ((v6127 == 1) ? 0x1 : 0x0)))
  t189 = concat(0x0, (((((~(v5975) & ~(v5979)) == 1) ? 0x1 : 0x0) & ((v6127 == 1) ? 0x1 : 0x0)) | (((~(v6105) & ~(v6109)) == 1) ? 0x1 : 0x0)))
  t190 = concat(extract<63:8>(v6038), (((~(v6147) & ~(v6151)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v6155)
  t192 = zext<?>(v6164)
  t193 = concat(extract<63:8>(v6165), ((v6178 == 1) ? 0x1 : 0x0))
  t194 = concat(0x0, ((((~(v5992) & ~(v5996)) == 1) ? 0x1 : 0x0) & ((v6178 == 1) ? 0x1 : 0x0)))
  t195 = concat(0x0, (((((~(v5992) & ~(v5996)) == 1) ? 0x1 : 0x0) & ((v6178 == 1) ? 0x1 : 0x0)) | (((~(v6147) & ~(v6151)) == 1) ? 0x1 : 0x0)))
  t196 = concat(0x0, ((((((~(v5992) & ~(v5996)) == 1) ? 0x1 : 0x0) & ((v6178 == 1) ? 0x1 : 0x0)) | (((~(v6147) & ~(v6151)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6077)))
  t197 = concat(extract<63:8>(v6096), (extract<7:0>(v6096) + extract<7:0>(v6087)))
  t198 = concat(extract<63:8>(v6096), ((extract<7:0>(v6096) + extract<7:0>(v6087)) + (((((~(v5975) & ~(v5979)) == 1) ? 0x1 : 0x0) & ((v6127 == 1) ? 0x1 : 0x0)) | (((~(v6105) & ~(v6109)) == 1) ? 0x1 : 0x0))))
  t199 = concat(extract<63:8>(v6096), (((extract<7:0>(v6096) + extract<7:0>(v6087)) + (((((~(v5975) & ~(v5979)) == 1) ? 0x1 : 0x0) & ((v6127 == 1) ? 0x1 : 0x0)) | (((~(v6105) & ~(v6109)) == 1) ? 0x1 : 0x0))) - ((((((~(v5992) & ~(v5996)) == 1) ? 0x1 : 0x0) & ((v6178 == 1) ? 0x1 : 0x0)) | (((~(v6147) & ~(v6151)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6077))))
  t200 = (v6228 & v6052)
  t201 = zext<?>(v6238)
  t202 = (v6239 << 0x3e)
  t203 = (v6230 | v6241)
  t204 = (v6266 - v6248)
  t205 = (v6276 * v5103)
  t206 = (v6282 - v6248)
  t207 = (v6284 - v6278)
  t208 = (v6278 + v6248)
  t209 = (v6268 - v6308)
  t210 = (v5835 ^ v5840)
  t211 = (v6324 - v6306)
  t212 = (v6459 * v6461)
  t213 = (v6461 - v6452)
  t214 = (v6467 + v6475)
  t215 = (v6463 - v6514)
  t216 = (v6518 - v6452)
  t217 = (v6526 + v6475)
  t218 = (v6514 + v6452)
  t219 = (v6578 + v6570)
  t220 = (v6635 >> 0x18)
  t221 = zext<?>(v6646)
  t222 = zext<?>(v6649)
  t223 = zext<?>(v6657)
  t224 = zext<?>(v6665)
  t225 = zext<?>(v6668)
  t226 = zext<?>(v6676)
  t227 = zext<?>(v6684)
  t228 = zext<?>(v6687)
  t229 = zext<?>(v6695)
  t230 = zext<?>(v6703)
  t231 = zext<?>(v6713)
  t232 = zext<?>(v6721)
  t233 = zext<?>(v6724)
  t234 = zext<?>(v6732)
  t235 = zext<?>(v6740)
  t236 = zext<?>(v6743)
  t237 = zext<?>(v6751)
  t238 = zext<?>(v6759)
  t239 = zext<?>(v6767)
  t240 = zext<?>(v6783)
  t241 = (v6784 << 0x18)
  t242 = (v6760 | v6794)
  t243 = (v6808 >> 0x30)
  t244 = zext<?>(v6817)
  t245 = zext<?>(v6825)
  t246 = zext<?>(v6833)
  t247 = zext<?>(v6841)
  t248 = zext<?>(v6849)
  t249 = zext<?>(v6857)
  t250 = concat(0x0, (((~(v6874) & ~(v6878)) == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v6907)
  t252 = (v6916 & v6801)
  t253 = (v6908 << 0x30)
  t254 = (v6918 | v6925)
  t255 = (v6959 - v6932)
  t256 = (v6997 - v6995)
  t257 = (v6999 - v6988)
  t258 = (v7015 + v7007)
  t259 = (v7097 - v7090)
  t260 = (v7107 + v7099)
  t261 = (v7153 + v7147)
  t262 = (v7017 * v7063)
  t263 = (v7169 + v7080)
  t264 = (v7239 * v7213)
  t265 = (v7250 - v7246)
  t266 = (v7213 - v7246)
  t267 = (v7246 + v7198)
  t268 = (v7310 - v7308)
  t269 = (v7343 - v7345)
  t270 = (v7347 * v7063)
  t271 = (v7355 + v7345)
  t272 = (v7453 & v7449)
  t273 = (v7455 + v7455)
  t274 = (v7451 + v7449)
  t275 = (v7470 - v7462)
  t276 = (v7472 & v7482)
  t277 = (v7474 & v7482)
  t278 = (v7498 + v6932)
  t279 = (v7510 - v7442)
  t280 = (v7520 * v5103)
  t281 = (v7442 + v7522)
  t282 = (v7534 >> 0x22)
  t283 = (v7451 >> 0x21)
  t284 = zext<?>(v7550)
  t285 = concat(0x0, (((~(v7567) & ~(v7571)) == 1) ? 0x1 : 0x0))
  t286 = zext<?>(v7575)
  t287 = zext<?>(v7719)
  t288 = zext<?>(v7728)
  t289 = zext<?>(v7737)
  t290 = (v7738 << 0x22)
  t291 = (v7491 - v7526)
  t292 = (v7753 + v7746)
  t293 = (v7512 - v7773)
  t294 = (v7789 * v7508)
  t295 = (v7791 - v7526)
  t296 = (v6932 - v7526)
  t297 = (v7962 + v5692)
  t298 = (v8005 * v8007)
  t299 = (v8013 * v8007)
  t300 = (v8019 + v8015)
  t301 = (v8041 + v8033)
  t302 = (v8063 + v8055)
  t303 = (v8085 + v8077)
  t304 = (v8107 + v8099)
  t305 = (v8009 + v4156)
  t306 = (v8169 + v8161)
  t307 = (v8171 + v5816)
  t308 = (v8343 * v8341)
  t309 = (v8349 >> 0x20)
  t310 = (v8358 >> 0x3c)
  t311 = (v8351 >> (zext<64>(extract<7:0>(v8360)) & 0x3f))
  t312 = (v8367 ^ v8345)
  t313 = (v8374 * v8341)
  t314 = (v8381 ^ v8339)
  t315 = (v8392 * v8385)
  t316 = (v8398 ^ v8339)
  t317 = (v8400 ^ v8394)
  t318 = (v8414 * v8385)
  t319 = (v8420 ^ v8416)
  t320 = (v8429 * v8385)
  t321 = (v8435 - v8431)
  t322 = extract<63:56>(v2048)
  t323 = extract<55:48>(v2048)
  t324 = extract<47:40>(v2048)
  t325 = extract<39:32>(v2048)
  t326 = extract<31:24>(v2048)
  t327 = extract<23:16>(v2048)
  t328 = extract<15:8>(v2048)
  t329 = extract<63:56>(v2050)
  t330 = extract<55:48>(v2050)
  t331 = extract<47:40>(v2050)
  t332 = extract<39:32>(v2050)
  t333 = extract<31:24>(v2050)
  t334 = extract<23:16>(v2050)
  t335 = extract<15:8>(v2050)
  t336 = extract<63:56>(v2054)
  t337 = extract<55:48>(v2054)
  t338 = extract<47:40>(v2054)
  t339 = extract<39:32>(v2054)
  t340 = extract<31:24>(v2054)
  t341 = extract<23:16>(v2054)
  t342 = extract<15:8>(v2054)
  t343 = extract<63:56>(v2058)
  t344 = extract<55:48>(v2058)
  t345 = extract<47:40>(v2058)
  t346 = extract<39:32>(v2058)
  t347 = extract<31:24>(v2058)
  t348 = extract<23:16>(v2058)
  t349 = extract<15:8>(v2058)
  t350 = extract<63:56>(v2056)
  t351 = extract<55:48>(v2056)
  t352 = extract<47:40>(v2056)
  t353 = extract<39:32>(v2056)
  t354 = extract<31:24>(v2056)
  t355 = extract<23:16>(v2056)
  t356 = extract<15:8>(v2056)
  t357 = extract<63:56>(v2051)
  t358 = extract<55:48>(v2051)
  t359 = extract<47:40>(v2051)
  t360 = extract<39:32>(v2051)
  t361 = extract<31:24>(v2051)
  t362 = extract<23:16>(v2051)
  t363 = extract<15:8>(v2051)
  t364 = extract<63:56>(v2053)
  t365 = extract<55:48>(v2053)
  t366 = extract<47:40>(v2053)
  t367 = extract<39:32>(v2053)
  t368 = extract<31:24>(v2053)
  t369 = extract<23:16>(v2053)
  t370 = extract<15:8>(v2053)
  t371 = extract<63:56>(v2055)
  t372 = extract<55:48>(v2055)
  t373 = extract<47:40>(v2055)
  t374 = extract<39:32>(v2055)
  t375 = extract<31:24>(v2055)
  t376 = extract<23:16>(v2055)
  t377 = extract<15:8>(v2055)
  t378 = extract<63:56>(v2057)
  t379 = extract<55:48>(v2057)
  t380 = extract<47:40>(v2057)
  t381 = extract<39:32>(v2057)
  t382 = extract<31:24>(v2057)
  t383 = extract<23:16>(v2057)
  t384 = extract<15:8>(v2057)
  t385 = extract<63:56>(v2403)
  t386 = extract<55:48>(v2403)
  t387 = extract<47:40>(v2403)
  t388 = extract<39:32>(v2403)
  t389 = extract<31:24>(v2403)
  t390 = extract<23:16>(v2403)
  t391 = extract<15:8>(v2403)
  t392 = extract<63:56>(v2059)
  t393 = extract<55:48>(v2059)
  t394 = extract<47:40>(v2059)
  t395 = extract<39:32>(v2059)
  t396 = extract<31:24>(v2059)
  t397 = extract<23:16>(v2059)
  t398 = extract<15:8>(v2059)
  t399 = extract<63:56>(v2049)
  t400 = extract<55:48>(v2049)
  t401 = extract<47:40>(v2049)
  t402 = extract<39:32>(v2049)
  t403 = extract<31:24>(v2049)
  t404 = extract<23:16>(v2049)
  t405 = extract<15:8>(v2049)
  t406 = extract<63:56>(v3026)
  t407 = extract<55:48>(v3026)
  t408 = extract<47:40>(v3026)
  t409 = extract<39:32>(v3026)
  t410 = extract<31:24>(v3026)
  t411 = extract<23:16>(v3026)
  t412 = extract<15:8>(v3026)
  t413 = extract<63:56>(v3150)
  t414 = extract<55:48>(v3150)
  t415 = extract<47:40>(v3150)
  t416 = extract<39:32>(v3150)
  t417 = extract<31:24>(v3150)
  t418 = extract<23:16>(v3150)
  t419 = extract<15:8>(v3150)
  t420 = (v3317 - v3324)
  t421 = (extract<31:0>(v3336) & extract<31:0>(v3264))
  t422 = extract<63:56>(v3339)
  t423 = extract<55:48>(v3339)
  t424 = extract<47:40>(v3339)
  t425 = extract<39:32>(v3339)
  t426 = extract<31:24>(v3338)
  t427 = extract<23:16>(v3338)
  t428 = extract<15:8>(v3338)
  t429 = extract<63:56>(v3401)
  t430 = extract<55:48>(v3401)
  t431 = extract<47:40>(v3401)
  t432 = extract<39:32>(v3401)
  t433 = extract<31:24>(v3401)
  t434 = extract<23:16>(v3401)
  t435 = extract<15:8>(v3401)
  t436 = extract<63:56>(v3461)
  t437 = extract<55:48>(v3461)
  t438 = extract<47:40>(v3461)
  t439 = extract<39:32>(v3461)
  t440 = extract<31:24>(v3461)
  t441 = extract<23:16>(v3461)
  t442 = extract<15:8>(v3461)
  t443 = extract<63:56>(v4130)
  t444 = extract<55:48>(v4130)
  t445 = extract<47:40>(v4130)
  t446 = extract<39:32>(v4130)
  t447 = extract<31:24>(v4130)
  t448 = extract<23:16>(v4130)
  t449 = extract<15:8>(v4130)
  t450 = extract<63:56>(v4143)
  t451 = extract<55:48>(v4143)
  t452 = extract<47:40>(v4143)
  t453 = extract<39:32>(v4143)
  t454 = extract<31:24>(v4143)
  t455 = extract<23:16>(v4143)
  t456 = extract<15:8>(v4143)
  t457 = extract<63:56>(v4169)
  t458 = extract<55:48>(v4169)
  t459 = extract<47:40>(v4169)
  t460 = extract<39:32>(v4169)
  t461 = extract<31:24>(v4169)
  t462 = extract<23:16>(v4169)
  t463 = extract<15:8>(v4169)
  t464 = extract<63:56>(v4182)
  t465 = extract<55:48>(v4182)
  t466 = extract<47:40>(v4182)
  t467 = extract<39:32>(v4182)
  t468 = extract<31:24>(v4182)
  t469 = extract<23:16>(v4182)
  t470 = extract<15:8>(v4182)
  t471 = extract<63:56>(v4195)
  t472 = extract<55:48>(v4195)
  t473 = extract<47:40>(v4195)
  t474 = extract<39:32>(v4195)
  t475 = extract<31:24>(v4195)
  t476 = extract<23:16>(v4195)
  t477 = extract<15:8>(v4195)
  t478 = extract<63:56>(v4210)
  t479 = extract<55:48>(v4210)
  t480 = extract<47:40>(v4210)
  t481 = extract<39:32>(v4210)
  t482 = extract<31:24>(v4210)
  t483 = extract<23:16>(v4210)
  t484 = extract<15:8>(v4210)
  t485 = extract<63:56>(v4223)
  t486 = extract<55:48>(v4223)
  t487 = extract<47:40>(v4223)
  t488 = extract<39:32>(v4223)
  t489 = extract<31:24>(v4223)
  t490 = extract<23:16>(v4223)
  t491 = extract<15:8>(v4223)
  t492 = (v5081 - v5088)
  t493 = (extract<31:0>(v5100) & extract<31:0>(v5030))
  t494 = extract<63:56>(v5103)
  t495 = extract<55:48>(v5103)
  t496 = extract<47:40>(v5103)
  t497 = extract<39:32>(v5103)
  t498 = extract<31:24>(v5102)
  t499 = extract<23:16>(v5102)
  t500 = extract<15:8>(v5102)
  t501 = extract<63:56>(v5692)
  t502 = extract<55:48>(v5692)
  t503 = extract<47:40>(v5692)
  t504 = extract<39:32>(v5692)
  t505 = extract<31:24>(v5692)
  t506 = extract<23:16>(v5692)
  t507 = extract<15:8>(v5692)
  t508 = extract<63:56>(v5816)
  t509 = extract<55:48>(v5816)
  t510 = extract<47:40>(v5816)
  t511 = extract<39:32>(v5816)
  t512 = extract<31:24>(v5816)
  t513 = extract<23:16>(v5816)
  t514 = extract<15:8>(v5816)
  t515 = extract<31:0>(v5835)
  t516 = (v5837 & extract<31:0>(v5840))
  t517 = (v5842 + v5842)
  t518 = extract<31:0>((v5835 + v5840))
  t519 = (v5859 - v5850)
  t520 = (extract<31:0>(v5884) & extract<31:0>(v5875))
  t521 = (v5901 & 0x7fffffff)
  t522 = (v5859 & 0x7fffffff)
  t523 = (v5864 & 0x7fffffff)
  t524 = extract<31:0>(v5939)
  t525 = (v5946 & 0x7fffffff)
  t526 = (extract<31:0>(v5939) + extract<31:0>(v5930))
  t527 = (v5904 - v5912)
  t528 = (v5920 - v5912)
  t529 = (v5957 + extract<31:0>(v5981))
  t530 = (v6000 & 0x7fffffff)
  t531 = (v6000 - v5891)
  t532 = (v6019 - extract<31:0>(v5998))
  t533 = (0x7fffffff & v6028)
  t534 = (extract<31:0>(v6070) & extract<31:0>(v6061))
  t535 = (v5949 - v6011)
  t536 = (extract<31:0>(v5930) + extract<31:0>(v5981))
  t537 = (v6113 & 0x7fffffff)
  t538 = (v6037 - v6011)
  t539 = (v5891 + extract<31:0>(v5998))
  t540 = -(v6155)
  t541 = (v6164 & 0x7fffffff)
  t542 = (((extract<7:0>(v6096) + extract<7:0>(v6087)) + (((((~(v5975) & ~(v5979)) == 1) ? 0x1 : 0x0) & ((v6127 == 1) ? 0x1 : 0x0)) | (((~(v6105) & ~(v6109)) == 1) ? 0x1 : 0x0))) - ((((((~(v5992) & ~(v5996)) == 1) ? 0x1 : 0x0) & ((v6178 == 1) ? 0x1 : 0x0)) | (((~(v6147) & ~(v6151)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6077)))
  t543 = zext<?>(v6237)
  t544 = extract<63:56>(v6248)
  t545 = extract<55:48>(v6248)
  t546 = extract<47:40>(v6248)
  t547 = extract<39:32>(v6248)
  t548 = extract<31:24>(v6248)
  t549 = extract<23:16>(v6248)
  t550 = extract<15:8>(v6248)
  t551 = extract<63:56>(v6431)
  t552 = extract<55:48>(v6431)
  t553 = extract<47:40>(v6431)
  t554 = extract<39:32>(v6431)
  t555 = extract<31:24>(v6431)
  t556 = extract<23:16>(v6431)
  t557 = extract<15:8>(v6431)
  t558 = extract<63:56>(v6614)
  t559 = extract<55:48>(v6614)
  t560 = extract<47:40>(v6614)
  t561 = extract<39:32>(v6614)
  t562 = extract<31:24>(v6614)
  t563 = extract<23:16>(v6614)
  t564 = extract<15:8>(v6614)
  t565 = extract<31:0>(v6637)
  t566 = (v6646 & 0xfff)
  t567 = (v6649 << 0x6)
  t568 = extract<31:0>(v6633)
  t569 = (v6665 >> 0x12)
  t570 = (v6668 & 0x3f)
  t571 = (v6684 << 0x6)
  t572 = (v6687 & 0xfffc0000)
  t573 = (v6695 | v6657)
  t574 = (v6703 | v6676)
  t575 = (v6721 & 0xfff)
  t576 = (v6724 << 0x6)
  t577 = (v6740 << 0x6)
  t578 = (v6743 & 0xfc0000)
  t579 = (v6751 | v6732)
  t580 = (v6703 & 0xffffc0)
  t581 = (v6759 - v6732)
  t582 = (v6713 + zext<?>(v6777))
  t583 = (extract<31:0>(v6810) & 0xfff)
  t584 = (extract<31:0>(v6637) >> 0x12)
  t585 = (v6825 & 0x3f)
  t586 = (v6817 << 0x6)
  t587 = (v6841 | v6833)
  t588 = (v6783 & 0xffffff)
  t589 = (v6657 - v6767)
  t590 = (v6857 - v6767)
  t591 = ((extract<31:0>(v6880) + v6849) + zext<?>(v6884))
  t592 = extract<63:56>(v6969)
  t593 = extract<55:48>(v6969)
  t594 = extract<47:40>(v6969)
  t595 = extract<39:32>(v6969)
  t596 = extract<31:24>(v6969)
  t597 = extract<23:16>(v6969)
  t598 = extract<15:8>(v6969)
  t599 = extract<63:56>(v7324)
  t600 = extract<55:48>(v7324)
  t601 = extract<47:40>(v7324)
  t602 = extract<39:32>(v7324)
  t603 = extract<31:24>(v7324)
  t604 = extract<23:16>(v7324)
  t605 = extract<15:8>(v7324)
  t606 = extract<63:56>(v7359)
  t607 = extract<55:48>(v7359)
  t608 = extract<47:40>(v7359)
  t609 = extract<39:32>(v7359)
  t610 = extract<31:24>(v7359)
  t611 = extract<23:16>(v7359)
  t612 = extract<15:8>(v7359)
  t613 = (extract<31:0>(v7543) & 0x99fa198)
  t614 = (v7491 - v7484)
  t615 = (extract<31:0>(v7573) | v7550)
  t616 = (v7484 - v7583)
  t617 = extract<63:56>(v7595)
  t618 = extract<55:48>(v7595)
  t619 = extract<47:40>(v7595)
  t620 = extract<39:32>(v7595)
  t621 = extract<31:24>(v7595)
  t622 = extract<23:16>(v7595)
  t623 = extract<15:8>(v7595)
  t624 = extract<63:56>(v7608)
  t625 = extract<55:48>(v7608)
  t626 = extract<47:40>(v7608)
  t627 = extract<39:32>(v7608)
  t628 = extract<31:24>(v7608)
  t629 = extract<23:16>(v7608)
  t630 = extract<15:8>(v7608)
  t631 = extract<63:56>(v7621)
  t632 = extract<55:48>(v7621)
  t633 = extract<47:40>(v7621)
  t634 = extract<39:32>(v7621)
  t635 = extract<31:24>(v7621)
  t636 = extract<23:16>(v7621)
  t637 = extract<15:8>(v7621)
  t638 = extract<63:56>(v7500)
  t639 = extract<55:48>(v7500)
  t640 = extract<47:40>(v7500)
  t641 = extract<39:32>(v7500)
  t642 = extract<31:24>(v7500)
  t643 = extract<23:16>(v7500)
  t644 = extract<15:8>(v7500)
  t645 = extract<63:56>(v7173)
  t646 = extract<55:48>(v7173)
  t647 = extract<47:40>(v7173)
  t648 = extract<39:32>(v7173)
  t649 = extract<31:24>(v7173)
  t650 = extract<23:16>(v7173)
  t651 = extract<15:8>(v7173)
  t652 = extract<63:56>(v7161)
  t653 = extract<55:48>(v7161)
  t654 = extract<47:40>(v7161)
  t655 = extract<39:32>(v7161)
  t656 = extract<31:24>(v7161)
  t657 = extract<23:16>(v7161)
  t658 = extract<15:8>(v7161)
  t659 = extract<63:56>(v7300)
  t660 = extract<55:48>(v7300)
  t661 = extract<47:40>(v7300)
  t662 = extract<39:32>(v7300)
  t663 = extract<31:24>(v7300)
  t664 = extract<23:16>(v7300)
  t665 = extract<15:8>(v7300)
  t666 = extract<63:56>(v7678)
  t667 = extract<55:48>(v7678)
  t668 = extract<47:40>(v7678)
  t669 = extract<39:32>(v7678)
  t670 = extract<31:24>(v7678)
  t671 = extract<23:16>(v7678)
  t672 = extract<15:8>(v7678)
  t673 = extract<63:56>(v7691)
  t674 = extract<55:48>(v7691)
  t675 = extract<47:40>(v7691)
  t676 = extract<39:32>(v7691)
  t677 = extract<31:24>(v7691)
  t678 = extract<23:16>(v7691)
  t679 = extract<15:8>(v7691)
  t680 = (extract<31:0>(v7536) + zext<?>(v7587))
  t681 = (v7719 - v7575)
  t682 = (v7728 + 0x4cfd0cc)
  t683 = extract<63:56>(v7943)
  t684 = extract<55:48>(v7943)
  t685 = extract<47:40>(v7943)
  t686 = extract<39:32>(v7943)
  t687 = extract<31:24>(v7943)
  t688 = extract<23:16>(v7943)
  t689 = extract<15:8>(v7943)
  t690 = extract<63:56>(v8235)
  t691 = extract<55:48>(v8235)
  t692 = extract<47:40>(v8235)
  t693 = extract<39:32>(v8235)
  t694 = extract<31:24>(v8235)
  t695 = extract<23:16>(v8235)
  t696 = extract<15:8>(v8235)
  t697 = extract<63:56>(v8267)
  t698 = extract<55:48>(v8267)
  t699 = extract<47:40>(v8267)
  t700 = extract<39:32>(v8267)
  t701 = extract<31:24>(v8267)
  t702 = extract<23:16>(v8267)
  t703 = extract<15:8>(v8267)
  t704 = extract<63:56>(v8265)
  t705 = extract<55:48>(v8265)
  t706 = extract<47:40>(v8265)
  t707 = extract<39:32>(v8265)
  t708 = extract<31:24>(v8265)
  t709 = extract<23:16>(v8265)
  t710 = extract<15:8>(v8265)
  t711 = extract<7:0>(v8431)
  t712 = (0x2 * extract<7:0>(v8431))
  t713 = (0x3 * extract<7:0>(v8431))
  t714 = (0x4 * extract<7:0>(v8431))
  t715 = (0x5 * extract<7:0>(v8431))
  t716 = (0x6 * extract<7:0>(v8431))
  t717 = (0x7 * extract<7:0>(v8431))
  t718 = (0x8 * extract<7:0>(v8431))
  t719 = (0x9 * extract<7:0>(v8431))
  t720 = (0xa * extract<7:0>(v8431))
  t721 = (0xb * extract<7:0>(v8431))
  t722 = (0xc * extract<7:0>(v8431))
  t723 = (0xd * extract<7:0>(v8431))
  t724 = (0xe * extract<7:0>(v8431))
  t725 = (0xf * extract<7:0>(v8431))
  t726 = (0x10 * extract<7:0>(v8431))
  t727 = (0x11 * extract<7:0>(v8431))
  t728 = (0x12 * extract<7:0>(v8431))
  t729 = (0x13 * extract<7:0>(v8431))
  t730 = (0x14 * extract<7:0>(v8431))
  t731 = (0x15 * extract<7:0>(v8431))
  t732 = (0x16 * extract<7:0>(v8431))
  t733 = (0x17 * extract<7:0>(v8431))
  t734 = (0x18 * extract<7:0>(v8431))
  t735 = (0x19 * extract<7:0>(v8431))
  t736 = (0x1a * extract<7:0>(v8431))
  t737 = (0x1b * extract<7:0>(v8431))
  t738 = (0x1c * extract<7:0>(v8431))
  t739 = (0x1d * extract<7:0>(v8431))
  t740 = (0x1e * extract<7:0>(v8431))
  t741 = (0x1f * extract<7:0>(v8431))
  t742 = (0x20 * extract<7:0>(v8431))
  t743 = (0x21 * extract<7:0>(v8431))
  t744 = (0x22 * extract<7:0>(v8431))
  t745 = (0x23 * extract<7:0>(v8431))
  t746 = (0x24 * extract<7:0>(v8431))
  t747 = (0x25 * extract<7:0>(v8431))
  t748 = (0x26 * extract<7:0>(v8431))
  t749 = (0x27 * extract<7:0>(v8431))
  t750 = (0x28 * extract<7:0>(v8431))
  t751 = (0x29 * extract<7:0>(v8431))
  t752 = (0x2a * extract<7:0>(v8431))
  t753 = (0x2b * extract<7:0>(v8431))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14152c18b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140583e34: mov rbp, rsp
    rbp = v2770;

    // 0x140583e3e: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140583e46: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140583e90: mov r10, r12
    r10 = v2673;

    // 0x140583e93: mov r12, rax
    r12 = v2865;

    // 0x140583ea0: mov rax, r12
    rax = v2882;

    // 0x140583eba: add r11, rcx
    r11 = v2914;

    // 0x140583f13: mov rax, qword ptr [r10 + 0x88]
    rax = v2058;

    // 0x140583f2b: mov r8, rax
    r8 = v3026;

    // 0x140583f2e: xor r8, rdi
    r8 = t1;

    // 0x140583f31: imul r8, rdi
    r8 = t2;

    // 0x140583f35: mov rcx, r8
    rcx = v3052;

    // 0x140583f38: shr rcx, 0x3c
    rcx = t3;

    // 0x140583f3c: mov rdx, r8
    rdx = v3052;

    // 0x140583f3f: shr rdx, 0x20
    rdx = t4;

    // 0x140583f43: shr rdx, cl
    rdx = t5;

    // 0x140583f46: xor rdx, r8
    rdx = t6;

    // 0x140583f49: imul rdx, rdi
    rdx = t7;

    // 0x140583f57: mov r8, rax
    r8 = v3026;

    // 0x140583f5a: xor r8, rdi
    r8 = t8;

    // 0x140583f5d: imul r8, rdi
    r8 = t9;

    // 0x140583f61: mov rcx, r8
    rcx = v3103;

    // 0x140583f64: shr rcx, 0x3c
    rcx = t10;

    // 0x140583f68: mov r9, r8
    r9 = v3103;

    // 0x140583f6b: shr r9, 0x20
    r9 = t11;

    // 0x140583f6f: shr r9, cl
    r9 = t12;

    // 0x140583f72: xor r9, r8
    r9 = t13;

    // 0x140583f75: imul r9, rdi
    r9 = t14;

    // 0x140583f79: xor rdx, r9
    rdx = t15;

    // 0x140583f7c: mov r14, r9
    r14 = v3139;

    // 0x140583f89: xor r8, rdx
    r8 = t16;

    // 0x140583f96: mov rdi, rax
    rdi = v3026;

    // 0x140583fa0: xor rdi, rdx
    rdi = t17;

    // 0x140583fa3: imul rdi, rdx
    rdi = t18;

    // 0x140583fa7: mov rcx, rdi
    rcx = v3183;

    // 0x140583faa: shr rcx, 0x3c
    rcx = t19;

    // 0x140583fae: mov r9, rdi
    r9 = v3183;

    // 0x140583fb1: shr r9, 0x20
    r9 = t20;

    // 0x140583fb5: shr r9, cl
    r9 = t21;

    // 0x140583fb8: xor r9, rdi
    r9 = t22;

    // 0x140583fbb: imul r9, rdx
    r9 = t23;

    // 0x140583fbf: xor r9, r14
    r9 = t24;

    // 0x140583fd0: xor rcx, r9
    rcx = t25;

    // 0x140583fd5: or rcx, r8
    rcx = t26;

    // 0x140583fd8: sete dil
    rdi = t27;

    // 0x140583fe6: mov r8, rax
    r8 = v3026;

    // 0x140583fe9: xor r8, rdx
    r8 = t28;

    // 0x140583fec: imul r8, rdx
    r8 = t29;

    // 0x140583ff0: mov rcx, r8
    rcx = v3277;

    // 0x140583ff3: shr rcx, 0x3c
    rcx = t30;

    // 0x140583ff7: mov r9, r8
    r9 = v3277;

    // 0x140583ffa: shr r9, 0x20
    r9 = t31;

    // 0x140583ffe: shr r9, cl
    r9 = t32;

    // 0x140584001: xor r9, r8
    r9 = t33;

    // 0x140584004: imul r9, rdx
    r9 = t34;

    // 0x140584008: xor r9, r14
    r9 = t35;

    // 0x14058401d: sete al
    rax = t36;

    // 0x140584020: and eax, edi
    rax = t37;

    // 0x140584026: mov rax, qword ptr [r10 + 0xf0]
    rax = v2406;

    // 0x140584037: mov r14, rax
    r14 = v3357;

    // 0x14058403a: mov rdi, rax
    rdi = v3357;

    // 0x14058403d: xor r14, r9
    r14 = v3359;

    // 0x140584044: mov rcx, r14
    rcx = v3372;

    // 0x14058404b: mov r8, r14
    r8 = v3372;

    // 0x140584055: mov rax, qword ptr [r10 + 0x50]
    rax = v2054;

    // 0x140584063: mov r13, rax
    r13 = v3401;

    // 0x140584066: xor r13, r15
    r13 = t38;

    // 0x140584069: imul r13, r15
    r13 = t39;

    // 0x14058406d: mov rcx, r13
    rcx = v3414;

    // 0x140584070: shr rcx, 0x3c
    rcx = t40;

    // 0x140584074: mov rdx, r13
    rdx = v3414;

    // 0x140584077: shr rdx, 0x20
    rdx = t41;

    // 0x14058407b: shr rdx, cl
    rdx = t42;

    // 0x140584085: xor rdx, r13
    rdx = t43;

    // 0x140584088: imul rdx, r15
    rdx = t44;

    // 0x140584096: mov r15, rax
    r15 = v3401;

    // 0x140584099: xor r15, r14
    r15 = t45;

    // 0x14058409c: imul r15, r14
    r15 = t46;

    // 0x1405840a0: mov rcx, r15
    rcx = v3476;

    // 0x1405840a3: shr rcx, 0x3c
    rcx = t47;

    // 0x1405840a7: mov r9, r15
    r9 = v3476;

    // 0x1405840aa: shr r9, 0x20
    r9 = t48;

    // 0x1405840ae: shr r9, cl
    r9 = t49;

    // 0x1405840b1: xor r9, r15
    r9 = t50;

    // 0x1405840b4: imul r9, r14
    r9 = t51;

    // 0x1405840b8: xor r9, rdx
    r9 = t52;

    // 0x1405840c5: mov r15, rax
    r15 = v3401;

    // 0x1405840cc: xor r15, r14
    r15 = t53;

    // 0x1405840cf: imul r15, r14
    r15 = t54;

    // 0x1405840d3: mov rcx, r15
    rcx = v3545;

    // 0x1405840d6: shr rcx, 0x3c
    rcx = t55;

    // 0x1405840da: mov r13, r15
    r13 = v3545;

    // 0x1405840dd: shr r13, 0x20
    r13 = t56;

    // 0x1405840e1: shr r13, cl
    r13 = t57;

    // 0x1405840ee: xor rcx, r9
    rcx = t58;

    // 0x1405840f1: xor r13, r15
    r13 = t59;

    // 0x1405840f4: imul r13, r14
    r13 = t60;

    // 0x1405840f8: xor r13, rdx
    r13 = t61;

    // 0x140584109: xor r9, r13
    r9 = t62;

    // 0x14058410c: or r9, rcx
    r9 = t63;

    // 0x140584119: mov r15, rax
    r15 = v3401;

    // 0x14058411c: xor r15, r14
    r15 = t64;

    // 0x14058411f: imul r15, r14
    r15 = t65;

    // 0x140584123: mov rcx, r15
    rcx = v3639;

    // 0x140584126: shr rcx, 0x3c
    rcx = t66;

    // 0x14058412a: mov r13, r15
    r13 = v3639;

    // 0x14058412d: shr r13, 0x20
    r13 = t67;

    // 0x140584131: shr r13, cl
    r13 = t68;

    // 0x140584134: xor r13, r15
    r13 = t69;

    // 0x140584137: imul r13, r14
    r13 = t70;

    // 0x14058413b: xor r13, rdx
    r13 = t71;

    // 0x140584148: xor rcx, r13
    rcx = t72;

    // 0x14058414d: or rcx, r9
    rcx = t73;

    // 0x140584150: sete dl
    rdx = t74;

    // 0x14058415d: mov rax, rdi
    rax = v3363;

    // 0x140584160: mov r14, rdi
    r14 = v3363;

    // 0x140584163: xor r14, r9
    r14 = v3711;

    // 0x14058416a: mov rcx, r14
    rcx = v3724;

    // 0x140584171: mov r15, r14
    r15 = v3724;

    // 0x14058419c: mov r13, rdi
    r13 = v3363;

    // 0x1405841a6: xor r13, r15
    r13 = v3780;

    // 0x1405841ad: mov rcx, r13
    rcx = v3802;

    // 0x1405841b4: mov r14, r13
    r14 = v3802;

    // 0x1405841d2: xor rax, r15
    rax = v3849;

    // 0x1405841d9: mov rcx, rax
    rcx = v3858;

    // 0x1405841e0: mov r13, rax
    r13 = v3858;

    // 0x140584211: mov r14, qword ptr [rbp - 0x58]
    r14 = v2996;

    // 0x14058421c: mov rdi, qword ptr [rbp - 8]
    rdi = v3028;

    // 0x140584231: mov rax, qword ptr [rbp - 0x10]
    rax = v3339;

    // 0x14058425b: or rdx, rax
    rdx = v4023;

    // 0x140584265: or rsi, r15
    rsi = v2977;

    // 0x140584268: or rsi, rdx
    rsi = v4054;

    // 0x14058426b: or rsi, rcx
    rsi = v4061;

    // 0x140584278: imul rax, rsi
    rax = v4075;

    // 0x14058429f: mov rax, qword ptr [r10]
    rax = v2710;

    // 0x1405842a9: mov rax, qword ptr [r10 + 8]
    rax = v2048;

    // 0x1405842b1: mov rax, qword ptr [r10 + 0x30]
    rax = v2050;

    // 0x1405842b9: mov rax, qword ptr [r10 + 0xc0]
    rax = v2390;

    // 0x1405842c7: mov rax, qword ptr [r10 + 0xe8]
    rax = v2051;

    // 0x1405842d5: mov rax, qword ptr [r10 + 0x100]
    rax = v2055;

    // 0x1405842e3: mov rax, qword ptr [r10 + 0x120]
    rax = v2057;

    // 0x1405842ee: mov rdi, qword ptr [r10 + 0x150]
    rdi = v2403;

    // 0x1405842f5: mov rax, qword ptr [r10 + 0x158]
    rax = v2059;

    // 0x140584303: mov rcx, qword ptr [r10 + 0x170]
    rcx = v2049;

    // 0x14058431b: mov rax, qword ptr [rbp - 0x30]
    rax = v2941;

    // 0x140584330: mov rsi, r12
    rsi = v2882;

    // 0x140584343: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2822;

    // 0x140584347: or rsi, r14
    rsi = v4280;

    // 0x14058434a: imul rsi, r9
    rsi = v4272;

    // 0x140584358: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2792;

    // 0x1405843a4: mov r13, qword ptr [rbp - 0x38]
    r13 = v2852;

    // 0x1405843ac: add rcx, rsi
    rcx = v4350;

    // 0x1405843f2: mov r11, r9
    r11 = v4459;

    // 0x140584408: mov r10, qword ptr [rbp - 0x10]
    r10 = v3339;

    // 0x14058440c: imul r12, r10
    r12 = t75;

    // 0x140584413: add rsi, r12
    rsi = t76;

    // 0x140584416: sub rsi, r15
    rsi = v4503;

    // 0x140584423: add r11, rsi
    r11 = t77;

    // 0x140584429: add rcx, r15
    rcx = v4529;

    // 0x14058442c: mov rax, qword ptr [rbp - 8]
    rax = v3028;

    // 0x140584434: add rcx, r11
    rcx = v4537;

    // 0x140584475: sub r11, r15
    r11 = v4608;

    // 0x14058448c: add rsi, r15
    rsi = v4634;

    // 0x14058449c: mov r15, rax
    r15 = v4545;

    // 0x1405844a3: add r11, r12
    r11 = v4652;

    // 0x1405844c1: mov r12, rbx
    r12 = v2794;

    // 0x1405844c4: mov rsi, rdx
    rsi = v4295;

    // 0x1405844da: imul rax, r10
    rax = t78;

    // 0x1405844e8: add rax, r9
    rax = t79;

    // 0x140584500: mov rbx, rdi
    rbx = v4208;

    // 0x140584503: xor rbx, rdx
    rbx = t80;

    // 0x140584506: imul rbx, rdx
    rbx = t81;

    // 0x14058450a: mov rcx, rbx
    rcx = v4774;

    // 0x14058450d: shr rcx, 0x3c
    rcx = t82;

    // 0x140584511: mov rsi, rbx
    rsi = v4774;

    // 0x140584514: shr rsi, 0x20
    rsi = t83;

    // 0x140584518: shr rsi, cl
    rsi = t84;

    // 0x140584525: mov r15, rdi
    r15 = v4208;

    // 0x140584528: xor r15, r11
    r15 = t85;

    // 0x14058452b: imul r15, r11
    r15 = t86;

    // 0x14058452f: mov rcx, r15
    rcx = v4814;

    // 0x140584532: shr rcx, 0x3c
    rcx = t87;

    // 0x140584536: mov r9, r15
    r9 = v4814;

    // 0x140584539: shr r9, 0x20
    r9 = t88;

    // 0x14058453d: shr r9, cl
    r9 = t89;

    // 0x140584540: xor rsi, rbx
    rsi = t90;

    // 0x140584543: imul rsi, rdx
    rsi = t91;

    // 0x140584547: xor r9, r15
    r9 = t92;

    // 0x14058454a: imul r9, r11
    r9 = t93;

    // 0x14058454e: xor rsi, r9
    rsi = t94;

    // 0x14058455b: add rdx, rsi
    rdx = t95;

    // 0x140584568: mov r11, rdi
    r11 = v4208;

    // 0x14058456b: xor r11, rsi
    r11 = t96;

    // 0x14058456e: imul r11, rsi
    r11 = t97;

    // 0x140584572: mov rcx, r11
    rcx = v4893;

    // 0x140584575: shr rcx, 0x3c
    rcx = t98;

    // 0x140584579: mov rbx, r11
    rbx = v4893;

    // 0x14058457c: shr rbx, 0x20
    rbx = t99;

    // 0x140584580: shr rbx, cl
    rbx = t100;

    // 0x140584583: xor rbx, r11
    rbx = t101;

    // 0x140584586: imul rbx, rsi
    rbx = t102;

    // 0x14058458a: xor rbx, r9
    rbx = t103;

    // 0x140584597: xor r11, rbx
    r11 = t104;

    // 0x1405845a4: mov rbx, rdi
    rbx = v4208;

    // 0x1405845a7: xor rbx, rsi
    rbx = t105;

    // 0x1405845aa: imul rbx, rsi
    rbx = t106;

    // 0x1405845ae: mov rcx, rbx
    rcx = v4960;

    // 0x1405845b1: shr rcx, 0x3c
    rcx = t107;

    // 0x1405845b5: mov r15, rbx
    r15 = v4960;

    // 0x1405845b8: shr r15, 0x20
    r15 = t108;

    // 0x1405845bc: shr r15, cl
    r15 = t109;

    // 0x1405845bf: xor r15, rbx
    r15 = t110;

    // 0x1405845c2: imul r15, rsi
    r15 = t111;

    // 0x1405845c6: xor r15, r9
    r15 = t112;

    // 0x1405845d3: xor rcx, r15
    rcx = t113;

    // 0x1405845d8: or rcx, r11
    rcx = t114;

    // 0x1405845db: sete sil
    rsi = t115;

    // 0x1405845e9: xor rdi, r11
    rdi = t116;

    // 0x1405845ec: imul rdi, r11
    rdi = t117;

    // 0x1405845f0: mov rcx, rdi
    rcx = v5041;

    // 0x1405845f3: shr rcx, 0x3c
    rcx = t118;

    // 0x1405845f7: mov rbx, rdi
    rbx = v5041;

    // 0x1405845fa: shr rbx, 0x20
    rbx = t119;

    // 0x1405845fe: shr rbx, cl
    rbx = t120;

    // 0x140584601: xor rbx, rdi
    rbx = t121;

    // 0x140584604: imul rbx, r11
    rbx = t122;

    // 0x140584608: xor rbx, r9
    rbx = t123;

    // 0x14058461d: sete al
    rax = t124;

    // 0x140584620: and eax, esi
    rax = t125;

    // 0x140584622: mov rdi, rax
    rdi = v5103;

    // 0x140584633: mov r10, qword ptr [rbp - 0x98]
    r10 = v3363;

    // 0x14058463a: mov rax, r10
    rax = v5125;

    // 0x14058463d: xor rax, rsi
    rax = v5123;

    // 0x140584644: mov rcx, rax
    rcx = v5136;

    // 0x14058464b: mov r9, rax
    r9 = v5136;

    // 0x140584662: mov rbx, r10
    rbx = v5125;

    // 0x140584665: xor rbx, r11
    rbx = v5172;

    // 0x14058466c: mov rcx, rbx
    rcx = v5183;

    // 0x140584673: mov rax, rbx
    rax = v5183;

    // 0x140584695: mov r11, r10
    r11 = v5125;

    // 0x140584698: mov r15, r10
    r15 = v5125;

    // 0x14058469b: xor r11, rsi
    r11 = v5234;

    // 0x1405846a2: mov rcx, r11
    rcx = v5247;

    // 0x1405846a9: mov rbx, r11
    rbx = v5247;

    // 0x1405846d7: imul rdx, rdi
    rdx = t126;

    // 0x1405846ef: sub r9, rdx
    r9 = t127;

    // 0x140584731: mov rdi, r15
    rdi = v5238;

    // 0x140584734: xor rdi, rsi
    rdi = v5425;

    // 0x14058473b: mov rcx, rdi
    rcx = v5436;

    // 0x140584742: mov r11, rdi
    r11 = v5436;

    // 0x140584756: add r9, rdx
    r9 = v5312;

    // 0x140584759: sub r11, r9
    r11 = t128;

    // 0x140584766: add rax, r11
    rax = t129;

    // 0x140584777: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3401;

    // 0x14058477b: xor rdi, rsi
    rdi = t130;

    // 0x14058477e: imul rdi, rsi
    rdi = t131;

    // 0x140584782: mov rcx, rdi
    rcx = v5524;

    // 0x140584785: shr rcx, 0x3c
    rcx = t132;

    // 0x140584789: mov rdx, rdi
    rdx = v5524;

    // 0x14058478c: shr rdx, 0x20
    rdx = t133;

    // 0x140584790: shr rdx, cl
    rdx = t134;

    // 0x140584793: add rax, r9
    rax = v5483;

    // 0x140584796: xor rdx, rdi
    rdx = t135;

    // 0x140584799: imul rdx, rsi
    rdx = t136;

    // 0x14058479d: xor rdx, qword ptr [rbp - 0x28]
    rdx = t137;

    // 0x1405847a1: mov rcx, r14
    rcx = v3930;

    // 0x1405847b8: sub rdi, rax
    rdi = t138;

    // 0x1405847bf: sub rdx, rax
    rdx = t139;

    // 0x1405847c2: sub rdx, rdi
    rdx = v5615;

    // 0x1405847cf: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3026;

    // 0x1405847d6: xor r8, rsi
    r8 = t140;

    // 0x1405847d9: imul r8, rsi
    r8 = t141;

    // 0x1405847dd: mov rcx, r8
    rcx = v5642;

    // 0x1405847e0: shr rcx, 0x3c
    rcx = t142;

    // 0x1405847e4: mov r9, r8
    r9 = v5642;

    // 0x1405847e7: shr r9, 0x20
    r9 = t143;

    // 0x1405847eb: shr r9, cl
    r9 = t144;

    // 0x1405847f8: add rcx, rdx
    rcx = t145;

    // 0x1405847fb: xor r9, r8
    r9 = t146;

    // 0x1405847fe: imul r9, rsi
    r9 = t147;

    // 0x140584802: xor r9, qword ptr [rbp - 0x20]
    r9 = t148;

    // 0x14058480a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3932;

    // 0x140584816: add rdx, rax
    rdx = v5553;

    // 0x140584819: mov rsi, r9
    rsi = v5692;

    // 0x14058481c: sub rsi, rax
    rsi = t149;

    // 0x14058481f: sub rsi, rdi
    rsi = v5728;

    // 0x140584822: sub rsi, rcx
    rsi = v5736;

    // 0x14058482f: sub rax, rdx
    rax = t150;

    // 0x140584832: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4023;

    // 0x14058483a: sub rsi, rax
    rsi = v5744;

    // 0x140584847: add rcx, rsi
    rcx = t151;

    // 0x14058484a: add rdx, qword ptr [rbp - 0xb8]
    rdx = t152;

    // 0x140584851: add rdx, rax
    rdx = v5786;

    // 0x14058485e: add rax, rdx
    rax = t153;

    // 0x140584869: add rax, rcx
    rax = v5804;

    // 0x140584870: mov r15, qword ptr [rbp - 0x90]
    r15 = v4210;

    // 0x140584877: mov eax, r15d
    rax = t154;

    // 0x14058487a: mov r14, qword ptr [rbp - 0x40]
    r14 = v4195;

    // 0x14058487e: and eax, r14d
    rax = t155;

    // 0x140584881: add eax, eax
    rax = t156;

    // 0x140584883: lea r10d, [r15 + r14]
    r10 = t157;

    // 0x140584887: mov r11d, r10d
    r11 = t157;

    // 0x14058488a: sub r10d, eax
    r10 = t158;

    // 0x14058488d: mov rax, r14
    rax = v5840;

    // 0x140584890: shr rax, 0x1e
    rax = t159;

    // 0x140584894: mov rcx, r15
    rcx = v5835;

    // 0x140584897: shr rcx, 0x1e
    rcx = t160;

    // 0x14058489b: and ecx, eax
    rcx = t161;

    // 0x1405848a2: mov edi, r15d
    rdi = t162;

    // 0x1405848a5: and edi, ebx
    rdi = t163;

    // 0x1405848a7: and r11d, ebx
    r11 = t164;

    // 0x1405848aa: and r10d, ebx
    r10 = t165;

    // 0x1405848ad: mov r8, r14
    r8 = v5840;

    // 0x1405848b0: shr r8, 0x1f
    r8 = t166;

    // 0x1405848b4: mov rax, r15
    rax = v5835;

    // 0x1405848b7: shr rax, 0x1f
    rax = t167;

    // 0x1405848bb: mov r9d, eax
    r9 = t168;

    // 0x1405848be: and r9d, ebx
    r9 = t169;

    // 0x1405848c1: add eax, r8d
    rax = t170;

    // 0x1405848c9: seta dl
    rdx = t171;

    // 0x1405848d1: seta dil
    rdi = t172;

    // 0x1405848d5: add eax, edx
    rax = t173;

    // 0x1405848d7: mov r11d, eax
    r11 = t173;

    // 0x1405848da: and r11d, ebx
    r11 = t174;

    // 0x1405848dd: sub eax, ecx
    rax = t175;

    // 0x1405848df: sub eax, edi
    rax = t176;

    // 0x1405848e1: and ebx, eax
    rbx = t177;

    // 0x1405848e3: shl rax, 0x1f
    rax = t178;

    // 0x1405848e7: or r10, rax
    r10 = t179;

    // 0x1405848ea: mov r12, r14
    r12 = v5840;

    // 0x1405848ed: shr r12, 0x3d
    r12 = t180;

    // 0x1405848f1: mov rsi, r15
    rsi = v5835;

    // 0x1405848f4: shr rsi, 0x3d
    rsi = t181;

    // 0x1405848f8: and esi, r12d
    rsi = t182;

    // 0x1405848fb: mov r12, r15
    r12 = v5835;

    // 0x1405848fe: shr r12, 0x3e
    r12 = t183;

    // 0x140584902: mov r13, r14
    r13 = v5840;

    // 0x140584905: shr r13, 0x3e
    r13 = t184;

    // 0x14058490c: seta r9b
    r9 = t185;

    // 0x140584910: add r8d, edx
    r8 = t186;

    // 0x14058491a: sete r8b
    r8 = t187;

    // 0x14058491e: and dl, r8b
    rdx = t188;

    // 0x140584921: or dl, r9b
    rdx = t189;

    // 0x140584927: seta bl
    rbx = t190;

    // 0x14058492a: add ecx, edi
    rcx = t191;

    // 0x14058492c: neg ecx
    rcx = t192;

    // 0x140584934: sete cl
    rcx = t193;

    // 0x140584937: and dil, cl
    rdi = t194;

    // 0x14058493a: or dil, bl
    rdi = t195;

    // 0x14058493d: add dil, sil
    rdi = t196;

    // 0x140584940: add r13b, r12b
    r13 = t197;

    // 0x140584943: add r13b, dl
    r13 = t198;

    // 0x140584946: sub r13b, dil
    r13 = t199;

    // 0x140584953: and rdi, r10
    rdi = t200;

    // 0x140584956: movzx eax, r13b
    rax = t201;

    // 0x14058495a: shl rax, 0x3e
    rax = t202;

    // 0x14058495e: or rdi, rax
    rdi = t203;

    // 0x140584968: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4130;

    // 0x14058496c: sub rsi, rdi
    rsi = t204;

    // 0x14058496f: mov rax, rsi
    rax = v6268;

    // 0x140584972: imul rax, qword ptr [rbp - 8]
    rax = t205;

    // 0x140584977: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4305;

    // 0x14058497b: sub rcx, rdi
    rcx = t206;

    // 0x14058497e: sub rcx, rax
    rcx = t207;

    // 0x140584986: mov rdx, rcx
    rdx = v6300;

    // 0x140584989: lea rcx, [rax + rdi]
    rcx = t208;

    // 0x14058498d: add rax, rdx
    rax = v6278;

    // 0x140584990: sub rsi, rax
    rsi = t209;

    // 0x140584993: xor r15, r14
    r15 = t210;

    // 0x140584996: sub r15, rcx
    r15 = t211;

    // 0x140584999: add rcx, rdx
    rcx = v6306;

    // 0x14058499c: sub r15, rdx
    r15 = v6331;

    // 0x14058499f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5407;

    // 0x1405849a3: mov rdx, rbx
    rdx = v6355;

    // 0x1405849a6: mov r9, qword ptr [rbp - 0x28]
    r9 = v5588;

    // 0x1405849aa: or rdx, r9
    rdx = v6359;

    // 0x1405849ad: or rdx, qword ptr [rbp - 0x70]
    rdx = v3932;

    // 0x1405849b5: add rcx, rdx
    rcx = v6339;

    // 0x1405849b8: sub r15, rdx
    r15 = v6347;

    // 0x1405849bb: sub rsi, rdx
    rsi = v6316;

    // 0x1405849c3: add rcx, r15
    rcx = v6379;

    // 0x1405849c6: mov rdx, rsi
    rdx = v6395;

    // 0x1405849c9: sub rdx, r15
    rdx = v6415;

    // 0x1405849cc: mov r10, qword ptr [rbp - 0x88]
    r10 = v3981;

    // 0x1405849d7: add rdx, rcx
    rdx = v6407;

    // 0x1405849f6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4143;

    // 0x1405849fa: imul rdx, rcx
    rdx = t212;

    // 0x1405849fe: sub rcx, rax
    rcx = t213;

    // 0x140584a0b: add rcx, rsi
    rcx = t214;

    // 0x140584a0e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2822;

    // 0x140584a12: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4005;

    // 0x140584a19: or rdi, r13
    rdi = v6485;

    // 0x140584a20: or rdi, rbx
    rdi = v6489;

    // 0x140584a23: imul rdi, rcx
    rdi = v6477;

    // 0x140584a27: sub rdx, rdi
    rdx = t215;

    // 0x140584a2a: sub rdx, rax
    rdx = t216;

    // 0x140584a2d: add rdx, rsi
    rdx = t217;

    // 0x140584a34: sub rcx, rdx
    rcx = v6477;

    // 0x140584a3a: add rdi, rax
    rdi = t218;

    // 0x140584a3d: add rdi, rdx
    rdi = v6562;

    // 0x140584a4a: add rax, rdi
    rax = t219;

    // 0x140584a4d: mov r15, qword ptr [rbp - 0xe0]
    r15 = v4036;

    // 0x140584a54: mov rdx, r15
    rdx = v6588;

    // 0x140584a57: or rdx, r10
    rdx = v6425;

    // 0x140584a62: add rax, rcx
    rax = v6580;

    // 0x140584a69: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3026;

    // 0x140584a70: mov rax, r12
    rax = v6633;

    // 0x140584a73: shr rax, 0x18
    rax = t220;

    // 0x140584a7c: mov ecx, eax
    rcx = t221;

    // 0x140584a7e: and ecx, edx
    rcx = t222;

    // 0x140584a80: shl ecx, 6
    rcx = t223;

    // 0x140584a83: mov esi, r12d
    rsi = t224;

    // 0x140584a86: shr esi, 0x12
    rsi = t225;

    // 0x140584a89: and esi, 0x3f
    rsi = t226;

    // 0x140584a8c: mov r8d, eax
    r8 = t227;

    // 0x140584a8f: shl r8d, 6
    r8 = t228;

    // 0x140584a93: and r8d, 0xfffc0000
    r8 = t229;

    // 0x140584a9a: or r8d, ecx
    r8 = t230;

    // 0x140584a9d: mov edi, r8d
    rdi = t230;

    // 0x140584aa0: or r8d, esi
    r8 = t231;

    // 0x140584aa3: mov r9d, r12d
    r9 = t232;

    // 0x140584aa6: and r9d, edx
    r9 = t233;

    // 0x140584aa9: shl r9d, 6
    r9 = t234;

    // 0x140584aad: mov esi, r12d
    rsi = t235;

    // 0x140584ab0: shl esi, 6
    rsi = t236;

    // 0x140584ab3: and esi, 0xfc0000
    rsi = t237;

    // 0x140584ab9: or esi, r9d
    rsi = t238;

    // 0x140584abc: and edi, 0xffffc0
    rdi = t239;

    // 0x140584ac5: adc r8d, 0
    r8 = t240;

    // 0x140584ac9: mov r9d, r8d
    r9 = t240;

    // 0x140584acc: shl r8, 0x18
    r8 = t241;

    // 0x140584ad0: or rsi, r8
    rsi = t242;

    // 0x140584ad3: mov r8, r12
    r8 = v6633;

    // 0x140584ad6: shr r8, 0x30
    r8 = t243;

    // 0x140584ada: and r8d, edx
    r8 = t244;

    // 0x140584add: shr eax, 0x12
    rax = t245;

    // 0x140584ae0: and eax, 0x3f
    rax = t246;

    // 0x140584ae3: shl r8d, 6
    r8 = t247;

    // 0x140584ae7: or r8d, eax
    r8 = t248;

    // 0x140584aea: and r9d, 0xffffff
    r9 = t249;

    // 0x140584af5: seta al
    rax = t250;

    // 0x140584b02: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4748;

    // 0x140584b11: adc eax, r8d
    rax = t251;

    // 0x140584b1e: and r14, rsi
    r14 = t252;

    // 0x140584b21: shl rax, 0x30
    rax = t253;

    // 0x140584b25: or r14, rax
    r14 = t254;

    // 0x140584b28: mov rax, qword ptr [rbp - 0xe8]
    rax = v4437;

    // 0x140584b2f: or rax, r13
    rax = v6939;

    // 0x140584b32: mov r9, r10
    r9 = v6425;

    // 0x140584b35: or rax, r10
    rax = v6941;

    // 0x140584b38: mov rcx, rax
    rcx = v6950;

    // 0x140584b3b: mov rax, qword ptr [rbp - 0x48]
    rax = v3401;

    // 0x140584b3f: sub rax, r14
    rax = t255;

    // 0x140584b42: imul rax, rcx
    rax = v6961;

    // 0x140584b54: mov r13, qword ptr [rbp - 0x68]
    r13 = v4696;

    // 0x140584b5b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2792;

    // 0x140584b62: mov rcx, r12
    rcx = v6633;

    // 0x140584b65: sub rcx, rdi
    rcx = t256;

    // 0x140584b68: sub rcx, rax
    rcx = t257;

    // 0x140584b75: add r12, rcx
    r12 = t258;

    // 0x140584b78: mov r11, qword ptr [rbp - 0x10]
    r11 = v5346;

    // 0x140584b7c: mov rcx, r11
    rcx = v7025;

    // 0x140584b7f: mov r8, qword ptr [rbp - 0x28]
    r8 = v5588;

    // 0x140584b83: or rcx, r8
    rcx = v7029;

    // 0x140584b86: or rcx, rbx
    rcx = v6355;

    // 0x140584b89: or rcx, r15
    rcx = v6588;

    // 0x140584b8c: mov rsi, r10
    rsi = v6425;

    // 0x140584b8f: mov r10, qword ptr [rbp - 8]
    r10 = v5103;

    // 0x140584b93: or rsi, r10
    rsi = v7054;

    // 0x140584b96: or rsi, rcx
    rsi = v7056;

    // 0x140584bb6: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4169;

    // 0x140584bbd: sub rdi, rax
    rdi = t259;

    // 0x140584bca: add rcx, rdi
    rcx = t260;

    // 0x140584bcd: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6489;

    // 0x140584bd1: or rdi, r8
    rdi = v7117;

    // 0x140584bd4: or rdi, rbx
    rdi = v7119;

    // 0x140584bd7: or rdi, r15
    rdi = v7126;

    // 0x140584bda: or rdi, r9
    rdi = v7133;

    // 0x140584bdd: imul rdi, rcx
    rdi = v7109;

    // 0x140584bee: add r15, rdi
    r15 = t261;

    // 0x140584bf1: imul r12, rsi
    r12 = t262;

    // 0x140584bf5: add r12, rdx
    r12 = t263;

    // 0x140584c0d: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3363;

    // 0x140584c1b: or rbx, r11
    rbx = v7025;

    // 0x140584c22: or rbx, r10
    rbx = v7054;

    // 0x140584c25: imul rbx, rdi
    rbx = t264;

    // 0x140584c2c: sub rcx, rbx
    rcx = t265;

    // 0x140584c2f: sub rdi, rbx
    rdi = t266;

    // 0x140584c32: lea r13, [rbx + rdx]
    r13 = t267;

    // 0x140584c3a: add r13, rcx
    r13 = v7274;

    // 0x140584c3d: sub rdi, rcx
    rdi = v7266;

    // 0x140584c45: add rdi, r13
    rdi = v7280;

    // 0x140584c48: mov rax, qword ptr [rbp - 0xf8]
    rax = v4182;

    // 0x140584c4f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6894;

    // 0x140584c53: sub rcx, rax
    rcx = t268;

    // 0x140584c5a: add rcx, rax
    rcx = v7308;

    // 0x140584c61: mov rax, qword ptr [rbp - 0x40]
    rax = v4195;

    // 0x140584c65: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6248;

    // 0x140584c6c: sub rax, rcx
    rax = t269;

    // 0x140584c6f: imul rax, rsi
    rax = t270;

    // 0x140584c73: add rax, rcx
    rax = t271;

    // 0x140584c84: mov r10, qword ptr [rbp - 0x68]
    r10 = v4696;

    // 0x140584cc9: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4210;

    // 0x140584cd0: mov rdx, rcx
    rdx = v7451;

    // 0x140584cd3: and rdx, rax
    rdx = t272;

    // 0x140584cd6: add rdx, rdx
    rdx = t273;

    // 0x140584cd9: lea rsi, [rcx + rax]
    rsi = t274;

    // 0x140584cdd: mov r8, rsi
    r8 = v7470;

    // 0x140584ce0: sub rsi, rdx
    rsi = t275;

    // 0x140584ced: and r8, rdx
    r8 = t276;

    // 0x140584cf0: and rsi, rdx
    rsi = t277;

    // 0x140584cf3: mov r9, qword ptr [rbp - 0x48]
    r9 = v6969;

    // 0x140584cf7: add r9, r14
    r9 = t278;

    // 0x140584cfa: mov rbx, qword ptr [rbp - 0x100]
    rbx = v4223;

    // 0x140584d01: mov rdx, rbx
    rdx = v7508;

    // 0x140584d04: sub rdx, r10
    rdx = t279;

    // 0x140584d07: mov r11, rdx
    r11 = v7512;

    // 0x140584d0a: imul r11, qword ptr [rbp - 8]
    r11 = t280;

    // 0x140584d0f: add r10, r11
    r10 = t281;

    // 0x140584d12: mov r13, rcx
    r13 = v7451;

    // 0x140584d15: shr r13, 0x22
    r13 = t282;

    // 0x140584d19: shr rcx, 0x21
    rcx = t283;

    // 0x140584d1d: and ecx, 0x99fa198
    rcx = t284;

    // 0x140584d28: seta al
    rax = t285;

    // 0x140584d2b: or eax, ecx
    rax = t286;

    // 0x140584d3a: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2867;

    // 0x140584d41: mov r8, qword ptr [rbp - 0x38]
    r8 = v5816;

    // 0x140584d48: mov r8, qword ptr [rbp - 0x80]
    r8 = v6431;

    // 0x140584d50: mov r8, qword ptr [rbp - 0x60]
    r8 = v6614;

    // 0x140584d71: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7324;

    // 0x140584d7c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7359;

    // 0x140584d87: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4102;

    // 0x140584d95: mov r15, rcx
    r15 = v7593;

    // 0x140584d98: adc r13d, 0
    r13 = t287;

    // 0x140584d9c: sub r13d, eax
    r13 = t288;

    // 0x140584d9f: add r13d, 0x4cfd0cc
    r13 = t289;

    // 0x140584da6: shl r13, 0x22
    r13 = t290;

    // 0x140584daa: sub rsi, r10
    rsi = t291;

    // 0x140584dad: add rsi, r13
    rsi = t292;

    // 0x140584db5: add r11, rsi
    r11 = v7522;

    // 0x140584db8: sub rdx, r11
    rdx = t293;

    // 0x140584dc5: imul rcx, rbx
    rcx = t294;

    // 0x140584dc9: mov r9, qword ptr [rbp - 0x30]
    r9 = v5407;

    // 0x140584dd1: sub rcx, r10
    rcx = t295;

    // 0x140584dd4: sub rcx, rsi
    rcx = v7801;

    // 0x140584dd7: sub rcx, r9
    rcx = v7809;

    // 0x140584dda: mov r11, qword ptr [rbp - 0x28]
    r11 = v5588;

    // 0x140584de2: lea rax, [r10 + rsi]
    rax = v7526;

    // 0x140584dea: add rax, rdi
    rax = v7831;

    // 0x140584ded: sub rdx, rdi
    rdx = v7781;

    // 0x140584df0: sub r14, r10
    r14 = t296;

    // 0x140584df3: sub r14, rsi
    r14 = v7851;

    // 0x140584df6: sub r14, r9
    r14 = v7859;

    // 0x140584df9: sub r14, rcx
    r14 = v7867;

    // 0x140584dfc: mov rcx, rdx
    rcx = v7843;

    // 0x140584dff: mov r8, qword ptr [rbp - 0x70]
    r8 = v3932;

    // 0x140584e07: add rax, rcx
    rax = v7835;

    // 0x140584e0a: sub r14, rcx
    r14 = v7875;

    // 0x140584e0d: sub rdx, rcx
    rdx = v7843;

    // 0x140584e10: mov r9, qword ptr [rbp - 0x78]
    r9 = v4023;

    // 0x140584e18: add rax, r14
    rax = v7891;

    // 0x140584e1b: sub rdx, r14
    rdx = v7907;

    // 0x140584e1e: mov r10, qword ptr [rbp - 0x88]
    r10 = v3981;

    // 0x140584e29: add rdx, rax
    rdx = v7921;

    // 0x140584e3d: add rax, qword ptr [rbp - 0x58]
    rax = t297;

    // 0x140584e56: add rcx, rax
    rcx = v7974;

    // 0x140584e6a: mov rdx, qword ptr [rbp - 8]
    rdx = v5103;

    // 0x140584e6e: imul rax, rdx
    rax = t298;

    // 0x140584e7c: imul rcx, rdx
    rcx = t299;

    // 0x140584e8a: add rdx, rcx
    rdx = t300;

    // 0x140584e92: sub rcx, rdx
    rcx = v8015;

    // 0x140584e9f: add rsi, rcx
    rsi = t301;

    // 0x140584ea6: sub rcx, rsi
    rcx = v8033;

    // 0x140584eb3: add rdi, rcx
    rdi = t302;

    // 0x140584eba: sub rcx, rdi
    rcx = v8055;

    // 0x140584ec7: add r8, rcx
    r8 = t303;

    // 0x140584ece: sub rcx, r8
    rcx = v8077;

    // 0x140584edb: add r9, rcx
    r9 = t304;

    // 0x140584ee2: add rax, qword ptr [rbp - 0xb0]
    rax = t305;

    // 0x140584ee9: add rax, rdx
    rax = v8121;

    // 0x140584eec: add rax, rsi
    rax = v8129;

    // 0x140584eef: add rax, rdi
    rax = v8137;

    // 0x140584ef2: add rax, r8
    rax = v8145;

    // 0x140584ef5: add rax, r9
    rax = v8153;

    // 0x140584f02: add rcx, rax
    rcx = t306;

    // 0x140584f05: add rcx, qword ptr [rbp - 0x38]
    rcx = t307;

    // 0x140584f09: mov r12, r15
    r12 = v7717;

    // 0x140584f13: pop rbp
    rbp = v2057;

    // 0x14043aaca: mov rsp, r12
    rsp = v8187;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7608;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7621;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7500;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7173;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7161;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7300;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7678;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7691;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7704;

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
    rdx = v7943;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v8271;

    // 0x1401b0888: mov rdi, rcx
    rdi = v8215;

    // 0x1401b0895: mov rdx, rcx
    rdx = v8215;

    // 0x1401b0898: imul rdx, rax
    rdx = t308;

    // 0x1401b089c: mov rbx, rdx
    rbx = v8345;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t309;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v8345;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t310;

    // 0x1401b08aa: shr rbx, cl
    rbx = t311;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t312;

    // 0x1401b08b0: imul rbx, rax
    rbx = t313;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t314;

    // 0x1401b08c1: imul rax, rbx
    rax = t315;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t316;

    // 0x1401b08d2: xor rcx, rax
    rcx = t317;

    // 0x1401b08df: imul rax, rbx
    rax = t318;

    // 0x1401b08ed: xor r8, rax
    r8 = t319;

    // 0x1401b08fa: imul rax, rbx
    rax = t320;

    // 0x1401b0905: sub r9, rax
    r9 = t321;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t322;
    *(uint8_t*)0x7fff001fee4e = t323;
    *(uint8_t*)0x7fff001fee4d = t324;
    *(uint8_t*)0x7fff001fee4c = t325;
    *(uint8_t*)0x7fff001fee4b = t326;
    *(uint8_t*)0x7fff001fee4a = t327;
    *(uint8_t*)0x7fff001fee49 = t328;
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
    *(uint8_t*)0x7fff001fee77 = t329;
    *(uint8_t*)0x7fff001fee76 = t330;
    *(uint8_t*)0x7fff001fee75 = t331;
    *(uint8_t*)0x7fff001fee74 = t332;
    *(uint8_t*)0x7fff001fee73 = t333;
    *(uint8_t*)0x7fff001fee72 = t334;
    *(uint8_t*)0x7fff001fee71 = t335;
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
    *(uint8_t*)0x7fff001fee97 = t336;
    *(uint8_t*)0x7fff001fee96 = t337;
    *(uint8_t*)0x7fff001fee95 = t338;
    *(uint8_t*)0x7fff001fee94 = t339;
    *(uint8_t*)0x7fff001fee93 = t340;
    *(uint8_t*)0x7fff001fee92 = t341;
    *(uint8_t*)0x7fff001fee91 = t342;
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
    *(uint8_t*)0x7fff001feecf = t343;
    *(uint8_t*)0x7fff001feece = t344;
    *(uint8_t*)0x7fff001feecd = t345;
    *(uint8_t*)0x7fff001feecc = t346;
    *(uint8_t*)0x7fff001feecb = t347;
    *(uint8_t*)0x7fff001feeca = t348;
    *(uint8_t*)0x7fff001feec9 = t349;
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
    *(uint8_t*)0x7fff001fee27 = t350;
    *(uint8_t*)0x7fff001fee26 = t351;
    *(uint8_t*)0x7fff001fee25 = t352;
    *(uint8_t*)0x7fff001fee24 = t353;
    *(uint8_t*)0x7fff001fee23 = t354;
    *(uint8_t*)0x7fff001fee22 = t355;
    *(uint8_t*)0x7fff001fee21 = t356;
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
    *(uint8_t*)0x7fff001fef2f = t357;
    *(uint8_t*)0x7fff001fef2e = t358;
    *(uint8_t*)0x7fff001fef2d = t359;
    *(uint8_t*)0x7fff001fef2c = t360;
    *(uint8_t*)0x7fff001fef2b = t361;
    *(uint8_t*)0x7fff001fef2a = t362;
    *(uint8_t*)0x7fff001fef29 = t363;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t364;
    *(uint8_t*)0x7fff001fef3e = t365;
    *(uint8_t*)0x7fff001fef3d = t366;
    *(uint8_t*)0x7fff001fef3c = t367;
    *(uint8_t*)0x7fff001fef3b = t368;
    *(uint8_t*)0x7fff001fef3a = t369;
    *(uint8_t*)0x7fff001fef39 = t370;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t371;
    *(uint8_t*)0x7fff001fef46 = t372;
    *(uint8_t*)0x7fff001fef45 = t373;
    *(uint8_t*)0x7fff001fef44 = t374;
    *(uint8_t*)0x7fff001fef43 = t375;
    *(uint8_t*)0x7fff001fef42 = t376;
    *(uint8_t*)0x7fff001fef41 = t377;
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
    *(uint8_t*)0x7fff001fef67 = t378;
    *(uint8_t*)0x7fff001fef66 = t379;
    *(uint8_t*)0x7fff001fef65 = t380;
    *(uint8_t*)0x7fff001fef64 = t381;
    *(uint8_t*)0x7fff001fef63 = t382;
    *(uint8_t*)0x7fff001fef62 = t383;
    *(uint8_t*)0x7fff001fef61 = t384;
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
    *(uint8_t*)0x7fff001fef97 = t385;
    *(uint8_t*)0x7fff001fef96 = t386;
    *(uint8_t*)0x7fff001fef95 = t387;
    *(uint8_t*)0x7fff001fef94 = t388;
    *(uint8_t*)0x7fff001fef93 = t389;
    *(uint8_t*)0x7fff001fef92 = t390;
    *(uint8_t*)0x7fff001fef91 = t391;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t392;
    *(uint8_t*)0x7fff001fef9e = t393;
    *(uint8_t*)0x7fff001fef9d = t394;
    *(uint8_t*)0x7fff001fef9c = t395;
    *(uint8_t*)0x7fff001fef9b = t396;
    *(uint8_t*)0x7fff001fef9a = t397;
    *(uint8_t*)0x7fff001fef99 = t398;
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
    *(uint8_t*)0x7fff001fefb7 = t399;
    *(uint8_t*)0x7fff001fefb6 = t400;
    *(uint8_t*)0x7fff001fefb5 = t401;
    *(uint8_t*)0x7fff001fefb4 = t402;
    *(uint8_t*)0x7fff001fefb3 = t403;
    *(uint8_t*)0x7fff001fefb2 = t404;
    *(uint8_t*)0x7fff001fefb1 = t405;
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

    // 0x14044b4d7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14152c19c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14152c1ad: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140583e33: push rbp
    *(uint8_t*)0x7fff001fee37 = t378;
    *(uint8_t*)0x7fff001fee36 = t379;
    *(uint8_t*)0x7fff001fee35 = t380;
    *(uint8_t*)0x7fff001fee34 = t381;
    *(uint8_t*)0x7fff001fee33 = t382;
    *(uint8_t*)0x7fff001fee32 = t383;
    *(uint8_t*)0x7fff001fee31 = t384;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140583e67: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfa9bd926ba132d8f;

    // 0x140583e6e: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2822;

    // 0x140583e7e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfa9bd926ba132d90;

    // 0x140583e85: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2852;

    // 0x140583e96: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x140583ed7: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2941;

    // 0x140583ee7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc80a5af15f9f22c1;

    // 0x140583efa: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc80a5af15f9f22c2;

    // 0x140583f00: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2996;

    // 0x140583f10: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x94316aae3d770cf0;

    // 0x140583f1d: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3028;

    // 0x140583f99: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t406;
    *(uint8_t*)0x7fff001fed8e = t407;
    *(uint8_t*)0x7fff001fed8d = t408;
    *(uint8_t*)0x7fff001fed8c = t409;
    *(uint8_t*)0x7fff001fed8b = t410;
    *(uint8_t*)0x7fff001fed8a = t411;
    *(uint8_t*)0x7fff001fed89 = t412;
    *(uint64_t*)0x7fff001fed88 = v3026;

    // 0x140583fc2: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t413;
    *(uint8_t*)0x7fff001fee16 = t414;
    *(uint8_t*)0x7fff001fee15 = t415;
    *(uint8_t*)0x7fff001fee14 = t416;
    *(uint8_t*)0x7fff001fee13 = t417;
    *(uint8_t*)0x7fff001fee12 = t418;
    *(uint8_t*)0x7fff001fee11 = t419;
    *(uint64_t*)0x7fff001fee10 = v3150;

    // 0x140584015: cmp r9, rcx
    *(bytes<0>*)<sym> = t420;

    // 0x140584020: and eax, edi
    *(bytes<0>*)<sym> = t421;

    // 0x140584022: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t422;
    *(uint8_t*)0x7fff001fee26 = t423;
    *(uint8_t*)0x7fff001fee25 = t424;
    *(uint8_t*)0x7fff001fee24 = t425;
    *(uint8_t*)0x7fff001fee23 = t426;
    *(uint8_t*)0x7fff001fee22 = t427;
    *(uint8_t*)0x7fff001fee21 = t428;
    *(uint64_t*)0x7fff001fee20 = v3339;

    // 0x1405840c8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t429;
    *(uint8_t*)0x7fff001fedee = t430;
    *(uint8_t*)0x7fff001feded = t431;
    *(uint8_t*)0x7fff001fedec = t432;
    *(uint8_t*)0x7fff001fedeb = t433;
    *(uint8_t*)0x7fff001fedea = t434;
    *(uint8_t*)0x7fff001fede9 = t435;
    *(uint64_t*)0x7fff001fede8 = v3401;

    // 0x1405840fb: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t436;
    *(uint8_t*)0x7fff001fee0e = t437;
    *(uint8_t*)0x7fff001fee0d = t438;
    *(uint8_t*)0x7fff001fee0c = t439;
    *(uint8_t*)0x7fff001fee0b = t440;
    *(uint8_t*)0x7fff001fee0a = t441;
    *(uint8_t*)0x7fff001fee09 = t442;
    *(uint64_t*)0x7fff001fee08 = v3461;

    // 0x14058419f: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3363;

    // 0x140584218: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3932;

    // 0x140584239: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3981;

    // 0x14058424c: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4005;

    // 0x140584257: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4023;

    // 0x14058425e: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4036;

    // 0x140584289: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2867;

    // 0x140584298: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4102;

    // 0x1405842a2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x26;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0xa2;
    *(uint8_t*)0x7fff001fed7c = 0x51;
    *(uint8_t*)0x7fff001fed7b = 0xb3;
    *(uint8_t*)0x7fff001fed7a = 0x56;
    *(uint8_t*)0x7fff001fed79 = 0x68;
    *(uint64_t*)0x7fff001fed78 = v4117;

    // 0x1405842ad: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t443;
    *(uint8_t*)0x7fff001fedb6 = t444;
    *(uint8_t*)0x7fff001fedb5 = t445;
    *(uint8_t*)0x7fff001fedb4 = t446;
    *(uint8_t*)0x7fff001fedb3 = t447;
    *(uint8_t*)0x7fff001fedb2 = t448;
    *(uint8_t*)0x7fff001fedb1 = t449;
    *(uint64_t*)0x7fff001fedb0 = v4130;

    // 0x1405842b5: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t450;
    *(uint8_t*)0x7fff001fedd6 = t451;
    *(uint8_t*)0x7fff001fedd5 = t452;
    *(uint8_t*)0x7fff001fedd4 = t453;
    *(uint8_t*)0x7fff001fedd3 = t454;
    *(uint8_t*)0x7fff001fedd2 = t455;
    *(uint8_t*)0x7fff001fedd1 = t456;
    *(uint64_t*)0x7fff001fedd0 = v4143;

    // 0x1405842c0: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v4156;

    // 0x1405842ce: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t457;
    *(uint8_t*)0x7fff001fed46 = t458;
    *(uint8_t*)0x7fff001fed45 = t459;
    *(uint8_t*)0x7fff001fed44 = t460;
    *(uint8_t*)0x7fff001fed43 = t461;
    *(uint8_t*)0x7fff001fed42 = t462;
    *(uint8_t*)0x7fff001fed41 = t463;
    *(uint64_t*)0x7fff001fed40 = v4169;

    // 0x1405842dc: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t464;
    *(uint8_t*)0x7fff001fed3e = t465;
    *(uint8_t*)0x7fff001fed3d = t466;
    *(uint8_t*)0x7fff001fed3c = t467;
    *(uint8_t*)0x7fff001fed3b = t468;
    *(uint8_t*)0x7fff001fed3a = t469;
    *(uint8_t*)0x7fff001fed39 = t470;
    *(uint64_t*)0x7fff001fed38 = v4182;

    // 0x1405842ea: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t471;
    *(uint8_t*)0x7fff001fedf6 = t472;
    *(uint8_t*)0x7fff001fedf5 = t473;
    *(uint8_t*)0x7fff001fedf4 = t474;
    *(uint8_t*)0x7fff001fedf3 = t475;
    *(uint8_t*)0x7fff001fedf2 = t476;
    *(uint8_t*)0x7fff001fedf1 = t477;
    *(uint64_t*)0x7fff001fedf0 = v4195;

    // 0x1405842fc: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t478;
    *(uint8_t*)0x7fff001feda6 = t479;
    *(uint8_t*)0x7fff001feda5 = t480;
    *(uint8_t*)0x7fff001feda4 = t481;
    *(uint8_t*)0x7fff001feda3 = t482;
    *(uint8_t*)0x7fff001feda2 = t483;
    *(uint8_t*)0x7fff001feda1 = t484;
    *(uint64_t*)0x7fff001feda0 = v4210;

    // 0x14058430a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t485;
    *(uint8_t*)0x7fff001fed36 = t486;
    *(uint8_t*)0x7fff001fed35 = t487;
    *(uint8_t*)0x7fff001fed34 = t488;
    *(uint8_t*)0x7fff001fed33 = t489;
    *(uint8_t*)0x7fff001fed32 = t490;
    *(uint8_t*)0x7fff001fed31 = t491;
    *(uint64_t*)0x7fff001fed30 = v4223;

    // 0x14058431f: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v4238;

    // 0x140584365: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4305;

    // 0x140584377: mov dword ptr [rsi + rax], ecx
    *(uint8_t*)0x7fff001fed73 = 0xc2;
    *(uint8_t*)0x7fff001fed72 = 0xbf;
    *(uint8_t*)0x7fff001fed71 = 0x83;
    *(uint8_t*)0x7fff001fed70 = 0x8f;
    *(uint32_t*)0x7fff001fed70 = 0xc2bf838f;

    // 0x1405843d0: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x94316aae3d770cef;

    // 0x1405843d7: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4437;

    // 0x1405844b0: mov qword ptr [rsi + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v4666;

    // 0x1405844ef: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4748;

    // 0x140584615: cmp rbx, rax
    *(bytes<0>*)<sym> = t492;

    // 0x140584620: and eax, esi
    *(bytes<0>*)<sym> = t493;

    // 0x140584625: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t494;
    *(uint8_t*)0x7fff001fee2e = t495;
    *(uint8_t*)0x7fff001fee2d = t496;
    *(uint8_t*)0x7fff001fee2c = t497;
    *(uint8_t*)0x7fff001fee2b = t498;
    *(uint8_t*)0x7fff001fee2a = t499;
    *(uint8_t*)0x7fff001fee29 = t500;
    *(uint64_t*)0x7fff001fee28 = v5103;

    // 0x1405846de: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x61;
    *(uint8_t*)0x7fff001fedce = 0x22;
    *(uint8_t*)0x7fff001fedcd = 0x5e;
    *(uint8_t*)0x7fff001fedcc = 0x6b;
    *(uint8_t*)0x7fff001fedcb = 0x5f;
    *(uint8_t*)0x7fff001fedca = 0x2e;
    *(uint8_t*)0x7fff001fedc9 = 0xcd;
    *(uint64_t*)0x7fff001fedc8 = v4696;

    // 0x1405846f5: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5346;

    // 0x140584716: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x8fde586d817dd638;

    // 0x140584723: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5407;

    // 0x1405847aa: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5588;

    // 0x140584806: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t501;
    *(uint8_t*)0x7fff001fedde = t502;
    *(uint8_t*)0x7fff001feddd = t503;
    *(uint8_t*)0x7fff001feddc = t504;
    *(uint8_t*)0x7fff001feddb = t505;
    *(uint8_t*)0x7fff001fedda = t506;
    *(uint8_t*)0x7fff001fedd9 = t507;
    *(uint64_t*)0x7fff001fedd8 = v5692;

    // 0x14058486c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t508;
    *(uint8_t*)0x7fff001fedfe = t509;
    *(uint8_t*)0x7fff001fedfd = t510;
    *(uint8_t*)0x7fff001fedfc = t511;
    *(uint8_t*)0x7fff001fedfb = t512;
    *(uint8_t*)0x7fff001fedfa = t513;
    *(uint8_t*)0x7fff001fedf9 = t514;
    *(uint64_t*)0x7fff001fedf8 = v5816;

    // 0x140584877: mov eax, r15d
    *(bytes<0>*)<sym> = t515;

    // 0x14058487e: and eax, r14d
    *(bytes<0>*)<sym> = t516;

    // 0x140584881: add eax, eax
    *(bytes<0>*)<sym> = t517;

    // 0x140584883: lea r10d, [r15 + r14]
    *(bytes<0>*)<sym> = t518;

    // 0x14058488a: sub r10d, eax
    *(bytes<0>*)<sym> = t519;

    // 0x14058489b: and ecx, eax
    *(bytes<0>*)<sym> = t520;

    // 0x1405848a2: mov edi, r15d
    *(bytes<0>*)<sym> = t515;

    // 0x1405848a5: and edi, ebx
    *(bytes<0>*)<sym> = t521;

    // 0x1405848a7: and r11d, ebx
    *(bytes<0>*)<sym> = t522;

    // 0x1405848aa: and r10d, ebx
    *(bytes<0>*)<sym> = t523;

    // 0x1405848bb: mov r9d, eax
    *(bytes<0>*)<sym> = t524;

    // 0x1405848be: and r9d, ebx
    *(bytes<0>*)<sym> = t525;

    // 0x1405848c1: add eax, r8d
    *(bytes<0>*)<sym> = t526;

    // 0x1405848c6: cmp edi, r11d
    *(bytes<0>*)<sym> = t527;

    // 0x1405848ce: cmp r10d, r11d
    *(bytes<0>*)<sym> = t528;

    // 0x1405848d5: add eax, edx
    *(bytes<0>*)<sym> = t529;

    // 0x1405848da: and r11d, ebx
    *(bytes<0>*)<sym> = t530;

    // 0x1405848dd: sub eax, ecx
    *(bytes<0>*)<sym> = t531;

    // 0x1405848df: sub eax, edi
    *(bytes<0>*)<sym> = t532;

    // 0x1405848e1: and ebx, eax
    *(bytes<0>*)<sym> = t533;

    // 0x1405848f8: and esi, r12d
    *(bytes<0>*)<sym> = t534;

    // 0x140584909: cmp r9d, r11d
    *(bytes<0>*)<sym> = t535;

    // 0x140584910: add r8d, edx
    *(bytes<0>*)<sym> = t536;

    // 0x140584913: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t537;

    // 0x140584924: cmp ebx, r11d
    *(bytes<0>*)<sym> = t538;

    // 0x14058492a: add ecx, edi
    *(bytes<0>*)<sym> = t539;

    // 0x14058492c: neg ecx
    *(bytes<0>*)<sym> = t540;

    // 0x14058492e: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t541;

    // 0x140584956: movzx eax, r13b
    *(bytes<0>*)<sym> = t542;
    *(bytes<0>*)<sym> = t543;

    // 0x140584961: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t544;
    *(uint8_t*)0x7fff001fed6e = t545;
    *(uint8_t*)0x7fff001fed6d = t546;
    *(uint8_t*)0x7fff001fed6c = t547;
    *(uint8_t*)0x7fff001fed6b = t548;
    *(uint8_t*)0x7fff001fed6a = t549;
    *(uint8_t*)0x7fff001fed69 = t550;
    *(uint64_t*)0x7fff001fed68 = v6248;

    // 0x1405849da: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t551;
    *(uint8_t*)0x7fff001fedb6 = t552;
    *(uint8_t*)0x7fff001fedb5 = t553;
    *(uint8_t*)0x7fff001fedb4 = t554;
    *(uint8_t*)0x7fff001fedb3 = t555;
    *(uint8_t*)0x7fff001fedb2 = t556;
    *(uint8_t*)0x7fff001fedb1 = t557;
    *(uint64_t*)0x7fff001fedb0 = v6431;

    // 0x140584a1c: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v6489;

    // 0x140584a5a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6592;

    // 0x140584a65: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t558;
    *(uint8_t*)0x7fff001fedd6 = t559;
    *(uint8_t*)0x7fff001fedd5 = t560;
    *(uint8_t*)0x7fff001fedd4 = t561;
    *(uint8_t*)0x7fff001fedd3 = t562;
    *(uint8_t*)0x7fff001fedd2 = t563;
    *(uint8_t*)0x7fff001fedd1 = t564;
    *(uint64_t*)0x7fff001fedd0 = v6614;

    // 0x140584a7c: mov ecx, eax
    *(bytes<0>*)<sym> = t565;

    // 0x140584a7e: and ecx, edx
    *(bytes<0>*)<sym> = t566;

    // 0x140584a80: shl ecx, 6
    *(bytes<0>*)<sym> = t567;

    // 0x140584a83: mov esi, r12d
    *(bytes<0>*)<sym> = t568;

    // 0x140584a86: shr esi, 0x12
    *(bytes<0>*)<sym> = t569;

    // 0x140584a89: and esi, 0x3f
    *(bytes<0>*)<sym> = t570;

    // 0x140584a8c: mov r8d, eax
    *(bytes<0>*)<sym> = t565;

    // 0x140584a8f: shl r8d, 6
    *(bytes<0>*)<sym> = t571;

    // 0x140584a93: and r8d, 0xfffc0000
    *(bytes<0>*)<sym> = t572;

    // 0x140584a9a: or r8d, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x140584aa0: or r8d, esi
    *(bytes<0>*)<sym> = t574;

    // 0x140584aa3: mov r9d, r12d
    *(bytes<0>*)<sym> = t568;

    // 0x140584aa6: and r9d, edx
    *(bytes<0>*)<sym> = t575;

    // 0x140584aa9: shl r9d, 6
    *(bytes<0>*)<sym> = t576;

    // 0x140584aad: mov esi, r12d
    *(bytes<0>*)<sym> = t568;

    // 0x140584ab0: shl esi, 6
    *(bytes<0>*)<sym> = t577;

    // 0x140584ab3: and esi, 0xfc0000
    *(bytes<0>*)<sym> = t578;

    // 0x140584ab9: or esi, r9d
    *(bytes<0>*)<sym> = t579;

    // 0x140584abc: and edi, 0xffffc0
    *(bytes<0>*)<sym> = t580;

    // 0x140584ac2: cmp esi, r9d
    *(bytes<0>*)<sym> = t581;

    // 0x140584ac5: adc r8d, 0
    *(bytes<0>*)<sym> = t582;

    // 0x140584ada: and r8d, edx
    *(bytes<0>*)<sym> = t583;

    // 0x140584add: shr eax, 0x12
    *(bytes<0>*)<sym> = t584;

    // 0x140584ae0: and eax, 0x3f
    *(bytes<0>*)<sym> = t585;

    // 0x140584ae3: shl r8d, 6
    *(bytes<0>*)<sym> = t586;

    // 0x140584ae7: or r8d, eax
    *(bytes<0>*)<sym> = t587;

    // 0x140584aea: and r9d, 0xffffff
    *(bytes<0>*)<sym> = t588;

    // 0x140584af3: cmp ecx, edi
    *(bytes<0>*)<sym> = t589;

    // 0x140584af8: cmp r9d, edi
    *(bytes<0>*)<sym> = t590;

    // 0x140584b0d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6894;

    // 0x140584b11: adc eax, r8d
    *(bytes<0>*)<sym> = t591;

    // 0x140584b46: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t592;
    *(uint8_t*)0x7fff001fedee = t593;
    *(uint8_t*)0x7fff001feded = t594;
    *(uint8_t*)0x7fff001fedec = t595;
    *(uint8_t*)0x7fff001fedeb = t596;
    *(uint8_t*)0x7fff001fedea = t597;
    *(uint8_t*)0x7fff001fede9 = t598;
    *(uint64_t*)0x7fff001fede8 = v6969;

    // 0x140584c1e: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7221;

    // 0x140584c5d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t599;
    *(uint8_t*)0x7fff001fee16 = t600;
    *(uint8_t*)0x7fff001fee15 = t601;
    *(uint8_t*)0x7fff001fee14 = t602;
    *(uint8_t*)0x7fff001fee13 = t603;
    *(uint8_t*)0x7fff001fee12 = t604;
    *(uint8_t*)0x7fff001fee11 = t605;
    *(uint64_t*)0x7fff001fee10 = v7324;

    // 0x140584c76: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t606;
    *(uint8_t*)0x7fff001fedf6 = t607;
    *(uint8_t*)0x7fff001fedf5 = t608;
    *(uint8_t*)0x7fff001fedf4 = t609;
    *(uint8_t*)0x7fff001fedf3 = t610;
    *(uint8_t*)0x7fff001fedf2 = t611;
    *(uint8_t*)0x7fff001fedf1 = t612;
    *(uint64_t*)0x7fff001fedf0 = v7359;

    // 0x140584d1d: and ecx, 0x99fa198
    *(bytes<0>*)<sym> = t613;

    // 0x140584d25: cmp rsi, r8
    *(bytes<0>*)<sym> = t614;

    // 0x140584d2b: or eax, ecx
    *(bytes<0>*)<sym> = t615;

    // 0x140584d37: cmp r8, rcx
    *(bytes<0>*)<sym> = t616;

    // 0x140584d45: mov qword ptr [rcx], r8
    *(uint8_t*)0x7fff001fee47 = t617;
    *(uint8_t*)0x7fff001fee46 = t618;
    *(uint8_t*)0x7fff001fee45 = t619;
    *(uint8_t*)0x7fff001fee44 = t620;
    *(uint8_t*)0x7fff001fee43 = t621;
    *(uint8_t*)0x7fff001fee42 = t622;
    *(uint8_t*)0x7fff001fee41 = t623;
    *(uint64_t*)0x7fff001fee40 = v7595;

    // 0x140584d4c: mov qword ptr [rcx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t624;
    *(uint8_t*)0x7fff001fee4e = t625;
    *(uint8_t*)0x7fff001fee4d = t626;
    *(uint8_t*)0x7fff001fee4c = t627;
    *(uint8_t*)0x7fff001fee4b = t628;
    *(uint8_t*)0x7fff001fee4a = t629;
    *(uint8_t*)0x7fff001fee49 = t630;
    *(uint64_t*)0x7fff001fee48 = v7608;

    // 0x140584d54: mov qword ptr [rcx + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t631;
    *(uint8_t*)0x7fff001fee76 = t632;
    *(uint8_t*)0x7fff001fee75 = t633;
    *(uint8_t*)0x7fff001fee74 = t634;
    *(uint8_t*)0x7fff001fee73 = t635;
    *(uint8_t*)0x7fff001fee72 = t636;
    *(uint8_t*)0x7fff001fee71 = t637;
    *(uint64_t*)0x7fff001fee70 = v7621;

    // 0x140584d58: mov qword ptr [rcx + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t638;
    *(uint8_t*)0x7fff001fee96 = t639;
    *(uint8_t*)0x7fff001fee95 = t640;
    *(uint8_t*)0x7fff001fee94 = t641;
    *(uint8_t*)0x7fff001fee93 = t642;
    *(uint8_t*)0x7fff001fee92 = t643;
    *(uint8_t*)0x7fff001fee91 = t644;
    *(uint64_t*)0x7fff001fee90 = v7500;

    // 0x140584d5c: mov qword ptr [rcx + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t645;
    *(uint8_t*)0x7fff001feece = t646;
    *(uint8_t*)0x7fff001feecd = t647;
    *(uint8_t*)0x7fff001feecc = t648;
    *(uint8_t*)0x7fff001feecb = t649;
    *(uint8_t*)0x7fff001feeca = t650;
    *(uint8_t*)0x7fff001feec9 = t651;
    *(uint64_t*)0x7fff001feec8 = v7173;

    // 0x140584d63: mov qword ptr [rcx + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t652;
    *(uint8_t*)0x7fff001fef2e = t653;
    *(uint8_t*)0x7fff001fef2d = t654;
    *(uint8_t*)0x7fff001fef2c = t655;
    *(uint8_t*)0x7fff001fef2b = t656;
    *(uint8_t*)0x7fff001fef2a = t657;
    *(uint8_t*)0x7fff001fef29 = t658;
    *(uint64_t*)0x7fff001fef28 = v7161;

    // 0x140584d6a: mov qword ptr [rcx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t659;
    *(uint8_t*)0x7fff001fef36 = t660;
    *(uint8_t*)0x7fff001fef35 = t661;
    *(uint8_t*)0x7fff001fef34 = t662;
    *(uint8_t*)0x7fff001fef33 = t663;
    *(uint8_t*)0x7fff001fef32 = t664;
    *(uint8_t*)0x7fff001fef31 = t665;
    *(uint64_t*)0x7fff001fef30 = v7300;

    // 0x140584d75: mov qword ptr [rcx + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t666;
    *(uint8_t*)0x7fff001fef46 = t667;
    *(uint8_t*)0x7fff001fef45 = t668;
    *(uint8_t*)0x7fff001fef44 = t669;
    *(uint8_t*)0x7fff001fef43 = t670;
    *(uint8_t*)0x7fff001fef42 = t671;
    *(uint8_t*)0x7fff001fef41 = t672;
    *(uint64_t*)0x7fff001fef40 = v7678;

    // 0x140584d80: mov qword ptr [rcx + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t673;
    *(uint8_t*)0x7fff001fef66 = t674;
    *(uint8_t*)0x7fff001fef65 = t675;
    *(uint8_t*)0x7fff001fef64 = t676;
    *(uint8_t*)0x7fff001fef63 = t677;
    *(uint8_t*)0x7fff001fef62 = t678;
    *(uint8_t*)0x7fff001fef61 = t679;
    *(uint64_t*)0x7fff001fef60 = v7691;

    // 0x140584d8e: mov qword ptr [rcx + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7704;

    // 0x140584d98: adc r13d, 0
    *(bytes<0>*)<sym> = t680;

    // 0x140584d9c: sub r13d, eax
    *(bytes<0>*)<sym> = t681;

    // 0x140584d9f: add r13d, 0x4cfd0cc
    *(bytes<0>*)<sym> = t682;

    // 0x140584e2c: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t683;
    *(uint8_t*)0x7fff001fefb6 = t684;
    *(uint8_t*)0x7fff001fefb5 = t685;
    *(uint8_t*)0x7fff001fefb4 = t686;
    *(uint8_t*)0x7fff001fefb3 = t687;
    *(uint8_t*)0x7fff001fefb2 = t688;
    *(uint8_t*)0x7fff001fefb1 = t689;
    *(uint64_t*)0x7fff001fefb0 = v7943;

    // 0x140584e59: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xe2;
    *(uint8_t*)0x7fff001fefde = 0x1c;
    *(uint8_t*)0x7fff001fefdd = 0x2a;
    *(uint8_t*)0x7fff001fefdc = 0x7f;
    *(uint8_t*)0x7fff001fefdb = 0xdf;
    *(uint8_t*)0x7fff001fefda = 0x53;
    *(uint8_t*)0x7fff001fefd9 = 0x96;
    *(uint64_t*)0x7fff001fefd8 = v7986;

    // 0x14043aacd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xaa;
    *(uint64_t*)0x7fff001fee38 = 0x14043aad2;

    // 0x14043aada: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xaa;
    *(uint64_t*)0x7fff001feff8 = 0x14043aade;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t690;
    *(uint8_t*)0x7fff001feff6 = t691;
    *(uint8_t*)0x7fff001feff5 = t692;
    *(uint8_t*)0x7fff001feff4 = t693;
    *(uint8_t*)0x7fff001feff3 = t694;
    *(uint8_t*)0x7fff001feff2 = t695;
    *(uint8_t*)0x7fff001feff1 = t696;
    *(uint64_t*)0x7fff001feff0 = v8235;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t697;
    *(uint8_t*)0x7fff001fefee = t698;
    *(uint8_t*)0x7fff001fefed = t699;
    *(uint8_t*)0x7fff001fefec = t700;
    *(uint8_t*)0x7fff001fefeb = t701;
    *(uint8_t*)0x7fff001fefea = t702;
    *(uint8_t*)0x7fff001fefe9 = t703;
    *(uint64_t*)0x7fff001fefe8 = v8267;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t704;
    *(uint8_t*)0x7fff001fefe6 = t705;
    *(uint8_t*)0x7fff001fefe5 = t706;
    *(uint8_t*)0x7fff001fefe4 = t707;
    *(uint8_t*)0x7fff001fefe3 = t708;
    *(uint8_t*)0x7fff001fefe2 = t709;
    *(uint8_t*)0x7fff001fefe1 = t710;
    *(uint64_t*)0x7fff001fefe0 = v8265;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x8f704458a60cdb84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x8f704458a60cdb86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;
```
