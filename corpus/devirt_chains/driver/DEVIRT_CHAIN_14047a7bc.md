# Devirtualized pseudocode — chain driver_14047a7bc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047a7bc` |
| seed | `0x58672717201c4e3c` |
| insns_emulated | `3527` |
| expected_insns | `823` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7aff1c0524777512` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 801 |
| raw mem_writes | 6391 |
| stmts after lifting | 2046 |
| constant-only writes before fold | 1129 |
| constant-only writes after fold  | 1129 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 586 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x473bc3592500153c
   rcx = 0x7c2318e18b9d1619
   rdx = 0x7aff1c05247760a4
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x7aff1c0524777514
```

## CSE common sub-expressions

```
    t1 = (v2822 - v2807)
    t2 = zext<?>(v2832)
    t3 = (v2824 * v2833)
    t4 = concat(extract<63:8>(v2403), 0x1)
    t5 = zext<?>(v3096)
    t6 = concat(extract<63:8>(v3097), 0x1)
    t7 = (v3106 - v2807)
    t8 = (v3108 - v2851)
    t9 = (v3426 ^ v3413)
   t10 = (v3428 * v3413)
   t11 = (v3439 >> 0x3c)
   t12 = (v3467 >> 0x18)
   t13 = zext<?>(v3478)
   t14 = (v3471 >> (zext<64>(extract<7:0>(v3441)) & 0x3f))
   t15 = (v3508 ^ v3506)
   t16 = (v3510 * v3506)
   t17 = (v3521 >> 0x3c)
   t18 = (v3530 >> 0x18)
   t19 = zext<?>(v3541)
   t20 = (v3534 >> (zext<64>(extract<7:0>(v3523)) & 0x3f))
   t21 = (v3481 ^ v3435)
   t22 = (v3551 * v3413)
   t23 = (v3544 ^ v3517)
   t24 = (v3562 * v3506)
   t25 = (v3569 ^ v3558)
   t26 = (v3582 ^ v3580)
   t27 = (v3584 * v3580)
   t28 = (v3595 >> 0x3c)
   t29 = (v3604 >> 0x18)
   t30 = zext<?>(v3615)
   t31 = (v3608 >> (zext<64>(extract<7:0>(v3597)) & 0x3f))
   t32 = (v3625 ^ v3573)
   t33 = (v3618 ^ v3591)
   t34 = (v3634 * v3580)
   t35 = (v3641 ^ v3558)
   t36 = (v3652 ^ v3645)
   t37 = (v3654 | v3627)
   t38 = (v3670 ^ v3668)
   t39 = (v3672 * v3668)
   t40 = (v3683 >> 0x3c)
   t41 = (v3692 >> 0x18)
   t42 = zext<?>(v3703)
   t43 = (v3696 >> (zext<64>(extract<7:0>(v3685)) & 0x3f))
   t44 = (v3706 ^ v3679)
   t45 = (v3713 * v3668)
   t46 = (v3720 ^ v3558)
   t47 = (v3731 ^ v3724)
   t48 = (v3733 | v3661)
   t49 = concat(0x0, ((v3783 == 0) ? 0x1 : 0x0))
   t50 = (v4139 + v4137)
   t51 = (v4169 & v3411)
   t52 = (v4182 + v4182)
   t53 = (v4197 + v3411)
   t54 = (v4199 - v4189)
   t55 = (v4219 & v4217)
   t56 = (v4207 & v4217)
   t57 = (v4235 >> 0x23)
   t58 = (v3411 >> 0x22)
   t59 = zext<?>(v4251)
   t60 = zext<?>(v4267)
   t61 = (v4209 & v4217)
   t62 = zext<?>(v4291)
   t63 = (v4531 * v4533)
   t64 = (v4549 - v4535)
   t65 = (v4565 + v4535)
   t66 = (v4573 + v4583)
   t67 = (v4629 * v4533)
   t68 = (v4637 - v4645)
   t69 = (v4661 + v4645)
   t70 = (v4680 + v4657)
   t71 = (v4759 * v4533)
   t72 = (v4792 + v4767)
   t73 = zext<?>(v5005)
   t74 = (v5006 << 0x23)
   t75 = (v5060 | v4276)
   t76 = -(v5067)
   t77 = (v4483 + v5367)
   t78 = (v5446 >> 0xe)
   t79 = (v5367 + v5448)
   t80 = zext<?>(v5587)
   t81 = zext<?>(v5590)
   t82 = (v5607 - v5609)
   t83 = concat(extract<63:8>(v5444), 0x1)
   t84 = concat(extract<63:8>(v5444), 0x45)
   t85 = (v5591 - v5609)
   t86 = (v5669 + v5609)
   t87 = (v5673 - v5669)
   t88 = (v5611 - v5669)
   t89 = -(v6006)
   t90 = (v6006 - v6039)
   t91 = (v6049 + v6039)
   t92 = (v6061 - v6020)
   t93 = zext<?>(v6092)
   t94 = zext<?>(v6095)
   t95 = zext<?>(v6103)
   t96 = zext<?>(v6112)
   t97 = zext<?>(v6117)
   t98 = zext<?>(v6125)
   t99 = zext<?>(v6134)
  t100 = zext<?>(v6137)
  t101 = zext<?>(v6146)
  t102 = (v6154 >> 0x19)
  t103 = (v6163 >> 0x18)
  t104 = zext<?>(v6172)
  t105 = concat(0x0, ((v6189 == 1) ? 0x1 : 0x0))
  t106 = concat(0x0, (((~(v6206) & ~(v6210)) == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v6214)
  t108 = zext<?>(v6225)
  t109 = zext<?>(v6230)
  t110 = zext<?>(v6238)
  t111 = zext<?>(v6247)
  t112 = zext<?>(v6256)
  t113 = (v6248 << 0x19)
  t114 = (v6147 | v6264)
  t115 = (v6278 >> 0x32)
  t116 = (v6090 >> 0x31)
  t117 = zext<?>(v6294)
  t118 = concat(0x0, ((v6314 == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v6318)
  t120 = concat(0x0, ((v6337 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v6345)
  t122 = concat(0x0, (((~(v6362) & ~(v6366)) == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v6505)
  t124 = concat(0x0, ((v6511 == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v6515)
  t126 = zext<?>(v6523)
  t127 = zext<?>(v6531)
  t128 = zext<?>(v6540)
  t129 = zext<?>(v6549)
  t130 = (v6558 & v6271)
  t131 = zext<?>(v6567)
  t132 = (v6568 << 0x32)
  t133 = (v6560 - v6583)
  t134 = (v6585 + v6576)
  t135 = (v7049 * v7047)
  t136 = (v7055 >> 0x20)
  t137 = (v7064 >> 0x3c)
  t138 = (v7057 >> (zext<64>(extract<7:0>(v7066)) & 0x3f))
  t139 = (v7073 ^ v7051)
  t140 = (v7080 * v7047)
  t141 = (v7087 ^ v7045)
  t142 = concat(extract<63:8>(v6985), 0x0)
  t143 = (v7102 * v7091)
  t144 = (v7108 ^ v7045)
  t145 = (v7110 ^ v7104)
  t146 = (v7124 * v7091)
  t147 = (v7130 - v7126)
  t148 = extract<63:56>(v2048)
  t149 = extract<55:48>(v2048)
  t150 = extract<47:40>(v2048)
  t151 = extract<39:32>(v2048)
  t152 = extract<31:24>(v2048)
  t153 = extract<23:16>(v2048)
  t154 = extract<15:8>(v2048)
  t155 = extract<63:56>(v2050)
  t156 = extract<55:48>(v2050)
  t157 = extract<47:40>(v2050)
  t158 = extract<39:32>(v2050)
  t159 = extract<31:24>(v2050)
  t160 = extract<23:16>(v2050)
  t161 = extract<15:8>(v2050)
  t162 = extract<63:56>(v2054)
  t163 = extract<55:48>(v2054)
  t164 = extract<47:40>(v2054)
  t165 = extract<39:32>(v2054)
  t166 = extract<31:24>(v2054)
  t167 = extract<23:16>(v2054)
  t168 = extract<15:8>(v2054)
  t169 = extract<63:56>(v2058)
  t170 = extract<55:48>(v2058)
  t171 = extract<47:40>(v2058)
  t172 = extract<39:32>(v2058)
  t173 = extract<31:24>(v2058)
  t174 = extract<23:16>(v2058)
  t175 = extract<15:8>(v2058)
  t176 = extract<63:56>(v2056)
  t177 = extract<55:48>(v2056)
  t178 = extract<47:40>(v2056)
  t179 = extract<39:32>(v2056)
  t180 = extract<31:24>(v2056)
  t181 = extract<23:16>(v2056)
  t182 = extract<15:8>(v2056)
  t183 = extract<63:56>(v2051)
  t184 = extract<55:48>(v2051)
  t185 = extract<47:40>(v2051)
  t186 = extract<39:32>(v2051)
  t187 = extract<31:24>(v2051)
  t188 = extract<23:16>(v2051)
  t189 = extract<15:8>(v2051)
  t190 = extract<63:56>(v2053)
  t191 = extract<55:48>(v2053)
  t192 = extract<47:40>(v2053)
  t193 = extract<39:32>(v2053)
  t194 = extract<31:24>(v2053)
  t195 = extract<23:16>(v2053)
  t196 = extract<15:8>(v2053)
  t197 = extract<63:56>(v2055)
  t198 = extract<55:48>(v2055)
  t199 = extract<47:40>(v2055)
  t200 = extract<39:32>(v2055)
  t201 = extract<31:24>(v2055)
  t202 = extract<23:16>(v2055)
  t203 = extract<15:8>(v2055)
  t204 = extract<63:56>(v2057)
  t205 = extract<55:48>(v2057)
  t206 = extract<47:40>(v2057)
  t207 = extract<39:32>(v2057)
  t208 = extract<31:24>(v2057)
  t209 = extract<23:16>(v2057)
  t210 = extract<15:8>(v2057)
  t211 = extract<63:56>(v2403)
  t212 = extract<55:48>(v2403)
  t213 = extract<47:40>(v2403)
  t214 = extract<39:32>(v2403)
  t215 = extract<31:24>(v2403)
  t216 = extract<23:16>(v2403)
  t217 = extract<15:8>(v2403)
  t218 = extract<63:56>(v2059)
  t219 = extract<55:48>(v2059)
  t220 = extract<47:40>(v2059)
  t221 = extract<39:32>(v2059)
  t222 = extract<31:24>(v2059)
  t223 = extract<23:16>(v2059)
  t224 = extract<15:8>(v2059)
  t225 = extract<63:56>(v2049)
  t226 = extract<55:48>(v2049)
  t227 = extract<47:40>(v2049)
  t228 = extract<39:32>(v2049)
  t229 = extract<31:24>(v2049)
  t230 = extract<23:16>(v2049)
  t231 = extract<15:8>(v2049)
  t232 = extract<63:56>(v2794)
  t233 = extract<55:48>(v2794)
  t234 = extract<47:40>(v2794)
  t235 = extract<39:32>(v2794)
  t236 = extract<31:24>(v2794)
  t237 = extract<23:16>(v2794)
  t238 = extract<15:8>(v2794)
  t239 = extract<63:56>(v2807)
  t240 = extract<55:48>(v2807)
  t241 = extract<47:40>(v2807)
  t242 = extract<39:32>(v2807)
  t243 = extract<31:24>(v2807)
  t244 = extract<23:16>(v2807)
  t245 = extract<15:8>(v2807)
  t246 = (extract<31:0>(v2794) >> 0x1f)
  t247 = extract<63:56>(v2833)
  t248 = extract<55:48>(v2833)
  t249 = extract<47:40>(v2833)
  t250 = extract<39:32>(v2833)
  t251 = extract<31:24>(v2832)
  t252 = extract<23:16>(v2832)
  t253 = extract<15:8>(v2832)
  t254 = extract<63:56>(v2851)
  t255 = extract<55:48>(v2851)
  t256 = extract<47:40>(v2851)
  t257 = extract<39:32>(v2851)
  t258 = extract<31:24>(v2851)
  t259 = extract<23:16>(v2851)
  t260 = extract<15:8>(v2851)
  t261 = extract<31:0>(v2961)
  t262 = extract<63:56>(v3137)
  t263 = extract<55:48>(v3137)
  t264 = extract<47:40>(v3137)
  t265 = extract<39:32>(v3137)
  t266 = extract<31:24>(v3137)
  t267 = extract<23:16>(v3137)
  t268 = extract<15:8>(v3137)
  t269 = extract<31:0>(v3441)
  t270 = extract<31:0>(v3523)
  t271 = extract<31:0>(v3597)
  t272 = extract<31:0>(v3685)
  t273 = extract<63:56>(v3411)
  t274 = extract<55:48>(v3411)
  t275 = extract<47:40>(v3411)
  t276 = extract<39:32>(v3411)
  t277 = extract<31:24>(v3411)
  t278 = extract<23:16>(v3411)
  t279 = extract<15:8>(v3411)
  t280 = (extract<31:0>(v4244) & 0x117dcfdf)
  t281 = (v4228 - v4221)
  t282 = (extract<31:0>(v4237) + zext<?>(v4261))
  t283 = (v4228 - v4276)
  t284 = (v4267 - (v4251 + zext<?>(v4285)))
  t285 = extract<63:56>(v4373)
  t286 = extract<55:48>(v4373)
  t287 = extract<47:40>(v4373)
  t288 = extract<39:32>(v4373)
  t289 = extract<31:24>(v4373)
  t290 = extract<23:16>(v4373)
  t291 = extract<15:8>(v4373)
  t292 = extract<63:56>(v4401)
  t293 = extract<55:48>(v4401)
  t294 = extract<47:40>(v4401)
  t295 = extract<39:32>(v4401)
  t296 = extract<31:24>(v4401)
  t297 = extract<23:16>(v4401)
  t298 = extract<15:8>(v4401)
  t299 = extract<63:56>(v4414)
  t300 = extract<55:48>(v4414)
  t301 = extract<47:40>(v4414)
  t302 = extract<39:32>(v4414)
  t303 = extract<31:24>(v4414)
  t304 = extract<23:16>(v4414)
  t305 = extract<15:8>(v4414)
  t306 = extract<63:56>(v4431)
  t307 = extract<55:48>(v4431)
  t308 = extract<47:40>(v4431)
  t309 = extract<39:32>(v4431)
  t310 = extract<31:24>(v4431)
  t311 = extract<23:16>(v4431)
  t312 = extract<15:8>(v4431)
  t313 = extract<63:56>(v4457)
  t314 = extract<55:48>(v4457)
  t315 = extract<47:40>(v4457)
  t316 = extract<39:32>(v4457)
  t317 = extract<31:24>(v4457)
  t318 = extract<23:16>(v4457)
  t319 = extract<15:8>(v4457)
  t320 = extract<63:56>(v4470)
  t321 = extract<55:48>(v4470)
  t322 = extract<47:40>(v4470)
  t323 = extract<39:32>(v4470)
  t324 = extract<31:24>(v4470)
  t325 = extract<23:16>(v4470)
  t326 = extract<15:8>(v4470)
  t327 = (v4291 + 0x8bee7ef)
  t328 = extract<63:56>(v5448)
  t329 = extract<55:48>(v5448)
  t330 = extract<47:40>(v5448)
  t331 = extract<39:32>(v5448)
  t332 = extract<31:24>(v5448)
  t333 = extract<23:16>(v5448)
  t334 = extract<15:8>(v5448)
  t335 = extract<31:0>(v5444)
  t336 = (v5587 & 0xb9fc9a31)
  t337 = extract<63:56>(v5723)
  t338 = extract<55:48>(v5723)
  t339 = extract<47:40>(v5723)
  t340 = extract<39:32>(v5723)
  t341 = extract<31:24>(v5723)
  t342 = extract<23:16>(v5723)
  t343 = extract<15:8>(v5723)
  t344 = extract<63:56>(v5883)
  t345 = extract<55:48>(v5883)
  t346 = extract<47:40>(v5883)
  t347 = extract<39:32>(v5883)
  t348 = extract<31:24>(v5883)
  t349 = extract<23:16>(v5883)
  t350 = extract<15:8>(v5883)
  t351 = extract<63:56>(v5985)
  t352 = extract<55:48>(v5985)
  t353 = extract<47:40>(v5985)
  t354 = extract<39:32>(v5985)
  t355 = extract<31:24>(v5985)
  t356 = extract<23:16>(v5985)
  t357 = extract<15:8>(v5985)
  t358 = extract<63:56>(v6020)
  t359 = extract<55:48>(v6020)
  t360 = extract<47:40>(v6020)
  t361 = extract<39:32>(v6020)
  t362 = extract<31:24>(v6020)
  t363 = extract<23:16>(v6020)
  t364 = extract<15:8>(v6020)
  t365 = extract<63:56>(v6063)
  t366 = extract<55:48>(v6063)
  t367 = extract<47:40>(v6063)
  t368 = extract<39:32>(v6063)
  t369 = extract<31:24>(v6063)
  t370 = extract<23:16>(v6063)
  t371 = extract<15:8>(v6063)
  t372 = extract<31:0>(v6090)
  t373 = (v6092 & 0xad0575)
  t374 = (v6095 + v6095)
  t375 = extract<31:0>((v6090 + v6088))
  t376 = (v6112 & 0x1ffffff)
  t377 = -(v6103)
  t378 = extract<31:0>((v6090 + v6126))
  t379 = (v6134 + 0xad0575)
  t380 = (v6137 & 0x1ffffff)
  t381 = (extract<31:0>(v6165) & 0x2bd1a2)
  t382 = (v6117 - 0xad0575)
  t383 = (v6146 - v6117)
  t384 = (extract<31:0>(v6156) + extract<31:0>(v6195))
  t385 = extract<31:0>((v6215 + v6223))
  t386 = (v6225 & 0x1ffffff)
  t387 = (v6225 - v6172)
  t388 = (v6238 - extract<31:0>(v6212))
  t389 = (0x1ffffff & v6247)
  t390 = (extract<31:0>(v6287) & 0x3747)
  t391 = (v6214 & 0x1ffffff)
  t392 = (extract<31:0>(v6316) & extract<31:0>(v6195))
  t393 = (v6230 - 0x115e8d1)
  t394 = (extract<31:0>(v6343) | v6318)
  t395 = (v6256 - v6230)
  t396 = extract<63:56>(v5562)
  t397 = extract<55:48>(v5562)
  t398 = extract<47:40>(v5562)
  t399 = extract<39:32>(v5562)
  t400 = extract<31:24>(v5562)
  t401 = extract<23:16>(v5562)
  t402 = extract<15:8>(v5562)
  t403 = extract<63:56>(v6394)
  t404 = extract<55:48>(v6394)
  t405 = extract<47:40>(v6394)
  t406 = extract<39:32>(v6394)
  t407 = extract<31:24>(v6394)
  t408 = extract<23:16>(v6394)
  t409 = extract<15:8>(v6394)
  t410 = extract<63:56>(v6433)
  t411 = extract<55:48>(v6433)
  t412 = extract<47:40>(v6433)
  t413 = extract<39:32>(v6433)
  t414 = extract<31:24>(v6433)
  t415 = extract<23:16>(v6433)
  t416 = extract<15:8>(v6433)
  t417 = extract<63:56>(v6457)
  t418 = extract<55:48>(v6457)
  t419 = extract<47:40>(v6457)
  t420 = extract<39:32>(v6457)
  t421 = extract<31:24>(v6457)
  t422 = extract<23:16>(v6457)
  t423 = extract<15:8>(v6457)
  t424 = extract<63:56>(v6470)
  t425 = extract<55:48>(v6470)
  t426 = extract<47:40>(v6470)
  t427 = extract<39:32>(v6470)
  t428 = extract<31:24>(v6470)
  t429 = extract<23:16>(v6470)
  t430 = extract<15:8>(v6470)
  t431 = extract<63:56>(v6053)
  t432 = extract<55:48>(v6053)
  t433 = extract<47:40>(v6053)
  t434 = extract<39:32>(v6053)
  t435 = extract<31:24>(v6053)
  t436 = extract<23:16>(v6053)
  t437 = extract<15:8>(v6053)
  t438 = (v6172 | extract<31:0>(v6212))
  t439 = (extract<31:0>(v6513) & extract<31:0>(v6212))
  t440 = (v6515 | extract<31:0>(v6496))
  t441 = (v6523 + v6294)
  t442 = (v6345 + extract<31:0>(v6280))
  t443 = (v6540 - v6531)
  t444 = (v6549 + 0x3ba3)
  t445 = extract<63:56>(v6649)
  t446 = extract<55:48>(v6649)
  t447 = extract<47:40>(v6649)
  t448 = extract<39:32>(v6649)
  t449 = extract<31:24>(v6649)
  t450 = extract<23:16>(v6649)
  t451 = extract<15:8>(v6649)
  t452 = extract<63:56>(v6955)
  t453 = extract<55:48>(v6955)
  t454 = extract<47:40>(v6955)
  t455 = extract<39:32>(v6955)
  t456 = extract<31:24>(v6955)
  t457 = extract<23:16>(v6955)
  t458 = extract<15:8>(v6955)
  t459 = extract<63:56>(v6985)
  t460 = extract<55:48>(v6985)
  t461 = extract<47:40>(v6985)
  t462 = extract<39:32>(v6985)
  t463 = extract<31:24>(v6985)
  t464 = extract<23:16>(v6985)
  t465 = extract<15:8>(v6985)
  t466 = extract<7:0>(v7126)
  t467 = (0x2 * extract<7:0>(v7126))
  t468 = (0x3 * extract<7:0>(v7126))
  t469 = (0x4 * extract<7:0>(v7126))
  t470 = (0x5 * extract<7:0>(v7126))
  t471 = (0x6 * extract<7:0>(v7126))
  t472 = (0x7 * extract<7:0>(v7126))
  t473 = (0x8 * extract<7:0>(v7126))
  t474 = (0x9 * extract<7:0>(v7126))
  t475 = (0xa * extract<7:0>(v7126))
  t476 = (0xb * extract<7:0>(v7126))
  t477 = (0xc * extract<7:0>(v7126))
  t478 = (0xd * extract<7:0>(v7126))
  t479 = (0xe * extract<7:0>(v7126))
  t480 = (0xf * extract<7:0>(v7126))
  t481 = (0x10 * extract<7:0>(v7126))
  t482 = (0x11 * extract<7:0>(v7126))
  t483 = (0x12 * extract<7:0>(v7126))
  t484 = (0x13 * extract<7:0>(v7126))
  t485 = (0x14 * extract<7:0>(v7126))
  t486 = (0x15 * extract<7:0>(v7126))
  t487 = (0x16 * extract<7:0>(v7126))
  t488 = (0x17 * extract<7:0>(v7126))
  t489 = (0x18 * extract<7:0>(v7126))
  t490 = (0x19 * extract<7:0>(v7126))
  t491 = (0x1a * extract<7:0>(v7126))
  t492 = (0x1b * extract<7:0>(v7126))
  t493 = (0x1c * extract<7:0>(v7126))
  t494 = (0x1d * extract<7:0>(v7126))
  t495 = (0x1e * extract<7:0>(v7126))
  t496 = (0x1f * extract<7:0>(v7126))
  t497 = (0x20 * extract<7:0>(v7126))
  t498 = (0x21 * extract<7:0>(v7126))
  t499 = (0x22 * extract<7:0>(v7126))
  t500 = (0x23 * extract<7:0>(v7126))
  t501 = (0x24 * extract<7:0>(v7126))
  t502 = (0x25 * extract<7:0>(v7126))
  t503 = (0x26 * extract<7:0>(v7126))
  t504 = (0x27 * extract<7:0>(v7126))
  t505 = (0x28 * extract<7:0>(v7126))
  t506 = (0x29 * extract<7:0>(v7126))
  t507 = (0x2a * extract<7:0>(v7126))
  t508 = (0x2b * extract<7:0>(v7126))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d848ab: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14259164a: mov rbp, rsp
    rbp = v2770;

    // 0x142591659: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x142591668: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142591674: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x142591683: sub r15, rcx
    r15 = t1;

    // 0x142591686: shr eax, 0x1f
    rax = t2;

    // 0x14259168d: imul r15, rax
    r15 = t3;

    // 0x1425916e5: setb bl
    rbx = t4;

    // 0x142591700: mov rdi, r14
    rdi = v2792;

    // 0x14259170a: mov rdx, rdi
    rdx = v2995;

    // 0x142591711: mov r8, rdi
    r8 = v2995;

    // 0x142591722: mov r9, r8
    r9 = v3028;

    // 0x14259172f: mov r8, r14
    r8 = v2792;

    // 0x142591739: mov rdx, r8
    rdx = v3048;

    // 0x142591740: mov r10, r8
    r10 = v3048;

    // 0x142591759: mov ecx, ebx
    rcx = t5;

    // 0x14259175b: or cl, r11b
    rcx = t6;

    // 0x142591765: sub rdx, qword ptr [rbp - 0x10]
    rdx = t7;

    // 0x142591769: sub rdx, r15
    rdx = t8;

    // 0x142591773: imul rdx, rax
    rdx = v3116;

    // 0x14259179e: mov r8, r14
    r8 = v2792;

    // 0x1425917a8: mov rdx, r8
    rdx = v3199;

    // 0x1425917af: mov r10, r8
    r10 = v3199;

    // 0x1425917f9: mov rdi, r14
    rdi = v2792;

    // 0x142591803: mov rdx, rdi
    rdx = v3321;

    // 0x14259180a: mov r8, rdi
    r8 = v3321;

    // 0x14259183d: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x142591856: mov r12, r11
    r12 = v3411;

    // 0x142591859: xor r12, r8
    r12 = t9;

    // 0x14259185c: imul r12, r8
    r12 = t10;

    // 0x142591860: mov rsi, r12
    rsi = v3435;

    // 0x142591863: shr rsi, 0x3c
    rsi = t11;

    // 0x142591867: mov r9, qword ptr [rbp - 0x18]
    r9 = v2820;

    // 0x142591874: mov rdi, r12
    rdi = v3435;

    // 0x142591879: shr rdi, cl
    rdi = t12;

    // 0x14259187c: mov ecx, esi
    rcx = t13;

    // 0x14259187e: shr rdi, cl
    rdi = t14;

    // 0x142591895: mov rsi, r11
    rsi = v3411;

    // 0x142591898: xor rsi, r13
    rsi = t15;

    // 0x14259189b: imul rsi, r13
    rsi = t16;

    // 0x14259189f: mov rax, rsi
    rax = v3517;

    // 0x1425918a2: shr rax, 0x3c
    rax = t17;

    // 0x1425918a6: mov r10, rsi
    r10 = v3517;

    // 0x1425918ab: shr r10, cl
    r10 = t18;

    // 0x1425918ae: mov ecx, eax
    rcx = t19;

    // 0x1425918b0: shr r10, cl
    r10 = t20;

    // 0x1425918b3: xor rdi, r12
    rdi = t21;

    // 0x1425918b6: imul rdi, r8
    rdi = t22;

    // 0x1425918ba: xor r10, rsi
    r10 = t23;

    // 0x1425918bd: imul r10, r13
    r10 = t24;

    // 0x1425918c1: xor r10, rdi
    r10 = t25;

    // 0x1425918ce: mov r8, r11
    r8 = v3411;

    // 0x1425918d1: xor r8, rax
    r8 = t26;

    // 0x1425918d4: imul r8, rax
    r8 = t27;

    // 0x1425918d8: mov rsi, r8
    rsi = v3591;

    // 0x1425918db: shr rsi, 0x3c
    rsi = t28;

    // 0x1425918df: mov r12, r8
    r12 = v3591;

    // 0x1425918e4: shr r12, cl
    r12 = t29;

    // 0x1425918e7: mov ecx, esi
    rcx = t30;

    // 0x1425918e9: shr r12, cl
    r12 = t31;

    // 0x1425918f6: xor rcx, r10
    rcx = t32;

    // 0x1425918f9: xor r12, r8
    r12 = t33;

    // 0x1425918fc: imul r12, rax
    r12 = t34;

    // 0x142591900: xor r12, rdi
    r12 = t35;

    // 0x14259190d: xor r8, r12
    r8 = t36;

    // 0x142591910: or r8, rcx
    r8 = t37;

    // 0x14259191d: mov r10, r11
    r10 = v3411;

    // 0x142591920: xor r10, rax
    r10 = t38;

    // 0x142591923: imul r10, rax
    r10 = t39;

    // 0x142591927: mov rsi, r10
    rsi = v3679;

    // 0x14259192a: shr rsi, 0x3c
    rsi = t40;

    // 0x14259192e: mov r12, r10
    r12 = v3679;

    // 0x142591933: shr r12, cl
    r12 = t41;

    // 0x142591936: mov ecx, esi
    rcx = t42;

    // 0x142591938: shr r12, cl
    r12 = t43;

    // 0x14259193b: xor r12, r10
    r12 = t44;

    // 0x14259193e: imul r12, rax
    r12 = t45;

    // 0x142591942: xor r12, rdi
    r12 = t46;

    // 0x14259194f: xor rax, r12
    rax = t47;

    // 0x142591955: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2927;

    // 0x142591966: or rax, r8
    rax = t48;

    // 0x142591969: setne dl
    rdx = t49;

    // 0x142591981: mov r10, r14
    r10 = v2792;

    // 0x142591984: mov r8, r14
    r8 = v2792;

    // 0x14259198e: mov rsi, r8
    rsi = v3820;

    // 0x14259199e: mov r14, r8
    r14 = v3820;

    // 0x1425919bc: mov r8, r10
    r8 = v3809;

    // 0x1425919bf: mov rdi, r10
    rdi = v3809;

    // 0x1425919c9: mov rsi, r8
    rsi = v3894;

    // 0x1425919d0: mov r10, r8
    r10 = v3894;

    // 0x1425919fe: mov r10, rdi
    r10 = v3885;

    // 0x142591a0c: mov rsi, r10
    rsi = v3976;

    // 0x142591a13: mov r12, r10
    r12 = v3976;

    // 0x142591a3d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2897;

    // 0x142591a5c: mov rsi, rdi
    rsi = v4069;

    // 0x142591a63: mov r12, rdi
    r12 = v4069;

    // 0x142591a8a: mov rax, qword ptr [rbp - 0x10]
    rax = v2807;

    // 0x142591a8e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2851;

    // 0x142591a92: lea rcx, [rcx + rax]
    rcx = t50;

    // 0x142591aa5: mov rdi, rsi
    rdi = v4149;

    // 0x142591ac0: and rsi, r11
    rsi = t51;

    // 0x142591ac3: add rsi, rsi
    rsi = t52;

    // 0x142591ad0: add rax, r11
    rax = t53;

    // 0x142591ad3: mov r8, rax
    r8 = v4199;

    // 0x142591ad6: sub rax, rsi
    rax = t54;

    // 0x142591ae3: mov rsi, r11
    rsi = v3411;

    // 0x142591ae6: and rsi, rdx
    rsi = t55;

    // 0x142591ae9: and r8, rdx
    r8 = t56;

    // 0x142591aec: mov r10, r11
    r10 = v3411;

    // 0x142591aef: shr r10, 0x23
    r10 = t57;

    // 0x142591af3: shr r11, 0x22
    r11 = t58;

    // 0x142591af7: and r11d, 0x117dcfdf
    r11 = t59;

    // 0x142591b01: adc r10d, 0
    r10 = t60;

    // 0x142591b05: and rax, rdx
    rax = t61;

    // 0x142591b0b: sbb r10d, r11d
    r10 = t62;

    // 0x142591b19: or r11, qword ptr [rbp - 0x70]
    r11 = v3744;

    // 0x142591b1d: or r11, qword ptr [rbp - 0x60]
    r11 = v3396;

    // 0x142591b25: or r11, qword ptr [rbp - 0x20]
    r11 = v4327;

    // 0x142591b29: or r11, rdi
    r11 = v4334;

    // 0x142591b2c: or r11, r15
    r11 = v4341;

    // 0x142591b39: imul rsi, r11
    rsi = v4355;

    // 0x142591b4a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2673;

    // 0x142591b51: imul r8, qword ptr [rdx + 0x100]
    r8 = v2055;

    // 0x142591b60: mov r8, qword ptr [rdx]
    r8 = v2710;

    // 0x142591b67: mov rsi, qword ptr [rdx + 0x30]
    rsi = v2050;

    // 0x142591b6f: mov rsi, qword ptr [rdx + 0x50]
    rsi = v2054;

    // 0x142591b7a: mov r13, qword ptr [rdx + 0xa8]
    r13 = v2315;

    // 0x142591b81: mov r9, qword ptr [rdx + 0xc0]
    r9 = v2390;

    // 0x142591b88: mov rsi, qword ptr [rdx + 0xe8]
    rsi = v2051;

    // 0x142591b93: mov rsi, qword ptr [rdx + 0xf0]
    rsi = v2406;

    // 0x142591ba1: mov rsi, qword ptr [rdx + 0x150]
    rsi = v2403;

    // 0x142591bac: mov rsi, qword ptr [rdx + 0x170]
    rsi = v2049;

    // 0x142591bb7: mov rbx, qword ptr [rdx + 8]
    rbx = v2048;

    // 0x142591bbb: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3137;

    // 0x142591bd4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2820;

    // 0x142591bf6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2833;

    // 0x142591bfa: imul r8, rdx
    r8 = t63;

    // 0x142591c0b: sub rsi, r8
    rsi = t64;

    // 0x142591c11: add rcx, r8
    rcx = t65;

    // 0x142591c14: mov r8, qword ptr [rbp - 0x28]
    r8 = v3124;

    // 0x142591c18: imul rsi, r8
    rsi = v4557;

    // 0x142591c1c: add rcx, rsi
    rcx = t66;

    // 0x142591c51: imul r15, rdx
    r15 = t67;

    // 0x142591c55: sub rsi, r15
    rsi = t68;

    // 0x142591c58: imul rsi, r8
    rsi = v4649;

    // 0x142591c66: add rcx, r15
    rcx = t69;

    // 0x142591c69: add rcx, rsi
    rcx = t70;

    // 0x142591cb0: imul r8, rdx
    r8 = t71;

    // 0x142591cc1: mov rdx, rdi
    rdx = v4502;

    // 0x142591cd4: add r15, r8
    r15 = t72;

    // 0x142591cd7: mov r12, qword ptr [rbp - 0x48]
    r12 = v2927;

    // 0x142591cef: sub rsi, r15
    rsi = v4823;

    // 0x142591d02: add rcx, r15
    rcx = v4849;

    // 0x142591d05: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2897;

    // 0x142591d0d: add rcx, r8
    rcx = v4857;

    // 0x142591d4e: sub r8, r15
    r8 = v4928;

    // 0x142591d65: add rsi, r15
    rsi = v4958;

    // 0x142591d75: add r8, r12
    r8 = v4976;

    // 0x142591d86: add r10d, 0x8bee7ef
    r10 = t73;

    // 0x142591d97: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3885;

    // 0x142591d9b: mov r15, rdx
    r15 = v5016;

    // 0x142591da5: mov rsi, r15
    rsi = v5027;

    // 0x142591dac: mov rdi, r15
    rdi = v5027;

    // 0x142591dba: shl r10, 0x23
    r10 = t74;

    // 0x142591dbe: or r10, rax
    r10 = t75;

    // 0x142591ddd: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3488;

    // 0x142591df2: sub r9, rax
    r9 = v5119;

    // 0x142591df5: mov r13, qword ptr [rbp - 0x70]
    r13 = v3744;

    // 0x142591dfd: add r9, rax
    r9 = v5115;

    // 0x142591e0a: mov r8, rdx
    r8 = v5016;

    // 0x142591e14: mov rax, r8
    rax = v5154;

    // 0x142591e1b: mov rdx, r8
    rdx = v5154;

    // 0x142591e33: sub rax, r9
    rax = v5187;

    // 0x142591e45: sub rdi, r9
    rdi = v5201;

    // 0x142591e48: sub rdi, rax
    rdi = v5203;

    // 0x142591e59: mov r14, qword ptr [rbp - 0x90]
    r14 = v4300;

    // 0x142591e64: mov rcx, rdx
    rcx = v5230;

    // 0x142591e67: sub rcx, r9
    rcx = v5254;

    // 0x142591e6a: sub rcx, rax
    rcx = v5256;

    // 0x142591e6d: sub rcx, rdi
    rcx = v5264;

    // 0x142591e7d: add r9, qword ptr [rbp - 0x60]
    r9 = v4388;

    // 0x142591e81: add r9, rax
    r9 = v5290;

    // 0x142591e84: add r9, rdi
    r9 = v5298;

    // 0x142591e94: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4149;

    // 0x142591e9f: add rax, rdx
    rax = v5316;

    // 0x142591ea6: mov rax, r15
    rax = v5113;

    // 0x142591ec9: sub r9, r10
    r9 = t76;

    // 0x142591ecc: add r12, r10
    r12 = v5067;

    // 0x142591ecf: add rbx, r9
    rbx = t77;

    // 0x142591ed2: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2820;

    // 0x142591ede: mov rax, qword ptr [rbp - 0x50]
    rax = v4597;

    // 0x142591ee5: add rax, r9
    rax = v5367;

    // 0x142591ef0: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4457;

    // 0x142591ef4: mov r8, rdx
    r8 = v5444;

    // 0x142591ef7: shr r8, cl
    r8 = t78;

    // 0x142591f02: sub rbx, rax
    rbx = v5383;

    // 0x142591f05: add r9, r8
    r9 = t79;

    // 0x142591f08: sub r9, rax
    r9 = v5478;

    // 0x142591f0b: add r12, rax
    r12 = v5375;

    // 0x142591f0e: mov rax, rbx
    rax = v5470;

    // 0x142591f11: mov r8, qword ptr [rbp - 0x80]
    r8 = v3789;

    // 0x142591f19: sub r9, rax
    r9 = v5486;

    // 0x142591f1c: sub rbx, rax
    rbx = v5470;

    // 0x142591f1f: add r12, rax
    r12 = v5494;

    // 0x142591f26: mov r13, r14
    r13 = v5248;

    // 0x142591f29: sub rbx, r9
    rbx = v5518;

    // 0x142591f2c: add r12, r9
    r12 = v5526;

    // 0x142591f33: mov r9, rsi
    r9 = v5324;

    // 0x142591f36: add r12, rbx
    r12 = v5548;

    // 0x142591f45: mov ecx, edx
    rcx = t80;

    // 0x142591f47: and ecx, eax
    rcx = t81;

    // 0x142591f56: mov r15, qword ptr [rbp - 0x20]
    r15 = v4401;

    // 0x142591f5a: mov rax, qword ptr [rbp - 0xc0]
    rax = v4414;

    // 0x142591f61: sub r15, rax
    r15 = t82;

    // 0x142591f68: mov dl, byte ptr [rbp - 3]
    rdx = t83;

    // 0x142591f6b: or dl, dil
    rdx = t84;

    // 0x142591f74: mov r14, r8
    r14 = v5504;

    // 0x142591f77: or rsi, r8
    rsi = v5637;

    // 0x142591f7a: mov rdx, r13
    rdx = v5538;

    // 0x142591f7d: or rdx, r9
    rdx = v5560;

    // 0x142591f80: or rdx, rsi
    rdx = v5646;

    // 0x142591f83: imul rsi, r15
    rsi = v5611;

    // 0x142591f87: sub rcx, rax
    rcx = t85;

    // 0x142591f8a: lea r8, [rsi + rax]
    r8 = t86;

    // 0x142591f8e: sub rcx, rsi
    rcx = t87;

    // 0x142591f91: sub r15, rsi
    r15 = t88;

    // 0x142591f98: add r8, rcx
    r8 = v5681;

    // 0x142591f9b: sub r15, rcx
    r15 = v5691;

    // 0x142591fa2: add r15, r8
    r15 = v5703;

    // 0x142591fa9: mov rax, qword ptr [rbp - 0x68]
    rax = v3885;

    // 0x142591fad: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4487;

    // 0x142591fb4: sub rax, rsi
    rax = v5742;

    // 0x142591fb7: imul rax, rdx
    rax = v5746;

    // 0x142591fbb: add rax, rsi
    rax = v5754;

    // 0x142591fcc: imul rcx, r11
    rcx = v5777;

    // 0x142591fdd: imul rax, qword ptr [rbp - 0xb8]
    rax = v4427;

    // 0x142591fe9: mov rax, qword ptr [rbp - 0x50]
    rax = v4597;

    // 0x142591fed: mov rcx, rax
    rcx = v5808;

    // 0x142592012: or rax, rcx
    rax = v5855;

    // 0x142592015: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4431;

    // 0x142592019: sub rcx, rax
    rcx = v5869;

    // 0x14259201c: imul rcx, rdx
    rcx = v5871;

    // 0x142592020: add rcx, rax
    rcx = v5879;

    // 0x142592027: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4444;

    // 0x14259202e: mov rcx, r8
    rcx = v5902;

    // 0x142592041: imul rsi, rdx
    rsi = v5916;

    // 0x14259205c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2794;

    // 0x142592063: sub rdx, rcx
    rdx = v5955;

    // 0x14259206d: or rax, r9
    rax = v5967;

    // 0x142592070: imul rdx, rax
    rdx = v5957;

    // 0x142592074: add rdx, rcx
    rdx = v5981;

    // 0x14259207e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4698;

    // 0x142592082: mov r11, qword ptr [rbp - 0x40]
    r11 = v4457;

    // 0x142592086: sub rcx, r11
    rcx = t89;

    // 0x14259208e: add rcx, r11
    rcx = v6006;

    // 0x142592095: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5448;

    // 0x142592099: sub r11, rdx
    r11 = t90;

    // 0x14259209c: imul r11, rax
    r11 = v6041;

    // 0x1425920a0: add r11, rdx
    r11 = t91;

    // 0x1425920a3: mov rax, qword ptr [rbp - 0x10]
    rax = v4470;

    // 0x1425920a7: sub rax, rcx
    rax = t92;

    // 0x1425920ae: mov r15, r14
    r15 = v5644;

    // 0x1425920ba: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3411;

    // 0x1425920c1: mov eax, r8d
    rax = t93;

    // 0x1425920c4: and eax, ecx
    rax = t94;

    // 0x1425920c6: add eax, eax
    rax = t95;

    // 0x1425920c8: lea edi, [r8 + rcx]
    rdi = t96;

    // 0x1425920d2: and edi, r14d
    rdi = t97;

    // 0x1425920d5: neg eax
    rax = t98;

    // 0x1425920d7: lea r10d, [r8 + rax]
    r10 = t99;

    // 0x1425920db: add r10d, 0xad0575
    r10 = t100;

    // 0x1425920e2: and r10d, r14d
    r10 = t101;

    // 0x1425920e5: mov rax, r8
    rax = v6090;

    // 0x1425920e8: shr rax, 0x19
    rax = t102;

    // 0x1425920ec: mov rbx, r8
    rbx = v6090;

    // 0x1425920ef: shr rbx, 0x18
    rbx = t103;

    // 0x1425920f3: and ebx, 0x2bd1a2
    rbx = t104;

    // 0x1425920fd: setb sil
    rsi = t105;

    // 0x142592107: seta r9b
    r9 = t106;

    // 0x14259210b: add eax, esi
    rax = t107;

    // 0x142592112: lea edi, [rax + rcx]
    rdi = t108;

    // 0x142592115: mov edx, edi
    rdx = t108;

    // 0x142592117: and edx, r14d
    rdx = t109;

    // 0x14259211a: sub edi, ebx
    rdi = t110;

    // 0x14259211c: sub edi, r9d
    rdi = t111;

    // 0x14259211f: and r14d, edi
    r14 = t112;

    // 0x142592122: shl rdi, 0x19
    rdi = t113;

    // 0x142592126: or r10, rdi
    r10 = t114;

    // 0x142592129: mov rdi, r8
    rdi = v6090;

    // 0x14259212c: shr rdi, 0x32
    rdi = t115;

    // 0x142592130: shr r8, 0x31
    r8 = t116;

    // 0x142592134: and r8d, 0x3747
    r8 = t117;

    // 0x142592142: sete cl
    rcx = t118;

    // 0x142592145: and ecx, esi
    rcx = t119;

    // 0x142592150: setb al
    rax = t120;

    // 0x142592153: or eax, ecx
    rax = t121;

    // 0x14259215a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2673;

    // 0x142592161: mov r14, qword ptr [rbp - 0x38]
    r14 = v5330;

    // 0x14259216c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5723;

    // 0x142592174: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5758;

    // 0x14259217c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5793;

    // 0x142592187: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5883;

    // 0x142592199: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4373;

    // 0x1425921a7: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5985;

    // 0x1425921bc: mov r12, rdx
    r12 = v6368;

    // 0x1425921bf: seta cl
    rcx = t122;

    // 0x1425921c4: or ebx, r9d
    rbx = t123;

    // 0x1425921c7: sete dl
    rdx = t124;

    // 0x1425921ca: and edx, r9d
    rdx = t125;

    // 0x1425921cd: or edx, ecx
    rdx = t126;

    // 0x1425921cf: add edx, r8d
    rdx = t127;

    // 0x1425921d2: add eax, edi
    rax = t128;

    // 0x1425921d4: sub eax, edx
    rax = t129;

    // 0x1425921e0: and rcx, r10
    rcx = t130;

    // 0x1425921e3: add eax, 0x3ba3
    rax = t131;

    // 0x1425921e8: shl rax, 0x32
    rax = t132;

    // 0x1425921ec: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6020;

    // 0x1425921f0: sub rcx, rdx
    rcx = t133;

    // 0x1425921f3: add rcx, rax
    rcx = t134;

    // 0x1425921f6: lea rax, [rdx + r15]
    rax = v6583;

    // 0x1425921fa: sub rcx, r15
    rcx = v6593;

    // 0x1425921fd: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6063;

    // 0x142592201: sub rdx, r15
    rdx = v6611;

    // 0x142592204: mov r10, qword ptr [rbp - 0x90]
    r10 = v4300;

    // 0x14259220f: add rax, rcx
    rax = v6601;

    // 0x142592212: sub rdx, rcx
    rdx = v6613;

    // 0x142592215: mov r9, qword ptr [rbp - 0x98]
    r9 = v4149;

    // 0x142592220: add rdx, rax
    rdx = v6627;

    // 0x142592235: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5085;

    // 0x14259223c: mov r8, qword ptr [rbp - 0x80]
    r8 = v3789;

    // 0x142592244: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5230;

    // 0x14259224b: sub rcx, rax
    rcx = v6688;

    // 0x14259224e: mov rsi, rcx
    rsi = v6696;

    // 0x142592266: add rdx, rax
    rdx = v6716;

    // 0x142592276: add rax, rcx
    rax = v6738;

    // 0x14259228b: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3488;

    // 0x1425922ae: add rdx, rcx
    rdx = v6779;

    // 0x1425922b6: sub rcx, rdx
    rcx = v6775;

    // 0x1425922c3: lea rdi, [rcx + rsi]
    rdi = v6801;

    // 0x1425922cb: sub rcx, rdi
    rcx = v6793;

    // 0x1425922d8: add r8, rcx
    r8 = v6817;

    // 0x1425922df: sub rcx, r8
    rcx = v6809;

    // 0x1425922e2: add rcx, rsi
    rcx = v6801;

    // 0x1425922e9: add rax, qword ptr [rbp - 0xe0]
    rax = v4429;

    // 0x1425922f0: add rax, rdx
    rax = v6851;

    // 0x1425922f3: add rax, rdi
    rax = v6859;

    // 0x1425922f6: add rax, r8
    rax = v6867;

    // 0x1425922f9: add rax, rcx
    rax = v6875;

    // 0x142592313: pop rbp
    rbp = v2057;

    // 0x140392e0e: mov rsp, r12
    rsp = v6494;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5562;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6394;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6407;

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
    r9 = v6433;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5938;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6457;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6470;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6053;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6649;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v6935;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v6935;

    // 0x140016112: imul r9, r8
    r9 = t135;

    // 0x140016116: mov r10, r9
    r10 = v7051;

    // 0x140016119: shr r10, 0x20
    r10 = t136;

    // 0x14001611d: mov rcx, r9
    rcx = v7051;

    // 0x140016120: shr rcx, 0x3c
    rcx = t137;

    // 0x140016124: shr r10, cl
    r10 = t138;

    // 0x140016127: xor r10, r9
    r10 = t139;

    // 0x14001612a: imul r10, r8
    r10 = t140;

    // 0x14001612e: xor r10, rax
    r10 = t141;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t142;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t143;

    // 0x140016155: xor rcx, rax
    rcx = t144;

    // 0x140016158: xor rcx, rdx
    rcx = t145;

    // 0x140016165: imul rax, r10
    rax = t146;

    // 0x140016170: sub rdx, rax
    rdx = t147;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t148;
    *(uint8_t*)0x7fff001fee4e = t149;
    *(uint8_t*)0x7fff001fee4d = t150;
    *(uint8_t*)0x7fff001fee4c = t151;
    *(uint8_t*)0x7fff001fee4b = t152;
    *(uint8_t*)0x7fff001fee4a = t153;
    *(uint8_t*)0x7fff001fee49 = t154;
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
    *(uint8_t*)0x7fff001fee77 = t155;
    *(uint8_t*)0x7fff001fee76 = t156;
    *(uint8_t*)0x7fff001fee75 = t157;
    *(uint8_t*)0x7fff001fee74 = t158;
    *(uint8_t*)0x7fff001fee73 = t159;
    *(uint8_t*)0x7fff001fee72 = t160;
    *(uint8_t*)0x7fff001fee71 = t161;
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
    *(uint8_t*)0x7fff001fee97 = t162;
    *(uint8_t*)0x7fff001fee96 = t163;
    *(uint8_t*)0x7fff001fee95 = t164;
    *(uint8_t*)0x7fff001fee94 = t165;
    *(uint8_t*)0x7fff001fee93 = t166;
    *(uint8_t*)0x7fff001fee92 = t167;
    *(uint8_t*)0x7fff001fee91 = t168;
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
    *(uint8_t*)0x7fff001feecf = t169;
    *(uint8_t*)0x7fff001feece = t170;
    *(uint8_t*)0x7fff001feecd = t171;
    *(uint8_t*)0x7fff001feecc = t172;
    *(uint8_t*)0x7fff001feecb = t173;
    *(uint8_t*)0x7fff001feeca = t174;
    *(uint8_t*)0x7fff001feec9 = t175;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t176;
    *(uint8_t*)0x7fff001fee26 = t177;
    *(uint8_t*)0x7fff001fee25 = t178;
    *(uint8_t*)0x7fff001fee24 = t179;
    *(uint8_t*)0x7fff001fee23 = t180;
    *(uint8_t*)0x7fff001fee22 = t181;
    *(uint8_t*)0x7fff001fee21 = t182;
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
    *(uint8_t*)0x7fff001fef2f = t183;
    *(uint8_t*)0x7fff001fef2e = t184;
    *(uint8_t*)0x7fff001fef2d = t185;
    *(uint8_t*)0x7fff001fef2c = t186;
    *(uint8_t*)0x7fff001fef2b = t187;
    *(uint8_t*)0x7fff001fef2a = t188;
    *(uint8_t*)0x7fff001fef29 = t189;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t190;
    *(uint8_t*)0x7fff001fef3e = t191;
    *(uint8_t*)0x7fff001fef3d = t192;
    *(uint8_t*)0x7fff001fef3c = t193;
    *(uint8_t*)0x7fff001fef3b = t194;
    *(uint8_t*)0x7fff001fef3a = t195;
    *(uint8_t*)0x7fff001fef39 = t196;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t197;
    *(uint8_t*)0x7fff001fef46 = t198;
    *(uint8_t*)0x7fff001fef45 = t199;
    *(uint8_t*)0x7fff001fef44 = t200;
    *(uint8_t*)0x7fff001fef43 = t201;
    *(uint8_t*)0x7fff001fef42 = t202;
    *(uint8_t*)0x7fff001fef41 = t203;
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
    *(uint8_t*)0x7fff001fef67 = t204;
    *(uint8_t*)0x7fff001fef66 = t205;
    *(uint8_t*)0x7fff001fef65 = t206;
    *(uint8_t*)0x7fff001fef64 = t207;
    *(uint8_t*)0x7fff001fef63 = t208;
    *(uint8_t*)0x7fff001fef62 = t209;
    *(uint8_t*)0x7fff001fef61 = t210;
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
    *(uint8_t*)0x7fff001fef97 = t211;
    *(uint8_t*)0x7fff001fef96 = t212;
    *(uint8_t*)0x7fff001fef95 = t213;
    *(uint8_t*)0x7fff001fef94 = t214;
    *(uint8_t*)0x7fff001fef93 = t215;
    *(uint8_t*)0x7fff001fef92 = t216;
    *(uint8_t*)0x7fff001fef91 = t217;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t218;
    *(uint8_t*)0x7fff001fef9e = t219;
    *(uint8_t*)0x7fff001fef9d = t220;
    *(uint8_t*)0x7fff001fef9c = t221;
    *(uint8_t*)0x7fff001fef9b = t222;
    *(uint8_t*)0x7fff001fef9a = t223;
    *(uint8_t*)0x7fff001fef99 = t224;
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
    *(uint8_t*)0x7fff001fefb7 = t225;
    *(uint8_t*)0x7fff001fefb6 = t226;
    *(uint8_t*)0x7fff001fefb5 = t227;
    *(uint8_t*)0x7fff001fefb4 = t228;
    *(uint8_t*)0x7fff001fefb3 = t229;
    *(uint8_t*)0x7fff001fefb2 = t230;
    *(uint8_t*)0x7fff001fefb1 = t231;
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

    // 0x14047a7d3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d848bc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d848cd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142591649: push rbp
    *(uint8_t*)0x7fff001fee37 = t204;
    *(uint8_t*)0x7fff001fee36 = t205;
    *(uint8_t*)0x7fff001fee35 = t206;
    *(uint8_t*)0x7fff001fee34 = t207;
    *(uint8_t*)0x7fff001fee33 = t208;
    *(uint8_t*)0x7fff001fee32 = t209;
    *(uint8_t*)0x7fff001fee31 = t210;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142591661: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t232;
    *(uint8_t*)0x7fff001fedae = t233;
    *(uint8_t*)0x7fff001fedad = t234;
    *(uint8_t*)0x7fff001fedac = t235;
    *(uint8_t*)0x7fff001fedab = t236;
    *(uint8_t*)0x7fff001fedaa = t237;
    *(uint8_t*)0x7fff001feda9 = t238;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x142591670: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t239;
    *(uint8_t*)0x7fff001fee26 = t240;
    *(uint8_t*)0x7fff001fee25 = t241;
    *(uint8_t*)0x7fff001fee24 = t242;
    *(uint8_t*)0x7fff001fee23 = t243;
    *(uint8_t*)0x7fff001fee22 = t244;
    *(uint8_t*)0x7fff001fee21 = t245;
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x142591686: shr eax, 0x1f
    *(bytes<0>*)<sym> = t246;

    // 0x142591689: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t247;
    *(uint8_t*)0x7fff001fedde = t248;
    *(uint8_t*)0x7fff001feddd = t249;
    *(uint8_t*)0x7fff001feddc = t250;
    *(uint8_t*)0x7fff001feddb = t251;
    *(uint8_t*)0x7fff001fedda = t252;
    *(uint8_t*)0x7fff001fedd9 = t253;
    *(uint64_t*)0x7fff001fedd8 = v2833;

    // 0x142591691: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t254;
    *(uint8_t*)0x7fff001fedf6 = t255;
    *(uint8_t*)0x7fff001fedf5 = t256;
    *(uint8_t*)0x7fff001fedf4 = t257;
    *(uint8_t*)0x7fff001fedf3 = t258;
    *(uint8_t*)0x7fff001fedf2 = t259;
    *(uint8_t*)0x7fff001fedf1 = t260;
    *(uint64_t*)0x7fff001fedf0 = v2851;

    // 0x14259169f: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x7faedeb0040d0095;

    // 0x1425916a2: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1425916b3: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x7faedeb0040d0096;

    // 0x1425916ba: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v2897;

    // 0x1425916ca: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xcd016bfaaf429daa;

    // 0x1425916d0: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2927;

    // 0x1425916de: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xcd016bfaaf429da9;

    // 0x1425916e1: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2820;

    // 0x1425916e8: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x142591759: mov ecx, ebx
    *(bytes<0>*)<sym> = t261;

    // 0x14259176f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3124;

    // 0x142591777: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t262;
    *(uint8_t*)0x7fff001fede6 = t263;
    *(uint8_t*)0x7fff001fede5 = t264;
    *(uint8_t*)0x7fff001fede4 = t265;
    *(uint8_t*)0x7fff001fede3 = t266;
    *(uint8_t*)0x7fff001fede2 = t267;
    *(uint8_t*)0x7fff001fede1 = t268;
    *(uint64_t*)0x7fff001fede0 = v3137;

    // 0x142591790: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3175;

    // 0x1425917b2: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = 0x20;

    // 0x1425917cb: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v3081;

    // 0x1425917e1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3281;

    // 0x142591830: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x19fae8bbbb7287b2;

    // 0x142591836: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3396;

    // 0x14259184f: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x14259187c: mov ecx, esi
    *(bytes<0>*)<sym> = t269;

    // 0x142591884: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3488;

    // 0x1425918ae: mov ecx, eax
    *(bytes<0>*)<sym> = t270;

    // 0x1425918e7: mov ecx, esi
    *(bytes<0>*)<sym> = t271;

    // 0x142591936: mov ecx, esi
    *(bytes<0>*)<sym> = t272;

    // 0x14259195b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3744;

    // 0x142591973: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3789;

    // 0x142591a01: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3885;

    // 0x142591a18: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xd2;

    // 0x142591a87: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe97e12923449e5cb;

    // 0x142591aa8: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4149;

    // 0x142591ab9: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t273;
    *(uint8_t*)0x7fff001fed5e = t274;
    *(uint8_t*)0x7fff001fed5d = t275;
    *(uint8_t*)0x7fff001fed5c = t276;
    *(uint8_t*)0x7fff001fed5b = t277;
    *(uint8_t*)0x7fff001fed5a = t278;
    *(uint8_t*)0x7fff001fed59 = t279;
    *(uint64_t*)0x7fff001fed58 = v3411;

    // 0x142591af7: and r11d, 0x117dcfdf
    *(bytes<0>*)<sym> = t280;

    // 0x142591afe: cmp r8, rsi
    *(bytes<0>*)<sym> = t281;

    // 0x142591b01: adc r10d, 0
    *(bytes<0>*)<sym> = t282;

    // 0x142591b08: cmp r8, rax
    *(bytes<0>*)<sym> = t283;

    // 0x142591b0b: sbb r10d, r11d
    *(bytes<0>*)<sym> = t284;

    // 0x142591b12: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4300;

    // 0x142591b59: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t285;
    *(uint8_t*)0x7fff001fed4e = t286;
    *(uint8_t*)0x7fff001fed4d = t287;
    *(uint8_t*)0x7fff001fed4c = t288;
    *(uint8_t*)0x7fff001fed4b = t289;
    *(uint8_t*)0x7fff001fed4a = t290;
    *(uint8_t*)0x7fff001fed49 = t291;
    *(uint64_t*)0x7fff001fed48 = v4373;

    // 0x142591b63: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0xdf;
    *(uint8_t*)0x7fff001fedd6 = 0x41;
    *(uint8_t*)0x7fff001fedd5 = 0x2d;
    *(uint8_t*)0x7fff001fedd4 = 0xf4;
    *(uint8_t*)0x7fff001fedd3 = 0xed;
    *(uint8_t*)0x7fff001fedd2 = 0x3;
    *(uint8_t*)0x7fff001fedd1 = 0xa2;
    *(uint64_t*)0x7fff001fedd0 = v4388;

    // 0x142591b6b: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t292;
    *(uint8_t*)0x7fff001fee16 = t293;
    *(uint8_t*)0x7fff001fee15 = t294;
    *(uint8_t*)0x7fff001fee14 = t295;
    *(uint8_t*)0x7fff001fee13 = t296;
    *(uint8_t*)0x7fff001fee12 = t297;
    *(uint8_t*)0x7fff001fee11 = t298;
    *(uint64_t*)0x7fff001fee10 = v4401;

    // 0x142591b73: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t299;
    *(uint8_t*)0x7fff001fed76 = t300;
    *(uint8_t*)0x7fff001fed75 = t301;
    *(uint8_t*)0x7fff001fed74 = t302;
    *(uint8_t*)0x7fff001fed73 = t303;
    *(uint8_t*)0x7fff001fed72 = t304;
    *(uint8_t*)0x7fff001fed71 = t305;
    *(uint64_t*)0x7fff001fed70 = v4414;

    // 0x142591b8f: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t306;
    *(uint8_t*)0x7fff001fee06 = t307;
    *(uint8_t*)0x7fff001fee05 = t308;
    *(uint8_t*)0x7fff001fee04 = t309;
    *(uint8_t*)0x7fff001fee03 = t310;
    *(uint8_t*)0x7fff001fee02 = t311;
    *(uint8_t*)0x7fff001fee01 = t312;
    *(uint64_t*)0x7fff001fee00 = v4431;

    // 0x142591b9a: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4444;

    // 0x142591ba8: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t313;
    *(uint8_t*)0x7fff001fedf6 = t314;
    *(uint8_t*)0x7fff001fedf5 = t315;
    *(uint8_t*)0x7fff001fedf4 = t316;
    *(uint8_t*)0x7fff001fedf3 = t317;
    *(uint8_t*)0x7fff001fedf2 = t318;
    *(uint8_t*)0x7fff001fedf1 = t319;
    *(uint64_t*)0x7fff001fedf0 = v4457;

    // 0x142591bb3: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t320;
    *(uint8_t*)0x7fff001fee26 = t321;
    *(uint8_t*)0x7fff001fee25 = t322;
    *(uint8_t*)0x7fff001fee24 = t323;
    *(uint8_t*)0x7fff001fee23 = t324;
    *(uint8_t*)0x7fff001fee22 = t325;
    *(uint8_t*)0x7fff001fee21 = t326;
    *(uint64_t*)0x7fff001fee20 = v4470;

    // 0x142591bc3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4487;

    // 0x142591c2d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4597;

    // 0x142591c5f: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v4429;

    // 0x142591c7a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4698;

    // 0x142591c8b: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v4427;

    // 0x142591d82: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v4984;

    // 0x142591d86: add r10d, 0x8bee7ef
    *(bytes<0>*)<sym> = t327;

    // 0x142591dcc: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x87;
    *(uint8_t*)0x7fff001fedde = 0xcc;
    *(uint8_t*)0x7fff001feddd = 0x80;
    *(uint8_t*)0x7fff001feddc = 0xf9;
    *(uint8_t*)0x7fff001feddb = 0x33;
    *(uint8_t*)0x7fff001fedda = 0x2f;
    *(uint8_t*)0x7fff001fedd9 = 0x1;
    *(uint64_t*)0x7fff001fedd8 = v5085;

    // 0x142591e55: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xb1;
    *(uint8_t*)0x7fff001fedee = 0x71;
    *(uint8_t*)0x7fff001feded = 0x45;
    *(uint8_t*)0x7fff001fedec = 0xaf;
    *(uint8_t*)0x7fff001fedeb = 0x70;
    *(uint8_t*)0x7fff001fedea = 0x19;
    *(uint8_t*)0x7fff001fede9 = 0xb1;
    *(uint64_t*)0x7fff001fede8 = v5230;

    // 0x142591ea2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x48;
    *(uint8_t*)0x7fff001fedfe = 0xf1;
    *(uint8_t*)0x7fff001fedfd = 0xb9;
    *(uint8_t*)0x7fff001fedfc = 0x40;
    *(uint8_t*)0x7fff001fedfb = 0x9e;
    *(uint8_t*)0x7fff001fedfa = 0xf6;
    *(uint8_t*)0x7fff001fedf9 = 0xb6;
    *(uint64_t*)0x7fff001fedf8 = v5330;

    // 0x142591efa: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t328;
    *(uint8_t*)0x7fff001fedbe = t329;
    *(uint8_t*)0x7fff001fedbd = t330;
    *(uint8_t*)0x7fff001fedbc = t331;
    *(uint8_t*)0x7fff001fedbb = t332;
    *(uint8_t*)0x7fff001fedba = t333;
    *(uint8_t*)0x7fff001fedb9 = t334;
    *(uint64_t*)0x7fff001fedb8 = v5448;

    // 0x142591f45: mov ecx, edx
    *(bytes<0>*)<sym> = t335;

    // 0x142591f47: and ecx, eax
    *(bytes<0>*)<sym> = t336;

    // 0x142591fa5: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t337;
    *(uint8_t*)0x7fff001fee16 = t338;
    *(uint8_t*)0x7fff001fee15 = t339;
    *(uint8_t*)0x7fff001fee14 = t340;
    *(uint8_t*)0x7fff001fee13 = t341;
    *(uint8_t*)0x7fff001fee12 = t342;
    *(uint8_t*)0x7fff001fee11 = t343;
    *(uint64_t*)0x7fff001fee10 = v5723;

    // 0x142591fbe: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x4;
    *(uint64_t*)0x7fff001fedc8 = v5758;

    // 0x142591fe5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xf0;
    *(uint64_t*)0x7fff001fee18 = v5793;

    // 0x142592023: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t344;
    *(uint8_t*)0x7fff001fee06 = t345;
    *(uint8_t*)0x7fff001fee05 = t346;
    *(uint8_t*)0x7fff001fee04 = t347;
    *(uint8_t*)0x7fff001fee03 = t348;
    *(uint8_t*)0x7fff001fee02 = t349;
    *(uint8_t*)0x7fff001fee01 = t350;
    *(uint64_t*)0x7fff001fee00 = v5883;

    // 0x142592077: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t351;
    *(uint8_t*)0x7fff001fedae = t352;
    *(uint8_t*)0x7fff001fedad = t353;
    *(uint8_t*)0x7fff001fedac = t354;
    *(uint8_t*)0x7fff001fedab = t355;
    *(uint8_t*)0x7fff001fedaa = t356;
    *(uint8_t*)0x7fff001feda9 = t357;
    *(uint64_t*)0x7fff001feda8 = v5985;

    // 0x142592091: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t358;
    *(uint8_t*)0x7fff001fee0e = t359;
    *(uint8_t*)0x7fff001fee0d = t360;
    *(uint8_t*)0x7fff001fee0c = t361;
    *(uint8_t*)0x7fff001fee0b = t362;
    *(uint8_t*)0x7fff001fee0a = t363;
    *(uint8_t*)0x7fff001fee09 = t364;
    *(uint64_t*)0x7fff001fee08 = v6020;

    // 0x1425920aa: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t365;
    *(uint8_t*)0x7fff001fee26 = t366;
    *(uint8_t*)0x7fff001fee25 = t367;
    *(uint8_t*)0x7fff001fee24 = t368;
    *(uint8_t*)0x7fff001fee23 = t369;
    *(uint8_t*)0x7fff001fee22 = t370;
    *(uint8_t*)0x7fff001fee21 = t371;
    *(uint64_t*)0x7fff001fee20 = v6063;

    // 0x1425920c1: mov eax, r8d
    *(bytes<0>*)<sym> = t372;

    // 0x1425920c4: and eax, ecx
    *(bytes<0>*)<sym> = t373;

    // 0x1425920c6: add eax, eax
    *(bytes<0>*)<sym> = t374;

    // 0x1425920c8: lea edi, [r8 + rcx]
    *(bytes<0>*)<sym> = t375;

    // 0x1425920d2: and edi, r14d
    *(bytes<0>*)<sym> = t376;

    // 0x1425920d5: neg eax
    *(bytes<0>*)<sym> = t377;

    // 0x1425920d7: lea r10d, [r8 + rax]
    *(bytes<0>*)<sym> = t378;

    // 0x1425920db: add r10d, 0xad0575
    *(bytes<0>*)<sym> = t379;

    // 0x1425920e2: and r10d, r14d
    *(bytes<0>*)<sym> = t380;

    // 0x1425920f3: and ebx, 0x2bd1a2
    *(bytes<0>*)<sym> = t381;

    // 0x1425920fb: cmp edi, ecx
    *(bytes<0>*)<sym> = t382;

    // 0x142592104: cmp r10d, edi
    *(bytes<0>*)<sym> = t383;

    // 0x14259210b: add eax, esi
    *(bytes<0>*)<sym> = t384;

    // 0x142592112: lea edi, [rax + rcx]
    *(bytes<0>*)<sym> = t385;

    // 0x142592117: and edx, r14d
    *(bytes<0>*)<sym> = t386;

    // 0x14259211a: sub edi, ebx
    *(bytes<0>*)<sym> = t387;

    // 0x14259211c: sub edi, r9d
    *(bytes<0>*)<sym> = t388;

    // 0x14259211f: and r14d, edi
    *(bytes<0>*)<sym> = t389;

    // 0x142592134: and r8d, 0x3747
    *(bytes<0>*)<sym> = t390;

    // 0x14259213d: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t391;

    // 0x142592145: and ecx, esi
    *(bytes<0>*)<sym> = t392;

    // 0x14259214e: cmp edx, esi
    *(bytes<0>*)<sym> = t393;

    // 0x142592153: or eax, ecx
    *(bytes<0>*)<sym> = t394;

    // 0x142592157: cmp r14d, edx
    *(bytes<0>*)<sym> = t395;

    // 0x142592165: mov qword ptr [rdx], r14
    *(uint8_t*)0x7fff001fee47 = 0x48;
    *(uint8_t*)0x7fff001fee46 = 0xf1;
    *(uint8_t*)0x7fff001fee45 = 0xb9;
    *(uint8_t*)0x7fff001fee44 = 0x40;
    *(uint8_t*)0x7fff001fee43 = 0x9e;
    *(uint8_t*)0x7fff001fee42 = 0xf6;
    *(uint8_t*)0x7fff001fee41 = 0xb6;
    *(uint64_t*)0x7fff001fee40 = v6370;

    // 0x142592168: mov qword ptr [rdx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t396;
    *(uint8_t*)0x7fff001fee4e = t397;
    *(uint8_t*)0x7fff001fee4d = t398;
    *(uint8_t*)0x7fff001fee4c = t399;
    *(uint8_t*)0x7fff001fee4b = t400;
    *(uint8_t*)0x7fff001fee4a = t401;
    *(uint8_t*)0x7fff001fee49 = t402;
    *(uint64_t*)0x7fff001fee48 = v5562;

    // 0x142592170: mov qword ptr [rdx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t403;
    *(uint8_t*)0x7fff001fee76 = t404;
    *(uint8_t*)0x7fff001fee75 = t405;
    *(uint8_t*)0x7fff001fee74 = t406;
    *(uint8_t*)0x7fff001fee73 = t407;
    *(uint8_t*)0x7fff001fee72 = t408;
    *(uint8_t*)0x7fff001fee71 = t409;
    *(uint64_t*)0x7fff001fee70 = v6394;

    // 0x142592178: mov qword ptr [rdx + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6407;

    // 0x142592180: mov qword ptr [rdx + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6420;

    // 0x14259218b: mov qword ptr [rdx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t410;
    *(uint8_t*)0x7fff001fef2e = t411;
    *(uint8_t*)0x7fff001fef2d = t412;
    *(uint8_t*)0x7fff001fef2c = t413;
    *(uint8_t*)0x7fff001fef2b = t414;
    *(uint8_t*)0x7fff001fef2a = t415;
    *(uint8_t*)0x7fff001fef29 = t416;
    *(uint64_t*)0x7fff001fef28 = v6433;

    // 0x142592192: mov qword ptr [rdx + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5938;

    // 0x1425921a0: mov qword ptr [rdx + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t417;
    *(uint8_t*)0x7fff001fef46 = t418;
    *(uint8_t*)0x7fff001fef45 = t419;
    *(uint8_t*)0x7fff001fef44 = t420;
    *(uint8_t*)0x7fff001fef43 = t421;
    *(uint8_t*)0x7fff001fef42 = t422;
    *(uint8_t*)0x7fff001fef41 = t423;
    *(uint64_t*)0x7fff001fef40 = v6457;

    // 0x1425921ae: mov qword ptr [rdx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t424;
    *(uint8_t*)0x7fff001fef66 = t425;
    *(uint8_t*)0x7fff001fef65 = t426;
    *(uint8_t*)0x7fff001fef64 = t427;
    *(uint8_t*)0x7fff001fef63 = t428;
    *(uint8_t*)0x7fff001fef62 = t429;
    *(uint8_t*)0x7fff001fef61 = t430;
    *(uint64_t*)0x7fff001fef60 = v6470;

    // 0x1425921b5: mov qword ptr [rdx + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t431;
    *(uint8_t*)0x7fff001fef96 = t432;
    *(uint8_t*)0x7fff001fef95 = t433;
    *(uint8_t*)0x7fff001fef94 = t434;
    *(uint8_t*)0x7fff001fef93 = t435;
    *(uint8_t*)0x7fff001fef92 = t436;
    *(uint8_t*)0x7fff001fef91 = t437;
    *(uint64_t*)0x7fff001fef90 = v6053;

    // 0x1425921c4: or ebx, r9d
    *(bytes<0>*)<sym> = t438;

    // 0x1425921ca: and edx, r9d
    *(bytes<0>*)<sym> = t439;

    // 0x1425921cd: or edx, ecx
    *(bytes<0>*)<sym> = t440;

    // 0x1425921cf: add edx, r8d
    *(bytes<0>*)<sym> = t441;

    // 0x1425921d2: add eax, edi
    *(bytes<0>*)<sym> = t442;

    // 0x1425921d4: sub eax, edx
    *(bytes<0>*)<sym> = t443;

    // 0x1425921e3: add eax, 0x3ba3
    *(bytes<0>*)<sym> = t444;

    // 0x142592223: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t445;
    *(uint8_t*)0x7fff001fefb6 = t446;
    *(uint8_t*)0x7fff001fefb5 = t447;
    *(uint8_t*)0x7fff001fefb4 = t448;
    *(uint8_t*)0x7fff001fefb3 = t449;
    *(uint8_t*)0x7fff001fefb2 = t450;
    *(uint8_t*)0x7fff001fefb1 = t451;
    *(uint64_t*)0x7fff001fefb0 = v6649;

    // 0x142592279: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xbe;
    *(uint8_t*)0x7fff001fefde = 0x3;
    *(uint8_t*)0x7fff001fefdd = 0xd8;
    *(uint8_t*)0x7fff001fefdc = 0xea;
    *(uint8_t*)0x7fff001fefdb = 0x1a;
    *(uint8_t*)0x7fff001fefda = 0x34;
    *(uint8_t*)0x7fff001fefd9 = 0xd2;
    *(uint64_t*)0x7fff001fefd8 = v6746;

    // 0x140392e11: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x2e;
    *(uint64_t*)0x7fff001fee38 = 0x140392e16;

    // 0x140392e1e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x2e;
    *(uint64_t*)0x7fff001feff8 = 0x140392e22;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t452;
    *(uint8_t*)0x7fff001feff6 = t453;
    *(uint8_t*)0x7fff001feff5 = t454;
    *(uint8_t*)0x7fff001feff4 = t455;
    *(uint8_t*)0x7fff001feff3 = t456;
    *(uint8_t*)0x7fff001feff2 = t457;
    *(uint8_t*)0x7fff001feff1 = t458;
    *(uint64_t*)0x7fff001feff0 = v6955;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t459;
    *(uint8_t*)0x7fff001fefee = t460;
    *(uint8_t*)0x7fff001fefed = t461;
    *(uint8_t*)0x7fff001fefec = t462;
    *(uint8_t*)0x7fff001fefeb = t463;
    *(uint8_t*)0x7fff001fefea = t464;
    *(uint8_t*)0x7fff001fefe9 = t465;
    *(uint64_t*)0x7fff001fefe8 = v6985;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x7aff1c05247760a4: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t466;
    *(uint8_t*)0x473bc3592500153c = t466;

    // 0x7aff1c05247760a6: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t467;
    *(uint8_t*)0x473bc3592500153c = t467;

    // 0x7aff1c05247760a8: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t468;
    *(uint8_t*)0x473bc3592500153c = t468;

    // 0x7aff1c05247760aa: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t469;
    *(uint8_t*)0x473bc3592500153c = t469;

    // 0x7aff1c05247760ac: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t470;
    *(uint8_t*)0x473bc3592500153c = t470;

    // 0x7aff1c05247760ae: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t471;
    *(uint8_t*)0x473bc3592500153c = t471;

    // 0x7aff1c05247760b0: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t472;
    *(uint8_t*)0x473bc3592500153c = t472;

    // 0x7aff1c05247760b2: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t473;
    *(uint8_t*)0x473bc3592500153c = t473;

    // 0x7aff1c05247760b4: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t474;
    *(uint8_t*)0x473bc3592500153c = t474;

    // 0x7aff1c05247760b6: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t475;
    *(uint8_t*)0x473bc3592500153c = t475;

    // 0x7aff1c05247760b8: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t476;
    *(uint8_t*)0x473bc3592500153c = t476;

    // 0x7aff1c05247760ba: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t477;
    *(uint8_t*)0x473bc3592500153c = t477;

    // 0x7aff1c05247760bc: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t478;
    *(uint8_t*)0x473bc3592500153c = t478;

    // 0x7aff1c05247760be: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t479;
    *(uint8_t*)0x473bc3592500153c = t479;

    // 0x7aff1c05247760c0: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t480;
    *(uint8_t*)0x473bc3592500153c = t480;

    // 0x7aff1c05247760c2: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t481;
    *(uint8_t*)0x473bc3592500153c = t481;

    // 0x7aff1c05247760c4: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t482;
    *(uint8_t*)0x473bc3592500153c = t482;

    // 0x7aff1c05247760c6: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t483;
    *(uint8_t*)0x473bc3592500153c = t483;

    // 0x7aff1c05247760c8: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t484;
    *(uint8_t*)0x473bc3592500153c = t484;

    // 0x7aff1c05247760ca: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t485;
    *(uint8_t*)0x473bc3592500153c = t485;

    // 0x7aff1c05247760cc: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t486;
    *(uint8_t*)0x473bc3592500153c = t486;

    // 0x7aff1c05247760ce: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t487;
    *(uint8_t*)0x473bc3592500153c = t487;

    // 0x7aff1c05247760d0: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t488;
    *(uint8_t*)0x473bc3592500153c = t488;

    // 0x7aff1c05247760d2: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t489;
    *(uint8_t*)0x473bc3592500153c = t489;

    // 0x7aff1c05247760d4: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t490;
    *(uint8_t*)0x473bc3592500153c = t490;

    // 0x7aff1c05247760d6: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t491;
    *(uint8_t*)0x473bc3592500153c = t491;

    // 0x7aff1c05247760d8: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t492;
    *(uint8_t*)0x473bc3592500153c = t492;

    // 0x7aff1c05247760da: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t493;
    *(uint8_t*)0x473bc3592500153c = t493;

    // 0x7aff1c05247760dc: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t494;
    *(uint8_t*)0x473bc3592500153c = t494;

    // 0x7aff1c05247760de: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t495;
    *(uint8_t*)0x473bc3592500153c = t495;

    // 0x7aff1c05247760e0: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t496;
    *(uint8_t*)0x473bc3592500153c = t496;

    // 0x7aff1c05247760e2: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t497;
    *(uint8_t*)0x473bc3592500153c = t497;

    // 0x7aff1c05247760e4: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t498;
    *(uint8_t*)0x473bc3592500153c = t498;

    // 0x7aff1c05247760e6: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t499;
    *(uint8_t*)0x473bc3592500153c = t499;

    // 0x7aff1c05247760e8: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t500;
    *(uint8_t*)0x473bc3592500153c = t500;

    // 0x7aff1c05247760ea: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t501;
    *(uint8_t*)0x473bc3592500153c = t501;

    // 0x7aff1c05247760ec: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t502;
    *(uint8_t*)0x473bc3592500153c = t502;

    // 0x7aff1c05247760ee: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t503;
    *(uint8_t*)0x473bc3592500153c = t503;

    // 0x7aff1c05247760f0: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t504;
    *(uint8_t*)0x473bc3592500153c = t504;

    // 0x7aff1c05247760f2: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t505;
    *(uint8_t*)0x473bc3592500153c = t505;

    // 0x7aff1c05247760f4: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t506;
    *(uint8_t*)0x473bc3592500153c = t506;

    // 0x7aff1c05247760f6: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t507;
    *(uint8_t*)0x473bc3592500153c = t507;

    // 0x7aff1c05247760f8: add byte ptr [rax], al
    *(uint8_t*)0x473bc3592500153c = t508;
    *(uint8_t*)0x473bc3592500153c = t508;
```
