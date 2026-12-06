# Devirtualized pseudocode — chain driver_140436f64

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140436f64` |
| seed | `0xe4687ac06092dc1` |
| insns_emulated | `3591` |
| expected_insns | `901` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a50` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 891 |
| raw mem_writes | 6339 |
| stmts after lifting | 2132 |
| constant-only writes before fold | 1068 |
| constant-only writes after fold  | 1068 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 567 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a52
```

## CSE common sub-expressions

```
    t1 = (v3990 ^ v3988)
    t2 = (v3992 * v3988)
    t3 = (v4003 >> 0x3c)
    t4 = (v4012 >> 0x20)
    t5 = (v4014 >> (zext<64>(extract<7:0>(v4005)) & 0x3f))
    t6 = (v4021 ^ v3999)
    t7 = (v4047 * v3988)
    t8 = (v4060 ^ v4058)
    t9 = (v4062 * v4058)
   t10 = (v4073 >> 0x3c)
   t11 = (v4082 >> 0x20)
   t12 = (v4084 >> (zext<64>(extract<7:0>(v4075)) & 0x3f))
   t13 = (v4091 ^ v4069)
   t14 = (v4098 * v4058)
   t15 = (v4054 ^ v4105)
   t16 = (v4116 + v4109)
   t17 = (v4128 ^ v4126)
   t18 = (v4130 * v4126)
   t19 = (v4141 >> 0x3c)
   t20 = (v4150 >> 0x20)
   t21 = (v4152 >> (zext<64>(extract<7:0>(v4143)) & 0x3f))
   t22 = (v4159 ^ v4137)
   t23 = (v4166 * v4126)
   t24 = (v4173 ^ v4105)
   t25 = (v4186 ^ v4184)
   t26 = (v4188 * v4184)
   t27 = (v4199 >> 0x3c)
   t28 = (v4208 >> 0x20)
   t29 = (v4210 >> (zext<64>(extract<7:0>(v4201)) & 0x3f))
   t30 = (v4224 ^ v4177)
   t31 = (v4217 ^ v4195)
   t32 = (v4233 * v4184)
   t33 = (v4240 ^ v4105)
   t34 = (v4251 ^ v4244)
   t35 = (v4253 | v4226)
   t36 = concat(0x0, ((v4355 == 1) ? 0x1 : 0x0))
   t37 = (v4361 ^ v4359)
   t38 = (v4363 * v4359)
   t39 = (v4374 >> 0x3c)
   t40 = (v4383 >> 0x20)
   t41 = (v4385 >> (zext<64>(extract<7:0>(v4376)) & 0x3f))
   t42 = (v4392 ^ v4370)
   t43 = (v4399 * v4359)
   t44 = (v4406 ^ v4105)
   t45 = concat(0x0, ((v4432 == 1) ? 0x1 : 0x0))
   t46 = (v4440 ^ v4438)
   t47 = (v4442 * v4438)
   t48 = (v4453 >> 0x3c)
   t49 = (v4462 >> 0x20)
   t50 = (v4464 >> (zext<64>(extract<7:0>(v4455)) & 0x3f))
   t51 = zext<?>(v4597)
   t52 = (v4471 ^ v4449)
   t53 = (v4618 * v4438)
   t54 = (v4633 ^ v4629)
   t55 = (v4635 * v4629)
   t56 = (v4646 >> 0x3c)
   t57 = (v4655 >> 0x20)
   t58 = (v4657 >> (zext<64>(extract<7:0>(v4648)) & 0x3f))
   t59 = (v4664 ^ v4642)
   t60 = (v4671 * v4629)
   t61 = (v4625 ^ v4678)
   t62 = (v4691 ^ v4689)
   t63 = (v4693 * v4689)
   t64 = (v4704 >> 0x3c)
   t65 = (v4713 >> 0x20)
   t66 = (v4715 >> (zext<64>(extract<7:0>(v4706)) & 0x3f))
   t67 = (v4729 ^ v4682)
   t68 = (v4722 ^ v4700)
   t69 = (v4738 * v4689)
   t70 = (v4745 ^ v4678)
   t71 = (v4756 ^ v4749)
   t72 = (v4758 | v4731)
   t73 = (v4774 ^ v4772)
   t74 = (v4787 * v4772)
   t75 = (v4798 >> 0x3c)
   t76 = (v4807 >> 0x20)
   t77 = (v4809 >> (zext<64>(extract<7:0>(v4800)) & 0x3f))
   t78 = (v4816 ^ v4794)
   t79 = (v4823 * v4772)
   t80 = (v4830 ^ v4678)
   t81 = (v4841 ^ v4834)
   t82 = (v4118 * v4605)
   t83 = (v4878 - v4850)
   t84 = (v4843 | v4765)
   t85 = concat(0x0, ((v4904 == 1) ? 0x1 : 0x0))
   t86 = (v4631 ^ v4959)
   t87 = (v4961 * v4959)
   t88 = (v4972 >> 0x3c)
   t89 = (v4981 >> 0x20)
   t90 = (v4983 >> (zext<64>(extract<7:0>(v4974)) & 0x3f))
   t91 = zext<?>(v4997)
   t92 = (v4990 ^ v4968)
   t93 = (v5016 * v4959)
   t94 = (v5023 ^ v4678)
   t95 = (v4888 + v4850)
   t96 = (v5053 - v5045)
   t97 = (v5063 + v5055)
   t98 = (v5065 * v4998)
   t99 = (v5073 + v5045)
  t100 = (v5091 ^ v5087)
  t101 = (v5093 * v5087)
  t102 = (v5104 >> 0x3c)
  t103 = (v5113 >> 0x20)
  t104 = (v5115 >> (zext<64>(extract<7:0>(v5106)) & 0x3f))
  t105 = (v5122 ^ v5100)
  t106 = (v5138 ^ v5136)
  t107 = (v5140 * v5136)
  t108 = (v5151 >> 0x3c)
  t109 = (v5160 >> 0x20)
  t110 = (v5162 >> (zext<64>(extract<7:0>(v5153)) & 0x3f))
  t111 = (v5129 * v5087)
  t112 = (v5169 ^ v5147)
  t113 = (v5180 * v5136)
  t114 = (v5176 ^ v5187)
  t115 = (v5200 ^ v5198)
  t116 = (v5204 * v5198)
  t117 = (v5215 >> 0x3c)
  t118 = (v5224 >> 0x20)
  t119 = (v5226 >> (zext<64>(extract<7:0>(v5217)) & 0x3f))
  t120 = (v5240 ^ v5191)
  t121 = (v5233 ^ v5211)
  t122 = (v5262 * v5198)
  t123 = (v5269 ^ v5187)
  t124 = (v5280 ^ v5273)
  t125 = (v5313 - v5085)
  t126 = (v5340 | v5282)
  t127 = concat(extract<63:8>(v5249), ((v5347 == 1) ? 0x1 : 0x0))
  t128 = (v5353 ^ v5351)
  t129 = (v5355 * v5351)
  t130 = (v5366 >> 0x3c)
  t131 = (v5375 >> 0x20)
  t132 = (v5377 >> (zext<64>(extract<7:0>(v5368)) & 0x3f))
  t133 = concat(extract<63:8>(v5249), (((v5347 == 1) ? 0x1 : 0x0) & 0x1))
  t134 = (v5384 ^ v5362)
  t135 = (v5415 * v5351)
  t136 = (v5422 ^ v5187)
  t137 = (v5433 ^ v5426)
  t138 = concat(0x0, ((v5440 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v5458)
  t140 = zext<?>(v5461)
  t141 = (v5484 ^ v5482)
  t142 = (v5486 * v5482)
  t143 = (v5497 >> 0x3c)
  t144 = (v5506 >> 0x20)
  t145 = (v5508 >> (zext<64>(extract<7:0>(v5499)) & 0x3f))
  t146 = (v5515 ^ v5493)
  t147 = (v5522 * v5482)
  t148 = (v5529 ^ v5187)
  t149 = (v5551 - v5085)
  t150 = (v5566 - v5336)
  t151 = (v5582 + v5574)
  t152 = (v5584 * v5469)
  t153 = (v5336 + v5779)
  t154 = (v5803 + v5553)
  t155 = (v5813 - v5805)
  t156 = (v6000 - v5085)
  t157 = (v6002 - v5336)
  t158 = (v6010 - v5779)
  t159 = (v6018 - v5836)
  t160 = (v6034 + v6026)
  t161 = (v5805 + v4480)
  t162 = (v6044 + v5836)
  t163 = (v6052 + v6064)
  t164 = (v6066 + v6074)
  t165 = (v6092 * v6094)
  t166 = (v6100 * v6094)
  t167 = (v6094 - v6106)
  t168 = (v6116 * v6108)
  t169 = (v6122 | v4998)
  t170 = (v6118 + v6106)
  t171 = (v6096 - v6142)
  t172 = (v6144 * v6124)
  t173 = (v6102 - v6142)
  t174 = -(v6142)
  t175 = (v6142 + v6152)
  t176 = (v6182 - v6152)
  t177 = (v6190 - v6152)
  t178 = (v6152 + v6118)
  t179 = (v6108 - v6216)
  t180 = (v6232 | v5462)
  t181 = (v6200 * v6234)
  t182 = (v6198 + v6252)
  t183 = (v6208 - v6252)
  t184 = (v6224 - v6252)
  t185 = (v6256 + v6282)
  t186 = (v6272 - v6282)
  t187 = (v6314 | v5282)
  t188 = (v6325 - v6323)
  t189 = concat(extract<63:8>(v6286), 0x0)
  t190 = concat(extract<63:8>(v6286), 0xe4)
  t191 = concat(extract<63:8>(v6323), 0x0)
  t192 = (v6316 | v5242)
  t193 = concat(extract<63:8>(v6306), ((v6403 == 0) ? 0x1 : 0x0))
  t194 = concat(extract<63:8>(v6306), (((v6403 == 0) ? 0x1 : 0x0) & 0xe4))
  t195 = zext<?>(v6457)
  t196 = (v6458 | v6382)
  t197 = (v6467 * v6460)
  t198 = (v6492 * v6494)
  t199 = (v6500 * v6496)
  t200 = (v6502 + v6494)
  t201 = (v6514 * v6496)
  t202 = (v6520 + v6516)
  t203 = (v6522 * v6234)
  t204 = (v6506 + v6530)
  t205 = (v6516 - v6530)
  t206 = (v6550 + v6534)
  t207 = (v6586 & v6596)
  t208 = (v6575 >> 0x22)
  t209 = zext<?>(v6630)
  t210 = zext<?>(v6646)
  t211 = zext<?>(v6670)
  t212 = (v6671 << 0x22)
  t213 = (v6693 - v6686)
  t214 = (v6750 * v6742)
  t215 = (v6740 + v6752)
  t216 = -(v6756)
  t217 = (v6764 * v6772)
  t218 = (v6756 + v6774)
  t219 = (v6778 - v6774)
  t220 = (v6774 + v6752)
  t221 = (v6742 - v6802)
  t222 = (v6794 * v6818)
  t223 = (v6786 + v6820)
  t224 = (v6810 - v6820)
  t225 = (v6840 + v6824)
  t226 = (v6863 - v6865)
  t227 = (v6867 * v6460)
  t228 = (v6875 + v6865)
  t229 = (v6898 - v6900)
  t230 = (v6902 * v6460)
  t231 = (v6910 + v6900)
  t232 = (v6968 + v5027)
  t233 = (v6970 * v4998)
  t234 = (v6984 - v6978)
  t235 = (v7000 + v6992)
  t236 = (v7002 * v6818)
  t237 = (v5993 - v6978)
  t238 = (v7014 - v7010)
  t239 = (v7030 + v7022)
  t240 = (v6978 + v6982)
  t241 = (v7040 + v7010)
  t242 = (v7056 + v7048)
  t243 = (v7119 + v5533)
  t244 = (v7121 * v5462)
  t245 = (v7147 + v7129)
  t246 = (v7178 * v6772)
  t247 = (v7192 + v7188)
  t248 = (v7194 * v6818)
  t249 = (v7188 - v7202)
  t250 = (v7214 + v7206)
  t251 = (v7186 * v7228)
  t252 = (v7206 - v7224)
  t253 = (v7234 + v7228)
  t254 = (v7230 + v7133)
  t255 = (v7254 + v7202)
  t256 = (v7262 + v7224)
  t257 = (v7286 + v7278)
  t258 = (v7288 + v6084)
  t259 = (v7472 * v7470)
  t260 = (v7478 >> 0x20)
  t261 = (v7487 >> 0x3c)
  t262 = (v7480 >> (zext<64>(extract<7:0>(v7489)) & 0x3f))
  t263 = (v7496 ^ v7474)
  t264 = (v7505 * v7470)
  t265 = (v7512 ^ v7466)
  t266 = (v7468 << 0x30)
  t267 = (v7523 | v7362)
  t268 = (v7537 * v7516)
  t269 = -(v7539)
  t270 = (v7555 * v7516)
  t271 = (v7561 ^ v7466)
  t272 = (v7563 ^ v7557)
  t273 = (v7577 * v7516)
  t274 = (v7583 - v7579)
  t275 = extract<63:56>(v2048)
  t276 = extract<55:48>(v2048)
  t277 = extract<47:40>(v2048)
  t278 = extract<39:32>(v2048)
  t279 = extract<31:24>(v2048)
  t280 = extract<23:16>(v2048)
  t281 = extract<15:8>(v2048)
  t282 = extract<63:56>(v2050)
  t283 = extract<55:48>(v2050)
  t284 = extract<47:40>(v2050)
  t285 = extract<39:32>(v2050)
  t286 = extract<31:24>(v2050)
  t287 = extract<23:16>(v2050)
  t288 = extract<15:8>(v2050)
  t289 = extract<63:56>(v2054)
  t290 = extract<55:48>(v2054)
  t291 = extract<47:40>(v2054)
  t292 = extract<39:32>(v2054)
  t293 = extract<31:24>(v2054)
  t294 = extract<23:16>(v2054)
  t295 = extract<15:8>(v2054)
  t296 = extract<63:56>(v2058)
  t297 = extract<55:48>(v2058)
  t298 = extract<47:40>(v2058)
  t299 = extract<39:32>(v2058)
  t300 = extract<31:24>(v2058)
  t301 = extract<23:16>(v2058)
  t302 = extract<15:8>(v2058)
  t303 = extract<63:56>(v2056)
  t304 = extract<55:48>(v2056)
  t305 = extract<47:40>(v2056)
  t306 = extract<39:32>(v2056)
  t307 = extract<31:24>(v2056)
  t308 = extract<23:16>(v2056)
  t309 = extract<15:8>(v2056)
  t310 = extract<63:56>(v2051)
  t311 = extract<55:48>(v2051)
  t312 = extract<47:40>(v2051)
  t313 = extract<39:32>(v2051)
  t314 = extract<31:24>(v2051)
  t315 = extract<23:16>(v2051)
  t316 = extract<15:8>(v2051)
  t317 = extract<63:56>(v2053)
  t318 = extract<55:48>(v2053)
  t319 = extract<47:40>(v2053)
  t320 = extract<39:32>(v2053)
  t321 = extract<31:24>(v2053)
  t322 = extract<23:16>(v2053)
  t323 = extract<15:8>(v2053)
  t324 = extract<63:56>(v2055)
  t325 = extract<55:48>(v2055)
  t326 = extract<47:40>(v2055)
  t327 = extract<39:32>(v2055)
  t328 = extract<31:24>(v2055)
  t329 = extract<23:16>(v2055)
  t330 = extract<15:8>(v2055)
  t331 = extract<63:56>(v2057)
  t332 = extract<55:48>(v2057)
  t333 = extract<47:40>(v2057)
  t334 = extract<39:32>(v2057)
  t335 = extract<31:24>(v2057)
  t336 = extract<23:16>(v2057)
  t337 = extract<15:8>(v2057)
  t338 = extract<63:56>(v2403)
  t339 = extract<55:48>(v2403)
  t340 = extract<47:40>(v2403)
  t341 = extract<39:32>(v2403)
  t342 = extract<31:24>(v2403)
  t343 = extract<23:16>(v2403)
  t344 = extract<15:8>(v2403)
  t345 = extract<63:56>(v2059)
  t346 = extract<55:48>(v2059)
  t347 = extract<47:40>(v2059)
  t348 = extract<39:32>(v2059)
  t349 = extract<31:24>(v2059)
  t350 = extract<23:16>(v2059)
  t351 = extract<15:8>(v2059)
  t352 = extract<63:56>(v2049)
  t353 = extract<55:48>(v2049)
  t354 = extract<47:40>(v2049)
  t355 = extract<39:32>(v2049)
  t356 = extract<31:24>(v2049)
  t357 = extract<23:16>(v2049)
  t358 = extract<15:8>(v2049)
  t359 = (v4410 - v4417)
  t360 = extract<63:56>(v4493)
  t361 = extract<55:48>(v4493)
  t362 = extract<47:40>(v4493)
  t363 = extract<39:32>(v4493)
  t364 = extract<31:24>(v4493)
  t365 = extract<23:16>(v4493)
  t366 = extract<15:8>(v4493)
  t367 = extract<63:56>(v4506)
  t368 = extract<55:48>(v4506)
  t369 = extract<47:40>(v4506)
  t370 = extract<39:32>(v4506)
  t371 = extract<31:24>(v4506)
  t372 = extract<23:16>(v4506)
  t373 = extract<15:8>(v4506)
  t374 = extract<63:56>(v4519)
  t375 = extract<55:48>(v4519)
  t376 = extract<47:40>(v4519)
  t377 = extract<39:32>(v4519)
  t378 = extract<31:24>(v4519)
  t379 = extract<23:16>(v4519)
  t380 = extract<15:8>(v4519)
  t381 = extract<63:56>(v4532)
  t382 = extract<55:48>(v4532)
  t383 = extract<47:40>(v4532)
  t384 = extract<39:32>(v4532)
  t385 = extract<31:24>(v4532)
  t386 = extract<23:16>(v4532)
  t387 = extract<15:8>(v4532)
  t388 = extract<63:56>(v4545)
  t389 = extract<55:48>(v4545)
  t390 = extract<47:40>(v4545)
  t391 = extract<39:32>(v4545)
  t392 = extract<31:24>(v4545)
  t393 = extract<23:16>(v4545)
  t394 = extract<15:8>(v4545)
  t395 = extract<63:56>(v4558)
  t396 = extract<55:48>(v4558)
  t397 = extract<47:40>(v4558)
  t398 = extract<39:32>(v4558)
  t399 = extract<31:24>(v4558)
  t400 = extract<23:16>(v4558)
  t401 = extract<15:8>(v4558)
  t402 = extract<63:56>(v4571)
  t403 = extract<55:48>(v4571)
  t404 = extract<47:40>(v4571)
  t405 = extract<39:32>(v4571)
  t406 = extract<31:24>(v4571)
  t407 = extract<23:16>(v4571)
  t408 = extract<15:8>(v4571)
  t409 = (extract<31:0>(v4436) & extract<31:0>(v4357))
  t410 = extract<63:56>(v4598)
  t411 = extract<55:48>(v4598)
  t412 = extract<47:40>(v4598)
  t413 = extract<39:32>(v4598)
  t414 = extract<31:24>(v4597)
  t415 = extract<23:16>(v4597)
  t416 = extract<15:8>(v4597)
  t417 = extract<63:56>(v3986)
  t418 = extract<55:48>(v3986)
  t419 = extract<47:40>(v3986)
  t420 = extract<39:32>(v3986)
  t421 = extract<31:24>(v3986)
  t422 = extract<23:16>(v3986)
  t423 = extract<15:8>(v3986)
  t424 = (extract<31:0>(v4957) & 0x1)
  t425 = extract<63:56>(v4998)
  t426 = extract<55:48>(v4998)
  t427 = extract<47:40>(v4998)
  t428 = extract<39:32>(v4998)
  t429 = extract<31:24>(v4997)
  t430 = extract<23:16>(v4997)
  t431 = extract<15:8>(v4997)
  t432 = extract<63:56>(v5027)
  t433 = extract<55:48>(v5027)
  t434 = extract<47:40>(v5027)
  t435 = extract<39:32>(v5027)
  t436 = extract<31:24>(v5027)
  t437 = extract<23:16>(v5027)
  t438 = extract<15:8>(v5027)
  t439 = extract<63:56>(v5242)
  t440 = extract<55:48>(v5242)
  t441 = extract<47:40>(v5242)
  t442 = extract<39:32>(v5242)
  t443 = extract<31:24>(v5242)
  t444 = extract<23:16>(v5242)
  t445 = extract<15:8>(v5242)
  t446 = extract<63:56>(v5282)
  t447 = extract<55:48>(v5282)
  t448 = extract<47:40>(v5282)
  t449 = extract<39:32>(v5282)
  t450 = extract<31:24>(v5282)
  t451 = extract<23:16>(v5282)
  t452 = extract<15:8>(v5282)
  t453 = extract<63:56>(v5435)
  t454 = extract<55:48>(v5435)
  t455 = extract<47:40>(v5435)
  t456 = extract<39:32>(v5435)
  t457 = extract<31:24>(v5435)
  t458 = extract<23:16>(v5435)
  t459 = extract<15:8>(v5435)
  t460 = (((v5347 == 1) ? 0x1 : 0x0) & 0x1)
  t461 = zext<?>(v5457)
  t462 = (extract<31:0>(v5455) & v5458)
  t463 = extract<63:56>(v5462)
  t464 = extract<55:48>(v5462)
  t465 = extract<47:40>(v5462)
  t466 = extract<39:32>(v5462)
  t467 = extract<31:24>(v5461)
  t468 = extract<23:16>(v5461)
  t469 = extract<15:8>(v5461)
  t470 = extract<63:56>(v5533)
  t471 = extract<55:48>(v5533)
  t472 = extract<47:40>(v5533)
  t473 = extract<39:32>(v5533)
  t474 = extract<31:24>(v5533)
  t475 = extract<23:16>(v5533)
  t476 = extract<15:8>(v5533)
  t477 = extract<63:56>(v5085)
  t478 = extract<55:48>(v5085)
  t479 = extract<47:40>(v5085)
  t480 = extract<39:32>(v5085)
  t481 = extract<31:24>(v5085)
  t482 = extract<23:16>(v5085)
  t483 = extract<15:8>(v5085)
  t484 = extract<63:56>(v6124)
  t485 = extract<55:48>(v6124)
  t486 = extract<47:40>(v6124)
  t487 = extract<39:32>(v6124)
  t488 = extract<31:24>(v6124)
  t489 = extract<23:16>(v6124)
  t490 = extract<15:8>(v6124)
  t491 = extract<63:56>(v6234)
  t492 = extract<55:48>(v6234)
  t493 = extract<47:40>(v6234)
  t494 = extract<39:32>(v6234)
  t495 = extract<31:24>(v6234)
  t496 = extract<23:16>(v6234)
  t497 = extract<15:8>(v6234)
  t498 = extract<63:56>(v6084)
  t499 = extract<55:48>(v6084)
  t500 = extract<47:40>(v6084)
  t501 = extract<39:32>(v6084)
  t502 = extract<31:24>(v6084)
  t503 = extract<23:16>(v6084)
  t504 = extract<15:8>(v6084)
  t505 = extract<63:56>(v6306)
  t506 = extract<55:48>(v6306)
  t507 = extract<47:40>(v6306)
  t508 = extract<39:32>(v6306)
  t509 = extract<31:24>(v6306)
  t510 = extract<23:16>(v6306)
  t511 = extract<15:8>(v6306)
  t512 = extract<63:56>(v6364)
  t513 = extract<55:48>(v6364)
  t514 = extract<47:40>(v6364)
  t515 = extract<39:32>(v6364)
  t516 = extract<31:24>(v6364)
  t517 = extract<23:16>(v6364)
  t518 = extract<15:8>(v6364)
  t519 = (((v6403 == 0) ? 0x1 : 0x0) & 0xe4)
  t520 = zext<?>(v6456)
  t521 = extract<63:56>(v6473)
  t522 = extract<55:48>(v6473)
  t523 = extract<47:40>(v6473)
  t524 = extract<39:32>(v6473)
  t525 = extract<31:24>(v6473)
  t526 = extract<23:16>(v6473)
  t527 = extract<15:8>(v6473)
  t528 = extract<63:56>(v6554)
  t529 = extract<55:48>(v6554)
  t530 = extract<47:40>(v6554)
  t531 = extract<39:32>(v6554)
  t532 = extract<31:24>(v6554)
  t533 = extract<23:16>(v6554)
  t534 = extract<15:8>(v6554)
  t535 = extract<31:0>(v6621)
  t536 = (extract<31:0>(v6621) + zext<?>(v6640))
  t537 = (v6646 - (v6630 + zext<?>(v6664)))
  t538 = extract<63:56>(v6707)
  t539 = extract<55:48>(v6707)
  t540 = extract<47:40>(v6707)
  t541 = extract<39:32>(v6707)
  t542 = extract<31:24>(v6707)
  t543 = extract<23:16>(v6707)
  t544 = extract<15:8>(v6707)
  t545 = extract<63:56>(v6844)
  t546 = extract<55:48>(v6844)
  t547 = extract<47:40>(v6844)
  t548 = extract<39:32>(v6844)
  t549 = extract<31:24>(v6844)
  t550 = extract<23:16>(v6844)
  t551 = extract<15:8>(v6844)
  t552 = extract<63:56>(v6879)
  t553 = extract<55:48>(v6879)
  t554 = extract<47:40>(v6879)
  t555 = extract<39:32>(v6879)
  t556 = extract<31:24>(v6879)
  t557 = extract<23:16>(v6879)
  t558 = extract<15:8>(v6879)
  t559 = extract<63:56>(v6914)
  t560 = extract<55:48>(v6914)
  t561 = extract<47:40>(v6914)
  t562 = extract<39:32>(v6914)
  t563 = extract<31:24>(v6914)
  t564 = extract<23:16>(v6914)
  t565 = extract<15:8>(v6914)
  t566 = extract<63:56>(v7070)
  t567 = extract<55:48>(v7070)
  t568 = extract<47:40>(v7070)
  t569 = extract<39:32>(v7070)
  t570 = extract<31:24>(v7070)
  t571 = extract<23:16>(v7070)
  t572 = extract<15:8>(v7070)
  t573 = extract<63:56>(v7155)
  t574 = extract<55:48>(v7155)
  t575 = extract<47:40>(v7155)
  t576 = extract<39:32>(v7155)
  t577 = extract<31:24>(v7155)
  t578 = extract<23:16>(v7155)
  t579 = extract<15:8>(v7155)
  t580 = extract<63:56>(v7344)
  t581 = extract<55:48>(v7344)
  t582 = extract<47:40>(v7344)
  t583 = extract<39:32>(v7344)
  t584 = extract<31:24>(v7344)
  t585 = extract<23:16>(v7344)
  t586 = extract<15:8>(v7344)
  t587 = extract<63:56>(v7352)
  t588 = extract<55:48>(v7352)
  t589 = extract<47:40>(v7352)
  t590 = extract<39:32>(v7352)
  t591 = extract<31:24>(v7352)
  t592 = extract<23:16>(v7352)
  t593 = extract<15:8>(v7352)
  t594 = extract<63:56>(v7384)
  t595 = extract<55:48>(v7384)
  t596 = extract<47:40>(v7384)
  t597 = extract<39:32>(v7384)
  t598 = extract<31:24>(v7384)
  t599 = extract<23:16>(v7384)
  t600 = extract<15:8>(v7384)
  t601 = extract<63:56>(v7382)
  t602 = extract<55:48>(v7382)
  t603 = extract<47:40>(v7382)
  t604 = extract<39:32>(v7382)
  t605 = extract<31:24>(v7382)
  t606 = extract<23:16>(v7382)
  t607 = extract<15:8>(v7382)
  t608 = extract<7:0>(v7530)
  t609 = (0x2 * extract<7:0>(v7530))
  t610 = (0x3 * extract<7:0>(v7530))
  t611 = (0x4 * extract<7:0>(v7530))
  t612 = (0x5 * extract<7:0>(v7530))
  t613 = (0x6 * extract<7:0>(v7530))
  t614 = (0x7 * extract<7:0>(v7530))
  t615 = (0x8 * extract<7:0>(v7530))
  t616 = (0x9 * extract<7:0>(v7530))
  t617 = (0xa * extract<7:0>(v7530))
  t618 = (0xb * extract<7:0>(v7530))
  t619 = (0xc * extract<7:0>(v7530))
  t620 = (0xd * extract<7:0>(v7530))
  t621 = (0xe * extract<7:0>(v7530))
  t622 = (0xf * extract<7:0>(v7530))
  t623 = (0x10 * extract<7:0>(v7530))
  t624 = (0x11 * extract<7:0>(v7530))
  t625 = (0x12 * extract<7:0>(v7530))
  t626 = (0x13 * extract<7:0>(v7530))
  t627 = (0x14 * extract<7:0>(v7530))
  t628 = (0x15 * extract<7:0>(v7530))
  t629 = (0x16 * extract<7:0>(v7530))
  t630 = (0x17 * extract<7:0>(v7530))
  t631 = (0x18 * extract<7:0>(v7530))
  t632 = (0x19 * extract<7:0>(v7530))
  t633 = (0x1a * extract<7:0>(v7530))
  t634 = (0x1b * extract<7:0>(v7530))
  t635 = (0x1c * extract<7:0>(v7530))
  t636 = (0x1d * extract<7:0>(v7530))
  t637 = (0x1e * extract<7:0>(v7530))
  t638 = (0x1f * extract<7:0>(v7530))
  t639 = (0x20 * extract<7:0>(v7530))
  t640 = (0x21 * extract<7:0>(v7530))
  t641 = (0x22 * extract<7:0>(v7530))
  t642 = (0x23 * extract<7:0>(v7530))
  t643 = (0x24 * extract<7:0>(v7530))
  t644 = (0x25 * extract<7:0>(v7530))
  t645 = (0x26 * extract<7:0>(v7530))
  t646 = (0x27 * extract<7:0>(v7530))
  t647 = (0x28 * extract<7:0>(v7530))
  t648 = (0x29 * extract<7:0>(v7530))
  t649 = (0x2a * extract<7:0>(v7530))
  t650 = (0x2b * extract<7:0>(v7530))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423144a9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414cc84d: mov rbp, rsp
    rbp = v2770;

    // 0x1414cc857: mov rax, r12
    rax = v2673;

    // 0x1414cc85a: mov r12, qword ptr [r12 + 0xa8]
    r12 = v2315;

    // 0x1414cc862: mov rdi, qword ptr [rax + 0x198]
    rdi = v2731;

    // 0x1414cc869: mov r9, rax
    r9 = v2792;

    // 0x1414cc8ae: mov rcx, rax
    rcx = v2881;

    // 0x1414cc8b1: imul rcx, rdx
    rcx = v2889;

    // 0x1414cc8d9: mov r8, rsi
    r8 = v2926;

    // 0x1414cc8f7: mov rsi, r12
    rsi = v2794;

    // 0x1414cc91b: imul rsi, r8
    rsi = v2995;

    // 0x1414cc953: mov rsi, qword ptr [r9 + 0xf0]
    rsi = v2406;

    // 0x1414cc95a: imul rax, r8
    rax = v3064;

    // 0x1414cc95e: mov r13, r8
    r13 = v3038;

    // 0x1414cc98a: mov rax, rsi
    rax = v3127;

    // 0x1414cc990: mov rdi, rax
    rdi = v3138;

    // 0x1414cc993: mov r8, rdx
    r8 = v3139;

    // 0x1414cc9a7: mov rax, rcx
    rax = v3120;

    // 0x1414cc9b0: add rax, rdi
    rax = v3143;

    // 0x1414cc9e2: mov rcx, rax
    rcx = v3173;

    // 0x1414cc9ed: mov r8, rax
    r8 = v3173;

    // 0x1414cca20: mov r15, rax
    r15 = v3173;

    // 0x1414cca94: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2796;

    // 0x1414ccacd: mov rcx, rax
    rcx = v3585;

    // 0x1414ccaf7: imul rdx, rcx
    rdx = v3605;

    // 0x1414ccb22: imul rdx, rcx
    rdx = v3696;

    // 0x1414ccb36: mov rdx, rdi
    rdx = v3541;

    // 0x1414ccb4f: mov r11, qword ptr [rbp - 0x20]
    r11 = v2926;

    // 0x1414ccb53: imul rdi, r11
    rdi = v3753;

    // 0x1414ccb57: mov r15, qword ptr [rbp - 0x60]
    r15 = v2792;

    // 0x1414ccb5b: mov rcx, qword ptr [r15 + 0xc0]
    rcx = v2390;

    // 0x1414ccb62: mov rax, rcx
    rax = v3769;

    // 0x1414ccb65: mov rsi, rcx
    rsi = v3769;

    // 0x1414ccbc3: imul rbx, r11
    rbx = v3859;

    // 0x1414ccc1d: mov rdx, rcx
    rdx = v3976;

    // 0x1414ccc20: mov rsi, qword ptr [r15 + 0x88]
    rsi = v2058;

    // 0x1414ccc31: mov r12, rsi
    r12 = v3986;

    // 0x1414ccc34: xor r12, r15
    r12 = t1;

    // 0x1414ccc37: imul r12, r15
    r12 = t2;

    // 0x1414ccc3b: mov rcx, r12
    rcx = v3999;

    // 0x1414ccc3e: shr rcx, 0x3c
    rcx = t3;

    // 0x1414ccc42: mov r11, r12
    r11 = v3999;

    // 0x1414ccc45: shr r11, 0x20
    r11 = t4;

    // 0x1414ccc49: shr r11, cl
    r11 = t5;

    // 0x1414ccc53: xor r11, r12
    r11 = t6;

    // 0x1414ccc56: imul r11, r15
    r11 = t7;

    // 0x1414ccc64: mov r12, rsi
    r12 = v3986;

    // 0x1414ccc67: xor r12, rax
    r12 = t8;

    // 0x1414ccc6a: imul r12, rax
    r12 = t9;

    // 0x1414ccc6e: mov rcx, r12
    rcx = v4069;

    // 0x1414ccc71: shr rcx, 0x3c
    rcx = t10;

    // 0x1414ccc75: mov r15, r12
    r15 = v4069;

    // 0x1414ccc78: shr r15, 0x20
    r15 = t11;

    // 0x1414ccc7c: shr r15, cl
    r15 = t12;

    // 0x1414ccc7f: xor r15, r12
    r15 = t13;

    // 0x1414ccc82: imul r15, rax
    r15 = t14;

    // 0x1414ccc86: xor r11, r15
    r11 = t15;

    // 0x1414ccc93: add r8, r11
    r8 = t16;

    // 0x1414ccca0: mov r14, rsi
    r14 = v3986;

    // 0x1414ccca3: xor r14, r12
    r14 = t17;

    // 0x1414ccca6: imul r14, r12
    r14 = t18;

    // 0x1414cccaa: mov rcx, r14
    rcx = v4137;

    // 0x1414cccad: shr rcx, 0x3c
    rcx = t19;

    // 0x1414cccb1: mov r11, r14
    r11 = v4137;

    // 0x1414cccb4: shr r11, 0x20
    r11 = t20;

    // 0x1414cccb8: shr r11, cl
    r11 = t21;

    // 0x1414cccbb: xor r11, r14
    r11 = t22;

    // 0x1414cccbe: imul r11, r12
    r11 = t23;

    // 0x1414cccc2: xor r11, r15
    r11 = t24;

    // 0x1414ccccf: mov rax, rsi
    rax = v3986;

    // 0x1414cccd2: xor rax, r14
    rax = t25;

    // 0x1414cccd5: imul rax, r14
    rax = t26;

    // 0x1414cccd9: mov rcx, rax
    rcx = v4195;

    // 0x1414cccdc: shr rcx, 0x3c
    rcx = t27;

    // 0x1414ccce0: mov r12, rax
    r12 = v4195;

    // 0x1414ccce3: shr r12, 0x20
    r12 = t28;

    // 0x1414ccce7: shr r12, cl
    r12 = t29;

    // 0x1414cccf4: xor rcx, r11
    rcx = t30;

    // 0x1414cccf7: xor r12, rax
    r12 = t31;

    // 0x1414cccfa: imul r12, r14
    r12 = t32;

    // 0x1414cccfe: xor r12, r15
    r12 = t33;

    // 0x1414ccd0b: xor rax, r12
    rax = t34;

    // 0x1414ccd0e: imul r9, qword ptr [rbp - 0x20]
    r9 = v3560;

    // 0x1414ccd21: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3038;

    // 0x1414ccd25: mov r11, qword ptr [rbp - 0x10]
    r11 = v3821;

    // 0x1414ccd29: imul r11, rdx
    r11 = v4284;

    // 0x1414ccd34: mov r11, qword ptr [rbp - 0x18]
    r11 = v3898;

    // 0x1414ccd38: imul r11, rdx
    r11 = v4309;

    // 0x1414ccd40: mov r11, qword ptr [rbp - 0x28]
    r11 = v3946;

    // 0x1414ccd44: imul r11, rdx
    r11 = v4326;

    // 0x1414ccd4f: or rax, rcx
    rax = t35;

    // 0x1414ccd52: sete r12b
    r12 = t36;

    // 0x1414ccd60: mov r11, rsi
    r11 = v3986;

    // 0x1414ccd63: xor r11, rax
    r11 = t37;

    // 0x1414ccd66: imul r11, rax
    r11 = t38;

    // 0x1414ccd6a: mov rcx, r11
    rcx = v4370;

    // 0x1414ccd6d: shr rcx, 0x3c
    rcx = t39;

    // 0x1414ccd71: mov r14, r11
    r14 = v4370;

    // 0x1414ccd74: shr r14, 0x20
    r14 = t40;

    // 0x1414ccd78: shr r14, cl
    r14 = t41;

    // 0x1414ccd7b: xor r14, r11
    r14 = t42;

    // 0x1414ccd7e: imul r14, rax
    r14 = t43;

    // 0x1414ccd82: xor r14, r15
    r14 = t44;

    // 0x1414ccd94: sete cl
    rcx = t45;

    // 0x1414ccd97: mov rax, rcx
    rax = v4434;

    // 0x1414ccda4: mov r11, rsi
    r11 = v3986;

    // 0x1414ccda7: xor r11, rdx
    r11 = t46;

    // 0x1414ccdaa: imul r11, rdx
    r11 = t47;

    // 0x1414ccdae: mov rcx, r11
    rcx = v4449;

    // 0x1414ccdb1: shr rcx, 0x3c
    rcx = t48;

    // 0x1414ccdb5: mov r15, r11
    r15 = v4449;

    // 0x1414ccdb8: shr r15, 0x20
    r15 = t49;

    // 0x1414ccdbc: shr r15, cl
    r15 = t50;

    // 0x1414ccdbf: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2792;

    // 0x1414ccdc3: mov r14, qword ptr [rcx]
    r14 = v2710;

    // 0x1414ccdcd: mov r14, qword ptr [rcx + 8]
    r14 = v2048;

    // 0x1414ccdd8: mov r14, qword ptr [rcx + 0x30]
    r14 = v2050;

    // 0x1414ccde3: mov r14, qword ptr [rcx + 0x50]
    r14 = v2054;

    // 0x1414ccdee: mov r14, qword ptr [rcx + 0xe8]
    r14 = v2051;

    // 0x1414ccdf9: mov r14, qword ptr [rcx + 0x150]
    r14 = v2403;

    // 0x1414cce07: mov r14, qword ptr [rcx + 0x158]
    r14 = v2059;

    // 0x1414cce12: mov r14, qword ptr [rcx + 0x170]
    r14 = v2049;

    // 0x1414cce2e: and eax, r12d
    rax = t51;

    // 0x1414cce31: mov r12, rax
    r12 = v4598;

    // 0x1414cce38: xor r15, r11
    r15 = t52;

    // 0x1414cce3b: imul r15, rdx
    r15 = t53;

    // 0x1414cce49: mov rdx, rsi
    rdx = v3986;

    // 0x1414cce4c: mov r10, rsi
    r10 = v3986;

    // 0x1414cce4f: xor r10, rax
    r10 = t54;

    // 0x1414cce52: imul r10, rax
    r10 = t55;

    // 0x1414cce56: mov rcx, r10
    rcx = v4642;

    // 0x1414cce59: shr rcx, 0x3c
    rcx = t56;

    // 0x1414cce5d: mov r9, r10
    r9 = v4642;

    // 0x1414cce60: shr r9, 0x20
    r9 = t57;

    // 0x1414cce64: shr r9, cl
    r9 = t58;

    // 0x1414cce67: xor r9, r10
    r9 = t59;

    // 0x1414cce6a: imul r9, rax
    r9 = t60;

    // 0x1414cce6e: xor r15, r9
    r15 = t61;

    // 0x1414cce7b: mov r10, rsi
    r10 = v3986;

    // 0x1414cce7e: xor r10, rax
    r10 = t62;

    // 0x1414cce81: imul r10, rax
    r10 = t63;

    // 0x1414cce85: mov rcx, r10
    rcx = v4700;

    // 0x1414cce88: shr rcx, 0x3c
    rcx = t64;

    // 0x1414cce8c: mov r14, r10
    r14 = v4700;

    // 0x1414cce8f: shr r14, 0x20
    r14 = t65;

    // 0x1414cce93: shr r14, cl
    r14 = t66;

    // 0x1414ccea0: xor rcx, r15
    rcx = t67;

    // 0x1414ccea3: xor r14, r10
    r14 = t68;

    // 0x1414ccea6: imul r14, rax
    r14 = t69;

    // 0x1414cceaa: xor r14, r9
    r14 = t70;

    // 0x1414cceb7: xor r11, r14
    r11 = t71;

    // 0x1414cceba: or r11, rcx
    r11 = t72;

    // 0x1414ccec7: mov r10, rsi
    r10 = v3986;

    // 0x1414cced1: xor r10, rax
    r10 = t73;

    // 0x1414cced4: imul r10, rax
    r10 = t74;

    // 0x1414cced8: mov rcx, r10
    rcx = v4794;

    // 0x1414ccedb: shr rcx, 0x3c
    rcx = t75;

    // 0x1414ccedf: mov r14, r10
    r14 = v4794;

    // 0x1414ccee2: shr r14, 0x20
    r14 = t76;

    // 0x1414ccee6: shr r14, cl
    r14 = t77;

    // 0x1414ccee9: xor r14, r10
    r14 = t78;

    // 0x1414cceec: imul r14, rax
    r14 = t79;

    // 0x1414ccef0: xor r14, r9
    r14 = t80;

    // 0x1414ccefd: xor rax, r14
    rax = t81;

    // 0x1414ccf00: imul r8, r12
    r8 = t82;

    // 0x1414ccf04: mov r12, qword ptr [rbp - 0x38]
    r12 = v2796;

    // 0x1414ccf0b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2848;

    // 0x1414ccf1f: sub r10, r8
    r10 = t83;

    // 0x1414ccf22: imul r10, rcx
    r10 = v4880;

    // 0x1414ccf29: or rax, r11
    rax = t84;

    // 0x1414ccf36: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3658;

    // 0x1414ccf3a: mov rax, qword ptr [rax + rcx]
    rax = v4264;

    // 0x1414ccf4f: mov rax, qword ptr [rax + r13]
    rax = v4264;

    // 0x1414ccf5a: mov rax, qword ptr [rbp - 0x10]
    rax = v4286;

    // 0x1414ccf62: mov rax, qword ptr [rbp - 0x18]
    rax = v4311;

    // 0x1414ccf6e: sete r14b
    r14 = t85;

    // 0x1414ccf7c: xor rdx, rax
    rdx = t86;

    // 0x1414ccf7f: imul rdx, rax
    rdx = t87;

    // 0x1414ccf83: mov rcx, rdx
    rcx = v4968;

    // 0x1414ccf86: shr rcx, 0x3c
    rcx = t88;

    // 0x1414ccf8a: mov rdi, rdx
    rdi = v4968;

    // 0x1414ccf8d: shr rdi, 0x20
    rdi = t89;

    // 0x1414ccf91: shr rdi, cl
    rdi = t90;

    // 0x1414ccf94: and r14d, esi
    r14 = t91;

    // 0x1414ccf9b: xor rdi, rdx
    rdi = t92;

    // 0x1414ccf9e: imul rdi, rax
    rdi = t93;

    // 0x1414ccfa2: xor rdi, r9
    rdi = t94;

    // 0x1414ccfa9: add r10, r8
    r10 = t95;

    // 0x1414ccfac: mov rax, rdi
    rax = v5027;

    // 0x1414ccfaf: sub rax, r10
    rax = t96;

    // 0x1414ccfbc: add rcx, rax
    rcx = t97;

    // 0x1414ccfbf: imul rcx, r14
    rcx = t98;

    // 0x1414ccfc3: add rcx, r10
    rcx = t99;

    // 0x1414ccfc6: mov r8, rcx
    r8 = v5077;

    // 0x1414ccfd3: mov r10, qword ptr [rbp - 0x68]
    r10 = v4532;

    // 0x1414ccfd7: mov rax, r10
    rax = v5089;

    // 0x1414ccfda: xor rax, rsi
    rax = t100;

    // 0x1414ccfdd: imul rax, rsi
    rax = t101;

    // 0x1414ccfe1: mov rcx, rax
    rcx = v5100;

    // 0x1414ccfe4: shr rcx, 0x3c
    rcx = t102;

    // 0x1414ccfe8: mov rdx, rax
    rdx = v5100;

    // 0x1414ccfeb: shr rdx, 0x20
    rdx = t103;

    // 0x1414ccfef: shr rdx, cl
    rdx = t104;

    // 0x1414ccff2: xor rdx, rax
    rdx = t105;

    // 0x1414ccfff: mov r9, r10
    r9 = v5089;

    // 0x1414cd002: xor r9, rdi
    r9 = t106;

    // 0x1414cd005: imul r9, rdi
    r9 = t107;

    // 0x1414cd009: mov rcx, r9
    rcx = v5147;

    // 0x1414cd00c: shr rcx, 0x3c
    rcx = t108;

    // 0x1414cd010: mov rax, r9
    rax = v5147;

    // 0x1414cd013: shr rax, 0x20
    rax = t109;

    // 0x1414cd017: shr rax, cl
    rax = t110;

    // 0x1414cd01a: imul rdx, rsi
    rdx = t111;

    // 0x1414cd01e: xor rax, r9
    rax = t112;

    // 0x1414cd021: imul rax, rdi
    rax = t113;

    // 0x1414cd025: xor rdx, rax
    rdx = t114;

    // 0x1414cd032: mov rdi, r10
    rdi = v5089;

    // 0x1414cd035: mov rbx, r10
    rbx = v5089;

    // 0x1414cd038: xor rdi, rsi
    rdi = t115;

    // 0x1414cd03b: imul rdi, rsi
    rdi = t116;

    // 0x1414cd03f: mov rcx, rdi
    rcx = v5211;

    // 0x1414cd042: shr rcx, 0x3c
    rcx = t117;

    // 0x1414cd046: mov r9, rdi
    r9 = v5211;

    // 0x1414cd049: shr r9, 0x20
    r9 = t118;

    // 0x1414cd04d: shr r9, cl
    r9 = t119;

    // 0x1414cd05a: xor rcx, rdx
    rcx = t120;

    // 0x1414cd05d: mov rdx, rcx
    rdx = v5242;

    // 0x1414cd067: xor r9, rdi
    r9 = t121;

    // 0x1414cd06a: imul r9, rsi
    r9 = t122;

    // 0x1414cd06e: xor r9, rax
    r9 = t123;

    // 0x1414cd07b: xor rsi, r9
    rsi = t124;

    // 0x1414cd088: mov r13, r12
    r13 = v4854;

    // 0x1414cd08b: mov r14, qword ptr [rbp - 0x20]
    r14 = v2926;

    // 0x1414cd09c: sub r10, r8
    r10 = t125;

    // 0x1414cd0a6: imul r10, rcx
    r10 = v5315;

    // 0x1414cd0aa: mov rcx, rdx
    rcx = v5249;

    // 0x1414cd0ad: or rcx, rsi
    rcx = t126;

    // 0x1414cd0b0: sete dl
    rdx = t127;

    // 0x1414cd0bd: mov rdi, rbx
    rdi = v5202;

    // 0x1414cd0c0: xor rdi, rsi
    rdi = t128;

    // 0x1414cd0c3: imul rdi, rsi
    rdi = t129;

    // 0x1414cd0c7: mov rcx, rdi
    rcx = v5362;

    // 0x1414cd0ca: shr rcx, 0x3c
    rcx = t130;

    // 0x1414cd0ce: mov r9, rdi
    r9 = v5362;

    // 0x1414cd0d1: shr r9, 0x20
    r9 = t131;

    // 0x1414cd0d5: shr r9, cl
    r9 = t132;

    // 0x1414cd0d8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4328;

    // 0x1414cd0dc: mov r15, qword ptr [rbp - 0x48]
    r15 = v4028;

    // 0x1414cd0e8: and dl, r14b
    rdx = t133;

    // 0x1414cd0eb: xor r9, rdi
    r9 = t134;

    // 0x1414cd0ee: imul r9, rsi
    r9 = t135;

    // 0x1414cd0f2: xor r9, rax
    r9 = t136;

    // 0x1414cd0ff: xor rcx, r9
    rcx = t137;

    // 0x1414cd10e: sete sil
    rsi = t138;

    // 0x1414cd112: movzx ecx, dl
    rcx = t139;

    // 0x1414cd115: and esi, ecx
    rsi = t140;

    // 0x1414cd117: mov r15, rsi
    r15 = v5462;

    // 0x1414cd128: mov rsi, rbx
    rsi = v5202;

    // 0x1414cd12b: xor rsi, rdx
    rsi = t141;

    // 0x1414cd12e: imul rsi, rdx
    rsi = t142;

    // 0x1414cd132: mov rcx, rsi
    rcx = v5493;

    // 0x1414cd135: shr rcx, 0x3c
    rcx = t143;

    // 0x1414cd139: mov rdi, rsi
    rdi = v5493;

    // 0x1414cd13c: shr rdi, 0x20
    rdi = t144;

    // 0x1414cd140: shr rdi, cl
    rdi = t145;

    // 0x1414cd143: xor rdi, rsi
    rdi = t146;

    // 0x1414cd146: imul rdi, rdx
    rdi = t147;

    // 0x1414cd14a: xor rdi, rax
    rdi = t148;

    // 0x1414cd151: mov rax, rdi
    rax = v5533;

    // 0x1414cd154: mov rsi, r8
    rsi = v5085;

    // 0x1414cd15e: sub rax, r8
    rax = t149;

    // 0x1414cd161: sub rax, r10
    rax = t150;

    // 0x1414cd16e: add r8, rax
    r8 = t151;

    // 0x1414cd17b: mov r14, qword ptr [rbp - 0x90]
    r14 = v3080;

    // 0x1414cd182: mov rdi, r14
    rdi = v5594;

    // 0x1414cd185: xor rdi, rdx
    rdi = v5592;

    // 0x1414cd18c: mov rcx, rdi
    rcx = v5605;

    // 0x1414cd193: mov rax, rdi
    rax = v5605;

    // 0x1414cd1aa: mov rbx, r14
    rbx = v5594;

    // 0x1414cd1ad: xor rbx, r9
    rbx = v5641;

    // 0x1414cd1b4: mov rcx, rbx
    rcx = v5652;

    // 0x1414cd1bb: mov rdi, rbx
    rdi = v5652;

    // 0x1414cd1dd: mov r9, r14
    r9 = v5594;

    // 0x1414cd1e0: xor r9, rdx
    r9 = v5703;

    // 0x1414cd1e7: mov rcx, r9
    rcx = v5714;

    // 0x1414cd1ee: mov rbx, r9
    rbx = v5714;

    // 0x1414cd21c: imul r8, r15
    r8 = t152;

    // 0x1414cd220: mov rdi, r13
    rdi = v5302;

    // 0x1414cd22a: mov r9, qword ptr [rbp - 0x70]
    r9 = v3038;

    // 0x1414cd231: lea rbx, [r10 + r8]
    rbx = t153;

    // 0x1414cd235: add rbx, rsi
    rbx = t154;

    // 0x1414cd242: sub r13, rbx
    r13 = t155;

    // 0x1414cd24d: imul r13, rsi
    r13 = v5815;

    // 0x1414cd261: mov r15, r14
    r15 = v5594;

    // 0x1414cd264: mov rsi, r14
    rsi = v5594;

    // 0x1414cd267: xor r15, rdi
    r15 = v5849;

    // 0x1414cd26e: mov rcx, r15
    rcx = v5862;

    // 0x1414cd275: mov r14, r15
    r14 = v5862;

    // 0x1414cd2aa: xor rsi, r14
    rsi = v5935;

    // 0x1414cd2b1: mov rcx, rsi
    rcx = v5944;

    // 0x1414cd2b8: mov r9, rsi
    r9 = v5944;

    // 0x1414cd2d2: mov rax, r9
    rax = v5993;

    // 0x1414cd2d5: sub rax, qword ptr [rbp - 0xa0]
    rax = t156;

    // 0x1414cd2dc: sub rax, r10
    rax = t157;

    // 0x1414cd2df: sub rax, r8
    rax = t158;

    // 0x1414cd2e2: sub rax, r13
    rax = t159;

    // 0x1414cd2ef: add rcx, rax
    rcx = t160;

    // 0x1414cd2f2: add rbx, qword ptr [rbp - 0x88]
    rbx = t161;

    // 0x1414cd2f9: add rbx, r13
    rbx = t162;

    // 0x1414cd30a: add rbx, rax
    rbx = t163;

    // 0x1414cd312: add rbx, rax
    rbx = t164;

    // 0x1414cd315: add rbx, rcx
    rbx = v6076;

    // 0x1414cd322: mov rax, qword ptr [rbp - 0xc8]
    rax = v4493;

    // 0x1414cd329: imul rsi, rax
    rsi = t165;

    // 0x1414cd337: imul r8, rax
    r8 = t166;

    // 0x1414cd33b: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3986;

    // 0x1414cd342: sub rax, r14
    rax = t167;

    // 0x1414cd345: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4598;

    // 0x1414cd349: imul rdx, rax
    rdx = t168;

    // 0x1414cd34d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4860;

    // 0x1414cd351: or rcx, qword ptr [rbp - 0x18]
    rcx = t169;

    // 0x1414cd359: lea rdi, [rdx + r14]
    rdi = t170;

    // 0x1414cd35d: sub rsi, rdi
    rsi = t171;

    // 0x1414cd360: imul rsi, rcx
    rsi = t172;

    // 0x1414cd364: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2796;

    // 0x1414cd36e: mov r10, r11
    r10 = v4940;

    // 0x1414cd374: sub r8, rdi
    r8 = t173;

    // 0x1414cd377: sub r10, rdi
    r10 = t174;

    // 0x1414cd37a: lea rcx, [rdi + rsi]
    rcx = t175;

    // 0x1414cd37e: sub r8, rsi
    r8 = t176;

    // 0x1414cd381: sub r10, rsi
    r10 = t177;

    // 0x1414cd384: add rsi, rdx
    rsi = t178;

    // 0x1414cd387: sub rax, rsi
    rax = t179;

    // 0x1414cd38a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5323;

    // 0x1414cd38e: or rdx, qword ptr [rbp - 0x28]
    rdx = t180;

    // 0x1414cd396: imul r8, rdx
    r8 = t181;

    // 0x1414cd39a: add rcx, r8
    rcx = t182;

    // 0x1414cd39d: sub r10, r8
    r10 = t183;

    // 0x1414cd3a0: sub rax, r8
    rax = t184;

    // 0x1414cd3a3: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5823;

    // 0x1414cd3a7: imul r10, rdi
    r10 = v6264;

    // 0x1414cd3ab: add rcx, r10
    rcx = t185;

    // 0x1414cd3ae: sub rax, r10
    rax = t186;

    // 0x1414cd3b5: add rax, rcx
    rax = v6286;

    // 0x1414cd3b8: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5435;

    // 0x1414cd3bf: or r10, qword ptr [rbp - 0xb0]
    r10 = t187;

    // 0x1414cd3c6: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4558;

    // 0x1414cd3ca: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4506;

    // 0x1414cd3d1: sub rsi, rdx
    rsi = t188;

    // 0x1414cd3d4: mov cl, byte ptr [rbp - 2]
    rcx = t189;

    // 0x1414cd3d7: or cl, r12b
    rcx = t190;

    // 0x1414cd3e0: or rcx, r15
    rcx = v5975;

    // 0x1414cd3e7: add rsi, rdx
    rsi = v6323;

    // 0x1414cd3ea: sub r14, r11
    r14 = v6106;

    // 0x1414cd3ed: mov r8, r15
    r8 = v5975;

    // 0x1414cd3f0: or r8, rdi
    r8 = v6280;

    // 0x1414cd3f3: mov dl, byte ptr [rbp - 1]
    rdx = t191;

    // 0x1414cd3f9: or r10, qword ptr [rbp - 0xb8]
    r10 = t192;

    // 0x1414cd400: mov r13, qword ptr [rbp - 0x60]
    r13 = v2792;

    // 0x1414cd410: setne al
    rax = t193;

    // 0x1414cd413: or al, dl
    rax = t193;

    // 0x1414cd415: and al, r12b
    rax = t194;

    // 0x1414cd418: movzx eax, al
    rax = t195;

    // 0x1414cd41b: or rax, r8
    rax = t196;

    // 0x1414cd41e: mov rdx, r14
    rdx = v6372;

    // 0x1414cd421: imul rdx, rax
    rdx = t197;

    // 0x1414cd425: add rdx, r11
    rdx = v6469;

    // 0x1414cd42f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6124;

    // 0x1414cd433: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2794;

    // 0x1414cd43a: imul rdx, rdi
    rdx = t198;

    // 0x1414cd448: imul rsi, rdx
    rsi = t199;

    // 0x1414cd44c: add rsi, rdi
    rsi = t200;

    // 0x1414cd459: imul rdi, rdx
    rdi = t201;

    // 0x1414cd45d: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2954;

    // 0x1414cd464: add rdx, rdi
    rdx = t202;

    // 0x1414cd467: imul rdx, qword ptr [rbp - 0x10]
    rdx = t203;

    // 0x1414cd46c: add rsi, rdx
    rsi = t204;

    // 0x1414cd46f: sub rdi, rdx
    rdi = t205;

    // 0x1414cd472: imul rdi, r8
    rdi = v6542;

    // 0x1414cd476: add rdi, rsi
    rdi = t206;

    // 0x1414cd480: mov rdx, r11
    rdx = v4940;

    // 0x1414cd483: mov r12, qword ptr [rbp - 0xe8]
    r12 = v4519;

    // 0x1414cd48a: or rdx, r12
    rdx = v6575;

    // 0x1414cd48d: lea rsi, [r11 + r12]
    rsi = v6575;

    // 0x1414cd491: mov rdi, rsi
    rdi = v6584;

    // 0x1414cd4a1: mov r10, r11
    r10 = v4940;

    // 0x1414cd4a7: and rdi, rdx
    rdi = t207;

    // 0x1414cd4ae: shr r12, 0x22
    r12 = t208;

    // 0x1414cd4b5: or r14d, r12d
    r14 = t209;

    // 0x1414cd4bb: adc r11d, r12d
    r11 = t210;

    // 0x1414cd4c4: sbb r11d, r14d
    r11 = t211;

    // 0x1414cd4c7: shl r11, 0x22
    r11 = t212;

    // 0x1414cd4cb: or r11, rsi
    r11 = v6679;

    // 0x1414cd4ce: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4532;

    // 0x1414cd4d2: sub rdx, r11
    rdx = t213;

    // 0x1414cd4d9: add rdx, r11
    rdx = v6686;

    // 0x1414cd4ed: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3080;

    // 0x1414cd506: mov r10, qword ptr [rbp - 0x98]
    r10 = v3521;

    // 0x1414cd510: mov r11, qword ptr [rbp - 0x80]
    r11 = v4598;

    // 0x1414cd514: imul r11, rdi
    r11 = t214;

    // 0x1414cd518: add r10, r11
    r10 = t215;

    // 0x1414cd51b: sub rdx, r10
    rdx = t216;

    // 0x1414cd51e: mov r14, qword ptr [rbp - 0x30]
    r14 = v6124;

    // 0x1414cd522: imul rdx, r14
    rdx = t217;

    // 0x1414cd526: sub rsi, r10
    rsi = t216;

    // 0x1414cd529: add r10, rdx
    r10 = t218;

    // 0x1414cd52c: sub rsi, rdx
    rsi = t219;

    // 0x1414cd52f: add rdx, r11
    rdx = t220;

    // 0x1414cd532: sub rdi, rdx
    rdi = t221;

    // 0x1414cd535: mov r11, qword ptr [rbp - 0x10]
    r11 = v6234;

    // 0x1414cd539: imul rsi, r11
    rsi = t222;

    // 0x1414cd53d: add r10, rsi
    r10 = t223;

    // 0x1414cd540: sub rdi, rsi
    rdi = t224;

    // 0x1414cd543: imul rdi, r8
    rdi = v6832;

    // 0x1414cd547: add rdi, r10
    rdi = t225;

    // 0x1414cd551: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4545;

    // 0x1414cd558: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4910;

    // 0x1414cd55f: sub rdx, rsi
    rdx = t226;

    // 0x1414cd562: imul rdx, rax
    rdx = t227;

    // 0x1414cd566: add rdx, rsi
    rdx = t228;

    // 0x1414cd570: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4558;

    // 0x1414cd574: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4925;

    // 0x1414cd57b: sub rdx, rsi
    rdx = t229;

    // 0x1414cd57e: imul rdx, rax
    rdx = t230;

    // 0x1414cd582: add rdx, rsi
    rdx = t231;

    // 0x1414cd58c: mov rax, qword ptr [rbp - 0xf8]
    rax = v4571;

    // 0x1414cd593: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4944;

    // 0x1414cd597: sub rax, rdx
    rax = v6933;

    // 0x1414cd59e: add rax, rdx
    rax = v6935;

    // 0x1414cd5b2: add rax, qword ptr [rbp - 0x50]
    rax = t232;

    // 0x1414cd5b6: imul rax, qword ptr [rbp - 0x18]
    rax = t233;

    // 0x1414cd5bb: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4480;

    // 0x1414cd5c5: sub rdx, rax
    rdx = t234;

    // 0x1414cd5d2: add rcx, rdx
    rcx = t235;

    // 0x1414cd5d5: imul rcx, r11
    rcx = t236;

    // 0x1414cd5d9: sub r9, rax
    r9 = t237;

    // 0x1414cd5dc: sub r9, rcx
    r9 = t238;

    // 0x1414cd5e9: add rdx, r9
    rdx = t239;

    // 0x1414cd5ec: add rax, rdi
    rax = t240;

    // 0x1414cd5ef: add rax, rcx
    rax = t241;

    // 0x1414cd5fc: add rcx, rax
    rcx = t242;

    // 0x1414cd603: add rcx, rdx
    rcx = v7058;

    // 0x1414cd639: add rax, qword ptr [rbp - 0x48]
    rax = t243;

    // 0x1414cd63d: imul rax, qword ptr [rbp - 0x28]
    rax = t244;

    // 0x1414cd642: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3769;

    // 0x1414cd649: mov rdx, rdi
    rdx = v6982;

    // 0x1414cd65c: add rcx, rax
    rcx = t245;

    // 0x1414cd678: mov rdx, r14
    rdx = v6772;

    // 0x1414cd67b: imul rdi, r14
    rdi = t246;

    // 0x1414cd689: add rax, rdi
    rax = t247;

    // 0x1414cd68c: imul rax, r11
    rax = t248;

    // 0x1414cd690: sub rdi, rax
    rdi = t249;

    // 0x1414cd69d: add rcx, rdi
    rcx = t250;

    // 0x1414cd6a0: imul rcx, qword ptr [rbp - 0x20]
    rcx = v7216;

    // 0x1414cd6af: imul rdx, r8
    rdx = t251;

    // 0x1414cd6b3: sub rdi, rcx
    rdi = t252;

    // 0x1414cd6b6: add rdi, r8
    rdi = t253;

    // 0x1414cd6bd: add rdx, rsi
    rdx = t254;

    // 0x1414cd6c0: add rdx, rax
    rdx = t255;

    // 0x1414cd6c3: add rdx, rcx
    rdx = t256;

    // 0x1414cd6c6: add rdx, rdi
    rdx = v7270;

    // 0x1414cd6d3: add rax, rdx
    rax = t257;

    // 0x1414cd6d6: add rax, rbx
    rax = t258;

    // 0x1414cd6d9: mov r12, r13
    r12 = v6405;

    // 0x1414cd6e3: pop rbp
    rbp = v2057;

    // 0x1404177c0: mov rsp, r12
    rsp = v7304;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6306;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6364;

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
    rsi = v6473;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6707;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6844;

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
    rbx = v6879;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6914;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6949;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7338;

    // 0x14014ff7b: mov rax, rcx
    rax = v7332;

    // 0x14014ff88: mov r10, rsi
    r10 = v7466;

    // 0x14014ff8b: imul r10, r8
    r10 = t259;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7474;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t260;

    // 0x14014ff96: mov rcx, r10
    rcx = v7474;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t261;

    // 0x14014ff9d: shr rbx, cl
    rbx = t262;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7388;

    // 0x14014ffa3: xor rbx, r10
    rbx = t263;

    // 0x14014ffa6: imul rbx, r8
    rbx = t264;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t265;

    // 0x14014ffad: shl rax, 0x30
    rax = t266;

    // 0x14014ffb1: or rax, r9
    rax = t267;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t268;

    // 0x14014ffc9: neg rcx
    rcx = t269;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t270;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t271;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t272;

    // 0x14014fff8: imul rdx, rbx
    rdx = t273;

    // 0x140150003: sub r9, rdx
    r9 = t274;

    // 0x140150006: mov rdx, rax
    rdx = v7530;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t275;
    *(uint8_t*)0x7fff001fee4e = t276;
    *(uint8_t*)0x7fff001fee4d = t277;
    *(uint8_t*)0x7fff001fee4c = t278;
    *(uint8_t*)0x7fff001fee4b = t279;
    *(uint8_t*)0x7fff001fee4a = t280;
    *(uint8_t*)0x7fff001fee49 = t281;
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
    *(uint8_t*)0x7fff001fee77 = t282;
    *(uint8_t*)0x7fff001fee76 = t283;
    *(uint8_t*)0x7fff001fee75 = t284;
    *(uint8_t*)0x7fff001fee74 = t285;
    *(uint8_t*)0x7fff001fee73 = t286;
    *(uint8_t*)0x7fff001fee72 = t287;
    *(uint8_t*)0x7fff001fee71 = t288;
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
    *(uint8_t*)0x7fff001fee97 = t289;
    *(uint8_t*)0x7fff001fee96 = t290;
    *(uint8_t*)0x7fff001fee95 = t291;
    *(uint8_t*)0x7fff001fee94 = t292;
    *(uint8_t*)0x7fff001fee93 = t293;
    *(uint8_t*)0x7fff001fee92 = t294;
    *(uint8_t*)0x7fff001fee91 = t295;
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
    *(uint8_t*)0x7fff001feecf = t296;
    *(uint8_t*)0x7fff001feece = t297;
    *(uint8_t*)0x7fff001feecd = t298;
    *(uint8_t*)0x7fff001feecc = t299;
    *(uint8_t*)0x7fff001feecb = t300;
    *(uint8_t*)0x7fff001feeca = t301;
    *(uint8_t*)0x7fff001feec9 = t302;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t303;
    *(uint8_t*)0x7fff001fee26 = t304;
    *(uint8_t*)0x7fff001fee25 = t305;
    *(uint8_t*)0x7fff001fee24 = t306;
    *(uint8_t*)0x7fff001fee23 = t307;
    *(uint8_t*)0x7fff001fee22 = t308;
    *(uint8_t*)0x7fff001fee21 = t309;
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
    *(uint8_t*)0x7fff001fef2f = t310;
    *(uint8_t*)0x7fff001fef2e = t311;
    *(uint8_t*)0x7fff001fef2d = t312;
    *(uint8_t*)0x7fff001fef2c = t313;
    *(uint8_t*)0x7fff001fef2b = t314;
    *(uint8_t*)0x7fff001fef2a = t315;
    *(uint8_t*)0x7fff001fef29 = t316;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t317;
    *(uint8_t*)0x7fff001fef3e = t318;
    *(uint8_t*)0x7fff001fef3d = t319;
    *(uint8_t*)0x7fff001fef3c = t320;
    *(uint8_t*)0x7fff001fef3b = t321;
    *(uint8_t*)0x7fff001fef3a = t322;
    *(uint8_t*)0x7fff001fef39 = t323;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t324;
    *(uint8_t*)0x7fff001fef46 = t325;
    *(uint8_t*)0x7fff001fef45 = t326;
    *(uint8_t*)0x7fff001fef44 = t327;
    *(uint8_t*)0x7fff001fef43 = t328;
    *(uint8_t*)0x7fff001fef42 = t329;
    *(uint8_t*)0x7fff001fef41 = t330;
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
    *(uint8_t*)0x7fff001fef67 = t331;
    *(uint8_t*)0x7fff001fef66 = t332;
    *(uint8_t*)0x7fff001fef65 = t333;
    *(uint8_t*)0x7fff001fef64 = t334;
    *(uint8_t*)0x7fff001fef63 = t335;
    *(uint8_t*)0x7fff001fef62 = t336;
    *(uint8_t*)0x7fff001fef61 = t337;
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
    *(uint8_t*)0x7fff001fef97 = t338;
    *(uint8_t*)0x7fff001fef96 = t339;
    *(uint8_t*)0x7fff001fef95 = t340;
    *(uint8_t*)0x7fff001fef94 = t341;
    *(uint8_t*)0x7fff001fef93 = t342;
    *(uint8_t*)0x7fff001fef92 = t343;
    *(uint8_t*)0x7fff001fef91 = t344;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t345;
    *(uint8_t*)0x7fff001fef9e = t346;
    *(uint8_t*)0x7fff001fef9d = t347;
    *(uint8_t*)0x7fff001fef9c = t348;
    *(uint8_t*)0x7fff001fef9b = t349;
    *(uint8_t*)0x7fff001fef9a = t350;
    *(uint8_t*)0x7fff001fef99 = t351;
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
    *(uint8_t*)0x7fff001fefb7 = t352;
    *(uint8_t*)0x7fff001fefb6 = t353;
    *(uint8_t*)0x7fff001fefb5 = t354;
    *(uint8_t*)0x7fff001fefb4 = t355;
    *(uint8_t*)0x7fff001fefb3 = t356;
    *(uint8_t*)0x7fff001fefb2 = t357;
    *(uint8_t*)0x7fff001fefb1 = t358;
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

    // 0x140436f7b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423144ba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423144cb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414cc84c: push rbp
    *(uint8_t*)0x7fff001fee37 = t331;
    *(uint8_t*)0x7fff001fee36 = t332;
    *(uint8_t*)0x7fff001fee35 = t333;
    *(uint8_t*)0x7fff001fee34 = t334;
    *(uint8_t*)0x7fff001fee33 = t335;
    *(uint8_t*)0x7fff001fee32 = t336;
    *(uint8_t*)0x7fff001fee31 = t337;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414cc86c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x1414cc889: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x8469f195c00b4ac2;

    // 0x1414cc88c: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0xe0;
    *(uint8_t*)0x7fff001fedfe = 0xd;
    *(uint8_t*)0x7fff001fedfd = 0x10;
    *(uint8_t*)0x7fff001fedfc = 0xe2;
    *(uint8_t*)0x7fff001fedfb = 0xbe;
    *(uint8_t*)0x7fff001fedfa = 0x3;
    *(uint8_t*)0x7fff001fedf9 = 0x56;
    *(uint64_t*)0x7fff001fedf8 = v2796;

    // 0x1414cc893: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2848;

    // 0x1414cc8bf: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x7f289a5a65f6cdbb;

    // 0x1414cc8c2: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1414cc8d2: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x7f289a5a65f6cdbc;

    // 0x1414cc8dc: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2926;

    // 0x1414cc8fe: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xd5;
    *(uint8_t*)0x7fff001fed26 = 0xdf;
    *(uint8_t*)0x7fff001fed25 = 0x95;
    *(uint8_t*)0x7fff001fed24 = 0x2b;
    *(uint8_t*)0x7fff001fed23 = 0xbb;
    *(uint8_t*)0x7fff001fed22 = 0xb7;
    *(uint8_t*)0x7fff001fed21 = 0xc0;
    *(uint64_t*)0x7fff001fed20 = v2954;

    // 0x1414cc929: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x3ac24501c2d27023;

    // 0x1414cc92c: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1414cc93d: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x3ac24501c2d27024;

    // 0x1414cc961: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3038;

    // 0x1414cc972: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3080;

    // 0x1414cc9fe: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414cca05: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x3c8ba93;

    // 0x1414cca43: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414cca53: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414cca60: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xfb9eb1;

    // 0x1414cca83: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xb4;
    *(uint8_t*)0x7fff001fed9e = 0x73;
    *(uint8_t*)0x7fff001fed9d = 0xee;
    *(uint8_t*)0x7fff001fed9c = 0x7a;
    *(uint8_t*)0x7fff001fed9b = 0xc7;
    *(uint8_t*)0x7fff001fed9a = 0xc8;
    *(uint8_t*)0x7fff001fed99 = 0xba;
    *(uint64_t*)0x7fff001fed98 = v3521;

    // 0x1414ccae7: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v2794;

    // 0x1414ccb01: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3658;

    // 0x1414ccb68: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3769;

    // 0x1414ccb92: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3821;

    // 0x1414ccbd7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3898;

    // 0x1414ccbff: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3946;

    // 0x1414ccc4f: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4028;

    // 0x1414ccd2d: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4286;

    // 0x1414ccd3c: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v4311;

    // 0x1414ccd48: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v4328;

    // 0x1414ccd91: cmp r14, rax
    *(bytes<0>*)<sym> = t359;

    // 0x1414ccdc6: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0xdb;
    *(uint8_t*)0x7fff001fedae = 0x33;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0xab;
    *(uint8_t*)0x7fff001fedab = 0x5b;
    *(uint8_t*)0x7fff001fedaa = 0xc0;
    *(uint8_t*)0x7fff001feda9 = 0xaf;
    *(uint64_t*)0x7fff001feda8 = v4480;

    // 0x1414ccdd1: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t360;
    *(uint8_t*)0x7fff001fed6e = t361;
    *(uint8_t*)0x7fff001fed6d = t362;
    *(uint8_t*)0x7fff001fed6c = t363;
    *(uint8_t*)0x7fff001fed6b = t364;
    *(uint8_t*)0x7fff001fed6a = t365;
    *(uint8_t*)0x7fff001fed69 = t366;
    *(uint64_t*)0x7fff001fed68 = v4493;

    // 0x1414ccddc: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t367;
    *(uint8_t*)0x7fff001fed66 = t368;
    *(uint8_t*)0x7fff001fed65 = t369;
    *(uint8_t*)0x7fff001fed64 = t370;
    *(uint8_t*)0x7fff001fed63 = t371;
    *(uint8_t*)0x7fff001fed62 = t372;
    *(uint8_t*)0x7fff001fed61 = t373;
    *(uint64_t*)0x7fff001fed60 = v4506;

    // 0x1414ccde7: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t374;
    *(uint8_t*)0x7fff001fed4e = t375;
    *(uint8_t*)0x7fff001fed4d = t376;
    *(uint8_t*)0x7fff001fed4c = t377;
    *(uint8_t*)0x7fff001fed4b = t378;
    *(uint8_t*)0x7fff001fed4a = t379;
    *(uint8_t*)0x7fff001fed49 = t380;
    *(uint64_t*)0x7fff001fed48 = v4519;

    // 0x1414ccdf5: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t381;
    *(uint8_t*)0x7fff001fedce = t382;
    *(uint8_t*)0x7fff001fedcd = t383;
    *(uint8_t*)0x7fff001fedcc = t384;
    *(uint8_t*)0x7fff001fedcb = t385;
    *(uint8_t*)0x7fff001fedca = t386;
    *(uint8_t*)0x7fff001fedc9 = t387;
    *(uint64_t*)0x7fff001fedc8 = v4532;

    // 0x1414cce00: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t388;
    *(uint8_t*)0x7fff001fed46 = t389;
    *(uint8_t*)0x7fff001fed45 = t390;
    *(uint8_t*)0x7fff001fed44 = t391;
    *(uint8_t*)0x7fff001fed43 = t392;
    *(uint8_t*)0x7fff001fed42 = t393;
    *(uint8_t*)0x7fff001fed41 = t394;
    *(uint64_t*)0x7fff001fed40 = v4545;

    // 0x1414cce0e: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t395;
    *(uint8_t*)0x7fff001fedbe = t396;
    *(uint8_t*)0x7fff001fedbd = t397;
    *(uint8_t*)0x7fff001fedbc = t398;
    *(uint8_t*)0x7fff001fedbb = t399;
    *(uint8_t*)0x7fff001fedba = t400;
    *(uint8_t*)0x7fff001fedb9 = t401;
    *(uint64_t*)0x7fff001fedb8 = v4558;

    // 0x1414cce19: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t402;
    *(uint8_t*)0x7fff001fed3e = t403;
    *(uint8_t*)0x7fff001fed3d = t404;
    *(uint8_t*)0x7fff001fed3c = t405;
    *(uint8_t*)0x7fff001fed3b = t406;
    *(uint8_t*)0x7fff001fed3a = t407;
    *(uint8_t*)0x7fff001fed39 = t408;
    *(uint64_t*)0x7fff001fed38 = v4571;

    // 0x1414cce2a: mov qword ptr [rcx + r10], r9
    *(uint8_t*)0x7fff001fedf7 = 0x97;
    *(uint8_t*)0x7fff001fedf6 = 0x7b;
    *(uint8_t*)0x7fff001fedf5 = 0x70;
    *(uint8_t*)0x7fff001fedf4 = 0x21;
    *(uint8_t*)0x7fff001fedf3 = 0x31;
    *(uint8_t*)0x7fff001fedf2 = 0x55;
    *(uint8_t*)0x7fff001fedf1 = 0x80;
    *(uint64_t*)0x7fff001fedf0 = v4264;

    // 0x1414cce2e: and eax, r12d
    *(bytes<0>*)<sym> = t409;

    // 0x1414cce34: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t410;
    *(uint8_t*)0x7fff001fedb6 = t411;
    *(uint8_t*)0x7fff001fedb5 = t412;
    *(uint8_t*)0x7fff001fedb4 = t413;
    *(uint8_t*)0x7fff001fedb3 = t414;
    *(uint8_t*)0x7fff001fedb2 = t415;
    *(uint8_t*)0x7fff001fedb1 = t416;
    *(uint64_t*)0x7fff001fedb0 = v4598;

    // 0x1414cceca: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t417;
    *(uint8_t*)0x7fff001fed76 = t418;
    *(uint8_t*)0x7fff001fed75 = t419;
    *(uint8_t*)0x7fff001fed74 = t420;
    *(uint8_t*)0x7fff001fed73 = t421;
    *(uint8_t*)0x7fff001fed72 = t422;
    *(uint8_t*)0x7fff001fed71 = t423;
    *(uint64_t*)0x7fff001fed70 = v3986;

    // 0x1414ccf11: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4860;

    // 0x1414ccf3e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x97;
    *(uint8_t*)0x7fff001fed5e = 0x7b;
    *(uint8_t*)0x7fff001fed5d = 0x70;
    *(uint8_t*)0x7fff001fed5c = 0x21;
    *(uint8_t*)0x7fff001fed5b = 0x31;
    *(uint8_t*)0x7fff001fed5a = 0x55;
    *(uint8_t*)0x7fff001fed59 = 0x80;
    *(uint64_t*)0x7fff001fed58 = v4910;

    // 0x1414ccf53: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x97;
    *(uint8_t*)0x7fff001fed56 = 0x7b;
    *(uint8_t*)0x7fff001fed55 = 0x70;
    *(uint8_t*)0x7fff001fed54 = 0x21;
    *(uint8_t*)0x7fff001fed53 = 0x31;
    *(uint8_t*)0x7fff001fed52 = 0x55;
    *(uint8_t*)0x7fff001fed51 = 0x80;
    *(uint64_t*)0x7fff001fed50 = v4925;

    // 0x1414ccf6a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4944;

    // 0x1414ccf94: and r14d, esi
    *(bytes<0>*)<sym> = t424;

    // 0x1414ccf97: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t425;
    *(uint8_t*)0x7fff001fee1e = t426;
    *(uint8_t*)0x7fff001fee1d = t427;
    *(uint8_t*)0x7fff001fee1c = t428;
    *(uint8_t*)0x7fff001fee1b = t429;
    *(uint8_t*)0x7fff001fee1a = t430;
    *(uint8_t*)0x7fff001fee19 = t431;
    *(uint64_t*)0x7fff001fee18 = v4998;

    // 0x1414ccfa5: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t432;
    *(uint8_t*)0x7fff001fede6 = t433;
    *(uint8_t*)0x7fff001fede5 = t434;
    *(uint8_t*)0x7fff001fede4 = t435;
    *(uint8_t*)0x7fff001fede3 = t436;
    *(uint8_t*)0x7fff001fede2 = t437;
    *(uint8_t*)0x7fff001fede1 = t438;
    *(uint64_t*)0x7fff001fede0 = v5027;

    // 0x1414cd060: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t439;
    *(uint8_t*)0x7fff001fed7e = t440;
    *(uint8_t*)0x7fff001fed7d = t441;
    *(uint8_t*)0x7fff001fed7c = t442;
    *(uint8_t*)0x7fff001fed7b = t443;
    *(uint8_t*)0x7fff001fed7a = t444;
    *(uint8_t*)0x7fff001fed79 = t445;
    *(uint64_t*)0x7fff001fed78 = v5242;

    // 0x1414cd07e: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t446;
    *(uint8_t*)0x7fff001fed86 = t447;
    *(uint8_t*)0x7fff001fed85 = t448;
    *(uint8_t*)0x7fff001fed84 = t449;
    *(uint8_t*)0x7fff001fed83 = t450;
    *(uint8_t*)0x7fff001fed82 = t451;
    *(uint8_t*)0x7fff001fed81 = t452;
    *(uint64_t*)0x7fff001fed80 = v5282;

    // 0x1414cd0a2: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5323;

    // 0x1414cd0e4: mov qword ptr [rcx + r12], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5393;

    // 0x1414cd102: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t453;
    *(uint8_t*)0x7fff001fed8e = t454;
    *(uint8_t*)0x7fff001fed8d = t455;
    *(uint8_t*)0x7fff001fed8c = t456;
    *(uint8_t*)0x7fff001fed8b = t457;
    *(uint8_t*)0x7fff001fed8a = t458;
    *(uint8_t*)0x7fff001fed89 = t459;
    *(uint64_t*)0x7fff001fed88 = v5435;

    // 0x1414cd112: movzx ecx, dl
    *(bytes<0>*)<sym> = t460;
    *(bytes<0>*)<sym> = t461;

    // 0x1414cd115: and esi, ecx
    *(bytes<0>*)<sym> = t462;

    // 0x1414cd11a: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t463;
    *(uint8_t*)0x7fff001fee0e = t464;
    *(uint8_t*)0x7fff001fee0d = t465;
    *(uint8_t*)0x7fff001fee0c = t466;
    *(uint8_t*)0x7fff001fee0b = t467;
    *(uint8_t*)0x7fff001fee0a = t468;
    *(uint8_t*)0x7fff001fee09 = t469;
    *(uint64_t*)0x7fff001fee08 = v5462;

    // 0x1414cd14d: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t470;
    *(uint8_t*)0x7fff001fedee = t471;
    *(uint8_t*)0x7fff001feded = t472;
    *(uint8_t*)0x7fff001fedec = t473;
    *(uint8_t*)0x7fff001fedeb = t474;
    *(uint8_t*)0x7fff001fedea = t475;
    *(uint8_t*)0x7fff001fede9 = t476;
    *(uint64_t*)0x7fff001fede8 = v5533;

    // 0x1414cd157: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t477;
    *(uint8_t*)0x7fff001fed96 = t478;
    *(uint8_t*)0x7fff001fed95 = t479;
    *(uint8_t*)0x7fff001fed94 = t480;
    *(uint8_t*)0x7fff001fed93 = t481;
    *(uint8_t*)0x7fff001fed92 = t482;
    *(uint8_t*)0x7fff001fed91 = t483;
    *(uint64_t*)0x7fff001fed90 = v5085;

    // 0x1414cd249: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5823;

    // 0x1414cd299: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7eb385eec3afece9;

    // 0x1414cd355: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t484;
    *(uint8_t*)0x7fff001fee06 = t485;
    *(uint8_t*)0x7fff001fee05 = t486;
    *(uint8_t*)0x7fff001fee04 = t487;
    *(uint8_t*)0x7fff001fee03 = t488;
    *(uint8_t*)0x7fff001fee02 = t489;
    *(uint8_t*)0x7fff001fee01 = t490;
    *(uint64_t*)0x7fff001fee00 = v6124;

    // 0x1414cd392: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t491;
    *(uint8_t*)0x7fff001fee26 = t492;
    *(uint8_t*)0x7fff001fee25 = t493;
    *(uint8_t*)0x7fff001fee24 = t494;
    *(uint8_t*)0x7fff001fee23 = t495;
    *(uint8_t*)0x7fff001fee22 = t496;
    *(uint8_t*)0x7fff001fee21 = t497;
    *(uint64_t*)0x7fff001fee20 = v6234;

    // 0x1414cd404: mov qword ptr [r13], rbx
    *(uint8_t*)0x7fff001fee47 = t498;
    *(uint8_t*)0x7fff001fee46 = t499;
    *(uint8_t*)0x7fff001fee45 = t500;
    *(uint8_t*)0x7fff001fee44 = t501;
    *(uint8_t*)0x7fff001fee43 = t502;
    *(uint8_t*)0x7fff001fee42 = t503;
    *(uint8_t*)0x7fff001fee41 = t504;
    *(uint64_t*)0x7fff001fee40 = v6084;

    // 0x1414cd408: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t505;
    *(uint8_t*)0x7fff001fee4e = t506;
    *(uint8_t*)0x7fff001fee4d = t507;
    *(uint8_t*)0x7fff001fee4c = t508;
    *(uint8_t*)0x7fff001fee4b = t509;
    *(uint8_t*)0x7fff001fee4a = t510;
    *(uint8_t*)0x7fff001fee49 = t511;
    *(uint64_t*)0x7fff001fee48 = v6306;

    // 0x1414cd40c: mov qword ptr [r13 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t512;
    *(uint8_t*)0x7fff001fee76 = t513;
    *(uint8_t*)0x7fff001fee75 = t514;
    *(uint8_t*)0x7fff001fee74 = t515;
    *(uint8_t*)0x7fff001fee73 = t516;
    *(uint8_t*)0x7fff001fee72 = t517;
    *(uint8_t*)0x7fff001fee71 = t518;
    *(uint64_t*)0x7fff001fee70 = v6364;

    // 0x1414cd418: movzx eax, al
    *(bytes<0>*)<sym> = t519;
    *(bytes<0>*)<sym> = t520;

    // 0x1414cd428: mov qword ptr [r13 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t521;
    *(uint8_t*)0x7fff001feece = t522;
    *(uint8_t*)0x7fff001feecd = t523;
    *(uint8_t*)0x7fff001feecc = t524;
    *(uint8_t*)0x7fff001feecb = t525;
    *(uint8_t*)0x7fff001feeca = t526;
    *(uint8_t*)0x7fff001feec9 = t527;
    *(uint64_t*)0x7fff001feec8 = v6473;

    // 0x1414cd479: mov qword ptr [r13 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t528;
    *(uint8_t*)0x7fff001feeee = t529;
    *(uint8_t*)0x7fff001feeed = t530;
    *(uint8_t*)0x7fff001feeec = t531;
    *(uint8_t*)0x7fff001feeeb = t532;
    *(uint8_t*)0x7fff001feeea = t533;
    *(uint8_t*)0x7fff001feee9 = t534;
    *(uint64_t*)0x7fff001feee8 = v6554;

    // 0x1414cd4b5: or r14d, r12d
    *(bytes<0>*)<sym> = t535;

    // 0x1414cd4b8: cmp rdi, r10
    *(bytes<0>*)<sym> = v6607;

    // 0x1414cd4bb: adc r11d, r12d
    *(bytes<0>*)<sym> = t536;

    // 0x1414cd4c1: cmp rdi, rsi
    *(bytes<0>*)<sym> = v6607;

    // 0x1414cd4c4: sbb r11d, r14d
    *(bytes<0>*)<sym> = t537;

    // 0x1414cd4dc: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t538;
    *(uint8_t*)0x7fff001fef2e = t539;
    *(uint8_t*)0x7fff001fef2d = t540;
    *(uint8_t*)0x7fff001fef2c = t541;
    *(uint8_t*)0x7fff001fef2b = t542;
    *(uint8_t*)0x7fff001fef2a = t543;
    *(uint8_t*)0x7fff001fef29 = t544;
    *(uint64_t*)0x7fff001fef28 = v6707;

    // 0x1414cd54a: mov qword ptr [r13 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t545;
    *(uint8_t*)0x7fff001fef36 = t546;
    *(uint8_t*)0x7fff001fef35 = t547;
    *(uint8_t*)0x7fff001fef34 = t548;
    *(uint8_t*)0x7fff001fef33 = t549;
    *(uint8_t*)0x7fff001fef32 = t550;
    *(uint8_t*)0x7fff001fef31 = t551;
    *(uint64_t*)0x7fff001fef30 = v6844;

    // 0x1414cd569: mov qword ptr [r13 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t552;
    *(uint8_t*)0x7fff001fef96 = t553;
    *(uint8_t*)0x7fff001fef95 = t554;
    *(uint8_t*)0x7fff001fef94 = t555;
    *(uint8_t*)0x7fff001fef93 = t556;
    *(uint8_t*)0x7fff001fef92 = t557;
    *(uint8_t*)0x7fff001fef91 = t558;
    *(uint64_t*)0x7fff001fef90 = v6879;

    // 0x1414cd585: mov qword ptr [r13 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t559;
    *(uint8_t*)0x7fff001fef9e = t560;
    *(uint8_t*)0x7fff001fef9d = t561;
    *(uint8_t*)0x7fff001fef9c = t562;
    *(uint8_t*)0x7fff001fef9b = t563;
    *(uint8_t*)0x7fff001fef9a = t564;
    *(uint8_t*)0x7fff001fef99 = t565;
    *(uint64_t*)0x7fff001fef98 = v6914;

    // 0x1414cd5a1: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6949;

    // 0x1414cd606: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t566;
    *(uint8_t*)0x7fff001fefde = t567;
    *(uint8_t*)0x7fff001fefdd = t568;
    *(uint8_t*)0x7fff001fefdc = t569;
    *(uint8_t*)0x7fff001fefdb = t570;
    *(uint8_t*)0x7fff001fefda = t571;
    *(uint8_t*)0x7fff001fefd9 = t572;
    *(uint64_t*)0x7fff001fefd8 = v7070;

    // 0x1414cd628: mov qword ptr [r13 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7100;

    // 0x1414cd65f: mov qword ptr [r13 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t573;
    *(uint8_t*)0x7fff001fefee = t574;
    *(uint8_t*)0x7fff001fefed = t575;
    *(uint8_t*)0x7fff001fefec = t576;
    *(uint8_t*)0x7fff001fefeb = t577;
    *(uint8_t*)0x7fff001fefea = t578;
    *(uint8_t*)0x7fff001fefe9 = t579;
    *(uint64_t*)0x7fff001fefe8 = v7155;

    // 0x1404177c3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x77;
    *(uint64_t*)0x7fff001fee38 = 0x1404177c8;

    // 0x1404177d0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x77;
    *(uint64_t*)0x7fff001feff8 = 0x1404177d4;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t580;
    *(uint8_t*)0x7fff001feff6 = t581;
    *(uint8_t*)0x7fff001feff5 = t582;
    *(uint8_t*)0x7fff001feff4 = t583;
    *(uint8_t*)0x7fff001feff3 = t584;
    *(uint8_t*)0x7fff001feff2 = t585;
    *(uint8_t*)0x7fff001feff1 = t586;
    *(uint64_t*)0x7fff001feff0 = v7344;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t587;
    *(uint8_t*)0x7fff001fefee = t588;
    *(uint8_t*)0x7fff001fefed = t589;
    *(uint8_t*)0x7fff001fefec = t590;
    *(uint8_t*)0x7fff001fefeb = t591;
    *(uint8_t*)0x7fff001fefea = t592;
    *(uint8_t*)0x7fff001fefe9 = t593;
    *(uint64_t*)0x7fff001fefe8 = v7352;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t594;
    *(uint8_t*)0x7fff001fefe6 = t595;
    *(uint8_t*)0x7fff001fefe5 = t596;
    *(uint8_t*)0x7fff001fefe4 = t597;
    *(uint8_t*)0x7fff001fefe3 = t598;
    *(uint8_t*)0x7fff001fefe2 = t599;
    *(uint8_t*)0x7fff001fefe1 = t600;
    *(uint64_t*)0x7fff001fefe0 = v7384;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t601;
    *(uint8_t*)0x7fff001fefde = t602;
    *(uint8_t*)0x7fff001fefdd = t603;
    *(uint8_t*)0x7fff001fefdc = t604;
    *(uint8_t*)0x7fff001fefdb = t605;
    *(uint8_t*)0x7fff001fefda = t606;
    *(uint8_t*)0x7fff001fefd9 = t607;
    *(uint64_t*)0x7fff001fefd8 = v7382;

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
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;
```
