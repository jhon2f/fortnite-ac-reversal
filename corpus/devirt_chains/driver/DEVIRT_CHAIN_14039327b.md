# Devirtualized pseudocode — chain driver_14039327b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039327b` |
| seed | `0x6ab94050a726531c` |
| insns_emulated | `3692` |
| expected_insns | `1192` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x49fba3c54a80b63c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1144 |
| raw mem_writes | 6124 |
| stmts after lifting | 2550 |
| constant-only writes before fold | 1370 |
| constant-only writes after fold  | 1370 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 792 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001fef38
   rdx = 0x7fff001fef34
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feef8
   rip = 0x49fba3c54a80b63e
```

## CSE common sub-expressions

```
    t1 = (v2809 & v2807)
    t2 = (0x10 + v2792)
    t3 = (v2818 & v2807)
    t4 = (v2792 >> 0x28)
    t5 = zext<?>(v2842)
    t6 = (v2843 << 0x28)
    t7 = (v2853 | v2820)
    t8 = (v2917 - v2860)
    t9 = (v3000 - v2860)
   t10 = (v3002 + v2993)
   t11 = (v2860 + v2927)
   t12 = (v3010 - v2927)
   t13 = (v3034 + v3026)
   t14 = (v3395 - v3178)
   t15 = (v3562 - v3178)
   t16 = (v3564 + v3517)
   t17 = (v3602 - v3612)
   t18 = (v3624 + v3616)
   t19 = (v3397 - v3612)
   t20 = (v3612 + v3178)
   t21 = (v3642 + v3644)
   t22 = (v3634 - v3644)
   t23 = -(v4349)
   t24 = (v4351 & v4340)
   t25 = -(v3178)
   t26 = (v4383 >> 0x28)
   t27 = zext<?>(v4402)
   t28 = zext<?>(v4411)
   t29 = (v4368 & v4340)
   t30 = zext<?>(v4435)
   t31 = (v4436 << 0x28)
   t32 = (v4444 | v4420)
   t33 = (v4460 ^ v4458)
   t34 = (v4462 * v4458)
   t35 = (v4473 >> 0x3c)
   t36 = (v4482 >> 0x20)
   t37 = (v4484 >> (zext<64>(extract<7:0>(v4475)) & 0x3f))
   t38 = (v4491 ^ v4469)
   t39 = (v4498 * v4458)
   t40 = (v4511 ^ v4509)
   t41 = (v4513 * v4509)
   t42 = (v4524 >> 0x3c)
   t43 = (v4533 >> 0x20)
   t44 = (v4535 >> (zext<64>(extract<7:0>(v4526)) & 0x3f))
   t45 = (v4542 ^ v4520)
   t46 = (v4549 * v4509)
   t47 = (v4505 ^ v4556)
   t48 = (v4569 ^ v4567)
   t49 = (v4571 * v4567)
   t50 = (v4582 >> 0x3c)
   t51 = (v4591 >> 0x20)
   t52 = (v4593 >> (zext<64>(extract<7:0>(v4584)) & 0x3f))
   t53 = (v4607 ^ v4560)
   t54 = (v4600 ^ v4578)
   t55 = (v4616 * v4567)
   t56 = (v4623 ^ v4556)
   t57 = (v4634 ^ v4627)
   t58 = (v4636 | v4609)
   t59 = concat(0x0, ((v4655 == 1) ? 0x1 : 0x0))
   t60 = (v4451 ^ v4659)
   t61 = (v4661 * v4659)
   t62 = (v4672 >> 0x3c)
   t63 = (v4681 >> 0x20)
   t64 = (v4683 >> (zext<64>(extract<7:0>(v4674)) & 0x3f))
   t65 = (v4690 ^ v4668)
   t66 = (v4697 * v4659)
   t67 = (v4704 ^ v4556)
   t68 = concat(0x0, ((v4730 == 1) ? 0x1 : 0x0))
   t69 = (v4740 ^ v4736)
   t70 = (v4742 * v4736)
   t71 = (v4753 >> 0x3c)
   t72 = (v4762 >> 0x20)
   t73 = (v4764 >> (zext<64>(extract<7:0>(v4755)) & 0x3f))
   t74 = zext<?>(v4778)
   t75 = (v4771 ^ v4749)
   t76 = (v4797 * v4736)
   t77 = (v4810 ^ v4808)
   t78 = (v4812 * v4808)
   t79 = (v4823 >> 0x3c)
   t80 = (v4832 >> 0x20)
   t81 = (v4834 >> (zext<64>(extract<7:0>(v4825)) & 0x3f))
   t82 = (v4841 ^ v4819)
   t83 = (v4848 * v4808)
   t84 = (v4804 ^ v4855)
   t85 = (v4868 ^ v4866)
   t86 = (v4872 * v4866)
   t87 = (v4883 >> 0x3c)
   t88 = (v4892 >> 0x20)
   t89 = (v4894 >> (zext<64>(extract<7:0>(v4885)) & 0x3f))
   t90 = (v4908 ^ v4859)
   t91 = (v4901 ^ v4879)
   t92 = (v4917 * v4866)
   t93 = (v4924 ^ v4855)
   t94 = (v4935 ^ v4928)
   t95 = (v4937 | v4910)
   t96 = (v4953 ^ v4951)
   t97 = (v4957 * v4951)
   t98 = (v4968 >> 0x3c)
   t99 = (v4977 >> 0x20)
  t100 = (v4979 >> (zext<64>(extract<7:0>(v4970)) & 0x3f))
  t101 = (v4986 ^ v4964)
  t102 = (v4993 * v4951)
  t103 = (v5000 ^ v4855)
  t104 = (v5011 ^ v5004)
  t105 = (v5020 | v3493)
  t106 = (v5042 * v5040)
  t107 = (v5085 * v5022)
  t108 = (v5091 + v5087)
  t109 = (v5087 - v5101)
  t110 = (v5133 + v5125)
  t111 = (v5013 | v4944)
  t112 = concat(0x0, ((v5174 == 1) ? 0x1 : 0x0))
  t113 = (v5182 ^ v5180)
  t114 = (v5184 * v5180)
  t115 = (v5195 >> 0x3c)
  t116 = (v5204 >> 0x20)
  t117 = (v5206 >> (zext<64>(extract<7:0>(v5197)) & 0x3f))
  t118 = zext<?>(v5220)
  t119 = (v5213 ^ v5191)
  t120 = (v5239 * v5180)
  t121 = (v5246 ^ v4855)
  t122 = (v5125 + v5250)
  t123 = (v5291 + v5283)
  t124 = (v5293 * v5221)
  t125 = (v5340 - v5327)
  t126 = (v5350 + v5342)
  t127 = (v5398 ^ v5396)
  t128 = (v5400 * v5396)
  t129 = (v5411 >> 0x3c)
  t130 = (v5420 >> 0x20)
  t131 = (v5422 >> (zext<64>(extract<7:0>(v5413)) & 0x3f))
  t132 = (v5436 + v5388)
  t133 = (v5429 ^ v5407)
  t134 = (v5457 * v5396)
  t135 = (v5470 ^ v5468)
  t136 = (v5472 * v5468)
  t137 = (v5483 >> 0x3c)
  t138 = (v5492 >> 0x20)
  t139 = (v5494 >> (zext<64>(extract<7:0>(v5485)) & 0x3f))
  t140 = (v5501 ^ v5479)
  t141 = (v5508 * v5468)
  t142 = (v5464 ^ v5515)
  t143 = (v5526 ^ v5519)
  t144 = (v5537 ^ v5535)
  t145 = (v5550 * v5535)
  t146 = (v5561 >> 0x3c)
  t147 = (v5570 >> 0x20)
  t148 = (v5572 >> (zext<64>(extract<7:0>(v5563)) & 0x3f))
  t149 = (v5579 ^ v5557)
  t150 = (v5586 * v5535)
  t151 = (v5593 ^ v5515)
  t152 = (v5606 ^ v5604)
  t153 = (v5608 * v5604)
  t154 = (v5619 >> 0x3c)
  t155 = (v5628 >> 0x20)
  t156 = (v5630 >> (zext<64>(extract<7:0>(v5621)) & 0x3f))
  t157 = (v5644 ^ v5597)
  t158 = (v5646 | v5528)
  t159 = (v5637 ^ v5615)
  t160 = (v5660 * v5604)
  t161 = (v5667 ^ v5515)
  t162 = (v5678 ^ v5671)
  t163 = (v5680 | v5653)
  t164 = concat(extract<63:8>(v5687), ((v5692 == 0) ? 0x1 : 0x0))
  t165 = concat(extract<63:8>(v5687), 0x0)
  t166 = (v5125 + v6935)
  t167 = (v6961 - v5301)
  t168 = (v7003 + v6993)
  t169 = (v7013 + v3044)
  t170 = (v7015 + v5101)
  t171 = (v7023 + v5327)
  t172 = (v7057 + v7055)
  t173 = (v7105 - v7107)
  t174 = zext<?>(v7126)
  t175 = (v7109 * v7127)
  t176 = (v7181 - v7107)
  t177 = (v7183 - v7134)
  t178 = (v7107 + v7205)
  t179 = -(v7205)
  t180 = -(v7289)
  t181 = (v7291 * v7138)
  t182 = (v7289 + v7299)
  t183 = (v7405 - v7303)
  t184 = (v7414 - v7303)
  t185 = -(v7485)
  t186 = (v7629 * v5022)
  t187 = (v7661 + v7646)
  t188 = (v7688 | v5221)
  t189 = (v7702 | v7695)
  t190 = (v7711 | v4779)
  t191 = (v7725 - v7727)
  t192 = (v7718 * v7729)
  t193 = (v7737 + v7727)
  t194 = (v7760 * v7762)
  t195 = (v7851 - v7853)
  t196 = (v7863 + v7855)
  t197 = (v7865 + v7847)
  t198 = (v7891 - v7853)
  t199 = (v7917 + v7909)
  t200 = (v7727 - v7153)
  t201 = (v8169 + v8161)
  t202 = (v8217 + v7173)
  t203 = -(v8240)
  t204 = (v8275 - v8277)
  t205 = (v8279 * v7127)
  t206 = (v7173 - v8277)
  t207 = (v8291 - v8287)
  t208 = (v8277 + v8313)
  t209 = -(v8313)
  t210 = (v8364 * v8372)
  t211 = (v8378 - v8374)
  t212 = (v8390 + v8382)
  t213 = (v8404 + v8382)
  t214 = (v8422 + v8414)
  t215 = (v8432 * v8372)
  t216 = (v8434 + v8448)
  t217 = (v8448 - v8452)
  t218 = (v8468 + v8181)
  t219 = (v8424 * v8484)
  t220 = (v8476 - v8486)
  t221 = (v8498 + v8490)
  t222 = (v8510 - v8486)
  t223 = (v8538 + v8530)
  t224 = (v8382 + v6935)
  t225 = (v8556 - v8486)
  t226 = (v8594 + v8586)
  t227 = (v8452 + v8486)
  t228 = (v8628 + v8620)
  t229 = (v8724 - v8726)
  t230 = (v8736 + v8728)
  t231 = (v8758 + v8750)
  t232 = (v8760 * v8484)
  t233 = (v8750 - v8768)
  t234 = (v8780 + v8772)
  t235 = (v8802 + v8794)
  t236 = (v8824 + v8816)
  t237 = (v8838 + v8726)
  t238 = (v8848 + v8768)
  t239 = (v8890 + v8888)
  t240 = (v8892 + v7071)
  t241 = (v9110 * v9108)
  t242 = (v9116 >> 0x20)
  t243 = (v9125 >> 0x3c)
  t244 = (v9118 >> (zext<64>(extract<7:0>(v9127)) & 0x3f))
  t245 = (v9134 ^ v9112)
  t246 = (v9143 * v9108)
  t247 = (v9150 ^ v9104)
  t248 = (v9161 * v9154)
  t249 = (v9167 ^ v9104)
  t250 = (v9169 ^ v9163)
  t251 = zext<?>(v9183)
  t252 = zext<?>(v9188)
  t253 = (v9196 * v9154)
  t254 = (v9202 - v9198)
  t255 = extract<63:56>(v2048)
  t256 = extract<55:48>(v2048)
  t257 = extract<47:40>(v2048)
  t258 = extract<39:32>(v2048)
  t259 = extract<31:24>(v2048)
  t260 = extract<23:16>(v2048)
  t261 = extract<15:8>(v2048)
  t262 = extract<63:56>(v2050)
  t263 = extract<55:48>(v2050)
  t264 = extract<47:40>(v2050)
  t265 = extract<39:32>(v2050)
  t266 = extract<31:24>(v2050)
  t267 = extract<23:16>(v2050)
  t268 = extract<15:8>(v2050)
  t269 = extract<63:56>(v2054)
  t270 = extract<55:48>(v2054)
  t271 = extract<47:40>(v2054)
  t272 = extract<39:32>(v2054)
  t273 = extract<31:24>(v2054)
  t274 = extract<23:16>(v2054)
  t275 = extract<15:8>(v2054)
  t276 = extract<63:56>(v2058)
  t277 = extract<55:48>(v2058)
  t278 = extract<47:40>(v2058)
  t279 = extract<39:32>(v2058)
  t280 = extract<31:24>(v2058)
  t281 = extract<23:16>(v2058)
  t282 = extract<15:8>(v2058)
  t283 = extract<63:56>(v2056)
  t284 = extract<55:48>(v2056)
  t285 = extract<47:40>(v2056)
  t286 = extract<39:32>(v2056)
  t287 = extract<31:24>(v2056)
  t288 = extract<23:16>(v2056)
  t289 = extract<15:8>(v2056)
  t290 = extract<63:56>(v2051)
  t291 = extract<55:48>(v2051)
  t292 = extract<47:40>(v2051)
  t293 = extract<39:32>(v2051)
  t294 = extract<31:24>(v2051)
  t295 = extract<23:16>(v2051)
  t296 = extract<15:8>(v2051)
  t297 = extract<63:56>(v2053)
  t298 = extract<55:48>(v2053)
  t299 = extract<47:40>(v2053)
  t300 = extract<39:32>(v2053)
  t301 = extract<31:24>(v2053)
  t302 = extract<23:16>(v2053)
  t303 = extract<15:8>(v2053)
  t304 = extract<63:56>(v2055)
  t305 = extract<55:48>(v2055)
  t306 = extract<47:40>(v2055)
  t307 = extract<39:32>(v2055)
  t308 = extract<31:24>(v2055)
  t309 = extract<23:16>(v2055)
  t310 = extract<15:8>(v2055)
  t311 = extract<63:56>(v2057)
  t312 = extract<55:48>(v2057)
  t313 = extract<47:40>(v2057)
  t314 = extract<39:32>(v2057)
  t315 = extract<31:24>(v2057)
  t316 = extract<23:16>(v2057)
  t317 = extract<15:8>(v2057)
  t318 = extract<63:56>(v2403)
  t319 = extract<55:48>(v2403)
  t320 = extract<47:40>(v2403)
  t321 = extract<39:32>(v2403)
  t322 = extract<31:24>(v2403)
  t323 = extract<23:16>(v2403)
  t324 = extract<15:8>(v2403)
  t325 = extract<63:56>(v2059)
  t326 = extract<55:48>(v2059)
  t327 = extract<47:40>(v2059)
  t328 = extract<39:32>(v2059)
  t329 = extract<31:24>(v2059)
  t330 = extract<23:16>(v2059)
  t331 = extract<15:8>(v2059)
  t332 = extract<63:56>(v2049)
  t333 = extract<55:48>(v2049)
  t334 = extract<47:40>(v2049)
  t335 = extract<39:32>(v2049)
  t336 = extract<31:24>(v2049)
  t337 = extract<23:16>(v2049)
  t338 = extract<15:8>(v2049)
  t339 = extract<63:56>(v2792)
  t340 = extract<55:48>(v2792)
  t341 = extract<47:40>(v2792)
  t342 = extract<39:32>(v2792)
  t343 = extract<31:24>(v2792)
  t344 = extract<23:16>(v2792)
  t345 = extract<15:8>(v2792)
  t346 = (v2820 - v2811)
  t347 = (extract<31:0>(v2827) + zext<?>(v2836))
  t348 = extract<63:56>(v3061)
  t349 = extract<55:48>(v3061)
  t350 = extract<47:40>(v3061)
  t351 = extract<39:32>(v3061)
  t352 = extract<31:24>(v3061)
  t353 = extract<23:16>(v3061)
  t354 = extract<15:8>(v3061)
  t355 = extract<63:56>(v3074)
  t356 = extract<55:48>(v3074)
  t357 = extract<47:40>(v3074)
  t358 = extract<39:32>(v3074)
  t359 = extract<31:24>(v3074)
  t360 = extract<23:16>(v3074)
  t361 = extract<15:8>(v3074)
  t362 = extract<63:56>(v3100)
  t363 = extract<55:48>(v3100)
  t364 = extract<47:40>(v3100)
  t365 = extract<39:32>(v3100)
  t366 = extract<31:24>(v3100)
  t367 = extract<23:16>(v3100)
  t368 = extract<15:8>(v3100)
  t369 = extract<63:56>(v3126)
  t370 = extract<55:48>(v3126)
  t371 = extract<47:40>(v3126)
  t372 = extract<39:32>(v3126)
  t373 = extract<31:24>(v3126)
  t374 = extract<23:16>(v3126)
  t375 = extract<15:8>(v3126)
  t376 = extract<63:56>(v3152)
  t377 = extract<55:48>(v3152)
  t378 = extract<47:40>(v3152)
  t379 = extract<39:32>(v3152)
  t380 = extract<31:24>(v3152)
  t381 = extract<23:16>(v3152)
  t382 = extract<15:8>(v3152)
  t383 = extract<63:56>(v3180)
  t384 = extract<55:48>(v3180)
  t385 = extract<47:40>(v3180)
  t386 = extract<39:32>(v3180)
  t387 = extract<31:24>(v3180)
  t388 = extract<23:16>(v3180)
  t389 = extract<15:8>(v3180)
  t390 = extract<63:56>(v3193)
  t391 = extract<55:48>(v3193)
  t392 = extract<47:40>(v3193)
  t393 = extract<39:32>(v3193)
  t394 = extract<31:24>(v3193)
  t395 = extract<23:16>(v3193)
  t396 = extract<15:8>(v3193)
  t397 = (v4359 - 0x1)
  t398 = (0xffffffff + zext<?>(v4396))
  t399 = (v4402 - extract<31:0>(v4387))
  t400 = (v4411 + zext<?>(v4429))
  t401 = (v4708 - v4715)
  t402 = (extract<31:0>(v4734) & extract<31:0>(v4657))
  t403 = extract<63:56>(v4779)
  t404 = extract<55:48>(v4779)
  t405 = extract<47:40>(v4779)
  t406 = extract<39:32>(v4779)
  t407 = extract<31:24>(v4778)
  t408 = extract<23:16>(v4778)
  t409 = extract<15:8>(v4778)
  t410 = extract<63:56>(v5022)
  t411 = extract<55:48>(v5022)
  t412 = extract<47:40>(v5022)
  t413 = extract<39:32>(v5022)
  t414 = extract<31:24>(v5022)
  t415 = extract<23:16>(v5022)
  t416 = extract<15:8>(v5022)
  t417 = extract<63:56>(v5044)
  t418 = extract<55:48>(v5044)
  t419 = extract<47:40>(v5044)
  t420 = extract<39:32>(v5044)
  t421 = extract<31:24>(v5044)
  t422 = extract<23:16>(v5044)
  t423 = extract<15:8>(v5044)
  t424 = extract<63:56>(v5101)
  t425 = extract<55:48>(v5101)
  t426 = extract<47:40>(v5101)
  t427 = extract<39:32>(v5101)
  t428 = extract<31:24>(v5101)
  t429 = extract<23:16>(v5101)
  t430 = extract<15:8>(v5101)
  t431 = (extract<31:0>(v5178) & 0x1)
  t432 = extract<63:56>(v5221)
  t433 = extract<55:48>(v5221)
  t434 = extract<47:40>(v5221)
  t435 = extract<39:32>(v5221)
  t436 = extract<31:24>(v5220)
  t437 = extract<23:16>(v5220)
  t438 = extract<15:8>(v5220)
  t439 = extract<63:56>(v5250)
  t440 = extract<55:48>(v5250)
  t441 = extract<47:40>(v5250)
  t442 = extract<39:32>(v5250)
  t443 = extract<31:24>(v5250)
  t444 = extract<23:16>(v5250)
  t445 = extract<15:8>(v5250)
  t446 = extract<63:56>(v5301)
  t447 = extract<55:48>(v5301)
  t448 = extract<47:40>(v5301)
  t449 = extract<39:32>(v5301)
  t450 = extract<31:24>(v5301)
  t451 = extract<23:16>(v5301)
  t452 = extract<15:8>(v5301)
  t453 = extract<63:56>(v5327)
  t454 = extract<55:48>(v5327)
  t455 = extract<47:40>(v5327)
  t456 = extract<39:32>(v5327)
  t457 = extract<31:24>(v5327)
  t458 = extract<23:16>(v5327)
  t459 = extract<15:8>(v5327)
  t460 = extract<63:56>(v5438)
  t461 = extract<55:48>(v5438)
  t462 = extract<47:40>(v5438)
  t463 = extract<39:32>(v5438)
  t464 = extract<31:24>(v5438)
  t465 = extract<23:16>(v5438)
  t466 = extract<15:8>(v5438)
  t467 = extract<63:56>(v4385)
  t468 = extract<55:48>(v4385)
  t469 = extract<47:40>(v4385)
  t470 = extract<39:32>(v4385)
  t471 = extract<31:24>(v4385)
  t472 = extract<23:16>(v4385)
  t473 = extract<15:8>(v4385)
  t474 = extract<63:56>(v7071)
  t475 = extract<55:48>(v7071)
  t476 = extract<47:40>(v7071)
  t477 = extract<39:32>(v7071)
  t478 = extract<31:24>(v7071)
  t479 = extract<23:16>(v7071)
  t480 = extract<15:8>(v7071)
  t481 = (0x1 | v5220)
  t482 = extract<63:56>(v7127)
  t483 = extract<55:48>(v7127)
  t484 = extract<47:40>(v7127)
  t485 = extract<39:32>(v7127)
  t486 = extract<31:24>(v7126)
  t487 = extract<23:16>(v7126)
  t488 = extract<15:8>(v7126)
  t489 = extract<63:56>(v7079)
  t490 = extract<55:48>(v7079)
  t491 = extract<47:40>(v7079)
  t492 = extract<39:32>(v7079)
  t493 = extract<31:24>(v7079)
  t494 = extract<23:16>(v7079)
  t495 = extract<15:8>(v7079)
  t496 = extract<63:56>(v7253)
  t497 = extract<55:48>(v7253)
  t498 = extract<47:40>(v7253)
  t499 = extract<39:32>(v7253)
  t500 = extract<31:24>(v7253)
  t501 = extract<23:16>(v7253)
  t502 = extract<15:8>(v7253)
  t503 = extract<63:56>(v7505)
  t504 = extract<55:48>(v7505)
  t505 = extract<47:40>(v7505)
  t506 = extract<39:32>(v7505)
  t507 = extract<31:24>(v7505)
  t508 = extract<23:16>(v7505)
  t509 = extract<15:8>(v7505)
  t510 = extract<63:56>(v7646)
  t511 = extract<55:48>(v7646)
  t512 = extract<47:40>(v7646)
  t513 = extract<39:32>(v7646)
  t514 = extract<31:24>(v7646)
  t515 = extract<23:16>(v7646)
  t516 = extract<15:8>(v7646)
  t517 = extract<63:56>(v7673)
  t518 = extract<55:48>(v7673)
  t519 = extract<47:40>(v7673)
  t520 = extract<39:32>(v7673)
  t521 = extract<31:24>(v7673)
  t522 = extract<23:16>(v7673)
  t523 = extract<15:8>(v7673)
  t524 = extract<63:56>(v7741)
  t525 = extract<55:48>(v7741)
  t526 = extract<47:40>(v7741)
  t527 = extract<39:32>(v7741)
  t528 = extract<31:24>(v7741)
  t529 = extract<23:16>(v7741)
  t530 = extract<15:8>(v7741)
  t531 = extract<63:56>(v7772)
  t532 = extract<55:48>(v7772)
  t533 = extract<47:40>(v7772)
  t534 = extract<39:32>(v7772)
  t535 = extract<31:24>(v7772)
  t536 = extract<23:16>(v7772)
  t537 = extract<15:8>(v7772)
  t538 = extract<63:56>(v7961)
  t539 = extract<55:48>(v7961)
  t540 = extract<47:40>(v7961)
  t541 = extract<39:32>(v7961)
  t542 = extract<31:24>(v7961)
  t543 = extract<23:16>(v7961)
  t544 = extract<15:8>(v7961)
  t545 = extract<63:56>(v8221)
  t546 = extract<55:48>(v8221)
  t547 = extract<47:40>(v8221)
  t548 = extract<39:32>(v8221)
  t549 = extract<31:24>(v8221)
  t550 = extract<23:16>(v8221)
  t551 = extract<15:8>(v8221)
  t552 = extract<63:56>(v8256)
  t553 = extract<55:48>(v8256)
  t554 = extract<47:40>(v8256)
  t555 = extract<39:32>(v8256)
  t556 = extract<31:24>(v8256)
  t557 = extract<23:16>(v8256)
  t558 = extract<15:8>(v8256)
  t559 = extract<63:56>(v8341)
  t560 = extract<55:48>(v8341)
  t561 = extract<47:40>(v8341)
  t562 = extract<39:32>(v8341)
  t563 = extract<31:24>(v8341)
  t564 = extract<23:16>(v8341)
  t565 = extract<15:8>(v8341)
  t566 = extract<63:56>(v8644)
  t567 = extract<55:48>(v8644)
  t568 = extract<47:40>(v8644)
  t569 = extract<39:32>(v8644)
  t570 = extract<31:24>(v8644)
  t571 = extract<23:16>(v8644)
  t572 = extract<15:8>(v8644)
  t573 = extract<63:56>(v8970)
  t574 = extract<55:48>(v8970)
  t575 = extract<47:40>(v8970)
  t576 = extract<39:32>(v8970)
  t577 = extract<31:24>(v8970)
  t578 = extract<23:16>(v8970)
  t579 = extract<15:8>(v8970)
  t580 = extract<63:56>(v8946)
  t581 = extract<55:48>(v8946)
  t582 = extract<47:40>(v8946)
  t583 = extract<39:32>(v8946)
  t584 = extract<31:24>(v8946)
  t585 = extract<23:16>(v8946)
  t586 = extract<15:8>(v8946)
  t587 = extract<63:56>(v8968)
  t588 = extract<55:48>(v8968)
  t589 = extract<47:40>(v8968)
  t590 = extract<39:32>(v8968)
  t591 = extract<31:24>(v8968)
  t592 = extract<23:16>(v8968)
  t593 = extract<15:8>(v8968)
  t594 = extract<63:56>(v8954)
  t595 = extract<55:48>(v8954)
  t596 = extract<47:40>(v8954)
  t597 = extract<39:32>(v8954)
  t598 = extract<31:24>(v8954)
  t599 = extract<23:16>(v8954)
  t600 = extract<15:8>(v8954)
  t601 = extract<63:56>(v8986)
  t602 = extract<55:48>(v8986)
  t603 = extract<47:40>(v8986)
  t604 = extract<39:32>(v8986)
  t605 = extract<31:24>(v8986)
  t606 = extract<23:16>(v8986)
  t607 = extract<15:8>(v8986)
  t608 = extract<63:56>(v8984)
  t609 = extract<55:48>(v8984)
  t610 = extract<47:40>(v8984)
  t611 = extract<39:32>(v8984)
  t612 = extract<31:24>(v8984)
  t613 = extract<23:16>(v8984)
  t614 = extract<15:8>(v8984)
  t615 = (extract<31:0>(v9154) * 0x81e98c1a)
  t616 = (v9183 ^ 0x7100a88)
  t617 = extract<63:56>(v9106)
  t618 = extract<55:48>(v9106)
  t619 = extract<47:40>(v9106)
  t620 = extract<39:32>(v9106)
  t621 = extract<31:24>(v9106)
  t622 = extract<23:16>(v9106)
  t623 = extract<15:8>(v9106)
  t624 = extract<7:0>(v9106)
  t625 = (0x2 * extract<7:0>(v9106))
  t626 = (0x3 * extract<7:0>(v9106))
  t627 = (0x4 * extract<7:0>(v9106))
  t628 = (0x5 * extract<7:0>(v9106))
  t629 = (0x6 * extract<7:0>(v9106))
  t630 = (0x7 * extract<7:0>(v9106))
  t631 = (0x8 * extract<7:0>(v9106))
  t632 = (0x9 * extract<7:0>(v9106))
  t633 = (0xa * extract<7:0>(v9106))
  t634 = (0xb * extract<7:0>(v9106))
  t635 = (0xc * extract<7:0>(v9106))
  t636 = (0xd * extract<7:0>(v9106))
  t637 = (0xe * extract<7:0>(v9106))
  t638 = (0xf * extract<7:0>(v9106))
  t639 = (0x10 * extract<7:0>(v9106))
  t640 = (0x11 * extract<7:0>(v9106))
  t641 = (0x12 * extract<7:0>(v9106))
  t642 = (0x13 * extract<7:0>(v9106))
  t643 = (0x14 * extract<7:0>(v9106))
  t644 = (0x15 * extract<7:0>(v9106))
  t645 = (0x16 * extract<7:0>(v9106))
  t646 = (0x17 * extract<7:0>(v9106))
  t647 = (0x18 * extract<7:0>(v9106))
  t648 = (0x19 * extract<7:0>(v9106))
  t649 = (0x1a * extract<7:0>(v9106))
  t650 = (0x1b * extract<7:0>(v9106))
  t651 = (0x1c * extract<7:0>(v9106))
  t652 = (0x1d * extract<7:0>(v9106))
  t653 = (0x1e * extract<7:0>(v9106))
  t654 = (0x1f * extract<7:0>(v9106))
  t655 = (0x20 * extract<7:0>(v9106))
  t656 = (0x21 * extract<7:0>(v9106))
  t657 = (0x22 * extract<7:0>(v9106))
  t658 = (0x23 * extract<7:0>(v9106))
  t659 = (0x24 * extract<7:0>(v9106))
  t660 = (0x25 * extract<7:0>(v9106))
  t661 = (0x26 * extract<7:0>(v9106))
  t662 = (0x27 * extract<7:0>(v9106))
  t663 = (0x28 * extract<7:0>(v9106))
  t664 = (0x29 * extract<7:0>(v9106))
  t665 = (0x2a * extract<7:0>(v9106))
  t666 = (0x2b * extract<7:0>(v9106))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428c9c73: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423f782b: mov rbp, rsp
    rbp = v2770;

    // 0x1423f7835: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1423f7841: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1423f7853: mov rdx, rcx
    rdx = v2792;

    // 0x1423f7856: and rdx, rax
    rdx = t1;

    // 0x1423f7859: lea rdi, [rcx + 0x10]
    rdi = t2;

    // 0x1423f785d: and rdi, rax
    rdi = t3;

    // 0x1423f7860: shr rcx, 0x28
    rcx = t4;

    // 0x1423f7867: adc ecx, 0
    rcx = t5;

    // 0x1423f786a: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1423f7872: shl rcx, 0x28
    rcx = t6;

    // 0x1423f7876: or rcx, rdi
    rcx = t7;

    // 0x1423f78ae: sub rdx, rcx
    rdx = t8;

    // 0x1423f78b1: imul rdx, rax
    rdx = v2919;

    // 0x1423f78f3: mov r10, r9
    r10 = v2805;

    // 0x1423f78f6: sub r10, rcx
    r10 = t9;

    // 0x1423f78f9: add r10, rdi
    r10 = t10;

    // 0x1423f78fc: add rcx, rdx
    rcx = t11;

    // 0x1423f78ff: sub r10, rdx
    r10 = t12;

    // 0x1423f790c: add rdx, r10
    rdx = t13;

    // 0x1423f790f: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x1423f791e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1423f792a: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1423f793c: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1423f794b: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1423f795a: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1423f7969: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1423f7978: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x1423f7996: mov r13, qword ptr [r12 + 0x150]
    r13 = v2403;

    // 0x1423f799e: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1423f79ad: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1423f79ca: mov r10, rsi
    r10 = v3206;

    // 0x1423f79cd: xor r10, rdi
    r10 = v3208;

    // 0x1423f79d4: mov rcx, r10
    rcx = v3219;

    // 0x1423f79db: mov rdx, r10
    rdx = v3219;

    // 0x1423f79f6: mov r11, rsi
    r11 = v3206;

    // 0x1423f79f9: xor r11, r10
    r11 = v3259;

    // 0x1423f7a00: mov rcx, r11
    rcx = v3270;

    // 0x1423f7a07: mov rdi, r11
    rdi = v3270;

    // 0x1423f7a32: mov r11, rsi
    r11 = v3206;

    // 0x1423f7a35: xor r11, rdx
    r11 = v3326;

    // 0x1423f7a3c: mov rcx, r11
    rcx = v3337;

    // 0x1423f7a43: mov rbx, r11
    rbx = v3337;

    // 0x1423f7a6b: mov r8, r11
    r8 = v3393;

    // 0x1423f7a6e: sub r8, r13
    r8 = t14;

    // 0x1423f7a73: or rcx, r10
    rcx = v3319;

    // 0x1423f7a83: mov r14, rsi
    r14 = v3206;

    // 0x1423f7a86: xor r14, r10
    r14 = v3421;

    // 0x1423f7a8d: mov rcx, r14
    rcx = v3432;

    // 0x1423f7a94: mov r15, r14
    r15 = v3432;

    // 0x1423f7abf: mov r14, rcx
    r14 = v3493;

    // 0x1423f7ad3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2851;

    // 0x1423f7ada: mov r10, r9
    r10 = v2805;

    // 0x1423f7ae3: mov rdi, r11
    rdi = v3534;

    // 0x1423f7af6: mov rdi, r9
    rdi = v2805;

    // 0x1423f7af9: sub rdi, r13
    rdi = t15;

    // 0x1423f7afc: add rdi, rcx
    rdi = t16;

    // 0x1423f7b0a: add rdi, rbx
    rdi = v3572;

    // 0x1423f7b0d: mov rcx, r14
    rcx = v3500;

    // 0x1423f7b10: imul rcx, r8
    rcx = v3397;

    // 0x1423f7b14: sub rdi, rcx
    rdi = t17;

    // 0x1423f7b21: add rbx, rdi
    rbx = t18;

    // 0x1423f7b24: sub r8, rcx
    r8 = t19;

    // 0x1423f7b27: lea rdi, [rcx + r13]
    rdi = t20;

    // 0x1423f7b2b: imul rbx, qword ptr [rbp - 0x18]
    rbx = v3626;

    // 0x1423f7b30: add rdi, rbx
    rdi = t21;

    // 0x1423f7b33: sub r8, rbx
    r8 = t22;

    // 0x1423f7b5d: mov rax, qword ptr [rbp - 0x20]
    rax = v3087;

    // 0x1423f7b61: mov rcx, rax
    rcx = v3693;

    // 0x1423f7b67: mov r10, rsi
    r10 = v3206;

    // 0x1423f7b77: mov r14, rax
    r14 = v3693;

    // 0x1423f7b7a: sub r14, rsi
    r14 = v3732;

    // 0x1423f7b85: mov r15, rsi
    r15 = v3206;

    // 0x1423f7bb0: mov r15, rax
    r15 = v3823;

    // 0x1423f7bb3: mov rsi, rax
    rsi = v3823;

    // 0x1423f7bbd: mov rcx, r15
    rcx = v3843;

    // 0x1423f7bc4: mov r10, r15
    r10 = v3843;

    // 0x1423f7bdf: mov r15, rax
    r15 = v3823;

    // 0x1423f7be9: mov rcx, r15
    rcx = v3894;

    // 0x1423f7bf0: mov rdx, r15
    rdx = v3894;

    // 0x1423f7bf7: shr rdx, cl
    rdx = v3909;

    // 0x1423f7c1f: mov r15, rax
    r15 = v3823;

    // 0x1423f7c29: mov rcx, r15
    rcx = v3972;

    // 0x1423f7c37: mov r12, r15
    r12 = v3972;

    // 0x1423f7c77: mov rcx, rsi
    rcx = v4075;

    // 0x1423f7c7e: mov r12, rsi
    r12 = v4075;

    // 0x1423f7cb2: add rbx, r8
    rbx = v3656;

    // 0x1423f7cb5: mov r8, qword ptr [rbp - 0x10]
    r8 = v2978;

    // 0x1423f7ccb: mov rax, qword ptr [rbp - 0x40]
    rax = v2851;

    // 0x1423f7cec: mov r14, qword ptr [rbp - 0x30]
    r14 = v3580;

    // 0x1423f7cfd: sub rcx, r11
    rcx = v4228;

    // 0x1423f7d0a: add rdi, r11
    rdi = v4250;

    // 0x1423f7d0d: add rdi, rcx
    rdi = v4258;

    // 0x1423f7d21: mov r9, rax
    r9 = v4176;

    // 0x1423f7d3f: mov rdx, rsi
    rdx = v4172;

    // 0x1423f7d49: mov rcx, rsi
    rcx = v4172;

    // 0x1423f7d59: mov rsi, r13
    rsi = v3178;

    // 0x1423f7d5c: neg rsi
    rsi = t23;

    // 0x1423f7d5f: and rsi, r10
    rsi = t24;

    // 0x1423f7d62: mov rdi, rdx
    rdi = v4325;

    // 0x1423f7d65: sub rdi, r13
    rdi = t25;

    // 0x1423f7d6c: mov r8, r13
    r8 = v3178;

    // 0x1423f7d6f: mov r11, r13
    r11 = v3178;

    // 0x1423f7d72: shr r8, 0x28
    r8 = t26;

    // 0x1423f7d7a: adc edx, -1
    rdx = t27;

    // 0x1423f7d7d: sub edx, r8d
    rdx = t28;

    // 0x1423f7d80: and rdi, r10
    rdi = t29;

    // 0x1423f7d86: adc edx, 0
    rdx = t30;

    // 0x1423f7d89: shl rdx, 0x28
    rdx = t31;

    // 0x1423f7d8d: or rdx, rdi
    rdx = t32;

    // 0x1423f7d9a: mov rdi, rdx
    rdi = v4451;

    // 0x1423f7d9d: xor rdi, rsi
    rdi = t33;

    // 0x1423f7da0: imul rdi, rsi
    rdi = t34;

    // 0x1423f7da4: mov rcx, rdi
    rcx = v4469;

    // 0x1423f7da7: shr rcx, 0x3c
    rcx = t35;

    // 0x1423f7dab: mov rax, rdi
    rax = v4469;

    // 0x1423f7dae: shr rax, 0x20
    rax = t36;

    // 0x1423f7db2: shr rax, cl
    rax = t37;

    // 0x1423f7db5: xor rax, rdi
    rax = t38;

    // 0x1423f7db8: imul rax, rsi
    rax = t39;

    // 0x1423f7dc6: mov r8, rdx
    r8 = v4451;

    // 0x1423f7dc9: xor r8, rdi
    r8 = t40;

    // 0x1423f7dcc: imul r8, rdi
    r8 = t41;

    // 0x1423f7dd0: mov rcx, r8
    rcx = v4520;

    // 0x1423f7dd3: shr rcx, 0x3c
    rcx = t42;

    // 0x1423f7dd7: mov rsi, r8
    rsi = v4520;

    // 0x1423f7dda: shr rsi, 0x20
    rsi = t43;

    // 0x1423f7dde: shr rsi, cl
    rsi = t44;

    // 0x1423f7de1: xor rsi, r8
    rsi = t45;

    // 0x1423f7de4: imul rsi, rdi
    rsi = t46;

    // 0x1423f7de8: xor rax, rsi
    rax = t47;

    // 0x1423f7df5: mov r8, rdx
    r8 = v4451;

    // 0x1423f7df8: xor r8, rdi
    r8 = t48;

    // 0x1423f7dfb: imul r8, rdi
    r8 = t49;

    // 0x1423f7dff: mov rcx, r8
    rcx = v4578;

    // 0x1423f7e02: shr rcx, 0x3c
    rcx = t50;

    // 0x1423f7e06: mov r10, r8
    r10 = v4578;

    // 0x1423f7e09: shr r10, 0x20
    r10 = t51;

    // 0x1423f7e0d: shr r10, cl
    r10 = t52;

    // 0x1423f7e1a: xor rcx, rax
    rcx = t53;

    // 0x1423f7e1d: xor r10, r8
    r10 = t54;

    // 0x1423f7e20: imul r10, rdi
    r10 = t55;

    // 0x1423f7e24: xor r10, rsi
    r10 = t56;

    // 0x1423f7e31: xor rdi, r10
    rdi = t57;

    // 0x1423f7e36: or rdi, rcx
    rdi = t58;

    // 0x1423f7e39: sete al
    rax = t59;

    // 0x1423f7e46: xor rdx, rdi
    rdx = t60;

    // 0x1423f7e49: imul rdx, rdi
    rdx = t61;

    // 0x1423f7e4d: mov rcx, rdx
    rcx = v4668;

    // 0x1423f7e50: shr rcx, 0x3c
    rcx = t62;

    // 0x1423f7e54: mov r8, rdx
    r8 = v4668;

    // 0x1423f7e57: shr r8, 0x20
    r8 = t63;

    // 0x1423f7e5b: shr r8, cl
    r8 = t64;

    // 0x1423f7e5e: xor r8, rdx
    r8 = t65;

    // 0x1423f7e61: imul r8, rdi
    r8 = t66;

    // 0x1423f7e65: xor r8, rsi
    r8 = t67;

    // 0x1423f7e77: sete dl
    rdx = t68;

    // 0x1423f7e7a: mov r10, rdx
    r10 = v4732;

    // 0x1423f7e87: mov r8, qword ptr [rbp - 0x88]
    r8 = v2792;

    // 0x1423f7e8e: mov rdi, r8
    rdi = v4738;

    // 0x1423f7e91: xor rdi, rsi
    rdi = t69;

    // 0x1423f7e94: imul rdi, rsi
    rdi = t70;

    // 0x1423f7e98: mov rcx, rdi
    rcx = v4749;

    // 0x1423f7e9b: shr rcx, 0x3c
    rcx = t71;

    // 0x1423f7e9f: mov rdx, rdi
    rdx = v4749;

    // 0x1423f7ea2: shr rdx, 0x20
    rdx = t72;

    // 0x1423f7ea6: shr rdx, cl
    rdx = t73;

    // 0x1423f7ea9: and r10d, eax
    r10 = t74;

    // 0x1423f7eb3: xor rdx, rdi
    rdx = t75;

    // 0x1423f7eb6: imul rdx, rsi
    rdx = t76;

    // 0x1423f7ec4: mov rdi, r8
    rdi = v4738;

    // 0x1423f7ec7: xor rdi, rsi
    rdi = t77;

    // 0x1423f7eca: imul rdi, rsi
    rdi = t78;

    // 0x1423f7ece: mov rcx, rdi
    rcx = v4819;

    // 0x1423f7ed1: shr rcx, 0x3c
    rcx = t79;

    // 0x1423f7ed5: mov rax, rdi
    rax = v4819;

    // 0x1423f7ed8: shr rax, 0x20
    rax = t80;

    // 0x1423f7edc: shr rax, cl
    rax = t81;

    // 0x1423f7edf: xor rax, rdi
    rax = t82;

    // 0x1423f7ee2: imul rax, rsi
    rax = t83;

    // 0x1423f7ee6: xor rdx, rax
    rdx = t84;

    // 0x1423f7ef3: mov rdi, r8
    rdi = v4738;

    // 0x1423f7ef6: mov rbx, r8
    rbx = v4738;

    // 0x1423f7ef9: xor rdi, rsi
    rdi = t85;

    // 0x1423f7efc: imul rdi, rsi
    rdi = t86;

    // 0x1423f7f00: mov rcx, rdi
    rcx = v4879;

    // 0x1423f7f03: shr rcx, 0x3c
    rcx = t87;

    // 0x1423f7f07: mov r8, rdi
    r8 = v4879;

    // 0x1423f7f0a: shr r8, 0x20
    r8 = t88;

    // 0x1423f7f0e: shr r8, cl
    r8 = t89;

    // 0x1423f7f1b: xor rcx, rdx
    rcx = t90;

    // 0x1423f7f1e: xor r8, rdi
    r8 = t91;

    // 0x1423f7f21: imul r8, rsi
    r8 = t92;

    // 0x1423f7f25: xor r8, rax
    r8 = t93;

    // 0x1423f7f32: xor rdx, r8
    rdx = t94;

    // 0x1423f7f35: or rdx, rcx
    rdx = t95;

    // 0x1423f7f42: mov rdi, rbx
    rdi = v4870;

    // 0x1423f7f45: mov r15, rbx
    r15 = v4870;

    // 0x1423f7f48: xor rdi, rsi
    rdi = t96;

    // 0x1423f7f4b: imul rdi, rsi
    rdi = t97;

    // 0x1423f7f4f: mov rcx, rdi
    rcx = v4964;

    // 0x1423f7f52: shr rcx, 0x3c
    rcx = t98;

    // 0x1423f7f56: mov r8, rdi
    r8 = v4964;

    // 0x1423f7f59: shr r8, 0x20
    r8 = t99;

    // 0x1423f7f5d: shr r8, cl
    r8 = t100;

    // 0x1423f7f60: xor r8, rdi
    r8 = t101;

    // 0x1423f7f63: imul r8, rsi
    r8 = t102;

    // 0x1423f7f67: xor r8, rax
    r8 = t103;

    // 0x1423f7f74: xor rcx, r8
    rcx = t104;

    // 0x1423f7f77: mov rdi, r10
    rdi = v4779;

    // 0x1423f7f7a: or rdi, qword ptr [rbp - 0x98]
    rdi = t105;

    // 0x1423f7f92: mov r8, rdi
    r8 = v5022;

    // 0x1423f7f95: imul r8, rsi
    r8 = t106;

    // 0x1423f7fa3: mov r13, qword ptr [rbp - 0x18]
    r13 = v2904;

    // 0x1423f7fc2: imul r12, rdi
    r12 = t107;

    // 0x1423f7fd0: add rsi, r12
    rsi = t108;

    // 0x1423f7fd3: imul rsi, r8
    rsi = v5093;

    // 0x1423f7fe4: sub r12, rsi
    r12 = t109;

    // 0x1423f7ff1: add rdi, r12
    rdi = t110;

    // 0x1423f7fff: mov r10, rdi
    r10 = v5156;

    // 0x1423f8004: or rcx, rdx
    rcx = t111;

    // 0x1423f8007: sete sil
    rsi = t112;

    // 0x1423f800b: mov rdi, rsi
    rdi = v5176;

    // 0x1423f8018: mov rsi, r15
    rsi = v4955;

    // 0x1423f801b: xor rsi, rdx
    rsi = t113;

    // 0x1423f801e: imul rsi, rdx
    rsi = t114;

    // 0x1423f8022: mov rcx, rsi
    rcx = v5191;

    // 0x1423f8025: shr rcx, 0x3c
    rcx = t115;

    // 0x1423f8029: mov r8, rsi
    r8 = v5191;

    // 0x1423f802c: shr r8, 0x20
    r8 = t116;

    // 0x1423f8030: shr r8, cl
    r8 = t117;

    // 0x1423f8033: and edi, r13d
    rdi = t118;

    // 0x1423f803a: xor r8, rsi
    r8 = t119;

    // 0x1423f803d: imul r8, rdx
    r8 = t120;

    // 0x1423f8041: xor r8, rax
    r8 = t121;

    // 0x1423f804b: lea rax, [r12 + r8]
    rax = t122;

    // 0x1423f804f: mov rcx, r10
    rcx = v5160;

    // 0x1423f8059: sub rax, r10
    rax = v5268;

    // 0x1423f8066: add rdx, rax
    rdx = t123;

    // 0x1423f8069: imul rdx, rdi
    rdx = t124;

    // 0x1423f8074: mov r10, qword ptr [rbp - 0x10]
    r10 = v2978;

    // 0x1423f807e: lea rsi, [rcx + rdx]
    rsi = v5301;

    // 0x1423f8089: mov rdx, r12
    rdx = v5125;

    // 0x1423f808c: sub rdx, rsi
    rdx = t125;

    // 0x1423f8099: add rcx, rdx
    rcx = t126;

    // 0x1423f80b1: sub rdx, rcx
    rdx = v5342;

    // 0x1423f80be: mov rdi, r11
    rdi = v4385;

    // 0x1423f80c1: xor rdi, rax
    rdi = t127;

    // 0x1423f80c4: imul rdi, rax
    rdi = t128;

    // 0x1423f80c8: mov rcx, rdi
    rcx = v5407;

    // 0x1423f80cb: shr rcx, 0x3c
    rcx = t129;

    // 0x1423f80cf: mov rsi, rdi
    rsi = v5407;

    // 0x1423f80d2: shr rsi, 0x20
    rsi = t130;

    // 0x1423f80d6: shr rsi, cl
    rsi = t131;

    // 0x1423f80e3: add rcx, rdx
    rcx = t132;

    // 0x1423f80ed: xor rsi, rdi
    rsi = t133;

    // 0x1423f80f0: imul rsi, rax
    rsi = t134;

    // 0x1423f80fe: mov rdi, r11
    rdi = v4385;

    // 0x1423f8101: xor rdi, rdx
    rdi = t135;

    // 0x1423f8104: imul rdi, rdx
    rdi = t136;

    // 0x1423f8108: mov rcx, rdi
    rcx = v5479;

    // 0x1423f810b: shr rcx, 0x3c
    rcx = t137;

    // 0x1423f810f: mov rax, rdi
    rax = v5479;

    // 0x1423f8112: shr rax, 0x20
    rax = t138;

    // 0x1423f8116: shr rax, cl
    rax = t139;

    // 0x1423f8119: xor rax, rdi
    rax = t140;

    // 0x1423f811c: imul rax, rdx
    rax = t141;

    // 0x1423f8120: xor rsi, rax
    rsi = t142;

    // 0x1423f812d: xor rdx, rsi
    rdx = t143;

    // 0x1423f813a: mov r8, r11
    r8 = v4385;

    // 0x1423f8144: xor r8, rdi
    r8 = t144;

    // 0x1423f8147: imul r8, rdi
    r8 = t145;

    // 0x1423f814b: mov rcx, r8
    rcx = v5557;

    // 0x1423f814e: shr rcx, 0x3c
    rcx = t146;

    // 0x1423f8152: mov rsi, r8
    rsi = v5557;

    // 0x1423f8155: shr rsi, 0x20
    rsi = t147;

    // 0x1423f8159: shr rsi, cl
    rsi = t148;

    // 0x1423f815c: xor rsi, r8
    rsi = t149;

    // 0x1423f815f: imul rsi, rdi
    rsi = t150;

    // 0x1423f8163: xor rsi, rax
    rsi = t151;

    // 0x1423f8170: mov r8, r11
    r8 = v4385;

    // 0x1423f8173: xor r8, rdi
    r8 = t152;

    // 0x1423f8176: imul r8, rdi
    r8 = t153;

    // 0x1423f817a: mov rcx, r8
    rcx = v5615;

    // 0x1423f817d: shr rcx, 0x3c
    rcx = t154;

    // 0x1423f8181: mov r9, r8
    r9 = v5615;

    // 0x1423f8184: shr r9, 0x20
    r9 = t155;

    // 0x1423f8188: shr r9, cl
    r9 = t156;

    // 0x1423f8195: xor rcx, rsi
    rcx = t157;

    // 0x1423f8198: or rcx, rdx
    rcx = t158;

    // 0x1423f819b: xor r9, r8
    r9 = t159;

    // 0x1423f819e: imul r9, rdi
    r9 = t160;

    // 0x1423f81a2: xor r9, rax
    r9 = t161;

    // 0x1423f81af: xor rax, r9
    rax = t162;

    // 0x1423f81b2: or rax, rcx
    rax = t163;

    // 0x1423f81b5: setne al
    rax = t164;

    // 0x1423f81b8: and al, r10b
    rax = t165;

    // 0x1423f81c4: mov rax, qword ptr [rbp - 0x20]
    rax = v3087;

    // 0x1423f81cd: mov r13, qword ptr [rbp - 0x80]
    r13 = v3206;

    // 0x1423f81e2: mov r9, rax
    r9 = v5709;

    // 0x1423f82b8: mov rdi, r14
    rdi = v6010;

    // 0x1423f82c2: mov rcx, rdi
    rcx = v6109;

    // 0x1423f82c9: mov rax, rdi
    rax = v6109;

    // 0x1423f82dd: mov r9, r14
    r9 = v6010;

    // 0x1423f82e7: mov rcx, r9
    rcx = v6149;

    // 0x1423f82ee: mov r10, r9
    r10 = v6149;

    // 0x1423f8328: mov rdi, r14
    rdi = v6010;

    // 0x1423f8339: mov rcx, rdi
    rcx = v6245;

    // 0x1423f8340: mov r8, rdi
    r8 = v6245;

    // 0x1423f8373: mov rdi, r14
    rdi = v6010;

    // 0x1423f837d: mov rcx, rdi
    rcx = v6319;

    // 0x1423f8384: mov r8, rdi
    r8 = v6319;

    // 0x1423f83ba: imul r10, rsi
    r10 = v6019;

    // 0x1423f84ae: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4266;

    // 0x1423f84b2: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4306;

    // 0x1423f84d0: mov r13, rcx
    r13 = v6866;

    // 0x1423f84d3: mov r8, qword ptr [rbp - 0x60]
    r8 = v4136;

    // 0x1423f84e5: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3823;

    // 0x1423f84f0: mov rcx, rdx
    rcx = v6895;

    // 0x1423f84f7: mov rsi, rdx
    rsi = v6895;

    // 0x1423f8510: add r12, rsi
    r12 = t166;

    // 0x1423f8513: sub r12, qword ptr [rbp - 0xd0]
    r12 = v6953;

    // 0x1423f851a: sub r12, qword ptr [rbp - 0xd8]
    r12 = t167;

    // 0x1423f8521: mov rax, qword ptr [rbp - 0xc0]
    rax = v5438;

    // 0x1423f852c: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5373;

    // 0x1423f8533: sub r12, rdx
    r12 = v6969;

    // 0x1423f8536: sub r12, rax
    r12 = v6985;

    // 0x1423f8539: mov rsi, rax
    rsi = v6979;

    // 0x1423f8546: add rax, r12
    rax = t168;

    // 0x1423f8549: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5044;

    // 0x1423f8550: add rcx, qword ptr [rbp - 0xb0]
    rcx = t169;

    // 0x1423f8557: add rcx, qword ptr [rbp - 0xf0]
    rcx = t170;

    // 0x1423f855e: add rcx, qword ptr [rbp - 0xe0]
    rcx = t171;

    // 0x1423f8565: add rcx, rdx
    rcx = v7031;

    // 0x1423f8568: add rcx, rsi
    rcx = v7039;

    // 0x1423f856b: mov rdx, rcx
    rdx = v7047;

    // 0x1423f8578: add rcx, rdx
    rcx = t172;

    // 0x1423f857f: add rcx, rax
    rcx = v7059;

    // 0x1423f8582: mov r9, rcx
    r9 = v7071;

    // 0x1423f8589: mov rax, qword ptr [rbp - 0x30]
    rax = v3580;

    // 0x1423f8592: mov rdx, rax
    rdx = v7096;

    // 0x1423f8595: mov rax, qword ptr [rbp - 0xa8]
    rax = v3180;

    // 0x1423f859c: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3061;

    // 0x1423f85a3: sub rax, rcx
    rax = t173;

    // 0x1423f85ac: or esi, dword ptr [rbp - 0x18]
    rsi = t174;

    // 0x1423f85af: imul rax, rsi
    rax = t175;

    // 0x1423f85b3: mov rdx, rsi
    rdx = v7127;

    // 0x1423f85d9: mov rdi, r15
    rdi = v7173;

    // 0x1423f85dc: sub rdi, rcx
    rdi = t176;

    // 0x1423f85df: sub rdi, rax
    rdi = t177;

    // 0x1423f85e2: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5360;

    // 0x1423f85ed: add rdi, rax
    rdi = v7134;

    // 0x1423f85f0: add rcx, rdi
    rcx = t178;

    // 0x1423f85f3: neg rdi
    rdi = t179;

    // 0x1423f85f6: mov rax, r13
    rax = v6873;

    // 0x1423f85f9: or rax, r8
    rax = v6877;

    // 0x1423f8604: add rdi, rcx
    rdi = v7213;

    // 0x1423f8607: mov rbx, qword ptr [rbp - 0x118]
    rbx = v2673;

    // 0x1423f8615: mov r9, qword ptr [rbp - 0x110]
    r9 = v4172;

    // 0x1423f861c: mov rax, r9
    rax = v7285;

    // 0x1423f861f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3074;

    // 0x1423f8623: sub rax, rcx
    rax = t180;

    // 0x1423f8626: imul rax, rdx
    rax = t181;

    // 0x1423f862a: add rcx, rax
    rcx = t182;

    // 0x1423f8636: mov r11, rdi
    r11 = v7311;

    // 0x1423f866e: or r11, r14
    r11 = v7391;

    // 0x1423f867f: sub r11, rcx
    r11 = t183;

    // 0x1423f8686: sub rdi, rcx
    rdi = t184;

    // 0x1423f8689: add rcx, r11
    rcx = v7303;

    // 0x1423f868c: sub rdi, r11
    rdi = v7430;

    // 0x1423f868f: add r11, rax
    r11 = v7299;

    // 0x1423f869a: add rcx, rdi
    rcx = v7438;

    // 0x1423f869d: add r11, rdi
    r11 = v7454;

    // 0x1423f86a0: neg r11
    r11 = t185;

    // 0x1423f86a7: add r11, rcx
    r11 = v7477;

    // 0x1423f86ae: mov r14, qword ptr [rbp - 0xb8]
    r14 = v6010;

    // 0x1423f86b5: mov rax, r14
    rax = v7524;

    // 0x1423f86b8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3087;

    // 0x1423f86c3: add rax, rcx
    rax = v7528;

    // 0x1423f86ec: add rax, r10
    rax = v7542;

    // 0x1423f86ef: sub rdi, r10
    rdi = v7574;

    // 0x1423f86f6: mov r9, r8
    r9 = v6877;

    // 0x1423f86f9: add rdi, rax
    rdi = v7582;

    // 0x1423f8700: mov r8, rbx
    r8 = v7261;

    // 0x1423f8715: mov r13, qword ptr [rbp - 0x10]
    r13 = v7231;

    // 0x1423f8719: or r13, rsi
    r13 = v7199;

    // 0x1423f871c: imul rax, qword ptr [rbp - 0x90]
    rax = t186;

    // 0x1423f8732: add rcx, rax
    rcx = t187;

    // 0x1423f8735: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5063;

    // 0x1423f8739: imul rcx, rdi
    rcx = v7663;

    // 0x1423f8741: or rdi, qword ptr [rbp - 0x68]
    rdi = v7671;

    // 0x1423f8745: or rdi, qword ptr [rbp - 0x18]
    rdi = t188;

    // 0x1423f8749: mov rax, qword ptr [rbp - 0x98]
    rax = v3493;

    // 0x1423f8750: or rax, rdi
    rax = t189;

    // 0x1423f8753: or rax, r13
    rax = v7704;

    // 0x1423f8756: or rax, qword ptr [rbp - 0x120]
    rax = t190;

    // 0x1423f875d: mov r10, qword ptr [rbp - 0x88]
    r10 = v2792;

    // 0x1423f8764: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4385;

    // 0x1423f876b: sub r10, rcx
    r10 = t191;

    // 0x1423f876e: imul rax, r10
    rax = t192;

    // 0x1423f8772: add rax, rcx
    rax = t193;

    // 0x1423f8783: mov rax, qword ptr [rbp - 0x148]
    rax = v3100;

    // 0x1423f878a: imul r10, rax
    r10 = t194;

    // 0x1423f8792: add r10, rax
    r10 = v7762;

    // 0x1423f87a6: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2851;

    // 0x1423f87ad: mov rax, r14
    rax = v7524;

    // 0x1423f87d1: imul r14, r11
    r14 = v7814;

    // 0x1423f87d5: mov r11, r10
    r11 = v7795;

    // 0x1423f87d8: mov rax, qword ptr [rbp - 0x150]
    rax = v3126;

    // 0x1423f87df: sub r11, rax
    r11 = t195;

    // 0x1423f87ec: add r12, r11
    r12 = t196;

    // 0x1423f87ef: add r12, r14
    r12 = t197;

    // 0x1423f8807: mov r14, rax
    r14 = v7853;

    // 0x1423f880a: sub r10, rax
    r10 = t198;

    // 0x1423f880d: sub r10, r12
    r10 = v7901;

    // 0x1423f881a: add r11, r10
    r11 = t199;

    // 0x1423f881d: mov rax, qword ptr [rbp - 0x28]
    rax = v6873;

    // 0x1423f8825: add r11, r12
    r11 = v7895;

    // 0x1423f8828: add r14, r11
    r14 = v7899;

    // 0x1423f8832: add r11, r14
    r11 = v7941;

    // 0x1423f8846: mov r11, qword ptr [rbp - 0x140]
    r11 = v3139;

    // 0x1423f8851: mov r14, qword ptr [rbp - 0x80]
    r14 = v3206;

    // 0x1423f8855: sub r11, r14
    r11 = v7982;

    // 0x1423f885c: mov r12, qword ptr [rbp - 0x138]
    r12 = v3706;

    // 0x1423f8863: sub r12, rdi
    r12 = v8002;

    // 0x1423f8866: add r12, r10
    r12 = v7984;

    // 0x1423f8869: mov r10, r15
    r10 = v7173;

    // 0x1423f886c: sub r10, r14
    r10 = v8020;

    // 0x1423f886f: sub r10, rdi
    r10 = v8022;

    // 0x1423f8876: add rdi, r10
    rdi = v8038;

    // 0x1423f8879: sub r12, r10
    r12 = v8012;

    // 0x1423f887c: sub r11, rdi
    r11 = v7990;

    // 0x1423f887f: add rdi, r14
    rdi = v7988;

    // 0x1423f8886: add rdi, r11
    rdi = v8074;

    // 0x1423f8889: sub r12, r11
    r12 = v8050;

    // 0x1423f8894: add r12, rdi
    r12 = v8078;

    // 0x1423f88a8: mov r10, qword ptr [rbp - 0x158]
    r10 = v3165;

    // 0x1423f88b7: add rdi, r10
    rdi = v8130;

    // 0x1423f88c1: mov rax, r8
    rax = v7623;

    // 0x1423f88c4: sub rcx, qword ptr [rbp - 0x38]
    rcx = t200;

    // 0x1423f88d2: add rdi, rcx
    rdi = t201;

    // 0x1423f88f0: or r10, qword ptr [rbp - 0x170]
    r10 = v2948;

    // 0x1423f88f7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7231;

    // 0x1423f88fb: or r10, rcx
    r10 = v8201;

    // 0x1423f88fe: imul r10, rdi
    r10 = v8171;

    // 0x1423f8902: add r10, r15
    r10 = t202;

    // 0x1423f890c: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3180;

    // 0x1423f8913: mov r10, r14
    r10 = v7988;

    // 0x1423f8916: sub r10, rdi
    r10 = t203;

    // 0x1423f891d: add r10, rdi
    r10 = v8240;

    // 0x1423f8927: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3152;

    // 0x1423f892e: mov r10, qword ptr [rbp - 0x160]
    r10 = v3193;

    // 0x1423f8935: sub rdi, r10
    rdi = t204;

    // 0x1423f8938: imul rdi, qword ptr [rbp - 0x30]
    rdi = t205;

    // 0x1423f893d: sub r15, r10
    r15 = t206;

    // 0x1423f8940: sub r15, rdi
    r15 = t207;

    // 0x1423f8947: mov rbx, rsi
    rbx = v7199;

    // 0x1423f894a: add r15, rdi
    r15 = v8287;

    // 0x1423f894d: add r10, r15
    r10 = t208;

    // 0x1423f8950: neg r15
    r15 = t209;

    // 0x1423f8957: add r15, r10
    r15 = v8321;

    // 0x1423f896b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3044;

    // 0x1423f8975: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5022;

    // 0x1423f897c: imul rsi, rcx
    rsi = t210;

    // 0x1423f8980: mov r9, rdx
    r9 = v8362;

    // 0x1423f8983: mov r10, rdx
    r10 = v8362;

    // 0x1423f8986: sub r9, rsi
    r9 = t211;

    // 0x1423f8993: add rdx, r9
    rdx = t212;

    // 0x1423f899b: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5250;

    // 0x1423f89a2: add rdi, r9
    rdi = t213;

    // 0x1423f89a5: sub rdi, rdx
    rdi = v8406;

    // 0x1423f89b2: add r11, rdi
    r11 = t214;

    // 0x1423f89bf: imul r13, rcx
    r13 = t215;

    // 0x1423f89d0: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3113;

    // 0x1423f89db: add rsi, rdx
    rsi = v8374;

    // 0x1423f89de: add r13, r14
    r13 = t216;

    // 0x1423f89e1: sub r14, rsi
    r14 = t217;

    // 0x1423f89e4: add r14, r8
    r14 = t218;

    // 0x1423f89e7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5221;

    // 0x1423f89eb: imul r11, rdi
    r11 = t219;

    // 0x1423f89ef: sub r14, r11
    r14 = t220;

    // 0x1423f89fc: add r8, r14
    r8 = t221;

    // 0x1423f89ff: mov r12, r9
    r12 = v8382;

    // 0x1423f8a02: sub r12, rdx
    r12 = v8508;

    // 0x1423f8a05: sub r12, r11
    r12 = t222;

    // 0x1423f8a0c: sub r12, r8
    r12 = v8518;

    // 0x1423f8a19: add r14, r12
    r14 = t223;

    // 0x1423f8a1c: add r9, qword ptr [rbp - 0x50]
    r9 = t224;

    // 0x1423f8a20: sub r9, rdx
    r9 = v8548;

    // 0x1423f8a23: mov r10, qword ptr [rbp - 0x28]
    r10 = v6873;

    // 0x1423f8a2b: sub r9, r11
    r9 = t225;

    // 0x1423f8a2e: sub r9, r8
    r9 = v8570;

    // 0x1423f8a31: sub r9, r14
    r9 = v8578;

    // 0x1423f8a3e: add rdx, r9
    rdx = t226;

    // 0x1423f8a41: add rsi, r11
    rsi = t227;

    // 0x1423f8a44: add rsi, r8
    rsi = v8604;

    // 0x1423f8a47: add rsi, r14
    rsi = v8612;

    // 0x1423f8a54: add r8, rsi
    r8 = t228;

    // 0x1423f8a57: mov r14, qword ptr [rbp - 0x60]
    r14 = v7602;

    // 0x1423f8a5f: add r8, rdx
    r8 = v8630;

    // 0x1423f8a62: mov r12, rax
    r12 = v8159;

    // 0x1423f8a87: add rsi, rdx
    rsi = v8679;

    // 0x1423f8aa9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7646;

    // 0x1423f8aad: mov r11, qword ptr [rbp - 0x58]
    r11 = v7673;

    // 0x1423f8ab1: sub rcx, r11
    rcx = t229;

    // 0x1423f8abe: add rdx, rcx
    rdx = t230;

    // 0x1423f8ac6: sub rcx, rdx
    rcx = v8728;

    // 0x1423f8ad3: add rsi, rcx
    rsi = t231;

    // 0x1423f8ad6: imul rsi, rdi
    rsi = t232;

    // 0x1423f8ada: sub rcx, rsi
    rcx = t233;

    // 0x1423f8ae7: add rdi, rcx
    rdi = t234;

    // 0x1423f8aee: sub rcx, rdi
    rcx = v8772;

    // 0x1423f8afb: add r8, rcx
    r8 = t235;

    // 0x1423f8b02: sub rcx, r8
    rcx = v8794;

    // 0x1423f8b0f: add r9, rcx
    r9 = t236;

    // 0x1423f8b16: mov rax, r13
    rax = v8460;

    // 0x1423f8b19: add rax, r11
    rax = t237;

    // 0x1423f8b1c: add rax, rdx
    rax = v8840;

    // 0x1423f8b1f: add rax, rsi
    rax = t238;

    // 0x1423f8b22: add rax, rdi
    rax = v8856;

    // 0x1423f8b25: add rax, r8
    rax = v8864;

    // 0x1423f8b28: add rax, r9
    rax = v8872;

    // 0x1423f8b2b: mov rcx, rax
    rcx = v8880;

    // 0x1423f8b38: add rax, rcx
    rax = t239;

    // 0x1423f8b3b: add rax, qword ptr [rbp - 0x48]
    rax = t240;

    // 0x1423f8b46: pop rbp
    rbp = v2057;

    // 0x1403ba673: mov rsp, r12
    rsp = v8652;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7253;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7505;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7604;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7741;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7772;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7961;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8109;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8140;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8221;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8256;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8341;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140024c14: mov rsi, r8
    rsi = v8940;

    // 0x140024c17: mov rax, rcx
    rax = v8934;

    // 0x140024c24: mov r9, rsi
    r9 = v9104;

    // 0x140024c27: imul r9, r8
    r9 = t241;

    // 0x140024c2b: mov r13, r9
    r13 = v9112;

    // 0x140024c2e: shr r13, 0x20
    r13 = t242;

    // 0x140024c32: mov rcx, r9
    rcx = v9112;

    // 0x140024c35: shr rcx, 0x3c
    rcx = t243;

    // 0x140024c39: shr r13, cl
    r13 = t244;

    // 0x140024c3c: mov rdi, rdx
    rdi = v8990;

    // 0x140024c3f: xor r13, r9
    r13 = t245;

    // 0x140024c42: imul r13, r8
    r13 = t246;

    // 0x140024c46: xor r13, rsi
    r13 = t247;

    // 0x140024c53: imul rcx, r13
    rcx = t248;

    // 0x140024c61: xor r9, rsi
    r9 = t249;

    // 0x140024c64: xor r9, rcx
    r9 = t250;

    // 0x140024c67: imul r8d, r13d, 0x81e98c1a
    r8 = t251;

    // 0x140024c6e: xor r8d, 0x7100a88
    r8 = t252;

    // 0x140024c7f: imul rcx, r13
    rcx = t253;

    // 0x140024c8a: sub r10, rcx
    r10 = t254;

    // 0x140024c92: lea rcx, [rsp + 0x38]
    rcx = 0x7fff001fef38;

    // 0x140024c97: lea rdx, [rsp + 0x34]
    rdx = 0x7fff001fef34;

    // 0x140024c9c: call r10
    rsp = 0x7fff001feef8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t255;
    *(uint8_t*)0x7fff001fee4e = t256;
    *(uint8_t*)0x7fff001fee4d = t257;
    *(uint8_t*)0x7fff001fee4c = t258;
    *(uint8_t*)0x7fff001fee4b = t259;
    *(uint8_t*)0x7fff001fee4a = t260;
    *(uint8_t*)0x7fff001fee49 = t261;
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
    *(uint8_t*)0x7fff001fee77 = t262;
    *(uint8_t*)0x7fff001fee76 = t263;
    *(uint8_t*)0x7fff001fee75 = t264;
    *(uint8_t*)0x7fff001fee74 = t265;
    *(uint8_t*)0x7fff001fee73 = t266;
    *(uint8_t*)0x7fff001fee72 = t267;
    *(uint8_t*)0x7fff001fee71 = t268;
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
    *(uint8_t*)0x7fff001fee97 = t269;
    *(uint8_t*)0x7fff001fee96 = t270;
    *(uint8_t*)0x7fff001fee95 = t271;
    *(uint8_t*)0x7fff001fee94 = t272;
    *(uint8_t*)0x7fff001fee93 = t273;
    *(uint8_t*)0x7fff001fee92 = t274;
    *(uint8_t*)0x7fff001fee91 = t275;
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
    *(uint8_t*)0x7fff001feecf = t276;
    *(uint8_t*)0x7fff001feece = t277;
    *(uint8_t*)0x7fff001feecd = t278;
    *(uint8_t*)0x7fff001feecc = t279;
    *(uint8_t*)0x7fff001feecb = t280;
    *(uint8_t*)0x7fff001feeca = t281;
    *(uint8_t*)0x7fff001feec9 = t282;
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
    *(uint8_t*)0x7fff001fee27 = t283;
    *(uint8_t*)0x7fff001fee26 = t284;
    *(uint8_t*)0x7fff001fee25 = t285;
    *(uint8_t*)0x7fff001fee24 = t286;
    *(uint8_t*)0x7fff001fee23 = t287;
    *(uint8_t*)0x7fff001fee22 = t288;
    *(uint8_t*)0x7fff001fee21 = t289;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t290;
    *(uint8_t*)0x7fff001fef2e = t291;
    *(uint8_t*)0x7fff001fef2d = t292;
    *(uint8_t*)0x7fff001fef2c = t293;
    *(uint8_t*)0x7fff001fef2b = t294;
    *(uint8_t*)0x7fff001fef2a = t295;
    *(uint8_t*)0x7fff001fef29 = t296;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t297;
    *(uint8_t*)0x7fff001fef3e = t298;
    *(uint8_t*)0x7fff001fef3d = t299;
    *(uint8_t*)0x7fff001fef3c = t300;
    *(uint8_t*)0x7fff001fef3b = t301;
    *(uint8_t*)0x7fff001fef3a = t302;
    *(uint8_t*)0x7fff001fef39 = t303;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t304;
    *(uint8_t*)0x7fff001fef46 = t305;
    *(uint8_t*)0x7fff001fef45 = t306;
    *(uint8_t*)0x7fff001fef44 = t307;
    *(uint8_t*)0x7fff001fef43 = t308;
    *(uint8_t*)0x7fff001fef42 = t309;
    *(uint8_t*)0x7fff001fef41 = t310;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t311;
    *(uint8_t*)0x7fff001fef66 = t312;
    *(uint8_t*)0x7fff001fef65 = t313;
    *(uint8_t*)0x7fff001fef64 = t314;
    *(uint8_t*)0x7fff001fef63 = t315;
    *(uint8_t*)0x7fff001fef62 = t316;
    *(uint8_t*)0x7fff001fef61 = t317;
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
    *(uint8_t*)0x7fff001fef97 = t318;
    *(uint8_t*)0x7fff001fef96 = t319;
    *(uint8_t*)0x7fff001fef95 = t320;
    *(uint8_t*)0x7fff001fef94 = t321;
    *(uint8_t*)0x7fff001fef93 = t322;
    *(uint8_t*)0x7fff001fef92 = t323;
    *(uint8_t*)0x7fff001fef91 = t324;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t325;
    *(uint8_t*)0x7fff001fef9e = t326;
    *(uint8_t*)0x7fff001fef9d = t327;
    *(uint8_t*)0x7fff001fef9c = t328;
    *(uint8_t*)0x7fff001fef9b = t329;
    *(uint8_t*)0x7fff001fef9a = t330;
    *(uint8_t*)0x7fff001fef99 = t331;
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
    *(uint8_t*)0x7fff001fefb7 = t332;
    *(uint8_t*)0x7fff001fefb6 = t333;
    *(uint8_t*)0x7fff001fefb5 = t334;
    *(uint8_t*)0x7fff001fefb4 = t335;
    *(uint8_t*)0x7fff001fefb3 = t336;
    *(uint8_t*)0x7fff001fefb2 = t337;
    *(uint8_t*)0x7fff001fefb1 = t338;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140393292: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428c9c84: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428c9c95: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1423f782a: push rbp
    *(uint8_t*)0x7fff001fee37 = t311;
    *(uint8_t*)0x7fff001fee36 = t312;
    *(uint8_t*)0x7fff001fee35 = t313;
    *(uint8_t*)0x7fff001fee34 = t314;
    *(uint8_t*)0x7fff001fee33 = t315;
    *(uint8_t*)0x7fff001fee32 = t316;
    *(uint8_t*)0x7fff001fee31 = t317;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423f783a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t339;
    *(uint8_t*)0x7fff001fedae = t340;
    *(uint8_t*)0x7fff001fedad = t341;
    *(uint8_t*)0x7fff001fedac = t342;
    *(uint8_t*)0x7fff001fedab = t343;
    *(uint8_t*)0x7fff001fedaa = t344;
    *(uint8_t*)0x7fff001feda9 = t345;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x1423f7864: cmp rdi, rdx
    *(bytes<0>*)<sym> = t346;

    // 0x1423f7867: adc ecx, 0
    *(bytes<0>*)<sym> = t347;

    // 0x1423f7883: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x1b563ae044b72757;

    // 0x1423f7894: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x1b563ae044b72758;

    // 0x1423f7897: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x75;
    *(uint8_t*)0x7fff001fedf6 = 0xe5;
    *(uint8_t*)0x7fff001fedf5 = 0x52;
    *(uint8_t*)0x7fff001fedf4 = 0x30;
    *(uint8_t*)0x7fff001fedf3 = 0xb4;
    *(uint8_t*)0x7fff001fedf2 = 0x9;
    *(uint8_t*)0x7fff001fedf1 = 0x59;
    *(uint64_t*)0x7fff001fedf0 = v2851;

    // 0x1423f78a3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2904;

    // 0x1423f78c2: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xf6ed6ef2c0302f2b;

    // 0x1423f78c9: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2948;

    // 0x1423f78dc: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xf6ed6ef2c0302f2c;

    // 0x1423f78e2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2978;

    // 0x1423f7913: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x9d;
    *(uint8_t*)0x7fff001fed86 = 0x34;
    *(uint8_t*)0x7fff001fed85 = 0x98;
    *(uint8_t*)0x7fff001fed84 = 0xfb;
    *(uint8_t*)0x7fff001fed83 = 0x5a;
    *(uint8_t*)0x7fff001fed82 = 0xb1;
    *(uint8_t*)0x7fff001fed81 = 0xe;
    *(uint64_t*)0x7fff001fed80 = v3044;

    // 0x1423f7923: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t348;
    *(uint8_t*)0x7fff001fed06 = t349;
    *(uint8_t*)0x7fff001fed05 = t350;
    *(uint8_t*)0x7fff001fed04 = t351;
    *(uint8_t*)0x7fff001fed03 = t352;
    *(uint8_t*)0x7fff001fed02 = t353;
    *(uint8_t*)0x7fff001fed01 = t354;
    *(uint64_t*)0x7fff001fed00 = v3061;

    // 0x1423f792f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t355;
    *(uint8_t*)0x7fff001fedde = t356;
    *(uint8_t*)0x7fff001feddd = t357;
    *(uint8_t*)0x7fff001feddc = t358;
    *(uint8_t*)0x7fff001feddb = t359;
    *(uint8_t*)0x7fff001fedda = t360;
    *(uint8_t*)0x7fff001fedd9 = t361;
    *(uint64_t*)0x7fff001fedd8 = v3074;

    // 0x1423f7938: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3087;

    // 0x1423f7944: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t362;
    *(uint8_t*)0x7fff001fecee = t363;
    *(uint8_t*)0x7fff001feced = t364;
    *(uint8_t*)0x7fff001fecec = t365;
    *(uint8_t*)0x7fff001feceb = t366;
    *(uint8_t*)0x7fff001fecea = t367;
    *(uint8_t*)0x7fff001fece9 = t368;
    *(uint64_t*)0x7fff001fece8 = v3100;

    // 0x1423f7953: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3113;

    // 0x1423f7962: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t369;
    *(uint8_t*)0x7fff001fece6 = t370;
    *(uint8_t*)0x7fff001fece5 = t371;
    *(uint8_t*)0x7fff001fece4 = t372;
    *(uint8_t*)0x7fff001fece3 = t373;
    *(uint8_t*)0x7fff001fece2 = t374;
    *(uint8_t*)0x7fff001fece1 = t375;
    *(uint64_t*)0x7fff001fece0 = v3126;

    // 0x1423f7971: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3139;

    // 0x1423f7980: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t376;
    *(uint8_t*)0x7fff001fecce = t377;
    *(uint8_t*)0x7fff001feccd = t378;
    *(uint8_t*)0x7fff001feccc = t379;
    *(uint8_t*)0x7fff001feccb = t380;
    *(uint8_t*)0x7fff001fecca = t381;
    *(uint8_t*)0x7fff001fecc9 = t382;
    *(uint64_t*)0x7fff001fecc8 = v3152;

    // 0x1423f798f: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3165;

    // 0x1423f79a6: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t383;
    *(uint8_t*)0x7fff001fed8e = t384;
    *(uint8_t*)0x7fff001fed8d = t385;
    *(uint8_t*)0x7fff001fed8c = t386;
    *(uint8_t*)0x7fff001fed8b = t387;
    *(uint8_t*)0x7fff001fed8a = t388;
    *(uint8_t*)0x7fff001fed89 = t389;
    *(uint64_t*)0x7fff001fed88 = v3180;

    // 0x1423f79b5: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t390;
    *(uint8_t*)0x7fff001fecd6 = t391;
    *(uint8_t*)0x7fff001fecd5 = t392;
    *(uint8_t*)0x7fff001fecd4 = t393;
    *(uint8_t*)0x7fff001fecd3 = t394;
    *(uint8_t*)0x7fff001fecd2 = t395;
    *(uint8_t*)0x7fff001fecd1 = t396;
    *(uint64_t*)0x7fff001fecd0 = v3193;

    // 0x1423f7ab2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f7ac2: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3493;

    // 0x1423f7b02: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3580;

    // 0x1423f7b6d: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3706;

    // 0x1423f7b7d: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3206;

    // 0x1423f7b8f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f7b95: cmp r10, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1423f7c1b: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3823;

    // 0x1423f7c30: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x1423f7c4b: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3930;

    // 0x1423f7c9c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xafd8a280c52c9d9d;

    // 0x1423f7caa: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4136;

    // 0x1423f7d10: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4266;

    // 0x1423f7d38: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x2;
    *(uint8_t*)0x7fff001fed31 = 0x4c;
    *(uint64_t*)0x7fff001fed30 = v4306;

    // 0x1423f7d42: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4172;

    // 0x1423f7d76: cmp rsi, 1
    *(bytes<0>*)<sym> = t397;

    // 0x1423f7d7a: adc edx, -1
    *(bytes<0>*)<sym> = t398;

    // 0x1423f7d7d: sub edx, r8d
    *(bytes<0>*)<sym> = t399;

    // 0x1423f7d83: cmp rdi, rcx
    *(bytes<0>*)<sym> = v4420;

    // 0x1423f7d86: adc edx, 0
    *(bytes<0>*)<sym> = t400;

    // 0x1423f7e74: cmp r8, rcx
    *(bytes<0>*)<sym> = t401;

    // 0x1423f7ea9: and r10d, eax
    *(bytes<0>*)<sym> = t402;

    // 0x1423f7eac: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t403;
    *(uint8_t*)0x7fff001fed16 = t404;
    *(uint8_t*)0x7fff001fed15 = t405;
    *(uint8_t*)0x7fff001fed14 = t406;
    *(uint8_t*)0x7fff001fed13 = t407;
    *(uint8_t*)0x7fff001fed12 = t408;
    *(uint8_t*)0x7fff001fed11 = t409;
    *(uint64_t*)0x7fff001fed10 = v4779;

    // 0x1423f7f81: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t410;
    *(uint8_t*)0x7fff001feda6 = t411;
    *(uint8_t*)0x7fff001feda5 = t412;
    *(uint8_t*)0x7fff001feda4 = t413;
    *(uint8_t*)0x7fff001feda3 = t414;
    *(uint8_t*)0x7fff001feda2 = t415;
    *(uint8_t*)0x7fff001feda1 = t416;
    *(uint64_t*)0x7fff001feda0 = v5022;

    // 0x1423f7f99: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t417;
    *(uint8_t*)0x7fff001fed3e = t418;
    *(uint8_t*)0x7fff001fed3d = t419;
    *(uint8_t*)0x7fff001fed3c = t420;
    *(uint8_t*)0x7fff001fed3b = t421;
    *(uint8_t*)0x7fff001fed3a = t422;
    *(uint8_t*)0x7fff001fed39 = t423;
    *(uint64_t*)0x7fff001fed38 = v5044;

    // 0x1423f7faa: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5063;

    // 0x1423f7fd7: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t424;
    *(uint8_t*)0x7fff001fed46 = t425;
    *(uint8_t*)0x7fff001fed45 = t426;
    *(uint8_t*)0x7fff001fed44 = t427;
    *(uint8_t*)0x7fff001fed43 = t428;
    *(uint8_t*)0x7fff001fed42 = t429;
    *(uint8_t*)0x7fff001fed41 = t430;
    *(uint64_t*)0x7fff001fed40 = v5101;

    // 0x1423f7ff7: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5143;

    // 0x1423f8033: and edi, r13d
    *(bytes<0>*)<sym> = t431;

    // 0x1423f8036: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t432;
    *(uint8_t*)0x7fff001fee1e = t433;
    *(uint8_t*)0x7fff001fee1d = t434;
    *(uint8_t*)0x7fff001fee1c = t435;
    *(uint8_t*)0x7fff001fee1b = t436;
    *(uint8_t*)0x7fff001fee1a = t437;
    *(uint8_t*)0x7fff001fee19 = t438;
    *(uint64_t*)0x7fff001fee18 = v5221;

    // 0x1423f8044: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t439;
    *(uint8_t*)0x7fff001fed0e = t440;
    *(uint8_t*)0x7fff001fed0d = t441;
    *(uint8_t*)0x7fff001fed0c = t442;
    *(uint8_t*)0x7fff001fed0b = t443;
    *(uint8_t*)0x7fff001fed0a = t444;
    *(uint8_t*)0x7fff001fed09 = t445;
    *(uint64_t*)0x7fff001fed08 = v5250;

    // 0x1423f8052: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5160;

    // 0x1423f806d: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t446;
    *(uint8_t*)0x7fff001fed5e = t447;
    *(uint8_t*)0x7fff001fed5d = t448;
    *(uint8_t*)0x7fff001fed5c = t449;
    *(uint8_t*)0x7fff001fed5b = t450;
    *(uint8_t*)0x7fff001fed5a = t451;
    *(uint8_t*)0x7fff001fed59 = t452;
    *(uint64_t*)0x7fff001fed58 = v5301;

    // 0x1423f8082: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t453;
    *(uint8_t*)0x7fff001fed56 = t454;
    *(uint8_t*)0x7fff001fed55 = t455;
    *(uint8_t*)0x7fff001fed54 = t456;
    *(uint8_t*)0x7fff001fed53 = t457;
    *(uint8_t*)0x7fff001fed52 = t458;
    *(uint8_t*)0x7fff001fed51 = t459;
    *(uint64_t*)0x7fff001fed50 = v5327;

    // 0x1423f809f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5360;

    // 0x1423f80aa: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5373;

    // 0x1423f80e6: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t460;
    *(uint8_t*)0x7fff001fed76 = t461;
    *(uint8_t*)0x7fff001fed75 = t462;
    *(uint8_t*)0x7fff001fed74 = t463;
    *(uint8_t*)0x7fff001fed73 = t464;
    *(uint8_t*)0x7fff001fed72 = t465;
    *(uint8_t*)0x7fff001fed71 = t466;
    *(uint64_t*)0x7fff001fed70 = v5438;

    // 0x1423f813d: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t467;
    *(uint8_t*)0x7fff001fed2e = t468;
    *(uint8_t*)0x7fff001fed2d = t469;
    *(uint8_t*)0x7fff001fed2c = t470;
    *(uint8_t*)0x7fff001fed2b = t471;
    *(uint8_t*)0x7fff001fed2a = t472;
    *(uint8_t*)0x7fff001fed29 = t473;
    *(uint64_t*)0x7fff001fed28 = v4385;

    // 0x1423f81bb: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1423f81f7: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f81ff: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f8235: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f824b: cmp cx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f8255: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f8286: test r14d, r14d
    *(bytes<0>*)<sym> = 0x400;

    // 0x1423f829b: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xfffffffffffffc00;

    // 0x1423f82a4: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f82ab: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint32_t*)0x7fff001fedc4 = 0x1;

    // 0x1423f8313: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9668792e3fefe56c;

    // 0x1423f831a: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1423f832b: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v6010;

    // 0x1423f835e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9528b3719bc758dc;

    // 0x1423f8365: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1423f83a8: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x62318f84ad03f3c8;

    // 0x1423f83ae: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1423f83f0: cmp r8w, si
    *(bytes<0>*)<sym> = 0xffc0;

    // 0x1423f842e: cmp dx, r8w
    *(bytes<0>*)<sym> = 0x1d;

    // 0x1423f843b: cmp bx, ax
    *(bytes<0>*)<sym> = 0x101;

    // 0x1423f8463: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0xffe0;

    // 0x1423f8471: test ecx, 0x7e1
    *(bytes<0>*)<sym> = 0x7e0;

    // 0x1423f8481: cmp bx, 0x1f
    *(bytes<0>*)<sym> = 0xffff;

    // 0x1423f848d: test esi, esi
    *(bytes<0>*)<sym> = 0x7ff;

    // 0x1423f8495: cmp r11w, r13w
    *(bytes<0>*)<sym> = 0x20;

    // 0x1423f849d: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f84b9: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x4c;
    *(uint64_t*)0x7fff001ff008 = v6825;

    // 0x1423f850c: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x7e;
    *(uint8_t*)0x7fff001fede6 = 0x9f;
    *(uint8_t*)0x7fff001fede5 = 0xce;
    *(uint8_t*)0x7fff001fede4 = 0xc6;
    *(uint8_t*)0x7fff001fede3 = 0x23;
    *(uint8_t*)0x7fff001fede2 = 0xcc;
    *(uint8_t*)0x7fff001fede1 = 0x87;
    *(uint64_t*)0x7fff001fede0 = v6935;

    // 0x1423f8585: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t474;
    *(uint8_t*)0x7fff001fedee = t475;
    *(uint8_t*)0x7fff001feded = t476;
    *(uint8_t*)0x7fff001fedec = t477;
    *(uint8_t*)0x7fff001fedeb = t478;
    *(uint8_t*)0x7fff001fedea = t479;
    *(uint8_t*)0x7fff001fede9 = t480;
    *(uint64_t*)0x7fff001fede8 = v7071;

    // 0x1423f85ac: or esi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t481;

    // 0x1423f85b6: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t482;
    *(uint8_t*)0x7fff001fee06 = t483;
    *(uint8_t*)0x7fff001fee05 = t484;
    *(uint8_t*)0x7fff001fee04 = t485;
    *(uint8_t*)0x7fff001fee03 = t486;
    *(uint8_t*)0x7fff001fee02 = t487;
    *(uint8_t*)0x7fff001fee01 = t488;
    *(uint64_t*)0x7fff001fee00 = v7127;

    // 0x1423f85c8: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x65;
    *(uint8_t*)0x7fff001fedfe = 0xc0;
    *(uint8_t*)0x7fff001fedfd = 0x2e;
    *(uint8_t*)0x7fff001fedfc = 0x99;
    *(uint8_t*)0x7fff001fedfb = 0xd7;
    *(uint8_t*)0x7fff001fedfa = 0xf0;
    *(uint8_t*)0x7fff001fedf9 = 0xd;
    *(uint64_t*)0x7fff001fedf8 = v7153;

    // 0x1423f85fc: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7231;

    // 0x1423f860e: mov qword ptr [rbx], r9
    *(uint8_t*)0x7fff001fee47 = t489;
    *(uint8_t*)0x7fff001fee46 = t490;
    *(uint8_t*)0x7fff001fee45 = t491;
    *(uint8_t*)0x7fff001fee44 = t492;
    *(uint8_t*)0x7fff001fee43 = t493;
    *(uint8_t*)0x7fff001fee42 = t494;
    *(uint8_t*)0x7fff001fee41 = t495;
    *(uint64_t*)0x7fff001fee40 = v7079;

    // 0x1423f8611: mov qword ptr [rbx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t496;
    *(uint8_t*)0x7fff001fee4e = t497;
    *(uint8_t*)0x7fff001fee4d = t498;
    *(uint8_t*)0x7fff001fee4c = t499;
    *(uint8_t*)0x7fff001fee4b = t500;
    *(uint8_t*)0x7fff001fee4a = t501;
    *(uint8_t*)0x7fff001fee49 = t502;
    *(uint64_t*)0x7fff001fee48 = v7253;

    // 0x1423f864f: cmp rdi, r10
    *(bytes<0>*)<sym> = 0xffffffffffff0040;

    // 0x1423f8656: cmp r10, r11
    *(bytes<0>*)<sym> = 0xffe3;

    // 0x1423f8692: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6873;

    // 0x1423f86aa: mov qword ptr [rbx + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t503;
    *(uint8_t*)0x7fff001fee76 = t504;
    *(uint8_t*)0x7fff001fee75 = t505;
    *(uint8_t*)0x7fff001fee74 = t506;
    *(uint8_t*)0x7fff001fee73 = t507;
    *(uint8_t*)0x7fff001fee72 = t508;
    *(uint8_t*)0x7fff001fee71 = t509;
    *(uint64_t*)0x7fff001fee70 = v7505;

    // 0x1423f86fc: mov qword ptr [rbx + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7604;

    // 0x1423f8724: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t510;
    *(uint8_t*)0x7fff001fee16 = t511;
    *(uint8_t*)0x7fff001fee15 = t512;
    *(uint8_t*)0x7fff001fee14 = t513;
    *(uint8_t*)0x7fff001fee13 = t514;
    *(uint8_t*)0x7fff001fee12 = t515;
    *(uint8_t*)0x7fff001fee11 = t516;
    *(uint64_t*)0x7fff001fee10 = v7646;

    // 0x1423f873d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t517;
    *(uint8_t*)0x7fff001fedde = t518;
    *(uint8_t*)0x7fff001feddd = t519;
    *(uint8_t*)0x7fff001feddc = t520;
    *(uint8_t*)0x7fff001feddb = t521;
    *(uint8_t*)0x7fff001fedda = t522;
    *(uint8_t*)0x7fff001fedd9 = t523;
    *(uint64_t*)0x7fff001fedd8 = v7673;

    // 0x1423f8775: mov qword ptr [rbx + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t524;
    *(uint8_t*)0x7fff001fee96 = t525;
    *(uint8_t*)0x7fff001fee95 = t526;
    *(uint8_t*)0x7fff001fee94 = t527;
    *(uint8_t*)0x7fff001fee93 = t528;
    *(uint8_t*)0x7fff001fee92 = t529;
    *(uint8_t*)0x7fff001fee91 = t530;
    *(uint64_t*)0x7fff001fee90 = v7741;

    // 0x1423f8795: mov qword ptr [rbx + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t531;
    *(uint8_t*)0x7fff001feece = t532;
    *(uint8_t*)0x7fff001feecd = t533;
    *(uint8_t*)0x7fff001feecc = t534;
    *(uint8_t*)0x7fff001feecb = t535;
    *(uint8_t*)0x7fff001feeca = t536;
    *(uint8_t*)0x7fff001feec9 = t537;
    *(uint64_t*)0x7fff001feec8 = v7772;

    // 0x1423f8835: mov qword ptr [r8 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t538;
    *(uint8_t*)0x7fff001fef2e = t539;
    *(uint8_t*)0x7fff001fef2d = t540;
    *(uint8_t*)0x7fff001fef2c = t541;
    *(uint8_t*)0x7fff001fef2b = t542;
    *(uint8_t*)0x7fff001fef2a = t543;
    *(uint8_t*)0x7fff001fef29 = t544;
    *(uint64_t*)0x7fff001fef28 = v7961;

    // 0x1423f888c: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7602;

    // 0x1423f8897: mov qword ptr [r8 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8109;

    // 0x1423f88ba: mov qword ptr [r8 + 0x108], rdi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8140;

    // 0x1423f8905: mov qword ptr [rax + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t545;
    *(uint8_t*)0x7fff001fef96 = t546;
    *(uint8_t*)0x7fff001fef95 = t547;
    *(uint8_t*)0x7fff001fef94 = t548;
    *(uint8_t*)0x7fff001fef93 = t549;
    *(uint8_t*)0x7fff001fef92 = t550;
    *(uint8_t*)0x7fff001fef91 = t551;
    *(uint64_t*)0x7fff001fef90 = v8221;

    // 0x1423f8920: mov qword ptr [rax + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t552;
    *(uint8_t*)0x7fff001fef9e = t553;
    *(uint8_t*)0x7fff001fef9d = t554;
    *(uint8_t*)0x7fff001fef9c = t555;
    *(uint8_t*)0x7fff001fef9b = t556;
    *(uint8_t*)0x7fff001fef9a = t557;
    *(uint8_t*)0x7fff001fef99 = t558;
    *(uint64_t*)0x7fff001fef98 = v8256;

    // 0x1423f895a: mov qword ptr [rax + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t559;
    *(uint8_t*)0x7fff001fefb6 = t560;
    *(uint8_t*)0x7fff001fefb5 = t561;
    *(uint8_t*)0x7fff001fefb4 = t562;
    *(uint8_t*)0x7fff001fefb3 = t563;
    *(uint8_t*)0x7fff001fefb2 = t564;
    *(uint8_t*)0x7fff001fefb1 = t565;
    *(uint64_t*)0x7fff001fefb0 = v8341;

    // 0x1423f8a65: mov qword ptr [rax + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t566;
    *(uint8_t*)0x7fff001fefde = t567;
    *(uint8_t*)0x7fff001fefdd = t568;
    *(uint8_t*)0x7fff001fefdc = t569;
    *(uint8_t*)0x7fff001fefdb = t570;
    *(uint8_t*)0x7fff001fefda = t571;
    *(uint8_t*)0x7fff001fefd9 = t572;
    *(uint64_t*)0x7fff001fefd8 = v8644;

    // 0x1423f8a8a: mov qword ptr [rax + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v8681;

    // 0x1423f8a9b: mov qword ptr [rax + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v8700;

    // 0x1423f8aa2: mov qword ptr [rax + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v8440;

    // 0x1403ba676: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xa6;
    *(uint64_t*)0x7fff001fee38 = 0x1403ba67b;

    // 0x1403ba683: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xa6;
    *(uint64_t*)0x7fff001feff8 = 0x1403ba687;

    // 0x140024c02: push r15
    *(uint8_t*)0x7fff001feff7 = t573;
    *(uint8_t*)0x7fff001feff6 = t574;
    *(uint8_t*)0x7fff001feff5 = t575;
    *(uint8_t*)0x7fff001feff4 = t576;
    *(uint8_t*)0x7fff001feff3 = t577;
    *(uint8_t*)0x7fff001feff2 = t578;
    *(uint8_t*)0x7fff001feff1 = t579;
    *(uint64_t*)0x7fff001feff0 = v8970;

    // 0x140024c04: push r14
    *(uint8_t*)0x7fff001fefef = t580;
    *(uint8_t*)0x7fff001fefee = t581;
    *(uint8_t*)0x7fff001fefed = t582;
    *(uint8_t*)0x7fff001fefec = t583;
    *(uint8_t*)0x7fff001fefeb = t584;
    *(uint8_t*)0x7fff001fefea = t585;
    *(uint8_t*)0x7fff001fefe9 = t586;
    *(uint64_t*)0x7fff001fefe8 = v8946;

    // 0x140024c06: push r13
    *(uint8_t*)0x7fff001fefe7 = t587;
    *(uint8_t*)0x7fff001fefe6 = t588;
    *(uint8_t*)0x7fff001fefe5 = t589;
    *(uint8_t*)0x7fff001fefe4 = t590;
    *(uint8_t*)0x7fff001fefe3 = t591;
    *(uint8_t*)0x7fff001fefe2 = t592;
    *(uint8_t*)0x7fff001fefe1 = t593;
    *(uint64_t*)0x7fff001fefe0 = v8968;

    // 0x140024c08: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8944;

    // 0x140024c0a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t594;
    *(uint8_t*)0x7fff001fefd6 = t595;
    *(uint8_t*)0x7fff001fefd5 = t596;
    *(uint8_t*)0x7fff001fefd4 = t597;
    *(uint8_t*)0x7fff001fefd3 = t598;
    *(uint8_t*)0x7fff001fefd2 = t599;
    *(uint8_t*)0x7fff001fefd1 = t600;
    *(uint64_t*)0x7fff001fefd0 = v8954;

    // 0x140024c0b: push rdi
    *(uint8_t*)0x7fff001fefcf = t601;
    *(uint8_t*)0x7fff001fefce = t602;
    *(uint8_t*)0x7fff001fefcd = t603;
    *(uint8_t*)0x7fff001fefcc = t604;
    *(uint8_t*)0x7fff001fefcb = t605;
    *(uint8_t*)0x7fff001fefca = t606;
    *(uint8_t*)0x7fff001fefc9 = t607;
    *(uint64_t*)0x7fff001fefc8 = v8986;

    // 0x140024c0c: push rbx
    *(uint8_t*)0x7fff001fefc7 = t608;
    *(uint8_t*)0x7fff001fefc6 = t609;
    *(uint8_t*)0x7fff001fefc5 = t610;
    *(uint8_t*)0x7fff001fefc4 = t611;
    *(uint8_t*)0x7fff001fefc3 = t612;
    *(uint8_t*)0x7fff001fefc2 = t613;
    *(uint8_t*)0x7fff001fefc1 = t614;
    *(uint64_t*)0x7fff001fefc0 = v8984;

    // 0x140024c67: imul r8d, r13d, 0x81e98c1a
    *(bytes<0>*)<sym> = t615;

    // 0x140024c6e: xor r8d, 0x7100a88
    *(bytes<0>*)<sym> = t616;

    // 0x140024c8d: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fef27 = t617;
    *(uint8_t*)0x7fff001fef26 = t618;
    *(uint8_t*)0x7fff001fef25 = t619;
    *(uint8_t*)0x7fff001fef24 = t620;
    *(uint8_t*)0x7fff001fef23 = t621;
    *(uint8_t*)0x7fff001fef22 = t622;
    *(uint8_t*)0x7fff001fef21 = t623;
    *(uint64_t*)0x7fff001fef20 = v9106;

    // 0x140024c9c: call r10
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x40;
    *(uint8_t*)0x7fff001feefa = 0x2;
    *(uint8_t*)0x7fff001feef9 = 0x4c;
    *(uint64_t*)0x7fff001feef8 = 0x140024c9f;

    // 0x49fba3c54a80a37a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x49fba3c54a80a37c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x49fba3c54a80a37e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x49fba3c54a80a380: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x49fba3c54a80a382: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x49fba3c54a80a384: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x49fba3c54a80a386: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x49fba3c54a80a388: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x49fba3c54a80a38a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x49fba3c54a80a38c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x49fba3c54a80a38e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x49fba3c54a80a390: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x49fba3c54a80a392: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x49fba3c54a80a394: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x49fba3c54a80a396: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x49fba3c54a80a398: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x49fba3c54a80a39a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x49fba3c54a80a39c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x49fba3c54a80a39e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x49fba3c54a80a3a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x49fba3c54a80a3a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x49fba3c54a80a3a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x49fba3c54a80a3a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x49fba3c54a80a3a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x49fba3c54a80a3aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x49fba3c54a80a3ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x49fba3c54a80a3ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x49fba3c54a80a3b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x49fba3c54a80a3b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x49fba3c54a80a3b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x49fba3c54a80a3b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x49fba3c54a80a3b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x49fba3c54a80a3ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x49fba3c54a80a3bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x49fba3c54a80a3be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x49fba3c54a80a3c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x49fba3c54a80a3c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x49fba3c54a80a3c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x49fba3c54a80a3c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x49fba3c54a80a3c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x49fba3c54a80a3ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x49fba3c54a80a3cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x49fba3c54a80a3ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;
```
