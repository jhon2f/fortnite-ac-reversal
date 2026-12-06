# Devirtualized pseudocode — chain driver_14039e4db

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039e4db` |
| seed | `0x8d52cdf1fd6a185f` |
| insns_emulated | `3725` |
| expected_insns | `1321` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25814` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1268 |
| raw mem_writes | 6046 |
| stmts after lifting | 2788 |
| constant-only writes before fold | 1386 |
| constant-only writes after fold  | 1386 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 785 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25816
```

## CSE common sub-expressions

```
    t1 = (v4111 ^ v4109)
    t2 = (v4115 * v4109)
    t3 = (v4126 >> 0x3c)
    t4 = (v4135 >> 0x20)
    t5 = (v4137 >> (zext<64>(extract<7:0>(v4128)) & 0x3f))
    t6 = (v4144 ^ v4122)
    t7 = (v4180 * v4109)
    t8 = (v4195 ^ v4193)
    t9 = (v4199 * v4193)
   t10 = (v4210 >> 0x3c)
   t11 = (v4219 >> 0x20)
   t12 = (v4221 >> (zext<64>(extract<7:0>(v4212)) & 0x3f))
   t13 = (v4237 ^ v4235)
   t14 = (v4239 * v4235)
   t15 = (v4250 >> 0x3c)
   t16 = (v4259 >> 0x20)
   t17 = (v4261 >> (zext<64>(extract<7:0>(v4252)) & 0x3f))
   t18 = (v4228 ^ v4206)
   t19 = (v4275 * v4193)
   t20 = (v4268 ^ v4246)
   t21 = (v4286 * v4235)
   t22 = (v4191 ^ v4282)
   t23 = (v4315 + v4297)
   t24 = (v4293 ^ v4282)
   t25 = (v4332 ^ v4325)
   t26 = concat(0x0, ((v4346 == 0) ? 0x1 : 0x0))
   t27 = (v4370 ^ v4357)
   t28 = (v4372 * v4357)
   t29 = (v4383 >> 0x3c)
   t30 = (v4392 >> 0x20)
   t31 = (v4394 >> (zext<64>(extract<7:0>(v4385)) & 0x3f))
   t32 = (v4401 ^ v4379)
   t33 = (v4408 * v4357)
   t34 = (v4415 ^ v4282)
   t35 = (v4426 ^ v4419)
   t36 = concat(0x0, ((v4440 == 0) ? 0x1 : 0x0))
   t37 = (v4435 | v4341)
   t38 = concat(0x0, ((v4463 == 1) ? 0x1 : 0x0))
   t39 = (v4469 ^ v4467)
   t40 = (v4471 * v4467)
   t41 = (v4482 >> 0x3c)
   t42 = (v4491 >> 0x20)
   t43 = (v4493 >> (zext<64>(extract<7:0>(v4484)) & 0x3f))
   t44 = (v4500 ^ v4478)
   t45 = (v4507 * v4467)
   t46 = (v4514 ^ v4282)
   t47 = concat(0x0, ((v4540 == 0) ? 0x1 : 0x0))
   t48 = concat(0x0, ((v4540 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4555)
   t50 = (v4317 * v4556)
   t51 = (v4578 - v4574)
   t52 = (v4883 - v4592)
   t53 = concat(extract<63:8>(v5008), 0x0)
   t54 = (v5068 * v4995)
   t55 = (v5091 & v5076)
   t56 = (v5087 >> 0x22)
   t57 = zext<?>(v5124)
   t58 = (v5125 << 0x22)
   t59 = (v5133 | v5093)
   t60 = (v5149 ^ v5147)
   t61 = (v5151 * v5147)
   t62 = (v5162 >> 0x3c)
   t63 = (v5171 >> 0x20)
   t64 = (v5173 >> (zext<64>(extract<7:0>(v5164)) & 0x3f))
   t65 = (v5180 ^ v5158)
   t66 = (v5187 * v5147)
   t67 = (v5200 ^ v5198)
   t68 = (v5202 * v5198)
   t69 = (v5213 >> 0x3c)
   t70 = (v5222 >> 0x20)
   t71 = (v5224 >> (zext<64>(extract<7:0>(v5215)) & 0x3f))
   t72 = (v5231 ^ v5209)
   t73 = (v5238 * v5198)
   t74 = (v5194 ^ v5245)
   t75 = (v5258 ^ v5256)
   t76 = (v5260 * v5256)
   t77 = (v5271 >> 0x3c)
   t78 = (v5291 >> 0x20)
   t79 = (v5293 >> (zext<64>(extract<7:0>(v5273)) & 0x3f))
   t80 = (v5307 ^ v5249)
   t81 = (v5300 ^ v5267)
   t82 = (v5316 * v5256)
   t83 = (v5323 ^ v5245)
   t84 = (v5334 ^ v5327)
   t85 = (v5336 | v5309)
   t86 = (v5352 ^ v5350)
   t87 = (v5354 * v5350)
   t88 = (v5365 >> 0x3c)
   t89 = (v5374 >> 0x20)
   t90 = (v5376 >> (zext<64>(extract<7:0>(v5367)) & 0x3f))
   t91 = (v5383 ^ v5361)
   t92 = (v5390 * v5350)
   t93 = (v5397 ^ v5245)
   t94 = (v5408 ^ v5401)
   t95 = (v5410 | v5343)
   t96 = concat(extract<63:8>(v5417), ((v5422 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v5434)
   t98 = (v5140 ^ v5457)
   t99 = (v5459 * v5457)
  t100 = (v5470 >> 0x3c)
  t101 = (v5479 >> 0x20)
  t102 = (v5481 >> (zext<64>(extract<7:0>(v5472)) & 0x3f))
  t103 = (v5488 ^ v5466)
  t104 = (v5495 * v5457)
  t105 = (v5502 ^ v5245)
  t106 = (v5524 - v4904)
  t107 = (v5544 + v5536)
  t108 = (v5558 ^ v5554)
  t109 = (v5560 * v5554)
  t110 = (v5571 >> 0x3c)
  t111 = (v5580 >> 0x20)
  t112 = (v5582 >> (zext<64>(extract<7:0>(v5573)) & 0x3f))
  t113 = (v5598 ^ v5596)
  t114 = (v5602 * v5596)
  t115 = (v5613 >> 0x3c)
  t116 = (v5622 >> 0x20)
  t117 = (v5624 >> (zext<64>(extract<7:0>(v5615)) & 0x3f))
  t118 = (v5589 ^ v5567)
  t119 = (v5638 * v5554)
  t120 = (v5631 ^ v5609)
  t121 = (v5649 * v5596)
  t122 = (v5656 ^ v5645)
  t123 = concat(0x0, ((v5754 == 1) ? 0x1 : 0x0))
  t124 = (v5760 ^ v5758)
  t125 = (v5762 * v5758)
  t126 = (v5773 >> 0x3c)
  t127 = (v5782 >> 0x20)
  t128 = (v5784 >> (zext<64>(extract<7:0>(v5775)) & 0x3f))
  t129 = (v5791 ^ v5769)
  t130 = (v5798 * v5758)
  t131 = (v5805 ^ v5645)
  t132 = concat(0x0, ((v5838 == 1) ? 0x1 : 0x0))
  t133 = (v5844 ^ v5842)
  t134 = (v5846 * v5842)
  t135 = (v5857 >> 0x3c)
  t136 = (v5866 >> 0x20)
  t137 = (v5868 >> (zext<64>(extract<7:0>(v5859)) & 0x3f))
  t138 = (v5875 ^ v5853)
  t139 = (v5882 * v5842)
  t140 = (v5889 ^ v5645)
  t141 = concat(0x0, ((v5908 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v5914)
  t143 = (v5944 ^ v5942)
  t144 = (v5946 * v5942)
  t145 = (v5957 >> 0x3c)
  t146 = (v5966 >> 0x20)
  t147 = (v5968 >> (zext<64>(extract<7:0>(v5959)) & 0x3f))
  t148 = (v5975 ^ v5953)
  t149 = (v5982 * v5942)
  t150 = (v5989 ^ v5645)
  t151 = (v6011 - v4592)
  t152 = (v6047 + v6037)
  t153 = (v6658 - v6660)
  t154 = (v6702 + v6694)
  t155 = (v6660 + v4928)
  t156 = (v6744 + v6736)
  t157 = (v6880 * v6872)
  t158 = -(v6886)
  t159 = (v6872 - v6981)
  t160 = (v4941 * v6961)
  t161 = (v6997 - v6886)
  t162 = zext<?>(v7145)
  t163 = zext<?>(v7148)
  t164 = zext<?>(v7156)
  t165 = zext<?>(v7159)
  t166 = zext<?>(v7189)
  t167 = (v7199 * v7206)
  t168 = zext<?>(v7212)
  t169 = (v7220 * v7206)
  t170 = (v7233 * v7231)
  t171 = (v7235 + v7208)
  t172 = zext<?>(v7258)
  t173 = zext<?>(v7263)
  t174 = zext<?>(v7271)
  t175 = zext<?>(v7280)
  t176 = zext<?>(v7285)
  t177 = (v7294 >> 0x16)
  t178 = (v7303 >> 0x16)
  t179 = zext<?>(v7312)
  t180 = (v7320 - v7261)
  t181 = (v7322 * v7378)
  t182 = (v7385 + v7261)
  t183 = zext<?>(v7410)
  t184 = zext<?>(v7415)
  t185 = zext<?>(v7423)
  t186 = zext<?>(v7431)
  t187 = (v7439 >> 0x17)
  t188 = zext<?>(v7448)
  t189 = zext<?>(v7451)
  t190 = (v7459 >> 0x17)
  t191 = zext<?>(v7468)
  t192 = concat(0x0, (((~(v7486) & ~(v7490)) == 1) ? 0x1 : 0x0))
  t193 = concat(0x0, (((~(v7503) & ~(v7507)) == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v7518)
  t195 = zext<?>(v7531)
  t196 = zext<?>(v7539)
  t197 = zext<?>(v7548)
  t198 = zext<?>(v7557)
  t199 = (v7549 << 0x17)
  t200 = (v7432 | v7572)
  t201 = (v7261 >> 0x2d)
  t202 = (v7595 >> 0x2d)
  t203 = zext<?>(v7604)
  t204 = (v7586 >> 0x2e)
  t205 = (v7630 >> 0x2e)
  t206 = concat(0x0, (((~(v7648) & ~(v7652)) == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v7673)
  t208 = concat(0x0, ((v7694 == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v7698)
  t210 = zext<?>(v7706)
  t211 = concat(0x0, (((~(v7723) & ~(v7727)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v7772)
  t213 = zext<?>(v7775)
  t214 = zext<?>(v7784)
  t215 = concat(0x0, ((v7805 == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v7809)
  t217 = zext<?>(v7817)
  t218 = zext<?>(v7825)
  t219 = zext<?>(v7834)
  t220 = zext<?>(v7843)
  t221 = zext<?>(v7852)
  t222 = (v7579 & v7861)
  t223 = (v7853 << 0x2e)
  t224 = (v7863 | v7870)
  t225 = (v7227 * v7884)
  t226 = (v7892 - v7877)
  t227 = (v7904 * v7894)
  t228 = (v7910 * v7902)
  t229 = (v7906 + v7886)
  t230 = (v7912 + v7886)
  t231 = (v7994 & v8006)
  t232 = (v8022 >> 0x21)
  t233 = zext<?>(v8042)
  t234 = zext<?>(v8058)
  t235 = zext<?>(v8082)
  t236 = (v8083 << 0x21)
  t237 = (v8105 - v8098)
  t238 = (v8107 * v7378)
  t239 = (v8115 + v8098)
  t240 = (v8204 * v8202)
  t241 = (v8206 - v8098)
  t242 = (v8218 * v8220)
  t243 = (v8098 + v8222)
  t244 = (v8024 - v8226)
  t245 = (v8210 - v8283)
  t246 = (v8318 & v8316)
  t247 = (v8327 | v8320)
  t248 = (v8336 - v8338)
  t249 = (v8370 * v8368)
  t250 = (v8376 * v8316)
  t251 = (v8387 * v8316)
  t252 = (v8404 * v8316)
  t253 = (v8316 - v8329)
  t254 = (v8429 * v8421)
  t255 = (v8372 - v8431)
  t256 = (v8431 + v8329)
  t257 = (v8421 - v8460)
  t258 = (v8491 - v8354)
  t259 = (v8518 * v8220)
  t260 = (v8526 + v8530)
  t261 = (v8549 + v8557)
  t262 = (v8609 * v8594)
  t263 = (v8687 - v8226)
  t264 = (v8723 + v8715)
  t265 = (v8383 - v8460)
  t266 = (v8741 - v8460)
  t267 = (v8406 - v8460)
  t268 = (v8733 - v8759)
  t269 = (v8743 - v8759)
  t270 = (v8751 - v8759)
  t271 = (v8796 - v8354)
  t272 = (v8814 + v8806)
  t273 = (v8855 - v8354)
  t274 = (v8900 + v8881)
  t275 = (v8925 - v8354)
  t276 = (v8967 + v8959)
  t277 = (v9007 + v9015)
  t278 = (v9036 * v9044)
  t279 = (v9044 * v9061)
  t280 = (v9061 + v9067)
  t281 = (v9100 + v9015)
  t282 = (v9242 + v9252)
  t283 = (v9244 - v9252)
  t284 = (v9403 - v9411)
  t285 = -(v9425)
  t286 = (v8354 + v4928)
  t287 = (v9506 + v9498)
  t288 = (v9063 + v2792)
  t289 = (v9583 + v9575)
  t290 = (v9585 + v6771)
  t291 = (v9769 * v9767)
  t292 = (v9775 >> 0x20)
  t293 = (v9784 >> 0x3c)
  t294 = (v9777 >> (zext<64>(extract<7:0>(v9786)) & 0x3f))
  t295 = (v9793 ^ v9771)
  t296 = (v9802 * v9767)
  t297 = (v9809 ^ v9763)
  t298 = (v9765 << 0x30)
  t299 = (v9820 | v9659)
  t300 = (v9834 * v9813)
  t301 = -(v9836)
  t302 = (v9852 * v9813)
  t303 = (v9858 ^ v9763)
  t304 = (v9860 ^ v9854)
  t305 = (v9874 * v9813)
  t306 = (v9880 - v9876)
  t307 = extract<63:56>(v2048)
  t308 = extract<55:48>(v2048)
  t309 = extract<47:40>(v2048)
  t310 = extract<39:32>(v2048)
  t311 = extract<31:24>(v2048)
  t312 = extract<23:16>(v2048)
  t313 = extract<15:8>(v2048)
  t314 = extract<63:56>(v2050)
  t315 = extract<55:48>(v2050)
  t316 = extract<47:40>(v2050)
  t317 = extract<39:32>(v2050)
  t318 = extract<31:24>(v2050)
  t319 = extract<23:16>(v2050)
  t320 = extract<15:8>(v2050)
  t321 = extract<63:56>(v2054)
  t322 = extract<55:48>(v2054)
  t323 = extract<47:40>(v2054)
  t324 = extract<39:32>(v2054)
  t325 = extract<31:24>(v2054)
  t326 = extract<23:16>(v2054)
  t327 = extract<15:8>(v2054)
  t328 = extract<63:56>(v2058)
  t329 = extract<55:48>(v2058)
  t330 = extract<47:40>(v2058)
  t331 = extract<39:32>(v2058)
  t332 = extract<31:24>(v2058)
  t333 = extract<23:16>(v2058)
  t334 = extract<15:8>(v2058)
  t335 = extract<63:56>(v2056)
  t336 = extract<55:48>(v2056)
  t337 = extract<47:40>(v2056)
  t338 = extract<39:32>(v2056)
  t339 = extract<31:24>(v2056)
  t340 = extract<23:16>(v2056)
  t341 = extract<15:8>(v2056)
  t342 = extract<63:56>(v2051)
  t343 = extract<55:48>(v2051)
  t344 = extract<47:40>(v2051)
  t345 = extract<39:32>(v2051)
  t346 = extract<31:24>(v2051)
  t347 = extract<23:16>(v2051)
  t348 = extract<15:8>(v2051)
  t349 = extract<63:56>(v2053)
  t350 = extract<55:48>(v2053)
  t351 = extract<47:40>(v2053)
  t352 = extract<39:32>(v2053)
  t353 = extract<31:24>(v2053)
  t354 = extract<23:16>(v2053)
  t355 = extract<15:8>(v2053)
  t356 = extract<63:56>(v2055)
  t357 = extract<55:48>(v2055)
  t358 = extract<47:40>(v2055)
  t359 = extract<39:32>(v2055)
  t360 = extract<31:24>(v2055)
  t361 = extract<23:16>(v2055)
  t362 = extract<15:8>(v2055)
  t363 = extract<63:56>(v2057)
  t364 = extract<55:48>(v2057)
  t365 = extract<47:40>(v2057)
  t366 = extract<39:32>(v2057)
  t367 = extract<31:24>(v2057)
  t368 = extract<23:16>(v2057)
  t369 = extract<15:8>(v2057)
  t370 = extract<63:56>(v2403)
  t371 = extract<55:48>(v2403)
  t372 = extract<47:40>(v2403)
  t373 = extract<39:32>(v2403)
  t374 = extract<31:24>(v2403)
  t375 = extract<23:16>(v2403)
  t376 = extract<15:8>(v2403)
  t377 = extract<63:56>(v2059)
  t378 = extract<55:48>(v2059)
  t379 = extract<47:40>(v2059)
  t380 = extract<39:32>(v2059)
  t381 = extract<31:24>(v2059)
  t382 = extract<23:16>(v2059)
  t383 = extract<15:8>(v2059)
  t384 = extract<63:56>(v2049)
  t385 = extract<55:48>(v2049)
  t386 = extract<47:40>(v2049)
  t387 = extract<39:32>(v2049)
  t388 = extract<31:24>(v2049)
  t389 = extract<23:16>(v2049)
  t390 = extract<15:8>(v2049)
  t391 = extract<63:56>(v4297)
  t392 = extract<55:48>(v4297)
  t393 = extract<47:40>(v4297)
  t394 = extract<39:32>(v4297)
  t395 = extract<31:24>(v4297)
  t396 = extract<23:16>(v4297)
  t397 = extract<15:8>(v4297)
  t398 = ((v4346 == 0) ? 0x1 : 0x0)
  t399 = extract<31:0>(v4348)
  t400 = extract<63:56>(v4197)
  t401 = extract<55:48>(v4197)
  t402 = extract<47:40>(v4197)
  t403 = extract<39:32>(v4197)
  t404 = extract<31:24>(v4197)
  t405 = extract<23:16>(v4197)
  t406 = extract<15:8>(v4197)
  t407 = ((v4440 == 0) ? 0x1 : 0x0)
  t408 = extract<31:0>(v4442)
  t409 = (v4518 - v4525)
  t410 = ((v4540 == 0) ? 0x1 : 0x0)
  t411 = extract<31:0>(v4542)
  t412 = (extract<31:0>(v4553) & extract<31:0>(v4465))
  t413 = extract<63:56>(v4556)
  t414 = extract<55:48>(v4556)
  t415 = extract<47:40>(v4556)
  t416 = extract<39:32>(v4556)
  t417 = extract<31:24>(v4555)
  t418 = extract<23:16>(v4555)
  t419 = extract<15:8>(v4555)
  t420 = extract<63:56>(v4885)
  t421 = extract<55:48>(v4885)
  t422 = extract<47:40>(v4885)
  t423 = extract<39:32>(v4885)
  t424 = extract<31:24>(v4885)
  t425 = extract<23:16>(v4885)
  t426 = extract<15:8>(v4885)
  t427 = extract<63:56>(v4592)
  t428 = extract<55:48>(v4592)
  t429 = extract<47:40>(v4592)
  t430 = extract<39:32>(v4592)
  t431 = extract<31:24>(v4592)
  t432 = extract<23:16>(v4592)
  t433 = extract<15:8>(v4592)
  t434 = extract<63:56>(v4943)
  t435 = extract<55:48>(v4943)
  t436 = extract<47:40>(v4943)
  t437 = extract<39:32>(v4943)
  t438 = extract<31:24>(v4943)
  t439 = extract<23:16>(v4943)
  t440 = extract<15:8>(v4943)
  t441 = extract<63:56>(v4956)
  t442 = extract<55:48>(v4956)
  t443 = extract<47:40>(v4956)
  t444 = extract<39:32>(v4956)
  t445 = extract<31:24>(v4956)
  t446 = extract<23:16>(v4956)
  t447 = extract<15:8>(v4956)
  t448 = extract<63:56>(v4969)
  t449 = extract<55:48>(v4969)
  t450 = extract<47:40>(v4969)
  t451 = extract<39:32>(v4969)
  t452 = extract<31:24>(v4969)
  t453 = extract<23:16>(v4969)
  t454 = extract<15:8>(v4969)
  t455 = extract<63:56>(v4982)
  t456 = extract<55:48>(v4982)
  t457 = extract<47:40>(v4982)
  t458 = extract<39:32>(v4982)
  t459 = extract<31:24>(v4982)
  t460 = extract<23:16>(v4982)
  t461 = extract<15:8>(v4982)
  t462 = extract<63:56>(v4995)
  t463 = extract<55:48>(v4995)
  t464 = extract<47:40>(v4995)
  t465 = extract<39:32>(v4995)
  t466 = extract<31:24>(v4995)
  t467 = extract<23:16>(v4995)
  t468 = extract<15:8>(v4995)
  t469 = extract<63:56>(v5008)
  t470 = extract<55:48>(v5008)
  t471 = extract<47:40>(v5008)
  t472 = extract<39:32>(v5008)
  t473 = extract<31:24>(v5008)
  t474 = extract<23:16>(v5008)
  t475 = extract<15:8>(v5008)
  t476 = (extract<31:0>(v5109) + zext<?>(v5118))
  t477 = ((v5422 == 1) ? 0x1 : 0x0)
  t478 = zext<?>(v5433)
  t479 = extract<63:56>(v5506)
  t480 = extract<55:48>(v5506)
  t481 = extract<47:40>(v5506)
  t482 = extract<39:32>(v5506)
  t483 = extract<31:24>(v5506)
  t484 = extract<23:16>(v5506)
  t485 = extract<15:8>(v5506)
  t486 = (v5732 - v5739)
  t487 = (v5816 - v5823)
  t488 = (v5893 - v5900)
  t489 = (extract<31:0>(v5912) & extract<31:0>(v5840))
  t490 = extract<63:56>(v5993)
  t491 = extract<55:48>(v5993)
  t492 = extract<47:40>(v5993)
  t493 = extract<39:32>(v5993)
  t494 = extract<31:24>(v5993)
  t495 = extract<23:16>(v5993)
  t496 = extract<15:8>(v5993)
  t497 = extract<63:56>(v6771)
  t498 = extract<55:48>(v6771)
  t499 = extract<47:40>(v6771)
  t500 = extract<39:32>(v6771)
  t501 = extract<31:24>(v6771)
  t502 = extract<23:16>(v6771)
  t503 = extract<15:8>(v6771)
  t504 = (v7145 | extract<31:0>(v4442))
  t505 = (v7156 | v7148)
  t506 = (0x5b & v7159)
  t507 = (v7189 & 0x1)
  t508 = extract<63:56>(v7239)
  t509 = extract<55:48>(v7239)
  t510 = extract<47:40>(v7239)
  t511 = extract<39:32>(v7239)
  t512 = extract<31:24>(v7239)
  t513 = extract<23:16>(v7239)
  t514 = extract<15:8>(v7239)
  t515 = extract<31:0>(v7206)
  t516 = (v7258 & extract<31:0>(v7261))
  t517 = (v7263 + v7263)
  t518 = extract<31:0>((v7206 + v7261))
  t519 = (v7280 - v7271)
  t520 = (extract<31:0>(v7305) & extract<31:0>(v7296))
  t521 = extract<63:56>(v7389)
  t522 = extract<55:48>(v7389)
  t523 = extract<47:40>(v7389)
  t524 = extract<39:32>(v7389)
  t525 = extract<31:24>(v7389)
  t526 = extract<23:16>(v7389)
  t527 = extract<15:8>(v7389)
  t528 = extract<31:0>(v7408)
  t529 = (v7410 & 0x7fffff)
  t530 = (v7280 & 0x7fffff)
  t531 = (v7285 & 0x7fffff)
  t532 = extract<31:0>(v7441)
  t533 = (v7448 & 0x7fffff)
  t534 = (extract<31:0>(v7441) + extract<31:0>(v7461))
  t535 = (v7415 - v7423)
  t536 = (v7431 - v7423)
  t537 = extract<31:0>(v7509)
  t538 = (v7468 + extract<31:0>(v7492))
  t539 = (v7518 & 0x7fffff)
  t540 = (v7518 - v7312)
  t541 = (v7539 - extract<31:0>(v7509))
  t542 = (0x7fffff & v7548)
  t543 = extract<31:24>(v7557)
  t544 = extract<23:16>(v7557)
  t545 = extract<15:8>(v7557)
  t546 = extract<7:0>(v7557)
  t547 = (extract<31:0>(v7597) & extract<31:0>(v7588))
  t548 = extract<63:56>(v7612)
  t549 = extract<55:48>(v7612)
  t550 = extract<47:40>(v7612)
  t551 = extract<39:32>(v7612)
  t552 = extract<31:24>(v7612)
  t553 = extract<23:16>(v7612)
  t554 = extract<15:8>(v7612)
  t555 = (v7451 - v7531)
  t556 = (extract<31:0>(v7461) + extract<31:0>(v7492))
  t557 = (v7673 & 0x7fffff)
  t558 = (extract<31:0>(v7696) & extract<31:0>(v7492))
  t559 = (v7698 | extract<31:0>(v7654))
  t560 = (v7557 - v7531)
  t561 = extract<63:56>(v7731)
  t562 = extract<55:48>(v7731)
  t563 = extract<47:40>(v7731)
  t564 = extract<39:32>(v7731)
  t565 = extract<31:24>(v7731)
  t566 = extract<23:16>(v7731)
  t567 = extract<15:8>(v7731)
  t568 = extract<63:56>(v7137)
  t569 = extract<55:48>(v7137)
  t570 = extract<47:40>(v7137)
  t571 = extract<39:32>(v7137)
  t572 = extract<31:24>(v7137)
  t573 = extract<23:16>(v7137)
  t574 = extract<15:8>(v7137)
  t575 = extract<63:56>(v7755)
  t576 = extract<55:48>(v7755)
  t577 = extract<47:40>(v7755)
  t578 = extract<39:32>(v7755)
  t579 = extract<31:24>(v7755)
  t580 = extract<23:16>(v7755)
  t581 = extract<15:8>(v7755)
  t582 = (v7312 + v7772)
  t583 = -(v7775)
  t584 = (v7784 & 0x7fffff)
  t585 = (extract<31:0>(v7807) & v7772)
  t586 = (v7809 | extract<31:0>(v7770))
  t587 = (v7817 + v7604)
  t588 = (extract<31:0>(v7632) + extract<31:0>(v7612))
  t589 = (v7834 + v7706)
  t590 = (v7843 - v7825)
  t591 = extract<63:56>(v7958)
  t592 = extract<55:48>(v7958)
  t593 = extract<47:40>(v7958)
  t594 = extract<39:32>(v7958)
  t595 = extract<31:24>(v7958)
  t596 = extract<23:16>(v7958)
  t597 = extract<15:8>(v7958)
  t598 = extract<31:0>(v8026)
  t599 = (extract<31:0>(v8026) + zext<?>(v8052))
  t600 = (v8058 - (v8042 + zext<?>(v8076)))
  t601 = extract<63:56>(v8119)
  t602 = extract<55:48>(v8119)
  t603 = extract<47:40>(v8119)
  t604 = extract<39:32>(v8119)
  t605 = extract<31:24>(v8119)
  t606 = extract<23:16>(v8119)
  t607 = extract<15:8>(v8119)
  t608 = extract<63:56>(v8226)
  t609 = extract<55:48>(v8226)
  t610 = extract<47:40>(v8226)
  t611 = extract<39:32>(v8226)
  t612 = extract<31:24>(v8226)
  t613 = extract<23:16>(v8226)
  t614 = extract<15:8>(v8226)
  t615 = extract<63:56>(v8245)
  t616 = extract<55:48>(v8245)
  t617 = extract<47:40>(v8245)
  t618 = extract<39:32>(v8245)
  t619 = extract<31:24>(v8245)
  t620 = extract<23:16>(v8245)
  t621 = extract<15:8>(v8245)
  t622 = extract<63:56>(v8389)
  t623 = extract<55:48>(v8389)
  t624 = extract<47:40>(v8389)
  t625 = extract<39:32>(v8389)
  t626 = extract<31:24>(v8389)
  t627 = extract<23:16>(v8389)
  t628 = extract<15:8>(v8389)
  t629 = extract<63:56>(v8329)
  t630 = extract<55:48>(v8329)
  t631 = extract<47:40>(v8329)
  t632 = extract<39:32>(v8329)
  t633 = extract<31:24>(v8329)
  t634 = extract<23:16>(v8329)
  t635 = extract<15:8>(v8329)
  t636 = extract<63:56>(v8447)
  t637 = extract<55:48>(v8447)
  t638 = extract<47:40>(v8447)
  t639 = extract<39:32>(v8447)
  t640 = extract<31:24>(v8447)
  t641 = extract<23:16>(v8447)
  t642 = extract<15:8>(v8447)
  t643 = extract<63:56>(v8493)
  t644 = extract<55:48>(v8493)
  t645 = extract<47:40>(v8493)
  t646 = extract<39:32>(v8493)
  t647 = extract<31:24>(v8493)
  t648 = extract<23:16>(v8493)
  t649 = extract<15:8>(v8493)
  t650 = extract<63:56>(v8617)
  t651 = extract<55:48>(v8617)
  t652 = extract<47:40>(v8617)
  t653 = extract<39:32>(v8617)
  t654 = extract<31:24>(v8617)
  t655 = extract<23:16>(v8617)
  t656 = extract<15:8>(v8617)
  t657 = extract<63:56>(v8651)
  t658 = extract<55:48>(v8651)
  t659 = extract<47:40>(v8651)
  t660 = extract<39:32>(v8651)
  t661 = extract<31:24>(v8651)
  t662 = extract<23:16>(v8651)
  t663 = extract<15:8>(v8651)
  t664 = extract<63:56>(v8769)
  t665 = extract<55:48>(v8769)
  t666 = extract<47:40>(v8769)
  t667 = extract<39:32>(v8769)
  t668 = extract<31:24>(v8769)
  t669 = extract<23:16>(v8769)
  t670 = extract<15:8>(v8769)
  t671 = extract<63:56>(v9046)
  t672 = extract<55:48>(v9046)
  t673 = extract<47:40>(v9046)
  t674 = extract<39:32>(v9046)
  t675 = extract<31:24>(v9046)
  t676 = extract<23:16>(v9046)
  t677 = extract<15:8>(v9046)
  t678 = extract<63:56>(v9274)
  t679 = extract<55:48>(v9274)
  t680 = extract<47:40>(v9274)
  t681 = extract<39:32>(v9274)
  t682 = extract<31:24>(v9274)
  t683 = extract<23:16>(v9274)
  t684 = extract<15:8>(v9274)
  t685 = extract<63:56>(v9329)
  t686 = extract<55:48>(v9329)
  t687 = extract<47:40>(v9329)
  t688 = extract<39:32>(v9329)
  t689 = extract<31:24>(v9329)
  t690 = extract<23:16>(v9329)
  t691 = extract<15:8>(v9329)
  t692 = extract<63:56>(v9380)
  t693 = extract<55:48>(v9380)
  t694 = extract<47:40>(v9380)
  t695 = extract<39:32>(v9380)
  t696 = extract<31:24>(v9380)
  t697 = extract<23:16>(v9380)
  t698 = extract<15:8>(v9380)
  t699 = extract<63:56>(v9455)
  t700 = extract<55:48>(v9455)
  t701 = extract<47:40>(v9455)
  t702 = extract<39:32>(v9455)
  t703 = extract<31:24>(v9455)
  t704 = extract<23:16>(v9455)
  t705 = extract<15:8>(v9455)
  t706 = extract<63:56>(v9516)
  t707 = extract<55:48>(v9516)
  t708 = extract<47:40>(v9516)
  t709 = extract<39:32>(v9516)
  t710 = extract<31:24>(v9516)
  t711 = extract<23:16>(v9516)
  t712 = extract<15:8>(v9516)
  t713 = extract<63:56>(v9641)
  t714 = extract<55:48>(v9641)
  t715 = extract<47:40>(v9641)
  t716 = extract<39:32>(v9641)
  t717 = extract<31:24>(v9641)
  t718 = extract<23:16>(v9641)
  t719 = extract<15:8>(v9641)
  t720 = extract<63:56>(v9649)
  t721 = extract<55:48>(v9649)
  t722 = extract<47:40>(v9649)
  t723 = extract<39:32>(v9649)
  t724 = extract<31:24>(v9649)
  t725 = extract<23:16>(v9649)
  t726 = extract<15:8>(v9649)
  t727 = extract<63:56>(v9681)
  t728 = extract<55:48>(v9681)
  t729 = extract<47:40>(v9681)
  t730 = extract<39:32>(v9681)
  t731 = extract<31:24>(v9681)
  t732 = extract<23:16>(v9681)
  t733 = extract<15:8>(v9681)
  t734 = extract<63:56>(v9679)
  t735 = extract<55:48>(v9679)
  t736 = extract<47:40>(v9679)
  t737 = extract<39:32>(v9679)
  t738 = extract<31:24>(v9679)
  t739 = extract<23:16>(v9679)
  t740 = extract<15:8>(v9679)
  t741 = extract<7:0>(v9827)
  t742 = (0x2 * extract<7:0>(v9827))
  t743 = (0x3 * extract<7:0>(v9827))
  t744 = (0x4 * extract<7:0>(v9827))
  t745 = (0x5 * extract<7:0>(v9827))
  t746 = (0x6 * extract<7:0>(v9827))
  t747 = (0x7 * extract<7:0>(v9827))
  t748 = (0x8 * extract<7:0>(v9827))
  t749 = (0x9 * extract<7:0>(v9827))
  t750 = (0xa * extract<7:0>(v9827))
  t751 = (0xb * extract<7:0>(v9827))
  t752 = (0xc * extract<7:0>(v9827))
  t753 = (0xd * extract<7:0>(v9827))
  t754 = (0xe * extract<7:0>(v9827))
  t755 = (0xf * extract<7:0>(v9827))
  t756 = (0x10 * extract<7:0>(v9827))
  t757 = (0x11 * extract<7:0>(v9827))
  t758 = (0x12 * extract<7:0>(v9827))
  t759 = (0x13 * extract<7:0>(v9827))
  t760 = (0x14 * extract<7:0>(v9827))
  t761 = (0x15 * extract<7:0>(v9827))
  t762 = (0x16 * extract<7:0>(v9827))
  t763 = (0x17 * extract<7:0>(v9827))
  t764 = (0x18 * extract<7:0>(v9827))
  t765 = (0x19 * extract<7:0>(v9827))
  t766 = (0x1a * extract<7:0>(v9827))
  t767 = (0x1b * extract<7:0>(v9827))
  t768 = (0x1c * extract<7:0>(v9827))
  t769 = (0x1d * extract<7:0>(v9827))
  t770 = (0x1e * extract<7:0>(v9827))
  t771 = (0x1f * extract<7:0>(v9827))
  t772 = (0x20 * extract<7:0>(v9827))
  t773 = (0x21 * extract<7:0>(v9827))
  t774 = (0x22 * extract<7:0>(v9827))
  t775 = (0x23 * extract<7:0>(v9827))
  t776 = (0x24 * extract<7:0>(v9827))
  t777 = (0x25 * extract<7:0>(v9827))
  t778 = (0x26 * extract<7:0>(v9827))
  t779 = (0x27 * extract<7:0>(v9827))
  t780 = (0x28 * extract<7:0>(v9827))
  t781 = (0x29 * extract<7:0>(v9827))
  t782 = (0x2a * extract<7:0>(v9827))
  t783 = (0x2b * extract<7:0>(v9827))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141eb2a79: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412e1ae5: mov rbp, rsp
    rbp = v2770;

    // 0x1412e1aef: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x1412e1af7: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1412e1b03: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1412e1b18: mov r14, rax
    r14 = v2811;

    // 0x1412e1b4c: add rcx, rdx
    rcx = v2849;

    // 0x1412e1b59: mov rsi, rcx
    rsi = v2859;

    // 0x1412e1b5c: mov rbx, rcx
    rbx = v2859;

    // 0x1412e1b5f: xor rsi, rdx
    rsi = v2867;

    // 0x1412e1b66: mov rcx, rsi
    rcx = v2880;

    // 0x1412e1b6d: mov rdi, rsi
    rdi = v2880;

    // 0x1412e1b8f: mov rsi, rbx
    rsi = v2871;

    // 0x1412e1b92: xor rsi, rdx
    rsi = v2922;

    // 0x1412e1b99: mov rcx, rsi
    rcx = v2933;

    // 0x1412e1ba0: mov r9, rsi
    r9 = v2933;

    // 0x1412e1ba7: shr r9, cl
    r9 = v2948;

    // 0x1412e1bcb: mov rsi, rbx
    rsi = v2871;

    // 0x1412e1bce: xor rsi, r9
    rsi = v2989;

    // 0x1412e1bd5: mov rcx, rsi
    rcx = v3000;

    // 0x1412e1bdc: mov r10, rsi
    r10 = v3000;

    // 0x1412e1be6: mov rdx, rax
    rdx = v2909;

    // 0x1412e1c2b: mov r9, rbx
    r9 = v2871;

    // 0x1412e1c2e: xor r9, r8
    r9 = v3101;

    // 0x1412e1c35: mov rcx, r9
    rcx = v3112;

    // 0x1412e1c3c: mov r10, r9
    r10 = v3112;

    // 0x1412e1c63: mov r10, rdi
    r10 = v3176;

    // 0x1412e1cc9: mov rcx, r9
    rcx = v3259;

    // 0x1412e1ce3: mov r9, rcx
    r9 = v3287;

    // 0x1412e1cf0: lea r10, [rcx + rbx]
    r10 = v3287;

    // 0x1412e1cfb: mov r8, rbx
    r8 = v2871;

    // 0x1412e1d19: mov rbx, r8
    rbx = v3370;

    // 0x1412e1d23: mov rcx, rbx
    rcx = v3388;

    // 0x1412e1d2a: mov r9, rbx
    r9 = v3388;

    // 0x1412e1d45: mov r14, r8
    r14 = v3370;

    // 0x1412e1d4f: mov rcx, r14
    rcx = v3439;

    // 0x1412e1d56: mov r10, r14
    r10 = v3439;

    // 0x1412e1d74: mov r14, r8
    r14 = v3370;

    // 0x1412e1d7e: mov rcx, r14
    rcx = v3497;

    // 0x1412e1d85: mov r15, r14
    r15 = v3497;

    // 0x1412e1dd2: mov rcx, r8
    rcx = v3596;

    // 0x1412e1dd9: mov rbx, r8
    rbx = v3596;

    // 0x1412e1e18: mov r8, rcx
    r8 = v3677;

    // 0x1412e1e4d: sub rsi, rdi
    rsi = v3735;

    // 0x1412e1e50: mov r10, qword ptr [rbp - 8]
    r10 = v2811;

    // 0x1412e1e57: add r10, rdi
    r10 = v3753;

    // 0x1412e1e5e: add r10, rsi
    r10 = v3761;

    // 0x1412e1e86: mov r14, r8
    r14 = v3690;

    // 0x1412e1e96: lea r8, [r10 + rdi]
    r8 = v3794;

    // 0x1412e1ed5: sub rbx, rdx
    rbx = v3897;

    // 0x1412e1eef: add r10, rdi
    r10 = v3934;

    // 0x1412e1ef2: add r10, rdx
    r10 = v3942;

    // 0x1412e1ef9: add r10, r8
    r10 = v3950;

    // 0x1412e1efc: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1412e1f35: mov rsi, r14
    rsi = v3823;

    // 0x1412e1f3f: sub rdi, rax
    rdi = v4026;

    // 0x1412e1f42: add rcx, rax
    rcx = v4034;

    // 0x1412e1f49: add rcx, rdi
    rcx = v4067;

    // 0x1412e1f60: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1412e1f72: mov rdi, rcx
    rdi = v4107;

    // 0x1412e1f75: mov r8, rcx
    r8 = v4107;

    // 0x1412e1f78: xor rdi, rdx
    rdi = t1;

    // 0x1412e1f7b: imul rdi, rdx
    rdi = t2;

    // 0x1412e1f7f: mov rcx, rdi
    rcx = v4122;

    // 0x1412e1f82: shr rcx, 0x3c
    rcx = t3;

    // 0x1412e1f86: mov r11, rdi
    r11 = v4122;

    // 0x1412e1f89: shr r11, 0x20
    r11 = t4;

    // 0x1412e1f8d: shr r11, cl
    r11 = t5;

    // 0x1412e1fa7: xor r11, rdi
    r11 = t6;

    // 0x1412e1faa: imul r11, rdx
    r11 = t7;

    // 0x1412e1fae: mov r15, r11
    r15 = v4187;

    // 0x1412e1fbb: mov rdi, r8
    rdi = v4113;

    // 0x1412e1fbe: mov r11, r8
    r11 = v4113;

    // 0x1412e1fc1: xor rdi, rdx
    rdi = t8;

    // 0x1412e1fc4: imul rdi, rdx
    rdi = t9;

    // 0x1412e1fc8: mov rcx, rdi
    rcx = v4206;

    // 0x1412e1fcb: shr rcx, 0x3c
    rcx = t10;

    // 0x1412e1fcf: mov rax, rdi
    rax = v4206;

    // 0x1412e1fd2: shr rax, 0x20
    rax = t11;

    // 0x1412e1fd6: shr rax, cl
    rax = t12;

    // 0x1412e1fe3: mov rbx, r11
    rbx = v4197;

    // 0x1412e1fe6: xor rbx, r8
    rbx = t13;

    // 0x1412e1fe9: imul rbx, r8
    rbx = t14;

    // 0x1412e1fed: mov rcx, rbx
    rcx = v4246;

    // 0x1412e1ff0: shr rcx, 0x3c
    rcx = t15;

    // 0x1412e1ff4: mov r14, rbx
    r14 = v4246;

    // 0x1412e1ff7: shr r14, 0x20
    r14 = t16;

    // 0x1412e1ffb: shr r14, cl
    r14 = t17;

    // 0x1412e1ffe: xor rax, rdi
    rax = t18;

    // 0x1412e2001: imul rax, rdx
    rax = t19;

    // 0x1412e2005: xor r14, rbx
    r14 = t20;

    // 0x1412e2008: imul r14, r8
    r14 = t21;

    // 0x1412e200c: xor r15, rax
    r15 = t22;

    // 0x1412e201d: add rdx, r15
    rdx = t23;

    // 0x1412e2020: xor r14, rax
    r14 = t24;

    // 0x1412e202f: xor r8, r14
    r8 = t25;

    // 0x1412e2032: setne cl
    rcx = t26;

    // 0x1412e204c: mov rbx, r11
    rbx = v4197;

    // 0x1412e204f: xor rbx, rdi
    rbx = t27;

    // 0x1412e2052: imul rbx, rdi
    rbx = t28;

    // 0x1412e2056: mov rcx, rbx
    rcx = v4379;

    // 0x1412e2059: shr rcx, 0x3c
    rcx = t29;

    // 0x1412e205d: mov r14, rbx
    r14 = v4379;

    // 0x1412e2060: shr r14, 0x20
    r14 = t30;

    // 0x1412e2064: shr r14, cl
    r14 = t31;

    // 0x1412e2067: xor r14, rbx
    r14 = t32;

    // 0x1412e206a: imul r14, rdi
    r14 = t33;

    // 0x1412e206e: xor r14, rax
    r14 = t34;

    // 0x1412e207d: xor rcx, r14
    rcx = t35;

    // 0x1412e2080: setne dil
    rdi = t36;

    // 0x1412e208c: or rcx, r8
    rcx = t37;

    // 0x1412e208f: sete dil
    rdi = t38;

    // 0x1412e209d: mov rbx, r11
    rbx = v4197;

    // 0x1412e20a0: xor rbx, r8
    rbx = t39;

    // 0x1412e20a3: imul rbx, r8
    rbx = t40;

    // 0x1412e20a7: mov rcx, rbx
    rcx = v4478;

    // 0x1412e20aa: shr rcx, 0x3c
    rcx = t41;

    // 0x1412e20ae: mov r14, rbx
    r14 = v4478;

    // 0x1412e20b1: shr r14, 0x20
    r14 = t42;

    // 0x1412e20b5: shr r14, cl
    r14 = t43;

    // 0x1412e20b8: xor r14, rbx
    r14 = t44;

    // 0x1412e20bb: imul r14, r8
    r14 = t45;

    // 0x1412e20bf: xor r14, rax
    r14 = t46;

    // 0x1412e20d1: setne cl
    rcx = t47;

    // 0x1412e20df: sete al
    rax = t48;

    // 0x1412e20e2: and eax, edi
    rax = t49;

    // 0x1412e20e8: imul rdx, rax
    rdx = t50;

    // 0x1412e20f6: sub rax, rdx
    rax = t51;

    // 0x1412e20fd: add rax, rdx
    rax = v4574;

    // 0x1412e210a: mov r15, qword ptr [rbp - 0x68]
    r15 = v2794;

    // 0x1412e210e: mov r8, r15
    r8 = v4602;

    // 0x1412e2111: xor r8, rdi
    r8 = v4600;

    // 0x1412e2118: mov rcx, r8
    rcx = v4613;

    // 0x1412e211f: mov rdx, r8
    rdx = v4613;

    // 0x1412e2136: mov r14, r15
    r14 = v4602;

    // 0x1412e2139: xor r14, rbx
    r14 = v4649;

    // 0x1412e2140: mov rcx, r14
    rcx = v4660;

    // 0x1412e2147: mov r8, r14
    r8 = v4660;

    // 0x1412e214e: shr r8, cl
    r8 = v4675;

    // 0x1412e2169: mov rbx, r15
    rbx = v4602;

    // 0x1412e216c: xor rbx, rdi
    rbx = v4711;

    // 0x1412e2173: mov rcx, rbx
    rcx = v4722;

    // 0x1412e217a: mov r14, rbx
    r14 = v4722;

    // 0x1412e21b5: mov rbx, r15
    rbx = v4602;

    // 0x1412e21b8: xor rbx, r8
    rbx = v4794;

    // 0x1412e21bf: mov rcx, rbx
    rcx = v4805;

    // 0x1412e21c6: mov r14, rbx
    r14 = v4805;

    // 0x1412e21e7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2807;

    // 0x1412e2201: sub r13, rax
    r13 = t52;

    // 0x1412e2208: mov rbx, rax
    rbx = v4592;

    // 0x1412e2216: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1412e2221: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x1412e2226: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1412e222f: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1412e223b: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1412e2247: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1412e2256: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x1412e2262: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1412e227b: mov rsi, qword ptr [rbp - 8]
    rsi = v3773;

    // 0x1412e229c: sete al
    rax = t53;

    // 0x1412e22ac: mov r8, rdx
    r8 = v4861;

    // 0x1412e22c6: mov r10, rsi
    r10 = v5040;

    // 0x1412e22cc: imul rdx, r11
    rdx = t54;

    // 0x1412e22d0: lea r11, [rdx + rsi]
    r11 = v5087;

    // 0x1412e22d4: and r11, rcx
    r11 = t55;

    // 0x1412e22d7: mov rcx, rsi
    rcx = v5040;

    // 0x1412e22de: shr rdx, 0x22
    rdx = t56;

    // 0x1412e22e5: adc edx, ecx
    rdx = t57;

    // 0x1412e22e7: shl rdx, 0x22
    rdx = t58;

    // 0x1412e22eb: or rdx, r11
    rdx = t59;

    // 0x1412e22f8: mov r14, rdx
    r14 = v5140;

    // 0x1412e22fb: xor r14, r10
    r14 = t60;

    // 0x1412e22fe: imul r14, r10
    r14 = t61;

    // 0x1412e2302: mov rcx, r14
    rcx = v5158;

    // 0x1412e2305: shr rcx, 0x3c
    rcx = t62;

    // 0x1412e2309: mov r11, r14
    r11 = v5158;

    // 0x1412e230c: shr r11, 0x20
    r11 = t63;

    // 0x1412e2310: shr r11, cl
    r11 = t64;

    // 0x1412e2313: xor r11, r14
    r11 = t65;

    // 0x1412e2316: imul r11, r10
    r11 = t66;

    // 0x1412e2324: mov r15, rdx
    r15 = v5140;

    // 0x1412e2327: xor r15, r14
    r15 = t67;

    // 0x1412e232a: imul r15, r14
    r15 = t68;

    // 0x1412e232e: mov rcx, r15
    rcx = v5209;

    // 0x1412e2331: shr rcx, 0x3c
    rcx = t69;

    // 0x1412e2335: mov r10, r15
    r10 = v5209;

    // 0x1412e2338: shr r10, 0x20
    r10 = t70;

    // 0x1412e233c: shr r10, cl
    r10 = t71;

    // 0x1412e233f: xor r10, r15
    r10 = t72;

    // 0x1412e2342: imul r10, r14
    r10 = t73;

    // 0x1412e2346: xor r11, r10
    r11 = t74;

    // 0x1412e2353: mov r15, rdx
    r15 = v5140;

    // 0x1412e2356: xor r15, r14
    r15 = t75;

    // 0x1412e2359: imul r15, r14
    r15 = t76;

    // 0x1412e235d: mov rcx, r15
    rcx = v5267;

    // 0x1412e2360: shr rcx, 0x3c
    rcx = t77;

    // 0x1412e236b: mov r12, r15
    r12 = v5267;

    // 0x1412e236e: shr r12, 0x20
    r12 = t78;

    // 0x1412e2372: shr r12, cl
    r12 = t79;

    // 0x1412e237f: xor rcx, r11
    rcx = t80;

    // 0x1412e2382: xor r12, r15
    r12 = t81;

    // 0x1412e2385: imul r12, r14
    r12 = t82;

    // 0x1412e2389: xor r12, r10
    r12 = t83;

    // 0x1412e2396: xor r11, r12
    r11 = t84;

    // 0x1412e2399: or r11, rcx
    r11 = t85;

    // 0x1412e23a6: mov r15, rdx
    r15 = v5140;

    // 0x1412e23a9: xor r15, r14
    r15 = t86;

    // 0x1412e23ac: imul r15, r14
    r15 = t87;

    // 0x1412e23b0: mov rcx, r15
    rcx = v5361;

    // 0x1412e23b3: shr rcx, 0x3c
    rcx = t88;

    // 0x1412e23b7: mov r12, r15
    r12 = v5361;

    // 0x1412e23ba: shr r12, 0x20
    r12 = t89;

    // 0x1412e23be: shr r12, cl
    r12 = t90;

    // 0x1412e23c1: xor r12, r15
    r12 = t91;

    // 0x1412e23c4: imul r12, r14
    r12 = t92;

    // 0x1412e23c8: xor r12, r10
    r12 = t93;

    // 0x1412e23d5: xor rcx, r12
    rcx = t94;

    // 0x1412e23d8: or rcx, r11
    rcx = t95;

    // 0x1412e23db: sete cl
    rcx = t96;

    // 0x1412e23de: or cl, al
    rcx = t96;

    // 0x1412e23e0: movzx ecx, cl
    rcx = t97;

    // 0x1412e23e6: mov rsi, rcx
    rsi = v5437;

    // 0x1412e23fa: xor rdx, r9
    rdx = t98;

    // 0x1412e23fd: imul rdx, r9
    rdx = t99;

    // 0x1412e2401: mov rcx, rdx
    rcx = v5466;

    // 0x1412e2404: shr rcx, 0x3c
    rcx = t100;

    // 0x1412e2408: mov r11, rdx
    r11 = v5466;

    // 0x1412e240b: shr r11, 0x20
    r11 = t101;

    // 0x1412e240f: shr r11, cl
    r11 = t102;

    // 0x1412e2412: xor r11, rdx
    r11 = t103;

    // 0x1412e2415: imul r11, r9
    r11 = t104;

    // 0x1412e2419: xor r11, r10
    r11 = t105;

    // 0x1412e2423: mov rcx, r11
    rcx = v5506;

    // 0x1412e2426: sub rcx, rbx
    rcx = t106;

    // 0x1412e2429: mov rax, r13
    rax = v4917;

    // 0x1412e242c: sub rcx, r13
    rcx = v5526;

    // 0x1412e2439: add r9, rcx
    r9 = t107;

    // 0x1412e2446: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5008;

    // 0x1412e244d: mov r11, r15
    r11 = v5556;

    // 0x1412e2450: xor r11, r10
    r11 = t108;

    // 0x1412e2453: imul r11, r10
    r11 = t109;

    // 0x1412e2457: mov rcx, r11
    rcx = v5567;

    // 0x1412e245a: shr rcx, 0x3c
    rcx = t110;

    // 0x1412e245e: mov rdx, r11
    rdx = v5567;

    // 0x1412e2461: shr rdx, 0x20
    rdx = t111;

    // 0x1412e2465: shr rdx, cl
    rdx = t112;

    // 0x1412e2472: mov r14, r15
    r14 = v5556;

    // 0x1412e2475: mov r12, r15
    r12 = v5556;

    // 0x1412e2478: xor r14, rbx
    r14 = t113;

    // 0x1412e247b: imul r14, rbx
    r14 = t114;

    // 0x1412e247f: mov rcx, r14
    rcx = v5609;

    // 0x1412e2482: shr rcx, 0x3c
    rcx = t115;

    // 0x1412e2486: mov r15, r14
    r15 = v5609;

    // 0x1412e2489: shr r15, 0x20
    r15 = t116;

    // 0x1412e248d: shr r15, cl
    r15 = t117;

    // 0x1412e2490: xor rdx, r11
    rdx = t118;

    // 0x1412e2493: imul rdx, r10
    rdx = t119;

    // 0x1412e2497: xor r15, r14
    r15 = t120;

    // 0x1412e249a: imul r15, rbx
    r15 = t121;

    // 0x1412e24a2: mov r13, qword ptr [rbp - 0x28]
    r13 = v3875;

    // 0x1412e24a9: mov rsi, r8
    rsi = v5064;

    // 0x1412e24ba: mov r8, rax
    r8 = v5534;

    // 0x1412e24c4: mov r11, qword ptr [rbp - 0x70]
    r11 = v4885;

    // 0x1412e24c8: sub r11, r10
    r11 = v5703;

    // 0x1412e24d9: mov rax, r11
    rax = v5726;

    // 0x1412e24dc: xor r15, rdx
    r15 = t122;

    // 0x1412e24ee: sete bl
    rbx = t123;

    // 0x1412e24fb: mov r11, r12
    r11 = v5600;

    // 0x1412e24fe: xor r11, r10
    r11 = t124;

    // 0x1412e2501: imul r11, r10
    r11 = t125;

    // 0x1412e2505: mov rcx, r11
    rcx = v5769;

    // 0x1412e2508: shr rcx, 0x3c
    rcx = t126;

    // 0x1412e250c: mov r14, r11
    r14 = v5769;

    // 0x1412e250f: shr r14, 0x20
    r14 = t127;

    // 0x1412e2513: shr r14, cl
    r14 = t128;

    // 0x1412e2516: xor r14, r11
    r14 = t129;

    // 0x1412e2519: imul r14, r10
    r14 = t130;

    // 0x1412e2520: xor r14, rdx
    r14 = t131;

    // 0x1412e2533: sete r10b
    r10 = t132;

    // 0x1412e2541: mov r14, r12
    r14 = v5600;

    // 0x1412e2544: xor r14, r11
    r14 = t133;

    // 0x1412e2547: imul r14, r11
    r14 = t134;

    // 0x1412e254b: mov rcx, r14
    rcx = v5853;

    // 0x1412e254e: shr rcx, 0x3c
    rcx = t135;

    // 0x1412e2552: mov r15, r14
    r15 = v5853;

    // 0x1412e2555: shr r15, 0x20
    r15 = t136;

    // 0x1412e2559: shr r15, cl
    r15 = t137;

    // 0x1412e255c: xor r15, r14
    r15 = t138;

    // 0x1412e255f: imul r15, r11
    r15 = t139;

    // 0x1412e2563: xor r15, rdx
    r15 = t140;

    // 0x1412e2578: sete cl
    rcx = t141;

    // 0x1412e257b: and ecx, r10d
    rcx = t142;

    // 0x1412e2580: mov rbx, rcx
    rbx = v5922;

    // 0x1412e2594: mov r11, r12
    r11 = v5600;

    // 0x1412e2597: xor r11, r10
    r11 = t143;

    // 0x1412e259a: imul r11, r10
    r11 = t144;

    // 0x1412e259e: mov rcx, r11
    rcx = v5953;

    // 0x1412e25a1: shr rcx, 0x3c
    rcx = t145;

    // 0x1412e25a5: mov r14, r11
    r14 = v5953;

    // 0x1412e25a8: shr r14, 0x20
    r14 = t146;

    // 0x1412e25ac: shr r14, cl
    r14 = t147;

    // 0x1412e25af: xor r14, r11
    r14 = t148;

    // 0x1412e25b2: imul r14, r10
    r14 = t149;

    // 0x1412e25b6: xor r14, rdx
    r14 = t150;

    // 0x1412e25c0: mov rcx, r14
    rcx = v5993;

    // 0x1412e25c3: sub rcx, qword ptr [rbp - 0x60]
    rcx = t151;

    // 0x1412e25c7: sub rcx, r8
    rcx = v6013;

    // 0x1412e25ca: sub rcx, r9
    rcx = v6021;

    // 0x1412e25cd: sub rcx, rax
    rcx = v6029;

    // 0x1412e25d0: mov r8, rax
    r8 = v5730;

    // 0x1412e25dd: add rdx, rcx
    rdx = t152;

    // 0x1412e2612: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5040;

    // 0x1412e2620: mov r11, rsi
    r11 = v6095;

    // 0x1412e2627: mov r12, rcx
    r12 = v6080;

    // 0x1412e264c: mov r12, rsi
    r12 = v6095;

    // 0x1412e269c: mov r14, r10
    r14 = v6284;

    // 0x1412e26a6: mov rcx, r14
    rcx = v6302;

    // 0x1412e26ad: mov r11, r14
    r11 = v6302;

    // 0x1412e26c4: mov r15, r10
    r15 = v6284;

    // 0x1412e26ce: mov rcx, r15
    rcx = v6349;

    // 0x1412e26d5: mov r13, r15
    r13 = v6349;

    // 0x1412e270b: mov r14, r10
    r14 = v6284;

    // 0x1412e2715: mov rcx, r14
    rcx = v6430;

    // 0x1412e271c: mov r15, r14
    r15 = v6430;

    // 0x1412e2751: mov r14, r10
    r14 = v6284;

    // 0x1412e275b: mov rcx, r14
    rcx = v6514;

    // 0x1412e2762: mov r15, r14
    r15 = v6514;

    // 0x1412e278d: mov rbx, rcx
    rbx = v6575;

    // 0x1412e27a1: mov rcx, r10
    rcx = v6593;

    // 0x1412e27a8: mov r14, r10
    r14 = v6593;

    // 0x1412e27c6: mov rcx, r14
    rcx = v6640;

    // 0x1412e27c9: mov rax, qword ptr [rbp - 0x60]
    rax = v4592;

    // 0x1412e27cd: sub rcx, rax
    rcx = t153;

    // 0x1412e27d0: sub rcx, qword ptr [rbp - 0x110]
    rcx = v6662;

    // 0x1412e27d7: sub rcx, r9
    rcx = v6670;

    // 0x1412e27da: sub rcx, r8
    rcx = v6678;

    // 0x1412e27dd: sub rcx, rdx
    rcx = v6686;

    // 0x1412e27ea: add rsi, rcx
    rsi = t154;

    // 0x1412e27ed: add rax, qword ptr [rbp - 0x108]
    rax = t155;

    // 0x1412e27f4: add rax, qword ptr [rbp - 0x118]
    rax = v6712;

    // 0x1412e27fb: add rax, r8
    rax = v6720;

    // 0x1412e27fe: add rax, rdx
    rax = v6728;

    // 0x1412e280b: add rcx, rax
    rcx = t156;

    // 0x1412e2812: mov r11, rbx
    r11 = v6622;

    // 0x1412e2819: add rcx, rsi
    rcx = v6746;

    // 0x1412e2820: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3176;

    // 0x1412e282a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3655;

    // 0x1412e283c: mov r8, rdx
    r8 = v6792;

    // 0x1412e2843: mov r10, qword ptr [rbp - 0x10]
    r10 = v2807;

    // 0x1412e2850: mov rdx, qword ptr [rbp - 8]
    rdx = v5025;

    // 0x1412e2857: mov rax, rdi
    rax = v4941;

    // 0x1412e285a: sub rax, rdx
    rax = v6870;

    // 0x1412e285d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4556;

    // 0x1412e2861: imul rcx, rax
    rcx = t157;

    // 0x1412e2865: add rdx, rcx
    rdx = v6882;

    // 0x1412e2887: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2871;

    // 0x1412e2895: or r9, rsi
    r9 = v6945;

    // 0x1412e28a6: sub r9, rdx
    r9 = t158;

    // 0x1412e28a9: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3823;

    // 0x1412e28b4: add rcx, r9
    rcx = v6882;

    // 0x1412e28b7: sub rax, rcx
    rax = t159;

    // 0x1412e28ba: imul rdi, rsi
    rdi = t160;

    // 0x1412e28be: mov rcx, rax
    rcx = v6989;

    // 0x1412e28c1: mov r12, qword ptr [rbp - 0x90]
    r12 = v4865;

    // 0x1412e28cc: sub rdi, rdx
    rdi = t161;

    // 0x1412e28cf: sub rdi, rcx
    rdi = v7009;

    // 0x1412e28d2: sub rdi, r9
    rdi = v7017;

    // 0x1412e28d5: add r9, rdx
    r9 = v6886;

    // 0x1412e28d8: sub rax, rcx
    rax = v6989;

    // 0x1412e28db: add r9, rcx
    r9 = v7033;

    // 0x1412e28de: mov rcx, rdi
    rcx = v7025;

    // 0x1412e28e1: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5437;

    // 0x1412e28ec: sub rax, rcx
    rax = v7041;

    // 0x1412e28ef: sub rdi, rcx
    rdi = v7025;

    // 0x1412e28f2: add r9, rcx
    r9 = v7049;

    // 0x1412e28f5: mov r13, qword ptr [rbp - 0x88]
    r13 = v5922;

    // 0x1412e28fc: mov rcx, r13
    rcx = v7089;

    // 0x1412e28ff: mov r15, qword ptr [rbp - 0xf8]
    r15 = v5713;

    // 0x1412e2906: or rcx, r15
    rcx = v7093;

    // 0x1412e2914: sub rdi, rax
    rdi = v7073;

    // 0x1412e2917: add r9, rax
    r9 = v7081;

    // 0x1412e291e: add r9, rdi
    r9 = v7125;

    // 0x1412e2921: mov eax, dword ptr [rbp - 0xe4]
    rax = t162;

    // 0x1412e2927: or eax, dword ptr [rbp - 0xe0]
    rax = t163;

    // 0x1412e292d: mov edi, dword ptr [rbp - 0xdc]
    rdi = t164;

    // 0x1412e2933: or edi, eax
    rdi = t165;

    // 0x1412e293d: mov rcx, r8
    rcx = v6975;

    // 0x1412e2940: or edi, ecx
    rdi = t165;

    // 0x1412e2946: and r14d, edi
    r14 = t166;

    // 0x1412e2956: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4969;

    // 0x1412e295a: imul rax, rdx
    rax = t167;

    // 0x1412e295e: and r14d, 1
    r14 = t168;

    // 0x1412e2962: or r14d, esi
    r14 = t168;

    // 0x1412e2965: imul r14, rdx
    r14 = t169;

    // 0x1412e2973: mov rdi, r14
    rdi = v7227;

    // 0x1412e2976: imul rdi, r8
    rdi = t170;

    // 0x1412e297a: add rdi, rax
    rdi = t171;

    // 0x1412e2981: mov eax, edx
    rax = t172;

    // 0x1412e2983: mov rbx, qword ptr [rbp - 0x120]
    rbx = v4956;

    // 0x1412e298a: and eax, ebx
    rax = t173;

    // 0x1412e298c: add eax, eax
    rax = t174;

    // 0x1412e298e: lea r10d, [rdx + rbx]
    r10 = t175;

    // 0x1412e2992: mov r8d, r10d
    r8 = t175;

    // 0x1412e2995: sub r10d, eax
    r10 = t176;

    // 0x1412e2998: mov rax, rbx
    rax = v7261;

    // 0x1412e299b: shr rax, 0x16
    rax = t177;

    // 0x1412e299f: mov r11, rdx
    r11 = v7206;

    // 0x1412e29a2: shr r11, 0x16
    r11 = t178;

    // 0x1412e29a6: and r11d, eax
    r11 = t179;

    // 0x1412e29a9: mov rax, qword ptr [rbp - 0x18]
    rax = v4943;

    // 0x1412e29ad: sub rax, rbx
    rax = t180;

    // 0x1412e29b0: or r12, r15
    r12 = v7093;

    // 0x1412e29b7: mov r15, r12
    r15 = v7330;

    // 0x1412e29ba: or r15, qword ptr [rbp - 0x40]
    r15 = v4556;

    // 0x1412e29be: or r15, r13
    r15 = v7350;

    // 0x1412e29c1: or r15, rcx
    r15 = v7357;

    // 0x1412e29c4: or r15, rsi
    r15 = v7364;

    // 0x1412e29c7: or r15, qword ptr [rbp - 0x70]
    r15 = v7371;

    // 0x1412e29cb: imul rax, r15
    rax = t181;

    // 0x1412e29cf: add rax, rbx
    rax = t182;

    // 0x1412e29d6: mov rax, rdx
    rax = v7206;

    // 0x1412e29d9: mov esi, eax
    rsi = t183;

    // 0x1412e29e0: and esi, edx
    rsi = t184;

    // 0x1412e29e2: and r8d, edx
    r8 = t185;

    // 0x1412e29e5: and r10d, edx
    r10 = t186;

    // 0x1412e29e8: mov rcx, rax
    rcx = v7408;

    // 0x1412e29eb: shr rcx, 0x17
    rcx = t187;

    // 0x1412e29ef: mov r12d, ecx
    r12 = t188;

    // 0x1412e29f2: and r12d, edx
    r12 = t189;

    // 0x1412e29f5: mov rdx, rbx
    rdx = v7261;

    // 0x1412e29f8: shr rdx, 0x17
    rdx = t190;

    // 0x1412e29fc: add ecx, edx
    rcx = t191;

    // 0x1412e2a03: seta dil
    rdi = t192;

    // 0x1412e2a0d: seta r13b
    r13 = t193;

    // 0x1412e2a15: add ecx, edi
    rcx = t194;

    // 0x1412e2a17: mov esi, ecx
    rsi = t194;

    // 0x1412e2a1f: and esi, r8d
    rsi = t195;

    // 0x1412e2a22: sub ecx, r11d
    rcx = t196;

    // 0x1412e2a25: sub ecx, r13d
    rcx = t197;

    // 0x1412e2a28: and r8d, ecx
    r8 = t198;

    // 0x1412e2a2f: shl rcx, 0x17
    rcx = t199;

    // 0x1412e2a33: or r10, rcx
    r10 = t200;

    // 0x1412e2a36: mov r8, rbx
    r8 = v7261;

    // 0x1412e2a39: shr rbx, 0x2d
    rbx = t201;

    // 0x1412e2a3d: mov rcx, rax
    rcx = v7408;

    // 0x1412e2a40: shr rcx, 0x2d
    rcx = t202;

    // 0x1412e2a44: and ecx, ebx
    rcx = t203;

    // 0x1412e2a46: shr r8, 0x2e
    r8 = t204;

    // 0x1412e2a51: mov r8, rax
    r8 = v7408;

    // 0x1412e2a54: shr r8, 0x2e
    r8 = t205;

    // 0x1412e2a5d: seta al
    rax = t206;

    // 0x1412e2a6a: mov r13, qword ptr [rbp - 0xb8]
    r13 = v4079;

    // 0x1412e2a71: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4161;

    // 0x1412e2a7c: add edx, edi
    rdx = t207;

    // 0x1412e2a86: sete bl
    rbx = t208;

    // 0x1412e2a89: and ebx, edi
    rbx = t209;

    // 0x1412e2a8b: or ebx, eax
    rbx = t210;

    // 0x1412e2a92: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2673;

    // 0x1412e2a99: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6771;

    // 0x1412e2aa4: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7389;

    // 0x1412e2aac: mov rsi, rdx
    rsi = v7729;

    // 0x1412e2aaf: seta al
    rax = t211;

    // 0x1412e2ab2: mov edi, dword ptr [rbp - 0x48]
    rdi = t212;

    // 0x1412e2ab5: add r11d, edi
    r11 = t213;

    // 0x1412e2ab8: neg r11d
    r11 = t214;

    // 0x1412e2ac4: sete dl
    rdx = t215;

    // 0x1412e2ac7: and edx, edi
    rdx = t216;

    // 0x1412e2ac9: or edx, eax
    rdx = t217;

    // 0x1412e2acb: add edx, ecx
    rdx = t218;

    // 0x1412e2acd: add r8d, dword ptr [rbp - 0xa8]
    r8 = t219;

    // 0x1412e2ad4: add r8d, ebx
    r8 = t220;

    // 0x1412e2ad7: sub r8d, edx
    r8 = t221;

    // 0x1412e2ae4: and r10, rax
    r10 = t222;

    // 0x1412e2ae7: shl r8, 0x2e
    r8 = t223;

    // 0x1412e2aeb: or r10, r8
    r10 = t224;

    // 0x1412e2af8: imul r14, rax
    r14 = t225;

    // 0x1412e2afc: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4969;

    // 0x1412e2b00: mov rax, rdi
    rax = v7890;

    // 0x1412e2b03: sub rax, r10
    rax = t226;

    // 0x1412e2b14: imul rcx, rax
    rcx = t227;

    // 0x1412e2b18: mov rax, rdi
    rax = v7890;

    // 0x1412e2b1b: imul rax, rdx
    rax = t228;

    // 0x1412e2b1f: add rcx, r14
    rcx = t229;

    // 0x1412e2b22: add rax, r14
    rax = t230;

    // 0x1412e2b2d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7239;

    // 0x1412e2b31: add rdx, rcx
    rdx = v7936;

    // 0x1412e2b34: sub rax, rcx
    rax = v7924;

    // 0x1412e2b3c: add rax, rdx
    rax = v7938;

    // 0x1412e2b3f: mov r10, rsi
    r10 = v7768;

    // 0x1412e2b49: mov r9, qword ptr [rbp - 8]
    r9 = v5025;

    // 0x1412e2b4d: mov rax, r9
    rax = v7979;

    // 0x1412e2b50: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4995;

    // 0x1412e2b54: or rax, rdi
    rax = v7983;

    // 0x1412e2b57: lea rcx, [r9 + rdi]
    rcx = v7983;

    // 0x1412e2b5b: mov rdx, rcx
    rdx = v7992;

    // 0x1412e2b61: mov rax, r9
    rax = v7979;

    // 0x1412e2b71: and rdx, r8
    rdx = t231;

    // 0x1412e2b74: mov rsi, rdi
    rsi = v7983;

    // 0x1412e2b77: mov r11, rdi
    r11 = v7983;

    // 0x1412e2b7a: shr rsi, 0x21
    rsi = t232;

    // 0x1412e2b85: or edi, esi
    rdi = t233;

    // 0x1412e2b8a: adc r9d, esi
    r9 = t234;

    // 0x1412e2b93: sbb r9d, edi
    r9 = t235;

    // 0x1412e2b96: shl r9, 0x21
    r9 = t236;

    // 0x1412e2b9a: or r9, rcx
    r9 = v8091;

    // 0x1412e2b9d: mov rax, qword ptr [rbp - 0x130]
    rax = v4982;

    // 0x1412e2ba4: sub rax, r9
    rax = t237;

    // 0x1412e2ba7: imul rax, r15
    rax = t238;

    // 0x1412e2bab: add rax, r9
    rax = t239;

    // 0x1412e2bbf: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2807;

    // 0x1412e2bd3: mov rax, qword ptr [rbp - 0x80]
    rax = v3259;

    // 0x1412e2be6: or rcx, rax
    rcx = v8177;

    // 0x1412e2bf7: mov r10, r11
    r10 = v8024;

    // 0x1412e2bfa: imul r10, rax
    r10 = t240;

    // 0x1412e2bfe: sub r10, r9
    r10 = t241;

    // 0x1412e2c01: mov rax, r10
    rax = v8210;

    // 0x1412e2c04: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4556;

    // 0x1412e2c08: imul rax, rdi
    rax = t242;

    // 0x1412e2c0c: add r9, rax
    r9 = t243;

    // 0x1412e2c13: sub r11, r9
    r11 = t244;

    // 0x1412e2c1a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3823;

    // 0x1412e2c21: mov rcx, rdx
    rcx = v8264;

    // 0x1412e2c2c: add rax, rcx
    rax = v8222;

    // 0x1412e2c2f: sub r10, rax
    r10 = t245;

    // 0x1412e2c32: mov rax, rsi
    rax = v8140;

    // 0x1412e2c39: mov r12, qword ptr [rbp - 0xc0]
    r12 = v4197;

    // 0x1412e2c47: and rcx, r12
    rcx = t246;

    // 0x1412e2c4e: or r14, rcx
    r14 = t247;

    // 0x1412e2c5b: mov rax, qword ptr [rbp - 0x78]
    rax = v4297;

    // 0x1412e2c5f: sub rbx, rax
    rbx = t248;

    // 0x1412e2c62: mov rcx, rdx
    rcx = v8264;

    // 0x1412e2c69: add rbx, rax
    rbx = v8338;

    // 0x1412e2c6c: mov r8, qword ptr [rbp - 0x90]
    r8 = v4865;

    // 0x1412e2c81: mov r15, r14
    r15 = v8329;

    // 0x1412e2c84: imul r15, rsi
    r15 = t249;

    // 0x1412e2c8b: imul rsi, r12
    rsi = t250;

    // 0x1412e2c99: imul rax, r12
    rax = t251;

    // 0x1412e2cab: imul r11, r12
    r11 = t252;

    // 0x1412e2cb3: sub r12, r14
    r12 = t253;

    // 0x1412e2cb6: mov rax, rdi
    rax = v8220;

    // 0x1412e2cb9: imul rax, r12
    rax = t254;

    // 0x1412e2cbd: sub r15, rax
    r15 = t255;

    // 0x1412e2cc4: lea rdx, [rax + r14]
    rdx = t256;

    // 0x1412e2ccf: add rax, r15
    rax = v8431;

    // 0x1412e2cd2: sub r12, rax
    r12 = t257;

    // 0x1412e2ce7: sub r13, rbx
    r13 = t258;

    // 0x1412e2d03: imul rdx, rdi
    rdx = t259;

    // 0x1412e2d11: lea r14, [rdx + r9]
    r14 = t260;

    // 0x1412e2d20: sub rdx, r14
    rdx = v8526;

    // 0x1412e2d2d: lea r14, [rdx + r9]
    r14 = t261;

    // 0x1412e2d31: mov r9, rdx
    r9 = v8549;

    // 0x1412e2d3c: or r8, rdi
    r8 = v8220;

    // 0x1412e2d3f: or r8, rcx
    r8 = v8578;

    // 0x1412e2d42: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5437;

    // 0x1412e2d49: or r8, rdi
    r8 = v8585;

    // 0x1412e2d56: mov r14, qword ptr [rbp - 0x68]
    r14 = v2794;

    // 0x1412e2d62: imul r14, r8
    r14 = t262;

    // 0x1412e2d6d: mov rcx, r10
    rcx = v8364;

    // 0x1412e2d74: mov r14, qword ptr [rbp - 0x80]
    r14 = v8268;

    // 0x1412e2d7c: mov r10, qword ptr [rbp - 0x30]
    r10 = v8245;

    // 0x1412e2d80: sub r10, r8
    r10 = v8649;

    // 0x1412e2da1: sub r8, qword ptr [rbp - 8]
    r8 = t263;

    // 0x1412e2da5: sub r8, rcx
    r8 = v8691;

    // 0x1412e2da8: sub r8, r14
    r8 = v8699;

    // 0x1412e2dab: sub r8, r10
    r8 = v8707;

    // 0x1412e2db8: add r14, r8
    r14 = t264;

    // 0x1412e2dbb: sub rsi, rax
    rsi = t265;

    // 0x1412e2dbe: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8389;

    // 0x1412e2dc2: sub rcx, rax
    rcx = t266;

    // 0x1412e2dc5: sub r11, rax
    r11 = t267;

    // 0x1412e2dc8: mov rax, qword ptr [rbp - 0x50]
    rax = v8329;

    // 0x1412e2dcc: sub rsi, rax
    rsi = t268;

    // 0x1412e2dcf: sub rcx, rax
    rcx = t269;

    // 0x1412e2dd6: sub r11, rax
    r11 = t270;

    // 0x1412e2dd9: mov rax, qword ptr [rbp - 0x140]
    rax = v5506;

    // 0x1412e2de0: sub rax, rbx
    rax = t271;

    // 0x1412e2de3: sub rax, r13
    rax = v8798;

    // 0x1412e2df0: add r10, rax
    r10 = t272;

    // 0x1412e2e02: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8493;

    // 0x1412e2e06: sub rcx, rax
    rcx = v8841;

    // 0x1412e2e11: mov rax, qword ptr [rbp - 0x138]
    rax = v5993;

    // 0x1412e2e18: sub rax, rbx
    rax = t273;

    // 0x1412e2e1b: sub rax, r13
    rax = v8857;

    // 0x1412e2e1e: sub rax, r10
    rax = v8865;

    // 0x1412e2e21: sub rax, rcx
    rax = v8873;

    // 0x1412e2e32: add r12, rax
    r12 = t274;

    // 0x1412e2e35: mov rax, qword ptr [rbp - 0x88]
    rax = v5922;

    // 0x1412e2e3c: mov r8, qword ptr [rbp - 0x28]
    r8 = v7330;

    // 0x1412e2e40: or r8, rax
    r8 = v8910;

    // 0x1412e2e47: mov rax, qword ptr [rbp - 0x128]
    rax = v6640;

    // 0x1412e2e4e: sub rax, rbx
    rax = t275;

    // 0x1412e2e51: sub rax, r13
    rax = v8927;

    // 0x1412e2e54: sub rax, r10
    rax = v8935;

    // 0x1412e2e57: sub rax, rcx
    rax = v8943;

    // 0x1412e2e5a: sub rax, r12
    rax = v8951;

    // 0x1412e2e67: add r10, rax
    r10 = t276;

    // 0x1412e2e6a: sub rsi, qword ptr [rbp - 0x20]
    rsi = v8761;

    // 0x1412e2e72: or r8, rdi
    r8 = v8592;

    // 0x1412e2e79: sub r9, qword ptr [rbp - 0x78]
    r9 = v8561;

    // 0x1412e2e87: lea r8, [r9 + rcx]
    r8 = t277;

    // 0x1412e2e96: mov rax, qword ptr [rbp - 0xa0]
    rax = v5008;

    // 0x1412e2e9d: sub rax, qword ptr [rbp - 0xd0]
    rax = v9034;

    // 0x1412e2ea4: mov r13, qword ptr [rbp - 0x40]
    r13 = v4556;

    // 0x1412e2ea8: imul rax, r13
    rax = t278;

    // 0x1412e2ebd: imul r13, rdi
    r13 = t279;

    // 0x1412e2ec1: sub r9, r8
    r9 = v9007;

    // 0x1412e2ec4: add rdi, r9
    rdi = t280;

    // 0x1412e2ec7: mov r8, qword ptr [rbp - 0x98]
    r8 = v7095;

    // 0x1412e2ed6: sub r9, rdi
    r9 = v9067;

    // 0x1412e2ed9: add r9, rcx
    r9 = t281;

    // 0x1412e2ee0: mov rax, qword ptr [rbp - 0x30]
    rax = v8651;

    // 0x1412e2ee4: sub rax, qword ptr [rbp - 0x68]
    rax = v9120;

    // 0x1412e2ee8: sub rax, r14
    rax = v9122;

    // 0x1412e2eeb: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6622;

    // 0x1412e2ef7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8476;

    // 0x1412e2efb: mov rax, qword ptr [rbp - 0x10]
    rax = v8769;

    // 0x1412e2eff: sub rax, rcx
    rax = v9157;

    // 0x1412e2f02: sub rax, rsi
    rax = v9159;

    // 0x1412e2f09: sub r11, rcx
    r11 = v8788;

    // 0x1412e2f0c: sub r11, rsi
    r11 = v9179;

    // 0x1412e2f0f: sub r11, rax
    r11 = v9187;

    // 0x1412e2f12: mov rcx, rax
    rcx = v9175;

    // 0x1412e2f15: mov rax, rdi
    rax = v9138;

    // 0x1412e2f28: or rax, r8
    rax = v9083;

    // 0x1412e2f2b: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8184;

    // 0x1412e2f32: mov r8, qword ptr [rbp - 0xb0]
    r8 = v8617;

    // 0x1412e2f39: add rdi, r8
    rdi = t282;

    // 0x1412e2f3c: sub rdx, r8
    rdx = t283;

    // 0x1412e2f43: add rdx, rdi
    rdx = v9254;

    // 0x1412e2f46: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2673;

    // 0x1412e2f54: mov rax, qword ptr [rbp - 0x80]
    rax = v8268;

    // 0x1412e2f58: add rax, qword ptr [rbp - 8]
    rax = v8226;

    // 0x1412e2f5c: add rax, qword ptr [rbp - 0x48]
    rax = v9297;

    // 0x1412e2f60: add rax, qword ptr [rbp - 0x68]
    rax = v9305;

    // 0x1412e2f64: add rax, r14
    rax = v9313;

    // 0x1412e2f67: add rax, qword ptr [rbp - 0x30]
    rax = v9321;

    // 0x1412e2f72: add r15, qword ptr [rbp - 0xc0]
    r15 = v8447;

    // 0x1412e2f79: add r15, qword ptr [rbp - 0x20]
    r15 = v9348;

    // 0x1412e2f7d: add r15, rsi
    r15 = v9356;

    // 0x1412e2f80: add r15, rcx
    r15 = v9364;

    // 0x1412e2f83: add r15, r11
    r15 = v9372;

    // 0x1412e2f8d: mov rax, qword ptr [rbp - 0x148]
    rax = v3221;

    // 0x1412e2f94: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5040;

    // 0x1412e2f9b: sub rax, rcx
    rax = v9399;

    // 0x1412e2f9e: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v9046;

    // 0x1412e2fa5: sub rax, rdx
    rax = t284;

    // 0x1412e2fb0: add rax, rdx
    rax = v9411;

    // 0x1412e2fb3: add rcx, rax
    rcx = v9425;

    // 0x1412e2fb6: neg rax
    rax = t285;

    // 0x1412e2fb9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9138;

    // 0x1412e2fc1: add rsi, rcx
    rsi = v9433;

    // 0x1412e2fcb: add rbx, qword ptr [rbp - 0x108]
    rbx = t286;

    // 0x1412e2fd2: add rbx, qword ptr [rbp - 0x90]
    rbx = v9474;

    // 0x1412e2fd9: add rbx, qword ptr [rbp - 0x18]
    rbx = v9482;

    // 0x1412e2fdd: add rbx, r12
    rbx = v9490;

    // 0x1412e2fea: add rax, rbx
    rax = t287;

    // 0x1412e2fed: add rax, r10
    rax = v9508;

    // 0x1412e2ff7: add r13, qword ptr [rbp - 0xd8]
    r13 = t288;

    // 0x1412e2ffe: add r13, qword ptr [rbp - 0xb8]
    r13 = v9535;

    // 0x1412e3005: add r13, qword ptr [rbp - 0x78]
    r13 = v9543;

    // 0x1412e3009: add r13, qword ptr [rbp - 0x88]
    r13 = v9551;

    // 0x1412e3010: add r13, qword ptr [rbp - 0x40]
    r13 = v9559;

    // 0x1412e3014: add r13, r9
    r13 = v9567;

    // 0x1412e3021: add rax, r13
    rax = t289;

    // 0x1412e3024: add rax, qword ptr [rbp - 0x60]
    rax = t290;

    // 0x1412e3028: mov r12, rdi
    r12 = v9282;

    // 0x1412e3032: pop rbp
    rbp = v2057;

    // 0x1403e5e90: mov rsp, r12
    rsp = v9601;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7137;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7755;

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
    rsi = v7958;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8119;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9274;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9329;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9380;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9455;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9635;

    // 0x14014ff7b: mov rax, rcx
    rax = v9629;

    // 0x14014ff88: mov r10, rsi
    r10 = v9763;

    // 0x14014ff8b: imul r10, r8
    r10 = t291;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9771;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t292;

    // 0x14014ff96: mov rcx, r10
    rcx = v9771;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t293;

    // 0x14014ff9d: shr rbx, cl
    rbx = t294;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9685;

    // 0x14014ffa3: xor rbx, r10
    rbx = t295;

    // 0x14014ffa6: imul rbx, r8
    rbx = t296;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t297;

    // 0x14014ffad: shl rax, 0x30
    rax = t298;

    // 0x14014ffb1: or rax, r9
    rax = t299;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t300;

    // 0x14014ffc9: neg rcx
    rcx = t301;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t302;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t303;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t304;

    // 0x14014fff8: imul rdx, rbx
    rdx = t305;

    // 0x140150003: sub r9, rdx
    r9 = t306;

    // 0x140150006: mov rdx, rax
    rdx = v9827;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t307;
    *(uint8_t*)0x7fff001fee4e = t308;
    *(uint8_t*)0x7fff001fee4d = t309;
    *(uint8_t*)0x7fff001fee4c = t310;
    *(uint8_t*)0x7fff001fee4b = t311;
    *(uint8_t*)0x7fff001fee4a = t312;
    *(uint8_t*)0x7fff001fee49 = t313;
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
    *(uint8_t*)0x7fff001fee77 = t314;
    *(uint8_t*)0x7fff001fee76 = t315;
    *(uint8_t*)0x7fff001fee75 = t316;
    *(uint8_t*)0x7fff001fee74 = t317;
    *(uint8_t*)0x7fff001fee73 = t318;
    *(uint8_t*)0x7fff001fee72 = t319;
    *(uint8_t*)0x7fff001fee71 = t320;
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
    *(uint8_t*)0x7fff001fee97 = t321;
    *(uint8_t*)0x7fff001fee96 = t322;
    *(uint8_t*)0x7fff001fee95 = t323;
    *(uint8_t*)0x7fff001fee94 = t324;
    *(uint8_t*)0x7fff001fee93 = t325;
    *(uint8_t*)0x7fff001fee92 = t326;
    *(uint8_t*)0x7fff001fee91 = t327;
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
    *(uint8_t*)0x7fff001feecf = t328;
    *(uint8_t*)0x7fff001feece = t329;
    *(uint8_t*)0x7fff001feecd = t330;
    *(uint8_t*)0x7fff001feecc = t331;
    *(uint8_t*)0x7fff001feecb = t332;
    *(uint8_t*)0x7fff001feeca = t333;
    *(uint8_t*)0x7fff001feec9 = t334;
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
    *(uint8_t*)0x7fff001fee27 = t335;
    *(uint8_t*)0x7fff001fee26 = t336;
    *(uint8_t*)0x7fff001fee25 = t337;
    *(uint8_t*)0x7fff001fee24 = t338;
    *(uint8_t*)0x7fff001fee23 = t339;
    *(uint8_t*)0x7fff001fee22 = t340;
    *(uint8_t*)0x7fff001fee21 = t341;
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
    *(uint8_t*)0x7fff001fef2f = t342;
    *(uint8_t*)0x7fff001fef2e = t343;
    *(uint8_t*)0x7fff001fef2d = t344;
    *(uint8_t*)0x7fff001fef2c = t345;
    *(uint8_t*)0x7fff001fef2b = t346;
    *(uint8_t*)0x7fff001fef2a = t347;
    *(uint8_t*)0x7fff001fef29 = t348;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t349;
    *(uint8_t*)0x7fff001fef3e = t350;
    *(uint8_t*)0x7fff001fef3d = t351;
    *(uint8_t*)0x7fff001fef3c = t352;
    *(uint8_t*)0x7fff001fef3b = t353;
    *(uint8_t*)0x7fff001fef3a = t354;
    *(uint8_t*)0x7fff001fef39 = t355;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t356;
    *(uint8_t*)0x7fff001fef46 = t357;
    *(uint8_t*)0x7fff001fef45 = t358;
    *(uint8_t*)0x7fff001fef44 = t359;
    *(uint8_t*)0x7fff001fef43 = t360;
    *(uint8_t*)0x7fff001fef42 = t361;
    *(uint8_t*)0x7fff001fef41 = t362;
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
    *(uint8_t*)0x7fff001fef67 = t363;
    *(uint8_t*)0x7fff001fef66 = t364;
    *(uint8_t*)0x7fff001fef65 = t365;
    *(uint8_t*)0x7fff001fef64 = t366;
    *(uint8_t*)0x7fff001fef63 = t367;
    *(uint8_t*)0x7fff001fef62 = t368;
    *(uint8_t*)0x7fff001fef61 = t369;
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
    *(uint8_t*)0x7fff001fef97 = t370;
    *(uint8_t*)0x7fff001fef96 = t371;
    *(uint8_t*)0x7fff001fef95 = t372;
    *(uint8_t*)0x7fff001fef94 = t373;
    *(uint8_t*)0x7fff001fef93 = t374;
    *(uint8_t*)0x7fff001fef92 = t375;
    *(uint8_t*)0x7fff001fef91 = t376;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t377;
    *(uint8_t*)0x7fff001fef9e = t378;
    *(uint8_t*)0x7fff001fef9d = t379;
    *(uint8_t*)0x7fff001fef9c = t380;
    *(uint8_t*)0x7fff001fef9b = t381;
    *(uint8_t*)0x7fff001fef9a = t382;
    *(uint8_t*)0x7fff001fef99 = t383;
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
    *(uint8_t*)0x7fff001fefb7 = t384;
    *(uint8_t*)0x7fff001fefb6 = t385;
    *(uint8_t*)0x7fff001fefb5 = t386;
    *(uint8_t*)0x7fff001fefb4 = t387;
    *(uint8_t*)0x7fff001fefb3 = t388;
    *(uint8_t*)0x7fff001fefb2 = t389;
    *(uint8_t*)0x7fff001fefb1 = t390;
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

    // 0x14039e4f2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141eb2a8a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141eb2a9b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1412e1ae4: push rbp
    *(uint8_t*)0x7fff001fee37 = t363;
    *(uint8_t*)0x7fff001fee36 = t364;
    *(uint8_t*)0x7fff001fee35 = t365;
    *(uint8_t*)0x7fff001fee34 = t366;
    *(uint8_t*)0x7fff001fee33 = t367;
    *(uint8_t*)0x7fff001fee32 = t368;
    *(uint8_t*)0x7fff001fee31 = t369;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412e1aff: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x1412e1b1b: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2811;

    // 0x1412e1c5c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1c4774730ba0bb55;

    // 0x1412e1c66: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3176;

    // 0x1412e1ca1: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x5a;
    *(uint8_t*)0x7fff001fecee = 0xee;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x2e;
    *(uint8_t*)0x7fff001feceb = 0xe7;
    *(uint8_t*)0x7fff001fecea = 0x80;
    *(uint8_t*)0x7fff001fece9 = 0x7d;
    *(uint64_t*)0x7fff001fece8 = v3221;

    // 0x1412e1cc5: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v3259;

    // 0x1412e1ce9: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v2871;

    // 0x1412e1d02: cmp r10, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412e1df7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc81af6f73b12de90;

    // 0x1412e1e04: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3655;

    // 0x1412e1e25: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf4a503bf952167a9;

    // 0x1412e1e39: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf4a503bf952167aa;

    // 0x1412e1e61: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v3773;

    // 0x1412e1eba: cmp r11, rbx
    *(bytes<0>*)<sym> = 0x97fde57f29b88ed4;

    // 0x1412e1ec1: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3875;

    // 0x1412e1ee5: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x1412e1f21: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x1412e1f38: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3823;

    // 0x1412e1f4c: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4079;

    // 0x1412e1fa0: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4161;

    // 0x1412e200f: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = t391;
    *(uint8_t*)0x7fff001fedbe = t392;
    *(uint8_t*)0x7fff001fedbd = t393;
    *(uint8_t*)0x7fff001fedbc = t394;
    *(uint8_t*)0x7fff001fedbb = t395;
    *(uint8_t*)0x7fff001fedba = t396;
    *(uint8_t*)0x7fff001fedb9 = t397;
    *(uint64_t*)0x7fff001fedb8 = v4297;

    // 0x1412e2035: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = t398;
    *(uint32_t*)0x7fff001fed4c = t399;

    // 0x1412e2045: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t400;
    *(uint8_t*)0x7fff001fed76 = t401;
    *(uint8_t*)0x7fff001fed75 = t402;
    *(uint8_t*)0x7fff001fed74 = t403;
    *(uint8_t*)0x7fff001fed73 = t404;
    *(uint8_t*)0x7fff001fed72 = t405;
    *(uint8_t*)0x7fff001fed71 = t406;
    *(uint64_t*)0x7fff001fed70 = v4197;

    // 0x1412e2084: mov dword ptr [rbp - 0xe0], edi
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = t407;
    *(uint32_t*)0x7fff001fed50 = t408;

    // 0x1412e20ce: cmp r14, rax
    *(bytes<0>*)<sym> = t409;

    // 0x1412e20d4: mov dword ptr [rbp - 0xdc], ecx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = t410;
    *(uint32_t*)0x7fff001fed54 = t411;

    // 0x1412e20e2: and eax, edi
    *(bytes<0>*)<sym> = t412;

    // 0x1412e20e4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t413;
    *(uint8_t*)0x7fff001fedf6 = t414;
    *(uint8_t*)0x7fff001fedf5 = t415;
    *(uint8_t*)0x7fff001fedf4 = t416;
    *(uint8_t*)0x7fff001fedf3 = t417;
    *(uint8_t*)0x7fff001fedf2 = t418;
    *(uint8_t*)0x7fff001fedf1 = t419;
    *(uint64_t*)0x7fff001fedf0 = v4556;

    // 0x1412e21f0: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4865;

    // 0x1412e2204: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t420;
    *(uint8_t*)0x7fff001fedc6 = t421;
    *(uint8_t*)0x7fff001fedc5 = t422;
    *(uint8_t*)0x7fff001fedc4 = t423;
    *(uint8_t*)0x7fff001fedc3 = t424;
    *(uint8_t*)0x7fff001fedc2 = t425;
    *(uint8_t*)0x7fff001fedc1 = t426;
    *(uint64_t*)0x7fff001fedc0 = v4885;

    // 0x1412e220b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t427;
    *(uint8_t*)0x7fff001fedd6 = t428;
    *(uint8_t*)0x7fff001fedd5 = t429;
    *(uint8_t*)0x7fff001fedd4 = t430;
    *(uint8_t*)0x7fff001fedd3 = t431;
    *(uint8_t*)0x7fff001fedd2 = t432;
    *(uint8_t*)0x7fff001fedd1 = t433;
    *(uint64_t*)0x7fff001fedd0 = v4592;

    // 0x1412e221a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x5b;
    *(uint8_t*)0x7fff001fed2e = 0xfa;
    *(uint8_t*)0x7fff001fed2d = 0x36;
    *(uint8_t*)0x7fff001fed2c = 0x3d;
    *(uint8_t*)0x7fff001fed2b = 0xe0;
    *(uint8_t*)0x7fff001fed2a = 0x6b;
    *(uint8_t*)0x7fff001fed29 = 0xde;
    *(uint64_t*)0x7fff001fed28 = v4928;

    // 0x1412e222b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t434;
    *(uint8_t*)0x7fff001fee1e = t435;
    *(uint8_t*)0x7fff001fee1d = t436;
    *(uint8_t*)0x7fff001fee1c = t437;
    *(uint8_t*)0x7fff001fee1b = t438;
    *(uint8_t*)0x7fff001fee1a = t439;
    *(uint8_t*)0x7fff001fee19 = t440;
    *(uint64_t*)0x7fff001fee18 = v4943;

    // 0x1412e2234: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t441;
    *(uint8_t*)0x7fff001fed16 = t442;
    *(uint8_t*)0x7fff001fed15 = t443;
    *(uint8_t*)0x7fff001fed14 = t444;
    *(uint8_t*)0x7fff001fed13 = t445;
    *(uint8_t*)0x7fff001fed12 = t446;
    *(uint8_t*)0x7fff001fed11 = t447;
    *(uint64_t*)0x7fff001fed10 = v4956;

    // 0x1412e2243: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t448;
    *(uint8_t*)0x7fff001fedde = t449;
    *(uint8_t*)0x7fff001feddd = t450;
    *(uint8_t*)0x7fff001feddc = t451;
    *(uint8_t*)0x7fff001feddb = t452;
    *(uint8_t*)0x7fff001fedda = t453;
    *(uint8_t*)0x7fff001fedd9 = t454;
    *(uint64_t*)0x7fff001fedd8 = v4969;

    // 0x1412e224f: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t455;
    *(uint8_t*)0x7fff001fed06 = t456;
    *(uint8_t*)0x7fff001fed05 = t457;
    *(uint8_t*)0x7fff001fed04 = t458;
    *(uint8_t*)0x7fff001fed03 = t459;
    *(uint8_t*)0x7fff001fed02 = t460;
    *(uint8_t*)0x7fff001fed01 = t461;
    *(uint64_t*)0x7fff001fed00 = v4982;

    // 0x1412e225e: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t462;
    *(uint8_t*)0x7fff001fee06 = t463;
    *(uint8_t*)0x7fff001fee05 = t464;
    *(uint8_t*)0x7fff001fee04 = t465;
    *(uint8_t*)0x7fff001fee03 = t466;
    *(uint8_t*)0x7fff001fee02 = t467;
    *(uint8_t*)0x7fff001fee01 = t468;
    *(uint64_t*)0x7fff001fee00 = v4995;

    // 0x1412e226a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t469;
    *(uint8_t*)0x7fff001fed96 = t470;
    *(uint8_t*)0x7fff001fed95 = t471;
    *(uint8_t*)0x7fff001fed94 = t472;
    *(uint8_t*)0x7fff001fed93 = t473;
    *(uint8_t*)0x7fff001fed92 = t474;
    *(uint8_t*)0x7fff001fed91 = t475;
    *(uint64_t*)0x7fff001fed90 = v5008;

    // 0x1412e2283: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5025;

    // 0x1412e2295: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5040;

    // 0x1412e22e2: cmp r11, r10
    *(bytes<0>*)<sym> = v5093;

    // 0x1412e22e5: adc edx, ecx
    *(bytes<0>*)<sym> = t476;

    // 0x1412e2364: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1412e23e0: movzx ecx, cl
    *(bytes<0>*)<sym> = t477;
    *(bytes<0>*)<sym> = t478;

    // 0x1412e23e9: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5437;

    // 0x1412e241c: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = t479;
    *(uint8_t*)0x7fff001fecf6 = t480;
    *(uint8_t*)0x7fff001fecf5 = t481;
    *(uint8_t*)0x7fff001fecf4 = t482;
    *(uint8_t*)0x7fff001fecf3 = t483;
    *(uint8_t*)0x7fff001fecf2 = t484;
    *(uint8_t*)0x7fff001fecf1 = t485;
    *(uint64_t*)0x7fff001fecf0 = v5506;

    // 0x1412e24b3: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5677;

    // 0x1412e24bd: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5534;

    // 0x1412e24ce: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5713;

    // 0x1412e24eb: cmp r15, rcx
    *(bytes<0>*)<sym> = t486;

    // 0x1412e2530: cmp r14, rcx
    *(bytes<0>*)<sym> = t487;

    // 0x1412e2570: cmp r15, rcx
    *(bytes<0>*)<sym> = t488;

    // 0x1412e257b: and ecx, r10d
    *(bytes<0>*)<sym> = t489;

    // 0x1412e2583: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5922;

    // 0x1412e25b9: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t490;
    *(uint8_t*)0x7fff001fecfe = t491;
    *(uint8_t*)0x7fff001fecfd = t492;
    *(uint8_t*)0x7fff001fecfc = t493;
    *(uint8_t*)0x7fff001fecfb = t494;
    *(uint8_t*)0x7fff001fecfa = t495;
    *(uint8_t*)0x7fff001fecf9 = t496;
    *(uint64_t*)0x7fff001fecf8 = v5993;

    // 0x1412e2636: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412e2660: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412e266a: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412e26fa: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x38d3c0e9ec07d365;

    // 0x1412e2740: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa94ef01a40b66714;

    // 0x1412e2780: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x74326d8e9d1b46d5;

    // 0x1412e27bf: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0xe6;
    *(uint8_t*)0x7fff001fed0e = 0xf1;
    *(uint8_t*)0x7fff001fed0d = 0x8a;
    *(uint8_t*)0x7fff001fed0c = 0xec;
    *(uint8_t*)0x7fff001fed0b = 0x23;
    *(uint8_t*)0x7fff001fed0a = 0x80;
    *(uint8_t*)0x7fff001fed09 = 0x95;
    *(uint64_t*)0x7fff001fed08 = v6640;

    // 0x1412e2815: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6622;

    // 0x1412e281c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t497;
    *(uint8_t*)0x7fff001fedd6 = t498;
    *(uint8_t*)0x7fff001fedd5 = t499;
    *(uint8_t*)0x7fff001fedd4 = t500;
    *(uint8_t*)0x7fff001fedd3 = t501;
    *(uint8_t*)0x7fff001fedd2 = t502;
    *(uint8_t*)0x7fff001fedd1 = t503;
    *(uint64_t*)0x7fff001fedd0 = v6771;

    // 0x1412e2831: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6801;

    // 0x1412e2868: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412e286f: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412e2909: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7095;

    // 0x1412e2921: mov eax, dword ptr [rbp - 0xe4]
    *(bytes<0>*)<sym> = t399;

    // 0x1412e2927: or eax, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t504;

    // 0x1412e292d: mov edi, dword ptr [rbp - 0xdc]
    *(bytes<0>*)<sym> = t411;

    // 0x1412e2933: or edi, eax
    *(bytes<0>*)<sym> = t505;

    // 0x1412e2946: and r14d, edi
    *(bytes<0>*)<sym> = t506;

    // 0x1412e295e: and r14d, 1
    *(bytes<0>*)<sym> = t507;

    // 0x1412e297d: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t508;
    *(uint8_t*)0x7fff001fede6 = t509;
    *(uint8_t*)0x7fff001fede5 = t510;
    *(uint8_t*)0x7fff001fede4 = t511;
    *(uint8_t*)0x7fff001fede3 = t512;
    *(uint8_t*)0x7fff001fede2 = t513;
    *(uint8_t*)0x7fff001fede1 = t514;
    *(uint64_t*)0x7fff001fede0 = v7239;

    // 0x1412e2981: mov eax, edx
    *(bytes<0>*)<sym> = t515;

    // 0x1412e298a: and eax, ebx
    *(bytes<0>*)<sym> = t516;

    // 0x1412e298c: add eax, eax
    *(bytes<0>*)<sym> = t517;

    // 0x1412e298e: lea r10d, [rdx + rbx]
    *(bytes<0>*)<sym> = t518;

    // 0x1412e2995: sub r10d, eax
    *(bytes<0>*)<sym> = t519;

    // 0x1412e29a6: and r11d, eax
    *(bytes<0>*)<sym> = t520;

    // 0x1412e29b3: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v7330;

    // 0x1412e29d2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t521;
    *(uint8_t*)0x7fff001fee1e = t522;
    *(uint8_t*)0x7fff001fee1d = t523;
    *(uint8_t*)0x7fff001fee1c = t524;
    *(uint8_t*)0x7fff001fee1b = t525;
    *(uint8_t*)0x7fff001fee1a = t526;
    *(uint8_t*)0x7fff001fee19 = t527;
    *(uint64_t*)0x7fff001fee18 = v7389;

    // 0x1412e29d9: mov esi, eax
    *(bytes<0>*)<sym> = t528;

    // 0x1412e29e0: and esi, edx
    *(bytes<0>*)<sym> = t529;

    // 0x1412e29e2: and r8d, edx
    *(bytes<0>*)<sym> = t530;

    // 0x1412e29e5: and r10d, edx
    *(bytes<0>*)<sym> = t531;

    // 0x1412e29ef: mov r12d, ecx
    *(bytes<0>*)<sym> = t532;

    // 0x1412e29f2: and r12d, edx
    *(bytes<0>*)<sym> = t533;

    // 0x1412e29fc: add ecx, edx
    *(bytes<0>*)<sym> = t534;

    // 0x1412e2a00: cmp esi, r8d
    *(bytes<0>*)<sym> = t535;

    // 0x1412e2a0a: cmp r10d, r8d
    *(bytes<0>*)<sym> = t536;

    // 0x1412e2a11: mov dword ptr [rbp - 0x48], r13d
    *(uint32_t*)0x7fff001fede8 = t537;

    // 0x1412e2a15: add ecx, edi
    *(bytes<0>*)<sym> = t538;

    // 0x1412e2a1f: and esi, r8d
    *(bytes<0>*)<sym> = t539;

    // 0x1412e2a22: sub ecx, r11d
    *(bytes<0>*)<sym> = t540;

    // 0x1412e2a25: sub ecx, r13d
    *(bytes<0>*)<sym> = t541;

    // 0x1412e2a28: and r8d, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x1412e2a2b: mov dword ptr [rbp - 0x34], r8d
    *(uint8_t*)0x7fff001fedff = t543;
    *(uint8_t*)0x7fff001fedfe = t544;
    *(uint8_t*)0x7fff001fedfd = t545;
    *(uint8_t*)0x7fff001fedfc = t546;
    *(uint32_t*)0x7fff001fedfc = v7557;

    // 0x1412e2a44: and ecx, ebx
    *(bytes<0>*)<sym> = t547;

    // 0x1412e2a4a: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t548;
    *(uint8_t*)0x7fff001fed8e = t549;
    *(uint8_t*)0x7fff001fed8d = t550;
    *(uint8_t*)0x7fff001fed8c = t551;
    *(uint8_t*)0x7fff001fed8b = t552;
    *(uint8_t*)0x7fff001fed8a = t553;
    *(uint8_t*)0x7fff001fed89 = t554;
    *(uint64_t*)0x7fff001fed88 = v7612;

    // 0x1412e2a5a: cmp r12d, esi
    *(bytes<0>*)<sym> = t555;

    // 0x1412e2a78: mov qword ptr [rbx + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7660;

    // 0x1412e2a7c: add edx, edi
    *(bytes<0>*)<sym> = t556;

    // 0x1412e2a80: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t557;

    // 0x1412e2a89: and ebx, edi
    *(bytes<0>*)<sym> = t558;

    // 0x1412e2a8b: or ebx, eax
    *(bytes<0>*)<sym> = t559;

    // 0x1412e2a8f: cmp dword ptr [rbp - 0x34], esi
    *(bytes<0>*)<sym> = t560;

    // 0x1412e2a9d: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001fee47 = t561;
    *(uint8_t*)0x7fff001fee46 = t562;
    *(uint8_t*)0x7fff001fee45 = t563;
    *(uint8_t*)0x7fff001fee44 = t564;
    *(uint8_t*)0x7fff001fee43 = t565;
    *(uint8_t*)0x7fff001fee42 = t566;
    *(uint8_t*)0x7fff001fee41 = t567;
    *(uint64_t*)0x7fff001fee40 = v7731;

    // 0x1412e2aa0: mov qword ptr [rdx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t568;
    *(uint8_t*)0x7fff001fee4e = t569;
    *(uint8_t*)0x7fff001fee4d = t570;
    *(uint8_t*)0x7fff001fee4c = t571;
    *(uint8_t*)0x7fff001fee4b = t572;
    *(uint8_t*)0x7fff001fee4a = t573;
    *(uint8_t*)0x7fff001fee49 = t574;
    *(uint64_t*)0x7fff001fee48 = v7137;

    // 0x1412e2aa8: mov qword ptr [rdx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t575;
    *(uint8_t*)0x7fff001fee76 = t576;
    *(uint8_t*)0x7fff001fee75 = t577;
    *(uint8_t*)0x7fff001fee74 = t578;
    *(uint8_t*)0x7fff001fee73 = t579;
    *(uint8_t*)0x7fff001fee72 = t580;
    *(uint8_t*)0x7fff001fee71 = t581;
    *(uint64_t*)0x7fff001fee70 = v7755;

    // 0x1412e2ab2: mov edi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t537;

    // 0x1412e2ab5: add r11d, edi
    *(bytes<0>*)<sym> = t582;

    // 0x1412e2ab8: neg r11d
    *(bytes<0>*)<sym> = t583;

    // 0x1412e2abd: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = t584;

    // 0x1412e2ac7: and edx, edi
    *(bytes<0>*)<sym> = t585;

    // 0x1412e2ac9: or edx, eax
    *(bytes<0>*)<sym> = t586;

    // 0x1412e2acb: add edx, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x1412e2acd: add r8d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t588;

    // 0x1412e2ad4: add r8d, ebx
    *(bytes<0>*)<sym> = t589;

    // 0x1412e2ad7: sub r8d, edx
    *(bytes<0>*)<sym> = t590;

    // 0x1412e2b42: mov qword ptr [rsi + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t591;
    *(uint8_t*)0x7fff001feece = t592;
    *(uint8_t*)0x7fff001feecd = t593;
    *(uint8_t*)0x7fff001feecc = t594;
    *(uint8_t*)0x7fff001feecb = t595;
    *(uint8_t*)0x7fff001feeca = t596;
    *(uint8_t*)0x7fff001feec9 = t597;
    *(uint64_t*)0x7fff001feec8 = v7958;

    // 0x1412e2b85: or edi, esi
    *(bytes<0>*)<sym> = t598;

    // 0x1412e2b87: cmp rdx, rax
    *(bytes<0>*)<sym> = v8015;

    // 0x1412e2b8a: adc r9d, esi
    *(bytes<0>*)<sym> = t599;

    // 0x1412e2b90: cmp rdx, rcx
    *(bytes<0>*)<sym> = v8015;

    // 0x1412e2b93: sbb r9d, edi
    *(bytes<0>*)<sym> = t600;

    // 0x1412e2bae: mov qword ptr [r10 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t601;
    *(uint8_t*)0x7fff001fef2e = t602;
    *(uint8_t*)0x7fff001fef2d = t603;
    *(uint8_t*)0x7fff001fef2c = t604;
    *(uint8_t*)0x7fff001fef2b = t605;
    *(uint8_t*)0x7fff001fef2a = t606;
    *(uint8_t*)0x7fff001fef29 = t607;
    *(uint64_t*)0x7fff001fef28 = v8119;

    // 0x1412e2be9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x5a;
    *(uint8_t*)0x7fff001fedde = 0xee;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x2f;
    *(uint8_t*)0x7fff001feddb = 0xa7;
    *(uint8_t*)0x7fff001fedda = 0x95;
    *(uint8_t*)0x7fff001fedd9 = 0x7c;
    *(uint64_t*)0x7fff001fedd8 = v8184;

    // 0x1412e2c0f: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t608;
    *(uint8_t*)0x7fff001fee2e = t609;
    *(uint8_t*)0x7fff001fee2d = t610;
    *(uint8_t*)0x7fff001fee2c = t611;
    *(uint8_t*)0x7fff001fee2b = t612;
    *(uint8_t*)0x7fff001fee2a = t613;
    *(uint8_t*)0x7fff001fee29 = t614;
    *(uint64_t*)0x7fff001fee28 = v8226;

    // 0x1412e2c16: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t615;
    *(uint8_t*)0x7fff001fee06 = t616;
    *(uint8_t*)0x7fff001fee05 = t617;
    *(uint8_t*)0x7fff001fee04 = t618;
    *(uint8_t*)0x7fff001fee03 = t619;
    *(uint8_t*)0x7fff001fee02 = t620;
    *(uint8_t*)0x7fff001fee01 = t621;
    *(uint64_t*)0x7fff001fee00 = v8245;

    // 0x1412e2c28: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8268;

    // 0x1412e2c9d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t622;
    *(uint8_t*)0x7fff001fee26 = t623;
    *(uint8_t*)0x7fff001fee25 = t624;
    *(uint8_t*)0x7fff001fee24 = t625;
    *(uint8_t*)0x7fff001fee23 = t626;
    *(uint8_t*)0x7fff001fee22 = t627;
    *(uint8_t*)0x7fff001fee21 = t628;
    *(uint64_t*)0x7fff001fee20 = v8389;

    // 0x1412e2caf: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t629;
    *(uint8_t*)0x7fff001fede6 = t630;
    *(uint8_t*)0x7fff001fede5 = t631;
    *(uint8_t*)0x7fff001fede4 = t632;
    *(uint8_t*)0x7fff001fede3 = t633;
    *(uint8_t*)0x7fff001fede2 = t634;
    *(uint8_t*)0x7fff001fede1 = t635;
    *(uint64_t*)0x7fff001fede0 = v8329;

    // 0x1412e2cc8: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t636;
    *(uint8_t*)0x7fff001fed76 = t637;
    *(uint8_t*)0x7fff001fed75 = t638;
    *(uint8_t*)0x7fff001fed74 = t639;
    *(uint8_t*)0x7fff001fed73 = t640;
    *(uint8_t*)0x7fff001fed72 = t641;
    *(uint8_t*)0x7fff001fed71 = t642;
    *(uint64_t*)0x7fff001fed70 = v8447;

    // 0x1412e2cd9: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8476;

    // 0x1412e2cea: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t643;
    *(uint8_t*)0x7fff001fee1e = t644;
    *(uint8_t*)0x7fff001fee1d = t645;
    *(uint8_t*)0x7fff001fee1c = t646;
    *(uint8_t*)0x7fff001fee1b = t647;
    *(uint8_t*)0x7fff001fee1a = t648;
    *(uint8_t*)0x7fff001fee19 = t649;
    *(uint64_t*)0x7fff001fee18 = v8493;

    // 0x1412e2d19: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8534;

    // 0x1412e2d38: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8563;

    // 0x1412e2d66: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t650;
    *(uint8_t*)0x7fff001fed86 = t651;
    *(uint8_t*)0x7fff001fed85 = t652;
    *(uint8_t*)0x7fff001fed84 = t653;
    *(uint8_t*)0x7fff001fed83 = t654;
    *(uint8_t*)0x7fff001fed82 = t655;
    *(uint8_t*)0x7fff001fed81 = t656;
    *(uint64_t*)0x7fff001fed80 = v8617;

    // 0x1412e2d70: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8364;

    // 0x1412e2d83: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t657;
    *(uint8_t*)0x7fff001fee06 = t658;
    *(uint8_t*)0x7fff001fee05 = t659;
    *(uint8_t*)0x7fff001fee04 = t660;
    *(uint8_t*)0x7fff001fee03 = t661;
    *(uint8_t*)0x7fff001fee02 = t662;
    *(uint8_t*)0x7fff001fee01 = t663;
    *(uint64_t*)0x7fff001fee00 = v8651;

    // 0x1412e2d8b: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8670;

    // 0x1412e2dd2: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t664;
    *(uint8_t*)0x7fff001fee26 = t665;
    *(uint8_t*)0x7fff001fee25 = t666;
    *(uint8_t*)0x7fff001fee24 = t667;
    *(uint8_t*)0x7fff001fee23 = t668;
    *(uint8_t*)0x7fff001fee22 = t669;
    *(uint8_t*)0x7fff001fee21 = t670;
    *(uint64_t*)0x7fff001fee20 = v8769;

    // 0x1412e2dfb: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8828;

    // 0x1412e2e24: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8851;

    // 0x1412e2e75: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v8989;

    // 0x1412e2e8f: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9019;

    // 0x1412e2eac: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t671;
    *(uint8_t*)0x7fff001fed96 = t672;
    *(uint8_t*)0x7fff001fed95 = t673;
    *(uint8_t*)0x7fff001fed94 = t674;
    *(uint8_t*)0x7fff001fed93 = t675;
    *(uint8_t*)0x7fff001fed92 = t676;
    *(uint8_t*)0x7fff001fed91 = t677;
    *(uint64_t*)0x7fff001fed90 = v9046;

    // 0x1412e2ed2: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9085;

    // 0x1412e2ef3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9140;

    // 0x1412e2f1c: or qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9138;

    // 0x1412e2f4d: mov qword ptr [rdi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t678;
    *(uint8_t*)0x7fff001fef36 = t679;
    *(uint8_t*)0x7fff001fef35 = t680;
    *(uint8_t*)0x7fff001fef34 = t681;
    *(uint8_t*)0x7fff001fef33 = t682;
    *(uint8_t*)0x7fff001fef32 = t683;
    *(uint8_t*)0x7fff001fef31 = t684;
    *(uint64_t*)0x7fff001fef30 = v9274;

    // 0x1412e2f6b: mov qword ptr [rdi + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t685;
    *(uint8_t*)0x7fff001fef96 = t686;
    *(uint8_t*)0x7fff001fef95 = t687;
    *(uint8_t*)0x7fff001fef94 = t688;
    *(uint8_t*)0x7fff001fef93 = t689;
    *(uint8_t*)0x7fff001fef92 = t690;
    *(uint8_t*)0x7fff001fef91 = t691;
    *(uint64_t*)0x7fff001fef90 = v9329;

    // 0x1412e2f86: mov qword ptr [rdi + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t692;
    *(uint8_t*)0x7fff001fef9e = t693;
    *(uint8_t*)0x7fff001fef9d = t694;
    *(uint8_t*)0x7fff001fef9c = t695;
    *(uint8_t*)0x7fff001fef9b = t696;
    *(uint8_t*)0x7fff001fef9a = t697;
    *(uint8_t*)0x7fff001fef99 = t698;
    *(uint64_t*)0x7fff001fef98 = v9380;

    // 0x1412e2fc4: mov qword ptr [rdi + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t699;
    *(uint8_t*)0x7fff001fefb6 = t700;
    *(uint8_t*)0x7fff001fefb5 = t701;
    *(uint8_t*)0x7fff001fefb4 = t702;
    *(uint8_t*)0x7fff001fefb3 = t703;
    *(uint8_t*)0x7fff001fefb2 = t704;
    *(uint8_t*)0x7fff001fefb1 = t705;
    *(uint64_t*)0x7fff001fefb0 = v9455;

    // 0x1412e2ff0: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t706;
    *(uint8_t*)0x7fff001fefde = t707;
    *(uint8_t*)0x7fff001fefdd = t708;
    *(uint8_t*)0x7fff001fefdc = t709;
    *(uint8_t*)0x7fff001fefdb = t710;
    *(uint8_t*)0x7fff001fefda = t711;
    *(uint8_t*)0x7fff001fefd9 = t712;
    *(uint64_t*)0x7fff001fefd8 = v9516;

    // 0x1403e5e93: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x5e;
    *(uint64_t*)0x7fff001fee38 = 0x1403e5e98;

    // 0x1403e5ea0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x5e;
    *(uint64_t*)0x7fff001feff8 = 0x1403e5ea4;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t713;
    *(uint8_t*)0x7fff001feff6 = t714;
    *(uint8_t*)0x7fff001feff5 = t715;
    *(uint8_t*)0x7fff001feff4 = t716;
    *(uint8_t*)0x7fff001feff3 = t717;
    *(uint8_t*)0x7fff001feff2 = t718;
    *(uint8_t*)0x7fff001feff1 = t719;
    *(uint64_t*)0x7fff001feff0 = v9641;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t720;
    *(uint8_t*)0x7fff001fefee = t721;
    *(uint8_t*)0x7fff001fefed = t722;
    *(uint8_t*)0x7fff001fefec = t723;
    *(uint8_t*)0x7fff001fefeb = t724;
    *(uint8_t*)0x7fff001fefea = t725;
    *(uint8_t*)0x7fff001fefe9 = t726;
    *(uint64_t*)0x7fff001fefe8 = v9649;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t727;
    *(uint8_t*)0x7fff001fefe6 = t728;
    *(uint8_t*)0x7fff001fefe5 = t729;
    *(uint8_t*)0x7fff001fefe4 = t730;
    *(uint8_t*)0x7fff001fefe3 = t731;
    *(uint8_t*)0x7fff001fefe2 = t732;
    *(uint8_t*)0x7fff001fefe1 = t733;
    *(uint64_t*)0x7fff001fefe0 = v9681;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t734;
    *(uint8_t*)0x7fff001fefde = t735;
    *(uint8_t*)0x7fff001fefdd = t736;
    *(uint8_t*)0x7fff001fefdc = t737;
    *(uint8_t*)0x7fff001fefdb = t738;
    *(uint8_t*)0x7fff001fefda = t739;
    *(uint8_t*)0x7fff001fefd9 = t740;
    *(uint64_t*)0x7fff001fefd8 = v9679;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;
```
