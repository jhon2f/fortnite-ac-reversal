# Devirtualized pseudocode — chain driver_1403ed4eb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ed4eb` |
| seed | `0x199cc35ff8ae1def` |
| insns_emulated | `1129` |
| expected_insns | `930` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1022 |
| raw mem_writes | 1165 |
| stmts after lifting | 2187 |
| constant-only writes before fold | 1078 |
| constant-only writes after fold  | 1078 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 590 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef40
   rip = 0x140097e22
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
  t168 = zext<?>(v5432)
  t169 = (v4572 ^ v5453)
  t170 = (v5455 * v5453)
  t171 = (v5466 >> 0x3c)
  t172 = (v5475 >> 0x20)
  t173 = (v5477 >> (zext<64>(extract<7:0>(v5468)) & 0x3f))
  t174 = (v5484 ^ v5462)
  t175 = (v5491 * v5453)
  t176 = (v5498 ^ v5220)
  t177 = (v5520 - v5162)
  t178 = (v5522 - v5417)
  t179 = (v5551 + v5543)
  t180 = (v5563 ^ v5561)
  t181 = (v5565 * v5561)
  t182 = (v5576 >> 0x3c)
  t183 = (v5585 >> 0x20)
  t184 = (v5587 >> (zext<64>(extract<7:0>(v5578)) & 0x3f))
  t185 = (v5603 ^ v5601)
  t186 = (v5605 * v5601)
  t187 = (v5616 >> 0x3c)
  t188 = (v5625 >> 0x20)
  t189 = (v5627 >> (zext<64>(extract<7:0>(v5618)) & 0x3f))
  t190 = (v5594 ^ v5572)
  t191 = (v5641 * v5561)
  t192 = (v5634 ^ v5612)
  t193 = (v5652 * v5601)
  t194 = (v5648 ^ v5659)
  t195 = (v5670 ^ v5663)
  t196 = (v5681 ^ v5679)
  t197 = (v5683 * v5679)
  t198 = (v5694 >> 0x3c)
  t199 = (v5703 >> 0x20)
  t200 = (v5705 >> (zext<64>(extract<7:0>(v5696)) & 0x3f))
  t201 = (v5712 ^ v5690)
  t202 = (v5719 * v5679)
  t203 = (v5726 ^ v5659)
  t204 = (v5737 ^ v5730)
  t205 = (v5553 * v5440)
  t206 = (v5417 + v5746)
  t207 = (v5761 + v5530)
  t208 = (v5771 - v5763)
  t209 = (v5739 | v5672)
  t210 = concat(0x0, ((v5803 == 1) ? 0x1 : 0x0))
  t211 = (v5809 ^ v5807)
  t212 = (v5811 * v5807)
  t213 = (v5822 >> 0x3c)
  t214 = (v5831 >> 0x20)
  t215 = (v5833 >> (zext<64>(extract<7:0>(v5824)) & 0x3f))
  t216 = (v5840 ^ v5818)
  t217 = (v5871 * v5807)
  t218 = (v5878 ^ v5659)
  t219 = concat(0x0, ((v5904 == 1) ? 0x1 : 0x0))
  t220 = (v4189 ^ v5908)
  t221 = (v5910 * v5908)
  t222 = (v5921 >> 0x3c)
  t223 = (v5930 >> 0x20)
  t224 = (v5932 >> (zext<64>(extract<7:0>(v5923)) & 0x3f))
  t225 = (v5939 ^ v5917)
  t226 = (v5968 * v5908)
  t227 = (v5975 ^ v5659)
  t228 = (v5986 - v5162)
  t229 = (v5988 - v5417)
  t230 = (v5996 - v5746)
  t231 = (v6020 + v6012)
  t232 = (v5763 + v4546)
  t233 = (v6046 + v6038)
  t234 = (v6140 * v6132)
  t235 = (v6154 - v6146)
  t236 = (v6122 + v6156)
  t237 = (v6142 + v6172)
  t238 = (v6132 - v6176)
  t239 = (v6192 * v5048)
  t240 = (v6202 - v6146)
  t241 = (v6209 - v6172)
  t242 = (v6217 - v6196)
  t243 = (v6233 + v6225)
  t244 = (v6146 + v6172)
  t245 = (v6196 + v6245)
  t246 = (v6249 + v6251)
  t247 = (v6194 - v6251)
  t248 = (v6261 * v6269)
  t249 = (v6253 + v6271)
  t250 = -(v6283)
  t251 = zext<?>(v6295)
  t252 = (v6285 + v6296)
  t253 = (v6298 + 0x1)
  t254 = (0x1 + v6296)
  t255 = concat(0x0, (((~(v6324) & ~(v6328)) == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v6340)
  t257 = (v6349 & v6306)
  t258 = (v6341 << 0x27)
  t259 = (v6351 | v6358)
  t260 = (v6372 * v6365)
  t261 = (v6374 - v6146)
  t262 = (v6386 - v6146)
  t263 = (v6378 - v6172)
  t264 = (v6388 - v6172)
  t265 = (v6396 - v6196)
  t266 = (v6404 - v6196)
  t267 = (v6412 - v6245)
  t268 = (v6420 - v6245)
  t269 = (v6428 - v6271)
  t270 = (v6436 - v6271)
  t271 = (v6516 - v6509)
  t272 = (v6526 + v6518)
  t273 = (v6546 | v6243)
  t274 = (v6557 | v6564)
  t275 = (v6566 | v6548)
  t276 = (v6528 * v6580)
  t277 = (v6538 + v6587)
  t278 = (v6922 * v6580)
  t279 = (v6548 | v6564)
  t280 = (v7029 * v7012)
  t281 = (v7054 - v7052)
  t282 = (v7064 + v7056)
  t283 = (v7066 * v7074)
  t284 = (v7076 + v7052)
  t285 = (v7088 - v7080)
  t286 = (v5979 - v7080)
  t287 = (v7120 + v7112)
  t288 = (v7130 * v4701)
  t289 = (v7136 + v7132)
  t290 = (v7132 - v7146)
  t291 = (v7158 + v7150)
  t292 = (v7160 * v7010)
  t293 = (v7150 - v7168)
  t294 = (v7180 + v7172)
  t295 = (v7172 - v7190)
  t296 = (v7202 + v7194)
  t297 = (v7204 * v7074)
  t298 = (v7194 - v7212)
  t299 = (v7224 + v7216)
  t300 = (v7246 + v7238)
  t301 = (v7283 - v7291)
  t302 = (v7305 + v7291)
  t303 = (v7321 + v7313)
  t304 = (v7356 * v6580)
  t305 = (v7080 + v4546)
  t306 = (v7403 + v7395)
  t307 = (v7432 * v4701)
  t308 = (v7434 + v2950)
  t309 = (v7438 + v7146)
  t310 = (v7446 + v7168)
  t311 = (v7454 + v7190)
  t312 = (v7462 + v7212)
  t313 = (v7494 + v7486)
  t314 = (v7496 + v6090)
  t315 = (v7680 * v7676)
  t316 = (v7686 >> 0x20)
  t317 = (v7695 >> 0x3c)
  t318 = (v7704 >> (zext<64>(extract<7:0>(v7697)) & 0x3f))
  t319 = (v7706 ^ v7682)
  t320 = (v7713 * v7676)
  t321 = (v7720 ^ v7674)
  t322 = (v7678 * v7724)
  t323 = -(v7731)
  t324 = (v7688 >> (zext<64>(extract<7:0>(v7697)) & 0x3f))
  t325 = (v7682 ^ v7754)
  t326 = (v7761 * v7676)
  t327 = (v7768 ^ v7674)
  t328 = zext<?>(v7779)
  t329 = zext<?>(v7784)
  t330 = (v7792 * v7724)
  t331 = -(v7794)
  t332 = (v7815 * v7724)
  t333 = -(v7817)
  t334 = (v7842 * v7724)
  t335 = -(v7844)
  t336 = (v7865 * v7724)
  t337 = -(v7867)
  t338 = (v7883 * v7724)
  t339 = -(v7885)
  t340 = (v7901 * v7772)
  t341 = (v7907 ^ v7674)
  t342 = (v7909 ^ v7903)
  t343 = (v7939 * v7724)
  t344 = (v7945 - v7941)
  t345 = (v8029 * v8027)
  t346 = (v8035 >> 0x20)
  t347 = (v8044 >> 0x3c)
  t348 = (v8037 >> (zext<64>(extract<7:0>(v8046)) & 0x3f))
  t349 = (v8053 ^ v8031)
  t350 = (v8062 * v8027)
  t351 = (v8069 ^ v8023)
  t352 = (v8094 * v8073)
  t353 = -(v8096)
  t354 = (v8112 * v8073)
  t355 = (v8118 ^ v8023)
  t356 = (v8120 ^ v8114)
  t357 = (v8134 * v8073)
  t358 = (v8140 - v8136)
  t359 = (v8206 * v8204)
  t360 = (v8212 >> 0x20)
  t361 = (v8221 >> 0x3c)
  t362 = (v8214 >> (zext<64>(extract<7:0>(v8223)) & 0x3f))
  t363 = (v8230 ^ v8208)
  t364 = (v8237 * v8204)
  t365 = (v8244 ^ v8202)
  t366 = (v8255 * v8248)
  t367 = (v8261 ^ v8257)
  t368 = (v8270 * v8248)
  t369 = (v8276 ^ v8272)
  t370 = (v8285 * v8248)
  t371 = (v8291 ^ v8287)
  t372 = extract<63:56>(v2048)
  t373 = extract<55:48>(v2048)
  t374 = extract<47:40>(v2048)
  t375 = extract<39:32>(v2048)
  t376 = extract<31:24>(v2048)
  t377 = extract<23:16>(v2048)
  t378 = extract<15:8>(v2048)
  t379 = extract<63:56>(v2050)
  t380 = extract<55:48>(v2050)
  t381 = extract<47:40>(v2050)
  t382 = extract<39:32>(v2050)
  t383 = extract<31:24>(v2050)
  t384 = extract<23:16>(v2050)
  t385 = extract<15:8>(v2050)
  t386 = extract<63:56>(v2054)
  t387 = extract<55:48>(v2054)
  t388 = extract<47:40>(v2054)
  t389 = extract<39:32>(v2054)
  t390 = extract<31:24>(v2054)
  t391 = extract<23:16>(v2054)
  t392 = extract<15:8>(v2054)
  t393 = extract<63:56>(v2058)
  t394 = extract<55:48>(v2058)
  t395 = extract<47:40>(v2058)
  t396 = extract<39:32>(v2058)
  t397 = extract<31:24>(v2058)
  t398 = extract<23:16>(v2058)
  t399 = extract<15:8>(v2058)
  t400 = extract<63:56>(v2056)
  t401 = extract<55:48>(v2056)
  t402 = extract<47:40>(v2056)
  t403 = extract<39:32>(v2056)
  t404 = extract<31:24>(v2056)
  t405 = extract<23:16>(v2056)
  t406 = extract<15:8>(v2056)
  t407 = extract<63:56>(v2051)
  t408 = extract<55:48>(v2051)
  t409 = extract<47:40>(v2051)
  t410 = extract<39:32>(v2051)
  t411 = extract<31:24>(v2051)
  t412 = extract<23:16>(v2051)
  t413 = extract<15:8>(v2051)
  t414 = extract<63:56>(v2053)
  t415 = extract<55:48>(v2053)
  t416 = extract<47:40>(v2053)
  t417 = extract<39:32>(v2053)
  t418 = extract<31:24>(v2053)
  t419 = extract<23:16>(v2053)
  t420 = extract<15:8>(v2053)
  t421 = extract<63:56>(v2055)
  t422 = extract<55:48>(v2055)
  t423 = extract<47:40>(v2055)
  t424 = extract<39:32>(v2055)
  t425 = extract<31:24>(v2055)
  t426 = extract<23:16>(v2055)
  t427 = extract<15:8>(v2055)
  t428 = extract<63:56>(v2057)
  t429 = extract<55:48>(v2057)
  t430 = extract<47:40>(v2057)
  t431 = extract<39:32>(v2057)
  t432 = extract<31:24>(v2057)
  t433 = extract<23:16>(v2057)
  t434 = extract<15:8>(v2057)
  t435 = extract<63:56>(v2403)
  t436 = extract<55:48>(v2403)
  t437 = extract<47:40>(v2403)
  t438 = extract<39:32>(v2403)
  t439 = extract<31:24>(v2403)
  t440 = extract<23:16>(v2403)
  t441 = extract<15:8>(v2403)
  t442 = extract<63:56>(v2059)
  t443 = extract<55:48>(v2059)
  t444 = extract<47:40>(v2059)
  t445 = extract<39:32>(v2059)
  t446 = extract<31:24>(v2059)
  t447 = extract<23:16>(v2059)
  t448 = extract<15:8>(v2059)
  t449 = extract<63:56>(v2049)
  t450 = extract<55:48>(v2049)
  t451 = extract<47:40>(v2049)
  t452 = extract<39:32>(v2049)
  t453 = extract<31:24>(v2049)
  t454 = extract<23:16>(v2049)
  t455 = extract<15:8>(v2049)
  t456 = extract<63:56>(v2792)
  t457 = extract<55:48>(v2792)
  t458 = extract<47:40>(v2792)
  t459 = extract<39:32>(v2792)
  t460 = extract<31:24>(v2792)
  t461 = extract<23:16>(v2792)
  t462 = extract<15:8>(v2792)
  t463 = extract<31:0>(v3069)
  t464 = (v3075 & 0x7fff)
  t465 = (v3086 & 0x1)
  t466 = extract<63:56>(v3090)
  t467 = extract<55:48>(v3090)
  t468 = extract<47:40>(v3090)
  t469 = extract<39:32>(v3090)
  t470 = extract<31:24>(v3089)
  t471 = extract<23:16>(v3089)
  t472 = extract<15:8>(v3089)
  t473 = extract<31:0>((0x1 + v3069))
  t474 = (v3108 & 0x7fff)
  t475 = -(v3089)
  t476 = (v3119 + extract<31:0>(v3069))
  t477 = (v3128 + 0x1)
  t478 = (v3137 & 0x7fff)
  t479 = extract<63:56>(v3069)
  t480 = extract<55:48>(v3069)
  t481 = extract<47:40>(v3069)
  t482 = extract<39:32>(v3069)
  t483 = extract<31:24>(v3069)
  t484 = extract<23:16>(v3069)
  t485 = extract<15:8>(v3069)
  t486 = (v3153 >> 0xf)
  t487 = (v3169 & 0x7fff)
  t488 = (extract<15:0>(v3111) - extract<15:0>(v3078))
  t489 = extract<31:0>(v3195)
  t490 = (v3203 & 0x7fff)
  t491 = (extract<15:0>(v3111) - extract<15:0>(v3145))
  t492 = (0x7fff & extract<31:0>(v3222))
  t493 = (extract<31:0>(v3222) << 0xf)
  t494 = (v3238 | v3145)
  t495 = extract<31:0>(v3156)
  t496 = (v3254 >> 0x1e)
  t497 = (extract<15:0>(v3206) - extract<15:0>(v3179))
  t498 = (extract<15:0>(v3206) - extract<15:0>(v3230))
  t499 = ((extract<7:0>(v3257) + zext<?>(v3267)) - zext<?>(v3283))
  t500 = zext<?>(v3297)
  t501 = (v3298 << 0x1e)
  t502 = (v3246 & 0x3fffffff)
  t503 = (v3309 | v3301)
  t504 = extract<63:56>(v4427)
  t505 = extract<55:48>(v4427)
  t506 = extract<47:40>(v4427)
  t507 = extract<39:32>(v4427)
  t508 = extract<31:24>(v4427)
  t509 = extract<23:16>(v4427)
  t510 = extract<15:8>(v4427)
  t511 = (v4522 - v4529)
  t512 = extract<63:56>(v4559)
  t513 = extract<55:48>(v4559)
  t514 = extract<47:40>(v4559)
  t515 = extract<39:32>(v4559)
  t516 = extract<31:24>(v4559)
  t517 = extract<23:16>(v4559)
  t518 = extract<15:8>(v4559)
  t519 = extract<63:56>(v4574)
  t520 = extract<55:48>(v4574)
  t521 = extract<47:40>(v4574)
  t522 = extract<39:32>(v4574)
  t523 = extract<31:24>(v4574)
  t524 = extract<23:16>(v4574)
  t525 = extract<15:8>(v4574)
  t526 = extract<63:56>(v4587)
  t527 = extract<55:48>(v4587)
  t528 = extract<47:40>(v4587)
  t529 = extract<39:32>(v4587)
  t530 = extract<31:24>(v4587)
  t531 = extract<23:16>(v4587)
  t532 = extract<15:8>(v4587)
  t533 = extract<63:56>(v4600)
  t534 = extract<55:48>(v4600)
  t535 = extract<47:40>(v4600)
  t536 = extract<39:32>(v4600)
  t537 = extract<31:24>(v4600)
  t538 = extract<23:16>(v4600)
  t539 = extract<15:8>(v4600)
  t540 = extract<31:24>(v3317)
  t541 = extract<23:16>(v3317)
  t542 = extract<15:8>(v3317)
  t543 = extract<7:0>(v3317)
  t544 = (extract<31:0>(v4647) & extract<31:0>(v4469))
  t545 = extract<63:56>(v4701)
  t546 = extract<55:48>(v4701)
  t547 = extract<47:40>(v4701)
  t548 = extract<39:32>(v4701)
  t549 = extract<31:24>(v4700)
  t550 = extract<23:16>(v4700)
  t551 = extract<15:8>(v4700)
  t552 = (v4975 - v4982)
  t553 = (((v4913 == 1) ? 0x1 : 0x0) & 0x1)
  t554 = zext<?>(v5043)
  t555 = (extract<31:0>(v5001) & v5044)
  t556 = extract<63:56>(v5048)
  t557 = extract<55:48>(v5048)
  t558 = extract<47:40>(v5048)
  t559 = extract<39:32>(v5048)
  t560 = extract<31:24>(v5047)
  t561 = extract<23:16>(v5047)
  t562 = extract<15:8>(v5047)
  t563 = (extract<31:0>(v5430) & 0x1)
  t564 = extract<63:56>(v5433)
  t565 = extract<55:48>(v5433)
  t566 = extract<47:40>(v5433)
  t567 = extract<39:32>(v5433)
  t568 = extract<31:24>(v5432)
  t569 = extract<23:16>(v5432)
  t570 = extract<15:8>(v5432)
  t571 = extract<63:56>(v5502)
  t572 = extract<55:48>(v5502)
  t573 = extract<47:40>(v5502)
  t574 = extract<39:32>(v5502)
  t575 = extract<31:24>(v5502)
  t576 = extract<23:16>(v5502)
  t577 = extract<15:8>(v5502)
  t578 = extract<63:56>(v5162)
  t579 = extract<55:48>(v5162)
  t580 = extract<47:40>(v5162)
  t581 = extract<39:32>(v5162)
  t582 = extract<31:24>(v5162)
  t583 = extract<23:16>(v5162)
  t584 = extract<15:8>(v5162)
  t585 = (v5882 - v5889)
  t586 = extract<63:56>(v6090)
  t587 = extract<55:48>(v6090)
  t588 = extract<47:40>(v6090)
  t589 = extract<39:32>(v6090)
  t590 = extract<31:24>(v6090)
  t591 = extract<23:16>(v6090)
  t592 = extract<15:8>(v6090)
  t593 = extract<31:0>(v6293)
  t594 = (v6296 - v6313)
  t595 = (v6313 - v6306)
  t596 = (extract<31:0>(v6330) - zext<?>(v6334))
  t597 = extract<63:56>(v6488)
  t598 = extract<55:48>(v6488)
  t599 = extract<47:40>(v6488)
  t600 = extract<39:32>(v6488)
  t601 = extract<31:24>(v6488)
  t602 = extract<23:16>(v6488)
  t603 = extract<15:8>(v6488)
  t604 = extract<63:56>(v6843)
  t605 = extract<55:48>(v6843)
  t606 = extract<47:40>(v6843)
  t607 = extract<39:32>(v6843)
  t608 = extract<31:24>(v6843)
  t609 = extract<23:16>(v6843)
  t610 = extract<15:8>(v6843)
  t611 = extract<63:56>(v6856)
  t612 = extract<55:48>(v6856)
  t613 = extract<47:40>(v6856)
  t614 = extract<39:32>(v6856)
  t615 = extract<31:24>(v6856)
  t616 = extract<23:16>(v6856)
  t617 = extract<15:8>(v6856)
  t618 = extract<63:56>(v6591)
  t619 = extract<55:48>(v6591)
  t620 = extract<47:40>(v6591)
  t621 = extract<39:32>(v6591)
  t622 = extract<31:24>(v6591)
  t623 = extract<23:16>(v6591)
  t624 = extract<15:8>(v6591)
  t625 = extract<63:56>(v6934)
  t626 = extract<55:48>(v6934)
  t627 = extract<47:40>(v6934)
  t628 = extract<39:32>(v6934)
  t629 = extract<31:24>(v6934)
  t630 = extract<23:16>(v6934)
  t631 = extract<15:8>(v6934)
  t632 = extract<63:56>(v7037)
  t633 = extract<55:48>(v7037)
  t634 = extract<47:40>(v7037)
  t635 = extract<39:32>(v7037)
  t636 = extract<31:24>(v7037)
  t637 = extract<23:16>(v7037)
  t638 = extract<15:8>(v7037)
  t639 = extract<63:56>(v7331)
  t640 = extract<55:48>(v7331)
  t641 = extract<47:40>(v7331)
  t642 = extract<39:32>(v7331)
  t643 = extract<31:24>(v7331)
  t644 = extract<23:16>(v7331)
  t645 = extract<15:8>(v7331)
  t646 = extract<63:56>(v7368)
  t647 = extract<55:48>(v7368)
  t648 = extract<47:40>(v7368)
  t649 = extract<39:32>(v7368)
  t650 = extract<31:24>(v7368)
  t651 = extract<23:16>(v7368)
  t652 = extract<15:8>(v7368)
  t653 = extract<63:56>(v7413)
  t654 = extract<55:48>(v7413)
  t655 = extract<47:40>(v7413)
  t656 = extract<39:32>(v7413)
  t657 = extract<31:24>(v7413)
  t658 = extract<23:16>(v7413)
  t659 = extract<15:8>(v7413)
  t660 = extract<63:56>(v7552)
  t661 = extract<55:48>(v7552)
  t662 = extract<47:40>(v7552)
  t663 = extract<39:32>(v7552)
  t664 = extract<31:24>(v7552)
  t665 = extract<23:16>(v7552)
  t666 = extract<15:8>(v7552)
  t667 = extract<63:56>(v7560)
  t668 = extract<55:48>(v7560)
  t669 = extract<47:40>(v7560)
  t670 = extract<39:32>(v7560)
  t671 = extract<31:24>(v7560)
  t672 = extract<23:16>(v7560)
  t673 = extract<15:8>(v7560)
  t674 = extract<63:56>(v7592)
  t675 = extract<55:48>(v7592)
  t676 = extract<47:40>(v7592)
  t677 = extract<39:32>(v7592)
  t678 = extract<31:24>(v7592)
  t679 = extract<23:16>(v7592)
  t680 = extract<15:8>(v7592)
  t681 = extract<63:56>(v7590)
  t682 = extract<55:48>(v7590)
  t683 = extract<47:40>(v7590)
  t684 = extract<39:32>(v7590)
  t685 = extract<31:24>(v7590)
  t686 = extract<23:16>(v7590)
  t687 = extract<15:8>(v7590)
  t688 = (extract<31:0>(v7772) * 0xf388834f)
  t689 = (v7779 ^ 0x5437882a)
  t690 = extract<31:24>(v7784)
  t691 = extract<23:16>(v7784)
  t692 = extract<15:8>(v7784)
  t693 = extract<7:0>(v7784)
  t694 = extract<63:56>(v7772)
  t695 = extract<55:48>(v7772)
  t696 = extract<47:40>(v7772)
  t697 = extract<39:32>(v7772)
  t698 = extract<31:24>(v7772)
  t699 = extract<23:16>(v7772)
  t700 = extract<15:8>(v7772)
  t701 = extract<63:56>(v7785)
  t702 = extract<55:48>(v7785)
  t703 = extract<47:40>(v7785)
  t704 = extract<39:32>(v7785)
  t705 = extract<63:56>(v7737)
  t706 = extract<55:48>(v7737)
  t707 = extract<47:40>(v7737)
  t708 = extract<39:32>(v7737)
  t709 = extract<31:24>(v7737)
  t710 = extract<23:16>(v7737)
  t711 = extract<15:8>(v7737)
  t712 = extract<63:56>(v7724)
  t713 = extract<55:48>(v7724)
  t714 = extract<47:40>(v7724)
  t715 = extract<39:32>(v7724)
  t716 = extract<31:24>(v7724)
  t717 = extract<23:16>(v7724)
  t718 = extract<15:8>(v7724)
  t719 = extract<63:56>(v8023)
  t720 = extract<55:48>(v8023)
  t721 = extract<47:40>(v8023)
  t722 = extract<39:32>(v8023)
  t723 = extract<31:24>(v8023)
  t724 = extract<23:16>(v8023)
  t725 = extract<15:8>(v8023)
  t726 = extract<63:56>(v8073)
  t727 = extract<55:48>(v8073)
  t728 = extract<47:40>(v8073)
  t729 = extract<39:32>(v8073)
  t730 = extract<31:24>(v8073)
  t731 = extract<23:16>(v8073)
  t732 = extract<15:8>(v8073)
  t733 = (v8278 & v8263)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141aa76ab: mov rax, qword ptr [r12]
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

    // 0x141ee1c30: imul rcx, rsi
    rcx = v3424;

    // 0x141ee1c38: mov rax, qword ptr [r15 + 0xa8]
    rax = v2315;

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

    // 0x141ee1de4: imul rdi, qword ptr [rbp - 0x20]
    rdi = v4085;

    // 0x141ee1dff: add rax, rsi
    rax = v4038;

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

    // 0x141ee225c: imul r10, r8
    r10 = v5396;

    // 0x141ee2260: or rax, rcx
    rax = t166;

    // 0x141ee2268: sete al
    rax = t167;

    // 0x141ee226b: and eax, edi
    rax = t168;

    // 0x141ee226d: mov rdi, rax
    rdi = v5433;

    // 0x141ee227e: xor rsi, rax
    rsi = t169;

    // 0x141ee2281: imul rsi, rax
    rsi = t170;

    // 0x141ee2285: mov rcx, rsi
    rcx = v5462;

    // 0x141ee2288: shr rcx, 0x3c
    rcx = t171;

    // 0x141ee228c: mov r8, rsi
    r8 = v5462;

    // 0x141ee228f: shr r8, 0x20
    r8 = t172;

    // 0x141ee2293: shr r8, cl
    r8 = t173;

    // 0x141ee2296: xor r8, rsi
    r8 = t174;

    // 0x141ee2299: imul r8, rax
    r8 = t175;

    // 0x141ee229d: xor r8, rdx
    r8 = t176;

    // 0x141ee22a7: mov rax, r8
    rax = v5502;

    // 0x141ee22aa: sub rax, r14
    rax = t177;

    // 0x141ee22ad: mov r12, r14
    r12 = v5162;

    // 0x141ee22b7: sub rax, r10
    rax = t178;

    // 0x141ee22c4: add r9, rax
    r9 = t179;

    // 0x141ee22d1: mov r8, r15
    r8 = v4189;

    // 0x141ee22d4: xor r8, rsi
    r8 = t180;

    // 0x141ee22d7: imul r8, rsi
    r8 = t181;

    // 0x141ee22db: mov rcx, r8
    rcx = v5572;

    // 0x141ee22de: shr rcx, 0x3c
    rcx = t182;

    // 0x141ee22e2: mov rdx, r8
    rdx = v5572;

    // 0x141ee22e5: shr rdx, 0x20
    rdx = t183;

    // 0x141ee22e9: shr rdx, cl
    rdx = t184;

    // 0x141ee22f6: mov r14, r15
    r14 = v4189;

    // 0x141ee22f9: xor r14, rbx
    r14 = t185;

    // 0x141ee22fc: imul r14, rbx
    r14 = t186;

    // 0x141ee2300: mov rcx, r14
    rcx = v5612;

    // 0x141ee2303: shr rcx, 0x3c
    rcx = t187;

    // 0x141ee2307: mov rax, r14
    rax = v5612;

    // 0x141ee230a: shr rax, 0x20
    rax = t188;

    // 0x141ee230e: shr rax, cl
    rax = t189;

    // 0x141ee2311: xor rdx, r8
    rdx = t190;

    // 0x141ee2314: imul rdx, rsi
    rdx = t191;

    // 0x141ee2318: xor rax, r14
    rax = t192;

    // 0x141ee231b: imul rax, rbx
    rax = t193;

    // 0x141ee231f: xor rdx, rax
    rdx = t194;

    // 0x141ee232c: xor r8, rdx
    r8 = t195;

    // 0x141ee2339: mov rsi, r15
    rsi = v4189;

    // 0x141ee233c: xor rsi, rdx
    rsi = t196;

    // 0x141ee233f: imul rsi, rdx
    rsi = t197;

    // 0x141ee2343: mov rcx, rsi
    rcx = v5690;

    // 0x141ee2346: shr rcx, 0x3c
    rcx = t198;

    // 0x141ee234a: mov rbx, rsi
    rbx = v5690;

    // 0x141ee234d: shr rbx, 0x20
    rbx = t199;

    // 0x141ee2351: shr rbx, cl
    rbx = t200;

    // 0x141ee2354: xor rbx, rsi
    rbx = t201;

    // 0x141ee2357: imul rbx, rdx
    rbx = t202;

    // 0x141ee235b: xor rbx, rax
    rbx = t203;

    // 0x141ee2368: xor rcx, rbx
    rcx = t204;

    // 0x141ee236b: imul r9, rdi
    r9 = t205;

    // 0x141ee236f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2987;

    // 0x141ee2378: lea rdx, [r10 + r9]
    rdx = t206;

    // 0x141ee237c: add rdx, r12
    rdx = t207;

    // 0x141ee2389: sub rsi, rdx
    rsi = t208;

    // 0x141ee2398: or rcx, r8
    rcx = t209;

    // 0x141ee239b: sete bl
    rbx = t210;

    // 0x141ee23a8: mov r14, r15
    r14 = v4189;

    // 0x141ee23ab: xor r14, r8
    r14 = t211;

    // 0x141ee23ae: imul r14, r8
    r14 = t212;

    // 0x141ee23b2: mov rcx, r14
    rcx = v5818;

    // 0x141ee23b5: shr rcx, 0x3c
    rcx = t213;

    // 0x141ee23b9: mov r12, r14
    r12 = v5818;

    // 0x141ee23bc: shr r12, 0x20
    r12 = t214;

    // 0x141ee23c0: shr r12, cl
    r12 = t215;

    // 0x141ee23cd: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3522;

    // 0x141ee23d4: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4168;

    // 0x141ee23e2: xor r12, r14
    r12 = t216;

    // 0x141ee23e5: imul r12, r8
    r12 = t217;

    // 0x141ee23e9: xor r12, rax
    r12 = t218;

    // 0x141ee23fb: sete dil
    rdi = t219;

    // 0x141ee2409: xor r15, r14
    r15 = t220;

    // 0x141ee240c: imul r15, r14
    r15 = t221;

    // 0x141ee2410: mov rcx, r15
    rcx = v5917;

    // 0x141ee2413: shr rcx, 0x3c
    rcx = t222;

    // 0x141ee2417: mov r8, r15
    r8 = v5917;

    // 0x141ee241a: shr r8, 0x20
    r8 = t223;

    // 0x141ee241e: shr r8, cl
    r8 = t224;

    // 0x141ee2426: mov r11, rdi
    r11 = v5948;

    // 0x141ee242d: xor r8, r15
    r8 = t225;

    // 0x141ee2430: imul r8, r14
    r8 = t226;

    // 0x141ee2434: xor r8, rax
    r8 = t227;

    // 0x141ee2437: mov rax, r8
    rax = v5979;

    // 0x141ee243a: sub rax, qword ptr [rbp - 0x88]
    rax = t228;

    // 0x141ee2441: sub rax, r10
    rax = t229;

    // 0x141ee2444: sub rax, r9
    rax = t230;

    // 0x141ee2447: sub rax, rsi
    rax = v6004;

    // 0x141ee2454: add rdi, rax
    rdi = t231;

    // 0x141ee2457: add rdx, qword ptr [rbp - 0x78]
    rdx = t232;

    // 0x141ee245b: add rdx, rsi
    rdx = v6030;

    // 0x141ee2468: add rax, rdx
    rax = t233;

    // 0x141ee246b: mov rdx, rax
    rdx = v6048;

    // 0x141ee246e: mov rsi, qword ptr [rbp - 8]
    rsi = v2807;

    // 0x141ee247a: mov rax, qword ptr [rbp - 0x70]
    rax = v4617;

    // 0x141ee2485: add rdx, rdi
    rdx = v6056;

    // 0x141ee2499: mov r9, rsi
    r9 = v6058;

    // 0x141ee24a9: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2792;

    // 0x141ee24b0: sub rsi, rax
    rsi = v6130;

    // 0x141ee24b3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4701;

    // 0x141ee24b7: imul rdx, rsi
    rdx = t234;

    // 0x141ee24bb: add rax, rdx
    rax = v6142;

    // 0x141ee24be: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4587;

    // 0x141ee24c5: sub rdi, rax
    rdi = t235;

    // 0x141ee24c8: add rcx, rdi
    rcx = t236;

    // 0x141ee24cb: imul rcx, qword ptr [rbp - 0x30]
    rcx = v6164;

    // 0x141ee24d0: add rdx, rcx
    rdx = t237;

    // 0x141ee24d3: sub rsi, rdx
    rsi = t238;

    // 0x141ee24d6: mov rdx, rsi
    rdx = v6184;

    // 0x141ee24d9: mov r12, rsi
    r12 = v6184;

    // 0x141ee24dc: imul rdx, qword ptr [rbp - 0x10]
    rdx = t239;

    // 0x141ee24ee: sub rsi, rax
    rsi = t240;

    // 0x141ee24f1: sub rsi, rcx
    rsi = t241;

    // 0x141ee24f4: sub rsi, rdx
    rsi = t242;

    // 0x141ee2501: add r9, rsi
    r9 = t243;

    // 0x141ee2504: mov r15, qword ptr [rbp - 0x68]
    r15 = v5404;

    // 0x141ee2508: imul r9, r15
    r9 = v6235;

    // 0x141ee250c: lea rdi, [rax + rcx]
    rdi = t244;

    // 0x141ee2510: lea rsi, [rdx + r9]
    rsi = t245;

    // 0x141ee2514: add rdi, rsi
    rdi = t246;

    // 0x141ee2517: sub r12, rsi
    r12 = t247;

    // 0x141ee251a: mov r11, qword ptr [rbp - 0x58]
    r11 = v5433;

    // 0x141ee251e: imul r12, r11
    r12 = t248;

    // 0x141ee2522: add rdi, r12
    rdi = t249;

    // 0x141ee2525: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3090;

    // 0x141ee252c: neg r10
    r10 = t250;

    // 0x141ee252f: mov r13, qword ptr [rbp - 0x50]
    r13 = v3069;

    // 0x141ee2533: mov esi, r13d
    rsi = t251;

    // 0x141ee2536: add r10, rsi
    r10 = t252;

    // 0x141ee2539: inc r10
    r10 = t253;

    // 0x141ee253c: lea rbx, [rsi + 1]
    rbx = t254;

    // 0x141ee2546: seta r14b
    r14 = t255;

    // 0x141ee254d: sbb r14d, 0
    r14 = t256;

    // 0x141ee255b: and rbx, r10
    rbx = t257;

    // 0x141ee255e: shl r14, 0x27
    r14 = t258;

    // 0x141ee2562: or rbx, r14
    rbx = t259;

    // 0x141ee256f: imul rsi, rbx
    rsi = t260;

    // 0x141ee2573: sub rsi, rax
    rsi = t261;

    // 0x141ee2576: mov r10, r13
    r10 = v6293;

    // 0x141ee2579: sub r10, rax
    r10 = t262;

    // 0x141ee257c: sub rsi, rcx
    rsi = t263;

    // 0x141ee257f: sub r10, rcx
    r10 = t264;

    // 0x141ee2582: sub rsi, rdx
    rsi = t265;

    // 0x141ee2585: sub r10, rdx
    r10 = t266;

    // 0x141ee2588: sub rsi, r9
    rsi = t267;

    // 0x141ee258b: sub r10, r9
    r10 = t268;

    // 0x141ee258e: sub rsi, r12
    rsi = t269;

    // 0x141ee2591: sub r10, r12
    r10 = t270;

    // 0x141ee2594: mov r9, qword ptr [rbp - 0x60]
    r9 = v5781;

    // 0x141ee259c: add rdi, rsi
    rdi = v6275;

    // 0x141ee259f: sub r10, rsi
    r10 = v6452;

    // 0x141ee25a2: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5948;

    // 0x141ee25aa: add r10, rdi
    r10 = v6466;

    // 0x141ee25bf: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4559;

    // 0x141ee25c6: sub rcx, rax
    rcx = t271;

    // 0x141ee25d3: add rdx, rcx
    rdx = t272;

    // 0x141ee25e3: mov r13, r11
    r13 = v6269;

    // 0x141ee25e6: or r13, r15
    r13 = t273;

    // 0x141ee25e9: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4891;

    // 0x141ee25ed: or rsi, r9
    rsi = v6555;

    // 0x141ee25f0: mov r15, qword ptr [rbp - 0x10]
    r15 = v5048;

    // 0x141ee25f4: or rsi, r15
    rsi = t274;

    // 0x141ee25f7: or rsi, r13
    rsi = t275;

    // 0x141ee25fa: or rsi, rbx
    rsi = v6573;

    // 0x141ee25fd: imul rdx, rsi
    rdx = t276;

    // 0x141ee2601: add rcx, rdx
    rcx = t277;

    // 0x141ee2609: mov rax, qword ptr [rbp - 0x70]
    rax = v4617;

    // 0x141ee2613: mov r10, rax
    r10 = v6601;

    // 0x141ee2616: mov r11, rax
    r11 = v6601;

    // 0x141ee2661: or r11, r14
    r11 = v6719;

    // 0x141ee2697: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2904;

    // 0x141ee269b: mov r9, qword ptr [rbp - 0x20]
    r9 = v6090;

    // 0x141ee26a2: mov r9, qword ptr [rbp - 0x50]
    r9 = v6488;

    // 0x141ee26c7: or rcx, rax
    rcx = v6906;

    // 0x141ee26ca: mov rax, qword ptr [rbp - 0xb8]
    rax = v4574;

    // 0x141ee26d1: sub rax, rcx
    rax = v6920;

    // 0x141ee26d4: imul rax, rsi
    rax = t278;

    // 0x141ee26d8: add rax, rcx
    rax = v6930;

    // 0x141ee2701: mov rax, qword ptr [rbp - 0x48]
    rax = v4014;

    // 0x141ee2708: mov r11, qword ptr [rbp - 0x30]
    r11 = v4891;

    // 0x141ee270c: imul rax, r11
    rax = v6985;

    // 0x141ee2714: mov rbx, r15
    rbx = v6564;

    // 0x141ee2717: or r13, r15
    r13 = t279;

    // 0x141ee271a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3541;

    // 0x141ee271e: add rcx, rdi
    rcx = v6975;

    // 0x141ee2724: imul rcx, r13
    rcx = t280;

    // 0x141ee272c: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4427;

    // 0x141ee2733: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5502;

    // 0x141ee273a: sub rdx, rcx
    rdx = t281;

    // 0x141ee2747: add r9, rdx
    r9 = t282;

    // 0x141ee274a: mov r15, qword ptr [rbp - 0x58]
    r15 = v5433;

    // 0x141ee274e: imul r9, r15
    r9 = t283;

    // 0x141ee2752: add r9, rcx
    r9 = t284;

    // 0x141ee275f: sub r10, r9
    r10 = t285;

    // 0x141ee2762: mov rax, qword ptr [rbp - 0x60]
    rax = v5781;

    // 0x141ee276a: sub r8, r9
    r8 = t286;

    // 0x141ee276d: sub r8, r10
    r8 = v7104;

    // 0x141ee277a: add rdx, r8
    rdx = t287;

    // 0x141ee2787: imul rcx, qword ptr [rbp - 0x28]
    rcx = t288;

    // 0x141ee2796: add r8, rcx
    r8 = t289;

    // 0x141ee2799: imul r8, r11
    r8 = v7138;

    // 0x141ee279d: sub rcx, r8
    rcx = t290;

    // 0x141ee27aa: add r11, rcx
    r11 = t291;

    // 0x141ee27ad: imul r11, rbx
    r11 = t292;

    // 0x141ee27b1: sub rcx, r11
    rcx = t293;

    // 0x141ee27be: add r14, rcx
    r14 = t294;

    // 0x141ee27c1: imul r14, qword ptr [rbp - 0x68]
    r14 = v7182;

    // 0x141ee27c6: sub rcx, r14
    rcx = t295;

    // 0x141ee27d3: add r12, rcx
    r12 = t296;

    // 0x141ee27d6: imul r12, r15
    r12 = t297;

    // 0x141ee27da: sub rcx, r12
    rcx = t298;

    // 0x141ee27e7: add rbx, rcx
    rbx = t299;

    // 0x141ee27ee: sub rcx, rbx
    rcx = v7216;

    // 0x141ee27fb: add r13, rcx
    r13 = t300;

    // 0x141ee27fe: mov r15, qword ptr [rbp - 0x18]
    r15 = v5948;

    // 0x141ee280a: or r15, rax
    r15 = v7098;

    // 0x141ee280d: add rdi, qword ptr [rbp - 0xe8]
    rdi = v6975;

    // 0x141ee2814: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6995;

    // 0x141ee281b: mov rax, qword ptr [rbp - 0x38]
    rax = v7037;

    // 0x141ee281f: sub rdi, rax
    rdi = t301;

    // 0x141ee282a: add rcx, rax
    rcx = t302;

    // 0x141ee2837: add rax, rcx
    rax = t303;

    // 0x141ee283a: add rax, rdi
    rax = v7323;

    // 0x141ee283d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2904;

    // 0x141ee2848: mov rax, qword ptr [rbp - 0xd0]
    rax = v4600;

    // 0x141ee284f: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4632;

    // 0x141ee2856: sub rax, rcx
    rax = v7352;

    // 0x141ee2859: imul rax, rsi
    rax = t304;

    // 0x141ee285d: add rax, rcx
    rax = v7364;

    // 0x141ee2867: add r9, qword ptr [rbp - 0x78]
    r9 = t305;

    // 0x141ee286b: add r9, r10
    r9 = v7387;

    // 0x141ee2878: add rax, r9
    rax = t306;

    // 0x141ee287b: add rax, rdx
    rax = v7405;

    // 0x141ee288f: imul rax, qword ptr [rbp - 0x28]
    rax = t307;

    // 0x141ee2894: add rax, qword ptr [rbp - 0x80]
    rax = t308;

    // 0x141ee2898: add rax, r8
    rax = t309;

    // 0x141ee289b: add rax, r11
    rax = t310;

    // 0x141ee289e: add rax, r14
    rax = t311;

    // 0x141ee28a1: add rax, r12
    rax = t312;

    // 0x141ee28a4: add rax, rbx
    rax = v7470;

    // 0x141ee28a7: add rax, r13
    rax = v7478;

    // 0x141ee28b4: add rcx, rax
    rcx = t313;

    // 0x141ee28b7: add rcx, qword ptr [rbp - 0x20]
    rcx = t314;

    // 0x141ee28bb: mov r12, rdi
    r12 = v7339;

    // 0x141ee28c5: pop rbp
    rbp = v2057;

    // 0x14048dc8b: mov rsp, r12
    rsp = v7512;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6856;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6591;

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
    r9 = v6934;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7331;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v7368;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c5676: mov rax, rcx
    rax = v7540;

    // 0x1401c568d: mov r14, rcx
    r14 = v7540;

    // 0x1401c5690: imul r14, rdx
    r14 = t315;

    // 0x1401c5694: mov r8, r14
    r8 = v7682;

    // 0x1401c5697: shr r8, 0x20
    r8 = t316;

    // 0x1401c569b: mov rcx, r14
    rcx = v7682;

    // 0x1401c569e: shr rcx, 0x3c
    rcx = t317;

    // 0x1401c56a2: mov rbx, r8
    rbx = v7688;

    // 0x1401c56a5: shr rbx, cl
    rbx = t318;

    // 0x1401c56a8: xor rbx, r14
    rbx = t319;

    // 0x1401c56ab: imul rbx, rdx
    rbx = t320;

    // 0x1401c56af: xor rbx, rax
    rbx = t321;

    // 0x1401c56b2: imul rdi, rbx
    rdi = t322;

    // 0x1401c56bd: neg rdi
    rdi = t323;

    // 0x1401c56cb: shr r8, cl
    r8 = t324;

    // 0x1401c56ce: xor r14, r8
    r14 = t325;

    // 0x1401c56d1: imul r14, rdx
    r14 = t326;

    // 0x1401c56d5: xor r14, rax
    r14 = t327;

    // 0x1401c56d8: imul esi, r14d, 0xf388834f
    rsi = t328;

    // 0x1401c56df: xor esi, 0x5437882a
    rsi = t329;

    // 0x1401c56ef: imul rcx, rbx
    rcx = t330;

    // 0x1401c56fa: neg rcx
    rcx = t331;

    // 0x1401c570a: imul rcx, rbx
    rcx = t332;

    // 0x1401c5715: neg rcx
    rcx = t333;

    // 0x1401c572a: imul rcx, rbx
    rcx = t334;

    // 0x1401c5735: neg rcx
    rcx = t335;

    // 0x1401c5749: imul rcx, rbx
    rcx = t336;

    // 0x1401c5754: neg rcx
    rcx = t337;

    // 0x1401c5765: imul rdx, rbx
    rdx = t338;

    // 0x1401c5770: neg rdx
    rdx = t339;

    // 0x1401c5781: imul r9, r14
    r9 = t340;

    // 0x1401c578f: xor r8, rax
    r8 = t341;

    // 0x1401c5792: xor r8, r9
    r8 = t342;

    // 0x1401c57b0: imul rax, rbx
    rax = t343;

    // 0x1401c57bb: sub r10, rax
    r10 = t344;

    // 0x14014ff78: mov rsi, r8
    rsi = v7916;

    // 0x14014ff7b: mov rax, rcx
    rax = v7932;

    // 0x14014ff88: mov r10, rsi
    r10 = v8023;

    // 0x14014ff8b: imul r10, r8
    r10 = t345;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8031;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t346;

    // 0x14014ff96: mov rcx, r10
    rcx = v8031;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t347;

    // 0x14014ff9d: shr rbx, cl
    rbx = t348;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7899;

    // 0x14014ffa3: xor rbx, r10
    rbx = t349;

    // 0x14014ffa6: imul rbx, r8
    rbx = t350;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t351;

    // 0x14014ffb1: or rax, r9
    rax = v7925;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t352;

    // 0x14014ffc9: neg rcx
    rcx = t353;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t354;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t355;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t356;

    // 0x14014fff8: imul rdx, rbx
    rdx = t357;

    // 0x140150003: sub r9, rdx
    r9 = t358;

    // 0x140150006: mov rdx, rax
    rdx = v8087;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef40;

    // 0x140097d91: mov r9, rdx
    r9 = v8150;

    // 0x140097d94: mov rax, rcx
    rax = v8127;

    // 0x140097da1: mov r10, rcx
    r10 = v8127;

    // 0x140097da4: imul r10, rdx
    r10 = t359;

    // 0x140097da8: mov rsi, r10
    rsi = v8208;

    // 0x140097dab: shr rsi, 0x20
    rsi = t360;

    // 0x140097daf: mov rcx, r10
    rcx = v8208;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t361;

    // 0x140097db6: shr rsi, cl
    rsi = t362;

    // 0x140097db9: xor rsi, r10
    rsi = t363;

    // 0x140097dbc: imul rsi, rdx
    rsi = t364;

    // 0x140097dc0: xor rsi, rax
    rsi = t365;

    // 0x140097dcd: imul rax, rsi
    rax = t366;

    // 0x140097ddb: xor rcx, rax
    rcx = t367;

    // 0x140097de8: imul rax, rsi
    rax = t368;

    // 0x140097df6: xor r11, rax
    r11 = t369;

    // 0x140097e03: imul rax, rsi
    rax = t370;

    // 0x140097e11: xor rsi, rax
    rsi = t371;

    // 0x140097e14: mov r10, rcx
    r10 = v8263;

    // 0x140097e1c: mov rax, r10
    rax = v8300;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t372;
    *(uint8_t*)0x7fff001fee4e = t373;
    *(uint8_t*)0x7fff001fee4d = t374;
    *(uint8_t*)0x7fff001fee4c = t375;
    *(uint8_t*)0x7fff001fee4b = t376;
    *(uint8_t*)0x7fff001fee4a = t377;
    *(uint8_t*)0x7fff001fee49 = t378;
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
    *(uint8_t*)0x7fff001fee77 = t379;
    *(uint8_t*)0x7fff001fee76 = t380;
    *(uint8_t*)0x7fff001fee75 = t381;
    *(uint8_t*)0x7fff001fee74 = t382;
    *(uint8_t*)0x7fff001fee73 = t383;
    *(uint8_t*)0x7fff001fee72 = t384;
    *(uint8_t*)0x7fff001fee71 = t385;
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
    *(uint8_t*)0x7fff001fee97 = t386;
    *(uint8_t*)0x7fff001fee96 = t387;
    *(uint8_t*)0x7fff001fee95 = t388;
    *(uint8_t*)0x7fff001fee94 = t389;
    *(uint8_t*)0x7fff001fee93 = t390;
    *(uint8_t*)0x7fff001fee92 = t391;
    *(uint8_t*)0x7fff001fee91 = t392;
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
    *(uint8_t*)0x7fff001feecf = t393;
    *(uint8_t*)0x7fff001feece = t394;
    *(uint8_t*)0x7fff001feecd = t395;
    *(uint8_t*)0x7fff001feecc = t396;
    *(uint8_t*)0x7fff001feecb = t397;
    *(uint8_t*)0x7fff001feeca = t398;
    *(uint8_t*)0x7fff001feec9 = t399;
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
    *(uint8_t*)0x7fff001fee27 = t400;
    *(uint8_t*)0x7fff001fee26 = t401;
    *(uint8_t*)0x7fff001fee25 = t402;
    *(uint8_t*)0x7fff001fee24 = t403;
    *(uint8_t*)0x7fff001fee23 = t404;
    *(uint8_t*)0x7fff001fee22 = t405;
    *(uint8_t*)0x7fff001fee21 = t406;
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
    *(uint8_t*)0x7fff001fef2f = t407;
    *(uint8_t*)0x7fff001fef2e = t408;
    *(uint8_t*)0x7fff001fef2d = t409;
    *(uint8_t*)0x7fff001fef2c = t410;
    *(uint8_t*)0x7fff001fef2b = t411;
    *(uint8_t*)0x7fff001fef2a = t412;
    *(uint8_t*)0x7fff001fef29 = t413;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t414;
    *(uint8_t*)0x7fff001fef3e = t415;
    *(uint8_t*)0x7fff001fef3d = t416;
    *(uint8_t*)0x7fff001fef3c = t417;
    *(uint8_t*)0x7fff001fef3b = t418;
    *(uint8_t*)0x7fff001fef3a = t419;
    *(uint8_t*)0x7fff001fef39 = t420;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t421;
    *(uint8_t*)0x7fff001fef46 = t422;
    *(uint8_t*)0x7fff001fef45 = t423;
    *(uint8_t*)0x7fff001fef44 = t424;
    *(uint8_t*)0x7fff001fef43 = t425;
    *(uint8_t*)0x7fff001fef42 = t426;
    *(uint8_t*)0x7fff001fef41 = t427;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t428;
    *(uint8_t*)0x7fff001fef66 = t429;
    *(uint8_t*)0x7fff001fef65 = t430;
    *(uint8_t*)0x7fff001fef64 = t431;
    *(uint8_t*)0x7fff001fef63 = t432;
    *(uint8_t*)0x7fff001fef62 = t433;
    *(uint8_t*)0x7fff001fef61 = t434;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t435;
    *(uint8_t*)0x7fff001fef96 = t436;
    *(uint8_t*)0x7fff001fef95 = t437;
    *(uint8_t*)0x7fff001fef94 = t438;
    *(uint8_t*)0x7fff001fef93 = t439;
    *(uint8_t*)0x7fff001fef92 = t440;
    *(uint8_t*)0x7fff001fef91 = t441;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t442;
    *(uint8_t*)0x7fff001fef9e = t443;
    *(uint8_t*)0x7fff001fef9d = t444;
    *(uint8_t*)0x7fff001fef9c = t445;
    *(uint8_t*)0x7fff001fef9b = t446;
    *(uint8_t*)0x7fff001fef9a = t447;
    *(uint8_t*)0x7fff001fef99 = t448;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t449;
    *(uint8_t*)0x7fff001fefb6 = t450;
    *(uint8_t*)0x7fff001fefb5 = t451;
    *(uint8_t*)0x7fff001fefb4 = t452;
    *(uint8_t*)0x7fff001fefb3 = t453;
    *(uint8_t*)0x7fff001fefb2 = t454;
    *(uint8_t*)0x7fff001fefb1 = t455;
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

    // 0x1403ed502: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141aa76bc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141aa76cd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ee1a33: push rbp
    *(uint8_t*)0x7fff001fee37 = t428;
    *(uint8_t*)0x7fff001fee36 = t429;
    *(uint8_t*)0x7fff001fee35 = t430;
    *(uint8_t*)0x7fff001fee34 = t431;
    *(uint8_t*)0x7fff001fee33 = t432;
    *(uint8_t*)0x7fff001fee32 = t433;
    *(uint8_t*)0x7fff001fee31 = t434;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ee1a43: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t456;
    *(uint8_t*)0x7fff001fed5e = t457;
    *(uint8_t*)0x7fff001fed5d = t458;
    *(uint8_t*)0x7fff001fed5c = t459;
    *(uint8_t*)0x7fff001fed5b = t460;
    *(uint8_t*)0x7fff001fed5a = t461;
    *(uint8_t*)0x7fff001fed59 = t462;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x141ee1a73: cmp r9, rax
    *(bytes<0>*)<sym> = 0x49ff963e54fa44ea;

    // 0x141ee1aa9: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2885;

    // 0x141ee1ad4: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2837;

    // 0x141ee1aed: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf2852d976929e4b0;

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
    *(bytes<0>*)<sym> = t463;

    // 0x141ee1b44: and ecx, eax
    *(bytes<0>*)<sym> = t464;

    // 0x141ee1b46: mov esi, edi
    *(bytes<0>*)<sym> = t463;

    // 0x141ee1b48: and esi, 1
    *(bytes<0>*)<sym> = t465;

    // 0x141ee1b4b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t466;
    *(uint8_t*)0x7fff001fed56 = t467;
    *(uint8_t*)0x7fff001fed55 = t468;
    *(uint8_t*)0x7fff001fed54 = t469;
    *(uint8_t*)0x7fff001fed53 = t470;
    *(uint8_t*)0x7fff001fed52 = t471;
    *(uint8_t*)0x7fff001fed51 = t472;
    *(uint64_t*)0x7fff001fed50 = v3090;

    // 0x141ee1b52: lea edx, [rdi + 1]
    *(bytes<0>*)<sym> = t473;

    // 0x141ee1b55: and edx, eax
    *(bytes<0>*)<sym> = t474;

    // 0x141ee1b57: neg esi
    *(bytes<0>*)<sym> = t475;

    // 0x141ee1b59: add esi, edi
    *(bytes<0>*)<sym> = t476;

    // 0x141ee1b5b: inc esi
    *(bytes<0>*)<sym> = t477;

    // 0x141ee1b5d: and esi, eax
    *(bytes<0>*)<sym> = t478;

    // 0x141ee1b5f: mov r11d, edi
    *(bytes<0>*)<sym> = t463;

    // 0x141ee1b65: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t479;
    *(uint8_t*)0x7fff001fede6 = t480;
    *(uint8_t*)0x7fff001fede5 = t481;
    *(uint8_t*)0x7fff001fede4 = t482;
    *(uint8_t*)0x7fff001fede3 = t483;
    *(uint8_t*)0x7fff001fede2 = t484;
    *(uint8_t*)0x7fff001fede1 = t485;
    *(uint64_t*)0x7fff001fede0 = v3069;

    // 0x141ee1b69: shr r11d, 0xf
    *(bytes<0>*)<sym> = t486;

    // 0x141ee1b70: and edi, eax
    *(bytes<0>*)<sym> = t487;

    // 0x141ee1b72: cmp dx, cx
    *(bytes<0>*)<sym> = t488;

    // 0x141ee1b7a: mov ecx, r11d
    *(bytes<0>*)<sym> = t489;

    // 0x141ee1b7d: and ecx, eax
    *(bytes<0>*)<sym> = t490;

    // 0x141ee1b7f: cmp dx, si
    *(bytes<0>*)<sym> = t491;

    // 0x141ee1b87: and eax, r11d
    *(bytes<0>*)<sym> = t492;

    // 0x141ee1b8a: shl r11d, 0xf
    *(bytes<0>*)<sym> = t493;

    // 0x141ee1b8e: or r11d, esi
    *(bytes<0>*)<sym> = t494;

    // 0x141ee1b91: mov edx, r10d
    *(bytes<0>*)<sym> = t495;

    // 0x141ee1b94: shr edx, 0x1e
    *(bytes<0>*)<sym> = t496;

    // 0x141ee1b97: cmp cx, di
    *(bytes<0>*)<sym> = t497;

    // 0x141ee1b9d: cmp cx, ax
    *(bytes<0>*)<sym> = t498;

    // 0x141ee1ba3: movzx eax, dl
    *(bytes<0>*)<sym> = t499;
    *(bytes<0>*)<sym> = t500;

    // 0x141ee1ba6: shl eax, 0x1e
    *(bytes<0>*)<sym> = t501;

    // 0x141ee1ba9: and r11d, 0x3fffffff
    *(bytes<0>*)<sym> = t502;

    // 0x141ee1bb0: or r11d, eax
    *(bytes<0>*)<sym> = t503;

    // 0x141ee1bed: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9b89e8f051a507e;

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
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x1c;
    *(uint8_t*)0x7fff001fed91 = 0x56;
    *(uint64_t*)0x7fff001fed90 = v4168;

    // 0x141ee1f08: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t504;
    *(uint8_t*)0x7fff001fed76 = t505;
    *(uint8_t*)0x7fff001fed75 = t506;
    *(uint8_t*)0x7fff001fed74 = t507;
    *(uint8_t*)0x7fff001fed73 = t508;
    *(uint8_t*)0x7fff001fed72 = t509;
    *(uint8_t*)0x7fff001fed71 = t510;
    *(uint64_t*)0x7fff001fed70 = v4427;

    // 0x141ee1f61: cmp r9, rcx
    *(bytes<0>*)<sym> = t511;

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
    *(uint8_t*)0x7fff001fed8f = t512;
    *(uint8_t*)0x7fff001fed8e = t513;
    *(uint8_t*)0x7fff001fed8d = t514;
    *(uint8_t*)0x7fff001fed8c = t515;
    *(uint8_t*)0x7fff001fed8b = t516;
    *(uint8_t*)0x7fff001fed8a = t517;
    *(uint8_t*)0x7fff001fed89 = t518;
    *(uint64_t*)0x7fff001fed88 = v4559;

    // 0x141ee1f84: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t519;
    *(uint8_t*)0x7fff001fed7e = t520;
    *(uint8_t*)0x7fff001fed7d = t521;
    *(uint8_t*)0x7fff001fed7c = t522;
    *(uint8_t*)0x7fff001fed7b = t523;
    *(uint8_t*)0x7fff001fed7a = t524;
    *(uint8_t*)0x7fff001fed79 = t525;
    *(uint64_t*)0x7fff001fed78 = v4574;

    // 0x141ee1f92: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t526;
    *(uint8_t*)0x7fff001fed9e = t527;
    *(uint8_t*)0x7fff001fed9d = t528;
    *(uint8_t*)0x7fff001fed9c = t529;
    *(uint8_t*)0x7fff001fed9b = t530;
    *(uint8_t*)0x7fff001fed9a = t531;
    *(uint8_t*)0x7fff001fed99 = t532;
    *(uint64_t*)0x7fff001fed98 = v4587;

    // 0x141ee1fa0: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t533;
    *(uint8_t*)0x7fff001fed66 = t534;
    *(uint8_t*)0x7fff001fed65 = t535;
    *(uint8_t*)0x7fff001fed64 = t536;
    *(uint8_t*)0x7fff001fed63 = t537;
    *(uint8_t*)0x7fff001fed62 = t538;
    *(uint8_t*)0x7fff001fed61 = t539;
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
    *(uint8_t*)0x7fff001fed43 = t540;
    *(uint8_t*)0x7fff001fed42 = t541;
    *(uint8_t*)0x7fff001fed41 = t542;
    *(uint8_t*)0x7fff001fed40 = t543;
    *(uint32_t*)0x7fff001fed40 = v3317;

    // 0x141ee200c: and ebx, r8d
    *(bytes<0>*)<sym> = t544;

    // 0x141ee200f: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t545;
    *(uint8_t*)0x7fff001fee0e = t546;
    *(uint8_t*)0x7fff001fee0d = t547;
    *(uint8_t*)0x7fff001fee0c = t548;
    *(uint8_t*)0x7fff001fee0b = t549;
    *(uint8_t*)0x7fff001fee0a = t550;
    *(uint8_t*)0x7fff001fee09 = t551;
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
    *(bytes<0>*)<sym> = t552;

    // 0x141ee2131: movzx ecx, bl
    *(bytes<0>*)<sym> = t553;
    *(bytes<0>*)<sym> = t554;

    // 0x141ee2134: and r14d, ecx
    *(bytes<0>*)<sym> = t555;

    // 0x141ee2137: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t556;
    *(uint8_t*)0x7fff001fee26 = t557;
    *(uint8_t*)0x7fff001fee25 = t558;
    *(uint8_t*)0x7fff001fee24 = t559;
    *(uint8_t*)0x7fff001fee23 = t560;
    *(uint8_t*)0x7fff001fee22 = t561;
    *(uint8_t*)0x7fff001fee21 = t562;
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

    // 0x141ee226b: and eax, edi
    *(bytes<0>*)<sym> = t563;

    // 0x141ee2270: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t564;
    *(uint8_t*)0x7fff001fedde = t565;
    *(uint8_t*)0x7fff001feddd = t566;
    *(uint8_t*)0x7fff001feddc = t567;
    *(uint8_t*)0x7fff001feddb = t568;
    *(uint8_t*)0x7fff001fedda = t569;
    *(uint8_t*)0x7fff001fedd9 = t570;
    *(uint64_t*)0x7fff001fedd8 = v5433;

    // 0x141ee22a0: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t571;
    *(uint8_t*)0x7fff001feda6 = t572;
    *(uint8_t*)0x7fff001feda5 = t573;
    *(uint8_t*)0x7fff001feda4 = t574;
    *(uint8_t*)0x7fff001feda3 = t575;
    *(uint8_t*)0x7fff001feda2 = t576;
    *(uint8_t*)0x7fff001feda1 = t577;
    *(uint64_t*)0x7fff001feda0 = v5502;

    // 0x141ee22b0: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t578;
    *(uint8_t*)0x7fff001fedae = t579;
    *(uint8_t*)0x7fff001fedad = t580;
    *(uint8_t*)0x7fff001fedac = t581;
    *(uint8_t*)0x7fff001fedab = t582;
    *(uint8_t*)0x7fff001fedaa = t583;
    *(uint8_t*)0x7fff001feda9 = t584;
    *(uint64_t*)0x7fff001feda8 = v5162;

    // 0x141ee2390: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5781;

    // 0x141ee23db: mov qword ptr [rcx + r11], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x56;
    *(uint64_t*)0x7fff001ff008 = v5851;

    // 0x141ee23f8: cmp r12, rcx
    *(bytes<0>*)<sym> = t585;

    // 0x141ee2429: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5948;

    // 0x141ee2488: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t586;
    *(uint8_t*)0x7fff001fee16 = t587;
    *(uint8_t*)0x7fff001fee15 = t588;
    *(uint8_t*)0x7fff001fee14 = t589;
    *(uint8_t*)0x7fff001fee13 = t590;
    *(uint8_t*)0x7fff001fee12 = t591;
    *(uint8_t*)0x7fff001fee11 = t592;
    *(uint64_t*)0x7fff001fee10 = v6090;

    // 0x141ee2533: mov esi, r13d
    *(bytes<0>*)<sym> = t593;

    // 0x141ee2543: cmp rsi, rbx
    *(bytes<0>*)<sym> = t594;

    // 0x141ee254a: cmp rbx, r10
    *(bytes<0>*)<sym> = t595;

    // 0x141ee254d: sbb r14d, 0
    *(bytes<0>*)<sym> = t596;

    // 0x141ee25ad: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t597;
    *(uint8_t*)0x7fff001fede6 = t598;
    *(uint8_t*)0x7fff001fede5 = t599;
    *(uint8_t*)0x7fff001fede4 = t600;
    *(uint8_t*)0x7fff001fede3 = t601;
    *(uint8_t*)0x7fff001fede2 = t602;
    *(uint8_t*)0x7fff001fede1 = t603;
    *(uint64_t*)0x7fff001fede0 = v6488;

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
    *(uint8_t*)0x7fff001fee47 = t604;
    *(uint8_t*)0x7fff001fee46 = t605;
    *(uint8_t*)0x7fff001fee45 = t606;
    *(uint8_t*)0x7fff001fee44 = t607;
    *(uint8_t*)0x7fff001fee43 = t608;
    *(uint8_t*)0x7fff001fee42 = t609;
    *(uint8_t*)0x7fff001fee41 = t610;
    *(uint64_t*)0x7fff001fee40 = v6843;

    // 0x141ee26a6: mov qword ptr [rdx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t611;
    *(uint8_t*)0x7fff001fee4e = t612;
    *(uint8_t*)0x7fff001fee4d = t613;
    *(uint8_t*)0x7fff001fee4c = t614;
    *(uint8_t*)0x7fff001fee4b = t615;
    *(uint8_t*)0x7fff001fee4a = t616;
    *(uint8_t*)0x7fff001fee49 = t617;
    *(uint64_t*)0x7fff001fee48 = v6856;

    // 0x141ee26aa: mov qword ptr [rdx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t618;
    *(uint8_t*)0x7fff001fee76 = t619;
    *(uint8_t*)0x7fff001fee75 = t620;
    *(uint8_t*)0x7fff001fee74 = t621;
    *(uint8_t*)0x7fff001fee73 = t622;
    *(uint8_t*)0x7fff001fee72 = t623;
    *(uint8_t*)0x7fff001fee71 = t624;
    *(uint64_t*)0x7fff001fee70 = v6591;

    // 0x141ee26db: mov qword ptr [rdx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t625;
    *(uint8_t*)0x7fff001fef2e = t626;
    *(uint8_t*)0x7fff001fef2d = t627;
    *(uint8_t*)0x7fff001fef2c = t628;
    *(uint8_t*)0x7fff001fef2b = t629;
    *(uint8_t*)0x7fff001fef2a = t630;
    *(uint8_t*)0x7fff001fef29 = t631;
    *(uint64_t*)0x7fff001fef28 = v6934;

    // 0x141ee26f0: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x9a;
    *(uint8_t*)0x7fff001fee2e = 0xbf;
    *(uint8_t*)0x7fff001fee2d = 0x5b;
    *(uint8_t*)0x7fff001fee2c = 0x2d;
    *(uint8_t*)0x7fff001fee2b = 0x6f;
    *(uint8_t*)0x7fff001fee2a = 0x81;
    *(uint8_t*)0x7fff001fee29 = 0xa0;
    *(uint64_t*)0x7fff001fee28 = v6955;

    // 0x141ee2710: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x8d;
    *(uint8_t*)0x7fff001fedee = 0x51;
    *(uint8_t*)0x7fff001feded = 0xfd;
    *(uint8_t*)0x7fff001fedec = 0x3b;
    *(uint8_t*)0x7fff001fedeb = 0x88;
    *(uint8_t*)0x7fff001fedea = 0xba;
    *(uint8_t*)0x7fff001fede9 = 0x77;
    *(uint64_t*)0x7fff001fede8 = v6995;

    // 0x141ee2728: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t632;
    *(uint8_t*)0x7fff001fedfe = t633;
    *(uint8_t*)0x7fff001fedfd = t634;
    *(uint8_t*)0x7fff001fedfc = t635;
    *(uint8_t*)0x7fff001fedfb = t636;
    *(uint8_t*)0x7fff001fedfa = t637;
    *(uint8_t*)0x7fff001fedf9 = t638;
    *(uint64_t*)0x7fff001fedf8 = v7037;

    // 0x141ee2841: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t639;
    *(uint8_t*)0x7fff001fef36 = t640;
    *(uint8_t*)0x7fff001fef35 = t641;
    *(uint8_t*)0x7fff001fef34 = t642;
    *(uint8_t*)0x7fff001fef33 = t643;
    *(uint8_t*)0x7fff001fef32 = t644;
    *(uint8_t*)0x7fff001fef31 = t645;
    *(uint64_t*)0x7fff001fef30 = v7331;

    // 0x141ee2860: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t646;
    *(uint8_t*)0x7fff001fefb6 = t647;
    *(uint8_t*)0x7fff001fefb5 = t648;
    *(uint8_t*)0x7fff001fefb4 = t649;
    *(uint8_t*)0x7fff001fefb3 = t650;
    *(uint8_t*)0x7fff001fefb2 = t651;
    *(uint8_t*)0x7fff001fefb1 = t652;
    *(uint64_t*)0x7fff001fefb0 = v7368;

    // 0x141ee287e: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t653;
    *(uint8_t*)0x7fff001fefde = t654;
    *(uint8_t*)0x7fff001fefdd = t655;
    *(uint8_t*)0x7fff001fefdc = t656;
    *(uint8_t*)0x7fff001fefdb = t657;
    *(uint8_t*)0x7fff001fefda = t658;
    *(uint8_t*)0x7fff001fefd9 = t659;
    *(uint64_t*)0x7fff001fefd8 = v7413;

    // 0x14048dc8e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xdc;
    *(uint64_t*)0x7fff001fee38 = 0x14048dc93;

    // 0x14048dc9b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xdc;
    *(uint64_t*)0x7fff001feff8 = 0x14048dc9f;

    // 0x1401c566d: push r14
    *(uint8_t*)0x7fff001feff7 = t660;
    *(uint8_t*)0x7fff001feff6 = t661;
    *(uint8_t*)0x7fff001feff5 = t662;
    *(uint8_t*)0x7fff001feff4 = t663;
    *(uint8_t*)0x7fff001feff3 = t664;
    *(uint8_t*)0x7fff001feff2 = t665;
    *(uint8_t*)0x7fff001feff1 = t666;
    *(uint64_t*)0x7fff001feff0 = v7552;

    // 0x1401c566f: push rsi
    *(uint8_t*)0x7fff001fefef = t667;
    *(uint8_t*)0x7fff001fefee = t668;
    *(uint8_t*)0x7fff001fefed = t669;
    *(uint8_t*)0x7fff001fefec = t670;
    *(uint8_t*)0x7fff001fefeb = t671;
    *(uint8_t*)0x7fff001fefea = t672;
    *(uint8_t*)0x7fff001fefe9 = t673;
    *(uint64_t*)0x7fff001fefe8 = v7560;

    // 0x1401c5670: push rdi
    *(uint8_t*)0x7fff001fefe7 = t674;
    *(uint8_t*)0x7fff001fefe6 = t675;
    *(uint8_t*)0x7fff001fefe5 = t676;
    *(uint8_t*)0x7fff001fefe4 = t677;
    *(uint8_t*)0x7fff001fefe3 = t678;
    *(uint8_t*)0x7fff001fefe2 = t679;
    *(uint8_t*)0x7fff001fefe1 = t680;
    *(uint64_t*)0x7fff001fefe0 = v7592;

    // 0x1401c5671: push rbx
    *(uint8_t*)0x7fff001fefdf = t681;
    *(uint8_t*)0x7fff001fefde = t682;
    *(uint8_t*)0x7fff001fefdd = t683;
    *(uint8_t*)0x7fff001fefdc = t684;
    *(uint8_t*)0x7fff001fefdb = t685;
    *(uint8_t*)0x7fff001fefda = t686;
    *(uint8_t*)0x7fff001fefd9 = t687;
    *(uint64_t*)0x7fff001fefd8 = v7590;

    // 0x1401c56c0: cmp byte ptr [r9 + rdi], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401c56d8: imul esi, r14d, 0xf388834f
    *(bytes<0>*)<sym> = t688;

    // 0x1401c56df: xor esi, 0x5437882a
    *(bytes<0>*)<sym> = t689;

    // 0x1401c56fd: mov dword ptr [rdx + rcx], esi
    *(uint8_t*)0x140335353 = t690;
    *(uint8_t*)0x140335352 = t691;
    *(uint8_t*)0x140335351 = t692;
    *(uint8_t*)0x140335350 = t693;
    *(uint32_t*)0x140335350 = v7784;

    // 0x1401c5718: mov qword ptr [rdx + rcx], 0
    *(uint8_t*)0x14033535f = 0x0;
    *(uint8_t*)0x14033535e = 0x0;
    *(uint8_t*)0x14033535d = 0x0;
    *(uint8_t*)0x14033535c = 0x0;
    *(uint8_t*)0x14033535b = 0x0;
    *(uint8_t*)0x14033535a = 0x0;
    *(uint8_t*)0x140335359 = 0x0;
    *(uint64_t*)0x140335358 = 0x0;

    // 0x1401c5738: mov dword ptr [rdx + rcx], 0
    *(uint8_t*)0x140335363 = 0x0;
    *(uint8_t*)0x140335362 = 0x0;
    *(uint8_t*)0x140335361 = 0x0;
    *(uint8_t*)0x140335360 = 0x0;
    *(uint32_t*)0x140335360 = 0x0;

    // 0x1401c57be: call r10
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1c;
    *(uint8_t*)0x7fff001fefa9 = 0x57;
    *(uint64_t*)0x7fff001fefa8 = 0x1401c57c1;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fefa7 = t694;
    *(uint8_t*)0x7fff001fefa6 = t695;
    *(uint8_t*)0x7fff001fefa5 = t696;
    *(uint8_t*)0x7fff001fefa4 = t697;
    *(uint8_t*)0x7fff001fefa3 = t698;
    *(uint8_t*)0x7fff001fefa2 = t699;
    *(uint8_t*)0x7fff001fefa1 = t700;
    *(uint64_t*)0x7fff001fefa0 = v7772;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef9f = t701;
    *(uint8_t*)0x7fff001fef9e = t702;
    *(uint8_t*)0x7fff001fef9d = t703;
    *(uint8_t*)0x7fff001fef9c = t704;
    *(uint8_t*)0x7fff001fef9b = t690;
    *(uint8_t*)0x7fff001fef9a = t691;
    *(uint8_t*)0x7fff001fef99 = t692;
    *(uint64_t*)0x7fff001fef98 = v7785;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef97 = t705;
    *(uint8_t*)0x7fff001fef96 = t706;
    *(uint8_t*)0x7fff001fef95 = t707;
    *(uint8_t*)0x7fff001fef94 = t708;
    *(uint8_t*)0x7fff001fef93 = t709;
    *(uint8_t*)0x7fff001fef92 = t710;
    *(uint8_t*)0x7fff001fef91 = t711;
    *(uint64_t*)0x7fff001fef90 = v7737;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef8f = t712;
    *(uint8_t*)0x7fff001fef8e = t713;
    *(uint8_t*)0x7fff001fef8d = t714;
    *(uint8_t*)0x7fff001fef8c = t715;
    *(uint8_t*)0x7fff001fef8b = t716;
    *(uint8_t*)0x7fff001fef8a = t717;
    *(uint8_t*)0x7fff001fef89 = t718;
    *(uint64_t*)0x7fff001fef88 = v7724;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x15;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fef57 = t719;
    *(uint8_t*)0x7fff001fef56 = t720;
    *(uint8_t*)0x7fff001fef55 = t721;
    *(uint8_t*)0x7fff001fef54 = t722;
    *(uint8_t*)0x7fff001fef53 = t723;
    *(uint8_t*)0x7fff001fef52 = t724;
    *(uint8_t*)0x7fff001fef51 = t725;
    *(uint64_t*)0x7fff001fef50 = v8023;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8060;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef47 = t726;
    *(uint8_t*)0x7fff001fef46 = t727;
    *(uint8_t*)0x7fff001fef45 = t728;
    *(uint8_t*)0x7fff001fef44 = t729;
    *(uint8_t*)0x7fff001fef43 = t730;
    *(uint8_t*)0x7fff001fef42 = t731;
    *(uint8_t*)0x7fff001fef41 = t732;
    *(uint64_t*)0x7fff001fef40 = v8073;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t733;
```
