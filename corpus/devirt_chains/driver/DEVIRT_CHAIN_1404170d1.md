# Devirtualized pseudocode — chain driver_1404170d1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404170d1` |
| seed | `0x94fdd38714dffe0b` |
| insns_emulated | `3722` |
| expected_insns | `1044` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1c18dc8517cfb15b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 977 |
| raw mem_writes | 6507 |
| stmts after lifting | 2336 |
| constant-only writes before fold | 1363 |
| constant-only writes after fold  | 1363 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 743 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x1c18dc8517cf9ceb
   rcx = 0x7fff001ff260
   rdx = 0x7fff001ff130
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1c18dc8517cfb15d
```

## CSE common sub-expressions

```
    t1 = (v2869 - v2792)
    t2 = (v2794 - v2792)
    t3 = (v2976 + v2947)
    t4 = (v2984 - v2881)
    t5 = (v3000 + v2992)
    t6 = (v2881 + v2792)
    t7 = (v3010 + v3012)
    t8 = (v2871 - v2881)
    t9 = (v3067 - v3012)
   t10 = (v3737 + v3716)
   t11 = (v3758 + v3716)
   t12 = (v5044 ^ v5040)
   t13 = (v5046 * v5040)
   t14 = (v5057 >> 0x3c)
   t15 = (v5083 >> 0x20)
   t16 = zext<?>(v5094)
   t17 = (v5087 >> (zext<64>(extract<7:0>(v5059)) & 0x3f))
   t18 = (v5116 ^ v5114)
   t19 = (v5118 * v5114)
   t20 = (v5129 >> 0x3c)
   t21 = (v5138 >> 0x20)
   t22 = zext<?>(v5149)
   t23 = (v5142 >> (zext<64>(extract<7:0>(v5131)) & 0x3f))
   t24 = (v5097 ^ v5053)
   t25 = (v5159 * v5040)
   t26 = (v5152 ^ v5125)
   t27 = (v5170 * v5114)
   t28 = (v5166 ^ v5177)
   t29 = (v5190 ^ v5188)
   t30 = (v5192 * v5188)
   t31 = (v5203 >> 0x3c)
   t32 = (v5212 >> 0x20)
   t33 = zext<?>(v5223)
   t34 = (v5216 >> (zext<64>(extract<7:0>(v5205)) & 0x3f))
   t35 = (v5233 ^ v5181)
   t36 = (v5226 ^ v5199)
   t37 = (v5242 * v5188)
   t38 = (v5249 ^ v5177)
   t39 = (v5260 ^ v5253)
   t40 = (v5262 | v5235)
   t41 = concat(0xa6d7f7, ((v5318 == 1) ? 0x1 : 0x0))
   t42 = concat(0xa6d7f7, (((v5318 == 1) ? 0x1 : 0x0) & 0x1))
   t43 = (v5331 ^ v5329)
   t44 = (v5333 * v5329)
   t45 = (v5344 >> 0x3c)
   t46 = (v5353 >> 0x20)
   t47 = zext<?>(v5364)
   t48 = (v5357 >> (zext<64>(extract<7:0>(v5346)) & 0x3f))
   t49 = (v5367 ^ v5340)
   t50 = (v5374 * v5329)
   t51 = (v5381 ^ v5177)
   t52 = concat(0x0, ((v5407 == 1) ? 0x1 : 0x0))
   t53 = (v5415 ^ v5413)
   t54 = (v5417 * v5413)
   t55 = (v5428 >> 0x3c)
   t56 = (v5437 >> 0x20)
   t57 = zext<?>(v5450)
   t58 = (v5443 >> (zext<64>(extract<7:0>(v5430)) & 0x3f))
   t59 = zext<?>(v5461)
   t60 = zext<?>(v5464)
   t61 = (v5453 ^ v5439)
   t62 = (v5474 * v5413)
   t63 = (v5481 ^ v5177)
   t64 = (v5503 - v5284)
   t65 = (v5505 - v5311)
   t66 = (v5547 + v5526)
   t67 = (v5549 * v5472)
   t68 = (v5773 + v5534)
   t69 = (v5810 + v5513)
   t70 = (v5826 - v5818)
   t71 = (v6107 | v5472)
   t72 = (v6109 | v6077)
   t73 = (v6116 * v6099)
   t74 = (v6129 * v6095)
   t75 = (v6095 + v6135)
   t76 = (v6189 - v6123)
   t77 = (v6348 - v5773)
   t78 = (v6374 + v6366)
   t79 = (v5818 + v3861)
   t80 = (v6400 + v6392)
   t81 = (v6435 * v6437)
   t82 = (v6453 * v6451)
   t83 = (v6455 + v6439)
   t84 = (v6447 * v6433)
   t85 = (v6498 * v6437)
   t86 = (v6437 * v6451)
   t87 = (v6500 + v6467)
   t88 = (v6490 + v6508)
   t89 = (v6467 - v6526)
   t90 = (v6546 + v6504)
   t91 = (v6508 + v6539)
   t92 = (v6564 + v6508)
   t93 = (v6568 - v6526)
   t94 = (v6570 - v6526)
   t95 = (v6526 + v6459)
   t96 = (v6554 * v6602)
   t97 = (v6578 - v6604)
   t98 = (v6586 - v6604)
   t99 = (v6594 + v6604)
  t100 = (v6702 - v6698)
  t101 = (v6696 - v6698)
  t102 = (v6716 - v6712)
  t103 = (v6732 - v6698)
  t104 = (v6734 - v6712)
  t105 = (v6181 - v6698)
  t106 = (v6750 - v6712)
  t107 = (v6698 + v6768)
  t108 = (v6787 + v6712)
  t109 = (v6724 * v6602)
  t110 = (v6742 - v6803)
  t111 = (v6758 - v6803)
  t112 = (v6795 + v6803)
  t113 = (v7170 - v7127)
  t114 = (v7188 + v7180)
  t115 = (v7190 * v6602)
  t116 = (v7221 - v7198)
  t117 = (v7237 + v7229)
  t118 = (v7350 * v6602)
  t119 = (v7340 - v7360)
  t120 = (v7383 + v7375)
  t121 = (v7407 + v7399)
  t122 = (v7417 * v6602)
  t123 = (v7095 - v7425)
  t124 = (v7103 - v7425)
  t125 = (v7540 - v7533)
  t126 = (v7550 + v7542)
  t127 = (v7598 * v7552)
  t128 = (v7660 + v7425)
  t129 = (v7730 - v7728)
  t130 = (v7721 | v7358)
  t131 = (v7747 * v7732)
  t132 = (v7754 + v7728)
  t133 = (v7785 + v7781)
  t134 = (v7795 - v7787)
  t135 = (v7807 + v7797)
  t136 = (v7777 - v7823)
  t137 = (v7827 - v7781)
  t138 = (v7835 * v7358)
  t139 = (v7847 - v7823)
  t140 = (v7849 - v7781)
  t141 = (v7857 - v7843)
  t142 = (v7781 + v6768)
  t143 = (v7877 + v7823)
  t144 = (v7885 + v7843)
  t145 = (v7928 + v7198)
  t146 = (v7944 + v7936)
  t147 = (v7997 + v7360)
  t148 = (v8021 + v6414)
  t149 = (v8037 + v8029)
  t150 = extract<63:56>(v2048)
  t151 = extract<55:48>(v2048)
  t152 = extract<47:40>(v2048)
  t153 = extract<39:32>(v2048)
  t154 = extract<31:24>(v2048)
  t155 = extract<23:16>(v2048)
  t156 = extract<15:8>(v2048)
  t157 = extract<63:56>(v2050)
  t158 = extract<55:48>(v2050)
  t159 = extract<47:40>(v2050)
  t160 = extract<39:32>(v2050)
  t161 = extract<31:24>(v2050)
  t162 = extract<23:16>(v2050)
  t163 = extract<15:8>(v2050)
  t164 = extract<63:56>(v2054)
  t165 = extract<55:48>(v2054)
  t166 = extract<47:40>(v2054)
  t167 = extract<39:32>(v2054)
  t168 = extract<31:24>(v2054)
  t169 = extract<23:16>(v2054)
  t170 = extract<15:8>(v2054)
  t171 = extract<63:56>(v2058)
  t172 = extract<55:48>(v2058)
  t173 = extract<47:40>(v2058)
  t174 = extract<39:32>(v2058)
  t175 = extract<31:24>(v2058)
  t176 = extract<23:16>(v2058)
  t177 = extract<15:8>(v2058)
  t178 = extract<63:56>(v2056)
  t179 = extract<55:48>(v2056)
  t180 = extract<47:40>(v2056)
  t181 = extract<39:32>(v2056)
  t182 = extract<31:24>(v2056)
  t183 = extract<23:16>(v2056)
  t184 = extract<15:8>(v2056)
  t185 = extract<63:56>(v2051)
  t186 = extract<55:48>(v2051)
  t187 = extract<47:40>(v2051)
  t188 = extract<39:32>(v2051)
  t189 = extract<31:24>(v2051)
  t190 = extract<23:16>(v2051)
  t191 = extract<15:8>(v2051)
  t192 = extract<63:56>(v2053)
  t193 = extract<55:48>(v2053)
  t194 = extract<47:40>(v2053)
  t195 = extract<39:32>(v2053)
  t196 = extract<31:24>(v2053)
  t197 = extract<23:16>(v2053)
  t198 = extract<15:8>(v2053)
  t199 = extract<63:56>(v2055)
  t200 = extract<55:48>(v2055)
  t201 = extract<47:40>(v2055)
  t202 = extract<39:32>(v2055)
  t203 = extract<31:24>(v2055)
  t204 = extract<23:16>(v2055)
  t205 = extract<15:8>(v2055)
  t206 = extract<63:56>(v2057)
  t207 = extract<55:48>(v2057)
  t208 = extract<47:40>(v2057)
  t209 = extract<39:32>(v2057)
  t210 = extract<31:24>(v2057)
  t211 = extract<23:16>(v2057)
  t212 = extract<15:8>(v2057)
  t213 = extract<63:56>(v2403)
  t214 = extract<55:48>(v2403)
  t215 = extract<47:40>(v2403)
  t216 = extract<39:32>(v2403)
  t217 = extract<31:24>(v2403)
  t218 = extract<23:16>(v2403)
  t219 = extract<15:8>(v2403)
  t220 = extract<63:56>(v2059)
  t221 = extract<55:48>(v2059)
  t222 = extract<47:40>(v2059)
  t223 = extract<39:32>(v2059)
  t224 = extract<31:24>(v2059)
  t225 = extract<23:16>(v2059)
  t226 = extract<15:8>(v2059)
  t227 = extract<63:56>(v2049)
  t228 = extract<55:48>(v2049)
  t229 = extract<47:40>(v2049)
  t230 = extract<39:32>(v2049)
  t231 = extract<31:24>(v2049)
  t232 = extract<23:16>(v2049)
  t233 = extract<15:8>(v2049)
  t234 = extract<63:56>(v2792)
  t235 = extract<55:48>(v2792)
  t236 = extract<47:40>(v2792)
  t237 = extract<39:32>(v2792)
  t238 = extract<31:24>(v2792)
  t239 = extract<23:16>(v2792)
  t240 = extract<15:8>(v2792)
  t241 = extract<63:56>(v3016)
  t242 = extract<55:48>(v3016)
  t243 = extract<47:40>(v3016)
  t244 = extract<39:32>(v3016)
  t245 = extract<31:24>(v3016)
  t246 = extract<23:16>(v3016)
  t247 = extract<15:8>(v3016)
  t248 = extract<63:56>(v3739)
  t249 = extract<55:48>(v3739)
  t250 = extract<47:40>(v3739)
  t251 = extract<39:32>(v3739)
  t252 = extract<31:24>(v3739)
  t253 = extract<23:16>(v3739)
  t254 = extract<15:8>(v3739)
  t255 = extract<63:56>(v3760)
  t256 = extract<55:48>(v3760)
  t257 = extract<47:40>(v3760)
  t258 = extract<39:32>(v3760)
  t259 = extract<31:24>(v3760)
  t260 = extract<23:16>(v3760)
  t261 = extract<15:8>(v3760)
  t262 = extract<63:56>(v3874)
  t263 = extract<55:48>(v3874)
  t264 = extract<47:40>(v3874)
  t265 = extract<39:32>(v3874)
  t266 = extract<31:24>(v3874)
  t267 = extract<23:16>(v3874)
  t268 = extract<15:8>(v3874)
  t269 = extract<63:56>(v3887)
  t270 = extract<55:48>(v3887)
  t271 = extract<47:40>(v3887)
  t272 = extract<39:32>(v3887)
  t273 = extract<31:24>(v3887)
  t274 = extract<23:16>(v3887)
  t275 = extract<15:8>(v3887)
  t276 = extract<63:56>(v3913)
  t277 = extract<55:48>(v3913)
  t278 = extract<47:40>(v3913)
  t279 = extract<39:32>(v3913)
  t280 = extract<31:24>(v3913)
  t281 = extract<23:16>(v3913)
  t282 = extract<15:8>(v3913)
  t283 = extract<63:56>(v3926)
  t284 = extract<55:48>(v3926)
  t285 = extract<47:40>(v3926)
  t286 = extract<39:32>(v3926)
  t287 = extract<31:24>(v3926)
  t288 = extract<23:16>(v3926)
  t289 = extract<15:8>(v3926)
  t290 = extract<63:56>(v3939)
  t291 = extract<55:48>(v3939)
  t292 = extract<47:40>(v3939)
  t293 = extract<39:32>(v3939)
  t294 = extract<31:24>(v3939)
  t295 = extract<23:16>(v3939)
  t296 = extract<15:8>(v3939)
  t297 = extract<31:0>(v5059)
  t298 = extract<31:0>(v5131)
  t299 = extract<31:0>(v5205)
  t300 = extract<31:0>(v5346)
  t301 = (v5385 - v5392)
  t302 = extract<31:0>(v5430)
  t303 = (((v5318 == 1) ? 0x1 : 0x0) & 0x1)
  t304 = zext<?>(v5460)
  t305 = (extract<31:0>(v5411) & v5461)
  t306 = extract<63:56>(v5485)
  t307 = extract<55:48>(v5485)
  t308 = extract<47:40>(v5485)
  t309 = extract<39:32>(v5485)
  t310 = extract<31:24>(v5485)
  t311 = extract<23:16>(v5485)
  t312 = extract<15:8>(v5485)
  t313 = extract<63:56>(v5773)
  t314 = extract<55:48>(v5773)
  t315 = extract<47:40>(v5773)
  t316 = extract<39:32>(v5773)
  t317 = extract<31:24>(v5773)
  t318 = extract<23:16>(v5773)
  t319 = extract<15:8>(v5773)
  t320 = extract<63:56>(v5472)
  t321 = extract<55:48>(v5472)
  t322 = extract<47:40>(v5472)
  t323 = extract<39:32>(v5472)
  t324 = extract<31:24>(v5464)
  t325 = extract<23:16>(v5464)
  t326 = extract<15:8>(v5464)
  t327 = extract<63:56>(v6137)
  t328 = extract<55:48>(v6137)
  t329 = extract<47:40>(v6137)
  t330 = extract<39:32>(v6137)
  t331 = extract<31:24>(v6137)
  t332 = extract<23:16>(v6137)
  t333 = extract<15:8>(v6137)
  t334 = extract<63:56>(v6197)
  t335 = extract<55:48>(v6197)
  t336 = extract<47:40>(v6197)
  t337 = extract<39:32>(v6197)
  t338 = extract<31:24>(v6197)
  t339 = extract<23:16>(v6197)
  t340 = extract<15:8>(v6197)
  t341 = extract<63:56>(v6216)
  t342 = extract<55:48>(v6216)
  t343 = extract<47:40>(v6216)
  t344 = extract<39:32>(v6216)
  t345 = extract<31:24>(v6216)
  t346 = extract<23:16>(v6216)
  t347 = extract<15:8>(v6216)
  t348 = extract<63:56>(v6414)
  t349 = extract<55:48>(v6414)
  t350 = extract<47:40>(v6414)
  t351 = extract<39:32>(v6414)
  t352 = extract<31:24>(v6414)
  t353 = extract<23:16>(v6414)
  t354 = extract<15:8>(v6414)
  t355 = extract<63:56>(v6660)
  t356 = extract<55:48>(v6660)
  t357 = extract<47:40>(v6660)
  t358 = extract<39:32>(v6660)
  t359 = extract<31:24>(v6660)
  t360 = extract<23:16>(v6660)
  t361 = extract<15:8>(v6660)
  t362 = extract<63:56>(v6855)
  t363 = extract<55:48>(v6855)
  t364 = extract<47:40>(v6855)
  t365 = extract<39:32>(v6855)
  t366 = extract<31:24>(v6855)
  t367 = extract<23:16>(v6855)
  t368 = extract<15:8>(v6855)
  t369 = extract<63:56>(v7198)
  t370 = extract<55:48>(v7198)
  t371 = extract<47:40>(v7198)
  t372 = extract<39:32>(v7198)
  t373 = extract<31:24>(v7198)
  t374 = extract<23:16>(v7198)
  t375 = extract<15:8>(v7198)
  t376 = extract<63:56>(v7360)
  t377 = extract<55:48>(v7360)
  t378 = extract<47:40>(v7360)
  t379 = extract<39:32>(v7360)
  t380 = extract<31:24>(v7360)
  t381 = extract<23:16>(v7360)
  t382 = extract<15:8>(v7360)
  t383 = extract<63:56>(v7508)
  t384 = extract<55:48>(v7508)
  t385 = extract<47:40>(v7508)
  t386 = extract<39:32>(v7508)
  t387 = extract<31:24>(v7508)
  t388 = extract<23:16>(v7508)
  t389 = extract<15:8>(v7508)
  t390 = extract<63:56>(v7619)
  t391 = extract<55:48>(v7619)
  t392 = extract<47:40>(v7619)
  t393 = extract<39:32>(v7619)
  t394 = extract<31:24>(v7619)
  t395 = extract<23:16>(v7619)
  t396 = extract<15:8>(v7619)
  t397 = extract<63:56>(v7684)
  t398 = extract<55:48>(v7684)
  t399 = extract<47:40>(v7684)
  t400 = extract<39:32>(v7684)
  t401 = extract<31:24>(v7684)
  t402 = extract<23:16>(v7684)
  t403 = extract<15:8>(v7684)
  t404 = extract<63:56>(v7758)
  t405 = extract<55:48>(v7758)
  t406 = extract<47:40>(v7758)
  t407 = extract<39:32>(v7758)
  t408 = extract<31:24>(v7758)
  t409 = extract<23:16>(v7758)
  t410 = extract<15:8>(v7758)
  t411 = extract<63:56>(v7901)
  t412 = extract<55:48>(v7901)
  t413 = extract<47:40>(v7901)
  t414 = extract<39:32>(v7901)
  t415 = extract<31:24>(v7901)
  t416 = extract<23:16>(v7901)
  t417 = extract<15:8>(v7901)
  t418 = extract<63:56>(v7954)
  t419 = extract<55:48>(v7954)
  t420 = extract<47:40>(v7954)
  t421 = extract<39:32>(v7954)
  t422 = extract<31:24>(v7954)
  t423 = extract<23:16>(v7954)
  t424 = extract<15:8>(v7954)
  t425 = extract<7:0>(v8107)
  t426 = (0x2 * extract<7:0>(v8107))
  t427 = (0x3 * extract<7:0>(v8107))
  t428 = (0x4 * extract<7:0>(v8107))
  t429 = (0x5 * extract<7:0>(v8107))
  t430 = (0x6 * extract<7:0>(v8107))
  t431 = (0x7 * extract<7:0>(v8107))
  t432 = (0x8 * extract<7:0>(v8107))
  t433 = (0x9 * extract<7:0>(v8107))
  t434 = (0xa * extract<7:0>(v8107))
  t435 = (0xb * extract<7:0>(v8107))
  t436 = (0xc * extract<7:0>(v8107))
  t437 = (0xd * extract<7:0>(v8107))
  t438 = (0xe * extract<7:0>(v8107))
  t439 = (0xf * extract<7:0>(v8107))
  t440 = (0x10 * extract<7:0>(v8107))
  t441 = (0x11 * extract<7:0>(v8107))
  t442 = (0x12 * extract<7:0>(v8107))
  t443 = (0x13 * extract<7:0>(v8107))
  t444 = (0x14 * extract<7:0>(v8107))
  t445 = (0x15 * extract<7:0>(v8107))
  t446 = (0x16 * extract<7:0>(v8107))
  t447 = (0x17 * extract<7:0>(v8107))
  t448 = (0x18 * extract<7:0>(v8107))
  t449 = (0x19 * extract<7:0>(v8107))
  t450 = (0x1a * extract<7:0>(v8107))
  t451 = (0x1b * extract<7:0>(v8107))
  t452 = (0x1c * extract<7:0>(v8107))
  t453 = (0x1d * extract<7:0>(v8107))
  t454 = (0x1e * extract<7:0>(v8107))
  t455 = (0x1f * extract<7:0>(v8107))
  t456 = (0x20 * extract<7:0>(v8107))
  t457 = (0x21 * extract<7:0>(v8107))
  t458 = (0x22 * extract<7:0>(v8107))
  t459 = (0x23 * extract<7:0>(v8107))
  t460 = (0x24 * extract<7:0>(v8107))
  t461 = (0x25 * extract<7:0>(v8107))
  t462 = (0x26 * extract<7:0>(v8107))
  t463 = (0x27 * extract<7:0>(v8107))
  t464 = (0x28 * extract<7:0>(v8107))
  t465 = (0x29 * extract<7:0>(v8107))
  t466 = (0x2a * extract<7:0>(v8107))
  t467 = (0x2b * extract<7:0>(v8107))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141843007: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14187166f: mov rbp, rsp
    rbp = v2770;

    // 0x141871679: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x141871681: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14187168d: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1418716cb: sub r11, rdi
    r11 = t1;

    // 0x1418716ce: mov rax, rcx
    rax = v2856;

    // 0x1418716d1: imul rax, r11
    rax = v2871;

    // 0x141871721: sub rdx, rdi
    rdx = t2;

    // 0x141871724: add rdx, rcx
    rdx = t3;

    // 0x141871727: sub rdx, rax
    rdx = t4;

    // 0x141871734: add rcx, rdx
    rcx = t5;

    // 0x141871737: lea rdx, [rax + rdi]
    rdx = t6;

    // 0x14187173b: imul rcx, rsi
    rcx = v3002;

    // 0x14187173f: add rdx, rcx
    rdx = t7;

    // 0x141871759: mov r9, rsi
    r9 = v3052;

    // 0x141871760: sub r11, rax
    r11 = t8;

    // 0x141871763: sub r11, rcx
    r11 = t9;

    // 0x141871766: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141871773: mov r13, r8
    r13 = v3083;

    // 0x141871779: mov r15, r8
    r15 = v3083;

    // 0x14187178a: mov r14, rdx
    r14 = v3112;

    // 0x14187179c: add r14, rax
    r14 = v3125;

    // 0x1418717ad: mov r10, r12
    r10 = v3159;

    // 0x1418717b4: add r10, r14
    r10 = v3140;

    // 0x1418717d1: mov rax, r10
    rax = v3172;

    // 0x1418717d7: mov rdi, r10
    rdi = v3172;

    // 0x1418717da: add r10, rsi
    r10 = v3196;

    // 0x1418717dd: add rax, rax
    rax = v3200;

    // 0x1418717e0: mov rbx, r10
    rbx = v3209;

    // 0x1418717e3: sub r10, rax
    r10 = v3209;

    // 0x14187180d: mov r13, r8
    r13 = v3083;

    // 0x141871836: mov r15, rcx
    r15 = v3189;

    // 0x141871886: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2794;

    // 0x14187189b: mov rax, qword ptr [rbp - 0xb8]
    rax = v2807;

    // 0x1418718b2: mov r9, r8
    r9 = v3083;

    // 0x1418718b5: xor r9, rsi
    r9 = v3531;

    // 0x1418718bc: mov rdx, r9
    rdx = v3542;

    // 0x1418718cb: mov r10, r9
    r10 = v3542;

    // 0x1418718ef: mov r14, r8
    r14 = v3083;

    // 0x1418718f2: xor r14, rdi
    r14 = v3602;

    // 0x1418718f9: mov rdx, r14
    rdx = v3613;

    // 0x141871900: mov r13, r14
    r13 = v3613;

    // 0x14187191b: mov rsi, r15
    rsi = v3471;

    // 0x14187191e: sub rsi, r8
    rsi = v3668;

    // 0x141871921: mov r15, qword ptr [rbp - 0x38]
    r15 = v2932;

    // 0x141871925: imul rsi, r15
    rsi = v3670;

    // 0x141871929: add rsi, r8
    rsi = v3680;

    // 0x14187192c: mov r9, r8
    r9 = v3083;

    // 0x141871957: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2673;

    // 0x14187195e: mov rcx, qword ptr [r8 + 0x30]
    rcx = v2050;

    // 0x141871962: add rcx, rdx
    rcx = t10;

    // 0x14187196c: mov rcx, qword ptr [r8 + 0x170]
    rcx = v2049;

    // 0x141871973: add rcx, rdx
    rcx = t11;

    // 0x1418719a0: mov rdx, r9
    rdx = v3692;

    // 0x1418719a3: mov rax, r9
    rax = v3692;

    // 0x1418719a6: xor rdx, rdi
    rdx = v3815;

    // 0x1418719ad: mov r9, rdx
    r9 = v3828;

    // 0x1418719b4: mov r13, rdx
    r13 = v3828;

    // 0x1418719c2: mov rcx, qword ptr [r8]
    rcx = v2710;

    // 0x1418719cc: mov rcx, qword ptr [r8 + 8]
    rcx = v2048;

    // 0x1418719d7: mov rcx, qword ptr [r8 + 0x50]
    rcx = v2054;

    // 0x1418719e2: mov rcx, qword ptr [r8 + 0xc0]
    rcx = v2390;

    // 0x1418719f0: mov rcx, qword ptr [r8 + 0xe8]
    rcx = v2051;

    // 0x1418719fe: mov rcx, qword ptr [r8 + 0x150]
    rcx = v2403;

    // 0x141871a0c: mov rcx, qword ptr [r8 + 0x158]
    rcx = v2059;

    // 0x141871a17: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3016;

    // 0x141871a52: mov r8, rax
    r8 = v3819;

    // 0x141871a55: mov r9, rax
    r9 = v3819;

    // 0x141871a58: xor r8, rdi
    r8 = v4028;

    // 0x141871a5f: mov rdx, r8
    rdx = v4041;

    // 0x141871a66: mov r11, r8
    r11 = v4041;

    // 0x141871a9d: mov rax, rcx
    rax = v4126;

    // 0x141871aae: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2807;

    // 0x141871ac7: mov rdx, r8
    rdx = v4169;

    // 0x141871ad4: add rsi, r12
    rsi = v4173;

    // 0x141871ad7: sub rdx, r12
    rdx = v4175;

    // 0x141871ada: sub rcx, r12
    rcx = v4157;

    // 0x141871add: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4191;

    // 0x141871af5: mov r14, qword ptr [rbp - 8]
    r14 = v3052;

    // 0x141871b15: mov r12, rdi
    r12 = v4148;

    // 0x141871b18: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2794;

    // 0x141871b1f: mov rdx, r8
    rdx = v4169;

    // 0x141871b22: mov r13, r8
    r13 = v4169;

    // 0x141871b35: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2826;

    // 0x141871b3c: or rdx, r15
    rdx = v3678;

    // 0x141871b3f: imul rsi, rdx
    rsi = v4291;

    // 0x141871b49: mov rdx, r9
    rdx = v4032;

    // 0x141871b5b: mov r11, r9
    r11 = v4032;

    // 0x141871b81: mov rdx, rdi
    rdx = v4267;

    // 0x141871bc6: mov rdi, r11
    rdi = v4351;

    // 0x141871bc9: xor rdi, rsi
    rdi = v4451;

    // 0x141871bd0: mov rdx, rdi
    rdx = v4462;

    // 0x141871bd7: mov r8, rdi
    r8 = v4462;

    // 0x141871bee: mov rbx, r8
    rbx = v4506;

    // 0x141871bff: mov rdi, r11
    rdi = v4351;

    // 0x141871c02: xor rdi, rsi
    rdi = v4526;

    // 0x141871c09: mov rdx, rdi
    rdx = v4537;

    // 0x141871c17: mov r8, rdi
    r8 = v4537;

    // 0x141871c31: mov r13, r11
    r13 = v4351;

    // 0x141871c34: xor r11, rdi
    r11 = v4594;

    // 0x141871c3b: mov rdx, r11
    rdx = v4605;

    // 0x141871c42: mov r10, r11
    r10 = v4605;

    // 0x141871c67: mov rdi, r13
    rdi = v4596;

    // 0x141871c6a: xor rdi, rsi
    rdi = v4660;

    // 0x141871c71: mov rdx, rdi
    rdx = v4671;

    // 0x141871c78: mov r11, rdi
    r11 = v4671;

    // 0x141871cc6: mov r9, qword ptr [rbp - 0x10]
    r9 = v2856;

    // 0x141871cdb: sub r10, r11
    r10 = v4791;

    // 0x141871cde: imul r10, rsi
    r10 = v4793;

    // 0x141871cf2: mov rdi, r13
    rdi = v4596;

    // 0x141871cfc: xor rdi, rsi
    rdi = v4814;

    // 0x141871d03: mov rdx, rdi
    rdx = v4836;

    // 0x141871d0a: mov r14, rdi
    r14 = v4836;

    // 0x141871d1e: mov rdi, r9
    rdi = v4771;

    // 0x141871d48: mov rbx, r13
    rbx = v4596;

    // 0x141871d4b: xor rbx, rdi
    rbx = v4917;

    // 0x141871d52: mov rdx, rbx
    rdx = v4928;

    // 0x141871d59: mov r14, rbx
    r14 = v4928;

    // 0x141871d7e: add r10, r11
    r10 = v4801;

    // 0x141871d81: mov rax, r14
    rax = v4990;

    // 0x141871da2: mov r14, qword ptr [rbp - 0x30]
    r14 = v3939;

    // 0x141871da6: mov r11, r14
    r11 = v5042;

    // 0x141871da9: xor r11, rsi
    r11 = t12;

    // 0x141871dac: imul r11, rsi
    r11 = t13;

    // 0x141871db0: mov rdx, r11
    rdx = v5053;

    // 0x141871db3: shr rdx, 0x3c
    rdx = t14;

    // 0x141871dbe: mov r8, r11
    r8 = v5053;

    // 0x141871dc3: shr r8, cl
    r8 = t15;

    // 0x141871dc6: mov ecx, edx
    rcx = t16;

    // 0x141871dc8: shr r8, cl
    r8 = t17;

    // 0x141871dcb: add r13, r10
    r13 = v5008;

    // 0x141871dce: mov r15, r13
    r15 = v5104;

    // 0x141871ddb: mov rbx, r14
    rbx = v5042;

    // 0x141871dde: xor rbx, r10
    rbx = t18;

    // 0x141871de1: imul rbx, r10
    rbx = t19;

    // 0x141871de5: mov rdx, rbx
    rdx = v5125;

    // 0x141871de8: shr rdx, 0x3c
    rdx = t20;

    // 0x141871dec: mov rdi, rbx
    rdi = v5125;

    // 0x141871df1: shr rdi, cl
    rdi = t21;

    // 0x141871df4: mov ecx, edx
    rcx = t22;

    // 0x141871df6: shr rdi, cl
    rdi = t23;

    // 0x141871df9: xor r8, r11
    r8 = t24;

    // 0x141871dfc: imul r8, rsi
    r8 = t25;

    // 0x141871e00: xor rdi, rbx
    rdi = t26;

    // 0x141871e03: imul rdi, r10
    rdi = t27;

    // 0x141871e07: xor r8, rdi
    r8 = t28;

    // 0x141871e14: mov r10, r14
    r10 = v5042;

    // 0x141871e17: xor r10, rsi
    r10 = t29;

    // 0x141871e1a: imul r10, rsi
    r10 = t30;

    // 0x141871e1e: mov rdx, r10
    rdx = v5199;

    // 0x141871e21: shr rdx, 0x3c
    rdx = t31;

    // 0x141871e25: mov r11, r10
    r11 = v5199;

    // 0x141871e2a: shr r11, cl
    r11 = t32;

    // 0x141871e2d: mov ecx, edx
    rcx = t33;

    // 0x141871e2f: shr r11, cl
    r11 = t34;

    // 0x141871e3c: xor rcx, r8
    rcx = t35;

    // 0x141871e3f: xor r11, r10
    r11 = t36;

    // 0x141871e42: imul r11, rsi
    r11 = t37;

    // 0x141871e46: xor r11, rdi
    r11 = t38;

    // 0x141871e53: xor rdx, r11
    rdx = t39;

    // 0x141871e59: mov r13, r12
    r13 = v4265;

    // 0x141871e5c: mov r8, qword ptr [rbp - 0x38]
    r8 = v2932;

    // 0x141871e6d: mov r11, r15
    r11 = v5112;

    // 0x141871e7a: imul r9, rsi
    r9 = v5286;

    // 0x141871e7e: mov r15, r9
    r15 = v5307;

    // 0x141871e81: or rdx, rcx
    rdx = t40;

    // 0x141871e84: sete bl
    rbx = t41;

    // 0x141871e87: and bl, r8b
    rbx = t42;

    // 0x141871e94: mov r8, r14
    r8 = v5042;

    // 0x141871e97: xor r8, rsi
    r8 = t43;

    // 0x141871e9a: imul r8, rsi
    r8 = t44;

    // 0x141871e9e: mov rdx, r8
    rdx = v5340;

    // 0x141871ea1: shr rdx, 0x3c
    rdx = t45;

    // 0x141871ea5: mov r10, r8
    r10 = v5340;

    // 0x141871eaa: shr r10, cl
    r10 = t46;

    // 0x141871ead: mov ecx, edx
    rcx = t47;

    // 0x141871eaf: shr r10, cl
    r10 = t48;

    // 0x141871eb2: xor r10, r8
    r10 = t49;

    // 0x141871eb5: imul r10, rsi
    r10 = t50;

    // 0x141871eb9: xor r10, rdi
    r10 = t51;

    // 0x141871ecb: sete dl
    rdx = t52;

    // 0x141871ece: mov r9, rdx
    r9 = v5409;

    // 0x141871edb: mov rcx, r14
    rcx = v5042;

    // 0x141871ede: xor rcx, rsi
    rcx = t53;

    // 0x141871ee1: imul rcx, rsi
    rcx = t54;

    // 0x141871ee5: mov rdx, rcx
    rdx = v5424;

    // 0x141871ee8: shr rdx, 0x3c
    rdx = t55;

    // 0x141871eec: mov r8, rcx
    r8 = v5424;

    // 0x141871eef: mov r10, rcx
    r10 = v5424;

    // 0x141871ef4: shr r8, cl
    r8 = t56;

    // 0x141871ef7: mov ecx, edx
    rcx = t57;

    // 0x141871ef9: shr r8, cl
    r8 = t58;

    // 0x141871efc: movzx eax, bl
    rax = t59;

    // 0x141871eff: and r9d, eax
    r9 = t60;

    // 0x141871f02: mov r14, r9
    r14 = v5465;

    // 0x141871f05: xor r8, r10
    r8 = t61;

    // 0x141871f08: imul r8, rsi
    r8 = t62;

    // 0x141871f0c: xor r8, rdi
    r8 = t63;

    // 0x141871f13: mov rax, r8
    rax = v5485;

    // 0x141871f16: sub rax, r11
    rax = t64;

    // 0x141871f19: mov r12, r11
    r12 = v5284;

    // 0x141871f23: sub rax, r15
    rax = t65;

    // 0x141871f26: mov r11, r15
    r11 = v5311;

    // 0x141871f37: add r9, rax
    r9 = t66;

    // 0x141871f44: mov r15, qword ptr [rbp - 0x118]
    r15 = v4243;

    // 0x141871f4b: mov r8, r15
    r8 = v5559;

    // 0x141871f4e: xor r8, rdi
    r8 = v5557;

    // 0x141871f55: mov rdx, r8
    rdx = v5570;

    // 0x141871f63: mov rsi, r8
    rsi = v5570;

    // 0x141871f7d: mov r10, r15
    r10 = v5559;

    // 0x141871f80: xor r10, r8
    r10 = v5627;

    // 0x141871f87: mov rdx, r10
    rdx = v5638;

    // 0x141871f8e: mov rbx, r10
    rbx = v5638;

    // 0x141871fb3: mov r8, r15
    r8 = v5559;

    // 0x141871fb6: xor r8, rdi
    r8 = v5693;

    // 0x141871fbd: mov rdx, r8
    rdx = v5704;

    // 0x141871fc4: mov r10, r8
    r10 = v5704;

    // 0x141871ff5: imul r9, r14
    r9 = t67;

    // 0x141872007: mov r10, qword ptr [rbp - 8]
    r10 = v3052;

    // 0x14187200e: add r9, r11
    r9 = t68;

    // 0x141872011: add r9, r12
    r9 = t69;

    // 0x14187201e: sub rdi, r9
    rdi = t70;

    // 0x141872045: mov rdi, r15
    rdi = v5559;

    // 0x141872048: xor rdi, rsi
    rdi = v5873;

    // 0x14187204f: mov rdx, rdi
    rdx = v5884;

    // 0x141872056: mov r8, rdi
    r8 = v5884;

    // 0x14187206a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4432;

    // 0x14187206e: mov r12, qword ptr [rbp - 0x58]
    r12 = v4740;

    // 0x14187209d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3802;

    // 0x1418720a5: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3999;

    // 0x1418720ad: or rcx, rdx
    rcx = v5995;

    // 0x1418720b0: mov rsi, rcx
    rsi = v6011;

    // 0x1418720d4: mov r12, r13
    r12 = v5271;

    // 0x1418720e3: mov r13, rcx
    r13 = v6039;

    // 0x1418720e8: mov rdi, rsi
    rdi = v6018;

    // 0x1418720eb: or rdi, qword ptr [rbp - 0x48]
    rdi = v6075;

    // 0x1418720f3: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2792;

    // 0x1418720fa: mov rdx, rsi
    rdx = v6095;

    // 0x1418720fd: sub rdx, r15
    rdx = v6097;

    // 0x141872100: mov r8, qword ptr [rbp - 0x10]
    r8 = v5294;

    // 0x141872104: or r8, r14
    r8 = t71;

    // 0x141872107: or r8, rdi
    r8 = t72;

    // 0x14187210a: imul r8, rdx
    r8 = t73;

    // 0x14187210e: mov rdi, r8
    rdi = v6123;

    // 0x14187211b: imul r10, rsi
    r10 = t74;

    // 0x14187211f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3716;

    // 0x141872126: add rsi, rdx
    rsi = t75;

    // 0x141872148: sub r10, r15
    r10 = v6131;

    // 0x14187214b: sub r10, r8
    r10 = t76;

    // 0x141872155: add rdi, r15
    rdi = v6127;

    // 0x14187215c: mov rsi, r15
    rsi = v5559;

    // 0x14187215f: add rdx, r15
    rdx = v6135;

    // 0x141872173: xor rsi, r14
    rsi = v6256;

    // 0x14187217a: mov rdx, rsi
    rdx = v6265;

    // 0x141872181: mov r10, rsi
    r10 = v6265;

    // 0x141872192: mov rdx, qword ptr [rbp - 8]
    rdx = v5980;

    // 0x1418721a6: mov rax, r10
    rax = v6331;

    // 0x1418721b4: sub rax, qword ptr [rbp - 0x68]
    rax = t77;

    // 0x1418721b8: mov rsi, qword ptr [rbp - 0x120]
    rsi = v5849;

    // 0x1418721bf: sub rax, rsi
    rax = v6356;

    // 0x1418721cc: add rcx, rax
    rcx = t78;

    // 0x1418721cf: add r9, qword ptr [rbp - 0xe0]
    r9 = t79;

    // 0x1418721d6: add r9, rsi
    r9 = v6384;

    // 0x1418721e3: add r8, r9
    r8 = t80;

    // 0x1418721ea: add r8, rcx
    r8 = v6402;

    // 0x1418721ff: mov r14, qword ptr [rbp - 0x98]
    r14 = v3874;

    // 0x141872206: imul rdx, r14
    rdx = t81;

    // 0x14187220a: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6077;

    // 0x14187220e: mov rax, rdi
    rax = v6443;

    // 0x141872211: imul rax, r14
    rax = v6437;

    // 0x14187221f: mov r9, rax
    r9 = v6447;

    // 0x141872222: imul r9, rsi
    r9 = t82;

    // 0x141872226: add r9, rdx
    r9 = t83;

    // 0x141872229: imul rax, rcx
    rax = t84;

    // 0x14187224f: imul rbx, r14
    rbx = t85;

    // 0x141872253: imul r14, rsi
    r14 = t86;

    // 0x141872257: add rbx, rax
    rbx = t87;

    // 0x14187225a: add rdx, rbx
    rdx = t88;

    // 0x14187225d: mov r15, qword ptr [rbp - 0x10]
    r15 = v5294;

    // 0x141872261: imul rdx, r15
    rdx = v6516;

    // 0x14187226e: sub rax, rdx
    rax = t89;

    // 0x141872271: add rax, r14
    rax = t90;

    // 0x141872282: lea rsi, [rbx + r13]
    rsi = t91;

    // 0x141872286: add rcx, rbx
    rcx = t92;

    // 0x141872289: sub rsi, rdx
    rsi = t93;

    // 0x14187228c: sub rcx, rdx
    rcx = t94;

    // 0x14187228f: add rdx, r9
    rdx = t95;

    // 0x141872292: mov r12, qword ptr [rbp - 0x100]
    r12 = v5472;

    // 0x141872299: imul rax, r12
    rax = t96;

    // 0x14187229d: sub rsi, rax
    rsi = t97;

    // 0x1418722a0: sub rcx, rax
    rcx = t98;

    // 0x1418722a3: add rdx, rax
    rdx = t99;

    // 0x1418722a6: mov r9, qword ptr [rbp - 0x38]
    r9 = v5836;

    // 0x1418722ae: sub rcx, rsi
    rcx = v6616;

    // 0x1418722b1: add rdx, rsi
    rdx = v6624;

    // 0x1418722b4: mov rbx, qword ptr [rbp - 8]
    rbx = v6302;

    // 0x1418722bc: add rdx, rcx
    rdx = v6646;

    // 0x1418722bf: mov rax, qword ptr [rbp - 0xc8]
    rax = v2673;

    // 0x1418722cd: mov r8, rax
    r8 = v6668;

    // 0x1418722d0: mov rax, rdi
    rax = v6443;

    // 0x1418722d3: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3739;

    // 0x1418722da: imul rax, rcx
    rax = v6696;

    // 0x1418722de: mov rsi, qword ptr [rbp - 0x108]
    rsi = v6137;

    // 0x1418722e5: sub rsi, rax
    rsi = t100;

    // 0x1418722e8: imul rsi, r15
    rsi = v6704;

    // 0x1418722ec: sub rcx, rax
    rcx = t101;

    // 0x1418722ef: sub rcx, rsi
    rcx = t102;

    // 0x1418722f2: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6162;

    // 0x1418722f6: sub rdx, rax
    rdx = t103;

    // 0x1418722f9: sub rdx, rsi
    rdx = t104;

    // 0x1418722fc: sub r11, rax
    r11 = t105;

    // 0x1418722ff: sub r11, rsi
    r11 = t106;

    // 0x14187231a: add rax, rdi
    rax = t107;

    // 0x14187231d: add rax, rsi
    rax = t108;

    // 0x141872320: imul rcx, r12
    rcx = t109;

    // 0x141872324: sub rdx, rcx
    rdx = t110;

    // 0x141872327: sub r11, rcx
    r11 = t111;

    // 0x14187232a: add rax, rcx
    rax = t112;

    // 0x141872331: sub r11, rdx
    r11 = v6815;

    // 0x141872334: add rax, rdx
    rax = v6823;

    // 0x14187233b: add rax, r11
    rax = v6843;

    // 0x141872342: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4596;

    // 0x141872349: mov rax, r13
    rax = v6874;

    // 0x141872352: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4336;

    // 0x141872359: or rdx, rax
    rdx = v6885;

    // 0x141872366: imul rcx, rdx
    rcx = v6894;

    // 0x141872378: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4126;

    // 0x1418723b5: mov rsi, rbx
    rsi = v6945;

    // 0x1418723b8: sub rsi, r13
    rsi = v6949;

    // 0x1418723bb: add rsi, rcx
    rsi = v6896;

    // 0x1418723be: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4773;

    // 0x1418723c2: imul rsi, rdx
    rsi = v6959;

    // 0x1418723cd: mov rdi, rbx
    rdi = v6984;

    // 0x1418723d0: sub rdi, r13
    rdi = v6992;

    // 0x1418723e8: add rsi, rbx
    rsi = v6984;

    // 0x1418723f9: add rcx, rbx
    rcx = v6984;

    // 0x1418723fc: mov r11, rbx
    r11 = v6984;

    // 0x1418723ff: mov r14, qword ptr [rbp - 0x48]
    r14 = v4961;

    // 0x141872407: sub rdi, r11
    rdi = v7002;

    // 0x14187240a: mov r13, qword ptr [rbp - 0x10]
    r13 = v5294;

    // 0x14187240e: imul rdi, r13
    rdi = v7046;

    // 0x141872412: sub rsi, r11
    rsi = v7016;

    // 0x141872415: sub rcx, r11
    rcx = v7030;

    // 0x141872418: add r11, rdi
    r11 = v7056;

    // 0x14187242f: sub rdi, r15
    rdi = v7111;

    // 0x141872432: mov r11, rdx
    r11 = v6967;

    // 0x141872435: imul rdi, rdx
    rdi = v7113;

    // 0x141872439: add rdi, r15
    rdi = v7123;

    // 0x14187243c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4990;

    // 0x14187245e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5485;

    // 0x141872462: sub rdx, rdi
    rdx = t113;

    // 0x141872465: sub rdx, r15
    rdx = v7172;

    // 0x141872472: add r9, rdx
    r9 = t114;

    // 0x141872475: imul r9, r12
    r9 = t115;

    // 0x141872483: sub r10, r15
    r10 = v7213;

    // 0x141872486: sub r10, r9
    r10 = t116;

    // 0x141872493: add rdx, r10
    rdx = t117;

    // 0x141872496: mov r10, rdx
    r10 = v7239;

    // 0x1418724a3: add rdx, rax
    rdx = v7249;

    // 0x1418724a6: imul rdx, r11
    rdx = v7251;

    // 0x1418724c9: sub rax, rdx
    rax = v7274;

    // 0x1418724d9: imul rdx, r13
    rdx = v7317;

    // 0x1418724f1: mov r14, r12
    r14 = v6602;

    // 0x1418724f4: imul r9, r12
    r9 = t118;

    // 0x1418724fc: sub rax, r9
    rax = t119;

    // 0x141872509: add r15, rax
    r15 = t120;

    // 0x14187250c: mov r9, qword ptr [rbp - 0x38]
    r9 = v5836;

    // 0x141872514: sub rax, r15
    rax = v7375;

    // 0x141872521: add r11, rax
    r11 = t121;

    // 0x141872528: imul rbx, r12
    rbx = t122;

    // 0x14187252c: sub rsi, rbx
    rsi = t123;

    // 0x141872533: mov rax, r9
    rax = v7393;

    // 0x141872536: sub rcx, rbx
    rcx = t124;

    // 0x141872539: sub rcx, rsi
    rcx = v7443;

    // 0x14187253c: mov r9, qword ptr [rbp - 8]
    r9 = v6302;

    // 0x141872554: or r9, rax
    r9 = v7441;

    // 0x141872557: mov rax, qword ptr [rbp - 0xa0]
    rax = v6197;

    // 0x141872562: add rax, qword ptr [rbp - 0x78]
    rax = v6216;

    // 0x141872566: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2673;

    // 0x14187257e: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2807;

    // 0x141872588: mov r10, qword ptr [rbp - 0x128]
    r10 = v3913;

    // 0x14187258f: sub r10, rax
    r10 = t125;

    // 0x14187259c: add rdx, r10
    rdx = t126;

    // 0x1418725ba: mov r12, qword ptr [rbp - 0x148]
    r12 = v2902;

    // 0x1418725c1: or r12, r13
    r12 = v7575;

    // 0x1418725c4: or r12, r14
    r12 = v7358;

    // 0x1418725c7: or r12, r9
    r12 = v7591;

    // 0x1418725ca: imul r12, rdx
    r12 = t127;

    // 0x1418725db: add rdx, r12
    rdx = v7605;

    // 0x1418725f7: add rax, qword ptr [rbp - 0xd0]
    rax = v4596;

    // 0x1418725fe: add rax, qword ptr [rbp - 0x28]
    rax = v6969;

    // 0x141872606: add rax, rbx
    rax = t128;

    // 0x141872609: add rax, rsi
    rax = v7668;

    // 0x14187260c: add rax, rcx
    rax = v7676;

    // 0x141872616: mov rax, qword ptr [rbp - 0xf0]
    rax = v2826;

    // 0x14187261d: or rax, r13
    rax = v7575;

    // 0x141872620: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5294;

    // 0x141872624: or rax, rbx
    rax = v7712;

    // 0x141872627: or rax, qword ptr [rbp - 0x48]
    rax = v7714;

    // 0x14187262b: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3887;

    // 0x141872632: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3926;

    // 0x141872639: sub rdx, rcx
    rdx = t129;

    // 0x14187263c: or rax, r14
    rax = t130;

    // 0x14187263f: or rax, r9
    rax = v7740;

    // 0x141872642: imul rax, rdx
    rax = t131;

    // 0x141872646: add rax, rcx
    rax = t132;

    // 0x141872650: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3760;

    // 0x141872657: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6077;

    // 0x14187265b: imul rsi, rdx
    rsi = v7777;

    // 0x14187265f: mov rax, qword ptr [rbp - 0xe8]
    rax = v3696;

    // 0x141872666: add rax, rsi
    rax = t133;

    // 0x141872669: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2794;

    // 0x14187266d: sub rcx, rax
    rcx = t134;

    // 0x14187267d: add rax, rcx
    rax = t135;

    // 0x141872680: imul rax, rbx
    rax = v7815;

    // 0x141872684: sub rdx, rax
    rdx = t136;

    // 0x141872687: sub rdx, rsi
    rdx = t137;

    // 0x14187268a: imul rdx, r14
    rdx = t138;

    // 0x14187268e: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6237;

    // 0x141872695: sub rcx, rax
    rcx = t139;

    // 0x141872698: sub rcx, rsi
    rcx = t140;

    // 0x14187269b: sub rcx, rdx
    rcx = t141;

    // 0x1418726a2: add rsi, qword ptr [rbp - 0xa8]
    rsi = t142;

    // 0x1418726a9: add rsi, rax
    rsi = t143;

    // 0x1418726ac: add rsi, rdx
    rsi = t144;

    // 0x1418726af: add rsi, rcx
    rsi = v7893;

    // 0x1418726c0: add rdi, qword ptr [rbp - 0xb0]
    rdi = v7920;

    // 0x1418726c7: add rdi, qword ptr [rbp - 0x90]
    rdi = t145;

    // 0x1418726d8: add rax, rdi
    rax = t146;

    // 0x1418726db: add rax, qword ptr [rbp - 0x60]
    rax = v7946;

    // 0x1418726e6: add r8, qword ptr [rbp - 0xd8]
    r8 = v3900;

    // 0x1418726f1: add r8, qword ptr [rbp - 0x88]
    r8 = v7981;

    // 0x1418726fc: add r8, qword ptr [rbp - 0x30]
    r8 = t147;

    // 0x141872700: add r8, r15
    r8 = v8005;

    // 0x141872703: add r8, qword ptr [rbp - 0x68]
    r8 = v8013;

    // 0x141872707: add r8, qword ptr [rbp - 0x70]
    r8 = t148;

    // 0x141872715: add rax, r8
    rax = t149;

    // 0x141872718: mov r12, r11
    r12 = v7516;

    // 0x141872722: pop rbp
    rbp = v2057;

    // 0x140434887: mov rsp, r12
    rsp = v8047;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6660;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6855;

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
    rsi = v7508;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7619;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7684;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7758;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7901;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140434897: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t150;
    *(uint8_t*)0x7fff001fee4e = t151;
    *(uint8_t*)0x7fff001fee4d = t152;
    *(uint8_t*)0x7fff001fee4c = t153;
    *(uint8_t*)0x7fff001fee4b = t154;
    *(uint8_t*)0x7fff001fee4a = t155;
    *(uint8_t*)0x7fff001fee49 = t156;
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
    *(uint8_t*)0x7fff001fee77 = t157;
    *(uint8_t*)0x7fff001fee76 = t158;
    *(uint8_t*)0x7fff001fee75 = t159;
    *(uint8_t*)0x7fff001fee74 = t160;
    *(uint8_t*)0x7fff001fee73 = t161;
    *(uint8_t*)0x7fff001fee72 = t162;
    *(uint8_t*)0x7fff001fee71 = t163;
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
    *(uint8_t*)0x7fff001fee97 = t164;
    *(uint8_t*)0x7fff001fee96 = t165;
    *(uint8_t*)0x7fff001fee95 = t166;
    *(uint8_t*)0x7fff001fee94 = t167;
    *(uint8_t*)0x7fff001fee93 = t168;
    *(uint8_t*)0x7fff001fee92 = t169;
    *(uint8_t*)0x7fff001fee91 = t170;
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
    *(uint8_t*)0x7fff001feecf = t171;
    *(uint8_t*)0x7fff001feece = t172;
    *(uint8_t*)0x7fff001feecd = t173;
    *(uint8_t*)0x7fff001feecc = t174;
    *(uint8_t*)0x7fff001feecb = t175;
    *(uint8_t*)0x7fff001feeca = t176;
    *(uint8_t*)0x7fff001feec9 = t177;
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
    *(uint8_t*)0x7fff001fee27 = t178;
    *(uint8_t*)0x7fff001fee26 = t179;
    *(uint8_t*)0x7fff001fee25 = t180;
    *(uint8_t*)0x7fff001fee24 = t181;
    *(uint8_t*)0x7fff001fee23 = t182;
    *(uint8_t*)0x7fff001fee22 = t183;
    *(uint8_t*)0x7fff001fee21 = t184;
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
    *(uint8_t*)0x7fff001fef2f = t185;
    *(uint8_t*)0x7fff001fef2e = t186;
    *(uint8_t*)0x7fff001fef2d = t187;
    *(uint8_t*)0x7fff001fef2c = t188;
    *(uint8_t*)0x7fff001fef2b = t189;
    *(uint8_t*)0x7fff001fef2a = t190;
    *(uint8_t*)0x7fff001fef29 = t191;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t192;
    *(uint8_t*)0x7fff001fef3e = t193;
    *(uint8_t*)0x7fff001fef3d = t194;
    *(uint8_t*)0x7fff001fef3c = t195;
    *(uint8_t*)0x7fff001fef3b = t196;
    *(uint8_t*)0x7fff001fef3a = t197;
    *(uint8_t*)0x7fff001fef39 = t198;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t199;
    *(uint8_t*)0x7fff001fef46 = t200;
    *(uint8_t*)0x7fff001fef45 = t201;
    *(uint8_t*)0x7fff001fef44 = t202;
    *(uint8_t*)0x7fff001fef43 = t203;
    *(uint8_t*)0x7fff001fef42 = t204;
    *(uint8_t*)0x7fff001fef41 = t205;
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
    *(uint8_t*)0x7fff001fef67 = t206;
    *(uint8_t*)0x7fff001fef66 = t207;
    *(uint8_t*)0x7fff001fef65 = t208;
    *(uint8_t*)0x7fff001fef64 = t209;
    *(uint8_t*)0x7fff001fef63 = t210;
    *(uint8_t*)0x7fff001fef62 = t211;
    *(uint8_t*)0x7fff001fef61 = t212;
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
    *(uint8_t*)0x7fff001fef97 = t213;
    *(uint8_t*)0x7fff001fef96 = t214;
    *(uint8_t*)0x7fff001fef95 = t215;
    *(uint8_t*)0x7fff001fef94 = t216;
    *(uint8_t*)0x7fff001fef93 = t217;
    *(uint8_t*)0x7fff001fef92 = t218;
    *(uint8_t*)0x7fff001fef91 = t219;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t220;
    *(uint8_t*)0x7fff001fef9e = t221;
    *(uint8_t*)0x7fff001fef9d = t222;
    *(uint8_t*)0x7fff001fef9c = t223;
    *(uint8_t*)0x7fff001fef9b = t224;
    *(uint8_t*)0x7fff001fef9a = t225;
    *(uint8_t*)0x7fff001fef99 = t226;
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
    *(uint8_t*)0x7fff001fefb7 = t227;
    *(uint8_t*)0x7fff001fefb6 = t228;
    *(uint8_t*)0x7fff001fefb5 = t229;
    *(uint8_t*)0x7fff001fefb4 = t230;
    *(uint8_t*)0x7fff001fefb3 = t231;
    *(uint8_t*)0x7fff001fefb2 = t232;
    *(uint8_t*)0x7fff001fefb1 = t233;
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

    // 0x1404170e8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141843018: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141843029: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14187166e: push rbp
    *(uint8_t*)0x7fff001fee37 = t206;
    *(uint8_t*)0x7fff001fee36 = t207;
    *(uint8_t*)0x7fff001fee35 = t208;
    *(uint8_t*)0x7fff001fee34 = t209;
    *(uint8_t*)0x7fff001fee33 = t210;
    *(uint8_t*)0x7fff001fee32 = t211;
    *(uint8_t*)0x7fff001fee31 = t212;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141871689: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x1418716a1: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4aba730b72a6d52f;

    // 0x1418716a7: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2826;

    // 0x1418716ba: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4aba730b72a6d530;

    // 0x1418716c0: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2856;

    // 0x1418716e1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x47489381fa36a8b;

    // 0x1418716e8: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2902;

    // 0x1418716fb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x47489381fa36a8c;

    // 0x141871702: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2932;

    // 0x141871713: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x76;
    *(uint8_t*)0x7fff001fed7e = 0x94;
    *(uint8_t*)0x7fff001fed7d = 0xcf;
    *(uint8_t*)0x7fff001fed7c = 0xb0;
    *(uint8_t*)0x7fff001fed7b = 0xa6;
    *(uint8_t*)0x7fff001fed7a = 0xd7;
    *(uint8_t*)0x7fff001fed79 = 0xf7;
    *(uint64_t*)0x7fff001fed78 = v2807;

    // 0x14187171a: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t234;
    *(uint8_t*)0x7fff001fed96 = t235;
    *(uint8_t*)0x7fff001fed95 = t236;
    *(uint8_t*)0x7fff001fed94 = t237;
    *(uint8_t*)0x7fff001fed93 = t238;
    *(uint8_t*)0x7fff001fed92 = t239;
    *(uint8_t*)0x7fff001fed91 = t240;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x141871742: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t241;
    *(uint8_t*)0x7fff001fedee = t242;
    *(uint8_t*)0x7fff001feded = t243;
    *(uint8_t*)0x7fff001fedec = t244;
    *(uint8_t*)0x7fff001fedeb = t245;
    *(uint8_t*)0x7fff001fedea = t246;
    *(uint8_t*)0x7fff001fede9 = t247;
    *(uint64_t*)0x7fff001fede8 = v3016;

    // 0x141871752: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x98200616fae6fa08;

    // 0x14187175c: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3052;

    // 0x141871798: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3125;

    // 0x14187179f: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1418717ff: cmp r10, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14187183f: cmp qword ptr [rbp - 0x20], r14
    *(bytes<0>*)<sym> = v3125;

    // 0x141871846: cmp rcx, r14
    *(bytes<0>*)<sym> = v3189;

    // 0x141871861: cmp rbx, rdi
    *(bytes<0>*)<sym> = v3244;

    // 0x141871878: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v3471;

    // 0x14187188d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3493;

    // 0x14187193c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x8d;
    *(uint8_t*)0x7fff001fed4e = 0xda;
    *(uint8_t*)0x7fff001fed4d = 0x31;
    *(uint8_t*)0x7fff001fed4c = 0x5b;
    *(uint8_t*)0x7fff001fed4b = 0x5b;
    *(uint8_t*)0x7fff001fed4a = 0x6d;
    *(uint8_t*)0x7fff001fed49 = 0x35;
    *(uint64_t*)0x7fff001fed48 = v3696;

    // 0x141871950: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3716;

    // 0x141871965: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t248;
    *(uint8_t*)0x7fff001fed8e = t249;
    *(uint8_t*)0x7fff001fed8d = t250;
    *(uint8_t*)0x7fff001fed8c = t251;
    *(uint8_t*)0x7fff001fed8b = t252;
    *(uint8_t*)0x7fff001fed8a = t253;
    *(uint8_t*)0x7fff001fed89 = t254;
    *(uint64_t*)0x7fff001fed88 = v3739;

    // 0x141871976: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t255;
    *(uint8_t*)0x7fff001fecf6 = t256;
    *(uint8_t*)0x7fff001fecf5 = t257;
    *(uint8_t*)0x7fff001fecf4 = t258;
    *(uint8_t*)0x7fff001fecf3 = t259;
    *(uint8_t*)0x7fff001fecf2 = t260;
    *(uint8_t*)0x7fff001fecf1 = t261;
    *(uint64_t*)0x7fff001fecf0 = v3760;

    // 0x141871992: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3802;

    // 0x1418719c5: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xf5;
    *(uint8_t*)0x7fff001fed56 = 0x87;
    *(uint8_t*)0x7fff001fed55 = 0x90;
    *(uint8_t*)0x7fff001fed54 = 0xd5;
    *(uint8_t*)0x7fff001fed53 = 0x96;
    *(uint8_t*)0x7fff001fed52 = 0xb3;
    *(uint8_t*)0x7fff001fed51 = 0xb2;
    *(uint64_t*)0x7fff001fed50 = v3861;

    // 0x1418719d0: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t262;
    *(uint8_t*)0x7fff001fed9e = t263;
    *(uint8_t*)0x7fff001fed9d = t264;
    *(uint8_t*)0x7fff001fed9c = t265;
    *(uint8_t*)0x7fff001fed9b = t266;
    *(uint8_t*)0x7fff001fed9a = t267;
    *(uint8_t*)0x7fff001fed99 = t268;
    *(uint64_t*)0x7fff001fed98 = v3874;

    // 0x1418719db: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t269;
    *(uint8_t*)0x7fff001fecfe = t270;
    *(uint8_t*)0x7fff001fecfd = t271;
    *(uint8_t*)0x7fff001fecfc = t272;
    *(uint8_t*)0x7fff001fecfb = t273;
    *(uint8_t*)0x7fff001fecfa = t274;
    *(uint8_t*)0x7fff001fecf9 = t275;
    *(uint64_t*)0x7fff001fecf8 = v3887;

    // 0x1418719e9: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3900;

    // 0x1418719f7: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t276;
    *(uint8_t*)0x7fff001fed0e = t277;
    *(uint8_t*)0x7fff001fed0d = t278;
    *(uint8_t*)0x7fff001fed0c = t279;
    *(uint8_t*)0x7fff001fed0b = t280;
    *(uint8_t*)0x7fff001fed0a = t281;
    *(uint8_t*)0x7fff001fed09 = t282;
    *(uint64_t*)0x7fff001fed08 = v3913;

    // 0x141871a05: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t283;
    *(uint8_t*)0x7fff001fed06 = t284;
    *(uint8_t*)0x7fff001fed05 = t285;
    *(uint8_t*)0x7fff001fed04 = t286;
    *(uint8_t*)0x7fff001fed03 = t287;
    *(uint8_t*)0x7fff001fed02 = t288;
    *(uint8_t*)0x7fff001fed01 = t289;
    *(uint64_t*)0x7fff001fed00 = v3926;

    // 0x141871a13: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t290;
    *(uint8_t*)0x7fff001fee06 = t291;
    *(uint8_t*)0x7fff001fee05 = t292;
    *(uint8_t*)0x7fff001fee04 = t293;
    *(uint8_t*)0x7fff001fee03 = t294;
    *(uint8_t*)0x7fff001fee02 = t295;
    *(uint8_t*)0x7fff001fee01 = t296;
    *(uint64_t*)0x7fff001fee00 = v3939;

    // 0x141871a1b: mov qword ptr [r11 + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x1c;
    *(uint8_t*)0x7fff001ff00e = 0x18;
    *(uint8_t*)0x7fff001ff00d = 0xdc;
    *(uint8_t*)0x7fff001ff00c = 0x85;
    *(uint8_t*)0x7fff001ff00b = 0x17;
    *(uint8_t*)0x7fff001ff00a = 0xcf;
    *(uint8_t*)0x7fff001ff009 = 0x9c;
    *(uint64_t*)0x7fff001ff008 = v3684;

    // 0x141871a3b: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3999;

    // 0x141871a89: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x86a298bfd05e0ee8;

    // 0x141871a8f: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4109;

    // 0x141871aa0: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4126;

    // 0x141871b01: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4243;

    // 0x141871b4c: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141871b52: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v4336;

    // 0x141871b71: mov dword ptr [rdx + rsi], ecx
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x141871bb8: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4432;

    // 0x141871bf1: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v4506;

    // 0x141871cad: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v4740;

    // 0x141871ccd: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4773;

    // 0x141871cf5: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4596;

    // 0x141871d33: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa0e4e366b2ebf687;

    // 0x141871d69: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4961;

    // 0x141871d77: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v4990;

    // 0x141871dc6: mov ecx, edx
    *(bytes<0>*)<sym> = t297;

    // 0x141871df4: mov ecx, edx
    *(bytes<0>*)<sym> = t298;

    // 0x141871e2d: mov ecx, edx
    *(bytes<0>*)<sym> = t299;

    // 0x141871e76: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5294;

    // 0x141871ead: mov ecx, edx
    *(bytes<0>*)<sym> = t300;

    // 0x141871ec8: cmp r10, rcx
    *(bytes<0>*)<sym> = t301;

    // 0x141871ef7: mov ecx, edx
    *(bytes<0>*)<sym> = t302;

    // 0x141871efc: movzx eax, bl
    *(bytes<0>*)<sym> = t303;
    *(bytes<0>*)<sym> = t304;

    // 0x141871eff: and r9d, eax
    *(bytes<0>*)<sym> = t305;

    // 0x141871f0f: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t306;
    *(uint8_t*)0x7fff001fee06 = t307;
    *(uint8_t*)0x7fff001fee05 = t308;
    *(uint8_t*)0x7fff001fee04 = t309;
    *(uint8_t*)0x7fff001fee03 = t310;
    *(uint8_t*)0x7fff001fee02 = t311;
    *(uint8_t*)0x7fff001fee01 = t312;
    *(uint64_t*)0x7fff001fee00 = v5485;

    // 0x141871f1c: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0xfa;
    *(uint8_t*)0x7fff001fed26 = 0x49;
    *(uint8_t*)0x7fff001fed25 = 0xfb;
    *(uint8_t*)0x7fff001fed24 = 0x3b;
    *(uint8_t*)0x7fff001fed23 = 0x4d;
    *(uint8_t*)0x7fff001fed22 = 0x9b;
    *(uint8_t*)0x7fff001fed21 = 0xa0;
    *(uint64_t*)0x7fff001fed20 = v5284;

    // 0x141871f29: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v5311;

    // 0x141871ff9: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t313;
    *(uint8_t*)0x7fff001fedce = t314;
    *(uint8_t*)0x7fff001fedcd = t315;
    *(uint8_t*)0x7fff001fedcc = t316;
    *(uint8_t*)0x7fff001fedcb = t317;
    *(uint8_t*)0x7fff001fedca = t318;
    *(uint8_t*)0x7fff001fedc9 = t319;
    *(uint64_t*)0x7fff001fedc8 = v5773;

    // 0x141871ffd: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = t320;
    *(uint8_t*)0x7fff001fed36 = t321;
    *(uint8_t*)0x7fff001fed35 = t322;
    *(uint8_t*)0x7fff001fed34 = t323;
    *(uint8_t*)0x7fff001fed33 = t324;
    *(uint8_t*)0x7fff001fed32 = t325;
    *(uint8_t*)0x7fff001fed31 = t326;
    *(uint64_t*)0x7fff001fed30 = v5472;

    // 0x141872025: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5836;

    // 0x14187202d: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5849;

    // 0x141872072: mov qword ptr [r12 + rcx], rdx
    *(uint8_t*)0x7fff001fed3f = 0x6e;
    *(uint8_t*)0x7fff001fed3e = 0xe6;
    *(uint8_t*)0x7fff001fed3d = 0xe3;
    *(uint8_t*)0x7fff001fed3c = 0xe0;
    *(uint8_t*)0x7fff001fed3b = 0xdb;
    *(uint8_t*)0x7fff001fed3a = 0x72;
    *(uint8_t*)0x7fff001fed39 = 0x20;
    *(uint64_t*)0x7fff001fed38 = v5919;

    // 0x141872093: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfd4d17be8c712f11;

    // 0x141872099: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5980;

    // 0x1418720ef: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6077;

    // 0x141872129: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t327;
    *(uint8_t*)0x7fff001fed2e = t328;
    *(uint8_t*)0x7fff001fed2d = t329;
    *(uint8_t*)0x7fff001fed2c = t330;
    *(uint8_t*)0x7fff001fed2b = t331;
    *(uint8_t*)0x7fff001fed2a = t332;
    *(uint8_t*)0x7fff001fed29 = t333;
    *(uint64_t*)0x7fff001fed28 = v6137;

    // 0x141872141: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x51;
    *(uint8_t*)0x7fff001fedde = 0xf1;
    *(uint8_t*)0x7fff001feddd = 0x1c;
    *(uint8_t*)0x7fff001feddc = 0xe0;
    *(uint8_t*)0x7fff001feddb = 0x30;
    *(uint8_t*)0x7fff001fedda = 0xb1;
    *(uint8_t*)0x7fff001fedd9 = 0xa6;
    *(uint64_t*)0x7fff001fedd8 = v6162;

    // 0x14187214e: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t334;
    *(uint8_t*)0x7fff001fed96 = t335;
    *(uint8_t*)0x7fff001fed95 = t336;
    *(uint8_t*)0x7fff001fed94 = t337;
    *(uint8_t*)0x7fff001fed93 = t338;
    *(uint8_t*)0x7fff001fed92 = t339;
    *(uint8_t*)0x7fff001fed91 = t340;
    *(uint64_t*)0x7fff001fed90 = v6197;

    // 0x141872158: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t341;
    *(uint8_t*)0x7fff001fedbe = t342;
    *(uint8_t*)0x7fff001fedbd = t343;
    *(uint8_t*)0x7fff001fedbc = t344;
    *(uint8_t*)0x7fff001fedbb = t345;
    *(uint8_t*)0x7fff001fedba = t346;
    *(uint8_t*)0x7fff001fedb9 = t347;
    *(uint64_t*)0x7fff001fedb8 = v6216;

    // 0x141872162: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x51;
    *(uint8_t*)0x7fff001fed76 = 0xf1;
    *(uint8_t*)0x7fff001fed75 = 0x1c;
    *(uint8_t*)0x7fff001fed74 = 0xdf;
    *(uint8_t*)0x7fff001fed73 = 0xee;
    *(uint8_t*)0x7fff001fed72 = 0x22;
    *(uint8_t*)0x7fff001fed71 = 0xa5;
    *(uint64_t*)0x7fff001fed70 = v6237;

    // 0x141872198: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6302;

    // 0x1418721ed: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t348;
    *(uint8_t*)0x7fff001fedc6 = t349;
    *(uint8_t*)0x7fff001fedc5 = t350;
    *(uint8_t*)0x7fff001fedc4 = t351;
    *(uint8_t*)0x7fff001fedc3 = t352;
    *(uint8_t*)0x7fff001fedc2 = t353;
    *(uint8_t*)0x7fff001fedc1 = t354;
    *(uint64_t*)0x7fff001fedc0 = v6414;

    // 0x1418722c6: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fee47 = t348;
    *(uint8_t*)0x7fff001fee46 = t349;
    *(uint8_t*)0x7fff001fee45 = t350;
    *(uint8_t*)0x7fff001fee44 = t351;
    *(uint8_t*)0x7fff001fee43 = t352;
    *(uint8_t*)0x7fff001fee42 = t353;
    *(uint8_t*)0x7fff001fee41 = t354;
    *(uint64_t*)0x7fff001fee40 = v6414;

    // 0x1418722c9: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t355;
    *(uint8_t*)0x7fff001fee4e = t356;
    *(uint8_t*)0x7fff001fee4d = t357;
    *(uint8_t*)0x7fff001fee4c = t358;
    *(uint8_t*)0x7fff001fee4b = t359;
    *(uint8_t*)0x7fff001fee4a = t360;
    *(uint8_t*)0x7fff001fee49 = t361;
    *(uint64_t*)0x7fff001fee48 = v6660;

    // 0x141872313: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0xae;
    *(uint8_t*)0x7fff001fed8e = 0xe;
    *(uint8_t*)0x7fff001fed8d = 0xe3;
    *(uint8_t*)0x7fff001fed8c = 0x20;
    *(uint8_t*)0x7fff001fed8b = 0x11;
    *(uint8_t*)0x7fff001fed8a = 0xdd;
    *(uint8_t*)0x7fff001fed89 = 0x5a;
    *(uint64_t*)0x7fff001fed88 = v6768;

    // 0x14187233e: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t362;
    *(uint8_t*)0x7fff001fee76 = t363;
    *(uint8_t*)0x7fff001fee75 = t364;
    *(uint8_t*)0x7fff001fee74 = t365;
    *(uint8_t*)0x7fff001fee73 = t366;
    *(uint8_t*)0x7fff001fee72 = t367;
    *(uint8_t*)0x7fff001fee71 = t368;
    *(uint64_t*)0x7fff001fee70 = v6855;

    // 0x1418723a0: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6928;

    // 0x1418723c6: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x6b;
    *(uint8_t*)0x7fff001fee0e = 0x80;
    *(uint8_t*)0x7fff001fee0d = 0xd2;
    *(uint8_t*)0x7fff001fee0c = 0x46;
    *(uint8_t*)0x7fff001fee0b = 0x80;
    *(uint8_t*)0x7fff001fee0a = 0x4c;
    *(uint8_t*)0x7fff001fee09 = 0xd0;
    *(uint64_t*)0x7fff001fee08 = v6969;

    // 0x14187241b: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0xb0;
    *(uint8_t*)0x7fff001fedf6 = 0x98;
    *(uint8_t*)0x7fff001fedf5 = 0xa;
    *(uint8_t*)0x7fff001fedf4 = 0x3e;
    *(uint8_t*)0x7fff001fedf3 = 0x97;
    *(uint8_t*)0x7fff001fedf2 = 0x82;
    *(uint8_t*)0x7fff001fedf1 = 0xcc;
    *(uint64_t*)0x7fff001fedf0 = v7076;

    // 0x141872457: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7155;

    // 0x141872479: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t369;
    *(uint8_t*)0x7fff001feda6 = t370;
    *(uint8_t*)0x7fff001feda5 = t371;
    *(uint8_t*)0x7fff001feda4 = t372;
    *(uint8_t*)0x7fff001feda3 = t373;
    *(uint8_t*)0x7fff001feda2 = t374;
    *(uint8_t*)0x7fff001feda1 = t375;
    *(uint64_t*)0x7fff001feda0 = v7198;

    // 0x1418724aa: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x5;
    *(uint8_t*)0x7fff001fee1e = 0xb6;
    *(uint8_t*)0x7fff001fee1d = 0x4;
    *(uint8_t*)0x7fff001fee1c = 0xc4;
    *(uint8_t*)0x7fff001fee1b = 0xb2;
    *(uint8_t*)0x7fff001fee1a = 0x63;
    *(uint8_t*)0x7fff001fee19 = 0x40;
    *(uint64_t*)0x7fff001fee18 = v7259;

    // 0x1418724c2: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7292;

    // 0x1418724dd: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x4c;
    *(uint8_t*)0x7fff001fedb6 = 0x7c;
    *(uint8_t*)0x7fff001fedb5 = 0x34;
    *(uint8_t*)0x7fff001fedb4 = 0xf5;
    *(uint8_t*)0x7fff001fedb3 = 0x51;
    *(uint8_t*)0x7fff001fedb2 = 0x6;
    *(uint8_t*)0x7fff001fedb1 = 0x49;
    *(uint64_t*)0x7fff001fedb0 = v7325;

    // 0x1418724f8: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t376;
    *(uint8_t*)0x7fff001fee06 = t377;
    *(uint8_t*)0x7fff001fee05 = t378;
    *(uint8_t*)0x7fff001fee04 = t379;
    *(uint8_t*)0x7fff001fee03 = t380;
    *(uint8_t*)0x7fff001fee02 = t381;
    *(uint8_t*)0x7fff001fee01 = t382;
    *(uint64_t*)0x7fff001fee00 = v7360;

    // 0x141872548: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7465;

    // 0x141872550: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7480;

    // 0x14187256d: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t383;
    *(uint8_t*)0x7fff001feece = t384;
    *(uint8_t*)0x7fff001feecd = t385;
    *(uint8_t*)0x7fff001feecc = t386;
    *(uint8_t*)0x7fff001feecb = t387;
    *(uint8_t*)0x7fff001feeca = t388;
    *(uint8_t*)0x7fff001feec9 = t389;
    *(uint64_t*)0x7fff001feec8 = v7508;

    // 0x1418725de: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t390;
    *(uint8_t*)0x7fff001fef2e = t391;
    *(uint8_t*)0x7fff001fef2d = t392;
    *(uint8_t*)0x7fff001fef2c = t393;
    *(uint8_t*)0x7fff001fef2b = t394;
    *(uint8_t*)0x7fff001fef2a = t395;
    *(uint8_t*)0x7fff001fef29 = t396;
    *(uint64_t*)0x7fff001fef28 = v7619;

    // 0x14187260f: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t397;
    *(uint8_t*)0x7fff001fef36 = t398;
    *(uint8_t*)0x7fff001fef35 = t399;
    *(uint8_t*)0x7fff001fef34 = t400;
    *(uint8_t*)0x7fff001fef33 = t401;
    *(uint8_t*)0x7fff001fef32 = t402;
    *(uint8_t*)0x7fff001fef31 = t403;
    *(uint64_t*)0x7fff001fef30 = v7684;

    // 0x141872649: mov qword ptr [r11 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t404;
    *(uint8_t*)0x7fff001fef96 = t405;
    *(uint8_t*)0x7fff001fef95 = t406;
    *(uint8_t*)0x7fff001fef94 = t407;
    *(uint8_t*)0x7fff001fef93 = t408;
    *(uint8_t*)0x7fff001fef92 = t409;
    *(uint8_t*)0x7fff001fef91 = t410;
    *(uint64_t*)0x7fff001fef90 = v7758;

    // 0x1418726b2: mov qword ptr [r11 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t411;
    *(uint8_t*)0x7fff001fefb6 = t412;
    *(uint8_t*)0x7fff001fefb5 = t413;
    *(uint8_t*)0x7fff001fefb4 = t414;
    *(uint8_t*)0x7fff001fefb3 = t415;
    *(uint8_t*)0x7fff001fefb2 = t416;
    *(uint8_t*)0x7fff001fefb1 = t417;
    *(uint64_t*)0x7fff001fefb0 = v7901;

    // 0x1418726df: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t418;
    *(uint8_t*)0x7fff001fefde = t419;
    *(uint8_t*)0x7fff001fefdd = t420;
    *(uint8_t*)0x7fff001fefdc = t421;
    *(uint8_t*)0x7fff001fefdb = t422;
    *(uint8_t*)0x7fff001fefda = t423;
    *(uint8_t*)0x7fff001fefd9 = t424;
    *(uint64_t*)0x7fff001fefd8 = v7954;

    // 0x14043488a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x48;
    *(uint64_t*)0x7fff001fee38 = 0x14043488f;

    // 0x140434897: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x48;
    *(uint64_t*)0x7fff001feff8 = 0x14043489b;

    // 0x1c18dc8517cf9ceb: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t425;
    *(uint8_t*)0x1c18dc8517cf9ceb = t425;

    // 0x1c18dc8517cf9ced: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t426;
    *(uint8_t*)0x1c18dc8517cf9ceb = t426;

    // 0x1c18dc8517cf9cef: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t427;
    *(uint8_t*)0x1c18dc8517cf9ceb = t427;

    // 0x1c18dc8517cf9cf1: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t428;
    *(uint8_t*)0x1c18dc8517cf9ceb = t428;

    // 0x1c18dc8517cf9cf3: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t429;
    *(uint8_t*)0x1c18dc8517cf9ceb = t429;

    // 0x1c18dc8517cf9cf5: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t430;
    *(uint8_t*)0x1c18dc8517cf9ceb = t430;

    // 0x1c18dc8517cf9cf7: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t431;
    *(uint8_t*)0x1c18dc8517cf9ceb = t431;

    // 0x1c18dc8517cf9cf9: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t432;
    *(uint8_t*)0x1c18dc8517cf9ceb = t432;

    // 0x1c18dc8517cf9cfb: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t433;
    *(uint8_t*)0x1c18dc8517cf9ceb = t433;

    // 0x1c18dc8517cf9cfd: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t434;
    *(uint8_t*)0x1c18dc8517cf9ceb = t434;

    // 0x1c18dc8517cf9cff: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t435;
    *(uint8_t*)0x1c18dc8517cf9ceb = t435;

    // 0x1c18dc8517cf9d01: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t436;
    *(uint8_t*)0x1c18dc8517cf9ceb = t436;

    // 0x1c18dc8517cf9d03: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t437;
    *(uint8_t*)0x1c18dc8517cf9ceb = t437;

    // 0x1c18dc8517cf9d05: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t438;
    *(uint8_t*)0x1c18dc8517cf9ceb = t438;

    // 0x1c18dc8517cf9d07: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t439;
    *(uint8_t*)0x1c18dc8517cf9ceb = t439;

    // 0x1c18dc8517cf9d09: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t440;
    *(uint8_t*)0x1c18dc8517cf9ceb = t440;

    // 0x1c18dc8517cf9d0b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t441;
    *(uint8_t*)0x1c18dc8517cf9ceb = t441;

    // 0x1c18dc8517cf9d0d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t442;
    *(uint8_t*)0x1c18dc8517cf9ceb = t442;

    // 0x1c18dc8517cf9d0f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t443;
    *(uint8_t*)0x1c18dc8517cf9ceb = t443;

    // 0x1c18dc8517cf9d11: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t444;
    *(uint8_t*)0x1c18dc8517cf9ceb = t444;

    // 0x1c18dc8517cf9d13: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t445;
    *(uint8_t*)0x1c18dc8517cf9ceb = t445;

    // 0x1c18dc8517cf9d15: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t446;
    *(uint8_t*)0x1c18dc8517cf9ceb = t446;

    // 0x1c18dc8517cf9d17: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t447;
    *(uint8_t*)0x1c18dc8517cf9ceb = t447;

    // 0x1c18dc8517cf9d19: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t448;
    *(uint8_t*)0x1c18dc8517cf9ceb = t448;

    // 0x1c18dc8517cf9d1b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t449;
    *(uint8_t*)0x1c18dc8517cf9ceb = t449;

    // 0x1c18dc8517cf9d1d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t450;
    *(uint8_t*)0x1c18dc8517cf9ceb = t450;

    // 0x1c18dc8517cf9d1f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t451;
    *(uint8_t*)0x1c18dc8517cf9ceb = t451;

    // 0x1c18dc8517cf9d21: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t452;
    *(uint8_t*)0x1c18dc8517cf9ceb = t452;

    // 0x1c18dc8517cf9d23: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t453;
    *(uint8_t*)0x1c18dc8517cf9ceb = t453;

    // 0x1c18dc8517cf9d25: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t454;
    *(uint8_t*)0x1c18dc8517cf9ceb = t454;

    // 0x1c18dc8517cf9d27: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t455;
    *(uint8_t*)0x1c18dc8517cf9ceb = t455;

    // 0x1c18dc8517cf9d29: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t456;
    *(uint8_t*)0x1c18dc8517cf9ceb = t456;

    // 0x1c18dc8517cf9d2b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t457;
    *(uint8_t*)0x1c18dc8517cf9ceb = t457;

    // 0x1c18dc8517cf9d2d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t458;
    *(uint8_t*)0x1c18dc8517cf9ceb = t458;

    // 0x1c18dc8517cf9d2f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t459;
    *(uint8_t*)0x1c18dc8517cf9ceb = t459;

    // 0x1c18dc8517cf9d31: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t460;
    *(uint8_t*)0x1c18dc8517cf9ceb = t460;

    // 0x1c18dc8517cf9d33: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t461;
    *(uint8_t*)0x1c18dc8517cf9ceb = t461;

    // 0x1c18dc8517cf9d35: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t462;
    *(uint8_t*)0x1c18dc8517cf9ceb = t462;

    // 0x1c18dc8517cf9d37: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t463;
    *(uint8_t*)0x1c18dc8517cf9ceb = t463;

    // 0x1c18dc8517cf9d39: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t464;
    *(uint8_t*)0x1c18dc8517cf9ceb = t464;

    // 0x1c18dc8517cf9d3b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t465;
    *(uint8_t*)0x1c18dc8517cf9ceb = t465;

    // 0x1c18dc8517cf9d3d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t466;
    *(uint8_t*)0x1c18dc8517cf9ceb = t466;

    // 0x1c18dc8517cf9d3f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t467;
    *(uint8_t*)0x1c18dc8517cf9ceb = t467;
```
