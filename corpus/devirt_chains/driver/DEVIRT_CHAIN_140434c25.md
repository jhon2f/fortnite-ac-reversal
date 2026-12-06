# Devirtualized pseudocode — chain driver_140434c25

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140434c25` |
| seed | `0xfa30c09c36682d43` |
| insns_emulated | `3519` |
| expected_insns | `918` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60ceec8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 905 |
| raw mem_writes | 6164 |
| stmts after lifting | 2139 |
| constant-only writes before fold | 1126 |
| constant-only writes after fold  | 1126 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 539 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60ceeca
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2053), 0x0)
    t2 = zext<?>(v3297)
    t3 = concat(extract<63:8>(v3298), 0x1)
    t4 = (v3966 ^ v3964)
    t5 = (v3968 * v3964)
    t6 = (v3979 >> 0x3c)
    t7 = (v3988 >> 0x20)
    t8 = (v3990 >> (zext<64>(extract<7:0>(v3981)) & 0x3f))
    t9 = (v4006 ^ v4004)
   t10 = (v4008 * v4004)
   t11 = (v4019 >> 0x3c)
   t12 = (v4028 >> 0x20)
   t13 = (v4030 >> (zext<64>(extract<7:0>(v4021)) & 0x3f))
   t14 = (v3997 ^ v3975)
   t15 = (v4044 * v3964)
   t16 = (v4037 ^ v4015)
   t17 = (v4055 * v4004)
   t18 = (v4062 ^ v4051)
   t19 = (v4073 + v4066)
   t20 = (v4085 ^ v4083)
   t21 = (v4087 * v4083)
   t22 = (v4098 >> 0x3c)
   t23 = (v4107 >> 0x20)
   t24 = (v4109 >> (zext<64>(extract<7:0>(v4100)) & 0x3f))
   t25 = (v4116 ^ v4094)
   t26 = (v4123 * v4083)
   t27 = (v4130 ^ v4051)
   t28 = (v4141 ^ v4134)
   t29 = (v4152 ^ v4150)
   t30 = (v4165 * v4150)
   t31 = (v4176 >> 0x3c)
   t32 = (v4185 >> 0x20)
   t33 = (v4187 >> (zext<64>(extract<7:0>(v4178)) & 0x3f))
   t34 = (v4194 ^ v4172)
   t35 = (v4201 * v4150)
   t36 = (v4208 ^ v4051)
   t37 = (v4219 ^ v4212)
   t38 = (v4221 | v4143)
   t39 = concat(0x0, ((v4240 == 1) ? 0x1 : 0x0))
   t40 = (v4246 ^ v4244)
   t41 = (v4248 * v4244)
   t42 = (v4259 >> 0x3c)
   t43 = (v4268 >> 0x20)
   t44 = (v4270 >> (zext<64>(extract<7:0>(v4261)) & 0x3f))
   t45 = (v4277 ^ v4255)
   t46 = (v4284 * v4244)
   t47 = (v4291 ^ v4051)
   t48 = concat(0x0, ((v4310 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4316)
   t50 = (v4075 * v4324)
   t51 = (v4633 - v4598)
   t52 = (v4643 + v4598)
   t53 = (v4755 - v4747)
   t54 = (v4765 + v4757)
   t55 = (v5009 - v4821)
   t56 = (v5234 - v4821)
   t57 = (v5236 - v5032)
   t58 = (v5256 ^ v5252)
   t59 = (v5258 * v5252)
   t60 = (v5269 >> 0x3c)
   t61 = (v5278 >> 0x20)
   t62 = (v5280 >> (zext<64>(extract<7:0>(v5271)) & 0x3f))
   t63 = (v5294 + v5244)
   t64 = (v5287 ^ v5265)
   t65 = (v5304 * v5252)
   t66 = (v5317 ^ v5315)
   t67 = (v5319 * v5315)
   t68 = (v5330 >> 0x3c)
   t69 = (v5339 >> 0x20)
   t70 = (v5341 >> (zext<64>(extract<7:0>(v5332)) & 0x3f))
   t71 = (v5348 ^ v5326)
   t72 = (v5355 * v5315)
   t73 = (v5311 ^ v5362)
   t74 = (v5373 ^ v5366)
   t75 = (v5384 ^ v5382)
   t76 = (v5386 * v5382)
   t77 = (v5397 >> 0x3c)
   t78 = (v5406 >> 0x20)
   t79 = (v5408 >> (zext<64>(extract<7:0>(v5399)) & 0x3f))
   t80 = (v5415 ^ v5393)
   t81 = (v5422 * v5382)
   t82 = (v5429 ^ v5362)
   t83 = (v5440 ^ v5433)
   t84 = (v5466 + v4821)
   t85 = (v5476 - v5468)
   t86 = (v5442 | v5375)
   t87 = concat(extract<63:8>(v5375), ((v5508 == 1) ? 0x1 : 0x0))
   t88 = (v5514 ^ v5512)
   t89 = (v5516 * v5512)
   t90 = (v5527 >> 0x3c)
   t91 = (v5536 >> 0x20)
   t92 = (v5538 >> (zext<64>(extract<7:0>(v5529)) & 0x3f))
   t93 = concat(extract<63:8>(v5375), (((v5508 == 1) ? 0x1 : 0x0) & 0x1))
   t94 = (v5545 ^ v5523)
   t95 = (v5559 * v5512)
   t96 = (v5566 ^ v5362)
   t97 = concat(0x0, ((v5592 == 1) ? 0x1 : 0x0))
   t98 = (v5254 ^ v5596)
   t99 = (v5598 * v5596)
  t100 = (v5609 >> 0x3c)
  t101 = (v5629 >> 0x20)
  t102 = (v5631 >> (zext<64>(extract<7:0>(v5611)) & 0x3f))
  t103 = zext<?>(v5646)
  t104 = zext<?>(v5649)
  t105 = (v5638 ^ v5605)
  t106 = (v5657 * v5596)
  t107 = (v5664 ^ v5362)
  t108 = (v5686 - v4821)
  t109 = (v5688 - v5032)
  t110 = (v5704 - v5499)
  t111 = (v5720 + v5712)
  t112 = (v5468 + v3097)
  t113 = (v5730 + v5499)
  t114 = (v5746 + v5738)
  t115 = (v5722 * v5650)
  t116 = (v5748 + v5756)
  t117 = zext<?>(v5785)
  t118 = zext<?>(v5788)
  t119 = zext<?>(v5796)
  t120 = zext<?>(v5805)
  t121 = zext<?>(v5810)
  t122 = zext<?>(v5818)
  t123 = zext<?>(v5827)
  t124 = zext<?>(v5836)
  t125 = zext<?>(v5845)
  t126 = (v5853 >> 0x1c)
  t127 = (v5862 >> 0x1b)
  t128 = zext<?>(v5873)
  t129 = concat(0x0, ((v5890 == 1) ? 0x1 : 0x0))
  t130 = concat(0x0, (((~(v5907) & ~(v5911)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v5915)
  t132 = zext<?>(v5926)
  t133 = zext<?>(v5931)
  t134 = zext<?>(v5939)
  t135 = zext<?>(v5948)
  t136 = zext<?>(v5957)
  t137 = (v5949 << 0x1c)
  t138 = (v5846 | v5965)
  t139 = (v5981 >> 0x38)
  t140 = (v5979 >> 0x37)
  t141 = concat(extract<63:8>(v5990), (extract<7:0>(v5990) & 0xcb))
  t142 = concat(0xd78ad, ((v6006 == 1) ? 0x1 : 0x0))
  t143 = concat(extract<63:8>(v5916), ((v6019 == 1) ? 0x1 : 0x0))
  t144 = concat(0x0, (((v5890 == 1) ? 0x1 : 0x0) & ((v6019 == 1) ? 0x1 : 0x0)))
  t145 = concat(0x0, ((((v5890 == 1) ? 0x1 : 0x0) & ((v6019 == 1) ? 0x1 : 0x0)) | ((v6006 == 1) ? 0x1 : 0x0)))
  t146 = concat(extract<63:8>(v5932), (((~(v6039) & ~(v6043)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v6047)
  t148 = zext<?>(v6055)
  t149 = concat(extract<63:8>(v5958), ((v6069 == 1) ? 0x1 : 0x0))
  t150 = concat(0x0, ((((~(v5907) & ~(v5911)) == 1) ? 0x1 : 0x0) & ((v6069 == 1) ? 0x1 : 0x0)))
  t151 = concat(0x0, (((((~(v5907) & ~(v5911)) == 1) ? 0x1 : 0x0) & ((v6069 == 1) ? 0x1 : 0x0)) | (((~(v6039) & ~(v6043)) == 1) ? 0x1 : 0x0)))
  t152 = concat(0x0, ((((((~(v5907) & ~(v5911)) == 1) ? 0x1 : 0x0) & ((v6069 == 1) ? 0x1 : 0x0)) | (((~(v6039) & ~(v6043)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5990) & 0xcb)))
  t153 = concat(0x0, (((((v5890 == 1) ? 0x1 : 0x0) & ((v6019 == 1) ? 0x1 : 0x0)) | ((v6006 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5983)))
  t154 = concat(0x0, ((((((v5890 == 1) ? 0x1 : 0x0) & ((v6019 == 1) ? 0x1 : 0x0)) | ((v6006 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5983)) - ((((((~(v5907) & ~(v5911)) == 1) ? 0x1 : 0x0) & ((v6069 == 1) ? 0x1 : 0x0)) | (((~(v6039) & ~(v6043)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5990) & 0xcb))))
  t155 = (v6111 & v5972)
  t156 = concat(0x0, (((((((v5890 == 1) ? 0x1 : 0x0) & ((v6019 == 1) ? 0x1 : 0x0)) | ((v6006 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5983)) - ((((((~(v5907) & ~(v5911)) == 1) ? 0x1 : 0x0) & ((v6069 == 1) ? 0x1 : 0x0)) | (((~(v6039) & ~(v6043)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5990) & 0xcb))) + 0x65))
  t157 = zext<?>(v6129)
  t158 = (v6130 << 0x38)
  t159 = (v6113 | v6132)
  t160 = (v6186 - v6139)
  t161 = -(v6139)
  t162 = (v6139 + v6198)
  t163 = (v6204 - v6198)
  t164 = (v6188 - v6198)
  t165 = (v6212 + v6238)
  t166 = (v6228 - v6238)
  t167 = (v6250 * v5650)
  t168 = (v6269 + v6242)
  t169 = (v6310 | v6236)
  t170 = concat(extract<63:8>(v6281), 0x1)
  t171 = concat(extract<63:8>(v6281), 0x0)
  t172 = (v6384 * v6377)
  t173 = (v6386 + v6300)
  t174 = (v6409 - v6411)
  t175 = (v6413 * v6377)
  t176 = (v6421 + v6411)
  t177 = (v6444 - v6446)
  t178 = (v6448 * v6377)
  t179 = (v6456 + v6446)
  t180 = (v6655 - v6657)
  t181 = (v6659 * v6377)
  t182 = (v6667 + v6657)
  t183 = (v6690 - v6692)
  t184 = (v6694 * v6377)
  t185 = (v6702 + v6692)
  t186 = (v6312 | v6179)
  t187 = (v6732 * v6725)
  t188 = (v6738 + v6734)
  t189 = (v6763 - v6765)
  t190 = (v6767 * v6377)
  t191 = (v6775 + v6765)
  t192 = (v6798 - v6800)
  t193 = (v6802 * v6377)
  t194 = (v6810 + v6800)
  t195 = -(v6837)
  t196 = (v6847 + v6837)
  t197 = (v6903 * v4317)
  t198 = (v6909 + v6905)
  t199 = (v6923 * v6925)
  t200 = (v6927 - v6851)
  t201 = (v6905 - v6919)
  t202 = (v6951 + v6943)
  t203 = (v6925 - v6851)
  t204 = (v6995 + v6987)
  t205 = (v7017 - v6851)
  t206 = (v7032 - v7009)
  t207 = (v7048 + v7040)
  t208 = (v6973 - v7009)
  t209 = (v7058 + v7009)
  t210 = (v7066 - v7084)
  t211 = (v7074 + v7084)
  t212 = (v7088 * v7104)
  t213 = (v7096 + v7106)
  t214 = (v7139 * v7104)
  t215 = (v7203 + v5668)
  t216 = (v7211 * v7104)
  t217 = (v7221 + v7229)
  t218 = (v7307 * v4317)
  t219 = (v6987 - v7005)
  t220 = (v7321 + v7313)
  t221 = (v7313 - v7331)
  t222 = (v7343 + v7335)
  t223 = (v7345 * v7104)
  t224 = (v7309 + v7266)
  t225 = (v7357 + v6919)
  t226 = (v7373 + v7005)
  t227 = (v7381 + v7331)
  t228 = (v7389 + v7353)
  t229 = (v7405 + v7397)
  t230 = (v7407 + v5760)
  t231 = (v7579 * v7577)
  t232 = (v7585 >> 0x20)
  t233 = (v7594 >> 0x3c)
  t234 = (v7587 >> (zext<64>(extract<7:0>(v7596)) & 0x3f))
  t235 = (v7603 ^ v7581)
  t236 = (v7610 * v7577)
  t237 = (v7617 ^ v7575)
  t238 = (v7628 * v7621)
  t239 = (v7634 ^ v7575)
  t240 = (v7636 ^ v7630)
  t241 = (v7650 * v7621)
  t242 = (v7656 ^ v7652)
  t243 = (v7665 * v7621)
  t244 = (v7671 - v7667)
  t245 = extract<63:56>(v2048)
  t246 = extract<55:48>(v2048)
  t247 = extract<47:40>(v2048)
  t248 = extract<39:32>(v2048)
  t249 = extract<31:24>(v2048)
  t250 = extract<23:16>(v2048)
  t251 = extract<15:8>(v2048)
  t252 = extract<63:56>(v2050)
  t253 = extract<55:48>(v2050)
  t254 = extract<47:40>(v2050)
  t255 = extract<39:32>(v2050)
  t256 = extract<31:24>(v2050)
  t257 = extract<23:16>(v2050)
  t258 = extract<15:8>(v2050)
  t259 = extract<63:56>(v2054)
  t260 = extract<55:48>(v2054)
  t261 = extract<47:40>(v2054)
  t262 = extract<39:32>(v2054)
  t263 = extract<31:24>(v2054)
  t264 = extract<23:16>(v2054)
  t265 = extract<15:8>(v2054)
  t266 = extract<63:56>(v2058)
  t267 = extract<55:48>(v2058)
  t268 = extract<47:40>(v2058)
  t269 = extract<39:32>(v2058)
  t270 = extract<31:24>(v2058)
  t271 = extract<23:16>(v2058)
  t272 = extract<15:8>(v2058)
  t273 = extract<63:56>(v2056)
  t274 = extract<55:48>(v2056)
  t275 = extract<47:40>(v2056)
  t276 = extract<39:32>(v2056)
  t277 = extract<31:24>(v2056)
  t278 = extract<23:16>(v2056)
  t279 = extract<15:8>(v2056)
  t280 = extract<63:56>(v2051)
  t281 = extract<55:48>(v2051)
  t282 = extract<47:40>(v2051)
  t283 = extract<39:32>(v2051)
  t284 = extract<31:24>(v2051)
  t285 = extract<23:16>(v2051)
  t286 = extract<15:8>(v2051)
  t287 = extract<63:56>(v2053)
  t288 = extract<55:48>(v2053)
  t289 = extract<47:40>(v2053)
  t290 = extract<39:32>(v2053)
  t291 = extract<31:24>(v2053)
  t292 = extract<23:16>(v2053)
  t293 = extract<15:8>(v2053)
  t294 = extract<63:56>(v2055)
  t295 = extract<55:48>(v2055)
  t296 = extract<47:40>(v2055)
  t297 = extract<39:32>(v2055)
  t298 = extract<31:24>(v2055)
  t299 = extract<23:16>(v2055)
  t300 = extract<15:8>(v2055)
  t301 = extract<63:56>(v2057)
  t302 = extract<55:48>(v2057)
  t303 = extract<47:40>(v2057)
  t304 = extract<39:32>(v2057)
  t305 = extract<31:24>(v2057)
  t306 = extract<23:16>(v2057)
  t307 = extract<15:8>(v2057)
  t308 = extract<63:56>(v2403)
  t309 = extract<55:48>(v2403)
  t310 = extract<47:40>(v2403)
  t311 = extract<39:32>(v2403)
  t312 = extract<31:24>(v2403)
  t313 = extract<23:16>(v2403)
  t314 = extract<15:8>(v2403)
  t315 = extract<63:56>(v2059)
  t316 = extract<55:48>(v2059)
  t317 = extract<47:40>(v2059)
  t318 = extract<39:32>(v2059)
  t319 = extract<31:24>(v2059)
  t320 = extract<23:16>(v2059)
  t321 = extract<15:8>(v2059)
  t322 = extract<63:56>(v2049)
  t323 = extract<55:48>(v2049)
  t324 = extract<47:40>(v2049)
  t325 = extract<39:32>(v2049)
  t326 = extract<31:24>(v2049)
  t327 = extract<23:16>(v2049)
  t328 = extract<15:8>(v2049)
  t329 = extract<63:56>(v3110)
  t330 = extract<55:48>(v3110)
  t331 = extract<47:40>(v3110)
  t332 = extract<39:32>(v3110)
  t333 = extract<31:24>(v3110)
  t334 = extract<23:16>(v3110)
  t335 = extract<15:8>(v3110)
  t336 = extract<63:56>(v3136)
  t337 = extract<55:48>(v3136)
  t338 = extract<47:40>(v3136)
  t339 = extract<39:32>(v3136)
  t340 = extract<31:24>(v3136)
  t341 = extract<23:16>(v3136)
  t342 = extract<15:8>(v3136)
  t343 = extract<63:56>(v3149)
  t344 = extract<55:48>(v3149)
  t345 = extract<47:40>(v3149)
  t346 = extract<39:32>(v3149)
  t347 = extract<31:24>(v3149)
  t348 = extract<23:16>(v3149)
  t349 = extract<15:8>(v3149)
  t350 = extract<63:56>(v3175)
  t351 = extract<55:48>(v3175)
  t352 = extract<47:40>(v3175)
  t353 = extract<39:32>(v3175)
  t354 = extract<31:24>(v3175)
  t355 = extract<23:16>(v3175)
  t356 = extract<15:8>(v3175)
  t357 = extract<63:56>(v3188)
  t358 = extract<55:48>(v3188)
  t359 = extract<47:40>(v3188)
  t360 = extract<39:32>(v3188)
  t361 = extract<31:24>(v3188)
  t362 = extract<23:16>(v3188)
  t363 = extract<15:8>(v3188)
  t364 = extract<63:56>(v3201)
  t365 = extract<55:48>(v3201)
  t366 = extract<47:40>(v3201)
  t367 = extract<39:32>(v3201)
  t368 = extract<31:24>(v3201)
  t369 = extract<23:16>(v3201)
  t370 = extract<15:8>(v3201)
  t371 = extract<63:56>(v3229)
  t372 = extract<55:48>(v3229)
  t373 = extract<47:40>(v3229)
  t374 = extract<39:32>(v3229)
  t375 = extract<31:24>(v3229)
  t376 = extract<23:16>(v3229)
  t377 = extract<15:8>(v3229)
  t378 = extract<63:56>(v3242)
  t379 = extract<55:48>(v3242)
  t380 = extract<47:40>(v3242)
  t381 = extract<39:32>(v3242)
  t382 = extract<31:24>(v3242)
  t383 = extract<23:16>(v3242)
  t384 = extract<15:8>(v3242)
  t385 = extract<31:0>(v2872)
  t386 = extract<63:56>(v3227)
  t387 = extract<55:48>(v3227)
  t388 = extract<47:40>(v3227)
  t389 = extract<39:32>(v3227)
  t390 = extract<31:24>(v3227)
  t391 = extract<23:16>(v3227)
  t392 = extract<15:8>(v3227)
  t393 = (v4295 - v4302)
  t394 = (extract<31:0>(v4314) & extract<31:0>(v4242))
  t395 = extract<63:56>(v4317)
  t396 = extract<55:48>(v4317)
  t397 = extract<47:40>(v4317)
  t398 = extract<39:32>(v4317)
  t399 = extract<31:24>(v4316)
  t400 = extract<23:16>(v4316)
  t401 = extract<15:8>(v4316)
  t402 = (v5570 - v5577)
  t403 = (((v5508 == 1) ? 0x1 : 0x0) & 0x1)
  t404 = zext<?>(v5645)
  t405 = (extract<31:0>(v5594) & v5646)
  t406 = extract<63:56>(v5668)
  t407 = extract<55:48>(v5668)
  t408 = extract<47:40>(v5668)
  t409 = extract<39:32>(v5668)
  t410 = extract<31:24>(v5668)
  t411 = extract<23:16>(v5668)
  t412 = extract<15:8>(v5668)
  t413 = extract<63:56>(v5760)
  t414 = extract<55:48>(v5760)
  t415 = extract<47:40>(v5760)
  t416 = extract<39:32>(v5760)
  t417 = extract<31:24>(v5760)
  t418 = extract<23:16>(v5760)
  t419 = extract<15:8>(v5760)
  t420 = extract<31:0>(v5783)
  t421 = (v5785 & 0x3f22609)
  t422 = (v5788 + v5788)
  t423 = extract<31:0>((v5783 + v5781))
  t424 = (v5805 & 0xfffffff)
  t425 = -(v5796)
  t426 = (v5818 + extract<31:0>(v5783))
  t427 = (v5827 + 0x3f22609)
  t428 = (v5836 & 0xfffffff)
  t429 = (extract<31:0>(v5866) & 0xaf15b7a)
  t430 = (v5810 - 0x3f22609)
  t431 = (v5845 - v5810)
  t432 = (extract<31:0>(v5855) + extract<31:0>(v5896))
  t433 = extract<31:0>((v5916 + v5924))
  t434 = (v5926 & 0xfffffff)
  t435 = (v5926 - v5873)
  t436 = (v5939 - extract<31:0>(v5913))
  t437 = (0xfffffff & v5948)
  t438 = (v5931 - 0xd78adbd)
  t439 = (v5915 & 0xfffffff)
  t440 = (v5957 - v5931)
  t441 = (v5873 | extract<31:0>(v5913))
  t442 = -(v6047)
  t443 = (v6055 & 0xfffffff)
  t444 = (((((((v5890 == 1) ? 0x1 : 0x0) & ((v6019 == 1) ? 0x1 : 0x0)) | ((v6006 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5983)) - ((((((~(v5907) & ~(v5911)) == 1) ? 0x1 : 0x0) & ((v6069 == 1) ? 0x1 : 0x0)) | (((~(v6039) & ~(v6043)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5990) & 0xcb))) + 0x65)
  t445 = zext<?>(v6128)
  t446 = extract<63:56>(v5650)
  t447 = extract<55:48>(v5650)
  t448 = extract<47:40>(v5650)
  t449 = extract<39:32>(v5650)
  t450 = extract<31:24>(v5649)
  t451 = extract<23:16>(v5649)
  t452 = extract<15:8>(v5649)
  t453 = extract<63:56>(v5768)
  t454 = extract<55:48>(v5768)
  t455 = extract<47:40>(v5768)
  t456 = extract<39:32>(v5768)
  t457 = extract<31:24>(v5768)
  t458 = extract<23:16>(v5768)
  t459 = extract<15:8>(v5768)
  t460 = extract<63:56>(v6281)
  t461 = extract<55:48>(v6281)
  t462 = extract<47:40>(v6281)
  t463 = extract<39:32>(v6281)
  t464 = extract<31:24>(v6281)
  t465 = extract<23:16>(v6281)
  t466 = extract<15:8>(v6281)
  t467 = extract<63:56>(v6390)
  t468 = extract<55:48>(v6390)
  t469 = extract<47:40>(v6390)
  t470 = extract<39:32>(v6390)
  t471 = extract<31:24>(v6390)
  t472 = extract<23:16>(v6390)
  t473 = extract<15:8>(v6390)
  t474 = extract<63:56>(v6425)
  t475 = extract<55:48>(v6425)
  t476 = extract<47:40>(v6425)
  t477 = extract<39:32>(v6425)
  t478 = extract<31:24>(v6425)
  t479 = extract<23:16>(v6425)
  t480 = extract<15:8>(v6425)
  t481 = extract<63:56>(v6460)
  t482 = extract<55:48>(v6460)
  t483 = extract<47:40>(v6460)
  t484 = extract<39:32>(v6460)
  t485 = extract<31:24>(v6460)
  t486 = extract<23:16>(v6460)
  t487 = extract<15:8>(v6460)
  t488 = extract<63:56>(v6671)
  t489 = extract<55:48>(v6671)
  t490 = extract<47:40>(v6671)
  t491 = extract<39:32>(v6671)
  t492 = extract<31:24>(v6671)
  t493 = extract<23:16>(v6671)
  t494 = extract<15:8>(v6671)
  t495 = extract<63:56>(v6706)
  t496 = extract<55:48>(v6706)
  t497 = extract<47:40>(v6706)
  t498 = extract<39:32>(v6706)
  t499 = extract<31:24>(v6706)
  t500 = extract<23:16>(v6706)
  t501 = extract<15:8>(v6706)
  t502 = extract<63:56>(v6779)
  t503 = extract<55:48>(v6779)
  t504 = extract<47:40>(v6779)
  t505 = extract<39:32>(v6779)
  t506 = extract<31:24>(v6779)
  t507 = extract<23:16>(v6779)
  t508 = extract<15:8>(v6779)
  t509 = extract<63:56>(v6814)
  t510 = extract<55:48>(v6814)
  t511 = extract<47:40>(v6814)
  t512 = extract<39:32>(v6814)
  t513 = extract<31:24>(v6814)
  t514 = extract<23:16>(v6814)
  t515 = extract<15:8>(v6814)
  t516 = extract<63:56>(v7110)
  t517 = extract<55:48>(v7110)
  t518 = extract<47:40>(v7110)
  t519 = extract<39:32>(v7110)
  t520 = extract<31:24>(v7110)
  t521 = extract<23:16>(v7110)
  t522 = extract<15:8>(v7110)
  t523 = extract<63:56>(v7161)
  t524 = extract<55:48>(v7161)
  t525 = extract<47:40>(v7161)
  t526 = extract<39:32>(v7161)
  t527 = extract<31:24>(v7161)
  t528 = extract<23:16>(v7161)
  t529 = extract<15:8>(v7161)
  t530 = extract<63:56>(v7233)
  t531 = extract<55:48>(v7233)
  t532 = extract<47:40>(v7233)
  t533 = extract<39:32>(v7233)
  t534 = extract<31:24>(v7233)
  t535 = extract<23:16>(v7233)
  t536 = extract<15:8>(v7233)
  t537 = extract<63:56>(v7471)
  t538 = extract<55:48>(v7471)
  t539 = extract<47:40>(v7471)
  t540 = extract<39:32>(v7471)
  t541 = extract<31:24>(v7471)
  t542 = extract<23:16>(v7471)
  t543 = extract<15:8>(v7471)
  t544 = extract<63:56>(v7503)
  t545 = extract<55:48>(v7503)
  t546 = extract<47:40>(v7503)
  t547 = extract<39:32>(v7503)
  t548 = extract<31:24>(v7503)
  t549 = extract<23:16>(v7503)
  t550 = extract<15:8>(v7503)
  t551 = extract<63:56>(v7501)
  t552 = extract<55:48>(v7501)
  t553 = extract<47:40>(v7501)
  t554 = extract<39:32>(v7501)
  t555 = extract<31:24>(v7501)
  t556 = extract<23:16>(v7501)
  t557 = extract<15:8>(v7501)
  t558 = extract<7:0>(v7667)
  t559 = (0x2 * extract<7:0>(v7667))
  t560 = (0x3 * extract<7:0>(v7667))
  t561 = (0x4 * extract<7:0>(v7667))
  t562 = (0x5 * extract<7:0>(v7667))
  t563 = (0x6 * extract<7:0>(v7667))
  t564 = (0x7 * extract<7:0>(v7667))
  t565 = (0x8 * extract<7:0>(v7667))
  t566 = (0x9 * extract<7:0>(v7667))
  t567 = (0xa * extract<7:0>(v7667))
  t568 = (0xb * extract<7:0>(v7667))
  t569 = (0xc * extract<7:0>(v7667))
  t570 = (0xd * extract<7:0>(v7667))
  t571 = (0xe * extract<7:0>(v7667))
  t572 = (0xf * extract<7:0>(v7667))
  t573 = (0x10 * extract<7:0>(v7667))
  t574 = (0x11 * extract<7:0>(v7667))
  t575 = (0x12 * extract<7:0>(v7667))
  t576 = (0x13 * extract<7:0>(v7667))
  t577 = (0x14 * extract<7:0>(v7667))
  t578 = (0x15 * extract<7:0>(v7667))
  t579 = (0x16 * extract<7:0>(v7667))
  t580 = (0x17 * extract<7:0>(v7667))
  t581 = (0x18 * extract<7:0>(v7667))
  t582 = (0x19 * extract<7:0>(v7667))
  t583 = (0x1a * extract<7:0>(v7667))
  t584 = (0x1b * extract<7:0>(v7667))
  t585 = (0x1c * extract<7:0>(v7667))
  t586 = (0x1d * extract<7:0>(v7667))
  t587 = (0x1e * extract<7:0>(v7667))
  t588 = (0x1f * extract<7:0>(v7667))
  t589 = (0x20 * extract<7:0>(v7667))
  t590 = (0x21 * extract<7:0>(v7667))
  t591 = (0x22 * extract<7:0>(v7667))
  t592 = (0x23 * extract<7:0>(v7667))
  t593 = (0x24 * extract<7:0>(v7667))
  t594 = (0x25 * extract<7:0>(v7667))
  t595 = (0x26 * extract<7:0>(v7667))
  t596 = (0x27 * extract<7:0>(v7667))
  t597 = (0x28 * extract<7:0>(v7667))
  t598 = (0x29 * extract<7:0>(v7667))
  t599 = (0x2a * extract<7:0>(v7667))
  t600 = (0x2b * extract<7:0>(v7667))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400be7bd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14006ca08: mov rbp, rsp
    rbp = v2770;

    // 0x14006ca12: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14006ca1a: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14006ca4b: mov r8, rsi
    r8 = v2826;

    // 0x14006ca5e: mov r8, rdi
    r8 = v2846;

    // 0x14006ca61: imul r8, rax
    r8 = v2854;

    // 0x14006ca65: mov r11, rax
    r11 = v2822;

    // 0x14006ca75: setb r13b
    r13 = t1;

    // 0x14006caaf: imul rbx, rax
    rbx = v2924;

    // 0x14006cace: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x14006cad9: imul rdi, rdx
    rdi = v2981;

    // 0x14006cb24: imul rbx, rax
    rbx = v3056;

    // 0x14006cb2f: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x14006cb37: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x14006cb4f: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x14006cb5b: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x14006cb6a: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14006cb76: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x14006cb82: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x14006cb91: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x14006cbaf: mov r14, qword ptr [r12 + 0x150]
    r14 = v2403;

    // 0x14006cbb7: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x14006cbc3: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x14006cbed: mov rdi, rsi
    rdi = v2826;

    // 0x14006cc00: mov ebx, r13d
    rbx = t2;

    // 0x14006cc03: or bl, dl
    rbx = t3;

    // 0x14006cc08: imul r9, rdi
    r9 = v3289;

    // 0x14006cc1c: mov r8, qword ptr [r9 + r8]
    r8 = v3089;

    // 0x14006cc31: mov r9, rsi
    r9 = v2826;

    // 0x14006cc44: imul rbx, rdi
    rbx = v3365;

    // 0x14006cc58: mov r8, qword ptr [r9 + r8]
    r8 = v3089;

    // 0x14006cc70: mov r9, rsi
    r9 = v2826;

    // 0x14006cc83: imul rbx, rdi
    rbx = v3429;

    // 0x14006cc97: mov r8, qword ptr [r9 + r8]
    r8 = v3089;

    // 0x14006ccaf: mov r9, rsi
    r9 = v2826;

    // 0x14006ccc2: imul rbx, rdi
    rbx = v3493;

    // 0x14006ccd6: mov r8, qword ptr [r9 + r8]
    r8 = v3089;

    // 0x14006ccee: mov r9, rsi
    r9 = v2826;

    // 0x14006cd01: imul rbx, rdi
    rbx = v3557;

    // 0x14006cd15: mov r8, qword ptr [r9 + r8]
    r8 = v3089;

    // 0x14006cd2d: mov r9, rsi
    r9 = v2826;

    // 0x14006cd40: imul rbx, rdi
    rbx = v3621;

    // 0x14006cd54: mov r8, qword ptr [r9 + r8]
    r8 = v3089;

    // 0x14006cd7c: imul r9, rdi
    r9 = v3683;

    // 0x14006cd90: mov rsi, qword ptr [rsi + r8]
    rsi = v3089;

    // 0x14006cdc2: imul rdi, r11
    rdi = v3755;

    // 0x14006cdc6: mov r13, r11
    r13 = v2860;

    // 0x14006cdff: imul r8, rax
    r8 = v3796;

    // 0x14006ce1a: imul r8, rdx
    r8 = v3859;

    // 0x14006ce60: imul rcx, rdx
    rcx = v3914;

    // 0x14006ce72: mov rdi, r14
    rdi = v3227;

    // 0x14006ce75: xor rdi, rdx
    rdi = t4;

    // 0x14006ce78: imul rdi, rdx
    rdi = t5;

    // 0x14006ce7c: mov rcx, rdi
    rcx = v3975;

    // 0x14006ce7f: shr rcx, 0x3c
    rcx = t6;

    // 0x14006ce83: mov rsi, rdi
    rsi = v3975;

    // 0x14006ce86: shr rsi, 0x20
    rsi = t7;

    // 0x14006ce8a: shr rsi, cl
    rsi = t8;

    // 0x14006ce97: mov r9, r14
    r9 = v3227;

    // 0x14006ce9a: xor r9, r8
    r9 = t9;

    // 0x14006ce9d: imul r9, r8
    r9 = t10;

    // 0x14006cea1: mov rcx, r9
    rcx = v4015;

    // 0x14006cea4: shr rcx, 0x3c
    rcx = t11;

    // 0x14006cea8: mov rbx, r9
    rbx = v4015;

    // 0x14006ceab: shr rbx, 0x20
    rbx = t12;

    // 0x14006ceaf: shr rbx, cl
    rbx = t13;

    // 0x14006ceb2: xor rsi, rdi
    rsi = t14;

    // 0x14006ceb5: imul rsi, rdx
    rsi = t15;

    // 0x14006ceb9: xor rbx, r9
    rbx = t16;

    // 0x14006cebc: imul rbx, r8
    rbx = t17;

    // 0x14006cec0: xor rbx, rsi
    rbx = t18;

    // 0x14006cecd: add r11, rbx
    r11 = t19;

    // 0x14006ceda: mov r8, r14
    r8 = v3227;

    // 0x14006cedd: xor r8, rdi
    r8 = t20;

    // 0x14006cee0: imul r8, rdi
    r8 = t21;

    // 0x14006cee4: mov rcx, r8
    rcx = v4094;

    // 0x14006cee7: shr rcx, 0x3c
    rcx = t22;

    // 0x14006ceeb: mov r9, r8
    r9 = v4094;

    // 0x14006ceee: shr r9, 0x20
    r9 = t23;

    // 0x14006cef2: shr r9, cl
    r9 = t24;

    // 0x14006cef5: xor r9, r8
    r9 = t25;

    // 0x14006cef8: imul r9, rdi
    r9 = t26;

    // 0x14006cefc: xor r9, rsi
    r9 = t27;

    // 0x14006cf09: xor r8, r9
    r8 = t28;

    // 0x14006cf16: mov r9, r14
    r9 = v3227;

    // 0x14006cf20: xor r9, rdi
    r9 = t29;

    // 0x14006cf23: imul r9, rdi
    r9 = t30;

    // 0x14006cf27: mov rcx, r9
    rcx = v4172;

    // 0x14006cf2a: shr rcx, 0x3c
    rcx = t31;

    // 0x14006cf2e: mov rbx, r9
    rbx = v4172;

    // 0x14006cf31: shr rbx, 0x20
    rbx = t32;

    // 0x14006cf35: shr rbx, cl
    rbx = t33;

    // 0x14006cf38: xor rbx, r9
    rbx = t34;

    // 0x14006cf3b: imul rbx, rdi
    rbx = t35;

    // 0x14006cf3f: xor rbx, rsi
    rbx = t36;

    // 0x14006cf4c: xor rcx, rbx
    rcx = t37;

    // 0x14006cf51: or rcx, r8
    rcx = t38;

    // 0x14006cf54: sete dil
    rdi = t39;

    // 0x14006cf62: mov r9, r14
    r9 = v3227;

    // 0x14006cf65: xor r9, r8
    r9 = t40;

    // 0x14006cf68: imul r9, r8
    r9 = t41;

    // 0x14006cf6c: mov rcx, r9
    rcx = v4255;

    // 0x14006cf6f: shr rcx, 0x3c
    rcx = t42;

    // 0x14006cf73: mov rbx, r9
    rbx = v4255;

    // 0x14006cf76: shr rbx, 0x20
    rbx = t43;

    // 0x14006cf7a: shr rbx, cl
    rbx = t44;

    // 0x14006cf7d: xor rbx, r9
    rbx = t45;

    // 0x14006cf80: imul rbx, r8
    rbx = t46;

    // 0x14006cf84: xor rbx, rsi
    rbx = t47;

    // 0x14006cf99: sete cl
    rcx = t48;

    // 0x14006cf9c: and ecx, edi
    rcx = t49;

    // 0x14006cf9e: mov r10, rcx
    r10 = v4317;

    // 0x14006cfaf: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3162;

    // 0x14006cfb3: mov r9, rdx
    r9 = v4339;

    // 0x14006cfb6: xor r9, rdi
    r9 = v4337;

    // 0x14006cfbd: mov rcx, r9
    rcx = v4350;

    // 0x14006cfc4: mov r8, r9
    r8 = v4350;

    // 0x14006cfd8: mov r14, rdx
    r14 = v4339;

    // 0x14006cfdb: xor r14, rbx
    r14 = v4379;

    // 0x14006cfe2: mov rcx, r14
    rcx = v4390;

    // 0x14006cfe9: mov rsi, r14
    rsi = v4390;

    // 0x14006d01b: mov r9, rdx
    r9 = v4339;

    // 0x14006d01e: xor r9, r8
    r9 = v4457;

    // 0x14006d025: mov rcx, r9
    rcx = v4468;

    // 0x14006d02c: mov rbx, r9
    rbx = v4468;

    // 0x14006d057: mov rbx, rdx
    rbx = v4339;

    // 0x14006d05a: xor rbx, r9
    rbx = v4524;

    // 0x14006d061: mov rcx, rbx
    rcx = v4535;

    // 0x14006d068: mov r14, rbx
    r14 = v4535;

    // 0x14006d08c: imul r11, r10
    r11 = t50;

    // 0x14006d0ab: sub rdi, r11
    rdi = t51;

    // 0x14006d0ae: imul rdi, r9
    rdi = v4635;

    // 0x14006d0c0: mov r9, rcx
    r9 = v4658;

    // 0x14006d0d4: mov r8, rdx
    r8 = v4339;

    // 0x14006d0d7: xor r8, rax
    r8 = v4678;

    // 0x14006d0de: mov rcx, r8
    rcx = v4689;

    // 0x14006d0e5: mov rdx, r8
    rdx = v4689;

    // 0x14006d100: add rdi, r11
    rdi = t52;

    // 0x14006d103: mov rax, rdx
    rax = v4729;

    // 0x14006d106: sub rax, rdi
    rax = t53;

    // 0x14006d113: add r10, rax
    r10 = t54;

    // 0x14006d120: mov r8, qword ptr [rbp - 0x40]
    r8 = v3331;

    // 0x14006d124: mov rsi, r8
    rsi = v4777;

    // 0x14006d12e: mov rcx, rsi
    rcx = v4788;

    // 0x14006d135: mov rdx, rsi
    rdx = v4788;

    // 0x14006d143: add r10, rdi
    r10 = v4747;

    // 0x14006d157: mov rdi, r8
    rdi = v4777;

    // 0x14006d161: mov rcx, rdi
    rcx = v4851;

    // 0x14006d168: mov rax, rdi
    rax = v4851;

    // 0x14006d186: mov rdi, r8
    rdi = v4777;

    // 0x14006d190: mov rcx, rdi
    rcx = v4909;

    // 0x14006d197: mov r9, rdi
    r9 = v4909;

    // 0x14006d1ae: mov rbx, rcx
    rbx = v4940;

    // 0x14006d1d9: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2895;

    // 0x14006d1ea: sub r11, r10
    r11 = t55;

    // 0x14006d1f4: imul r11, rcx
    r11 = v5011;

    // 0x14006d1f8: mov rcx, rbx
    rcx = v4947;

    // 0x14006d20e: mov rdi, r8
    rdi = v4777;

    // 0x14006d211: mov r9, r8
    r9 = v4777;

    // 0x14006d21b: mov rcx, rdi
    rcx = v5067;

    // 0x14006d222: mov rbx, rdi
    rbx = v5067;

    // 0x14006d24c: mov r8, rcx
    r8 = v5141;

    // 0x14006d259: mov rdi, r9
    rdi = v5058;

    // 0x14006d263: mov rcx, rdi
    rcx = v5156;

    // 0x14006d26a: mov rbx, rdi
    rbx = v5156;

    // 0x14006d28f: mov rax, rbx
    rax = v5216;

    // 0x14006d292: sub rax, r10
    rax = t56;

    // 0x14006d295: sub rax, r11
    rax = t57;

    // 0x14006d2a2: mov r14, qword ptr [rbp - 0x50]
    r14 = v3229;

    // 0x14006d2a6: mov rbx, r14
    rbx = v5254;

    // 0x14006d2a9: xor rbx, rsi
    rbx = t58;

    // 0x14006d2ac: imul rbx, rsi
    rbx = t59;

    // 0x14006d2b0: mov rcx, rbx
    rcx = v5265;

    // 0x14006d2b3: shr rcx, 0x3c
    rcx = t60;

    // 0x14006d2b7: mov rdx, rbx
    rdx = v5265;

    // 0x14006d2ba: shr rdx, 0x20
    rdx = t61;

    // 0x14006d2be: shr rdx, cl
    rdx = t62;

    // 0x14006d2cb: add r9, rax
    r9 = t63;

    // 0x14006d2ce: xor rdx, rbx
    rdx = t64;

    // 0x14006d2d1: imul rdx, rsi
    rdx = t65;

    // 0x14006d2df: mov rbx, r14
    rbx = v5254;

    // 0x14006d2e2: xor rbx, rsi
    rbx = t66;

    // 0x14006d2e5: imul rbx, rsi
    rbx = t67;

    // 0x14006d2e9: mov rcx, rbx
    rcx = v5326;

    // 0x14006d2ec: shr rcx, 0x3c
    rcx = t68;

    // 0x14006d2f0: mov rdi, rbx
    rdi = v5326;

    // 0x14006d2f3: shr rdi, 0x20
    rdi = t69;

    // 0x14006d2f7: shr rdi, cl
    rdi = t70;

    // 0x14006d2fa: xor rdi, rbx
    rdi = t71;

    // 0x14006d2fd: imul rdi, rsi
    rdi = t72;

    // 0x14006d301: xor rdx, rdi
    rdx = t73;

    // 0x14006d30e: xor rbx, rdx
    rbx = t74;

    // 0x14006d31b: mov rsi, r14
    rsi = v5254;

    // 0x14006d31e: xor rsi, rdx
    rsi = t75;

    // 0x14006d321: imul rsi, rdx
    rsi = t76;

    // 0x14006d325: mov rcx, rsi
    rcx = v5393;

    // 0x14006d328: shr rcx, 0x3c
    rcx = t77;

    // 0x14006d32c: mov r15, rsi
    r15 = v5393;

    // 0x14006d32f: shr r15, 0x20
    r15 = t78;

    // 0x14006d333: shr r15, cl
    r15 = t79;

    // 0x14006d336: xor r15, rsi
    r15 = t80;

    // 0x14006d339: imul r15, rdx
    r15 = t81;

    // 0x14006d33d: xor r15, rdi
    r15 = t82;

    // 0x14006d34a: xor rcx, r15
    rcx = t83;

    // 0x14006d351: mov rax, qword ptr [rbp - 0x28]
    rax = v2794;

    // 0x14006d358: mov r8, qword ptr [rbp - 0x20]
    r8 = v2953;

    // 0x14006d35f: lea rdx, [r11 + r9]
    rdx = v5032;

    // 0x14006d363: add rdx, r10
    rdx = t84;

    // 0x14006d370: sub rsi, rdx
    rsi = t85;

    // 0x14006d37b: imul rsi, rax
    rsi = v5478;

    // 0x14006d37f: or rcx, rbx
    rcx = t86;

    // 0x14006d382: sete bl
    rbx = t87;

    // 0x14006d38f: mov r13, r14
    r13 = v5254;

    // 0x14006d392: xor r13, r15
    r13 = t88;

    // 0x14006d395: imul r13, r15
    r13 = t89;

    // 0x14006d399: mov rcx, r13
    rcx = v5523;

    // 0x14006d39c: shr rcx, 0x3c
    rcx = t90;

    // 0x14006d3a0: mov rax, r13
    rax = v5523;

    // 0x14006d3a3: shr rax, 0x20
    rax = t91;

    // 0x14006d3a7: shr rax, cl
    rax = t92;

    // 0x14006d3aa: and bl, r8b
    rbx = t93;

    // 0x14006d3ad: xor rax, r13
    rax = t94;

    // 0x14006d3b0: imul rax, r15
    rax = t95;

    // 0x14006d3b4: xor rax, rdi
    rax = t96;

    // 0x14006d3c7: sete r13b
    r13 = t97;

    // 0x14006d3d5: xor r14, rax
    r14 = t98;

    // 0x14006d3d8: imul r14, rax
    r14 = t99;

    // 0x14006d3dc: mov rcx, r14
    rcx = v5605;

    // 0x14006d3df: shr rcx, 0x3c
    rcx = t100;

    // 0x14006d3e7: mov r8, r14
    r8 = v5605;

    // 0x14006d3ea: shr r8, 0x20
    r8 = t101;

    // 0x14006d3ee: shr r8, cl
    r8 = t102;

    // 0x14006d3f1: movzx ecx, bl
    rcx = t103;

    // 0x14006d3f4: and r13d, ecx
    r13 = t104;

    // 0x14006d3f7: xor r8, r14
    r8 = t105;

    // 0x14006d3fa: imul r8, rax
    r8 = t106;

    // 0x14006d3fe: xor r8, rdi
    r8 = t107;

    // 0x14006d405: mov rax, r8
    rax = v5668;

    // 0x14006d408: sub rax, r10
    rax = t108;

    // 0x14006d40b: sub rax, r11
    rax = t109;

    // 0x14006d40e: sub rax, r9
    rax = v5696;

    // 0x14006d411: sub rax, rsi
    rax = t110;

    // 0x14006d41e: add rcx, rax
    rcx = t111;

    // 0x14006d421: add rdx, qword ptr [rbp - 0x30]
    rdx = t112;

    // 0x14006d425: add rdx, rsi
    rdx = t113;

    // 0x14006d432: add rax, rdx
    rax = t114;

    // 0x14006d435: imul rcx, r13
    rcx = t115;

    // 0x14006d439: add rax, rcx
    rax = t116;

    // 0x14006d43c: mov r11, rax
    r11 = v5760;

    // 0x14006d44b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3175;

    // 0x14006d44f: mov ecx, edx
    rcx = t117;

    // 0x14006d451: and ecx, eax
    rcx = t118;

    // 0x14006d453: add ecx, ecx
    rcx = t119;

    // 0x14006d455: lea ebx, [rdx + rax]
    rbx = t120;

    // 0x14006d45d: and ebx, esi
    rbx = t121;

    // 0x14006d45f: neg ecx
    rcx = t122;

    // 0x14006d461: add ecx, edx
    rcx = t123;

    // 0x14006d463: add ecx, 0x3f22609
    rcx = t124;

    // 0x14006d469: and ecx, esi
    rcx = t125;

    // 0x14006d46b: mov r9, rdx
    r9 = v5783;

    // 0x14006d46e: shr r9, 0x1c
    r9 = t126;

    // 0x14006d472: mov r8, rdx
    r8 = v5783;

    // 0x14006d475: mov r14, rdx
    r14 = v5783;

    // 0x14006d478: shr r8, 0x1b
    r8 = t127;

    // 0x14006d47c: and r8d, 0xaf15b7a
    r8 = t128;

    // 0x14006d487: setb dl
    rdx = t129;

    // 0x14006d48e: seta dil
    rdi = t130;

    // 0x14006d492: add r9d, edx
    r9 = t131;

    // 0x14006d49b: lea ebx, [r9 + r10]
    rbx = t132;

    // 0x14006d49f: mov eax, ebx
    rax = t132;

    // 0x14006d4a1: and eax, esi
    rax = t133;

    // 0x14006d4a3: sub ebx, r8d
    rbx = t134;

    // 0x14006d4a6: sub ebx, edi
    rbx = t135;

    // 0x14006d4a8: and esi, ebx
    rsi = t136;

    // 0x14006d4aa: shl rbx, 0x1c
    rbx = t137;

    // 0x14006d4ae: or rcx, rbx
    rcx = t138;

    // 0x14006d4b1: mov r15, r14
    r15 = v5864;

    // 0x14006d4b4: mov rbx, r14
    rbx = v5864;

    // 0x14006d4b7: shr rbx, 0x38
    rbx = t139;

    // 0x14006d4bb: shr r15, 0x37
    r15 = t140;

    // 0x14006d4bf: and r15b, 0xcb
    r15 = t141;

    // 0x14006d4c6: setb r10b
    r10 = t142;

    // 0x14006d4d1: sete r9b
    r9 = t143;

    // 0x14006d4d5: and dl, r9b
    rdx = t144;

    // 0x14006d4d8: or dl, r10b
    rdx = t145;

    // 0x14006d4dd: seta al
    rax = t146;

    // 0x14006d4e0: or r8d, edi
    r8 = t147;

    // 0x14006d4e3: neg r8d
    r8 = t148;

    // 0x14006d4ed: sete sil
    rsi = t149;

    // 0x14006d4f1: and dil, sil
    rdi = t150;

    // 0x14006d4f4: or dil, al
    rdi = t151;

    // 0x14006d4f7: add dil, r15b
    rdi = t152;

    // 0x14006d4fa: add dl, bl
    rdx = t153;

    // 0x14006d4fc: sub dl, dil
    rdx = t154;

    // 0x14006d509: and rsi, rcx
    rsi = t155;

    // 0x14006d50c: add dl, 0x65
    rdx = t156;

    // 0x14006d50f: movzx eax, dl
    rax = t157;

    // 0x14006d512: shl rax, 0x38
    rax = t158;

    // 0x14006d516: or rsi, rax
    rsi = t159;

    // 0x14006d519: mov rax, qword ptr [rbp - 0x18]
    rax = v5019;

    // 0x14006d51d: or rax, qword ptr [rbp - 0x10]
    rax = v6146;

    // 0x14006d525: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4615;

    // 0x14006d52c: mov r10, r15
    r10 = v6166;

    // 0x14006d52f: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4658;

    // 0x14006d536: or r10, r12
    r10 = v6168;

    // 0x14006d53c: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3110;

    // 0x14006d543: sub rdi, rsi
    rdi = t160;

    // 0x14006d546: mov rcx, r10
    rcx = v6179;

    // 0x14006d549: imul rcx, rdi
    rcx = v6188;

    // 0x14006d54d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3882;

    // 0x14006d551: sub rdx, rsi
    rdx = t161;

    // 0x14006d554: add rsi, rcx
    rsi = t162;

    // 0x14006d557: sub rdx, rcx
    rdx = t163;

    // 0x14006d55a: sub rdi, rcx
    rdi = t164;

    // 0x14006d55d: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5486;

    // 0x14006d561: imul rdx, rbx
    rdx = v6220;

    // 0x14006d565: add rsi, rdx
    rsi = t165;

    // 0x14006d568: sub rdi, rdx
    rdi = t166;

    // 0x14006d56f: imul rdi, r13
    rdi = t167;

    // 0x14006d573: add rdi, rsi
    rdi = t168;

    // 0x14006d576: mov rdx, rdi
    rdx = v6273;

    // 0x14006d579: mov rax, qword ptr [rbp - 0x80]
    rax = v5123;

    // 0x14006d584: mov r8, qword ptr [rbp - 0x28]
    r8 = v2794;

    // 0x14006d58d: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3123;

    // 0x14006d594: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3587;

    // 0x14006d59e: mov rsi, r13
    rsi = v5650;

    // 0x14006d5a1: or rsi, rbx
    rsi = t169;

    // 0x14006d5b0: mov r13, qword ptr [rbp - 0x70]
    r13 = v2673;

    // 0x14006d5bc: setne dl
    rdx = t170;

    // 0x14006d5bf: or dl, bl
    rdx = t170;

    // 0x14006d5c1: and dl, cl
    rdx = t171;

    // 0x14006d5c6: or rdx, rsi
    rdx = v6312;

    // 0x14006d5c9: mov rcx, rdi
    rcx = v6302;

    // 0x14006d5cc: imul rcx, rdx
    rcx = t172;

    // 0x14006d5d0: add rcx, r9
    rcx = t173;

    // 0x14006d5d7: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3136;

    // 0x14006d5de: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3713;

    // 0x14006d5e5: sub rcx, rdi
    rcx = t174;

    // 0x14006d5e8: imul rcx, rdx
    rcx = t175;

    // 0x14006d5ec: add rcx, rdi
    rcx = t176;

    // 0x14006d5f3: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3149;

    // 0x14006d5fa: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3523;

    // 0x14006d601: sub rcx, rdi
    rcx = t177;

    // 0x14006d604: imul rcx, rdx
    rcx = t178;

    // 0x14006d608: add rcx, rdi
    rcx = t179;

    // 0x14006d629: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3162;

    // 0x14006d650: imul rbx, r15
    rbx = v6512;

    // 0x14006d657: add r8, r9
    r8 = v6518;

    // 0x14006d65a: add r11, r9
    r11 = v6518;

    // 0x14006d66d: sub r11, r8
    r11 = v6558;

    // 0x14006d670: sub r9, r8
    r9 = v6542;

    // 0x14006d673: add rbx, r8
    rbx = v6566;

    // 0x14006d67b: sub r9, r11
    r9 = v6586;

    // 0x14006d67e: add rbx, r11
    rbx = v6594;

    // 0x14006d692: add rcx, r9
    rcx = v6632;

    // 0x14006d69c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3175;

    // 0x14006d6a0: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3651;

    // 0x14006d6a7: sub rcx, rdi
    rcx = t180;

    // 0x14006d6aa: imul rcx, rdx
    rcx = t181;

    // 0x14006d6ae: add rcx, rdi
    rcx = t182;

    // 0x14006d6b8: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3201;

    // 0x14006d6bf: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3395;

    // 0x14006d6c6: sub rcx, rdi
    rcx = t183;

    // 0x14006d6c9: imul rcx, rdx
    rcx = t184;

    // 0x14006d6cd: add rcx, rdi
    rcx = t185;

    // 0x14006d6d7: or rsi, r10
    rsi = t186;

    // 0x14006d6e4: imul rax, rsi
    rax = t187;

    // 0x14006d6f2: add rcx, rax
    rcx = t188;

    // 0x14006d704: mov rax, qword ptr [rbp - 0xc0]
    rax = v3227;

    // 0x14006d70b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3331;

    // 0x14006d70f: sub rax, rcx
    rax = t189;

    // 0x14006d712: imul rax, rdx
    rax = t190;

    // 0x14006d716: add rax, rcx
    rax = t191;

    // 0x14006d720: mov rax, qword ptr [rbp - 0x50]
    rax = v3229;

    // 0x14006d724: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3459;

    // 0x14006d72b: sub rax, rcx
    rax = t192;

    // 0x14006d72e: imul rax, rdx
    rax = t193;

    // 0x14006d732: add rax, rcx
    rax = t194;

    // 0x14006d73c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3882;

    // 0x14006d740: mov rdi, rcx
    rdi = v6833;

    // 0x14006d743: mov rax, qword ptr [rbp - 0x130]
    rax = v3188;

    // 0x14006d74a: sub rdi, rax
    rdi = t195;

    // 0x14006d74d: imul rdi, r15
    rdi = v6839;

    // 0x14006d751: add rdi, rax
    rdi = t196;

    // 0x14006d765: mov r8, r12
    r8 = v6170;

    // 0x14006d76c: add rdx, qword ptr [rbp - 0x30]
    rdx = v3097;

    // 0x14006d770: mov rax, rcx
    rax = v6833;

    // 0x14006d78d: imul r11, qword ptr [rbp - 0x60]
    r11 = t197;

    // 0x14006d79c: add r12, r11
    r12 = t198;

    // 0x14006d79f: imul r12, r15
    r12 = v6911;

    // 0x14006d7ad: mov rax, qword ptr [rbp - 0x138]
    rax = v3242;

    // 0x14006d7b4: imul r9, rax
    r9 = t199;

    // 0x14006d7b8: sub r9, rdi
    r9 = t200;

    // 0x14006d7bf: sub r11, r12
    r11 = t201;

    // 0x14006d7cc: add r14, r11
    r14 = t202;

    // 0x14006d7d3: sub rax, rdi
    rax = t203;

    // 0x14006d7d6: sub rax, r9
    rax = v6965;

    // 0x14006d7d9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6148;

    // 0x14006d7dd: imul rsi, rcx
    rsi = v6895;

    // 0x14006d7e1: sub r11, r14
    r11 = v6943;

    // 0x14006d7ee: add r8, r11
    r8 = t204;

    // 0x14006d7f1: imul r8, rcx
    r8 = v6997;

    // 0x14006d7f5: imul rcx, rax
    rcx = v6973;

    // 0x14006d803: mov r15, qword ptr [rbp - 0x28]
    r15 = v2794;

    // 0x14006d80a: sub r10, rdi
    r10 = t205;

    // 0x14006d80d: sub r10, r9
    r10 = v7024;

    // 0x14006d810: sub r10, rcx
    r10 = t206;

    // 0x14006d81d: add rbx, r10
    rbx = t207;

    // 0x14006d820: add r9, rdi
    r9 = v6851;

    // 0x14006d823: sub rax, rcx
    rax = t208;

    // 0x14006d826: add r9, rcx
    r9 = t209;

    // 0x14006d829: mov r10, qword ptr [rbp - 0x38]
    r10 = v5486;

    // 0x14006d82d: imul rbx, r10
    rbx = v7050;

    // 0x14006d831: sub rax, rbx
    rax = t210;

    // 0x14006d834: add r9, rbx
    r9 = t211;

    // 0x14006d837: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5650;

    // 0x14006d83b: imul rax, rdi
    rax = t212;

    // 0x14006d83f: add r9, rax
    r9 = t213;

    // 0x14006d866: imul rax, rdi
    rax = t214;

    // 0x14006d86a: add rcx, rax
    rcx = v7157;

    // 0x14006d881: mov r9, qword ptr [rbp - 0x30]
    r9 = v3097;

    // 0x14006d885: mov rcx, r9
    rcx = v7189;

    // 0x14006d898: add rdx, qword ptr [rbp - 0x20]
    rdx = t215;

    // 0x14006d8a9: imul rdx, rdi
    rdx = t216;

    // 0x14006d8ad: add rcx, rdx
    rcx = t217;

    // 0x14006d8cd: mov rsi, qword ptr [rbp - 0x128]
    rsi = v2979;

    // 0x14006d8d4: mov rdx, r9
    rdx = v7189;

    // 0x14006d8e7: add rcx, rax
    rcx = v7280;

    // 0x14006d8fb: imul rax, qword ptr [rbp - 0x60]
    rax = t218;

    // 0x14006d900: sub r11, r8
    r11 = t219;

    // 0x14006d90d: add rcx, r11
    rcx = t220;

    // 0x14006d910: imul rcx, r10
    rcx = v7323;

    // 0x14006d914: sub r11, rcx
    r11 = t221;

    // 0x14006d921: add rdx, r11
    rdx = t222;

    // 0x14006d924: imul rdx, rdi
    rdx = t223;

    // 0x14006d928: add rax, rsi
    rax = t224;

    // 0x14006d92b: add rax, r12
    rax = t225;

    // 0x14006d92e: add rax, r14
    rax = v7365;

    // 0x14006d931: add rax, r8
    rax = t226;

    // 0x14006d934: add rax, rcx
    rax = t227;

    // 0x14006d937: add rax, rdx
    rax = t228;

    // 0x14006d944: add rcx, rax
    rcx = t229;

    // 0x14006d947: add rcx, qword ptr [rbp - 0x88]
    rcx = t230;

    // 0x14006d94e: mov r12, r13
    r12 = v6335;

    // 0x14006d958: pop rbp
    rbp = v2057;

    // 0x14041c490: mov rsp, r12
    rsp = v7423;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6281;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6390;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6425;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6460;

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
    rax = v6636;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6671;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6706;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6748;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6779;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6814;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7110;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v7507;

    // 0x1401b0888: mov rdi, rcx
    rdi = v7451;

    // 0x1401b0895: mov rdx, rcx
    rdx = v7451;

    // 0x1401b0898: imul rdx, rax
    rdx = t231;

    // 0x1401b089c: mov rbx, rdx
    rbx = v7581;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t232;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v7581;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t233;

    // 0x1401b08aa: shr rbx, cl
    rbx = t234;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t235;

    // 0x1401b08b0: imul rbx, rax
    rbx = t236;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t237;

    // 0x1401b08c1: imul rax, rbx
    rax = t238;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t239;

    // 0x1401b08d2: xor rcx, rax
    rcx = t240;

    // 0x1401b08df: imul rax, rbx
    rax = t241;

    // 0x1401b08ed: xor r8, rax
    r8 = t242;

    // 0x1401b08fa: imul rax, rbx
    rax = t243;

    // 0x1401b0905: sub r9, rax
    r9 = t244;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t245;
    *(uint8_t*)0x7fff001fee4e = t246;
    *(uint8_t*)0x7fff001fee4d = t247;
    *(uint8_t*)0x7fff001fee4c = t248;
    *(uint8_t*)0x7fff001fee4b = t249;
    *(uint8_t*)0x7fff001fee4a = t250;
    *(uint8_t*)0x7fff001fee49 = t251;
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
    *(uint8_t*)0x7fff001fee77 = t252;
    *(uint8_t*)0x7fff001fee76 = t253;
    *(uint8_t*)0x7fff001fee75 = t254;
    *(uint8_t*)0x7fff001fee74 = t255;
    *(uint8_t*)0x7fff001fee73 = t256;
    *(uint8_t*)0x7fff001fee72 = t257;
    *(uint8_t*)0x7fff001fee71 = t258;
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
    *(uint8_t*)0x7fff001fee97 = t259;
    *(uint8_t*)0x7fff001fee96 = t260;
    *(uint8_t*)0x7fff001fee95 = t261;
    *(uint8_t*)0x7fff001fee94 = t262;
    *(uint8_t*)0x7fff001fee93 = t263;
    *(uint8_t*)0x7fff001fee92 = t264;
    *(uint8_t*)0x7fff001fee91 = t265;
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
    *(uint8_t*)0x7fff001feecf = t266;
    *(uint8_t*)0x7fff001feece = t267;
    *(uint8_t*)0x7fff001feecd = t268;
    *(uint8_t*)0x7fff001feecc = t269;
    *(uint8_t*)0x7fff001feecb = t270;
    *(uint8_t*)0x7fff001feeca = t271;
    *(uint8_t*)0x7fff001feec9 = t272;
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
    *(uint8_t*)0x7fff001fee27 = t273;
    *(uint8_t*)0x7fff001fee26 = t274;
    *(uint8_t*)0x7fff001fee25 = t275;
    *(uint8_t*)0x7fff001fee24 = t276;
    *(uint8_t*)0x7fff001fee23 = t277;
    *(uint8_t*)0x7fff001fee22 = t278;
    *(uint8_t*)0x7fff001fee21 = t279;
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
    *(uint8_t*)0x7fff001fef2f = t280;
    *(uint8_t*)0x7fff001fef2e = t281;
    *(uint8_t*)0x7fff001fef2d = t282;
    *(uint8_t*)0x7fff001fef2c = t283;
    *(uint8_t*)0x7fff001fef2b = t284;
    *(uint8_t*)0x7fff001fef2a = t285;
    *(uint8_t*)0x7fff001fef29 = t286;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t287;
    *(uint8_t*)0x7fff001fef3e = t288;
    *(uint8_t*)0x7fff001fef3d = t289;
    *(uint8_t*)0x7fff001fef3c = t290;
    *(uint8_t*)0x7fff001fef3b = t291;
    *(uint8_t*)0x7fff001fef3a = t292;
    *(uint8_t*)0x7fff001fef39 = t293;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t294;
    *(uint8_t*)0x7fff001fef46 = t295;
    *(uint8_t*)0x7fff001fef45 = t296;
    *(uint8_t*)0x7fff001fef44 = t297;
    *(uint8_t*)0x7fff001fef43 = t298;
    *(uint8_t*)0x7fff001fef42 = t299;
    *(uint8_t*)0x7fff001fef41 = t300;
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
    *(uint8_t*)0x7fff001fef67 = t301;
    *(uint8_t*)0x7fff001fef66 = t302;
    *(uint8_t*)0x7fff001fef65 = t303;
    *(uint8_t*)0x7fff001fef64 = t304;
    *(uint8_t*)0x7fff001fef63 = t305;
    *(uint8_t*)0x7fff001fef62 = t306;
    *(uint8_t*)0x7fff001fef61 = t307;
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
    *(uint8_t*)0x7fff001fef97 = t308;
    *(uint8_t*)0x7fff001fef96 = t309;
    *(uint8_t*)0x7fff001fef95 = t310;
    *(uint8_t*)0x7fff001fef94 = t311;
    *(uint8_t*)0x7fff001fef93 = t312;
    *(uint8_t*)0x7fff001fef92 = t313;
    *(uint8_t*)0x7fff001fef91 = t314;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t315;
    *(uint8_t*)0x7fff001fef9e = t316;
    *(uint8_t*)0x7fff001fef9d = t317;
    *(uint8_t*)0x7fff001fef9c = t318;
    *(uint8_t*)0x7fff001fef9b = t319;
    *(uint8_t*)0x7fff001fef9a = t320;
    *(uint8_t*)0x7fff001fef99 = t321;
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
    *(uint8_t*)0x7fff001fefb7 = t322;
    *(uint8_t*)0x7fff001fefb6 = t323;
    *(uint8_t*)0x7fff001fefb5 = t324;
    *(uint8_t*)0x7fff001fefb4 = t325;
    *(uint8_t*)0x7fff001fefb3 = t326;
    *(uint8_t*)0x7fff001fefb2 = t327;
    *(uint8_t*)0x7fff001fefb1 = t328;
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

    // 0x140434c3c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400be7ce: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400be7df: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14006ca07: push rbp
    *(uint8_t*)0x7fff001fee37 = t301;
    *(uint8_t*)0x7fff001fee36 = t302;
    *(uint8_t*)0x7fff001fee35 = t303;
    *(uint8_t*)0x7fff001fee34 = t304;
    *(uint8_t*)0x7fff001fee33 = t305;
    *(uint8_t*)0x7fff001fee32 = t306;
    *(uint8_t*)0x7fff001fee31 = t307;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14006ca3b: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xb2ce364e75dea49c;

    // 0x14006ca72: cmp r15, r10
    *(bytes<0>*)<sym> = 0x71eca8dd70050779;

    // 0x14006ca79: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14006ca89: cmp r15, r10
    *(bytes<0>*)<sym> = 0x71eca8dd7005077a;

    // 0x14006cabf: cmp r15, r14
    *(bytes<0>*)<sym> = 0x1c61e07da3d9e2cc;

    // 0x14006cb00: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v2979;

    // 0x14006cb28: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2895;

    // 0x14006cb33: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0xb0;
    *(uint8_t*)0x7fff001fee06 = 0xa2;
    *(uint8_t*)0x7fff001fee05 = 0x1;
    *(uint8_t*)0x7fff001fee04 = 0xc7;
    *(uint8_t*)0x7fff001fee03 = 0x86;
    *(uint8_t*)0x7fff001fee02 = 0xf9;
    *(uint8_t*)0x7fff001fee01 = 0x5c;
    *(uint64_t*)0x7fff001fee00 = v3097;

    // 0x14006cb3c: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t329;
    *(uint8_t*)0x7fff001fed56 = t330;
    *(uint8_t*)0x7fff001fed55 = t331;
    *(uint8_t*)0x7fff001fed54 = t332;
    *(uint8_t*)0x7fff001fed53 = t333;
    *(uint8_t*)0x7fff001fed52 = t334;
    *(uint8_t*)0x7fff001fed51 = t335;
    *(uint64_t*)0x7fff001fed50 = v3110;

    // 0x14006cb48: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v3123;

    // 0x14006cb54: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t336;
    *(uint8_t*)0x7fff001fed3e = t337;
    *(uint8_t*)0x7fff001fed3d = t338;
    *(uint8_t*)0x7fff001fed3c = t339;
    *(uint8_t*)0x7fff001fed3b = t340;
    *(uint8_t*)0x7fff001fed3a = t341;
    *(uint8_t*)0x7fff001fed39 = t342;
    *(uint64_t*)0x7fff001fed38 = v3136;

    // 0x14006cb63: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t343;
    *(uint8_t*)0x7fff001fed36 = t344;
    *(uint8_t*)0x7fff001fed35 = t345;
    *(uint8_t*)0x7fff001fed34 = t346;
    *(uint8_t*)0x7fff001fed33 = t347;
    *(uint8_t*)0x7fff001fed32 = t348;
    *(uint8_t*)0x7fff001fed31 = t349;
    *(uint64_t*)0x7fff001fed30 = v3149;

    // 0x14006cb72: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3162;

    // 0x14006cb7e: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t350;
    *(uint8_t*)0x7fff001fedce = t351;
    *(uint8_t*)0x7fff001fedcd = t352;
    *(uint8_t*)0x7fff001fedcc = t353;
    *(uint8_t*)0x7fff001fedcb = t354;
    *(uint8_t*)0x7fff001fedca = t355;
    *(uint8_t*)0x7fff001fedc9 = t356;
    *(uint64_t*)0x7fff001fedc8 = v3175;

    // 0x14006cb8a: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t357;
    *(uint8_t*)0x7fff001fed06 = t358;
    *(uint8_t*)0x7fff001fed05 = t359;
    *(uint8_t*)0x7fff001fed04 = t360;
    *(uint8_t*)0x7fff001fed03 = t361;
    *(uint8_t*)0x7fff001fed02 = t362;
    *(uint8_t*)0x7fff001fed01 = t363;
    *(uint64_t*)0x7fff001fed00 = v3188;

    // 0x14006cb99: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t364;
    *(uint8_t*)0x7fff001fed1e = t365;
    *(uint8_t*)0x7fff001fed1d = t366;
    *(uint8_t*)0x7fff001fed1c = t367;
    *(uint8_t*)0x7fff001fed1b = t368;
    *(uint8_t*)0x7fff001fed1a = t369;
    *(uint8_t*)0x7fff001fed19 = t370;
    *(uint64_t*)0x7fff001fed18 = v3201;

    // 0x14006cba8: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3214;

    // 0x14006cbbf: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t371;
    *(uint8_t*)0x7fff001fede6 = t372;
    *(uint8_t*)0x7fff001fede5 = t373;
    *(uint8_t*)0x7fff001fede4 = t374;
    *(uint8_t*)0x7fff001fede3 = t375;
    *(uint8_t*)0x7fff001fede2 = t376;
    *(uint8_t*)0x7fff001fede1 = t377;
    *(uint64_t*)0x7fff001fede0 = v3229;

    // 0x14006cbcb: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t378;
    *(uint8_t*)0x7fff001fecfe = t379;
    *(uint8_t*)0x7fff001fecfd = t380;
    *(uint8_t*)0x7fff001fecfc = t381;
    *(uint8_t*)0x7fff001fecfb = t382;
    *(uint8_t*)0x7fff001fecfa = t383;
    *(uint8_t*)0x7fff001fecf9 = t384;
    *(uint64_t*)0x7fff001fecf8 = v3242;

    // 0x14006cbdc: mov qword ptr [rdi + r9], r8
    *(uint8_t*)0x7fff001fecf7 = 0x98;
    *(uint8_t*)0x7fff001fecf6 = 0x59;
    *(uint8_t*)0x7fff001fecf5 = 0x13;
    *(uint8_t*)0x7fff001fecf4 = 0xbe;
    *(uint8_t*)0x7fff001fecf3 = 0x8b;
    *(uint8_t*)0x7fff001fecf2 = 0x7c;
    *(uint8_t*)0x7fff001fecf1 = 0x7f;
    *(uint64_t*)0x7fff001fecf0 = v3089;

    // 0x14006cc00: mov ebx, r13d
    *(bytes<0>*)<sym> = t385;

    // 0x14006cc20: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x98;
    *(uint8_t*)0x7fff001fedf6 = 0x59;
    *(uint8_t*)0x7fff001fedf5 = 0x13;
    *(uint8_t*)0x7fff001fedf4 = 0xbe;
    *(uint8_t*)0x7fff001fedf3 = 0x8b;
    *(uint8_t*)0x7fff001fedf2 = 0x7c;
    *(uint8_t*)0x7fff001fedf1 = 0x7f;
    *(uint64_t*)0x7fff001fedf0 = v3331;

    // 0x14006cc5c: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x98;
    *(uint8_t*)0x7fff001fed2e = 0x59;
    *(uint8_t*)0x7fff001fed2d = 0x13;
    *(uint8_t*)0x7fff001fed2c = 0xbe;
    *(uint8_t*)0x7fff001fed2b = 0x8b;
    *(uint8_t*)0x7fff001fed2a = 0x7c;
    *(uint8_t*)0x7fff001fed29 = 0x7f;
    *(uint64_t*)0x7fff001fed28 = v3395;

    // 0x14006cc9b: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x98;
    *(uint8_t*)0x7fff001fed26 = 0x59;
    *(uint8_t*)0x7fff001fed25 = 0x13;
    *(uint8_t*)0x7fff001fed24 = 0xbe;
    *(uint8_t*)0x7fff001fed23 = 0x8b;
    *(uint8_t*)0x7fff001fed22 = 0x7c;
    *(uint8_t*)0x7fff001fed21 = 0x7f;
    *(uint64_t*)0x7fff001fed20 = v3459;

    // 0x14006ccda: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x98;
    *(uint8_t*)0x7fff001fed5e = 0x59;
    *(uint8_t*)0x7fff001fed5d = 0x13;
    *(uint8_t*)0x7fff001fed5c = 0xbe;
    *(uint8_t*)0x7fff001fed5b = 0x8b;
    *(uint8_t*)0x7fff001fed5a = 0x7c;
    *(uint8_t*)0x7fff001fed59 = 0x7f;
    *(uint64_t*)0x7fff001fed58 = v3523;

    // 0x14006cd19: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x98;
    *(uint8_t*)0x7fff001fed66 = 0x59;
    *(uint8_t*)0x7fff001fed65 = 0x13;
    *(uint8_t*)0x7fff001fed64 = 0xbe;
    *(uint8_t*)0x7fff001fed63 = 0x8b;
    *(uint8_t*)0x7fff001fed62 = 0x7c;
    *(uint8_t*)0x7fff001fed61 = 0x7f;
    *(uint64_t*)0x7fff001fed60 = v3587;

    // 0x14006cd58: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x98;
    *(uint8_t*)0x7fff001fed4e = 0x59;
    *(uint8_t*)0x7fff001fed4d = 0x13;
    *(uint8_t*)0x7fff001fed4c = 0xbe;
    *(uint8_t*)0x7fff001fed4b = 0x8b;
    *(uint8_t*)0x7fff001fed4a = 0x7c;
    *(uint8_t*)0x7fff001fed49 = 0x7f;
    *(uint64_t*)0x7fff001fed48 = v3651;

    // 0x14006cd94: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x98;
    *(uint8_t*)0x7fff001fed6e = 0x59;
    *(uint8_t*)0x7fff001fed6d = 0x13;
    *(uint8_t*)0x7fff001fed6c = 0xbe;
    *(uint8_t*)0x7fff001fed6b = 0x8b;
    *(uint8_t*)0x7fff001fed6a = 0x7c;
    *(uint8_t*)0x7fff001fed69 = 0x7f;
    *(uint64_t*)0x7fff001fed68 = v3713;

    // 0x14006ce16: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2953;

    // 0x14006ce22: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3882;

    // 0x14006ce64: mov qword ptr [rcx + r9], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v3941;

    // 0x14006cf19: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t386;
    *(uint8_t*)0x7fff001fed76 = t387;
    *(uint8_t*)0x7fff001fed75 = t388;
    *(uint8_t*)0x7fff001fed74 = t389;
    *(uint8_t*)0x7fff001fed73 = t390;
    *(uint8_t*)0x7fff001fed72 = t391;
    *(uint8_t*)0x7fff001fed71 = t392;
    *(uint64_t*)0x7fff001fed70 = v3227;

    // 0x14006cf91: cmp rbx, rcx
    *(bytes<0>*)<sym> = t393;

    // 0x14006cf9c: and ecx, edi
    *(bytes<0>*)<sym> = t394;

    // 0x14006cfa1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t395;
    *(uint8_t*)0x7fff001fedd6 = t396;
    *(uint8_t*)0x7fff001fedd5 = t397;
    *(uint8_t*)0x7fff001fedd4 = t398;
    *(uint8_t*)0x7fff001fedd3 = t399;
    *(uint8_t*)0x7fff001fedd2 = t400;
    *(uint8_t*)0x7fff001fedd1 = t401;
    *(uint64_t*)0x7fff001fedd0 = v4317;

    // 0x14006d090: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0xf1;
    *(uint8_t*)0x7fff001fee0e = 0xfb;
    *(uint8_t*)0x7fff001fee0d = 0xae;
    *(uint8_t*)0x7fff001fee0c = 0x9f;
    *(uint8_t*)0x7fff001fee0b = 0x9b;
    *(uint8_t*)0x7fff001fee0a = 0x72;
    *(uint8_t*)0x7fff001fee09 = 0xf9;
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x14006d09a: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4615;

    // 0x14006d0c3: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4658;

    // 0x14006d0f9: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x6f;
    *(uint8_t*)0x7fff001fed86 = 0xc6;
    *(uint8_t*)0x7fff001fed85 = 0x16;
    *(uint8_t*)0x7fff001fed84 = 0x34;
    *(uint8_t*)0x7fff001fed83 = 0x8e;
    *(uint8_t*)0x7fff001fed82 = 0x2c;
    *(uint8_t*)0x7fff001fed81 = 0x9d;
    *(uint64_t*)0x7fff001fed80 = v4729;

    // 0x14006d1b1: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x1d;
    *(uint8_t*)0x7fff001feda6 = 0xe7;
    *(uint8_t*)0x7fff001feda5 = 0x82;
    *(uint8_t*)0x7fff001feda4 = 0xb9;
    *(uint8_t*)0x7fff001feda3 = 0x4f;
    *(uint8_t*)0x7fff001feda2 = 0x67;
    *(uint8_t*)0x7fff001feda1 = 0x28;
    *(uint64_t*)0x7fff001feda0 = v4940;

    // 0x14006d1cf: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xa4;
    *(uint8_t*)0x7fff001fed9e = 0x73;
    *(uint8_t*)0x7fff001fed9d = 0xa2;
    *(uint8_t*)0x7fff001fed9c = 0x7e;
    *(uint8_t*)0x7fff001fed9b = 0x6b;
    *(uint8_t*)0x7fff001fed9a = 0xb3;
    *(uint8_t*)0x7fff001fed99 = 0x1d;
    *(uint64_t*)0x7fff001fed98 = v4980;

    // 0x14006d1f0: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5019;

    // 0x14006d245: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xab;
    *(uint8_t*)0x7fff001fedb6 = 0xf5;
    *(uint8_t*)0x7fff001fedb5 = 0xa8;
    *(uint8_t*)0x7fff001fedb4 = 0x64;
    *(uint8_t*)0x7fff001fedb3 = 0x12;
    *(uint8_t*)0x7fff001fedb2 = 0xcd;
    *(uint8_t*)0x7fff001fedb1 = 0xfc;
    *(uint64_t*)0x7fff001fedb0 = v5123;

    // 0x14006d27a: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5187;

    // 0x14006d288: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0xe6;
    *(uint8_t*)0x7fff001fed7e = 0xe7;
    *(uint8_t*)0x7fff001fed7d = 0x27;
    *(uint8_t*)0x7fff001fed7c = 0xe9;
    *(uint8_t*)0x7fff001fed7b = 0xc;
    *(uint8_t*)0x7fff001fed7a = 0x42;
    *(uint8_t*)0x7fff001fed79 = 0xe7;
    *(uint64_t*)0x7fff001fed78 = v5216;

    // 0x14006d377: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5486;

    // 0x14006d3c4: cmp rax, rcx
    *(bytes<0>*)<sym> = t402;

    // 0x14006d3e3: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x14006d3f1: movzx ecx, bl
    *(bytes<0>*)<sym> = t403;
    *(bytes<0>*)<sym> = t404;

    // 0x14006d3f4: and r13d, ecx
    *(bytes<0>*)<sym> = t405;

    // 0x14006d401: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t406;
    *(uint8_t*)0x7fff001fee16 = t407;
    *(uint8_t*)0x7fff001fee15 = t408;
    *(uint8_t*)0x7fff001fee14 = t409;
    *(uint8_t*)0x7fff001fee13 = t410;
    *(uint8_t*)0x7fff001fee12 = t411;
    *(uint8_t*)0x7fff001fee11 = t412;
    *(uint64_t*)0x7fff001fee10 = v5668;

    // 0x14006d43f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t413;
    *(uint8_t*)0x7fff001fedae = t414;
    *(uint8_t*)0x7fff001fedad = t415;
    *(uint8_t*)0x7fff001fedac = t416;
    *(uint8_t*)0x7fff001fedab = t417;
    *(uint8_t*)0x7fff001fedaa = t418;
    *(uint8_t*)0x7fff001feda9 = t419;
    *(uint64_t*)0x7fff001feda8 = v5760;

    // 0x14006d44f: mov ecx, edx
    *(bytes<0>*)<sym> = t420;

    // 0x14006d451: and ecx, eax
    *(bytes<0>*)<sym> = t421;

    // 0x14006d453: add ecx, ecx
    *(bytes<0>*)<sym> = t422;

    // 0x14006d455: lea ebx, [rdx + rax]
    *(bytes<0>*)<sym> = t423;

    // 0x14006d45d: and ebx, esi
    *(bytes<0>*)<sym> = t424;

    // 0x14006d45f: neg ecx
    *(bytes<0>*)<sym> = t425;

    // 0x14006d461: add ecx, edx
    *(bytes<0>*)<sym> = t426;

    // 0x14006d463: add ecx, 0x3f22609
    *(bytes<0>*)<sym> = t427;

    // 0x14006d469: and ecx, esi
    *(bytes<0>*)<sym> = t428;

    // 0x14006d47c: and r8d, 0xaf15b7a
    *(bytes<0>*)<sym> = t429;

    // 0x14006d485: cmp ebx, eax
    *(bytes<0>*)<sym> = t430;

    // 0x14006d48c: cmp ecx, ebx
    *(bytes<0>*)<sym> = t431;

    // 0x14006d492: add r9d, edx
    *(bytes<0>*)<sym> = t432;

    // 0x14006d49b: lea ebx, [r9 + r10]
    *(bytes<0>*)<sym> = t433;

    // 0x14006d4a1: and eax, esi
    *(bytes<0>*)<sym> = t434;

    // 0x14006d4a3: sub ebx, r8d
    *(bytes<0>*)<sym> = t435;

    // 0x14006d4a6: sub ebx, edi
    *(bytes<0>*)<sym> = t436;

    // 0x14006d4a8: and esi, ebx
    *(bytes<0>*)<sym> = t437;

    // 0x14006d4c3: cmp eax, r10d
    *(bytes<0>*)<sym> = t438;

    // 0x14006d4ca: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = t439;

    // 0x14006d4db: cmp esi, eax
    *(bytes<0>*)<sym> = t440;

    // 0x14006d4e0: or r8d, edi
    *(bytes<0>*)<sym> = t441;

    // 0x14006d4e3: neg r8d
    *(bytes<0>*)<sym> = t442;

    // 0x14006d4e6: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t443;

    // 0x14006d50f: movzx eax, dl
    *(bytes<0>*)<sym> = t444;
    *(bytes<0>*)<sym> = t445;

    // 0x14006d521: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6148;

    // 0x14006d56b: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t446;
    *(uint8_t*)0x7fff001fedbe = t447;
    *(uint8_t*)0x7fff001fedbd = t448;
    *(uint8_t*)0x7fff001fedbc = t449;
    *(uint8_t*)0x7fff001fedbb = t450;
    *(uint8_t*)0x7fff001fedba = t451;
    *(uint8_t*)0x7fff001fedb9 = t452;
    *(uint64_t*)0x7fff001fedb8 = v5650;

    // 0x14006d5b4: mov qword ptr [r13], r11
    *(uint8_t*)0x7fff001fee47 = t453;
    *(uint8_t*)0x7fff001fee46 = t454;
    *(uint8_t*)0x7fff001fee45 = t455;
    *(uint8_t*)0x7fff001fee44 = t456;
    *(uint8_t*)0x7fff001fee43 = t457;
    *(uint8_t*)0x7fff001fee42 = t458;
    *(uint8_t*)0x7fff001fee41 = t459;
    *(uint64_t*)0x7fff001fee40 = v5768;

    // 0x14006d5b8: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t460;
    *(uint8_t*)0x7fff001fee4e = t461;
    *(uint8_t*)0x7fff001fee4d = t462;
    *(uint8_t*)0x7fff001fee4c = t463;
    *(uint8_t*)0x7fff001fee4b = t464;
    *(uint8_t*)0x7fff001fee4a = t465;
    *(uint8_t*)0x7fff001fee49 = t466;
    *(uint64_t*)0x7fff001fee48 = v6281;

    // 0x14006d5d3: mov qword ptr [r13 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t467;
    *(uint8_t*)0x7fff001fee8e = t468;
    *(uint8_t*)0x7fff001fee8d = t469;
    *(uint8_t*)0x7fff001fee8c = t470;
    *(uint8_t*)0x7fff001fee8b = t471;
    *(uint8_t*)0x7fff001fee8a = t472;
    *(uint8_t*)0x7fff001fee89 = t473;
    *(uint64_t*)0x7fff001fee88 = v6390;

    // 0x14006d5ef: mov qword ptr [r13 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t474;
    *(uint8_t*)0x7fff001fee96 = t475;
    *(uint8_t*)0x7fff001fee95 = t476;
    *(uint8_t*)0x7fff001fee94 = t477;
    *(uint8_t*)0x7fff001fee93 = t478;
    *(uint8_t*)0x7fff001fee92 = t479;
    *(uint8_t*)0x7fff001fee91 = t480;
    *(uint64_t*)0x7fff001fee90 = v6425;

    // 0x14006d60b: mov qword ptr [r13 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t481;
    *(uint8_t*)0x7fff001feece = t482;
    *(uint8_t*)0x7fff001feecd = t483;
    *(uint8_t*)0x7fff001feecc = t484;
    *(uint8_t*)0x7fff001feecb = t485;
    *(uint8_t*)0x7fff001feeca = t486;
    *(uint8_t*)0x7fff001feec9 = t487;
    *(uint64_t*)0x7fff001feec8 = v6460;

    // 0x14006d695: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6636;

    // 0x14006d6b1: mov qword ptr [r13 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t488;
    *(uint8_t*)0x7fff001fef3e = t489;
    *(uint8_t*)0x7fff001fef3d = t490;
    *(uint8_t*)0x7fff001fef3c = t491;
    *(uint8_t*)0x7fff001fef3b = t492;
    *(uint8_t*)0x7fff001fef3a = t493;
    *(uint8_t*)0x7fff001fef39 = t494;
    *(uint64_t*)0x7fff001fef38 = v6671;

    // 0x14006d6d0: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t495;
    *(uint8_t*)0x7fff001fef66 = t496;
    *(uint8_t*)0x7fff001fef65 = t497;
    *(uint8_t*)0x7fff001fef64 = t498;
    *(uint8_t*)0x7fff001fef63 = t499;
    *(uint8_t*)0x7fff001fef62 = t500;
    *(uint8_t*)0x7fff001fef61 = t501;
    *(uint64_t*)0x7fff001fef60 = v6706;

    // 0x14006d6fd: mov qword ptr [r13 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6748;

    // 0x14006d719: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t502;
    *(uint8_t*)0x7fff001fef96 = t503;
    *(uint8_t*)0x7fff001fef95 = t504;
    *(uint8_t*)0x7fff001fef94 = t505;
    *(uint8_t*)0x7fff001fef93 = t506;
    *(uint8_t*)0x7fff001fef92 = t507;
    *(uint8_t*)0x7fff001fef91 = t508;
    *(uint64_t*)0x7fff001fef90 = v6779;

    // 0x14006d735: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t509;
    *(uint8_t*)0x7fff001fef9e = t510;
    *(uint8_t*)0x7fff001fef9d = t511;
    *(uint8_t*)0x7fff001fef9c = t512;
    *(uint8_t*)0x7fff001fef9b = t513;
    *(uint8_t*)0x7fff001fef9a = t514;
    *(uint8_t*)0x7fff001fef99 = t515;
    *(uint64_t*)0x7fff001fef98 = v6814;

    // 0x14006d842: mov qword ptr [r13 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t516;
    *(uint8_t*)0x7fff001fefb6 = t517;
    *(uint8_t*)0x7fff001fefb5 = t518;
    *(uint8_t*)0x7fff001fefb4 = t519;
    *(uint8_t*)0x7fff001fefb3 = t520;
    *(uint8_t*)0x7fff001fefb2 = t521;
    *(uint8_t*)0x7fff001fefb1 = t522;
    *(uint64_t*)0x7fff001fefb0 = v7110;

    // 0x14006d86d: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t523;
    *(uint8_t*)0x7fff001fefde = t524;
    *(uint8_t*)0x7fff001fefdd = t525;
    *(uint8_t*)0x7fff001fefdc = t526;
    *(uint8_t*)0x7fff001fefdb = t527;
    *(uint8_t*)0x7fff001fefda = t528;
    *(uint8_t*)0x7fff001fefd9 = t529;
    *(uint64_t*)0x7fff001fefd8 = v7161;

    // 0x14006d8b0: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t530;
    *(uint8_t*)0x7fff001fefe6 = t531;
    *(uint8_t*)0x7fff001fefe5 = t532;
    *(uint8_t*)0x7fff001fefe4 = t533;
    *(uint8_t*)0x7fff001fefe3 = t534;
    *(uint8_t*)0x7fff001fefe2 = t535;
    *(uint8_t*)0x7fff001fefe1 = t536;
    *(uint64_t*)0x7fff001fefe0 = v7233;

    // 0x14006d8ea: mov qword ptr [r13 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7288;

    // 0x14041c493: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x14041c498;

    // 0x14041c4a0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x14041c4a4;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t537;
    *(uint8_t*)0x7fff001feff6 = t538;
    *(uint8_t*)0x7fff001feff5 = t539;
    *(uint8_t*)0x7fff001feff4 = t540;
    *(uint8_t*)0x7fff001feff3 = t541;
    *(uint8_t*)0x7fff001feff2 = t542;
    *(uint8_t*)0x7fff001feff1 = t543;
    *(uint64_t*)0x7fff001feff0 = v7471;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t544;
    *(uint8_t*)0x7fff001fefee = t545;
    *(uint8_t*)0x7fff001fefed = t546;
    *(uint8_t*)0x7fff001fefec = t547;
    *(uint8_t*)0x7fff001fefeb = t548;
    *(uint8_t*)0x7fff001fefea = t549;
    *(uint8_t*)0x7fff001fefe9 = t550;
    *(uint64_t*)0x7fff001fefe8 = v7503;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t551;
    *(uint8_t*)0x7fff001fefe6 = t552;
    *(uint8_t*)0x7fff001fefe5 = t553;
    *(uint8_t*)0x7fff001fefe4 = t554;
    *(uint8_t*)0x7fff001fefe3 = t555;
    *(uint8_t*)0x7fff001fefe2 = t556;
    *(uint8_t*)0x7fff001fefe1 = t557;
    *(uint64_t*)0x7fff001fefe0 = v7501;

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
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x8f704458a60cdb84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x8f704458a60cdb86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;
```
