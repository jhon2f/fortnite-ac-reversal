# Devirtualized pseudocode — chain driver_14048691d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048691d` |
| seed | `0x8473daec4b85bf50` |
| insns_emulated | `3663` |
| expected_insns | `987` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe35733f51df85eb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 934 |
| raw mem_writes | 6404 |
| stmts after lifting | 2194 |
| constant-only writes before fold | 1167 |
| constant-only writes after fold  | 1167 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 600 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0xfe35733f51df717f
   rcx = 0x140335660
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe35733f51df85ed
```

## CSE common sub-expressions

```
    t1 = (v3767 ^ v3765)
    t2 = (v3771 * v3765)
    t3 = (v3782 >> 0x3c)
    t4 = (v3791 >> 0x20)
    t5 = (v3793 >> (zext<64>(extract<7:0>(v3784)) & 0x3f))
    t6 = (v3800 ^ v3778)
    t7 = (v3827 * v3765)
    t8 = (v3840 ^ v3838)
    t9 = (v3842 * v3838)
   t10 = (v3853 >> 0x3c)
   t11 = (v3862 >> 0x20)
   t12 = (v3864 >> (zext<64>(extract<7:0>(v3855)) & 0x3f))
   t13 = (v3871 ^ v3849)
   t14 = (v3878 * v3838)
   t15 = (v3885 ^ v3834)
   t16 = (v3896 ^ v3889)
   t17 = (v3907 ^ v3905)
   t18 = (v3920 * v3905)
   t19 = (v3931 >> 0x3c)
   t20 = (v3940 >> 0x20)
   t21 = (v3942 >> (zext<64>(extract<7:0>(v3933)) & 0x3f))
   t22 = (v3949 ^ v3927)
   t23 = (v3956 * v3905)
   t24 = (v3963 ^ v3834)
   t25 = (v3985 ^ v3967)
   t26 = (v3987 | v3898)
   t27 = concat(extract<63:8>(v3898), ((v4021 == 1) ? 0x1 : 0x0))
   t28 = (v4027 ^ v4025)
   t29 = (v4029 * v4025)
   t30 = (v4040 >> 0x3c)
   t31 = (v4049 >> 0x20)
   t32 = (v4051 >> (zext<64>(extract<7:0>(v4042)) & 0x3f))
   t33 = (v4058 ^ v4036)
   t34 = (v4065 * v4025)
   t35 = concat(extract<63:8>(v3898), (((v4021 == 1) ? 0x1 : 0x0) & 0x1))
   t36 = (v4072 ^ v3834)
   t37 = concat(0x0, ((v4098 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4105)
   t39 = zext<?>(v4108)
   t40 = (v4227 | v4109)
   t41 = (v4241 * v4234)
   t42 = (v4247 + v4243)
   t43 = (v4249 * v2055)
   t44 = (v4395 + v4782)
   t45 = (v5373 ^ v5369)
   t46 = (v5375 * v5369)
   t47 = (v5386 >> 0x3c)
   t48 = (v5395 >> 0x20)
   t49 = (v5397 >> (zext<64>(extract<7:0>(v5388)) & 0x3f))
   t50 = (v5413 ^ v5411)
   t51 = (v5417 * v5411)
   t52 = (v5428 >> 0x3c)
   t53 = (v5437 >> 0x20)
   t54 = (v5439 >> (zext<64>(extract<7:0>(v5430)) & 0x3f))
   t55 = (v5404 ^ v5382)
   t56 = (v5453 * v5369)
   t57 = (v5446 ^ v5424)
   t58 = (v5464 * v5411)
   t59 = (v5477 ^ v5475)
   t60 = (v5479 * v5475)
   t61 = (v5490 >> 0x3c)
   t62 = (v5499 >> 0x20)
   t63 = (v5501 >> (zext<64>(extract<7:0>(v5492)) & 0x3f))
   t64 = (v5508 ^ v5486)
   t65 = (v5515 * v5475)
   t66 = (v5522 ^ v5460)
   t67 = (v5535 ^ v5533)
   t68 = (v5537 * v5533)
   t69 = (v5548 >> 0x3c)
   t70 = (v5557 >> 0x20)
   t71 = (v5559 >> (zext<64>(extract<7:0>(v5550)) & 0x3f))
   t72 = (v5573 ^ v5526)
   t73 = (v5566 ^ v5544)
   t74 = (v5582 * v5533)
   t75 = (v5589 ^ v5460)
   t76 = (v5600 ^ v5593)
   t77 = (v5471 ^ v5460)
   t78 = (v5627 + v5609)
   t79 = (v5602 | v5575)
   t80 = concat(0x0, ((v5649 == 1) ? 0x1 : 0x0))
   t81 = (v5655 ^ v5653)
   t82 = (v5657 * v5653)
   t83 = (v5668 >> 0x3c)
   t84 = (v5677 >> 0x20)
   t85 = (v5679 >> (zext<64>(extract<7:0>(v5670)) & 0x3f))
   t86 = (v5686 ^ v5664)
   t87 = (v5693 * v5653)
   t88 = (v5700 ^ v5460)
   t89 = concat(0x0, ((v5719 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v5725)
   t91 = (v5629 * v5733)
   t92 = (v5832 - v5806)
   t93 = (v5842 + v5806)
   t94 = (v5799 - v5846)
   t95 = (v5862 + v5854)
   t96 = (v5944 - v5878)
   t97 = (v5937 - v5878)
   t98 = (v5960 - v5956)
   t99 = (v5978 ^ v5976)
  t100 = (v5980 * v5976)
  t101 = (v5991 >> 0x3c)
  t102 = (v6000 >> 0x20)
  t103 = (v6002 >> (zext<64>(extract<7:0>(v5993)) & 0x3f))
  t104 = (v6016 + v5968)
  t105 = (v6009 ^ v5987)
  t106 = (v6026 * v5976)
  t107 = (v6033 ^ v3834)
  t108 = (v6061 + v5878)
  t109 = (v6071 - v5878)
  t110 = (v6073 - v5956)
  t111 = (v6097 - v6063)
  t112 = (v6089 - v6107)
  t113 = (v6119 + v6111)
  t114 = (v6063 + v4289)
  t115 = (v6129 + v6107)
  t116 = (v6145 + v6137)
  t117 = (v6121 * v6170)
  t118 = (v6155 + v6172)
  t119 = (v6229 + v6227)
  t120 = (v6239 | v5726)
  t121 = (v6248 * v6231)
  t122 = (v6219 - v6255)
  t123 = (v6259 + v6227)
  t124 = (v6255 + v6275)
  t125 = (v6255 + v4773)
  t126 = (v6289 - v6281)
  t127 = (v6291 - v6275)
  t128 = (v6231 - v6279)
  t129 = (v6331 + v6323)
  t130 = (v6343 + v6279)
  t131 = (v6359 - v6377)
  t132 = (v6367 + v6377)
  t133 = (v6397 + v6389)
  t134 = (v6381 * v6170)
  t135 = (v6399 + v6407)
  t136 = (v6430 - v6341)
  t137 = (v6432 - v6161)
  t138 = (v6448 + v6440)
  t139 = (v6485 * v6450)
  t140 = (v6506 + v6492)
  t141 = (v6533 - v4987)
  t142 = (v6543 + v6535)
  t143 = (v6564 - v6562)
  t144 = (v6574 | v6170)
  t145 = (v6566 * v6583)
  t146 = (v6590 + v6562)
  t147 = (v6613 - v6562)
  t148 = (v6615 * v6583)
  t149 = (v6623 + v6562)
  t150 = (v6693 | v6684)
  t151 = (v6700 * v6545)
  t152 = (v6707 + v5007)
  t153 = (v6719 | v6721)
  t154 = (v5163 + v6721)
  t155 = (v6730 - v6723)
  t156 = (v6732 & v6742)
  t157 = (v6721 >> 0x24)
  t158 = zext<?>(v6776)
  t159 = zext<?>(v6792)
  t160 = (v6734 & v6742)
  t161 = zext<?>(v6816)
  t162 = (v6817 << 0x24)
  t163 = (v6825 | v6801)
  t164 = (v6839 - v6832)
  t165 = (v6841 * v6583)
  t166 = (v6849 + v6832)
  t167 = (v6888 * v5726)
  t168 = (v6894 - v6890)
  t169 = (v6910 + v6890)
  t170 = (v4967 + v6914)
  t171 = (v6880 - v6914)
  t172 = (v5318 - v6914)
  t173 = (v6922 + v6953)
  t174 = (v6938 - v6953)
  t175 = (v6930 - v6953)
  t176 = (v6957 + v6981)
  t177 = (v6973 - v6981)
  t178 = (v6993 * v7043)
  t179 = (v7045 + v6985)
  t180 = (v7405 & 0xffffffffffffff00)
  t181 = (v7403 | v7407)
  t182 = (v6562 - v7414)
  t183 = (v7421 * v6583)
  t184 = (v7429 + v7414)
  t185 = (v7452 - v7454)
  t186 = (v7456 * v6583)
  t187 = (v7464 + v7454)
  t188 = (v7487 - v7489)
  t189 = (v7499 + v7491)
  t190 = (v7491 + v6037)
  t191 = (v7509 - v7519)
  t192 = (v7531 + v7523)
  t193 = (v7545 + v7489)
  t194 = (v7553 + v7519)
  t195 = (v7569 + v7561)
  t196 = (v7533 * v7043)
  t197 = (v7571 + v7579)
  t198 = (v7602 * v7604)
  t199 = (v7610 * v7604)
  t200 = (v7616 + v7612)
  t201 = (v7612 - v7626)
  t202 = (v7638 + v7630)
  t203 = (v7660 + v7652)
  t204 = (v7652 - v7670)
  t205 = (v7682 + v7674)
  t206 = (v7704 + v7696)
  t207 = (v7696 - v7714)
  t208 = (v7726 + v7718)
  t209 = (v7728 * v7043)
  t210 = (v7606 + v7543)
  t211 = (v7740 + v7626)
  t212 = (v7756 + v7670)
  t213 = (v7772 + v7714)
  t214 = (v7780 + v7736)
  t215 = (v7796 + v7788)
  t216 = (v7798 + v7290)
  t217 = extract<63:56>(v2048)
  t218 = extract<55:48>(v2048)
  t219 = extract<47:40>(v2048)
  t220 = extract<39:32>(v2048)
  t221 = extract<31:24>(v2048)
  t222 = extract<23:16>(v2048)
  t223 = extract<15:8>(v2048)
  t224 = extract<63:56>(v2050)
  t225 = extract<55:48>(v2050)
  t226 = extract<47:40>(v2050)
  t227 = extract<39:32>(v2050)
  t228 = extract<31:24>(v2050)
  t229 = extract<23:16>(v2050)
  t230 = extract<15:8>(v2050)
  t231 = extract<63:56>(v2054)
  t232 = extract<55:48>(v2054)
  t233 = extract<47:40>(v2054)
  t234 = extract<39:32>(v2054)
  t235 = extract<31:24>(v2054)
  t236 = extract<23:16>(v2054)
  t237 = extract<15:8>(v2054)
  t238 = extract<63:56>(v2058)
  t239 = extract<55:48>(v2058)
  t240 = extract<47:40>(v2058)
  t241 = extract<39:32>(v2058)
  t242 = extract<31:24>(v2058)
  t243 = extract<23:16>(v2058)
  t244 = extract<15:8>(v2058)
  t245 = extract<63:56>(v2056)
  t246 = extract<55:48>(v2056)
  t247 = extract<47:40>(v2056)
  t248 = extract<39:32>(v2056)
  t249 = extract<31:24>(v2056)
  t250 = extract<23:16>(v2056)
  t251 = extract<15:8>(v2056)
  t252 = extract<63:56>(v2051)
  t253 = extract<55:48>(v2051)
  t254 = extract<47:40>(v2051)
  t255 = extract<39:32>(v2051)
  t256 = extract<31:24>(v2051)
  t257 = extract<23:16>(v2051)
  t258 = extract<15:8>(v2051)
  t259 = extract<63:56>(v2053)
  t260 = extract<55:48>(v2053)
  t261 = extract<47:40>(v2053)
  t262 = extract<39:32>(v2053)
  t263 = extract<31:24>(v2053)
  t264 = extract<23:16>(v2053)
  t265 = extract<15:8>(v2053)
  t266 = extract<63:56>(v2055)
  t267 = extract<55:48>(v2055)
  t268 = extract<47:40>(v2055)
  t269 = extract<39:32>(v2055)
  t270 = extract<31:24>(v2055)
  t271 = extract<23:16>(v2055)
  t272 = extract<15:8>(v2055)
  t273 = extract<63:56>(v2057)
  t274 = extract<55:48>(v2057)
  t275 = extract<47:40>(v2057)
  t276 = extract<39:32>(v2057)
  t277 = extract<31:24>(v2057)
  t278 = extract<23:16>(v2057)
  t279 = extract<15:8>(v2057)
  t280 = extract<63:56>(v2403)
  t281 = extract<55:48>(v2403)
  t282 = extract<47:40>(v2403)
  t283 = extract<39:32>(v2403)
  t284 = extract<31:24>(v2403)
  t285 = extract<23:16>(v2403)
  t286 = extract<15:8>(v2403)
  t287 = extract<63:56>(v2059)
  t288 = extract<55:48>(v2059)
  t289 = extract<47:40>(v2059)
  t290 = extract<39:32>(v2059)
  t291 = extract<31:24>(v2059)
  t292 = extract<23:16>(v2059)
  t293 = extract<15:8>(v2059)
  t294 = extract<63:56>(v2049)
  t295 = extract<55:48>(v2049)
  t296 = extract<47:40>(v2049)
  t297 = extract<39:32>(v2049)
  t298 = extract<31:24>(v2049)
  t299 = extract<23:16>(v2049)
  t300 = extract<15:8>(v2049)
  t301 = extract<63:56>(v3769)
  t302 = extract<55:48>(v3769)
  t303 = extract<47:40>(v3769)
  t304 = extract<39:32>(v3769)
  t305 = extract<31:24>(v3769)
  t306 = extract<23:16>(v3769)
  t307 = extract<15:8>(v3769)
  t308 = extract<63:56>(v3834)
  t309 = extract<55:48>(v3834)
  t310 = extract<47:40>(v3834)
  t311 = extract<39:32>(v3834)
  t312 = extract<31:24>(v3834)
  t313 = extract<23:16>(v3834)
  t314 = extract<15:8>(v3834)
  t315 = (v4083 - v4090)
  t316 = (((v4021 == 1) ? 0x1 : 0x0) & 0x1)
  t317 = zext<?>(v4104)
  t318 = (extract<31:0>(v4102) & v4105)
  t319 = extract<63:56>(v4109)
  t320 = extract<55:48>(v4109)
  t321 = extract<47:40>(v4109)
  t322 = extract<39:32>(v4109)
  t323 = extract<31:24>(v4108)
  t324 = extract<23:16>(v4108)
  t325 = extract<15:8>(v4108)
  t326 = extract<63:56>(v4257)
  t327 = extract<55:48>(v4257)
  t328 = extract<47:40>(v4257)
  t329 = extract<39:32>(v4257)
  t330 = extract<31:24>(v4257)
  t331 = extract<23:16>(v4257)
  t332 = extract<15:8>(v4257)
  t333 = extract<63:56>(v4302)
  t334 = extract<55:48>(v4302)
  t335 = extract<47:40>(v4302)
  t336 = extract<39:32>(v4302)
  t337 = extract<31:24>(v4302)
  t338 = extract<23:16>(v4302)
  t339 = extract<15:8>(v4302)
  t340 = extract<63:56>(v4328)
  t341 = extract<55:48>(v4328)
  t342 = extract<47:40>(v4328)
  t343 = extract<39:32>(v4328)
  t344 = extract<31:24>(v4328)
  t345 = extract<23:16>(v4328)
  t346 = extract<15:8>(v4328)
  t347 = extract<63:56>(v4341)
  t348 = extract<55:48>(v4341)
  t349 = extract<47:40>(v4341)
  t350 = extract<39:32>(v4341)
  t351 = extract<31:24>(v4341)
  t352 = extract<23:16>(v4341)
  t353 = extract<15:8>(v4341)
  t354 = extract<63:56>(v4356)
  t355 = extract<55:48>(v4356)
  t356 = extract<47:40>(v4356)
  t357 = extract<39:32>(v4356)
  t358 = extract<31:24>(v4356)
  t359 = extract<23:16>(v4356)
  t360 = extract<15:8>(v4356)
  t361 = extract<63:56>(v4369)
  t362 = extract<55:48>(v4369)
  t363 = extract<47:40>(v4369)
  t364 = extract<39:32>(v4369)
  t365 = extract<31:24>(v4369)
  t366 = extract<23:16>(v4369)
  t367 = extract<15:8>(v4369)
  t368 = extract<63:56>(v4382)
  t369 = extract<55:48>(v4382)
  t370 = extract<47:40>(v4382)
  t371 = extract<39:32>(v4382)
  t372 = extract<31:24>(v4382)
  t373 = extract<23:16>(v4382)
  t374 = extract<15:8>(v4382)
  t375 = extract<63:56>(v4801)
  t376 = extract<55:48>(v4801)
  t377 = extract<47:40>(v4801)
  t378 = extract<39:32>(v4801)
  t379 = extract<31:24>(v4801)
  t380 = extract<23:16>(v4801)
  t381 = extract<15:8>(v4801)
  t382 = extract<63:56>(v5609)
  t383 = extract<55:48>(v5609)
  t384 = extract<47:40>(v5609)
  t385 = extract<39:32>(v5609)
  t386 = extract<31:24>(v5609)
  t387 = extract<23:16>(v5609)
  t388 = extract<15:8>(v5609)
  t389 = (v5704 - v5711)
  t390 = (extract<31:0>(v5723) & extract<31:0>(v5651))
  t391 = extract<63:56>(v5726)
  t392 = extract<55:48>(v5726)
  t393 = extract<47:40>(v5726)
  t394 = extract<39:32>(v5726)
  t395 = extract<31:24>(v5725)
  t396 = extract<23:16>(v5725)
  t397 = extract<15:8>(v5725)
  t398 = extract<63:56>(v6037)
  t399 = extract<55:48>(v6037)
  t400 = extract<47:40>(v6037)
  t401 = extract<39:32>(v6037)
  t402 = extract<31:24>(v6037)
  t403 = extract<23:16>(v6037)
  t404 = extract<15:8>(v6037)
  t405 = extract<63:56>(v6200)
  t406 = extract<55:48>(v6200)
  t407 = extract<47:40>(v6200)
  t408 = extract<39:32>(v6200)
  t409 = extract<31:24>(v6200)
  t410 = extract<23:16>(v6200)
  t411 = extract<15:8>(v6200)
  t412 = extract<63:56>(v6411)
  t413 = extract<55:48>(v6411)
  t414 = extract<47:40>(v6411)
  t415 = extract<39:32>(v6411)
  t416 = extract<31:24>(v6411)
  t417 = extract<23:16>(v6411)
  t418 = extract<15:8>(v6411)
  t419 = extract<63:56>(v6514)
  t420 = extract<55:48>(v6514)
  t421 = extract<47:40>(v6514)
  t422 = extract<39:32>(v6514)
  t423 = extract<31:24>(v6514)
  t424 = extract<23:16>(v6514)
  t425 = extract<15:8>(v6514)
  t426 = extract<63:56>(v6594)
  t427 = extract<55:48>(v6594)
  t428 = extract<47:40>(v6594)
  t429 = extract<39:32>(v6594)
  t430 = extract<31:24>(v6594)
  t431 = extract<23:16>(v6594)
  t432 = extract<15:8>(v6594)
  t433 = extract<63:56>(v6627)
  t434 = extract<55:48>(v6627)
  t435 = extract<47:40>(v6627)
  t436 = extract<39:32>(v6627)
  t437 = extract<31:24>(v6627)
  t438 = extract<23:16>(v6627)
  t439 = extract<15:8>(v6627)
  t440 = extract<31:0>(v6760)
  t441 = (v6753 - v6746)
  t442 = (extract<31:0>(v6760) + zext<?>(v6786))
  t443 = (v6753 - v6801)
  t444 = (v6792 - (v6776 + zext<?>(v6810)))
  t445 = extract<63:56>(v6853)
  t446 = extract<55:48>(v6853)
  t447 = extract<47:40>(v6853)
  t448 = extract<39:32>(v6853)
  t449 = extract<31:24>(v6853)
  t450 = extract<23:16>(v6853)
  t451 = extract<15:8>(v6853)
  t452 = extract<63:56>(v7290)
  t453 = extract<55:48>(v7290)
  t454 = extract<47:40>(v7290)
  t455 = extract<39:32>(v7290)
  t456 = extract<31:24>(v7290)
  t457 = extract<23:16>(v7290)
  t458 = extract<15:8>(v7290)
  t459 = extract<63:56>(v7303)
  t460 = extract<55:48>(v7303)
  t461 = extract<47:40>(v7303)
  t462 = extract<39:32>(v7303)
  t463 = extract<31:24>(v7303)
  t464 = extract<23:16>(v7303)
  t465 = extract<15:8>(v7303)
  t466 = extract<63:56>(v7316)
  t467 = extract<55:48>(v7316)
  t468 = extract<47:40>(v7316)
  t469 = extract<39:32>(v7316)
  t470 = extract<31:24>(v7316)
  t471 = extract<23:16>(v7316)
  t472 = extract<15:8>(v7316)
  t473 = extract<63:56>(v7329)
  t474 = extract<55:48>(v7329)
  t475 = extract<47:40>(v7329)
  t476 = extract<39:32>(v7329)
  t477 = extract<31:24>(v7329)
  t478 = extract<23:16>(v7329)
  t479 = extract<15:8>(v7329)
  t480 = extract<63:56>(v7342)
  t481 = extract<55:48>(v7342)
  t482 = extract<47:40>(v7342)
  t483 = extract<39:32>(v7342)
  t484 = extract<31:24>(v7342)
  t485 = extract<23:16>(v7342)
  t486 = extract<15:8>(v7342)
  t487 = extract<63:56>(v6711)
  t488 = extract<55:48>(v6711)
  t489 = extract<47:40>(v6711)
  t490 = extract<39:32>(v6711)
  t491 = extract<31:24>(v6711)
  t492 = extract<23:16>(v6711)
  t493 = extract<15:8>(v6711)
  t494 = extract<63:56>(v7366)
  t495 = extract<55:48>(v7366)
  t496 = extract<47:40>(v7366)
  t497 = extract<39:32>(v7366)
  t498 = extract<31:24>(v7366)
  t499 = extract<23:16>(v7366)
  t500 = extract<15:8>(v7366)
  t501 = extract<63:56>(v7049)
  t502 = extract<55:48>(v7049)
  t503 = extract<47:40>(v7049)
  t504 = extract<39:32>(v7049)
  t505 = extract<31:24>(v7049)
  t506 = extract<23:16>(v7049)
  t507 = extract<15:8>(v7049)
  t508 = extract<63:56>(v7390)
  t509 = extract<55:48>(v7390)
  t510 = extract<47:40>(v7390)
  t511 = extract<39:32>(v7390)
  t512 = extract<31:24>(v7390)
  t513 = extract<23:16>(v7390)
  t514 = extract<15:8>(v7390)
  t515 = extract<63:56>(v7433)
  t516 = extract<55:48>(v7433)
  t517 = extract<47:40>(v7433)
  t518 = extract<39:32>(v7433)
  t519 = extract<31:24>(v7433)
  t520 = extract<23:16>(v7433)
  t521 = extract<15:8>(v7433)
  t522 = extract<63:56>(v7468)
  t523 = extract<55:48>(v7468)
  t524 = extract<47:40>(v7468)
  t525 = extract<39:32>(v7468)
  t526 = extract<31:24>(v7468)
  t527 = extract<23:16>(v7468)
  t528 = extract<15:8>(v7468)
  t529 = extract<63:56>(v7583)
  t530 = extract<55:48>(v7583)
  t531 = extract<47:40>(v7583)
  t532 = extract<39:32>(v7583)
  t533 = extract<31:24>(v7583)
  t534 = extract<23:16>(v7583)
  t535 = extract<15:8>(v7583)
  t536 = extract<7:0>(v7872)
  t537 = (0x2 * extract<7:0>(v7872))
  t538 = (0x3 * extract<7:0>(v7872))
  t539 = (0x4 * extract<7:0>(v7872))
  t540 = (0x5 * extract<7:0>(v7872))
  t541 = (0x6 * extract<7:0>(v7872))
  t542 = (0x7 * extract<7:0>(v7872))
  t543 = (0x8 * extract<7:0>(v7872))
  t544 = (0x9 * extract<7:0>(v7872))
  t545 = (0xa * extract<7:0>(v7872))
  t546 = (0xb * extract<7:0>(v7872))
  t547 = (0xc * extract<7:0>(v7872))
  t548 = (0xd * extract<7:0>(v7872))
  t549 = (0xe * extract<7:0>(v7872))
  t550 = (0xf * extract<7:0>(v7872))
  t551 = (0x10 * extract<7:0>(v7872))
  t552 = (0x11 * extract<7:0>(v7872))
  t553 = (0x12 * extract<7:0>(v7872))
  t554 = (0x13 * extract<7:0>(v7872))
  t555 = (0x14 * extract<7:0>(v7872))
  t556 = (0x15 * extract<7:0>(v7872))
  t557 = (0x16 * extract<7:0>(v7872))
  t558 = (0x17 * extract<7:0>(v7872))
  t559 = (0x18 * extract<7:0>(v7872))
  t560 = (0x19 * extract<7:0>(v7872))
  t561 = (0x1a * extract<7:0>(v7872))
  t562 = (0x1b * extract<7:0>(v7872))
  t563 = (0x1c * extract<7:0>(v7872))
  t564 = (0x1d * extract<7:0>(v7872))
  t565 = (0x1e * extract<7:0>(v7872))
  t566 = (0x1f * extract<7:0>(v7872))
  t567 = (0x20 * extract<7:0>(v7872))
  t568 = (0x21 * extract<7:0>(v7872))
  t569 = (0x22 * extract<7:0>(v7872))
  t570 = (0x23 * extract<7:0>(v7872))
  t571 = (0x24 * extract<7:0>(v7872))
  t572 = (0x25 * extract<7:0>(v7872))
  t573 = (0x26 * extract<7:0>(v7872))
  t574 = (0x27 * extract<7:0>(v7872))
  t575 = (0x28 * extract<7:0>(v7872))
  t576 = (0x29 * extract<7:0>(v7872))
  t577 = (0x2a * extract<7:0>(v7872))
  t578 = (0x2b * extract<7:0>(v7872))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428ec766: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b15978: mov rbp, rsp
    rbp = v2770;

    // 0x142b15982: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142b1598a: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142b1599f: mov rax, rcx
    rax = v2792;

    // 0x142b159ba: mov r9, rcx
    r9 = v2792;

    // 0x142b159fe: mov r8, rdi
    r8 = v2925;

    // 0x142b15a17: mov rdx, rax
    rdx = v2957;

    // 0x142b15a34: or rdi, r8
    rdi = v2927;

    // 0x142b15a3b: imul rcx, rdi
    rcx = v2870;

    // 0x142b15a72: mov r11, rdi
    r11 = v3076;

    // 0x142b15a79: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142b15a8b: mov r9, rax
    r9 = v3091;

    // 0x142b15a8e: mov rsi, rax
    rsi = v3091;

    // 0x142b15a91: xor r9, r8
    r9 = v3093;

    // 0x142b15a98: mov rcx, r9
    rcx = v3106;

    // 0x142b15a9f: mov rdi, r9
    rdi = v3106;

    // 0x142b15aba: mov r9, rax
    r9 = v3091;

    // 0x142b15abd: xor r9, r8
    r9 = v3146;

    // 0x142b15ac4: mov rcx, r9
    rcx = v3157;

    // 0x142b15acb: mov r10, r9
    r10 = v3157;

    // 0x142b15adf: mov rbx, r10
    rbx = v3193;

    // 0x142b15aef: mov r10, rcx
    r10 = v3208;

    // 0x142b15b03: mov r8, rax
    r8 = v3091;

    // 0x142b15b06: xor r8, rdi
    r8 = v3228;

    // 0x142b15b0d: mov rcx, r8
    rcx = v3239;

    // 0x142b15b14: mov r9, r8
    r9 = v3239;

    // 0x142b15b28: mov r15, rbx
    r15 = v3204;

    // 0x142b15b43: mov rcx, r10
    rcx = v3215;

    // 0x142b15b56: mov r8, rax
    r8 = v3091;

    // 0x142b15b59: xor r8, rdi
    r8 = v3330;

    // 0x142b15b60: mov rcx, r8
    rcx = v3341;

    // 0x142b15b67: mov r9, r8
    r9 = v3341;

    // 0x142b15bad: mov r9, rsi
    r9 = v3097;

    // 0x142b15bb0: xor r9, r8
    r9 = v3439;

    // 0x142b15bb7: mov rcx, r9
    rcx = v3450;

    // 0x142b15bbe: mov rdi, r9
    rdi = v3450;

    // 0x142b15bd2: mov r11, rsi
    r11 = v3097;

    // 0x142b15bd5: xor r11, r10
    r11 = v3479;

    // 0x142b15bdc: mov rcx, r11
    rcx = v3490;

    // 0x142b15be3: mov rbx, r11
    rbx = v3490;

    // 0x142b15c19: mov r9, rsi
    r9 = v3097;

    // 0x142b15c1c: xor r9, rdi
    r9 = v3557;

    // 0x142b15c23: mov rcx, r9
    rcx = v3579;

    // 0x142b15c2a: mov r10, r9
    r10 = v3579;

    // 0x142b15c6c: mov r10, rsi
    r10 = v3097;

    // 0x142b15c6f: xor r10, r9
    r10 = v3679;

    // 0x142b15c76: mov rcx, r10
    rcx = v3690;

    // 0x142b15c7d: mov r11, r10
    r11 = v3690;

    // 0x142b15ca7: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142b15cb9: mov r10, rcx
    r10 = v3763;

    // 0x142b15cbc: mov rbx, rcx
    rbx = v3763;

    // 0x142b15cbf: xor r10, r9
    r10 = t1;

    // 0x142b15cc2: imul r10, r9
    r10 = t2;

    // 0x142b15cc6: mov rcx, r10
    rcx = v3778;

    // 0x142b15cc9: shr rcx, 0x3c
    rcx = t3;

    // 0x142b15ccd: mov rdx, r10
    rdx = v3778;

    // 0x142b15cd0: shr rdx, 0x20
    rdx = t4;

    // 0x142b15cd4: shr rdx, cl
    rdx = t5;

    // 0x142b15ce4: xor rdx, r10
    rdx = t6;

    // 0x142b15ce7: imul rdx, r9
    rdx = t7;

    // 0x142b15cf5: mov r9, rbx
    r9 = v3769;

    // 0x142b15cf8: xor r9, r8
    r9 = t8;

    // 0x142b15cfb: imul r9, r8
    r9 = t9;

    // 0x142b15cff: mov rcx, r9
    rcx = v3849;

    // 0x142b15d02: shr rcx, 0x3c
    rcx = t10;

    // 0x142b15d06: mov r11, r9
    r11 = v3849;

    // 0x142b15d09: shr r11, 0x20
    r11 = t11;

    // 0x142b15d0d: shr r11, cl
    r11 = t12;

    // 0x142b15d10: xor r11, r9
    r11 = t13;

    // 0x142b15d13: imul r11, r8
    r11 = t14;

    // 0x142b15d17: xor r11, rdx
    r11 = t15;

    // 0x142b15d24: xor r10, r11
    r10 = t16;

    // 0x142b15d31: mov r9, rbx
    r9 = v3769;

    // 0x142b15d3b: xor r9, r8
    r9 = t17;

    // 0x142b15d3e: imul r9, r8
    r9 = t18;

    // 0x142b15d42: mov rcx, r9
    rcx = v3927;

    // 0x142b15d45: shr rcx, 0x3c
    rcx = t19;

    // 0x142b15d49: mov r11, r9
    r11 = v3927;

    // 0x142b15d4c: shr r11, 0x20
    r11 = t20;

    // 0x142b15d50: shr r11, cl
    r11 = t21;

    // 0x142b15d53: xor r11, r9
    r11 = t22;

    // 0x142b15d56: imul r11, r8
    r11 = t23;

    // 0x142b15d5a: xor r11, rdx
    r11 = t24;

    // 0x142b15d6e: xor rcx, r11
    rcx = t25;

    // 0x142b15d71: mov rsi, r14
    rsi = v2794;

    // 0x142b15d7e: mov rax, qword ptr [rbp - 8]
    rax = v2925;

    // 0x142b15d85: or rcx, r10
    rcx = t26;

    // 0x142b15d88: sete r10b
    r10 = t27;

    // 0x142b15d96: mov r14, rbx
    r14 = v3769;

    // 0x142b15d99: xor r14, r11
    r14 = t28;

    // 0x142b15d9c: imul r14, r11
    r14 = t29;

    // 0x142b15da0: mov rcx, r14
    rcx = v4036;

    // 0x142b15da3: shr rcx, 0x3c
    rcx = t30;

    // 0x142b15da7: mov r15, r14
    r15 = v4036;

    // 0x142b15daa: shr r15, 0x20
    r15 = t31;

    // 0x142b15dae: shr r15, cl
    r15 = t32;

    // 0x142b15db1: xor r15, r14
    r15 = t33;

    // 0x142b15db4: imul r15, r11
    r15 = t34;

    // 0x142b15db8: and r10b, al
    r10 = t35;

    // 0x142b15dbb: xor r15, rdx
    r15 = t36;

    // 0x142b15dd1: sete r11b
    r11 = t37;

    // 0x142b15dd5: movzx ecx, r10b
    rcx = t38;

    // 0x142b15dd9: and r11d, ecx
    r11 = t39;

    // 0x142b15e07: or rdi, rax
    rdi = v4160;

    // 0x142b15e11: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3046;

    // 0x142b15e18: or rcx, r10
    rcx = v4142;

    // 0x142b15e23: or rcx, rax
    rcx = v4200;

    // 0x142b15e26: or rcx, qword ptr [rbp - 0x40]
    rcx = v4213;

    // 0x142b15e2d: or rcx, r11
    rcx = t40;

    // 0x142b15e3a: imul rdi, rcx
    rdi = t41;

    // 0x142b15e48: add rcx, rdi
    rcx = t42;

    // 0x142b15e4b: imul rcx, qword ptr [r12 + 0x100]
    rcx = t43;

    // 0x142b15e69: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142b15e74: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142b15e86: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142b15e8f: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142b15e9e: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142b15ea6: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x142b15eb2: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x142b15ec1: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x142b15ed0: mov rbx, qword ptr [r12 + 8]
    rbx = v2048;

    // 0x142b15ef8: mov r10, rsi
    r10 = v3994;

    // 0x142b15efe: mov rax, qword ptr [rbp - 0x50]
    rax = v2828;

    // 0x142b15f02: mov rdx, rax
    rdx = v4430;

    // 0x142b15f15: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2991;

    // 0x142b15f19: imul rdi, rsi
    rdi = v4444;

    // 0x142b15f1d: mov r13, qword ptr [rbp - 0x38]
    r13 = v2792;

    // 0x142b15f4b: imul rdx, rsi
    rdx = v4506;

    // 0x142b15f62: mov rdx, r13
    rdx = v4458;

    // 0x142b15f88: mov r14, qword ptr [rbp - 0x10]
    r14 = v3076;

    // 0x142b15f8c: imul r8, r14
    r8 = v4580;

    // 0x142b15fb0: imul rdx, qword ptr [rbp - 0x20]
    rdx = v4621;

    // 0x142b15fdb: imul rsi, qword ptr [rbp - 8]
    rsi = v4660;

    // 0x142b15fe3: mov r15, qword ptr [rbp - 0x68]
    r15 = v3097;

    // 0x142b15fe7: mov rsi, r15
    rsi = v4696;

    // 0x142b15ff8: mov rax, rsi
    rax = v4700;

    // 0x142b15ffe: mov rcx, rax
    rcx = v4711;

    // 0x142b1603b: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2807;

    // 0x142b1604c: add rbx, rdi
    rbx = t44;

    // 0x142b16056: add rax, rcx
    rax = v4716;

    // 0x142b16063: add rsi, rsi
    rsi = v4838;

    // 0x142b16070: lea rcx, [rax + rdi]
    rcx = v4853;

    // 0x142b16074: mov r9, rcx
    r9 = v4855;

    // 0x142b16077: sub rcx, rsi
    rcx = v4855;

    // 0x142b1607d: mov rbx, rax
    rbx = v4820;

    // 0x142b160e3: imul rsi, r14
    rsi = v5026;

    // 0x142b1610b: imul rdi, qword ptr [rbp - 0x20]
    rdi = v5073;

    // 0x142b16110: mov rcx, r15
    rcx = v4696;

    // 0x142b16121: mov rax, rcx
    rax = v5087;

    // 0x142b16127: mov r14, rax
    r14 = v5098;

    // 0x142b16153: mov r9, rdx
    r9 = v5139;

    // 0x142b16156: add rax, r14
    rax = v5103;

    // 0x142b16177: add rcx, rcx
    rcx = v5167;

    // 0x142b16184: lea r11, [rax + r14]
    r11 = v5182;

    // 0x142b16188: mov rdx, r11
    rdx = v5184;

    // 0x142b1618b: sub r11, rcx
    r11 = v5184;

    // 0x142b1618e: mov rcx, rax
    rcx = v5145;

    // 0x142b161e5: mov rax, r9
    rax = v5318;

    // 0x142b161ee: imul rax, qword ptr [rbp - 8]
    rax = v5336;

    // 0x142b1620e: mov r10, qword ptr [rbp - 0x28]
    r10 = v4328;

    // 0x142b16212: mov r8, r10
    r8 = v5371;

    // 0x142b16215: xor r8, rdi
    r8 = t45;

    // 0x142b16218: imul r8, rdi
    r8 = t46;

    // 0x142b1621c: mov rcx, r8
    rcx = v5382;

    // 0x142b1621f: shr rcx, 0x3c
    rcx = t47;

    // 0x142b16223: mov rsi, r8
    rsi = v5382;

    // 0x142b16226: shr rsi, 0x20
    rsi = t48;

    // 0x142b1622a: shr rsi, cl
    rsi = t49;

    // 0x142b16237: mov rdx, r10
    rdx = v5371;

    // 0x142b1623a: mov r11, r10
    r11 = v5371;

    // 0x142b1623d: xor rdx, rax
    rdx = t50;

    // 0x142b16240: imul rdx, rax
    rdx = t51;

    // 0x142b16244: mov rcx, rdx
    rcx = v5424;

    // 0x142b16247: shr rcx, 0x3c
    rcx = t52;

    // 0x142b1624b: mov r10, rdx
    r10 = v5424;

    // 0x142b1624e: shr r10, 0x20
    r10 = t53;

    // 0x142b16252: shr r10, cl
    r10 = t54;

    // 0x142b16255: xor rsi, r8
    rsi = t55;

    // 0x142b16258: imul rsi, rdi
    rsi = t56;

    // 0x142b1625c: xor r10, rdx
    r10 = t57;

    // 0x142b1625f: imul r10, rax
    r10 = t58;

    // 0x142b1626d: mov rdx, r11
    rdx = v5415;

    // 0x142b16270: xor rdx, rax
    rdx = t59;

    // 0x142b16273: imul rdx, rax
    rdx = t60;

    // 0x142b16277: mov rcx, rdx
    rcx = v5486;

    // 0x142b1627a: shr rcx, 0x3c
    rcx = t61;

    // 0x142b1627e: mov rdi, rdx
    rdi = v5486;

    // 0x142b16281: shr rdi, 0x20
    rdi = t62;

    // 0x142b16285: shr rdi, cl
    rdi = t63;

    // 0x142b16288: xor rdi, rdx
    rdi = t64;

    // 0x142b1628b: imul rdi, rax
    rdi = t65;

    // 0x142b1628f: xor rdi, rsi
    rdi = t66;

    // 0x142b1629c: mov rdx, r11
    rdx = v5415;

    // 0x142b1629f: xor rdx, rax
    rdx = t67;

    // 0x142b162a2: imul rdx, rax
    rdx = t68;

    // 0x142b162a6: mov rcx, rdx
    rcx = v5544;

    // 0x142b162a9: shr rcx, 0x3c
    rcx = t69;

    // 0x142b162ad: mov r8, rdx
    r8 = v5544;

    // 0x142b162b0: shr r8, 0x20
    r8 = t70;

    // 0x142b162b4: shr r8, cl
    r8 = t71;

    // 0x142b162c1: xor rcx, rdi
    rcx = t72;

    // 0x142b162c4: xor r8, rdx
    r8 = t73;

    // 0x142b162c7: imul r8, rax
    r8 = t74;

    // 0x142b162cb: xor r8, rsi
    r8 = t75;

    // 0x142b162d8: xor rax, r8
    rax = t76;

    // 0x142b162db: xor r10, rsi
    r10 = t77;

    // 0x142b162ec: add r8, r10
    r8 = t78;

    // 0x142b162f1: or rax, rcx
    rax = t79;

    // 0x142b162f4: sete dil
    rdi = t80;

    // 0x142b16302: mov rdx, r11
    rdx = v5415;

    // 0x142b16305: xor rdx, rax
    rdx = t81;

    // 0x142b16308: imul rdx, rax
    rdx = t82;

    // 0x142b1630c: mov rcx, rdx
    rcx = v5664;

    // 0x142b1630f: shr rcx, 0x3c
    rcx = t83;

    // 0x142b16313: mov r10, rdx
    r10 = v5664;

    // 0x142b16316: shr r10, 0x20
    r10 = t84;

    // 0x142b1631a: shr r10, cl
    r10 = t85;

    // 0x142b1631d: xor r10, rdx
    r10 = t86;

    // 0x142b16320: imul r10, rax
    r10 = t87;

    // 0x142b16324: xor r10, rsi
    r10 = t88;

    // 0x142b16339: sete al
    rax = t89;

    // 0x142b1633c: and eax, edi
    rax = t90;

    // 0x142b1633e: mov rsi, rax
    rsi = v5726;

    // 0x142b1634f: mov r11, qword ptr [rbp - 0x68]
    r11 = v3097;

    // 0x142b16353: mov rdx, r11
    rdx = v5748;

    // 0x142b16356: xor rdx, rax
    rdx = v5746;

    // 0x142b1635d: mov rcx, rdx
    rcx = v5759;

    // 0x142b16364: mov rdi, rdx
    rdi = v5759;

    // 0x142b16379: imul r8, rsi
    r8 = t91;

    // 0x142b1637d: mov rax, qword ptr [rbp - 0x10]
    rax = v3076;

    // 0x142b16395: sub rax, r8
    rax = t92;

    // 0x142b16398: imul rax, rcx
    rax = v5834;

    // 0x142b1639c: add rax, r8
    rax = t93;

    // 0x142b1639f: sub rdi, rax
    rdi = t94;

    // 0x142b163ac: add rsi, rdi
    rsi = t95;

    // 0x142b163af: mov r10, qword ptr [rbp - 0x40]
    r10 = v3421;

    // 0x142b163b7: add rsi, rax
    rsi = v5846;

    // 0x142b163c4: mov rdx, r11
    rdx = v5748;

    // 0x142b163c7: xor rdx, rax
    rdx = v5886;

    // 0x142b163ce: mov rcx, rdx
    rcx = v5897;

    // 0x142b163d5: mov r11, rdx
    r11 = v5897;

    // 0x142b163f4: sub r8, rsi
    r8 = t96;

    // 0x142b163f7: mov r12, qword ptr [rbp - 0x88]
    r12 = v4160;

    // 0x142b163fe: imul r8, r12
    r8 = v5946;

    // 0x142b16402: sub r11, rsi
    r11 = t97;

    // 0x142b16405: sub r11, r8
    r11 = t98;

    // 0x142b16412: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3769;

    // 0x142b16419: xor rdi, rdx
    rdi = t99;

    // 0x142b1641c: imul rdi, rdx
    rdi = t100;

    // 0x142b16420: mov rcx, rdi
    rcx = v5987;

    // 0x142b16423: shr rcx, 0x3c
    rcx = t101;

    // 0x142b16427: mov rax, rdi
    rax = v5987;

    // 0x142b1642a: shr rax, 0x20
    rax = t102;

    // 0x142b1642e: shr rax, cl
    rax = t103;

    // 0x142b1643b: add rcx, r11
    rcx = t104;

    // 0x142b1643e: xor rax, rdi
    rax = t105;

    // 0x142b16441: imul rax, rdx
    rax = t106;

    // 0x142b16445: xor rax, qword ptr [rbp - 0xd8]
    rax = t107;

    // 0x142b16450: mov r14, qword ptr [rbp - 0x90]
    r14 = v3809;

    // 0x142b1645b: lea rdx, [r8 + rcx]
    rdx = v5956;

    // 0x142b1645f: add rdx, rsi
    rdx = t108;

    // 0x142b16462: mov rdi, rax
    rdi = v6037;

    // 0x142b16465: sub rdi, rsi
    rdi = t109;

    // 0x142b16468: sub rdi, r8
    rdi = t110;

    // 0x142b1646b: sub rdi, rcx
    rdi = v6081;

    // 0x142b16478: sub rcx, rdx
    rcx = t111;

    // 0x142b1647b: imul rcx, qword ptr [rbp - 0x70]
    rcx = v6099;

    // 0x142b16480: sub rdi, rcx
    rdi = t112;

    // 0x142b1648d: add r11, rdi
    r11 = t113;

    // 0x142b16490: add rdx, qword ptr [rbp - 0xa8]
    rdx = t114;

    // 0x142b16497: add rdx, rcx
    rdx = t115;

    // 0x142b164a4: add rax, rdx
    rax = t116;

    // 0x142b164a7: mov rdi, rax
    rdi = v6147;

    // 0x142b164b4: mov rax, qword ptr [rbp - 0x30]
    rax = v4421;

    // 0x142b164bd: mov r8, qword ptr [rbp - 0x98]
    r8 = v4109;

    // 0x142b164c4: imul r11, r8
    r11 = t117;

    // 0x142b164ce: mov rdx, r15
    rdx = v5163;

    // 0x142b164d4: add rdi, r11
    rdi = t118;

    // 0x142b164db: add rdx, qword ptr [rbp - 0xc0]
    rdx = v4782;

    // 0x142b164ec: mov rax, qword ptr [rbp - 0xc8]
    rax = v4801;

    // 0x142b164f3: add rax, rcx
    rax = t119;

    // 0x142b164f6: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5819;

    // 0x142b164fa: or rdi, qword ptr [rbp - 8]
    rdi = t120;

    // 0x142b164fe: or rdi, r10
    rdi = v6241;

    // 0x142b16501: imul rdi, rax
    rdi = t121;

    // 0x142b16505: sub rdx, rdi
    rdx = t122;

    // 0x142b16508: add rdx, rcx
    rdx = t123;

    // 0x142b1650b: imul rdx, r12
    rdx = v6267;

    // 0x142b1650f: lea rcx, [rdi + rdx]
    rcx = t124;

    // 0x142b16513: add rdi, r13
    rdi = t125;

    // 0x142b16516: mov r10, rsi
    r10 = v6161;

    // 0x142b16519: sub r10, rdi
    r10 = t126;

    // 0x142b1651c: sub r10, rdx
    r10 = t127;

    // 0x142b1651f: sub rax, rcx
    rax = t128;

    // 0x142b16522: mov rdx, rax
    rdx = v6307;

    // 0x142b16529: mov r11, r14
    r11 = v6055;

    // 0x142b1652c: sub r10, rdx
    r10 = v6299;

    // 0x142b16539: add rdi, r10
    rdi = t129;

    // 0x142b1653c: mov r10, qword ptr [rbp - 0x38]
    r10 = v2792;

    // 0x142b16543: add r13, rcx
    r13 = t130;

    // 0x142b16546: sub rax, rdx
    rax = v6307;

    // 0x142b16549: add r13, rdx
    r13 = v6351;

    // 0x142b1654c: mov r14, qword ptr [rbp - 0x70]
    r14 = v4200;

    // 0x142b16550: imul rdi, r14
    rdi = v6333;

    // 0x142b16554: sub rax, rdi
    rax = t131;

    // 0x142b16557: add r13, rdi
    r13 = t132;

    // 0x142b16564: add rcx, r13
    rcx = t133;

    // 0x142b16567: imul rax, r8
    rax = t134;

    // 0x142b1656b: add rcx, rax
    rcx = t135;

    // 0x142b16572: mov rax, qword ptr [rbp - 0x28]
    rax = v4328;

    // 0x142b16576: sub rax, r10
    rax = t136;

    // 0x142b16579: sub rax, rsi
    rax = t137;

    // 0x142b16586: add rcx, rax
    rcx = t138;

    // 0x142b16589: mov r13, qword ptr [rbp - 0x140]
    r13 = v2978;

    // 0x142b16590: or r13, r14
    r13 = v6375;

    // 0x142b16593: mov rax, qword ptr [rbp - 0xf0]
    rax = v4142;

    // 0x142b1659a: or r13, rax
    r13 = v6460;

    // 0x142b1659d: mov rdx, qword ptr [rbp - 0x148]
    rdx = v2895;

    // 0x142b165a4: or rdx, rax
    rdx = v6467;

    // 0x142b165a7: or rdx, r8
    rdx = v6170;

    // 0x142b165aa: imul rdx, rcx
    rdx = t139;

    // 0x142b165be: add rax, rdx
    rax = t140;

    // 0x142b165c5: mov rax, qword ptr [rbp - 0xe0]
    rax = v4341;

    // 0x142b165cc: sub rax, qword ptr [rbp - 0xd0]
    rax = t141;

    // 0x142b165dd: add rcx, rax
    rcx = t142;

    // 0x142b165e0: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3397;

    // 0x142b165ee: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4369;

    // 0x142b165f5: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4302;

    // 0x142b165f9: sub rsi, rdi
    rsi = t143;

    // 0x142b165fc: or r13, r11
    r13 = v6469;

    // 0x142b165ff: mov r10, r8
    r10 = v6170;

    // 0x142b16602: or r13, r8
    r13 = t144;

    // 0x142b16605: imul rsi, r13
    rsi = t145;

    // 0x142b16609: add rsi, rdi
    rsi = t146;

    // 0x142b16610: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4315;

    // 0x142b16614: sub rsi, rdi
    rsi = t147;

    // 0x142b16617: imul rsi, r13
    rsi = t148;

    // 0x142b1661b: add rsi, rdi
    rsi = t149;

    // 0x142b16622: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3046;

    // 0x142b16629: mov rax, qword ptr [rbp - 0x100]
    rax = v4127;

    // 0x142b16642: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4173;

    // 0x142b16649: mov rsi, r8
    rsi = v6680;

    // 0x142b16653: or r11, r10
    r11 = v6581;

    // 0x142b16656: or r11, rsi
    r11 = t150;

    // 0x142b16659: imul r11, rcx
    r11 = t151;

    // 0x142b1665d: add r11, qword ptr [rbp - 0x48]
    r11 = t152;

    // 0x142b16661: mov rcx, r15
    rcx = v5163;

    // 0x142b16664: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3769;

    // 0x142b1666b: or rcx, rsi
    rcx = t153;

    // 0x142b1666e: lea rdx, [r15 + rsi]
    rdx = t154;

    // 0x142b16672: mov rax, rdx
    rax = v6730;

    // 0x142b16675: sub rdx, rcx
    rdx = t155;

    // 0x142b16682: mov r10, r15
    r10 = v5163;

    // 0x142b16688: and rax, rcx
    rax = t156;

    // 0x142b1668b: shr rsi, 0x24
    rsi = t157;

    // 0x142b16696: or r12d, esi
    r12 = t158;

    // 0x142b1669c: adc r15d, esi
    r15 = t159;

    // 0x142b1669f: and rdx, rcx
    rdx = t160;

    // 0x142b166a5: sbb r15d, r12d
    r15 = t161;

    // 0x142b166a8: shl r15, 0x24
    r15 = t162;

    // 0x142b166ac: or r15, rdx
    r15 = t163;

    // 0x142b166af: mov rax, qword ptr [rbp - 0x18]
    rax = v4356;

    // 0x142b166b3: sub rax, r15
    rax = t164;

    // 0x142b166b6: imul rax, r13
    rax = t165;

    // 0x142b166ba: add rax, r15
    rax = t166;

    // 0x142b166cb: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3097;

    // 0x142b166d6: mov rdx, rsi
    rdx = v6880;

    // 0x142b166d9: imul rdx, qword ptr [rbp - 8]
    rdx = t167;

    // 0x142b166e1: sub rcx, rdx
    rcx = t168;

    // 0x142b166e4: imul rcx, qword ptr [rbp - 0x10]
    rcx = v6902;

    // 0x142b166e9: add rcx, rdx
    rcx = t169;

    // 0x142b166ec: add rbx, rcx
    rbx = t170;

    // 0x142b166ef: sub rsi, rcx
    rsi = t171;

    // 0x142b166f2: sub r9, rcx
    r9 = t172;

    // 0x142b166f5: or r8, qword ptr [rbp - 0x40]
    r8 = v6680;

    // 0x142b166f9: imul r8, rsi
    r8 = v6930;

    // 0x142b166fd: add rbx, r8
    rbx = t173;

    // 0x142b16700: sub r9, r8
    r9 = t174;

    // 0x142b16703: sub rsi, r8
    rsi = t175;

    // 0x142b16706: imul r9, r14
    r9 = v6965;

    // 0x142b1670a: add rbx, r9
    rbx = t176;

    // 0x142b1670d: sub rsi, r9
    rsi = t177;

    // 0x142b1671a: mov rax, qword ptr [rbp - 0x108]
    rax = v4399;

    // 0x142b16721: mov r10, rax
    r10 = v7003;

    // 0x142b16724: xor r10, rdx
    r10 = v7001;

    // 0x142b1672b: mov rcx, r10
    rcx = v7014;

    // 0x142b16732: mov r9, r10
    r9 = v7014;

    // 0x142b1673c: mov r14, qword ptr [rbp - 0x98]
    r14 = v4109;

    // 0x142b16743: imul rsi, r14
    rsi = t178;

    // 0x142b16747: add rsi, rbx
    rsi = t179;

    // 0x142b1675b: mov rbx, rax
    rbx = v7003;

    // 0x142b1675e: xor rbx, r10
    rbx = v7068;

    // 0x142b16765: mov rcx, rbx
    rcx = v7079;

    // 0x142b1676c: mov rdx, rbx
    rdx = v7079;

    // 0x142b1678a: mov r15, rax
    r15 = v7003;

    // 0x142b1678d: xor r15, rbx
    r15 = v7126;

    // 0x142b16794: mov rcx, r15
    rcx = v7137;

    // 0x142b1679b: mov r10, r15
    r10 = v7137;

    // 0x142b167c6: xor rax, r9
    rax = v7193;

    // 0x142b167cd: mov rcx, rax
    rcx = v7202;

    // 0x142b167d4: mov rbx, rax
    rbx = v7202;

    // 0x142b1680b: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x142b16812: mov r8, qword ptr [rbp - 0x30]
    r8 = v6200;

    // 0x142b1681a: mov rax, qword ptr [rbp - 0x58]
    rax = v6411;

    // 0x142b16823: mov rax, qword ptr [rbp - 0x78]
    rax = v6594;

    // 0x142b1682c: mov rax, qword ptr [rbp - 0x80]
    rax = v6627;

    // 0x142b16835: mov rax, qword ptr [rbp - 0x28]
    rax = v6514;

    // 0x142b16846: mov rax, qword ptr [rbp - 0x18]
    rax = v6853;

    // 0x142b1685a: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4257;

    // 0x142b1686d: mov rcx, rdi
    rcx = v6562;

    // 0x142b16870: and rcx, 0xffffffffffffff00
    rcx = t180;

    // 0x142b16877: or r9, rcx
    r9 = t181;

    // 0x142b1687a: sub rdi, r9
    rdi = t182;

    // 0x142b1687d: imul rdi, r13
    rdi = t183;

    // 0x142b16881: add rdi, r9
    rdi = t184;

    // 0x142b1688c: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4382;

    // 0x142b16893: mov rax, qword ptr [rbp - 0x20]
    rax = v5283;

    // 0x142b16897: sub rcx, rax
    rcx = t185;

    // 0x142b1689a: imul rcx, r13
    rcx = t186;

    // 0x142b1689e: add rcx, rax
    rcx = t187;

    // 0x142b168a9: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2807;

    // 0x142b168b0: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5609;

    // 0x142b168b4: sub rdx, rsi
    rdx = t188;

    // 0x142b168c1: add rcx, rdx
    rcx = t189;

    // 0x142b168c4: add rdx, qword ptr [rbp - 0x60]
    rdx = t190;

    // 0x142b168c8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5819;

    // 0x142b168cc: imul rcx, rdi
    rcx = v7501;

    // 0x142b168d0: sub rdx, rcx
    rdx = t191;

    // 0x142b168dd: add rax, rdx
    rax = t192;

    // 0x142b168e0: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4289;

    // 0x142b168e7: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2792;

    // 0x142b168ee: add rdx, rsi
    rdx = t193;

    // 0x142b168f1: add rdx, rcx
    rdx = t194;

    // 0x142b168fe: add rcx, rdx
    rcx = t195;

    // 0x142b16901: imul rax, r14
    rax = t196;

    // 0x142b16905: add rcx, rax
    rcx = t197;

    // 0x142b1691a: mov rcx, qword ptr [rbp - 8]
    rcx = v5726;

    // 0x142b1691e: imul rax, rcx
    rax = t198;

    // 0x142b1692c: imul rdx, rcx
    rdx = t199;

    // 0x142b1693a: add rcx, rdx
    rcx = t200;

    // 0x142b1693d: imul rcx, rdi
    rcx = v7618;

    // 0x142b16941: sub rdx, rcx
    rdx = t201;

    // 0x142b1694e: add rsi, rdx
    rsi = t202;

    // 0x142b16956: sub rdx, rsi
    rdx = v7630;

    // 0x142b16963: add rdi, rdx
    rdi = t203;

    // 0x142b16966: imul rdi, qword ptr [rbp - 0x88]
    rdi = v7662;

    // 0x142b1696e: sub rdx, rdi
    rdx = t204;

    // 0x142b1697b: add r9, rdx
    r9 = t205;

    // 0x142b16986: sub rdx, r9
    rdx = v7674;

    // 0x142b16993: add r10, rdx
    r10 = t206;

    // 0x142b16996: imul r10, qword ptr [rbp - 0x70]
    r10 = v7706;

    // 0x142b1699b: sub rdx, r10
    rdx = t207;

    // 0x142b169a8: add r11, rdx
    r11 = t208;

    // 0x142b169ab: imul r11, r14
    r11 = t209;

    // 0x142b169af: add rax, rbx
    rax = t210;

    // 0x142b169b2: add rax, rcx
    rax = t211;

    // 0x142b169b5: add rax, rsi
    rax = v7748;

    // 0x142b169b8: add rax, rdi
    rax = t212;

    // 0x142b169bb: add rax, r9
    rax = v7764;

    // 0x142b169be: add rax, r10
    rax = t213;

    // 0x142b169c1: add rax, r11
    rax = t214;

    // 0x142b169ce: add rcx, rax
    rcx = t215;

    // 0x142b169d1: add rcx, r8
    rcx = t216;

    // 0x142b169db: pop rbp
    rbp = v2057;

    // 0x140401010: mov rsp, r12
    rsp = v7288;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7303;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7316;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7329;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7342;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6711;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7366;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7049;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7390;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7433;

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
    rdx = v7468;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140401020: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t217;
    *(uint8_t*)0x7fff001fee4e = t218;
    *(uint8_t*)0x7fff001fee4d = t219;
    *(uint8_t*)0x7fff001fee4c = t220;
    *(uint8_t*)0x7fff001fee4b = t221;
    *(uint8_t*)0x7fff001fee4a = t222;
    *(uint8_t*)0x7fff001fee49 = t223;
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
    *(uint8_t*)0x7fff001fee77 = t224;
    *(uint8_t*)0x7fff001fee76 = t225;
    *(uint8_t*)0x7fff001fee75 = t226;
    *(uint8_t*)0x7fff001fee74 = t227;
    *(uint8_t*)0x7fff001fee73 = t228;
    *(uint8_t*)0x7fff001fee72 = t229;
    *(uint8_t*)0x7fff001fee71 = t230;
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
    *(uint8_t*)0x7fff001fee97 = t231;
    *(uint8_t*)0x7fff001fee96 = t232;
    *(uint8_t*)0x7fff001fee95 = t233;
    *(uint8_t*)0x7fff001fee94 = t234;
    *(uint8_t*)0x7fff001fee93 = t235;
    *(uint8_t*)0x7fff001fee92 = t236;
    *(uint8_t*)0x7fff001fee91 = t237;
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
    *(uint8_t*)0x7fff001feecf = t238;
    *(uint8_t*)0x7fff001feece = t239;
    *(uint8_t*)0x7fff001feecd = t240;
    *(uint8_t*)0x7fff001feecc = t241;
    *(uint8_t*)0x7fff001feecb = t242;
    *(uint8_t*)0x7fff001feeca = t243;
    *(uint8_t*)0x7fff001feec9 = t244;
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
    *(uint8_t*)0x7fff001fee27 = t245;
    *(uint8_t*)0x7fff001fee26 = t246;
    *(uint8_t*)0x7fff001fee25 = t247;
    *(uint8_t*)0x7fff001fee24 = t248;
    *(uint8_t*)0x7fff001fee23 = t249;
    *(uint8_t*)0x7fff001fee22 = t250;
    *(uint8_t*)0x7fff001fee21 = t251;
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
    *(uint8_t*)0x7fff001fef2f = t252;
    *(uint8_t*)0x7fff001fef2e = t253;
    *(uint8_t*)0x7fff001fef2d = t254;
    *(uint8_t*)0x7fff001fef2c = t255;
    *(uint8_t*)0x7fff001fef2b = t256;
    *(uint8_t*)0x7fff001fef2a = t257;
    *(uint8_t*)0x7fff001fef29 = t258;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t259;
    *(uint8_t*)0x7fff001fef3e = t260;
    *(uint8_t*)0x7fff001fef3d = t261;
    *(uint8_t*)0x7fff001fef3c = t262;
    *(uint8_t*)0x7fff001fef3b = t263;
    *(uint8_t*)0x7fff001fef3a = t264;
    *(uint8_t*)0x7fff001fef39 = t265;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t266;
    *(uint8_t*)0x7fff001fef46 = t267;
    *(uint8_t*)0x7fff001fef45 = t268;
    *(uint8_t*)0x7fff001fef44 = t269;
    *(uint8_t*)0x7fff001fef43 = t270;
    *(uint8_t*)0x7fff001fef42 = t271;
    *(uint8_t*)0x7fff001fef41 = t272;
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
    *(uint8_t*)0x7fff001fef67 = t273;
    *(uint8_t*)0x7fff001fef66 = t274;
    *(uint8_t*)0x7fff001fef65 = t275;
    *(uint8_t*)0x7fff001fef64 = t276;
    *(uint8_t*)0x7fff001fef63 = t277;
    *(uint8_t*)0x7fff001fef62 = t278;
    *(uint8_t*)0x7fff001fef61 = t279;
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
    *(uint8_t*)0x7fff001fef97 = t280;
    *(uint8_t*)0x7fff001fef96 = t281;
    *(uint8_t*)0x7fff001fef95 = t282;
    *(uint8_t*)0x7fff001fef94 = t283;
    *(uint8_t*)0x7fff001fef93 = t284;
    *(uint8_t*)0x7fff001fef92 = t285;
    *(uint8_t*)0x7fff001fef91 = t286;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t287;
    *(uint8_t*)0x7fff001fef9e = t288;
    *(uint8_t*)0x7fff001fef9d = t289;
    *(uint8_t*)0x7fff001fef9c = t290;
    *(uint8_t*)0x7fff001fef9b = t291;
    *(uint8_t*)0x7fff001fef9a = t292;
    *(uint8_t*)0x7fff001fef99 = t293;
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
    *(uint8_t*)0x7fff001fefb7 = t294;
    *(uint8_t*)0x7fff001fefb6 = t295;
    *(uint8_t*)0x7fff001fefb5 = t296;
    *(uint8_t*)0x7fff001fefb4 = t297;
    *(uint8_t*)0x7fff001fefb3 = t298;
    *(uint8_t*)0x7fff001fefb2 = t299;
    *(uint8_t*)0x7fff001fefb1 = t300;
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

    // 0x140486934: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428ec777: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428ec788: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142b15977: push rbp
    *(uint8_t*)0x7fff001fee37 = t273;
    *(uint8_t*)0x7fff001fee36 = t274;
    *(uint8_t*)0x7fff001fee35 = t275;
    *(uint8_t*)0x7fff001fee34 = t276;
    *(uint8_t*)0x7fff001fee33 = t277;
    *(uint8_t*)0x7fff001fee32 = t278;
    *(uint8_t*)0x7fff001fee31 = t279;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b159a5: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0xff;
    *(uint8_t*)0x7fff001fed7c = 0xfe;
    *(uint8_t*)0x7fff001fed7b = 0xbf;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xc2;
    *(uint64_t*)0x7fff001fed78 = v2807;

    // 0x142b159b6: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2828;

    // 0x142b159bd: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x142b159dd: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x4a2e7aac89b7fcb5;

    // 0x142b159e4: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2895;

    // 0x142b159f7: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x4a2e7aac89b7fcb6;

    // 0x142b15a01: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2925;

    // 0x142b15a11: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x81b38e75c2c6290e;

    // 0x142b15a26: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x81b38e75c2c6290d;

    // 0x142b15a2d: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2978;

    // 0x142b15a37: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2991;

    // 0x142b15a51: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xaaef43959a1d80c9;

    // 0x142b15a58: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3046;

    // 0x142b15a6b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xaaef43959a1d80ca;

    // 0x142b15a75: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3076;

    // 0x142b15af2: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x25;
    *(uint8_t*)0x7fff001fecfe = 0xc1;
    *(uint8_t*)0x7fff001fecfd = 0x1b;
    *(uint8_t*)0x7fff001fecfc = 0x68;
    *(uint8_t*)0x7fff001fecfb = 0x8c;
    *(uint8_t*)0x7fff001fecfa = 0xb5;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3208;

    // 0x142b15b2b: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v3204;

    // 0x142b15b3c: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x3;
    *(uint8_t*)0x7fff001fed06 = 0x11;
    *(uint8_t*)0x7fff001fed05 = 0xf8;
    *(uint8_t*)0x7fff001fed04 = 0xc1;
    *(uint8_t*)0x7fff001fed03 = 0x49;
    *(uint8_t*)0x7fff001fed02 = 0xaa;
    *(uint8_t*)0x7fff001fed01 = 0x95;
    *(uint64_t*)0x7fff001fed00 = v3301;

    // 0x142b15b8b: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x4f;
    *(uint8_t*)0x7fff001fed0e = 0xe7;
    *(uint8_t*)0x7fff001fed0d = 0xae;
    *(uint8_t*)0x7fff001fed0c = 0x51;
    *(uint8_t*)0x7fff001fed0b = 0x11;
    *(uint8_t*)0x7fff001fed0a = 0x4d;
    *(uint8_t*)0x7fff001fed09 = 0x53;
    *(uint64_t*)0x7fff001fed08 = v3397;

    // 0x142b15b9f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3421;

    // 0x142b15c15: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3097;

    // 0x142b15c3e: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3537;

    // 0x142b15c4f: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2959;

    // 0x142b15ca0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x651e980dd236dbc9;

    // 0x142b15cdd: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3809;

    // 0x142b15d34: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t301;
    *(uint8_t*)0x7fff001fed96 = t302;
    *(uint8_t*)0x7fff001fed95 = t303;
    *(uint8_t*)0x7fff001fed94 = t304;
    *(uint8_t*)0x7fff001fed93 = t305;
    *(uint8_t*)0x7fff001fed92 = t306;
    *(uint8_t*)0x7fff001fed91 = t307;
    *(uint64_t*)0x7fff001fed90 = v3769;

    // 0x142b15d5d: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t308;
    *(uint8_t*)0x7fff001fed5e = t309;
    *(uint8_t*)0x7fff001fed5d = t310;
    *(uint8_t*)0x7fff001fed5c = t311;
    *(uint8_t*)0x7fff001fed5b = t312;
    *(uint8_t*)0x7fff001fed5a = t313;
    *(uint8_t*)0x7fff001fed59 = t314;
    *(uint64_t*)0x7fff001fed58 = v3834;

    // 0x142b15dc8: cmp r15, rcx
    *(bytes<0>*)<sym> = t315;

    // 0x142b15dd5: movzx ecx, r10b
    *(bytes<0>*)<sym> = t316;
    *(bytes<0>*)<sym> = t317;

    // 0x142b15dd9: and r11d, ecx
    *(bytes<0>*)<sym> = t318;

    // 0x142b15ddc: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t319;
    *(uint8_t*)0x7fff001fed9e = t320;
    *(uint8_t*)0x7fff001fed9d = t321;
    *(uint8_t*)0x7fff001fed9c = t322;
    *(uint8_t*)0x7fff001fed9b = t323;
    *(uint8_t*)0x7fff001fed9a = t324;
    *(uint8_t*)0x7fff001fed99 = t325;
    *(uint64_t*)0x7fff001fed98 = v4109;

    // 0x142b15de7: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4127;

    // 0x142b15df5: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4142;

    // 0x142b15e00: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4160;

    // 0x142b15e0a: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4173;

    // 0x142b15e1f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4200;

    // 0x142b15e54: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t326;
    *(uint8_t*)0x7fff001fed1e = t327;
    *(uint8_t*)0x7fff001fed1d = t328;
    *(uint8_t*)0x7fff001fed1c = t329;
    *(uint8_t*)0x7fff001fed1b = t330;
    *(uint8_t*)0x7fff001fed1a = t331;
    *(uint8_t*)0x7fff001fed19 = t332;
    *(uint64_t*)0x7fff001fed18 = v4257;

    // 0x142b15e6d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xc3;
    *(uint8_t*)0x7fff001fed8e = 0x55;
    *(uint8_t*)0x7fff001fed8d = 0x5a;
    *(uint8_t*)0x7fff001fed8c = 0xa0;
    *(uint8_t*)0x7fff001fed8b = 0x8f;
    *(uint8_t*)0x7fff001fed8a = 0xe9;
    *(uint8_t*)0x7fff001fed89 = 0x87;
    *(uint64_t*)0x7fff001fed88 = v4289;

    // 0x142b15e79: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t333;
    *(uint8_t*)0x7fff001fedbe = t334;
    *(uint8_t*)0x7fff001fedbd = t335;
    *(uint8_t*)0x7fff001fedbc = t336;
    *(uint8_t*)0x7fff001fedbb = t337;
    *(uint8_t*)0x7fff001fedba = t338;
    *(uint8_t*)0x7fff001fedb9 = t339;
    *(uint64_t*)0x7fff001fedb8 = v4302;

    // 0x142b15e82: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4315;

    // 0x142b15e8b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t340;
    *(uint8_t*)0x7fff001fee0e = t341;
    *(uint8_t*)0x7fff001fee0d = t342;
    *(uint8_t*)0x7fff001fee0c = t343;
    *(uint8_t*)0x7fff001fee0b = t344;
    *(uint8_t*)0x7fff001fee0a = t345;
    *(uint8_t*)0x7fff001fee09 = t346;
    *(uint64_t*)0x7fff001fee08 = v4328;

    // 0x142b15e97: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t347;
    *(uint8_t*)0x7fff001fed56 = t348;
    *(uint8_t*)0x7fff001fed55 = t349;
    *(uint8_t*)0x7fff001fed54 = t350;
    *(uint8_t*)0x7fff001fed53 = t351;
    *(uint8_t*)0x7fff001fed52 = t352;
    *(uint8_t*)0x7fff001fed51 = t353;
    *(uint64_t*)0x7fff001fed50 = v4341;

    // 0x142b15eae: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t354;
    *(uint8_t*)0x7fff001fee1e = t355;
    *(uint8_t*)0x7fff001fee1d = t356;
    *(uint8_t*)0x7fff001fee1c = t357;
    *(uint8_t*)0x7fff001fee1b = t358;
    *(uint8_t*)0x7fff001fee1a = t359;
    *(uint8_t*)0x7fff001fee19 = t360;
    *(uint64_t*)0x7fff001fee18 = v4356;

    // 0x142b15eba: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t361;
    *(uint8_t*)0x7fff001fed4e = t362;
    *(uint8_t*)0x7fff001fed4d = t363;
    *(uint8_t*)0x7fff001fed4c = t364;
    *(uint8_t*)0x7fff001fed4b = t365;
    *(uint8_t*)0x7fff001fed4a = t366;
    *(uint8_t*)0x7fff001fed49 = t367;
    *(uint64_t*)0x7fff001fed48 = v4369;

    // 0x142b15ec9: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t368;
    *(uint8_t*)0x7fff001fed16 = t369;
    *(uint8_t*)0x7fff001fed15 = t370;
    *(uint8_t*)0x7fff001fed14 = t371;
    *(uint8_t*)0x7fff001fed13 = t372;
    *(uint8_t*)0x7fff001fed12 = t373;
    *(uint8_t*)0x7fff001fed11 = t374;
    *(uint64_t*)0x7fff001fed10 = v4382;

    // 0x142b15ee3: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4399;

    // 0x142b15eea: mov dword ptr [r8 + r13], edi
    *(uint8_t*)0x7fff001fece3 = 0x65;
    *(uint8_t*)0x7fff001fece2 = 0xb6;
    *(uint8_t*)0x7fff001fece1 = 0xed;
    *(uint8_t*)0x7fff001fece0 = 0x8;
    *(uint32_t*)0x7fff001fece0 = 0x65b6ed08;

    // 0x142b15f27: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x142b16045: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x9e;
    *(uint8_t*)0x7fff001fed76 = 0x2;
    *(uint8_t*)0x7fff001fed75 = 0xf3;
    *(uint8_t*)0x7fff001fed74 = 0x7a;
    *(uint8_t*)0x7fff001fed73 = 0x39;
    *(uint8_t*)0x7fff001fed72 = 0x85;
    *(uint8_t*)0x7fff001fed71 = 0xd8;
    *(uint64_t*)0x7fff001fed70 = v4782;

    // 0x142b1604f: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t375;
    *(uint8_t*)0x7fff001fed6e = t376;
    *(uint8_t*)0x7fff001fed6d = t377;
    *(uint8_t*)0x7fff001fed6c = t378;
    *(uint8_t*)0x7fff001fed6b = t379;
    *(uint8_t*)0x7fff001fed6a = t380;
    *(uint8_t*)0x7fff001fed69 = t381;
    *(uint64_t*)0x7fff001fed68 = v4801;

    // 0x142b1609c: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b160a5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b160c1: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4421;

    // 0x142b160c8: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x88;
    *(uint8_t*)0x7fff001fed66 = 0xd9;
    *(uint8_t*)0x7fff001fed65 = 0xc3;
    *(uint8_t*)0x7fff001fed64 = 0x74;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0x1c;
    *(uint8_t*)0x7fff001fed61 = 0xa8;
    *(uint64_t*)0x7fff001fed60 = v4987;

    // 0x142b160dc: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x76;
    *(uint8_t*)0x7fff001fedee = 0x20;
    *(uint8_t*)0x7fff001feded = 0xa9;
    *(uint8_t*)0x7fff001fedec = 0xba;
    *(uint8_t*)0x7fff001fedeb = 0x90;
    *(uint8_t*)0x7fff001fedea = 0xe3;
    *(uint8_t*)0x7fff001fede9 = 0xc3;
    *(uint64_t*)0x7fff001fede8 = v5007;

    // 0x142b161b2: cmp rdx, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b161bc: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b161d0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x65;
    *(uint8_t*)0x7fff001fee12 = 0xb6;
    *(uint8_t*)0x7fff001fee11 = 0xed;
    *(uint64_t*)0x7fff001fee10 = v5283;

    // 0x142b16200: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001ff00f = 0xfe;
    *(uint8_t*)0x7fff001ff00e = 0x35;
    *(uint8_t*)0x7fff001ff00d = 0x73;
    *(uint8_t*)0x7fff001ff00c = 0x3f;
    *(uint8_t*)0x7fff001ff00b = 0x51;
    *(uint8_t*)0x7fff001ff00a = 0xdf;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v5348;

    // 0x142b162de: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t382;
    *(uint8_t*)0x7fff001fede6 = t383;
    *(uint8_t*)0x7fff001fede5 = t384;
    *(uint8_t*)0x7fff001fede4 = t385;
    *(uint8_t*)0x7fff001fede3 = t386;
    *(uint8_t*)0x7fff001fede2 = t387;
    *(uint8_t*)0x7fff001fede1 = t388;
    *(uint64_t*)0x7fff001fede0 = v5609;

    // 0x142b16331: cmp r10, rax
    *(bytes<0>*)<sym> = t389;

    // 0x142b1633c: and eax, edi
    *(bytes<0>*)<sym> = t390;

    // 0x142b16341: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t391;
    *(uint8_t*)0x7fff001fee2e = t392;
    *(uint8_t*)0x7fff001fee2d = t393;
    *(uint8_t*)0x7fff001fee2c = t394;
    *(uint8_t*)0x7fff001fee2b = t395;
    *(uint8_t*)0x7fff001fee2a = t396;
    *(uint8_t*)0x7fff001fee29 = t397;
    *(uint64_t*)0x7fff001fee28 = v5726;

    // 0x142b16387: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5819;

    // 0x142b1644c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t398;
    *(uint8_t*)0x7fff001fedd6 = t399;
    *(uint8_t*)0x7fff001fedd5 = t400;
    *(uint8_t*)0x7fff001fedd4 = t401;
    *(uint8_t*)0x7fff001fedd3 = t402;
    *(uint8_t*)0x7fff001fedd2 = t403;
    *(uint8_t*)0x7fff001fedd1 = t404;
    *(uint64_t*)0x7fff001fedd0 = v6037;

    // 0x142b164d7: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t405;
    *(uint8_t*)0x7fff001fee06 = t406;
    *(uint8_t*)0x7fff001fee05 = t407;
    *(uint8_t*)0x7fff001fee04 = t408;
    *(uint8_t*)0x7fff001fee03 = t409;
    *(uint8_t*)0x7fff001fee02 = t410;
    *(uint8_t*)0x7fff001fee01 = t411;
    *(uint64_t*)0x7fff001fee00 = v6200;

    // 0x142b1656e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t412;
    *(uint8_t*)0x7fff001fedde = t413;
    *(uint8_t*)0x7fff001feddd = t414;
    *(uint8_t*)0x7fff001feddc = t415;
    *(uint8_t*)0x7fff001feddb = t416;
    *(uint8_t*)0x7fff001fedda = t417;
    *(uint8_t*)0x7fff001fedd9 = t418;
    *(uint64_t*)0x7fff001fedd8 = v6411;

    // 0x142b165c1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t419;
    *(uint8_t*)0x7fff001fee0e = t420;
    *(uint8_t*)0x7fff001fee0d = t421;
    *(uint8_t*)0x7fff001fee0c = t422;
    *(uint8_t*)0x7fff001fee0b = t423;
    *(uint8_t*)0x7fff001fee0a = t424;
    *(uint8_t*)0x7fff001fee09 = t425;
    *(uint64_t*)0x7fff001fee08 = v6514;

    // 0x142b1660c: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t426;
    *(uint8_t*)0x7fff001fedbe = t427;
    *(uint8_t*)0x7fff001fedbd = t428;
    *(uint8_t*)0x7fff001fedbc = t429;
    *(uint8_t*)0x7fff001fedbb = t430;
    *(uint8_t*)0x7fff001fedba = t431;
    *(uint8_t*)0x7fff001fedb9 = t432;
    *(uint64_t*)0x7fff001fedb8 = v6594;

    // 0x142b1661e: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t433;
    *(uint8_t*)0x7fff001fedb6 = t434;
    *(uint8_t*)0x7fff001fedb5 = t435;
    *(uint8_t*)0x7fff001fedb4 = t436;
    *(uint8_t*)0x7fff001fedb3 = t437;
    *(uint8_t*)0x7fff001fedb2 = t438;
    *(uint8_t*)0x7fff001fedb1 = t439;
    *(uint64_t*)0x7fff001fedb0 = v6627;

    // 0x142b16696: or r12d, esi
    *(bytes<0>*)<sym> = t440;

    // 0x142b16699: cmp rax, r10
    *(bytes<0>*)<sym> = t441;

    // 0x142b1669c: adc r15d, esi
    *(bytes<0>*)<sym> = t442;

    // 0x142b166a2: cmp rax, rdx
    *(bytes<0>*)<sym> = t443;

    // 0x142b166a5: sbb r15d, r12d
    *(bytes<0>*)<sym> = t444;

    // 0x142b166bd: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t445;
    *(uint8_t*)0x7fff001fee1e = t446;
    *(uint8_t*)0x7fff001fee1d = t447;
    *(uint8_t*)0x7fff001fee1c = t448;
    *(uint8_t*)0x7fff001fee1b = t449;
    *(uint8_t*)0x7fff001fee1a = t450;
    *(uint8_t*)0x7fff001fee19 = t451;
    *(uint64_t*)0x7fff001fee18 = v6853;

    // 0x142b16816: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t452;
    *(uint8_t*)0x7fff001fee46 = t453;
    *(uint8_t*)0x7fff001fee45 = t454;
    *(uint8_t*)0x7fff001fee44 = t455;
    *(uint8_t*)0x7fff001fee43 = t456;
    *(uint8_t*)0x7fff001fee42 = t457;
    *(uint8_t*)0x7fff001fee41 = t458;
    *(uint64_t*)0x7fff001fee40 = v7290;

    // 0x142b1681e: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t459;
    *(uint8_t*)0x7fff001fee4e = t460;
    *(uint8_t*)0x7fff001fee4d = t461;
    *(uint8_t*)0x7fff001fee4c = t462;
    *(uint8_t*)0x7fff001fee4b = t463;
    *(uint8_t*)0x7fff001fee4a = t464;
    *(uint8_t*)0x7fff001fee49 = t465;
    *(uint64_t*)0x7fff001fee48 = v7303;

    // 0x142b16827: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t466;
    *(uint8_t*)0x7fff001fee76 = t467;
    *(uint8_t*)0x7fff001fee75 = t468;
    *(uint8_t*)0x7fff001fee74 = t469;
    *(uint8_t*)0x7fff001fee73 = t470;
    *(uint8_t*)0x7fff001fee72 = t471;
    *(uint8_t*)0x7fff001fee71 = t472;
    *(uint64_t*)0x7fff001fee70 = v7316;

    // 0x142b16830: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t473;
    *(uint8_t*)0x7fff001fee8e = t474;
    *(uint8_t*)0x7fff001fee8d = t475;
    *(uint8_t*)0x7fff001fee8c = t476;
    *(uint8_t*)0x7fff001fee8b = t477;
    *(uint8_t*)0x7fff001fee8a = t478;
    *(uint8_t*)0x7fff001fee89 = t479;
    *(uint64_t*)0x7fff001fee88 = v7329;

    // 0x142b16839: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t480;
    *(uint8_t*)0x7fff001fee96 = t481;
    *(uint8_t*)0x7fff001fee95 = t482;
    *(uint8_t*)0x7fff001fee94 = t483;
    *(uint8_t*)0x7fff001fee93 = t484;
    *(uint8_t*)0x7fff001fee92 = t485;
    *(uint8_t*)0x7fff001fee91 = t486;
    *(uint64_t*)0x7fff001fee90 = v7342;

    // 0x142b1683e: mov qword ptr [r12 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t487;
    *(uint8_t*)0x7fff001feece = t488;
    *(uint8_t*)0x7fff001feecd = t489;
    *(uint8_t*)0x7fff001feecc = t490;
    *(uint8_t*)0x7fff001feecb = t491;
    *(uint8_t*)0x7fff001feeca = t492;
    *(uint8_t*)0x7fff001feec9 = t493;
    *(uint64_t*)0x7fff001feec8 = v6711;

    // 0x142b1684a: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t494;
    *(uint8_t*)0x7fff001fef2e = t495;
    *(uint8_t*)0x7fff001fef2d = t496;
    *(uint8_t*)0x7fff001fef2c = t497;
    *(uint8_t*)0x7fff001fef2b = t498;
    *(uint8_t*)0x7fff001fef2a = t499;
    *(uint8_t*)0x7fff001fef29 = t500;
    *(uint64_t*)0x7fff001fef28 = v7366;

    // 0x142b16852: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t501;
    *(uint8_t*)0x7fff001fef36 = t502;
    *(uint8_t*)0x7fff001fef35 = t503;
    *(uint8_t*)0x7fff001fef34 = t504;
    *(uint8_t*)0x7fff001fef33 = t505;
    *(uint8_t*)0x7fff001fef32 = t506;
    *(uint8_t*)0x7fff001fef31 = t507;
    *(uint64_t*)0x7fff001fef30 = v7049;

    // 0x142b16861: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t508;
    *(uint8_t*)0x7fff001fef46 = t509;
    *(uint8_t*)0x7fff001fef45 = t510;
    *(uint8_t*)0x7fff001fef44 = t511;
    *(uint8_t*)0x7fff001fef43 = t512;
    *(uint8_t*)0x7fff001fef42 = t513;
    *(uint8_t*)0x7fff001fef41 = t514;
    *(uint64_t*)0x7fff001fef40 = v7390;

    // 0x142b16884: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t515;
    *(uint8_t*)0x7fff001fef66 = t516;
    *(uint8_t*)0x7fff001fef65 = t517;
    *(uint8_t*)0x7fff001fef64 = t518;
    *(uint8_t*)0x7fff001fef63 = t519;
    *(uint8_t*)0x7fff001fef62 = t520;
    *(uint8_t*)0x7fff001fef61 = t521;
    *(uint64_t*)0x7fff001fef60 = v7433;

    // 0x142b168a1: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t522;
    *(uint8_t*)0x7fff001fefb6 = t523;
    *(uint8_t*)0x7fff001fefb5 = t524;
    *(uint8_t*)0x7fff001fefb4 = t525;
    *(uint8_t*)0x7fff001fefb3 = t526;
    *(uint8_t*)0x7fff001fefb2 = t527;
    *(uint8_t*)0x7fff001fefb1 = t528;
    *(uint64_t*)0x7fff001fefb0 = v7468;

    // 0x142b16908: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t529;
    *(uint8_t*)0x7fff001fefde = t530;
    *(uint8_t*)0x7fff001fefdd = t531;
    *(uint8_t*)0x7fff001fefdc = t532;
    *(uint8_t*)0x7fff001fefdb = t533;
    *(uint8_t*)0x7fff001fefda = t534;
    *(uint8_t*)0x7fff001fefd9 = t535;
    *(uint64_t*)0x7fff001fefd8 = v7583;

    // 0x140401013: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x10;
    *(uint64_t*)0x7fff001fee38 = 0x140401018;

    // 0x140401020: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x10;
    *(uint64_t*)0x7fff001feff8 = 0x140401024;

    // 0xfe35733f51df717f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t536;
    *(uint8_t*)0xfe35733f51df717f = t536;

    // 0xfe35733f51df7181: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t537;
    *(uint8_t*)0xfe35733f51df717f = t537;

    // 0xfe35733f51df7183: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t538;
    *(uint8_t*)0xfe35733f51df717f = t538;

    // 0xfe35733f51df7185: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t539;
    *(uint8_t*)0xfe35733f51df717f = t539;

    // 0xfe35733f51df7187: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t540;
    *(uint8_t*)0xfe35733f51df717f = t540;

    // 0xfe35733f51df7189: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t541;
    *(uint8_t*)0xfe35733f51df717f = t541;

    // 0xfe35733f51df718b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t542;
    *(uint8_t*)0xfe35733f51df717f = t542;

    // 0xfe35733f51df718d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t543;
    *(uint8_t*)0xfe35733f51df717f = t543;

    // 0xfe35733f51df718f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t544;
    *(uint8_t*)0xfe35733f51df717f = t544;

    // 0xfe35733f51df7191: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t545;
    *(uint8_t*)0xfe35733f51df717f = t545;

    // 0xfe35733f51df7193: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t546;
    *(uint8_t*)0xfe35733f51df717f = t546;

    // 0xfe35733f51df7195: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t547;
    *(uint8_t*)0xfe35733f51df717f = t547;

    // 0xfe35733f51df7197: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t548;
    *(uint8_t*)0xfe35733f51df717f = t548;

    // 0xfe35733f51df7199: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t549;
    *(uint8_t*)0xfe35733f51df717f = t549;

    // 0xfe35733f51df719b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t550;
    *(uint8_t*)0xfe35733f51df717f = t550;

    // 0xfe35733f51df719d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t551;
    *(uint8_t*)0xfe35733f51df717f = t551;

    // 0xfe35733f51df719f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t552;
    *(uint8_t*)0xfe35733f51df717f = t552;

    // 0xfe35733f51df71a1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t553;
    *(uint8_t*)0xfe35733f51df717f = t553;

    // 0xfe35733f51df71a3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t554;
    *(uint8_t*)0xfe35733f51df717f = t554;

    // 0xfe35733f51df71a5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t555;
    *(uint8_t*)0xfe35733f51df717f = t555;

    // 0xfe35733f51df71a7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t556;
    *(uint8_t*)0xfe35733f51df717f = t556;

    // 0xfe35733f51df71a9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t557;
    *(uint8_t*)0xfe35733f51df717f = t557;

    // 0xfe35733f51df71ab: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t558;
    *(uint8_t*)0xfe35733f51df717f = t558;

    // 0xfe35733f51df71ad: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t559;
    *(uint8_t*)0xfe35733f51df717f = t559;

    // 0xfe35733f51df71af: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t560;
    *(uint8_t*)0xfe35733f51df717f = t560;

    // 0xfe35733f51df71b1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t561;
    *(uint8_t*)0xfe35733f51df717f = t561;

    // 0xfe35733f51df71b3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t562;
    *(uint8_t*)0xfe35733f51df717f = t562;

    // 0xfe35733f51df71b5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t563;
    *(uint8_t*)0xfe35733f51df717f = t563;

    // 0xfe35733f51df71b7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t564;
    *(uint8_t*)0xfe35733f51df717f = t564;

    // 0xfe35733f51df71b9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t565;
    *(uint8_t*)0xfe35733f51df717f = t565;

    // 0xfe35733f51df71bb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t566;
    *(uint8_t*)0xfe35733f51df717f = t566;

    // 0xfe35733f51df71bd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t567;
    *(uint8_t*)0xfe35733f51df717f = t567;

    // 0xfe35733f51df71bf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t568;
    *(uint8_t*)0xfe35733f51df717f = t568;

    // 0xfe35733f51df71c1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t569;
    *(uint8_t*)0xfe35733f51df717f = t569;

    // 0xfe35733f51df71c3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t570;
    *(uint8_t*)0xfe35733f51df717f = t570;

    // 0xfe35733f51df71c5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t571;
    *(uint8_t*)0xfe35733f51df717f = t571;

    // 0xfe35733f51df71c7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t572;
    *(uint8_t*)0xfe35733f51df717f = t572;

    // 0xfe35733f51df71c9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t573;
    *(uint8_t*)0xfe35733f51df717f = t573;

    // 0xfe35733f51df71cb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t574;
    *(uint8_t*)0xfe35733f51df717f = t574;

    // 0xfe35733f51df71cd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t575;
    *(uint8_t*)0xfe35733f51df717f = t575;

    // 0xfe35733f51df71cf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t576;
    *(uint8_t*)0xfe35733f51df717f = t576;

    // 0xfe35733f51df71d1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t577;
    *(uint8_t*)0xfe35733f51df717f = t577;

    // 0xfe35733f51df71d3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t578;
    *(uint8_t*)0xfe35733f51df717f = t578;
```
