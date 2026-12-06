# Devirtualized pseudocode — chain driver_14047d9c5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047d9c5` |
| seed | `0x509f5ca49375b0be` |
| insns_emulated | `3596` |
| expected_insns | `930` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2101b73c49d67d4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 888 |
| raw mem_writes | 6234 |
| stmts after lifting | 1998 |
| constant-only writes before fold | 995 |
| constant-only writes after fold  | 995 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 492 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x2101b73c49d537c
   rcx = 0x150
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2101b73c49d67d6
```

## CSE common sub-expressions

```
    t1 = (v3067 * v2792)
    t2 = zext<?>(v3075)
    t3 = zext<?>(v3078)
    t4 = zext<?>(v3086)
    t5 = zext<?>(v3089)
    t6 = zext<?>(v3108)
    t7 = zext<?>(v3111)
    t8 = zext<?>(v3119)
    t9 = zext<?>(v3128)
   t10 = zext<?>(v3137)
   t11 = zext<?>(v3145)
   t12 = zext<?>(v3153)
   t13 = zext<?>(v3169)
   t14 = zext<?>(v3179)
   t15 = concat(extract<63:16>(v3170), (extract<15:0>(v3169) + zext<?>(v3189)))
   t16 = zext<?>(v3203)
   t17 = zext<?>(v3206)
   t18 = concat(extract<63:16>(v3170), ((extract<15:0>(v3169) + zext<?>(v3189)) - zext<?>(v3216)))
   t19 = zext<?>(v3230)
   t20 = zext<?>(v3238)
   t21 = zext<?>(v3246)
   t22 = zext<?>(v3254)
   t23 = zext<?>(v3257)
   t24 = concat(extract<63:8>(v3258), (extract<7:0>(v3257) + zext<?>(v3267)))
   t25 = concat(extract<63:8>(v3258), ((extract<7:0>(v3257) + zext<?>(v3267)) - zext<?>(v3283)))
   t26 = zext<?>(v3298)
   t27 = zext<?>(v3301)
   t28 = zext<?>(v3309)
   t29 = zext<?>(v3317)
   t30 = (v4193 ^ v4191)
   t31 = (v4195 * v4191)
   t32 = (v4206 >> 0x3c)
   t33 = (v4215 >> 0x20)
   t34 = (v4217 >> (zext<64>(extract<7:0>(v4208)) & 0x3f))
   t35 = (v4224 ^ v4202)
   t36 = (v4240 ^ v4238)
   t37 = (v4242 * v4238)
   t38 = (v4253 >> 0x3c)
   t39 = (v4262 >> 0x20)
   t40 = (v4264 >> (zext<64>(extract<7:0>(v4255)) & 0x3f))
   t41 = (v4280 ^ v4278)
   t42 = (v4282 * v4278)
   t43 = (v4293 >> 0x3c)
   t44 = (v4302 >> 0x20)
   t45 = (v4304 >> (zext<64>(extract<7:0>(v4295)) & 0x3f))
   t46 = (v4271 ^ v4249)
   t47 = (v4318 * v4238)
   t48 = (v4311 ^ v4289)
   t49 = (v4329 * v4278)
   t50 = (v4231 * v4191)
   t51 = (v4336 ^ v4340)
   t52 = (v4351 ^ v4344)
   t53 = (v4362 ^ v4360)
   t54 = (v4364 * v4360)
   t55 = (v4375 >> 0x3c)
   t56 = (v4384 >> 0x20)
   t57 = (v4386 >> (zext<64>(extract<7:0>(v4377)) & 0x3f))
   t58 = (v4393 ^ v4371)
   t59 = (v4400 * v4360)
   t60 = (v4407 ^ v4340)
   t61 = (v4418 ^ v4411)
   t62 = (v4325 ^ v4340)
   t63 = (v4445 + v4427)
   t64 = (v4420 | v4353)
   t65 = concat(0x0, ((v4467 == 1) ? 0x1 : 0x0))
   t66 = (v4473 ^ v4471)
   t67 = (v4475 * v4471)
   t68 = (v4486 >> 0x3c)
   t69 = (v4495 >> 0x20)
   t70 = (v4497 >> (zext<64>(extract<7:0>(v4488)) & 0x3f))
   t71 = (v4504 ^ v4482)
   t72 = (v4511 * v4471)
   t73 = (v4518 ^ v4340)
   t74 = concat(0x0, ((v4544 == 1) ? 0x1 : 0x0))
   t75 = (v4651 ^ v4649)
   t76 = (v4653 * v4649)
   t77 = (v4664 >> 0x3c)
   t78 = (v4673 >> 0x20)
   t79 = (v4675 >> (zext<64>(extract<7:0>(v4666)) & 0x3f))
   t80 = zext<?>(v4700)
   t81 = (v4682 ^ v4660)
   t82 = (v4719 * v4649)
   t83 = (v4732 ^ v4730)
   t84 = (v4734 * v4730)
   t85 = (v4745 >> 0x3c)
   t86 = (v4754 >> 0x20)
   t87 = (v4756 >> (zext<64>(extract<7:0>(v4747)) & 0x3f))
   t88 = (v4763 ^ v4741)
   t89 = (v4770 * v4730)
   t90 = (v4777 ^ v4726)
   t91 = (v4790 ^ v4788)
   t92 = (v4792 * v4788)
   t93 = (v4803 >> 0x3c)
   t94 = (v4812 >> 0x20)
   t95 = (v4814 >> (zext<64>(extract<7:0>(v4805)) & 0x3f))
   t96 = (v4828 ^ v4781)
   t97 = (v4821 ^ v4799)
   t98 = (v4837 * v4788)
   t99 = (v4844 ^ v4726)
  t100 = (v4855 ^ v4848)
  t101 = (v4447 * v4701)
  t102 = (v4881 - v4864)
  t103 = (v4857 | v4830)
  t104 = concat(0x0, ((v4913 == 1) ? 0x1 : 0x0))
  t105 = concat(0x0, (((v4913 == 1) ? 0x1 : 0x0) & 0x1))
  t106 = (v4926 ^ v4924)
  t107 = (v4928 * v4924)
  t108 = (v4939 >> 0x3c)
  t109 = (v4948 >> 0x20)
  t110 = (v4950 >> (zext<64>(extract<7:0>(v4941)) & 0x3f))
  t111 = (v4957 ^ v4935)
  t112 = (v4964 * v4924)
  t113 = (v4971 ^ v4726)
  t114 = concat(0x0, ((v4997 == 1) ? 0x1 : 0x0))
  t115 = (v5005 ^ v5003)
  t116 = (v5007 * v5003)
  t117 = (v5018 >> 0x3c)
  t118 = (v5027 >> 0x20)
  t119 = (v5029 >> (zext<64>(extract<7:0>(v5020)) & 0x3f))
  t120 = zext<?>(v5044)
  t121 = zext<?>(v5047)
  t122 = (v5036 ^ v5014)
  t123 = (v5066 * v5003)
  t124 = (v5073 ^ v4726)
  t125 = (v4904 + v4864)
  t126 = (v5077 - v5084)
  t127 = (v5100 + v5092)
  t128 = (v5112 ^ v5110)
  t129 = (v5114 * v5110)
  t130 = (v5125 >> 0x3c)
  t131 = (v5134 >> 0x20)
  t132 = (v5136 >> (zext<64>(extract<7:0>(v5127)) & 0x3f))
  t133 = (v5102 * v5048)
  t134 = (v5150 + v5084)
  t135 = (v5143 ^ v5121)
  t136 = (v5164 * v5110)
  t137 = (v5175 ^ v4191)
  t138 = (v5177 * v4191)
  t139 = (v5188 >> 0x3c)
  t140 = (v5197 >> 0x20)
  t141 = (v5199 >> (zext<64>(extract<7:0>(v5190)) & 0x3f))
  t142 = (v5206 ^ v5184)
  t143 = (v5213 * v4191)
  t144 = (v5171 ^ v5220)
  t145 = (v5231 ^ v5224)
  t146 = (v5242 ^ v5240)
  t147 = (v5244 * v5240)
  t148 = (v5255 >> 0x3c)
  t149 = (v5264 >> 0x20)
  t150 = (v5266 >> (zext<64>(extract<7:0>(v5257)) & 0x3f))
  t151 = (v5273 ^ v5251)
  t152 = (v5280 * v5240)
  t153 = (v5287 ^ v5220)
  t154 = (v5300 ^ v5298)
  t155 = (v5302 * v5298)
  t156 = (v5313 >> 0x3c)
  t157 = (v5322 >> 0x20)
  t158 = (v5324 >> (zext<64>(extract<7:0>(v5315)) & 0x3f))
  t159 = (v5338 ^ v5291)
  t160 = (v5340 | v5233)
  t161 = (v5331 ^ v5309)
  t162 = (v5354 * v5298)
  t163 = (v5361 ^ v5220)
  t164 = (v5372 ^ v5365)
  t165 = (v5394 - v5162)
  t166 = (v5374 | v5347)
  t167 = concat(0x0, ((v5426 == 1) ? 0x1 : 0x0))
  t168 = (v4572 ^ v5452)
  t169 = (v5454 * v5452)
  t170 = (v5465 >> 0x3c)
  t171 = (v5474 >> 0x20)
  t172 = (v5476 >> (zext<64>(extract<7:0>(v5467)) & 0x3f))
  t173 = (v5483 ^ v5461)
  t174 = (v5490 * v5452)
  t175 = (v5497 ^ v5220)
  t176 = (v5519 - v5162)
  t177 = (v5550 + v5542)
  t178 = (v5562 ^ v5560)
  t179 = (v5564 * v5560)
  t180 = (v5575 >> 0x3c)
  t181 = (v5584 >> 0x20)
  t182 = (v5586 >> (zext<64>(extract<7:0>(v5577)) & 0x3f))
  t183 = (v5602 ^ v5600)
  t184 = (v5604 * v5600)
  t185 = (v5615 >> 0x3c)
  t186 = (v5624 >> 0x20)
  t187 = (v5626 >> (zext<64>(extract<7:0>(v5617)) & 0x3f))
  t188 = (v5593 ^ v5571)
  t189 = (v5640 * v5560)
  t190 = (v5633 ^ v5611)
  t191 = (v5651 * v5600)
  t192 = (v5647 ^ v5658)
  t193 = (v5669 ^ v5662)
  t194 = (v5680 ^ v5678)
  t195 = (v5682 * v5678)
  t196 = (v5693 >> 0x3c)
  t197 = (v5702 >> 0x20)
  t198 = (v5704 >> (zext<64>(extract<7:0>(v5695)) & 0x3f))
  t199 = (v5711 ^ v5689)
  t200 = (v5718 * v5678)
  t201 = (v5725 ^ v5658)
  t202 = (v5736 ^ v5729)
  t203 = (v5770 - v5762)
  t204 = (v5738 | v5671)
  t205 = concat(0x0, ((v5802 == 1) ? 0x1 : 0x0))
  t206 = (v5808 ^ v5806)
  t207 = (v5810 * v5806)
  t208 = (v5821 >> 0x3c)
  t209 = (v5830 >> 0x20)
  t210 = (v5832 >> (zext<64>(extract<7:0>(v5823)) & 0x3f))
  t211 = (v5839 ^ v5817)
  t212 = (v5870 * v5806)
  t213 = (v5877 ^ v5658)
  t214 = concat(0x0, ((v5903 == 1) ? 0x1 : 0x0))
  t215 = (v4189 ^ v5907)
  t216 = (v5909 * v5907)
  t217 = (v5920 >> 0x3c)
  t218 = (v5929 >> 0x20)
  t219 = (v5931 >> (zext<64>(extract<7:0>(v5922)) & 0x3f))
  t220 = (v5938 ^ v5916)
  t221 = (v5967 * v5907)
  t222 = (v5974 ^ v5658)
  t223 = (v5985 - v5162)
  t224 = (v6019 + v6011)
  t225 = (v5762 + v4546)
  t226 = (v6045 + v6037)
  t227 = (v6139 * v6131)
  t228 = (v6153 - v6145)
  t229 = (v6121 + v6155)
  t230 = (v6141 + v6171)
  t231 = (v6131 - v6175)
  t232 = (v6191 * v5048)
  t233 = (v6201 - v6145)
  t234 = (v6208 - v6171)
  t235 = (v6216 - v6195)
  t236 = (v6232 + v6224)
  t237 = (v6145 + v6171)
  t238 = (v6248 + v6250)
  t239 = (v6193 - v6250)
  t240 = -(v6282)
  t241 = zext<?>(v6294)
  t242 = (v6284 + v6295)
  t243 = (v6297 + 0x1)
  t244 = (0x1 + v6295)
  t245 = concat(0x0, (((~(v6323) & ~(v6327)) == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v6339)
  t247 = (v6348 & v6305)
  t248 = (v6340 << 0x27)
  t249 = (v6350 | v6357)
  t250 = (v6371 * v6364)
  t251 = (v6373 - v6145)
  t252 = (v6385 - v6145)
  t253 = (v6377 - v6171)
  t254 = (v6387 - v6171)
  t255 = (v6395 - v6195)
  t256 = (v6403 - v6195)
  t257 = (v6515 - v6508)
  t258 = (v6525 + v6517)
  t259 = (v6556 | v6563)
  t260 = (v6527 * v6579)
  t261 = (v6537 + v6586)
  t262 = (v6921 * v6579)
  t263 = (v7028 * v7011)
  t264 = (v7053 - v7051)
  t265 = (v7063 + v7055)
  t266 = (v7087 - v7079)
  t267 = (v5978 - v7079)
  t268 = (v7119 + v7111)
  t269 = (v7129 * v4701)
  t270 = (v7135 + v7131)
  t271 = (v7131 - v7145)
  t272 = (v7157 + v7149)
  t273 = (v7159 * v7009)
  t274 = (v7149 - v7167)
  t275 = (v7179 + v7171)
  t276 = (v7201 + v7193)
  t277 = (v7223 + v7215)
  t278 = (v7245 + v7237)
  t279 = (v7282 - v7290)
  t280 = (v7304 + v7290)
  t281 = (v7320 + v7312)
  t282 = (v7355 * v6579)
  t283 = (v7079 + v4546)
  t284 = (v7402 + v7394)
  t285 = (v7431 * v4701)
  t286 = (v7433 + v2950)
  t287 = (v7437 + v7145)
  t288 = (v7445 + v7167)
  t289 = (v7493 + v7485)
  t290 = (v7495 + v6089)
  t291 = extract<63:56>(v2048)
  t292 = extract<55:48>(v2048)
  t293 = extract<47:40>(v2048)
  t294 = extract<39:32>(v2048)
  t295 = extract<31:24>(v2048)
  t296 = extract<23:16>(v2048)
  t297 = extract<15:8>(v2048)
  t298 = extract<63:56>(v2050)
  t299 = extract<55:48>(v2050)
  t300 = extract<47:40>(v2050)
  t301 = extract<39:32>(v2050)
  t302 = extract<31:24>(v2050)
  t303 = extract<23:16>(v2050)
  t304 = extract<15:8>(v2050)
  t305 = extract<63:56>(v2054)
  t306 = extract<55:48>(v2054)
  t307 = extract<47:40>(v2054)
  t308 = extract<39:32>(v2054)
  t309 = extract<31:24>(v2054)
  t310 = extract<23:16>(v2054)
  t311 = extract<15:8>(v2054)
  t312 = extract<63:56>(v2058)
  t313 = extract<55:48>(v2058)
  t314 = extract<47:40>(v2058)
  t315 = extract<39:32>(v2058)
  t316 = extract<31:24>(v2058)
  t317 = extract<23:16>(v2058)
  t318 = extract<15:8>(v2058)
  t319 = extract<63:56>(v2056)
  t320 = extract<55:48>(v2056)
  t321 = extract<47:40>(v2056)
  t322 = extract<39:32>(v2056)
  t323 = extract<31:24>(v2056)
  t324 = extract<23:16>(v2056)
  t325 = extract<15:8>(v2056)
  t326 = extract<63:56>(v2051)
  t327 = extract<55:48>(v2051)
  t328 = extract<47:40>(v2051)
  t329 = extract<39:32>(v2051)
  t330 = extract<31:24>(v2051)
  t331 = extract<23:16>(v2051)
  t332 = extract<15:8>(v2051)
  t333 = extract<63:56>(v2053)
  t334 = extract<55:48>(v2053)
  t335 = extract<47:40>(v2053)
  t336 = extract<39:32>(v2053)
  t337 = extract<31:24>(v2053)
  t338 = extract<23:16>(v2053)
  t339 = extract<15:8>(v2053)
  t340 = extract<63:56>(v2055)
  t341 = extract<55:48>(v2055)
  t342 = extract<47:40>(v2055)
  t343 = extract<39:32>(v2055)
  t344 = extract<31:24>(v2055)
  t345 = extract<23:16>(v2055)
  t346 = extract<15:8>(v2055)
  t347 = extract<63:56>(v2057)
  t348 = extract<55:48>(v2057)
  t349 = extract<47:40>(v2057)
  t350 = extract<39:32>(v2057)
  t351 = extract<31:24>(v2057)
  t352 = extract<23:16>(v2057)
  t353 = extract<15:8>(v2057)
  t354 = extract<63:56>(v2403)
  t355 = extract<55:48>(v2403)
  t356 = extract<47:40>(v2403)
  t357 = extract<39:32>(v2403)
  t358 = extract<31:24>(v2403)
  t359 = extract<23:16>(v2403)
  t360 = extract<15:8>(v2403)
  t361 = extract<63:56>(v2059)
  t362 = extract<55:48>(v2059)
  t363 = extract<47:40>(v2059)
  t364 = extract<39:32>(v2059)
  t365 = extract<31:24>(v2059)
  t366 = extract<23:16>(v2059)
  t367 = extract<15:8>(v2059)
  t368 = extract<63:56>(v2049)
  t369 = extract<55:48>(v2049)
  t370 = extract<47:40>(v2049)
  t371 = extract<39:32>(v2049)
  t372 = extract<31:24>(v2049)
  t373 = extract<23:16>(v2049)
  t374 = extract<15:8>(v2049)
  t375 = extract<63:56>(v2792)
  t376 = extract<55:48>(v2792)
  t377 = extract<47:40>(v2792)
  t378 = extract<39:32>(v2792)
  t379 = extract<31:24>(v2792)
  t380 = extract<23:16>(v2792)
  t381 = extract<15:8>(v2792)
  t382 = extract<31:0>(v3069)
  t383 = (v3075 & 0x7fff)
  t384 = (v3086 & 0x1)
  t385 = extract<63:56>(v3090)
  t386 = extract<55:48>(v3090)
  t387 = extract<47:40>(v3090)
  t388 = extract<39:32>(v3090)
  t389 = extract<31:24>(v3089)
  t390 = extract<23:16>(v3089)
  t391 = extract<15:8>(v3089)
  t392 = extract<31:0>((0x1 + v3069))
  t393 = (v3108 & 0x7fff)
  t394 = -(v3089)
  t395 = (v3119 + extract<31:0>(v3069))
  t396 = (v3128 + 0x1)
  t397 = (v3137 & 0x7fff)
  t398 = extract<63:56>(v3069)
  t399 = extract<55:48>(v3069)
  t400 = extract<47:40>(v3069)
  t401 = extract<39:32>(v3069)
  t402 = extract<31:24>(v3069)
  t403 = extract<23:16>(v3069)
  t404 = extract<15:8>(v3069)
  t405 = (v3153 >> 0xf)
  t406 = (v3169 & 0x7fff)
  t407 = (extract<15:0>(v3111) - extract<15:0>(v3078))
  t408 = extract<31:0>(v3195)
  t409 = (v3203 & 0x7fff)
  t410 = (extract<15:0>(v3111) - extract<15:0>(v3145))
  t411 = (0x7fff & extract<31:0>(v3222))
  t412 = (extract<31:0>(v3222) << 0xf)
  t413 = (v3238 | v3145)
  t414 = extract<31:0>(v3156)
  t415 = (v3254 >> 0x1e)
  t416 = (extract<15:0>(v3206) - extract<15:0>(v3179))
  t417 = (extract<15:0>(v3206) - extract<15:0>(v3230))
  t418 = ((extract<7:0>(v3257) + zext<?>(v3267)) - zext<?>(v3283))
  t419 = zext<?>(v3297)
  t420 = (v3298 << 0x1e)
  t421 = (v3246 & 0x3fffffff)
  t422 = (v3309 | v3301)
  t423 = extract<63:56>(v4427)
  t424 = extract<55:48>(v4427)
  t425 = extract<47:40>(v4427)
  t426 = extract<39:32>(v4427)
  t427 = extract<31:24>(v4427)
  t428 = extract<23:16>(v4427)
  t429 = extract<15:8>(v4427)
  t430 = (v4522 - v4529)
  t431 = extract<63:56>(v4559)
  t432 = extract<55:48>(v4559)
  t433 = extract<47:40>(v4559)
  t434 = extract<39:32>(v4559)
  t435 = extract<31:24>(v4559)
  t436 = extract<23:16>(v4559)
  t437 = extract<15:8>(v4559)
  t438 = extract<63:56>(v4574)
  t439 = extract<55:48>(v4574)
  t440 = extract<47:40>(v4574)
  t441 = extract<39:32>(v4574)
  t442 = extract<31:24>(v4574)
  t443 = extract<23:16>(v4574)
  t444 = extract<15:8>(v4574)
  t445 = extract<63:56>(v4587)
  t446 = extract<55:48>(v4587)
  t447 = extract<47:40>(v4587)
  t448 = extract<39:32>(v4587)
  t449 = extract<31:24>(v4587)
  t450 = extract<23:16>(v4587)
  t451 = extract<15:8>(v4587)
  t452 = extract<63:56>(v4600)
  t453 = extract<55:48>(v4600)
  t454 = extract<47:40>(v4600)
  t455 = extract<39:32>(v4600)
  t456 = extract<31:24>(v4600)
  t457 = extract<23:16>(v4600)
  t458 = extract<15:8>(v4600)
  t459 = extract<31:24>(v3317)
  t460 = extract<23:16>(v3317)
  t461 = extract<15:8>(v3317)
  t462 = extract<7:0>(v3317)
  t463 = (extract<31:0>(v4647) & extract<31:0>(v4469))
  t464 = extract<63:56>(v4701)
  t465 = extract<55:48>(v4701)
  t466 = extract<47:40>(v4701)
  t467 = extract<39:32>(v4701)
  t468 = extract<31:24>(v4700)
  t469 = extract<23:16>(v4700)
  t470 = extract<15:8>(v4700)
  t471 = (v4975 - v4982)
  t472 = (((v4913 == 1) ? 0x1 : 0x0) & 0x1)
  t473 = zext<?>(v5043)
  t474 = (extract<31:0>(v5001) & v5044)
  t475 = extract<63:56>(v5048)
  t476 = extract<55:48>(v5048)
  t477 = extract<47:40>(v5048)
  t478 = extract<39:32>(v5048)
  t479 = extract<31:24>(v5047)
  t480 = extract<23:16>(v5047)
  t481 = extract<15:8>(v5047)
  t482 = extract<63:56>(v5501)
  t483 = extract<55:48>(v5501)
  t484 = extract<47:40>(v5501)
  t485 = extract<39:32>(v5501)
  t486 = extract<31:24>(v5501)
  t487 = extract<23:16>(v5501)
  t488 = extract<15:8>(v5501)
  t489 = extract<63:56>(v5162)
  t490 = extract<55:48>(v5162)
  t491 = extract<47:40>(v5162)
  t492 = extract<39:32>(v5162)
  t493 = extract<31:24>(v5162)
  t494 = extract<23:16>(v5162)
  t495 = extract<15:8>(v5162)
  t496 = (v5881 - v5888)
  t497 = extract<63:56>(v6089)
  t498 = extract<55:48>(v6089)
  t499 = extract<47:40>(v6089)
  t500 = extract<39:32>(v6089)
  t501 = extract<31:24>(v6089)
  t502 = extract<23:16>(v6089)
  t503 = extract<15:8>(v6089)
  t504 = extract<31:0>(v6292)
  t505 = (v6295 - v6312)
  t506 = (v6312 - v6305)
  t507 = (extract<31:0>(v6329) - zext<?>(v6333))
  t508 = extract<63:56>(v6487)
  t509 = extract<55:48>(v6487)
  t510 = extract<47:40>(v6487)
  t511 = extract<39:32>(v6487)
  t512 = extract<31:24>(v6487)
  t513 = extract<23:16>(v6487)
  t514 = extract<15:8>(v6487)
  t515 = extract<63:56>(v6842)
  t516 = extract<55:48>(v6842)
  t517 = extract<47:40>(v6842)
  t518 = extract<39:32>(v6842)
  t519 = extract<31:24>(v6842)
  t520 = extract<23:16>(v6842)
  t521 = extract<15:8>(v6842)
  t522 = extract<63:56>(v6855)
  t523 = extract<55:48>(v6855)
  t524 = extract<47:40>(v6855)
  t525 = extract<39:32>(v6855)
  t526 = extract<31:24>(v6855)
  t527 = extract<23:16>(v6855)
  t528 = extract<15:8>(v6855)
  t529 = extract<63:56>(v6590)
  t530 = extract<55:48>(v6590)
  t531 = extract<47:40>(v6590)
  t532 = extract<39:32>(v6590)
  t533 = extract<31:24>(v6590)
  t534 = extract<23:16>(v6590)
  t535 = extract<15:8>(v6590)
  t536 = extract<63:56>(v6933)
  t537 = extract<55:48>(v6933)
  t538 = extract<47:40>(v6933)
  t539 = extract<39:32>(v6933)
  t540 = extract<31:24>(v6933)
  t541 = extract<23:16>(v6933)
  t542 = extract<15:8>(v6933)
  t543 = extract<63:56>(v7036)
  t544 = extract<55:48>(v7036)
  t545 = extract<47:40>(v7036)
  t546 = extract<39:32>(v7036)
  t547 = extract<31:24>(v7036)
  t548 = extract<23:16>(v7036)
  t549 = extract<15:8>(v7036)
  t550 = extract<63:56>(v7330)
  t551 = extract<55:48>(v7330)
  t552 = extract<47:40>(v7330)
  t553 = extract<39:32>(v7330)
  t554 = extract<31:24>(v7330)
  t555 = extract<23:16>(v7330)
  t556 = extract<15:8>(v7330)
  t557 = extract<63:56>(v7367)
  t558 = extract<55:48>(v7367)
  t559 = extract<47:40>(v7367)
  t560 = extract<39:32>(v7367)
  t561 = extract<31:24>(v7367)
  t562 = extract<23:16>(v7367)
  t563 = extract<15:8>(v7367)
  t564 = extract<63:56>(v7412)
  t565 = extract<55:48>(v7412)
  t566 = extract<47:40>(v7412)
  t567 = extract<39:32>(v7412)
  t568 = extract<31:24>(v7412)
  t569 = extract<23:16>(v7412)
  t570 = extract<15:8>(v7412)
  t571 = extract<7:0>(v7571)
  t572 = (0x2 * extract<7:0>(v7571))
  t573 = (0x3 * extract<7:0>(v7571))
  t574 = (0x4 * extract<7:0>(v7571))
  t575 = (0x5 * extract<7:0>(v7571))
  t576 = (0x6 * extract<7:0>(v7571))
  t577 = (0x7 * extract<7:0>(v7571))
  t578 = (0x8 * extract<7:0>(v7571))
  t579 = (0x9 * extract<7:0>(v7571))
  t580 = (0xa * extract<7:0>(v7571))
  t581 = (0xb * extract<7:0>(v7571))
  t582 = (0xc * extract<7:0>(v7571))
  t583 = (0xd * extract<7:0>(v7571))
  t584 = (0xe * extract<7:0>(v7571))
  t585 = (0xf * extract<7:0>(v7571))
  t586 = (0x10 * extract<7:0>(v7571))
  t587 = (0x11 * extract<7:0>(v7571))
  t588 = (0x12 * extract<7:0>(v7571))
  t589 = (0x13 * extract<7:0>(v7571))
  t590 = (0x14 * extract<7:0>(v7571))
  t591 = (0x15 * extract<7:0>(v7571))
  t592 = (0x16 * extract<7:0>(v7571))
  t593 = (0x17 * extract<7:0>(v7571))
  t594 = (0x18 * extract<7:0>(v7571))
  t595 = (0x19 * extract<7:0>(v7571))
  t596 = (0x1a * extract<7:0>(v7571))
  t597 = (0x1b * extract<7:0>(v7571))
  t598 = (0x1c * extract<7:0>(v7571))
  t599 = (0x1d * extract<7:0>(v7571))
  t600 = (0x1e * extract<7:0>(v7571))
  t601 = (0x1f * extract<7:0>(v7571))
  t602 = (0x20 * extract<7:0>(v7571))
  t603 = (0x21 * extract<7:0>(v7571))
  t604 = (0x22 * extract<7:0>(v7571))
  t605 = (0x23 * extract<7:0>(v7571))
  t606 = (0x24 * extract<7:0>(v7571))
  t607 = (0x25 * extract<7:0>(v7571))
  t608 = (0x26 * extract<7:0>(v7571))
  t609 = (0x27 * extract<7:0>(v7571))
  t610 = (0x28 * extract<7:0>(v7571))
  t611 = (0x29 * extract<7:0>(v7571))
  t612 = (0x2a * extract<7:0>(v7571))
  t613 = (0x2b * extract<7:0>(v7571))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14010d5b1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ee1a34: mov rbp, rsp
    rbp = v2770;

    // 0x141ee1a3e: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x141ee1a4a: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141ee1a52: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141ee1a79: mov rdi, rcx
    rdi = v2835;

    // 0x141ee1a83: mov rax, rcx
    rax = v2839;

    // 0x141ee1a86: mov r11, rcx
    r11 = v2839;

    // 0x141ee1a8c: mov rcx, rax
    rcx = v2845;

    // 0x141ee1a9f: imul rdx, rdi
    rdx = v2865;

    // 0x141ee1aad: mov r15, r12
    r15 = v2673;

    // 0x141ee1acd: imul rcx, rdi
    rcx = v2925;

    // 0x141ee1ad1: mov r14, rdi
    r14 = v2837;

    // 0x141ee1ad8: mov rdx, rsi
    rdx = v2805;

    // 0x141ee1af3: mov rsi, rcx
    rsi = v2985;

    // 0x141ee1b03: mov rcx, rdx
    rcx = v2950;

    // 0x141ee1b06: mov r8, rdx
    r8 = v2950;

    // 0x141ee1b28: mov rbx, rsi
    rbx = v2987;

    // 0x141ee1b39: imul rdi, r10
    rdi = t1;

    // 0x141ee1b42: mov ecx, edi
    rcx = t2;

    // 0x141ee1b44: and ecx, eax
    rcx = t3;

    // 0x141ee1b46: mov esi, edi
    rsi = t4;

    // 0x141ee1b48: and esi, 1
    rsi = t5;

    // 0x141ee1b52: lea edx, [rdi + 1]
    rdx = t6;

    // 0x141ee1b55: and edx, eax
    rdx = t7;

    // 0x141ee1b57: neg esi
    rsi = t8;

    // 0x141ee1b59: add esi, edi
    rsi = t9;

    // 0x141ee1b5b: inc esi
    rsi = t10;

    // 0x141ee1b5d: and esi, eax
    rsi = t11;

    // 0x141ee1b5f: mov r11d, edi
    r11 = t12;

    // 0x141ee1b62: mov r10, rdi
    r10 = v3069;

    // 0x141ee1b69: shr r11d, 0xf
    r11 = t13;

    // 0x141ee1b6d: mov edi, r11d
    rdi = t13;

    // 0x141ee1b70: and edi, eax
    rdi = t14;

    // 0x141ee1b75: adc r11w, 0
    r11 = t15;

    // 0x141ee1b7a: mov ecx, r11d
    rcx = t16;

    // 0x141ee1b7d: and ecx, eax
    rcx = t17;

    // 0x141ee1b82: sbb r11w, 0
    r11 = t18;

    // 0x141ee1b87: and eax, r11d
    rax = t19;

    // 0x141ee1b8a: shl r11d, 0xf
    r11 = t20;

    // 0x141ee1b8e: or r11d, esi
    r11 = t21;

    // 0x141ee1b91: mov edx, r10d
    rdx = t22;

    // 0x141ee1b94: shr edx, 0x1e
    rdx = t23;

    // 0x141ee1b9a: adc dl, 0
    rdx = t24;

    // 0x141ee1ba0: sbb dl, 0
    rdx = t25;

    // 0x141ee1ba3: movzx eax, dl
    rax = t26;

    // 0x141ee1ba6: shl eax, 0x1e
    rax = t27;

    // 0x141ee1ba9: and r11d, 0x3fffffff
    r11 = t28;

    // 0x141ee1bb0: or r11d, eax
    r11 = t29;

    // 0x141ee1bdd: imul rdi, r14
    rdi = v3353;

    // 0x141ee1bf3: mov rsi, rdx
    rsi = v3382;

    // 0x141ee1c27: mov rdx, r8
    rdx = v3000;

    // 0x141ee1c38: mov rax, qword ptr [r15 + 0xa8]
    rax = v2315;

    // 0x141ee1c3f: sub rdx, rcx
    rdx = v3451;

    // 0x141ee1c55: add rdi, rcx
    rdi = v3502;

    // 0x141ee1c5c: add rdi, rsi
    rdi = v3510;

    // 0x141ee1c66: mov rdi, qword ptr [r15 + 0xf0]
    rdi = v2406;

    // 0x141ee1c6d: mov rsi, rdi
    rsi = v3541;

    // 0x141ee1c7e: mov rax, rsi
    rax = v3545;

    // 0x141ee1c84: mov r8, rax
    r8 = v3556;

    // 0x141ee1c9b: mov rcx, rdi
    rcx = v3541;

    // 0x141ee1cb7: mov rcx, rax
    rcx = v3614;

    // 0x141ee1cc9: mov r15, r9
    r15 = v2807;

    // 0x141ee1cd0: add rcx, r8
    rcx = v3561;

    // 0x141ee1d06: mov r8, rcx
    r8 = v3651;

    // 0x141ee1d13: mov rax, rcx
    rax = v3651;

    // 0x141ee1d48: mov r13, rcx
    r13 = v3651;

    // 0x141ee1da7: mov rax, qword ptr [rbp - 0x80]
    rax = v2950;

    // 0x141ee1dbf: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4046;

    // 0x141ee1dff: add rax, rsi
    rax = v4038;

    // 0x141ee1e02: sub rax, rdi
    rax = v4114;

    // 0x141ee1e0b: add rcx, rdi
    rcx = v4138;

    // 0x141ee1e20: add rdx, rax
    rdx = v4156;

    // 0x141ee1e2a: mov r10, qword ptr [rbp - 0x40]
    r10 = v2904;

    // 0x141ee1e2e: mov r15, qword ptr [r10 + 0x158]
    r15 = v2059;

    // 0x141ee1e3f: mov rsi, r15
    rsi = v4189;

    // 0x141ee1e42: xor rsi, rax
    rsi = t30;

    // 0x141ee1e45: imul rsi, rax
    rsi = t31;

    // 0x141ee1e49: mov rcx, rsi
    rcx = v4202;

    // 0x141ee1e4c: shr rcx, 0x3c
    rcx = t32;

    // 0x141ee1e50: mov rdx, rsi
    rdx = v4202;

    // 0x141ee1e53: shr rdx, 0x20
    rdx = t33;

    // 0x141ee1e57: shr rdx, cl
    rdx = t34;

    // 0x141ee1e5a: xor rdx, rsi
    rdx = t35;

    // 0x141ee1e67: mov rdi, r15
    rdi = v4189;

    // 0x141ee1e6a: xor rdi, rsi
    rdi = t36;

    // 0x141ee1e6d: imul rdi, rsi
    rdi = t37;

    // 0x141ee1e71: mov rcx, rdi
    rcx = v4249;

    // 0x141ee1e74: shr rcx, 0x3c
    rcx = t38;

    // 0x141ee1e78: mov r14, rdi
    r14 = v4249;

    // 0x141ee1e7b: shr r14, 0x20
    r14 = t39;

    // 0x141ee1e7f: shr r14, cl
    r14 = t40;

    // 0x141ee1e8c: mov r9, r15
    r9 = v4189;

    // 0x141ee1e8f: xor r9, r8
    r9 = t41;

    // 0x141ee1e92: imul r9, r8
    r9 = t42;

    // 0x141ee1e96: mov rcx, r9
    rcx = v4289;

    // 0x141ee1e99: shr rcx, 0x3c
    rcx = t43;

    // 0x141ee1e9d: mov rbx, r9
    rbx = v4289;

    // 0x141ee1ea0: shr rbx, 0x20
    rbx = t44;

    // 0x141ee1ea4: shr rbx, cl
    rbx = t45;

    // 0x141ee1ea7: xor r14, rdi
    r14 = t46;

    // 0x141ee1eaa: imul r14, rsi
    r14 = t47;

    // 0x141ee1eae: xor rbx, r9
    rbx = t48;

    // 0x141ee1eb1: imul rbx, r8
    rbx = t49;

    // 0x141ee1eb5: imul rdx, rax
    rdx = t50;

    // 0x141ee1eb9: xor rbx, rdx
    rbx = t51;

    // 0x141ee1ec6: xor rsi, rbx
    rsi = t52;

    // 0x141ee1ed3: mov r8, r15
    r8 = v4189;

    // 0x141ee1ed6: xor r8, rdi
    r8 = t53;

    // 0x141ee1ed9: imul r8, rdi
    r8 = t54;

    // 0x141ee1edd: mov rcx, r8
    rcx = v4371;

    // 0x141ee1ee0: shr rcx, 0x3c
    rcx = t55;

    // 0x141ee1ee4: mov r9, r8
    r9 = v4371;

    // 0x141ee1ee7: shr r9, 0x20
    r9 = t56;

    // 0x141ee1eeb: shr r9, cl
    r9 = t57;

    // 0x141ee1eee: xor r9, r8
    r9 = t58;

    // 0x141ee1ef1: imul r9, rdi
    r9 = t59;

    // 0x141ee1ef5: xor r9, rdx
    r9 = t60;

    // 0x141ee1f02: xor rcx, r9
    rcx = t61;

    // 0x141ee1f05: xor r14, rdx
    r14 = t62;

    // 0x141ee1f19: add r13, r14
    r13 = t63;

    // 0x141ee1f1f: or rcx, rsi
    rcx = t64;

    // 0x141ee1f22: sete r8b
    r8 = t65;

    // 0x141ee1f30: mov rdi, r15
    rdi = v4189;

    // 0x141ee1f33: xor rdi, rsi
    rdi = t66;

    // 0x141ee1f36: imul rdi, rsi
    rdi = t67;

    // 0x141ee1f3a: mov rcx, rdi
    rcx = v4482;

    // 0x141ee1f3d: shr rcx, 0x3c
    rcx = t68;

    // 0x141ee1f41: mov r9, rdi
    r9 = v4482;

    // 0x141ee1f44: shr r9, 0x20
    r9 = t69;

    // 0x141ee1f48: shr r9, cl
    r9 = t70;

    // 0x141ee1f4b: xor r9, rdi
    r9 = t71;

    // 0x141ee1f4e: imul r9, rsi
    r9 = t72;

    // 0x141ee1f52: xor r9, rdx
    r9 = t73;

    // 0x141ee1f64: mov rsi, qword ptr [r10]
    rsi = v2710;

    // 0x141ee1f6b: mov rsi, qword ptr [r10 + 0x30]
    rsi = v2050;

    // 0x141ee1f76: mov rsi, qword ptr [r10 + 0x88]
    rsi = v2058;

    // 0x141ee1f7d: mov rdi, qword ptr [r10 + 0xe8]
    rdi = v2051;

    // 0x141ee1f8b: mov rdi, qword ptr [r10 + 0x120]
    rdi = v2057;

    // 0x141ee1f99: mov rdi, qword ptr [r10 + 0x170]
    rdi = v2049;

    // 0x141ee1fb1: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2885;

    // 0x141ee1fd2: sete dl
    rdx = t74;

    // 0x141ee1fd5: mov rbx, rdx
    rbx = v4645;

    // 0x141ee1fe2: mov r9, r15
    r9 = v4189;

    // 0x141ee1fe5: xor r9, rdi
    r9 = t75;

    // 0x141ee1fe8: imul r9, rdi
    r9 = t76;

    // 0x141ee1fec: mov rcx, r9
    rcx = v4660;

    // 0x141ee1fef: shr rcx, 0x3c
    rcx = t77;

    // 0x141ee1ff3: mov rdx, r9
    rdx = v4660;

    // 0x141ee1ff6: shr rdx, 0x20
    rdx = t78;

    // 0x141ee1ffa: shr rdx, cl
    rdx = t79;

    // 0x141ee2004: mov r10, qword ptr [rbp - 0x30]
    r10 = v3039;

    // 0x141ee200c: and ebx, r8d
    rbx = t80;

    // 0x141ee2013: xor rdx, r9
    rdx = t81;

    // 0x141ee2016: imul rdx, rdi
    rdx = t82;

    // 0x141ee2024: mov r9, r15
    r9 = v4189;

    // 0x141ee2027: xor r9, r8
    r9 = t83;

    // 0x141ee202a: imul r9, r8
    r9 = t84;

    // 0x141ee202e: mov rcx, r9
    rcx = v4741;

    // 0x141ee2031: shr rcx, 0x3c
    rcx = t85;

    // 0x141ee2035: mov rdi, r9
    rdi = v4741;

    // 0x141ee2038: shr rdi, 0x20
    rdi = t86;

    // 0x141ee203c: shr rdi, cl
    rdi = t87;

    // 0x141ee203f: xor rdi, r9
    rdi = t88;

    // 0x141ee2042: imul rdi, r8
    rdi = t89;

    // 0x141ee2046: xor rdi, rdx
    rdi = t90;

    // 0x141ee2053: mov r9, r15
    r9 = v4189;

    // 0x141ee2056: xor r9, r8
    r9 = t91;

    // 0x141ee2059: imul r9, r8
    r9 = t92;

    // 0x141ee205d: mov rcx, r9
    rcx = v4799;

    // 0x141ee2060: shr rcx, 0x3c
    rcx = t93;

    // 0x141ee2064: mov r11, r9
    r11 = v4799;

    // 0x141ee2067: shr r11, 0x20
    r11 = t94;

    // 0x141ee206b: shr r11, cl
    r11 = t95;

    // 0x141ee2078: xor rcx, rdi
    rcx = t96;

    // 0x141ee207b: xor r11, r9
    r11 = t97;

    // 0x141ee207e: imul r11, r8
    r11 = t98;

    // 0x141ee2082: xor r11, rdx
    r11 = t99;

    // 0x141ee208f: xor r8, r11
    r8 = t100;

    // 0x141ee2092: imul r13, rbx
    r13 = t101;

    // 0x141ee2096: mov r11, qword ptr [rbp - 0x10]
    r11 = v2837;

    // 0x141ee209d: mov r10, qword ptr [rbp - 8]
    r10 = v2807;

    // 0x141ee20ae: sub rdi, r13
    rdi = t102;

    // 0x141ee20b9: imul rdi, r9
    rdi = v4883;

    // 0x141ee20bd: or r8, rcx
    r8 = t103;

    // 0x141ee20c0: sete bl
    rbx = t104;

    // 0x141ee20c3: and bl, r11b
    rbx = t105;

    // 0x141ee20d0: mov r9, r15
    r9 = v4189;

    // 0x141ee20d3: xor r9, r8
    r9 = t106;

    // 0x141ee20d6: imul r9, r8
    r9 = t107;

    // 0x141ee20da: mov rcx, r9
    rcx = v4935;

    // 0x141ee20dd: shr rcx, 0x3c
    rcx = t108;

    // 0x141ee20e1: mov r11, r9
    r11 = v4935;

    // 0x141ee20e4: shr r11, 0x20
    r11 = t109;

    // 0x141ee20e8: shr r11, cl
    r11 = t110;

    // 0x141ee20eb: xor r11, r9
    r11 = t111;

    // 0x141ee20ee: imul r11, r8
    r11 = t112;

    // 0x141ee20f2: xor r11, rdx
    r11 = t113;

    // 0x141ee2105: sete r8b
    r8 = t114;

    // 0x141ee2109: mov r14, r8
    r14 = v4999;

    // 0x141ee2116: mov r9, r15
    r9 = v4189;

    // 0x141ee2119: xor r9, r8
    r9 = t115;

    // 0x141ee211c: imul r9, r8
    r9 = t116;

    // 0x141ee2120: mov rcx, r9
    rcx = v5014;

    // 0x141ee2123: shr rcx, 0x3c
    rcx = t117;

    // 0x141ee2127: mov r11, r9
    r11 = v5014;

    // 0x141ee212a: shr r11, 0x20
    r11 = t118;

    // 0x141ee212e: shr r11, cl
    r11 = t119;

    // 0x141ee2131: movzx ecx, bl
    rcx = t120;

    // 0x141ee2134: and r14d, ecx
    r14 = t121;

    // 0x141ee213b: xor r11, r9
    r11 = t122;

    // 0x141ee213e: imul r11, r8
    r11 = t123;

    // 0x141ee2142: xor r11, rdx
    r11 = t124;

    // 0x141ee2145: add rdi, r13
    rdi = t125;

    // 0x141ee2148: sub r11, rdi
    r11 = t126;

    // 0x141ee2155: add rbx, r11
    rbx = t127;

    // 0x141ee2162: mov r9, rsi
    r9 = v4572;

    // 0x141ee2165: xor r9, rdx
    r9 = t128;

    // 0x141ee2168: imul r9, rdx
    r9 = t129;

    // 0x141ee216c: mov rcx, r9
    rcx = v5121;

    // 0x141ee216f: shr rcx, 0x3c
    rcx = t130;

    // 0x141ee2173: mov r8, r9
    r8 = v5121;

    // 0x141ee2176: shr r8, 0x20
    r8 = t131;

    // 0x141ee217a: shr r8, cl
    r8 = t132;

    // 0x141ee217d: imul rbx, r14
    rbx = t133;

    // 0x141ee2181: add rbx, rdi
    rbx = t134;

    // 0x141ee2184: mov r14, rbx
    r14 = v5154;

    // 0x141ee2187: xor r8, r9
    r8 = t135;

    // 0x141ee218a: imul r8, rdx
    r8 = t136;

    // 0x141ee218e: mov rdi, rsi
    rdi = v4572;

    // 0x141ee2191: xor rdi, rax
    rdi = t137;

    // 0x141ee2194: imul rdi, rax
    rdi = t138;

    // 0x141ee2198: mov rcx, rdi
    rcx = v5184;

    // 0x141ee219b: shr rcx, 0x3c
    rcx = t139;

    // 0x141ee219f: mov rdx, rdi
    rdx = v5184;

    // 0x141ee21a2: shr rdx, 0x20
    rdx = t140;

    // 0x141ee21a6: shr rdx, cl
    rdx = t141;

    // 0x141ee21a9: xor rdx, rdi
    rdx = t142;

    // 0x141ee21ac: imul rdx, rax
    rdx = t143;

    // 0x141ee21b0: xor r8, rdx
    r8 = t144;

    // 0x141ee21bd: xor rax, r8
    rax = t145;

    // 0x141ee21ca: mov r9, rsi
    r9 = v4572;

    // 0x141ee21cd: xor r9, r8
    r9 = t146;

    // 0x141ee21d0: imul r9, r8
    r9 = t147;

    // 0x141ee21d4: mov rcx, r9
    rcx = v5251;

    // 0x141ee21d7: shr rcx, 0x3c
    rcx = t148;

    // 0x141ee21db: mov rdi, r9
    rdi = v5251;

    // 0x141ee21de: shr rdi, 0x20
    rdi = t149;

    // 0x141ee21e2: shr rdi, cl
    rdi = t150;

    // 0x141ee21e5: xor rdi, r9
    rdi = t151;

    // 0x141ee21e8: imul rdi, r8
    rdi = t152;

    // 0x141ee21ec: xor rdi, rdx
    rdi = t153;

    // 0x141ee21f9: mov r9, rsi
    r9 = v4572;

    // 0x141ee21fc: xor r9, r8
    r9 = t154;

    // 0x141ee21ff: imul r9, r8
    r9 = t155;

    // 0x141ee2203: mov rcx, r9
    rcx = v5309;

    // 0x141ee2206: shr rcx, 0x3c
    rcx = t156;

    // 0x141ee220a: mov r11, r9
    r11 = v5309;

    // 0x141ee220d: shr r11, 0x20
    r11 = t157;

    // 0x141ee2211: shr r11, cl
    r11 = t158;

    // 0x141ee221e: xor rcx, rdi
    rcx = t159;

    // 0x141ee2221: or rcx, rax
    rcx = t160;

    // 0x141ee2224: xor r11, r9
    r11 = t161;

    // 0x141ee2227: imul r11, r8
    r11 = t162;

    // 0x141ee222b: xor r11, rdx
    r11 = t163;

    // 0x141ee2238: xor rax, r11
    rax = t164;

    // 0x141ee223b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3382;

    // 0x141ee2244: mov r11, r10
    r11 = v4872;

    // 0x141ee2251: sub r10, r14
    r10 = t165;

    // 0x141ee2260: or rax, rcx
    rax = t166;

    // 0x141ee2268: sete al
    rax = t167;

    // 0x141ee226d: mov rdi, rax
    rdi = v5432;

    // 0x141ee227e: xor rsi, rax
    rsi = t168;

    // 0x141ee2281: imul rsi, rax
    rsi = t169;

    // 0x141ee2285: mov rcx, rsi
    rcx = v5461;

    // 0x141ee2288: shr rcx, 0x3c
    rcx = t170;

    // 0x141ee228c: mov r8, rsi
    r8 = v5461;

    // 0x141ee228f: shr r8, 0x20
    r8 = t171;

    // 0x141ee2293: shr r8, cl
    r8 = t172;

    // 0x141ee2296: xor r8, rsi
    r8 = t173;

    // 0x141ee2299: imul r8, rax
    r8 = t174;

    // 0x141ee229d: xor r8, rdx
    r8 = t175;

    // 0x141ee22a7: mov rax, r8
    rax = v5501;

    // 0x141ee22aa: sub rax, r14
    rax = t176;

    // 0x141ee22ad: mov r12, r14
    r12 = v5162;

    // 0x141ee22b7: sub rax, r10
    rax = v5521;

    // 0x141ee22c4: add r9, rax
    r9 = t177;

    // 0x141ee22d1: mov r8, r15
    r8 = v4189;

    // 0x141ee22d4: xor r8, rsi
    r8 = t178;

    // 0x141ee22d7: imul r8, rsi
    r8 = t179;

    // 0x141ee22db: mov rcx, r8
    rcx = v5571;

    // 0x141ee22de: shr rcx, 0x3c
    rcx = t180;

    // 0x141ee22e2: mov rdx, r8
    rdx = v5571;

    // 0x141ee22e5: shr rdx, 0x20
    rdx = t181;

    // 0x141ee22e9: shr rdx, cl
    rdx = t182;

    // 0x141ee22f6: mov r14, r15
    r14 = v4189;

    // 0x141ee22f9: xor r14, rbx
    r14 = t183;

    // 0x141ee22fc: imul r14, rbx
    r14 = t184;

    // 0x141ee2300: mov rcx, r14
    rcx = v5611;

    // 0x141ee2303: shr rcx, 0x3c
    rcx = t185;

    // 0x141ee2307: mov rax, r14
    rax = v5611;

    // 0x141ee230a: shr rax, 0x20
    rax = t186;

    // 0x141ee230e: shr rax, cl
    rax = t187;

    // 0x141ee2311: xor rdx, r8
    rdx = t188;

    // 0x141ee2314: imul rdx, rsi
    rdx = t189;

    // 0x141ee2318: xor rax, r14
    rax = t190;

    // 0x141ee231b: imul rax, rbx
    rax = t191;

    // 0x141ee231f: xor rdx, rax
    rdx = t192;

    // 0x141ee232c: xor r8, rdx
    r8 = t193;

    // 0x141ee2339: mov rsi, r15
    rsi = v4189;

    // 0x141ee233c: xor rsi, rdx
    rsi = t194;

    // 0x141ee233f: imul rsi, rdx
    rsi = t195;

    // 0x141ee2343: mov rcx, rsi
    rcx = v5689;

    // 0x141ee2346: shr rcx, 0x3c
    rcx = t196;

    // 0x141ee234a: mov rbx, rsi
    rbx = v5689;

    // 0x141ee234d: shr rbx, 0x20
    rbx = t197;

    // 0x141ee2351: shr rbx, cl
    rbx = t198;

    // 0x141ee2354: xor rbx, rsi
    rbx = t199;

    // 0x141ee2357: imul rbx, rdx
    rbx = t200;

    // 0x141ee235b: xor rbx, rax
    rbx = t201;

    // 0x141ee2368: xor rcx, rbx
    rcx = t202;

    // 0x141ee236f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2987;

    // 0x141ee237c: add rdx, r12
    rdx = v5529;

    // 0x141ee2389: sub rsi, rdx
    rsi = t203;

    // 0x141ee2398: or rcx, r8
    rcx = t204;

    // 0x141ee239b: sete bl
    rbx = t205;

    // 0x141ee23a8: mov r14, r15
    r14 = v4189;

    // 0x141ee23ab: xor r14, r8
    r14 = t206;

    // 0x141ee23ae: imul r14, r8
    r14 = t207;

    // 0x141ee23b2: mov rcx, r14
    rcx = v5817;

    // 0x141ee23b5: shr rcx, 0x3c
    rcx = t208;

    // 0x141ee23b9: mov r12, r14
    r12 = v5817;

    // 0x141ee23bc: shr r12, 0x20
    r12 = t209;

    // 0x141ee23c0: shr r12, cl
    r12 = t210;

    // 0x141ee23cd: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3522;

    // 0x141ee23d4: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4168;

    // 0x141ee23e2: xor r12, r14
    r12 = t211;

    // 0x141ee23e5: imul r12, r8
    r12 = t212;

    // 0x141ee23e9: xor r12, rax
    r12 = t213;

    // 0x141ee23fb: sete dil
    rdi = t214;

    // 0x141ee2409: xor r15, r14
    r15 = t215;

    // 0x141ee240c: imul r15, r14
    r15 = t216;

    // 0x141ee2410: mov rcx, r15
    rcx = v5916;

    // 0x141ee2413: shr rcx, 0x3c
    rcx = t217;

    // 0x141ee2417: mov r8, r15
    r8 = v5916;

    // 0x141ee241a: shr r8, 0x20
    r8 = t218;

    // 0x141ee241e: shr r8, cl
    r8 = t219;

    // 0x141ee2426: mov r11, rdi
    r11 = v5947;

    // 0x141ee242d: xor r8, r15
    r8 = t220;

    // 0x141ee2430: imul r8, r14
    r8 = t221;

    // 0x141ee2434: xor r8, rax
    r8 = t222;

    // 0x141ee2437: mov rax, r8
    rax = v5978;

    // 0x141ee243a: sub rax, qword ptr [rbp - 0x88]
    rax = t223;

    // 0x141ee2441: sub rax, r10
    rax = v5987;

    // 0x141ee2444: sub rax, r9
    rax = v5995;

    // 0x141ee2447: sub rax, rsi
    rax = v6003;

    // 0x141ee2454: add rdi, rax
    rdi = t224;

    // 0x141ee2457: add rdx, qword ptr [rbp - 0x78]
    rdx = t225;

    // 0x141ee245b: add rdx, rsi
    rdx = v6029;

    // 0x141ee2468: add rax, rdx
    rax = t226;

    // 0x141ee246b: mov rdx, rax
    rdx = v6047;

    // 0x141ee246e: mov rsi, qword ptr [rbp - 8]
    rsi = v2807;

    // 0x141ee247a: mov rax, qword ptr [rbp - 0x70]
    rax = v4617;

    // 0x141ee2485: add rdx, rdi
    rdx = v6055;

    // 0x141ee2499: mov r9, rsi
    r9 = v6057;

    // 0x141ee24a9: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2792;

    // 0x141ee24b0: sub rsi, rax
    rsi = v6129;

    // 0x141ee24b3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4701;

    // 0x141ee24b7: imul rdx, rsi
    rdx = t227;

    // 0x141ee24bb: add rax, rdx
    rax = v6141;

    // 0x141ee24be: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4587;

    // 0x141ee24c5: sub rdi, rax
    rdi = t228;

    // 0x141ee24c8: add rcx, rdi
    rcx = t229;

    // 0x141ee24cb: imul rcx, qword ptr [rbp - 0x30]
    rcx = v6163;

    // 0x141ee24d0: add rdx, rcx
    rdx = t230;

    // 0x141ee24d3: sub rsi, rdx
    rsi = t231;

    // 0x141ee24d6: mov rdx, rsi
    rdx = v6183;

    // 0x141ee24d9: mov r12, rsi
    r12 = v6183;

    // 0x141ee24dc: imul rdx, qword ptr [rbp - 0x10]
    rdx = t232;

    // 0x141ee24ee: sub rsi, rax
    rsi = t233;

    // 0x141ee24f1: sub rsi, rcx
    rsi = t234;

    // 0x141ee24f4: sub rsi, rdx
    rsi = t235;

    // 0x141ee2501: add r9, rsi
    r9 = t236;

    // 0x141ee2504: mov r15, qword ptr [rbp - 0x68]
    r15 = v5404;

    // 0x141ee250c: lea rdi, [rax + rcx]
    rdi = t237;

    // 0x141ee2510: lea rsi, [rdx + r9]
    rsi = v6195;

    // 0x141ee2514: add rdi, rsi
    rdi = t238;

    // 0x141ee2517: sub r12, rsi
    r12 = t239;

    // 0x141ee251a: mov r11, qword ptr [rbp - 0x58]
    r11 = v5432;

    // 0x141ee2522: add rdi, r12
    rdi = v6252;

    // 0x141ee2525: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3090;

    // 0x141ee252c: neg r10
    r10 = t240;

    // 0x141ee252f: mov r13, qword ptr [rbp - 0x50]
    r13 = v3069;

    // 0x141ee2533: mov esi, r13d
    rsi = t241;

    // 0x141ee2536: add r10, rsi
    r10 = t242;

    // 0x141ee2539: inc r10
    r10 = t243;

    // 0x141ee253c: lea rbx, [rsi + 1]
    rbx = t244;

    // 0x141ee2546: seta r14b
    r14 = t245;

    // 0x141ee254d: sbb r14d, 0
    r14 = t246;

    // 0x141ee255b: and rbx, r10
    rbx = t247;

    // 0x141ee255e: shl r14, 0x27
    r14 = t248;

    // 0x141ee2562: or rbx, r14
    rbx = t249;

    // 0x141ee256f: imul rsi, rbx
    rsi = t250;

    // 0x141ee2573: sub rsi, rax
    rsi = t251;

    // 0x141ee2576: mov r10, r13
    r10 = v6292;

    // 0x141ee2579: sub r10, rax
    r10 = t252;

    // 0x141ee257c: sub rsi, rcx
    rsi = t253;

    // 0x141ee257f: sub r10, rcx
    r10 = t254;

    // 0x141ee2582: sub rsi, rdx
    rsi = t255;

    // 0x141ee2585: sub r10, rdx
    r10 = t256;

    // 0x141ee2588: sub rsi, r9
    rsi = v6411;

    // 0x141ee258b: sub r10, r9
    r10 = v6419;

    // 0x141ee258e: sub rsi, r12
    rsi = v6427;

    // 0x141ee2591: sub r10, r12
    r10 = v6435;

    // 0x141ee2594: mov r9, qword ptr [rbp - 0x60]
    r9 = v5780;

    // 0x141ee259c: add rdi, rsi
    rdi = v6274;

    // 0x141ee259f: sub r10, rsi
    r10 = v6451;

    // 0x141ee25a2: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5947;

    // 0x141ee25aa: add r10, rdi
    r10 = v6465;

    // 0x141ee25bf: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4559;

    // 0x141ee25c6: sub rcx, rax
    rcx = t257;

    // 0x141ee25d3: add rdx, rcx
    rdx = t258;

    // 0x141ee25e3: mov r13, r11
    r13 = v6268;

    // 0x141ee25e6: or r13, r15
    r13 = v6242;

    // 0x141ee25e9: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4891;

    // 0x141ee25ed: or rsi, r9
    rsi = v6554;

    // 0x141ee25f0: mov r15, qword ptr [rbp - 0x10]
    r15 = v5048;

    // 0x141ee25f4: or rsi, r15
    rsi = t259;

    // 0x141ee25f7: or rsi, r13
    rsi = v6565;

    // 0x141ee25fa: or rsi, rbx
    rsi = v6572;

    // 0x141ee25fd: imul rdx, rsi
    rdx = t260;

    // 0x141ee2601: add rcx, rdx
    rcx = t261;

    // 0x141ee2609: mov rax, qword ptr [rbp - 0x70]
    rax = v4617;

    // 0x141ee2613: mov r10, rax
    r10 = v6600;

    // 0x141ee2616: mov r11, rax
    r11 = v6600;

    // 0x141ee2661: or r11, r14
    r11 = v6718;

    // 0x141ee2697: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2904;

    // 0x141ee269b: mov r9, qword ptr [rbp - 0x20]
    r9 = v6089;

    // 0x141ee26a2: mov r9, qword ptr [rbp - 0x50]
    r9 = v6487;

    // 0x141ee26c7: or rcx, rax
    rcx = v6905;

    // 0x141ee26ca: mov rax, qword ptr [rbp - 0xb8]
    rax = v4574;

    // 0x141ee26d1: sub rax, rcx
    rax = v6919;

    // 0x141ee26d4: imul rax, rsi
    rax = t262;

    // 0x141ee26d8: add rax, rcx
    rax = v6929;

    // 0x141ee2701: mov rax, qword ptr [rbp - 0x48]
    rax = v4014;

    // 0x141ee2708: mov r11, qword ptr [rbp - 0x30]
    r11 = v4891;

    // 0x141ee270c: imul rax, r11
    rax = v6984;

    // 0x141ee2714: mov rbx, r15
    rbx = v6563;

    // 0x141ee2717: or r13, r15
    r13 = v6563;

    // 0x141ee271a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3541;

    // 0x141ee271e: add rcx, rdi
    rcx = v6974;

    // 0x141ee2724: imul rcx, r13
    rcx = t263;

    // 0x141ee272c: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4427;

    // 0x141ee2733: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5501;

    // 0x141ee273a: sub rdx, rcx
    rdx = t264;

    // 0x141ee2747: add r9, rdx
    r9 = t265;

    // 0x141ee274a: mov r15, qword ptr [rbp - 0x58]
    r15 = v5432;

    // 0x141ee2752: add r9, rcx
    r9 = v7051;

    // 0x141ee275f: sub r10, r9
    r10 = t266;

    // 0x141ee2762: mov rax, qword ptr [rbp - 0x60]
    rax = v5780;

    // 0x141ee276a: sub r8, r9
    r8 = t267;

    // 0x141ee276d: sub r8, r10
    r8 = v7103;

    // 0x141ee277a: add rdx, r8
    rdx = t268;

    // 0x141ee2787: imul rcx, qword ptr [rbp - 0x28]
    rcx = t269;

    // 0x141ee2796: add r8, rcx
    r8 = t270;

    // 0x141ee2799: imul r8, r11
    r8 = v7137;

    // 0x141ee279d: sub rcx, r8
    rcx = t271;

    // 0x141ee27aa: add r11, rcx
    r11 = t272;

    // 0x141ee27ad: imul r11, rbx
    r11 = t273;

    // 0x141ee27b1: sub rcx, r11
    rcx = t274;

    // 0x141ee27be: add r14, rcx
    r14 = t275;

    // 0x141ee27c6: sub rcx, r14
    rcx = v7171;

    // 0x141ee27d3: add r12, rcx
    r12 = t276;

    // 0x141ee27da: sub rcx, r12
    rcx = v7193;

    // 0x141ee27e7: add rbx, rcx
    rbx = t277;

    // 0x141ee27ee: sub rcx, rbx
    rcx = v7215;

    // 0x141ee27fb: add r13, rcx
    r13 = t278;

    // 0x141ee27fe: mov r15, qword ptr [rbp - 0x18]
    r15 = v5947;

    // 0x141ee280a: or r15, rax
    r15 = v7097;

    // 0x141ee280d: add rdi, qword ptr [rbp - 0xe8]
    rdi = v6974;

    // 0x141ee2814: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6994;

    // 0x141ee281b: mov rax, qword ptr [rbp - 0x38]
    rax = v7036;

    // 0x141ee281f: sub rdi, rax
    rdi = t279;

    // 0x141ee282a: add rcx, rax
    rcx = t280;

    // 0x141ee2837: add rax, rcx
    rax = t281;

    // 0x141ee283a: add rax, rdi
    rax = v7322;

    // 0x141ee283d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2904;

    // 0x141ee2848: mov rax, qword ptr [rbp - 0xd0]
    rax = v4600;

    // 0x141ee284f: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4632;

    // 0x141ee2856: sub rax, rcx
    rax = v7351;

    // 0x141ee2859: imul rax, rsi
    rax = t282;

    // 0x141ee285d: add rax, rcx
    rax = v7363;

    // 0x141ee2867: add r9, qword ptr [rbp - 0x78]
    r9 = t283;

    // 0x141ee286b: add r9, r10
    r9 = v7386;

    // 0x141ee2878: add rax, r9
    rax = t284;

    // 0x141ee287b: add rax, rdx
    rax = v7404;

    // 0x141ee288f: imul rax, qword ptr [rbp - 0x28]
    rax = t285;

    // 0x141ee2894: add rax, qword ptr [rbp - 0x80]
    rax = t286;

    // 0x141ee2898: add rax, r8
    rax = t287;

    // 0x141ee289b: add rax, r11
    rax = t288;

    // 0x141ee289e: add rax, r14
    rax = v7453;

    // 0x141ee28a1: add rax, r12
    rax = v7461;

    // 0x141ee28a4: add rax, rbx
    rax = v7469;

    // 0x141ee28a7: add rax, r13
    rax = v7477;

    // 0x141ee28b4: add rcx, rax
    rcx = t289;

    // 0x141ee28b7: add rcx, qword ptr [rbp - 0x20]
    rcx = t290;

    // 0x141ee28bb: mov r12, rdi
    r12 = v7338;

    // 0x141ee28c5: pop rbp
    rbp = v2057;

    // 0x1403b05e0: mov rsp, r12
    rsp = v7511;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6855;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6590;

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
    r9 = v6933;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7330;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7367;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b05f0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t291;
    *(uint8_t*)0x7fff001fee4e = t292;
    *(uint8_t*)0x7fff001fee4d = t293;
    *(uint8_t*)0x7fff001fee4c = t294;
    *(uint8_t*)0x7fff001fee4b = t295;
    *(uint8_t*)0x7fff001fee4a = t296;
    *(uint8_t*)0x7fff001fee49 = t297;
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
    *(uint8_t*)0x7fff001fee77 = t298;
    *(uint8_t*)0x7fff001fee76 = t299;
    *(uint8_t*)0x7fff001fee75 = t300;
    *(uint8_t*)0x7fff001fee74 = t301;
    *(uint8_t*)0x7fff001fee73 = t302;
    *(uint8_t*)0x7fff001fee72 = t303;
    *(uint8_t*)0x7fff001fee71 = t304;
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
    *(uint8_t*)0x7fff001fee97 = t305;
    *(uint8_t*)0x7fff001fee96 = t306;
    *(uint8_t*)0x7fff001fee95 = t307;
    *(uint8_t*)0x7fff001fee94 = t308;
    *(uint8_t*)0x7fff001fee93 = t309;
    *(uint8_t*)0x7fff001fee92 = t310;
    *(uint8_t*)0x7fff001fee91 = t311;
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
    *(uint8_t*)0x7fff001feecf = t312;
    *(uint8_t*)0x7fff001feece = t313;
    *(uint8_t*)0x7fff001feecd = t314;
    *(uint8_t*)0x7fff001feecc = t315;
    *(uint8_t*)0x7fff001feecb = t316;
    *(uint8_t*)0x7fff001feeca = t317;
    *(uint8_t*)0x7fff001feec9 = t318;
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
    *(uint8_t*)0x7fff001fee27 = t319;
    *(uint8_t*)0x7fff001fee26 = t320;
    *(uint8_t*)0x7fff001fee25 = t321;
    *(uint8_t*)0x7fff001fee24 = t322;
    *(uint8_t*)0x7fff001fee23 = t323;
    *(uint8_t*)0x7fff001fee22 = t324;
    *(uint8_t*)0x7fff001fee21 = t325;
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
    *(uint8_t*)0x7fff001fef2f = t326;
    *(uint8_t*)0x7fff001fef2e = t327;
    *(uint8_t*)0x7fff001fef2d = t328;
    *(uint8_t*)0x7fff001fef2c = t329;
    *(uint8_t*)0x7fff001fef2b = t330;
    *(uint8_t*)0x7fff001fef2a = t331;
    *(uint8_t*)0x7fff001fef29 = t332;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t333;
    *(uint8_t*)0x7fff001fef3e = t334;
    *(uint8_t*)0x7fff001fef3d = t335;
    *(uint8_t*)0x7fff001fef3c = t336;
    *(uint8_t*)0x7fff001fef3b = t337;
    *(uint8_t*)0x7fff001fef3a = t338;
    *(uint8_t*)0x7fff001fef39 = t339;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t340;
    *(uint8_t*)0x7fff001fef46 = t341;
    *(uint8_t*)0x7fff001fef45 = t342;
    *(uint8_t*)0x7fff001fef44 = t343;
    *(uint8_t*)0x7fff001fef43 = t344;
    *(uint8_t*)0x7fff001fef42 = t345;
    *(uint8_t*)0x7fff001fef41 = t346;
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
    *(uint8_t*)0x7fff001fef67 = t347;
    *(uint8_t*)0x7fff001fef66 = t348;
    *(uint8_t*)0x7fff001fef65 = t349;
    *(uint8_t*)0x7fff001fef64 = t350;
    *(uint8_t*)0x7fff001fef63 = t351;
    *(uint8_t*)0x7fff001fef62 = t352;
    *(uint8_t*)0x7fff001fef61 = t353;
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
    *(uint8_t*)0x7fff001fef97 = t354;
    *(uint8_t*)0x7fff001fef96 = t355;
    *(uint8_t*)0x7fff001fef95 = t356;
    *(uint8_t*)0x7fff001fef94 = t357;
    *(uint8_t*)0x7fff001fef93 = t358;
    *(uint8_t*)0x7fff001fef92 = t359;
    *(uint8_t*)0x7fff001fef91 = t360;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t361;
    *(uint8_t*)0x7fff001fef9e = t362;
    *(uint8_t*)0x7fff001fef9d = t363;
    *(uint8_t*)0x7fff001fef9c = t364;
    *(uint8_t*)0x7fff001fef9b = t365;
    *(uint8_t*)0x7fff001fef9a = t366;
    *(uint8_t*)0x7fff001fef99 = t367;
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
    *(uint8_t*)0x7fff001fefb7 = t368;
    *(uint8_t*)0x7fff001fefb6 = t369;
    *(uint8_t*)0x7fff001fefb5 = t370;
    *(uint8_t*)0x7fff001fefb4 = t371;
    *(uint8_t*)0x7fff001fefb3 = t372;
    *(uint8_t*)0x7fff001fefb2 = t373;
    *(uint8_t*)0x7fff001fefb1 = t374;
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

    // 0x14047d9dc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14010d5c2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14010d5d3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ee1a33: push rbp
    *(uint8_t*)0x7fff001fee37 = t347;
    *(uint8_t*)0x7fff001fee36 = t348;
    *(uint8_t*)0x7fff001fee35 = t349;
    *(uint8_t*)0x7fff001fee34 = t350;
    *(uint8_t*)0x7fff001fee33 = t351;
    *(uint8_t*)0x7fff001fee32 = t352;
    *(uint8_t*)0x7fff001fee31 = t353;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ee1a43: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t375;
    *(uint8_t*)0x7fff001fed5e = t376;
    *(uint8_t*)0x7fff001fed5d = t377;
    *(uint8_t*)0x7fff001fed5c = t378;
    *(uint8_t*)0x7fff001fed5b = t379;
    *(uint8_t*)0x7fff001fed5a = t380;
    *(uint8_t*)0x7fff001fed59 = t381;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x141ee1a73: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa84631358f8918c;

    // 0x141ee1aa9: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2885;

    // 0x141ee1ad4: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2837;

    // 0x141ee1aed: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb309fa6c6d283152;

    // 0x141ee1b09: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2950;

    // 0x141ee1b24: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3039;

    // 0x141ee1b2b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2987;

    // 0x141ee1b42: mov ecx, edi
    *(bytes<0>*)<sym> = t382;

    // 0x141ee1b44: and ecx, eax
    *(bytes<0>*)<sym> = t383;

    // 0x141ee1b46: mov esi, edi
    *(bytes<0>*)<sym> = t382;

    // 0x141ee1b48: and esi, 1
    *(bytes<0>*)<sym> = t384;

    // 0x141ee1b4b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t385;
    *(uint8_t*)0x7fff001fed56 = t386;
    *(uint8_t*)0x7fff001fed55 = t387;
    *(uint8_t*)0x7fff001fed54 = t388;
    *(uint8_t*)0x7fff001fed53 = t389;
    *(uint8_t*)0x7fff001fed52 = t390;
    *(uint8_t*)0x7fff001fed51 = t391;
    *(uint64_t*)0x7fff001fed50 = v3090;

    // 0x141ee1b52: lea edx, [rdi + 1]
    *(bytes<0>*)<sym> = t392;

    // 0x141ee1b55: and edx, eax
    *(bytes<0>*)<sym> = t393;

    // 0x141ee1b57: neg esi
    *(bytes<0>*)<sym> = t394;

    // 0x141ee1b59: add esi, edi
    *(bytes<0>*)<sym> = t395;

    // 0x141ee1b5b: inc esi
    *(bytes<0>*)<sym> = t396;

    // 0x141ee1b5d: and esi, eax
    *(bytes<0>*)<sym> = t397;

    // 0x141ee1b5f: mov r11d, edi
    *(bytes<0>*)<sym> = t382;

    // 0x141ee1b65: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t398;
    *(uint8_t*)0x7fff001fede6 = t399;
    *(uint8_t*)0x7fff001fede5 = t400;
    *(uint8_t*)0x7fff001fede4 = t401;
    *(uint8_t*)0x7fff001fede3 = t402;
    *(uint8_t*)0x7fff001fede2 = t403;
    *(uint8_t*)0x7fff001fede1 = t404;
    *(uint64_t*)0x7fff001fede0 = v3069;

    // 0x141ee1b69: shr r11d, 0xf
    *(bytes<0>*)<sym> = t405;

    // 0x141ee1b70: and edi, eax
    *(bytes<0>*)<sym> = t406;

    // 0x141ee1b72: cmp dx, cx
    *(bytes<0>*)<sym> = t407;

    // 0x141ee1b7a: mov ecx, r11d
    *(bytes<0>*)<sym> = t408;

    // 0x141ee1b7d: and ecx, eax
    *(bytes<0>*)<sym> = t409;

    // 0x141ee1b7f: cmp dx, si
    *(bytes<0>*)<sym> = t410;

    // 0x141ee1b87: and eax, r11d
    *(bytes<0>*)<sym> = t411;

    // 0x141ee1b8a: shl r11d, 0xf
    *(bytes<0>*)<sym> = t412;

    // 0x141ee1b8e: or r11d, esi
    *(bytes<0>*)<sym> = t413;

    // 0x141ee1b91: mov edx, r10d
    *(bytes<0>*)<sym> = t414;

    // 0x141ee1b94: shr edx, 0x1e
    *(bytes<0>*)<sym> = t415;

    // 0x141ee1b97: cmp cx, di
    *(bytes<0>*)<sym> = t416;

    // 0x141ee1b9d: cmp cx, ax
    *(bytes<0>*)<sym> = t417;

    // 0x141ee1ba3: movzx eax, dl
    *(bytes<0>*)<sym> = t418;
    *(bytes<0>*)<sym> = t419;

    // 0x141ee1ba6: shl eax, 0x1e
    *(bytes<0>*)<sym> = t420;

    // 0x141ee1ba9: and r11d, 0x3fffffff
    *(bytes<0>*)<sym> = t421;

    // 0x141ee1bb0: or r11d, eax
    *(bytes<0>*)<sym> = t422;

    // 0x141ee1bed: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xca3d6b6409189d20;

    // 0x141ee1bf6: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3382;

    // 0x141ee1c34: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2904;

    // 0x141ee1c5f: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x37;
    *(uint8_t*)0x7fff001fed86 = 0x90;
    *(uint8_t*)0x7fff001fed85 = 0xd;
    *(uint8_t*)0x7fff001fed84 = 0x2a;
    *(uint8_t*)0x7fff001fed83 = 0xcd;
    *(uint8_t*)0x7fff001fed82 = 0xe8;
    *(uint8_t*)0x7fff001fed81 = 0x6a;
    *(uint64_t*)0x7fff001fed80 = v3522;

    // 0x141ee1c9e: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3541;

    // 0x141ee1ccc: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2807;

    // 0x141ee1d21: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee1d28: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x1d537c;

    // 0x141ee1d68: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee1d74: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee1d7e: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x2dcf12;

    // 0x141ee1da3: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4014;

    // 0x141ee1df8: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4099;

    // 0x141ee1e23: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x2;
    *(uint8_t*)0x7fff001fed96 = 0x10;
    *(uint8_t*)0x7fff001fed95 = 0x1b;
    *(uint8_t*)0x7fff001fed94 = 0x73;
    *(uint8_t*)0x7fff001fed93 = 0xc4;
    *(uint8_t*)0x7fff001fed92 = 0x9d;
    *(uint8_t*)0x7fff001fed91 = 0x53;
    *(uint64_t*)0x7fff001fed90 = v4168;

    // 0x141ee1f08: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t423;
    *(uint8_t*)0x7fff001fed76 = t424;
    *(uint8_t*)0x7fff001fed75 = t425;
    *(uint8_t*)0x7fff001fed74 = t426;
    *(uint8_t*)0x7fff001fed73 = t427;
    *(uint8_t*)0x7fff001fed72 = t428;
    *(uint8_t*)0x7fff001fed71 = t429;
    *(uint64_t*)0x7fff001fed70 = v4427;

    // 0x141ee1f61: cmp r9, rcx
    *(bytes<0>*)<sym> = t430;

    // 0x141ee1f67: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xc7;
    *(uint8_t*)0x7fff001fedbe = 0xa;
    *(uint8_t*)0x7fff001fedbd = 0x23;
    *(uint8_t*)0x7fff001fedbc = 0x63;
    *(uint8_t*)0x7fff001fedbb = 0xf6;
    *(uint8_t*)0x7fff001fedba = 0x71;
    *(uint8_t*)0x7fff001fedb9 = 0x96;
    *(uint64_t*)0x7fff001fedb8 = v4546;

    // 0x141ee1f6f: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t431;
    *(uint8_t*)0x7fff001fed8e = t432;
    *(uint8_t*)0x7fff001fed8d = t433;
    *(uint8_t*)0x7fff001fed8c = t434;
    *(uint8_t*)0x7fff001fed8b = t435;
    *(uint8_t*)0x7fff001fed8a = t436;
    *(uint8_t*)0x7fff001fed89 = t437;
    *(uint64_t*)0x7fff001fed88 = v4559;

    // 0x141ee1f84: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t438;
    *(uint8_t*)0x7fff001fed7e = t439;
    *(uint8_t*)0x7fff001fed7d = t440;
    *(uint8_t*)0x7fff001fed7c = t441;
    *(uint8_t*)0x7fff001fed7b = t442;
    *(uint8_t*)0x7fff001fed7a = t443;
    *(uint8_t*)0x7fff001fed79 = t444;
    *(uint64_t*)0x7fff001fed78 = v4574;

    // 0x141ee1f92: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t445;
    *(uint8_t*)0x7fff001fed9e = t446;
    *(uint8_t*)0x7fff001fed9d = t447;
    *(uint8_t*)0x7fff001fed9c = t448;
    *(uint8_t*)0x7fff001fed9b = t449;
    *(uint8_t*)0x7fff001fed9a = t450;
    *(uint8_t*)0x7fff001fed99 = t451;
    *(uint64_t*)0x7fff001fed98 = v4587;

    // 0x141ee1fa0: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t452;
    *(uint8_t*)0x7fff001fed66 = t453;
    *(uint8_t*)0x7fff001fed65 = t454;
    *(uint8_t*)0x7fff001fed64 = t455;
    *(uint8_t*)0x7fff001fed63 = t456;
    *(uint8_t*)0x7fff001fed62 = t457;
    *(uint8_t*)0x7fff001fed61 = t458;
    *(uint64_t*)0x7fff001fed60 = v4600;

    // 0x141ee1fb9: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4617;

    // 0x141ee1fcb: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4632;

    // 0x141ee2008: mov dword ptr [r10 + rcx], r11d
    *(uint8_t*)0x7fff001fed43 = t459;
    *(uint8_t*)0x7fff001fed42 = t460;
    *(uint8_t*)0x7fff001fed41 = t461;
    *(uint8_t*)0x7fff001fed40 = t462;
    *(uint32_t*)0x7fff001fed40 = v3317;

    // 0x141ee200c: and ebx, r8d
    *(bytes<0>*)<sym> = t463;

    // 0x141ee200f: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t464;
    *(uint8_t*)0x7fff001fee0e = t465;
    *(uint8_t*)0x7fff001fee0d = t466;
    *(uint8_t*)0x7fff001fee0c = t467;
    *(uint8_t*)0x7fff001fee0b = t468;
    *(uint8_t*)0x7fff001fee0a = t469;
    *(uint8_t*)0x7fff001fee09 = t470;
    *(uint64_t*)0x7fff001fee08 = v4701;

    // 0x141ee20b5: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4891;

    // 0x141ee2102: cmp r11, rcx
    *(bytes<0>*)<sym> = t471;

    // 0x141ee2131: movzx ecx, bl
    *(bytes<0>*)<sym> = t472;
    *(bytes<0>*)<sym> = t473;

    // 0x141ee2134: and r14d, ecx
    *(bytes<0>*)<sym> = t474;

    // 0x141ee2137: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t475;
    *(uint8_t*)0x7fff001fee26 = t476;
    *(uint8_t*)0x7fff001fee25 = t477;
    *(uint8_t*)0x7fff001fee24 = t478;
    *(uint8_t*)0x7fff001fee23 = t479;
    *(uint8_t*)0x7fff001fee22 = t480;
    *(uint8_t*)0x7fff001fee21 = t481;
    *(uint64_t*)0x7fff001fee20 = v5048;

    // 0x141ee2258: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5404;

    // 0x141ee2270: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5432;

    // 0x141ee22a0: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t482;
    *(uint8_t*)0x7fff001feda6 = t483;
    *(uint8_t*)0x7fff001feda5 = t484;
    *(uint8_t*)0x7fff001feda4 = t485;
    *(uint8_t*)0x7fff001feda3 = t486;
    *(uint8_t*)0x7fff001feda2 = t487;
    *(uint8_t*)0x7fff001feda1 = t488;
    *(uint64_t*)0x7fff001feda0 = v5501;

    // 0x141ee22b0: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t489;
    *(uint8_t*)0x7fff001fedae = t490;
    *(uint8_t*)0x7fff001fedad = t491;
    *(uint8_t*)0x7fff001fedac = t492;
    *(uint8_t*)0x7fff001fedab = t493;
    *(uint8_t*)0x7fff001fedaa = t494;
    *(uint8_t*)0x7fff001feda9 = t495;
    *(uint64_t*)0x7fff001feda8 = v5162;

    // 0x141ee2390: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5780;

    // 0x141ee23db: mov qword ptr [rcx + r11], r13
    *(uint8_t*)0x7fff001ff00f = 0x2;
    *(uint8_t*)0x7fff001ff00e = 0x10;
    *(uint8_t*)0x7fff001ff00d = 0x1b;
    *(uint8_t*)0x7fff001ff00c = 0x73;
    *(uint8_t*)0x7fff001ff00b = 0xc4;
    *(uint8_t*)0x7fff001ff00a = 0x9d;
    *(uint8_t*)0x7fff001ff009 = 0x53;
    *(uint64_t*)0x7fff001ff008 = v5850;

    // 0x141ee23f8: cmp r12, rcx
    *(bytes<0>*)<sym> = t496;

    // 0x141ee2429: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5947;

    // 0x141ee2488: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t497;
    *(uint8_t*)0x7fff001fee16 = t498;
    *(uint8_t*)0x7fff001fee15 = t499;
    *(uint8_t*)0x7fff001fee14 = t500;
    *(uint8_t*)0x7fff001fee13 = t501;
    *(uint8_t*)0x7fff001fee12 = t502;
    *(uint8_t*)0x7fff001fee11 = t503;
    *(uint64_t*)0x7fff001fee10 = v6089;

    // 0x141ee2533: mov esi, r13d
    *(bytes<0>*)<sym> = t504;

    // 0x141ee2543: cmp rsi, rbx
    *(bytes<0>*)<sym> = t505;

    // 0x141ee254a: cmp rbx, r10
    *(bytes<0>*)<sym> = t506;

    // 0x141ee254d: sbb r14d, 0
    *(bytes<0>*)<sym> = t507;

    // 0x141ee25ad: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t508;
    *(uint8_t*)0x7fff001fede6 = t509;
    *(uint8_t*)0x7fff001fede5 = t510;
    *(uint8_t*)0x7fff001fede4 = t511;
    *(uint8_t*)0x7fff001fede3 = t512;
    *(uint8_t*)0x7fff001fede2 = t513;
    *(uint8_t*)0x7fff001fede1 = t514;
    *(uint64_t*)0x7fff001fede0 = v6487;

    // 0x141ee2630: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee2639: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0xf8000001;

    // 0x141ee2667: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee2670: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee2686: test edi, 0x7e00001
    *(bytes<0>*)<sym> = 0x7e00001;

    // 0x141ee2694: cmp edx, r12d
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x141ee269f: mov qword ptr [rdx], r9
    *(uint8_t*)0x7fff001fee47 = t515;
    *(uint8_t*)0x7fff001fee46 = t516;
    *(uint8_t*)0x7fff001fee45 = t517;
    *(uint8_t*)0x7fff001fee44 = t518;
    *(uint8_t*)0x7fff001fee43 = t519;
    *(uint8_t*)0x7fff001fee42 = t520;
    *(uint8_t*)0x7fff001fee41 = t521;
    *(uint64_t*)0x7fff001fee40 = v6842;

    // 0x141ee26a6: mov qword ptr [rdx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t522;
    *(uint8_t*)0x7fff001fee4e = t523;
    *(uint8_t*)0x7fff001fee4d = t524;
    *(uint8_t*)0x7fff001fee4c = t525;
    *(uint8_t*)0x7fff001fee4b = t526;
    *(uint8_t*)0x7fff001fee4a = t527;
    *(uint8_t*)0x7fff001fee49 = t528;
    *(uint64_t*)0x7fff001fee48 = v6855;

    // 0x141ee26aa: mov qword ptr [rdx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t529;
    *(uint8_t*)0x7fff001fee76 = t530;
    *(uint8_t*)0x7fff001fee75 = t531;
    *(uint8_t*)0x7fff001fee74 = t532;
    *(uint8_t*)0x7fff001fee73 = t533;
    *(uint8_t*)0x7fff001fee72 = t534;
    *(uint8_t*)0x7fff001fee71 = t535;
    *(uint64_t*)0x7fff001fee70 = v6590;

    // 0x141ee26db: mov qword ptr [rdx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t536;
    *(uint8_t*)0x7fff001fef2e = t537;
    *(uint8_t*)0x7fff001fef2d = t538;
    *(uint8_t*)0x7fff001fef2c = t539;
    *(uint8_t*)0x7fff001fef2b = t540;
    *(uint8_t*)0x7fff001fef2a = t541;
    *(uint8_t*)0x7fff001fef29 = t542;
    *(uint64_t*)0x7fff001fef28 = v6933;

    // 0x141ee26f0: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x59;
    *(uint8_t*)0x7fff001fee2e = 0x34;
    *(uint8_t*)0x7fff001fee2d = 0xe;
    *(uint8_t*)0x7fff001fee2c = 0x2;
    *(uint8_t*)0x7fff001fee2b = 0x6b;
    *(uint8_t*)0x7fff001fee2a = 0x80;
    *(uint8_t*)0x7fff001fee29 = 0x13;
    *(uint64_t*)0x7fff001fee28 = v6954;

    // 0x141ee2710: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xce;
    *(uint8_t*)0x7fff001fedee = 0xdd;
    *(uint8_t*)0x7fff001feded = 0x4a;
    *(uint8_t*)0x7fff001fedec = 0x66;
    *(uint8_t*)0x7fff001fedeb = 0x8c;
    *(uint8_t*)0x7fff001fedea = 0xbc;
    *(uint8_t*)0x7fff001fede9 = 0x5;
    *(uint64_t*)0x7fff001fede8 = v6994;

    // 0x141ee2728: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t543;
    *(uint8_t*)0x7fff001fedfe = t544;
    *(uint8_t*)0x7fff001fedfd = t545;
    *(uint8_t*)0x7fff001fedfc = t546;
    *(uint8_t*)0x7fff001fedfb = t547;
    *(uint8_t*)0x7fff001fedfa = t548;
    *(uint8_t*)0x7fff001fedf9 = t549;
    *(uint64_t*)0x7fff001fedf8 = v7036;

    // 0x141ee2841: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t550;
    *(uint8_t*)0x7fff001fef36 = t551;
    *(uint8_t*)0x7fff001fef35 = t552;
    *(uint8_t*)0x7fff001fef34 = t553;
    *(uint8_t*)0x7fff001fef33 = t554;
    *(uint8_t*)0x7fff001fef32 = t555;
    *(uint8_t*)0x7fff001fef31 = t556;
    *(uint64_t*)0x7fff001fef30 = v7330;

    // 0x141ee2860: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t557;
    *(uint8_t*)0x7fff001fefb6 = t558;
    *(uint8_t*)0x7fff001fefb5 = t559;
    *(uint8_t*)0x7fff001fefb4 = t560;
    *(uint8_t*)0x7fff001fefb3 = t561;
    *(uint8_t*)0x7fff001fefb2 = t562;
    *(uint8_t*)0x7fff001fefb1 = t563;
    *(uint64_t*)0x7fff001fefb0 = v7367;

    // 0x141ee287e: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t564;
    *(uint8_t*)0x7fff001fefde = t565;
    *(uint8_t*)0x7fff001fefdd = t566;
    *(uint8_t*)0x7fff001fefdc = t567;
    *(uint8_t*)0x7fff001fefdb = t568;
    *(uint8_t*)0x7fff001fefda = t569;
    *(uint8_t*)0x7fff001fefd9 = t570;
    *(uint64_t*)0x7fff001fefd8 = v7412;

    // 0x1403b05e3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x5;
    *(uint64_t*)0x7fff001fee38 = 0x1403b05e8;

    // 0x1403b05f0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x5;
    *(uint64_t*)0x7fff001feff8 = 0x1403b05f4;

    // 0x2101b73c49d537c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t571;
    *(uint8_t*)0x2101b73c49d537c = t571;

    // 0x2101b73c49d537e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t572;
    *(uint8_t*)0x2101b73c49d537c = t572;

    // 0x2101b73c49d5380: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t573;
    *(uint8_t*)0x2101b73c49d537c = t573;

    // 0x2101b73c49d5382: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t574;
    *(uint8_t*)0x2101b73c49d537c = t574;

    // 0x2101b73c49d5384: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t575;
    *(uint8_t*)0x2101b73c49d537c = t575;

    // 0x2101b73c49d5386: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t576;
    *(uint8_t*)0x2101b73c49d537c = t576;

    // 0x2101b73c49d5388: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t577;
    *(uint8_t*)0x2101b73c49d537c = t577;

    // 0x2101b73c49d538a: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t578;
    *(uint8_t*)0x2101b73c49d537c = t578;

    // 0x2101b73c49d538c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t579;
    *(uint8_t*)0x2101b73c49d537c = t579;

    // 0x2101b73c49d538e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t580;
    *(uint8_t*)0x2101b73c49d537c = t580;

    // 0x2101b73c49d5390: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t581;
    *(uint8_t*)0x2101b73c49d537c = t581;

    // 0x2101b73c49d5392: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t582;
    *(uint8_t*)0x2101b73c49d537c = t582;

    // 0x2101b73c49d5394: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t583;
    *(uint8_t*)0x2101b73c49d537c = t583;

    // 0x2101b73c49d5396: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t584;
    *(uint8_t*)0x2101b73c49d537c = t584;

    // 0x2101b73c49d5398: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t585;
    *(uint8_t*)0x2101b73c49d537c = t585;

    // 0x2101b73c49d539a: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t586;
    *(uint8_t*)0x2101b73c49d537c = t586;

    // 0x2101b73c49d539c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t587;
    *(uint8_t*)0x2101b73c49d537c = t587;

    // 0x2101b73c49d539e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t588;
    *(uint8_t*)0x2101b73c49d537c = t588;

    // 0x2101b73c49d53a0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t589;
    *(uint8_t*)0x2101b73c49d537c = t589;

    // 0x2101b73c49d53a2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t590;
    *(uint8_t*)0x2101b73c49d537c = t590;

    // 0x2101b73c49d53a4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t591;
    *(uint8_t*)0x2101b73c49d537c = t591;

    // 0x2101b73c49d53a6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t592;
    *(uint8_t*)0x2101b73c49d537c = t592;

    // 0x2101b73c49d53a8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t593;
    *(uint8_t*)0x2101b73c49d537c = t593;

    // 0x2101b73c49d53aa: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t594;
    *(uint8_t*)0x2101b73c49d537c = t594;

    // 0x2101b73c49d53ac: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t595;
    *(uint8_t*)0x2101b73c49d537c = t595;

    // 0x2101b73c49d53ae: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t596;
    *(uint8_t*)0x2101b73c49d537c = t596;

    // 0x2101b73c49d53b0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t597;
    *(uint8_t*)0x2101b73c49d537c = t597;

    // 0x2101b73c49d53b2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t598;
    *(uint8_t*)0x2101b73c49d537c = t598;

    // 0x2101b73c49d53b4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t599;
    *(uint8_t*)0x2101b73c49d537c = t599;

    // 0x2101b73c49d53b6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t600;
    *(uint8_t*)0x2101b73c49d537c = t600;

    // 0x2101b73c49d53b8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t601;
    *(uint8_t*)0x2101b73c49d537c = t601;

    // 0x2101b73c49d53ba: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t602;
    *(uint8_t*)0x2101b73c49d537c = t602;

    // 0x2101b73c49d53bc: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t603;
    *(uint8_t*)0x2101b73c49d537c = t603;

    // 0x2101b73c49d53be: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t604;
    *(uint8_t*)0x2101b73c49d537c = t604;

    // 0x2101b73c49d53c0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t605;
    *(uint8_t*)0x2101b73c49d537c = t605;

    // 0x2101b73c49d53c2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t606;
    *(uint8_t*)0x2101b73c49d537c = t606;

    // 0x2101b73c49d53c4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t607;
    *(uint8_t*)0x2101b73c49d537c = t607;

    // 0x2101b73c49d53c6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t608;
    *(uint8_t*)0x2101b73c49d537c = t608;

    // 0x2101b73c49d53c8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t609;
    *(uint8_t*)0x2101b73c49d537c = t609;

    // 0x2101b73c49d53ca: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t610;
    *(uint8_t*)0x2101b73c49d537c = t610;

    // 0x2101b73c49d53cc: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t611;
    *(uint8_t*)0x2101b73c49d537c = t611;

    // 0x2101b73c49d53ce: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t612;
    *(uint8_t*)0x2101b73c49d537c = t612;

    // 0x2101b73c49d53d0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t613;
    *(uint8_t*)0x2101b73c49d537c = t613;
```
