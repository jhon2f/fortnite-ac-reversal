# Devirtualized pseudocode — chain driver_140393c66

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140393c66` |
| seed | `0xb2f53ac9dcb40518` |
| insns_emulated | `3751` |
| expected_insns | `1260` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x450f4939c4ace4b2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1212 |
| raw mem_writes | 6121 |
| stmts after lifting | 2625 |
| constant-only writes before fold | 1466 |
| constant-only writes after fold  | 1466 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 799 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x450f4939c4acd1fa
   rcx = 0x91027001d5d8fff6
   rdx = 0x498f3cebe292b960
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x450f4939c4ace4b4
```

## CSE common sub-expressions

```
    t1 = (v2915 - v3062)
    t2 = concat(v3144, v3145, v3146, v3147, v3673, v3674, v3675, v3676)
    t3 = (v3766 - v3781)
    t4 = (v3791 + v3783)
    t5 = (v5335 ^ v5331)
    t6 = (v5337 * v5331)
    t7 = (v5348 >> 0x3c)
    t8 = (v5374 >> 0x36)
    t9 = zext<?>(v5385)
   t10 = (v5378 >> (zext<64>(extract<7:0>(v5350)) & 0x3f))
   t11 = (v5388 ^ v5344)
   t12 = (v5405 * v5331)
   t13 = (v5418 ^ v5416)
   t14 = (v5420 * v5416)
   t15 = (v5431 >> 0x3c)
   t16 = (v5440 >> 0x36)
   t17 = zext<?>(v5451)
   t18 = (v5444 >> (zext<64>(extract<7:0>(v5433)) & 0x3f))
   t19 = (v5454 ^ v5427)
   t20 = (v5461 * v5416)
   t21 = (v5412 ^ v5468)
   t22 = (v5479 ^ v5472)
   t23 = (v5490 ^ v5488)
   t24 = (v5492 * v5488)
   t25 = (v5503 >> 0x3c)
   t26 = (v5512 >> 0x36)
   t27 = zext<?>(v5523)
   t28 = (v5516 >> (zext<64>(extract<7:0>(v5505)) & 0x3f))
   t29 = (v5526 ^ v5499)
   t30 = (v5533 * v5488)
   t31 = (v5540 ^ v5468)
   t32 = (v5551 ^ v5544)
   t33 = (v5553 | v5481)
   t34 = concat(extract<63:8>(v5544), ((v5617 == 1) ? 0x1 : 0x0))
   t35 = concat(extract<63:8>(v5544), 0x0)
   t36 = (v5630 ^ v5628)
   t37 = (v5632 * v5628)
   t38 = (v5643 >> 0x3c)
   t39 = (v5652 >> 0x36)
   t40 = zext<?>(v5663)
   t41 = (v5656 >> (zext<64>(extract<7:0>(v5645)) & 0x3f))
   t42 = (v5666 ^ v5639)
   t43 = (v5673 * v5628)
   t44 = (v5680 ^ v5468)
   t45 = concat(0x0, ((v5699 == 1) ? 0x1 : 0x0))
   t46 = (v5729 ^ v5727)
   t47 = (v5731 * v5727)
   t48 = (v5742 >> 0x3c)
   t49 = (v5751 >> 0x36)
   t50 = zext<?>(v5762)
   t51 = (v5755 >> (zext<64>(extract<7:0>(v5744)) & 0x3f))
   t52 = (v5765 ^ v5738)
   t53 = (v5772 * v5727)
   t54 = (v5779 ^ v5468)
   t55 = (v5835 + v5827)
   t56 = zext<?>(v5896)
   t57 = zext<?>(v5899)
   t58 = zext<?>(v5907)
   t59 = zext<?>(v5916)
   t60 = zext<?>(v5921)
   t61 = zext<?>(v5929)
   t62 = zext<?>(v5938)
   t63 = zext<?>(v5941)
   t64 = zext<?>(v5950)
   t65 = (v5958 >> 0x16)
   t66 = (v5967 >> 0x15)
   t67 = zext<?>(v5987)
   t68 = concat(0x0, ((v6004 == 1) ? 0x1 : 0x0))
   t69 = concat(0x0, (((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v6029)
   t71 = zext<?>(v6040)
   t72 = zext<?>(v6045)
   t73 = zext<?>(v6054)
   t74 = (v6055 << 0x16)
   t75 = (v5951 | v6065)
   t76 = zext<?>(v6081)
   t77 = zext<?>(v6089)
   t78 = (v6097 >> 0x2c)
   t79 = (v6106 >> 0x2b)
   t80 = zext<?>(v6115)
   t81 = concat(0x0, ((v6132 == 1) ? 0x1 : 0x0))
   t82 = concat(0x0, ((v6152 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v6156)
   t84 = zext<?>(v6164)
   t85 = zext<?>(v6172)
   t86 = zext<?>(v6180)
   t87 = concat(0x0, ((v6201 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v6205)
   t89 = concat(0x0, (((~(v6222) & ~(v6226)) == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v6230)
   t91 = zext<?>(v6238)
   t92 = zext<?>(v6246)
   t93 = zext<?>(v6255)
   t94 = zext<?>(v6264)
   t95 = (v6265 << 0x2c)
   t96 = (v6072 & v6280)
   t97 = (v6282 | v6273)
   t98 = (v6315 - v6289)
   t99 = (v6339 - v6331)
  t100 = (v6307 + v6341)
  t101 = (v6394 - v6331)
  t102 = zext<?>(v6499)
  t103 = zext<?>(v6502)
  t104 = zext<?>(v6510)
  t105 = zext<?>(v6519)
  t106 = zext<?>(v6524)
  t107 = zext<?>(v6532)
  t108 = zext<?>(v6541)
  t109 = zext<?>(v6550)
  t110 = zext<?>(v6559)
  t111 = (v6567 >> 0x1b)
  t112 = (v6576 >> 0x1a)
  t113 = zext<?>(v6585)
  t114 = concat(0x0, ((v6602 == 1) ? 0x1 : 0x0))
  t115 = concat(0x0, (((~(v6619) & ~(v6623)) == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v6627)
  t117 = zext<?>(v6638)
  t118 = zext<?>(v6643)
  t119 = zext<?>(v6651)
  t120 = zext<?>(v6660)
  t121 = zext<?>(v6669)
  t122 = (v6661 << 0x1b)
  t123 = (v6560 | v6677)
  t124 = (v6691 >> 0x36)
  t125 = (v6497 >> 0x35)
  t126 = zext<?>(v6707)
  t127 = concat(0x0, ((v6724 == 1) ? 0x1 : 0x0))
  t128 = concat(0x0, ((v6744 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v6748)
  t130 = zext<?>(v6756)
  t131 = zext<?>(v6764)
  t132 = zext<?>(v6772)
  t133 = concat(0x0, ((v6793 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v6797)
  t135 = concat(0x0, (((~(v6814) & ~(v6818)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v6822)
  t137 = zext<?>(v6830)
  t138 = zext<?>(v6839)
  t139 = zext<?>(v6848)
  t140 = (v6684 & v6857)
  t141 = (v6859 - v6331)
  t142 = zext<?>(v6874)
  t143 = (v6875 << 0x36)
  t144 = (v6866 + v6883)
  t145 = (v7588 - v7539)
  t146 = (v7604 - v7539)
  t147 = (v7751 - v7703)
  t148 = (v7896 - v7685)
  t149 = (v7898 - v7676)
  t150 = (v7914 + v7906)
  t151 = (v7980 - v7973)
  t152 = zext<?>(v8110)
  t153 = zext<?>(v8113)
  t154 = zext<?>(v8121)
  t155 = zext<?>(v8132)
  t156 = zext<?>(v8137)
  t157 = zext<?>(v8145)
  t158 = zext<?>(v8154)
  t159 = zext<?>(v8157)
  t160 = zext<?>(v8166)
  t161 = (v8174 >> 0x14)
  t162 = zext<?>(v8183)
  t163 = concat(0x0, ((v8200 == 1) ? 0x1 : 0x0))
  t164 = concat(0x0, (((~(v8217) & ~(v8221)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v8225)
  t166 = zext<?>(v8247)
  t167 = zext<?>(v8265)
  t168 = zext<?>(v8276)
  t169 = zext<?>(v8285)
  t170 = (v8286 << 0x15)
  t171 = (v8167 | v8298)
  t172 = zext<?>(v8312)
  t173 = zext<?>(v8320)
  t174 = (v8328 >> 0x2a)
  t175 = (v8337 >> 0x29)
  t176 = zext<?>(v8346)
  t177 = concat(0x0, ((v8366 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v8370)
  t179 = zext<?>(v8373)
  t180 = concat(0x0, ((v8392 == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v8400)
  t182 = concat(0x0, (((~(v8417) & ~(v8421)) == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v8432)
  t184 = concat(0x0, ((v8439 == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v8450)
  t186 = (v8459 & v8305)
  t187 = zext<?>(v8468)
  t188 = zext<?>(v8471)
  t189 = zext<?>(v8479)
  t190 = zext<?>(v8489)
  t191 = zext<?>(v8494)
  t192 = zext<?>(v8502)
  t193 = zext<?>(v8511)
  t194 = zext<?>(v8520)
  t195 = (v8512 << 0x2a)
  t196 = (v8461 | v8528)
  t197 = (v8542 >> 0x3e)
  t198 = (v8108 >> 0x3f)
  t199 = zext<?>(v8558)
  t200 = concat(extract<63:8>(v8559), (extract<7:0>(v8558) ^ v3964))
  t201 = concat(0x1567, ((v8575 == 1) ? 0x1 : 0x0))
  t202 = concat(0x0, (((v8366 == 1) ? 0x1 : 0x0) & v8260))
  t203 = concat(0x0, (((v8392 == 1) ? 0x1 : 0x0) | (((v8366 == 1) ? 0x1 : 0x0) & v8260)))
  t204 = concat(extract<63:8>(v8544), ((v8602 == 1) ? 0x1 : 0x0))
  t205 = concat(extract<63:8>(v8544), (((v8602 == 1) ? 0x1 : 0x0) & (((v8392 == 1) ? 0x1 : 0x0) | (((v8366 == 1) ? 0x1 : 0x0) & v8260))))
  t206 = concat(extract<63:8>(v8544), ((((v8602 == 1) ? 0x1 : 0x0) & (((v8392 == 1) ? 0x1 : 0x0) | (((v8366 == 1) ? 0x1 : 0x0) & v8260))) | ((v8575 == 1) ? 0x1 : 0x0)))
  t207 = concat(extract<63:8>(v8544), (((((v8602 == 1) ? 0x1 : 0x0) & (((v8392 == 1) ? 0x1 : 0x0) | (((v8366 == 1) ? 0x1 : 0x0) & v8260))) | ((v8575 == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8558) ^ v3964)))
  t208 = concat(0x0, (((v8439 == 1) ? 0x1 : 0x0) & v8445))
  t209 = concat(0x0, ((((~(v8417) & ~(v8421)) == 1) ? 0x1 : 0x0) | (((v8439 == 1) ? 0x1 : 0x0) & v8445)))
  t210 = zext<?>(v8641)
  t211 = zext<?>(v8650)
  t212 = concat(extract<63:8>(v8451), ((v8664 == 1) ? 0x1 : 0x0))
  t213 = concat(extract<63:8>(v8451), (((v8664 == 1) ? 0x1 : 0x0) & ((((~(v8417) & ~(v8421)) == 1) ? 0x1 : 0x0) | (((v8439 == 1) ? 0x1 : 0x0) & v8445))))
  t214 = concat(0x7fff001ff0, (((~(v8677) & ~(v8681)) == 1) ? 0x1 : 0x0))
  t215 = concat(0x7fff001ff0, ((((~(v8677) & ~(v8681)) == 1) ? 0x1 : 0x0) | (((v8664 == 1) ? 0x1 : 0x0) & ((((~(v8417) & ~(v8421)) == 1) ? 0x1 : 0x0) | (((v8439 == 1) ? 0x1 : 0x0) & v8445)))))
  t216 = concat(0x7fff001ff0, (((((~(v8677) & ~(v8681)) == 1) ? 0x1 : 0x0) | (((v8664 == 1) ? 0x1 : 0x0) & ((((~(v8417) & ~(v8421)) == 1) ? 0x1 : 0x0) | (((v8439 == 1) ? 0x1 : 0x0) & v8445)))) ^ (((((v8602 == 1) ? 0x1 : 0x0) & (((v8392 == 1) ? 0x1 : 0x0) | (((v8366 == 1) ? 0x1 : 0x0) & v8260))) | ((v8575 == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8558) ^ v3964))))
  t217 = zext<?>(v8780)
  t218 = (v8781 << 0x3f)
  t219 = ((extract<0:0>((v8535 >> 0x3f)) == 0) ? v8535 : (v8535 & (v8535 - 0x8000000000000000)))
  t220 = (v8791 - v8793)
  t221 = (v8803 + v8783)
  t222 = (v8833 - v8793)
  t223 = (v8998 - v8976)
  t224 = (v9022 + v9014)
  t225 = (v9500 * v9498)
  t226 = (v9506 >> 0x20)
  t227 = (v9515 >> 0x3c)
  t228 = (v9508 >> (zext<64>(extract<7:0>(v9517)) & 0x3f))
  t229 = (v9524 ^ v9502)
  t230 = (v9533 * v9498)
  t231 = (v9540 ^ v9496)
  t232 = (v9578 * v9544)
  t233 = (v9584 ^ v9496)
  t234 = (v9586 ^ v9580)
  t235 = (v9544 * v9531)
  t236 = (v9604 - v9600)
  t237 = extract<63:56>(v2048)
  t238 = extract<55:48>(v2048)
  t239 = extract<47:40>(v2048)
  t240 = extract<39:32>(v2048)
  t241 = extract<31:24>(v2048)
  t242 = extract<23:16>(v2048)
  t243 = extract<15:8>(v2048)
  t244 = extract<63:56>(v2050)
  t245 = extract<55:48>(v2050)
  t246 = extract<47:40>(v2050)
  t247 = extract<39:32>(v2050)
  t248 = extract<31:24>(v2050)
  t249 = extract<23:16>(v2050)
  t250 = extract<15:8>(v2050)
  t251 = extract<63:56>(v2054)
  t252 = extract<55:48>(v2054)
  t253 = extract<47:40>(v2054)
  t254 = extract<39:32>(v2054)
  t255 = extract<31:24>(v2054)
  t256 = extract<23:16>(v2054)
  t257 = extract<15:8>(v2054)
  t258 = extract<63:56>(v2058)
  t259 = extract<55:48>(v2058)
  t260 = extract<47:40>(v2058)
  t261 = extract<39:32>(v2058)
  t262 = extract<31:24>(v2058)
  t263 = extract<23:16>(v2058)
  t264 = extract<15:8>(v2058)
  t265 = extract<63:56>(v2056)
  t266 = extract<55:48>(v2056)
  t267 = extract<47:40>(v2056)
  t268 = extract<39:32>(v2056)
  t269 = extract<31:24>(v2056)
  t270 = extract<23:16>(v2056)
  t271 = extract<15:8>(v2056)
  t272 = extract<63:56>(v2051)
  t273 = extract<55:48>(v2051)
  t274 = extract<47:40>(v2051)
  t275 = extract<39:32>(v2051)
  t276 = extract<31:24>(v2051)
  t277 = extract<23:16>(v2051)
  t278 = extract<15:8>(v2051)
  t279 = extract<63:56>(v2053)
  t280 = extract<55:48>(v2053)
  t281 = extract<47:40>(v2053)
  t282 = extract<39:32>(v2053)
  t283 = extract<31:24>(v2053)
  t284 = extract<23:16>(v2053)
  t285 = extract<15:8>(v2053)
  t286 = extract<63:56>(v2055)
  t287 = extract<55:48>(v2055)
  t288 = extract<47:40>(v2055)
  t289 = extract<39:32>(v2055)
  t290 = extract<31:24>(v2055)
  t291 = extract<23:16>(v2055)
  t292 = extract<15:8>(v2055)
  t293 = extract<63:56>(v2057)
  t294 = extract<55:48>(v2057)
  t295 = extract<47:40>(v2057)
  t296 = extract<39:32>(v2057)
  t297 = extract<31:24>(v2057)
  t298 = extract<23:16>(v2057)
  t299 = extract<15:8>(v2057)
  t300 = extract<63:56>(v2403)
  t301 = extract<55:48>(v2403)
  t302 = extract<47:40>(v2403)
  t303 = extract<39:32>(v2403)
  t304 = extract<31:24>(v2403)
  t305 = extract<23:16>(v2403)
  t306 = extract<15:8>(v2403)
  t307 = extract<63:56>(v2059)
  t308 = extract<55:48>(v2059)
  t309 = extract<47:40>(v2059)
  t310 = extract<39:32>(v2059)
  t311 = extract<31:24>(v2059)
  t312 = extract<23:16>(v2059)
  t313 = extract<15:8>(v2059)
  t314 = extract<63:56>(v2049)
  t315 = extract<55:48>(v2049)
  t316 = extract<47:40>(v2049)
  t317 = extract<39:32>(v2049)
  t318 = extract<31:24>(v2049)
  t319 = extract<23:16>(v2049)
  t320 = extract<15:8>(v2049)
  t321 = extract<63:56>(v2805)
  t322 = extract<55:48>(v2805)
  t323 = extract<47:40>(v2805)
  t324 = extract<39:32>(v2805)
  t325 = extract<31:24>(v2805)
  t326 = extract<23:16>(v2805)
  t327 = extract<15:8>(v2805)
  t328 = extract<63:56>(v2982)
  t329 = extract<55:48>(v2982)
  t330 = extract<47:40>(v2982)
  t331 = extract<39:32>(v2982)
  t332 = extract<31:24>(v2982)
  t333 = extract<23:16>(v2982)
  t334 = extract<15:8>(v2982)
  t335 = extract<63:56>(v2995)
  t336 = extract<55:48>(v2995)
  t337 = extract<47:40>(v2995)
  t338 = extract<39:32>(v2995)
  t339 = extract<31:24>(v2995)
  t340 = extract<23:16>(v2995)
  t341 = extract<15:8>(v2995)
  t342 = extract<63:56>(v3008)
  t343 = extract<55:48>(v3008)
  t344 = extract<47:40>(v3008)
  t345 = extract<39:32>(v3008)
  t346 = extract<31:24>(v3008)
  t347 = extract<23:16>(v3008)
  t348 = extract<15:8>(v3008)
  t349 = extract<63:56>(v3034)
  t350 = extract<55:48>(v3034)
  t351 = extract<47:40>(v3034)
  t352 = extract<39:32>(v3034)
  t353 = extract<31:24>(v3034)
  t354 = extract<23:16>(v3034)
  t355 = extract<15:8>(v3034)
  t356 = extract<63:56>(v3049)
  t357 = extract<55:48>(v3049)
  t358 = extract<47:40>(v3049)
  t359 = extract<39:32>(v3049)
  t360 = extract<31:24>(v3049)
  t361 = extract<23:16>(v3049)
  t362 = extract<15:8>(v3049)
  t363 = extract<63:56>(v3066)
  t364 = extract<55:48>(v3066)
  t365 = extract<47:40>(v3066)
  t366 = extract<39:32>(v3066)
  t367 = extract<31:24>(v3066)
  t368 = extract<23:16>(v3066)
  t369 = extract<15:8>(v3066)
  t370 = extract<63:56>(v3064)
  t371 = extract<55:48>(v3064)
  t372 = extract<47:40>(v3064)
  t373 = extract<39:32>(v3064)
  t374 = extract<31:24>(v3064)
  t375 = extract<23:16>(v3064)
  t376 = extract<15:8>(v3064)
  t377 = extract<63:56>(v3062)
  t378 = extract<55:48>(v3062)
  t379 = extract<47:40>(v3062)
  t380 = extract<39:32>(v3062)
  t381 = extract<31:24>(v3062)
  t382 = extract<23:16>(v3062)
  t383 = extract<15:8>(v3062)
  t384 = extract<31:0>(v5350)
  t385 = extract<31:0>(v5433)
  t386 = extract<31:0>(v5505)
  t387 = extract<31:0>(v5645)
  t388 = (v5684 - v5691)
  t389 = extract<31:0>(v5744)
  t390 = extract<63:56>(v5783)
  t391 = extract<55:48>(v5783)
  t392 = extract<47:40>(v5783)
  t393 = extract<39:32>(v5783)
  t394 = extract<31:24>(v5783)
  t395 = extract<23:16>(v5783)
  t396 = extract<15:8>(v5783)
  t397 = extract<31:0>(v5333)
  t398 = (v5896 & 0x1ea9f7)
  t399 = (v5899 + v5899)
  t400 = extract<31:0>((v5894 + v5333))
  t401 = (v5916 & 0x3fffff)
  t402 = -(v5907)
  t403 = extract<31:0>((v5930 + v5333))
  t404 = (v5938 + 0x1ea9f7)
  t405 = (v5941 & 0x3fffff)
  t406 = extract<63:56>(v5969)
  t407 = extract<55:48>(v5969)
  t408 = extract<47:40>(v5969)
  t409 = extract<39:32>(v5969)
  t410 = extract<31:24>(v5969)
  t411 = extract<23:16>(v5969)
  t412 = extract<15:8>(v5969)
  t413 = (extract<31:0>(v5969) & 0x1f499e)
  t414 = (v5921 - 0x1ea9f7)
  t415 = (v5950 - v5921)
  t416 = (extract<31:0>(v5960) + extract<31:0>(v6010))
  t417 = extract<31:0>((v6030 + v6038))
  t418 = (v6040 - v5987)
  t419 = (v6045 - extract<31:0>(v6027))
  t420 = (v6040 & 0x3fffff)
  t421 = (v6054 & 0x3fffff)
  t422 = (extract<31:0>(v6108) & 0xd3ec8)
  t423 = (v6081 - 0xfa4cf)
  t424 = (v6029 & 0x3fffff)
  t425 = (extract<31:0>(v6154) & extract<31:0>(v6010))
  t426 = (v6156 | extract<31:0>(v6138))
  t427 = (v5987 | extract<31:0>(v6027))
  t428 = -(v6172)
  t429 = (v6180 & 0x3fffff)
  t430 = (extract<31:0>(v6203) & extract<31:0>(v6027))
  t431 = (v6089 - v6081)
  t432 = (extract<31:0>(v6228) | v6205)
  t433 = (v6230 | v6115)
  t434 = (v6164 + extract<31:0>(v6099))
  t435 = (v6246 - v6238)
  t436 = (v6255 + 0xe9f64)
  t437 = extract<63:56>(v6331)
  t438 = extract<55:48>(v6331)
  t439 = extract<47:40>(v6331)
  t440 = extract<39:32>(v6331)
  t441 = extract<31:24>(v6331)
  t442 = extract<23:16>(v6331)
  t443 = extract<15:8>(v6331)
  t444 = extract<63:56>(v6453)
  t445 = extract<55:48>(v6453)
  t446 = extract<47:40>(v6453)
  t447 = extract<39:32>(v6453)
  t448 = extract<31:24>(v6453)
  t449 = extract<23:16>(v6453)
  t450 = extract<15:8>(v6453)
  t451 = extract<31:0>(v6497)
  t452 = (v6499 & 0x11e3723)
  t453 = (v6502 + v6502)
  t454 = extract<31:0>((v6495 + v5333))
  t455 = (v6519 & 0x7ffffff)
  t456 = -(v6510)
  t457 = (v6532 + extract<31:0>(v5333))
  t458 = (v6541 + 0x11e3723)
  t459 = (v6550 & 0x7ffffff)
  t460 = (extract<31:0>(v6578) & 0x7e2a0f4)
  t461 = (v6524 - 0x11e3723)
  t462 = (v6559 - v6524)
  t463 = (extract<31:0>(v6569) + extract<31:0>(v6608))
  t464 = extract<31:0>((v6628 + v6636))
  t465 = (v6638 & 0x7ffffff)
  t466 = (v6638 - v6585)
  t467 = (v6651 - extract<31:0>(v6625))
  t468 = (0x7ffffff & v6660)
  t469 = (extract<31:0>(v6700) & 0x53)
  t470 = (v6643 - 0x7f1507a)
  t471 = (v6627 & 0x7ffffff)
  t472 = (extract<31:0>(v6746) & extract<31:0>(v6608))
  t473 = (v6748 | extract<31:0>(v6730))
  t474 = (v6585 | extract<31:0>(v6625))
  t475 = -(v6764)
  t476 = (v6772 & 0x7ffffff)
  t477 = (extract<31:0>(v6795) & extract<31:0>(v6625))
  t478 = (v6669 - v6643)
  t479 = (extract<31:0>(v6820) | v6797)
  t480 = (v6822 + v6707)
  t481 = (v6756 + extract<31:0>(v6693))
  t482 = (v6839 - v6830)
  t483 = (v6848 + 0x229)
  t484 = extract<63:56>(v6966)
  t485 = extract<55:48>(v6966)
  t486 = extract<47:40>(v6966)
  t487 = extract<39:32>(v6966)
  t488 = extract<31:24>(v6966)
  t489 = extract<23:16>(v6966)
  t490 = extract<15:8>(v6966)
  t491 = extract<63:56>(v7877)
  t492 = extract<55:48>(v7877)
  t493 = extract<47:40>(v7877)
  t494 = extract<39:32>(v7877)
  t495 = extract<31:24>(v7877)
  t496 = extract<23:16>(v7877)
  t497 = extract<15:8>(v7877)
  t498 = extract<63:56>(v8056)
  t499 = extract<55:48>(v8056)
  t500 = extract<47:40>(v8056)
  t501 = extract<39:32>(v8056)
  t502 = extract<31:24>(v8056)
  t503 = extract<23:16>(v8056)
  t504 = extract<15:8>(v8056)
  t505 = extract<31:0>(v8108)
  t506 = (v8110 & 0x4e2f9)
  t507 = (v8113 + v8113)
  t508 = extract<31:0>((v8130 + v8108))
  t509 = (v8132 & 0x1fffff)
  t510 = -(v8121)
  t511 = extract<31:0>((v8146 + v8108))
  t512 = (v8154 + 0x14e2f9)
  t513 = (v8157 & 0x1fffff)
  t514 = (extract<31:0>(v8176) & 0x3908f)
  t515 = (v8137 - 0x14e2f9)
  t516 = (v8166 - v8137)
  t517 = extract<31:0>(v8223)
  t518 = (extract<31:0>(v8245) + extract<31:0>(v8206))
  t519 = extract<31:0>(v8206)
  t520 = (0x11c847 + v8247)
  t521 = (v8265 - v8183)
  t522 = (v8276 - v8225)
  t523 = (v8265 & 0x1fffff)
  t524 = (v8285 & 0x1fffff)
  t525 = (extract<31:0>(v8339) & 0xaceb7)
  t526 = (v8247 & 0x1fffff)
  t527 = extract<31:0>(v8368)
  t528 = (v8370 & extract<31:0>(v8206))
  t529 = (v8312 - 0x11c847)
  t530 = (v8373 | extract<31:0>(v8398))
  t531 = (v8320 - v8312)
  t532 = (v8183 + v8225)
  t533 = (v8400 + extract<31:0>(v8330))
  t534 = extract<31:0>(v8448)
  t535 = (v8468 & v8225)
  t536 = (v8471 | extract<31:0>(v8423))
  t537 = extract<31:0>((v8451 + v8487))
  t538 = (v8489 & 0x1fffff)
  t539 = (v8489 - v8346)
  t540 = (v8502 - v8479)
  t541 = (0x1fffff & v8511)
  t542 = (extract<31:0>(v8551) ^ extract<31:0>(v8544))
  t543 = (v8494 - 0x15675b)
  t544 = (v8450 & 0x1fffff)
  t545 = (v8479 + v8346)
  t546 = -(v8641)
  t547 = (v8650 & 0x1fffff)
  t548 = (v8520 - v8494)
  t549 = extract<63:56>(v8698)
  t550 = extract<55:48>(v8698)
  t551 = extract<47:40>(v8698)
  t552 = extract<39:32>(v8698)
  t553 = extract<31:24>(v8698)
  t554 = extract<23:16>(v8698)
  t555 = extract<15:8>(v8698)
  t556 = extract<63:56>(v8737)
  t557 = extract<55:48>(v8737)
  t558 = extract<47:40>(v8737)
  t559 = extract<39:32>(v8737)
  t560 = extract<31:24>(v8737)
  t561 = extract<23:16>(v8737)
  t562 = extract<15:8>(v8737)
  t563 = (((((~(v8677) & ~(v8681)) == 1) ? 0x1 : 0x0) | (((v8664 == 1) ? 0x1 : 0x0) & ((((~(v8417) & ~(v8421)) == 1) ? 0x1 : 0x0) | (((v8439 == 1) ? 0x1 : 0x0) & v8445)))) ^ (((((v8602 == 1) ? 0x1 : 0x0) & (((v8392 == 1) ? 0x1 : 0x0) | (((v8366 == 1) ? 0x1 : 0x0) & v8260))) | ((v8575 == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8558) ^ v3964)))
  t564 = zext<?>(v8779)
  t565 = extract<63:56>(v9372)
  t566 = extract<55:48>(v9372)
  t567 = extract<47:40>(v9372)
  t568 = extract<39:32>(v9372)
  t569 = extract<31:24>(v9372)
  t570 = extract<23:16>(v9372)
  t571 = extract<15:8>(v9372)
  t572 = extract<63:56>(v9380)
  t573 = extract<55:48>(v9380)
  t574 = extract<47:40>(v9380)
  t575 = extract<39:32>(v9380)
  t576 = extract<31:24>(v9380)
  t577 = extract<23:16>(v9380)
  t578 = extract<15:8>(v9380)
  t579 = extract<63:56>(v9412)
  t580 = extract<55:48>(v9412)
  t581 = extract<47:40>(v9412)
  t582 = extract<39:32>(v9412)
  t583 = extract<31:24>(v9412)
  t584 = extract<23:16>(v9412)
  t585 = extract<15:8>(v9412)
  t586 = extract<63:56>(v9410)
  t587 = extract<55:48>(v9410)
  t588 = extract<47:40>(v9410)
  t589 = extract<39:32>(v9410)
  t590 = extract<31:24>(v9410)
  t591 = extract<23:16>(v9410)
  t592 = extract<15:8>(v9410)
  t593 = extract<7:0>(v9606)
  t594 = (0x2 * extract<7:0>(v9606))
  t595 = (0x3 * extract<7:0>(v9606))
  t596 = (0x4 * extract<7:0>(v9606))
  t597 = (0x5 * extract<7:0>(v9606))
  t598 = (0x6 * extract<7:0>(v9606))
  t599 = (0x7 * extract<7:0>(v9606))
  t600 = (0x8 * extract<7:0>(v9606))
  t601 = (0x9 * extract<7:0>(v9606))
  t602 = (0xa * extract<7:0>(v9606))
  t603 = (0xb * extract<7:0>(v9606))
  t604 = (0xc * extract<7:0>(v9606))
  t605 = (0xd * extract<7:0>(v9606))
  t606 = (0xe * extract<7:0>(v9606))
  t607 = (0xf * extract<7:0>(v9606))
  t608 = (0x10 * extract<7:0>(v9606))
  t609 = (0x11 * extract<7:0>(v9606))
  t610 = (0x12 * extract<7:0>(v9606))
  t611 = (0x13 * extract<7:0>(v9606))
  t612 = (0x14 * extract<7:0>(v9606))
  t613 = (0x15 * extract<7:0>(v9606))
  t614 = (0x16 * extract<7:0>(v9606))
  t615 = (0x17 * extract<7:0>(v9606))
  t616 = (0x18 * extract<7:0>(v9606))
  t617 = (0x19 * extract<7:0>(v9606))
  t618 = (0x1a * extract<7:0>(v9606))
  t619 = (0x1b * extract<7:0>(v9606))
  t620 = (0x1c * extract<7:0>(v9606))
  t621 = (0x1d * extract<7:0>(v9606))
  t622 = (0x1e * extract<7:0>(v9606))
  t623 = (0x1f * extract<7:0>(v9606))
  t624 = (0x20 * extract<7:0>(v9606))
  t625 = (0x21 * extract<7:0>(v9606))
  t626 = (0x22 * extract<7:0>(v9606))
  t627 = (0x23 * extract<7:0>(v9606))
  t628 = (0x24 * extract<7:0>(v9606))
  t629 = (0x25 * extract<7:0>(v9606))
  t630 = (0x26 * extract<7:0>(v9606))
  t631 = (0x27 * extract<7:0>(v9606))
  t632 = (0x28 * extract<7:0>(v9606))
  t633 = (0x29 * extract<7:0>(v9606))
  t634 = (0x2a * extract<7:0>(v9606))
  t635 = (0x2b * extract<7:0>(v9606))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ed3c4e: mov rax, qword ptr [r12]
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

    // 0x141d51006: add rdi, rdx
    rdi = v3544;

    // 0x141d51034: mov rbx, qword ptr [rbp - 8]
    rbx = v2862;

    // 0x141d5106e: sub rsi, rdx
    rsi = v3688;

    // 0x141d5107e: mov rax, rdi
    rax = v3593;

    // 0x141d51084: add rax, rdx
    rax = v3716;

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

    // 0x141d510da: add r9, rcx
    r9 = v3772;

    // 0x141d510fa: mov r8, rax
    r8 = v3770;

    // 0x141d51104: sub rsi, r10
    rsi = v3851;

    // 0x141d51114: add rcx, rdx
    rcx = v3781;

    // 0x141d51117: add rcx, r10
    rcx = v3881;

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
    r10 = v4547;

    // 0x141d513fc: mov rax, r14
    rax = v4763;

    // 0x141d513ff: sub rax, r10
    rax = v4789;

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

    // 0x141d51470: xor rsi, r9
    rsi = v4824;

    // 0x141d51477: xor r10, r11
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

    // 0x141d514bd: xor r11, r8
    r11 = v4968;

    // 0x141d514d8: mov r10, qword ptr [rbp - 8]
    r10 = v2862;

    // 0x141d514e2: mov r14, rdi
    r14 = v4837;

    // 0x141d514ef: sub r9, r15
    r9 = v5074;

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

    // 0x141d515a6: sub rdi, r15
    rdi = v5313;

    // 0x141d515a9: sub rdi, r9
    rdi = v5315;

    // 0x141d515b6: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3008;

    // 0x141d515bd: mov r11, r13
    r11 = v5333;

    // 0x141d515c0: xor r11, r10
    r11 = t5;

    // 0x141d515c3: imul r11, r10
    r11 = t6;

    // 0x141d515c7: mov rdx, r11
    rdx = v5344;

    // 0x141d515ca: shr rdx, 0x3c
    rdx = t7;

    // 0x141d515d5: mov r8, r11
    r8 = v5344;

    // 0x141d515da: shr r8, cl
    r8 = t8;

    // 0x141d515dd: mov ecx, edx
    rcx = t9;

    // 0x141d515df: shr r8, cl
    r8 = t10;

    // 0x141d515ef: xor r8, r11
    r8 = t11;

    // 0x141d515f2: imul r8, r10
    r8 = t12;

    // 0x141d51600: mov r11, r13
    r11 = v5333;

    // 0x141d51603: xor r11, r10
    r11 = t13;

    // 0x141d51606: imul r11, r10
    r11 = t14;

    // 0x141d5160a: mov rdx, r11
    rdx = v5427;

    // 0x141d5160d: shr rdx, 0x3c
    rdx = t15;

    // 0x141d51611: mov rdi, r11
    rdi = v5427;

    // 0x141d51616: shr rdi, cl
    rdi = t16;

    // 0x141d51619: mov ecx, edx
    rcx = t17;

    // 0x141d5161b: shr rdi, cl
    rdi = t18;

    // 0x141d5161e: xor rdi, r11
    rdi = t19;

    // 0x141d51621: imul rdi, r10
    rdi = t20;

    // 0x141d51625: xor r8, rdi
    r8 = t21;

    // 0x141d51632: xor r10, r8
    r10 = t22;

    // 0x141d5163f: mov r11, r13
    r11 = v5333;

    // 0x141d51642: xor r11, r8
    r11 = t23;

    // 0x141d51645: imul r11, r8
    r11 = t24;

    // 0x141d51649: mov rdx, r11
    rdx = v5499;

    // 0x141d5164c: shr rdx, 0x3c
    rdx = t25;

    // 0x141d51650: mov rbx, r11
    rbx = v5499;

    // 0x141d51655: shr rbx, cl
    rbx = t26;

    // 0x141d51658: mov ecx, edx
    rcx = t27;

    // 0x141d5165a: shr rbx, cl
    rbx = t28;

    // 0x141d5165d: xor rbx, r11
    rbx = t29;

    // 0x141d51660: imul rbx, r8
    rbx = t30;

    // 0x141d51664: xor rbx, rdi
    rbx = t31;

    // 0x141d51671: xor rcx, rbx
    rcx = t32;

    // 0x141d51678: mov r11, qword ptr [rbp - 0x18]
    r11 = v3668;

    // 0x141d51686: add r12, r15
    r12 = v4876;

    // 0x141d51693: sub r8, r12
    r8 = v5585;

    // 0x141d516a1: or rcx, r10
    rcx = t33;

    // 0x141d516a4: sete bl
    rbx = t34;

    // 0x141d516a7: and bl, r11b
    rbx = t35;

    // 0x141d516b4: mov r11, r13
    r11 = v5333;

    // 0x141d516b7: xor r11, r10
    r11 = t36;

    // 0x141d516ba: imul r11, r10
    r11 = t37;

    // 0x141d516be: mov rdx, r11
    rdx = v5639;

    // 0x141d516c1: shr rdx, 0x3c
    rdx = t38;

    // 0x141d516c5: mov r14, r11
    r14 = v5639;

    // 0x141d516ca: shr r14, cl
    r14 = t39;

    // 0x141d516cd: mov ecx, edx
    rcx = t40;

    // 0x141d516cf: shr r14, cl
    r14 = t41;

    // 0x141d516d2: xor r14, r11
    r14 = t42;

    // 0x141d516d5: imul r14, r10
    r14 = t43;

    // 0x141d516d9: xor r14, rdi
    r14 = t44;

    // 0x141d516ee: sete dl
    rdx = t45;

    // 0x141d516f6: mov r14, rdx
    r14 = v5707;

    // 0x141d51707: mov r11, r13
    r11 = v5333;

    // 0x141d5170a: xor r11, r10
    r11 = t46;

    // 0x141d5170d: imul r11, r10
    r11 = t47;

    // 0x141d51711: mov rdx, r11
    rdx = v5738;

    // 0x141d51714: shr rdx, 0x3c
    rdx = t48;

    // 0x141d51718: mov rbx, r11
    rbx = v5738;

    // 0x141d5171d: shr rbx, cl
    rbx = t49;

    // 0x141d51720: mov ecx, edx
    rcx = t50;

    // 0x141d51722: shr rbx, cl
    rbx = t51;

    // 0x141d51725: xor rbx, r11
    rbx = t52;

    // 0x141d51728: imul rbx, r10
    rbx = t53;

    // 0x141d5172c: xor rbx, rdi
    rbx = t54;

    // 0x141d51736: mov rax, rbx
    rax = v5783;

    // 0x141d51739: sub rax, r15
    rax = v5801;

    // 0x141d5173c: sub rax, r9
    rax = v5803;

    // 0x141d5173f: sub rax, rsi
    rax = v5811;

    // 0x141d51742: sub rax, r8
    rax = v5819;

    // 0x141d5174f: add rcx, rax
    rcx = t55;

    // 0x141d51752: add r12, qword ptr [rbp - 0xb8]
    r12 = v2792;

    // 0x141d51759: add r12, r8
    r12 = v5845;

    // 0x141d5176d: add r12, rcx
    r12 = v5867;

    // 0x141d5177c: mov ecx, r13d
    rcx = t56;

    // 0x141d5177f: and ecx, eax
    rcx = t57;

    // 0x141d51781: add ecx, ecx
    rcx = t58;

    // 0x141d51783: lea edi, [rax + r13]
    rdi = t59;

    // 0x141d5178c: and edi, edx
    rdi = t60;

    // 0x141d5178e: neg ecx
    rcx = t61;

    // 0x141d51790: lea r15d, [rcx + r13]
    r15 = t62;

    // 0x141d51794: add r15d, 0x1ea9f7
    r15 = t63;

    // 0x141d5179b: and r15d, edx
    r15 = t64;

    // 0x141d5179e: mov rdx, r13
    rdx = v5333;

    // 0x141d517a1: shr rdx, 0x16
    rdx = t65;

    // 0x141d517a5: mov rcx, r13
    rcx = v5333;

    // 0x141d517a8: shr rcx, 0x15
    rcx = t66;

    // 0x141d517b3: and ecx, 0x1f499e
    rcx = t67;

    // 0x141d517bd: setb sil
    rsi = t68;

    // 0x141d517c6: seta al
    rax = t69;

    // 0x141d517c9: add edx, esi
    rdx = t70;

    // 0x141d517d1: lea r8d, [rdx + r10]
    r8 = t71;

    // 0x141d517d5: mov ebx, r8d
    rbx = t71;

    // 0x141d517d8: sub r8d, ecx
    r8 = t72;

    // 0x141d517db: sub r8d, eax
    r8 = t73;

    // 0x141d517de: mov edi, r8d
    rdi = t73;

    // 0x141d517e1: shl r8, 0x16
    r8 = t74;

    // 0x141d517e5: or r15, r8
    r15 = t75;

    // 0x141d517ee: and ebx, r8d
    rbx = t76;

    // 0x141d517f1: and edi, r8d
    rdi = t77;

    // 0x141d517f4: mov r8, r13
    r8 = v5333;

    // 0x141d517f7: shr r8, 0x2c
    r8 = t78;

    // 0x141d517fb: mov r11, r13
    r11 = v5333;

    // 0x141d517fe: shr r11, 0x2b
    r11 = t79;

    // 0x141d51802: and r11d, 0xd3ec8
    r11 = t80;

    // 0x141d5180f: setb r14b
    r14 = t81;

    // 0x141d5181c: sete r10b
    r10 = t82;

    // 0x141d51820: and r10d, esi
    r10 = t83;

    // 0x141d51823: or r10d, r14d
    r10 = t84;

    // 0x141d51826: or ecx, eax
    rcx = t85;

    // 0x141d51828: neg ecx
    rcx = t86;

    // 0x141d51832: sete dl
    rdx = t87;

    // 0x141d51835: and edx, eax
    rdx = t88;

    // 0x141d5183b: seta al
    rax = t89;

    // 0x141d5183e: or eax, edx
    rax = t90;

    // 0x141d51840: or eax, r11d
    rax = t91;

    // 0x141d51843: add r10d, r8d
    r10 = t92;

    // 0x141d51846: sub r10d, eax
    r10 = t93;

    // 0x141d51849: add r10d, 0xe9f64
    r10 = t94;

    // 0x141d51850: shl r10, 0x2c
    r10 = t95;

    // 0x141d5185e: and r15, rax
    r15 = t96;

    // 0x141d51861: or r15, r10
    r15 = t97;

    // 0x141d5187f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2805;

    // 0x141d51883: sub rdx, r15
    rdx = t98;

    // 0x141d51886: mov rax, qword ptr [rbp - 0x88]
    rax = v4330;

    // 0x141d51891: add r15, rax
    r15 = v6289;

    // 0x141d51894: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2818;

    // 0x141d51898: sub rcx, r15
    rcx = t99;

    // 0x141d5189b: add r9, rcx
    r9 = t100;

    // 0x141d518a3: add rax, r9
    rax = v6357;

    // 0x141d518a6: sub rdx, rax
    rdx = v6317;

    // 0x141d518a9: mov rax, rdx
    rax = v6369;

    // 0x141d518b5: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3062;

    // 0x141d518c0: sub rdi, r15
    rdi = t101;

    // 0x141d518c3: sub rdi, r9
    rdi = v6407;

    // 0x141d518c6: sub rdi, rax
    rdi = v6415;

    // 0x141d518ce: lea r14, [r15 + r9]
    r14 = v6331;

    // 0x141d518d2: add rax, rdi
    rax = v6431;

    // 0x141d518d5: add r14, rax
    r14 = v6435;

    // 0x141d518d8: sub rdx, rax
    rdx = v6369;

    // 0x141d518eb: add r14, rdx
    r14 = v6445;

    // 0x141d518f3: mov rsi, r13
    rsi = v5333;

    // 0x141d518f6: mov ecx, esi
    rcx = t102;

    // 0x141d518f8: and ecx, eax
    rcx = t103;

    // 0x141d518fa: add ecx, ecx
    rcx = t104;

    // 0x141d518fc: lea edx, [rax + r13]
    rdx = t105;

    // 0x141d51906: and edx, r8d
    rdx = t106;

    // 0x141d51909: neg ecx
    rcx = t107;

    // 0x141d5190b: add ecx, r13d
    rcx = t108;

    // 0x141d5190e: add ecx, 0x11e3723
    rcx = t109;

    // 0x141d51914: and ecx, r8d
    rcx = t110;

    // 0x141d51917: mov r15, r13
    r15 = v5333;

    // 0x141d5191a: shr r15, 0x1b
    r15 = t111;

    // 0x141d5191e: mov r11, r13
    r11 = v5333;

    // 0x141d51921: shr r11, 0x1a
    r11 = t112;

    // 0x141d51925: and r11d, 0x7e2a0f4
    r11 = t113;

    // 0x141d51931: setb r12b
    r12 = t114;

    // 0x141d51939: seta bl
    rbx = t115;

    // 0x141d5193c: add r15d, r12d
    r15 = t116;

    // 0x141d51944: lea edx, [r15 + rax]
    rdx = t117;

    // 0x141d51948: mov r13d, edx
    r13 = t117;

    // 0x141d5194b: and r13d, r8d
    r13 = t118;

    // 0x141d5194e: sub edx, r11d
    rdx = t119;

    // 0x141d51951: sub edx, ebx
    rdx = t120;

    // 0x141d51953: and r8d, edx
    r8 = t121;

    // 0x141d51956: shl rdx, 0x1b
    rdx = t122;

    // 0x141d5195a: or rcx, rdx
    rcx = t123;

    // 0x141d5195d: mov r10, rsi
    r10 = v6497;

    // 0x141d51960: shr r10, 0x36
    r10 = t124;

    // 0x141d51964: shr rsi, 0x35
    rsi = t125;

    // 0x141d51968: and esi, 0x53
    rsi = t126;

    // 0x141d51970: setb dl
    rdx = t127;

    // 0x141d5197c: sete al
    rax = t128;

    // 0x141d5197f: and eax, r12d
    rax = t129;

    // 0x141d51982: or eax, edx
    rax = t130;

    // 0x141d51984: or r11d, ebx
    r11 = t131;

    // 0x141d51987: neg r11d
    r11 = t132;

    // 0x141d51993: sete dl
    rdx = t133;

    // 0x141d51996: and edx, ebx
    rdx = t134;

    // 0x141d5199d: seta bl
    rbx = t135;

    // 0x141d519a0: or ebx, edx
    rbx = t136;

    // 0x141d519a2: add ebx, esi
    rbx = t137;

    // 0x141d519a4: add eax, r10d
    rax = t138;

    // 0x141d519a7: sub eax, ebx
    rax = t139;

    // 0x141d519b3: and rcx, rdx
    rcx = t140;

    // 0x141d519b6: sub rcx, qword ptr [rbp - 0xc0]
    rcx = t141;

    // 0x141d519bd: add eax, 0x229
    rax = t142;

    // 0x141d519c2: shl rax, 0x36
    rax = t143;

    // 0x141d519c6: add rcx, rax
    rcx = t144;

    // 0x141d519c9: sub rcx, r9
    rcx = v6890;

    // 0x141d519cc: sub rcx, qword ptr [rbp - 0x50]
    rcx = v6898;

    // 0x141d519d0: sub rcx, rdi
    rcx = v6906;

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
    rcx = v7557;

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
    rcx = t145;

    // 0x141d51b92: mov r10, qword ptr [rbp - 0x80]
    r10 = v4555;

    // 0x141d51b9a: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2982;

    // 0x141d51ba1: sub rdx, rax
    rdx = t146;

    // 0x141d51ba4: add rax, rcx
    rax = v7539;

    // 0x141d51ba7: sub rdx, rcx
    rdx = v7606;

    // 0x141d51bae: add rdx, rax
    rdx = v7614;

    // 0x141d51bc2: mov r11, qword ptr [rbp - 0x48]
    r11 = v3849;

    // 0x141d51bed: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2818;

    // 0x141d51bfa: mov r14, rdx
    r14 = v7695;

    // 0x141d51c21: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3034;

    // 0x141d51c28: sub rdx, rcx
    rdx = t147;

    // 0x141d51c2b: add rcx, rsi
    rcx = v7703;

    // 0x141d51c2e: sub rdx, rsi
    rdx = v7753;

    // 0x141d51c35: add rdx, rcx
    rdx = v7761;

    // 0x141d51c3f: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5196;

    // 0x141d51c4d: sub r9, rcx
    r9 = v7586;

    // 0x141d51c50: mov rdx, rbx
    rdx = v7566;

    // 0x141d51c53: or rdx, r8
    rdx = v7546;

    // 0x141d51c74: or rsi, rdx
    rsi = v7864;

    // 0x141d51c77: imul rsi, r9
    rsi = v7811;

    // 0x141d51c7b: add rsi, rcx
    rsi = v7873;

    // 0x141d51c82: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3062;

    // 0x141d51c86: sub rcx, rdi
    rcx = t148;

    // 0x141d51c89: sub rcx, rax
    rcx = t149;

    // 0x141d51c96: add rax, rcx
    rax = t150;

    // 0x141d51c99: mov rsi, r10
    rsi = v7598;

    // 0x141d51c9c: or r12, r10
    r12 = v7598;

    // 0x141d51ca3: add r12, r14
    r12 = v7710;

    // 0x141d51cb6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3066;

    // 0x141d51cbd: sub rdx, r14
    rdx = t151;

    // 0x141d51cc0: mov rax, qword ptr [rbp - 0x88]
    rax = v4330;

    // 0x141d51cd8: add r14, rax
    r14 = v7973;

    // 0x141d51cf3: add rax, r10
    rax = v8042;

    // 0x141d51cf6: mov rcx, rdx
    rcx = v7982;

    // 0x141d51cf9: sub rcx, rax
    rcx = v8054;

    // 0x141d51d0b: or r13, qword ptr [rbp - 0x10]
    r13 = v5084;

    // 0x141d51d13: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3008;

    // 0x141d51d1a: mov eax, r13d
    rax = t152;

    // 0x141d51d1d: and eax, 0x4e2f9
    rax = t153;

    // 0x141d51d22: add eax, eax
    rax = t154;

    // 0x141d51d29: lea edx, [rcx + r13]
    rdx = t155;

    // 0x141d51d33: and edx, r12d
    rdx = t156;

    // 0x141d51d36: neg eax
    rax = t157;

    // 0x141d51d38: lea ebx, [rax + r13]
    rbx = t158;

    // 0x141d51d3c: add ebx, 0x14e2f9
    rbx = t159;

    // 0x141d51d42: and ebx, r12d
    rbx = t160;

    // 0x141d51d45: mov r8, r13
    r8 = v8108;

    // 0x141d51d48: shr r8, 0x14
    r8 = t161;

    // 0x141d51d4c: and r8d, 0x3908f
    r8 = t162;

    // 0x141d51d58: setb r11b
    r11 = t163;

    // 0x141d51d60: seta al
    rax = t164;

    // 0x141d51d63: mov esi, eax
    rsi = t165;

    // 0x141d51d6f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3747;

    // 0x141d51d76: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3911;

    // 0x141d51d81: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5969;

    // 0x141d51d88: add ecx, r11d
    rcx = t166;

    // 0x141d51d94: add eax, ecx
    rax = t167;

    // 0x141d51d96: mov r9d, eax
    r9 = t167;

    // 0x141d51d99: sub eax, r8d
    rax = t168;

    // 0x141d51d9c: sub eax, esi
    rax = t169;

    // 0x141d51d9e: mov r15d, esi
    r15 = t165;

    // 0x141d51da1: mov edx, eax
    rdx = t169;

    // 0x141d51da3: shl rax, 0x15
    rax = t170;

    // 0x141d51da7: or rbx, rax
    rbx = t171;

    // 0x141d51daa: and r9d, r12d
    r9 = t172;

    // 0x141d51dad: and edx, r12d
    rdx = t173;

    // 0x141d51db0: mov rax, r13
    rax = v8108;

    // 0x141d51db3: shr rax, 0x2a
    rax = t174;

    // 0x141d51db7: mov r14, r13
    r14 = v8108;

    // 0x141d51dba: shr r14, 0x29
    r14 = t175;

    // 0x141d51dbe: and r14d, 0xaceb7
    r14 = t176;

    // 0x141d51dcd: sete dil
    rdi = t177;

    // 0x141d51dd1: mov ecx, edi
    rcx = t178;

    // 0x141d51dd3: and ecx, r11d
    rcx = t179;

    // 0x141d51de1: setb sil
    rsi = t180;

    // 0x141d51de5: or ecx, esi
    rcx = t181;

    // 0x141d51ded: seta r11b
    r11 = t182;

    // 0x141d51df3: add r8d, r15d
    r8 = t183;

    // 0x141d51dfa: sete dl
    rdx = t184;

    // 0x141d51dfd: add ecx, eax
    rcx = t185;

    // 0x141d51e09: and r8, rbx
    r8 = t186;

    // 0x141d51e0c: mov r9d, edx
    r9 = t187;

    // 0x141d51e0f: and r9d, r15d
    r9 = t188;

    // 0x141d51e12: or r9d, r11d
    r9 = t189;

    // 0x141d51e1b: lea eax, [rcx + r15]
    rax = t190;

    // 0x141d51e1f: mov ebx, eax
    rbx = t190;

    // 0x141d51e21: and ebx, r12d
    rbx = t191;

    // 0x141d51e24: sub eax, r14d
    rax = t192;

    // 0x141d51e27: sub eax, r9d
    rax = t193;

    // 0x141d51e2a: and r12d, eax
    r12 = t194;

    // 0x141d51e2d: shl rax, 0x2a
    rax = t195;

    // 0x141d51e31: or r8, rax
    r8 = t196;

    // 0x141d51e34: mov rax, r13
    rax = v8108;

    // 0x141d51e37: shr rax, 0x3e
    rax = t197;

    // 0x141d51e3b: shr r13, 0x3f
    r13 = t198;

    // 0x141d51e3f: xor r13d, eax
    r13 = t199;

    // 0x141d51e42: xor r13b, byte ptr [rbp - 0x48]
    r13 = t200;

    // 0x141d51e49: setb r15b
    r15 = t201;

    // 0x141d51e4d: and dil, byte ptr [rbp - 0x60]
    rdi = t202;

    // 0x141d51e51: or sil, dil
    rsi = t203;

    // 0x141d51e5a: sete al
    rax = t204;

    // 0x141d51e5d: and al, sil
    rax = t205;

    // 0x141d51e60: or al, r15b
    rax = t206;

    // 0x141d51e63: xor al, r13b
    rax = t207;

    // 0x141d51e66: and dl, byte ptr [rbp - 0x58]
    rdx = t208;

    // 0x141d51e69: or r11b, dl
    r11 = t209;

    // 0x141d51e6c: add r9d, r14d
    r9 = t210;

    // 0x141d51e6f: neg r9d
    r9 = t211;

    // 0x141d51e79: sete cl
    rcx = t212;

    // 0x141d51e7c: and cl, r11b
    rcx = t213;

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
    rdx = t214;

    // 0x141d51ecd: or dl, cl
    rdx = t215;

    // 0x141d51ecf: xor dl, al
    rdx = t216;

    // 0x141d51ed1: movzx eax, dl
    rax = t217;

    // 0x141d51ed4: shl rax, 0x3f
    rax = t218;

    // 0x141d51ed8: btr r8, 0x3f
    r8 = t219;

    // 0x141d51edd: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8005;

    // 0x141d51ee1: sub r8, rcx
    r8 = t220;

    // 0x141d51ee4: sub r8, r10
    r8 = v8795;

    // 0x141d51ee7: add r8, rax
    r8 = t221;

    // 0x141d51eea: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8075;

    // 0x141d51eee: sub r8, rdx
    r8 = v8811;

    // 0x141d51ef6: mov rax, qword ptr [rbp - 0x120]
    rax = v2995;

    // 0x141d51efd: sub rax, rcx
    rax = t222;

    // 0x141d51f00: sub rax, r10
    rax = v8835;

    // 0x141d51f03: sub rax, rdx
    rax = v8843;

    // 0x141d51f06: sub rax, r8
    rax = v8851;

    // 0x141d51f09: add r8, rdx
    r8 = v8819;

    // 0x141d51f0c: add r10, rcx
    r10 = v8793;

    // 0x141d51f0f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8056;

    // 0x141d51f16: sub rcx, r8
    rcx = v8883;

    // 0x141d51f19: add r10, r8
    r10 = v8875;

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
    rdx = t223;

    // 0x141d51f87: mov r10, qword ptr [rbp - 8]
    r10 = v5220;

    // 0x141d51f8f: sub rdx, rsi
    rdx = v9000;

    // 0x141d51f9c: add rcx, rdx
    rcx = t224;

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

    // 0x141d5201a: sub rax, rcx
    rax = v9136;

    // 0x141d52027: lea rdx, [rax + rdi]
    rdx = v9162;

    // 0x141d5202f: sub rax, rdx
    rax = v9154;

    // 0x141d5203c: add rsi, rax
    rsi = v9178;

    // 0x141d52044: sub rax, rsi
    rax = v9170;

    // 0x141d52051: add r8, rax
    r8 = v9200;

    // 0x141d52058: sub rax, r8
    rax = v9192;

    // 0x141d52065: add r9, rax
    r9 = v9222;

    // 0x141d5206c: sub rax, r9
    rax = v9214;

    // 0x141d5206f: add rax, rdi
    rax = v9162;

    // 0x141d52076: mov rdi, r14
    rdi = v9130;

    // 0x141d52079: add rdi, qword ptr [rbp - 0xb0]
    rdi = v3021;

    // 0x141d52080: add rdi, rcx
    rdi = v9258;

    // 0x141d52083: add rdi, rdx
    rdi = v9266;

    // 0x141d52086: add rdi, rsi
    rdi = v9274;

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

    // 0x1403ceab2: mov rsp, r12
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

    // 0x140023595: mov rsi, rdx
    rsi = v9416;

    // 0x140023598: mov rax, rcx
    rax = v9360;

    // 0x1400235a5: mov r10, rcx
    r10 = v9360;

    // 0x1400235a8: imul r10, rdx
    r10 = t225;

    // 0x1400235ac: mov rbx, r10
    rbx = v9502;

    // 0x1400235af: shr rbx, 0x20
    rbx = t226;

    // 0x1400235b3: mov rcx, r10
    rcx = v9502;

    // 0x1400235b6: shr rcx, 0x3c
    rcx = t227;

    // 0x1400235ba: shr rbx, cl
    rbx = t228;

    // 0x1400235c7: xor rbx, r10
    rbx = t229;

    // 0x1400235ca: imul rbx, rdx
    rbx = t230;

    // 0x1400235ce: xor rbx, rax
    rbx = t231;

    // 0x1400235d5: or rsi, r9
    rsi = 0x7fff001ff068;

    // 0x1400235db: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1400235ee: imul rdx, rbx
    rdx = t232;

    // 0x1400235fc: xor rdi, rax
    rdi = t233;

    // 0x1400235ff: xor rdi, rdx
    rdi = t234;

    // 0x140023602: imul rbx, rcx
    rbx = t235;

    // 0x14002360d: sub rax, rbx
    rax = t236;

    // 0x140023610: mov rcx, rdi
    rcx = v9593;

    // 0x140023613: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t237;
    *(uint8_t*)0x7fff001fee4e = t238;
    *(uint8_t*)0x7fff001fee4d = t239;
    *(uint8_t*)0x7fff001fee4c = t240;
    *(uint8_t*)0x7fff001fee4b = t241;
    *(uint8_t*)0x7fff001fee4a = t242;
    *(uint8_t*)0x7fff001fee49 = t243;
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
    *(uint8_t*)0x7fff001fee77 = t244;
    *(uint8_t*)0x7fff001fee76 = t245;
    *(uint8_t*)0x7fff001fee75 = t246;
    *(uint8_t*)0x7fff001fee74 = t247;
    *(uint8_t*)0x7fff001fee73 = t248;
    *(uint8_t*)0x7fff001fee72 = t249;
    *(uint8_t*)0x7fff001fee71 = t250;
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
    *(uint8_t*)0x7fff001fee97 = t251;
    *(uint8_t*)0x7fff001fee96 = t252;
    *(uint8_t*)0x7fff001fee95 = t253;
    *(uint8_t*)0x7fff001fee94 = t254;
    *(uint8_t*)0x7fff001fee93 = t255;
    *(uint8_t*)0x7fff001fee92 = t256;
    *(uint8_t*)0x7fff001fee91 = t257;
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
    *(uint8_t*)0x7fff001feecf = t258;
    *(uint8_t*)0x7fff001feece = t259;
    *(uint8_t*)0x7fff001feecd = t260;
    *(uint8_t*)0x7fff001feecc = t261;
    *(uint8_t*)0x7fff001feecb = t262;
    *(uint8_t*)0x7fff001feeca = t263;
    *(uint8_t*)0x7fff001feec9 = t264;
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
    *(uint8_t*)0x7fff001fee27 = t265;
    *(uint8_t*)0x7fff001fee26 = t266;
    *(uint8_t*)0x7fff001fee25 = t267;
    *(uint8_t*)0x7fff001fee24 = t268;
    *(uint8_t*)0x7fff001fee23 = t269;
    *(uint8_t*)0x7fff001fee22 = t270;
    *(uint8_t*)0x7fff001fee21 = t271;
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
    *(uint8_t*)0x7fff001fef2f = t272;
    *(uint8_t*)0x7fff001fef2e = t273;
    *(uint8_t*)0x7fff001fef2d = t274;
    *(uint8_t*)0x7fff001fef2c = t275;
    *(uint8_t*)0x7fff001fef2b = t276;
    *(uint8_t*)0x7fff001fef2a = t277;
    *(uint8_t*)0x7fff001fef29 = t278;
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
    *(uint8_t*)0x7fff001fef3f = t279;
    *(uint8_t*)0x7fff001fef3e = t280;
    *(uint8_t*)0x7fff001fef3d = t281;
    *(uint8_t*)0x7fff001fef3c = t282;
    *(uint8_t*)0x7fff001fef3b = t283;
    *(uint8_t*)0x7fff001fef3a = t284;
    *(uint8_t*)0x7fff001fef39 = t285;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t286;
    *(uint8_t*)0x7fff001fef46 = t287;
    *(uint8_t*)0x7fff001fef45 = t288;
    *(uint8_t*)0x7fff001fef44 = t289;
    *(uint8_t*)0x7fff001fef43 = t290;
    *(uint8_t*)0x7fff001fef42 = t291;
    *(uint8_t*)0x7fff001fef41 = t292;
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
    *(uint8_t*)0x7fff001fef67 = t293;
    *(uint8_t*)0x7fff001fef66 = t294;
    *(uint8_t*)0x7fff001fef65 = t295;
    *(uint8_t*)0x7fff001fef64 = t296;
    *(uint8_t*)0x7fff001fef63 = t297;
    *(uint8_t*)0x7fff001fef62 = t298;
    *(uint8_t*)0x7fff001fef61 = t299;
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
    *(uint8_t*)0x7fff001fef97 = t300;
    *(uint8_t*)0x7fff001fef96 = t301;
    *(uint8_t*)0x7fff001fef95 = t302;
    *(uint8_t*)0x7fff001fef94 = t303;
    *(uint8_t*)0x7fff001fef93 = t304;
    *(uint8_t*)0x7fff001fef92 = t305;
    *(uint8_t*)0x7fff001fef91 = t306;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t307;
    *(uint8_t*)0x7fff001fef9e = t308;
    *(uint8_t*)0x7fff001fef9d = t309;
    *(uint8_t*)0x7fff001fef9c = t310;
    *(uint8_t*)0x7fff001fef9b = t311;
    *(uint8_t*)0x7fff001fef9a = t312;
    *(uint8_t*)0x7fff001fef99 = t313;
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
    *(uint8_t*)0x7fff001fefb7 = t314;
    *(uint8_t*)0x7fff001fefb6 = t315;
    *(uint8_t*)0x7fff001fefb5 = t316;
    *(uint8_t*)0x7fff001fefb4 = t317;
    *(uint8_t*)0x7fff001fefb3 = t318;
    *(uint8_t*)0x7fff001fefb2 = t319;
    *(uint8_t*)0x7fff001fefb1 = t320;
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

    // 0x140393c7d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ed3c5f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ed3c70: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d50d04: push rbp
    *(uint8_t*)0x7fff001fee37 = t293;
    *(uint8_t*)0x7fff001fee36 = t294;
    *(uint8_t*)0x7fff001fee35 = t295;
    *(uint8_t*)0x7fff001fee34 = t296;
    *(uint8_t*)0x7fff001fee33 = t297;
    *(uint8_t*)0x7fff001fee32 = t298;
    *(uint8_t*)0x7fff001fee31 = t299;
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
    *(uint8_t*)0x7fff001fee0f = t321;
    *(uint8_t*)0x7fff001fee0e = t322;
    *(uint8_t*)0x7fff001fee0d = t323;
    *(uint8_t*)0x7fff001fee0c = t324;
    *(uint8_t*)0x7fff001fee0b = t325;
    *(uint8_t*)0x7fff001fee0a = t326;
    *(uint8_t*)0x7fff001fee09 = t327;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x141d50d4a: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xbf11e3e88c8cf0e5;

    // 0x141d50d5d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xbf11e3e88c8cf0e6;

    // 0x141d50d64: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2862;

    // 0x141d50d75: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xc96aca9fa464d640;

    // 0x141d50d86: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xc96aca9fa464d63f;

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
    *(uint8_t*)0x7fff001feda7 = t328;
    *(uint8_t*)0x7fff001feda6 = t329;
    *(uint8_t*)0x7fff001feda5 = t330;
    *(uint8_t*)0x7fff001feda4 = t331;
    *(uint8_t*)0x7fff001feda3 = t332;
    *(uint8_t*)0x7fff001feda2 = t333;
    *(uint8_t*)0x7fff001feda1 = t334;
    *(uint64_t*)0x7fff001feda0 = v2982;

    // 0x141d50dda: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t335;
    *(uint8_t*)0x7fff001fed16 = t336;
    *(uint8_t*)0x7fff001fed15 = t337;
    *(uint8_t*)0x7fff001fed14 = t338;
    *(uint8_t*)0x7fff001fed13 = t339;
    *(uint8_t*)0x7fff001fed12 = t340;
    *(uint8_t*)0x7fff001fed11 = t341;
    *(uint64_t*)0x7fff001fed10 = v2995;

    // 0x141d50de9: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t342;
    *(uint8_t*)0x7fff001fed8e = t343;
    *(uint8_t*)0x7fff001fed8d = t344;
    *(uint8_t*)0x7fff001fed8c = t345;
    *(uint8_t*)0x7fff001fed8b = t346;
    *(uint8_t*)0x7fff001fed8a = t347;
    *(uint8_t*)0x7fff001fed89 = t348;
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
    *(uint8_t*)0x7fff001fed9f = t349;
    *(uint8_t*)0x7fff001fed9e = t350;
    *(uint8_t*)0x7fff001fed9d = t351;
    *(uint8_t*)0x7fff001fed9c = t352;
    *(uint8_t*)0x7fff001fed9b = t353;
    *(uint8_t*)0x7fff001fed9a = t354;
    *(uint8_t*)0x7fff001fed99 = t355;
    *(uint64_t*)0x7fff001fed98 = v3034;

    // 0x141d50e1d: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t356;
    *(uint8_t*)0x7fff001fedce = t357;
    *(uint8_t*)0x7fff001fedcd = t358;
    *(uint8_t*)0x7fff001fedcc = t359;
    *(uint8_t*)0x7fff001fedcb = t360;
    *(uint8_t*)0x7fff001fedca = t361;
    *(uint8_t*)0x7fff001fedc9 = t362;
    *(uint64_t*)0x7fff001fedc8 = v3049;

    // 0x141d50e36: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t363;
    *(uint8_t*)0x7fff001fed96 = t364;
    *(uint8_t*)0x7fff001fed95 = t365;
    *(uint8_t*)0x7fff001fed94 = t366;
    *(uint8_t*)0x7fff001fed93 = t367;
    *(uint8_t*)0x7fff001fed92 = t368;
    *(uint8_t*)0x7fff001fed91 = t369;
    *(uint64_t*)0x7fff001fed90 = v3066;

    // 0x141d50e47: mov qword ptr [r10 + rax], r9
    *(uint8_t*)0x7fff001fed0f = t370;
    *(uint8_t*)0x7fff001fed0e = t371;
    *(uint8_t*)0x7fff001fed0d = t372;
    *(uint8_t*)0x7fff001fed0c = t373;
    *(uint8_t*)0x7fff001fed0b = t374;
    *(uint8_t*)0x7fff001fed0a = t375;
    *(uint8_t*)0x7fff001fed09 = t376;
    *(uint64_t*)0x7fff001fed08 = v3064;

    // 0x141d50e7f: mov qword ptr [r10 + rax], r9
    *(uint8_t*)0x7fff001fed0f = t370;
    *(uint8_t*)0x7fff001fed0e = t371;
    *(uint8_t*)0x7fff001fed0d = t372;
    *(uint8_t*)0x7fff001fed0c = t373;
    *(uint8_t*)0x7fff001fed0b = t374;
    *(uint8_t*)0x7fff001fed0a = t375;
    *(uint8_t*)0x7fff001fed09 = t376;
    *(uint64_t*)0x7fff001fed08 = v3064;

    // 0x141d50f01: mov dword ptr [rbp - 0x10], edi
    *(uint32_t*)0x7fff001fee20 = 0x2b3d0b02;

    // 0x141d50fc2: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x141d50fc9: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t377;
    *(uint8_t*)0x7fff001fedf6 = t378;
    *(uint8_t*)0x7fff001fedf5 = t379;
    *(uint8_t*)0x7fff001fedf4 = t380;
    *(uint8_t*)0x7fff001fedf3 = t381;
    *(uint8_t*)0x7fff001fedf2 = t382;
    *(uint8_t*)0x7fff001fedf1 = t383;
    *(uint64_t*)0x7fff001fedf0 = v3062;

    // 0x141d50ffe: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2892;

    // 0x141d51049: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x8ce182dd1bae7522;

    // 0x141d5105a: mov dword ptr [r10 + r9], esi
    *(uint8_t*)0x7fff001fed0b = 0xb5;
    *(uint8_t*)0x7fff001fed0a = 0x43;
    *(uint8_t*)0x7fff001fed09 = 0xb;
    *(uint32_t*)0x7fff001fed08 = 0xb5430b1e;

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
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x2;
    *(uint8_t*)0x7fff001fed29 = 0x35;
    *(uint64_t*)0x7fff001fed28 = v3911;

    // 0x141d51153: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x3a;
    *(uint8_t*)0x7fff001fedee = 0x6d;
    *(uint8_t*)0x7fff001feded = 0xf7;
    *(uint8_t*)0x7fff001fedec = 0xfb;
    *(uint8_t*)0x7fff001fedeb = 0xf7;
    *(uint8_t*)0x7fff001fedea = 0x29;
    *(uint8_t*)0x7fff001fede9 = 0xc0;
    *(uint64_t*)0x7fff001fede8 = v3849;

    // 0x141d51221: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x61;
    *(uint8_t*)0x7fff001fed1e = 0x2;
    *(uint8_t*)0x7fff001fed1d = 0xec;
    *(uint8_t*)0x7fff001fed1c = 0xfa;
    *(uint8_t*)0x7fff001fed1b = 0xc6;
    *(uint8_t*)0x7fff001fed1a = 0xa0;
    *(uint8_t*)0x7fff001fed19 = 0x9c;
    *(uint64_t*)0x7fff001fed18 = v4210;

    // 0x141d51279: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x78432ccbb048d99f;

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
    *(bytes<0>*)<sym> = 0x8b8eba87fc89d456;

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
    *(uint8_t*)0x7fff001fed37 = 0x4c;
    *(uint8_t*)0x7fff001fed36 = 0xd8;
    *(uint8_t*)0x7fff001fed35 = 0x4c;
    *(uint8_t*)0x7fff001fed34 = 0x2e;
    *(uint8_t*)0x7fff001fed33 = 0x2a;
    *(uint8_t*)0x7fff001fed32 = 0x4c;
    *(uint8_t*)0x7fff001fed31 = 0x64;
    *(uint64_t*)0x7fff001fed30 = v4763;

    // 0x141d514b9: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x48;
    *(uint8_t*)0x7fff001fedd6 = 0x7e;
    *(uint8_t*)0x7fff001fedd5 = 0x25;
    *(uint8_t*)0x7fff001fedd4 = 0x72;
    *(uint64_t*)0x7fff001fedd0 = v5003;

    // 0x141d514d4: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xd0;
    *(uint8_t*)0x7fff001fedde = 0xe4;
    *(uint8_t*)0x7fff001feddd = 0xb1;
    *(uint8_t*)0x7fff001feddc = 0x7b;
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
    *(uint8_t*)0x7fff001fed5f = 0x5c;
    *(uint8_t*)0x7fff001fed5e = 0xc3;
    *(uint8_t*)0x7fff001fed5d = 0x56;
    *(uint8_t*)0x7fff001fed5c = 0xb3;
    *(uint8_t*)0x7fff001fed5b = 0x89;
    *(uint8_t*)0x7fff001fed5a = 0x73;
    *(uint8_t*)0x7fff001fed59 = 0xf8;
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
    *(uint8_t*)0x7fff001fed47 = 0x10;
    *(uint8_t*)0x7fff001fed46 = 0xb1;
    *(uint8_t*)0x7fff001fed45 = 0xb8;
    *(uint8_t*)0x7fff001fed44 = 0x2d;
    *(uint8_t*)0x7fff001fed43 = 0xf4;
    *(uint8_t*)0x7fff001fed42 = 0xf;
    *(uint8_t*)0x7fff001fed41 = 0x71;
    *(uint64_t*)0x7fff001fed40 = v5295;

    // 0x141d515dd: mov ecx, edx
    *(bytes<0>*)<sym> = t384;

    // 0x141d51619: mov ecx, edx
    *(bytes<0>*)<sym> = t385;

    // 0x141d51658: mov ecx, edx
    *(bytes<0>*)<sym> = t386;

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
    *(bytes<0>*)<sym> = t387;

    // 0x141d516e6: cmp r14, rcx
    *(bytes<0>*)<sym> = t388;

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
    *(bytes<0>*)<sym> = t389;

    // 0x141d5172f: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t390;
    *(uint8_t*)0x7fff001fed4e = t391;
    *(uint8_t*)0x7fff001fed4d = t392;
    *(uint8_t*)0x7fff001fed4c = t393;
    *(uint8_t*)0x7fff001fed4b = t394;
    *(uint8_t*)0x7fff001fed4a = t395;
    *(uint8_t*)0x7fff001fed49 = t396;
    *(uint64_t*)0x7fff001fed48 = v5783;

    // 0x141d51770: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x96;
    *(uint8_t*)0x7fff001fed56 = 0x48;
    *(uint8_t*)0x7fff001fed55 = 0x65;
    *(uint8_t*)0x7fff001fed54 = 0x4b;
    *(uint8_t*)0x7fff001fed53 = 0x99;
    *(uint8_t*)0x7fff001fed52 = 0x14;
    *(uint8_t*)0x7fff001fed51 = 0xf;
    *(uint64_t*)0x7fff001fed50 = v5875;

    // 0x141d5177c: mov ecx, r13d
    *(bytes<0>*)<sym> = t397;

    // 0x141d5177f: and ecx, eax
    *(bytes<0>*)<sym> = t398;

    // 0x141d51781: add ecx, ecx
    *(bytes<0>*)<sym> = t399;

    // 0x141d51783: lea edi, [rax + r13]
    *(bytes<0>*)<sym> = t400;

    // 0x141d5178c: and edi, edx
    *(bytes<0>*)<sym> = t401;

    // 0x141d5178e: neg ecx
    *(bytes<0>*)<sym> = t402;

    // 0x141d51790: lea r15d, [rcx + r13]
    *(bytes<0>*)<sym> = t403;

    // 0x141d51794: add r15d, 0x1ea9f7
    *(bytes<0>*)<sym> = t404;

    // 0x141d5179b: and r15d, edx
    *(bytes<0>*)<sym> = t405;

    // 0x141d517ac: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t406;
    *(uint8_t*)0x7fff001fed66 = t407;
    *(uint8_t*)0x7fff001fed65 = t408;
    *(uint8_t*)0x7fff001fed64 = t409;
    *(uint8_t*)0x7fff001fed63 = t410;
    *(uint8_t*)0x7fff001fed62 = t411;
    *(uint8_t*)0x7fff001fed61 = t412;
    *(uint64_t*)0x7fff001fed60 = v5969;

    // 0x141d517b3: and ecx, 0x1f499e
    *(bytes<0>*)<sym> = t413;

    // 0x141d517bb: cmp edi, eax
    *(bytes<0>*)<sym> = t414;

    // 0x141d517c3: cmp r15d, edi
    *(bytes<0>*)<sym> = t415;

    // 0x141d517c9: add edx, esi
    *(bytes<0>*)<sym> = t416;

    // 0x141d517d1: lea r8d, [rdx + r10]
    *(bytes<0>*)<sym> = t417;

    // 0x141d517d8: sub r8d, ecx
    *(bytes<0>*)<sym> = t418;

    // 0x141d517db: sub r8d, eax
    *(bytes<0>*)<sym> = t419;

    // 0x141d517ee: and ebx, r8d
    *(bytes<0>*)<sym> = t420;

    // 0x141d517f1: and edi, r8d
    *(bytes<0>*)<sym> = t421;

    // 0x141d51802: and r11d, 0xd3ec8
    *(bytes<0>*)<sym> = t422;

    // 0x141d5180c: cmp ebx, r10d
    *(bytes<0>*)<sym> = t423;

    // 0x141d51816: test edx, 0x3fffff
    *(bytes<0>*)<sym> = t424;

    // 0x141d51820: and r10d, esi
    *(bytes<0>*)<sym> = t425;

    // 0x141d51823: or r10d, r14d
    *(bytes<0>*)<sym> = t426;

    // 0x141d51826: or ecx, eax
    *(bytes<0>*)<sym> = t427;

    // 0x141d51828: neg ecx
    *(bytes<0>*)<sym> = t428;

    // 0x141d5182c: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = t429;

    // 0x141d51835: and edx, eax
    *(bytes<0>*)<sym> = t430;

    // 0x141d51839: cmp edi, ebx
    *(bytes<0>*)<sym> = t431;

    // 0x141d5183e: or eax, edx
    *(bytes<0>*)<sym> = t432;

    // 0x141d51840: or eax, r11d
    *(bytes<0>*)<sym> = t433;

    // 0x141d51843: add r10d, r8d
    *(bytes<0>*)<sym> = t434;

    // 0x141d51846: sub r10d, eax
    *(bytes<0>*)<sym> = t435;

    // 0x141d51849: add r10d, 0xe9f64
    *(bytes<0>*)<sym> = t436;

    // 0x141d518b1: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6379;

    // 0x141d518b9: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t437;
    *(uint8_t*)0x7fff001fed76 = t438;
    *(uint8_t*)0x7fff001fed75 = t439;
    *(uint8_t*)0x7fff001fed74 = t440;
    *(uint8_t*)0x7fff001fed73 = t441;
    *(uint8_t*)0x7fff001fed72 = t442;
    *(uint8_t*)0x7fff001fed71 = t443;
    *(uint64_t*)0x7fff001fed70 = v6331;

    // 0x141d518db: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t444;
    *(uint8_t*)0x7fff001fee0e = t445;
    *(uint8_t*)0x7fff001fee0d = t446;
    *(uint8_t*)0x7fff001fee0c = t447;
    *(uint8_t*)0x7fff001fee0b = t448;
    *(uint8_t*)0x7fff001fee0a = t449;
    *(uint8_t*)0x7fff001fee09 = t450;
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
    *(bytes<0>*)<sym> = t451;

    // 0x141d518f8: and ecx, eax
    *(bytes<0>*)<sym> = t452;

    // 0x141d518fa: add ecx, ecx
    *(bytes<0>*)<sym> = t453;

    // 0x141d518fc: lea edx, [rax + r13]
    *(bytes<0>*)<sym> = t454;

    // 0x141d51906: and edx, r8d
    *(bytes<0>*)<sym> = t455;

    // 0x141d51909: neg ecx
    *(bytes<0>*)<sym> = t456;

    // 0x141d5190b: add ecx, r13d
    *(bytes<0>*)<sym> = t457;

    // 0x141d5190e: add ecx, 0x11e3723
    *(bytes<0>*)<sym> = t458;

    // 0x141d51914: and ecx, r8d
    *(bytes<0>*)<sym> = t459;

    // 0x141d51925: and r11d, 0x7e2a0f4
    *(bytes<0>*)<sym> = t460;

    // 0x141d5192f: cmp edx, eax
    *(bytes<0>*)<sym> = t461;

    // 0x141d51937: cmp ecx, edx
    *(bytes<0>*)<sym> = t462;

    // 0x141d5193c: add r15d, r12d
    *(bytes<0>*)<sym> = t463;

    // 0x141d51944: lea edx, [r15 + rax]
    *(bytes<0>*)<sym> = t464;

    // 0x141d5194b: and r13d, r8d
    *(bytes<0>*)<sym> = t465;

    // 0x141d5194e: sub edx, r11d
    *(bytes<0>*)<sym> = t466;

    // 0x141d51951: sub edx, ebx
    *(bytes<0>*)<sym> = t467;

    // 0x141d51953: and r8d, edx
    *(bytes<0>*)<sym> = t468;

    // 0x141d51968: and esi, 0x53
    *(bytes<0>*)<sym> = t469;

    // 0x141d5196d: cmp r13d, eax
    *(bytes<0>*)<sym> = t470;

    // 0x141d51975: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = t471;

    // 0x141d5197f: and eax, r12d
    *(bytes<0>*)<sym> = t472;

    // 0x141d51982: or eax, edx
    *(bytes<0>*)<sym> = t473;

    // 0x141d51984: or r11d, ebx
    *(bytes<0>*)<sym> = t474;

    // 0x141d51987: neg r11d
    *(bytes<0>*)<sym> = t475;

    // 0x141d5198c: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = t476;

    // 0x141d51996: and edx, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x141d5199a: cmp r8d, r13d
    *(bytes<0>*)<sym> = t478;

    // 0x141d519a0: or ebx, edx
    *(bytes<0>*)<sym> = t479;

    // 0x141d519a2: add ebx, esi
    *(bytes<0>*)<sym> = t480;

    // 0x141d519a4: add eax, r10d
    *(bytes<0>*)<sym> = t481;

    // 0x141d519a7: sub eax, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x141d519bd: add eax, 0x229
    *(bytes<0>*)<sym> = t483;

    // 0x141d519f7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t484;
    *(uint8_t*)0x7fff001fee0e = t485;
    *(uint8_t*)0x7fff001fee0d = t486;
    *(uint8_t*)0x7fff001fee0c = t487;
    *(uint8_t*)0x7fff001fee0b = t488;
    *(uint8_t*)0x7fff001fee0a = t489;
    *(uint8_t*)0x7fff001fee09 = t490;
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
    *(uint8_t*)0x7fff001feda7 = 0xb0;
    *(uint8_t*)0x7fff001feda6 = 0xf;
    *(uint8_t*)0x7fff001feda5 = 0x82;
    *(uint8_t*)0x7fff001feda4 = 0xe5;
    *(uint8_t*)0x7fff001feda3 = 0xf1;
    *(uint8_t*)0x7fff001feda2 = 0x25;
    *(uint8_t*)0x7fff001feda1 = 0xd3;
    *(uint64_t*)0x7fff001feda0 = v7634;

    // 0x141d51c38: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0xf;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v7781;

    // 0x141d51c7e: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t491;
    *(uint8_t*)0x7fff001fee06 = t492;
    *(uint8_t*)0x7fff001fee05 = t493;
    *(uint8_t*)0x7fff001fee04 = t494;
    *(uint8_t*)0x7fff001fee03 = t495;
    *(uint8_t*)0x7fff001fee02 = t496;
    *(uint8_t*)0x7fff001fee01 = t497;
    *(uint64_t*)0x7fff001fee00 = v7877;

    // 0x141d51ca6: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v7937;

    // 0x141d51cdb: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x7;
    *(uint64_t*)0x7fff001fedf8 = v8005;

    // 0x141d51cfc: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t498;
    *(uint8_t*)0x7fff001fed96 = t499;
    *(uint8_t*)0x7fff001fed95 = t500;
    *(uint8_t*)0x7fff001fed94 = t501;
    *(uint8_t*)0x7fff001fed93 = t502;
    *(uint8_t*)0x7fff001fed92 = t503;
    *(uint8_t*)0x7fff001fed91 = t504;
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
    *(bytes<0>*)<sym> = t505;

    // 0x141d51d1d: and eax, 0x4e2f9
    *(bytes<0>*)<sym> = t506;

    // 0x141d51d22: add eax, eax
    *(bytes<0>*)<sym> = t507;

    // 0x141d51d29: lea edx, [rcx + r13]
    *(bytes<0>*)<sym> = t508;

    // 0x141d51d33: and edx, r12d
    *(bytes<0>*)<sym> = t509;

    // 0x141d51d36: neg eax
    *(bytes<0>*)<sym> = t510;

    // 0x141d51d38: lea ebx, [rax + r13]
    *(bytes<0>*)<sym> = t511;

    // 0x141d51d3c: add ebx, 0x14e2f9
    *(bytes<0>*)<sym> = t512;

    // 0x141d51d42: and ebx, r12d
    *(bytes<0>*)<sym> = t513;

    // 0x141d51d4c: and r8d, 0x3908f
    *(bytes<0>*)<sym> = t514;

    // 0x141d51d56: cmp edx, ecx
    *(bytes<0>*)<sym> = t515;

    // 0x141d51d5e: cmp ebx, edx
    *(bytes<0>*)<sym> = t516;

    // 0x141d51d63: mov esi, eax
    *(bytes<0>*)<sym> = t517;

    // 0x141d51d7d: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x35;
    *(uint64_t*)0x7fff001ff008 = v8232;

    // 0x141d51d88: add ecx, r11d
    *(bytes<0>*)<sym> = t518;

    // 0x141d51d8b: mov dword ptr [rbp - 0x60], r11d
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = t519;

    // 0x141d51d94: add eax, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x141d51d99: sub eax, r8d
    *(bytes<0>*)<sym> = t521;

    // 0x141d51d9c: sub eax, esi
    *(bytes<0>*)<sym> = t522;

    // 0x141d51daa: and r9d, r12d
    *(bytes<0>*)<sym> = t523;

    // 0x141d51dad: and edx, r12d
    *(bytes<0>*)<sym> = t524;

    // 0x141d51dbe: and r14d, 0xaceb7
    *(bytes<0>*)<sym> = t525;

    // 0x141d51dc7: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t526;

    // 0x141d51dd1: mov ecx, edi
    *(bytes<0>*)<sym> = t527;

    // 0x141d51dd3: and ecx, r11d
    *(bytes<0>*)<sym> = t528;

    // 0x141d51dde: cmp r9d, r11d
    *(bytes<0>*)<sym> = t529;

    // 0x141d51de5: or ecx, esi
    *(bytes<0>*)<sym> = t530;

    // 0x141d51dea: cmp edx, r9d
    *(bytes<0>*)<sym> = t531;

    // 0x141d51df3: add r8d, r15d
    *(bytes<0>*)<sym> = t532;

    // 0x141d51df6: mov dword ptr [rbp - 0x58], r15d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = v8225;

    // 0x141d51dfd: add ecx, eax
    *(bytes<0>*)<sym> = t533;

    // 0x141d51e0c: mov r9d, edx
    *(bytes<0>*)<sym> = t534;

    // 0x141d51e0f: and r9d, r15d
    *(bytes<0>*)<sym> = t535;

    // 0x141d51e12: or r9d, r11d
    *(bytes<0>*)<sym> = t536;

    // 0x141d51e1b: lea eax, [rcx + r15]
    *(bytes<0>*)<sym> = t537;

    // 0x141d51e21: and ebx, r12d
    *(bytes<0>*)<sym> = t538;

    // 0x141d51e24: sub eax, r14d
    *(bytes<0>*)<sym> = t539;

    // 0x141d51e27: sub eax, r9d
    *(bytes<0>*)<sym> = t540;

    // 0x141d51e2a: and r12d, eax
    *(bytes<0>*)<sym> = t541;

    // 0x141d51e3f: xor r13d, eax
    *(bytes<0>*)<sym> = t542;

    // 0x141d51e46: cmp ebx, r15d
    *(bytes<0>*)<sym> = t543;

    // 0x141d51e54: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t544;

    // 0x141d51e6c: add r9d, r14d
    *(bytes<0>*)<sym> = t545;

    // 0x141d51e6f: neg r9d
    *(bytes<0>*)<sym> = t546;

    // 0x141d51e72: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t547;

    // 0x141d51e7f: cmp r12d, ebx
    *(bytes<0>*)<sym> = t548;

    // 0x141d51e90: mov qword ptr [r15], rbx
    *(uint8_t*)0x7fff001fee47 = 0x96;
    *(uint8_t*)0x7fff001fee46 = 0x48;
    *(uint8_t*)0x7fff001fee45 = 0x65;
    *(uint8_t*)0x7fff001fee44 = 0x4b;
    *(uint8_t*)0x7fff001fee43 = 0x99;
    *(uint8_t*)0x7fff001fee42 = 0x14;
    *(uint8_t*)0x7fff001fee41 = 0xf;
    *(uint64_t*)0x7fff001fee40 = v8683;

    // 0x141d51e97: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t549;
    *(uint8_t*)0x7fff001fee4e = t550;
    *(uint8_t*)0x7fff001fee4d = t551;
    *(uint8_t*)0x7fff001fee4c = t552;
    *(uint8_t*)0x7fff001fee4b = t553;
    *(uint8_t*)0x7fff001fee4a = t554;
    *(uint8_t*)0x7fff001fee49 = t555;
    *(uint64_t*)0x7fff001fee48 = v8698;

    // 0x141d51ea2: mov qword ptr [r15 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0xb0;
    *(uint8_t*)0x7fff001fee76 = 0xf;
    *(uint8_t*)0x7fff001fee75 = 0x82;
    *(uint8_t*)0x7fff001fee74 = 0xe5;
    *(uint8_t*)0x7fff001fee73 = 0xf1;
    *(uint8_t*)0x7fff001fee72 = 0x25;
    *(uint8_t*)0x7fff001fee71 = 0xd3;
    *(uint64_t*)0x7fff001fee70 = v8711;

    // 0x141d51ead: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0xf;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v8724;

    // 0x141d51eb8: mov qword ptr [r15 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t556;
    *(uint8_t*)0x7fff001fef3e = t557;
    *(uint8_t*)0x7fff001fef3d = t558;
    *(uint8_t*)0x7fff001fef3c = t559;
    *(uint8_t*)0x7fff001fef3b = t560;
    *(uint8_t*)0x7fff001fef3a = t561;
    *(uint8_t*)0x7fff001fef39 = t562;
    *(uint64_t*)0x7fff001fef38 = v8737;

    // 0x141d51ec3: mov qword ptr [r15 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf0;
    *(uint64_t*)0x7fff001fef60 = v8750;

    // 0x141d51ed1: movzx eax, dl
    *(bytes<0>*)<sym> = t563;
    *(bytes<0>*)<sym> = t564;

    // 0x141d51f35: mov qword ptr [r15 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x7;
    *(uint64_t*)0x7fff001fefb0 = v8929;

    // 0x141d51fbc: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9070;

    // 0x141d51fd7: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9099;

    // 0x1403ceab5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xea;
    *(uint64_t*)0x7fff001fee38 = 0x1403ceaba;

    // 0x1403ceac2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xea;
    *(uint64_t*)0x7fff001feff8 = 0x1403ceac6;

    // 0x14002358c: push r14
    *(uint8_t*)0x7fff001feff7 = t565;
    *(uint8_t*)0x7fff001feff6 = t566;
    *(uint8_t*)0x7fff001feff5 = t567;
    *(uint8_t*)0x7fff001feff4 = t568;
    *(uint8_t*)0x7fff001feff3 = t569;
    *(uint8_t*)0x7fff001feff2 = t570;
    *(uint8_t*)0x7fff001feff1 = t571;
    *(uint64_t*)0x7fff001feff0 = v9372;

    // 0x14002358e: push rsi
    *(uint8_t*)0x7fff001fefef = t572;
    *(uint8_t*)0x7fff001fefee = t573;
    *(uint8_t*)0x7fff001fefed = t574;
    *(uint8_t*)0x7fff001fefec = t575;
    *(uint8_t*)0x7fff001fefeb = t576;
    *(uint8_t*)0x7fff001fefea = t577;
    *(uint8_t*)0x7fff001fefe9 = t578;
    *(uint64_t*)0x7fff001fefe8 = v9380;

    // 0x14002358f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t579;
    *(uint8_t*)0x7fff001fefe6 = t580;
    *(uint8_t*)0x7fff001fefe5 = t581;
    *(uint8_t*)0x7fff001fefe4 = t582;
    *(uint8_t*)0x7fff001fefe3 = t583;
    *(uint8_t*)0x7fff001fefe2 = t584;
    *(uint8_t*)0x7fff001fefe1 = t585;
    *(uint64_t*)0x7fff001fefe0 = v9412;

    // 0x140023590: push rbx
    *(uint8_t*)0x7fff001fefdf = t586;
    *(uint8_t*)0x7fff001fefde = t587;
    *(uint8_t*)0x7fff001fefdd = t588;
    *(uint8_t*)0x7fff001fefdc = t589;
    *(uint8_t*)0x7fff001fefdb = t590;
    *(uint8_t*)0x7fff001fefda = t591;
    *(uint8_t*)0x7fff001fefd9 = t592;
    *(uint64_t*)0x7fff001fefd8 = v9410;

    // 0x1400235d8: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff06f = 0xb0;
    *(uint8_t*)0x7fff001ff06e = 0xf;
    *(uint8_t*)0x7fff001ff06d = 0x82;
    *(uint8_t*)0x7fff001ff06c = 0xe5;
    *(uint8_t*)0x7fff001ff06b = 0xf1;
    *(uint8_t*)0x7fff001ff06a = 0x25;
    *(uint8_t*)0x7fff001ff069 = 0xd3;
    *(uint64_t*)0x7fff001ff068 = v9366;

    // 0x140023613: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x36;
    *(uint64_t*)0x7fff001fefa8 = 0x140023615;

    // 0x450f4939c4acd1fa: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t593;
    *(uint8_t*)0x450f4939c4acd1fa = t593;

    // 0x450f4939c4acd1fc: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t594;
    *(uint8_t*)0x450f4939c4acd1fa = t594;

    // 0x450f4939c4acd1fe: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t595;
    *(uint8_t*)0x450f4939c4acd1fa = t595;

    // 0x450f4939c4acd200: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t596;
    *(uint8_t*)0x450f4939c4acd1fa = t596;

    // 0x450f4939c4acd202: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t597;
    *(uint8_t*)0x450f4939c4acd1fa = t597;

    // 0x450f4939c4acd204: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t598;
    *(uint8_t*)0x450f4939c4acd1fa = t598;

    // 0x450f4939c4acd206: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t599;
    *(uint8_t*)0x450f4939c4acd1fa = t599;

    // 0x450f4939c4acd208: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t600;
    *(uint8_t*)0x450f4939c4acd1fa = t600;

    // 0x450f4939c4acd20a: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t601;
    *(uint8_t*)0x450f4939c4acd1fa = t601;

    // 0x450f4939c4acd20c: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t602;
    *(uint8_t*)0x450f4939c4acd1fa = t602;

    // 0x450f4939c4acd20e: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t603;
    *(uint8_t*)0x450f4939c4acd1fa = t603;

    // 0x450f4939c4acd210: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t604;
    *(uint8_t*)0x450f4939c4acd1fa = t604;

    // 0x450f4939c4acd212: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t605;
    *(uint8_t*)0x450f4939c4acd1fa = t605;

    // 0x450f4939c4acd214: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t606;
    *(uint8_t*)0x450f4939c4acd1fa = t606;

    // 0x450f4939c4acd216: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t607;
    *(uint8_t*)0x450f4939c4acd1fa = t607;

    // 0x450f4939c4acd218: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t608;
    *(uint8_t*)0x450f4939c4acd1fa = t608;

    // 0x450f4939c4acd21a: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t609;
    *(uint8_t*)0x450f4939c4acd1fa = t609;

    // 0x450f4939c4acd21c: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t610;
    *(uint8_t*)0x450f4939c4acd1fa = t610;

    // 0x450f4939c4acd21e: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t611;
    *(uint8_t*)0x450f4939c4acd1fa = t611;

    // 0x450f4939c4acd220: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t612;
    *(uint8_t*)0x450f4939c4acd1fa = t612;

    // 0x450f4939c4acd222: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t613;
    *(uint8_t*)0x450f4939c4acd1fa = t613;

    // 0x450f4939c4acd224: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t614;
    *(uint8_t*)0x450f4939c4acd1fa = t614;

    // 0x450f4939c4acd226: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t615;
    *(uint8_t*)0x450f4939c4acd1fa = t615;

    // 0x450f4939c4acd228: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t616;
    *(uint8_t*)0x450f4939c4acd1fa = t616;

    // 0x450f4939c4acd22a: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t617;
    *(uint8_t*)0x450f4939c4acd1fa = t617;

    // 0x450f4939c4acd22c: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t618;
    *(uint8_t*)0x450f4939c4acd1fa = t618;

    // 0x450f4939c4acd22e: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t619;
    *(uint8_t*)0x450f4939c4acd1fa = t619;

    // 0x450f4939c4acd230: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t620;
    *(uint8_t*)0x450f4939c4acd1fa = t620;

    // 0x450f4939c4acd232: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t621;
    *(uint8_t*)0x450f4939c4acd1fa = t621;

    // 0x450f4939c4acd234: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t622;
    *(uint8_t*)0x450f4939c4acd1fa = t622;

    // 0x450f4939c4acd236: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t623;
    *(uint8_t*)0x450f4939c4acd1fa = t623;

    // 0x450f4939c4acd238: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t624;
    *(uint8_t*)0x450f4939c4acd1fa = t624;

    // 0x450f4939c4acd23a: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t625;
    *(uint8_t*)0x450f4939c4acd1fa = t625;

    // 0x450f4939c4acd23c: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t626;
    *(uint8_t*)0x450f4939c4acd1fa = t626;

    // 0x450f4939c4acd23e: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t627;
    *(uint8_t*)0x450f4939c4acd1fa = t627;

    // 0x450f4939c4acd240: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t628;
    *(uint8_t*)0x450f4939c4acd1fa = t628;

    // 0x450f4939c4acd242: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t629;
    *(uint8_t*)0x450f4939c4acd1fa = t629;

    // 0x450f4939c4acd244: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t630;
    *(uint8_t*)0x450f4939c4acd1fa = t630;

    // 0x450f4939c4acd246: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t631;
    *(uint8_t*)0x450f4939c4acd1fa = t631;

    // 0x450f4939c4acd248: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t632;
    *(uint8_t*)0x450f4939c4acd1fa = t632;

    // 0x450f4939c4acd24a: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t633;
    *(uint8_t*)0x450f4939c4acd1fa = t633;

    // 0x450f4939c4acd24c: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t634;
    *(uint8_t*)0x450f4939c4acd1fa = t634;

    // 0x450f4939c4acd24e: add byte ptr [rax], al
    *(uint8_t*)0x450f4939c4acd1fa = t635;
    *(uint8_t*)0x450f4939c4acd1fa = t635;
```
