# Devirtualized pseudocode — chain driver_1403dc063

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dc063` |
| seed | `0xbe08909b939a7d52` |
| insns_emulated | `3617` |
| expected_insns | `993` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf82ed3b1245df99a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 975 |
| raw mem_writes | 6262 |
| stmts after lifting | 2261 |
| constant-only writes before fold | 1057 |
| constant-only writes after fold  | 1057 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 543 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0x974170a781aef55c
   rcx = 0xe6e3e35b9d36a3b6
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xf82ed3b1245df99c
```

## CSE common sub-expressions

```
    t1 = (v3873 - v3866)
    t2 = (v3883 + v3875)
    t3 = (v3895 + v3905)
    t4 = (v3949 - v3941)
    t5 = (v3959 + v3951)
    t6 = (v4022 - v4032)
    t7 = (v4044 + v4036)
    t8 = (v4032 + v3941)
    t9 = (v4054 + v4062)
   t10 = zext<?>(v4223)
   t11 = (v4228 ^ v4226)
   t12 = (v4232 * v4226)
   t13 = (v4243 >> 0x3c)
   t14 = (v4252 >> 0x20)
   t15 = (v4254 >> (zext<64>(extract<7:0>(v4245)) & 0x3f))
   t16 = (v4281 ^ v4268)
   t17 = (v4285 * v4268)
   t18 = (v4296 >> 0x3c)
   t19 = (v4305 >> 0x20)
   t20 = (v4307 >> (zext<64>(extract<7:0>(v4298)) & 0x3f))
   t21 = (v4261 ^ v4239)
   t22 = (v4321 * v4226)
   t23 = (v4314 ^ v4292)
   t24 = (v4332 * v4268)
   t25 = (v4345 ^ v4343)
   t26 = (v4347 * v4343)
   t27 = (v4358 >> 0x3c)
   t28 = (v4367 >> 0x20)
   t29 = (v4369 >> (zext<64>(extract<7:0>(v4360)) & 0x3f))
   t30 = (v4376 ^ v4354)
   t31 = (v4383 * v4343)
   t32 = (v4339 ^ v4328)
   t33 = (v4433 + v4415)
   t34 = (v4390 ^ v4328)
   t35 = (v4450 ^ v4443)
   t36 = concat(0x0, ((v4464 == 0) ? 0x1 : 0x0))
   t37 = (v4492 ^ v4479)
   t38 = (v4494 * v4479)
   t39 = (v4505 >> 0x3c)
   t40 = (v4514 >> 0x20)
   t41 = (v4516 >> (zext<64>(extract<7:0>(v4507)) & 0x3f))
   t42 = (v4523 ^ v4501)
   t43 = (v4530 * v4479)
   t44 = (v4537 ^ v4328)
   t45 = (v4548 ^ v4541)
   t46 = concat(0x0, ((v4562 == 0) ? 0x1 : 0x0))
   t47 = (v4557 | v4459)
   t48 = concat(0x0, ((v4589 == 1) ? 0x1 : 0x0))
   t49 = (v4610 ^ v4608)
   t50 = (v4612 * v4608)
   t51 = (v4623 >> 0x3c)
   t52 = (v4632 >> 0x20)
   t53 = (v4634 >> (zext<64>(extract<7:0>(v4625)) & 0x3f))
   t54 = (v4641 ^ v4619)
   t55 = (v4661 * v4608)
   t56 = (v4668 ^ v4328)
   t57 = concat(0x0, ((v4694 == 0) ? 0x1 : 0x0))
   t58 = concat(0x0, ((v4694 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v4713)
   t60 = (v4738 ^ v4734)
   t61 = (v4740 * v4734)
   t62 = (v4751 >> 0x3c)
   t63 = (v4760 >> 0x20)
   t64 = (v4762 >> (zext<64>(extract<7:0>(v4753)) & 0x3f))
   t65 = (v4769 ^ v4747)
   t66 = (v4785 ^ v4783)
   t67 = (v4787 * v4783)
   t68 = (v4798 >> 0x3c)
   t69 = (v4807 >> 0x20)
   t70 = (v4809 >> (zext<64>(extract<7:0>(v4800)) & 0x3f))
   t71 = (v4776 * v4734)
   t72 = (v4816 ^ v4794)
   t73 = (v4827 * v4783)
   t74 = (v4823 ^ v4834)
   t75 = (v4847 ^ v4845)
   t76 = (v4849 * v4845)
   t77 = (v4860 >> 0x3c)
   t78 = (v4869 >> 0x20)
   t79 = (v4871 >> (zext<64>(extract<7:0>(v4862)) & 0x3f))
   t80 = (v4885 ^ v4838)
   t81 = (v4878 ^ v4856)
   t82 = (v4894 * v4845)
   t83 = (v4901 ^ v4834)
   t84 = (v4912 ^ v4905)
   t85 = (v4435 * v4721)
   t86 = (v4914 | v4887)
   t87 = concat(0x0, ((v4937 == 1) ? 0x1 : 0x0))
   t88 = (v4954 ^ v4952)
   t89 = (v4956 * v4952)
   t90 = (v4967 >> 0x3c)
   t91 = (v4976 >> 0x20)
   t92 = (v4978 >> (zext<64>(extract<7:0>(v4969)) & 0x3f))
   t93 = (v4985 ^ v4963)
   t94 = (v4992 * v4952)
   t95 = (v4999 ^ v4834)
   t96 = (v5010 ^ v5003)
   t97 = concat(0x0, ((v5017 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v5034)
   t99 = (v5057 ^ v5055)
  t100 = (v5059 * v5055)
  t101 = (v5070 >> 0x3c)
  t102 = (v5079 >> 0x20)
  t103 = (v5081 >> (zext<64>(extract<7:0>(v5072)) & 0x3f))
  t104 = (v5088 ^ v5066)
  t105 = (v5095 * v5055)
  t106 = (v5102 ^ v4834)
  t107 = (v5124 - v4921)
  t108 = (v5134 + v5126)
  t109 = (v5136 * v5042)
  t110 = (v5144 + v4921)
  t111 = (v5160 ^ v5156)
  t112 = (v5162 * v5156)
  t113 = (v5173 >> 0x3c)
  t114 = (v5182 >> 0x20)
  t115 = (v5184 >> (zext<64>(extract<7:0>(v5175)) & 0x3f))
  t116 = (v5200 ^ v5198)
  t117 = (v5202 * v5198)
  t118 = (v5213 >> 0x3c)
  t119 = (v5222 >> 0x20)
  t120 = (v5224 >> (zext<64>(extract<7:0>(v5215)) & 0x3f))
  t121 = (v5191 ^ v5169)
  t122 = (v5238 * v5156)
  t123 = (v5231 ^ v5209)
  t124 = (v5249 * v5198)
  t125 = (v5256 ^ v5245)
  t126 = (v5267 ^ v5260)
  t127 = (v5278 ^ v5276)
  t128 = (v5280 * v5276)
  t129 = (v5291 >> 0x3c)
  t130 = (v5300 >> 0x20)
  t131 = (v5302 >> (zext<64>(extract<7:0>(v5293)) & 0x3f))
  t132 = (v5309 ^ v5287)
  t133 = (v5316 * v5276)
  t134 = (v5323 ^ v5245)
  t135 = (v5334 ^ v5327)
  t136 = (v5367 - v5148)
  t137 = (v5336 | v5269)
  t138 = concat(extract<63:8>(v5269), ((v5386 == 1) ? 0x1 : 0x0))
  t139 = (v5392 ^ v5390)
  t140 = (v5394 * v5390)
  t141 = (v5405 >> 0x3c)
  t142 = (v5414 >> 0x20)
  t143 = (v5416 >> (zext<64>(extract<7:0>(v5407)) & 0x3f))
  t144 = (v5423 ^ v5401)
  t145 = (v5430 * v5390)
  t146 = concat(0x0, (0x1 & ((v5386 == 1) ? 0x1 : 0x0)))
  t147 = (v5437 ^ v5245)
  t148 = concat(0x0, ((v5472 == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v5479)
  t150 = (v5484 ^ v5482)
  t151 = (v5486 * v5482)
  t152 = (v5497 >> 0x3c)
  t153 = (v5506 >> 0x20)
  t154 = (v5508 >> (zext<64>(extract<7:0>(v5499)) & 0x3f))
  t155 = zext<?>(v5522)
  t156 = (v5515 ^ v5493)
  t157 = (v5543 * v5482)
  t158 = (v5550 ^ v5245)
  t159 = (v5572 - v5148)
  t160 = (v5574 - v5377)
  t161 = (v5632 + v5582)
  t162 = (v5634 * v5530)
  t163 = (v5377 + v5787)
  t164 = (v5802 + v5148)
  t165 = (v5806 - v5804)
  t166 = (v5986 - v5148)
  t167 = (v5993 - v5377)
  t168 = (v6001 - v5787)
  t169 = (v6009 - v5829)
  t170 = (v6025 + v6017)
  t171 = (v5804 + v5829)
  t172 = (v6064 - v6056)
  t173 = (v5148 + v2792)
  t174 = (v6074 + v5802)
  t175 = (v6082 + v5829)
  t176 = (v6106 + v6098)
  t177 = (v6143 | v6145)
  t178 = (v6174 | v4932)
  t179 = concat(0x0, ((v6181 == 0) ? 0x1 : 0x0))
  t180 = (v6198 ^ v2956)
  t181 = zext<?>(v6237)
  t182 = (v6238 | v6154)
  t183 = (v6245 * v6263)
  t184 = (v6269 * v6265)
  t185 = (v6265 * v6275)
  t186 = (v6277 + v6263)
  t187 = (v6289 - v6206)
  t188 = (v6206 - v6263)
  t189 = (v6351 + v6271)
  t190 = (v6281 + v6369)
  t191 = (v6271 - v6369)
  t192 = (v6263 * v6275)
  t193 = (v6389 + v6381)
  t194 = (v6436 ^ v6432)
  t195 = (v6438 * v6432)
  t196 = (v6449 >> 0x3c)
  t197 = (v6458 >> 0x20)
  t198 = (v6460 >> (zext<64>(extract<7:0>(v6451)) & 0x3f))
  t199 = (v6467 ^ v6445)
  t200 = (v6510 * v6432)
  t201 = (v6523 ^ v6521)
  t202 = (v6525 * v6521)
  t203 = (v6536 >> 0x3c)
  t204 = (v6545 >> 0x20)
  t205 = (v6547 >> (zext<64>(extract<7:0>(v6538)) & 0x3f))
  t206 = (v6554 ^ v6532)
  t207 = (v6561 * v6521)
  t208 = (v6568 ^ v6517)
  t209 = (v6579 | v4696)
  t210 = (v6588 | v6581)
  t211 = (v6607 ^ v6572)
  t212 = (v6616 * v6609)
  t213 = (v6609 * v6622)
  t214 = (v6632 + v6618)
  t215 = (v6590 | v5035)
  t216 = (v6646 * v6638)
  t217 = (v6618 - v6653)
  t218 = (v6599 + v6657)
  t219 = (v6657 - v6673)
  t220 = (v6685 + v6677)
  t221 = (v6709 * v6693)
  t222 = (v6701 - v6711)
  t223 = (v6715 + v6628)
  t224 = (v6673 + v6653)
  t225 = (v6638 - v6731)
  t226 = (v6731 + v6624)
  t227 = (v6739 - v6711)
  t228 = (v6693 - v6711)
  t229 = (v6747 + v6711)
  t230 = (v6755 - v6779)
  t231 = (v6763 - v6779)
  t232 = (v6771 + v6779)
  t233 = (v6827 + v6819)
  t234 = (v6849 ^ v6572)
  t235 = (v6858 + v6851)
  t236 = zext<?>(v6906)
  t237 = zext<?>(v6909)
  t238 = (v6935 >> 0x19)
  t239 = concat(0x0, (((~(v6953) & ~(v6957)) == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v6978)
  t241 = zext<?>(v6987)
  t242 = zext<?>(v6996)
  t243 = (v6988 << 0x19)
  t244 = (v6910 | v7004)
  t245 = (v6860 >> 0x32)
  t246 = zext<?>(v7034)
  t247 = concat(0x0, (((~(v7052) & ~(v7056)) == 1) ? 0x1 : 0x0))
  t248 = concat(0x0, ((v7124 == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v7128)
  t250 = zext<?>(v7136)
  t251 = zext<?>(v7144)
  t252 = (v7153 & v7011)
  t253 = (v7145 << 0x32)
  t254 = (v7155 | v7162)
  t255 = (v7176 * v7169)
  t256 = (v7184 + v7178)
  t257 = (v7192 * v7236)
  t258 = (v7226 - v7238)
  t259 = (v7211 + v7242)
  t260 = (v7250 * v7258)
  t261 = (v7232 - v7238)
  t262 = (v7264 - v7260)
  t263 = (v7282 * v7290)
  t264 = (v7296 + v7292)
  t265 = (v7292 - v7308)
  t266 = (v7320 + v7312)
  t267 = (v7272 + v7182)
  t268 = (v7351 * v7343)
  t269 = (v7242 - v7260)
  t270 = (v7357 - v7353)
  t271 = (v7365 + v7182)
  t272 = (v7238 + v6872)
  t273 = (v7385 + v7260)
  t274 = (v7343 - v7353)
  t275 = (v7393 + v7353)
  t276 = (v7401 - v7381)
  t277 = (v7409 + v7381)
  t278 = (v7433 + v7425)
  t279 = (v7509 + v4415)
  t280 = (v7517 * v7236)
  t281 = (v7529 - v7525)
  t282 = (v7531 * v7258)
  t283 = (v7507 - v7525)
  t284 = (v7555 - v7541)
  t285 = (v7571 + v7563)
  t286 = (v7563 + v5554)
  t287 = (v7581 - v7591)
  t288 = (v7603 + v7595)
  t289 = (v7605 * v5523)
  t290 = (v7541 + v7525)
  t291 = (v7573 - v7591)
  t292 = (v7617 + v7591)
  t293 = (v7625 - v7613)
  t294 = (v7633 + v7613)
  t295 = (v7657 + v7649)
  t296 = (v7690 + v5106)
  t297 = (v7692 * v7539)
  t298 = (v7547 + v7700)
  t299 = (v7290 * v7723)
  t300 = (v7729 + v7723)
  t301 = (v7725 + v2928)
  t302 = (v7749 + v7308)
  t303 = (v7781 + v7773)
  t304 = (v7783 + v6124)
  t305 = (v7955 * v7953)
  t306 = (v7961 >> 0x20)
  t307 = (v7970 >> 0x3c)
  t308 = (v7963 >> (zext<64>(extract<7:0>(v7972)) & 0x3f))
  t309 = (v7979 ^ v7957)
  t310 = (v7986 * v7953)
  t311 = (v7993 ^ v7951)
  t312 = (v8004 * v7997)
  t313 = (v8010 ^ v7951)
  t314 = (v8012 ^ v8006)
  t315 = (v8026 * v7997)
  t316 = (v8032 ^ v8028)
  t317 = (v8041 * v7997)
  t318 = (v8047 - v8043)
  t319 = extract<63:56>(v2048)
  t320 = extract<55:48>(v2048)
  t321 = extract<47:40>(v2048)
  t322 = extract<39:32>(v2048)
  t323 = extract<31:24>(v2048)
  t324 = extract<23:16>(v2048)
  t325 = extract<15:8>(v2048)
  t326 = extract<63:56>(v2050)
  t327 = extract<55:48>(v2050)
  t328 = extract<47:40>(v2050)
  t329 = extract<39:32>(v2050)
  t330 = extract<31:24>(v2050)
  t331 = extract<23:16>(v2050)
  t332 = extract<15:8>(v2050)
  t333 = extract<63:56>(v2054)
  t334 = extract<55:48>(v2054)
  t335 = extract<47:40>(v2054)
  t336 = extract<39:32>(v2054)
  t337 = extract<31:24>(v2054)
  t338 = extract<23:16>(v2054)
  t339 = extract<15:8>(v2054)
  t340 = extract<63:56>(v2058)
  t341 = extract<55:48>(v2058)
  t342 = extract<47:40>(v2058)
  t343 = extract<39:32>(v2058)
  t344 = extract<31:24>(v2058)
  t345 = extract<23:16>(v2058)
  t346 = extract<15:8>(v2058)
  t347 = extract<63:56>(v2056)
  t348 = extract<55:48>(v2056)
  t349 = extract<47:40>(v2056)
  t350 = extract<39:32>(v2056)
  t351 = extract<31:24>(v2056)
  t352 = extract<23:16>(v2056)
  t353 = extract<15:8>(v2056)
  t354 = extract<63:56>(v2051)
  t355 = extract<55:48>(v2051)
  t356 = extract<47:40>(v2051)
  t357 = extract<39:32>(v2051)
  t358 = extract<31:24>(v2051)
  t359 = extract<23:16>(v2051)
  t360 = extract<15:8>(v2051)
  t361 = extract<63:56>(v2053)
  t362 = extract<55:48>(v2053)
  t363 = extract<47:40>(v2053)
  t364 = extract<39:32>(v2053)
  t365 = extract<31:24>(v2053)
  t366 = extract<23:16>(v2053)
  t367 = extract<15:8>(v2053)
  t368 = extract<63:56>(v2055)
  t369 = extract<55:48>(v2055)
  t370 = extract<47:40>(v2055)
  t371 = extract<39:32>(v2055)
  t372 = extract<31:24>(v2055)
  t373 = extract<23:16>(v2055)
  t374 = extract<15:8>(v2055)
  t375 = extract<63:56>(v2057)
  t376 = extract<55:48>(v2057)
  t377 = extract<47:40>(v2057)
  t378 = extract<39:32>(v2057)
  t379 = extract<31:24>(v2057)
  t380 = extract<23:16>(v2057)
  t381 = extract<15:8>(v2057)
  t382 = extract<63:56>(v2403)
  t383 = extract<55:48>(v2403)
  t384 = extract<47:40>(v2403)
  t385 = extract<39:32>(v2403)
  t386 = extract<31:24>(v2403)
  t387 = extract<23:16>(v2403)
  t388 = extract<15:8>(v2403)
  t389 = extract<63:56>(v2059)
  t390 = extract<55:48>(v2059)
  t391 = extract<47:40>(v2059)
  t392 = extract<39:32>(v2059)
  t393 = extract<31:24>(v2059)
  t394 = extract<23:16>(v2059)
  t395 = extract<15:8>(v2059)
  t396 = extract<63:56>(v2049)
  t397 = extract<55:48>(v2049)
  t398 = extract<47:40>(v2049)
  t399 = extract<39:32>(v2049)
  t400 = extract<31:24>(v2049)
  t401 = extract<23:16>(v2049)
  t402 = extract<15:8>(v2049)
  t403 = extract<63:56>(v2805)
  t404 = extract<55:48>(v2805)
  t405 = extract<47:40>(v2805)
  t406 = extract<39:32>(v2805)
  t407 = extract<31:24>(v2805)
  t408 = extract<23:16>(v2805)
  t409 = extract<15:8>(v2805)
  t410 = extract<63:56>(v2895)
  t411 = extract<55:48>(v2895)
  t412 = extract<47:40>(v2895)
  t413 = extract<39:32>(v2895)
  t414 = extract<31:24>(v2895)
  t415 = extract<23:16>(v2895)
  t416 = extract<15:8>(v2895)
  t417 = extract<63:56>(v2956)
  t418 = extract<55:48>(v2956)
  t419 = extract<47:40>(v2956)
  t420 = extract<39:32>(v2956)
  t421 = extract<31:24>(v2956)
  t422 = extract<23:16>(v2956)
  t423 = extract<15:8>(v2956)
  t424 = extract<63:56>(v2969)
  t425 = extract<55:48>(v2969)
  t426 = extract<47:40>(v2969)
  t427 = extract<39:32>(v2969)
  t428 = extract<31:24>(v2969)
  t429 = extract<23:16>(v2969)
  t430 = extract<15:8>(v2969)
  t431 = extract<63:56>(v2982)
  t432 = extract<55:48>(v2982)
  t433 = extract<47:40>(v2982)
  t434 = extract<39:32>(v2982)
  t435 = extract<31:24>(v2982)
  t436 = extract<23:16>(v2982)
  t437 = extract<15:8>(v2982)
  t438 = extract<63:56>(v2995)
  t439 = extract<55:48>(v2995)
  t440 = extract<47:40>(v2995)
  t441 = extract<39:32>(v2995)
  t442 = extract<31:24>(v2995)
  t443 = extract<23:16>(v2995)
  t444 = extract<15:8>(v2995)
  t445 = extract<63:56>(v3008)
  t446 = extract<55:48>(v3008)
  t447 = extract<47:40>(v3008)
  t448 = extract<39:32>(v3008)
  t449 = extract<31:24>(v3008)
  t450 = extract<23:16>(v3008)
  t451 = extract<15:8>(v3008)
  t452 = extract<63:56>(v2831)
  t453 = extract<55:48>(v2831)
  t454 = extract<47:40>(v2831)
  t455 = extract<39:32>(v2831)
  t456 = extract<31:24>(v2831)
  t457 = extract<23:16>(v2831)
  t458 = extract<15:8>(v2831)
  t459 = extract<63:56>(v2954)
  t460 = extract<55:48>(v2954)
  t461 = extract<47:40>(v2954)
  t462 = extract<39:32>(v2954)
  t463 = extract<31:24>(v2954)
  t464 = extract<23:16>(v2954)
  t465 = extract<15:8>(v2954)
  t466 = extract<63:56>(v3395)
  t467 = extract<55:48>(v3395)
  t468 = extract<47:40>(v3395)
  t469 = extract<39:32>(v3395)
  t470 = extract<31:24>(v3395)
  t471 = extract<23:16>(v3395)
  t472 = extract<15:8>(v3395)
  t473 = extract<63:56>(v3472)
  t474 = extract<55:48>(v3472)
  t475 = extract<47:40>(v3472)
  t476 = extract<39:32>(v3472)
  t477 = extract<31:24>(v3472)
  t478 = extract<23:16>(v3472)
  t479 = extract<15:8>(v3472)
  t480 = extract<63:56>(v3909)
  t481 = extract<55:48>(v3909)
  t482 = extract<47:40>(v3909)
  t483 = extract<39:32>(v3909)
  t484 = extract<31:24>(v3909)
  t485 = extract<23:16>(v3909)
  t486 = extract<15:8>(v3909)
  t487 = extract<63:56>(v4066)
  t488 = extract<55:48>(v4066)
  t489 = extract<47:40>(v4066)
  t490 = extract<39:32>(v4066)
  t491 = extract<31:24>(v4066)
  t492 = extract<23:16>(v4066)
  t493 = extract<15:8>(v4066)
  t494 = extract<31:0>(v2805)
  t495 = extract<63:56>(v4415)
  t496 = extract<55:48>(v4415)
  t497 = extract<47:40>(v4415)
  t498 = extract<39:32>(v4415)
  t499 = extract<31:24>(v4415)
  t500 = extract<23:16>(v4415)
  t501 = extract<15:8>(v4415)
  t502 = extract<63:56>(v4283)
  t503 = extract<55:48>(v4283)
  t504 = extract<47:40>(v4283)
  t505 = extract<39:32>(v4283)
  t506 = extract<63:56>(v4648)
  t507 = extract<55:48>(v4648)
  t508 = extract<47:40>(v4648)
  t509 = extract<39:32>(v4648)
  t510 = extract<31:24>(v4648)
  t511 = extract<23:16>(v4648)
  t512 = extract<15:8>(v4648)
  t513 = (v4672 - v4679)
  t514 = (extract<31:0>(v4711) & extract<31:0>(v4606))
  t515 = extract<63:56>(v4714)
  t516 = extract<55:48>(v4714)
  t517 = extract<47:40>(v4714)
  t518 = extract<39:32>(v4714)
  t519 = extract<31:24>(v4713)
  t520 = extract<23:16>(v4713)
  t521 = extract<15:8>(v4713)
  t522 = extract<63:56>(v4932)
  t523 = extract<55:48>(v4932)
  t524 = extract<47:40>(v4932)
  t525 = extract<39:32>(v4932)
  t526 = extract<31:24>(v4932)
  t527 = extract<23:16>(v4932)
  t528 = extract<15:8>(v4932)
  t529 = extract<63:56>(v5012)
  t530 = extract<55:48>(v5012)
  t531 = extract<47:40>(v5012)
  t532 = extract<39:32>(v5012)
  t533 = extract<31:24>(v5012)
  t534 = extract<23:16>(v5012)
  t535 = extract<15:8>(v5012)
  t536 = (extract<31:0>(v5032) & extract<31:0>(v4950))
  t537 = extract<63:56>(v5035)
  t538 = extract<55:48>(v5035)
  t539 = extract<47:40>(v5035)
  t540 = extract<39:32>(v5035)
  t541 = extract<31:24>(v5034)
  t542 = extract<23:16>(v5034)
  t543 = extract<15:8>(v5034)
  t544 = extract<63:56>(v5106)
  t545 = extract<55:48>(v5106)
  t546 = extract<47:40>(v5106)
  t547 = extract<39:32>(v5106)
  t548 = extract<31:24>(v5106)
  t549 = extract<23:16>(v5106)
  t550 = extract<15:8>(v5106)
  t551 = (v5450 - v5457)
  t552 = (0x1 & ((v5386 == 1) ? 0x1 : 0x0))
  t553 = zext<?>(v5478)
  t554 = (extract<31:0>(v5476) & v5479)
  t555 = extract<63:56>(v5523)
  t556 = extract<55:48>(v5523)
  t557 = extract<47:40>(v5523)
  t558 = extract<39:32>(v5523)
  t559 = extract<31:24>(v5522)
  t560 = extract<23:16>(v5522)
  t561 = extract<15:8>(v5522)
  t562 = extract<63:56>(v5554)
  t563 = extract<55:48>(v5554)
  t564 = extract<47:40>(v5554)
  t565 = extract<39:32>(v5554)
  t566 = extract<31:24>(v5554)
  t567 = extract<23:16>(v5554)
  t568 = extract<15:8>(v5554)
  t569 = extract<63:56>(v6124)
  t570 = extract<55:48>(v6124)
  t571 = extract<47:40>(v6124)
  t572 = extract<39:32>(v6124)
  t573 = extract<31:24>(v6124)
  t574 = extract<23:16>(v6124)
  t575 = extract<15:8>(v6124)
  t576 = extract<63:56>(v6147)
  t577 = extract<55:48>(v6147)
  t578 = extract<47:40>(v6147)
  t579 = extract<39:32>(v6147)
  t580 = extract<31:24>(v6147)
  t581 = extract<23:16>(v6147)
  t582 = extract<15:8>(v6147)
  t583 = (extract<31:0>(v6235) & v4713)
  t584 = extract<63:56>(v6245)
  t585 = extract<55:48>(v6245)
  t586 = extract<47:40>(v6245)
  t587 = extract<39:32>(v6245)
  t588 = extract<31:24>(v6245)
  t589 = extract<23:16>(v6245)
  t590 = extract<15:8>(v6245)
  t591 = extract<63:56>(v6332)
  t592 = extract<55:48>(v6332)
  t593 = extract<47:40>(v6332)
  t594 = extract<39:32>(v6332)
  t595 = extract<31:24>(v6332)
  t596 = extract<23:16>(v6332)
  t597 = extract<15:8>(v6332)
  t598 = extract<63:56>(v6491)
  t599 = extract<55:48>(v6491)
  t600 = extract<47:40>(v6491)
  t601 = extract<39:32>(v6491)
  t602 = extract<31:24>(v6491)
  t603 = extract<23:16>(v6491)
  t604 = extract<15:8>(v6491)
  t605 = extract<31:0>((v6860 + v6870))
  t606 = (v6906 & 0x1ffffff)
  t607 = (0x1ff000 - v6909)
  t608 = (extract<31:0>(v6937) + extract<31:0>(v6959))
  t609 = (0x3fff80 + v6978)
  t610 = (0x1ffffff & v6987)
  t611 = extract<31:0>(v7027)
  t612 = (0x3fff80 - v6996)
  t613 = extract<63:56>(v7060)
  t614 = extract<55:48>(v7060)
  t615 = extract<47:40>(v7060)
  t616 = extract<39:32>(v7060)
  t617 = extract<31:24>(v7060)
  t618 = extract<23:16>(v7060)
  t619 = extract<15:8>(v7060)
  t620 = extract<63:56>(v7073)
  t621 = extract<55:48>(v7073)
  t622 = extract<47:40>(v7073)
  t623 = extract<39:32>(v7073)
  t624 = extract<31:24>(v7073)
  t625 = extract<23:16>(v7073)
  t626 = extract<15:8>(v7073)
  t627 = extract<63:56>(v6841)
  t628 = extract<55:48>(v6841)
  t629 = extract<47:40>(v6841)
  t630 = extract<39:32>(v6841)
  t631 = extract<31:24>(v6841)
  t632 = extract<23:16>(v6841)
  t633 = extract<15:8>(v6841)
  t634 = extract<63:56>(v7097)
  t635 = extract<55:48>(v7097)
  t636 = extract<47:40>(v7097)
  t637 = extract<39:32>(v7097)
  t638 = extract<31:24>(v7097)
  t639 = extract<23:16>(v7097)
  t640 = extract<15:8>(v7097)
  t641 = (v6978 & 0x1ffffff)
  t642 = (extract<31:0>(v7126) & extract<31:0>(v6959))
  t643 = (v7128 | extract<31:0>(v7110))
  t644 = (v7136 + v7034)
  t645 = extract<63:56>(v7449)
  t646 = extract<55:48>(v7449)
  t647 = extract<47:40>(v7449)
  t648 = extract<39:32>(v7449)
  t649 = extract<31:24>(v7449)
  t650 = extract<23:16>(v7449)
  t651 = extract<15:8>(v7449)
  t652 = extract<63:56>(v7671)
  t653 = extract<55:48>(v7671)
  t654 = extract<47:40>(v7671)
  t655 = extract<39:32>(v7671)
  t656 = extract<31:24>(v7671)
  t657 = extract<23:16>(v7671)
  t658 = extract<15:8>(v7671)
  t659 = extract<63:56>(v7704)
  t660 = extract<55:48>(v7704)
  t661 = extract<47:40>(v7704)
  t662 = extract<39:32>(v7704)
  t663 = extract<31:24>(v7704)
  t664 = extract<23:16>(v7704)
  t665 = extract<15:8>(v7704)
  t666 = extract<63:56>(v7847)
  t667 = extract<55:48>(v7847)
  t668 = extract<47:40>(v7847)
  t669 = extract<39:32>(v7847)
  t670 = extract<31:24>(v7847)
  t671 = extract<23:16>(v7847)
  t672 = extract<15:8>(v7847)
  t673 = extract<63:56>(v7879)
  t674 = extract<55:48>(v7879)
  t675 = extract<47:40>(v7879)
  t676 = extract<39:32>(v7879)
  t677 = extract<31:24>(v7879)
  t678 = extract<23:16>(v7879)
  t679 = extract<15:8>(v7879)
  t680 = extract<63:56>(v7877)
  t681 = extract<55:48>(v7877)
  t682 = extract<47:40>(v7877)
  t683 = extract<39:32>(v7877)
  t684 = extract<31:24>(v7877)
  t685 = extract<23:16>(v7877)
  t686 = extract<15:8>(v7877)
  t687 = extract<7:0>(v8043)
  t688 = (0x2 * extract<7:0>(v8043))
  t689 = (0x3 * extract<7:0>(v8043))
  t690 = (0x4 * extract<7:0>(v8043))
  t691 = (0x5 * extract<7:0>(v8043))
  t692 = (0x6 * extract<7:0>(v8043))
  t693 = (0x7 * extract<7:0>(v8043))
  t694 = (0x8 * extract<7:0>(v8043))
  t695 = (0x9 * extract<7:0>(v8043))
  t696 = (0xa * extract<7:0>(v8043))
  t697 = (0xb * extract<7:0>(v8043))
  t698 = (0xc * extract<7:0>(v8043))
  t699 = (0xd * extract<7:0>(v8043))
  t700 = (0xe * extract<7:0>(v8043))
  t701 = (0xf * extract<7:0>(v8043))
  t702 = (0x10 * extract<7:0>(v8043))
  t703 = (0x11 * extract<7:0>(v8043))
  t704 = (0x12 * extract<7:0>(v8043))
  t705 = (0x13 * extract<7:0>(v8043))
  t706 = (0x14 * extract<7:0>(v8043))
  t707 = (0x15 * extract<7:0>(v8043))
  t708 = (0x16 * extract<7:0>(v8043))
  t709 = (0x17 * extract<7:0>(v8043))
  t710 = (0x18 * extract<7:0>(v8043))
  t711 = (0x19 * extract<7:0>(v8043))
  t712 = (0x1a * extract<7:0>(v8043))
  t713 = (0x1b * extract<7:0>(v8043))
  t714 = (0x1c * extract<7:0>(v8043))
  t715 = (0x1d * extract<7:0>(v8043))
  t716 = (0x1e * extract<7:0>(v8043))
  t717 = (0x1f * extract<7:0>(v8043))
  t718 = (0x20 * extract<7:0>(v8043))
  t719 = (0x21 * extract<7:0>(v8043))
  t720 = (0x22 * extract<7:0>(v8043))
  t721 = (0x23 * extract<7:0>(v8043))
  t722 = (0x24 * extract<7:0>(v8043))
  t723 = (0x25 * extract<7:0>(v8043))
  t724 = (0x26 * extract<7:0>(v8043))
  t725 = (0x27 * extract<7:0>(v8043))
  t726 = (0x28 * extract<7:0>(v8043))
  t727 = (0x29 * extract<7:0>(v8043))
  t728 = (0x2a * extract<7:0>(v8043))
  t729 = (0x2b * extract<7:0>(v8043))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141832f0c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412b2595: mov rbp, rsp
    rbp = v2770;

    // 0x1412b259f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1412b25aa: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1412b25bc: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1412b25c1: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1412b25c9: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1412b25fb: mov rcx, rax
    rcx = v2867;

    // 0x1412b260e: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1412b261a: imul rdx, rsi
    rdx = v2887;

    // 0x1412b2624: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1412b2633: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1412b263f: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x1412b2647: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x1412b2653: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1412b265f: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1412b266b: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1412b2677: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2049;

    // 0x1412b26a1: mov rbx, rax
    rbx = v2867;

    // 0x1412b26b4: imul r14, rsi
    r14 = v3055;

    // 0x1412b26d9: mov r10, rax
    r10 = v2867;

    // 0x1412b26ec: imul rbx, rsi
    rbx = v3117;

    // 0x1412b2711: mov r9, rax
    r9 = v2867;

    // 0x1412b2724: imul r10, rsi
    r10 = v3179;

    // 0x1412b2749: mov r9, rax
    r9 = v2867;

    // 0x1412b275c: imul r10, rsi
    r10 = v3241;

    // 0x1412b2781: mov r9, rax
    r9 = v2867;

    // 0x1412b2794: imul r10, rsi
    r10 = v3303;

    // 0x1412b27b9: mov r9, rax
    r9 = v2867;

    // 0x1412b27cc: imul r10, rsi
    r10 = v3365;

    // 0x1412b27e0: mov rcx, qword ptr [rbp - 8]
    rcx = v2969;

    // 0x1412b27f5: mov r8, rax
    r8 = v2867;

    // 0x1412b2808: imul r9, rsi
    r9 = v3429;

    // 0x1412b280c: mov r13, rsi
    r13 = v2863;

    // 0x1412b2823: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2982;

    // 0x1412b2867: mov rdx, rbx
    rdx = v3538;

    // 0x1412b2871: mov r9, rdx
    r9 = v3553;

    // 0x1412b2884: mov r9, r15
    r9 = v2833;

    // 0x1412b28a1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2941;

    // 0x1412b28ac: mov r14, rcx
    r14 = v3613;

    // 0x1412b28af: add r8, r10
    r8 = v3603;

    // 0x1412b28b2: imul r8, rsi
    r8 = v3626;

    // 0x1412b28b6: mov r11, rsi
    r11 = v3527;

    // 0x1412b28ce: mov r9, rcx
    r9 = v3640;

    // 0x1412b28db: mov r8, rcx
    r8 = v3640;

    // 0x1412b28ed: or r8, r10
    r8 = v3666;

    // 0x1412b28f6: mov rdi, r14
    rdi = v3624;

    // 0x1412b28fd: add rbx, r8
    rbx = v3720;

    // 0x1412b290a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2835;

    // 0x1412b292e: mov rax, rdx
    rax = v3553;

    // 0x1412b294c: add r8, r10
    r8 = v3815;

    // 0x1412b294f: imul r15, r13
    r15 = v3763;

    // 0x1412b2974: mov r10, qword ptr [rbp - 0x40]
    r10 = v2956;

    // 0x1412b2978: sub r10, r8
    r10 = t1;

    // 0x1412b2985: add r14, r10
    r14 = t2;

    // 0x1412b2995: mov r10, r11
    r10 = v3638;

    // 0x1412b2998: imul r14, r11
    r14 = v3885;

    // 0x1412b299c: add rax, r14
    rax = t3;

    // 0x1412b29ad: mov r14, rsi
    r14 = v3744;

    // 0x1412b29b3: mov r13, qword ptr [rbp - 0x88]
    r13 = v2928;

    // 0x1412b29bd: mov rax, qword ptr [rbp - 0x20]
    rax = v2982;

    // 0x1412b29c1: sub rax, r8
    rax = t4;

    // 0x1412b29ce: add rsi, rax
    rsi = t5;

    // 0x1412b29de: mov rax, r14
    rax = v3930;

    // 0x1412b29f1: mov r11, qword ptr [rbp - 0x80]
    r11 = v2833;

    // 0x1412b29f5: mov rdx, r11
    rdx = v3998;

    // 0x1412b2a02: add rdx, r14
    rdx = v4010;

    // 0x1412b2a05: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2863;

    // 0x1412b2a09: imul rsi, rdi
    rsi = v3961;

    // 0x1412b2a0d: sub rdx, rsi
    rdx = t6;

    // 0x1412b2a1a: add rcx, rdx
    rcx = t7;

    // 0x1412b2a1d: add rsi, r8
    rsi = t8;

    // 0x1412b2a20: imul rcx, r10
    rcx = v4046;

    // 0x1412b2a24: add rsi, rcx
    rsi = t9;

    // 0x1412b2a63: mov r8, r13
    r8 = v3939;

    // 0x1412b2a79: imul rsi, rdi
    rsi = v4117;

    // 0x1412b2a93: imul rcx, r10
    rcx = v4176;

    // 0x1412b2aa1: mov ecx, dword ptr [rbp - 0x28]
    rcx = t10;

    // 0x1412b2aae: mov r8, rcx
    r8 = v4224;

    // 0x1412b2ab1: mov rsi, rcx
    rsi = v4224;

    // 0x1412b2ab4: xor r8, rdx
    r8 = t11;

    // 0x1412b2ab7: imul r8, rdx
    r8 = t12;

    // 0x1412b2abb: mov rcx, r8
    rcx = v4239;

    // 0x1412b2abe: shr rcx, 0x3c
    rcx = t13;

    // 0x1412b2ac2: mov r9, r8
    r9 = v4239;

    // 0x1412b2ac5: shr r9, 0x20
    r9 = t14;

    // 0x1412b2ac9: shr r9, cl
    r9 = t15;

    // 0x1412b2ada: mov r12, rsi
    r12 = v4230;

    // 0x1412b2add: mov r11, rsi
    r11 = v4230;

    // 0x1412b2ae0: xor r12, r14
    r12 = t16;

    // 0x1412b2ae3: imul r12, r14
    r12 = t17;

    // 0x1412b2ae7: mov rcx, r12
    rcx = v4292;

    // 0x1412b2aea: shr rcx, 0x3c
    rcx = t18;

    // 0x1412b2aee: mov rsi, r12
    rsi = v4292;

    // 0x1412b2af1: shr rsi, 0x20
    rsi = t19;

    // 0x1412b2af5: shr rsi, cl
    rsi = t20;

    // 0x1412b2af8: xor r9, r8
    r9 = t21;

    // 0x1412b2afb: imul r9, rdx
    r9 = t22;

    // 0x1412b2aff: xor rsi, r12
    rsi = t23;

    // 0x1412b2b02: imul rsi, r14
    rsi = t24;

    // 0x1412b2b10: mov r8, r11
    r8 = v4283;

    // 0x1412b2b13: xor r8, rdx
    r8 = t25;

    // 0x1412b2b16: imul r8, rdx
    r8 = t26;

    // 0x1412b2b1a: mov rcx, r8
    rcx = v4354;

    // 0x1412b2b1d: shr rcx, 0x3c
    rcx = t27;

    // 0x1412b2b21: mov r12, r8
    r12 = v4354;

    // 0x1412b2b24: shr r12, 0x20
    r12 = t28;

    // 0x1412b2b28: shr r12, cl
    r12 = t29;

    // 0x1412b2b2b: xor r12, r8
    r12 = t30;

    // 0x1412b2b2e: imul r12, rdx
    r12 = t31;

    // 0x1412b2b36: imul rbx, r10
    rbx = v3734;

    // 0x1412b2b3a: mov rdi, qword ptr [rbp - 8]
    rdi = v3845;

    // 0x1412b2b3e: imul rdi, r10
    rdi = v4409;

    // 0x1412b2b42: xor rsi, r9
    rsi = t32;

    // 0x1412b2b56: add rdx, rsi
    rdx = t33;

    // 0x1412b2b59: xor r12, r9
    r12 = t34;

    // 0x1412b2b68: xor r14, r12
    r14 = t35;

    // 0x1412b2b6b: setne cl
    rcx = t36;

    // 0x1412b2b86: mov r13, r11
    r13 = v4283;

    // 0x1412b2b89: xor r13, r8
    r13 = t37;

    // 0x1412b2b8c: imul r13, r8
    r13 = t38;

    // 0x1412b2b90: mov rcx, r13
    rcx = v4501;

    // 0x1412b2b93: shr rcx, 0x3c
    rcx = t39;

    // 0x1412b2b97: mov r12, r13
    r12 = v4501;

    // 0x1412b2b9a: shr r12, 0x20
    r12 = t40;

    // 0x1412b2b9e: shr r12, cl
    r12 = t41;

    // 0x1412b2ba1: xor r12, r13
    r12 = t42;

    // 0x1412b2ba4: imul r12, r8
    r12 = t43;

    // 0x1412b2ba8: xor r12, r9
    r12 = t44;

    // 0x1412b2bb7: xor rcx, r12
    rcx = t45;

    // 0x1412b2bba: setne sil
    rsi = t46;

    // 0x1412b2bc8: or rcx, r14
    rcx = t47;

    // 0x1412b2bdc: sete r8b
    r8 = t48;

    // 0x1412b2bea: mov r14, r11
    r14 = v4283;

    // 0x1412b2bed: xor r14, rbx
    r14 = t49;

    // 0x1412b2bf0: imul r14, rbx
    r14 = t50;

    // 0x1412b2bf4: mov rcx, r14
    rcx = v4619;

    // 0x1412b2bf7: shr rcx, 0x3c
    rcx = t51;

    // 0x1412b2bfb: mov r12, r14
    r12 = v4619;

    // 0x1412b2bfe: shr r12, 0x20
    r12 = t52;

    // 0x1412b2c02: shr r12, cl
    r12 = t53;

    // 0x1412b2c05: mov rax, qword ptr [rbp - 0x38]
    rax = v3909;

    // 0x1412b2c0d: xor r12, r14
    r12 = t54;

    // 0x1412b2c10: imul r12, rbx
    r12 = t55;

    // 0x1412b2c14: xor r12, r9
    r12 = t56;

    // 0x1412b2c26: setne cl
    rcx = t57;

    // 0x1412b2c35: sete al
    rax = t58;

    // 0x1412b2c38: and eax, r8d
    rax = t59;

    // 0x1412b2c3b: mov rsi, rax
    rsi = v4714;

    // 0x1412b2c4c: mov r11, qword ptr [rbp - 0x28]
    r11 = v2805;

    // 0x1412b2c50: mov rax, r11
    rax = v4736;

    // 0x1412b2c53: xor rax, r9
    rax = t60;

    // 0x1412b2c56: imul rax, r9
    rax = t61;

    // 0x1412b2c5a: mov rcx, rax
    rcx = v4747;

    // 0x1412b2c5d: shr rcx, 0x3c
    rcx = t62;

    // 0x1412b2c61: mov r8, rax
    r8 = v4747;

    // 0x1412b2c64: shr r8, 0x20
    r8 = t63;

    // 0x1412b2c68: shr r8, cl
    r8 = t64;

    // 0x1412b2c6b: xor r8, rax
    r8 = t65;

    // 0x1412b2c78: mov rbx, r11
    rbx = v4736;

    // 0x1412b2c7b: xor rbx, r10
    rbx = t66;

    // 0x1412b2c7e: imul rbx, r10
    rbx = t67;

    // 0x1412b2c82: mov rcx, rbx
    rcx = v4794;

    // 0x1412b2c85: shr rcx, 0x3c
    rcx = t68;

    // 0x1412b2c89: mov rax, rbx
    rax = v4794;

    // 0x1412b2c8c: shr rax, 0x20
    rax = t69;

    // 0x1412b2c90: shr rax, cl
    rax = t70;

    // 0x1412b2c93: imul r8, r9
    r8 = t71;

    // 0x1412b2c97: xor rax, rbx
    rax = t72;

    // 0x1412b2c9a: imul rax, r10
    rax = t73;

    // 0x1412b2c9e: xor r8, rax
    r8 = t74;

    // 0x1412b2cab: mov r10, r11
    r10 = v4736;

    // 0x1412b2cae: xor r10, r9
    r10 = t75;

    // 0x1412b2cb1: imul r10, r9
    r10 = t76;

    // 0x1412b2cb5: mov rcx, r10
    rcx = v4856;

    // 0x1412b2cb8: shr rcx, 0x3c
    rcx = t77;

    // 0x1412b2cbc: mov rbx, r10
    rbx = v4856;

    // 0x1412b2cbf: shr rbx, 0x20
    rbx = t78;

    // 0x1412b2cc3: shr rbx, cl
    rbx = t79;

    // 0x1412b2cd0: xor rcx, r8
    rcx = t80;

    // 0x1412b2cd3: xor rbx, r10
    rbx = t81;

    // 0x1412b2cd6: imul rbx, r9
    rbx = t82;

    // 0x1412b2cda: xor rbx, rax
    rbx = t83;

    // 0x1412b2ce7: xor rdi, rbx
    rdi = t84;

    // 0x1412b2cea: imul rdx, rsi
    rdx = t85;

    // 0x1412b2cf0: or rdi, rcx
    rdi = t86;

    // 0x1412b2cfa: sete bl
    rbx = t87;

    // 0x1412b2d07: mov r9, r11
    r9 = v4736;

    // 0x1412b2d0a: xor r9, r8
    r9 = t88;

    // 0x1412b2d0d: imul r9, r8
    r9 = t89;

    // 0x1412b2d11: mov rcx, r9
    rcx = v4963;

    // 0x1412b2d14: shr rcx, 0x3c
    rcx = t90;

    // 0x1412b2d18: mov r10, r9
    r10 = v4963;

    // 0x1412b2d1b: shr r10, 0x20
    r10 = t91;

    // 0x1412b2d1f: shr r10, cl
    r10 = t92;

    // 0x1412b2d22: xor r10, r9
    r10 = t93;

    // 0x1412b2d25: imul r10, r8
    r10 = t94;

    // 0x1412b2d29: xor r10, rax
    r10 = t95;

    // 0x1412b2d36: xor rcx, r10
    rcx = t96;

    // 0x1412b2d45: sete cl
    rcx = t97;

    // 0x1412b2d48: and ecx, ebx
    rcx = t98;

    // 0x1412b2d4a: mov rdi, rcx
    rdi = v5035;

    // 0x1412b2d5b: mov r9, r11
    r9 = v4736;

    // 0x1412b2d5e: xor r9, r8
    r9 = t99;

    // 0x1412b2d61: imul r9, r8
    r9 = t100;

    // 0x1412b2d65: mov rcx, r9
    rcx = v5066;

    // 0x1412b2d68: shr rcx, 0x3c
    rcx = t101;

    // 0x1412b2d6c: mov rsi, r9
    rsi = v5066;

    // 0x1412b2d6f: shr rsi, 0x20
    rsi = t102;

    // 0x1412b2d73: shr rsi, cl
    rsi = t103;

    // 0x1412b2d76: xor rsi, r9
    rsi = t104;

    // 0x1412b2d79: imul rsi, r8
    rsi = t105;

    // 0x1412b2d7d: xor rsi, rax
    rsi = t106;

    // 0x1412b2d87: mov rax, rsi
    rax = v5106;

    // 0x1412b2d8a: sub rax, rdx
    rax = t107;

    // 0x1412b2d97: add rbx, rax
    rbx = t108;

    // 0x1412b2d9a: imul rbx, rdi
    rbx = t109;

    // 0x1412b2d9e: add rbx, rdx
    rbx = t110;

    // 0x1412b2dab: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2995;

    // 0x1412b2daf: mov r8, rdi
    r8 = v5158;

    // 0x1412b2db2: xor r8, rdx
    r8 = t111;

    // 0x1412b2db5: imul r8, rdx
    r8 = t112;

    // 0x1412b2db9: mov rcx, r8
    rcx = v5169;

    // 0x1412b2dbc: shr rcx, 0x3c
    rcx = t113;

    // 0x1412b2dc0: mov rax, r8
    rax = v5169;

    // 0x1412b2dc3: shr rax, 0x20
    rax = t114;

    // 0x1412b2dc7: shr rax, cl
    rax = t115;

    // 0x1412b2dd4: mov r10, rdi
    r10 = v5158;

    // 0x1412b2dd7: xor r10, r9
    r10 = t116;

    // 0x1412b2dda: imul r10, r9
    r10 = t117;

    // 0x1412b2dde: mov rcx, r10
    rcx = v5209;

    // 0x1412b2de1: shr rcx, 0x3c
    rcx = t118;

    // 0x1412b2de5: mov r14, r10
    r14 = v5209;

    // 0x1412b2de8: shr r14, 0x20
    r14 = t119;

    // 0x1412b2dec: shr r14, cl
    r14 = t120;

    // 0x1412b2def: xor rax, r8
    rax = t121;

    // 0x1412b2df2: imul rax, rdx
    rax = t122;

    // 0x1412b2df6: xor r14, r10
    r14 = t123;

    // 0x1412b2df9: imul r14, r9
    r14 = t124;

    // 0x1412b2dfd: xor r14, rax
    r14 = t125;

    // 0x1412b2e0a: xor rdx, r14
    rdx = t126;

    // 0x1412b2e17: mov r9, rdi
    r9 = v5158;

    // 0x1412b2e1a: xor r9, r8
    r9 = t127;

    // 0x1412b2e1d: imul r9, r8
    r9 = t128;

    // 0x1412b2e21: mov rcx, r9
    rcx = v5287;

    // 0x1412b2e24: shr rcx, 0x3c
    rcx = t129;

    // 0x1412b2e28: mov r10, r9
    r10 = v5287;

    // 0x1412b2e2b: shr r10, 0x20
    r10 = t130;

    // 0x1412b2e2f: shr r10, cl
    r10 = t131;

    // 0x1412b2e32: xor r10, r9
    r10 = t132;

    // 0x1412b2e35: imul r10, r8
    r10 = t133;

    // 0x1412b2e39: xor r10, rax
    r10 = t134;

    // 0x1412b2e46: xor rcx, r10
    rcx = t135;

    // 0x1412b2e49: mov r11, qword ptr [rbp - 0x48]
    r11 = v2835;

    // 0x1412b2e50: mov r9, qword ptr [rbp - 0x10]
    r9 = v2863;

    // 0x1412b2e65: sub r14, rbx
    r14 = t136;

    // 0x1412b2e68: imul r14, rsi
    r14 = v5369;

    // 0x1412b2e6c: or rcx, rdx
    rcx = t137;

    // 0x1412b2e6f: sete dl
    rdx = t138;

    // 0x1412b2e7c: mov r10, rdi
    r10 = v5158;

    // 0x1412b2e7f: xor r10, r8
    r10 = t139;

    // 0x1412b2e82: imul r10, r8
    r10 = t140;

    // 0x1412b2e86: mov rcx, r10
    rcx = v5401;

    // 0x1412b2e89: shr rcx, 0x3c
    rcx = t141;

    // 0x1412b2e8d: mov r12, r10
    r12 = v5401;

    // 0x1412b2e90: shr r12, 0x20
    r12 = t142;

    // 0x1412b2e94: shr r12, cl
    r12 = t143;

    // 0x1412b2e97: xor r12, r10
    r12 = t144;

    // 0x1412b2e9a: imul r12, r8
    r12 = t145;

    // 0x1412b2e9e: mov rsi, r9
    rsi = v5347;

    // 0x1412b2ea1: and sil, dl
    rsi = t146;

    // 0x1412b2ea4: xor r12, rax
    r12 = t147;

    // 0x1412b2eb6: sete dl
    rdx = t148;

    // 0x1412b2eb9: mov r8, rdx
    r8 = v5474;

    // 0x1412b2ebc: movzx edx, sil
    rdx = t149;

    // 0x1412b2eca: mov r9, rdi
    r9 = v5158;

    // 0x1412b2ecd: xor r9, rsi
    r9 = t150;

    // 0x1412b2ed0: imul r9, rsi
    r9 = t151;

    // 0x1412b2ed4: mov rcx, r9
    rcx = v5493;

    // 0x1412b2ed7: shr rcx, 0x3c
    rcx = t152;

    // 0x1412b2edb: mov rdi, r9
    rdi = v5493;

    // 0x1412b2ede: shr rdi, 0x20
    rdi = t153;

    // 0x1412b2ee2: shr rdi, cl
    rdi = t154;

    // 0x1412b2ee5: and r8d, edx
    r8 = t155;

    // 0x1412b2ee8: mov r12, r8
    r12 = v5523;

    // 0x1412b2eef: xor rdi, r9
    rdi = t156;

    // 0x1412b2ef2: imul rdi, rsi
    rdi = t157;

    // 0x1412b2ef6: xor rdi, rax
    rdi = t158;

    // 0x1412b2f00: mov rdx, rdi
    rdx = v5554;

    // 0x1412b2f03: sub rdx, rbx
    rdx = t159;

    // 0x1412b2f06: sub rdx, r14
    rdx = t160;

    // 0x1412b2f13: mov r15, qword ptr [rbp - 0x18]
    r15 = v2941;

    // 0x1412b2f17: mov rdi, r15
    rdi = v5592;

    // 0x1412b2f1a: xor rdi, rsi
    rdi = v5590;

    // 0x1412b2f21: mov rcx, rdi
    rcx = v5603;

    // 0x1412b2f28: mov r8, rdi
    r8 = v5603;

    // 0x1412b2f3c: add r9, rdx
    r9 = t161;

    // 0x1412b2f50: mov rsi, r15
    rsi = v5592;

    // 0x1412b2f53: xor rsi, rdx
    rsi = v5653;

    // 0x1412b2f5a: mov rcx, rsi
    rcx = v5664;

    // 0x1412b2f61: mov r10, rsi
    r10 = v5664;

    // 0x1412b2f8c: mov rsi, r15
    rsi = v5592;

    // 0x1412b2f8f: xor rsi, rdx
    rsi = v5720;

    // 0x1412b2f96: mov rcx, rsi
    rcx = v5731;

    // 0x1412b2f9d: mov r10, rsi
    r10 = v5731;

    // 0x1412b2fbe: imul r9, r12
    r9 = t162;

    // 0x1412b2fc5: mov r10, qword ptr [rbp - 0x50]
    r10 = v3903;

    // 0x1412b2fcc: lea r11, [r14 + r9]
    r11 = t163;

    // 0x1412b2fd0: lea rsi, [r11 + rbx]
    rsi = t164;

    // 0x1412b2fde: sub rdx, rsi
    rdx = t165;

    // 0x1412b2fe9: imul rdx, rax
    rdx = v5808;

    // 0x1412b2ffe: mov rax, r15
    rax = v5592;

    // 0x1412b3001: xor rax, r12
    rax = v5842;

    // 0x1412b3008: mov rcx, rax
    rcx = v5853;

    // 0x1412b300f: mov r13, rax
    r13 = v5853;

    // 0x1412b3038: mov r13, rcx
    r13 = v5924;

    // 0x1412b3045: xor r15, rax
    r15 = v5928;

    // 0x1412b304c: mov rcx, r15
    rcx = v5937;

    // 0x1412b3053: mov r12, r15
    r12 = v5937;

    // 0x1412b306e: sub r12, rbx
    r12 = t166;

    // 0x1412b3071: sub r12, r14
    r12 = t167;

    // 0x1412b3074: sub r12, r9
    r12 = t168;

    // 0x1412b3077: sub r12, rdx
    r12 = t169;

    // 0x1412b3084: add rax, r12
    rax = t170;

    // 0x1412b3087: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3624;

    // 0x1412b3092: add rsi, rdx
    rsi = t171;

    // 0x1412b3095: add rsi, rax
    rsi = v6048;

    // 0x1412b30a2: sub rcx, rsi
    rcx = t172;

    // 0x1412b30a5: add rbx, qword ptr [rbp - 0x90]
    rbx = t173;

    // 0x1412b30ac: add rbx, r11
    rbx = t174;

    // 0x1412b30af: add rbx, rdx
    rbx = t175;

    // 0x1412b30b2: add rbx, rax
    rbx = v6090;

    // 0x1412b30bf: add rax, rbx
    rax = t176;

    // 0x1412b30ca: mov r8, rdx
    r8 = v6116;

    // 0x1412b30cd: add rax, rcx
    rax = v6108;

    // 0x1412b30d4: mov rax, qword ptr [rbp - 0x10]
    rax = v5523;

    // 0x1412b30d8: mov r12, qword ptr [rbp - 0x38]
    r12 = v5349;

    // 0x1412b30dc: or rax, r12
    rax = t177;

    // 0x1412b30df: mov r10, rax
    r10 = v6147;

    // 0x1412b30e8: mov rax, qword ptr [rbp - 0xa8]
    rax = v5012;

    // 0x1412b30ef: or rax, qword ptr [rbp - 0xb0]
    rax = t178;

    // 0x1412b30f6: setne sil
    rsi = t179;

    // 0x1412b3104: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2835;

    // 0x1412b3118: xor rcx, qword ptr [rbp - 0x40]
    rcx = t180;

    // 0x1412b3125: mov r9, r8
    r9 = v6122;

    // 0x1412b312e: mov rax, rsi
    rax = v6183;

    // 0x1412b3131: and eax, dword ptr [rbp - 0x20]
    rax = t181;

    // 0x1412b3134: or rax, r10
    rax = t182;

    // 0x1412b313b: mov r14, qword ptr [rbp - 0x28]
    r14 = v2805;

    // 0x1412b313f: imul rax, r14
    rax = t183;

    // 0x1412b314d: imul rsi, rax
    rsi = t184;

    // 0x1412b315b: imul rax, rdi
    rax = t185;

    // 0x1412b315f: add rax, r14
    rax = t186;

    // 0x1412b3162: mov r8, qword ptr [rbp - 0x70]
    r8 = v2895;

    // 0x1412b3166: sub r8, rcx
    r8 = t187;

    // 0x1412b316f: mov rbx, r13
    rbx = v5968;

    // 0x1412b3172: or rdx, r13
    rdx = v5968;

    // 0x1412b317d: add r8, rcx
    r8 = v6206;

    // 0x1412b3184: sub rcx, r14
    rcx = t188;

    // 0x1412b3187: add rcx, rsi
    rcx = t189;

    // 0x1412b318a: mov r15, qword ptr [rbp - 0x30]
    r15 = v5816;

    // 0x1412b318e: imul rcx, r15
    rcx = v6359;

    // 0x1412b3192: add rax, rcx
    rax = t190;

    // 0x1412b3195: sub rsi, rcx
    rsi = t191;

    // 0x1412b3198: imul r14, rdi
    r14 = t192;

    // 0x1412b319c: add r14, rsi
    r14 = t193;

    // 0x1412b31aa: add rax, rsi
    rax = v6373;

    // 0x1412b31ad: sub r14, rsi
    r14 = v6393;

    // 0x1412b31ba: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4283;

    // 0x1412b31c1: mov rsi, r8
    rsi = v6434;

    // 0x1412b31c4: xor rsi, rdx
    rsi = t194;

    // 0x1412b31c7: imul rsi, rdx
    rsi = t195;

    // 0x1412b31cb: mov rcx, rsi
    rcx = v6445;

    // 0x1412b31ce: shr rcx, 0x3c
    rcx = t196;

    // 0x1412b31d2: mov rdi, rsi
    rdi = v6445;

    // 0x1412b31d5: shr rdi, 0x20
    rdi = t197;

    // 0x1412b31d9: shr rdi, cl
    rdi = t198;

    // 0x1412b31e0: mov r13, r9
    r13 = v6224;

    // 0x1412b31e7: add r14, rax
    r14 = v6416;

    // 0x1412b31ee: xor rdi, rsi
    rdi = t199;

    // 0x1412b31f1: imul rdi, rdx
    rdi = t200;

    // 0x1412b31ff: mov rsi, r8
    rsi = v6434;

    // 0x1412b3202: xor rsi, rax
    rsi = t201;

    // 0x1412b3205: imul rsi, rax
    rsi = t202;

    // 0x1412b3209: mov rcx, rsi
    rcx = v6532;

    // 0x1412b320c: shr rcx, 0x3c
    rcx = t203;

    // 0x1412b3210: mov rdx, rsi
    rdx = v6532;

    // 0x1412b3213: shr rdx, 0x20
    rdx = t204;

    // 0x1412b3217: shr rdx, cl
    rdx = t205;

    // 0x1412b321a: xor rdx, rsi
    rdx = t206;

    // 0x1412b321d: imul rdx, rax
    rdx = t207;

    // 0x1412b3221: xor rdx, rdi
    rdx = t208;

    // 0x1412b3224: mov rax, qword ptr [rbp - 0xd0]
    rax = v4466;

    // 0x1412b322b: or rax, qword ptr [rbp - 0xc0]
    rax = t209;

    // 0x1412b3232: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4564;

    // 0x1412b3239: or r11, rax
    r11 = t210;

    // 0x1412b3257: xor rsi, rdx
    rsi = t211;

    // 0x1412b3264: imul rcx, rsi
    rcx = t212;

    // 0x1412b3272: imul rsi, rdi
    rsi = t213;

    // 0x1412b3280: mov r10, qword ptr [rbp - 0x68]
    r10 = v2818;

    // 0x1412b328c: add r9, rcx
    r9 = t214;

    // 0x1412b328f: or r11, qword ptr [rbp - 8]
    r11 = t215;

    // 0x1412b3293: imul r11, r9
    r11 = t216;

    // 0x1412b3297: sub rcx, r11
    rcx = t217;

    // 0x1412b329a: add rax, rcx
    rax = t218;

    // 0x1412b329d: imul rax, r12
    rax = v6665;

    // 0x1412b32a1: sub rcx, rax
    rcx = t219;

    // 0x1412b32a7: add r10, rcx
    r10 = t220;

    // 0x1412b32aa: add rcx, qword ptr [rbp - 0x100]
    rcx = v6677;

    // 0x1412b32b1: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5523;

    // 0x1412b32b5: imul rdi, r10
    rdi = t221;

    // 0x1412b32b9: sub rcx, rdi
    rcx = t222;

    // 0x1412b32bc: add rcx, r8
    rcx = t223;

    // 0x1412b32bf: add rax, r11
    rax = t224;

    // 0x1412b32c2: sub r9, rax
    r9 = t225;

    // 0x1412b32c5: add rax, rsi
    rax = t226;

    // 0x1412b32c8: sub r9, rdi
    r9 = t227;

    // 0x1412b32cb: sub r10, rdi
    r10 = t228;

    // 0x1412b32ce: add rax, rdi
    rax = t229;

    // 0x1412b32d1: imul rcx, r15
    rcx = v6723;

    // 0x1412b32d5: sub r9, rcx
    r9 = t230;

    // 0x1412b32d8: sub r10, rcx
    r10 = t231;

    // 0x1412b32db: add rax, rcx
    rax = t232;

    // 0x1412b32e2: sub r10, r9
    r10 = v6791;

    // 0x1412b32e5: add rax, r9
    rax = v6799;

    // 0x1412b32f2: add r8, rax
    r8 = t233;

    // 0x1412b32f9: add r8, r10
    r8 = v6829;

    // 0x1412b3306: xor rcx, rdx
    rcx = t234;

    // 0x1412b3313: add rdx, rcx
    rdx = t235;

    // 0x1412b3320: mov r14, qword ptr [rbp - 0x80]
    r14 = v2833;

    // 0x1412b3336: mov rsi, r14
    rsi = v6870;

    // 0x1412b3349: lea r12d, [rdx + r14]
    r12 = t236;

    // 0x1412b334d: and r12d, r10d
    r12 = t237;

    // 0x1412b3350: mov rax, r14
    rax = v6870;

    // 0x1412b335c: mov r9, rdx
    r9 = v6860;

    // 0x1412b335f: shr r9, 0x19
    r9 = t238;

    // 0x1412b3368: seta cl
    rcx = t239;

    // 0x1412b3375: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4066;

    // 0x1412b337c: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4204;

    // 0x1412b3388: add r9d, ecx
    r9 = t240;

    // 0x1412b338b: add eax, r9d
    rax = t241;

    // 0x1412b338e: and r10d, eax
    r10 = t242;

    // 0x1412b3391: shl rax, 0x19
    rax = t243;

    // 0x1412b3395: or r12, rax
    r12 = t244;

    // 0x1412b3398: mov rax, r14
    rax = v6870;

    // 0x1412b339f: shr rdx, 0x32
    rdx = t245;

    // 0x1412b33a3: add edx, eax
    rdx = t246;

    // 0x1412b33aa: mov r10, qword ptr [rbp - 0x78]
    r10 = v2673;

    // 0x1412b33ae: mov r11, qword ptr [rbp - 0x18]
    r11 = v6124;

    // 0x1412b33b5: mov r11, qword ptr [rbp - 0x28]
    r11 = v6491;

    // 0x1412b33c1: mov r8, qword ptr [rbp - 0x70]
    r8 = v6332;

    // 0x1412b33cc: seta al
    rax = t247;

    // 0x1412b33d9: sete r8b
    r8 = t248;

    // 0x1412b33dd: and r8d, ecx
    r8 = t249;

    // 0x1412b33e0: or r8d, eax
    r8 = t250;

    // 0x1412b33e3: add r8d, edx
    r8 = t251;

    // 0x1412b33f0: and rax, r12
    rax = t252;

    // 0x1412b33f3: shl r8, 0x32
    r8 = t253;

    // 0x1412b33f7: or rax, r8
    rax = t254;

    // 0x1412b3404: imul rcx, rax
    rcx = t255;

    // 0x1412b3415: add rsi, rcx
    rsi = t256;

    // 0x1412b3448: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4714;

    // 0x1412b344c: imul rsi, rdx
    rsi = t257;

    // 0x1412b3450: sub rdi, rsi
    rdi = t258;

    // 0x1412b3453: add r8, rdi
    r8 = t259;

    // 0x1412b3456: mov rbx, qword ptr [rbp - 8]
    rbx = v5035;

    // 0x1412b345a: imul r8, rbx
    r8 = t260;

    // 0x1412b345e: sub r13, rsi
    r13 = t261;

    // 0x1412b3461: sub r13, r8
    r13 = t262;

    // 0x1412b3475: mov r15, qword ptr [rbp - 0x60]
    r15 = v6245;

    // 0x1412b3479: imul r14, r15
    r14 = t263;

    // 0x1412b3487: add r11, r14
    r11 = t264;

    // 0x1412b348a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5816;

    // 0x1412b348e: imul r11, rcx
    r11 = v7298;

    // 0x1412b3492: sub r14, r11
    r14 = t265;

    // 0x1412b349f: add r12, r14
    r12 = t266;

    // 0x1412b34a2: mov rax, qword ptr [rbp - 0xa0]
    rax = v5968;

    // 0x1412b34ad: or rax, rcx
    rax = v7306;

    // 0x1412b34b0: add r13, r9
    r13 = t267;

    // 0x1412b34b3: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6147;

    // 0x1412b34b7: imul rcx, r13
    rcx = t268;

    // 0x1412b34bb: sub rdi, r8
    rdi = t269;

    // 0x1412b34be: sub rdi, rcx
    rdi = t270;

    // 0x1412b34c1: add rdi, r9
    rdi = t271;

    // 0x1412b34c4: imul rdi, rax
    rdi = v7373;

    // 0x1412b34c8: add rsi, qword ptr [rbp - 0x68]
    rsi = t272;

    // 0x1412b34cc: add rsi, r8
    rsi = t273;

    // 0x1412b34cf: sub r13, rcx
    r13 = t274;

    // 0x1412b34d2: add rsi, rcx
    rsi = t275;

    // 0x1412b34d5: sub r13, rdi
    r13 = t276;

    // 0x1412b34d8: add rsi, rdi
    rsi = t277;

    // 0x1412b34e5: add rax, rsi
    rax = t278;

    // 0x1412b34e8: mov r10, qword ptr [rbp - 0x50]
    r10 = v6224;

    // 0x1412b34f0: add rax, r13
    rax = v7435;

    // 0x1412b34f3: mov r13, qword ptr [rbp - 0x78]
    r13 = v2673;

    // 0x1412b34fe: mov rax, qword ptr [rbp - 0x118]
    rax = v3008;

    // 0x1412b3505: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4593;

    // 0x1412b350c: sub rax, rcx
    rax = v7470;

    // 0x1412b3514: add rax, rcx
    rax = v7472;

    // 0x1412b3528: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2792;

    // 0x1412b3532: add rax, qword ptr [rbp - 0x110]
    rax = t279;

    // 0x1412b3539: imul rax, rdx
    rax = t280;

    // 0x1412b3547: sub rcx, rax
    rcx = t281;

    // 0x1412b354a: mov r9, rbx
    r9 = v7258;

    // 0x1412b354d: imul rcx, rbx
    rcx = t282;

    // 0x1412b355e: sub rsi, rax
    rsi = t283;

    // 0x1412b3561: sub rsi, rcx
    rsi = t284;

    // 0x1412b356e: add rdi, rsi
    rdi = t285;

    // 0x1412b3571: add rsi, qword ptr [rbp - 0xd8]
    rsi = t286;

    // 0x1412b3578: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5349;

    // 0x1412b357c: imul rbx, rdi
    rbx = v7573;

    // 0x1412b3580: sub rsi, rbx
    rsi = t287;

    // 0x1412b358d: add r8, rsi
    r8 = t288;

    // 0x1412b3590: imul r8, qword ptr [rbp - 0x10]
    r8 = t289;

    // 0x1412b3595: add rcx, rax
    rcx = t290;

    // 0x1412b3598: sub rdi, rbx
    rdi = t291;

    // 0x1412b359b: add rcx, rbx
    rcx = t292;

    // 0x1412b359e: sub rdi, r8
    rdi = t293;

    // 0x1412b35a1: add rcx, r8
    rcx = t294;

    // 0x1412b35ae: add rax, rcx
    rax = t295;

    // 0x1412b35b5: add rax, rdi
    rax = v7659;

    // 0x1412b35c9: add rax, qword ptr [rbp - 0xf0]
    rax = t296;

    // 0x1412b35d0: imul rax, r9
    rax = t297;

    // 0x1412b35d4: add rdx, rax
    rdx = t298;

    // 0x1412b35e8: imul r15, rax
    r15 = t299;

    // 0x1412b35ec: sub r14, r12
    r14 = v7312;

    // 0x1412b35ef: add r14, rax
    r14 = t300;

    // 0x1412b35f6: add r15, qword ptr [rbp - 0x88]
    r15 = t301;

    // 0x1412b35fd: add r15, r11
    r15 = t302;

    // 0x1412b3600: add r15, r12
    r15 = v7757;

    // 0x1412b3603: add r15, r14
    r15 = v7765;

    // 0x1412b3610: add rax, r15
    rax = t303;

    // 0x1412b3613: add rax, qword ptr [rbp - 0x18]
    rax = t304;

    // 0x1412b3617: mov r12, r13
    r12 = v7457;

    // 0x1412b3621: pop rbp
    rbp = v2057;

    // 0x14039c3c2: mov rsp, r12
    rsp = v7799;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7073;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6841;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7097;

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
    rax = v2406;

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
    rdx = v7486;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v7883;

    // 0x1401b0888: mov rdi, rcx
    rdi = v7827;

    // 0x1401b0895: mov rdx, rcx
    rdx = v7827;

    // 0x1401b0898: imul rdx, rax
    rdx = t305;

    // 0x1401b089c: mov rbx, rdx
    rbx = v7957;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t306;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v7957;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t307;

    // 0x1401b08aa: shr rbx, cl
    rbx = t308;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t309;

    // 0x1401b08b0: imul rbx, rax
    rbx = t310;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t311;

    // 0x1401b08c1: imul rax, rbx
    rax = t312;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t313;

    // 0x1401b08d2: xor rcx, rax
    rcx = t314;

    // 0x1401b08df: imul rax, rbx
    rax = t315;

    // 0x1401b08ed: xor r8, rax
    r8 = t316;

    // 0x1401b08fa: imul rax, rbx
    rax = t317;

    // 0x1401b0905: sub r9, rax
    r9 = t318;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t319;
    *(uint8_t*)0x7fff001fee4e = t320;
    *(uint8_t*)0x7fff001fee4d = t321;
    *(uint8_t*)0x7fff001fee4c = t322;
    *(uint8_t*)0x7fff001fee4b = t323;
    *(uint8_t*)0x7fff001fee4a = t324;
    *(uint8_t*)0x7fff001fee49 = t325;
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
    *(uint8_t*)0x7fff001fee77 = t326;
    *(uint8_t*)0x7fff001fee76 = t327;
    *(uint8_t*)0x7fff001fee75 = t328;
    *(uint8_t*)0x7fff001fee74 = t329;
    *(uint8_t*)0x7fff001fee73 = t330;
    *(uint8_t*)0x7fff001fee72 = t331;
    *(uint8_t*)0x7fff001fee71 = t332;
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
    *(uint8_t*)0x7fff001fee97 = t333;
    *(uint8_t*)0x7fff001fee96 = t334;
    *(uint8_t*)0x7fff001fee95 = t335;
    *(uint8_t*)0x7fff001fee94 = t336;
    *(uint8_t*)0x7fff001fee93 = t337;
    *(uint8_t*)0x7fff001fee92 = t338;
    *(uint8_t*)0x7fff001fee91 = t339;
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
    *(uint8_t*)0x7fff001feecf = t340;
    *(uint8_t*)0x7fff001feece = t341;
    *(uint8_t*)0x7fff001feecd = t342;
    *(uint8_t*)0x7fff001feecc = t343;
    *(uint8_t*)0x7fff001feecb = t344;
    *(uint8_t*)0x7fff001feeca = t345;
    *(uint8_t*)0x7fff001feec9 = t346;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t347;
    *(uint8_t*)0x7fff001fee26 = t348;
    *(uint8_t*)0x7fff001fee25 = t349;
    *(uint8_t*)0x7fff001fee24 = t350;
    *(uint8_t*)0x7fff001fee23 = t351;
    *(uint8_t*)0x7fff001fee22 = t352;
    *(uint8_t*)0x7fff001fee21 = t353;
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
    *(uint8_t*)0x7fff001fef2f = t354;
    *(uint8_t*)0x7fff001fef2e = t355;
    *(uint8_t*)0x7fff001fef2d = t356;
    *(uint8_t*)0x7fff001fef2c = t357;
    *(uint8_t*)0x7fff001fef2b = t358;
    *(uint8_t*)0x7fff001fef2a = t359;
    *(uint8_t*)0x7fff001fef29 = t360;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t361;
    *(uint8_t*)0x7fff001fef3e = t362;
    *(uint8_t*)0x7fff001fef3d = t363;
    *(uint8_t*)0x7fff001fef3c = t364;
    *(uint8_t*)0x7fff001fef3b = t365;
    *(uint8_t*)0x7fff001fef3a = t366;
    *(uint8_t*)0x7fff001fef39 = t367;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t368;
    *(uint8_t*)0x7fff001fef46 = t369;
    *(uint8_t*)0x7fff001fef45 = t370;
    *(uint8_t*)0x7fff001fef44 = t371;
    *(uint8_t*)0x7fff001fef43 = t372;
    *(uint8_t*)0x7fff001fef42 = t373;
    *(uint8_t*)0x7fff001fef41 = t374;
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
    *(uint8_t*)0x7fff001fef67 = t375;
    *(uint8_t*)0x7fff001fef66 = t376;
    *(uint8_t*)0x7fff001fef65 = t377;
    *(uint8_t*)0x7fff001fef64 = t378;
    *(uint8_t*)0x7fff001fef63 = t379;
    *(uint8_t*)0x7fff001fef62 = t380;
    *(uint8_t*)0x7fff001fef61 = t381;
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
    *(uint8_t*)0x7fff001fef97 = t382;
    *(uint8_t*)0x7fff001fef96 = t383;
    *(uint8_t*)0x7fff001fef95 = t384;
    *(uint8_t*)0x7fff001fef94 = t385;
    *(uint8_t*)0x7fff001fef93 = t386;
    *(uint8_t*)0x7fff001fef92 = t387;
    *(uint8_t*)0x7fff001fef91 = t388;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t389;
    *(uint8_t*)0x7fff001fef9e = t390;
    *(uint8_t*)0x7fff001fef9d = t391;
    *(uint8_t*)0x7fff001fef9c = t392;
    *(uint8_t*)0x7fff001fef9b = t393;
    *(uint8_t*)0x7fff001fef9a = t394;
    *(uint8_t*)0x7fff001fef99 = t395;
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
    *(uint8_t*)0x7fff001fefb7 = t396;
    *(uint8_t*)0x7fff001fefb6 = t397;
    *(uint8_t*)0x7fff001fefb5 = t398;
    *(uint8_t*)0x7fff001fefb4 = t399;
    *(uint8_t*)0x7fff001fefb3 = t400;
    *(uint8_t*)0x7fff001fefb2 = t401;
    *(uint8_t*)0x7fff001fefb1 = t402;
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

    // 0x1403dc07a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141832f1d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141832f2e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1412b2594: push rbp
    *(uint8_t*)0x7fff001fee37 = t375;
    *(uint8_t*)0x7fff001fee36 = t376;
    *(uint8_t*)0x7fff001fee35 = t377;
    *(uint8_t*)0x7fff001fee34 = t378;
    *(uint8_t*)0x7fff001fee33 = t379;
    *(uint8_t*)0x7fff001fee32 = t380;
    *(uint8_t*)0x7fff001fee31 = t381;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412b25a3: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xa5;
    *(uint8_t*)0x7fff001feda6 = 0xbc;
    *(uint8_t*)0x7fff001feda5 = 0x11;
    *(uint8_t*)0x7fff001feda4 = 0xed;
    *(uint8_t*)0x7fff001feda3 = 0x43;
    *(uint8_t*)0x7fff001feda2 = 0x73;
    *(uint8_t*)0x7fff001feda1 = 0xfb;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x1412b25af: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t403;
    *(uint8_t*)0x7fff001fee0e = t404;
    *(uint8_t*)0x7fff001fee0d = t405;
    *(uint8_t*)0x7fff001fee0c = t406;
    *(uint8_t*)0x7fff001fee0b = t407;
    *(uint8_t*)0x7fff001fee0a = t408;
    *(uint8_t*)0x7fff001fee09 = t409;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x1412b25b8: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x1412b25ea: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc03e334099aabbe6;

    // 0x1412b2616: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t410;
    *(uint8_t*)0x7fff001fedc6 = t411;
    *(uint8_t*)0x7fff001fedc5 = t412;
    *(uint8_t*)0x7fff001fedc4 = t413;
    *(uint8_t*)0x7fff001fedc3 = t414;
    *(uint8_t*)0x7fff001fedc2 = t415;
    *(uint8_t*)0x7fff001fedc1 = t416;
    *(uint64_t*)0x7fff001fedc0 = v2895;

    // 0x1412b262c: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2928;

    // 0x1412b263b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2941;

    // 0x1412b264f: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t417;
    *(uint8_t*)0x7fff001fedf6 = t418;
    *(uint8_t*)0x7fff001fedf5 = t419;
    *(uint8_t*)0x7fff001fedf4 = t420;
    *(uint8_t*)0x7fff001fedf3 = t421;
    *(uint8_t*)0x7fff001fedf2 = t422;
    *(uint8_t*)0x7fff001fedf1 = t423;
    *(uint64_t*)0x7fff001fedf0 = v2956;

    // 0x1412b265b: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t424;
    *(uint8_t*)0x7fff001fee2e = t425;
    *(uint8_t*)0x7fff001fee2d = t426;
    *(uint8_t*)0x7fff001fee2c = t427;
    *(uint8_t*)0x7fff001fee2b = t428;
    *(uint8_t*)0x7fff001fee2a = t429;
    *(uint8_t*)0x7fff001fee29 = t430;
    *(uint64_t*)0x7fff001fee28 = v2969;

    // 0x1412b2667: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t431;
    *(uint8_t*)0x7fff001fee16 = t432;
    *(uint8_t*)0x7fff001fee15 = t433;
    *(uint8_t*)0x7fff001fee14 = t434;
    *(uint8_t*)0x7fff001fee13 = t435;
    *(uint8_t*)0x7fff001fee12 = t436;
    *(uint8_t*)0x7fff001fee11 = t437;
    *(uint64_t*)0x7fff001fee10 = v2982;

    // 0x1412b2673: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t438;
    *(uint8_t*)0x7fff001fee06 = t439;
    *(uint8_t*)0x7fff001fee05 = t440;
    *(uint8_t*)0x7fff001fee04 = t441;
    *(uint8_t*)0x7fff001fee03 = t442;
    *(uint8_t*)0x7fff001fee02 = t443;
    *(uint8_t*)0x7fff001fee01 = t444;
    *(uint64_t*)0x7fff001fee00 = v2995;

    // 0x1412b267f: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t445;
    *(uint8_t*)0x7fff001fed1e = t446;
    *(uint8_t*)0x7fff001fed1d = t447;
    *(uint8_t*)0x7fff001fed1c = t448;
    *(uint8_t*)0x7fff001fed1b = t449;
    *(uint8_t*)0x7fff001fed1a = t450;
    *(uint8_t*)0x7fff001fed19 = t451;
    *(uint64_t*)0x7fff001fed18 = v3008;

    // 0x1412b2690: mov qword ptr [rbx + r10], rdi
    *(uint8_t*)0x7fff001fed9f = t417;
    *(uint8_t*)0x7fff001fed9e = t418;
    *(uint8_t*)0x7fff001fed9d = t419;
    *(uint8_t*)0x7fff001fed9c = t420;
    *(uint8_t*)0x7fff001fed9b = t421;
    *(uint8_t*)0x7fff001fed9a = t422;
    *(uint8_t*)0x7fff001fed99 = t423;
    *(uint64_t*)0x7fff001fed98 = v2956;

    // 0x1412b26c8: mov qword ptr [rbx + r10], r8
    *(uint8_t*)0x7fff001fed9f = t452;
    *(uint8_t*)0x7fff001fed9e = t453;
    *(uint8_t*)0x7fff001fed9d = t454;
    *(uint8_t*)0x7fff001fed9c = t455;
    *(uint8_t*)0x7fff001fed9b = t456;
    *(uint8_t*)0x7fff001fed9a = t457;
    *(uint8_t*)0x7fff001fed99 = t458;
    *(uint64_t*)0x7fff001fed98 = v2831;

    // 0x1412b2700: mov qword ptr [r10 + r8], r9
    *(uint8_t*)0x7fff001fed9f = t459;
    *(uint8_t*)0x7fff001fed9e = t460;
    *(uint8_t*)0x7fff001fed9d = t461;
    *(uint8_t*)0x7fff001fed9c = t462;
    *(uint8_t*)0x7fff001fed9b = t463;
    *(uint8_t*)0x7fff001fed9a = t464;
    *(uint8_t*)0x7fff001fed99 = t465;
    *(uint64_t*)0x7fff001fed98 = v2954;

    // 0x1412b2738: mov qword ptr [r9 + r8], r13
    *(uint64_t*)0x7fff001fed98 = v2818;

    // 0x1412b2770: mov qword ptr [r9 + r8], rcx
    *(uint8_t*)0x7fff001fed9f = t410;
    *(uint8_t*)0x7fff001fed9e = t411;
    *(uint8_t*)0x7fff001fed9d = t412;
    *(uint8_t*)0x7fff001fed9c = t413;
    *(uint8_t*)0x7fff001fed9b = t414;
    *(uint8_t*)0x7fff001fed9a = t415;
    *(uint8_t*)0x7fff001fed99 = t416;
    *(uint64_t*)0x7fff001fed98 = v2895;

    // 0x1412b27a8: mov qword ptr [r9 + r8], rdx
    *(uint8_t*)0x7fff001fed9f = t438;
    *(uint8_t*)0x7fff001fed9e = t439;
    *(uint8_t*)0x7fff001fed9d = t440;
    *(uint8_t*)0x7fff001fed9c = t441;
    *(uint8_t*)0x7fff001fed9b = t442;
    *(uint8_t*)0x7fff001fed9a = t443;
    *(uint8_t*)0x7fff001fed99 = t444;
    *(uint64_t*)0x7fff001fed98 = v2995;

    // 0x1412b27e4: mov qword ptr [r9 + r8], rcx
    *(uint8_t*)0x7fff001fed9f = t466;
    *(uint8_t*)0x7fff001fed9e = t467;
    *(uint8_t*)0x7fff001fed9d = t468;
    *(uint8_t*)0x7fff001fed9c = t469;
    *(uint8_t*)0x7fff001fed9b = t470;
    *(uint8_t*)0x7fff001fed9a = t471;
    *(uint8_t*)0x7fff001fed99 = t472;
    *(uint64_t*)0x7fff001fed98 = v3395;

    // 0x1412b280f: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2863;

    // 0x1412b2827: mov qword ptr [r8 + rdx], rcx
    *(uint8_t*)0x7fff001fed9f = t473;
    *(uint8_t*)0x7fff001fed9e = t474;
    *(uint8_t*)0x7fff001fed9d = t475;
    *(uint8_t*)0x7fff001fed9c = t476;
    *(uint8_t*)0x7fff001fed9b = t477;
    *(uint8_t*)0x7fff001fed9a = t478;
    *(uint8_t*)0x7fff001fed99 = t479;
    *(uint64_t*)0x7fff001fed98 = v3472;

    // 0x1412b2835: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0xdb;
    *(uint8_t*)0x7fff001fedee = 0x73;
    *(uint8_t*)0x7fff001feded = 0x12;
    *(uint8_t*)0x7fff001fedec = 0x63;
    *(uint8_t*)0x7fff001fedeb = 0x10;
    *(uint8_t*)0x7fff001fedea = 0xc5;
    *(uint8_t*)0x7fff001fede9 = 0x49;
    *(uint64_t*)0x7fff001fede8 = v2835;

    // 0x1412b2839: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x1cbdb9bc275c213f;

    // 0x1412b284c: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x1cbdb9bc275c2140;

    // 0x1412b286a: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2833;

    // 0x1412b28bd: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3640;

    // 0x1412b28e2: cmp r10, r9
    *(bytes<0>*)<sym> = v3666;

    // 0x1412b2945: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3624;

    // 0x1412b2963: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3845;

    // 0x1412b299f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t480;
    *(uint8_t*)0x7fff001fedfe = t481;
    *(uint8_t*)0x7fff001fedfd = t482;
    *(uint8_t*)0x7fff001fedfc = t483;
    *(uint8_t*)0x7fff001fedfb = t484;
    *(uint8_t*)0x7fff001fedfa = t485;
    *(uint8_t*)0x7fff001fedf9 = t486;
    *(uint64_t*)0x7fff001fedf8 = v3909;

    // 0x1412b2a27: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t487;
    *(uint8_t*)0x7fff001fed3e = t488;
    *(uint8_t*)0x7fff001fed3d = t489;
    *(uint8_t*)0x7fff001fed3c = t490;
    *(uint8_t*)0x7fff001fed3b = t491;
    *(uint8_t*)0x7fff001fed3a = t492;
    *(uint8_t*)0x7fff001fed39 = t493;
    *(uint64_t*)0x7fff001fed38 = v4066;

    // 0x1412b2a3f: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x8a;
    *(uint8_t*)0x7fff001fed56 = 0xd9;
    *(uint8_t*)0x7fff001fed55 = 0x3e;
    *(uint8_t*)0x7fff001fed54 = 0xe8;
    *(uint8_t*)0x7fff001fed53 = 0xc0;
    *(uint8_t*)0x7fff001fed52 = 0xa5;
    *(uint8_t*)0x7fff001fed51 = 0x8f;
    *(uint64_t*)0x7fff001fed50 = v4089;

    // 0x1412b2a9a: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x1b;
    *(uint8_t*)0x7fff001fed49 = 0x8;
    *(uint64_t*)0x7fff001fed48 = v4204;

    // 0x1412b2aa1: mov ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t494;

    // 0x1412b2ad6: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1412b2b32: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3903;

    // 0x1412b2b45: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t495;
    *(uint8_t*)0x7fff001fed26 = t496;
    *(uint8_t*)0x7fff001fed25 = t497;
    *(uint8_t*)0x7fff001fed24 = t498;
    *(uint8_t*)0x7fff001fed23 = t499;
    *(uint8_t*)0x7fff001fed22 = t500;
    *(uint8_t*)0x7fff001fed21 = t501;
    *(uint64_t*)0x7fff001fed20 = v4415;

    // 0x1412b2b6e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4466;

    // 0x1412b2b7f: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t502;
    *(uint8_t*)0x7fff001fed7e = t503;
    *(uint8_t*)0x7fff001fed7d = t504;
    *(uint8_t*)0x7fff001fed7c = t505;
    *(uint8_t*)0x7fff001fed7b = t407;
    *(uint8_t*)0x7fff001fed7a = t408;
    *(uint8_t*)0x7fff001fed79 = t409;
    *(uint64_t*)0x7fff001fed78 = v4283;

    // 0x1412b2bbe: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4564;

    // 0x1412b2bd5: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4593;

    // 0x1412b2c09: mov qword ptr [rdi + r15], rax
    *(uint8_t*)0x7fff001ff047 = t506;
    *(uint8_t*)0x7fff001ff046 = t507;
    *(uint8_t*)0x7fff001ff045 = t508;
    *(uint8_t*)0x7fff001ff044 = t509;
    *(uint8_t*)0x7fff001ff043 = t510;
    *(uint8_t*)0x7fff001ff042 = t511;
    *(uint8_t*)0x7fff001ff041 = t512;
    *(uint64_t*)0x7fff001ff040 = v4648;

    // 0x1412b2c23: cmp r12, rax
    *(bytes<0>*)<sym> = t513;

    // 0x1412b2c29: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4696;

    // 0x1412b2c38: and eax, r8d
    *(bytes<0>*)<sym> = t514;

    // 0x1412b2c3e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t515;
    *(uint8_t*)0x7fff001fee16 = t516;
    *(uint8_t*)0x7fff001fee15 = t517;
    *(uint8_t*)0x7fff001fee14 = t518;
    *(uint8_t*)0x7fff001fee13 = t519;
    *(uint8_t*)0x7fff001fee12 = t520;
    *(uint8_t*)0x7fff001fee11 = t521;
    *(uint64_t*)0x7fff001fee10 = v4714;

    // 0x1412b2cf3: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t522;
    *(uint8_t*)0x7fff001fed86 = t523;
    *(uint8_t*)0x7fff001fed85 = t524;
    *(uint8_t*)0x7fff001fed84 = t525;
    *(uint8_t*)0x7fff001fed83 = t526;
    *(uint8_t*)0x7fff001fed82 = t527;
    *(uint8_t*)0x7fff001fed81 = t528;
    *(uint64_t*)0x7fff001fed80 = v4932;

    // 0x1412b2d39: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t529;
    *(uint8_t*)0x7fff001fed8e = t530;
    *(uint8_t*)0x7fff001fed8d = t531;
    *(uint8_t*)0x7fff001fed8c = t532;
    *(uint8_t*)0x7fff001fed8b = t533;
    *(uint8_t*)0x7fff001fed8a = t534;
    *(uint8_t*)0x7fff001fed89 = t535;
    *(uint64_t*)0x7fff001fed88 = v5012;

    // 0x1412b2d48: and ecx, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x1412b2d4d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t537;
    *(uint8_t*)0x7fff001fee2e = t538;
    *(uint8_t*)0x7fff001fee2d = t539;
    *(uint8_t*)0x7fff001fee2c = t540;
    *(uint8_t*)0x7fff001fee2b = t541;
    *(uint8_t*)0x7fff001fee2a = t542;
    *(uint8_t*)0x7fff001fee29 = t543;
    *(uint64_t*)0x7fff001fee28 = v5035;

    // 0x1412b2d80: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t544;
    *(uint8_t*)0x7fff001fed46 = t545;
    *(uint8_t*)0x7fff001fed45 = t546;
    *(uint8_t*)0x7fff001fed44 = t547;
    *(uint8_t*)0x7fff001fed43 = t548;
    *(uint8_t*)0x7fff001fed42 = t549;
    *(uint8_t*)0x7fff001fed41 = t550;
    *(uint64_t*)0x7fff001fed40 = v5106;

    // 0x1412b2e57: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5349;

    // 0x1412b2eb3: cmp r12, rcx
    *(bytes<0>*)<sym> = t551;

    // 0x1412b2ebc: movzx edx, sil
    *(bytes<0>*)<sym> = t552;
    *(bytes<0>*)<sym> = t553;

    // 0x1412b2ee5: and r8d, edx
    *(bytes<0>*)<sym> = t554;

    // 0x1412b2eeb: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t555;
    *(uint8_t*)0x7fff001fee26 = t556;
    *(uint8_t*)0x7fff001fee25 = t557;
    *(uint8_t*)0x7fff001fee24 = t558;
    *(uint8_t*)0x7fff001fee23 = t559;
    *(uint8_t*)0x7fff001fee22 = t560;
    *(uint8_t*)0x7fff001fee21 = t561;
    *(uint64_t*)0x7fff001fee20 = v5523;

    // 0x1412b2ef9: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t562;
    *(uint8_t*)0x7fff001fed5e = t563;
    *(uint8_t*)0x7fff001fed5d = t564;
    *(uint8_t*)0x7fff001fed5c = t565;
    *(uint8_t*)0x7fff001fed5b = t566;
    *(uint8_t*)0x7fff001fed5a = t567;
    *(uint8_t*)0x7fff001fed59 = t568;
    *(uint64_t*)0x7fff001fed58 = v5554;

    // 0x1412b2fe5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5816;

    // 0x1412b3032: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9ff89531b1756240;

    // 0x1412b30d0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t569;
    *(uint8_t*)0x7fff001fee1e = t570;
    *(uint8_t*)0x7fff001fee1d = t571;
    *(uint8_t*)0x7fff001fee1c = t572;
    *(uint8_t*)0x7fff001fee1b = t573;
    *(uint8_t*)0x7fff001fee1a = t574;
    *(uint8_t*)0x7fff001fee19 = t575;
    *(uint64_t*)0x7fff001fee18 = v6124;

    // 0x1412b30e2: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t576;
    *(uint8_t*)0x7fff001fedde = t577;
    *(uint8_t*)0x7fff001feddd = t578;
    *(uint8_t*)0x7fff001feddc = t579;
    *(uint8_t*)0x7fff001feddb = t580;
    *(uint8_t*)0x7fff001fedda = t581;
    *(uint8_t*)0x7fff001fedd9 = t582;
    *(uint64_t*)0x7fff001fedd8 = v6147;

    // 0x1412b3131: and eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t583;

    // 0x1412b3137: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t584;
    *(uint8_t*)0x7fff001fedd6 = t585;
    *(uint8_t*)0x7fff001fedd5 = t586;
    *(uint8_t*)0x7fff001fedd4 = t587;
    *(uint8_t*)0x7fff001fedd3 = t588;
    *(uint8_t*)0x7fff001fedd2 = t589;
    *(uint8_t*)0x7fff001fedd1 = t590;
    *(uint64_t*)0x7fff001fedd0 = v6245;

    // 0x1412b3175: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6310;

    // 0x1412b3180: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t591;
    *(uint8_t*)0x7fff001fedc6 = t592;
    *(uint8_t*)0x7fff001fedc5 = t593;
    *(uint8_t*)0x7fff001fedc4 = t594;
    *(uint8_t*)0x7fff001fedc3 = t595;
    *(uint8_t*)0x7fff001fedc2 = t596;
    *(uint8_t*)0x7fff001fedc1 = t597;
    *(uint64_t*)0x7fff001fedc0 = v6332;

    // 0x1412b31a3: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5968;

    // 0x1412b31e3: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6224;

    // 0x1412b31ea: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t598;
    *(uint8_t*)0x7fff001fee0e = t599;
    *(uint8_t*)0x7fff001fee0d = t600;
    *(uint8_t*)0x7fff001fee0c = t601;
    *(uint8_t*)0x7fff001fee0b = t602;
    *(uint8_t*)0x7fff001fee0a = t603;
    *(uint8_t*)0x7fff001fee09 = t604;
    *(uint64_t*)0x7fff001fee08 = v6491;

    // 0x1412b3328: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xb1;
    *(uint8_t*)0x7fff001fedce = 0xb1;
    *(uint8_t*)0x7fff001fedcd = 0x92;
    *(uint8_t*)0x7fff001fedcc = 0x9d;
    *(uint8_t*)0x7fff001fedcb = 0xf0;
    *(uint8_t*)0x7fff001fedca = 0xd8;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v6872;

    // 0x1412b3349: lea r12d, [rdx + r14]
    *(bytes<0>*)<sym> = t605;

    // 0x1412b334d: and r12d, r10d
    *(bytes<0>*)<sym> = t606;

    // 0x1412b3365: cmp r13d, r12d
    *(bytes<0>*)<sym> = t607;

    // 0x1412b3383: mov qword ptr [r13 + r15], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v6965;

    // 0x1412b3388: add r9d, ecx
    *(bytes<0>*)<sym> = t608;

    // 0x1412b338b: add eax, r9d
    *(bytes<0>*)<sym> = t609;

    // 0x1412b338e: and r10d, eax
    *(bytes<0>*)<sym> = t610;

    // 0x1412b33a3: add edx, eax
    *(bytes<0>*)<sym> = t611;

    // 0x1412b33a7: cmp ebx, r10d
    *(bytes<0>*)<sym> = t612;

    // 0x1412b33b2: mov qword ptr [r10], r11
    *(uint8_t*)0x7fff001fee47 = t613;
    *(uint8_t*)0x7fff001fee46 = t614;
    *(uint8_t*)0x7fff001fee45 = t615;
    *(uint8_t*)0x7fff001fee44 = t616;
    *(uint8_t*)0x7fff001fee43 = t617;
    *(uint8_t*)0x7fff001fee42 = t618;
    *(uint8_t*)0x7fff001fee41 = t619;
    *(uint64_t*)0x7fff001fee40 = v7060;

    // 0x1412b33b9: mov qword ptr [r10 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t620;
    *(uint8_t*)0x7fff001fee4e = t621;
    *(uint8_t*)0x7fff001fee4d = t622;
    *(uint8_t*)0x7fff001fee4c = t623;
    *(uint8_t*)0x7fff001fee4b = t624;
    *(uint8_t*)0x7fff001fee4a = t625;
    *(uint8_t*)0x7fff001fee49 = t626;
    *(uint64_t*)0x7fff001fee48 = v7073;

    // 0x1412b33bd: mov qword ptr [r10 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t627;
    *(uint8_t*)0x7fff001fee8e = t628;
    *(uint8_t*)0x7fff001fee8d = t629;
    *(uint8_t*)0x7fff001fee8c = t630;
    *(uint8_t*)0x7fff001fee8b = t631;
    *(uint8_t*)0x7fff001fee8a = t632;
    *(uint8_t*)0x7fff001fee89 = t633;
    *(uint64_t*)0x7fff001fee88 = v6841;

    // 0x1412b33c5: mov qword ptr [r10 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t634;
    *(uint8_t*)0x7fff001feece = t635;
    *(uint8_t*)0x7fff001feecd = t636;
    *(uint8_t*)0x7fff001feecc = t637;
    *(uint8_t*)0x7fff001feecb = t638;
    *(uint8_t*)0x7fff001feeca = t639;
    *(uint8_t*)0x7fff001feec9 = t640;
    *(uint64_t*)0x7fff001feec8 = v7097;

    // 0x1412b33d2: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t641;

    // 0x1412b33dd: and r8d, ecx
    *(bytes<0>*)<sym> = t642;

    // 0x1412b33e0: or r8d, eax
    *(bytes<0>*)<sym> = t643;

    // 0x1412b33e3: add r8d, edx
    *(bytes<0>*)<sym> = t644;

    // 0x1412b34f7: mov qword ptr [r13 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t645;
    *(uint8_t*)0x7fff001feeee = t646;
    *(uint8_t*)0x7fff001feeed = t647;
    *(uint8_t*)0x7fff001feeec = t648;
    *(uint8_t*)0x7fff001feeeb = t649;
    *(uint8_t*)0x7fff001feeea = t650;
    *(uint8_t*)0x7fff001feee9 = t651;
    *(uint64_t*)0x7fff001feee8 = v7449;

    // 0x1412b3517: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7486;

    // 0x1412b35b8: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t652;
    *(uint8_t*)0x7fff001fefde = t653;
    *(uint8_t*)0x7fff001fefdd = t654;
    *(uint8_t*)0x7fff001fefdc = t655;
    *(uint8_t*)0x7fff001fefdb = t656;
    *(uint8_t*)0x7fff001fefda = t657;
    *(uint8_t*)0x7fff001fefd9 = t658;
    *(uint64_t*)0x7fff001fefd8 = v7671;

    // 0x1412b35d7: mov qword ptr [r13 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t659;
    *(uint8_t*)0x7fff001fefe6 = t660;
    *(uint8_t*)0x7fff001fefe5 = t661;
    *(uint8_t*)0x7fff001fefe4 = t662;
    *(uint8_t*)0x7fff001fefe3 = t663;
    *(uint8_t*)0x7fff001fefe2 = t664;
    *(uint8_t*)0x7fff001fefe1 = t665;
    *(uint64_t*)0x7fff001fefe0 = v7704;

    // 0x14039c3c5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xc3;
    *(uint64_t*)0x7fff001fee38 = 0x14039c3ca;

    // 0x14039c3d2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xc3;
    *(uint64_t*)0x7fff001feff8 = 0x14039c3d6;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t666;
    *(uint8_t*)0x7fff001feff6 = t667;
    *(uint8_t*)0x7fff001feff5 = t668;
    *(uint8_t*)0x7fff001feff4 = t669;
    *(uint8_t*)0x7fff001feff3 = t670;
    *(uint8_t*)0x7fff001feff2 = t671;
    *(uint8_t*)0x7fff001feff1 = t672;
    *(uint64_t*)0x7fff001feff0 = v7847;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t673;
    *(uint8_t*)0x7fff001fefee = t674;
    *(uint8_t*)0x7fff001fefed = t675;
    *(uint8_t*)0x7fff001fefec = t676;
    *(uint8_t*)0x7fff001fefeb = t677;
    *(uint8_t*)0x7fff001fefea = t678;
    *(uint8_t*)0x7fff001fefe9 = t679;
    *(uint64_t*)0x7fff001fefe8 = v7879;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t680;
    *(uint8_t*)0x7fff001fefe6 = t681;
    *(uint8_t*)0x7fff001fefe5 = t682;
    *(uint8_t*)0x7fff001fefe4 = t683;
    *(uint8_t*)0x7fff001fefe3 = t684;
    *(uint8_t*)0x7fff001fefe2 = t685;
    *(uint8_t*)0x7fff001fefe1 = t686;
    *(uint64_t*)0x7fff001fefe0 = v7877;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0xf82ed3b1245de5d6: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t687;
    *(uint8_t*)0x974170a781aef55c = t687;

    // 0xf82ed3b1245de5d8: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t688;
    *(uint8_t*)0x974170a781aef55c = t688;

    // 0xf82ed3b1245de5da: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t689;
    *(uint8_t*)0x974170a781aef55c = t689;

    // 0xf82ed3b1245de5dc: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t690;
    *(uint8_t*)0x974170a781aef55c = t690;

    // 0xf82ed3b1245de5de: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t691;
    *(uint8_t*)0x974170a781aef55c = t691;

    // 0xf82ed3b1245de5e0: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t692;
    *(uint8_t*)0x974170a781aef55c = t692;

    // 0xf82ed3b1245de5e2: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t693;
    *(uint8_t*)0x974170a781aef55c = t693;

    // 0xf82ed3b1245de5e4: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t694;
    *(uint8_t*)0x974170a781aef55c = t694;

    // 0xf82ed3b1245de5e6: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t695;
    *(uint8_t*)0x974170a781aef55c = t695;

    // 0xf82ed3b1245de5e8: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t696;
    *(uint8_t*)0x974170a781aef55c = t696;

    // 0xf82ed3b1245de5ea: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t697;
    *(uint8_t*)0x974170a781aef55c = t697;

    // 0xf82ed3b1245de5ec: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t698;
    *(uint8_t*)0x974170a781aef55c = t698;

    // 0xf82ed3b1245de5ee: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t699;
    *(uint8_t*)0x974170a781aef55c = t699;

    // 0xf82ed3b1245de5f0: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t700;
    *(uint8_t*)0x974170a781aef55c = t700;

    // 0xf82ed3b1245de5f2: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t701;
    *(uint8_t*)0x974170a781aef55c = t701;

    // 0xf82ed3b1245de5f4: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t702;
    *(uint8_t*)0x974170a781aef55c = t702;

    // 0xf82ed3b1245de5f6: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t703;
    *(uint8_t*)0x974170a781aef55c = t703;

    // 0xf82ed3b1245de5f8: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t704;
    *(uint8_t*)0x974170a781aef55c = t704;

    // 0xf82ed3b1245de5fa: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t705;
    *(uint8_t*)0x974170a781aef55c = t705;

    // 0xf82ed3b1245de5fc: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t706;
    *(uint8_t*)0x974170a781aef55c = t706;

    // 0xf82ed3b1245de5fe: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t707;
    *(uint8_t*)0x974170a781aef55c = t707;

    // 0xf82ed3b1245de600: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t708;
    *(uint8_t*)0x974170a781aef55c = t708;

    // 0xf82ed3b1245de602: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t709;
    *(uint8_t*)0x974170a781aef55c = t709;

    // 0xf82ed3b1245de604: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t710;
    *(uint8_t*)0x974170a781aef55c = t710;

    // 0xf82ed3b1245de606: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t711;
    *(uint8_t*)0x974170a781aef55c = t711;

    // 0xf82ed3b1245de608: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t712;
    *(uint8_t*)0x974170a781aef55c = t712;

    // 0xf82ed3b1245de60a: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t713;
    *(uint8_t*)0x974170a781aef55c = t713;

    // 0xf82ed3b1245de60c: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t714;
    *(uint8_t*)0x974170a781aef55c = t714;

    // 0xf82ed3b1245de60e: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t715;
    *(uint8_t*)0x974170a781aef55c = t715;

    // 0xf82ed3b1245de610: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t716;
    *(uint8_t*)0x974170a781aef55c = t716;

    // 0xf82ed3b1245de612: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t717;
    *(uint8_t*)0x974170a781aef55c = t717;

    // 0xf82ed3b1245de614: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t718;
    *(uint8_t*)0x974170a781aef55c = t718;

    // 0xf82ed3b1245de616: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t719;
    *(uint8_t*)0x974170a781aef55c = t719;

    // 0xf82ed3b1245de618: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t720;
    *(uint8_t*)0x974170a781aef55c = t720;

    // 0xf82ed3b1245de61a: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t721;
    *(uint8_t*)0x974170a781aef55c = t721;

    // 0xf82ed3b1245de61c: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t722;
    *(uint8_t*)0x974170a781aef55c = t722;

    // 0xf82ed3b1245de61e: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t723;
    *(uint8_t*)0x974170a781aef55c = t723;

    // 0xf82ed3b1245de620: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t724;
    *(uint8_t*)0x974170a781aef55c = t724;

    // 0xf82ed3b1245de622: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t725;
    *(uint8_t*)0x974170a781aef55c = t725;

    // 0xf82ed3b1245de624: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t726;
    *(uint8_t*)0x974170a781aef55c = t726;

    // 0xf82ed3b1245de626: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t727;
    *(uint8_t*)0x974170a781aef55c = t727;

    // 0xf82ed3b1245de628: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t728;
    *(uint8_t*)0x974170a781aef55c = t728;

    // 0xf82ed3b1245de62a: add byte ptr [rax], al
    *(uint8_t*)0x974170a781aef55c = t729;
    *(uint8_t*)0x974170a781aef55c = t729;
```
