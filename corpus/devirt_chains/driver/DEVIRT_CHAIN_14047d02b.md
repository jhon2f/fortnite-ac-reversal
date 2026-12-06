# Devirtualized pseudocode — chain driver_14047d02b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047d02b` |
| seed | `0xae7d28ff33d90803` |
| insns_emulated | `3941` |
| expected_insns | `1260` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x40108bb607266c74` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1207 |
| raw mem_writes | 6486 |
| stmts after lifting | 2593 |
| constant-only writes before fold | 1400 |
| constant-only writes after fold  | 1400 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 781 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0xb11d9b0e0fc23204
   rcx = 0xa1eeed99fec6e0f9
   rdx = 0x40108bb607265834
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x40108bb607266c76
```

## CSE common sub-expressions

```
    t1 = (v2915 - v3062)
    t2 = concat(v3144, v3145, v3146, v3147, v3673, v3674, v3675, v3676)
    t3 = (v3766 - v3781)
    t4 = (v3791 + v3783)
    t5 = (v3772 + v3801)
    t6 = (v3807 - v3814)
    t7 = (v3830 + v3822)
    t8 = (v3842 - v3814)
    t9 = (v3851 - v3859)
   t10 = (v3871 + v3863)
   t11 = (v3801 + v3781)
   t12 = (v3881 + v3859)
   t13 = (v3897 + v3889)
   t14 = (v5335 ^ v5331)
   t15 = (v5337 * v5331)
   t16 = (v5348 >> 0x3c)
   t17 = (v5374 >> 0x20)
   t18 = zext<?>(v5385)
   t19 = (v5378 >> (zext<64>(extract<7:0>(v5350)) & 0x3f))
   t20 = (v5388 ^ v5344)
   t21 = (v5405 * v5331)
   t22 = (v5418 ^ v5416)
   t23 = (v5420 * v5416)
   t24 = (v5431 >> 0x3c)
   t25 = (v5440 >> 0x20)
   t26 = zext<?>(v5451)
   t27 = (v5444 >> (zext<64>(extract<7:0>(v5433)) & 0x3f))
   t28 = (v5454 ^ v5427)
   t29 = (v5461 * v5416)
   t30 = (v5412 ^ v5468)
   t31 = (v5479 ^ v5472)
   t32 = (v5490 ^ v5488)
   t33 = (v5492 * v5488)
   t34 = (v5503 >> 0x3c)
   t35 = (v5512 >> 0x20)
   t36 = zext<?>(v5523)
   t37 = (v5516 >> (zext<64>(extract<7:0>(v5505)) & 0x3f))
   t38 = (v5526 ^ v5499)
   t39 = (v5533 * v5488)
   t40 = (v5540 ^ v5468)
   t41 = (v5551 ^ v5544)
   t42 = (v5553 | v5481)
   t43 = concat(extract<63:8>(v5544), ((v5617 == 1) ? 0x1 : 0x0))
   t44 = concat(extract<63:8>(v5544), 0x0)
   t45 = (v5630 ^ v5628)
   t46 = (v5632 * v5628)
   t47 = (v5643 >> 0x3c)
   t48 = (v5652 >> 0x20)
   t49 = zext<?>(v5663)
   t50 = (v5656 >> (zext<64>(extract<7:0>(v5645)) & 0x3f))
   t51 = (v5666 ^ v5639)
   t52 = (v5673 * v5628)
   t53 = (v5680 ^ v5468)
   t54 = concat(0x0, ((v5699 == 1) ? 0x1 : 0x0))
   t55 = (v5729 ^ v5727)
   t56 = (v5731 * v5727)
   t57 = (v5742 >> 0x3c)
   t58 = (v5751 >> 0x20)
   t59 = zext<?>(v5762)
   t60 = (v5755 >> (zext<64>(extract<7:0>(v5744)) & 0x3f))
   t61 = (v5765 ^ v5738)
   t62 = (v5772 * v5727)
   t63 = (v5779 ^ v5468)
   t64 = (v5801 - v4876)
   t65 = (v5803 - v5097)
   t66 = (v5835 + v5827)
   t67 = zext<?>(v5896)
   t68 = zext<?>(v5899)
   t69 = zext<?>(v5907)
   t70 = zext<?>(v5916)
   t71 = zext<?>(v5921)
   t72 = zext<?>(v5929)
   t73 = zext<?>(v5938)
   t74 = zext<?>(v5941)
   t75 = zext<?>(v5950)
   t76 = (v5958 >> 0x16)
   t77 = (v5967 >> 0x15)
   t78 = zext<?>(v5987)
   t79 = concat(0x0, ((v6004 == 1) ? 0x1 : 0x0))
   t80 = concat(0x0, (((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v6029)
   t82 = zext<?>(v6040)
   t83 = zext<?>(v6045)
   t84 = zext<?>(v6054)
   t85 = (v6055 << 0x16)
   t86 = (v5951 | v6065)
   t87 = zext<?>(v6081)
   t88 = zext<?>(v6089)
   t89 = (v6097 >> 0x2c)
   t90 = (v6106 >> 0x2b)
   t91 = zext<?>(v6115)
   t92 = concat(0x0, ((v6132 == 1) ? 0x1 : 0x0))
   t93 = concat(0x0, ((v6152 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v6156)
   t95 = zext<?>(v6164)
   t96 = zext<?>(v6172)
   t97 = zext<?>(v6180)
   t98 = concat(0x0, ((v6201 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v6205)
  t100 = concat(0x0, (((~(v6222) & ~(v6226)) == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v6230)
  t102 = zext<?>(v6238)
  t103 = zext<?>(v6246)
  t104 = zext<?>(v6255)
  t105 = zext<?>(v6264)
  t106 = (v6265 << 0x2c)
  t107 = (v6072 & v6280)
  t108 = (v6282 | v6273)
  t109 = (v6315 - v6289)
  t110 = (v6339 - v6331)
  t111 = (v6307 + v6341)
  t112 = (v6317 - v6361)
  t113 = (v6394 - v6331)
  t114 = (v6407 - v6357)
  t115 = (v6331 + v6357)
  t116 = (v6435 + v6437)
  t117 = (v6369 - v6437)
  t118 = zext<?>(v6499)
  t119 = zext<?>(v6502)
  t120 = zext<?>(v6510)
  t121 = zext<?>(v6519)
  t122 = zext<?>(v6524)
  t123 = zext<?>(v6532)
  t124 = zext<?>(v6541)
  t125 = zext<?>(v6550)
  t126 = zext<?>(v6559)
  t127 = (v6567 >> 0x1b)
  t128 = (v6576 >> 0x1a)
  t129 = zext<?>(v6585)
  t130 = concat(0x0, ((v6602 == 1) ? 0x1 : 0x0))
  t131 = concat(0x0, (((~(v6619) & ~(v6623)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v6627)
  t133 = zext<?>(v6638)
  t134 = zext<?>(v6643)
  t135 = zext<?>(v6651)
  t136 = zext<?>(v6660)
  t137 = zext<?>(v6669)
  t138 = (v6661 << 0x1b)
  t139 = (v6560 | v6677)
  t140 = (v6691 >> 0x36)
  t141 = (v6497 >> 0x35)
  t142 = zext<?>(v6707)
  t143 = concat(0x0, ((v6724 == 1) ? 0x1 : 0x0))
  t144 = concat(0x0, ((v6744 == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v6748)
  t146 = zext<?>(v6756)
  t147 = zext<?>(v6764)
  t148 = zext<?>(v6772)
  t149 = concat(0x0, ((v6793 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v6797)
  t151 = concat(0x0, (((~(v6814) & ~(v6818)) == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v6822)
  t153 = zext<?>(v6830)
  t154 = zext<?>(v6839)
  t155 = zext<?>(v6848)
  t156 = (v6684 & v6857)
  t157 = (v6859 - v6331)
  t158 = zext<?>(v6874)
  t159 = (v6875 << 0x36)
  t160 = (v6866 + v6883)
  t161 = (v6890 - v6357)
  t162 = (v6906 - v6431)
  t163 = (v7588 - v7539)
  t164 = (v7604 - v7539)
  t165 = (v7539 + v7600)
  t166 = (v7606 - v7600)
  t167 = (v7630 + v7614)
  t168 = (v7751 - v7703)
  t169 = (v7753 - v7747)
  t170 = (v7777 + v7761)
  t171 = (v7896 - v7685)
  t172 = (v7898 - v7676)
  t173 = (v7914 + v7906)
  t174 = (v7933 + v7710)
  t175 = (v7980 - v7973)
  t176 = (v8054 - v8046)
  t177 = zext<?>(v8110)
  t178 = zext<?>(v8113)
  t179 = zext<?>(v8121)
  t180 = zext<?>(v8132)
  t181 = zext<?>(v8137)
  t182 = zext<?>(v8145)
  t183 = zext<?>(v8154)
  t184 = zext<?>(v8157)
  t185 = zext<?>(v8166)
  t186 = (v8174 >> 0x14)
  t187 = zext<?>(v8183)
  t188 = concat(0x0, ((v8200 == 1) ? 0x1 : 0x0))
  t189 = concat(0x0, (((~(v8217) & ~(v8221)) == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v8225)
  t191 = zext<?>(v8247)
  t192 = zext<?>(v8265)
  t193 = zext<?>(v8276)
  t194 = zext<?>(v8285)
  t195 = (v8286 << 0x15)
  t196 = (v8167 | v8298)
  t197 = zext<?>(v8312)
  t198 = zext<?>(v8320)
  t199 = (v8328 >> 0x2a)
  t200 = (v8337 >> 0x29)
  t201 = zext<?>(v8346)
  t202 = concat(0x0, ((v8366 == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v8370)
  t204 = zext<?>(v8373)
  t205 = concat(0x0, ((v8392 == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v8400)
  t207 = concat(0x0, (((~(v8417) & ~(v8421)) == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v8432)
  t209 = concat(0x0, ((v8439 == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v8450)
  t211 = (v8459 & v8305)
  t212 = zext<?>(v8468)
  t213 = zext<?>(v8471)
  t214 = zext<?>(v8479)
  t215 = zext<?>(v8489)
  t216 = zext<?>(v8494)
  t217 = zext<?>(v8502)
  t218 = zext<?>(v8511)
  t219 = zext<?>(v8520)
  t220 = (v8512 << 0x2a)
  t221 = (v8461 | v8528)
  t222 = (v8542 >> 0x3e)
  t223 = (v8108 >> 0x3f)
  t224 = zext<?>(v8558)
  t225 = concat(extract<63:8>(v8559), (extract<7:0>(v8558) ^ v3964))
  t226 = concat(0x1567, ((v8575 == 1) ? 0x1 : 0x0))
  t227 = concat(0x0, (((v8366 == 1) ? 0x1 : 0x0) & v8260))
  t228 = concat(0x0, (((v8392 == 1) ? 0x1 : 0x0) | (((v8366 == 1) ? 0x1 : 0x0) & v8260)))
  t229 = concat(extract<63:8>(v8544), ((v8602 == 1) ? 0x1 : 0x0))
  t230 = concat(extract<63:8>(v8544), (((v8602 == 1) ? 0x1 : 0x0) & (((v8392 == 1) ? 0x1 : 0x0) | (((v8366 == 1) ? 0x1 : 0x0) & v8260))))
  t231 = concat(extract<63:8>(v8544), ((((v8602 == 1) ? 0x1 : 0x0) & (((v8392 == 1) ? 0x1 : 0x0) | (((v8366 == 1) ? 0x1 : 0x0) & v8260))) | ((v8575 == 1) ? 0x1 : 0x0)))
  t232 = concat(extract<63:8>(v8544), (((((v8602 == 1) ? 0x1 : 0x0) & (((v8392 == 1) ? 0x1 : 0x0) | (((v8366 == 1) ? 0x1 : 0x0) & v8260))) | ((v8575 == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8558) ^ v3964)))
  t233 = concat(0x0, (((v8439 == 1) ? 0x1 : 0x0) & v8445))
  t234 = concat(0x0, ((((~(v8417) & ~(v8421)) == 1) ? 0x1 : 0x0) | (((v8439 == 1) ? 0x1 : 0x0) & v8445)))
  t235 = zext<?>(v8641)
  t236 = zext<?>(v8650)
  t237 = concat(extract<63:8>(v8451), ((v8664 == 1) ? 0x1 : 0x0))
  t238 = concat(extract<63:8>(v8451), (((v8664 == 1) ? 0x1 : 0x0) & ((((~(v8417) & ~(v8421)) == 1) ? 0x1 : 0x0) | (((v8439 == 1) ? 0x1 : 0x0) & v8445))))
  t239 = concat(extract<63:8>(v8750), (((~(v8677) & ~(v8681)) == 1) ? 0x1 : 0x0))
  t240 = concat(extract<63:8>(v8750), ((((~(v8677) & ~(v8681)) == 1) ? 0x1 : 0x0) | (((v8664 == 1) ? 0x1 : 0x0) & ((((~(v8417) & ~(v8421)) == 1) ? 0x1 : 0x0) | (((v8439 == 1) ? 0x1 : 0x0) & v8445)))))
  t241 = concat(extract<63:8>(v8750), (((((~(v8677) & ~(v8681)) == 1) ? 0x1 : 0x0) | (((v8664 == 1) ? 0x1 : 0x0) & ((((~(v8417) & ~(v8421)) == 1) ? 0x1 : 0x0) | (((v8439 == 1) ? 0x1 : 0x0) & v8445)))) ^ (((((v8602 == 1) ? 0x1 : 0x0) & (((v8392 == 1) ? 0x1 : 0x0) | (((v8366 == 1) ? 0x1 : 0x0) & v8260))) | ((v8575 == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8558) ^ v3964))))
  t242 = zext<?>(v8780)
  t243 = (v8781 << 0x3f)
  t244 = ((extract<0:0>((v8535 >> 0x3f)) == 0) ? v8535 : (v8535 & (v8535 - 0x8000000000000000)))
  t245 = (v8791 - v8793)
  t246 = (v8795 - v8042)
  t247 = (v8803 + v8783)
  t248 = (v8833 - v8793)
  t249 = (v8835 - v8042)
  t250 = (v8851 - v8829)
  t251 = (v8883 - v8867)
  t252 = (v8875 + v8867)
  t253 = (v8998 - v8976)
  t254 = (v9022 + v9014)
  t255 = (v9474 * v9472)
  t256 = (v9480 >> 0x20)
  t257 = (v9489 >> 0x3c)
  t258 = (v9482 >> (zext<64>(extract<7:0>(v9491)) & 0x3f))
  t259 = (v9498 ^ v9476)
  t260 = (v9505 * v9472)
  t261 = (v9512 ^ v9416)
  t262 = concat(extract<63:8>(v9410), 0x0)
  t263 = (v9527 * v9516)
  t264 = (v9533 ^ v9416)
  t265 = (v9535 ^ v9529)
  t266 = (v9549 * v9516)
  t267 = (v9555 - v9551)
  t268 = extract<63:56>(v2048)
  t269 = extract<55:48>(v2048)
  t270 = extract<47:40>(v2048)
  t271 = extract<39:32>(v2048)
  t272 = extract<31:24>(v2048)
  t273 = extract<23:16>(v2048)
  t274 = extract<15:8>(v2048)
  t275 = extract<63:56>(v2050)
  t276 = extract<55:48>(v2050)
  t277 = extract<47:40>(v2050)
  t278 = extract<39:32>(v2050)
  t279 = extract<31:24>(v2050)
  t280 = extract<23:16>(v2050)
  t281 = extract<15:8>(v2050)
  t282 = extract<63:56>(v2054)
  t283 = extract<55:48>(v2054)
  t284 = extract<47:40>(v2054)
  t285 = extract<39:32>(v2054)
  t286 = extract<31:24>(v2054)
  t287 = extract<23:16>(v2054)
  t288 = extract<15:8>(v2054)
  t289 = extract<63:56>(v2058)
  t290 = extract<55:48>(v2058)
  t291 = extract<47:40>(v2058)
  t292 = extract<39:32>(v2058)
  t293 = extract<31:24>(v2058)
  t294 = extract<23:16>(v2058)
  t295 = extract<15:8>(v2058)
  t296 = extract<63:56>(v2056)
  t297 = extract<55:48>(v2056)
  t298 = extract<47:40>(v2056)
  t299 = extract<39:32>(v2056)
  t300 = extract<31:24>(v2056)
  t301 = extract<23:16>(v2056)
  t302 = extract<15:8>(v2056)
  t303 = extract<63:56>(v2051)
  t304 = extract<55:48>(v2051)
  t305 = extract<47:40>(v2051)
  t306 = extract<39:32>(v2051)
  t307 = extract<31:24>(v2051)
  t308 = extract<23:16>(v2051)
  t309 = extract<15:8>(v2051)
  t310 = extract<63:56>(v2053)
  t311 = extract<55:48>(v2053)
  t312 = extract<47:40>(v2053)
  t313 = extract<39:32>(v2053)
  t314 = extract<31:24>(v2053)
  t315 = extract<23:16>(v2053)
  t316 = extract<15:8>(v2053)
  t317 = extract<63:56>(v2055)
  t318 = extract<55:48>(v2055)
  t319 = extract<47:40>(v2055)
  t320 = extract<39:32>(v2055)
  t321 = extract<31:24>(v2055)
  t322 = extract<23:16>(v2055)
  t323 = extract<15:8>(v2055)
  t324 = extract<63:56>(v2057)
  t325 = extract<55:48>(v2057)
  t326 = extract<47:40>(v2057)
  t327 = extract<39:32>(v2057)
  t328 = extract<31:24>(v2057)
  t329 = extract<23:16>(v2057)
  t330 = extract<15:8>(v2057)
  t331 = extract<63:56>(v2403)
  t332 = extract<55:48>(v2403)
  t333 = extract<47:40>(v2403)
  t334 = extract<39:32>(v2403)
  t335 = extract<31:24>(v2403)
  t336 = extract<23:16>(v2403)
  t337 = extract<15:8>(v2403)
  t338 = extract<63:56>(v2059)
  t339 = extract<55:48>(v2059)
  t340 = extract<47:40>(v2059)
  t341 = extract<39:32>(v2059)
  t342 = extract<31:24>(v2059)
  t343 = extract<23:16>(v2059)
  t344 = extract<15:8>(v2059)
  t345 = extract<63:56>(v2049)
  t346 = extract<55:48>(v2049)
  t347 = extract<47:40>(v2049)
  t348 = extract<39:32>(v2049)
  t349 = extract<31:24>(v2049)
  t350 = extract<23:16>(v2049)
  t351 = extract<15:8>(v2049)
  t352 = extract<63:56>(v2805)
  t353 = extract<55:48>(v2805)
  t354 = extract<47:40>(v2805)
  t355 = extract<39:32>(v2805)
  t356 = extract<31:24>(v2805)
  t357 = extract<23:16>(v2805)
  t358 = extract<15:8>(v2805)
  t359 = extract<63:56>(v2982)
  t360 = extract<55:48>(v2982)
  t361 = extract<47:40>(v2982)
  t362 = extract<39:32>(v2982)
  t363 = extract<31:24>(v2982)
  t364 = extract<23:16>(v2982)
  t365 = extract<15:8>(v2982)
  t366 = extract<63:56>(v2995)
  t367 = extract<55:48>(v2995)
  t368 = extract<47:40>(v2995)
  t369 = extract<39:32>(v2995)
  t370 = extract<31:24>(v2995)
  t371 = extract<23:16>(v2995)
  t372 = extract<15:8>(v2995)
  t373 = extract<63:56>(v3008)
  t374 = extract<55:48>(v3008)
  t375 = extract<47:40>(v3008)
  t376 = extract<39:32>(v3008)
  t377 = extract<31:24>(v3008)
  t378 = extract<23:16>(v3008)
  t379 = extract<15:8>(v3008)
  t380 = extract<63:56>(v3034)
  t381 = extract<55:48>(v3034)
  t382 = extract<47:40>(v3034)
  t383 = extract<39:32>(v3034)
  t384 = extract<31:24>(v3034)
  t385 = extract<23:16>(v3034)
  t386 = extract<15:8>(v3034)
  t387 = extract<63:56>(v3049)
  t388 = extract<55:48>(v3049)
  t389 = extract<47:40>(v3049)
  t390 = extract<39:32>(v3049)
  t391 = extract<31:24>(v3049)
  t392 = extract<23:16>(v3049)
  t393 = extract<15:8>(v3049)
  t394 = extract<63:56>(v3066)
  t395 = extract<55:48>(v3066)
  t396 = extract<47:40>(v3066)
  t397 = extract<39:32>(v3066)
  t398 = extract<31:24>(v3066)
  t399 = extract<23:16>(v3066)
  t400 = extract<15:8>(v3066)
  t401 = extract<63:56>(v3064)
  t402 = extract<55:48>(v3064)
  t403 = extract<47:40>(v3064)
  t404 = extract<39:32>(v3064)
  t405 = extract<31:24>(v3064)
  t406 = extract<23:16>(v3064)
  t407 = extract<15:8>(v3064)
  t408 = extract<63:56>(v3062)
  t409 = extract<55:48>(v3062)
  t410 = extract<47:40>(v3062)
  t411 = extract<39:32>(v3062)
  t412 = extract<31:24>(v3062)
  t413 = extract<23:16>(v3062)
  t414 = extract<15:8>(v3062)
  t415 = extract<63:56>(v3911)
  t416 = extract<55:48>(v3911)
  t417 = extract<47:40>(v3911)
  t418 = extract<39:32>(v3911)
  t419 = extract<31:24>(v3911)
  t420 = extract<23:16>(v3911)
  t421 = extract<15:8>(v3911)
  t422 = extract<31:0>(v5350)
  t423 = extract<31:0>(v5433)
  t424 = extract<31:0>(v5505)
  t425 = extract<31:0>(v5645)
  t426 = (v5684 - v5691)
  t427 = extract<31:0>(v5744)
  t428 = extract<63:56>(v5783)
  t429 = extract<55:48>(v5783)
  t430 = extract<47:40>(v5783)
  t431 = extract<39:32>(v5783)
  t432 = extract<31:24>(v5783)
  t433 = extract<23:16>(v5783)
  t434 = extract<15:8>(v5783)
  t435 = extract<31:0>(v5333)
  t436 = (v5896 & 0x1ea9f7)
  t437 = (v5899 + v5899)
  t438 = extract<31:0>((v5894 + v5333))
  t439 = (v5916 & 0x3fffff)
  t440 = -(v5907)
  t441 = extract<31:0>((v5930 + v5333))
  t442 = (v5938 + 0x1ea9f7)
  t443 = (v5941 & 0x3fffff)
  t444 = extract<63:56>(v5969)
  t445 = extract<55:48>(v5969)
  t446 = extract<47:40>(v5969)
  t447 = extract<39:32>(v5969)
  t448 = extract<31:24>(v5969)
  t449 = extract<23:16>(v5969)
  t450 = extract<15:8>(v5969)
  t451 = (extract<31:0>(v5969) & 0x1f499e)
  t452 = (v5921 - 0x1ea9f7)
  t453 = (v5950 - v5921)
  t454 = (extract<31:0>(v5960) + extract<31:0>(v6010))
  t455 = extract<31:0>((v6030 + v6038))
  t456 = (v6040 - v5987)
  t457 = (v6045 - extract<31:0>(v6027))
  t458 = (v6040 & 0x3fffff)
  t459 = (v6054 & 0x3fffff)
  t460 = (extract<31:0>(v6108) & 0xd3ec8)
  t461 = (v6081 - 0xfa4cf)
  t462 = (v6029 & 0x3fffff)
  t463 = (extract<31:0>(v6154) & extract<31:0>(v6010))
  t464 = (v6156 | extract<31:0>(v6138))
  t465 = (v5987 | extract<31:0>(v6027))
  t466 = -(v6172)
  t467 = (v6180 & 0x3fffff)
  t468 = (extract<31:0>(v6203) & extract<31:0>(v6027))
  t469 = (v6089 - v6081)
  t470 = (extract<31:0>(v6228) | v6205)
  t471 = (v6230 | v6115)
  t472 = (v6164 + extract<31:0>(v6099))
  t473 = (v6246 - v6238)
  t474 = (v6255 + 0xe9f64)
  t475 = extract<63:56>(v6331)
  t476 = extract<55:48>(v6331)
  t477 = extract<47:40>(v6331)
  t478 = extract<39:32>(v6331)
  t479 = extract<31:24>(v6331)
  t480 = extract<23:16>(v6331)
  t481 = extract<15:8>(v6331)
  t482 = extract<63:56>(v6453)
  t483 = extract<55:48>(v6453)
  t484 = extract<47:40>(v6453)
  t485 = extract<39:32>(v6453)
  t486 = extract<31:24>(v6453)
  t487 = extract<23:16>(v6453)
  t488 = extract<15:8>(v6453)
  t489 = extract<31:0>(v6497)
  t490 = (v6499 & 0x11e3723)
  t491 = (v6502 + v6502)
  t492 = extract<31:0>((v6495 + v5333))
  t493 = (v6519 & 0x7ffffff)
  t494 = -(v6510)
  t495 = (v6532 + extract<31:0>(v5333))
  t496 = (v6541 + 0x11e3723)
  t497 = (v6550 & 0x7ffffff)
  t498 = (extract<31:0>(v6578) & 0x7e2a0f4)
  t499 = (v6524 - 0x11e3723)
  t500 = (v6559 - v6524)
  t501 = (extract<31:0>(v6569) + extract<31:0>(v6608))
  t502 = extract<31:0>((v6628 + v6636))
  t503 = (v6638 & 0x7ffffff)
  t504 = (v6638 - v6585)
  t505 = (v6651 - extract<31:0>(v6625))
  t506 = (0x7ffffff & v6660)
  t507 = (extract<31:0>(v6700) & 0x53)
  t508 = (v6643 - 0x7f1507a)
  t509 = (v6627 & 0x7ffffff)
  t510 = (extract<31:0>(v6746) & extract<31:0>(v6608))
  t511 = (v6748 | extract<31:0>(v6730))
  t512 = (v6585 | extract<31:0>(v6625))
  t513 = -(v6764)
  t514 = (v6772 & 0x7ffffff)
  t515 = (extract<31:0>(v6795) & extract<31:0>(v6625))
  t516 = (v6669 - v6643)
  t517 = (extract<31:0>(v6820) | v6797)
  t518 = (v6822 + v6707)
  t519 = (v6756 + extract<31:0>(v6693))
  t520 = (v6839 - v6830)
  t521 = (v6848 + 0x229)
  t522 = extract<63:56>(v6966)
  t523 = extract<55:48>(v6966)
  t524 = extract<47:40>(v6966)
  t525 = extract<39:32>(v6966)
  t526 = extract<31:24>(v6966)
  t527 = extract<23:16>(v6966)
  t528 = extract<15:8>(v6966)
  t529 = extract<63:56>(v7634)
  t530 = extract<55:48>(v7634)
  t531 = extract<47:40>(v7634)
  t532 = extract<39:32>(v7634)
  t533 = extract<31:24>(v7634)
  t534 = extract<23:16>(v7634)
  t535 = extract<15:8>(v7634)
  t536 = extract<63:56>(v7781)
  t537 = extract<55:48>(v7781)
  t538 = extract<47:40>(v7781)
  t539 = extract<39:32>(v7781)
  t540 = extract<31:24>(v7781)
  t541 = extract<23:16>(v7781)
  t542 = extract<15:8>(v7781)
  t543 = extract<63:56>(v7937)
  t544 = extract<55:48>(v7937)
  t545 = extract<47:40>(v7937)
  t546 = extract<39:32>(v7937)
  t547 = extract<31:24>(v7937)
  t548 = extract<23:16>(v7937)
  t549 = extract<15:8>(v7937)
  t550 = extract<63:56>(v8056)
  t551 = extract<55:48>(v8056)
  t552 = extract<47:40>(v8056)
  t553 = extract<39:32>(v8056)
  t554 = extract<31:24>(v8056)
  t555 = extract<23:16>(v8056)
  t556 = extract<15:8>(v8056)
  t557 = extract<31:0>(v8108)
  t558 = (v8110 & 0x4e2f9)
  t559 = (v8113 + v8113)
  t560 = extract<31:0>((v8130 + v8108))
  t561 = (v8132 & 0x1fffff)
  t562 = -(v8121)
  t563 = extract<31:0>((v8146 + v8108))
  t564 = (v8154 + 0x14e2f9)
  t565 = (v8157 & 0x1fffff)
  t566 = (extract<31:0>(v8176) & 0x3908f)
  t567 = (v8137 - 0x14e2f9)
  t568 = (v8166 - v8137)
  t569 = extract<31:0>(v8223)
  t570 = extract<63:56>(v8232)
  t571 = extract<55:48>(v8232)
  t572 = extract<47:40>(v8232)
  t573 = extract<39:32>(v8232)
  t574 = extract<31:24>(v8232)
  t575 = extract<23:16>(v8232)
  t576 = extract<15:8>(v8232)
  t577 = (extract<31:0>(v8245) + extract<31:0>(v8206))
  t578 = extract<31:0>(v8206)
  t579 = (0x11c847 + v8247)
  t580 = (v8265 - v8183)
  t581 = (v8276 - v8225)
  t582 = (v8265 & 0x1fffff)
  t583 = (v8285 & 0x1fffff)
  t584 = (extract<31:0>(v8339) & 0xaceb7)
  t585 = (v8247 & 0x1fffff)
  t586 = extract<31:0>(v8368)
  t587 = (v8370 & extract<31:0>(v8206))
  t588 = (v8312 - 0x11c847)
  t589 = (v8373 | extract<31:0>(v8398))
  t590 = (v8320 - v8312)
  t591 = (v8183 + v8225)
  t592 = (v8400 + extract<31:0>(v8330))
  t593 = extract<31:0>(v8448)
  t594 = (v8468 & v8225)
  t595 = (v8471 | extract<31:0>(v8423))
  t596 = extract<31:0>((v8451 + v8487))
  t597 = (v8489 & 0x1fffff)
  t598 = (v8489 - v8346)
  t599 = (v8502 - v8479)
  t600 = (0x1fffff & v8511)
  t601 = (extract<31:0>(v8551) ^ extract<31:0>(v8544))
  t602 = (v8494 - 0x15675b)
  t603 = (v8450 & 0x1fffff)
  t604 = (v8479 + v8346)
  t605 = -(v8641)
  t606 = (v8650 & 0x1fffff)
  t607 = (v8520 - v8494)
  t608 = extract<63:56>(v8698)
  t609 = extract<55:48>(v8698)
  t610 = extract<47:40>(v8698)
  t611 = extract<39:32>(v8698)
  t612 = extract<31:24>(v8698)
  t613 = extract<23:16>(v8698)
  t614 = extract<15:8>(v8698)
  t615 = extract<63:56>(v8711)
  t616 = extract<55:48>(v8711)
  t617 = extract<47:40>(v8711)
  t618 = extract<39:32>(v8711)
  t619 = extract<31:24>(v8711)
  t620 = extract<23:16>(v8711)
  t621 = extract<15:8>(v8711)
  t622 = extract<63:56>(v8724)
  t623 = extract<55:48>(v8724)
  t624 = extract<47:40>(v8724)
  t625 = extract<39:32>(v8724)
  t626 = extract<31:24>(v8724)
  t627 = extract<23:16>(v8724)
  t628 = extract<15:8>(v8724)
  t629 = extract<63:56>(v8750)
  t630 = extract<55:48>(v8750)
  t631 = extract<47:40>(v8750)
  t632 = extract<39:32>(v8750)
  t633 = extract<31:24>(v8750)
  t634 = extract<23:16>(v8750)
  t635 = extract<15:8>(v8750)
  t636 = (((((~(v8677) & ~(v8681)) == 1) ? 0x1 : 0x0) | (((v8664 == 1) ? 0x1 : 0x0) & ((((~(v8417) & ~(v8421)) == 1) ? 0x1 : 0x0) | (((v8439 == 1) ? 0x1 : 0x0) & v8445)))) ^ (((((v8602 == 1) ? 0x1 : 0x0) & (((v8392 == 1) ? 0x1 : 0x0) | (((v8366 == 1) ? 0x1 : 0x0) & v8260))) | ((v8575 == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8558) ^ v3964)))
  t637 = zext<?>(v8779)
  t638 = extract<63:56>(v8929)
  t639 = extract<55:48>(v8929)
  t640 = extract<47:40>(v8929)
  t641 = extract<39:32>(v8929)
  t642 = extract<31:24>(v8929)
  t643 = extract<23:16>(v8929)
  t644 = extract<15:8>(v8929)
  t645 = extract<63:56>(v9380)
  t646 = extract<55:48>(v9380)
  t647 = extract<47:40>(v9380)
  t648 = extract<39:32>(v9380)
  t649 = extract<31:24>(v9380)
  t650 = extract<23:16>(v9380)
  t651 = extract<15:8>(v9380)
  t652 = extract<63:56>(v9410)
  t653 = extract<55:48>(v9410)
  t654 = extract<47:40>(v9410)
  t655 = extract<39:32>(v9410)
  t656 = extract<31:24>(v9410)
  t657 = extract<23:16>(v9410)
  t658 = extract<15:8>(v9410)
  t659 = extract<7:0>(v9551)
  t660 = (0x2 * extract<7:0>(v9551))
  t661 = (0x3 * extract<7:0>(v9551))
  t662 = (0x4 * extract<7:0>(v9551))
  t663 = (0x5 * extract<7:0>(v9551))
  t664 = (0x6 * extract<7:0>(v9551))
  t665 = (0x7 * extract<7:0>(v9551))
  t666 = (0x8 * extract<7:0>(v9551))
  t667 = (0x9 * extract<7:0>(v9551))
  t668 = (0xa * extract<7:0>(v9551))
  t669 = (0xb * extract<7:0>(v9551))
  t670 = (0xc * extract<7:0>(v9551))
  t671 = (0xd * extract<7:0>(v9551))
  t672 = (0xe * extract<7:0>(v9551))
  t673 = (0xf * extract<7:0>(v9551))
  t674 = (0x10 * extract<7:0>(v9551))
  t675 = (0x11 * extract<7:0>(v9551))
  t676 = (0x12 * extract<7:0>(v9551))
  t677 = (0x13 * extract<7:0>(v9551))
  t678 = (0x14 * extract<7:0>(v9551))
  t679 = (0x15 * extract<7:0>(v9551))
  t680 = (0x16 * extract<7:0>(v9551))
  t681 = (0x17 * extract<7:0>(v9551))
  t682 = (0x18 * extract<7:0>(v9551))
  t683 = (0x19 * extract<7:0>(v9551))
  t684 = (0x1a * extract<7:0>(v9551))
  t685 = (0x1b * extract<7:0>(v9551))
  t686 = (0x1c * extract<7:0>(v9551))
  t687 = (0x1d * extract<7:0>(v9551))
  t688 = (0x1e * extract<7:0>(v9551))
  t689 = (0x1f * extract<7:0>(v9551))
  t690 = (0x20 * extract<7:0>(v9551))
  t691 = (0x21 * extract<7:0>(v9551))
  t692 = (0x22 * extract<7:0>(v9551))
  t693 = (0x23 * extract<7:0>(v9551))
  t694 = (0x24 * extract<7:0>(v9551))
  t695 = (0x25 * extract<7:0>(v9551))
  t696 = (0x26 * extract<7:0>(v9551))
  t697 = (0x27 * extract<7:0>(v9551))
  t698 = (0x28 * extract<7:0>(v9551))
  t699 = (0x29 * extract<7:0>(v9551))
  t700 = (0x2a * extract<7:0>(v9551))
  t701 = (0x2b * extract<7:0>(v9551))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401dfca5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d50d05: mov rbp, rsp
    rbp = v2770;

    // 0x141d50d0f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141d50d1a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141d50d23: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x141d50d2b: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x141d50d89: mov rcx, rdx
    rcx = v2820;

    // 0x141d50d99: mov rsi, r13
    rsi = v2915;

    // 0x141d50d9f: mov r9, rsi
    r9 = v2919;

    // 0x141d50db5: imul r10, rdx
    r10 = v2939;

    // 0x141d50dbf: mov r10, r12
    r10 = v2673;

    // 0x141d50dc9: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x141d50dd5: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x141d50de1: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x141d50df0: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141d50dff: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x141d50e0e: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x141d50e16: mov rdi, qword ptr [r10 + 0xf8]
    rdi = v2053;

    // 0x141d50e21: mov r15, qword ptr [r10 + 0x120]
    r15 = v2057;

    // 0x141d50e28: mov r9, qword ptr [r10 + 0x158]
    r9 = v2059;

    // 0x141d50e2f: mov rdi, qword ptr [r10 + 0x170]
    rdi = v2049;

    // 0x141d50e58: mov r10, rsi
    r10 = v2919;

    // 0x141d50e6b: imul r11, rdx
    r11 = v3113;

    // 0x141d50e90: mov r9, rsi
    r9 = v2919;

    // 0x141d50ea3: imul r10, rdx
    r10 = v3175;

    // 0x141d50ed6: mov rax, rsi
    rax = v2919;

    // 0x141d50ee9: imul r10, rdx
    r10 = v3250;

    // 0x141d50f1f: mov r10, rsi
    r10 = v2919;

    // 0x141d50f32: imul r11, rdx
    r11 = v3332;

    // 0x141d50f65: mov r10, rsi
    r10 = v2919;

    // 0x141d50f78: imul r11, rdx
    r11 = v3407;

    // 0x141d50fbb: imul r10, rdx
    r10 = v3480;

    // 0x141d50fcd: sub r13, r15
    r13 = t1;

    // 0x141d50fd0: imul r13, rdx
    r13 = v3530;

    // 0x141d51002: imul rdi, r8
    rdi = v3570;

    // 0x141d51034: mov rbx, qword ptr [rbp - 8]
    rbx = v2862;

    // 0x141d51038: imul rdx, rbx
    rdx = v3620;

    // 0x141d5107e: mov rax, rdi
    rax = v3593;

    // 0x141d5108f: add rax, r9
    rax = v3724;

    // 0x141d51099: mov rsi, qword ptr [r13 + r15]
    rsi = t2;

    // 0x141d510a8: mov rax, rcx
    rax = v2904;

    // 0x141d510ae: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3021;

    // 0x141d510b9: sub rsi, rdx
    rsi = t3;

    // 0x141d510c6: add rcx, rsi
    rcx = t4;

    // 0x141d510c9: imul rcx, r8
    rcx = v3793;

    // 0x141d510da: add r9, rcx
    r9 = t5;

    // 0x141d510dd: sub rsi, r9
    rsi = t6;

    // 0x141d510ea: add r10, rsi
    r10 = t7;

    // 0x141d510fa: mov r8, rax
    r8 = v3770;

    // 0x141d510fd: sub rsi, r9
    rsi = t8;

    // 0x141d51100: imul r10, rbx
    r10 = v3832;

    // 0x141d51104: sub rsi, r10
    rsi = t9;

    // 0x141d51111: add r9, rsi
    r9 = t10;

    // 0x141d51114: add rcx, rdx
    rcx = t11;

    // 0x141d51117: add rcx, r10
    rcx = t12;

    // 0x141d51124: add rax, rcx
    rax = t13;

    // 0x141d5112b: add rax, r9
    rax = v3899;

    // 0x141d5113f: mov r9, r12
    r9 = v3047;

    // 0x141d51142: xor r9, rbx
    r9 = v3930;

    // 0x141d51149: mov rsi, r9
    rsi = v3941;

    // 0x141d5115d: mov rax, r9
    rax = v3941;

    // 0x141d5116d: mov r11, r12
    r11 = v3047;

    // 0x141d5117a: xor r11, r9
    r11 = v4011;

    // 0x141d51181: mov rsi, r11
    rsi = v4020;

    // 0x141d51188: mov r10, r11
    r10 = v4020;

    // 0x141d51199: mov r14, r12
    r14 = v3047;

    // 0x141d511a6: xor r14, r15
    r14 = v4059;

    // 0x141d511ad: mov rsi, r14
    rsi = v4068;

    // 0x141d511b4: mov rbx, r14
    rbx = v4068;

    // 0x141d511d2: mov r9, r12
    r9 = v3047;

    // 0x141d511df: xor r9, r11
    r9 = v4132;

    // 0x141d511e6: mov rsi, r9
    rsi = v4141;

    // 0x141d511ed: mov r14, r9
    r14 = v4141;

    // 0x141d51207: xor r14, r9
    r14 = v4141;

    // 0x141d5123d: mov r11, r12
    r11 = v3047;

    // 0x141d5124a: xor r11, r14
    r11 = v4256;

    // 0x141d51251: mov rsi, r11
    rsi = v4265;

    // 0x141d51258: mov r15, r11
    r15 = v4265;

    // 0x141d5128d: mov rsi, r12
    rsi = v3047;

    // 0x141d5129a: xor rsi, r11
    rsi = v4350;

    // 0x141d512a1: mov rdx, rsi
    rdx = v4359;

    // 0x141d512a8: mov r10, rsi
    r10 = v4359;

    // 0x141d512c1: mov r11, r12
    r11 = v3047;

    // 0x141d512ce: xor r11, rbx
    r11 = v4407;

    // 0x141d512d5: mov rdx, r11
    rdx = v4416;

    // 0x141d512dc: mov rsi, r11
    rsi = v4416;

    // 0x141d51301: mov r10, r12
    r10 = v3047;

    // 0x141d5130e: xor r10, rbx
    r10 = v4478;

    // 0x141d51315: mov rdx, r10
    rdx = v4487;

    // 0x141d5131c: mov r14, r10
    r14 = v4487;

    // 0x141d51348: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2892;

    // 0x141d5135c: sub r10, r9
    r10 = v4573;

    // 0x141d5135f: imul r10, rax
    r10 = v4575;

    // 0x141d51369: mov r11, r12
    r11 = v3047;

    // 0x141d51376: xor r11, r14
    r11 = v4598;

    // 0x141d5137d: mov rdx, r11
    rdx = v4607;

    // 0x141d51384: mov r15, r11
    r15 = v4607;

    // 0x141d51399: mov rdx, rdi
    rdx = v4553;

    // 0x141d513b6: mov r8, r12
    r8 = v3047;

    // 0x141d513c3: xor r8, r11
    r8 = v4690;

    // 0x141d513ca: mov rdx, r8
    rdx = v4699;

    // 0x141d513d1: mov r14, r8
    r14 = v4699;

    // 0x141d513df: mov rcx, rax
    rcx = v4684;

    // 0x141d513f9: add r10, r9
    r10 = v4583;

    // 0x141d513fc: mov rax, r14
    rax = v4763;

    // 0x141d51413: mov r9, r12
    r9 = v3047;

    // 0x141d51420: xor r9, r8
    r9 = v4815;

    // 0x141d51427: mov rdx, r9
    rdx = v4824;

    // 0x141d5142e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3849;

    // 0x141d51438: mov rsi, r9
    rsi = v4824;

    // 0x141d51445: add r15, r10
    r15 = v4781;

    // 0x141d51448: mov r11, r12
    r11 = v3047;

    // 0x141d51455: xor r11, rbx
    r11 = v4886;

    // 0x141d5145c: mov rdx, r11
    rdx = v4895;

    // 0x141d51463: mov r10, r11
    r10 = v4895;

    // 0x141d51481: mov r8, r12
    r8 = v3047;

    // 0x141d5148e: xor r8, r9
    r8 = v4959;

    // 0x141d51495: mov rdx, r8
    rdx = v4968;

    // 0x141d5149c: mov r11, r8
    r11 = v4968;

    // 0x141d514b6: mov rdx, rcx
    rdx = v5003;

    // 0x141d514d8: mov r10, qword ptr [rbp - 8]
    r10 = v2862;

    // 0x141d514e2: mov r14, rdi
    r14 = v4837;

    // 0x141d514f9: imul r9, rcx
    r9 = v5076;

    // 0x141d514fd: mov rcx, rdx
    rcx = v5010;

    // 0x141d51509: mov r11, r12
    r11 = v3047;

    // 0x141d51510: mov rdi, r12
    rdi = v3047;

    // 0x141d5151d: xor rdi, r8
    rdi = v5134;

    // 0x141d51524: mov rdx, rdi
    rdx = v5143;

    // 0x141d5152b: mov r10, rdi
    r10 = v5143;

    // 0x141d51563: mov r12, rdx
    r12 = v5220;

    // 0x141d5156a: mov rdi, r11
    rdi = v5119;

    // 0x141d51577: xor rdi, r8
    rdi = v5242;

    // 0x141d5157e: mov rdx, rdi
    rdx = v5251;

    // 0x141d51585: mov r10, rdi
    r10 = v5251;

    // 0x141d5158f: shr r10, cl
    r10 = v5268;

    // 0x141d515a3: mov rdi, r10
    rdi = v5295;

    // 0x141d515b6: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3008;

    // 0x141d515bd: mov r11, r13
    r11 = v5333;

    // 0x141d515c0: xor r11, r10
    r11 = t14;

    // 0x141d515c3: imul r11, r10
    r11 = t15;

    // 0x141d515c7: mov rdx, r11
    rdx = v5344;

    // 0x141d515ca: shr rdx, 0x3c
    rdx = t16;

    // 0x141d515d5: mov r8, r11
    r8 = v5344;

    // 0x141d515da: shr r8, cl
    r8 = t17;

    // 0x141d515dd: mov ecx, edx
    rcx = t18;

    // 0x141d515df: shr r8, cl
    r8 = t19;

    // 0x141d515ef: xor r8, r11
    r8 = t20;

    // 0x141d515f2: imul r8, r10
    r8 = t21;

    // 0x141d51600: mov r11, r13
    r11 = v5333;

    // 0x141d51603: xor r11, r10
    r11 = t22;

    // 0x141d51606: imul r11, r10
    r11 = t23;

    // 0x141d5160a: mov rdx, r11
    rdx = v5427;

    // 0x141d5160d: shr rdx, 0x3c
    rdx = t24;

    // 0x141d51611: mov rdi, r11
    rdi = v5427;

    // 0x141d51616: shr rdi, cl
    rdi = t25;

    // 0x141d51619: mov ecx, edx
    rcx = t26;

    // 0x141d5161b: shr rdi, cl
    rdi = t27;

    // 0x141d5161e: xor rdi, r11
    rdi = t28;

    // 0x141d51621: imul rdi, r10
    rdi = t29;

    // 0x141d51625: xor r8, rdi
    r8 = t30;

    // 0x141d51632: xor r10, r8
    r10 = t31;

    // 0x141d5163f: mov r11, r13
    r11 = v5333;

    // 0x141d51642: xor r11, r8
    r11 = t32;

    // 0x141d51645: imul r11, r8
    r11 = t33;

    // 0x141d51649: mov rdx, r11
    rdx = v5499;

    // 0x141d5164c: shr rdx, 0x3c
    rdx = t34;

    // 0x141d51650: mov rbx, r11
    rbx = v5499;

    // 0x141d51655: shr rbx, cl
    rbx = t35;

    // 0x141d51658: mov ecx, edx
    rcx = t36;

    // 0x141d5165a: shr rbx, cl
    rbx = t37;

    // 0x141d5165d: xor rbx, r11
    rbx = t38;

    // 0x141d51660: imul rbx, r8
    rbx = t39;

    // 0x141d51664: xor rbx, rdi
    rbx = t40;

    // 0x141d51671: xor rcx, rbx
    rcx = t41;

    // 0x141d51678: mov r11, qword ptr [rbp - 0x18]
    r11 = v3668;

    // 0x141d51682: lea r12, [r9 + rsi]
    r12 = v5097;

    // 0x141d516a1: or rcx, r10
    rcx = t42;

    // 0x141d516a4: sete bl
    rbx = t43;

    // 0x141d516a7: and bl, r11b
    rbx = t44;

    // 0x141d516b4: mov r11, r13
    r11 = v5333;

    // 0x141d516b7: xor r11, r10
    r11 = t45;

    // 0x141d516ba: imul r11, r10
    r11 = t46;

    // 0x141d516be: mov rdx, r11
    rdx = v5639;

    // 0x141d516c1: shr rdx, 0x3c
    rdx = t47;

    // 0x141d516c5: mov r14, r11
    r14 = v5639;

    // 0x141d516ca: shr r14, cl
    r14 = t48;

    // 0x141d516cd: mov ecx, edx
    rcx = t49;

    // 0x141d516cf: shr r14, cl
    r14 = t50;

    // 0x141d516d2: xor r14, r11
    r14 = t51;

    // 0x141d516d5: imul r14, r10
    r14 = t52;

    // 0x141d516d9: xor r14, rdi
    r14 = t53;

    // 0x141d516ee: sete dl
    rdx = t54;

    // 0x141d516f6: mov r14, rdx
    r14 = v5707;

    // 0x141d51707: mov r11, r13
    r11 = v5333;

    // 0x141d5170a: xor r11, r10
    r11 = t55;

    // 0x141d5170d: imul r11, r10
    r11 = t56;

    // 0x141d51711: mov rdx, r11
    rdx = v5738;

    // 0x141d51714: shr rdx, 0x3c
    rdx = t57;

    // 0x141d51718: mov rbx, r11
    rbx = v5738;

    // 0x141d5171d: shr rbx, cl
    rbx = t58;

    // 0x141d51720: mov ecx, edx
    rcx = t59;

    // 0x141d51722: shr rbx, cl
    rbx = t60;

    // 0x141d51725: xor rbx, r11
    rbx = t61;

    // 0x141d51728: imul rbx, r10
    rbx = t62;

    // 0x141d5172c: xor rbx, rdi
    rbx = t63;

    // 0x141d51736: mov rax, rbx
    rax = v5783;

    // 0x141d51739: sub rax, r15
    rax = t64;

    // 0x141d5173c: sub rax, r9
    rax = t65;

    // 0x141d5173f: sub rax, rsi
    rax = v5811;

    // 0x141d51742: sub rax, r8
    rax = v5819;

    // 0x141d5174f: add rcx, rax
    rcx = t66;

    // 0x141d51759: add r12, r8
    r12 = v5845;

    // 0x141d5176d: add r12, rcx
    r12 = v5867;

    // 0x141d5177c: mov ecx, r13d
    rcx = t67;

    // 0x141d5177f: and ecx, eax
    rcx = t68;

    // 0x141d51781: add ecx, ecx
    rcx = t69;

    // 0x141d51783: lea edi, [rax + r13]
    rdi = t70;

    // 0x141d5178c: and edi, edx
    rdi = t71;

    // 0x141d5178e: neg ecx
    rcx = t72;

    // 0x141d51790: lea r15d, [rcx + r13]
    r15 = t73;

    // 0x141d51794: add r15d, 0x1ea9f7
    r15 = t74;

    // 0x141d5179b: and r15d, edx
    r15 = t75;

    // 0x141d5179e: mov rdx, r13
    rdx = v5333;

    // 0x141d517a1: shr rdx, 0x16
    rdx = t76;

    // 0x141d517a5: mov rcx, r13
    rcx = v5333;

    // 0x141d517a8: shr rcx, 0x15
    rcx = t77;

    // 0x141d517b3: and ecx, 0x1f499e
    rcx = t78;

    // 0x141d517bd: setb sil
    rsi = t79;

    // 0x141d517c6: seta al
    rax = t80;

    // 0x141d517c9: add edx, esi
    rdx = t81;

    // 0x141d517d1: lea r8d, [rdx + r10]
    r8 = t82;

    // 0x141d517d5: mov ebx, r8d
    rbx = t82;

    // 0x141d517d8: sub r8d, ecx
    r8 = t83;

    // 0x141d517db: sub r8d, eax
    r8 = t84;

    // 0x141d517de: mov edi, r8d
    rdi = t84;

    // 0x141d517e1: shl r8, 0x16
    r8 = t85;

    // 0x141d517e5: or r15, r8
    r15 = t86;

    // 0x141d517ee: and ebx, r8d
    rbx = t87;

    // 0x141d517f1: and edi, r8d
    rdi = t88;

    // 0x141d517f4: mov r8, r13
    r8 = v5333;

    // 0x141d517f7: shr r8, 0x2c
    r8 = t89;

    // 0x141d517fb: mov r11, r13
    r11 = v5333;

    // 0x141d517fe: shr r11, 0x2b
    r11 = t90;

    // 0x141d51802: and r11d, 0xd3ec8
    r11 = t91;

    // 0x141d5180f: setb r14b
    r14 = t92;

    // 0x141d5181c: sete r10b
    r10 = t93;

    // 0x141d51820: and r10d, esi
    r10 = t94;

    // 0x141d51823: or r10d, r14d
    r10 = t95;

    // 0x141d51826: or ecx, eax
    rcx = t96;

    // 0x141d51828: neg ecx
    rcx = t97;

    // 0x141d51832: sete dl
    rdx = t98;

    // 0x141d51835: and edx, eax
    rdx = t99;

    // 0x141d5183b: seta al
    rax = t100;

    // 0x141d5183e: or eax, edx
    rax = t101;

    // 0x141d51840: or eax, r11d
    rax = t102;

    // 0x141d51843: add r10d, r8d
    r10 = t103;

    // 0x141d51846: sub r10d, eax
    r10 = t104;

    // 0x141d51849: add r10d, 0xe9f64
    r10 = t105;

    // 0x141d51850: shl r10, 0x2c
    r10 = t106;

    // 0x141d5185e: and r15, rax
    r15 = t107;

    // 0x141d51861: or r15, r10
    r15 = t108;

    // 0x141d5187f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2805;

    // 0x141d51883: sub rdx, r15
    rdx = t109;

    // 0x141d51886: mov rax, qword ptr [rbp - 0x88]
    rax = v4330;

    // 0x141d51891: add r15, rax
    r15 = v6289;

    // 0x141d51894: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2818;

    // 0x141d51898: sub rcx, r15
    rcx = t110;

    // 0x141d5189b: add r9, rcx
    r9 = t111;

    // 0x141d5189e: imul r9, qword ptr [rbp - 0x80]
    r9 = v6349;

    // 0x141d518a3: add rax, r9
    rax = v6357;

    // 0x141d518a6: sub rdx, rax
    rdx = t112;

    // 0x141d518a9: mov rax, rdx
    rax = v6369;

    // 0x141d518b5: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3062;

    // 0x141d518c0: sub rdi, r15
    rdi = t113;

    // 0x141d518c3: sub rdi, r9
    rdi = t114;

    // 0x141d518c6: sub rdi, rax
    rdi = v6415;

    // 0x141d518c9: imul rdi, qword ptr [rbp - 0x10]
    rdi = v6423;

    // 0x141d518ce: lea r14, [r15 + r9]
    r14 = t115;

    // 0x141d518d2: add rax, rdi
    rax = v6431;

    // 0x141d518d5: add r14, rax
    r14 = t116;

    // 0x141d518d8: sub rdx, rax
    rdx = t117;

    // 0x141d518eb: add r14, rdx
    r14 = v6445;

    // 0x141d518f3: mov rsi, r13
    rsi = v5333;

    // 0x141d518f6: mov ecx, esi
    rcx = t118;

    // 0x141d518f8: and ecx, eax
    rcx = t119;

    // 0x141d518fa: add ecx, ecx
    rcx = t120;

    // 0x141d518fc: lea edx, [rax + r13]
    rdx = t121;

    // 0x141d51906: and edx, r8d
    rdx = t122;

    // 0x141d51909: neg ecx
    rcx = t123;

    // 0x141d5190b: add ecx, r13d
    rcx = t124;

    // 0x141d5190e: add ecx, 0x11e3723
    rcx = t125;

    // 0x141d51914: and ecx, r8d
    rcx = t126;

    // 0x141d51917: mov r15, r13
    r15 = v5333;

    // 0x141d5191a: shr r15, 0x1b
    r15 = t127;

    // 0x141d5191e: mov r11, r13
    r11 = v5333;

    // 0x141d51921: shr r11, 0x1a
    r11 = t128;

    // 0x141d51925: and r11d, 0x7e2a0f4
    r11 = t129;

    // 0x141d51931: setb r12b
    r12 = t130;

    // 0x141d51939: seta bl
    rbx = t131;

    // 0x141d5193c: add r15d, r12d
    r15 = t132;

    // 0x141d51944: lea edx, [r15 + rax]
    rdx = t133;

    // 0x141d51948: mov r13d, edx
    r13 = t133;

    // 0x141d5194b: and r13d, r8d
    r13 = t134;

    // 0x141d5194e: sub edx, r11d
    rdx = t135;

    // 0x141d51951: sub edx, ebx
    rdx = t136;

    // 0x141d51953: and r8d, edx
    r8 = t137;

    // 0x141d51956: shl rdx, 0x1b
    rdx = t138;

    // 0x141d5195a: or rcx, rdx
    rcx = t139;

    // 0x141d5195d: mov r10, rsi
    r10 = v6497;

    // 0x141d51960: shr r10, 0x36
    r10 = t140;

    // 0x141d51964: shr rsi, 0x35
    rsi = t141;

    // 0x141d51968: and esi, 0x53
    rsi = t142;

    // 0x141d51970: setb dl
    rdx = t143;

    // 0x141d5197c: sete al
    rax = t144;

    // 0x141d5197f: and eax, r12d
    rax = t145;

    // 0x141d51982: or eax, edx
    rax = t146;

    // 0x141d51984: or r11d, ebx
    r11 = t147;

    // 0x141d51987: neg r11d
    r11 = t148;

    // 0x141d51993: sete dl
    rdx = t149;

    // 0x141d51996: and edx, ebx
    rdx = t150;

    // 0x141d5199d: seta bl
    rbx = t151;

    // 0x141d519a0: or ebx, edx
    rbx = t152;

    // 0x141d519a2: add ebx, esi
    rbx = t153;

    // 0x141d519a4: add eax, r10d
    rax = t154;

    // 0x141d519a7: sub eax, ebx
    rax = t155;

    // 0x141d519b3: and rcx, rdx
    rcx = t156;

    // 0x141d519b6: sub rcx, qword ptr [rbp - 0xc0]
    rcx = t157;

    // 0x141d519bd: add eax, 0x229
    rax = t158;

    // 0x141d519c2: shl rax, 0x36
    rax = t159;

    // 0x141d519c6: add rcx, rax
    rcx = t160;

    // 0x141d519c9: sub rcx, r9
    rcx = t161;

    // 0x141d519cc: sub rcx, qword ptr [rbp - 0x50]
    rcx = v6898;

    // 0x141d519d0: sub rcx, rdi
    rcx = t162;

    // 0x141d519d3: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v6472;

    // 0x141d519da: sub rcx, rsi
    rcx = v6914;

    // 0x141d519dd: mov rax, qword ptr [rbp - 0x28]
    rax = v6453;

    // 0x141d519e1: sub rax, rsi
    rax = v6932;

    // 0x141d519e9: add r14, rcx
    r14 = v6487;

    // 0x141d519ec: sub rax, rcx
    rax = v6934;

    // 0x141d519f4: add rax, r14
    rax = v6946;

    // 0x141d519fb: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3047;

    // 0x141d519ff: mov r11, rbx
    r11 = v6985;

    // 0x141d51a0a: mov r12, rbx
    r12 = v6985;

    // 0x141d51a1b: mov rax, r9
    rax = v7014;

    // 0x141d51a29: mov rcx, r8
    rcx = v7027;

    // 0x141d51a3b: add rcx, rsi
    rcx = v7040;

    // 0x141d51a3e: mov r10, rcx
    r10 = v7055;

    // 0x141d51a41: add rcx, rax
    rcx = v7020;

    // 0x141d51a75: mov rsi, rcx
    rsi = v7065;

    // 0x141d51aea: mov r9, rdx
    r9 = v7080;

    // 0x141d51b65: mov r8, qword ptr [rbp - 0x78]
    r8 = v5595;

    // 0x141d51b69: mov rcx, r8
    rcx = v7546;

    // 0x141d51b6c: or rcx, qword ptr [rbp - 0x10]
    rcx = v5084;

    // 0x141d51b70: mov r15, qword ptr [rbp - 0x20]
    r15 = v4734;

    // 0x141d51b74: or rcx, r15
    rcx = v7550;

    // 0x141d51b77: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5707;

    // 0x141d51b7b: mov r12, rbx
    r12 = v7566;

    // 0x141d51b7e: mov r13, qword ptr [rbp - 8]
    r13 = v5220;

    // 0x141d51b82: or r12, r13
    r12 = v7570;

    // 0x141d51b85: or r12, rcx
    r12 = v7559;

    // 0x141d51b88: mov r9, qword ptr [rbp - 0x68]
    r9 = v3049;

    // 0x141d51b8c: mov rcx, r9
    rcx = v7586;

    // 0x141d51b8f: sub rcx, rax
    rcx = t163;

    // 0x141d51b92: mov r10, qword ptr [rbp - 0x80]
    r10 = v4555;

    // 0x141d51b96: imul rcx, r10
    rcx = v7590;

    // 0x141d51b9a: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2982;

    // 0x141d51ba1: sub rdx, rax
    rdx = t164;

    // 0x141d51ba4: add rax, rcx
    rax = t165;

    // 0x141d51ba7: sub rdx, rcx
    rdx = t166;

    // 0x141d51baa: imul rdx, r12
    rdx = v7622;

    // 0x141d51bae: add rdx, rax
    rdx = t167;

    // 0x141d51bc2: mov r11, qword ptr [rbp - 0x48]
    r11 = v3849;

    // 0x141d51bed: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2818;

    // 0x141d51bfa: mov r14, rdx
    r14 = v7695;

    // 0x141d51c1d: imul rsi, r10
    rsi = v7739;

    // 0x141d51c21: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3034;

    // 0x141d51c28: sub rdx, rcx
    rdx = t168;

    // 0x141d51c2e: sub rdx, rsi
    rdx = t169;

    // 0x141d51c31: imul rdx, r12
    rdx = v7769;

    // 0x141d51c35: add rdx, rcx
    rdx = t170;

    // 0x141d51c3f: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5196;

    // 0x141d51c4d: sub r9, rcx
    r9 = v7586;

    // 0x141d51c50: mov rdx, rbx
    rdx = v7566;

    // 0x141d51c53: or rdx, r8
    rdx = v7546;

    // 0x141d51c74: or rsi, rdx
    rsi = v7821;

    // 0x141d51c7b: add rsi, rcx
    rsi = v7809;

    // 0x141d51c82: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3062;

    // 0x141d51c86: sub rcx, rdi
    rcx = t171;

    // 0x141d51c89: sub rcx, rax
    rcx = t172;

    // 0x141d51c96: add rax, rcx
    rax = t173;

    // 0x141d51c99: mov rsi, r10
    rsi = v7598;

    // 0x141d51c9f: imul r12, rax
    r12 = v7916;

    // 0x141d51ca3: add r12, r14
    r12 = t174;

    // 0x141d51cb6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3066;

    // 0x141d51cbd: sub rdx, r14
    rdx = t175;

    // 0x141d51cc0: mov rax, qword ptr [rbp - 0x88]
    rax = v4330;

    // 0x141d51cd8: add r14, rax
    r14 = v7973;

    // 0x141d51cef: imul r10, rsi
    r10 = v8034;

    // 0x141d51cf3: add rax, r10
    rax = v8042;

    // 0x141d51cf6: mov rcx, rdx
    rcx = v7982;

    // 0x141d51cf9: sub rcx, rax
    rcx = t176;

    // 0x141d51d0b: or r13, qword ptr [rbp - 0x10]
    r13 = v5084;

    // 0x141d51d13: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3008;

    // 0x141d51d1a: mov eax, r13d
    rax = t177;

    // 0x141d51d1d: and eax, 0x4e2f9
    rax = t178;

    // 0x141d51d22: add eax, eax
    rax = t179;

    // 0x141d51d29: lea edx, [rcx + r13]
    rdx = t180;

    // 0x141d51d33: and edx, r12d
    rdx = t181;

    // 0x141d51d36: neg eax
    rax = t182;

    // 0x141d51d38: lea ebx, [rax + r13]
    rbx = t183;

    // 0x141d51d3c: add ebx, 0x14e2f9
    rbx = t184;

    // 0x141d51d42: and ebx, r12d
    rbx = t185;

    // 0x141d51d45: mov r8, r13
    r8 = v8108;

    // 0x141d51d48: shr r8, 0x14
    r8 = t186;

    // 0x141d51d4c: and r8d, 0x3908f
    r8 = t187;

    // 0x141d51d58: setb r11b
    r11 = t188;

    // 0x141d51d60: seta al
    rax = t189;

    // 0x141d51d63: mov esi, eax
    rsi = t190;

    // 0x141d51d6f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3747;

    // 0x141d51d76: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3911;

    // 0x141d51d81: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5969;

    // 0x141d51d88: add ecx, r11d
    rcx = t191;

    // 0x141d51d94: add eax, ecx
    rax = t192;

    // 0x141d51d96: mov r9d, eax
    r9 = t192;

    // 0x141d51d99: sub eax, r8d
    rax = t193;

    // 0x141d51d9c: sub eax, esi
    rax = t194;

    // 0x141d51d9e: mov r15d, esi
    r15 = t190;

    // 0x141d51da1: mov edx, eax
    rdx = t194;

    // 0x141d51da3: shl rax, 0x15
    rax = t195;

    // 0x141d51da7: or rbx, rax
    rbx = t196;

    // 0x141d51daa: and r9d, r12d
    r9 = t197;

    // 0x141d51dad: and edx, r12d
    rdx = t198;

    // 0x141d51db0: mov rax, r13
    rax = v8108;

    // 0x141d51db3: shr rax, 0x2a
    rax = t199;

    // 0x141d51db7: mov r14, r13
    r14 = v8108;

    // 0x141d51dba: shr r14, 0x29
    r14 = t200;

    // 0x141d51dbe: and r14d, 0xaceb7
    r14 = t201;

    // 0x141d51dcd: sete dil
    rdi = t202;

    // 0x141d51dd1: mov ecx, edi
    rcx = t203;

    // 0x141d51dd3: and ecx, r11d
    rcx = t204;

    // 0x141d51de1: setb sil
    rsi = t205;

    // 0x141d51de5: or ecx, esi
    rcx = t206;

    // 0x141d51ded: seta r11b
    r11 = t207;

    // 0x141d51df3: add r8d, r15d
    r8 = t208;

    // 0x141d51dfa: sete dl
    rdx = t209;

    // 0x141d51dfd: add ecx, eax
    rcx = t210;

    // 0x141d51e09: and r8, rbx
    r8 = t211;

    // 0x141d51e0c: mov r9d, edx
    r9 = t212;

    // 0x141d51e0f: and r9d, r15d
    r9 = t213;

    // 0x141d51e12: or r9d, r11d
    r9 = t214;

    // 0x141d51e1b: lea eax, [rcx + r15]
    rax = t215;

    // 0x141d51e1f: mov ebx, eax
    rbx = t215;

    // 0x141d51e21: and ebx, r12d
    rbx = t216;

    // 0x141d51e24: sub eax, r14d
    rax = t217;

    // 0x141d51e27: sub eax, r9d
    rax = t218;

    // 0x141d51e2a: and r12d, eax
    r12 = t219;

    // 0x141d51e2d: shl rax, 0x2a
    rax = t220;

    // 0x141d51e31: or r8, rax
    r8 = t221;

    // 0x141d51e34: mov rax, r13
    rax = v8108;

    // 0x141d51e37: shr rax, 0x3e
    rax = t222;

    // 0x141d51e3b: shr r13, 0x3f
    r13 = t223;

    // 0x141d51e3f: xor r13d, eax
    r13 = t224;

    // 0x141d51e42: xor r13b, byte ptr [rbp - 0x48]
    r13 = t225;

    // 0x141d51e49: setb r15b
    r15 = t226;

    // 0x141d51e4d: and dil, byte ptr [rbp - 0x60]
    rdi = t227;

    // 0x141d51e51: or sil, dil
    rsi = t228;

    // 0x141d51e5a: sete al
    rax = t229;

    // 0x141d51e5d: and al, sil
    rax = t230;

    // 0x141d51e60: or al, r15b
    rax = t231;

    // 0x141d51e63: xor al, r13b
    rax = t232;

    // 0x141d51e66: and dl, byte ptr [rbp - 0x58]
    rdx = t233;

    // 0x141d51e69: or r11b, dl
    r11 = t234;

    // 0x141d51e6c: add r9d, r14d
    r9 = t235;

    // 0x141d51e6f: neg r9d
    r9 = t236;

    // 0x141d51e79: sete cl
    rcx = t237;

    // 0x141d51e7c: and cl, r11b
    rcx = t238;

    // 0x141d51e82: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v5875;

    // 0x141d51e89: mov r15, qword ptr [rbp - 0xf8]
    r15 = v2673;

    // 0x141d51e93: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6966;

    // 0x141d51e9b: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7634;

    // 0x141d51ea6: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7781;

    // 0x141d51eb4: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7877;

    // 0x141d51ebf: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7937;

    // 0x141d51eca: seta dl
    rdx = t239;

    // 0x141d51ecd: or dl, cl
    rdx = t240;

    // 0x141d51ecf: xor dl, al
    rdx = t241;

    // 0x141d51ed1: movzx eax, dl
    rax = t242;

    // 0x141d51ed4: shl rax, 0x3f
    rax = t243;

    // 0x141d51ed8: btr r8, 0x3f
    r8 = t244;

    // 0x141d51edd: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8005;

    // 0x141d51ee1: sub r8, rcx
    r8 = t245;

    // 0x141d51ee4: sub r8, r10
    r8 = t246;

    // 0x141d51ee7: add r8, rax
    r8 = t247;

    // 0x141d51eea: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8075;

    // 0x141d51eee: sub r8, rdx
    r8 = v8811;

    // 0x141d51ef1: imul r8, qword ptr [rbp - 0x70]
    r8 = v8821;

    // 0x141d51ef6: mov rax, qword ptr [rbp - 0x120]
    rax = v2995;

    // 0x141d51efd: sub rax, rcx
    rax = t248;

    // 0x141d51f00: sub rax, r10
    rax = t249;

    // 0x141d51f03: sub rax, rdx
    rax = v8843;

    // 0x141d51f06: sub rax, r8
    rax = t250;

    // 0x141d51f09: add r8, rdx
    r8 = v8829;

    // 0x141d51f0f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8056;

    // 0x141d51f16: sub rcx, r8
    rcx = t251;

    // 0x141d51f19: add r10, r8
    r10 = t252;

    // 0x141d51f1c: mov r12, qword ptr [rbp - 0x78]
    r12 = v5595;

    // 0x141d51f24: sub rcx, rax
    rcx = v8885;

    // 0x141d51f27: add r10, rax
    r10 = v8893;

    // 0x141d51f2a: mov r11, qword ptr [rbp - 0x18]
    r11 = v5707;

    // 0x141d51f32: add r10, rcx
    r10 = v8915;

    // 0x141d51f3c: mov r8, qword ptr [rbp - 0x118]
    r8 = v4210;

    // 0x141d51f43: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4763;

    // 0x141d51f5a: mov r9, qword ptr [rbp - 0x20]
    r9 = v4734;

    // 0x141d51f62: lea rcx, [r8 + rax]
    rcx = v8948;

    // 0x141d51f66: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2792;

    // 0x141d51f7d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5783;

    // 0x141d51f84: sub rdx, rcx
    rdx = t253;

    // 0x141d51f87: mov r10, qword ptr [rbp - 8]
    r10 = v5220;

    // 0x141d51f8f: sub rdx, rsi
    rdx = v9000;

    // 0x141d51f9c: add rcx, rdx
    rcx = t254;

    // 0x141d51fa2: add r8, rax
    r8 = v9032;

    // 0x141d51fa5: add r8, rsi
    r8 = v9040;

    // 0x141d51fb9: add rax, rcx
    rax = v9058;

    // 0x141d51fef: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4330;

    // 0x141d52012: add rcx, rax
    rcx = v9140;

    // 0x141d52015: imul rcx, qword ptr [rbp - 0x80]
    rcx = v9142;

    // 0x141d5202f: sub rax, rdx
    rax = v9154;

    // 0x141d5203f: imul rsi, qword ptr [rbp - 0x10]
    rsi = v9180;

    // 0x141d52058: sub rax, r8
    rax = v9192;

    // 0x141d5206c: sub rax, r9
    rax = v9214;

    // 0x141d52076: mov rdi, r14
    rdi = v9130;

    // 0x141d52079: add rdi, qword ptr [rbp - 0xb0]
    rdi = v3021;

    // 0x141d52083: add rdi, rdx
    rdi = v9266;

    // 0x141d52089: add rdi, r8
    rdi = v9282;

    // 0x141d5208c: add rdi, r9
    rdi = v9290;

    // 0x141d5208f: add rdi, rax
    rdi = v9298;

    // 0x141d520a2: mov r12, r15
    r12 = v8685;

    // 0x141d520ac: pop rbp
    rbp = v2057;

    // 0x14046f870: mov rsp, r12
    rsp = v9332;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8698;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8711;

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
    r9 = v8724;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8737;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8750;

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
    rdx = v8929;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023664: mov rax, rcx
    rax = v9360;

    // 0x140023667: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140023671: mov r9, rdx
    r9 = v9416;

    // 0x140023674: imul r9, r8
    r9 = t255;

    // 0x140023678: mov r10, r9
    r10 = v9476;

    // 0x14002367b: shr r10, 0x20
    r10 = t256;

    // 0x14002367f: mov rcx, r9
    rcx = v9476;

    // 0x140023682: shr rcx, 0x3c
    rcx = t257;

    // 0x140023686: shr r10, cl
    r10 = t258;

    // 0x140023689: xor r10, r9
    r10 = t259;

    // 0x14002368c: imul r10, r8
    r10 = t260;

    // 0x140023690: xor r10, rdx
    r10 = t261;

    // 0x140023693: mov bl, byte ptr [rax + 8]
    rbx = t262;

    // 0x140023696: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1400236a9: imul rax, r10
    rax = t263;

    // 0x1400236b7: xor rcx, rdx
    rcx = t264;

    // 0x1400236ba: xor rcx, rax
    rcx = t265;

    // 0x1400236c7: imul rax, r10
    rax = t266;

    // 0x1400236d2: sub rdx, rax
    rdx = t267;

    // 0x1400236d5: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t268;
    *(uint8_t*)0x7fff001fee4e = t269;
    *(uint8_t*)0x7fff001fee4d = t270;
    *(uint8_t*)0x7fff001fee4c = t271;
    *(uint8_t*)0x7fff001fee4b = t272;
    *(uint8_t*)0x7fff001fee4a = t273;
    *(uint8_t*)0x7fff001fee49 = t274;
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
    *(uint8_t*)0x7fff001fee77 = t275;
    *(uint8_t*)0x7fff001fee76 = t276;
    *(uint8_t*)0x7fff001fee75 = t277;
    *(uint8_t*)0x7fff001fee74 = t278;
    *(uint8_t*)0x7fff001fee73 = t279;
    *(uint8_t*)0x7fff001fee72 = t280;
    *(uint8_t*)0x7fff001fee71 = t281;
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
    *(uint8_t*)0x7fff001fee97 = t282;
    *(uint8_t*)0x7fff001fee96 = t283;
    *(uint8_t*)0x7fff001fee95 = t284;
    *(uint8_t*)0x7fff001fee94 = t285;
    *(uint8_t*)0x7fff001fee93 = t286;
    *(uint8_t*)0x7fff001fee92 = t287;
    *(uint8_t*)0x7fff001fee91 = t288;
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
    *(uint8_t*)0x7fff001feecf = t289;
    *(uint8_t*)0x7fff001feece = t290;
    *(uint8_t*)0x7fff001feecd = t291;
    *(uint8_t*)0x7fff001feecc = t292;
    *(uint8_t*)0x7fff001feecb = t293;
    *(uint8_t*)0x7fff001feeca = t294;
    *(uint8_t*)0x7fff001feec9 = t295;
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
    *(uint8_t*)0x7fff001fee27 = t296;
    *(uint8_t*)0x7fff001fee26 = t297;
    *(uint8_t*)0x7fff001fee25 = t298;
    *(uint8_t*)0x7fff001fee24 = t299;
    *(uint8_t*)0x7fff001fee23 = t300;
    *(uint8_t*)0x7fff001fee22 = t301;
    *(uint8_t*)0x7fff001fee21 = t302;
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
    *(uint8_t*)0x7fff001fef2f = t303;
    *(uint8_t*)0x7fff001fef2e = t304;
    *(uint8_t*)0x7fff001fef2d = t305;
    *(uint8_t*)0x7fff001fef2c = t306;
    *(uint8_t*)0x7fff001fef2b = t307;
    *(uint8_t*)0x7fff001fef2a = t308;
    *(uint8_t*)0x7fff001fef29 = t309;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t310;
    *(uint8_t*)0x7fff001fef3e = t311;
    *(uint8_t*)0x7fff001fef3d = t312;
    *(uint8_t*)0x7fff001fef3c = t313;
    *(uint8_t*)0x7fff001fef3b = t314;
    *(uint8_t*)0x7fff001fef3a = t315;
    *(uint8_t*)0x7fff001fef39 = t316;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t317;
    *(uint8_t*)0x7fff001fef46 = t318;
    *(uint8_t*)0x7fff001fef45 = t319;
    *(uint8_t*)0x7fff001fef44 = t320;
    *(uint8_t*)0x7fff001fef43 = t321;
    *(uint8_t*)0x7fff001fef42 = t322;
    *(uint8_t*)0x7fff001fef41 = t323;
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
    *(uint8_t*)0x7fff001fef67 = t324;
    *(uint8_t*)0x7fff001fef66 = t325;
    *(uint8_t*)0x7fff001fef65 = t326;
    *(uint8_t*)0x7fff001fef64 = t327;
    *(uint8_t*)0x7fff001fef63 = t328;
    *(uint8_t*)0x7fff001fef62 = t329;
    *(uint8_t*)0x7fff001fef61 = t330;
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
    *(uint8_t*)0x7fff001fef97 = t331;
    *(uint8_t*)0x7fff001fef96 = t332;
    *(uint8_t*)0x7fff001fef95 = t333;
    *(uint8_t*)0x7fff001fef94 = t334;
    *(uint8_t*)0x7fff001fef93 = t335;
    *(uint8_t*)0x7fff001fef92 = t336;
    *(uint8_t*)0x7fff001fef91 = t337;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t338;
    *(uint8_t*)0x7fff001fef9e = t339;
    *(uint8_t*)0x7fff001fef9d = t340;
    *(uint8_t*)0x7fff001fef9c = t341;
    *(uint8_t*)0x7fff001fef9b = t342;
    *(uint8_t*)0x7fff001fef9a = t343;
    *(uint8_t*)0x7fff001fef99 = t344;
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
    *(uint8_t*)0x7fff001fefb7 = t345;
    *(uint8_t*)0x7fff001fefb6 = t346;
    *(uint8_t*)0x7fff001fefb5 = t347;
    *(uint8_t*)0x7fff001fefb4 = t348;
    *(uint8_t*)0x7fff001fefb3 = t349;
    *(uint8_t*)0x7fff001fefb2 = t350;
    *(uint8_t*)0x7fff001fefb1 = t351;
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

    // 0x14047d042: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401dfcb6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401dfcc7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d50d04: push rbp
    *(uint8_t*)0x7fff001fee37 = t324;
    *(uint8_t*)0x7fff001fee36 = t325;
    *(uint8_t*)0x7fff001fee35 = t326;
    *(uint8_t*)0x7fff001fee34 = t327;
    *(uint8_t*)0x7fff001fee33 = t328;
    *(uint8_t*)0x7fff001fee32 = t329;
    *(uint8_t*)0x7fff001fee31 = t330;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d50d13: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xf;
    *(uint8_t*)0x7fff001fed7e = 0xa0;
    *(uint8_t*)0x7fff001fed7d = 0x55;
    *(uint8_t*)0x7fff001fed7c = 0xcb;
    *(uint8_t*)0x7fff001fed7b = 0xb5;
    *(uint8_t*)0x7fff001fed7a = 0xc;
    *(uint8_t*)0x7fff001fed79 = 0xd3;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x141d50d1f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t352;
    *(uint8_t*)0x7fff001fee0e = t353;
    *(uint8_t*)0x7fff001fee0d = t354;
    *(uint8_t*)0x7fff001fee0c = t355;
    *(uint8_t*)0x7fff001fee0b = t356;
    *(uint8_t*)0x7fff001fee0a = t357;
    *(uint8_t*)0x7fff001fee09 = t358;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x141d50d4a: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x10c428586f5faf3f;

    // 0x141d50d5d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x10c428586f5faf40;

    // 0x141d50d64: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2862;

    // 0x141d50d75: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1b1d0f0f8737949a;

    // 0x141d50d86: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1b1d0f0f87379499;

    // 0x141d50dc2: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x141d50dce: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t359;
    *(uint8_t*)0x7fff001feda6 = t360;
    *(uint8_t*)0x7fff001feda5 = t361;
    *(uint8_t*)0x7fff001feda4 = t362;
    *(uint8_t*)0x7fff001feda3 = t363;
    *(uint8_t*)0x7fff001feda2 = t364;
    *(uint8_t*)0x7fff001feda1 = t365;
    *(uint64_t*)0x7fff001feda0 = v2982;

    // 0x141d50dda: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t366;
    *(uint8_t*)0x7fff001fed16 = t367;
    *(uint8_t*)0x7fff001fed15 = t368;
    *(uint8_t*)0x7fff001fed14 = t369;
    *(uint8_t*)0x7fff001fed13 = t370;
    *(uint8_t*)0x7fff001fed12 = t371;
    *(uint8_t*)0x7fff001fed11 = t372;
    *(uint64_t*)0x7fff001fed10 = v2995;

    // 0x141d50de9: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t373;
    *(uint8_t*)0x7fff001fed8e = t374;
    *(uint8_t*)0x7fff001fed8d = t375;
    *(uint8_t*)0x7fff001fed8c = t376;
    *(uint8_t*)0x7fff001fed8b = t377;
    *(uint8_t*)0x7fff001fed8a = t378;
    *(uint8_t*)0x7fff001fed89 = t379;
    *(uint64_t*)0x7fff001fed88 = v3008;

    // 0x141d50df8: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3021;

    // 0x141d50e07: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t380;
    *(uint8_t*)0x7fff001fed9e = t381;
    *(uint8_t*)0x7fff001fed9d = t382;
    *(uint8_t*)0x7fff001fed9c = t383;
    *(uint8_t*)0x7fff001fed9b = t384;
    *(uint8_t*)0x7fff001fed9a = t385;
    *(uint8_t*)0x7fff001fed99 = t386;
    *(uint64_t*)0x7fff001fed98 = v3034;

    // 0x141d50e1d: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t387;
    *(uint8_t*)0x7fff001fedce = t388;
    *(uint8_t*)0x7fff001fedcd = t389;
    *(uint8_t*)0x7fff001fedcc = t390;
    *(uint8_t*)0x7fff001fedcb = t391;
    *(uint8_t*)0x7fff001fedca = t392;
    *(uint8_t*)0x7fff001fedc9 = t393;
    *(uint64_t*)0x7fff001fedc8 = v3049;

    // 0x141d50e36: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t394;
    *(uint8_t*)0x7fff001fed96 = t395;
    *(uint8_t*)0x7fff001fed95 = t396;
    *(uint8_t*)0x7fff001fed94 = t397;
    *(uint8_t*)0x7fff001fed93 = t398;
    *(uint8_t*)0x7fff001fed92 = t399;
    *(uint8_t*)0x7fff001fed91 = t400;
    *(uint64_t*)0x7fff001fed90 = v3066;

    // 0x141d50e47: mov qword ptr [r10 + rax], r9
    *(uint8_t*)0x7fff001fed0f = t401;
    *(uint8_t*)0x7fff001fed0e = t402;
    *(uint8_t*)0x7fff001fed0d = t403;
    *(uint8_t*)0x7fff001fed0c = t404;
    *(uint8_t*)0x7fff001fed0b = t405;
    *(uint8_t*)0x7fff001fed0a = t406;
    *(uint8_t*)0x7fff001fed09 = t407;
    *(uint64_t*)0x7fff001fed08 = v3064;

    // 0x141d50e7f: mov qword ptr [r10 + rax], r9
    *(uint8_t*)0x7fff001fed0f = t401;
    *(uint8_t*)0x7fff001fed0e = t402;
    *(uint8_t*)0x7fff001fed0d = t403;
    *(uint8_t*)0x7fff001fed0c = t404;
    *(uint8_t*)0x7fff001fed0b = t405;
    *(uint8_t*)0x7fff001fed0a = t406;
    *(uint8_t*)0x7fff001fed09 = t407;
    *(uint64_t*)0x7fff001fed08 = v3064;

    // 0x141d50f01: mov dword ptr [rbp - 0x10], edi
    *(uint32_t*)0x7fff001fee20 = 0x15718c58;

    // 0x141d50fc2: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x141d50fc9: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t408;
    *(uint8_t*)0x7fff001fedf6 = t409;
    *(uint8_t*)0x7fff001fedf5 = t410;
    *(uint8_t*)0x7fff001fedf4 = t411;
    *(uint8_t*)0x7fff001fedf3 = t412;
    *(uint8_t*)0x7fff001fedf2 = t413;
    *(uint8_t*)0x7fff001fedf1 = t414;
    *(uint64_t*)0x7fff001fedf0 = v3062;

    // 0x141d50ffe: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2892;

    // 0x141d51049: cmp rcx, r10
    *(bytes<0>*)<sym> = 0xde93c74cfe81337c;

    // 0x141d5105a: mov dword ptr [r10 + r9], esi
    *(uint8_t*)0x7fff001fed0b = 0x92;
    *(uint8_t*)0x7fff001fed0a = 0x96;
    *(uint8_t*)0x7fff001fed09 = 0x4c;
    *(uint32_t*)0x7fff001fed08 = 0x92964cb8;

    // 0x141d51087: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3668;

    // 0x141d51092: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x5b;
    *(uint8_t*)0x7fff001fed26 = 0x55;
    *(uint8_t*)0x7fff001fed25 = 0x8;
    *(uint8_t*)0x7fff001fed24 = 0xb4;
    *(uint8_t*)0x7fff001fed23 = 0xdf;
    *(uint8_t*)0x7fff001fed22 = 0xea;
    *(uint8_t*)0x7fff001fed21 = 0x5b;
    *(uint64_t*)0x7fff001fed20 = v3747;

    // 0x141d5112e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t415;
    *(uint8_t*)0x7fff001fed2e = t416;
    *(uint8_t*)0x7fff001fed2d = t417;
    *(uint8_t*)0x7fff001fed2c = t418;
    *(uint8_t*)0x7fff001fed2b = t419;
    *(uint8_t*)0x7fff001fed2a = t420;
    *(uint8_t*)0x7fff001fed29 = t421;
    *(uint64_t*)0x7fff001fed28 = v3911;

    // 0x141d51153: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x8c;
    *(uint8_t*)0x7fff001fedee = 0x20;
    *(uint8_t*)0x7fff001feded = 0x3c;
    *(uint8_t*)0x7fff001fedec = 0x6b;
    *(uint8_t*)0x7fff001fedeb = 0xd9;
    *(uint8_t*)0x7fff001fedea = 0xfc;
    *(uint8_t*)0x7fff001fede9 = 0x7e;
    *(uint64_t*)0x7fff001fede8 = v3849;

    // 0x141d51221: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xf7;
    *(uint8_t*)0x7fff001fed1e = 0x38;
    *(uint8_t*)0x7fff001fed1d = 0x4;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0xda;
    *(uint8_t*)0x7fff001fed1a = 0xf9;
    *(uint8_t*)0x7fff001fed19 = 0xd5;
    *(uint64_t*)0x7fff001fed18 = v4210;

    // 0x141d51279: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7261877d2858f3a4;

    // 0x141d51286: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4330;

    // 0x141d5134e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4555;

    // 0x141d513ad: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa94e882504293983;

    // 0x141d513e4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4734;

    // 0x141d513f2: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0xa3;
    *(uint8_t*)0x7fff001fed36 = 0x6;
    *(uint8_t*)0x7fff001fed35 = 0x8f;
    *(uint8_t*)0x7fff001fed34 = 0x85;
    *(uint8_t*)0x7fff001fed33 = 0x63;
    *(uint8_t*)0x7fff001fed32 = 0xed;
    *(uint8_t*)0x7fff001fed31 = 0x16;
    *(uint64_t*)0x7fff001fed30 = v4763;

    // 0x141d514b9: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xa0;
    *(uint8_t*)0x7fff001fedd6 = 0xbe;
    *(uint8_t*)0x7fff001fedd5 = 0xe;
    *(uint8_t*)0x7fff001fedd4 = 0x82;
    *(uint64_t*)0x7fff001fedd0 = v5003;

    // 0x141d514d4: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xcc;
    *(uint8_t*)0x7fff001fedde = 0xb5;
    *(uint8_t*)0x7fff001feddd = 0xc5;
    *(uint8_t*)0x7fff001feddc = 0xb4;
    *(uint64_t*)0x7fff001fedd8 = v5043;

    // 0x141d514f5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5084;

    // 0x141d5150c: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v3047;

    // 0x141d5154f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xc7;
    *(uint8_t*)0x7fff001fed5e = 0x57;
    *(uint8_t*)0x7fff001fed5d = 0x4d;
    *(uint8_t*)0x7fff001fed5c = 0x3;
    *(uint8_t*)0x7fff001fed5b = 0xc2;
    *(uint8_t*)0x7fff001fed5a = 0x6f;
    *(uint8_t*)0x7fff001fed59 = 0x2a;
    *(uint64_t*)0x7fff001fed58 = v5196;

    // 0x141d51566: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5220;

    // 0x141d5159c: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0xb3;
    *(uint8_t*)0x7fff001fed46 = 0x2c;
    *(uint8_t*)0x7fff001fed45 = 0xbe;
    *(uint8_t*)0x7fff001fed44 = 0x1a;
    *(uint8_t*)0x7fff001fed43 = 0x60;
    *(uint8_t*)0x7fff001fed42 = 0xe7;
    *(uint8_t*)0x7fff001fed41 = 0xa4;
    *(uint64_t*)0x7fff001fed40 = v5295;

    // 0x141d515dd: mov ecx, edx
    *(bytes<0>*)<sym> = t422;

    // 0x141d51619: mov ecx, edx
    *(bytes<0>*)<sym> = t423;

    // 0x141d51658: mov ecx, edx
    *(bytes<0>*)<sym> = t424;

    // 0x141d51699: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5595;

    // 0x141d516cd: mov ecx, edx
    *(bytes<0>*)<sym> = t425;

    // 0x141d516e6: cmp r14, rcx
    *(bytes<0>*)<sym> = t426;

    // 0x141d516f9: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5707;

    // 0x141d51720: mov ecx, edx
    *(bytes<0>*)<sym> = t427;

    // 0x141d5172f: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t428;
    *(uint8_t*)0x7fff001fed4e = t429;
    *(uint8_t*)0x7fff001fed4d = t430;
    *(uint8_t*)0x7fff001fed4c = t431;
    *(uint8_t*)0x7fff001fed4b = t432;
    *(uint8_t*)0x7fff001fed4a = t433;
    *(uint8_t*)0x7fff001fed49 = t434;
    *(uint64_t*)0x7fff001fed48 = v5783;

    // 0x141d51770: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0xbe;
    *(uint8_t*)0x7fff001fed56 = 0x4;
    *(uint8_t*)0x7fff001fed55 = 0x8f;
    *(uint8_t*)0x7fff001fed54 = 0x86;
    *(uint8_t*)0x7fff001fed53 = 0x3e;
    *(uint8_t*)0x7fff001fed52 = 0x77;
    *(uint8_t*)0x7fff001fed51 = 0x54;
    *(uint64_t*)0x7fff001fed50 = v5875;

    // 0x141d5177c: mov ecx, r13d
    *(bytes<0>*)<sym> = t435;

    // 0x141d5177f: and ecx, eax
    *(bytes<0>*)<sym> = t436;

    // 0x141d51781: add ecx, ecx
    *(bytes<0>*)<sym> = t437;

    // 0x141d51783: lea edi, [rax + r13]
    *(bytes<0>*)<sym> = t438;

    // 0x141d5178c: and edi, edx
    *(bytes<0>*)<sym> = t439;

    // 0x141d5178e: neg ecx
    *(bytes<0>*)<sym> = t440;

    // 0x141d51790: lea r15d, [rcx + r13]
    *(bytes<0>*)<sym> = t441;

    // 0x141d51794: add r15d, 0x1ea9f7
    *(bytes<0>*)<sym> = t442;

    // 0x141d5179b: and r15d, edx
    *(bytes<0>*)<sym> = t443;

    // 0x141d517ac: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t444;
    *(uint8_t*)0x7fff001fed66 = t445;
    *(uint8_t*)0x7fff001fed65 = t446;
    *(uint8_t*)0x7fff001fed64 = t447;
    *(uint8_t*)0x7fff001fed63 = t448;
    *(uint8_t*)0x7fff001fed62 = t449;
    *(uint8_t*)0x7fff001fed61 = t450;
    *(uint64_t*)0x7fff001fed60 = v5969;

    // 0x141d517b3: and ecx, 0x1f499e
    *(bytes<0>*)<sym> = t451;

    // 0x141d517bb: cmp edi, eax
    *(bytes<0>*)<sym> = t452;

    // 0x141d517c3: cmp r15d, edi
    *(bytes<0>*)<sym> = t453;

    // 0x141d517c9: add edx, esi
    *(bytes<0>*)<sym> = t454;

    // 0x141d517d1: lea r8d, [rdx + r10]
    *(bytes<0>*)<sym> = t455;

    // 0x141d517d8: sub r8d, ecx
    *(bytes<0>*)<sym> = t456;

    // 0x141d517db: sub r8d, eax
    *(bytes<0>*)<sym> = t457;

    // 0x141d517ee: and ebx, r8d
    *(bytes<0>*)<sym> = t458;

    // 0x141d517f1: and edi, r8d
    *(bytes<0>*)<sym> = t459;

    // 0x141d51802: and r11d, 0xd3ec8
    *(bytes<0>*)<sym> = t460;

    // 0x141d5180c: cmp ebx, r10d
    *(bytes<0>*)<sym> = t461;

    // 0x141d51816: test edx, 0x3fffff
    *(bytes<0>*)<sym> = t462;

    // 0x141d51820: and r10d, esi
    *(bytes<0>*)<sym> = t463;

    // 0x141d51823: or r10d, r14d
    *(bytes<0>*)<sym> = t464;

    // 0x141d51826: or ecx, eax
    *(bytes<0>*)<sym> = t465;

    // 0x141d51828: neg ecx
    *(bytes<0>*)<sym> = t466;

    // 0x141d5182c: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = t467;

    // 0x141d51835: and edx, eax
    *(bytes<0>*)<sym> = t468;

    // 0x141d51839: cmp edi, ebx
    *(bytes<0>*)<sym> = t469;

    // 0x141d5183e: or eax, edx
    *(bytes<0>*)<sym> = t470;

    // 0x141d51840: or eax, r11d
    *(bytes<0>*)<sym> = t471;

    // 0x141d51843: add r10d, r8d
    *(bytes<0>*)<sym> = t472;

    // 0x141d51846: sub r10d, eax
    *(bytes<0>*)<sym> = t473;

    // 0x141d51849: add r10d, 0xe9f64
    *(bytes<0>*)<sym> = t474;

    // 0x141d518b1: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6379;

    // 0x141d518b9: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t475;
    *(uint8_t*)0x7fff001fed76 = t476;
    *(uint8_t*)0x7fff001fed75 = t477;
    *(uint8_t*)0x7fff001fed74 = t478;
    *(uint8_t*)0x7fff001fed73 = t479;
    *(uint8_t*)0x7fff001fed72 = t480;
    *(uint8_t*)0x7fff001fed71 = t481;
    *(uint64_t*)0x7fff001fed70 = v6331;

    // 0x141d518db: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t482;
    *(uint8_t*)0x7fff001fee0e = t483;
    *(uint8_t*)0x7fff001fee0d = t484;
    *(uint8_t*)0x7fff001fee0c = t485;
    *(uint8_t*)0x7fff001fee0b = t486;
    *(uint8_t*)0x7fff001fee0a = t487;
    *(uint8_t*)0x7fff001fee09 = t488;
    *(uint64_t*)0x7fff001fee08 = v6453;

    // 0x141d518e4: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6472;

    // 0x141d518f6: mov ecx, esi
    *(bytes<0>*)<sym> = t489;

    // 0x141d518f8: and ecx, eax
    *(bytes<0>*)<sym> = t490;

    // 0x141d518fa: add ecx, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x141d518fc: lea edx, [rax + r13]
    *(bytes<0>*)<sym> = t492;

    // 0x141d51906: and edx, r8d
    *(bytes<0>*)<sym> = t493;

    // 0x141d51909: neg ecx
    *(bytes<0>*)<sym> = t494;

    // 0x141d5190b: add ecx, r13d
    *(bytes<0>*)<sym> = t495;

    // 0x141d5190e: add ecx, 0x11e3723
    *(bytes<0>*)<sym> = t496;

    // 0x141d51914: and ecx, r8d
    *(bytes<0>*)<sym> = t497;

    // 0x141d51925: and r11d, 0x7e2a0f4
    *(bytes<0>*)<sym> = t498;

    // 0x141d5192f: cmp edx, eax
    *(bytes<0>*)<sym> = t499;

    // 0x141d51937: cmp ecx, edx
    *(bytes<0>*)<sym> = t500;

    // 0x141d5193c: add r15d, r12d
    *(bytes<0>*)<sym> = t501;

    // 0x141d51944: lea edx, [r15 + rax]
    *(bytes<0>*)<sym> = t502;

    // 0x141d5194b: and r13d, r8d
    *(bytes<0>*)<sym> = t503;

    // 0x141d5194e: sub edx, r11d
    *(bytes<0>*)<sym> = t504;

    // 0x141d51951: sub edx, ebx
    *(bytes<0>*)<sym> = t505;

    // 0x141d51953: and r8d, edx
    *(bytes<0>*)<sym> = t506;

    // 0x141d51968: and esi, 0x53
    *(bytes<0>*)<sym> = t507;

    // 0x141d5196d: cmp r13d, eax
    *(bytes<0>*)<sym> = t508;

    // 0x141d51975: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = t509;

    // 0x141d5197f: and eax, r12d
    *(bytes<0>*)<sym> = t510;

    // 0x141d51982: or eax, edx
    *(bytes<0>*)<sym> = t511;

    // 0x141d51984: or r11d, ebx
    *(bytes<0>*)<sym> = t512;

    // 0x141d51987: neg r11d
    *(bytes<0>*)<sym> = t513;

    // 0x141d5198c: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = t514;

    // 0x141d51996: and edx, ebx
    *(bytes<0>*)<sym> = t515;

    // 0x141d5199a: cmp r8d, r13d
    *(bytes<0>*)<sym> = t516;

    // 0x141d519a0: or ebx, edx
    *(bytes<0>*)<sym> = t517;

    // 0x141d519a2: add ebx, esi
    *(bytes<0>*)<sym> = t518;

    // 0x141d519a4: add eax, r10d
    *(bytes<0>*)<sym> = t519;

    // 0x141d519a7: sub eax, ebx
    *(bytes<0>*)<sym> = t520;

    // 0x141d519bd: add eax, 0x229
    *(bytes<0>*)<sym> = t521;

    // 0x141d519f7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t522;
    *(uint8_t*)0x7fff001fee0e = t523;
    *(uint8_t*)0x7fff001fee0d = t524;
    *(uint8_t*)0x7fff001fee0c = t525;
    *(uint8_t*)0x7fff001fee0b = t526;
    *(uint8_t*)0x7fff001fee0a = t527;
    *(uint8_t*)0x7fff001fee09 = t528;
    *(uint64_t*)0x7fff001fee08 = v6966;

    // 0x141d51a37: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7040;

    // 0x141d51a8e: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d51a95: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x25d31a;

    // 0x141d51af4: cmp qword ptr [rbp - 0x50], r10
    *(bytes<0>*)<sym> = v7040;

    // 0x141d51afc: cmp rdx, r10
    *(bytes<0>*)<sym> = v7080;

    // 0x141d51b1c: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d51b2b: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d51b41: cmp esi, edi
    *(bytes<0>*)<sym> = 0xb97c4;

    // 0x141d51bb1: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t529;
    *(uint8_t*)0x7fff001feda6 = t530;
    *(uint8_t*)0x7fff001feda5 = t531;
    *(uint8_t*)0x7fff001feda4 = t532;
    *(uint8_t*)0x7fff001feda3 = t533;
    *(uint8_t*)0x7fff001feda2 = t534;
    *(uint8_t*)0x7fff001feda1 = t535;
    *(uint64_t*)0x7fff001feda0 = v7634;

    // 0x141d51c38: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t536;
    *(uint8_t*)0x7fff001fed9e = t537;
    *(uint8_t*)0x7fff001fed9d = t538;
    *(uint8_t*)0x7fff001fed9c = t539;
    *(uint8_t*)0x7fff001fed9b = t540;
    *(uint8_t*)0x7fff001fed9a = t541;
    *(uint8_t*)0x7fff001fed99 = t542;
    *(uint64_t*)0x7fff001fed98 = v7781;

    // 0x141d51c7e: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7877;

    // 0x141d51ca6: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t543;
    *(uint8_t*)0x7fff001fedf6 = t544;
    *(uint8_t*)0x7fff001fedf5 = t545;
    *(uint8_t*)0x7fff001fedf4 = t546;
    *(uint8_t*)0x7fff001fedf3 = t547;
    *(uint8_t*)0x7fff001fedf2 = t548;
    *(uint8_t*)0x7fff001fedf1 = t549;
    *(uint64_t*)0x7fff001fedf0 = v7937;

    // 0x141d51cdb: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8005;

    // 0x141d51cfc: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t550;
    *(uint8_t*)0x7fff001fed96 = t551;
    *(uint8_t*)0x7fff001fed95 = t552;
    *(uint8_t*)0x7fff001fed94 = t553;
    *(uint8_t*)0x7fff001fed93 = t554;
    *(uint8_t*)0x7fff001fed92 = t555;
    *(uint8_t*)0x7fff001fed91 = t556;
    *(uint64_t*)0x7fff001fed90 = v8056;

    // 0x141d51d07: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8075;

    // 0x141d51d0f: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8090;

    // 0x141d51d1a: mov eax, r13d
    *(bytes<0>*)<sym> = t557;

    // 0x141d51d1d: and eax, 0x4e2f9
    *(bytes<0>*)<sym> = t558;

    // 0x141d51d22: add eax, eax
    *(bytes<0>*)<sym> = t559;

    // 0x141d51d29: lea edx, [rcx + r13]
    *(bytes<0>*)<sym> = t560;

    // 0x141d51d33: and edx, r12d
    *(bytes<0>*)<sym> = t561;

    // 0x141d51d36: neg eax
    *(bytes<0>*)<sym> = t562;

    // 0x141d51d38: lea ebx, [rax + r13]
    *(bytes<0>*)<sym> = t563;

    // 0x141d51d3c: add ebx, 0x14e2f9
    *(bytes<0>*)<sym> = t564;

    // 0x141d51d42: and ebx, r12d
    *(bytes<0>*)<sym> = t565;

    // 0x141d51d4c: and r8d, 0x3908f
    *(bytes<0>*)<sym> = t566;

    // 0x141d51d56: cmp edx, ecx
    *(bytes<0>*)<sym> = t567;

    // 0x141d51d5e: cmp ebx, edx
    *(bytes<0>*)<sym> = t568;

    // 0x141d51d63: mov esi, eax
    *(bytes<0>*)<sym> = t569;

    // 0x141d51d7d: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = t570;
    *(uint8_t*)0x7fff001ff00e = t571;
    *(uint8_t*)0x7fff001ff00d = t572;
    *(uint8_t*)0x7fff001ff00c = t573;
    *(uint8_t*)0x7fff001ff00b = t574;
    *(uint8_t*)0x7fff001ff00a = t575;
    *(uint8_t*)0x7fff001ff009 = t576;
    *(uint64_t*)0x7fff001ff008 = v8232;

    // 0x141d51d88: add ecx, r11d
    *(bytes<0>*)<sym> = t577;

    // 0x141d51d8b: mov dword ptr [rbp - 0x60], r11d
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = t578;

    // 0x141d51d94: add eax, ecx
    *(bytes<0>*)<sym> = t579;

    // 0x141d51d99: sub eax, r8d
    *(bytes<0>*)<sym> = t580;

    // 0x141d51d9c: sub eax, esi
    *(bytes<0>*)<sym> = t581;

    // 0x141d51daa: and r9d, r12d
    *(bytes<0>*)<sym> = t582;

    // 0x141d51dad: and edx, r12d
    *(bytes<0>*)<sym> = t583;

    // 0x141d51dbe: and r14d, 0xaceb7
    *(bytes<0>*)<sym> = t584;

    // 0x141d51dc7: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t585;

    // 0x141d51dd1: mov ecx, edi
    *(bytes<0>*)<sym> = t586;

    // 0x141d51dd3: and ecx, r11d
    *(bytes<0>*)<sym> = t587;

    // 0x141d51dde: cmp r9d, r11d
    *(bytes<0>*)<sym> = t588;

    // 0x141d51de5: or ecx, esi
    *(bytes<0>*)<sym> = t589;

    // 0x141d51dea: cmp edx, r9d
    *(bytes<0>*)<sym> = t590;

    // 0x141d51df3: add r8d, r15d
    *(bytes<0>*)<sym> = t591;

    // 0x141d51df6: mov dword ptr [rbp - 0x58], r15d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = v8225;

    // 0x141d51dfd: add ecx, eax
    *(bytes<0>*)<sym> = t592;

    // 0x141d51e0c: mov r9d, edx
    *(bytes<0>*)<sym> = t593;

    // 0x141d51e0f: and r9d, r15d
    *(bytes<0>*)<sym> = t594;

    // 0x141d51e12: or r9d, r11d
    *(bytes<0>*)<sym> = t595;

    // 0x141d51e1b: lea eax, [rcx + r15]
    *(bytes<0>*)<sym> = t596;

    // 0x141d51e21: and ebx, r12d
    *(bytes<0>*)<sym> = t597;

    // 0x141d51e24: sub eax, r14d
    *(bytes<0>*)<sym> = t598;

    // 0x141d51e27: sub eax, r9d
    *(bytes<0>*)<sym> = t599;

    // 0x141d51e2a: and r12d, eax
    *(bytes<0>*)<sym> = t600;

    // 0x141d51e3f: xor r13d, eax
    *(bytes<0>*)<sym> = t601;

    // 0x141d51e46: cmp ebx, r15d
    *(bytes<0>*)<sym> = t602;

    // 0x141d51e54: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t603;

    // 0x141d51e6c: add r9d, r14d
    *(bytes<0>*)<sym> = t604;

    // 0x141d51e6f: neg r9d
    *(bytes<0>*)<sym> = t605;

    // 0x141d51e72: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t606;

    // 0x141d51e7f: cmp r12d, ebx
    *(bytes<0>*)<sym> = t607;

    // 0x141d51e90: mov qword ptr [r15], rbx
    *(uint8_t*)0x7fff001fee47 = 0xbe;
    *(uint8_t*)0x7fff001fee46 = 0x4;
    *(uint8_t*)0x7fff001fee45 = 0x8f;
    *(uint8_t*)0x7fff001fee44 = 0x86;
    *(uint8_t*)0x7fff001fee43 = 0x3e;
    *(uint8_t*)0x7fff001fee42 = 0x77;
    *(uint8_t*)0x7fff001fee41 = 0x54;
    *(uint64_t*)0x7fff001fee40 = v8683;

    // 0x141d51e97: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t608;
    *(uint8_t*)0x7fff001fee4e = t609;
    *(uint8_t*)0x7fff001fee4d = t610;
    *(uint8_t*)0x7fff001fee4c = t611;
    *(uint8_t*)0x7fff001fee4b = t612;
    *(uint8_t*)0x7fff001fee4a = t613;
    *(uint8_t*)0x7fff001fee49 = t614;
    *(uint64_t*)0x7fff001fee48 = v8698;

    // 0x141d51ea2: mov qword ptr [r15 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t615;
    *(uint8_t*)0x7fff001fee76 = t616;
    *(uint8_t*)0x7fff001fee75 = t617;
    *(uint8_t*)0x7fff001fee74 = t618;
    *(uint8_t*)0x7fff001fee73 = t619;
    *(uint8_t*)0x7fff001fee72 = t620;
    *(uint8_t*)0x7fff001fee71 = t621;
    *(uint64_t*)0x7fff001fee70 = v8711;

    // 0x141d51ead: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t622;
    *(uint8_t*)0x7fff001fef2e = t623;
    *(uint8_t*)0x7fff001fef2d = t624;
    *(uint8_t*)0x7fff001fef2c = t625;
    *(uint8_t*)0x7fff001fef2b = t626;
    *(uint8_t*)0x7fff001fef2a = t627;
    *(uint8_t*)0x7fff001fef29 = t628;
    *(uint64_t*)0x7fff001fef28 = v8724;

    // 0x141d51eb8: mov qword ptr [r15 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v8737;

    // 0x141d51ec3: mov qword ptr [r15 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t629;
    *(uint8_t*)0x7fff001fef66 = t630;
    *(uint8_t*)0x7fff001fef65 = t631;
    *(uint8_t*)0x7fff001fef64 = t632;
    *(uint8_t*)0x7fff001fef63 = t633;
    *(uint8_t*)0x7fff001fef62 = t634;
    *(uint8_t*)0x7fff001fef61 = t635;
    *(uint64_t*)0x7fff001fef60 = v8750;

    // 0x141d51ed1: movzx eax, dl
    *(bytes<0>*)<sym> = t636;
    *(bytes<0>*)<sym> = t637;

    // 0x141d51f35: mov qword ptr [r15 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t638;
    *(uint8_t*)0x7fff001fefb6 = t639;
    *(uint8_t*)0x7fff001fefb5 = t640;
    *(uint8_t*)0x7fff001fefb4 = t641;
    *(uint8_t*)0x7fff001fefb3 = t642;
    *(uint8_t*)0x7fff001fefb2 = t643;
    *(uint8_t*)0x7fff001fefb1 = t644;
    *(uint64_t*)0x7fff001fefb0 = v8929;

    // 0x141d51fbc: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xd9;
    *(uint8_t*)0x7fff001fefde = 0xa1;
    *(uint8_t*)0x7fff001fefdd = 0xd;
    *(uint8_t*)0x7fff001fefdc = 0xa2;
    *(uint8_t*)0x7fff001fefdb = 0xfe;
    *(uint8_t*)0x7fff001fefda = 0xdd;
    *(uint8_t*)0x7fff001fefd9 = 0x92;
    *(uint64_t*)0x7fff001fefd8 = v9070;

    // 0x141d51fd7: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x26;
    *(uint8_t*)0x7fff001fefe6 = 0xd8;
    *(uint8_t*)0x7fff001fefe5 = 0x72;
    *(uint8_t*)0x7fff001fefe4 = 0x40;
    *(uint8_t*)0x7fff001fefe3 = 0xb9;
    *(uint8_t*)0x7fff001fefe2 = 0x61;
    *(uint8_t*)0x7fff001fefe1 = 0x67;
    *(uint64_t*)0x7fff001fefe0 = v9099;

    // 0x14046f873: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x14046f878;

    // 0x14046f880: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x14046f884;

    // 0x14002365e: push rsi
    *(uint8_t*)0x7fff001feff7 = t645;
    *(uint8_t*)0x7fff001feff6 = t646;
    *(uint8_t*)0x7fff001feff5 = t647;
    *(uint8_t*)0x7fff001feff4 = t648;
    *(uint8_t*)0x7fff001feff3 = t649;
    *(uint8_t*)0x7fff001feff2 = t650;
    *(uint8_t*)0x7fff001feff1 = t651;
    *(uint64_t*)0x7fff001feff0 = v9380;

    // 0x14002365f: push rbx
    *(uint8_t*)0x7fff001fefef = t652;
    *(uint8_t*)0x7fff001fefee = t653;
    *(uint8_t*)0x7fff001fefed = t654;
    *(uint8_t*)0x7fff001fefec = t655;
    *(uint8_t*)0x7fff001fefeb = t656;
    *(uint8_t*)0x7fff001fefea = t657;
    *(uint8_t*)0x7fff001fefe9 = t658;
    *(uint64_t*)0x7fff001fefe8 = v9410;

    // 0x1400236d5: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x36;
    *(uint64_t*)0x7fff001fefb8 = 0x1400236d7;

    // 0x40108bb607265834: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t659;
    *(uint8_t*)0xb11d9b0e0fc23204 = t659;

    // 0x40108bb607265836: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t660;
    *(uint8_t*)0xb11d9b0e0fc23204 = t660;

    // 0x40108bb607265838: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t661;
    *(uint8_t*)0xb11d9b0e0fc23204 = t661;

    // 0x40108bb60726583a: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t662;
    *(uint8_t*)0xb11d9b0e0fc23204 = t662;

    // 0x40108bb60726583c: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t663;
    *(uint8_t*)0xb11d9b0e0fc23204 = t663;

    // 0x40108bb60726583e: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t664;
    *(uint8_t*)0xb11d9b0e0fc23204 = t664;

    // 0x40108bb607265840: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t665;
    *(uint8_t*)0xb11d9b0e0fc23204 = t665;

    // 0x40108bb607265842: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t666;
    *(uint8_t*)0xb11d9b0e0fc23204 = t666;

    // 0x40108bb607265844: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t667;
    *(uint8_t*)0xb11d9b0e0fc23204 = t667;

    // 0x40108bb607265846: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t668;
    *(uint8_t*)0xb11d9b0e0fc23204 = t668;

    // 0x40108bb607265848: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t669;
    *(uint8_t*)0xb11d9b0e0fc23204 = t669;

    // 0x40108bb60726584a: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t670;
    *(uint8_t*)0xb11d9b0e0fc23204 = t670;

    // 0x40108bb60726584c: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t671;
    *(uint8_t*)0xb11d9b0e0fc23204 = t671;

    // 0x40108bb60726584e: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t672;
    *(uint8_t*)0xb11d9b0e0fc23204 = t672;

    // 0x40108bb607265850: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t673;
    *(uint8_t*)0xb11d9b0e0fc23204 = t673;

    // 0x40108bb607265852: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t674;
    *(uint8_t*)0xb11d9b0e0fc23204 = t674;

    // 0x40108bb607265854: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t675;
    *(uint8_t*)0xb11d9b0e0fc23204 = t675;

    // 0x40108bb607265856: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t676;
    *(uint8_t*)0xb11d9b0e0fc23204 = t676;

    // 0x40108bb607265858: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t677;
    *(uint8_t*)0xb11d9b0e0fc23204 = t677;

    // 0x40108bb60726585a: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t678;
    *(uint8_t*)0xb11d9b0e0fc23204 = t678;

    // 0x40108bb60726585c: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t679;
    *(uint8_t*)0xb11d9b0e0fc23204 = t679;

    // 0x40108bb60726585e: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t680;
    *(uint8_t*)0xb11d9b0e0fc23204 = t680;

    // 0x40108bb607265860: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t681;
    *(uint8_t*)0xb11d9b0e0fc23204 = t681;

    // 0x40108bb607265862: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t682;
    *(uint8_t*)0xb11d9b0e0fc23204 = t682;

    // 0x40108bb607265864: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t683;
    *(uint8_t*)0xb11d9b0e0fc23204 = t683;

    // 0x40108bb607265866: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t684;
    *(uint8_t*)0xb11d9b0e0fc23204 = t684;

    // 0x40108bb607265868: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t685;
    *(uint8_t*)0xb11d9b0e0fc23204 = t685;

    // 0x40108bb60726586a: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t686;
    *(uint8_t*)0xb11d9b0e0fc23204 = t686;

    // 0x40108bb60726586c: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t687;
    *(uint8_t*)0xb11d9b0e0fc23204 = t687;

    // 0x40108bb60726586e: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t688;
    *(uint8_t*)0xb11d9b0e0fc23204 = t688;

    // 0x40108bb607265870: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t689;
    *(uint8_t*)0xb11d9b0e0fc23204 = t689;

    // 0x40108bb607265872: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t690;
    *(uint8_t*)0xb11d9b0e0fc23204 = t690;

    // 0x40108bb607265874: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t691;
    *(uint8_t*)0xb11d9b0e0fc23204 = t691;

    // 0x40108bb607265876: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t692;
    *(uint8_t*)0xb11d9b0e0fc23204 = t692;

    // 0x40108bb607265878: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t693;
    *(uint8_t*)0xb11d9b0e0fc23204 = t693;

    // 0x40108bb60726587a: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t694;
    *(uint8_t*)0xb11d9b0e0fc23204 = t694;

    // 0x40108bb60726587c: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t695;
    *(uint8_t*)0xb11d9b0e0fc23204 = t695;

    // 0x40108bb60726587e: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t696;
    *(uint8_t*)0xb11d9b0e0fc23204 = t696;

    // 0x40108bb607265880: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t697;
    *(uint8_t*)0xb11d9b0e0fc23204 = t697;

    // 0x40108bb607265882: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t698;
    *(uint8_t*)0xb11d9b0e0fc23204 = t698;

    // 0x40108bb607265884: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t699;
    *(uint8_t*)0xb11d9b0e0fc23204 = t699;

    // 0x40108bb607265886: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t700;
    *(uint8_t*)0xb11d9b0e0fc23204 = t700;

    // 0x40108bb607265888: add byte ptr [rax], al
    *(uint8_t*)0xb11d9b0e0fc23204 = t701;
    *(uint8_t*)0xb11d9b0e0fc23204 = t701;
```
