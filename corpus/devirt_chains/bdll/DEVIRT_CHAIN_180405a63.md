# Devirtualized pseudocode — chain bdll_180405a63

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180405a63` |
| seed | `0x1cfab8cd4d6678c1` |
| insns_emulated | `4000` |
| expected_insns | `1387` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb86b692da1ac5862` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1322 |
| raw mem_writes | 6676 |
| stmts after lifting | 3096 |
| constant-only writes before fold | 1776 |
| constant-only writes after fold  | 1776 |
| byte-stores coalesced | 166 |
| stmts killed by DCE | 1015 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xff28137e8d481730
   rdx = 0x7fd7dfe2210d3d2e
   r12 = 0x0
   r13 = 0x7fff001ff230
   rsp = 0x7fff001fef68
   rip = 0xb86b692da1ac5864
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = (v3055 + v2059)
    t3 = (v3080 + v2055)
    t4 = (v3387 + v3494)
    t5 = (v3545 & v3532)
    t6 = (0x1c + v3307)
    t7 = (v3565 & v3532)
    t8 = (v3574 >> 0x27)
    t9 = zext<?>(v3602)
   t10 = (v3603 << 0x27)
   t11 = (v3611 | v3567)
   t12 = zext<?>(v3625)
   t13 = concat(extract<63:8>(v3626), 0x1)
   t14 = (v2946 - v3618)
   t15 = (0x20 + v4075)
   t16 = (v4077 & v4079)
   t17 = zext<?>(v4107)
   t18 = (v4108 << 0x27)
   t19 = (v4116 | v4081)
   t20 = (v4144 + v4123)
   t21 = (v4175 - v4171)
   t22 = (v4191 + v4171)
   t23 = (v4199 + v4207)
   t24 = (v4250 - v4123)
   t25 = (v6214 ^ v6210)
   t26 = (v6216 * v6210)
   t27 = (v6227 >> 0x3c)
   t28 = (v6236 >> 0x20)
   t29 = (v6238 >> (zext<64>(extract<7:0>(v6229)) & 0x3f))
   t30 = (v6245 ^ v6223)
   t31 = (v6261 ^ v6259)
   t32 = (v6265 * v6259)
   t33 = (v6276 >> 0x3c)
   t34 = (v6285 >> 0x20)
   t35 = (v6287 >> (zext<64>(extract<7:0>(v6278)) & 0x3f))
   t36 = (v6252 * v6210)
   t37 = (v6294 ^ v6272)
   t38 = (v6305 * v6259)
   t39 = (v6301 ^ v6312)
   t40 = (v6383 ^ v6376)
   t41 = concat(0x0, ((v6397 == 1) ? 0x1 : 0x0))
   t42 = (v6421 ^ v6419)
   t43 = (v6423 * v6419)
   t44 = (v6434 >> 0x3c)
   t45 = (v6443 >> 0x20)
   t46 = (v6445 >> (zext<64>(extract<7:0>(v6436)) & 0x3f))
   t47 = (v6452 ^ v6430)
   t48 = (v6459 * v6419)
   t49 = (v6466 ^ v6312)
   t50 = (v6477 ^ v6470)
   t51 = concat(0x0, ((v6484 == 1) ? 0x1 : 0x0))
   t52 = (v6505 ^ v6503)
   t53 = (v6507 * v6503)
   t54 = (v6518 >> 0x3c)
   t55 = (v6527 >> 0x20)
   t56 = (v6529 >> (zext<64>(extract<7:0>(v6520)) & 0x3f))
   t57 = (v6536 ^ v6514)
   t58 = (v6543 * v6503)
   t59 = concat(0x0, (((v6397 == 1) ? 0x1 : 0x0) & ((v6484 == 1) ? 0x1 : 0x0)))
   t60 = concat(0x0, ((((v6397 == 1) ? 0x1 : 0x0) & ((v6484 == 1) ? 0x1 : 0x0)) & 0x1))
   t61 = (v6550 ^ v6312)
   t62 = (v6575 ^ v6568)
   t63 = concat(0x0, ((v6589 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v6604)
   t65 = (v6616 ^ v6614)
   t66 = (v6618 * v6614)
   t67 = (v6629 >> 0x3c)
   t68 = (v6638 >> 0x20)
   t69 = (v6640 >> (zext<64>(extract<7:0>(v6631)) & 0x3f))
   t70 = (v6647 ^ v6625)
   t71 = (v6654 * v6614)
   t72 = (v6661 ^ v6312)
   t73 = (v6691 - v6683)
   t74 = (v6701 + v6693)
   t75 = zext<?>(v6712)
   t76 = zext<?>(v6715)
   t77 = (v6703 * v6723)
   t78 = (v6778 + v6683)
   t79 = -(v6852)
   t80 = (v6862 - v6782)
   t81 = concat(extract<63:8>(v6263), 0x0)
   t82 = (v7202 - v6872)
   t83 = (v7214 + v7204)
   t84 = (v6854 - v7234)
   t85 = (v7250 + v7242)
   t86 = (v7264 ^ v7260)
   t87 = (v7266 * v7260)
   t88 = (v7277 >> 0x3c)
   t89 = (v7286 >> 0x20)
   t90 = (v7288 >> (zext<64>(extract<7:0>(v7279)) & 0x3f))
   t91 = (v7304 ^ v7302)
   t92 = (v7306 * v7302)
   t93 = (v7317 >> 0x3c)
   t94 = (v7326 >> 0x20)
   t95 = (v7328 >> (zext<64>(extract<7:0>(v7319)) & 0x3f))
   t96 = (v7295 ^ v7273)
   t97 = (v7342 * v7260)
   t98 = (v7335 ^ v7313)
   t99 = (v7353 * v7302)
  t100 = (v7349 ^ v7360)
  t101 = concat(0x92b2eb1ce7115b, ((v7407 == 0) ? 0x1 : 0x0))
  t102 = (v7413 ^ v7411)
  t103 = (v7415 * v7411)
  t104 = (v7426 >> 0x3c)
  t105 = (v7435 >> 0x20)
  t106 = (v7437 >> (zext<64>(extract<7:0>(v7428)) & 0x3f))
  t107 = (v7444 ^ v7422)
  t108 = (v7451 * v7411)
  t109 = (v7458 ^ v7360)
  t110 = concat(0x88ef130c9c985, ((v7477 == 0) ? 0x1 : 0x0))
  t111 = (v7262 ^ v7485)
  t112 = (v7487 * v7485)
  t113 = (v7498 >> 0x3c)
  t114 = (v7507 >> 0x20)
  t115 = (v7509 >> (zext<64>(extract<7:0>(v7500)) & 0x3f))
  t116 = (v7516 ^ v7494)
  t117 = (v7523 * v7485)
  t118 = (v7530 ^ v7360)
  t119 = concat(0x88ef130c9c985, (((v7477 == 0) ? 0x1 : 0x0) | ((v7407 == 0) ? 0x1 : 0x0)))
  t120 = concat(0xcc73491976ccb2, ((v7556 == 0) ? 0x1 : 0x0))
  t121 = concat(0x88ef130c9c985, ((((v7477 == 0) ? 0x1 : 0x0) | ((v7407 == 0) ? 0x1 : 0x0)) | ((v7556 == 0) ? 0x1 : 0x0)))
  t122 = zext<?>(v7568)
  t123 = zext<?>(v7571)
  t124 = zext<?>(v7621)
  t125 = zext<?>(v7629)
  t126 = (v7655 - v7388)
  t127 = (v7665 + v7673)
  t128 = (v6782 + v3164)
  t129 = (v7689 + v7234)
  t130 = (v7697 + v7388)
  t131 = (v7713 + v7705)
  t132 = (v7681 * v7630)
  t133 = (v7715 + v7734)
  t134 = (v7763 + v3059)
  t135 = (v7807 | v6716)
  t136 = (v7841 | v7630)
  t137 = (v7765 * v7848)
  t138 = (v7783 + v7866)
  t139 = (v7889 - v7891)
  t140 = (v7893 * v7630)
  t141 = (v7901 + v7891)
  t142 = concat(0xcc73491976ccb2, (((v7556 == 0) ? 0x1 : 0x0) | ((v7407 == 0) ? 0x1 : 0x0)))
  t143 = concat(0xcc73491976ccb2, ((((v7556 == 0) ? 0x1 : 0x0) | ((v7407 == 0) ? 0x1 : 0x0)) | ((v7477 == 0) ? 0x1 : 0x0)))
  t144 = concat(0xcc73491976ccb2, (((((v7556 == 0) ? 0x1 : 0x0) | ((v7407 == 0) ? 0x1 : 0x0)) | ((v7477 == 0) ? 0x1 : 0x0)) & 0x1))
  t145 = zext<?>(v8079)
  t146 = concat(extract<63:8>(v8080), (((v6589 == 1) ? 0x1 : 0x0) & ((v6484 == 1) ? 0x1 : 0x0)))
  t147 = concat(extract<63:8>(v8080), ((((v6589 == 1) ? 0x1 : 0x0) & ((v6484 == 1) ? 0x1 : 0x0)) & 0x1))
  t148 = zext<?>(v8097)
  t149 = zext<?>(v8100)
  t150 = zext<?>(v8103)
  t151 = zext<?>(v8111)
  t152 = concat(0x0, (0x1 & (((((v7556 == 0) ? 0x1 : 0x0) | ((v7407 == 0) ? 0x1 : 0x0)) | ((v7477 == 0) ? 0x1 : 0x0)) & 0x1)))
  t153 = concat(0x0, (0x1 & (0x1 & (((((v7556 == 0) ? 0x1 : 0x0) | ((v7407 == 0) ? 0x1 : 0x0)) | ((v7477 == 0) ? 0x1 : 0x0)) & 0x1))))
  t154 = zext<?>(v8147)
  t155 = zext<?>(v8150)
  t156 = zext<?>(v8158)
  t157 = -(v8335)
  t158 = zext<?>(v8349)
  t159 = concat(extract<63:8>(v8345), 0x1)
  t160 = (v8393 * v8337)
  t161 = (v8400 + v8335)
  t162 = (v8412 | v6392)
  t163 = concat(extract<63:8>(v8337), 0x0)
  t164 = (v8414 | v6584)
  t165 = concat(extract<63:8>(v8476), ((v8446 == 0) ? 0x1 : 0x0))
  t166 = concat(extract<63:8>(v8476), (((v8446 == 0) ? 0x1 : 0x0) & 0x74))
  t167 = zext<?>(v8571)
  t168 = (v8574 | v8572)
  t169 = (v8585 * v8578)
  t170 = (v8562 - v8587)
  t171 = (v8587 + v3461)
  t172 = (v8607 + v8599)
  t173 = (v8591 * v8391)
  t174 = (v8609 + v8617)
  t175 = (v8578 | v8391)
  t176 = (v8647 * v8640)
  t177 = (v8653 + v8649)
  t178 = (v8678 + v3097)
  t179 = (v8680 * v7848)
  t180 = (v8700 + v8688)
  t181 = (v8745 | v7814)
  t182 = (v8752 | v8391)
  t183 = (v8768 * v8766)
  t184 = (v8774 + v8770)
  t185 = (v8776 * v3268)
  t186 = (v8801 | v8572)
  t187 = (v8815 - v8817)
  t188 = (v8808 * v8819)
  t189 = (v8837 - v8817)
  t190 = (v8817 + v8827)
  t191 = (v8839 - v8827)
  t192 = (v8833 - v8847)
  t193 = (v8847 + v8871)
  t194 = (v8855 - v8871)
  t195 = (v8883 * v8391)
  t196 = (v8891 + v8875)
  t197 = (v9094 * v9067)
  t198 = extract<127:64>((zext<?>(v9094) * 0x7f168b43948cc882))
  t199 = (v9096 + v9036)
  t200 = ((v9105 + v9053) + zext<?>(v9115))
  t201 = (v9129 + v9113)
  t202 = ((v9139 + v9121) + zext<?>(v9133))
  t203 = (v9233 | v8895)
  t204 = (v9293 + v9285)
  t205 = (v9295 * v9203)
  t206 = (v9325 - v9307)
  t207 = (v9335 + v9327)
  t208 = (v9337 + v9347)
  t209 = (v9337 + v9345)
  t210 = (v9351 - v9361)
  t211 = (v9361 + v9307)
  t212 = (v9393 - v9385)
  t213 = (v9385 + v9267)
  t214 = (v9411 + v9403)
  t215 = (v9413 + v9421)
  t216 = (v9504 * v6716)
  t217 = (v9494 - v9512)
  t218 = (v9532 + v9524)
  t219 = (v9524 - v9542)
  t220 = (v9746 + v9738)
  t221 = (v9768 + v9760)
  t222 = (v9760 - v9778)
  t223 = (v9790 + v9782)
  t224 = (v9792 * v7630)
  t225 = (v9812 + v9512)
  t226 = (v9820 + v9542)
  t227 = (v9836 + v9778)
  t228 = (v9844 + v9800)
  t229 = (v9860 + v9852)
  t230 = (v9862 + v7738)
  t231 = zext<?>(v9954)
  t232 = (v10097 * v10095)
  t233 = (v10103 >> 0x20)
  t234 = (v10112 >> 0x3c)
  t235 = (v10105 >> (zext<64>(extract<7:0>(v10114)) & 0x3f))
  t236 = (v10121 ^ v10099)
  t237 = (v10128 * v10095)
  t238 = (v10135 ^ v10093)
  t239 = (v10177 * v10139)
  t240 = (v10183 ^ v10179)
  t241 = (v10219 * v10139)
  t242 = (v10225 ^ v10221)
  t243 = (((v10253 | v10257) == 1) ? v10192 : v10243)
  t244 = (((~(v10263) & ~(v10267)) == 1) ? v10227 : v10259)
  t245 = (v10271 * v10139)
  t246 = (v10277 ^ v10093)
  t247 = (v10279 ^ v10273)
  t248 = (v10293 * v10139)
  t249 = (v10299 - v10295)
  t250 = extract<63:56>(v2059)
  t251 = extract<55:48>(v2059)
  t252 = extract<47:40>(v2059)
  t253 = extract<39:32>(v2059)
  t254 = extract<31:24>(v2059)
  t255 = extract<23:16>(v2059)
  t256 = extract<15:8>(v2059)
  t257 = extract<63:56>(v2050)
  t258 = extract<55:48>(v2050)
  t259 = extract<47:40>(v2050)
  t260 = extract<39:32>(v2050)
  t261 = extract<31:24>(v2050)
  t262 = extract<23:16>(v2050)
  t263 = extract<15:8>(v2050)
  t264 = extract<63:56>(v2056)
  t265 = extract<55:48>(v2056)
  t266 = extract<47:40>(v2056)
  t267 = extract<39:32>(v2056)
  t268 = extract<31:24>(v2056)
  t269 = extract<23:16>(v2056)
  t270 = extract<15:8>(v2056)
  t271 = extract<63:56>(v2048)
  t272 = extract<55:48>(v2048)
  t273 = extract<47:40>(v2048)
  t274 = extract<39:32>(v2048)
  t275 = extract<31:24>(v2048)
  t276 = extract<23:16>(v2048)
  t277 = extract<15:8>(v2048)
  t278 = extract<63:56>(v2049)
  t279 = extract<55:48>(v2049)
  t280 = extract<47:40>(v2049)
  t281 = extract<39:32>(v2049)
  t282 = extract<31:24>(v2049)
  t283 = extract<23:16>(v2049)
  t284 = extract<15:8>(v2049)
  t285 = extract<63:56>(v2055)
  t286 = extract<55:48>(v2055)
  t287 = extract<47:40>(v2055)
  t288 = extract<39:32>(v2055)
  t289 = extract<31:24>(v2055)
  t290 = extract<23:16>(v2055)
  t291 = extract<15:8>(v2055)
  t292 = extract<63:56>(v2054)
  t293 = extract<55:48>(v2054)
  t294 = extract<47:40>(v2054)
  t295 = extract<39:32>(v2054)
  t296 = extract<31:24>(v2054)
  t297 = extract<23:16>(v2054)
  t298 = extract<15:8>(v2054)
  t299 = extract<63:56>(v2051)
  t300 = extract<55:48>(v2051)
  t301 = extract<47:40>(v2051)
  t302 = extract<39:32>(v2051)
  t303 = extract<31:24>(v2051)
  t304 = extract<23:16>(v2051)
  t305 = extract<15:8>(v2051)
  t306 = extract<63:56>(v2247)
  t307 = extract<55:48>(v2247)
  t308 = extract<47:40>(v2247)
  t309 = extract<39:32>(v2247)
  t310 = extract<31:24>(v2247)
  t311 = extract<23:16>(v2247)
  t312 = extract<15:8>(v2247)
  t313 = extract<63:56>(v2058)
  t314 = extract<55:48>(v2058)
  t315 = extract<47:40>(v2058)
  t316 = extract<39:32>(v2058)
  t317 = extract<31:24>(v2058)
  t318 = extract<23:16>(v2058)
  t319 = extract<15:8>(v2058)
  t320 = extract<63:56>(v2053)
  t321 = extract<55:48>(v2053)
  t322 = extract<47:40>(v2053)
  t323 = extract<39:32>(v2053)
  t324 = extract<31:24>(v2053)
  t325 = extract<23:16>(v2053)
  t326 = extract<15:8>(v2053)
  t327 = extract<63:56>(v2057)
  t328 = extract<55:48>(v2057)
  t329 = extract<47:40>(v2057)
  t330 = extract<39:32>(v2057)
  t331 = extract<31:24>(v2057)
  t332 = extract<23:16>(v2057)
  t333 = extract<15:8>(v2057)
  t334 = extract<63:56>(v3059)
  t335 = extract<55:48>(v3059)
  t336 = extract<47:40>(v3059)
  t337 = extract<39:32>(v3059)
  t338 = extract<31:24>(v3059)
  t339 = extract<23:16>(v3059)
  t340 = extract<15:8>(v3059)
  t341 = extract<63:56>(v3097)
  t342 = extract<55:48>(v3097)
  t343 = extract<47:40>(v3097)
  t344 = extract<39:32>(v3097)
  t345 = extract<31:24>(v3097)
  t346 = extract<23:16>(v3097)
  t347 = extract<15:8>(v3097)
  t348 = extract<63:56>(v3177)
  t349 = extract<55:48>(v3177)
  t350 = extract<47:40>(v3177)
  t351 = extract<39:32>(v3177)
  t352 = extract<31:24>(v3177)
  t353 = extract<23:16>(v3177)
  t354 = extract<15:8>(v3177)
  t355 = extract<63:56>(v3242)
  t356 = extract<55:48>(v3242)
  t357 = extract<47:40>(v3242)
  t358 = extract<39:32>(v3242)
  t359 = extract<31:24>(v3242)
  t360 = extract<23:16>(v3242)
  t361 = extract<15:8>(v3242)
  t362 = extract<63:56>(v3268)
  t363 = extract<55:48>(v3268)
  t364 = extract<47:40>(v3268)
  t365 = extract<39:32>(v3268)
  t366 = extract<31:24>(v3268)
  t367 = extract<23:16>(v3268)
  t368 = extract<15:8>(v3268)
  t369 = extract<63:56>(v3281)
  t370 = extract<55:48>(v3281)
  t371 = extract<47:40>(v3281)
  t372 = extract<39:32>(v3281)
  t373 = extract<31:24>(v3281)
  t374 = extract<23:16>(v3281)
  t375 = extract<15:8>(v3281)
  t376 = extract<63:56>(v3294)
  t377 = extract<55:48>(v3294)
  t378 = extract<47:40>(v3294)
  t379 = extract<39:32>(v3294)
  t380 = extract<31:24>(v3294)
  t381 = extract<23:16>(v3294)
  t382 = extract<15:8>(v3294)
  t383 = extract<63:56>(v3513)
  t384 = extract<55:48>(v3513)
  t385 = extract<47:40>(v3513)
  t386 = extract<39:32>(v3513)
  t387 = extract<31:24>(v3513)
  t388 = extract<23:16>(v3513)
  t389 = extract<15:8>(v3513)
  t390 = extract<63:56>(v3307)
  t391 = extract<55:48>(v3307)
  t392 = extract<47:40>(v3307)
  t393 = extract<39:32>(v3307)
  t394 = extract<31:24>(v3307)
  t395 = extract<23:16>(v3307)
  t396 = extract<15:8>(v3307)
  t397 = extract<63:56>(v3547)
  t398 = extract<55:48>(v3547)
  t399 = extract<47:40>(v3547)
  t400 = extract<39:32>(v3547)
  t401 = extract<31:24>(v3547)
  t402 = extract<23:16>(v3547)
  t403 = extract<15:8>(v3547)
  t404 = extract<63:56>(v3576)
  t405 = extract<55:48>(v3576)
  t406 = extract<47:40>(v3576)
  t407 = extract<39:32>(v3576)
  t408 = extract<31:24>(v3576)
  t409 = extract<23:16>(v3576)
  t410 = extract<15:8>(v3576)
  t411 = (v3567 - v3547)
  t412 = (extract<31:0>(v3576) + zext<?>(v3596))
  t413 = extract<31:0>(v2885)
  t414 = extract<63:56>(v3656)
  t415 = extract<55:48>(v3656)
  t416 = extract<47:40>(v3656)
  t417 = extract<39:32>(v3656)
  t418 = extract<31:24>(v3656)
  t419 = extract<23:16>(v3656)
  t420 = extract<15:8>(v3656)
  t421 = (v4081 - v3547)
  t422 = (extract<31:0>(v4105) + zext<?>(v4099))
  t423 = extract<63:56>(v4123)
  t424 = extract<55:48>(v4123)
  t425 = extract<47:40>(v4123)
  t426 = extract<39:32>(v4123)
  t427 = extract<31:24>(v4123)
  t428 = extract<23:16>(v4123)
  t429 = extract<15:8>(v4123)
  t430 = extract<7:0>(v4663)
  t431 = extract<63:56>(v6392)
  t432 = extract<55:48>(v6392)
  t433 = extract<47:40>(v6392)
  t434 = extract<39:32>(v6392)
  t435 = extract<31:24>(v6392)
  t436 = extract<23:16>(v6392)
  t437 = extract<15:8>(v6392)
  t438 = ((v6397 == 1) ? 0x1 : 0x0)
  t439 = extract<31:0>(v6410)
  t440 = extract<63:56>(v6479)
  t441 = extract<55:48>(v6479)
  t442 = extract<47:40>(v6479)
  t443 = extract<39:32>(v6479)
  t444 = extract<31:24>(v6479)
  t445 = extract<23:16>(v6479)
  t446 = extract<15:8>(v6479)
  t447 = ((v6484 == 1) ? 0x1 : 0x0)
  t448 = extract<63:56>(v6584)
  t449 = extract<55:48>(v6584)
  t450 = extract<47:40>(v6584)
  t451 = extract<39:32>(v6584)
  t452 = extract<31:24>(v6584)
  t453 = extract<23:16>(v6584)
  t454 = extract<15:8>(v6584)
  t455 = extract<31:0>(v6602)
  t456 = ((v6589 == 1) ? 0x1 : 0x0)
  t457 = extract<63:56>(v6665)
  t458 = extract<55:48>(v6665)
  t459 = extract<47:40>(v6665)
  t460 = extract<39:32>(v6665)
  t461 = extract<31:24>(v6665)
  t462 = extract<23:16>(v6665)
  t463 = extract<15:8>(v6665)
  t464 = ((((v6397 == 1) ? 0x1 : 0x0) & ((v6484 == 1) ? 0x1 : 0x0)) & 0x1)
  t465 = zext<?>(v6711)
  t466 = (v6712 & v6604)
  t467 = extract<63:56>(v6716)
  t468 = extract<55:48>(v6716)
  t469 = extract<47:40>(v6716)
  t470 = extract<39:32>(v6716)
  t471 = extract<31:24>(v6715)
  t472 = extract<23:16>(v6715)
  t473 = extract<15:8>(v6715)
  t474 = (v7392 - v7399)
  t475 = (v7462 - v7469)
  t476 = ((v7477 == 0) ? 0x1 : 0x0)
  t477 = (v7534 - v7548)
  t478 = ((((v7477 == 0) ? 0x1 : 0x0) | ((v7407 == 0) ? 0x1 : 0x0)) | ((v7556 == 0) ? 0x1 : 0x0))
  t479 = zext<?>(v7567)
  t480 = (v7568 & 0x1)
  t481 = (v7571 & 0x1)
  t482 = (v7621 & 0x1)
  t483 = extract<63:56>(v7630)
  t484 = extract<55:48>(v7630)
  t485 = extract<47:40>(v7630)
  t486 = extract<39:32>(v7630)
  t487 = extract<31:24>(v7629)
  t488 = extract<23:16>(v7629)
  t489 = extract<15:8>(v7629)
  t490 = extract<63:56>(v7738)
  t491 = extract<55:48>(v7738)
  t492 = extract<47:40>(v7738)
  t493 = extract<39:32>(v7738)
  t494 = extract<31:24>(v7738)
  t495 = extract<23:16>(v7738)
  t496 = extract<15:8>(v7738)
  t497 = extract<63:56>(v7814)
  t498 = extract<55:48>(v7814)
  t499 = extract<47:40>(v7814)
  t500 = extract<39:32>(v7814)
  t501 = extract<31:24>(v7814)
  t502 = extract<23:16>(v7814)
  t503 = extract<15:8>(v7814)
  t504 = extract<63:56>(v7848)
  t505 = extract<55:48>(v7848)
  t506 = extract<47:40>(v7848)
  t507 = extract<39:32>(v7848)
  t508 = extract<31:24>(v7848)
  t509 = extract<23:16>(v7848)
  t510 = extract<15:8>(v7848)
  t511 = extract<63:56>(v7870)
  t512 = extract<55:48>(v7870)
  t513 = extract<47:40>(v7870)
  t514 = extract<39:32>(v7870)
  t515 = extract<31:24>(v7870)
  t516 = extract<23:16>(v7870)
  t517 = extract<15:8>(v7870)
  t518 = extract<63:56>(v7905)
  t519 = extract<55:48>(v7905)
  t520 = extract<47:40>(v7905)
  t521 = extract<39:32>(v7905)
  t522 = extract<31:24>(v7905)
  t523 = extract<23:16>(v7905)
  t524 = extract<15:8>(v7905)
  t525 = ((((v6589 == 1) ? 0x1 : 0x0) & ((v6484 == 1) ? 0x1 : 0x0)) & 0x1)
  t526 = zext<?>(v8096)
  t527 = (v8100 & v8097)
  t528 = (v8103 | 0x1)
  t529 = (0x1 & (0x1 & (((((v7556 == 0) ? 0x1 : 0x0) | ((v7407 == 0) ? 0x1 : 0x0)) | ((v7477 == 0) ? 0x1 : 0x0)) & 0x1)))
  t530 = zext<?>(v8146)
  t531 = (v8147 & 0x1)
  t532 = (v8150 | v8111)
  t533 = (v6715 | 0x1)
  t534 = extract<63:56>(v8450)
  t535 = extract<55:48>(v8450)
  t536 = extract<47:40>(v8450)
  t537 = extract<39:32>(v8450)
  t538 = extract<31:24>(v8450)
  t539 = extract<23:16>(v8450)
  t540 = extract<15:8>(v8450)
  t541 = extract<63:56>(v8463)
  t542 = extract<55:48>(v8463)
  t543 = extract<47:40>(v8463)
  t544 = extract<39:32>(v8463)
  t545 = extract<31:24>(v8463)
  t546 = extract<23:16>(v8463)
  t547 = extract<15:8>(v8463)
  t548 = extract<63:56>(v8476)
  t549 = extract<55:48>(v8476)
  t550 = extract<47:40>(v8476)
  t551 = extract<39:32>(v8476)
  t552 = extract<31:24>(v8476)
  t553 = extract<23:16>(v8476)
  t554 = extract<15:8>(v8476)
  t555 = extract<63:56>(v8404)
  t556 = extract<55:48>(v8404)
  t557 = extract<47:40>(v8404)
  t558 = extract<39:32>(v8404)
  t559 = extract<31:24>(v8404)
  t560 = extract<23:16>(v8404)
  t561 = extract<15:8>(v8404)
  t562 = (((v8446 == 0) ? 0x1 : 0x0) & 0x74)
  t563 = zext<?>(v8570)
  t564 = extract<63:56>(v8621)
  t565 = extract<55:48>(v8621)
  t566 = extract<47:40>(v8621)
  t567 = extract<39:32>(v8621)
  t568 = extract<31:24>(v8621)
  t569 = extract<23:16>(v8621)
  t570 = extract<15:8>(v8621)
  t571 = extract<63:56>(v8708)
  t572 = extract<55:48>(v8708)
  t573 = extract<47:40>(v8708)
  t574 = extract<39:32>(v8708)
  t575 = extract<31:24>(v8708)
  t576 = extract<23:16>(v8708)
  t577 = extract<15:8>(v8708)
  t578 = extract<63:56>(v8784)
  t579 = extract<55:48>(v8784)
  t580 = extract<47:40>(v8784)
  t581 = extract<39:32>(v8784)
  t582 = extract<31:24>(v8784)
  t583 = extract<23:16>(v8784)
  t584 = extract<15:8>(v8784)
  t585 = extract<63:56>(v8897)
  t586 = extract<55:48>(v8897)
  t587 = extract<47:40>(v8897)
  t588 = extract<39:32>(v8897)
  t589 = extract<31:24>(v8897)
  t590 = extract<23:16>(v8897)
  t591 = extract<15:8>(v8897)
  t592 = extract<63:56>(v9141)
  t593 = extract<55:48>(v9141)
  t594 = extract<47:40>(v9141)
  t595 = extract<39:32>(v9141)
  t596 = extract<31:24>(v9141)
  t597 = extract<23:16>(v9141)
  t598 = extract<15:8>(v9141)
  t599 = extract<63:56>(v9131)
  t600 = extract<55:48>(v9131)
  t601 = extract<47:40>(v9131)
  t602 = extract<39:32>(v9131)
  t603 = extract<31:24>(v9131)
  t604 = extract<23:16>(v9131)
  t605 = extract<15:8>(v9131)
  t606 = extract<63:56>(v9425)
  t607 = extract<55:48>(v9425)
  t608 = extract<47:40>(v9425)
  t609 = extract<39:32>(v9425)
  t610 = extract<31:24>(v9425)
  t611 = extract<23:16>(v9425)
  t612 = extract<15:8>(v9425)
  t613 = concat(v9150, v9151, v9152, v9153, v9154, v9155, v9156, v9157, v9161, v9162, v9163, v9164, v9165, v9166, v9167, v9168)
  t614 = extract<63:56>(v9926)
  t615 = extract<55:48>(v9926)
  t616 = extract<47:40>(v9926)
  t617 = extract<39:32>(v9926)
  t618 = extract<31:24>(v9926)
  t619 = extract<23:16>(v9926)
  t620 = extract<15:8>(v9926)
  t621 = extract<63:56>(v9930)
  t622 = extract<55:48>(v9930)
  t623 = extract<47:40>(v9930)
  t624 = extract<39:32>(v9930)
  t625 = extract<31:24>(v9930)
  t626 = extract<23:16>(v9930)
  t627 = extract<15:8>(v9930)
  t628 = extract<63:56>(v9950)
  t629 = extract<55:48>(v9950)
  t630 = extract<47:40>(v9950)
  t631 = extract<39:32>(v9950)
  t632 = extract<31:24>(v9950)
  t633 = extract<23:16>(v9950)
  t634 = extract<15:8>(v9950)
  t635 = extract<63:56>(v9946)
  t636 = extract<55:48>(v9946)
  t637 = extract<47:40>(v9946)
  t638 = extract<39:32>(v9946)
  t639 = extract<31:24>(v9946)
  t640 = extract<23:16>(v9946)
  t641 = extract<15:8>(v9946)
  t642 = extract<63:56>(v9904)
  t643 = extract<55:48>(v9904)
  t644 = extract<47:40>(v9904)
  t645 = extract<39:32>(v9904)
  t646 = extract<31:24>(v9904)
  t647 = extract<23:16>(v9904)
  t648 = extract<15:8>(v9904)
  t649 = extract<63:56>(v9961)
  t650 = extract<55:48>(v9961)
  t651 = extract<47:40>(v9961)
  t652 = extract<39:32>(v9961)
  t653 = extract<31:24>(v9961)
  t654 = extract<23:16>(v9961)
  t655 = extract<15:8>(v9961)
  t656 = extract<63:56>(v9938)
  t657 = extract<55:48>(v9938)
  t658 = extract<47:40>(v9938)
  t659 = extract<39:32>(v9938)
  t660 = extract<31:24>(v9938)
  t661 = extract<23:16>(v9938)
  t662 = extract<15:8>(v9938)
  t663 = extract<63:56>(v10091)
  t664 = extract<55:48>(v10091)
  t665 = extract<47:40>(v10091)
  t666 = extract<39:32>(v10091)
  t667 = extract<31:24>(v10091)
  t668 = extract<23:16>(v10091)
  t669 = extract<15:8>(v10091)
  t670 = -(v10192)
  t671 = -(v10236)
  t672 = extract<7:0>(v10295)
  t673 = (0x2 * extract<7:0>(v10295))
  t674 = (0x3 * extract<7:0>(v10295))
  t675 = (0x4 * extract<7:0>(v10295))
  t676 = (0x5 * extract<7:0>(v10295))
  t677 = (0x6 * extract<7:0>(v10295))
  t678 = (0x7 * extract<7:0>(v10295))
  t679 = (0x8 * extract<7:0>(v10295))
  t680 = (0x9 * extract<7:0>(v10295))
  t681 = (0xa * extract<7:0>(v10295))
  t682 = (0xb * extract<7:0>(v10295))
  t683 = (0xc * extract<7:0>(v10295))
  t684 = (0xd * extract<7:0>(v10295))
  t685 = (0xe * extract<7:0>(v10295))
  t686 = (0xf * extract<7:0>(v10295))
  t687 = (0x10 * extract<7:0>(v10295))
  t688 = (0x11 * extract<7:0>(v10295))
  t689 = (0x12 * extract<7:0>(v10295))
  t690 = (0x13 * extract<7:0>(v10295))
  t691 = (0x14 * extract<7:0>(v10295))
  t692 = (0x15 * extract<7:0>(v10295))
  t693 = (0x16 * extract<7:0>(v10295))
  t694 = (0x17 * extract<7:0>(v10295))
  t695 = (0x18 * extract<7:0>(v10295))
  t696 = (0x19 * extract<7:0>(v10295))
  t697 = (0x1a * extract<7:0>(v10295))
  t698 = (0x1b * extract<7:0>(v10295))
  t699 = (0x1c * extract<7:0>(v10295))
  t700 = (0x1d * extract<7:0>(v10295))
  t701 = (0x1e * extract<7:0>(v10295))
  t702 = (0x1f * extract<7:0>(v10295))
  t703 = (0x20 * extract<7:0>(v10295))
  t704 = (0x21 * extract<7:0>(v10295))
  t705 = (0x22 * extract<7:0>(v10295))
  t706 = (0x23 * extract<7:0>(v10295))
  t707 = (0x24 * extract<7:0>(v10295))
  t708 = (0x25 * extract<7:0>(v10295))
  t709 = (0x26 * extract<7:0>(v10295))
  t710 = (0x27 * extract<7:0>(v10295))
  t711 = (0x28 * extract<7:0>(v10295))
  t712 = (0x29 * extract<7:0>(v10295))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181236f72: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e8019a: mov rbp, rsp
    rbp = v2791;

    // 0x180e801a4: mov r14, qword ptr [r12 + 0x50]
    r14 = v2234;

    // 0x180e801a9: mov r8, qword ptr [r12 + 0x1a8]
    r8 = v2752;

    // 0x180e801f6: setb bl
    rbx = t1;

    // 0x180e8020e: mov rsi, rdx
    rsi = v2908;

    // 0x180e80223: mov rdi, rdx
    rdi = v2929;

    // 0x180e8023a: mov rcx, rdx
    rcx = v2942;

    // 0x180e8023d: mov r15, rdx
    r15 = v2942;

    // 0x180e80243: mov rdx, rcx
    rdx = v2948;

    // 0x180e80246: mov r11, rcx
    r11 = v2948;

    // 0x180e8025d: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x180e80269: imul rcx, rdi
    rcx = v2981;

    // 0x180e8026d: mov r10, rdi
    r10 = v2931;

    // 0x180e8027a: mov rdi, r14
    rdi = v2813;

    // 0x180e80280: mov r14, r8
    r14 = v2815;

    // 0x180e80286: mov r8, rsi
    r8 = v2910;

    // 0x180e8029e: add rsi, qword ptr [r12 + 8]
    rsi = t2;

    // 0x180e802b8: mov r13, rdi
    r13 = v3027;

    // 0x180e802bf: add rsi, qword ptr [r12 + 0xa0]
    rsi = t3;

    // 0x180e802df: mov rdi, rsi
    rdi = v3116;

    // 0x180e802e2: imul rdi, rdx
    rdi = v3129;

    // 0x180e802f8: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180e80303: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180e8033f: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180e8035a: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180e80369: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180e80378: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180e80384: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180e803c8: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x180e803e3: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x180e80416: mov rcx, r11
    rcx = v2958;

    // 0x180e80429: imul rdx, r10
    rdx = v3427;

    // 0x180e8044f: mov rdx, r14
    rdx = v3031;

    // 0x180e80471: add rdi, rax
    rdi = t4;

    // 0x180e8048c: mov rcx, rsi
    rcx = v3307;

    // 0x180e8048f: and rcx, rdi
    rcx = t5;

    // 0x180e80496: lea rax, [rsi + 0x1c]
    rax = t6;

    // 0x180e8049a: and rax, rdi
    rax = t7;

    // 0x180e8049d: mov r14, rsi
    r14 = v3307;

    // 0x180e804a0: shr r14, 0x27
    r14 = t8;

    // 0x180e804ab: adc r14d, 0
    r14 = t9;

    // 0x180e804af: shl r14, 0x27
    r14 = t10;

    // 0x180e804b3: or r14, rax
    r14 = t11;

    // 0x180e804b6: mov eax, ebx
    rax = t12;

    // 0x180e804b8: or al, r8b
    rax = t13;

    // 0x180e804bb: sub r15, r14
    r15 = t14;

    // 0x180e804c5: imul r15, rax
    r15 = v3635;

    // 0x180e805b5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3656;

    // 0x180e805bd: mov rax, qword ptr [rbp - 0x98]
    rax = v3307;

    // 0x180e805c4: lea rcx, [rax + 0x20]
    rcx = t15;

    // 0x180e805d2: and rcx, rax
    rcx = t16;

    // 0x180e805e7: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3576;

    // 0x180e805eb: adc edi, 0
    rdi = t17;

    // 0x180e805ee: shl rdi, 0x27
    rdi = t18;

    // 0x180e805f2: or rdi, rcx
    rdi = t19;

    // 0x180e80602: mov rdx, rcx
    rdx = v4132;

    // 0x180e80605: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3027;

    // 0x180e8060c: add rdx, rdi
    rdx = t20;

    // 0x180e80613: imul rdx, qword ptr [rbp - 0x90]
    rdx = v4152;

    // 0x180e8061f: sub rcx, rdx
    rcx = t21;

    // 0x180e80625: add rax, rdx
    rax = t22;

    // 0x180e80628: imul rcx, qword ptr [rbp - 0xa0]
    rcx = v4183;

    // 0x180e80630: add rax, rcx
    rax = t23;

    // 0x180e80644: mov r8, qword ptr [rbp - 0x40]
    r8 = v3374;

    // 0x180e8064b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3689;

    // 0x180e80663: sub r11, rdi
    r11 = t24;

    // 0x180e80666: mov r13, qword ptr [rbp - 0x18]
    r13 = v3643;

    // 0x180e8066a: imul r11, r13
    r11 = v4252;

    // 0x180e80722: mov rax, qword ptr [rbp - 0x10]
    rax = v4123;

    // 0x180e80734: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3031;

    // 0x180e80745: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2989;

    // 0x180e80756: mov rax, rdx
    rax = v4626;

    // 0x180e80763: mov r10, qword ptr [rbp - 0x60]
    r10 = v2862;

    // 0x180e80767: imul rax, r10
    rax = v4649;

    // 0x180e8076b: mov r9, qword ptr [rbp - 0x98]
    r9 = v3307;

    // 0x180e80783: mov rcx, rsi
    rcx = v4616;

    // 0x180e80786: mov r11, rsi
    r11 = v4616;

    // 0x180e807a9: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2948;

    // 0x180e807ca: mov rdi, r11
    rdi = v4680;

    // 0x180e807cd: mov r12, qword ptr [rbp - 0x70]
    r12 = v3027;

    // 0x180e807d7: imul rdx, r13
    rdx = v4729;

    // 0x180e807f4: imul rsi, r10
    rsi = v4788;

    // 0x180e807fb: imul rax, r10
    rax = v4700;

    // 0x180e807ff: mov rsi, rbx
    rsi = v4647;

    // 0x180e80818: mov rbx, r13
    rbx = v4830;

    // 0x180e80825: sub r14, r13
    r14 = v4857;

    // 0x180e80832: mov rcx, r13
    rcx = v4830;

    // 0x180e80838: mov r10, rcx
    r10 = v4871;

    // 0x180e8083f: mov rcx, r15
    rcx = v4845;

    // 0x180e80848: mov rsi, r13
    rsi = v4830;

    // 0x180e8084b: sub rsi, r15
    rsi = v4908;

    // 0x180e80852: mov rdi, r15
    rdi = v4845;

    // 0x180e80872: or rax, rsi
    rax = v4934;

    // 0x180e8087f: mov r10, rax
    r10 = v4990;

    // 0x180e80882: xor r10, rdi
    r10 = v4997;

    // 0x180e80889: mov rcx, r10
    rcx = v5008;

    // 0x180e80890: mov rsi, r10
    rsi = v5008;

    // 0x180e808a7: mov r12, rax
    r12 = v4990;

    // 0x180e808aa: mov rdx, rax
    rdx = v4990;

    // 0x180e808ad: xor r12, r10
    r12 = v5044;

    // 0x180e808b4: mov rcx, r12
    rcx = v5057;

    // 0x180e808bb: mov rax, r12
    rax = v5057;

    // 0x180e808c2: shr rax, cl
    rax = v5072;

    // 0x180e808f9: mov rdi, rdx
    rdi = v5048;

    // 0x180e808fc: mov r11, rdx
    r11 = v5048;

    // 0x180e80903: xor rdi, rsi
    rdi = v5136;

    // 0x180e8090a: mov rcx, rdi
    rcx = v5160;

    // 0x180e80911: mov r10, rdi
    r10 = v5160;

    // 0x180e8094c: mov rdi, r11
    rdi = v5140;

    // 0x180e8094f: xor rdi, rdx
    rdi = v5244;

    // 0x180e80956: mov rcx, rdi
    rcx = v5255;

    // 0x180e8095d: mov r10, rdi
    r10 = v5255;

    // 0x180e80996: imul r14, rcx
    r14 = v4859;

    // 0x180e8099d: mov r12, qword ptr [rbp - 0x60]
    r12 = v2862;

    // 0x180e809a1: imul r14, r12
    r14 = v5350;

    // 0x180e809ba: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3031;

    // 0x180e809c1: mov r11, qword ptr [rbp - 0x38]
    r11 = v2989;

    // 0x180e809c8: mov rdi, rsi
    rdi = v5383;

    // 0x180e809cb: mov r14, rsi
    r14 = v5383;

    // 0x180e809e8: mov r10, rdi
    r10 = v5415;

    // 0x180e809fb: mov r9, qword ptr [rbp - 0x18]
    r9 = v3643;

    // 0x180e809ff: imul rsi, r9
    rsi = v5405;

    // 0x180e80a16: imul rbx, rcx
    rbx = v5435;

    // 0x180e80a23: imul r10, r12
    r10 = v5479;

    // 0x180e80a31: mov rax, qword ptr [rbp - 0x58]
    rax = v4830;

    // 0x180e80a52: or r13, rsi
    r13 = v5532;

    // 0x180e80a55: mov r10, r13
    r10 = v5562;

    // 0x180e80a69: mov r13, rdx
    r13 = v5372;

    // 0x180e80a7f: imul r14, r9
    r14 = v5603;

    // 0x180e80a83: mov rsi, r11
    rsi = v5381;

    // 0x180e80aad: imul rax, rcx
    rax = v5646;

    // 0x180e80ac0: imul rdx, r12
    rdx = v5674;

    // 0x180e80ad8: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3255;

    // 0x180e80adf: mov rsi, rdx
    rsi = v5723;

    // 0x180e80ae2: xor rsi, rax
    rsi = v5721;

    // 0x180e80ae9: mov rcx, rsi
    rcx = v5734;

    // 0x180e80af0: mov r9, rsi
    r9 = v5734;

    // 0x180e80b04: mov r8, rdx
    r8 = v5723;

    // 0x180e80b07: mov r11, rdx
    r11 = v5723;

    // 0x180e80b0a: xor r8, rdi
    r8 = v5763;

    // 0x180e80b11: mov rcx, r8
    rcx = v5776;

    // 0x180e80b18: mov rdx, r8
    rdx = v5776;

    // 0x180e80b3a: mov rsi, r11
    rsi = v5767;

    // 0x180e80b3d: xor rsi, rax
    rsi = v5827;

    // 0x180e80b44: mov rcx, rsi
    rcx = v5838;

    // 0x180e80b4b: mov rdi, rsi
    rdi = v5838;

    // 0x180e80b63: sub r10, r15
    r10 = v5569;

    // 0x180e80b66: imul r10, r12
    r10 = v5358;

    // 0x180e80b6a: add r10, r15
    r10 = v5897;

    // 0x180e80bc0: mov rdi, r11
    rdi = v5767;

    // 0x180e80bc3: xor rdi, rsi
    rdi = v6003;

    // 0x180e80bca: mov rcx, rdi
    rcx = v6014;

    // 0x180e80bd1: mov r8, rdi
    r8 = v6014;

    // 0x180e80c0f: mov rdi, r11
    rdi = v5767;

    // 0x180e80c12: xor rdi, rsi
    rdi = v6097;

    // 0x180e80c19: mov rcx, rdi
    rcx = v6108;

    // 0x180e80c20: mov r8, rdi
    r8 = v6108;

    // 0x180e80c69: mov r9, qword ptr [rbp - 0x68]
    r9 = v3294;

    // 0x180e80c6d: mov rdx, r9
    rdx = v6212;

    // 0x180e80c70: xor rdx, rsi
    rdx = t25;

    // 0x180e80c73: imul rdx, rsi
    rdx = t26;

    // 0x180e80c77: mov rcx, rdx
    rcx = v6223;

    // 0x180e80c7a: shr rcx, 0x3c
    rcx = t27;

    // 0x180e80c7e: mov rdi, rdx
    rdi = v6223;

    // 0x180e80c81: shr rdi, 0x20
    rdi = t28;

    // 0x180e80c85: shr rdi, cl
    rdi = t29;

    // 0x180e80c88: xor rdi, rdx
    rdi = t30;

    // 0x180e80c95: mov r10, r9
    r10 = v6212;

    // 0x180e80c98: mov r14, r9
    r14 = v6212;

    // 0x180e80c9b: xor r10, r8
    r10 = t31;

    // 0x180e80c9e: imul r10, r8
    r10 = t32;

    // 0x180e80ca2: mov rcx, r10
    rcx = v6272;

    // 0x180e80ca5: shr rcx, 0x3c
    rcx = t33;

    // 0x180e80ca9: mov rdx, r10
    rdx = v6272;

    // 0x180e80cac: shr rdx, 0x20
    rdx = t34;

    // 0x180e80cb0: shr rdx, cl
    rdx = t35;

    // 0x180e80cb3: imul rdi, rsi
    rdi = t36;

    // 0x180e80cb7: xor rdx, r10
    rdx = t37;

    // 0x180e80cba: imul rdx, r8
    rdx = t38;

    // 0x180e80ccf: mov r9, qword ptr [rbp - 0x90]
    r9 = v2931;

    // 0x180e80ce7: sub rsi, rax
    rsi = v6362;

    // 0x180e80cea: imul rsi, rcx
    rsi = v6364;

    // 0x180e80cee: xor rdi, rdx
    rdi = t39;

    // 0x180e80cfd: xor rcx, rdi
    rcx = t40;

    // 0x180e80d07: sete bl
    rbx = t41;

    // 0x180e80d1a: mov r8, r14
    r8 = v6263;

    // 0x180e80d1d: xor r8, rdi
    r8 = t42;

    // 0x180e80d20: imul r8, rdi
    r8 = t43;

    // 0x180e80d24: mov rcx, r8
    rcx = v6430;

    // 0x180e80d27: shr rcx, 0x3c
    rcx = t44;

    // 0x180e80d2b: mov r10, r8
    r10 = v6430;

    // 0x180e80d2e: shr r10, 0x20
    r10 = t45;

    // 0x180e80d32: shr r10, cl
    r10 = t46;

    // 0x180e80d35: xor r10, r8
    r10 = t47;

    // 0x180e80d38: imul r10, rdi
    r10 = t48;

    // 0x180e80d3c: xor r10, rdx
    r10 = t49;

    // 0x180e80d49: xor rcx, r10
    rcx = t50;

    // 0x180e80d53: sete r11b
    r11 = t51;

    // 0x180e80d65: mov r8, r14
    r8 = v6263;

    // 0x180e80d68: xor r8, rdi
    r8 = t52;

    // 0x180e80d6b: imul r8, rdi
    r8 = t53;

    // 0x180e80d6f: mov rcx, r8
    rcx = v6514;

    // 0x180e80d72: shr rcx, 0x3c
    rcx = t54;

    // 0x180e80d76: mov r10, r8
    r10 = v6514;

    // 0x180e80d79: shr r10, 0x20
    r10 = t55;

    // 0x180e80d7d: shr r10, cl
    r10 = t56;

    // 0x180e80d80: xor r10, r8
    r10 = t57;

    // 0x180e80d83: imul r10, rdi
    r10 = t58;

    // 0x180e80d87: and bl, r11b
    rbx = t59;

    // 0x180e80d8a: and bl, r9b
    rbx = t60;

    // 0x180e80d8d: xor r10, rdx
    r10 = t61;

    // 0x180e80d9c: xor rcx, r10
    rcx = t62;

    // 0x180e80da6: sete dil
    rdi = t63;

    // 0x180e80daa: mov r10d, edi
    r10 = t64;

    // 0x180e80dbd: mov r8, r14
    r8 = v6263;

    // 0x180e80dc0: xor r8, rdi
    r8 = t65;

    // 0x180e80dc3: imul r8, rdi
    r8 = t66;

    // 0x180e80dc7: mov rcx, r8
    rcx = v6625;

    // 0x180e80dca: shr rcx, 0x3c
    rcx = t67;

    // 0x180e80dce: mov r9, r8
    r9 = v6625;

    // 0x180e80dd1: shr r9, 0x20
    r9 = t68;

    // 0x180e80dd5: shr r9, cl
    r9 = t69;

    // 0x180e80dd8: xor r9, r8
    r9 = t70;

    // 0x180e80ddb: imul r9, rdi
    r9 = t71;

    // 0x180e80ddf: xor r9, rdx
    r9 = t72;

    // 0x180e80de9: add rsi, rax
    rsi = v6372;

    // 0x180e80dec: mov rax, r9
    rax = v6665;

    // 0x180e80def: sub rax, rsi
    rax = t73;

    // 0x180e80dfc: add r9, rax
    r9 = t74;

    // 0x180e80dff: movzx eax, bl
    rax = t75;

    // 0x180e80e02: and eax, r10d
    rax = t76;

    // 0x180e80e05: mov r10, rax
    r10 = v6716;

    // 0x180e80e16: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3361;

    // 0x180e80e1d: mov rdi, rdx
    rdi = v6738;

    // 0x180e80e20: xor rdi, rax
    rdi = v6736;

    // 0x180e80e27: mov rcx, rdi
    rcx = v6749;

    // 0x180e80e2e: mov r8, rdi
    r8 = v6749;

    // 0x180e80e38: imul r9, r10
    r9 = t77;

    // 0x180e80e3c: add r9, rsi
    r9 = t78;

    // 0x180e80e50: mov rdi, rdx
    rdi = v6738;

    // 0x180e80e53: xor rdi, rsi
    rdi = v6801;

    // 0x180e80e5a: mov rcx, rdi
    rcx = v6812;

    // 0x180e80e61: mov rax, rdi
    rax = v6812;

    // 0x180e80e72: mov rsi, r9
    rsi = v6782;

    // 0x180e80e75: neg rsi
    rsi = t79;

    // 0x180e80e82: sub r15, r9
    r15 = t80;

    // 0x180e80e85: imul r15, qword ptr [rbp - 0x78]
    r15 = v6864;

    // 0x180e80eb7: mov r10, rdx
    r10 = v6738;

    // 0x180e80eba: xor r10, r8
    r10 = v6919;

    // 0x180e80ec1: mov rcx, r10
    rcx = v6930;

    // 0x180e80ec8: mov r11, r10
    r11 = v6930;

    // 0x180e80ef0: sete r14b
    r14 = t81;

    // 0x180e80f02: mov r10, rdx
    r10 = v6738;

    // 0x180e80f05: xor r10, r8
    r10 = v7003;

    // 0x180e80f0c: mov rcx, r10
    rcx = v7014;

    // 0x180e80f13: mov r11, r10
    r11 = v7014;

    // 0x180e80f5c: mov r11, rdx
    r11 = v6738;

    // 0x180e80f5f: xor r11, r10
    r11 = v7113;

    // 0x180e80f66: mov rcx, r11
    rcx = v7124;

    // 0x180e80f6d: mov rdx, r11
    rdx = v7124;

    // 0x180e80f91: mov rbx, rsi
    rbx = v6854;

    // 0x180e80f94: sub rbx, r15
    rbx = t82;

    // 0x180e80fa4: add r8, rbx
    r8 = t83;

    // 0x180e80fab: add r15, r8
    r15 = v6872;

    // 0x180e80fae: sub rsi, r15
    rsi = t84;

    // 0x180e80fbb: add r11, rsi
    r11 = t85;

    // 0x180e80fc8: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3268;

    // 0x180e80fcf: mov r12, rdi
    r12 = v7262;

    // 0x180e80fd2: xor r12, r14
    r12 = t86;

    // 0x180e80fd5: imul r12, r14
    r12 = t87;

    // 0x180e80fd9: mov rcx, r12
    rcx = v7273;

    // 0x180e80fdc: shr rcx, 0x3c
    rcx = t88;

    // 0x180e80fe0: mov r10, r12
    r10 = v7273;

    // 0x180e80fe3: shr r10, 0x20
    r10 = t89;

    // 0x180e80fe7: shr r10, cl
    r10 = t90;

    // 0x180e80ff4: mov rsi, rdi
    rsi = v7262;

    // 0x180e80ff7: xor rsi, r13
    rsi = t91;

    // 0x180e80ffa: imul rsi, r13
    rsi = t92;

    // 0x180e80ffe: mov rcx, rsi
    rcx = v7313;

    // 0x180e81001: shr rcx, 0x3c
    rcx = t93;

    // 0x180e81005: mov rax, rsi
    rax = v7313;

    // 0x180e81008: shr rax, 0x20
    rax = t94;

    // 0x180e8100c: shr rax, cl
    rax = t95;

    // 0x180e8100f: xor r10, r12
    r10 = t96;

    // 0x180e81012: imul r10, r14
    r10 = t97;

    // 0x180e81016: xor rax, rsi
    rax = t98;

    // 0x180e81019: imul rax, r13
    rax = t99;

    // 0x180e8101d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3031;

    // 0x180e81021: mov r12, qword ptr [rbp - 0x60]
    r12 = v2862;

    // 0x180e8102f: imul r11, rcx
    r11 = v7252;

    // 0x180e81033: xor r10, rax
    r10 = t100;

    // 0x180e81043: setne r13b
    r13 = t101;

    // 0x180e81051: mov r10, rdi
    r10 = v7262;

    // 0x180e81054: xor r10, rsi
    r10 = t102;

    // 0x180e81057: imul r10, rsi
    r10 = t103;

    // 0x180e8105b: mov rcx, r10
    rcx = v7422;

    // 0x180e8105e: shr rcx, 0x3c
    rcx = t104;

    // 0x180e81062: mov r14, r10
    r14 = v7422;

    // 0x180e81065: shr r14, 0x20
    r14 = t105;

    // 0x180e81069: shr r14, cl
    r14 = t106;

    // 0x180e8106c: xor r14, r10
    r14 = t107;

    // 0x180e8106f: imul r14, rsi
    r14 = t108;

    // 0x180e81073: xor r14, rax
    r14 = t109;

    // 0x180e81083: setne dl
    rdx = t110;

    // 0x180e81093: xor rdi, rsi
    rdi = t111;

    // 0x180e81096: imul rdi, rsi
    rdi = t112;

    // 0x180e8109a: mov rcx, rdi
    rcx = v7494;

    // 0x180e8109d: shr rcx, 0x3c
    rcx = t113;

    // 0x180e810a1: mov r14, rdi
    r14 = v7494;

    // 0x180e810a4: shr r14, 0x20
    r14 = t114;

    // 0x180e810a8: shr r14, cl
    r14 = t115;

    // 0x180e810ab: xor r14, rdi
    r14 = t116;

    // 0x180e810ae: imul r14, rsi
    r14 = t117;

    // 0x180e810b2: xor r14, rax
    r14 = t118;

    // 0x180e810b5: or dl, r13b
    rdx = t119;

    // 0x180e810c5: setne sil
    rsi = t120;

    // 0x180e810c9: or dl, sil
    rdx = t121;

    // 0x180e810cc: movzx r14d, dl
    r14 = t122;

    // 0x180e810d0: and r14d, r12d
    r14 = t123;

    // 0x180e810dd: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5048;

    // 0x180e810e1: xor rdi, rax
    rdi = v7579;

    // 0x180e810e8: mov rcx, rdi
    rcx = v7590;

    // 0x180e810ef: mov r10, rdi
    r10 = v7590;

    // 0x180e81100: and r14d, r12d
    r14 = t124;

    // 0x180e81103: and r14d, dword ptr [rbp - 0x48]
    r14 = t125;

    // 0x180e81112: sub rbx, r8
    rbx = v7204;

    // 0x180e81122: sub rbx, r11
    rbx = t126;

    // 0x180e81125: add rax, rbx
    rax = t127;

    // 0x180e81128: add r9, qword ptr [rbp - 0xe8]
    r9 = t128;

    // 0x180e8112f: add r9, r15
    r9 = t129;

    // 0x180e81132: add r9, r11
    r9 = t130;

    // 0x180e8113f: add rcx, r9
    rcx = t131;

    // 0x180e81146: imul rax, r14
    rax = t132;

    // 0x180e8114a: add rcx, rax
    rcx = t133;

    // 0x180e8116a: add rax, qword ptr [rbp - 0x88]
    rax = t134;

    // 0x180e8117e: mov rdi, rdx
    rdi = v7775;

    // 0x180e81181: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3116;

    // 0x180e8118d: mov rdx, rcx
    rdx = v7787;

    // 0x180e81194: or rdx, qword ptr [rbp - 0x10]
    rdx = t135;

    // 0x180e8119c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6318;

    // 0x180e811a0: or rcx, qword ptr [rbp - 0x18]
    rcx = v7184;

    // 0x180e811a4: or rcx, rdx
    rcx = v7814;

    // 0x180e811a7: or rcx, r14
    rcx = t136;

    // 0x180e811b1: imul rax, rcx
    rax = t137;

    // 0x180e811b5: add rdi, rax
    rdi = t138;

    // 0x180e811bf: mov rax, qword ptr [rbp - 0x68]
    rax = v3294;

    // 0x180e811c3: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3177;

    // 0x180e811ca: sub rax, rcx
    rax = t139;

    // 0x180e811cd: imul rax, r14
    rax = t140;

    // 0x180e811d1: add rax, rcx
    rax = t141;

    // 0x180e811e2: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v3203;

    // 0x180e811e9: sub r9, r15
    r9 = v7928;

    // 0x180e811f1: mov r11, qword ptr [rbp - 0x1b8]
    r11 = v3190;

    // 0x180e811f8: sbb r11, rbx
    r11 = v7940;

    // 0x180e81205: or sil, r13b
    rsi = t142;

    // 0x180e81208: or sil, byte ptr [rbp - 1]
    rsi = t143;

    // 0x180e8120c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3031;

    // 0x180e81215: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2862;

    // 0x180e81219: and sil, cl
    rsi = t144;

    // 0x180e8121e: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2910;

    // 0x180e8122f: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2931;

    // 0x180e8125e: mov eax, dword ptr [rbp - 0xac]
    rax = t145;

    // 0x180e81264: and al, byte ptr [rbp - 3]
    rax = t146;

    // 0x180e81267: and al, dil
    rax = t147;

    // 0x180e8126a: movzx eax, al
    rax = t148;

    // 0x180e8126d: mov ecx, dword ptr [rbp - 0xb0]
    rcx = t149;

    // 0x180e81273: and ecx, eax
    rcx = t150;

    // 0x180e81275: or ecx, edx
    rcx = t151;

    // 0x180e81277: or ecx, r8d
    rcx = t151;

    // 0x180e8127a: mov edx, ecx
    rdx = t151;

    // 0x180e8127f: and cl, sil
    rcx = t152;

    // 0x180e81288: and al, cl
    rax = t153;

    // 0x180e8128a: movzx r14d, al
    r14 = t154;

    // 0x180e8128e: and r14d, dword ptr [rbp - 0xc4]
    r14 = t155;

    // 0x180e81295: or r14d, edx
    r14 = t156;

    // 0x180e81298: mov rcx, r11
    rcx = v7942;

    // 0x180e8129f: mov rax, r14
    rax = v8159;

    // 0x180e812a5: mov r13, rax
    r13 = v8174;

    // 0x180e812a8: mov r10, rdx
    r10 = v8175;

    // 0x180e812ab: add r10, rcx
    r10 = v8168;

    // 0x180e812ae: add r13, r15
    r13 = v7926;

    // 0x180e812be: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v3229;

    // 0x180e812c5: sub rdx, rsi
    rdx = v8211;

    // 0x180e812cd: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v3216;

    // 0x180e812d4: sbb rcx, rbx
    rcx = v8223;

    // 0x180e812e1: mov rdi, qword ptr [rbp - 0x170]
    rdi = v5507;

    // 0x180e812e8: mov r9, qword ptr [rbp - 0x140]
    r9 = v5901;

    // 0x180e812f3: mov rax, r14
    rax = v8159;

    // 0x180e812f9: mov r9, rax
    r9 = v8252;

    // 0x180e812fc: mov r8, rdx
    r8 = v8253;

    // 0x180e81303: add r8, rcx
    r8 = v8261;

    // 0x180e81306: add r9, rsi
    r9 = v8209;

    // 0x180e81316: mov rax, qword ptr [rbp - 0x148]
    rax = v5702;

    // 0x180e81321: mov rax, qword ptr [rbp - 0x118]
    rax = v6979;

    // 0x180e81349: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v3242;

    // 0x180e81350: sub rsi, rdx
    rsi = t157;

    // 0x180e81353: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6716;

    // 0x180e81357: mov r15d, ebx
    r15 = t76;

    // 0x180e8135a: or r15d, dword ptr [rbp - 0x40]
    r15 = t158;

    // 0x180e81365: setne bl
    rbx = t159;

    // 0x180e81368: or bl, cl
    rbx = t159;

    // 0x180e81377: mov r11, qword ptr [rbp - 0x48]
    r11 = v7630;

    // 0x180e8137b: or ebx, r11d
    rbx = t125;

    // 0x180e8137e: imul rbx, rsi
    rbx = t160;

    // 0x180e81382: add rbx, rdx
    rbx = t161;

    // 0x180e81385: mov rax, qword ptr [rbp - 0x130]
    rax = v6479;

    // 0x180e8138c: or rax, qword ptr [rbp - 0x138]
    rax = t162;

    // 0x180e81393: mov r15, qword ptr [rbp - 0x18]
    r15 = v7184;

    // 0x180e81397: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7787;

    // 0x180e8139b: or rcx, r15
    rcx = v8423;

    // 0x180e8139e: mov sil, byte ptr [rbp - 5]
    rsi = t163;

    // 0x180e813a5: or rax, qword ptr [rbp - 0x128]
    rax = t164;

    // 0x180e813ac: mov r12, qword ptr [rbp - 0x1c0]
    r12 = v2673;

    // 0x180e813b3: mov rax, qword ptr [rbp - 0x28]
    rax = v7738;

    // 0x180e813bb: mov rax, qword ptr [rbp - 0x108]
    rax = v7870;

    // 0x180e813c7: mov rax, qword ptr [rbp - 0x68]
    rax = v7905;

    // 0x180e813e9: setne al
    rax = t165;

    // 0x180e813ec: or al, sil
    rax = t165;

    // 0x180e813ef: and al, dil
    rax = t166;

    // 0x180e813f2: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v3494;

    // 0x180e813f9: add rdi, qword ptr [rbp - 0x58]
    rdi = v8560;

    // 0x180e813fd: movzx eax, al
    rax = t167;

    // 0x180e81400: mov rdx, rcx
    rdx = v8425;

    // 0x180e81403: mov r10, rcx
    r10 = v8425;

    // 0x180e81406: or rdx, rax
    rdx = t168;

    // 0x180e81409: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v3513;

    // 0x180e81410: imul rcx, rdx
    rcx = t169;

    // 0x180e81414: sub rdi, rcx
    rdi = t170;

    // 0x180e81417: add rcx, qword ptr [rbp - 0x1f0]
    rcx = t171;

    // 0x180e81428: add rsi, rcx
    rsi = t172;

    // 0x180e8142b: imul rdi, r11
    rdi = t173;

    // 0x180e8142f: add rsi, rdi
    rsi = t174;

    // 0x180e8143a: or rdx, r11
    rdx = t175;

    // 0x180e81447: imul rsi, rdx
    rsi = t176;

    // 0x180e81455: add rdx, rsi
    rdx = t177;

    // 0x180e81472: add rdx, qword ptr [rbp - 0x1f8]
    rdx = t178;

    // 0x180e81479: imul rdx, qword ptr [rbp - 0x88]
    rdx = t179;

    // 0x180e8149d: add rdi, rdx
    rdi = t180;

    // 0x180e814a8: mov rcx, qword ptr [rbp - 0x178]
    rcx = v5979;

    // 0x180e814b6: mov rdx, qword ptr [rbp - 0x150]
    rdx = v6186;

    // 0x180e814c0: or rdx, r15
    rdx = v8738;

    // 0x180e814c3: or rdx, qword ptr [rbp - 0x38]
    rdx = t181;

    // 0x180e814c7: or rdx, r11
    rdx = t182;

    // 0x180e814ca: mov rsi, rdx
    rsi = v8759;

    // 0x180e814d7: imul rdx, rsi
    rdx = t183;

    // 0x180e814e5: add rsi, rdx
    rsi = t184;

    // 0x180e814e8: imul rsi, qword ptr [rbp - 0xe0]
    rsi = t185;

    // 0x180e814f8: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3116;

    // 0x180e814fc: or rdx, r15
    rdx = v8799;

    // 0x180e814ff: or rdx, rax
    rdx = t186;

    // 0x180e81502: mov rax, qword ptr [rbp - 0x200]
    rax = v3281;

    // 0x180e81509: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3307;

    // 0x180e81510: sub rax, rsi
    rax = t187;

    // 0x180e81513: imul rdx, rax
    rdx = t188;

    // 0x180e81521: imul rax, qword ptr [rbp - 0x180]
    rax = v8831;

    // 0x180e81529: mov r15, qword ptr [rbp - 0x198]
    r15 = v4626;

    // 0x180e81530: sub r15, rsi
    r15 = t189;

    // 0x180e81533: add rsi, rdx
    rsi = t190;

    // 0x180e81536: sub r15, rdx
    r15 = t191;

    // 0x180e81539: sub rax, rsi
    rax = t192;

    // 0x180e8153c: imul rax, qword ptr [rbp - 0x20]
    rax = v8863;

    // 0x180e81541: add rsi, rax
    rsi = t193;

    // 0x180e81544: sub r15, rax
    r15 = t194;

    // 0x180e81547: imul r15, r11
    r15 = t195;

    // 0x180e8154b: mov r13, r11
    r13 = v8391;

    // 0x180e8154e: add r15, rsi
    r15 = t196;

    // 0x180e8155b: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v4221;

    // 0x180e81570: mov rax, rcx
    rax = v8907;

    // 0x180e81576: mov r8, rax
    r8 = v8917;

    // 0x180e81579: mov rdi, rdx
    rdi = v8918;

    // 0x180e8157c: add rdi, rsi
    rdi = v8909;

    // 0x180e81597: mov rax, rcx
    rax = v8907;

    // 0x180e8159d: mov rsi, rax
    rsi = v8944;

    // 0x180e815a0: mov r9, rdx
    r9 = v8945;

    // 0x180e815a3: add r9, r11
    r9 = v8936;

    // 0x180e815a6: add rsi, qword ptr [rbp - 0x208]
    rsi = v3322;

    // 0x180e815b8: mov rax, r14
    rax = v8159;

    // 0x180e815be: add rdx, r9
    rdx = v8977;

    // 0x180e815c1: add rax, r8
    rax = v8922;

    // 0x180e815e5: mov r9, qword ptr [rbp - 0x218]
    r9 = v3348;

    // 0x180e815f9: mov r8, qword ptr [rbp - 0x220]
    r8 = v3335;

    // 0x180e8161b: mov rax, r14
    rax = v8159;

    // 0x180e8161e: mul rdx
    rax = t197;
    rdx = t198;

    // 0x180e81625: add rdx, r8
    rdx = v9097;

    // 0x180e81628: add rax, rsi
    rax = t199;

    // 0x180e8162b: adc rdx, rdi
    rdx = t200;

    // 0x180e81638: add rcx, rax
    rcx = t201;

    // 0x180e81645: adc rax, rdx
    rax = t202;

    // 0x180e81658: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3361;

    // 0x180e8165f: mov rdx, qword ptr [rbp - 0x188]
    rdx = v4845;

    // 0x180e81666: sub rdx, rcx
    rdx = v9173;

    // 0x180e81669: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6344;

    // 0x180e8167f: sub rax, rdx
    rax = v9191;

    // 0x180e81682: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6716;

    // 0x180e8168a: add rax, rdx
    rax = v9185;

    // 0x180e8168d: add rcx, rax
    rcx = v9209;

    // 0x180e81693: mov rdx, r10
    rdx = v8576;

    // 0x180e81696: or rdx, r13
    rdx = t203;

    // 0x180e8169d: add rdx, rcx
    rdx = v9217;

    // 0x180e816b2: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3164;

    // 0x180e816bc: mov r13, qword ptr [rbp - 0x50]
    r13 = v6318;

    // 0x180e816c4: mov rdx, qword ptr [rbp - 0x160]
    rdx = v6665;

    // 0x180e816cb: sub rdx, rcx
    rdx = v9283;

    // 0x180e816d8: add rax, rdx
    rax = t204;

    // 0x180e816db: imul rax, rsi
    rax = t205;

    // 0x180e816df: add rax, rcx
    rax = v9303;

    // 0x180e816e2: mov rcx, r14
    rcx = v9267;

    // 0x180e816e8: mov rdx, rcx
    rdx = v9317;

    // 0x180e816eb: sub rdx, rax
    rdx = t206;

    // 0x180e816f8: add rsi, rdx
    rsi = t207;

    // 0x180e816fb: mov r8, qword ptr [rbp - 0x228]
    r8 = v3389;

    // 0x180e81705: lea rdi, [rsi + rdx]
    rdi = t208;

    // 0x180e81709: add rsi, r8
    rsi = t209;

    // 0x180e8170c: mov r9, qword ptr [rbp - 0x78]
    r9 = v3116;

    // 0x180e81710: imul rdi, r9
    rdi = v9349;

    // 0x180e81714: sub rsi, rdi
    rsi = t210;

    // 0x180e81717: add rdi, rax
    rdi = t211;

    // 0x180e8171f: add rdi, rsi
    rdi = v9373;

    // 0x180e8172c: sub rax, rdi
    rax = t212;

    // 0x180e8172f: add rdi, r14
    rdi = t213;

    // 0x180e8173c: add rsi, rdi
    rsi = t214;

    // 0x180e8173f: imul rax, qword ptr [rbp - 0x20]
    rax = v9395;

    // 0x180e81744: add rsi, rax
    rsi = t215;

    // 0x180e8175c: mov r15, qword ptr [rbp - 0x190]
    r15 = v5920;

    // 0x180e8178b: add rcx, rdx
    rcx = v9480;

    // 0x180e8178e: imul rcx, rbx
    rcx = v9482;

    // 0x180e817a2: imul rsi, qword ptr [rbp - 0x10]
    rsi = t216;

    // 0x180e817a7: imul rdi, r9
    rdi = v9446;

    // 0x180e817ab: imul r11, r9
    r11 = v9466;

    // 0x180e817af: sub rdx, rsi
    rdx = t217;

    // 0x180e817bc: add r8, rdx
    r8 = t218;

    // 0x180e817bf: imul r8, r9
    r8 = v9534;

    // 0x180e817cd: imul r9, r10
    r9 = v9546;

    // 0x180e817d1: mov rbx, qword ptr [rbp - 0x230]
    rbx = v3137;

    // 0x180e817e8: mov rax, qword ptr [rbp - 0x18]
    rax = v7184;

    // 0x180e817f0: add r9, rbx
    r9 = v9574;

    // 0x180e817fb: mov r9, qword ptr [rbp - 0x158]
    r9 = v7164;

    // 0x180e81808: mov r10, r9
    r10 = v9607;

    // 0x180e81829: mov rbx, rax
    rbx = v9572;

    // 0x180e8182c: add r10, r9
    r10 = v9629;

    // 0x180e81837: mov r10, r15
    r10 = v9454;

    // 0x180e81855: mov r11, qword ptr [rbp - 0x70]
    r11 = v3027;

    // 0x180e8187f: sub rdx, r8
    rdx = t219;

    // 0x180e8188c: add rdi, rdx
    rdi = t220;

    // 0x180e81893: sub rdx, rdi
    rdx = v9738;

    // 0x180e818a0: add r9, rdx
    r9 = t221;

    // 0x180e818a3: imul r9, qword ptr [rbp - 0x20]
    r9 = v9770;

    // 0x180e818a8: sub rdx, r9
    rdx = t222;

    // 0x180e818b5: add r10, rdx
    r10 = t223;

    // 0x180e818b8: imul r10, qword ptr [rbp - 0x48]
    r10 = t224;

    // 0x180e818bd: add rax, r11
    rax = v9701;

    // 0x180e818c3: add rax, rsi
    rax = t225;

    // 0x180e818c6: add rax, r8
    rax = t226;

    // 0x180e818c9: add rax, rdi
    rax = v9828;

    // 0x180e818cc: add rax, r9
    rax = t227;

    // 0x180e818cf: add rax, r10
    rax = t228;

    // 0x180e818dc: add rcx, rax
    rcx = t229;

    // 0x180e818df: add rcx, qword ptr [rbp - 0x28]
    rcx = t230;

    // 0x180e818ea: pop rbp
    rbp = v2057;

    // 0x1803ba2f8: mov rsp, r12
    rsp = v8448;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8463;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8476;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8404;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8621;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8663;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8708;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8784;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8897;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = t231;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9246;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18000e5ca: mov r13, r9
    r13 = v9932;

    // 0x18000e5cd: mov rsi, r8
    rsi = v9910;

    // 0x18000e5d0: mov r14, rdx
    r14 = v9920;

    // 0x18000e5d3: mov rdi, rcx
    rdi = v9918;

    // 0x18000e5e0: mov rdx, rcx
    rdx = v9918;

    // 0x18000e5e3: imul rdx, rax
    rdx = t232;

    // 0x18000e5e7: mov r12, rdx
    r12 = v10099;

    // 0x18000e5ea: shr r12, 0x20
    r12 = t233;

    // 0x18000e5ee: mov rcx, rdx
    rcx = v10099;

    // 0x18000e5f1: shr rcx, 0x3c
    rcx = t234;

    // 0x18000e5f5: shr r12, cl
    r12 = t235;

    // 0x18000e5f8: xor r12, rdx
    r12 = t236;

    // 0x18000e5fb: imul r12, rax
    r12 = t237;

    // 0x18000e5ff: xor r12, rdi
    r12 = t238;

    // 0x18000e60e: sub r14, rax
    r14 = v10091;

    // 0x18000e611: sub rbx, rax
    rbx = v10148;

    // 0x18000e61e: imul rdx, r12
    rdx = t239;

    // 0x18000e62c: xor rcx, rdx
    rcx = t240;

    // 0x18000e62f: add rbx, rcx
    rbx = v10185;

    // 0x18000e636: sub rdx, rax
    rdx = v10200;

    // 0x18000e639: mov r15, rdx
    r15 = v10202;

    // 0x18000e649: imul rax, r12
    rax = t241;

    // 0x18000e657: xor rcx, rax
    rcx = t242;

    // 0x18000e65a: mov rax, rcx
    rax = v10227;

    // 0x18000e65d: xor rax, r15
    rax = v10234;

    // 0x18000e660: add r15, rdx
    r15 = v10202;

    // 0x18000e666: cmovbe r15, rbx
    r15 = t243;

    // 0x18000e66d: cmova r15, rcx
    r15 = t244;

    // 0x18000e67b: imul rax, r12
    rax = t245;

    // 0x18000e689: xor rcx, rdi
    rcx = t246;

    // 0x18000e68c: xor rcx, rax
    rcx = t247;

    // 0x18000e699: imul rax, r12
    rax = t248;

    // 0x18000e6a4: sub r8, rax
    r8 = t249;

    // 0x18000e6a7: mov rdx, r15
    rdx = v10269;

    // 0x18000e6aa: call r8
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t250;
    *(uint8_t*)0x7fff001fee4e = t251;
    *(uint8_t*)0x7fff001fee4d = t252;
    *(uint8_t*)0x7fff001fee4c = t253;
    *(uint8_t*)0x7fff001fee4b = t254;
    *(uint8_t*)0x7fff001fee4a = t255;
    *(uint8_t*)0x7fff001fee49 = t256;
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
    *(uint8_t*)0x7fff001fee7f = t257;
    *(uint8_t*)0x7fff001fee7e = t258;
    *(uint8_t*)0x7fff001fee7d = t259;
    *(uint8_t*)0x7fff001fee7c = t260;
    *(uint8_t*)0x7fff001fee7b = t261;
    *(uint8_t*)0x7fff001fee7a = t262;
    *(uint8_t*)0x7fff001fee79 = t263;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t264;
    *(uint8_t*)0x7fff001fee26 = t265;
    *(uint8_t*)0x7fff001fee25 = t266;
    *(uint8_t*)0x7fff001fee24 = t267;
    *(uint8_t*)0x7fff001fee23 = t268;
    *(uint8_t*)0x7fff001fee22 = t269;
    *(uint8_t*)0x7fff001fee21 = t270;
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
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t271;
    *(uint8_t*)0x7fff001feebe = t272;
    *(uint8_t*)0x7fff001feebd = t273;
    *(uint8_t*)0x7fff001feebc = t274;
    *(uint8_t*)0x7fff001feebb = t275;
    *(uint8_t*)0x7fff001feeba = t276;
    *(uint8_t*)0x7fff001feeb9 = t277;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t278;
    *(uint8_t*)0x7fff001feec6 = t279;
    *(uint8_t*)0x7fff001feec5 = t280;
    *(uint8_t*)0x7fff001feec4 = t281;
    *(uint8_t*)0x7fff001feec3 = t282;
    *(uint8_t*)0x7fff001feec2 = t283;
    *(uint8_t*)0x7fff001feec1 = t284;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t285;
    *(uint8_t*)0x7fff001feee6 = t286;
    *(uint8_t*)0x7fff001feee5 = t287;
    *(uint8_t*)0x7fff001feee4 = t288;
    *(uint8_t*)0x7fff001feee3 = t289;
    *(uint8_t*)0x7fff001feee2 = t290;
    *(uint8_t*)0x7fff001feee1 = t291;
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
    *(uint8_t*)0x7fff001feeff = t292;
    *(uint8_t*)0x7fff001feefe = t293;
    *(uint8_t*)0x7fff001feefd = t294;
    *(uint8_t*)0x7fff001feefc = t295;
    *(uint8_t*)0x7fff001feefb = t296;
    *(uint8_t*)0x7fff001feefa = t297;
    *(uint8_t*)0x7fff001feef9 = t298;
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
    *(uint8_t*)0x7fff001fef0f = t299;
    *(uint8_t*)0x7fff001fef0e = t300;
    *(uint8_t*)0x7fff001fef0d = t301;
    *(uint8_t*)0x7fff001fef0c = t302;
    *(uint8_t*)0x7fff001fef0b = t303;
    *(uint8_t*)0x7fff001fef0a = t304;
    *(uint8_t*)0x7fff001fef09 = t305;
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
    *(uint8_t*)0x7fff001fef37 = t306;
    *(uint8_t*)0x7fff001fef36 = t307;
    *(uint8_t*)0x7fff001fef35 = t308;
    *(uint8_t*)0x7fff001fef34 = t309;
    *(uint8_t*)0x7fff001fef33 = t310;
    *(uint8_t*)0x7fff001fef32 = t311;
    *(uint8_t*)0x7fff001fef31 = t312;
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
    *(uint8_t*)0x7fff001fef67 = t313;
    *(uint8_t*)0x7fff001fef66 = t314;
    *(uint8_t*)0x7fff001fef65 = t315;
    *(uint8_t*)0x7fff001fef64 = t316;
    *(uint8_t*)0x7fff001fef63 = t317;
    *(uint8_t*)0x7fff001fef62 = t318;
    *(uint8_t*)0x7fff001fef61 = t319;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t320;
    *(uint8_t*)0x7fff001fef7e = t321;
    *(uint8_t*)0x7fff001fef7d = t322;
    *(uint8_t*)0x7fff001fef7c = t323;
    *(uint8_t*)0x7fff001fef7b = t324;
    *(uint8_t*)0x7fff001fef7a = t325;
    *(uint8_t*)0x7fff001fef79 = t326;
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
    *(uint8_t*)0x7fff001fefbf = t327;
    *(uint8_t*)0x7fff001fefbe = t328;
    *(uint8_t*)0x7fff001fefbd = t329;
    *(uint8_t*)0x7fff001fefbc = t330;
    *(uint8_t*)0x7fff001fefbb = t331;
    *(uint8_t*)0x7fff001fefba = t332;
    *(uint8_t*)0x7fff001fefb9 = t333;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180405a7a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181236f83: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181236f8e: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x65110b5818d956f2c0dd44ab6fa0772;

    // 0x181236fa4: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x180e80199: push rbp
    *(uint8_t*)0x7fff001fee37 = t327;
    *(uint8_t*)0x7fff001fee36 = t328;
    *(uint8_t*)0x7fff001fee35 = t329;
    *(uint8_t*)0x7fff001fee34 = t330;
    *(uint8_t*)0x7fff001fee33 = t331;
    *(uint8_t*)0x7fff001fee32 = t332;
    *(uint8_t*)0x7fff001fee31 = t333;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e801bb: cmp r8, rax
    *(bytes<0>*)<sym> = 0x16191ffe7ed1bbfb;

    // 0x180e801be: setb byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x180e801cc: cmp r8, rax
    *(bytes<0>*)<sym> = 0x660596beea946ed3;

    // 0x180e801cf: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x180e801df: cmp r8, rax
    *(bytes<0>*)<sym> = 0x16191ffe7ed1bbfc;

    // 0x180e801e5: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2862;

    // 0x180e801f3: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7d8ce9c5a78c0e39;

    // 0x180e801f9: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x180e80208: cmp r8, rax
    *(bytes<0>*)<sym> = 0x660596beea946ed4;

    // 0x180e8021d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7d8ce9c5a78c0e3a;

    // 0x180e80249: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2948;

    // 0x180e80265: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2989;

    // 0x180e80270: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2931;

    // 0x180e80289: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2910;

    // 0x180e802a3: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t334;
    *(uint8_t*)0x7fff001fedae = t335;
    *(uint8_t*)0x7fff001fedad = t336;
    *(uint8_t*)0x7fff001fedac = t337;
    *(uint8_t*)0x7fff001fedab = t338;
    *(uint8_t*)0x7fff001fedaa = t339;
    *(uint8_t*)0x7fff001feda9 = t340;
    *(uint64_t*)0x7fff001feda8 = v3059;

    // 0x180e802bb: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x7f;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xb6;
    *(uint64_t*)0x7fff001fedc0 = v3027;

    // 0x180e802c7: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = t341;
    *(uint8_t*)0x7fff001fec3e = t342;
    *(uint8_t*)0x7fff001fec3d = t343;
    *(uint8_t*)0x7fff001fec3c = t344;
    *(uint8_t*)0x7fff001fec3b = t345;
    *(uint8_t*)0x7fff001fec3a = t346;
    *(uint8_t*)0x7fff001fec39 = t347;
    *(uint64_t*)0x7fff001fec38 = v3097;

    // 0x180e802d1: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3116;

    // 0x180e802ee: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = 0x13;
    *(uint8_t*)0x7fff001fec06 = 0x9a;
    *(uint8_t*)0x7fff001fec05 = 0x53;
    *(uint8_t*)0x7fff001fec04 = 0x24;
    *(uint8_t*)0x7fff001fec03 = 0x1f;
    *(uint8_t*)0x7fff001fec02 = 0xb2;
    *(uint8_t*)0x7fff001fec01 = 0x51;
    *(uint64_t*)0x7fff001fec00 = v3137;

    // 0x180e802fc: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x51;
    *(uint8_t*)0x7fff001fed4e = 0x2d;
    *(uint8_t*)0x7fff001fed4d = 0xf4;
    *(uint8_t*)0x7fff001fed4c = 0xa8;
    *(uint8_t*)0x7fff001fed4b = 0xfa;
    *(uint8_t*)0x7fff001fed4a = 0x50;
    *(uint8_t*)0x7fff001fed49 = 0xa1;
    *(uint64_t*)0x7fff001fed48 = v3164;

    // 0x180e80308: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t348;
    *(uint8_t*)0x7fff001fec96 = t349;
    *(uint8_t*)0x7fff001fec95 = t350;
    *(uint8_t*)0x7fff001fec94 = t351;
    *(uint8_t*)0x7fff001fec93 = t352;
    *(uint8_t*)0x7fff001fec92 = t353;
    *(uint8_t*)0x7fff001fec91 = t354;
    *(uint64_t*)0x7fff001fec90 = v3177;

    // 0x180e80314: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3190;

    // 0x180e80320: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3203;

    // 0x180e8032c: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3216;

    // 0x180e80338: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3229;

    // 0x180e80344: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t355;
    *(uint8_t*)0x7fff001fec5e = t356;
    *(uint8_t*)0x7fff001fec5d = t357;
    *(uint8_t*)0x7fff001fec5c = t358;
    *(uint8_t*)0x7fff001fec5b = t359;
    *(uint8_t*)0x7fff001fec5a = t360;
    *(uint8_t*)0x7fff001fec59 = t361;
    *(uint64_t*)0x7fff001fec58 = v3242;

    // 0x180e80353: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3255;

    // 0x180e80362: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t362;
    *(uint8_t*)0x7fff001fed56 = t363;
    *(uint8_t*)0x7fff001fed55 = t364;
    *(uint8_t*)0x7fff001fed54 = t365;
    *(uint8_t*)0x7fff001fed53 = t366;
    *(uint8_t*)0x7fff001fed52 = t367;
    *(uint8_t*)0x7fff001fed51 = t368;
    *(uint64_t*)0x7fff001fed50 = v3268;

    // 0x180e80371: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = t369;
    *(uint8_t*)0x7fff001fec36 = t370;
    *(uint8_t*)0x7fff001fec35 = t371;
    *(uint8_t*)0x7fff001fec34 = t372;
    *(uint8_t*)0x7fff001fec33 = t373;
    *(uint8_t*)0x7fff001fec32 = t374;
    *(uint8_t*)0x7fff001fec31 = t375;
    *(uint64_t*)0x7fff001fec30 = v3281;

    // 0x180e80380: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t376;
    *(uint8_t*)0x7fff001fedce = t377;
    *(uint8_t*)0x7fff001fedcd = t378;
    *(uint8_t*)0x7fff001fedcc = t379;
    *(uint8_t*)0x7fff001fedcb = t380;
    *(uint8_t*)0x7fff001fedca = t381;
    *(uint8_t*)0x7fff001fedc9 = t382;
    *(uint64_t*)0x7fff001fedc8 = v3294;

    // 0x180e80394: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3309;

    // 0x180e803a3: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3322;

    // 0x180e803b2: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v3335;

    // 0x180e803c1: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3348;

    // 0x180e803d0: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3361;

    // 0x180e803df: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3374;

    // 0x180e803f3: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x2c;
    *(uint8_t*)0x7fff001fec0e = 0xd;
    *(uint8_t*)0x7fff001fec0d = 0xd4;
    *(uint8_t*)0x7fff001fec0c = 0x4a;
    *(uint8_t*)0x7fff001fec0b = 0xb6;
    *(uint8_t*)0x7fff001fec0a = 0xfa;
    *(uint8_t*)0x7fff001fec09 = 0x7;
    *(uint64_t*)0x7fff001fec08 = v3389;

    // 0x180e80452: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0xba;
    *(uint8_t*)0x7fff001fee06 = 0xde;
    *(uint8_t*)0x7fff001fee05 = 0x96;
    *(uint8_t*)0x7fff001fee04 = 0xbb;
    *(uint8_t*)0x7fff001fee03 = 0xb0;
    *(uint8_t*)0x7fff001fee02 = 0x82;
    *(uint8_t*)0x7fff001fee01 = 0x65;
    *(uint64_t*)0x7fff001fee00 = v3031;

    // 0x180e80456: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x2e;
    *(uint8_t*)0x7fff001fec46 = 0xe3;
    *(uint8_t*)0x7fff001fec45 = 0xc4;
    *(uint8_t*)0x7fff001fec44 = 0x97;
    *(uint8_t*)0x7fff001fec43 = 0xb2;
    *(uint8_t*)0x7fff001fec42 = 0x4;
    *(uint8_t*)0x7fff001fec41 = 0x62;
    *(uint64_t*)0x7fff001fec40 = v3461;

    // 0x180e8046a: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0xa8;
    *(uint8_t*)0x7fff001fec56 = 0x48;
    *(uint8_t*)0x7fff001fec55 = 0x6c;
    *(uint8_t*)0x7fff001fec54 = 0x84;
    *(uint8_t*)0x7fff001fec53 = 0x14;
    *(uint8_t*)0x7fff001fec52 = 0x49;
    *(uint8_t*)0x7fff001fec51 = 0x26;
    *(uint64_t*)0x7fff001fec50 = v3494;

    // 0x180e80474: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = t383;
    *(uint8_t*)0x7fff001fec4e = t384;
    *(uint8_t*)0x7fff001fec4d = t385;
    *(uint8_t*)0x7fff001fec4c = t386;
    *(uint8_t*)0x7fff001fec4b = t387;
    *(uint8_t*)0x7fff001fec4a = t388;
    *(uint8_t*)0x7fff001fec49 = t389;
    *(uint64_t*)0x7fff001fec48 = v3513;

    // 0x180e80485: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t390;
    *(uint8_t*)0x7fff001fed9e = t391;
    *(uint8_t*)0x7fff001fed9d = t392;
    *(uint8_t*)0x7fff001fed9c = t393;
    *(uint8_t*)0x7fff001fed9b = t394;
    *(uint8_t*)0x7fff001fed9a = t395;
    *(uint8_t*)0x7fff001fed99 = t396;
    *(uint64_t*)0x7fff001fed98 = v3307;

    // 0x180e80492: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t397;
    *(uint8_t*)0x7fff001fede6 = t398;
    *(uint8_t*)0x7fff001fede5 = t399;
    *(uint8_t*)0x7fff001fede4 = t400;
    *(uint8_t*)0x7fff001fede3 = t401;
    *(uint8_t*)0x7fff001fede2 = t402;
    *(uint8_t*)0x7fff001fede1 = t403;
    *(uint64_t*)0x7fff001fede0 = v3547;

    // 0x180e804a4: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t404;
    *(uint8_t*)0x7fff001fee26 = t405;
    *(uint8_t*)0x7fff001fee25 = t406;
    *(uint8_t*)0x7fff001fee24 = t407;
    *(uint8_t*)0x7fff001fee23 = t408;
    *(uint8_t*)0x7fff001fee22 = t409;
    *(uint8_t*)0x7fff001fee21 = t410;
    *(uint64_t*)0x7fff001fee20 = v3576;

    // 0x180e804a8: cmp rax, rcx
    *(bytes<0>*)<sym> = t411;

    // 0x180e804ab: adc r14d, 0
    *(bytes<0>*)<sym> = t412;

    // 0x180e804b6: mov eax, ebx
    *(bytes<0>*)<sym> = t413;

    // 0x180e804c1: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3643;

    // 0x180e804c9: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t414;
    *(uint8_t*)0x7fff001fee0e = t415;
    *(uint8_t*)0x7fff001fee0d = t416;
    *(uint8_t*)0x7fff001fee0c = t417;
    *(uint8_t*)0x7fff001fee0b = t418;
    *(uint8_t*)0x7fff001fee0a = t419;
    *(uint8_t*)0x7fff001fee09 = t420;
    *(uint64_t*)0x7fff001fee08 = v3656;

    // 0x180e804d4: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x74;
    *(uint32_t*)0x7fff001fed68 = 0x74;

    // 0x180e804dd: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3689;

    // 0x180e804e1: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xee;
    *(uint64_t*)0x7fff001fec70 = v2673;

    // 0x180e80534: cmp cx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8053d: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e80565: cmp r8w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e80570: test r9d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e80581: cmp r10w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8058c: test edx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e805e3: cmp rcx, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t421;

    // 0x180e805eb: adc edi, 0
    *(bytes<0>*)<sym> = t422;

    // 0x180e8060f: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t423;
    *(uint8_t*)0x7fff001fee26 = t424;
    *(uint8_t*)0x7fff001fee25 = t425;
    *(uint8_t*)0x7fff001fee24 = t426;
    *(uint8_t*)0x7fff001fee23 = t427;
    *(uint8_t*)0x7fff001fee22 = t428;
    *(uint8_t*)0x7fff001fee21 = t429;
    *(uint64_t*)0x7fff001fee20 = v4123;

    // 0x180e8067d: mov qword ptr [rbp - 0x1a8], r12
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4221;

    // 0x180e8069d: cmp si, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e806a5: cmp r14w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e806cf: cmp r10w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e806da: test r9d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e806eb: cmp r15w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e806f6: test edi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e80726: mov dword ptr [r11 + rax], ecx
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x180e8074f: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xf2;
    *(uint64_t*)0x7fff001fec98 = v4626;

    // 0x180e80772: mov byte ptr [rax + rbx], r9b
    *(uint8_t*)0x7fff001ff230 = t430;
    *(uint8_t*)0x7fff001ff230 = t430;

    // 0x180e80806: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4830;

    // 0x180e8083b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4871;

    // 0x180e8085c: cmp rsi, r10
    *(bytes<0>*)<sym> = v4934;

    // 0x180e80865: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180e808df: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e808e9: mov dword ptr [rbp - 0xc0], edi
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x1;
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x180e808ff: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v5048;

    // 0x180e80925: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5097;

    // 0x180e80935: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8093c: mov dword ptr [rbp - 0xc4], esi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint32_t*)0x7fff001fed6c = 0x1;

    // 0x180e80971: mov dword ptr [rbp - 0x48], esi
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x180e80981: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8098c: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint32_t*)0x7fff001fed74 = 0x1;

    // 0x180e80a2a: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x87;
    *(uint8_t*)0x7fff001fecc6 = 0x7f;
    *(uint8_t*)0x7fff001fecc5 = 0x8c;
    *(uint8_t*)0x7fff001fecc4 = 0x86;
    *(uint8_t*)0x7fff001fecc3 = 0x69;
    *(uint8_t*)0x7fff001fecc2 = 0xf1;
    *(uint8_t*)0x7fff001fecc1 = 0x8b;
    *(uint64_t*)0x7fff001fecc0 = v5507;

    // 0x180e80a46: cmp rsi, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v5532;

    // 0x180e80a58: mov qword ptr [rbp - 0x180], r13
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5562;

    // 0x180e80ac7: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0xe;
    *(uint8_t*)0x7fff001fecee = 0xc1;
    *(uint8_t*)0x7fff001feced = 0xe5;
    *(uint8_t*)0x7fff001fecec = 0x4e;
    *(uint8_t*)0x7fff001feceb = 0x2e;
    *(uint8_t*)0x7fff001fecea = 0xeb;
    *(uint8_t*)0x7fff001fece9 = 0x4e;
    *(uint64_t*)0x7fff001fece8 = v5702;

    // 0x180e80b5c: mov qword ptr [rbp - 0x188], r15
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4845;

    // 0x180e80b6d: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5901;

    // 0x180e80b77: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = 0xde;
    *(uint8_t*)0x7fff001feca6 = 0x37;
    *(uint8_t*)0x7fff001feca5 = 0x84;
    *(uint8_t*)0x7fff001feca4 = 0x17;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0xcf;
    *(uint8_t*)0x7fff001feca1 = 0x8f;
    *(uint64_t*)0x7fff001feca0 = v5920;

    // 0x180e80b9c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1252b3ce6bda986a;

    // 0x180e80ba3: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5979;

    // 0x180e80bb0: mov dword ptr [rbp - 0xb8], ebx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x180e80bf1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc6293855418d7e0b;

    // 0x180e80bf8: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6078;

    // 0x180e80c02: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x180e80c45: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc4ed88b68d6b5bcd;

    // 0x180e80c4b: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6186;

    // 0x180e80c59: mov dword ptr [rbp - 0xb4], esi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x180e80cc4: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6318;

    // 0x180e80cd9: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6344;

    // 0x180e80d00: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t431;
    *(uint8_t*)0x7fff001fecfe = t432;
    *(uint8_t*)0x7fff001fecfd = t433;
    *(uint8_t*)0x7fff001fecfc = t434;
    *(uint8_t*)0x7fff001fecfb = t435;
    *(uint8_t*)0x7fff001fecfa = t436;
    *(uint8_t*)0x7fff001fecf9 = t437;
    *(uint64_t*)0x7fff001fecf8 = v6392;

    // 0x180e80d0a: mov dword ptr [rbp - 0xb0], ebx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = t438;
    *(uint32_t*)0x7fff001fed80 = t439;

    // 0x180e80d4c: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t440;
    *(uint8_t*)0x7fff001fed06 = t441;
    *(uint8_t*)0x7fff001fed05 = t442;
    *(uint8_t*)0x7fff001fed04 = t443;
    *(uint8_t*)0x7fff001fed03 = t444;
    *(uint8_t*)0x7fff001fed02 = t445;
    *(uint8_t*)0x7fff001fed01 = t446;
    *(uint64_t*)0x7fff001fed00 = v6479;

    // 0x180e80d57: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = t447;
    *(uint8_t*)0x7fff001fee2d = t447;

    // 0x180e80d9f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t448;
    *(uint8_t*)0x7fff001fed0e = t449;
    *(uint8_t*)0x7fff001fed0d = t450;
    *(uint8_t*)0x7fff001fed0c = t451;
    *(uint8_t*)0x7fff001fed0b = t452;
    *(uint8_t*)0x7fff001fed0a = t453;
    *(uint8_t*)0x7fff001fed09 = t454;
    *(uint64_t*)0x7fff001fed08 = v6584;

    // 0x180e80daa: mov r10d, edi
    *(bytes<0>*)<sym> = t455;

    // 0x180e80dad: mov dword ptr [rbp - 0xac], edi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = t456;
    *(uint32_t*)0x7fff001fed84 = t455;

    // 0x180e80de2: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t457;
    *(uint8_t*)0x7fff001fecd6 = t458;
    *(uint8_t*)0x7fff001fecd5 = t459;
    *(uint8_t*)0x7fff001fecd4 = t460;
    *(uint8_t*)0x7fff001fecd3 = t461;
    *(uint8_t*)0x7fff001fecd2 = t462;
    *(uint8_t*)0x7fff001fecd1 = t463;
    *(uint64_t*)0x7fff001fecd0 = v6665;

    // 0x180e80dff: movzx eax, bl
    *(bytes<0>*)<sym> = t464;
    *(bytes<0>*)<sym> = t465;

    // 0x180e80e02: and eax, r10d
    *(bytes<0>*)<sym> = t466;

    // 0x180e80e08: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t467;
    *(uint8_t*)0x7fff001fee26 = t468;
    *(uint8_t*)0x7fff001fee25 = t469;
    *(uint8_t*)0x7fff001fee24 = t470;
    *(uint8_t*)0x7fff001fee23 = t471;
    *(uint8_t*)0x7fff001fee22 = t472;
    *(uint8_t*)0x7fff001fee21 = t473;
    *(uint64_t*)0x7fff001fee20 = v6716;

    // 0x180e80e9c: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xfd;
    *(uint8_t*)0x7fff001fed16 = 0x43;
    *(uint8_t*)0x7fff001fed15 = 0x93;
    *(uint8_t*)0x7fff001fed14 = 0x2b;
    *(uint8_t*)0x7fff001fed13 = 0x14;
    *(uint8_t*)0x7fff001fed12 = 0xa7;
    *(uint8_t*)0x7fff001fed11 = 0x9;
    *(uint64_t*)0x7fff001fed10 = v6892;

    // 0x180e80ea7: mov dword ptr [rbp - 0xa8], edi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180e80ee9: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x16;
    *(uint8_t*)0x7fff001fed1e = 0x1b;
    *(uint8_t*)0x7fff001fed1d = 0x5c;
    *(uint8_t*)0x7fff001fed1c = 0x61;
    *(uint8_t*)0x7fff001fed1b = 0x89;
    *(uint8_t*)0x7fff001fed1a = 0x1c;
    *(uint8_t*)0x7fff001fed19 = 0x8d;
    *(uint64_t*)0x7fff001fed18 = v6979;

    // 0x180e80ef4: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180e80f41: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x5f;
    *(uint8_t*)0x7fff001fed26 = 0xdd;
    *(uint8_t*)0x7fff001fed25 = 0xab;
    *(uint8_t*)0x7fff001fed24 = 0xfd;
    *(uint8_t*)0x7fff001fed23 = 0x7d;
    *(uint8_t*)0x7fff001fed22 = 0xd3;
    *(uint8_t*)0x7fff001fed21 = 0x68;
    *(uint64_t*)0x7fff001fed20 = v7086;

    // 0x180e80f4c: mov dword ptr [rbp - 0xa4], edi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x180e80f81: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x8;
    *(uint8_t*)0x7fff001fecde = 0x8e;
    *(uint8_t*)0x7fff001fecdd = 0xf1;
    *(uint8_t*)0x7fff001fecdc = 0x30;
    *(uint8_t*)0x7fff001fecdb = 0xc9;
    *(uint8_t*)0x7fff001fecda = 0xc9;
    *(uint8_t*)0x7fff001fecd9 = 0x85;
    *(uint64_t*)0x7fff001fecd8 = v7164;

    // 0x180e80f8d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7184;

    // 0x180e8102b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7375;

    // 0x180e81040: cmp r10, rcx
    *(bytes<0>*)<sym> = t474;

    // 0x180e81080: cmp r14, rcx
    *(bytes<0>*)<sym> = t475;

    // 0x180e81086: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t476;
    *(uint8_t*)0x7fff001fee2f = t476;

    // 0x180e810c2: cmp r14, rcx
    *(bytes<0>*)<sym> = t477;

    // 0x180e810cc: movzx r14d, dl
    *(bytes<0>*)<sym> = t478;
    *(bytes<0>*)<sym> = t479;

    // 0x180e810d0: and r14d, r12d
    *(bytes<0>*)<sym> = t480;

    // 0x180e81100: and r14d, r12d
    *(bytes<0>*)<sym> = t481;

    // 0x180e81103: and r14d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t482;

    // 0x180e81142: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t483;
    *(uint8_t*)0x7fff001fedee = t484;
    *(uint8_t*)0x7fff001feded = t485;
    *(uint8_t*)0x7fff001fedec = t486;
    *(uint8_t*)0x7fff001fedeb = t487;
    *(uint8_t*)0x7fff001fedea = t488;
    *(uint8_t*)0x7fff001fede9 = t489;
    *(uint64_t*)0x7fff001fede8 = v7630;

    // 0x180e8114d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t490;
    *(uint8_t*)0x7fff001fee0e = t491;
    *(uint8_t*)0x7fff001fee0d = t492;
    *(uint8_t*)0x7fff001fee0c = t493;
    *(uint8_t*)0x7fff001fee0b = t494;
    *(uint8_t*)0x7fff001fee0a = t495;
    *(uint8_t*)0x7fff001fee09 = t496;
    *(uint64_t*)0x7fff001fee08 = v7738;

    // 0x180e81189: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7787;

    // 0x180e81198: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t497;
    *(uint8_t*)0x7fff001fedfe = t498;
    *(uint8_t*)0x7fff001fedfd = t499;
    *(uint8_t*)0x7fff001fedfc = t500;
    *(uint8_t*)0x7fff001fedfb = t501;
    *(uint8_t*)0x7fff001fedfa = t502;
    *(uint8_t*)0x7fff001fedf9 = t503;
    *(uint64_t*)0x7fff001fedf8 = v7814;

    // 0x180e811aa: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t504;
    *(uint8_t*)0x7fff001fedae = t505;
    *(uint8_t*)0x7fff001fedad = t506;
    *(uint8_t*)0x7fff001fedac = t507;
    *(uint8_t*)0x7fff001fedab = t508;
    *(uint8_t*)0x7fff001fedaa = t509;
    *(uint8_t*)0x7fff001feda9 = t510;
    *(uint64_t*)0x7fff001feda8 = v7848;

    // 0x180e811b8: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t511;
    *(uint8_t*)0x7fff001fed2e = t512;
    *(uint8_t*)0x7fff001fed2d = t513;
    *(uint8_t*)0x7fff001fed2c = t514;
    *(uint8_t*)0x7fff001fed2b = t515;
    *(uint8_t*)0x7fff001fed2a = t516;
    *(uint8_t*)0x7fff001fed29 = t517;
    *(uint64_t*)0x7fff001fed28 = v7870;

    // 0x180e811d4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t518;
    *(uint8_t*)0x7fff001fedce = t519;
    *(uint8_t*)0x7fff001fedcd = t520;
    *(uint8_t*)0x7fff001fedcc = t521;
    *(uint8_t*)0x7fff001fedcb = t522;
    *(uint8_t*)0x7fff001fedca = t523;
    *(uint8_t*)0x7fff001fedc9 = t524;
    *(uint64_t*)0x7fff001fedc8 = v7905;

    // 0x180e8125e: mov eax, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t455;

    // 0x180e8126a: movzx eax, al
    *(bytes<0>*)<sym> = t525;
    *(bytes<0>*)<sym> = t526;

    // 0x180e8126d: mov ecx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t439;

    // 0x180e81273: and ecx, eax
    *(bytes<0>*)<sym> = t527;

    // 0x180e81275: or ecx, edx
    *(bytes<0>*)<sym> = t528;

    // 0x180e8128a: movzx r14d, al
    *(bytes<0>*)<sym> = t529;
    *(bytes<0>*)<sym> = t530;

    // 0x180e8128e: and r14d, dword ptr [rbp - 0xc4]
    *(bytes<0>*)<sym> = t531;

    // 0x180e81295: or r14d, edx
    *(bytes<0>*)<sym> = t532;

    // 0x180e812ef: mov qword ptr [rax + rdi], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8237;

    // 0x180e8135a: or r15d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t533;

    // 0x180e813b7: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t534;
    *(uint8_t*)0x7fff001fee46 = t535;
    *(uint8_t*)0x7fff001fee45 = t536;
    *(uint8_t*)0x7fff001fee44 = t537;
    *(uint8_t*)0x7fff001fee43 = t538;
    *(uint8_t*)0x7fff001fee42 = t539;
    *(uint8_t*)0x7fff001fee41 = t540;
    *(uint64_t*)0x7fff001fee40 = v8450;

    // 0x180e813c2: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t541;
    *(uint8_t*)0x7fff001fee4e = t542;
    *(uint8_t*)0x7fff001fee4d = t543;
    *(uint8_t*)0x7fff001fee4c = t544;
    *(uint8_t*)0x7fff001fee4b = t545;
    *(uint8_t*)0x7fff001fee4a = t546;
    *(uint8_t*)0x7fff001fee49 = t547;
    *(uint64_t*)0x7fff001fee48 = v8463;

    // 0x180e813cb: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t548;
    *(uint8_t*)0x7fff001fee7e = t549;
    *(uint8_t*)0x7fff001fee7d = t550;
    *(uint8_t*)0x7fff001fee7c = t551;
    *(uint8_t*)0x7fff001fee7b = t552;
    *(uint8_t*)0x7fff001fee7a = t553;
    *(uint8_t*)0x7fff001fee79 = t554;
    *(uint64_t*)0x7fff001fee78 = v8476;

    // 0x180e813d0: mov qword ptr [r12 + 0x60], r10
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v8199;

    // 0x180e813d5: mov qword ptr [r12 + 0x58], r13
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v8191;

    // 0x180e813da: mov qword ptr [r12 + 0x70], r8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v8281;

    // 0x180e813df: mov qword ptr [r12 + 0x68], r9
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v8273;

    // 0x180e813e4: mov qword ptr [r12 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t555;
    *(uint8_t*)0x7fff001feebe = t556;
    *(uint8_t*)0x7fff001feebd = t557;
    *(uint8_t*)0x7fff001feebc = t558;
    *(uint8_t*)0x7fff001feebb = t559;
    *(uint8_t*)0x7fff001feeba = t560;
    *(uint8_t*)0x7fff001feeb9 = t561;
    *(uint64_t*)0x7fff001feeb8 = v8404;

    // 0x180e813fd: movzx eax, al
    *(bytes<0>*)<sym> = t562;
    *(bytes<0>*)<sym> = t563;

    // 0x180e81432: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t564;
    *(uint8_t*)0x7fff001feec6 = t565;
    *(uint8_t*)0x7fff001feec5 = t566;
    *(uint8_t*)0x7fff001feec4 = t567;
    *(uint8_t*)0x7fff001feec3 = t568;
    *(uint8_t*)0x7fff001feec2 = t569;
    *(uint8_t*)0x7fff001feec1 = t570;
    *(uint64_t*)0x7fff001feec0 = v8621;

    // 0x180e81460: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8663;

    // 0x180e814a0: mov qword ptr [r12 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t571;
    *(uint8_t*)0x7fff001feee6 = t572;
    *(uint8_t*)0x7fff001feee5 = t573;
    *(uint8_t*)0x7fff001feee4 = t574;
    *(uint8_t*)0x7fff001feee3 = t575;
    *(uint8_t*)0x7fff001feee2 = t576;
    *(uint8_t*)0x7fff001feee1 = t577;
    *(uint64_t*)0x7fff001feee0 = v8708;

    // 0x180e814f0: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t578;
    *(uint8_t*)0x7fff001feefe = t579;
    *(uint8_t*)0x7fff001feefd = t580;
    *(uint8_t*)0x7fff001feefc = t581;
    *(uint8_t*)0x7fff001feefb = t582;
    *(uint8_t*)0x7fff001feefa = t583;
    *(uint8_t*)0x7fff001feef9 = t584;
    *(uint64_t*)0x7fff001feef8 = v8784;

    // 0x180e815c7: mov qword ptr [r12 + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t585;
    *(uint8_t*)0x7fff001fef0e = t586;
    *(uint8_t*)0x7fff001fef0d = t587;
    *(uint8_t*)0x7fff001fef0c = t588;
    *(uint8_t*)0x7fff001fef0b = t589;
    *(uint8_t*)0x7fff001fef0a = t590;
    *(uint8_t*)0x7fff001fef09 = t591;
    *(uint64_t*)0x7fff001fef08 = v8897;

    // 0x180e815cf: mov qword ptr [r12 + 0x130], rdx
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v9004;

    // 0x180e81613: mov qword ptr [r12 + 0x128], rax
    *(uint64_t*)0x7fff001fef68 = v8996;

    // 0x180e81648: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t592;
    *(uint8_t*)0x7fff001fef9e = t593;
    *(uint8_t*)0x7fff001fef9d = t594;
    *(uint8_t*)0x7fff001fef9c = t595;
    *(uint8_t*)0x7fff001fef9b = t596;
    *(uint8_t*)0x7fff001fef9a = t597;
    *(uint8_t*)0x7fff001fef99 = t598;
    *(uint64_t*)0x7fff001fef98 = v9141;

    // 0x180e81650: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t599;
    *(uint8_t*)0x7fff001fef96 = t600;
    *(uint8_t*)0x7fff001fef95 = t601;
    *(uint8_t*)0x7fff001fef94 = t602;
    *(uint8_t*)0x7fff001fef93 = t603;
    *(uint8_t*)0x7fff001fef92 = t604;
    *(uint8_t*)0x7fff001fef91 = t605;
    *(uint64_t*)0x7fff001fef90 = v9131;

    // 0x180e816a0: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v9246;

    // 0x180e81747: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t606;
    *(uint8_t*)0x7fff001fefde = t607;
    *(uint8_t*)0x7fff001fefdd = t608;
    *(uint8_t*)0x7fff001fefdc = t609;
    *(uint8_t*)0x7fff001fefdb = t610;
    *(uint8_t*)0x7fff001fefda = t611;
    *(uint8_t*)0x7fff001fefd9 = t612;
    *(uint64_t*)0x7fff001fefd8 = v9425;

    // 0x180e817f3: mov qword ptr [r12 + 0x1a0], r9
    *(uint64_t*)0x7fff001fefe0 = v9578;

    // 0x180e8182f: mov qword ptr [r12 + 0x1a8], r10
    *(uint64_t*)0x7fff001fefe8 = v9643;

    // 0x180e8184d: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v9682;

    // 0x180e81869: mov qword ptr [r12 + 0x1b8], rax
    *(uint64_t*)0x7fff001feff8 = v9713;

    // 0x1803ba2fb: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xa3;
    *(uint64_t*)0x7fff001fee38 = 0x1803ba300;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    *(bytes<0>*)<sym> = t613;

    // 0x1803ba308: call 0x18000e5ba
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xa3;
    *(uint64_t*)0x7fff001feff8 = 0x1803ba30d;

    // 0x18000e5ba: push r15
    *(uint8_t*)0x7fff001feff7 = t614;
    *(uint8_t*)0x7fff001feff6 = t615;
    *(uint8_t*)0x7fff001feff5 = t616;
    *(uint8_t*)0x7fff001feff4 = t617;
    *(uint8_t*)0x7fff001feff3 = t618;
    *(uint8_t*)0x7fff001feff2 = t619;
    *(uint8_t*)0x7fff001feff1 = t620;
    *(uint64_t*)0x7fff001feff0 = v9926;

    // 0x18000e5bc: push r14
    *(uint8_t*)0x7fff001fefef = t621;
    *(uint8_t*)0x7fff001fefee = t622;
    *(uint8_t*)0x7fff001fefed = t623;
    *(uint8_t*)0x7fff001fefec = t624;
    *(uint8_t*)0x7fff001fefeb = t625;
    *(uint8_t*)0x7fff001fefea = t626;
    *(uint8_t*)0x7fff001fefe9 = t627;
    *(uint64_t*)0x7fff001fefe8 = v9930;

    // 0x18000e5be: push r13
    *(uint8_t*)0x7fff001fefe7 = t628;
    *(uint8_t*)0x7fff001fefe6 = t629;
    *(uint8_t*)0x7fff001fefe5 = t630;
    *(uint8_t*)0x7fff001fefe4 = t631;
    *(uint8_t*)0x7fff001fefe3 = t632;
    *(uint8_t*)0x7fff001fefe2 = t633;
    *(uint8_t*)0x7fff001fefe1 = t634;
    *(uint64_t*)0x7fff001fefe0 = v9950;

    // 0x18000e5c0: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9940;

    // 0x18000e5c2: push rsi
    *(uint8_t*)0x7fff001fefd7 = t635;
    *(uint8_t*)0x7fff001fefd6 = t636;
    *(uint8_t*)0x7fff001fefd5 = t637;
    *(uint8_t*)0x7fff001fefd4 = t638;
    *(uint8_t*)0x7fff001fefd3 = t639;
    *(uint8_t*)0x7fff001fefd2 = t640;
    *(uint8_t*)0x7fff001fefd1 = t641;
    *(uint64_t*)0x7fff001fefd0 = v9946;

    // 0x18000e5c3: push rdi
    *(uint8_t*)0x7fff001fefcf = t642;
    *(uint8_t*)0x7fff001fefce = t643;
    *(uint8_t*)0x7fff001fefcd = t644;
    *(uint8_t*)0x7fff001fefcc = t645;
    *(uint8_t*)0x7fff001fefcb = t646;
    *(uint8_t*)0x7fff001fefca = t647;
    *(uint8_t*)0x7fff001fefc9 = t648;
    *(uint64_t*)0x7fff001fefc8 = v9904;

    // 0x18000e5c4: push rbp
    *(uint8_t*)0x7fff001fefc7 = t649;
    *(uint8_t*)0x7fff001fefc6 = t650;
    *(uint8_t*)0x7fff001fefc5 = t651;
    *(uint8_t*)0x7fff001fefc4 = t652;
    *(uint8_t*)0x7fff001fefc3 = t653;
    *(uint8_t*)0x7fff001fefc2 = t654;
    *(uint8_t*)0x7fff001fefc1 = t655;
    *(uint64_t*)0x7fff001fefc0 = v9961;

    // 0x18000e5c5: push rbx
    *(uint8_t*)0x7fff001fefbf = t656;
    *(uint8_t*)0x7fff001fefbe = t657;
    *(uint8_t*)0x7fff001fefbd = t658;
    *(uint8_t*)0x7fff001fefbc = t659;
    *(uint8_t*)0x7fff001fefbb = t660;
    *(uint8_t*)0x7fff001fefba = t661;
    *(uint8_t*)0x7fff001fefb9 = t662;
    *(uint64_t*)0x7fff001fefb8 = v9938;

    // 0x18000e609: mov qword ptr [rsp + 0x40], r14
    *(uint8_t*)0x7fff001fefb7 = t663;
    *(uint8_t*)0x7fff001fefb6 = t664;
    *(uint8_t*)0x7fff001fefb5 = t665;
    *(uint8_t*)0x7fff001fefb4 = t666;
    *(uint8_t*)0x7fff001fefb3 = t667;
    *(uint8_t*)0x7fff001fefb2 = t668;
    *(uint8_t*)0x7fff001fefb1 = t669;
    *(uint64_t*)0x7fff001fefb0 = v10091;

    // 0x18000e663: cmp r15, rbx
    *(bytes<0>*)<sym> = t670;

    // 0x18000e66a: cmp rdx, rax
    *(bytes<0>*)<sym> = t671;

    // 0x18000e6aa: call r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0xe6;
    *(uint64_t*)0x7fff001fef68 = 0x18000e6ad;

    // 0xb86b692da1ac44ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0xb86b692da1ac44ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0xb86b692da1ac44f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0xb86b692da1ac44f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0xb86b692da1ac44f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0xb86b692da1ac44f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0xb86b692da1ac44f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0xb86b692da1ac44fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0xb86b692da1ac44fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0xb86b692da1ac44fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0xb86b692da1ac4500: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0xb86b692da1ac4502: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0xb86b692da1ac4504: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0xb86b692da1ac4506: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0xb86b692da1ac4508: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0xb86b692da1ac450a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0xb86b692da1ac450c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0xb86b692da1ac450e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0xb86b692da1ac4510: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0xb86b692da1ac4512: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0xb86b692da1ac4514: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0xb86b692da1ac4516: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0xb86b692da1ac4518: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0xb86b692da1ac451a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0xb86b692da1ac451c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0xb86b692da1ac451e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0xb86b692da1ac4520: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0xb86b692da1ac4522: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0xb86b692da1ac4524: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0xb86b692da1ac4526: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0xb86b692da1ac4528: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0xb86b692da1ac452a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0xb86b692da1ac452c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0xb86b692da1ac452e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0xb86b692da1ac4530: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0xb86b692da1ac4532: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0xb86b692da1ac4534: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0xb86b692da1ac4536: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0xb86b692da1ac4538: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0xb86b692da1ac453a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0xb86b692da1ac453c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;
```
