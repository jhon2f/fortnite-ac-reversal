# Devirtualized pseudocode — chain driver_1403b2d24

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b2d24` |
| seed | `0x8bd1c4f1c3072c1c` |
| insns_emulated | `3360` |
| expected_insns | `852` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x501e8958953e6478` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 846 |
| raw mem_writes | 5916 |
| stmts after lifting | 2014 |
| constant-only writes before fold | 1028 |
| constant-only writes after fold  | 1028 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 450 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.66 |

## Final register state (meta.final_regs)

```
   rax = 0x501e8958953e5198
   rcx = 0xde983b27f7e2db50
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x501e8958953e647a
```

## CSE common sub-expressions

```
    t1 = (v2815 - v2817)
    t2 = (v2829 + v2819)
    t3 = (v2844 + v2836)
    t4 = (v3125 + v2819)
    t5 = (v3140 + v3132)
    t6 = (v3226 + v3218)
    t7 = (v3218 + v2053)
    t8 = (v3395 + v2819)
    t9 = (v3410 + v3402)
   t10 = (v4129 ^ v4125)
   t11 = (v4131 * v4125)
   t12 = (v4142 >> 0x3c)
   t13 = (v4151 >> 0x20)
   t14 = (v4153 >> (zext<64>(extract<7:0>(v4144)) & 0x3f))
   t15 = (v4169 ^ v4167)
   t16 = (v4171 * v4167)
   t17 = (v4182 >> 0x3c)
   t18 = (v4191 >> 0x20)
   t19 = (v4193 >> (zext<64>(extract<7:0>(v4184)) & 0x3f))
   t20 = (v4160 ^ v4138)
   t21 = (v4207 * v4125)
   t22 = (v4200 ^ v4178)
   t23 = (v4218 * v4167)
   t24 = (v4225 ^ v4214)
   t25 = (v4236 + v4229)
   t26 = (v4248 ^ v4246)
   t27 = (v4250 * v4246)
   t28 = (v4261 >> 0x3c)
   t29 = (v4270 >> 0x20)
   t30 = (v4272 >> (zext<64>(extract<7:0>(v4263)) & 0x3f))
   t31 = (v4279 ^ v4257)
   t32 = (v4286 * v4246)
   t33 = (v4293 ^ v4214)
   t34 = (v4304 ^ v4297)
   t35 = (v4315 ^ v4313)
   t36 = (v4317 * v4313)
   t37 = (v4328 >> 0x3c)
   t38 = (v4337 >> 0x20)
   t39 = (v4339 >> (zext<64>(extract<7:0>(v4330)) & 0x3f))
   t40 = (v4346 ^ v4324)
   t41 = (v4353 * v4313)
   t42 = (v4360 ^ v4214)
   t43 = (v4371 ^ v4364)
   t44 = (v4373 | v4306)
   t45 = concat(0x0, ((v4392 == 1) ? 0x1 : 0x0))
   t46 = (v4398 ^ v4396)
   t47 = (v4400 * v4396)
   t48 = (v4411 >> 0x3c)
   t49 = (v4420 >> 0x20)
   t50 = (v4422 >> (zext<64>(extract<7:0>(v4413)) & 0x3f))
   t51 = (v4429 ^ v4407)
   t52 = (v4436 * v4396)
   t53 = (v4443 ^ v4214)
   t54 = concat(0x0, ((v4469 == 1) ? 0x1 : 0x0))
   t55 = (v4477 ^ v4475)
   t56 = (v4479 * v4475)
   t57 = (v4490 >> 0x3c)
   t58 = (v4499 >> 0x20)
   t59 = (v4501 >> (zext<64>(extract<7:0>(v4492)) & 0x3f))
   t60 = zext<?>(v4515)
   t61 = (v4508 ^ v4486)
   t62 = (v4534 * v4475)
   t63 = (v4547 ^ v4545)
   t64 = (v4549 * v4545)
   t65 = (v4560 >> 0x3c)
   t66 = (v4569 >> 0x20)
   t67 = (v4571 >> (zext<64>(extract<7:0>(v4562)) & 0x3f))
   t68 = (v4578 ^ v4556)
   t69 = (v4585 * v4545)
   t70 = (v4592 ^ v4541)
   t71 = (v4605 ^ v4603)
   t72 = (v4607 * v4603)
   t73 = (v4618 >> 0x3c)
   t74 = (v4627 >> 0x20)
   t75 = (v4629 >> (zext<64>(extract<7:0>(v4620)) & 0x3f))
   t76 = (v4643 ^ v4596)
   t77 = (v4636 ^ v4614)
   t78 = (v4652 * v4603)
   t79 = (v4659 ^ v4541)
   t80 = (v4670 ^ v4663)
   t81 = (v4238 * v4516)
   t82 = (v4683 - v4679)
   t83 = (v4672 | v4645)
   t84 = concat(extract<63:8>(v4697), ((v4702 == 1) ? 0x1 : 0x0))
   t85 = (v4708 ^ v4706)
   t86 = (v4710 * v4706)
   t87 = (v4721 >> 0x3c)
   t88 = (v4730 >> 0x20)
   t89 = (v4732 >> (zext<64>(extract<7:0>(v4723)) & 0x3f))
   t90 = (v4739 ^ v4717)
   t91 = (v4746 * v4706)
   t92 = (v4753 ^ v4541)
   t93 = concat(0x0, ((v4788 == 1) ? 0x1 : 0x0))
   t94 = (v3361 ^ v4794)
   t95 = (v4796 * v4794)
   t96 = (v4807 >> 0x3c)
   t97 = (v4816 >> 0x20)
   t98 = (v4818 >> (zext<64>(extract<7:0>(v4809)) & 0x3f))
   t99 = (v4825 ^ v4803)
  t100 = (v4852 * v4794)
  t101 = (v4859 ^ v4541)
  t102 = (v4863 - v4870)
  t103 = (v4886 + v4878)
  t104 = (v4127 ^ v4908)
  t105 = (v4912 * v4908)
  t106 = (v4923 >> 0x3c)
  t107 = (v4932 >> 0x20)
  t108 = (v4934 >> (zext<64>(extract<7:0>(v4925)) & 0x3f))
  t109 = (v4941 ^ v4919)
  t110 = (v4957 ^ v4955)
  t111 = (v4959 * v4955)
  t112 = (v4970 >> 0x3c)
  t113 = (v4979 >> 0x20)
  t114 = (v4981 >> (zext<64>(extract<7:0>(v4972)) & 0x3f))
  t115 = (v4948 * v4908)
  t116 = (v4988 ^ v4966)
  t117 = (v4999 * v4955)
  t118 = (v5006 ^ v4995)
  t119 = (v5019 ^ v5017)
  t120 = (v5021 * v5017)
  t121 = (v5032 >> 0x3c)
  t122 = (v5041 >> 0x20)
  t123 = (v5043 >> (zext<64>(extract<7:0>(v5034)) & 0x3f))
  t124 = (v5057 ^ v5010)
  t125 = (v5050 ^ v5028)
  t126 = (v5066 * v5017)
  t127 = (v5073 ^ v4995)
  t128 = (v5084 ^ v5077)
  t129 = (v5086 | v5059)
  t130 = (v5102 ^ v5100)
  t131 = (v5104 * v5100)
  t132 = (v5115 >> 0x3c)
  t133 = (v5124 >> 0x20)
  t134 = (v5126 >> (zext<64>(extract<7:0>(v5117)) & 0x3f))
  t135 = (v5133 ^ v5111)
  t136 = (v5140 * v5100)
  t137 = (v5147 ^ v4995)
  t138 = (v5158 ^ v5151)
  t139 = (v5178 - v4900)
  t140 = (v5160 | v5093)
  t141 = concat(0x0, ((v5210 == 1) ? 0x1 : 0x0))
  t142 = (v5238 ^ v5236)
  t143 = (v5240 * v5236)
  t144 = (v5251 >> 0x3c)
  t145 = (v5260 >> 0x20)
  t146 = (v5262 >> (zext<64>(extract<7:0>(v5253)) & 0x3f))
  t147 = (v5269 ^ v5247)
  t148 = (v5276 * v5236)
  t149 = (v5283 ^ v4995)
  t150 = (v5305 - v4900)
  t151 = (v5323 + v5315)
  t152 = (v5337 ^ v5333)
  t153 = (v5339 * v5333)
  t154 = (v5350 >> 0x3c)
  t155 = (v5359 >> 0x20)
  t156 = (v5361 >> (zext<64>(extract<7:0>(v5352)) & 0x3f))
  t157 = (v5368 ^ v5346)
  t158 = (v5384 ^ v5382)
  t159 = (v5386 * v5382)
  t160 = (v5397 >> 0x3c)
  t161 = (v5406 >> 0x20)
  t162 = (v5408 >> (zext<64>(extract<7:0>(v5399)) & 0x3f))
  t163 = (v5375 * v5333)
  t164 = (v5415 ^ v5393)
  t165 = (v5426 * v5382)
  t166 = (v5433 ^ v5422)
  t167 = (v5446 ^ v5444)
  t168 = (v5448 * v5444)
  t169 = (v5459 >> 0x3c)
  t170 = (v5468 >> 0x20)
  t171 = (v5470 >> (zext<64>(extract<7:0>(v5461)) & 0x3f))
  t172 = (v5484 ^ v5437)
  t173 = (v5477 ^ v5455)
  t174 = (v5493 * v5444)
  t175 = (v5500 ^ v5422)
  t176 = (v5511 ^ v5504)
  t177 = (v5558 - v5550)
  t178 = (v5513 | v5486)
  t179 = concat(extract<63:8>(v5585), ((v5590 == 1) ? 0x1 : 0x0))
  t180 = concat(extract<63:8>(v5585), 0x0)
  t181 = (v5603 ^ v5601)
  t182 = (v5605 * v5601)
  t183 = (v5616 >> 0x3c)
  t184 = (v5625 >> 0x20)
  t185 = (v5627 >> (zext<64>(extract<7:0>(v5618)) & 0x3f))
  t186 = (v5634 ^ v5612)
  t187 = (v5641 * v5601)
  t188 = (v5648 ^ v5422)
  t189 = concat(0x0, ((v5667 == 1) ? 0x1 : 0x0))
  t190 = (v5686 ^ v5684)
  t191 = (v5688 * v5684)
  t192 = (v5699 >> 0x3c)
  t193 = (v5708 >> 0x20)
  t194 = (v5710 >> (zext<64>(extract<7:0>(v5701)) & 0x3f))
  t195 = (v5717 ^ v5695)
  t196 = (v5724 * v5684)
  t197 = (v5731 ^ v5422)
  t198 = (v5735 - v4900)
  t199 = (v5774 + v5766)
  t200 = (v5550 + v3266)
  t201 = (v5866 - v5858)
  t202 = (v5928 >> 0x2)
  t203 = (v5930 - v5858)
  t204 = (v6082 * v6084)
  t205 = (v6112 * v6108)
  t206 = (v6114 + v6086)
  t207 = (v6126 * v6084)
  t208 = (v6108 * v6080)
  t209 = (v6132 + v6128)
  t210 = (v6158 >> 0x1d)
  t211 = zext<?>(v6169)
  t212 = zext<?>(v6172)
  t213 = zext<?>(v6180)
  t214 = zext<?>(v6189)
  t215 = (v6190 << 0x1d)
  t216 = zext<?>(v6207)
  t217 = (v6208 | v6200)
  t218 = zext<?>(v6224)
  t219 = zext<?>(v6227)
  t220 = zext<?>(v6237)
  t221 = zext<?>(v6245)
  t222 = zext<?>(v6248)
  t223 = zext<?>(v6256)
  t224 = zext<?>(v6264)
  t225 = concat(0x0, (((~(v6281) & ~(v6285)) == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v6289)
  t227 = zext<?>(v6292)
  t228 = zext<?>(v6301)
  t229 = zext<?>(v6309)
  t230 = concat(extract<63:8>(v6238), ((v6323 == 1) ? 0x1 : 0x0))
  t231 = concat(0x0, ((((~(v6281) & ~(v6285)) == 1) ? 0x1 : 0x0) & ((v6323 == 1) ? 0x1 : 0x0)))
  t232 = concat(extract<63:8>(v6238), (((~(v6336) & ~(v6340)) == 1) ? 0x1 : 0x0))
  t233 = concat(extract<63:8>(v6238), ((((~(v6336) & ~(v6340)) == 1) ? 0x1 : 0x0) | ((((~(v6281) & ~(v6285)) == 1) ? 0x1 : 0x0) & ((v6323 == 1) ? 0x1 : 0x0))))
  t234 = (0x6b0fd + (v6376 + v5815))
  t235 = concat(extract<63:8>(v6238), (((((~(v6336) & ~(v6340)) == 1) ? 0x1 : 0x0) | ((((~(v6281) & ~(v6285)) == 1) ? 0x1 : 0x0) & ((v6323 == 1) ? 0x1 : 0x0))) - zext<?>(v6370)))
  t236 = (v6436 & v6215)
  t237 = concat(extract<63:8>(v6238), -((((((~(v6336) & ~(v6340)) == 1) ? 0x1 : 0x0) | ((((~(v6281) & ~(v6285)) == 1) ? 0x1 : 0x0) & ((v6323 == 1) ? 0x1 : 0x0))) - zext<?>(v6370))))
  t238 = zext<?>(v6454)
  t239 = (v6455 << 0x3a)
  t240 = (v6438 - v6464)
  t241 = (v6466 + v6457)
  t242 = (v6629 * v6631)
  t243 = (v6641 * v6637)
  t244 = (v6643 + v6633)
  t245 = (v6655 * v6631)
  t246 = (v6637 * v6627)
  t247 = (v6661 + v6657)
  t248 = (v5834 - v6696)
  t249 = (v6720 - v6712)
  t250 = (v6734 - v6712)
  t251 = (v6783 + v5287)
  t252 = (v6828 * v6830)
  t253 = (v6836 * v6830)
  t254 = (v6838 + v6842)
  t255 = (v6850 + v6858)
  t256 = (v6376 + v6866)
  t257 = (v6894 + v6886)
  t258 = (v6858 + v6908)
  t259 = (v6928 + v6842)
  t260 = (v6832 + v3320)
  t261 = (v7004 + v6996)
  t262 = (v7006 + v6378)
  t263 = (v7188 * v7186)
  t264 = (v7194 >> 0x20)
  t265 = (v7203 >> 0x3c)
  t266 = (v7196 >> (zext<64>(extract<7:0>(v7205)) & 0x3f))
  t267 = (v7212 ^ v7190)
  t268 = (v7219 * v7186)
  t269 = (v7226 ^ v7104)
  t270 = (v7250 * v7230)
  t271 = (v7256 ^ v7104)
  t272 = (v7258 ^ v7252)
  t273 = (v7230 * v7184)
  t274 = (v7276 - v7272)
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
  t359 = extract<63:56>(v3228)
  t360 = extract<55:48>(v3228)
  t361 = extract<47:40>(v3228)
  t362 = extract<39:32>(v3228)
  t363 = extract<31:24>(v3228)
  t364 = extract<23:16>(v3228)
  t365 = extract<15:8>(v3228)
  t366 = extract<63:56>(v3247)
  t367 = extract<55:48>(v3247)
  t368 = extract<47:40>(v3247)
  t369 = extract<39:32>(v3247)
  t370 = extract<31:24>(v3247)
  t371 = extract<23:16>(v3247)
  t372 = extract<15:8>(v3247)
  t373 = extract<63:56>(v3279)
  t374 = extract<55:48>(v3279)
  t375 = extract<47:40>(v3279)
  t376 = extract<39:32>(v3279)
  t377 = extract<31:24>(v3279)
  t378 = extract<23:16>(v3279)
  t379 = extract<15:8>(v3279)
  t380 = extract<63:56>(v3292)
  t381 = extract<55:48>(v3292)
  t382 = extract<47:40>(v3292)
  t383 = extract<39:32>(v3292)
  t384 = extract<31:24>(v3292)
  t385 = extract<23:16>(v3292)
  t386 = extract<15:8>(v3292)
  t387 = extract<63:56>(v3305)
  t388 = extract<55:48>(v3305)
  t389 = extract<47:40>(v3305)
  t390 = extract<39:32>(v3305)
  t391 = extract<31:24>(v3305)
  t392 = extract<23:16>(v3305)
  t393 = extract<15:8>(v3305)
  t394 = extract<63:56>(v3322)
  t395 = extract<55:48>(v3322)
  t396 = extract<47:40>(v3322)
  t397 = extract<39:32>(v3322)
  t398 = extract<31:24>(v3322)
  t399 = extract<23:16>(v3322)
  t400 = extract<15:8>(v3322)
  t401 = extract<63:56>(v3335)
  t402 = extract<55:48>(v3335)
  t403 = extract<47:40>(v3335)
  t404 = extract<39:32>(v3335)
  t405 = extract<31:24>(v3335)
  t406 = extract<23:16>(v3335)
  t407 = extract<15:8>(v3335)
  t408 = extract<63:56>(v3348)
  t409 = extract<55:48>(v3348)
  t410 = extract<47:40>(v3348)
  t411 = extract<39:32>(v3348)
  t412 = extract<31:24>(v3348)
  t413 = extract<23:16>(v3348)
  t414 = extract<15:8>(v3348)
  t415 = extract<63:56>(v3363)
  t416 = extract<55:48>(v3363)
  t417 = extract<47:40>(v3363)
  t418 = extract<39:32>(v3363)
  t419 = extract<31:24>(v3363)
  t420 = extract<23:16>(v3363)
  t421 = extract<15:8>(v3363)
  t422 = extract<63:56>(v3361)
  t423 = extract<55:48>(v3361)
  t424 = extract<47:40>(v3361)
  t425 = extract<39:32>(v3361)
  t426 = extract<31:24>(v3361)
  t427 = extract<23:16>(v3361)
  t428 = extract<15:8>(v3361)
  t429 = extract<63:56>(v3614)
  t430 = extract<55:48>(v3614)
  t431 = extract<47:40>(v3614)
  t432 = extract<39:32>(v3614)
  t433 = extract<31:24>(v3614)
  t434 = extract<23:16>(v3614)
  t435 = extract<15:8>(v3614)
  t436 = extract<63:56>(v3627)
  t437 = extract<55:48>(v3627)
  t438 = extract<47:40>(v3627)
  t439 = extract<39:32>(v3627)
  t440 = extract<31:24>(v3627)
  t441 = extract<23:16>(v3627)
  t442 = extract<15:8>(v3627)
  t443 = (v4447 - v4454)
  t444 = (extract<31:0>(v4473) & extract<31:0>(v4394))
  t445 = extract<63:56>(v4516)
  t446 = extract<55:48>(v4516)
  t447 = extract<47:40>(v4516)
  t448 = extract<39:32>(v4516)
  t449 = extract<31:24>(v4515)
  t450 = extract<23:16>(v4515)
  t451 = extract<15:8>(v4515)
  t452 = (v4766 - v4773)
  t453 = extract<63:56>(v5287)
  t454 = extract<55:48>(v5287)
  t455 = extract<47:40>(v5287)
  t456 = extract<39:32>(v5287)
  t457 = extract<31:24>(v5287)
  t458 = extract<23:16>(v5287)
  t459 = extract<15:8>(v5287)
  t460 = (v5652 - v5659)
  t461 = extract<31:0>(v6160)
  t462 = (v6169 | 0x7ffff)
  t463 = (0x7ffff + extract<31:0>(v6160))
  t464 = (v6180 - v6172)
  t465 = (extract<31:0>(v5926) & 0x1fffffff)
  t466 = extract<31:0>(v6222)
  t467 = (extract<31:0>(v6156) - 0x1)
  t468 = (v6224 & 0x1fffffff)
  t469 = (v6245 & 0x1fffffff)
  t470 = (v6189 & 0x1fffffff)
  t471 = (v6227 & 0x1fffffff)
  t472 = (v6237 - v6264)
  t473 = extract<31:0>((v6160 + v6287))
  t474 = (v6289 + 0x7ffff)
  t475 = (v6292 & 0x1fffffff)
  t476 = (v6172 + extract<31:0>(v6287))
  t477 = (v6309 & 0x1fffffff)
  t478 = (v6256 - v6301)
  t479 = (v6301 - v6248)
  t480 = extract<63:56>(v6378)
  t481 = extract<55:48>(v6378)
  t482 = extract<47:40>(v6378)
  t483 = extract<39:32>(v6378)
  t484 = extract<31:24>(v6378)
  t485 = extract<23:16>(v6378)
  t486 = extract<15:8>(v6378)
  t487 = extract<63:56>(v6148)
  t488 = extract<55:48>(v6148)
  t489 = extract<47:40>(v6148)
  t490 = extract<39:32>(v6148)
  t491 = extract<31:24>(v6148)
  t492 = extract<23:16>(v6148)
  t493 = extract<15:8>(v6148)
  t494 = -((((((~(v6336) & ~(v6340)) == 1) ? 0x1 : 0x0) | ((((~(v6281) & ~(v6285)) == 1) ? 0x1 : 0x0) & ((v6323 == 1) ? 0x1 : 0x0))) - zext<?>(v6370)))
  t495 = zext<?>(v6453)
  t496 = extract<63:56>(v6488)
  t497 = extract<55:48>(v6488)
  t498 = extract<47:40>(v6488)
  t499 = extract<39:32>(v6488)
  t500 = extract<31:24>(v6488)
  t501 = extract<23:16>(v6488)
  t502 = extract<15:8>(v6488)
  t503 = extract<63:56>(v6677)
  t504 = extract<55:48>(v6677)
  t505 = extract<47:40>(v6677)
  t506 = extract<39:32>(v6677)
  t507 = extract<31:24>(v6677)
  t508 = extract<23:16>(v6677)
  t509 = extract<15:8>(v6677)
  t510 = extract<63:56>(v6764)
  t511 = extract<55:48>(v6764)
  t512 = extract<47:40>(v6764)
  t513 = extract<39:32>(v6764)
  t514 = extract<31:24>(v6764)
  t515 = extract<23:16>(v6764)
  t516 = extract<15:8>(v6764)
  t517 = extract<63:56>(v7060)
  t518 = extract<55:48>(v7060)
  t519 = extract<47:40>(v7060)
  t520 = extract<39:32>(v7060)
  t521 = extract<31:24>(v7060)
  t522 = extract<23:16>(v7060)
  t523 = extract<15:8>(v7060)
  t524 = extract<63:56>(v7068)
  t525 = extract<55:48>(v7068)
  t526 = extract<47:40>(v7068)
  t527 = extract<39:32>(v7068)
  t528 = extract<31:24>(v7068)
  t529 = extract<23:16>(v7068)
  t530 = extract<15:8>(v7068)
  t531 = extract<63:56>(v7100)
  t532 = extract<55:48>(v7100)
  t533 = extract<47:40>(v7100)
  t534 = extract<39:32>(v7100)
  t535 = extract<31:24>(v7100)
  t536 = extract<23:16>(v7100)
  t537 = extract<15:8>(v7100)
  t538 = extract<63:56>(v7098)
  t539 = extract<55:48>(v7098)
  t540 = extract<47:40>(v7098)
  t541 = extract<39:32>(v7098)
  t542 = extract<31:24>(v7098)
  t543 = extract<23:16>(v7098)
  t544 = extract<15:8>(v7098)
  t545 = extract<7:0>(v7278)
  t546 = (0x2 * extract<7:0>(v7278))
  t547 = (0x3 * extract<7:0>(v7278))
  t548 = (0x4 * extract<7:0>(v7278))
  t549 = (0x5 * extract<7:0>(v7278))
  t550 = (0x6 * extract<7:0>(v7278))
  t551 = (0x7 * extract<7:0>(v7278))
  t552 = (0x8 * extract<7:0>(v7278))
  t553 = (0x9 * extract<7:0>(v7278))
  t554 = (0xa * extract<7:0>(v7278))
  t555 = (0xb * extract<7:0>(v7278))
  t556 = (0xc * extract<7:0>(v7278))
  t557 = (0xd * extract<7:0>(v7278))
  t558 = (0xe * extract<7:0>(v7278))
  t559 = (0xf * extract<7:0>(v7278))
  t560 = (0x10 * extract<7:0>(v7278))
  t561 = (0x11 * extract<7:0>(v7278))
  t562 = (0x12 * extract<7:0>(v7278))
  t563 = (0x13 * extract<7:0>(v7278))
  t564 = (0x14 * extract<7:0>(v7278))
  t565 = (0x15 * extract<7:0>(v7278))
  t566 = (0x16 * extract<7:0>(v7278))
  t567 = (0x17 * extract<7:0>(v7278))
  t568 = (0x18 * extract<7:0>(v7278))
  t569 = (0x19 * extract<7:0>(v7278))
  t570 = (0x1a * extract<7:0>(v7278))
  t571 = (0x1b * extract<7:0>(v7278))
  t572 = (0x1c * extract<7:0>(v7278))
  t573 = (0x1d * extract<7:0>(v7278))
  t574 = (0x1e * extract<7:0>(v7278))
  t575 = (0x1f * extract<7:0>(v7278))
  t576 = (0x20 * extract<7:0>(v7278))
  t577 = (0x21 * extract<7:0>(v7278))
  t578 = (0x22 * extract<7:0>(v7278))
  t579 = (0x23 * extract<7:0>(v7278))
  t580 = (0x24 * extract<7:0>(v7278))
  t581 = (0x25 * extract<7:0>(v7278))
  t582 = (0x26 * extract<7:0>(v7278))
  t583 = (0x27 * extract<7:0>(v7278))
  t584 = (0x28 * extract<7:0>(v7278))
  t585 = (0x29 * extract<7:0>(v7278))
  t586 = (0x2a * extract<7:0>(v7278))
  t587 = (0x2b * extract<7:0>(v7278))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422474de: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140be4d8e: mov rbp, rsp
    rbp = v2770;

    // 0x140be4d98: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140be4da0: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140be4dbc: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x140be4dcb: sub r8, rdi
    r8 = t1;

    // 0x140be4ddb: add rax, r8
    rax = t2;

    // 0x140be4de8: add r9, rax
    r9 = t3;

    // 0x140be4e29: mov rax, rsi
    rax = v2917;

    // 0x140be4e2f: mov r10, rax
    r10 = v2928;

    // 0x140be4e44: mov rax, rcx
    rax = v2910;

    // 0x140be4e4a: add rax, r10
    rax = v2933;

    // 0x140be4e66: add rsi, rsi
    rsi = v2976;

    // 0x140be4e69: lea rcx, [rax + r15]
    rcx = v2964;

    // 0x140be4e6d: mov r10, rcx
    r10 = v2991;

    // 0x140be4e70: sub rcx, rsi
    rcx = v2991;

    // 0x140be4e73: mov rsi, rax
    rsi = v2956;

    // 0x140be4ec6: add rax, r8
    rax = t4;

    // 0x140be4ed3: add rcx, rax
    rcx = t5;

    // 0x140be4eda: mov rsi, rdx
    rsi = v3116;

    // 0x140be4efc: sub rsi, r10
    rsi = v3163;

    // 0x140be4eff: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140be4f04: add rax, rsi
    rax = t6;

    // 0x140be4f0e: add rsi, qword ptr [r12 + 0xf8]
    rsi = t7;

    // 0x140be4f1a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140be4f22: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140be4f2b: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140be4f34: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140be4f43: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140be4f4b: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x140be4f53: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140be4f62: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140be4f71: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140be4f80: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x140be4f88: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140be4fb0: add rcx, r8
    rcx = t8;

    // 0x140be4fbd: add rdx, rcx
    rdx = t9;

    // 0x140be4fd5: mov r8, r15
    r8 = v3320;

    // 0x140be5041: mov r10, qword ptr [rbp - 0x18]
    r10 = v2875;

    // 0x140be506c: mov r9, rcx
    r9 = v3591;

    // 0x140be5073: add rax, r8
    rax = v3512;

    // 0x140be5076: mov rcx, qword ptr [rsi + rdi]
    rcx = v3361;

    // 0x140be5081: mov rcx, qword ptr [rdx + rdi]
    rcx = v3361;

    // 0x140be50b3: sub rdx, rcx
    rdx = v3679;

    // 0x140be50c6: add rax, rcx
    rax = v3705;

    // 0x140be50cd: mov rsi, r11
    rsi = v2813;

    // 0x140be50d4: add rax, rdi
    rax = v3713;

    // 0x140be50de: mov r14, qword ptr [rbp - 0x60]
    r14 = v2792;

    // 0x140be50e2: mov rdi, r14
    rdi = v3757;

    // 0x140be50f3: mov rax, rdi
    rax = v3761;

    // 0x140be50f9: mov rcx, rax
    rcx = v3772;

    // 0x140be5138: add rax, rcx
    rax = v3777;

    // 0x140be5152: add rcx, rax
    rcx = v3866;

    // 0x140be5155: add r8, r8
    r8 = v3859;

    // 0x140be5158: mov r9, rcx
    r9 = v3868;

    // 0x140be515b: sub rcx, r8
    rcx = v3868;

    // 0x140be5161: mov r11, rax
    r11 = v3841;

    // 0x140be5175: mov r8, rax
    r8 = v3841;

    // 0x140be51b0: mov rcx, r11
    rcx = v4003;

    // 0x140be51d7: mov r11, r10
    r11 = v3554;

    // 0x140be51da: sub rcx, rdx
    rcx = v4052;

    // 0x140be51ea: add rdx, rax
    rdx = v4021;

    // 0x140be51fe: add rax, rdi
    rax = v4094;

    // 0x140be5212: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3292;

    // 0x140be5216: mov rdi, rsi
    rdi = v4127;

    // 0x140be5219: xor rdi, rax
    rdi = t10;

    // 0x140be521c: imul rdi, rax
    rdi = t11;

    // 0x140be5220: mov rcx, rdi
    rcx = v4138;

    // 0x140be5223: shr rcx, 0x3c
    rcx = t12;

    // 0x140be5227: mov rdx, rdi
    rdx = v4138;

    // 0x140be522a: shr rdx, 0x20
    rdx = t13;

    // 0x140be522e: shr rdx, cl
    rdx = t14;

    // 0x140be523b: mov r9, rsi
    r9 = v4127;

    // 0x140be523e: xor r9, r8
    r9 = t15;

    // 0x140be5241: imul r9, r8
    r9 = t16;

    // 0x140be5245: mov rcx, r9
    rcx = v4178;

    // 0x140be5248: shr rcx, 0x3c
    rcx = t17;

    // 0x140be524c: mov r14, r9
    r14 = v4178;

    // 0x140be524f: shr r14, 0x20
    r14 = t18;

    // 0x140be5253: shr r14, cl
    r14 = t19;

    // 0x140be5256: xor rdx, rdi
    rdx = t20;

    // 0x140be5259: imul rdx, rax
    rdx = t21;

    // 0x140be525d: xor r14, r9
    r14 = t22;

    // 0x140be5260: imul r14, r8
    r14 = t23;

    // 0x140be5264: xor r14, rdx
    r14 = t24;

    // 0x140be5271: add rax, r14
    rax = t25;

    // 0x140be527e: mov r8, rsi
    r8 = v4127;

    // 0x140be5281: xor r8, rdi
    r8 = t26;

    // 0x140be5284: imul r8, rdi
    r8 = t27;

    // 0x140be5288: mov rcx, r8
    rcx = v4257;

    // 0x140be528b: shr rcx, 0x3c
    rcx = t28;

    // 0x140be528f: mov r9, r8
    r9 = v4257;

    // 0x140be5292: shr r9, 0x20
    r9 = t29;

    // 0x140be5296: shr r9, cl
    r9 = t30;

    // 0x140be5299: xor r9, r8
    r9 = t31;

    // 0x140be529c: imul r9, rdi
    r9 = t32;

    // 0x140be52a0: xor r9, rdx
    r9 = t33;

    // 0x140be52ad: xor r8, r9
    r8 = t34;

    // 0x140be52ba: mov r9, rsi
    r9 = v4127;

    // 0x140be52bd: xor r9, rdi
    r9 = t35;

    // 0x140be52c0: imul r9, rdi
    r9 = t36;

    // 0x140be52c4: mov rcx, r9
    rcx = v4324;

    // 0x140be52c7: shr rcx, 0x3c
    rcx = t37;

    // 0x140be52cb: mov r14, r9
    r14 = v4324;

    // 0x140be52ce: shr r14, 0x20
    r14 = t38;

    // 0x140be52d2: shr r14, cl
    r14 = t39;

    // 0x140be52d5: xor r14, r9
    r14 = t40;

    // 0x140be52d8: imul r14, rdi
    r14 = t41;

    // 0x140be52dc: xor r14, rdx
    r14 = t42;

    // 0x140be52e9: xor rcx, r14
    rcx = t43;

    // 0x140be52ee: or rcx, r8
    rcx = t44;

    // 0x140be52f1: sete dil
    rdi = t45;

    // 0x140be52ff: mov r9, rsi
    r9 = v4127;

    // 0x140be5302: xor r9, r8
    r9 = t46;

    // 0x140be5305: imul r9, r8
    r9 = t47;

    // 0x140be5309: mov rcx, r9
    rcx = v4407;

    // 0x140be530c: shr rcx, 0x3c
    rcx = t48;

    // 0x140be5310: mov r14, r9
    r14 = v4407;

    // 0x140be5313: shr r14, 0x20
    r14 = t49;

    // 0x140be5317: shr r14, cl
    r14 = t50;

    // 0x140be531a: xor r14, r9
    r14 = t51;

    // 0x140be531d: imul r14, r8
    r14 = t52;

    // 0x140be5321: xor r14, rdx
    r14 = t53;

    // 0x140be5333: sete dl
    rdx = t54;

    // 0x140be5336: mov r10, rdx
    r10 = v4471;

    // 0x140be5343: mov r9, rbx
    r9 = v3361;

    // 0x140be5346: xor r9, r8
    r9 = t55;

    // 0x140be5349: imul r9, r8
    r9 = t56;

    // 0x140be534d: mov rcx, r9
    rcx = v4486;

    // 0x140be5350: shr rcx, 0x3c
    rcx = t57;

    // 0x140be5354: mov rdx, r9
    rdx = v4486;

    // 0x140be5357: shr rdx, 0x20
    rdx = t58;

    // 0x140be535b: shr rdx, cl
    rdx = t59;

    // 0x140be535e: and r10d, edi
    r10 = t60;

    // 0x140be5368: xor rdx, r9
    rdx = t61;

    // 0x140be536b: imul rdx, r8
    rdx = t62;

    // 0x140be5379: mov r9, rbx
    r9 = v3361;

    // 0x140be537c: xor r9, r8
    r9 = t63;

    // 0x140be537f: imul r9, r8
    r9 = t64;

    // 0x140be5383: mov rcx, r9
    rcx = v4556;

    // 0x140be5386: shr rcx, 0x3c
    rcx = t65;

    // 0x140be538a: mov rdi, r9
    rdi = v4556;

    // 0x140be538d: shr rdi, 0x20
    rdi = t66;

    // 0x140be5391: shr rdi, cl
    rdi = t67;

    // 0x140be5394: xor rdi, r9
    rdi = t68;

    // 0x140be5397: imul rdi, r8
    rdi = t69;

    // 0x140be539b: xor rdi, rdx
    rdi = t70;

    // 0x140be53a8: mov r9, rbx
    r9 = v3361;

    // 0x140be53ab: xor r9, r8
    r9 = t71;

    // 0x140be53ae: imul r9, r8
    r9 = t72;

    // 0x140be53b2: mov rcx, r9
    rcx = v4614;

    // 0x140be53b5: shr rcx, 0x3c
    rcx = t73;

    // 0x140be53b9: mov r14, r9
    r14 = v4614;

    // 0x140be53bc: shr r14, 0x20
    r14 = t74;

    // 0x140be53c0: shr r14, cl
    r14 = t75;

    // 0x140be53cd: xor rcx, rdi
    rcx = t76;

    // 0x140be53d0: xor r14, r9
    r14 = t77;

    // 0x140be53d3: imul r14, r8
    r14 = t78;

    // 0x140be53d7: xor r14, rdx
    r14 = t79;

    // 0x140be53e4: xor r8, r14
    r8 = t80;

    // 0x140be53e7: imul rax, r10
    rax = t81;

    // 0x140be53f5: sub rdi, rax
    rdi = t82;

    // 0x140be53fd: or r8, rcx
    r8 = t83;

    // 0x140be5400: sete r8b
    r8 = t84;

    // 0x140be540e: mov r14, rbx
    r14 = v3361;

    // 0x140be5411: xor r14, r9
    r14 = t85;

    // 0x140be5414: imul r14, r9
    r14 = t86;

    // 0x140be5418: mov rcx, r14
    rcx = v4717;

    // 0x140be541b: shr rcx, 0x3c
    rcx = t87;

    // 0x140be541f: mov r15, r14
    r15 = v4717;

    // 0x140be5422: shr r15, 0x20
    r15 = t88;

    // 0x140be5426: shr r15, cl
    r15 = t89;

    // 0x140be5429: xor r15, r14
    r15 = t90;

    // 0x140be542c: imul r15, r9
    r15 = t91;

    // 0x140be5430: mov r10, r11
    r10 = v4064;

    // 0x140be5436: xor r15, rdx
    r15 = t92;

    // 0x140be5449: sete r8b
    r8 = t93;

    // 0x140be544d: mov r11, r8
    r11 = v4790;

    // 0x140be545a: xor rbx, r8
    rbx = t94;

    // 0x140be545d: imul rbx, r8
    rbx = t95;

    // 0x140be5461: mov rcx, rbx
    rcx = v4803;

    // 0x140be5464: shr rcx, 0x3c
    rcx = t96;

    // 0x140be5468: mov r9, rbx
    r9 = v4803;

    // 0x140be546b: shr r9, 0x20
    r9 = t97;

    // 0x140be546f: shr r9, cl
    r9 = t98;

    // 0x140be547d: xor r9, rbx
    r9 = t99;

    // 0x140be5480: imul r9, r8
    r9 = t100;

    // 0x140be5484: xor r9, rdx
    r9 = t101;

    // 0x140be5487: add rdi, rax
    rdi = v4679;

    // 0x140be548a: sub r9, rdi
    r9 = t102;

    // 0x140be5497: add r8, r9
    r8 = t103;

    // 0x140be549e: add r8, rdi
    r8 = v4870;

    // 0x140be54ab: mov rbx, rsi
    rbx = v4127;

    // 0x140be54ae: xor rsi, rdx
    rsi = t104;

    // 0x140be54b1: imul rsi, rdx
    rsi = t105;

    // 0x140be54b5: mov rcx, rsi
    rcx = v4919;

    // 0x140be54b8: shr rcx, 0x3c
    rcx = t106;

    // 0x140be54bc: mov rax, rsi
    rax = v4919;

    // 0x140be54bf: shr rax, 0x20
    rax = t107;

    // 0x140be54c3: shr rax, cl
    rax = t108;

    // 0x140be54c6: xor rax, rsi
    rax = t109;

    // 0x140be54d3: mov r9, rbx
    r9 = v4910;

    // 0x140be54d6: xor r9, rdi
    r9 = t110;

    // 0x140be54d9: imul r9, rdi
    r9 = t111;

    // 0x140be54dd: mov rcx, r9
    rcx = v4966;

    // 0x140be54e0: shr rcx, 0x3c
    rcx = t112;

    // 0x140be54e4: mov rsi, r9
    rsi = v4966;

    // 0x140be54e7: shr rsi, 0x20
    rsi = t113;

    // 0x140be54eb: shr rsi, cl
    rsi = t114;

    // 0x140be54ee: imul rax, rdx
    rax = t115;

    // 0x140be54f2: xor rsi, r9
    rsi = t116;

    // 0x140be54f5: imul rsi, rdi
    rsi = t117;

    // 0x140be54f9: xor rsi, rax
    rsi = t118;

    // 0x140be5506: mov rdi, rbx
    rdi = v4910;

    // 0x140be5509: xor rdi, rdx
    rdi = t119;

    // 0x140be550c: imul rdi, rdx
    rdi = t120;

    // 0x140be5510: mov rcx, rdi
    rcx = v5028;

    // 0x140be5513: shr rcx, 0x3c
    rcx = t121;

    // 0x140be5517: mov r9, rdi
    r9 = v5028;

    // 0x140be551a: shr r9, 0x20
    r9 = t122;

    // 0x140be551e: shr r9, cl
    r9 = t123;

    // 0x140be552b: xor rcx, rsi
    rcx = t124;

    // 0x140be552e: xor r9, rdi
    r9 = t125;

    // 0x140be5531: imul r9, rdx
    r9 = t126;

    // 0x140be5535: xor r9, rax
    r9 = t127;

    // 0x140be5542: xor rdx, r9
    rdx = t128;

    // 0x140be5545: or rdx, rcx
    rdx = t129;

    // 0x140be5552: mov rdi, rbx
    rdi = v4910;

    // 0x140be5555: xor rdi, rsi
    rdi = t130;

    // 0x140be5558: imul rdi, rsi
    rdi = t131;

    // 0x140be555c: mov rcx, rdi
    rcx = v5111;

    // 0x140be555f: shr rcx, 0x3c
    rcx = t132;

    // 0x140be5563: mov r9, rdi
    r9 = v5111;

    // 0x140be5566: shr r9, 0x20
    r9 = t133;

    // 0x140be556a: shr r9, cl
    r9 = t134;

    // 0x140be556d: xor r9, rdi
    r9 = t135;

    // 0x140be5570: imul r9, rsi
    r9 = t136;

    // 0x140be5574: xor r9, rax
    r9 = t137;

    // 0x140be5581: xor rcx, r9
    rcx = t138;

    // 0x140be5584: mov r9, qword ptr [rbp - 0x10]
    r9 = v3591;

    // 0x140be5598: sub rdi, r8
    rdi = t139;

    // 0x140be55a7: or rcx, rdx
    rcx = t140;

    // 0x140be55af: sete cl
    rcx = t141;

    // 0x140be55b5: mov r10, rcx
    r10 = v5216;

    // 0x140be55c6: mov rsi, rbx
    rsi = v4910;

    // 0x140be55c9: xor rsi, rdx
    rsi = t142;

    // 0x140be55cc: imul rsi, rdx
    rsi = t143;

    // 0x140be55d0: mov rcx, rsi
    rcx = v5247;

    // 0x140be55d3: shr rcx, 0x3c
    rcx = t144;

    // 0x140be55d7: mov r9, rsi
    r9 = v5247;

    // 0x140be55da: shr r9, 0x20
    r9 = t145;

    // 0x140be55de: shr r9, cl
    r9 = t146;

    // 0x140be55e1: xor r9, rsi
    r9 = t147;

    // 0x140be55e4: imul r9, rdx
    r9 = t148;

    // 0x140be55e8: xor r9, rax
    r9 = t149;

    // 0x140be55f2: mov rax, r9
    rax = v5287;

    // 0x140be55f5: sub rax, r8
    rax = t150;

    // 0x140be55f8: sub rax, rdi
    rax = v5307;

    // 0x140be5605: add rsi, rax
    rsi = t151;

    // 0x140be5612: mov r15, qword ptr [rbp - 0x90]
    r15 = v3335;

    // 0x140be5619: mov r9, r15
    r9 = v5335;

    // 0x140be561c: xor r9, rdx
    r9 = t152;

    // 0x140be561f: imul r9, rdx
    r9 = t153;

    // 0x140be5623: mov rcx, r9
    rcx = v5346;

    // 0x140be5626: shr rcx, 0x3c
    rcx = t154;

    // 0x140be562a: mov rax, r9
    rax = v5346;

    // 0x140be562d: shr rax, 0x20
    rax = t155;

    // 0x140be5631: shr rax, cl
    rax = t156;

    // 0x140be5634: xor rax, r9
    rax = t157;

    // 0x140be5641: mov r14, r15
    r14 = v5335;

    // 0x140be5644: xor r14, r11
    r14 = t158;

    // 0x140be5647: imul r14, r11
    r14 = t159;

    // 0x140be564b: mov rcx, r14
    rcx = v5393;

    // 0x140be564e: shr rcx, 0x3c
    rcx = t160;

    // 0x140be5652: mov r9, r14
    r9 = v5393;

    // 0x140be5655: shr r9, 0x20
    r9 = t161;

    // 0x140be5659: shr r9, cl
    r9 = t162;

    // 0x140be565c: imul rax, rdx
    rax = t163;

    // 0x140be5660: xor r9, r14
    r9 = t164;

    // 0x140be5663: imul r9, r11
    r9 = t165;

    // 0x140be5667: xor r9, rax
    r9 = t166;

    // 0x140be5674: mov r11, r15
    r11 = v5335;

    // 0x140be5677: xor r11, rdx
    r11 = t167;

    // 0x140be567a: imul r11, rdx
    r11 = t168;

    // 0x140be567e: mov rcx, r11
    rcx = v5455;

    // 0x140be5681: shr rcx, 0x3c
    rcx = t169;

    // 0x140be5685: mov r14, r11
    r14 = v5455;

    // 0x140be5688: shr r14, 0x20
    r14 = t170;

    // 0x140be568c: shr r14, cl
    r14 = t171;

    // 0x140be5699: xor rcx, r9
    rcx = t172;

    // 0x140be569c: xor r14, r11
    r14 = t173;

    // 0x140be569f: imul r14, rdx
    r14 = t174;

    // 0x140be56a3: xor r14, rax
    r14 = t175;

    // 0x140be56b0: xor r9, r14
    r9 = t176;

    // 0x140be56ba: mov r10, r13
    r10 = v2794;

    // 0x140be56bd: mov r11, qword ptr [rbp - 0x20]
    r11 = v2813;

    // 0x140be56cc: add r12, r8
    r12 = v4900;

    // 0x140be56d9: sub rdx, r12
    rdx = t177;

    // 0x140be56e8: or r9, rcx
    r9 = t178;

    // 0x140be56eb: sete r9b
    r9 = t179;

    // 0x140be56ef: and r9b, r11b
    r9 = t180;

    // 0x140be56fc: mov rbx, r15
    rbx = v5335;

    // 0x140be56ff: xor rbx, r14
    rbx = t181;

    // 0x140be5702: imul rbx, r14
    rbx = t182;

    // 0x140be5706: mov rcx, rbx
    rcx = v5612;

    // 0x140be5709: shr rcx, 0x3c
    rcx = t183;

    // 0x140be570d: mov r13, rbx
    r13 = v5612;

    // 0x140be5710: shr r13, 0x20
    r13 = t184;

    // 0x140be5714: shr r13, cl
    r13 = t185;

    // 0x140be5717: xor r13, rbx
    r13 = t186;

    // 0x140be571a: imul r13, r14
    r13 = t187;

    // 0x140be571e: xor r13, rax
    r13 = t188;

    // 0x140be5734: sete r11b
    r11 = t189;

    // 0x140be573f: mov r14, r11
    r14 = v5675;

    // 0x140be574c: mov r11, r15
    r11 = v5335;

    // 0x140be574f: xor r11, r9
    r11 = t190;

    // 0x140be5752: imul r11, r9
    r11 = t191;

    // 0x140be5756: mov rcx, r11
    rcx = v5695;

    // 0x140be5759: shr rcx, 0x3c
    rcx = t192;

    // 0x140be575d: mov rbx, r11
    rbx = v5695;

    // 0x140be5760: shr rbx, 0x20
    rbx = t193;

    // 0x140be5764: shr rbx, cl
    rbx = t194;

    // 0x140be5767: xor rbx, r11
    rbx = t195;

    // 0x140be576a: imul rbx, r9
    rbx = t196;

    // 0x140be576e: xor rbx, rax
    rbx = t197;

    // 0x140be5771: sub rbx, r8
    rbx = t198;

    // 0x140be5774: sub rbx, rdi
    rbx = v5742;

    // 0x140be5777: sub rbx, rsi
    rbx = v5750;

    // 0x140be577a: sub rbx, rdx
    rbx = v5758;

    // 0x140be5787: add rax, rbx
    rax = t199;

    // 0x140be578a: add r12, qword ptr [rbp - 0x70]
    r12 = t200;

    // 0x140be578e: add r12, rdx
    r12 = v5784;

    // 0x140be5799: add r12, rax
    r12 = v5792;

    // 0x140be57b6: mov rax, r15
    rax = v5834;

    // 0x140be57b9: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3080;

    // 0x140be57c5: add rax, rcx
    rax = v5844;

    // 0x140be57c8: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3279;

    // 0x140be57cc: sub rsi, rax
    rsi = t201;

    // 0x140be57cf: mov r8, qword ptr [rbp - 0x48]
    r8 = v5216;

    // 0x140be57d3: mov rcx, r8
    rcx = v5876;

    // 0x140be57d6: or rcx, qword ptr [rbp - 0x58]
    rcx = v5188;

    // 0x140be57da: or rcx, qword ptr [rbp - 0x18]
    rcx = v4834;

    // 0x140be57de: mov rdi, rcx
    rdi = v5887;

    // 0x140be57e4: mov r11, r10
    r11 = v5526;

    // 0x140be57f1: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3614;

    // 0x140be57f8: mov r9, r10
    r9 = v5926;

    // 0x140be57fb: shr r9, cl
    r9 = t202;

    // 0x140be57fe: mov rcx, rsi
    rcx = v5868;

    // 0x140be5809: sub r9, rax
    r9 = t203;

    // 0x140be580c: add rax, rcx
    rax = v5858;

    // 0x140be580f: sub r9, rcx
    r9 = v5954;

    // 0x140be5812: or r14, qword ptr [rbp - 0x10]
    r14 = v5568;

    // 0x140be581a: add r9, rax
    r9 = v5962;

    // 0x140be581d: mov rax, qword ptr [rbp - 0xc8]
    rax = v3203;

    // 0x140be5824: add rax, qword ptr [rbp - 0x68]
    rax = v3116;

    // 0x140be5828: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3228;

    // 0x140be5833: add rax, rcx
    rax = v5999;

    // 0x140be5836: mov rdx, rcx
    rdx = v6009;

    // 0x140be5839: mov rcx, rax
    rcx = v6013;

    // 0x140be583c: mov rax, qword ptr [rbp - 0x40]
    rax = v3247;

    // 0x140be5840: sub rax, rdx
    rax = v6025;

    // 0x140be584b: add rax, rcx
    rax = v6023;

    // 0x140be5868: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3305;

    // 0x140be586f: imul rdx, rsi
    rdx = t204;

    // 0x140be5879: or rdi, r8
    rdi = v6092;

    // 0x140be587c: mov r8, rdi
    r8 = v6099;

    // 0x140be587f: imul r8, rsi
    r8 = v6084;

    // 0x140be588d: imul rax, r8
    rax = t205;

    // 0x140be5891: add rax, rdx
    rax = t206;

    // 0x140be589e: imul rdx, rsi
    rdx = t207;

    // 0x140be58a2: imul r8, rcx
    r8 = t208;

    // 0x140be58a6: add r8, rdx
    r8 = t209;

    // 0x140be58ad: add r8, rax
    r8 = v6118;

    // 0x140be58b0: mov rcx, r10
    rcx = v5926;

    // 0x140be58b3: mov rsi, r10
    rsi = v5926;

    // 0x140be58b6: shr rsi, 0x1d
    rsi = t210;

    // 0x140be58bf: mov r13d, esi
    r13 = t211;

    // 0x140be58c2: or r13d, eax
    r13 = t212;

    // 0x140be58c5: add eax, esi
    rax = t213;

    // 0x140be58c7: sub eax, r13d
    rax = t214;

    // 0x140be58ca: mov r14d, eax
    r14 = t214;

    // 0x140be58cd: shl rax, 0x1d
    rax = t215;

    // 0x140be58d1: and r10d, 0x1fffffff
    r10 = t216;

    // 0x140be58d8: or r10, rax
    r10 = t217;

    // 0x140be58db: mov rax, rcx
    rax = v6156;

    // 0x140be58de: mov edx, eax
    rdx = t218;

    // 0x140be58e0: dec ecx
    rcx = t219;

    // 0x140be58e8: and edx, r11d
    rdx = t220;

    // 0x140be58eb: mov ebx, esi
    rbx = t221;

    // 0x140be58ed: and ebx, r11d
    rbx = t222;

    // 0x140be58f0: and r14d, r11d
    r14 = t223;

    // 0x140be58f3: and ecx, r11d
    rcx = t224;

    // 0x140be58fa: seta al
    rax = t225;

    // 0x140be58fd: lea ecx, [rsi + rax]
    rcx = t226;

    // 0x140be5900: add ecx, 0x7ffff
    rcx = t227;

    // 0x140be5906: and ecx, r11d
    rcx = t228;

    // 0x140be5909: add r13d, eax
    r13 = t229;

    // 0x140be5913: sete dl
    rdx = t230;

    // 0x140be5916: and al, dl
    rax = t231;

    // 0x140be591b: seta dl
    rdx = t232;

    // 0x140be5928: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3738;

    // 0x140be592f: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4106;

    // 0x140be593a: or dl, al
    rdx = t233;

    // 0x140be5948: lea r11, [rbx + r12 + 0x6b0fd]
    r11 = t234;

    // 0x140be5950: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x140be595d: mov rax, qword ptr [rbp - 0x40]
    rax = v6050;

    // 0x140be596e: sbb dl, 0
    rdx = t235;

    // 0x140be597b: and rax, r10
    rax = t236;

    // 0x140be597e: neg dl
    rdx = t237;

    // 0x140be5980: movzx ecx, dl
    rcx = t238;

    // 0x140be5983: shl rcx, 0x3a
    rcx = t239;

    // 0x140be5987: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3322;

    // 0x140be598e: sub rax, rdx
    rax = t240;

    // 0x140be5991: add rax, rcx
    rax = t241;

    // 0x140be5994: mov r9, qword ptr [rbp - 0x28]
    r9 = v5978;

    // 0x140be599c: add rax, rdx
    rax = v6464;

    // 0x140be59a7: mov rax, qword ptr [rbp - 0x68]
    rax = v3116;

    // 0x140be59ab: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4003;

    // 0x140be59b5: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3190;

    // 0x140be59bd: add rax, rcx
    rax = v6507;

    // 0x140be59c0: mov rdx, rax
    rdx = v6525;

    // 0x140be59c3: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3163;

    // 0x140be59ca: sub r8, rcx
    r8 = v6535;

    // 0x140be59db: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2792;

    // 0x140be59df: add rcx, r8
    rcx = v6537;

    // 0x140be59e5: mov r10, qword ptr [rbp - 0x30]
    r10 = v5894;

    // 0x140be59ed: add rdx, rcx
    rdx = v6533;

    // 0x140be59f0: sub rax, rcx
    rax = v6564;

    // 0x140be5a04: add rcx, rdx
    rcx = v6578;

    // 0x140be5a1d: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3348;

    // 0x140be5a24: imul rcx, r8
    rcx = t242;

    // 0x140be5a28: imul rdi, r8
    rdi = v6631;

    // 0x140be5a36: imul rdx, rdi
    rdx = t243;

    // 0x140be5a3a: add rdx, rcx
    rdx = t244;

    // 0x140be5a47: imul rcx, r8
    rcx = t245;

    // 0x140be5a4b: imul rdi, rax
    rdi = t246;

    // 0x140be5a4f: add rdi, rcx
    rdi = t247;

    // 0x140be5a56: add rdi, rdx
    rdi = v6647;

    // 0x140be5a61: mov rax, qword ptr [rbp - 0x50]
    rax = v3292;

    // 0x140be5a65: sub r15, rax
    r15 = t248;

    // 0x140be5a6c: mov rdx, rsi
    rdx = v6519;

    // 0x140be5a6f: add r15, rax
    r15 = v6696;

    // 0x140be5a72: mov rax, qword ptr [rbp - 0x100]
    rax = v3363;

    // 0x140be5a79: sub rax, r15
    rax = t249;

    // 0x140be5a80: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3627;

    // 0x140be5a87: sub rcx, r15
    rcx = t250;

    // 0x140be5a8a: add r15, rax
    r15 = v6712;

    // 0x140be5a8d: sub rcx, rax
    rcx = v6736;

    // 0x140be5a94: add rcx, r15
    rcx = v6744;

    // 0x140be5aa9: add rax, qword ptr [rbp - 0x88]
    rax = t251;

    // 0x140be5abe: mov r10, qword ptr [rbp - 0x48]
    r10 = v5216;

    // 0x140be5ac6: add rcx, rax
    rcx = v6795;

    // 0x140be5adb: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4516;

    // 0x140be5ae2: imul rax, rsi
    rax = t252;

    // 0x140be5af0: imul rcx, rsi
    rcx = t253;

    // 0x140be5afe: lea rsi, [rcx + r8]
    rsi = t254;

    // 0x140be5b06: sub rcx, rsi
    rcx = v6838;

    // 0x140be5b13: lea rdi, [rcx + rdx]
    rdi = t255;

    // 0x140be5b1c: sub rcx, rdi
    rcx = v6850;

    // 0x140be5b1f: add rbx, rcx
    rbx = t256;

    // 0x140be5b27: sub rcx, rbx
    rcx = v6866;

    // 0x140be5b34: add r9, rcx
    r9 = t257;

    // 0x140be5b3b: sub rcx, r9
    rcx = v6886;

    // 0x140be5b3e: add rdx, rcx
    rdx = t258;

    // 0x140be5b46: sub rcx, rdx
    rcx = v6908;

    // 0x140be5b49: add rcx, r8
    rcx = t259;

    // 0x140be5b51: add rax, qword ptr [rbp - 0xd8]
    rax = t260;

    // 0x140be5b58: add rax, rsi
    rax = v6948;

    // 0x140be5b5b: add rax, rdi
    rax = v6956;

    // 0x140be5b5e: add rax, rbx
    rax = v6964;

    // 0x140be5b61: add rax, r9
    rax = v6972;

    // 0x140be5b64: add rax, rdx
    rax = v6980;

    // 0x140be5b67: add rax, rcx
    rax = v6988;

    // 0x140be5b74: add rcx, rax
    rcx = t261;

    // 0x140be5b77: add rcx, r11
    rcx = t262;

    // 0x140be5b81: pop rbp
    rbp = v2057;

    // 0x14042fb39: mov rsp, r12
    rsp = v6380;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5989;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6404;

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
    rsi = v6148;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6488;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6608;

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
    rbx = v6677;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6764;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14002223b: mov rsi, rcx
    rsi = v7048;

    // 0x140022248: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140022252: mov r10, rdx
    r10 = v7104;

    // 0x140022255: imul r10, r9
    r10 = t263;

    // 0x140022259: mov rbx, r10
    rbx = v7190;

    // 0x14002225c: shr rbx, 0x20
    rbx = t264;

    // 0x140022260: mov rcx, r10
    rcx = v7190;

    // 0x140022263: shr rcx, 0x3c
    rcx = t265;

    // 0x140022267: shr rbx, cl
    rbx = t266;

    // 0x14002226a: xor rbx, r10
    rbx = t267;

    // 0x14002226d: imul rbx, r9
    rbx = t268;

    // 0x140022271: xor rbx, rdx
    rbx = t269;

    // 0x140022277: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14002228a: imul rcx, rbx
    rcx = t270;

    // 0x140022298: xor rdi, rdx
    rdi = t271;

    // 0x14002229b: xor rdi, rcx
    rdi = t272;

    // 0x14002229e: imul rbx, rax
    rbx = t273;

    // 0x1400222a9: sub rax, rbx
    rax = t274;

    // 0x1400222ac: mov rcx, rdi
    rcx = v7265;

    // 0x1400222af: call rax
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

    // 0x1403b2d3b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1422474ef: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142247500: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140be4d8d: push rbp
    *(uint8_t*)0x7fff001fee37 = t331;
    *(uint8_t*)0x7fff001fee36 = t332;
    *(uint8_t*)0x7fff001fee35 = t333;
    *(uint8_t*)0x7fff001fee34 = t334;
    *(uint8_t*)0x7fff001fee33 = t335;
    *(uint8_t*)0x7fff001fee32 = t336;
    *(uint8_t*)0x7fff001fee31 = t337;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140be4db5: cmp r13, rax
    *(bytes<0>*)<sym> = 0x827ba4b5d32aa9d2;

    // 0x140be4dfb: cmp r13, rax
    *(bytes<0>*)<sym> = 0xddc1c72cd71439de;

    // 0x140be4e01: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2875;

    // 0x140be4e14: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x140be4e95: cmp r10, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x140be4e9e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140be4ea6: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3080;

    // 0x140be4ed6: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x96;
    *(uint8_t*)0x7fff001fedce = 0x96;
    *(uint8_t*)0x7fff001fedcd = 0x80;
    *(uint8_t*)0x7fff001fedcc = 0x7b;
    *(uint8_t*)0x7fff001fedcb = 0x4e;
    *(uint8_t*)0x7fff001fedca = 0x92;
    *(uint8_t*)0x7fff001fedc9 = 0x6a;
    *(uint64_t*)0x7fff001fedc8 = v3116;

    // 0x140be4ee0: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x69;
    *(uint8_t*)0x7fff001fed46 = 0x69;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0x84;
    *(uint8_t*)0x7fff001fed43 = 0xb1;
    *(uint8_t*)0x7fff001fed42 = 0x6d;
    *(uint8_t*)0x7fff001fed41 = 0x95;
    *(uint64_t*)0x7fff001fed40 = v3163;

    // 0x140be4eed: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3190;

    // 0x140be4ef5: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3203;

    // 0x140be4f07: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t359;
    *(uint8_t*)0x7fff001fed76 = t360;
    *(uint8_t*)0x7fff001fed75 = t361;
    *(uint8_t*)0x7fff001fed74 = t362;
    *(uint8_t*)0x7fff001fed73 = t363;
    *(uint8_t*)0x7fff001fed72 = t364;
    *(uint8_t*)0x7fff001fed71 = t365;
    *(uint64_t*)0x7fff001fed70 = v3228;

    // 0x140be4f16: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t366;
    *(uint8_t*)0x7fff001fedf6 = t367;
    *(uint8_t*)0x7fff001fedf5 = t368;
    *(uint8_t*)0x7fff001fedf4 = t369;
    *(uint8_t*)0x7fff001fedf3 = t370;
    *(uint8_t*)0x7fff001fedf2 = t371;
    *(uint8_t*)0x7fff001fedf1 = t372;
    *(uint64_t*)0x7fff001fedf0 = v3247;

    // 0x140be4f1e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x6;
    *(uint8_t*)0x7fff001fedc6 = 0x3;
    *(uint8_t*)0x7fff001fedc5 = 0xf3;
    *(uint8_t*)0x7fff001fedc4 = 0xd8;
    *(uint8_t*)0x7fff001fedc3 = 0x4f;
    *(uint8_t*)0x7fff001fedc2 = 0x16;
    *(uint8_t*)0x7fff001fedc1 = 0x82;
    *(uint64_t*)0x7fff001fedc0 = v3266;

    // 0x140be4f27: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t373;
    *(uint8_t*)0x7fff001fee0e = t374;
    *(uint8_t*)0x7fff001fee0d = t375;
    *(uint8_t*)0x7fff001fee0c = t376;
    *(uint8_t*)0x7fff001fee0b = t377;
    *(uint8_t*)0x7fff001fee0a = t378;
    *(uint8_t*)0x7fff001fee09 = t379;
    *(uint64_t*)0x7fff001fee08 = v3279;

    // 0x140be4f30: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t380;
    *(uint8_t*)0x7fff001fede6 = t381;
    *(uint8_t*)0x7fff001fede5 = t382;
    *(uint8_t*)0x7fff001fede4 = t383;
    *(uint8_t*)0x7fff001fede3 = t384;
    *(uint8_t*)0x7fff001fede2 = t385;
    *(uint8_t*)0x7fff001fede1 = t386;
    *(uint64_t*)0x7fff001fede0 = v3292;

    // 0x140be4f3c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t387;
    *(uint8_t*)0x7fff001fed66 = t388;
    *(uint8_t*)0x7fff001fed65 = t389;
    *(uint8_t*)0x7fff001fed64 = t390;
    *(uint8_t*)0x7fff001fed63 = t391;
    *(uint8_t*)0x7fff001fed62 = t392;
    *(uint8_t*)0x7fff001fed61 = t393;
    *(uint64_t*)0x7fff001fed60 = v3305;

    // 0x140be4f5b: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t394;
    *(uint8_t*)0x7fff001fed4e = t395;
    *(uint8_t*)0x7fff001fed4d = t396;
    *(uint8_t*)0x7fff001fed4c = t397;
    *(uint8_t*)0x7fff001fed4b = t398;
    *(uint8_t*)0x7fff001fed4a = t399;
    *(uint8_t*)0x7fff001fed49 = t400;
    *(uint64_t*)0x7fff001fed48 = v3322;

    // 0x140be4f6a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t401;
    *(uint8_t*)0x7fff001feda6 = t402;
    *(uint8_t*)0x7fff001feda5 = t403;
    *(uint8_t*)0x7fff001feda4 = t404;
    *(uint8_t*)0x7fff001feda3 = t405;
    *(uint8_t*)0x7fff001feda2 = t406;
    *(uint8_t*)0x7fff001feda1 = t407;
    *(uint64_t*)0x7fff001feda0 = v3335;

    // 0x140be4f79: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t408;
    *(uint8_t*)0x7fff001fed3e = t409;
    *(uint8_t*)0x7fff001fed3d = t410;
    *(uint8_t*)0x7fff001fed3c = t411;
    *(uint8_t*)0x7fff001fed3b = t412;
    *(uint8_t*)0x7fff001fed3a = t413;
    *(uint8_t*)0x7fff001fed39 = t414;
    *(uint64_t*)0x7fff001fed38 = v3348;

    // 0x140be4f90: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t415;
    *(uint8_t*)0x7fff001fed36 = t416;
    *(uint8_t*)0x7fff001fed35 = t417;
    *(uint8_t*)0x7fff001fed34 = t418;
    *(uint8_t*)0x7fff001fed33 = t419;
    *(uint8_t*)0x7fff001fed32 = t420;
    *(uint8_t*)0x7fff001fed31 = t421;
    *(uint64_t*)0x7fff001fed30 = v3363;

    // 0x140be4f9f: mov qword ptr [rcx + rdi], rdx
    *(uint64_t*)0x7fff001fed28 = v3376;

    // 0x140be4fc4: mov qword ptr [rdx + rdi], rbx
    *(uint8_t*)0x7fff001fed2f = t422;
    *(uint8_t*)0x7fff001fed2e = t423;
    *(uint8_t*)0x7fff001fed2d = t424;
    *(uint8_t*)0x7fff001fed2c = t425;
    *(uint8_t*)0x7fff001fed2b = t426;
    *(uint8_t*)0x7fff001fed2a = t427;
    *(uint8_t*)0x7fff001fed29 = t428;
    *(uint64_t*)0x7fff001fed28 = v3361;

    // 0x140be4fd8: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3320;

    // 0x140be5053: cmp r13, r9
    *(bytes<0>*)<sym> = 0xba620fb84982fc0f;

    // 0x140be5056: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140be5066: cmp r13, r9
    *(bytes<0>*)<sym> = 0xba620fb84982fc10;

    // 0x140be506f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3591;

    // 0x140be507a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t429;
    *(uint8_t*)0x7fff001fed8e = t430;
    *(uint8_t*)0x7fff001fed8d = t431;
    *(uint8_t*)0x7fff001fed8c = t432;
    *(uint8_t*)0x7fff001fed8b = t433;
    *(uint8_t*)0x7fff001fed8a = t434;
    *(uint8_t*)0x7fff001fed89 = t435;
    *(uint64_t*)0x7fff001fed88 = v3614;

    // 0x140be5085: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t436;
    *(uint8_t*)0x7fff001fed56 = t437;
    *(uint8_t*)0x7fff001fed55 = t438;
    *(uint8_t*)0x7fff001fed54 = t439;
    *(uint8_t*)0x7fff001fed53 = t440;
    *(uint8_t*)0x7fff001fed52 = t441;
    *(uint8_t*)0x7fff001fed51 = t442;
    *(uint64_t*)0x7fff001fed50 = v3627;

    // 0x140be50d0: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2813;

    // 0x140be50d7: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x6f;
    *(uint8_t*)0x7fff001fed7e = 0x52;
    *(uint8_t*)0x7fff001fed7d = 0x65;
    *(uint8_t*)0x7fff001fed7c = 0x57;
    *(uint8_t*)0x7fff001fed7b = 0x5a;
    *(uint8_t*)0x7fff001fed7a = 0xec;
    *(uint8_t*)0x7fff001fed79 = 0x9;
    *(uint64_t*)0x7fff001fed78 = v3738;

    // 0x140be5187: cmp r9, r8
    *(bytes<0>*)<sym> = v3928;

    // 0x140be5191: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140be51a5: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x84;
    *(uint8_t*)0x7fff001fed86 = 0x3e;
    *(uint8_t*)0x7fff001fed85 = 0x5;
    *(uint8_t*)0x7fff001fed84 = 0x99;
    *(uint8_t*)0x7fff001fed83 = 0x25;
    *(uint8_t*)0x7fff001fed82 = 0xcd;
    *(uint8_t*)0x7fff001fed81 = 0x80;
    *(uint64_t*)0x7fff001fed80 = v4003;

    // 0x140be5201: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x2;
    *(uint8_t*)0x7fff001fed91 = 0x22;
    *(uint64_t*)0x7fff001fed90 = v4106;

    // 0x140be5330: cmp r14, rcx
    *(bytes<0>*)<sym> = t443;

    // 0x140be535e: and r10d, edi
    *(bytes<0>*)<sym> = t444;

    // 0x140be5361: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t445;
    *(uint8_t*)0x7fff001fed9e = t446;
    *(uint8_t*)0x7fff001fed9d = t447;
    *(uint8_t*)0x7fff001fed9c = t448;
    *(uint8_t*)0x7fff001fed9b = t449;
    *(uint8_t*)0x7fff001fed9a = t450;
    *(uint8_t*)0x7fff001fed99 = t451;
    *(uint64_t*)0x7fff001fed98 = v4516;

    // 0x140be5446: cmp r15, rcx
    *(bytes<0>*)<sym> = t452;

    // 0x140be5479: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4834;

    // 0x140be559f: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5188;

    // 0x140be55b8: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5216;

    // 0x140be55eb: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t453;
    *(uint8_t*)0x7fff001fedae = t454;
    *(uint8_t*)0x7fff001fedad = t455;
    *(uint8_t*)0x7fff001fedac = t456;
    *(uint8_t*)0x7fff001fedab = t457;
    *(uint8_t*)0x7fff001fedaa = t458;
    *(uint8_t*)0x7fff001feda9 = t459;
    *(uint64_t*)0x7fff001feda8 = v5287;

    // 0x140be56c4: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x140be56e0: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5568;

    // 0x140be572b: cmp r13, rcx
    *(bytes<0>*)<sym> = t460;

    // 0x140be5791: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5682;

    // 0x140be57e7: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x35;
    *(uint8_t*)0x7fff001fedbe = 0xe1;
    *(uint8_t*)0x7fff001fedbd = 0x44;
    *(uint8_t*)0x7fff001fedbc = 0xf7;
    *(uint8_t*)0x7fff001fedbb = 0x18;
    *(uint8_t*)0x7fff001fedba = 0xe1;
    *(uint8_t*)0x7fff001fedb9 = 0x8b;
    *(uint64_t*)0x7fff001fedb8 = v5526;

    // 0x140be5801: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5894;

    // 0x140be5847: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5978;

    // 0x140be584e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x96;
    *(uint8_t*)0x7fff001fedf6 = 0x96;
    *(uint8_t*)0x7fff001fedf5 = 0x80;
    *(uint8_t*)0x7fff001fedf4 = 0x7b;
    *(uint8_t*)0x7fff001fedf3 = 0x4e;
    *(uint8_t*)0x7fff001fedf2 = 0x92;
    *(uint8_t*)0x7fff001fedf1 = 0x6a;
    *(uint64_t*)0x7fff001fedf0 = v6050;

    // 0x140be58bf: mov r13d, esi
    *(bytes<0>*)<sym> = t461;

    // 0x140be58c2: or r13d, eax
    *(bytes<0>*)<sym> = t462;

    // 0x140be58c5: add eax, esi
    *(bytes<0>*)<sym> = t463;

    // 0x140be58c7: sub eax, r13d
    *(bytes<0>*)<sym> = t464;

    // 0x140be58d1: and r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t465;

    // 0x140be58de: mov edx, eax
    *(bytes<0>*)<sym> = t466;

    // 0x140be58e0: dec ecx
    *(bytes<0>*)<sym> = t467;

    // 0x140be58e8: and edx, r11d
    *(bytes<0>*)<sym> = t468;

    // 0x140be58eb: mov ebx, esi
    *(bytes<0>*)<sym> = t461;

    // 0x140be58ed: and ebx, r11d
    *(bytes<0>*)<sym> = t469;

    // 0x140be58f0: and r14d, r11d
    *(bytes<0>*)<sym> = t470;

    // 0x140be58f3: and ecx, r11d
    *(bytes<0>*)<sym> = t471;

    // 0x140be58f8: cmp edx, ecx
    *(bytes<0>*)<sym> = t472;

    // 0x140be58fd: lea ecx, [rsi + rax]
    *(bytes<0>*)<sym> = t473;

    // 0x140be5900: add ecx, 0x7ffff
    *(bytes<0>*)<sym> = t474;

    // 0x140be5906: and ecx, r11d
    *(bytes<0>*)<sym> = t475;

    // 0x140be5909: add r13d, eax
    *(bytes<0>*)<sym> = t476;

    // 0x140be590c: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = t477;

    // 0x140be5918: cmp r14d, ecx
    *(bytes<0>*)<sym> = t478;

    // 0x140be5936: mov qword ptr [rsi + r11], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x22;
    *(uint64_t*)0x7fff001ff008 = v6348;

    // 0x140be593c: cmp ecx, ebx
    *(bytes<0>*)<sym> = t479;

    // 0x140be5954: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t480;
    *(uint8_t*)0x7fff001fee46 = t481;
    *(uint8_t*)0x7fff001fee45 = t482;
    *(uint8_t*)0x7fff001fee44 = t483;
    *(uint8_t*)0x7fff001fee43 = t484;
    *(uint8_t*)0x7fff001fee42 = t485;
    *(uint8_t*)0x7fff001fee41 = t486;
    *(uint64_t*)0x7fff001fee40 = v6378;

    // 0x140be5958: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v5989;

    // 0x140be5961: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x96;
    *(uint8_t*)0x7fff001fee76 = 0x96;
    *(uint8_t*)0x7fff001fee75 = 0x80;
    *(uint8_t*)0x7fff001fee74 = 0x7b;
    *(uint8_t*)0x7fff001fee73 = 0x4e;
    *(uint8_t*)0x7fff001fee72 = 0x92;
    *(uint8_t*)0x7fff001fee71 = 0x6a;
    *(uint64_t*)0x7fff001fee70 = v6404;

    // 0x140be5966: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t487;
    *(uint8_t*)0x7fff001feece = t488;
    *(uint8_t*)0x7fff001feecd = t489;
    *(uint8_t*)0x7fff001feecc = t490;
    *(uint8_t*)0x7fff001feecb = t491;
    *(uint8_t*)0x7fff001feeca = t492;
    *(uint8_t*)0x7fff001feec9 = t493;
    *(uint64_t*)0x7fff001feec8 = v6148;

    // 0x140be5980: movzx ecx, dl
    *(bytes<0>*)<sym> = t494;
    *(bytes<0>*)<sym> = t495;

    // 0x140be599f: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t496;
    *(uint8_t*)0x7fff001fef2e = t497;
    *(uint8_t*)0x7fff001fef2d = t498;
    *(uint8_t*)0x7fff001fef2c = t499;
    *(uint8_t*)0x7fff001fef2b = t500;
    *(uint8_t*)0x7fff001fef2a = t501;
    *(uint8_t*)0x7fff001fef29 = t502;
    *(uint64_t*)0x7fff001fef28 = v6488;

    // 0x140be5a07: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x96;
    *(uint8_t*)0x7fff001fef36 = 0x96;
    *(uint8_t*)0x7fff001fef35 = 0x80;
    *(uint8_t*)0x7fff001fef34 = 0x7b;
    *(uint8_t*)0x7fff001fef33 = 0x4e;
    *(uint8_t*)0x7fff001fef32 = 0x92;
    *(uint8_t*)0x7fff001fef31 = 0x6a;
    *(uint64_t*)0x7fff001fef30 = v6608;

    // 0x140be5a59: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t503;
    *(uint8_t*)0x7fff001fef96 = t504;
    *(uint8_t*)0x7fff001fef95 = t505;
    *(uint8_t*)0x7fff001fef94 = t506;
    *(uint8_t*)0x7fff001fef93 = t507;
    *(uint8_t*)0x7fff001fef92 = t508;
    *(uint8_t*)0x7fff001fef91 = t509;
    *(uint64_t*)0x7fff001fef90 = v6677;

    // 0x140be5a97: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t510;
    *(uint8_t*)0x7fff001fefb6 = t511;
    *(uint8_t*)0x7fff001fefb5 = t512;
    *(uint8_t*)0x7fff001fefb4 = t513;
    *(uint8_t*)0x7fff001fefb3 = t514;
    *(uint8_t*)0x7fff001fefb2 = t515;
    *(uint8_t*)0x7fff001fefb1 = t516;
    *(uint64_t*)0x7fff001fefb0 = v6764;

    // 0x140be5ac9: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6809;

    // 0x14042fb3c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xfb;
    *(uint64_t*)0x7fff001fee38 = 0x14042fb41;

    // 0x14042fb49: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xfb;
    *(uint64_t*)0x7fff001feff8 = 0x14042fb4d;

    // 0x140022232: push r14
    *(uint8_t*)0x7fff001feff7 = t517;
    *(uint8_t*)0x7fff001feff6 = t518;
    *(uint8_t*)0x7fff001feff5 = t519;
    *(uint8_t*)0x7fff001feff4 = t520;
    *(uint8_t*)0x7fff001feff3 = t521;
    *(uint8_t*)0x7fff001feff2 = t522;
    *(uint8_t*)0x7fff001feff1 = t523;
    *(uint64_t*)0x7fff001feff0 = v7060;

    // 0x140022234: push rsi
    *(uint8_t*)0x7fff001fefef = t524;
    *(uint8_t*)0x7fff001fefee = t525;
    *(uint8_t*)0x7fff001fefed = t526;
    *(uint8_t*)0x7fff001fefec = t527;
    *(uint8_t*)0x7fff001fefeb = t528;
    *(uint8_t*)0x7fff001fefea = t529;
    *(uint8_t*)0x7fff001fefe9 = t530;
    *(uint64_t*)0x7fff001fefe8 = v7068;

    // 0x140022235: push rdi
    *(uint8_t*)0x7fff001fefe7 = t531;
    *(uint8_t*)0x7fff001fefe6 = t532;
    *(uint8_t*)0x7fff001fefe5 = t533;
    *(uint8_t*)0x7fff001fefe4 = t534;
    *(uint8_t*)0x7fff001fefe3 = t535;
    *(uint8_t*)0x7fff001fefe2 = t536;
    *(uint8_t*)0x7fff001fefe1 = t537;
    *(uint64_t*)0x7fff001fefe0 = v7100;

    // 0x140022236: push rbx
    *(uint8_t*)0x7fff001fefdf = t538;
    *(uint8_t*)0x7fff001fefde = t539;
    *(uint8_t*)0x7fff001fefdd = t540;
    *(uint8_t*)0x7fff001fefdc = t541;
    *(uint8_t*)0x7fff001fefdb = t542;
    *(uint8_t*)0x7fff001fefda = t543;
    *(uint8_t*)0x7fff001fefd9 = t544;
    *(uint64_t*)0x7fff001fefd8 = v7098;

    // 0x140022274: mov qword ptr [rsi], r8
    *(uint8_t*)0x600000000407 = 0x96;
    *(uint8_t*)0x600000000406 = 0x96;
    *(uint8_t*)0x600000000405 = 0x80;
    *(uint8_t*)0x600000000404 = 0x7b;
    *(uint8_t*)0x600000000403 = 0x4e;
    *(uint8_t*)0x600000000402 = 0x92;
    *(uint8_t*)0x600000000401 = 0x6a;
    *(uint64_t*)0x600000000400 = v7054;

    // 0x1400222af: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x22;
    *(uint64_t*)0x7fff001fefa8 = 0x1400222b1;

    // 0x501e8958953e5198: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t545;
    *(uint8_t*)0x501e8958953e5198 = t545;

    // 0x501e8958953e519a: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t546;
    *(uint8_t*)0x501e8958953e5198 = t546;

    // 0x501e8958953e519c: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t547;
    *(uint8_t*)0x501e8958953e5198 = t547;

    // 0x501e8958953e519e: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t548;
    *(uint8_t*)0x501e8958953e5198 = t548;

    // 0x501e8958953e51a0: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t549;
    *(uint8_t*)0x501e8958953e5198 = t549;

    // 0x501e8958953e51a2: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t550;
    *(uint8_t*)0x501e8958953e5198 = t550;

    // 0x501e8958953e51a4: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t551;
    *(uint8_t*)0x501e8958953e5198 = t551;

    // 0x501e8958953e51a6: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t552;
    *(uint8_t*)0x501e8958953e5198 = t552;

    // 0x501e8958953e51a8: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t553;
    *(uint8_t*)0x501e8958953e5198 = t553;

    // 0x501e8958953e51aa: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t554;
    *(uint8_t*)0x501e8958953e5198 = t554;

    // 0x501e8958953e51ac: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t555;
    *(uint8_t*)0x501e8958953e5198 = t555;

    // 0x501e8958953e51ae: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t556;
    *(uint8_t*)0x501e8958953e5198 = t556;

    // 0x501e8958953e51b0: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t557;
    *(uint8_t*)0x501e8958953e5198 = t557;

    // 0x501e8958953e51b2: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t558;
    *(uint8_t*)0x501e8958953e5198 = t558;

    // 0x501e8958953e51b4: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t559;
    *(uint8_t*)0x501e8958953e5198 = t559;

    // 0x501e8958953e51b6: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t560;
    *(uint8_t*)0x501e8958953e5198 = t560;

    // 0x501e8958953e51b8: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t561;
    *(uint8_t*)0x501e8958953e5198 = t561;

    // 0x501e8958953e51ba: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t562;
    *(uint8_t*)0x501e8958953e5198 = t562;

    // 0x501e8958953e51bc: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t563;
    *(uint8_t*)0x501e8958953e5198 = t563;

    // 0x501e8958953e51be: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t564;
    *(uint8_t*)0x501e8958953e5198 = t564;

    // 0x501e8958953e51c0: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t565;
    *(uint8_t*)0x501e8958953e5198 = t565;

    // 0x501e8958953e51c2: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t566;
    *(uint8_t*)0x501e8958953e5198 = t566;

    // 0x501e8958953e51c4: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t567;
    *(uint8_t*)0x501e8958953e5198 = t567;

    // 0x501e8958953e51c6: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t568;
    *(uint8_t*)0x501e8958953e5198 = t568;

    // 0x501e8958953e51c8: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t569;
    *(uint8_t*)0x501e8958953e5198 = t569;

    // 0x501e8958953e51ca: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t570;
    *(uint8_t*)0x501e8958953e5198 = t570;

    // 0x501e8958953e51cc: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t571;
    *(uint8_t*)0x501e8958953e5198 = t571;

    // 0x501e8958953e51ce: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t572;
    *(uint8_t*)0x501e8958953e5198 = t572;

    // 0x501e8958953e51d0: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t573;
    *(uint8_t*)0x501e8958953e5198 = t573;

    // 0x501e8958953e51d2: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t574;
    *(uint8_t*)0x501e8958953e5198 = t574;

    // 0x501e8958953e51d4: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t575;
    *(uint8_t*)0x501e8958953e5198 = t575;

    // 0x501e8958953e51d6: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t576;
    *(uint8_t*)0x501e8958953e5198 = t576;

    // 0x501e8958953e51d8: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t577;
    *(uint8_t*)0x501e8958953e5198 = t577;

    // 0x501e8958953e51da: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t578;
    *(uint8_t*)0x501e8958953e5198 = t578;

    // 0x501e8958953e51dc: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t579;
    *(uint8_t*)0x501e8958953e5198 = t579;

    // 0x501e8958953e51de: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t580;
    *(uint8_t*)0x501e8958953e5198 = t580;

    // 0x501e8958953e51e0: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t581;
    *(uint8_t*)0x501e8958953e5198 = t581;

    // 0x501e8958953e51e2: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t582;
    *(uint8_t*)0x501e8958953e5198 = t582;

    // 0x501e8958953e51e4: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t583;
    *(uint8_t*)0x501e8958953e5198 = t583;

    // 0x501e8958953e51e6: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t584;
    *(uint8_t*)0x501e8958953e5198 = t584;

    // 0x501e8958953e51e8: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t585;
    *(uint8_t*)0x501e8958953e5198 = t585;

    // 0x501e8958953e51ea: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t586;
    *(uint8_t*)0x501e8958953e5198 = t586;

    // 0x501e8958953e51ec: add byte ptr [rax], al
    *(uint8_t*)0x501e8958953e5198 = t587;
    *(uint8_t*)0x501e8958953e5198 = t587;
```
