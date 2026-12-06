# Devirtualized pseudocode — chain driver_1404251d8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404251d8` |
| seed | `0x9696b5c13b2ebd2c` |
| insns_emulated | `3520` |
| expected_insns | `875` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe35733f51df85ad` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 817 |
| raw mem_writes | 6387 |
| stmts after lifting | 2122 |
| constant-only writes before fold | 989 |
| constant-only writes after fold  | 989 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 464 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0xfe35733f51df717f
   rcx = 0x140329418
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe35733f51df85af
```

## CSE common sub-expressions

```
    t1 = (v3962 ^ v3960)
    t2 = (v3964 * v3960)
    t3 = (v3975 >> 0x3c)
    t4 = (v3984 >> 0x20)
    t5 = (v3986 >> (zext<64>(extract<7:0>(v3977)) & 0x3f))
    t6 = (v3993 ^ v3971)
    t7 = (v4019 * v3960)
    t8 = (v4032 ^ v4030)
    t9 = (v4034 * v4030)
   t10 = (v4045 >> 0x3c)
   t11 = (v4054 >> 0x20)
   t12 = (v4056 >> (zext<64>(extract<7:0>(v4047)) & 0x3f))
   t13 = (v4063 ^ v4041)
   t14 = (v4070 * v4030)
   t15 = (v4026 ^ v4077)
   t16 = (v4088 + v4081)
   t17 = (v4100 ^ v4098)
   t18 = (v4102 * v4098)
   t19 = (v4113 >> 0x3c)
   t20 = (v4122 >> 0x20)
   t21 = (v4124 >> (zext<64>(extract<7:0>(v4115)) & 0x3f))
   t22 = (v4131 ^ v4109)
   t23 = (v4138 * v4098)
   t24 = (v4145 ^ v4077)
   t25 = (v4158 ^ v4156)
   t26 = (v4160 * v4156)
   t27 = (v4171 >> 0x3c)
   t28 = (v4180 >> 0x20)
   t29 = (v4182 >> (zext<64>(extract<7:0>(v4173)) & 0x3f))
   t30 = (v4196 ^ v4149)
   t31 = (v4189 ^ v4167)
   t32 = (v4205 * v4156)
   t33 = (v4212 ^ v4077)
   t34 = (v4223 ^ v4216)
   t35 = (v4225 | v4198)
   t36 = concat(0x0, ((v4244 == 1) ? 0x1 : 0x0))
   t37 = (v3958 ^ v4248)
   t38 = (v4250 * v4248)
   t39 = (v4261 >> 0x3c)
   t40 = (v4270 >> 0x20)
   t41 = (v4272 >> (zext<64>(extract<7:0>(v4263)) & 0x3f))
   t42 = (v4279 ^ v4257)
   t43 = (v4286 * v4248)
   t44 = (v4293 ^ v4077)
   t45 = concat(0x0, ((v4312 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4318)
   t47 = (v4319 * v4090)
   t48 = (v4371 ^ v4369)
   t49 = (v4373 * v4369)
   t50 = (v4384 >> 0x3c)
   t51 = (v4393 >> 0x20)
   t52 = (v4395 >> (zext<64>(extract<7:0>(v4386)) & 0x3f))
   t53 = (v4402 ^ v4380)
   t54 = (v4579 * v4369)
   t55 = (v4367 ^ v4590)
   t56 = (v4594 * v4590)
   t57 = (v4605 >> 0x3c)
   t58 = (v4614 >> 0x20)
   t59 = (v4616 >> (zext<64>(extract<7:0>(v4607)) & 0x3f))
   t60 = (v4623 ^ v4601)
   t61 = (v4630 * v4590)
   t62 = (v4637 ^ v4586)
   t63 = (v4650 ^ v4648)
   t64 = (v4654 * v4648)
   t65 = (v4665 >> 0x3c)
   t66 = (v4674 >> 0x20)
   t67 = (v4676 >> (zext<64>(extract<7:0>(v4667)) & 0x3f))
   t68 = (v4690 ^ v4641)
   t69 = (v4683 ^ v4661)
   t70 = (v4712 * v4648)
   t71 = (v4719 ^ v4586)
   t72 = (v4730 ^ v4723)
   t73 = (v4770 - v4330)
   t74 = (v4783 + 0xe6cd4)
   t75 = (v4803 | v4732)
   t76 = concat(extract<63:8>(v4732), ((v4810 == 1) ? 0x1 : 0x0))
   t77 = (v4816 ^ v4814)
   t78 = (v4831 * v4814)
   t79 = (v4842 >> 0x3c)
   t80 = (v4851 >> 0x20)
   t81 = (v4853 >> (zext<64>(extract<7:0>(v4844)) & 0x3f))
   t82 = (v4860 ^ v4838)
   t83 = (v4867 * v4814)
   t84 = concat(0x0, (0x1 & ((v4810 == 1) ? 0x1 : 0x0)))
   t85 = (v4874 ^ v4586)
   t86 = (v4892 ^ v4885)
   t87 = concat(0x0, ((v4917 == 1) ? 0x1 : 0x0))
   t88 = (v4936 ^ v4934)
   t89 = (v4938 * v4934)
   t90 = (v4949 >> 0x3c)
   t91 = (v4958 >> 0x20)
   t92 = (v4960 >> (zext<64>(extract<7:0>(v4951)) & 0x3f))
   t93 = zext<?>(v4975)
   t94 = zext<?>(v4978)
   t95 = (v4967 ^ v4945)
   t96 = (v4997 * v4934)
   t97 = (v5004 ^ v4586)
   t98 = (v4799 + v4330)
   t99 = (v5008 - v5015)
  t100 = (v5031 + v5023)
  t101 = (v5033 * v4979)
  t102 = (v5041 + v5015)
  t103 = (v5057 ^ v5055)
  t104 = (v5059 * v5055)
  t105 = (v5070 >> 0x3c)
  t106 = (v5079 >> 0x20)
  t107 = (v5081 >> (zext<64>(extract<7:0>(v5072)) & 0x3f))
  t108 = (v5088 ^ v5066)
  t109 = (v5104 ^ v5102)
  t110 = (v5106 * v5102)
  t111 = (v5117 >> 0x3c)
  t112 = (v5126 >> 0x20)
  t113 = (v5128 >> (zext<64>(extract<7:0>(v5119)) & 0x3f))
  t114 = (v5095 * v5055)
  t115 = (v5135 ^ v5113)
  t116 = (v5146 * v5102)
  t117 = (v5153 ^ v5142)
  t118 = (v5166 ^ v5164)
  t119 = (v5168 * v5164)
  t120 = (v5179 >> 0x3c)
  t121 = (v5188 >> 0x20)
  t122 = (v5190 >> (zext<64>(extract<7:0>(v5181)) & 0x3f))
  t123 = (v5204 ^ v5157)
  t124 = (v5197 ^ v5175)
  t125 = (v5226 * v5164)
  t126 = (v5233 ^ v5142)
  t127 = (v5244 ^ v5237)
  t128 = (v5268 ^ v5266)
  t129 = (v5270 * v5266)
  t130 = (v5281 >> 0x3c)
  t131 = (v5290 >> 0x20)
  t132 = (v5292 >> (zext<64>(extract<7:0>(v5283)) & 0x3f))
  t133 = (v5299 ^ v5277)
  t134 = (v5306 * v5266)
  t135 = (v5313 ^ v5142)
  t136 = (v5324 ^ v5317)
  t137 = (v5357 - v5053)
  t138 = (v5384 | v5213)
  t139 = (v5386 | v5333)
  t140 = concat(0x0, ((v5398 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v5404)
  t142 = (v4499 ^ v5414)
  t143 = (v5416 * v5414)
  t144 = (v5427 >> 0x3c)
  t145 = (v5436 >> 0x20)
  t146 = (v5438 >> (zext<64>(extract<7:0>(v5429)) & 0x3f))
  t147 = (v5445 ^ v5423)
  t148 = (v5452 * v5414)
  t149 = (v5459 ^ v5142)
  t150 = (v5481 - v5053)
  t151 = (v5483 - v5380)
  t152 = (v5510 + v5502)
  t153 = (v5524 ^ v5520)
  t154 = (v5526 * v5520)
  t155 = (v5537 >> 0x3c)
  t156 = (v5546 >> 0x20)
  t157 = (v5548 >> (zext<64>(extract<7:0>(v5539)) & 0x3f))
  t158 = (v5555 ^ v5533)
  t159 = (v5571 ^ v5569)
  t160 = (v5573 * v5569)
  t161 = (v5584 >> 0x3c)
  t162 = (v5593 >> 0x20)
  t163 = (v5595 >> (zext<64>(extract<7:0>(v5586)) & 0x3f))
  t164 = (v5562 * v5520)
  t165 = (v5602 ^ v5580)
  t166 = (v5613 * v5569)
  t167 = (v5609 ^ v5620)
  t168 = (v5633 ^ v5631)
  t169 = (v5635 * v5631)
  t170 = (v5646 >> 0x3c)
  t171 = (v5655 >> 0x20)
  t172 = (v5657 >> (zext<64>(extract<7:0>(v5648)) & 0x3f))
  t173 = (v5671 ^ v5624)
  t174 = (v5664 ^ v5642)
  t175 = (v5680 * v5631)
  t176 = (v5687 ^ v5620)
  t177 = (v5698 ^ v5691)
  t178 = (v5700 | v5673)
  t179 = (v5716 ^ v5714)
  t180 = (v5718 * v5714)
  t181 = (v5729 >> 0x3c)
  t182 = (v5738 >> 0x20)
  t183 = (v5740 >> (zext<64>(extract<7:0>(v5731)) & 0x3f))
  t184 = (v5747 ^ v5725)
  t185 = (v5754 * v5714)
  t186 = (v5761 ^ v5620)
  t187 = (v5772 ^ v5765)
  t188 = (v5512 * v5412)
  t189 = (v5380 + v5794)
  t190 = (v5822 + v5053)
  t191 = (v5832 - v5824)
  t192 = (v5774 | v5707)
  t193 = concat(0x0, ((v5871 == 1) ? 0x1 : 0x0))
  t194 = (v5947 ^ v5945)
  t195 = (v5949 * v5945)
  t196 = (v5960 >> 0x3c)
  t197 = (v5969 >> 0x20)
  t198 = (v5971 >> (zext<64>(extract<7:0>(v5962)) & 0x3f))
  t199 = zext<?>(v5991)
  t200 = (v5978 ^ v5956)
  t201 = (v5999 * v5945)
  t202 = (v6006 ^ v5620)
  t203 = (v6010 - v5053)
  t204 = (v6017 - v5380)
  t205 = (v6025 - v5794)
  t206 = (v6033 - v5855)
  t207 = (v6049 + v6041)
  t208 = (v5824 + v4421)
  t209 = (v6059 + v5855)
  t210 = (v6075 + v6067)
  t211 = (v6051 * v5992)
  t212 = (v6077 + v6096)
  t213 = (v6119 | v5781)
  t214 = (v6128 * v6143)
  t215 = (v6149 * v6145)
  t216 = (v6155 * v6145)
  t217 = (v6151 + v6143)
  t218 = (v6169 - v6143)
  t219 = (v6171 + v6181)
  t220 = (v6196 + v6188)
  t221 = (v6198 + v6157)
  t222 = (v6214 | v5842)
  t223 = (v6206 * v6216)
  t224 = (v6223 + v6161)
  t225 = (v6235 | v5206)
  t226 = concat(extract<63:8>(v5380), 0x10)
  t227 = zext<?>(v6256)
  t228 = concat(extract<63:8>(v6257), 0x10)
  t229 = (v6237 | v5246)
  t230 = concat(0x306e0121c06fa7, ((v6273 == 0) ? 0x1 : 0x0))
  t231 = concat(0x306e0121c06fa7, (((v6273 == 0) ? 0x1 : 0x0) & 0x10))
  t232 = zext<?>(v6304)
  t233 = (v6305 | v6216)
  t234 = (v6314 * v6307)
  t235 = (v6339 * v6307)
  t236 = (v6374 * v6307)
  t237 = (v6414 * v6307)
  t238 = (v6418 + v2877)
  t239 = zext<?>(v6432)
  t240 = (v6437 * v6130)
  t241 = (v6457 - v6449)
  t242 = (v6459 * v6216)
  t243 = (v6467 + v6449)
  t244 = (v6481 * v6307)
  t245 = (v6501 | v4732)
  t246 = (v6510 - v6512)
  t247 = concat(extract<63:8>(v5794), 0x0)
  t248 = zext<?>(v6524)
  t249 = concat(extract<63:8>(v6525), 0x10)
  t250 = (v6503 | v4692)
  t251 = concat(extract<63:8>(v6599), ((v6539 == 0) ? 0x1 : 0x0))
  t252 = concat(extract<63:8>(v6599), (((v6539 == 0) ? 0x1 : 0x0) & 0x10))
  t253 = (v6216 | v6663)
  t254 = zext<?>(v6673)
  t255 = (v6665 | v6674)
  t256 = (v6676 * v6514)
  t257 = (v6683 + v6512)
  t258 = (v6710 * v6307)
  t259 = (v6745 * v6307)
  t260 = (v6780 * v6307)
  t261 = (v6832 * v6663)
  t262 = (v6842 + v6852)
  t263 = (v6896 - v6906)
  t264 = (v6916 + v6908)
  t265 = (v6918 * v6850)
  t266 = (v6906 + v6904)
  t267 = (v6930 + v6926)
  t268 = (v6946 + v6938)
  t269 = (v6948 + 0x41ab2)
  t270 = (v6969 + v5463)
  t271 = (v6971 * v5412)
  t272 = (v6983 + v6979)
  t273 = (v7010 | v4752)
  t274 = (v7019 * v7012)
  t275 = (v7012 * v7025)
  t276 = (v7031 + v7027)
  t277 = (v7033 * v6850)
  t278 = (v7027 - v7041)
  t279 = (v7053 + v7045)
  t280 = (v7045 - v7063)
  t281 = (v7077 + v7075)
  t282 = (v7079 * v5992)
  t283 = (v7021 + v6884)
  t284 = (v7091 + v7041)
  t285 = (v7099 + v7063)
  t286 = (v7107 + v7087)
  t287 = (v7123 + v7115)
  t288 = (v7125 + v6100)
  t289 = extract<63:56>(v2048)
  t290 = extract<55:48>(v2048)
  t291 = extract<47:40>(v2048)
  t292 = extract<39:32>(v2048)
  t293 = extract<31:24>(v2048)
  t294 = extract<23:16>(v2048)
  t295 = extract<15:8>(v2048)
  t296 = extract<63:56>(v2050)
  t297 = extract<55:48>(v2050)
  t298 = extract<47:40>(v2050)
  t299 = extract<39:32>(v2050)
  t300 = extract<31:24>(v2050)
  t301 = extract<23:16>(v2050)
  t302 = extract<15:8>(v2050)
  t303 = extract<63:56>(v2054)
  t304 = extract<55:48>(v2054)
  t305 = extract<47:40>(v2054)
  t306 = extract<39:32>(v2054)
  t307 = extract<31:24>(v2054)
  t308 = extract<23:16>(v2054)
  t309 = extract<15:8>(v2054)
  t310 = extract<63:56>(v2058)
  t311 = extract<55:48>(v2058)
  t312 = extract<47:40>(v2058)
  t313 = extract<39:32>(v2058)
  t314 = extract<31:24>(v2058)
  t315 = extract<23:16>(v2058)
  t316 = extract<15:8>(v2058)
  t317 = extract<63:56>(v2056)
  t318 = extract<55:48>(v2056)
  t319 = extract<47:40>(v2056)
  t320 = extract<39:32>(v2056)
  t321 = extract<31:24>(v2056)
  t322 = extract<23:16>(v2056)
  t323 = extract<15:8>(v2056)
  t324 = extract<63:56>(v2051)
  t325 = extract<55:48>(v2051)
  t326 = extract<47:40>(v2051)
  t327 = extract<39:32>(v2051)
  t328 = extract<31:24>(v2051)
  t329 = extract<23:16>(v2051)
  t330 = extract<15:8>(v2051)
  t331 = extract<63:56>(v2053)
  t332 = extract<55:48>(v2053)
  t333 = extract<47:40>(v2053)
  t334 = extract<39:32>(v2053)
  t335 = extract<31:24>(v2053)
  t336 = extract<23:16>(v2053)
  t337 = extract<15:8>(v2053)
  t338 = extract<63:56>(v2055)
  t339 = extract<55:48>(v2055)
  t340 = extract<47:40>(v2055)
  t341 = extract<39:32>(v2055)
  t342 = extract<31:24>(v2055)
  t343 = extract<23:16>(v2055)
  t344 = extract<15:8>(v2055)
  t345 = extract<63:56>(v2057)
  t346 = extract<55:48>(v2057)
  t347 = extract<47:40>(v2057)
  t348 = extract<39:32>(v2057)
  t349 = extract<31:24>(v2057)
  t350 = extract<23:16>(v2057)
  t351 = extract<15:8>(v2057)
  t352 = extract<63:56>(v2403)
  t353 = extract<55:48>(v2403)
  t354 = extract<47:40>(v2403)
  t355 = extract<39:32>(v2403)
  t356 = extract<31:24>(v2403)
  t357 = extract<23:16>(v2403)
  t358 = extract<15:8>(v2403)
  t359 = extract<63:56>(v2059)
  t360 = extract<55:48>(v2059)
  t361 = extract<47:40>(v2059)
  t362 = extract<39:32>(v2059)
  t363 = extract<31:24>(v2059)
  t364 = extract<23:16>(v2059)
  t365 = extract<15:8>(v2059)
  t366 = extract<63:56>(v2049)
  t367 = extract<55:48>(v2049)
  t368 = extract<47:40>(v2049)
  t369 = extract<39:32>(v2049)
  t370 = extract<31:24>(v2049)
  t371 = extract<23:16>(v2049)
  t372 = extract<15:8>(v2049)
  t373 = (v4297 - v4304)
  t374 = (extract<31:0>(v4316) & extract<31:0>(v4246))
  t375 = extract<63:56>(v4434)
  t376 = extract<55:48>(v4434)
  t377 = extract<47:40>(v4434)
  t378 = extract<39:32>(v4434)
  t379 = extract<31:24>(v4434)
  t380 = extract<23:16>(v4434)
  t381 = extract<15:8>(v4434)
  t382 = extract<63:56>(v4460)
  t383 = extract<55:48>(v4460)
  t384 = extract<47:40>(v4460)
  t385 = extract<39:32>(v4460)
  t386 = extract<31:24>(v4460)
  t387 = extract<23:16>(v4460)
  t388 = extract<15:8>(v4460)
  t389 = extract<63:56>(v4473)
  t390 = extract<55:48>(v4473)
  t391 = extract<47:40>(v4473)
  t392 = extract<39:32>(v4473)
  t393 = extract<31:24>(v4473)
  t394 = extract<23:16>(v4473)
  t395 = extract<15:8>(v4473)
  t396 = extract<63:56>(v4501)
  t397 = extract<55:48>(v4501)
  t398 = extract<47:40>(v4501)
  t399 = extract<39:32>(v4501)
  t400 = extract<31:24>(v4501)
  t401 = extract<23:16>(v4501)
  t402 = extract<15:8>(v4501)
  t403 = extract<63:56>(v4514)
  t404 = extract<55:48>(v4514)
  t405 = extract<47:40>(v4514)
  t406 = extract<39:32>(v4514)
  t407 = extract<31:24>(v4514)
  t408 = extract<23:16>(v4514)
  t409 = extract<15:8>(v4514)
  t410 = extract<63:56>(v4527)
  t411 = extract<55:48>(v4527)
  t412 = extract<47:40>(v4527)
  t413 = extract<39:32>(v4527)
  t414 = extract<31:24>(v4527)
  t415 = extract<23:16>(v4527)
  t416 = extract<15:8>(v4527)
  t417 = extract<63:56>(v4540)
  t418 = extract<55:48>(v4540)
  t419 = extract<47:40>(v4540)
  t420 = extract<39:32>(v4540)
  t421 = extract<31:24>(v4540)
  t422 = extract<23:16>(v4540)
  t423 = extract<15:8>(v4540)
  t424 = extract<63:56>(v4692)
  t425 = extract<55:48>(v4692)
  t426 = extract<47:40>(v4692)
  t427 = extract<39:32>(v4692)
  t428 = extract<31:24>(v4692)
  t429 = extract<23:16>(v4692)
  t430 = extract<15:8>(v4692)
  t431 = extract<63:56>(v4732)
  t432 = extract<55:48>(v4732)
  t433 = extract<47:40>(v4732)
  t434 = extract<39:32>(v4732)
  t435 = extract<31:24>(v4732)
  t436 = extract<23:16>(v4732)
  t437 = extract<15:8>(v4732)
  t438 = extract<63:56>(v4330)
  t439 = extract<55:48>(v4330)
  t440 = extract<47:40>(v4330)
  t441 = extract<39:32>(v4330)
  t442 = extract<31:24>(v4330)
  t443 = extract<23:16>(v4330)
  t444 = extract<15:8>(v4330)
  t445 = extract<63:56>(v4652)
  t446 = extract<55:48>(v4652)
  t447 = extract<47:40>(v4652)
  t448 = extract<39:32>(v4652)
  t449 = extract<31:24>(v4652)
  t450 = extract<23:16>(v4652)
  t451 = extract<15:8>(v4652)
  t452 = extract<63:56>(v4912)
  t453 = extract<55:48>(v4912)
  t454 = extract<47:40>(v4912)
  t455 = extract<39:32>(v4912)
  t456 = extract<31:24>(v4912)
  t457 = extract<23:16>(v4912)
  t458 = extract<15:8>(v4912)
  t459 = (0x1 & ((v4810 == 1) ? 0x1 : 0x0))
  t460 = zext<?>(v4974)
  t461 = (extract<31:0>(v4932) & v4975)
  t462 = extract<63:56>(v4979)
  t463 = extract<55:48>(v4979)
  t464 = extract<47:40>(v4979)
  t465 = extract<39:32>(v4979)
  t466 = extract<31:24>(v4978)
  t467 = extract<23:16>(v4978)
  t468 = extract<15:8>(v4978)
  t469 = extract<63:56>(v5206)
  t470 = extract<55:48>(v5206)
  t471 = extract<47:40>(v5206)
  t472 = extract<39:32>(v5206)
  t473 = extract<31:24>(v5206)
  t474 = extract<23:16>(v5206)
  t475 = extract<15:8>(v5206)
  t476 = extract<63:56>(v5246)
  t477 = extract<55:48>(v5246)
  t478 = extract<47:40>(v5246)
  t479 = extract<39:32>(v5246)
  t480 = extract<31:24>(v5246)
  t481 = extract<23:16>(v5246)
  t482 = extract<15:8>(v5246)
  t483 = extract<63:56>(v5326)
  t484 = extract<55:48>(v5326)
  t485 = extract<47:40>(v5326)
  t486 = extract<39:32>(v5326)
  t487 = extract<31:24>(v5326)
  t488 = extract<23:16>(v5326)
  t489 = extract<15:8>(v5326)
  t490 = (extract<31:0>(v5402) & 0x1)
  t491 = extract<63:56>(v5463)
  t492 = extract<55:48>(v5463)
  t493 = extract<47:40>(v5463)
  t494 = extract<39:32>(v5463)
  t495 = extract<31:24>(v5463)
  t496 = extract<23:16>(v5463)
  t497 = extract<15:8>(v5463)
  t498 = extract<63:56>(v5053)
  t499 = extract<55:48>(v5053)
  t500 = extract<47:40>(v5053)
  t501 = extract<39:32>(v5053)
  t502 = extract<31:24>(v5053)
  t503 = extract<23:16>(v5053)
  t504 = extract<15:8>(v5053)
  t505 = extract<63:56>(v5412)
  t506 = extract<55:48>(v5412)
  t507 = extract<47:40>(v5412)
  t508 = extract<39:32>(v5412)
  t509 = extract<31:24>(v5404)
  t510 = extract<23:16>(v5404)
  t511 = extract<15:8>(v5404)
  t512 = (extract<31:0>(v5943) & 0x1)
  t513 = extract<63:56>(v5992)
  t514 = extract<55:48>(v5992)
  t515 = extract<47:40>(v5992)
  t516 = extract<39:32>(v5992)
  t517 = extract<31:24>(v5991)
  t518 = extract<23:16>(v5991)
  t519 = extract<15:8>(v5991)
  t520 = extract<63:56>(v6100)
  t521 = extract<55:48>(v6100)
  t522 = extract<47:40>(v6100)
  t523 = extract<39:32>(v6100)
  t524 = extract<31:24>(v6100)
  t525 = extract<23:16>(v6100)
  t526 = extract<15:8>(v6100)
  t527 = extract<63:56>(v6121)
  t528 = extract<55:48>(v6121)
  t529 = extract<47:40>(v6121)
  t530 = extract<39:32>(v6121)
  t531 = extract<31:24>(v6121)
  t532 = extract<23:16>(v6121)
  t533 = extract<15:8>(v6121)
  t534 = extract<31:0>(v6254)
  t535 = (((v6273 == 0) ? 0x1 : 0x0) & 0x10)
  t536 = zext<?>(v6303)
  t537 = extract<63:56>(v6320)
  t538 = extract<55:48>(v6320)
  t539 = extract<47:40>(v6320)
  t540 = extract<39:32>(v6320)
  t541 = extract<31:24>(v6320)
  t542 = extract<23:16>(v6320)
  t543 = extract<15:8>(v6320)
  t544 = extract<63:56>(v6351)
  t545 = extract<55:48>(v6351)
  t546 = extract<47:40>(v6351)
  t547 = extract<39:32>(v6351)
  t548 = extract<31:24>(v6351)
  t549 = extract<23:16>(v6351)
  t550 = extract<15:8>(v6351)
  t551 = extract<63:56>(v6386)
  t552 = extract<55:48>(v6386)
  t553 = extract<47:40>(v6386)
  t554 = extract<39:32>(v6386)
  t555 = extract<31:24>(v6386)
  t556 = extract<23:16>(v6386)
  t557 = extract<15:8>(v6386)
  t558 = extract<31:0>(v6430)
  t559 = extract<63:56>(v6549)
  t560 = extract<55:48>(v6549)
  t561 = extract<47:40>(v6549)
  t562 = extract<39:32>(v6549)
  t563 = extract<31:24>(v6549)
  t564 = extract<23:16>(v6549)
  t565 = extract<15:8>(v6549)
  t566 = extract<63:56>(v6227)
  t567 = extract<55:48>(v6227)
  t568 = extract<47:40>(v6227)
  t569 = extract<39:32>(v6227)
  t570 = extract<31:24>(v6227)
  t571 = extract<23:16>(v6227)
  t572 = extract<15:8>(v6227)
  t573 = extract<63:56>(v6573)
  t574 = extract<55:48>(v6573)
  t575 = extract<47:40>(v6573)
  t576 = extract<39:32>(v6573)
  t577 = extract<31:24>(v6573)
  t578 = extract<23:16>(v6573)
  t579 = extract<15:8>(v6573)
  t580 = extract<63:56>(v6586)
  t581 = extract<55:48>(v6586)
  t582 = extract<47:40>(v6586)
  t583 = extract<39:32>(v6586)
  t584 = extract<31:24>(v6586)
  t585 = extract<23:16>(v6586)
  t586 = extract<15:8>(v6586)
  t587 = extract<63:56>(v6599)
  t588 = extract<55:48>(v6599)
  t589 = extract<47:40>(v6599)
  t590 = extract<39:32>(v6599)
  t591 = extract<31:24>(v6599)
  t592 = extract<23:16>(v6599)
  t593 = extract<15:8>(v6599)
  t594 = extract<63:56>(v6422)
  t595 = extract<55:48>(v6422)
  t596 = extract<47:40>(v6422)
  t597 = extract<39:32>(v6422)
  t598 = extract<31:24>(v6422)
  t599 = extract<23:16>(v6422)
  t600 = extract<15:8>(v6422)
  t601 = extract<63:56>(v6471)
  t602 = extract<55:48>(v6471)
  t603 = extract<47:40>(v6471)
  t604 = extract<39:32>(v6471)
  t605 = extract<31:24>(v6471)
  t606 = extract<23:16>(v6471)
  t607 = extract<15:8>(v6471)
  t608 = extract<63:56>(v6493)
  t609 = extract<55:48>(v6493)
  t610 = extract<47:40>(v6493)
  t611 = extract<39:32>(v6493)
  t612 = extract<31:24>(v6493)
  t613 = extract<23:16>(v6493)
  t614 = extract<15:8>(v6493)
  t615 = (((v6539 == 0) ? 0x1 : 0x0) & 0x10)
  t616 = zext<?>(v6672)
  t617 = extract<63:56>(v6687)
  t618 = extract<55:48>(v6687)
  t619 = extract<47:40>(v6687)
  t620 = extract<39:32>(v6687)
  t621 = extract<31:24>(v6687)
  t622 = extract<23:16>(v6687)
  t623 = extract<15:8>(v6687)
  t624 = extract<63:56>(v6722)
  t625 = extract<55:48>(v6722)
  t626 = extract<47:40>(v6722)
  t627 = extract<39:32>(v6722)
  t628 = extract<31:24>(v6722)
  t629 = extract<23:16>(v6722)
  t630 = extract<15:8>(v6722)
  t631 = extract<63:56>(v6757)
  t632 = extract<55:48>(v6757)
  t633 = extract<47:40>(v6757)
  t634 = extract<39:32>(v6757)
  t635 = extract<31:24>(v6757)
  t636 = extract<23:16>(v6757)
  t637 = extract<15:8>(v6757)
  t638 = extract<63:56>(v6792)
  t639 = extract<55:48>(v6792)
  t640 = extract<47:40>(v6792)
  t641 = extract<39:32>(v6792)
  t642 = extract<31:24>(v6792)
  t643 = extract<23:16>(v6792)
  t644 = extract<15:8>(v6792)
  t645 = extract<63:56>(v6856)
  t646 = extract<55:48>(v6856)
  t647 = extract<47:40>(v6856)
  t648 = extract<39:32>(v6856)
  t649 = extract<31:24>(v6856)
  t650 = extract<23:16>(v6856)
  t651 = extract<15:8>(v6856)
  t652 = extract<63:56>(v6950)
  t653 = extract<55:48>(v6950)
  t654 = extract<47:40>(v6950)
  t655 = extract<39:32>(v6950)
  t656 = extract<31:24>(v6950)
  t657 = extract<23:16>(v6950)
  t658 = extract<15:8>(v6950)
  t659 = extract<63:56>(v6991)
  t660 = extract<55:48>(v6991)
  t661 = extract<47:40>(v6991)
  t662 = extract<39:32>(v6991)
  t663 = extract<31:24>(v6991)
  t664 = extract<23:16>(v6991)
  t665 = extract<15:8>(v6991)
  t666 = extract<7:0>(v7201)
  t667 = (0x2 * extract<7:0>(v7201))
  t668 = (0x3 * extract<7:0>(v7201))
  t669 = (0x4 * extract<7:0>(v7201))
  t670 = (0x5 * extract<7:0>(v7201))
  t671 = (0x6 * extract<7:0>(v7201))
  t672 = (0x7 * extract<7:0>(v7201))
  t673 = (0x8 * extract<7:0>(v7201))
  t674 = (0x9 * extract<7:0>(v7201))
  t675 = (0xa * extract<7:0>(v7201))
  t676 = (0xb * extract<7:0>(v7201))
  t677 = (0xc * extract<7:0>(v7201))
  t678 = (0xd * extract<7:0>(v7201))
  t679 = (0xe * extract<7:0>(v7201))
  t680 = (0xf * extract<7:0>(v7201))
  t681 = (0x10 * extract<7:0>(v7201))
  t682 = (0x11 * extract<7:0>(v7201))
  t683 = (0x12 * extract<7:0>(v7201))
  t684 = (0x13 * extract<7:0>(v7201))
  t685 = (0x14 * extract<7:0>(v7201))
  t686 = (0x15 * extract<7:0>(v7201))
  t687 = (0x16 * extract<7:0>(v7201))
  t688 = (0x17 * extract<7:0>(v7201))
  t689 = (0x18 * extract<7:0>(v7201))
  t690 = (0x19 * extract<7:0>(v7201))
  t691 = (0x1a * extract<7:0>(v7201))
  t692 = (0x1b * extract<7:0>(v7201))
  t693 = (0x1c * extract<7:0>(v7201))
  t694 = (0x1d * extract<7:0>(v7201))
  t695 = (0x1e * extract<7:0>(v7201))
  t696 = (0x1f * extract<7:0>(v7201))
  t697 = (0x20 * extract<7:0>(v7201))
  t698 = (0x21 * extract<7:0>(v7201))
  t699 = (0x22 * extract<7:0>(v7201))
  t700 = (0x23 * extract<7:0>(v7201))
  t701 = (0x24 * extract<7:0>(v7201))
  t702 = (0x25 * extract<7:0>(v7201))
  t703 = (0x26 * extract<7:0>(v7201))
  t704 = (0x27 * extract<7:0>(v7201))
  t705 = (0x28 * extract<7:0>(v7201))
  t706 = (0x29 * extract<7:0>(v7201))
  t707 = (0x2a * extract<7:0>(v7201))
  t708 = (0x2b * extract<7:0>(v7201))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141656a2f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141389929: mov rbp, rsp
    rbp = v2783;

    // 0x141389933: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14138993b: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x141389966: mov rax, rcx
    rax = v2840;

    // 0x1413899a7: imul rdx, rax
    rdx = v2912;

    // 0x1413899bb: mov r10, r9
    r10 = v2807;

    // 0x1413899c9: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1413899f9: mov rdx, r9
    rdx = v2967;

    // 0x1413899fc: mov r14, r9
    r14 = v2967;

    // 0x141389a02: mov r15, r9
    r15 = v2967;

    // 0x141389a1a: mov rcx, rdi
    rcx = v3052;

    // 0x141389a28: mov r11, rbx
    r11 = v3065;

    // 0x141389a36: add r11, r9
    r11 = v3078;

    // 0x141389a39: mov r10, r11
    r10 = v3082;

    // 0x141389a3c: add r11, rcx
    r11 = v3058;

    // 0x141389a49: add r13, r13
    r13 = v3102;

    // 0x141389a56: add rcx, r11
    rcx = v3117;

    // 0x141389a59: mov r8, rcx
    r8 = v3119;

    // 0x141389a5c: sub rcx, r13
    rcx = v3119;

    // 0x141389a89: imul rax, rsi
    rax = v3004;

    // 0x141389a9b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2807;

    // 0x141389ab2: mov r15, r11
    r15 = v3092;

    // 0x141389ac5: mov rax, r14
    rax = v3237;

    // 0x141389b15: mov rcx, rax
    rcx = v3395;

    // 0x141389b39: imul r8, rsi
    r8 = v3425;

    // 0x141389b57: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2805;

    // 0x141389b66: mov r8, rcx
    r8 = v3485;

    // 0x141389b83: imul r9, r8
    r9 = v3505;

    // 0x141389b87: mov rax, qword ptr [rbp - 0x70]
    rax = v2877;

    // 0x141389ba2: mov r9, rcx
    r9 = v3485;

    // 0x141389bb5: imul r10, r8
    r10 = v3578;

    // 0x141389bd0: mov r9, rcx
    r9 = v3485;

    // 0x141389be3: imul r10, r8
    r10 = v3638;

    // 0x141389bfe: mov r9, rcx
    r9 = v3485;

    // 0x141389c11: imul r10, r8
    r10 = v3698;

    // 0x141389c2f: mov r9, rcx
    r9 = v3485;

    // 0x141389c42: imul r10, r8
    r10 = v3758;

    // 0x141389c60: mov r9, rcx
    r9 = v3485;

    // 0x141389c73: imul r10, r8
    r10 = v3818;

    // 0x141389c91: mov r9, rcx
    r9 = v3485;

    // 0x141389ca4: imul r10, r8
    r10 = v3878;

    // 0x141389cab: mov rsi, rax
    rsi = v3528;

    // 0x141389cd5: imul r9, r8
    r9 = v3938;

    // 0x141389cdc: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141389cee: mov rbx, r8
    rbx = v3958;

    // 0x141389cf1: xor rbx, r10
    rbx = t1;

    // 0x141389cf4: imul rbx, r10
    rbx = t2;

    // 0x141389cf8: mov rcx, rbx
    rcx = v3971;

    // 0x141389cfb: shr rcx, 0x3c
    rcx = t3;

    // 0x141389cff: mov r11, rbx
    r11 = v3971;

    // 0x141389d02: shr r11, 0x20
    r11 = t4;

    // 0x141389d06: shr r11, cl
    r11 = t5;

    // 0x141389d13: xor r11, rbx
    r11 = t6;

    // 0x141389d16: imul r11, r10
    r11 = t7;

    // 0x141389d24: mov rbx, r8
    rbx = v3958;

    // 0x141389d27: xor rbx, r9
    rbx = t8;

    // 0x141389d2a: imul rbx, r9
    rbx = t9;

    // 0x141389d2e: mov rcx, rbx
    rcx = v4041;

    // 0x141389d31: shr rcx, 0x3c
    rcx = t10;

    // 0x141389d35: mov r10, rbx
    r10 = v4041;

    // 0x141389d38: shr r10, 0x20
    r10 = t11;

    // 0x141389d3c: shr r10, cl
    r10 = t12;

    // 0x141389d3f: xor r10, rbx
    r10 = t13;

    // 0x141389d42: imul r10, r9
    r10 = t14;

    // 0x141389d46: xor r11, r10
    r11 = t15;

    // 0x141389d53: add r9, r11
    r9 = t16;

    // 0x141389d60: mov r14, r8
    r14 = v3958;

    // 0x141389d63: xor r14, rbx
    r14 = t17;

    // 0x141389d66: imul r14, rbx
    r14 = t18;

    // 0x141389d6a: mov rcx, r14
    rcx = v4109;

    // 0x141389d6d: shr rcx, 0x3c
    rcx = t19;

    // 0x141389d71: mov r11, r14
    r11 = v4109;

    // 0x141389d74: shr r11, 0x20
    r11 = t20;

    // 0x141389d78: shr r11, cl
    r11 = t21;

    // 0x141389d7b: xor r11, r14
    r11 = t22;

    // 0x141389d7e: imul r11, rbx
    r11 = t23;

    // 0x141389d82: xor r11, r10
    r11 = t24;

    // 0x141389d8f: mov r14, r8
    r14 = v3958;

    // 0x141389d92: xor r14, rbx
    r14 = t25;

    // 0x141389d95: imul r14, rbx
    r14 = t26;

    // 0x141389d99: mov rcx, r14
    rcx = v4167;

    // 0x141389d9c: shr rcx, 0x3c
    rcx = t27;

    // 0x141389da0: mov r15, r14
    r15 = v4167;

    // 0x141389da3: shr r15, 0x20
    r15 = t28;

    // 0x141389da7: shr r15, cl
    r15 = t29;

    // 0x141389db4: xor rcx, r11
    rcx = t30;

    // 0x141389db7: xor r15, r14
    r15 = t31;

    // 0x141389dba: imul r15, rbx
    r15 = t32;

    // 0x141389dbe: xor r15, r10
    r15 = t33;

    // 0x141389dcb: xor r11, r15
    r11 = t34;

    // 0x141389dd0: or r11, rcx
    r11 = t35;

    // 0x141389dd3: sete bl
    rbx = t36;

    // 0x141389de0: xor r8, r11
    r8 = t37;

    // 0x141389de3: imul r8, r11
    r8 = t38;

    // 0x141389de7: mov rcx, r8
    rcx = v4257;

    // 0x141389dea: shr rcx, 0x3c
    rcx = t39;

    // 0x141389dee: mov r14, r8
    r14 = v4257;

    // 0x141389df1: shr r14, 0x20
    r14 = t40;

    // 0x141389df5: shr r14, cl
    r14 = t41;

    // 0x141389df8: xor r14, r8
    r14 = t42;

    // 0x141389dfb: imul r14, r11
    r14 = t43;

    // 0x141389dff: xor r14, r10
    r14 = t44;

    // 0x141389e14: sete al
    rax = t45;

    // 0x141389e17: and eax, ebx
    rax = t46;

    // 0x141389e19: imul rax, r9
    rax = t47;

    // 0x141389e1d: mov r14, rax
    r14 = v4326;

    // 0x141389e40: mov r13, rdx
    r13 = v3219;

    // 0x141389e46: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141389e58: mov r11, rsi
    r11 = v4367;

    // 0x141389e5b: xor r11, r9
    r11 = t48;

    // 0x141389e5e: imul r11, r9
    r11 = t49;

    // 0x141389e62: mov rcx, r11
    rcx = v4380;

    // 0x141389e65: shr rcx, 0x3c
    rcx = t50;

    // 0x141389e69: mov r10, r11
    r10 = v4380;

    // 0x141389e6c: shr r10, 0x20
    r10 = t51;

    // 0x141389e70: shr r10, cl
    r10 = t52;

    // 0x141389e77: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2920;

    // 0x141389e7e: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141389e86: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141389e9b: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141389ea4: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141389eb0: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141389ebc: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x141389ec4: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141389ed3: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141389ee2: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141389ef1: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141389f00: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x141389f0f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3202;

    // 0x141389f17: xor r10, r11
    r10 = t53;

    // 0x141389f1a: imul r10, r9
    r10 = t54;

    // 0x141389f28: mov rdi, rsi
    rdi = v4367;

    // 0x141389f2b: xor rsi, rdx
    rsi = t55;

    // 0x141389f2e: imul rsi, rdx
    rsi = t56;

    // 0x141389f32: mov rcx, rsi
    rcx = v4601;

    // 0x141389f35: shr rcx, 0x3c
    rcx = t57;

    // 0x141389f39: mov rax, rsi
    rax = v4601;

    // 0x141389f3c: shr rax, 0x20
    rax = t58;

    // 0x141389f40: shr rax, cl
    rax = t59;

    // 0x141389f43: xor rax, rsi
    rax = t60;

    // 0x141389f46: imul rax, rdx
    rax = t61;

    // 0x141389f4a: xor rax, r10
    rax = t62;

    // 0x141389f57: mov rsi, rdi
    rsi = v4592;

    // 0x141389f5a: mov r9, rdi
    r9 = v4592;

    // 0x141389f5d: xor rsi, rdx
    rsi = t63;

    // 0x141389f60: imul rsi, rdx
    rsi = t64;

    // 0x141389f64: mov rcx, rsi
    rcx = v4661;

    // 0x141389f67: shr rcx, 0x3c
    rcx = t65;

    // 0x141389f6b: mov rdi, rsi
    rdi = v4661;

    // 0x141389f6e: shr rdi, 0x20
    rdi = t66;

    // 0x141389f72: shr rdi, cl
    rdi = t67;

    // 0x141389f7f: xor rcx, rax
    rcx = t68;

    // 0x141389f82: mov r11, rcx
    r11 = v4692;

    // 0x141389f8c: xor rdi, rsi
    rdi = t69;

    // 0x141389f8f: imul rdi, rdx
    rdi = t70;

    // 0x141389f93: xor rdi, r10
    rdi = t71;

    // 0x141389fa0: xor rdx, rdi
    rdx = t72;

    // 0x141389fc7: sub rax, r14
    rax = t73;

    // 0x141389fca: add rax, 0xe6cd4
    rax = t74;

    // 0x141389fd0: imul rax, rcx
    rax = v4791;

    // 0x141389fd4: mov rcx, r11
    rcx = v4699;

    // 0x141389fd7: or rcx, rdx
    rcx = t75;

    // 0x141389fda: sete dl
    rdx = t76;

    // 0x141389fe7: mov rdi, r9
    rdi = v4652;

    // 0x141389fea: mov r11, r9
    r11 = v4652;

    // 0x141389ff4: xor rdi, rsi
    rdi = t77;

    // 0x141389ff7: imul rdi, rsi
    rdi = t78;

    // 0x141389ffb: mov rcx, rdi
    rcx = v4838;

    // 0x141389ffe: shr rcx, 0x3c
    rcx = t79;

    // 0x14138a002: mov r9, rdi
    r9 = v4838;

    // 0x14138a005: shr r9, 0x20
    r9 = t80;

    // 0x14138a009: shr r9, cl
    r9 = t81;

    // 0x14138a00c: xor r9, rdi
    r9 = t82;

    // 0x14138a00f: imul r9, rsi
    r9 = t83;

    // 0x14138a013: and bl, dl
    rbx = t84;

    // 0x14138a015: xor r9, r10
    r9 = t85;

    // 0x14138a02b: xor rdx, r9
    rdx = t86;

    // 0x14138a035: sete cl
    rcx = t87;

    // 0x14138a038: mov r9, rcx
    r9 = v4930;

    // 0x14138a045: mov rsi, r11
    rsi = v4818;

    // 0x14138a048: xor rsi, rdx
    rsi = t88;

    // 0x14138a04b: imul rsi, rdx
    rsi = t89;

    // 0x14138a04f: mov rcx, rsi
    rcx = v4945;

    // 0x14138a052: shr rcx, 0x3c
    rcx = t90;

    // 0x14138a056: mov rdi, rsi
    rdi = v4945;

    // 0x14138a059: shr rdi, 0x20
    rdi = t91;

    // 0x14138a05d: shr rdi, cl
    rdi = t92;

    // 0x14138a060: movzx ecx, bl
    rcx = t93;

    // 0x14138a063: and r9d, ecx
    r9 = t94;

    // 0x14138a06d: xor rdi, rsi
    rdi = t95;

    // 0x14138a070: imul rdi, rdx
    rdi = t96;

    // 0x14138a074: xor rdi, r10
    rdi = t97;

    // 0x14138a077: add rax, r14
    rax = t98;

    // 0x14138a07a: sub rdi, rax
    rdi = t99;

    // 0x14138a087: add rcx, rdi
    rcx = t100;

    // 0x14138a08a: imul rcx, r9
    rcx = t101;

    // 0x14138a08e: add rcx, rax
    rcx = t102;

    // 0x14138a091: mov r11, rcx
    r11 = v5045;

    // 0x14138a09e: mov rsi, r8
    rsi = v4499;

    // 0x14138a0a1: xor rsi, rdx
    rsi = t103;

    // 0x14138a0a4: imul rsi, rdx
    rsi = t104;

    // 0x14138a0a8: mov rcx, rsi
    rcx = v5066;

    // 0x14138a0ab: shr rcx, 0x3c
    rcx = t105;

    // 0x14138a0af: mov rax, rsi
    rax = v5066;

    // 0x14138a0b2: shr rax, 0x20
    rax = t106;

    // 0x14138a0b6: shr rax, cl
    rax = t107;

    // 0x14138a0b9: xor rax, rsi
    rax = t108;

    // 0x14138a0c6: mov r9, r8
    r9 = v4499;

    // 0x14138a0c9: xor r9, rdi
    r9 = t109;

    // 0x14138a0cc: imul r9, rdi
    r9 = t110;

    // 0x14138a0d0: mov rcx, r9
    rcx = v5113;

    // 0x14138a0d3: shr rcx, 0x3c
    rcx = t111;

    // 0x14138a0d7: mov rsi, r9
    rsi = v5113;

    // 0x14138a0da: shr rsi, 0x20
    rsi = t112;

    // 0x14138a0de: shr rsi, cl
    rsi = t113;

    // 0x14138a0e1: imul rax, rdx
    rax = t114;

    // 0x14138a0e5: xor rsi, r9
    rsi = t115;

    // 0x14138a0e8: imul rsi, rdi
    rsi = t116;

    // 0x14138a0ec: xor rsi, rax
    rsi = t117;

    // 0x14138a0f9: mov rdi, r8
    rdi = v4499;

    // 0x14138a0fc: xor rdi, rdx
    rdi = t118;

    // 0x14138a0ff: imul rdi, rdx
    rdi = t119;

    // 0x14138a103: mov rcx, rdi
    rcx = v5175;

    // 0x14138a106: shr rcx, 0x3c
    rcx = t120;

    // 0x14138a10a: mov r9, rdi
    r9 = v5175;

    // 0x14138a10d: shr r9, 0x20
    r9 = t121;

    // 0x14138a111: shr r9, cl
    r9 = t122;

    // 0x14138a11e: xor rcx, rsi
    rcx = t123;

    // 0x14138a121: mov r10, rcx
    r10 = v5206;

    // 0x14138a12b: xor r9, rdi
    r9 = t124;

    // 0x14138a12e: imul r9, rdx
    r9 = t125;

    // 0x14138a132: xor r9, rax
    r9 = t126;

    // 0x14138a13f: xor rcx, r9
    rcx = t127;

    // 0x14138a142: mov r9, rcx
    r9 = v5246;

    // 0x14138a156: mov rsi, r8
    rsi = v4499;

    // 0x14138a159: xor rsi, rdx
    rsi = t128;

    // 0x14138a15c: imul rsi, rdx
    rsi = t129;

    // 0x14138a160: mov rcx, rsi
    rcx = v5277;

    // 0x14138a163: shr rcx, 0x3c
    rcx = t130;

    // 0x14138a167: mov rdi, rsi
    rdi = v5277;

    // 0x14138a16a: shr rdi, 0x20
    rdi = t131;

    // 0x14138a16e: shr rdi, cl
    rdi = t132;

    // 0x14138a171: xor rdi, rsi
    rdi = t133;

    // 0x14138a174: imul rdi, rdx
    rdi = t134;

    // 0x14138a178: xor rdi, rax
    rdi = t135;

    // 0x14138a185: xor rcx, rdi
    rcx = t136;

    // 0x14138a188: mov rsi, rcx
    rsi = v5326;

    // 0x14138a192: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2840;

    // 0x14138a1a5: sub r12, r11
    r12 = t137;

    // 0x14138a1af: imul r12, rcx
    r12 = v5359;

    // 0x14138a1b3: mov rcx, r9
    rcx = v5253;

    // 0x14138a1b6: or rcx, r10
    rcx = t138;

    // 0x14138a1b9: or rcx, rsi
    rcx = t139;

    // 0x14138a1c1: sete cl
    rcx = t140;

    // 0x14138a1c4: and ecx, edx
    rcx = t141;

    // 0x14138a1c6: mov r9, rcx
    r9 = v5405;

    // 0x14138a1d3: xor r8, rdx
    r8 = t142;

    // 0x14138a1d6: imul r8, rdx
    r8 = t143;

    // 0x14138a1da: mov rcx, r8
    rcx = v5423;

    // 0x14138a1dd: shr rcx, 0x3c
    rcx = t144;

    // 0x14138a1e1: mov rsi, r8
    rsi = v5423;

    // 0x14138a1e4: shr rsi, 0x20
    rsi = t145;

    // 0x14138a1e8: shr rsi, cl
    rsi = t146;

    // 0x14138a1eb: xor rsi, r8
    rsi = t147;

    // 0x14138a1ee: imul rsi, rdx
    rsi = t148;

    // 0x14138a1f2: xor rsi, rax
    rsi = t149;

    // 0x14138a1fc: mov rax, rsi
    rax = v5463;

    // 0x14138a1ff: sub rax, r11
    rax = t150;

    // 0x14138a209: sub rax, r12
    rax = t151;

    // 0x14138a216: add r15, rax
    r15 = t152;

    // 0x14138a223: mov r14, qword ptr [rbp - 0x50]
    r14 = v4460;

    // 0x14138a227: mov rdx, r14
    rdx = v5522;

    // 0x14138a22a: xor rdx, rsi
    rdx = t153;

    // 0x14138a22d: imul rdx, rsi
    rdx = t154;

    // 0x14138a231: mov rcx, rdx
    rcx = v5533;

    // 0x14138a234: shr rcx, 0x3c
    rcx = t155;

    // 0x14138a238: mov rax, rdx
    rax = v5533;

    // 0x14138a23b: shr rax, 0x20
    rax = t156;

    // 0x14138a23f: shr rax, cl
    rax = t157;

    // 0x14138a242: xor rax, rdx
    rax = t158;

    // 0x14138a24f: mov rbx, r14
    rbx = v5522;

    // 0x14138a252: xor rbx, r8
    rbx = t159;

    // 0x14138a255: imul rbx, r8
    rbx = t160;

    // 0x14138a259: mov rcx, rbx
    rcx = v5580;

    // 0x14138a25c: shr rcx, 0x3c
    rcx = t161;

    // 0x14138a260: mov rdi, rbx
    rdi = v5580;

    // 0x14138a263: shr rdi, 0x20
    rdi = t162;

    // 0x14138a267: shr rdi, cl
    rdi = t163;

    // 0x14138a26a: imul rax, rsi
    rax = t164;

    // 0x14138a26e: xor rdi, rbx
    rdi = t165;

    // 0x14138a271: imul rdi, r8
    rdi = t166;

    // 0x14138a275: xor rax, rdi
    rax = t167;

    // 0x14138a282: mov r8, r14
    r8 = v5522;

    // 0x14138a285: xor r8, rsi
    r8 = t168;

    // 0x14138a288: imul r8, rsi
    r8 = t169;

    // 0x14138a28c: mov rcx, r8
    rcx = v5642;

    // 0x14138a28f: shr rcx, 0x3c
    rcx = t170;

    // 0x14138a293: mov rbx, r8
    rbx = v5642;

    // 0x14138a296: shr rbx, 0x20
    rbx = t171;

    // 0x14138a29a: shr rbx, cl
    rbx = t172;

    // 0x14138a2a7: xor rcx, rax
    rcx = t173;

    // 0x14138a2aa: xor rbx, r8
    rbx = t174;

    // 0x14138a2ad: imul rbx, rsi
    rbx = t175;

    // 0x14138a2b1: xor rbx, rdi
    rbx = t176;

    // 0x14138a2be: xor r8, rbx
    r8 = t177;

    // 0x14138a2c1: or r8, rcx
    r8 = t178;

    // 0x14138a2ce: mov rsi, r14
    rsi = v5522;

    // 0x14138a2d1: xor rsi, rax
    rsi = t179;

    // 0x14138a2d4: imul rsi, rax
    rsi = t180;

    // 0x14138a2d8: mov rcx, rsi
    rcx = v5725;

    // 0x14138a2db: shr rcx, 0x3c
    rcx = t181;

    // 0x14138a2df: mov rbx, rsi
    rbx = v5725;

    // 0x14138a2e2: shr rbx, 0x20
    rbx = t182;

    // 0x14138a2e6: shr rbx, cl
    rbx = t183;

    // 0x14138a2e9: xor rbx, rsi
    rbx = t184;

    // 0x14138a2ec: imul rbx, rax
    rbx = t185;

    // 0x14138a2f0: xor rbx, rdi
    rbx = t186;

    // 0x14138a2fd: xor rcx, rbx
    rcx = t187;

    // 0x14138a300: mov rbx, r9
    rbx = v5412;

    // 0x14138a30a: imul r15, r9
    r15 = t188;

    // 0x14138a30e: mov rax, r13
    rax = v4363;

    // 0x14138a319: mov r10, qword ptr [rbp - 0x40]
    r10 = v2965;

    // 0x14138a320: lea rsi, [r12 + r15]
    rsi = t189;

    // 0x14138a324: add rsi, r11
    rsi = t190;

    // 0x14138a331: sub r9, rsi
    r9 = t191;

    // 0x14138a33c: imul r9, rax
    r9 = v5834;

    // 0x14138a342: or rcx, r8
    rcx = t192;

    // 0x14138a34f: mov rax, qword ptr [rbp - 0x20]
    rax = v3538;

    // 0x14138a368: mov rax, qword ptr [rbp - 0x38]
    rax = v3598;

    // 0x14138a381: mov rax, qword ptr [rbp - 0x30]
    rax = v3658;

    // 0x14138a397: mov rax, qword ptr [rbp - 0x138]
    rax = v3718;

    // 0x14138a3a6: sete dl
    rdx = t193;

    // 0x14138a3a9: mov r8, rdx
    r8 = v5941;

    // 0x14138a3b6: mov rdx, r14
    rdx = v5522;

    // 0x14138a3b9: xor rdx, r11
    rdx = t194;

    // 0x14138a3bc: imul rdx, r11
    rdx = t195;

    // 0x14138a3c0: mov rcx, rdx
    rcx = v5956;

    // 0x14138a3c3: shr rcx, 0x3c
    rcx = t196;

    // 0x14138a3c7: mov rax, rdx
    rax = v5956;

    // 0x14138a3ca: shr rax, 0x20
    rax = t197;

    // 0x14138a3ce: shr rax, cl
    rax = t198;

    // 0x14138a3db: mov r13, qword ptr [rbp - 0x140]
    r13 = v3778;

    // 0x14138a3e6: and r8d, r10d
    r8 = t199;

    // 0x14138a3e9: xor rax, rdx
    rax = t200;

    // 0x14138a3ec: imul rax, r11
    rax = t201;

    // 0x14138a3f0: xor rax, rdi
    rax = t202;

    // 0x14138a3f3: sub rax, qword ptr [rbp - 0x88]
    rax = t203;

    // 0x14138a3fa: sub rax, r12
    rax = t204;

    // 0x14138a3fd: sub rax, r15
    rax = t205;

    // 0x14138a400: sub rax, r9
    rax = t206;

    // 0x14138a40d: add rcx, rax
    rcx = t207;

    // 0x14138a410: add rsi, qword ptr [rbp - 0x68]
    rsi = t208;

    // 0x14138a414: add rsi, r9
    rsi = t209;

    // 0x14138a421: add rax, rsi
    rax = t210;

    // 0x14138a428: imul rcx, r8
    rcx = t211;

    // 0x14138a42c: add rax, rcx
    rax = t212;

    // 0x14138a433: mov rax, qword ptr [rbp - 0x10]
    rax = v5367;

    // 0x14138a437: or rax, rbx
    rax = t213;

    // 0x14138a43a: mov rcx, rax
    rcx = v6121;

    // 0x14138a43d: mov rbx, rax
    rbx = v6121;

    // 0x14138a444: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4434;

    // 0x14138a44b: imul rcx, rsi
    rcx = t214;

    // 0x14138a459: imul rax, rcx
    rax = t215;

    // 0x14138a467: imul rdx, rcx
    rdx = t216;

    // 0x14138a46b: add rax, rsi
    rax = t217;

    // 0x14138a46e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4486;

    // 0x14138a472: sub rcx, rsi
    rcx = t218;

    // 0x14138a483: add rcx, rsi
    rcx = t219;

    // 0x14138a490: add rsi, rcx
    rsi = t220;

    // 0x14138a493: add rsi, rdx
    rsi = t221;

    // 0x14138a496: mov rcx, r8
    rcx = v5992;

    // 0x14138a499: or rcx, qword ptr [rbp - 0x28]
    rcx = t222;

    // 0x14138a49d: imul rsi, rcx
    rsi = t223;

    // 0x14138a4a1: add rsi, rax
    rsi = t224;

    // 0x14138a4a4: mov rax, qword ptr [rbp - 0xa8]
    rax = v5326;

    // 0x14138a4ab: or rax, qword ptr [rbp - 0xb0]
    rax = t225;

    // 0x14138a4b2: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4447;

    // 0x14138a4b6: sub rdi, r13
    rdi = v6244;

    // 0x14138a4b9: mov r12b, byte ptr [rbp - 2]
    r12 = t226;

    // 0x14138a4bd: mov edx, r12d
    rdx = t227;

    // 0x14138a4c4: or dl, r10b
    rdx = t228;

    // 0x14138a4c7: or rax, qword ptr [rbp - 0xb8]
    rax = t229;

    // 0x14138a4d8: mov r8, qword ptr [rbp - 0x150]
    r8 = v3838;

    // 0x14138a4ed: mov r9, qword ptr [rbp - 0x148]
    r9 = v3900;

    // 0x14138a4f8: setne r9b
    r9 = t230;

    // 0x14138a4fc: or r9b, r10b
    r9 = t230;

    // 0x14138a4ff: and r9b, dl
    r9 = t231;

    // 0x14138a502: movzx r11d, r9b
    r11 = t232;

    // 0x14138a506: or r11, rcx
    r11 = t233;

    // 0x14138a509: mov rdx, rdi
    rdx = v6246;

    // 0x14138a50c: imul rdx, r11
    rdx = t234;

    // 0x14138a510: add rdx, r13
    rdx = v6316;

    // 0x14138a517: sub r14, r8
    r14 = v5522;

    // 0x14138a51a: imul r14, r11
    r14 = t235;

    // 0x14138a51e: add r14, r8
    r14 = v6347;

    // 0x14138a525: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4473;

    // 0x14138a529: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5928;

    // 0x14138a52d: sub rdi, rdx
    rdi = v6370;

    // 0x14138a530: imul rdi, r11
    rdi = t236;

    // 0x14138a534: add rdi, rdx
    rdi = v6382;

    // 0x14138a54d: imul r14, r11
    r14 = t237;

    // 0x14138a551: add r14, qword ptr [rbp - 0x70]
    r14 = t238;

    // 0x14138a555: mov r13, qword ptr [rbp - 0x100]
    r13 = v4527;

    // 0x14138a55c: mov r8d, r13d
    r8 = t239;

    // 0x14138a55f: mov r9, qword ptr [rbp - 0x168]
    r9 = v2967;

    // 0x14138a566: sub r8, r9
    r8 = v6433;

    // 0x14138a569: imul r8, rbx
    r8 = t240;

    // 0x14138a56d: add r8, r9
    r8 = v6445;

    // 0x14138a570: mov rbx, qword ptr [rbp - 0x160]
    rbx = v3395;

    // 0x14138a577: sub rbx, r8
    rbx = t241;

    // 0x14138a57a: imul rbx, rcx
    rbx = t242;

    // 0x14138a57e: add rbx, r8
    rbx = t243;

    // 0x14138a581: mov r9, qword ptr [rbp - 0x110]
    r9 = v4501;

    // 0x14138a588: sub r9, rax
    r9 = v6479;

    // 0x14138a58b: imul r9, r11
    r9 = t244;

    // 0x14138a58f: add r9, rax
    r9 = v6489;

    // 0x14138a592: mov rax, qword ptr [rbp - 0xd0]
    rax = v4912;

    // 0x14138a599: or rax, qword ptr [rbp - 0xe8]
    rax = t245;

    // 0x14138a5a0: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4514;

    // 0x14138a5a7: mov r10, qword ptr [rbp - 0x118]
    r10 = v4553;

    // 0x14138a5ae: sub rdi, r10
    rdi = t246;

    // 0x14138a5b1: mov r15b, byte ptr [rbp - 3]
    r15 = t247;

    // 0x14138a5b5: mov edx, r12d
    rdx = t248;

    // 0x14138a5b8: or dl, r15b
    rdx = t249;

    // 0x14138a5bb: or rax, qword ptr [rbp - 0xf0]
    rax = t250;

    // 0x14138a5cc: mov r8, qword ptr [rbp - 0x158]
    r8 = v4000;

    // 0x14138a5d7: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2673;

    // 0x14138a5de: mov r12, qword ptr [rbp - 0x20]
    r12 = v6100;

    // 0x14138a5e9: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6320;

    // 0x14138a5f1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6351;

    // 0x14138a5f9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6386;

    // 0x14138a619: mov r9, r8
    r9 = v6547;

    // 0x14138a61c: setne sil
    rsi = t251;

    // 0x14138a620: or sil, r15b
    rsi = t251;

    // 0x14138a623: and sil, dl
    rsi = t252;

    // 0x14138a626: mov r8, qword ptr [rbp - 0x10]
    r8 = v6121;

    // 0x14138a62a: or rcx, r8
    rcx = t253;

    // 0x14138a62d: movzx esi, sil
    rsi = t254;

    // 0x14138a631: or rcx, rsi
    rcx = t255;

    // 0x14138a634: imul rcx, rdi
    rcx = t256;

    // 0x14138a638: add rcx, r10
    rcx = t257;

    // 0x14138a642: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4652;

    // 0x14138a649: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5894;

    // 0x14138a650: sub rcx, rsi
    rcx = v6706;

    // 0x14138a653: imul rcx, r11
    rcx = t258;

    // 0x14138a657: add rcx, rsi
    rcx = v6718;

    // 0x14138a661: mov rcx, r13
    rcx = v6430;

    // 0x14138a664: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5877;

    // 0x14138a66b: sub rcx, rsi
    rcx = v6741;

    // 0x14138a66e: imul rcx, r11
    rcx = t259;

    // 0x14138a672: add rcx, rsi
    rcx = v6753;

    // 0x14138a67c: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4540;

    // 0x14138a683: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5911;

    // 0x14138a687: sub rcx, rsi
    rcx = v6776;

    // 0x14138a68a: imul rcx, r11
    rcx = t260;

    // 0x14138a68e: add rcx, rsi
    rcx = v6788;

    // 0x14138a6a2: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2807;

    // 0x14138a6c6: mov rdi, r8
    rdi = v6663;

    // 0x14138a6c9: imul rdx, r8
    rdx = t261;

    // 0x14138a6cd: add rax, rdx
    rax = t262;

    // 0x14138a6e4: mov r8, qword ptr [rbp - 0x60]
    r8 = v4486;

    // 0x14138a6e8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4421;

    // 0x14138a6f2: mov rsi, rcx
    rsi = v6888;

    // 0x14138a6f5: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4330;

    // 0x14138a6fc: sub rax, rdx
    rax = t263;

    // 0x14138a709: add rcx, rax
    rcx = t264;

    // 0x14138a70c: imul rcx, rdi
    rcx = t265;

    // 0x14138a710: add rdx, rsi
    rdx = t266;

    // 0x14138a713: add rdx, rcx
    rdx = t267;

    // 0x14138a720: lea rcx, [rax + rdx]
    rcx = t268;

    // 0x14138a724: add rcx, 0x41ab2
    rcx = t269;

    // 0x14138a73c: add rcx, qword ptr [rbp - 0xc0]
    rcx = t270;

    // 0x14138a743: imul rcx, qword ptr [rbp - 0x98]
    rcx = t271;

    // 0x14138a74e: add rsi, rcx
    rsi = t272;

    // 0x14138a758: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4979;

    // 0x14138a75f: or rsi, qword ptr [rbp - 0x128]
    rsi = t273;

    // 0x14138a770: imul rax, rsi
    rax = t274;

    // 0x14138a77e: imul rsi, rcx
    rsi = t275;

    // 0x14138a78c: add rcx, rsi
    rcx = t276;

    // 0x14138a78f: imul rcx, rdi
    rcx = t277;

    // 0x14138a793: sub rsi, rcx
    rsi = t278;

    // 0x14138a7a0: add rdx, rsi
    rdx = t279;

    // 0x14138a7a3: imul rdx, qword ptr [rbp - 0x28]
    rdx = v7055;

    // 0x14138a7a8: sub rsi, rdx
    rsi = t280;

    // 0x14138a7ab: mov r10, rsi
    r10 = v7067;

    // 0x14138a7b8: add rsi, r10
    rsi = t281;

    // 0x14138a7bb: imul rsi, qword ptr [rbp - 0x40]
    rsi = t282;

    // 0x14138a7c0: add rax, r8
    rax = t283;

    // 0x14138a7c3: add rax, rcx
    rax = t284;

    // 0x14138a7c6: add rax, rdx
    rax = t285;

    // 0x14138a7c9: add rax, rsi
    rax = t286;

    // 0x14138a7d6: add rcx, rax
    rcx = t287;

    // 0x14138a7d9: add rcx, qword ptr [rbp - 0x20]
    rcx = t288;

    // 0x14138a7dd: mov r12, r9
    r12 = v6645;

    // 0x14138a7e7: pop rbp
    rbp = v2057;

    // 0x14041d0c3: mov rsp, r12
    rsp = v7141;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6227;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6573;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6586;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6599;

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
    rax = v6471;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6493;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6687;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6722;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6757;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6792;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041d0d3: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t289;
    *(uint8_t*)0x7fff001fee4e = t290;
    *(uint8_t*)0x7fff001fee4d = t291;
    *(uint8_t*)0x7fff001fee4c = t292;
    *(uint8_t*)0x7fff001fee4b = t293;
    *(uint8_t*)0x7fff001fee4a = t294;
    *(uint8_t*)0x7fff001fee49 = t295;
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
    *(uint8_t*)0x7fff001fee77 = t296;
    *(uint8_t*)0x7fff001fee76 = t297;
    *(uint8_t*)0x7fff001fee75 = t298;
    *(uint8_t*)0x7fff001fee74 = t299;
    *(uint8_t*)0x7fff001fee73 = t300;
    *(uint8_t*)0x7fff001fee72 = t301;
    *(uint8_t*)0x7fff001fee71 = t302;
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
    *(uint8_t*)0x7fff001fee97 = t303;
    *(uint8_t*)0x7fff001fee96 = t304;
    *(uint8_t*)0x7fff001fee95 = t305;
    *(uint8_t*)0x7fff001fee94 = t306;
    *(uint8_t*)0x7fff001fee93 = t307;
    *(uint8_t*)0x7fff001fee92 = t308;
    *(uint8_t*)0x7fff001fee91 = t309;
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
    *(uint8_t*)0x7fff001feecf = t310;
    *(uint8_t*)0x7fff001feece = t311;
    *(uint8_t*)0x7fff001feecd = t312;
    *(uint8_t*)0x7fff001feecc = t313;
    *(uint8_t*)0x7fff001feecb = t314;
    *(uint8_t*)0x7fff001feeca = t315;
    *(uint8_t*)0x7fff001feec9 = t316;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t317;
    *(uint8_t*)0x7fff001fee26 = t318;
    *(uint8_t*)0x7fff001fee25 = t319;
    *(uint8_t*)0x7fff001fee24 = t320;
    *(uint8_t*)0x7fff001fee23 = t321;
    *(uint8_t*)0x7fff001fee22 = t322;
    *(uint8_t*)0x7fff001fee21 = t323;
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
    *(uint8_t*)0x7fff001fef2f = t324;
    *(uint8_t*)0x7fff001fef2e = t325;
    *(uint8_t*)0x7fff001fef2d = t326;
    *(uint8_t*)0x7fff001fef2c = t327;
    *(uint8_t*)0x7fff001fef2b = t328;
    *(uint8_t*)0x7fff001fef2a = t329;
    *(uint8_t*)0x7fff001fef29 = t330;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t331;
    *(uint8_t*)0x7fff001fef3e = t332;
    *(uint8_t*)0x7fff001fef3d = t333;
    *(uint8_t*)0x7fff001fef3c = t334;
    *(uint8_t*)0x7fff001fef3b = t335;
    *(uint8_t*)0x7fff001fef3a = t336;
    *(uint8_t*)0x7fff001fef39 = t337;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t338;
    *(uint8_t*)0x7fff001fef46 = t339;
    *(uint8_t*)0x7fff001fef45 = t340;
    *(uint8_t*)0x7fff001fef44 = t341;
    *(uint8_t*)0x7fff001fef43 = t342;
    *(uint8_t*)0x7fff001fef42 = t343;
    *(uint8_t*)0x7fff001fef41 = t344;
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
    *(uint8_t*)0x7fff001fef67 = t345;
    *(uint8_t*)0x7fff001fef66 = t346;
    *(uint8_t*)0x7fff001fef65 = t347;
    *(uint8_t*)0x7fff001fef64 = t348;
    *(uint8_t*)0x7fff001fef63 = t349;
    *(uint8_t*)0x7fff001fef62 = t350;
    *(uint8_t*)0x7fff001fef61 = t351;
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
    *(uint8_t*)0x7fff001fef97 = t352;
    *(uint8_t*)0x7fff001fef96 = t353;
    *(uint8_t*)0x7fff001fef95 = t354;
    *(uint8_t*)0x7fff001fef94 = t355;
    *(uint8_t*)0x7fff001fef93 = t356;
    *(uint8_t*)0x7fff001fef92 = t357;
    *(uint8_t*)0x7fff001fef91 = t358;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t359;
    *(uint8_t*)0x7fff001fef9e = t360;
    *(uint8_t*)0x7fff001fef9d = t361;
    *(uint8_t*)0x7fff001fef9c = t362;
    *(uint8_t*)0x7fff001fef9b = t363;
    *(uint8_t*)0x7fff001fef9a = t364;
    *(uint8_t*)0x7fff001fef99 = t365;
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
    *(uint8_t*)0x7fff001fefb7 = t366;
    *(uint8_t*)0x7fff001fefb6 = t367;
    *(uint8_t*)0x7fff001fefb5 = t368;
    *(uint8_t*)0x7fff001fefb4 = t369;
    *(uint8_t*)0x7fff001fefb3 = t370;
    *(uint8_t*)0x7fff001fefb2 = t371;
    *(uint8_t*)0x7fff001fefb1 = t372;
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

    // 0x1404251ef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141656a40: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141656a4e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141656a63: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141389928: push rbp
    *(uint8_t*)0x7fff001fee37 = t345;
    *(uint8_t*)0x7fff001fee36 = t346;
    *(uint8_t*)0x7fff001fee35 = t347;
    *(uint8_t*)0x7fff001fee34 = t348;
    *(uint8_t*)0x7fff001fee33 = t349;
    *(uint8_t*)0x7fff001fee32 = t350;
    *(uint8_t*)0x7fff001fee31 = t351;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14138994d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x5bf10a15c1f35dc7;

    // 0x141389950: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141389960: cmp r9, rax
    *(bytes<0>*)<sym> = 0x5bf10a15c1f35dc8;

    // 0x141389969: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2840;

    // 0x141389984: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x14138998c: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x7f;
    *(uint8_t*)0x7fff001fedc6 = 0x2c;
    *(uint8_t*)0x7fff001fedc5 = 0x84;
    *(uint8_t*)0x7fff001fedc4 = 0xc0;
    *(uint8_t*)0x7fff001fedc3 = 0x6d;
    *(uint8_t*)0x7fff001fedc2 = 0x3f;
    *(uint8_t*)0x7fff001fedc1 = 0x30;
    *(uint64_t*)0x7fff001fedc0 = v2877;

    // 0x1413899ab: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2920;

    // 0x1413899be: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0xea;
    *(uint8_t*)0x7fff001fedee = 0x4a;
    *(uint8_t*)0x7fff001feded = 0x8;
    *(uint8_t*)0x7fff001fedec = 0x14;
    *(uint8_t*)0x7fff001fedeb = 0x2b;
    *(uint8_t*)0x7fff001fedea = 0x11;
    *(uint8_t*)0x7fff001fede9 = 0xf3;
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x1413899c2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1ee1e501615070f4;

    // 0x141389a05: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v2967;

    // 0x141389a8d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3202;

    // 0x141389acf: cmp r9, r10
    *(bytes<0>*)<sym> = v3078;

    // 0x141389ad6: cmp r14, r10
    *(bytes<0>*)<sym> = v3237;

    // 0x141389af4: cmp r8, r15
    *(bytes<0>*)<sym> = v3255;

    // 0x141389afc: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141389b0e: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xfe;
    *(uint8_t*)0x7fff001fecd6 = 0x35;
    *(uint8_t*)0x7fff001fecd5 = 0x73;
    *(uint8_t*)0x7fff001fecd4 = 0x3f;
    *(uint8_t*)0x7fff001fecd3 = 0x51;
    *(uint8_t*)0x7fff001fecd2 = 0xdf;
    *(uint8_t*)0x7fff001fecd1 = 0x71;
    *(uint64_t*)0x7fff001fecd0 = v3395;

    // 0x141389b35: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2965;

    // 0x141389b91: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3538;

    // 0x141389bbf: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3598;

    // 0x141389bed: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3658;

    // 0x141389c1b: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0xf8;
    *(uint8_t*)0x7fff001fecfe = 0x67;
    *(uint8_t*)0x7fff001fecfd = 0x18;
    *(uint8_t*)0x7fff001fecfc = 0x85;
    *(uint8_t*)0x7fff001fecfb = 0xd2;
    *(uint8_t*)0x7fff001fecfa = 0x5c;
    *(uint8_t*)0x7fff001fecf9 = 0xc7;
    *(uint64_t*)0x7fff001fecf8 = v3718;

    // 0x141389c4c: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0xc7;
    *(uint8_t*)0x7fff001fecf6 = 0x58;
    *(uint8_t*)0x7fff001fecf5 = 0x53;
    *(uint8_t*)0x7fff001fecf4 = 0x29;
    *(uint8_t*)0x7fff001fecf3 = 0x9;
    *(uint8_t*)0x7fff001fecf2 = 0x8d;
    *(uint8_t*)0x7fff001fecf1 = 0x5d;
    *(uint64_t*)0x7fff001fecf0 = v3778;

    // 0x141389c7d: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x4e;
    *(uint8_t*)0x7fff001fece6 = 0xdb;
    *(uint8_t*)0x7fff001fece5 = 0x4d;
    *(uint8_t*)0x7fff001fece4 = 0x3b;
    *(uint8_t*)0x7fff001fece3 = 0xd4;
    *(uint8_t*)0x7fff001fece2 = 0xd;
    *(uint8_t*)0x7fff001fece1 = 0x5c;
    *(uint64_t*)0x7fff001fece0 = v3838;

    // 0x141389cb1: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x30;
    *(uint8_t*)0x7fff001fecee = 0x6e;
    *(uint8_t*)0x7fff001feced = 0x1;
    *(uint8_t*)0x7fff001fecec = 0x21;
    *(uint8_t*)0x7fff001feceb = 0xc0;
    *(uint8_t*)0x7fff001fecea = 0x6f;
    *(uint8_t*)0x7fff001fece9 = 0xa7;
    *(uint64_t*)0x7fff001fece8 = v3900;

    // 0x141389d0c: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x5b;
    *(uint8_t*)0x7fff001fecde = 0xe1;
    *(uint8_t*)0x7fff001fecdd = 0xf8;
    *(uint8_t*)0x7fff001fecdc = 0xe2;
    *(uint8_t*)0x7fff001fecdb = 0x33;
    *(uint8_t*)0x7fff001fecda = 0xdf;
    *(uint8_t*)0x7fff001fecd9 = 0x1e;
    *(uint64_t*)0x7fff001fecd8 = v4000;

    // 0x141389e0c: cmp r14, rcx
    *(bytes<0>*)<sym> = t373;

    // 0x141389e17: and eax, ebx
    *(bytes<0>*)<sym> = t374;

    // 0x141389e2a: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x9e0e9e9b5bf7c823;

    // 0x141389e2d: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141389e3d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x9e0e9e9b5bf7c824;

    // 0x141389e82: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x57;
    *(uint8_t*)0x7fff001fedce = 0xa4;
    *(uint8_t*)0x7fff001fedcd = 0xc1;
    *(uint8_t*)0x7fff001fedcc = 0xfa;
    *(uint8_t*)0x7fff001fedcb = 0x18;
    *(uint8_t*)0x7fff001fedca = 0xb;
    *(uint8_t*)0x7fff001fedc9 = 0x9e;
    *(uint64_t*)0x7fff001fedc8 = v4421;

    // 0x141389e8b: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t375;
    *(uint8_t*)0x7fff001fed6e = t376;
    *(uint8_t*)0x7fff001fed6d = t377;
    *(uint8_t*)0x7fff001fed6c = t378;
    *(uint8_t*)0x7fff001fed6b = t379;
    *(uint8_t*)0x7fff001fed6a = t380;
    *(uint8_t*)0x7fff001fed69 = t381;
    *(uint64_t*)0x7fff001fed68 = v4434;

    // 0x141389e97: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4447;

    // 0x141389ea0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t382;
    *(uint8_t*)0x7fff001fede6 = t383;
    *(uint8_t*)0x7fff001fede5 = t384;
    *(uint8_t*)0x7fff001fede4 = t385;
    *(uint8_t*)0x7fff001fede3 = t386;
    *(uint8_t*)0x7fff001fede2 = t387;
    *(uint8_t*)0x7fff001fede1 = t388;
    *(uint64_t*)0x7fff001fede0 = v4460;

    // 0x141389eac: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t389;
    *(uint8_t*)0x7fff001fee1e = t390;
    *(uint8_t*)0x7fff001fee1d = t391;
    *(uint8_t*)0x7fff001fee1c = t392;
    *(uint8_t*)0x7fff001fee1b = t393;
    *(uint8_t*)0x7fff001fee1a = t394;
    *(uint8_t*)0x7fff001fee19 = t395;
    *(uint64_t*)0x7fff001fee18 = v4473;

    // 0x141389eb8: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v4486;

    // 0x141389ecc: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t396;
    *(uint8_t*)0x7fff001fed26 = t397;
    *(uint8_t*)0x7fff001fed25 = t398;
    *(uint8_t*)0x7fff001fed24 = t399;
    *(uint8_t*)0x7fff001fed23 = t400;
    *(uint8_t*)0x7fff001fed22 = t401;
    *(uint8_t*)0x7fff001fed21 = t402;
    *(uint64_t*)0x7fff001fed20 = v4501;

    // 0x141389edb: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t403;
    *(uint8_t*)0x7fff001fed16 = t404;
    *(uint8_t*)0x7fff001fed15 = t405;
    *(uint8_t*)0x7fff001fed14 = t406;
    *(uint8_t*)0x7fff001fed13 = t407;
    *(uint8_t*)0x7fff001fed12 = t408;
    *(uint8_t*)0x7fff001fed11 = t409;
    *(uint64_t*)0x7fff001fed10 = v4514;

    // 0x141389eea: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t410;
    *(uint8_t*)0x7fff001fed36 = t411;
    *(uint8_t*)0x7fff001fed35 = t412;
    *(uint8_t*)0x7fff001fed34 = t413;
    *(uint8_t*)0x7fff001fed33 = t414;
    *(uint8_t*)0x7fff001fed32 = t415;
    *(uint8_t*)0x7fff001fed31 = t416;
    *(uint64_t*)0x7fff001fed30 = v4527;

    // 0x141389ef9: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t417;
    *(uint8_t*)0x7fff001fed06 = t418;
    *(uint8_t*)0x7fff001fed05 = t419;
    *(uint8_t*)0x7fff001fed04 = t420;
    *(uint8_t*)0x7fff001fed03 = t421;
    *(uint8_t*)0x7fff001fed02 = t422;
    *(uint8_t*)0x7fff001fed01 = t423;
    *(uint64_t*)0x7fff001fed00 = v4540;

    // 0x141389f08: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x6e;
    *(uint8_t*)0x7fff001fed1e = 0xb6;
    *(uint8_t*)0x7fff001fed1d = 0xe6;
    *(uint8_t*)0x7fff001fed1c = 0x61;
    *(uint8_t*)0x7fff001fed1b = 0x9;
    *(uint8_t*)0x7fff001fed1a = 0x75;
    *(uint8_t*)0x7fff001fed19 = 0x9;
    *(uint64_t*)0x7fff001fed18 = v4553;

    // 0x141389f13: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001ff00f = 0xfe;
    *(uint8_t*)0x7fff001ff00e = 0x35;
    *(uint8_t*)0x7fff001ff00d = 0x73;
    *(uint8_t*)0x7fff001ff00c = 0x3f;
    *(uint8_t*)0x7fff001ff00b = 0x51;
    *(uint8_t*)0x7fff001ff00a = 0xdf;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v3458;

    // 0x141389f85: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t424;
    *(uint8_t*)0x7fff001fed46 = t425;
    *(uint8_t*)0x7fff001fed45 = t426;
    *(uint8_t*)0x7fff001fed44 = t427;
    *(uint8_t*)0x7fff001fed43 = t428;
    *(uint8_t*)0x7fff001fed42 = t429;
    *(uint8_t*)0x7fff001fed41 = t430;
    *(uint64_t*)0x7fff001fed40 = v4692;

    // 0x141389fa3: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t431;
    *(uint8_t*)0x7fff001fed4e = t432;
    *(uint8_t*)0x7fff001fed4d = t433;
    *(uint8_t*)0x7fff001fed4c = t434;
    *(uint8_t*)0x7fff001fed4b = t435;
    *(uint8_t*)0x7fff001fed4a = t436;
    *(uint8_t*)0x7fff001fed49 = t437;
    *(uint64_t*)0x7fff001fed48 = v4732;

    // 0x141389faf: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4752;

    // 0x141389fc0: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t438;
    *(uint8_t*)0x7fff001fed3e = t439;
    *(uint8_t*)0x7fff001fed3d = t440;
    *(uint8_t*)0x7fff001fed3c = t441;
    *(uint8_t*)0x7fff001fed3b = t442;
    *(uint8_t*)0x7fff001fed3a = t443;
    *(uint8_t*)0x7fff001fed39 = t444;
    *(uint64_t*)0x7fff001fed38 = v4330;

    // 0x141389fed: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t445;
    *(uint8_t*)0x7fff001fed56 = t446;
    *(uint8_t*)0x7fff001fed55 = t447;
    *(uint8_t*)0x7fff001fed54 = t448;
    *(uint8_t*)0x7fff001fed53 = t449;
    *(uint8_t*)0x7fff001fed52 = t450;
    *(uint8_t*)0x7fff001fed51 = t451;
    *(uint64_t*)0x7fff001fed50 = v4652;

    // 0x14138a022: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x14138a02e: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t452;
    *(uint8_t*)0x7fff001fed66 = t453;
    *(uint8_t*)0x7fff001fed65 = t454;
    *(uint8_t*)0x7fff001fed64 = t455;
    *(uint8_t*)0x7fff001fed63 = t456;
    *(uint8_t*)0x7fff001fed62 = t457;
    *(uint8_t*)0x7fff001fed61 = t458;
    *(uint64_t*)0x7fff001fed60 = v4912;

    // 0x14138a060: movzx ecx, bl
    *(bytes<0>*)<sym> = t459;
    *(bytes<0>*)<sym> = t460;

    // 0x14138a063: and r9d, ecx
    *(bytes<0>*)<sym> = t461;

    // 0x14138a066: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t462;
    *(uint8_t*)0x7fff001fed2e = t463;
    *(uint8_t*)0x7fff001fed2d = t464;
    *(uint8_t*)0x7fff001fed2c = t465;
    *(uint8_t*)0x7fff001fed2b = t466;
    *(uint8_t*)0x7fff001fed2a = t467;
    *(uint8_t*)0x7fff001fed29 = t468;
    *(uint64_t*)0x7fff001fed28 = v4979;

    // 0x14138a124: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t469;
    *(uint8_t*)0x7fff001fed86 = t470;
    *(uint8_t*)0x7fff001fed85 = t471;
    *(uint8_t*)0x7fff001fed84 = t472;
    *(uint8_t*)0x7fff001fed83 = t473;
    *(uint8_t*)0x7fff001fed82 = t474;
    *(uint8_t*)0x7fff001fed81 = t475;
    *(uint64_t*)0x7fff001fed80 = v5206;

    // 0x14138a145: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t476;
    *(uint8_t*)0x7fff001fed7e = t477;
    *(uint8_t*)0x7fff001fed7d = t478;
    *(uint8_t*)0x7fff001fed7c = t479;
    *(uint8_t*)0x7fff001fed7b = t480;
    *(uint8_t*)0x7fff001fed7a = t481;
    *(uint8_t*)0x7fff001fed79 = t482;
    *(uint64_t*)0x7fff001fed78 = v5246;

    // 0x14138a18b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t483;
    *(uint8_t*)0x7fff001fed8e = t484;
    *(uint8_t*)0x7fff001fed8d = t485;
    *(uint8_t*)0x7fff001fed8c = t486;
    *(uint8_t*)0x7fff001fed8b = t487;
    *(uint8_t*)0x7fff001fed8a = t488;
    *(uint8_t*)0x7fff001fed89 = t489;
    *(uint64_t*)0x7fff001fed88 = v5326;

    // 0x14138a1ab: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5367;

    // 0x14138a1c4: and ecx, edx
    *(bytes<0>*)<sym> = t490;

    // 0x14138a1f5: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t491;
    *(uint8_t*)0x7fff001fed76 = t492;
    *(uint8_t*)0x7fff001fed75 = t493;
    *(uint8_t*)0x7fff001fed74 = t494;
    *(uint8_t*)0x7fff001fed73 = t495;
    *(uint8_t*)0x7fff001fed72 = t496;
    *(uint8_t*)0x7fff001fed71 = t497;
    *(uint64_t*)0x7fff001fed70 = v5463;

    // 0x14138a202: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t498;
    *(uint8_t*)0x7fff001fedae = t499;
    *(uint8_t*)0x7fff001fedad = t500;
    *(uint8_t*)0x7fff001fedac = t501;
    *(uint8_t*)0x7fff001fedab = t502;
    *(uint8_t*)0x7fff001fedaa = t503;
    *(uint8_t*)0x7fff001feda9 = t504;
    *(uint64_t*)0x7fff001feda8 = v5053;

    // 0x14138a303: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t505;
    *(uint8_t*)0x7fff001fed9e = t506;
    *(uint8_t*)0x7fff001fed9d = t507;
    *(uint8_t*)0x7fff001fed9c = t508;
    *(uint8_t*)0x7fff001fed9b = t509;
    *(uint8_t*)0x7fff001fed9a = t510;
    *(uint8_t*)0x7fff001fed99 = t511;
    *(uint64_t*)0x7fff001fed98 = v5412;

    // 0x14138a316: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x10;

    // 0x14138a338: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5842;

    // 0x14138a357: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5877;

    // 0x14138a370: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5894;

    // 0x14138a389: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5911;

    // 0x14138a3a2: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5928;

    // 0x14138a3e6: and r8d, r10d
    *(bytes<0>*)<sym> = t512;

    // 0x14138a424: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t513;
    *(uint8_t*)0x7fff001fedf6 = t514;
    *(uint8_t*)0x7fff001fedf5 = t515;
    *(uint8_t*)0x7fff001fedf4 = t516;
    *(uint8_t*)0x7fff001fedf3 = t517;
    *(uint8_t*)0x7fff001fedf2 = t518;
    *(uint8_t*)0x7fff001fedf1 = t519;
    *(uint64_t*)0x7fff001fedf0 = v5992;

    // 0x14138a42f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t520;
    *(uint8_t*)0x7fff001fee16 = t521;
    *(uint8_t*)0x7fff001fee15 = t522;
    *(uint8_t*)0x7fff001fee14 = t523;
    *(uint8_t*)0x7fff001fee13 = t524;
    *(uint8_t*)0x7fff001fee12 = t525;
    *(uint8_t*)0x7fff001fee11 = t526;
    *(uint64_t*)0x7fff001fee10 = v6100;

    // 0x14138a440: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t527;
    *(uint8_t*)0x7fff001fee26 = t528;
    *(uint8_t*)0x7fff001fee25 = t529;
    *(uint8_t*)0x7fff001fee24 = t530;
    *(uint8_t*)0x7fff001fee23 = t531;
    *(uint8_t*)0x7fff001fee22 = t532;
    *(uint8_t*)0x7fff001fee21 = t533;
    *(uint64_t*)0x7fff001fee20 = v6121;

    // 0x14138a4bd: mov edx, r12d
    *(bytes<0>*)<sym> = t534;

    // 0x14138a502: movzx r11d, r9b
    *(bytes<0>*)<sym> = t535;
    *(bytes<0>*)<sym> = t536;

    // 0x14138a513: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t537;
    *(uint8_t*)0x7fff001fedde = t538;
    *(uint8_t*)0x7fff001feddd = t539;
    *(uint8_t*)0x7fff001feddc = t540;
    *(uint8_t*)0x7fff001feddb = t541;
    *(uint8_t*)0x7fff001fedda = t542;
    *(uint8_t*)0x7fff001fedd9 = t543;
    *(uint64_t*)0x7fff001fedd8 = v6320;

    // 0x14138a521: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t544;
    *(uint8_t*)0x7fff001fede6 = t545;
    *(uint8_t*)0x7fff001fede5 = t546;
    *(uint8_t*)0x7fff001fede4 = t547;
    *(uint8_t*)0x7fff001fede3 = t548;
    *(uint8_t*)0x7fff001fede2 = t549;
    *(uint8_t*)0x7fff001fede1 = t550;
    *(uint64_t*)0x7fff001fede0 = v6351;

    // 0x14138a537: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t551;
    *(uint8_t*)0x7fff001fee1e = t552;
    *(uint8_t*)0x7fff001fee1d = t553;
    *(uint8_t*)0x7fff001fee1c = t554;
    *(uint8_t*)0x7fff001fee1b = t555;
    *(uint8_t*)0x7fff001fee1a = t556;
    *(uint8_t*)0x7fff001fee19 = t557;
    *(uint64_t*)0x7fff001fee18 = v6386;

    // 0x14138a55c: mov r8d, r13d
    *(bytes<0>*)<sym> = t558;

    // 0x14138a5b5: mov edx, r12d
    *(bytes<0>*)<sym> = t534;

    // 0x14138a5e2: mov qword ptr [r8], r12
    *(uint8_t*)0x7fff001fee47 = t559;
    *(uint8_t*)0x7fff001fee46 = t560;
    *(uint8_t*)0x7fff001fee45 = t561;
    *(uint8_t*)0x7fff001fee44 = t562;
    *(uint8_t*)0x7fff001fee43 = t563;
    *(uint8_t*)0x7fff001fee42 = t564;
    *(uint8_t*)0x7fff001fee41 = t565;
    *(uint64_t*)0x7fff001fee40 = v6549;

    // 0x14138a5e5: mov qword ptr [r8 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t566;
    *(uint8_t*)0x7fff001fee4e = t567;
    *(uint8_t*)0x7fff001fee4d = t568;
    *(uint8_t*)0x7fff001fee4c = t569;
    *(uint8_t*)0x7fff001fee4b = t570;
    *(uint8_t*)0x7fff001fee4a = t571;
    *(uint8_t*)0x7fff001fee49 = t572;
    *(uint64_t*)0x7fff001fee48 = v6227;

    // 0x14138a5ed: mov qword ptr [r8 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t573;
    *(uint8_t*)0x7fff001fee8e = t574;
    *(uint8_t*)0x7fff001fee8d = t575;
    *(uint8_t*)0x7fff001fee8c = t576;
    *(uint8_t*)0x7fff001fee8b = t577;
    *(uint8_t*)0x7fff001fee8a = t578;
    *(uint8_t*)0x7fff001fee89 = t579;
    *(uint64_t*)0x7fff001fee88 = v6573;

    // 0x14138a5f5: mov qword ptr [r8 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t580;
    *(uint8_t*)0x7fff001fee96 = t581;
    *(uint8_t*)0x7fff001fee95 = t582;
    *(uint8_t*)0x7fff001fee94 = t583;
    *(uint8_t*)0x7fff001fee93 = t584;
    *(uint8_t*)0x7fff001fee92 = t585;
    *(uint8_t*)0x7fff001fee91 = t586;
    *(uint64_t*)0x7fff001fee90 = v6586;

    // 0x14138a5fd: mov qword ptr [r8 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t587;
    *(uint8_t*)0x7fff001feece = t588;
    *(uint8_t*)0x7fff001feecd = t589;
    *(uint8_t*)0x7fff001feecc = t590;
    *(uint8_t*)0x7fff001feecb = t591;
    *(uint8_t*)0x7fff001feeca = t592;
    *(uint8_t*)0x7fff001feec9 = t593;
    *(uint64_t*)0x7fff001feec8 = v6599;

    // 0x14138a604: mov qword ptr [r8 + 0xa8], r14
    *(uint8_t*)0x7fff001feeef = t594;
    *(uint8_t*)0x7fff001feeee = t595;
    *(uint8_t*)0x7fff001feeed = t596;
    *(uint8_t*)0x7fff001feeec = t597;
    *(uint8_t*)0x7fff001feeeb = t598;
    *(uint8_t*)0x7fff001feeea = t599;
    *(uint8_t*)0x7fff001feee9 = t600;
    *(uint64_t*)0x7fff001feee8 = v6422;

    // 0x14138a60b: mov qword ptr [r8 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t601;
    *(uint8_t*)0x7fff001fef36 = t602;
    *(uint8_t*)0x7fff001fef35 = t603;
    *(uint8_t*)0x7fff001fef34 = t604;
    *(uint8_t*)0x7fff001fef33 = t605;
    *(uint8_t*)0x7fff001fef32 = t606;
    *(uint8_t*)0x7fff001fef31 = t607;
    *(uint64_t*)0x7fff001fef30 = v6471;

    // 0x14138a612: mov qword ptr [r8 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t608;
    *(uint8_t*)0x7fff001fef3e = t609;
    *(uint8_t*)0x7fff001fef3d = t610;
    *(uint8_t*)0x7fff001fef3c = t611;
    *(uint8_t*)0x7fff001fef3b = t612;
    *(uint8_t*)0x7fff001fef3a = t613;
    *(uint8_t*)0x7fff001fef39 = t614;
    *(uint64_t*)0x7fff001fef38 = v6493;

    // 0x14138a62d: movzx esi, sil
    *(bytes<0>*)<sym> = t615;
    *(bytes<0>*)<sym> = t616;

    // 0x14138a63b: mov qword ptr [r9 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t617;
    *(uint8_t*)0x7fff001fef46 = t618;
    *(uint8_t*)0x7fff001fef45 = t619;
    *(uint8_t*)0x7fff001fef44 = t620;
    *(uint8_t*)0x7fff001fef43 = t621;
    *(uint8_t*)0x7fff001fef42 = t622;
    *(uint8_t*)0x7fff001fef41 = t623;
    *(uint64_t*)0x7fff001fef40 = v6687;

    // 0x14138a65a: mov qword ptr [r9 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t624;
    *(uint8_t*)0x7fff001fef66 = t625;
    *(uint8_t*)0x7fff001fef65 = t626;
    *(uint8_t*)0x7fff001fef64 = t627;
    *(uint8_t*)0x7fff001fef63 = t628;
    *(uint8_t*)0x7fff001fef62 = t629;
    *(uint8_t*)0x7fff001fef61 = t630;
    *(uint64_t*)0x7fff001fef60 = v6722;

    // 0x14138a675: mov qword ptr [r9 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t631;
    *(uint8_t*)0x7fff001fef96 = t632;
    *(uint8_t*)0x7fff001fef95 = t633;
    *(uint8_t*)0x7fff001fef94 = t634;
    *(uint8_t*)0x7fff001fef93 = t635;
    *(uint8_t*)0x7fff001fef92 = t636;
    *(uint8_t*)0x7fff001fef91 = t637;
    *(uint64_t*)0x7fff001fef90 = v6757;

    // 0x14138a691: mov qword ptr [r9 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t638;
    *(uint8_t*)0x7fff001fef9e = t639;
    *(uint8_t*)0x7fff001fef9d = t640;
    *(uint8_t*)0x7fff001fef9c = t641;
    *(uint8_t*)0x7fff001fef9b = t642;
    *(uint8_t*)0x7fff001fef9a = t643;
    *(uint8_t*)0x7fff001fef99 = t644;
    *(uint64_t*)0x7fff001fef98 = v6792;

    // 0x14138a6d0: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t645;
    *(uint8_t*)0x7fff001fefde = t646;
    *(uint8_t*)0x7fff001fefdd = t647;
    *(uint8_t*)0x7fff001fefdc = t648;
    *(uint8_t*)0x7fff001fefdb = t649;
    *(uint8_t*)0x7fff001fefda = t650;
    *(uint8_t*)0x7fff001fefd9 = t651;
    *(uint64_t*)0x7fff001fefd8 = v6856;

    // 0x14138a72b: mov qword ptr [r9 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t652;
    *(uint8_t*)0x7fff001fefe6 = t653;
    *(uint8_t*)0x7fff001fefe5 = t654;
    *(uint8_t*)0x7fff001fefe4 = t655;
    *(uint8_t*)0x7fff001fefe3 = t656;
    *(uint8_t*)0x7fff001fefe2 = t657;
    *(uint8_t*)0x7fff001fefe1 = t658;
    *(uint64_t*)0x7fff001fefe0 = v6950;

    // 0x14138a751: mov qword ptr [r9 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = t659;
    *(uint8_t*)0x7fff001fefee = t660;
    *(uint8_t*)0x7fff001fefed = t661;
    *(uint8_t*)0x7fff001fefec = t662;
    *(uint8_t*)0x7fff001fefeb = t663;
    *(uint8_t*)0x7fff001fefea = t664;
    *(uint8_t*)0x7fff001fefe9 = t665;
    *(uint64_t*)0x7fff001fefe8 = v6991;

    // 0x14041d0c6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xd0;
    *(uint64_t*)0x7fff001fee38 = 0x14041d0cb;

    // 0x14041d0d3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xd0;
    *(uint64_t*)0x7fff001feff8 = 0x14041d0d7;

    // 0xfe35733f51df717f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t666;
    *(uint8_t*)0xfe35733f51df717f = t666;

    // 0xfe35733f51df7181: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t667;
    *(uint8_t*)0xfe35733f51df717f = t667;

    // 0xfe35733f51df7183: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t668;
    *(uint8_t*)0xfe35733f51df717f = t668;

    // 0xfe35733f51df7185: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t669;
    *(uint8_t*)0xfe35733f51df717f = t669;

    // 0xfe35733f51df7187: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t670;
    *(uint8_t*)0xfe35733f51df717f = t670;

    // 0xfe35733f51df7189: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t671;
    *(uint8_t*)0xfe35733f51df717f = t671;

    // 0xfe35733f51df718b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t672;
    *(uint8_t*)0xfe35733f51df717f = t672;

    // 0xfe35733f51df718d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t673;
    *(uint8_t*)0xfe35733f51df717f = t673;

    // 0xfe35733f51df718f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t674;
    *(uint8_t*)0xfe35733f51df717f = t674;

    // 0xfe35733f51df7191: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t675;
    *(uint8_t*)0xfe35733f51df717f = t675;

    // 0xfe35733f51df7193: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t676;
    *(uint8_t*)0xfe35733f51df717f = t676;

    // 0xfe35733f51df7195: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t677;
    *(uint8_t*)0xfe35733f51df717f = t677;

    // 0xfe35733f51df7197: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t678;
    *(uint8_t*)0xfe35733f51df717f = t678;

    // 0xfe35733f51df7199: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t679;
    *(uint8_t*)0xfe35733f51df717f = t679;

    // 0xfe35733f51df719b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t680;
    *(uint8_t*)0xfe35733f51df717f = t680;

    // 0xfe35733f51df719d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t681;
    *(uint8_t*)0xfe35733f51df717f = t681;

    // 0xfe35733f51df719f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t682;
    *(uint8_t*)0xfe35733f51df717f = t682;

    // 0xfe35733f51df71a1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t683;
    *(uint8_t*)0xfe35733f51df717f = t683;

    // 0xfe35733f51df71a3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t684;
    *(uint8_t*)0xfe35733f51df717f = t684;

    // 0xfe35733f51df71a5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t685;
    *(uint8_t*)0xfe35733f51df717f = t685;

    // 0xfe35733f51df71a7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t686;
    *(uint8_t*)0xfe35733f51df717f = t686;

    // 0xfe35733f51df71a9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t687;
    *(uint8_t*)0xfe35733f51df717f = t687;

    // 0xfe35733f51df71ab: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t688;
    *(uint8_t*)0xfe35733f51df717f = t688;

    // 0xfe35733f51df71ad: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t689;
    *(uint8_t*)0xfe35733f51df717f = t689;

    // 0xfe35733f51df71af: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t690;
    *(uint8_t*)0xfe35733f51df717f = t690;

    // 0xfe35733f51df71b1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t691;
    *(uint8_t*)0xfe35733f51df717f = t691;

    // 0xfe35733f51df71b3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t692;
    *(uint8_t*)0xfe35733f51df717f = t692;

    // 0xfe35733f51df71b5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t693;
    *(uint8_t*)0xfe35733f51df717f = t693;

    // 0xfe35733f51df71b7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t694;
    *(uint8_t*)0xfe35733f51df717f = t694;

    // 0xfe35733f51df71b9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t695;
    *(uint8_t*)0xfe35733f51df717f = t695;

    // 0xfe35733f51df71bb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t696;
    *(uint8_t*)0xfe35733f51df717f = t696;

    // 0xfe35733f51df71bd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t697;
    *(uint8_t*)0xfe35733f51df717f = t697;

    // 0xfe35733f51df71bf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t698;
    *(uint8_t*)0xfe35733f51df717f = t698;

    // 0xfe35733f51df71c1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t699;
    *(uint8_t*)0xfe35733f51df717f = t699;

    // 0xfe35733f51df71c3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t700;
    *(uint8_t*)0xfe35733f51df717f = t700;

    // 0xfe35733f51df71c5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t701;
    *(uint8_t*)0xfe35733f51df717f = t701;

    // 0xfe35733f51df71c7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t702;
    *(uint8_t*)0xfe35733f51df717f = t702;

    // 0xfe35733f51df71c9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t703;
    *(uint8_t*)0xfe35733f51df717f = t703;

    // 0xfe35733f51df71cb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t704;
    *(uint8_t*)0xfe35733f51df717f = t704;

    // 0xfe35733f51df71cd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t705;
    *(uint8_t*)0xfe35733f51df717f = t705;

    // 0xfe35733f51df71cf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t706;
    *(uint8_t*)0xfe35733f51df717f = t706;

    // 0xfe35733f51df71d1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t707;
    *(uint8_t*)0xfe35733f51df717f = t707;

    // 0xfe35733f51df71d3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t708;
    *(uint8_t*)0xfe35733f51df717f = t708;
```
