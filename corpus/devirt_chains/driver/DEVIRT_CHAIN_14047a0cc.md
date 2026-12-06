# Devirtualized pseudocode — chain driver_14047a0cc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047a0cc` |
| seed | `0x2a0635bba5f45aa2` |
| insns_emulated | `1717` |
| expected_insns | `1586` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1562 |
| raw mem_writes | 1525 |
| stmts after lifting | 3087 |
| constant-only writes before fold | 1710 |
| constant-only writes after fold  | 1710 |
| byte-stores coalesced | 152 |
| stmts killed by DCE | 1112 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3832 ^ v3830)
    t2 = (v3834 * v3830)
    t3 = (v3845 >> 0x3c)
    t4 = (v3871 >> 0x20)
    t5 = zext<?>(v3882)
    t6 = (v3875 >> (zext<64>(extract<7:0>(v3847)) & 0x3f))
    t7 = (v3902 ^ v3900)
    t8 = (v3904 * v3900)
    t9 = (v3915 >> 0x3c)
   t10 = (v3924 >> 0x20)
   t11 = zext<?>(v3935)
   t12 = (v3928 >> (zext<64>(extract<7:0>(v3917)) & 0x3f))
   t13 = (v3885 ^ v3841)
   t14 = (v3945 * v3830)
   t15 = (v3938 ^ v3911)
   t16 = (v3956 * v3900)
   t17 = (v3963 ^ v3952)
   t18 = (v3976 ^ v3974)
   t19 = (v3978 * v3974)
   t20 = (v3989 >> 0x3c)
   t21 = (v3998 >> 0x20)
   t22 = zext<?>(v4009)
   t23 = (v4002 >> (zext<64>(extract<7:0>(v3991)) & 0x3f))
   t24 = (v4019 ^ v3967)
   t25 = (v4012 ^ v3985)
   t26 = (v4028 * v3974)
   t27 = (v4035 ^ v3952)
   t28 = (v4046 ^ v4039)
   t29 = (v4048 | v4021)
   t30 = concat(0x0, ((v4098 == 1) ? 0x1 : 0x0))
   t31 = (v4104 ^ v4102)
   t32 = (v4106 * v4102)
   t33 = (v4117 >> 0x3c)
   t34 = (v4126 >> 0x20)
   t35 = zext<?>(v4137)
   t36 = (v4130 >> (zext<64>(extract<7:0>(v4119)) & 0x3f))
   t37 = (v4140 ^ v4113)
   t38 = (v4147 * v4102)
   t39 = concat(0x0, (((v4098 == 1) ? 0x1 : 0x0) & 0x1))
   t40 = (v4154 ^ v3952)
   t41 = concat(0x0, ((v4180 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v4187)
   t43 = zext<?>(v4190)
   t44 = (v4213 ^ v4211)
   t45 = (v4215 * v4211)
   t46 = (v4226 >> 0x3c)
   t47 = (v4235 >> 0x20)
   t48 = zext<?>(v4246)
   t49 = (v4239 >> (zext<64>(extract<7:0>(v4228)) & 0x3f))
   t50 = (v4249 ^ v4222)
   t51 = (v4256 * v4211)
   t52 = (v4263 ^ v3952)
   t53 = (v4267 - v3892)
   t54 = (v4274 - v4089)
   t55 = (v4290 + v4282)
   t56 = (v4292 * v4198)
   t57 = (v4341 ^ v4339)
   t58 = (v4343 * v4339)
   t59 = (v4354 >> 0x3c)
   t60 = (v4391 >> 0x20)
   t61 = zext<?>(v4402)
   t62 = (v4395 >> (zext<64>(extract<7:0>(v4356)) & 0x3f))
   t63 = (v4405 ^ v4350)
   t64 = (v4412 * v4339)
   t65 = (v4425 ^ v4423)
   t66 = (v4427 * v4423)
   t67 = (v4438 >> 0x3c)
   t68 = (v4447 >> 0x20)
   t69 = zext<?>(v4458)
   t70 = (v4451 >> (zext<64>(extract<7:0>(v4440)) & 0x3f))
   t71 = (v4461 ^ v4434)
   t72 = (v4468 * v4423)
   t73 = (v4475 ^ v4419)
   t74 = (v4486 ^ v4479)
   t75 = (v4497 ^ v4495)
   t76 = (v4499 * v4495)
   t77 = (v4510 >> 0x3c)
   t78 = (v4519 >> 0x20)
   t79 = zext<?>(v4530)
   t80 = (v4523 >> (zext<64>(extract<7:0>(v4512)) & 0x3f))
   t81 = (v4533 ^ v4506)
   t82 = (v4540 * v4495)
   t83 = (v4547 ^ v4419)
   t84 = (v4558 ^ v4551)
   t85 = -(v4300)
   t86 = (v4560 | v4488)
   t87 = concat(0x8da5accdb4eca3, ((v4614 == 1) ? 0x1 : 0x0))
   t88 = (v4620 ^ v4618)
   t89 = (v4622 * v4618)
   t90 = (v4633 >> 0x3c)
   t91 = (v4642 >> 0x20)
   t92 = zext<?>(v4653)
   t93 = (v4646 >> (zext<64>(extract<7:0>(v4635)) & 0x3f))
   t94 = (v4656 ^ v4629)
   t95 = (v4663 * v4618)
   t96 = concat(0x0, (0x1 & ((v4614 == 1) ? 0x1 : 0x0)))
   t97 = (v4670 ^ v4419)
   t98 = concat(0x0, ((v4703 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v4708)
  t100 = (v3729 ^ v4711)
  t101 = (v4713 * v4711)
  t102 = (v4724 >> 0x3c)
  t103 = (v4733 >> 0x20)
  t104 = zext<?>(v4744)
  t105 = (v4737 >> (zext<64>(extract<7:0>(v4726)) & 0x3f))
  t106 = zext<?>(v4754)
  t107 = (v4747 ^ v4720)
  t108 = (v4762 * v4711)
  t109 = (v4769 ^ v4419)
  t110 = (v4773 - v3892)
  t111 = (v4780 - v4089)
  t112 = (v4790 - v4300)
  t113 = (v4798 - v4605)
  t114 = (v4814 + v4806)
  t115 = (v4847 + v4300)
  t116 = (v4855 + v4605)
  t117 = (v4871 + v4863)
  t118 = (v4816 * v4755)
  t119 = (v4873 + v4881)
  t120 = concat(extract<63:8>(v4881), 0x0)
  t121 = concat(extract<63:8>(v4881), 0x50)
  t122 = zext<?>(v4928)
  t123 = zext<?>(v4938)
  t124 = zext<?>(v4946)
  t125 = zext<?>(v4954)
  t126 = (v4962 * v4955)
  t127 = (v4968 + v4964)
  t128 = (v4970 * v2315)
  t129 = (v5140 | v4755)
  t130 = (v5142 | v5133)
  t131 = (v5179 * v4955)
  t132 = (v5185 + v5181)
  t133 = (v5187 * v4993)
  t134 = (v5226 | v4755)
  t135 = (v5240 | v5233)
  t136 = (v4995 - v4997)
  t137 = (v5247 * v5254)
  t138 = (v5262 + v4997)
  t139 = (v4993 - v5369)
  t140 = (v5379 + v5387)
  t141 = (v5403 + v5369)
  t142 = (v5351 - v5407)
  t143 = (v5435 - v5427)
  t144 = (v5445 + v5427)
  t145 = (v5825 * v4191)
  t146 = (v5815 - v5827)
  t147 = (v5807 + v5831)
  t148 = (v5831 - v5847)
  t149 = (v5851 + v5823)
  t150 = (v5859 * v4755)
  t151 = (v5895 + v5827)
  t152 = (v5903 + v5847)
  t153 = (v5911 + v5867)
  t154 = (v5919 + v4885)
  t155 = (v5935 + v5927)
  t156 = (v5999 & v5997)
  t157 = (0x30 + v5980)
  t158 = (v6008 & v5997)
  t159 = (v6017 >> 0x25)
  t160 = zext<?>(v6034)
  t161 = zext<?>(v6037)
  t162 = (v6038 << 0x25)
  t163 = (v6046 | v6010)
  t164 = concat(extract<63:8>(v6010), 0x0)
  t165 = (v6117 - v6053)
  t166 = (v6159 * v5982)
  t167 = (v6176 >> 0x25)
  t168 = (v6161 + 0x14)
  t169 = (v6185 & v5997)
  t170 = zext<?>(v6208)
  t171 = (v6209 << 0x25)
  t172 = (v6217 | v6193)
  t173 = (v6231 - v6224)
  t174 = (v5980 + 0x38)
  t175 = (v6256 & v5997)
  t176 = zext<?>(v6279)
  t177 = (v6280 << 0x25)
  t178 = (v6288 | v6264)
  t179 = (v6443 - v6295)
  t180 = (v6481 * v6468)
  t181 = (v6498 >> 0x25)
  t182 = (0x8 + v6483)
  t183 = (v6507 & v5997)
  t184 = zext<?>(v6524)
  t185 = (v6525 << 0x25)
  t186 = (v6533 | v6509)
  t187 = (v6115 - v6540)
  t188 = (v8109 ^ v8105)
  t189 = (v8111 * v8105)
  t190 = (v8122 >> 0x3c)
  t191 = (v8148 >> 0x20)
  t192 = zext<?>(v8159)
  t193 = (v8152 >> (zext<64>(extract<7:0>(v8124)) & 0x3f))
  t194 = (v8181 ^ v8179)
  t195 = (v8183 * v8179)
  t196 = (v8194 >> 0x3c)
  t197 = (v8203 >> 0x20)
  t198 = zext<?>(v8214)
  t199 = (v8207 >> (zext<64>(extract<7:0>(v8196)) & 0x3f))
  t200 = (v8162 ^ v8118)
  t201 = (v8224 * v8105)
  t202 = (v8217 ^ v8190)
  t203 = (v8235 * v8179)
  t204 = (v8231 ^ v8242)
  t205 = (v8255 ^ v8253)
  t206 = (v8257 * v8253)
  t207 = (v8268 >> 0x3c)
  t208 = (v8277 >> 0x20)
  t209 = zext<?>(v8288)
  t210 = (v8281 >> (zext<64>(extract<7:0>(v8270)) & 0x3f))
  t211 = (v8298 ^ v8246)
  t212 = (v8291 ^ v8264)
  t213 = (v8307 * v8253)
  t214 = (v8314 ^ v8242)
  t215 = (v8325 ^ v8318)
  t216 = concat(extract<63:8>(v8318), 0x1)
  t217 = (v8334 | v8300)
  t218 = concat(extract<63:8>(v8190), ((v8409 == 1) ? 0x1 : 0x0))
  t219 = (v8426 ^ v8424)
  t220 = (v8428 * v8424)
  t221 = (v8439 >> 0x3c)
  t222 = (v8448 >> 0x20)
  t223 = zext<?>(v8459)
  t224 = (v8452 >> (zext<64>(extract<7:0>(v8441)) & 0x3f))
  t225 = (v8462 ^ v8435)
  t226 = (v8469 * v8424)
  t227 = concat(extract<63:8>(v8190), (((v8409 == 1) ? 0x1 : 0x0) & 0x1))
  t228 = (v8476 ^ v8242)
  t229 = (v8494 ^ v8487)
  t230 = concat(0x0, ((v8508 == 1) ? 0x1 : 0x0))
  t231 = (v8527 ^ v8525)
  t232 = (v8529 * v8525)
  t233 = (v8540 >> 0x3c)
  t234 = (v8549 >> 0x20)
  t235 = zext<?>(v8560)
  t236 = (v8553 >> (zext<64>(extract<7:0>(v8542)) & 0x3f))
  t237 = zext<?>(v8571)
  t238 = zext<?>(v8574)
  t239 = (v8563 ^ v8536)
  t240 = (v8595 * v8525)
  t241 = (v8602 ^ v8242)
  t242 = (v8624 - v8372)
  t243 = (v8626 - v8391)
  t244 = (v8655 + v8647)
  t245 = (v8657 * v8582)
  t246 = concat(extract<63:8>(v8582), 0x0)
  t247 = zext<?>(v8889)
  t248 = concat(extract<63:8>(v8890), 0x0)
  t249 = (v8899 + v8883)
  t250 = (v8901 + v8634)
  t251 = (v8917 - v8909)
  t252 = (v9135 - v8883)
  t253 = (v9159 + v9151)
  t254 = (v8909 + v6948)
  t255 = (v9185 + v9177)
  t256 = (v9257 * v9316)
  t257 = (v9346 - v9222)
  t258 = (v9356 + v9348)
  t259 = (v9358 * v9316)
  t260 = (v9368 + v9376)
  t261 = (v9395 | v8404)
  t262 = concat(0x7b567b3d614329, ((v9402 == 0) ? 0x1 : 0x0))
  t263 = concat(0x7b567b3d614329, (((v9402 == 0) ? 0x1 : 0x0) & 0x5a))
  t264 = zext<?>(v9421)
  t265 = (v9431 * v6468)
  t266 = (v9433 * v9424)
  t267 = (v9437 + v6483)
  t268 = (v9510 * v9316)
  t269 = (v9549 * v9705)
  t270 = (v9771 * v5982)
  t271 = (v9773 * v9424)
  t272 = (v9777 + v6161)
  t273 = (v9791 * v9316)
  t274 = zext<?>(v9813)
  t275 = zext<?>(v9816)
  t276 = zext<?>(v9824)
  t277 = zext<?>(v9827)
  t278 = (v9835 >> 0x1a)
  t279 = zext<?>(v9846)
  t280 = zext<?>(v9849)
  t281 = zext<?>(v9865)
  t282 = zext<?>(v9891)
  t283 = (v9866 << 0x1a)
  t284 = (v9828 | v9899)
  t285 = (v9837 >> 0x34)
  t286 = concat(extract<63:16>(v9913), (extract<15:0>(v9913) + zext<?>(v9922)))
  t287 = (v10032 & v9906)
  t288 = zext<?>(v10042)
  t289 = (v10043 << 0x34)
  t290 = (v10034 | v10045)
  t291 = (v10061 - v10052)
  t292 = (v10087 - v10077)
  t293 = (v10089 + v8606)
  t294 = (v10105 - v10077)
  t295 = (v10077 + v10117)
  t296 = (v10097 - v10117)
  t297 = (v10137 + v10129)
  t298 = (v10139 * v10147)
  t299 = (v10149 + v10121)
  t300 = (v10059 - v10153)
  t301 = (v10085 + v10194)
  t302 = (v10202 - v10196)
  t303 = (v10224 - v10216)
  t304 = (v10234 + v10216)
  t305 = (v10200 - v10238)
  t306 = (v10254 + v10238)
  t307 = (v10287 + v10198)
  t308 = (v10198 + v10297)
  t309 = (v10309 - v10299)
  t310 = (v10301 - v10319)
  t311 = (v10331 + v10323)
  t312 = (v10319 + v10299)
  t313 = (v10349 + v10341)
  t314 = (v10467 * v10147)
  t315 = (v10457 - v10475)
  t316 = (v10487 + v10479)
  t317 = (v10507 + v10501)
  t318 = (v10543 + v10475)
  t319 = (v10575 + v10567)
  t320 = (v10577 + v9930)
  t321 = (v10761 * v10759)
  t322 = (v10767 >> 0x20)
  t323 = (v10776 >> 0x3c)
  t324 = (v10769 >> (zext<64>(extract<7:0>(v10778)) & 0x3f))
  t325 = (v10785 ^ v10763)
  t326 = (v10794 * v10759)
  t327 = (v10801 ^ v10755)
  t328 = (v10757 << 0x30)
  t329 = (v10812 | v10651)
  t330 = (v10826 * v10805)
  t331 = -(v10828)
  t332 = (v10844 * v10805)
  t333 = (v10850 ^ v10755)
  t334 = (v10852 ^ v10846)
  t335 = (v10866 * v10805)
  t336 = (v10872 - v10868)
  t337 = (v10938 * v10936)
  t338 = (v10944 >> 0x20)
  t339 = (v10953 >> 0x3c)
  t340 = (v10946 >> (zext<64>(extract<7:0>(v10955)) & 0x3f))
  t341 = (v10962 ^ v10940)
  t342 = (v10969 * v10936)
  t343 = (v10976 ^ v10934)
  t344 = (v10987 * v10980)
  t345 = (v10993 ^ v10989)
  t346 = (v11002 * v10980)
  t347 = (v11008 ^ v11004)
  t348 = (v11017 * v10980)
  t349 = (v11023 ^ v11019)
  t350 = (v11042 * v10932)
  t351 = extract<127:64>((zext<?>(v11042) * zext<?>(v10932)))
  t352 = extract<63:0>(bvudiv(concat(v11045, v11044), 0x0))
  t353 = extract<63:0>(bvurem(concat(v11045, v11044), 0x0))
  t354 = extract<63:56>(v2048)
  t355 = extract<55:48>(v2048)
  t356 = extract<47:40>(v2048)
  t357 = extract<39:32>(v2048)
  t358 = extract<31:24>(v2048)
  t359 = extract<23:16>(v2048)
  t360 = extract<15:8>(v2048)
  t361 = extract<63:56>(v2050)
  t362 = extract<55:48>(v2050)
  t363 = extract<47:40>(v2050)
  t364 = extract<39:32>(v2050)
  t365 = extract<31:24>(v2050)
  t366 = extract<23:16>(v2050)
  t367 = extract<15:8>(v2050)
  t368 = extract<63:56>(v2054)
  t369 = extract<55:48>(v2054)
  t370 = extract<47:40>(v2054)
  t371 = extract<39:32>(v2054)
  t372 = extract<31:24>(v2054)
  t373 = extract<23:16>(v2054)
  t374 = extract<15:8>(v2054)
  t375 = extract<63:56>(v2058)
  t376 = extract<55:48>(v2058)
  t377 = extract<47:40>(v2058)
  t378 = extract<39:32>(v2058)
  t379 = extract<31:24>(v2058)
  t380 = extract<23:16>(v2058)
  t381 = extract<15:8>(v2058)
  t382 = extract<63:56>(v2056)
  t383 = extract<55:48>(v2056)
  t384 = extract<47:40>(v2056)
  t385 = extract<39:32>(v2056)
  t386 = extract<31:24>(v2056)
  t387 = extract<23:16>(v2056)
  t388 = extract<15:8>(v2056)
  t389 = extract<63:56>(v2051)
  t390 = extract<55:48>(v2051)
  t391 = extract<47:40>(v2051)
  t392 = extract<39:32>(v2051)
  t393 = extract<31:24>(v2051)
  t394 = extract<23:16>(v2051)
  t395 = extract<15:8>(v2051)
  t396 = extract<63:56>(v2053)
  t397 = extract<55:48>(v2053)
  t398 = extract<47:40>(v2053)
  t399 = extract<39:32>(v2053)
  t400 = extract<31:24>(v2053)
  t401 = extract<23:16>(v2053)
  t402 = extract<15:8>(v2053)
  t403 = extract<63:56>(v2055)
  t404 = extract<55:48>(v2055)
  t405 = extract<47:40>(v2055)
  t406 = extract<39:32>(v2055)
  t407 = extract<31:24>(v2055)
  t408 = extract<23:16>(v2055)
  t409 = extract<15:8>(v2055)
  t410 = extract<63:56>(v2057)
  t411 = extract<55:48>(v2057)
  t412 = extract<47:40>(v2057)
  t413 = extract<39:32>(v2057)
  t414 = extract<31:24>(v2057)
  t415 = extract<23:16>(v2057)
  t416 = extract<15:8>(v2057)
  t417 = extract<63:56>(v2403)
  t418 = extract<55:48>(v2403)
  t419 = extract<47:40>(v2403)
  t420 = extract<39:32>(v2403)
  t421 = extract<31:24>(v2403)
  t422 = extract<23:16>(v2403)
  t423 = extract<15:8>(v2403)
  t424 = extract<63:56>(v2059)
  t425 = extract<55:48>(v2059)
  t426 = extract<47:40>(v2059)
  t427 = extract<39:32>(v2059)
  t428 = extract<31:24>(v2059)
  t429 = extract<23:16>(v2059)
  t430 = extract<15:8>(v2059)
  t431 = extract<63:56>(v2049)
  t432 = extract<55:48>(v2049)
  t433 = extract<47:40>(v2049)
  t434 = extract<39:32>(v2049)
  t435 = extract<31:24>(v2049)
  t436 = extract<23:16>(v2049)
  t437 = extract<15:8>(v2049)
  t438 = extract<31:0>(v3847)
  t439 = extract<31:0>(v3917)
  t440 = extract<31:0>(v3991)
  t441 = extract<31:0>(v4119)
  t442 = (v4165 - v4172)
  t443 = (((v4098 == 1) ? 0x1 : 0x0) & 0x1)
  t444 = zext<?>(v4186)
  t445 = (extract<31:0>(v4184) & v4187)
  t446 = extract<63:56>(v4191)
  t447 = extract<55:48>(v4191)
  t448 = extract<47:40>(v4191)
  t449 = extract<39:32>(v4191)
  t450 = extract<31:24>(v4190)
  t451 = extract<23:16>(v4190)
  t452 = extract<15:8>(v4190)
  t453 = extract<31:0>(v4228)
  t454 = extract<31:0>(v4356)
  t455 = extract<31:0>(v4440)
  t456 = extract<31:0>(v4512)
  t457 = extract<31:0>(v4635)
  t458 = (v4681 - v4688)
  t459 = (0x1 & ((v4614 == 1) ? 0x1 : 0x0))
  t460 = zext<?>(v4707)
  t461 = extract<31:0>(v4726)
  t462 = (extract<31:0>(v4705) & v4708)
  t463 = extract<63:56>(v4885)
  t464 = extract<55:48>(v4885)
  t465 = extract<47:40>(v4885)
  t466 = extract<39:32>(v4885)
  t467 = extract<31:24>(v4885)
  t468 = extract<23:16>(v4885)
  t469 = extract<15:8>(v4885)
  t470 = (0x50 | v4190)
  t471 = (0x50 & v4928)
  t472 = (v4938 & 0x1)
  t473 = (v4946 | v4754)
  t474 = extract<63:56>(v4893)
  t475 = extract<55:48>(v4893)
  t476 = extract<47:40>(v4893)
  t477 = extract<39:32>(v4893)
  t478 = extract<31:24>(v4893)
  t479 = extract<23:16>(v4893)
  t480 = extract<15:8>(v4893)
  t481 = extract<63:56>(v5010)
  t482 = extract<55:48>(v5010)
  t483 = extract<47:40>(v5010)
  t484 = extract<39:32>(v5010)
  t485 = extract<31:24>(v5010)
  t486 = extract<23:16>(v5010)
  t487 = extract<15:8>(v5010)
  t488 = extract<63:56>(v5195)
  t489 = extract<55:48>(v5195)
  t490 = extract<47:40>(v5195)
  t491 = extract<39:32>(v5195)
  t492 = extract<31:24>(v5195)
  t493 = extract<23:16>(v5195)
  t494 = extract<15:8>(v5195)
  t495 = extract<63:56>(v5286)
  t496 = extract<55:48>(v5286)
  t497 = extract<47:40>(v5286)
  t498 = extract<39:32>(v5286)
  t499 = extract<31:24>(v5286)
  t500 = extract<23:16>(v5286)
  t501 = extract<15:8>(v5286)
  t502 = extract<63:56>(v5449)
  t503 = extract<55:48>(v5449)
  t504 = extract<47:40>(v5449)
  t505 = extract<39:32>(v5449)
  t506 = extract<31:24>(v5449)
  t507 = extract<23:16>(v5449)
  t508 = extract<15:8>(v5449)
  t509 = extract<63:56>(v5953)
  t510 = extract<55:48>(v5953)
  t511 = extract<47:40>(v5953)
  t512 = extract<39:32>(v5953)
  t513 = extract<31:24>(v5953)
  t514 = extract<23:16>(v5953)
  t515 = extract<15:8>(v5953)
  t516 = extract<63:56>(v5982)
  t517 = extract<55:48>(v5982)
  t518 = extract<47:40>(v5982)
  t519 = extract<39:32>(v5982)
  t520 = extract<31:24>(v5982)
  t521 = extract<23:16>(v5982)
  t522 = extract<15:8>(v5982)
  t523 = (v6010 - v6001)
  t524 = extract<31:0>(v6019)
  t525 = (v6034 + zext<?>(v6028))
  t526 = extract<63:56>(v6161)
  t527 = extract<55:48>(v6161)
  t528 = extract<47:40>(v6161)
  t529 = extract<39:32>(v6161)
  t530 = extract<31:24>(v6161)
  t531 = extract<23:16>(v6161)
  t532 = extract<15:8>(v6161)
  t533 = (v6193 - 0x14)
  t534 = (extract<31:0>(v6178) + zext<?>(v6202))
  t535 = (v6264 - 0x38)
  t536 = (extract<31:0>(v6019) + zext<?>(v6273))
  t537 = extract<63:56>(v6468)
  t538 = extract<55:48>(v6468)
  t539 = extract<47:40>(v6468)
  t540 = extract<39:32>(v6468)
  t541 = extract<31:24>(v6468)
  t542 = extract<23:16>(v6468)
  t543 = extract<15:8>(v6468)
  t544 = extract<63:56>(v6483)
  t545 = extract<55:48>(v6483)
  t546 = extract<47:40>(v6483)
  t547 = extract<39:32>(v6483)
  t548 = extract<31:24>(v6483)
  t549 = extract<23:16>(v6483)
  t550 = extract<15:8>(v6483)
  t551 = (v6509 - 0x8)
  t552 = (extract<31:0>(v6500) + zext<?>(v6518))
  t553 = extract<63:56>(v6540)
  t554 = extract<55:48>(v6540)
  t555 = extract<47:40>(v6540)
  t556 = extract<39:32>(v6540)
  t557 = extract<31:24>(v6540)
  t558 = extract<23:16>(v6540)
  t559 = extract<15:8>(v6540)
  t560 = extract<63:56>(v6948)
  t561 = extract<55:48>(v6948)
  t562 = extract<47:40>(v6948)
  t563 = extract<39:32>(v6948)
  t564 = extract<31:24>(v6948)
  t565 = extract<23:16>(v6948)
  t566 = extract<15:8>(v6948)
  t567 = extract<63:56>(v6961)
  t568 = extract<55:48>(v6961)
  t569 = extract<47:40>(v6961)
  t570 = extract<39:32>(v6961)
  t571 = extract<31:24>(v6961)
  t572 = extract<23:16>(v6961)
  t573 = extract<15:8>(v6961)
  t574 = extract<63:56>(v6974)
  t575 = extract<55:48>(v6974)
  t576 = extract<47:40>(v6974)
  t577 = extract<39:32>(v6974)
  t578 = extract<31:24>(v6974)
  t579 = extract<23:16>(v6974)
  t580 = extract<15:8>(v6974)
  t581 = extract<63:56>(v6987)
  t582 = extract<55:48>(v6987)
  t583 = extract<47:40>(v6987)
  t584 = extract<39:32>(v6987)
  t585 = extract<31:24>(v6987)
  t586 = extract<23:16>(v6987)
  t587 = extract<15:8>(v6987)
  t588 = extract<63:56>(v7013)
  t589 = extract<55:48>(v7013)
  t590 = extract<47:40>(v7013)
  t591 = extract<39:32>(v7013)
  t592 = extract<31:24>(v7013)
  t593 = extract<23:16>(v7013)
  t594 = extract<15:8>(v7013)
  t595 = extract<63:56>(v7026)
  t596 = extract<55:48>(v7026)
  t597 = extract<47:40>(v7026)
  t598 = extract<39:32>(v7026)
  t599 = extract<31:24>(v7026)
  t600 = extract<23:16>(v7026)
  t601 = extract<15:8>(v7026)
  t602 = extract<31:0>(v8124)
  t603 = extract<31:0>(v8196)
  t604 = extract<31:0>(v8270)
  t605 = extract<63:56>(v8404)
  t606 = extract<55:48>(v8404)
  t607 = extract<47:40>(v8404)
  t608 = extract<39:32>(v8404)
  t609 = extract<31:24>(v8404)
  t610 = extract<23:16>(v8404)
  t611 = extract<15:8>(v8404)
  t612 = extract<31:0>(v8441)
  t613 = extract<63:56>(v8503)
  t614 = extract<55:48>(v8503)
  t615 = extract<47:40>(v8503)
  t616 = extract<39:32>(v8503)
  t617 = extract<31:24>(v8503)
  t618 = extract<23:16>(v8503)
  t619 = extract<15:8>(v8503)
  t620 = extract<31:0>(v8542)
  t621 = (((v8409 == 1) ? 0x1 : 0x0) & 0x1)
  t622 = zext<?>(v8570)
  t623 = (extract<31:0>(v8523) & v8571)
  t624 = extract<63:56>(v8575)
  t625 = extract<55:48>(v8575)
  t626 = extract<47:40>(v8575)
  t627 = extract<39:32>(v8575)
  t628 = extract<31:24>(v8574)
  t629 = extract<23:16>(v8574)
  t630 = extract<15:8>(v8574)
  t631 = extract<63:56>(v8606)
  t632 = extract<55:48>(v8606)
  t633 = extract<47:40>(v8606)
  t634 = extract<39:32>(v8606)
  t635 = extract<31:24>(v8606)
  t636 = extract<23:16>(v8606)
  t637 = extract<15:8>(v8606)
  t638 = extract<31:0>(v8887)
  t639 = extract<63:56>(v9199)
  t640 = extract<55:48>(v9199)
  t641 = extract<47:40>(v9199)
  t642 = extract<39:32>(v9199)
  t643 = extract<31:24>(v9199)
  t644 = extract<23:16>(v9199)
  t645 = extract<15:8>(v9199)
  t646 = extract<63:56>(v9327)
  t647 = extract<55:48>(v9327)
  t648 = extract<47:40>(v9327)
  t649 = extract<39:32>(v9327)
  t650 = extract<31:24>(v9327)
  t651 = extract<23:16>(v9327)
  t652 = extract<15:8>(v9327)
  t653 = (((v9402 == 0) ? 0x1 : 0x0) & 0x5a)
  t654 = zext<?>(v9420)
  t655 = extract<63:56>(v9522)
  t656 = extract<55:48>(v9522)
  t657 = extract<47:40>(v9522)
  t658 = extract<39:32>(v9522)
  t659 = extract<31:24>(v9522)
  t660 = extract<23:16>(v9522)
  t661 = extract<15:8>(v9522)
  t662 = extract<31:0>(v9705)
  t663 = (v9813 & 0x3ffffff)
  t664 = extract<31:0>((0x10 + v9705))
  t665 = (v9824 & 0x3ffffff)
  t666 = extract<31:0>(v9839)
  t667 = (v9846 & 0x3ffffff)
  t668 = (v9827 - v9816)
  t669 = (extract<31:0>(v9839) + zext<?>(v9859))
  t670 = (0x3ffffff & v9865)
  t671 = (v9891 - v9849)
  t672 = extract<63:56>(v9930)
  t673 = extract<55:48>(v9930)
  t674 = extract<47:40>(v9930)
  t675 = extract<39:32>(v9930)
  t676 = extract<31:24>(v9930)
  t677 = extract<23:16>(v9930)
  t678 = extract<15:8>(v9930)
  t679 = extract<63:56>(v9943)
  t680 = extract<55:48>(v9943)
  t681 = extract<47:40>(v9943)
  t682 = extract<39:32>(v9943)
  t683 = extract<31:24>(v9943)
  t684 = extract<23:16>(v9943)
  t685 = extract<15:8>(v9943)
  t686 = extract<63:56>(v9380)
  t687 = extract<55:48>(v9380)
  t688 = extract<47:40>(v9380)
  t689 = extract<39:32>(v9380)
  t690 = extract<31:24>(v9380)
  t691 = extract<23:16>(v9380)
  t692 = extract<15:8>(v9380)
  t693 = extract<63:56>(v9441)
  t694 = extract<55:48>(v9441)
  t695 = extract<47:40>(v9441)
  t696 = extract<39:32>(v9441)
  t697 = extract<31:24>(v9441)
  t698 = extract<23:16>(v9441)
  t699 = extract<15:8>(v9441)
  t700 = extract<63:56>(v9978)
  t701 = extract<55:48>(v9978)
  t702 = extract<47:40>(v9978)
  t703 = extract<39:32>(v9978)
  t704 = extract<31:24>(v9978)
  t705 = extract<23:16>(v9978)
  t706 = extract<15:8>(v9978)
  t707 = extract<63:56>(v9781)
  t708 = extract<55:48>(v9781)
  t709 = extract<47:40>(v9781)
  t710 = extract<39:32>(v9781)
  t711 = extract<31:24>(v9781)
  t712 = extract<23:16>(v9781)
  t713 = extract<15:8>(v9781)
  t714 = extract<63:56>(v9803)
  t715 = extract<55:48>(v9803)
  t716 = extract<47:40>(v9803)
  t717 = extract<39:32>(v9803)
  t718 = extract<31:24>(v9803)
  t719 = extract<23:16>(v9803)
  t720 = extract<15:8>(v9803)
  t721 = (extract<15:0>(v9913) + zext<?>(v9922))
  t722 = zext<?>(v10041)
  t723 = extract<63:56>(v10175)
  t724 = extract<55:48>(v10175)
  t725 = extract<47:40>(v10175)
  t726 = extract<39:32>(v10175)
  t727 = extract<31:24>(v10175)
  t728 = extract<23:16>(v10175)
  t729 = extract<15:8>(v10175)
  t730 = extract<63:56>(v10268)
  t731 = extract<55:48>(v10268)
  t732 = extract<47:40>(v10268)
  t733 = extract<39:32>(v10268)
  t734 = extract<31:24>(v10268)
  t735 = extract<23:16>(v10268)
  t736 = extract<15:8>(v10268)
  t737 = extract<63:56>(v10363)
  t738 = extract<55:48>(v10363)
  t739 = extract<47:40>(v10363)
  t740 = extract<39:32>(v10363)
  t741 = extract<31:24>(v10363)
  t742 = extract<23:16>(v10363)
  t743 = extract<15:8>(v10363)
  t744 = extract<63:56>(v10396)
  t745 = extract<55:48>(v10396)
  t746 = extract<47:40>(v10396)
  t747 = extract<39:32>(v10396)
  t748 = extract<31:24>(v10396)
  t749 = extract<23:16>(v10396)
  t750 = extract<15:8>(v10396)
  t751 = extract<63:56>(v10633)
  t752 = extract<55:48>(v10633)
  t753 = extract<47:40>(v10633)
  t754 = extract<39:32>(v10633)
  t755 = extract<31:24>(v10633)
  t756 = extract<23:16>(v10633)
  t757 = extract<15:8>(v10633)
  t758 = extract<63:56>(v10641)
  t759 = extract<55:48>(v10641)
  t760 = extract<47:40>(v10641)
  t761 = extract<39:32>(v10641)
  t762 = extract<31:24>(v10641)
  t763 = extract<23:16>(v10641)
  t764 = extract<15:8>(v10641)
  t765 = extract<63:56>(v10673)
  t766 = extract<55:48>(v10673)
  t767 = extract<47:40>(v10673)
  t768 = extract<39:32>(v10673)
  t769 = extract<31:24>(v10673)
  t770 = extract<23:16>(v10673)
  t771 = extract<15:8>(v10673)
  t772 = extract<63:56>(v10671)
  t773 = extract<55:48>(v10671)
  t774 = extract<47:40>(v10671)
  t775 = extract<39:32>(v10671)
  t776 = extract<31:24>(v10671)
  t777 = extract<23:16>(v10671)
  t778 = extract<15:8>(v10671)
  t779 = extract<63:56>(v10755)
  t780 = extract<55:48>(v10755)
  t781 = extract<47:40>(v10755)
  t782 = extract<39:32>(v10755)
  t783 = extract<31:24>(v10755)
  t784 = extract<23:16>(v10755)
  t785 = extract<15:8>(v10755)
  t786 = extract<63:56>(v10792)
  t787 = extract<55:48>(v10792)
  t788 = extract<47:40>(v10792)
  t789 = extract<39:32>(v10792)
  t790 = extract<31:24>(v10792)
  t791 = extract<23:16>(v10792)
  t792 = extract<15:8>(v10792)
  t793 = extract<63:56>(v10805)
  t794 = extract<55:48>(v10805)
  t795 = extract<47:40>(v10805)
  t796 = extract<39:32>(v10805)
  t797 = extract<31:24>(v10805)
  t798 = extract<23:16>(v10805)
  t799 = extract<15:8>(v10805)
  t800 = (v11010 & v10995)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fb68df: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a4621e: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v2755;

    // 0x140a46226: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v2770;

    // 0x140a46238: mov rdi, r14
    rdi = v2829;

    // 0x140a46242: mov rdx, rdi
    rdx = v2844;

    // 0x140a46250: mov r8, rdi
    r8 = v2844;

    // 0x140a46260: mov r10, r8
    r10 = v2894;

    // 0x140a4626d: mov r9, r14
    r9 = v2829;

    // 0x140a46277: mov rdx, r9
    rdx = v2914;

    // 0x140a4627e: mov rdi, r9
    rdi = v2914;

    // 0x140a46299: mov r11, r10
    r11 = v2962;

    // 0x140a462b5: mov r10, r14
    r10 = v2829;

    // 0x140a462bf: mov rdx, r10
    rdx = v2995;

    // 0x140a462c6: mov r8, r10
    r8 = v2995;

    // 0x140a462f4: mov r11, r14
    r11 = v2829;

    // 0x140a462fe: mov rdx, r11
    rdx = v3067;

    // 0x140a46305: mov rbx, r11
    rbx = v3067;

    // 0x140a4633e: mov r9, r14
    r9 = v2829;

    // 0x140a46348: mov rdx, r9
    rdx = v3161;

    // 0x140a4634f: mov r10, r9
    r10 = v3161;

    // 0x140a463b3: mov r13, r15
    r13 = v2831;

    // 0x140a463c6: mov r10, r14
    r10 = v2829;

    // 0x140a463d0: mov rdx, r10
    rdx = v3323;

    // 0x140a463de: mov r8, r10
    r8 = v3323;

    // 0x140a463f0: mov r15, rcx
    r15 = v3375;

    // 0x140a46409: mov r11, r14
    r11 = v2829;

    // 0x140a46413: mov rdx, r11
    rdx = v3417;

    // 0x140a4641a: mov r10, r11
    r10 = v3417;

    // 0x140a46448: mov r8, r14
    r8 = v2829;

    // 0x140a46452: mov rdx, r8
    rdx = v3488;

    // 0x140a46459: mov rbx, r8
    rbx = v3488;

    // 0x140a46473: sub r8, rsi
    r8 = v3528;

    // 0x140a46476: imul r8, r15
    r8 = v3530;

    // 0x140a4649e: mov r11, r14
    r11 = v2829;

    // 0x140a464a8: mov rdx, r11
    rdx = v3582;

    // 0x140a464af: mov r15, r11
    r15 = v3582;

    // 0x140a464b9: shr r15, cl
    r15 = v3599;

    // 0x140a464e4: mov rbx, rdx
    rbx = v3656;

    // 0x140a464fd: mov rdx, r14
    rdx = v3685;

    // 0x140a46509: mov r11, r14
    r11 = v3685;

    // 0x140a46516: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x140a4652d: add r8, rsi
    r8 = v3538;

    // 0x140a46530: mov rax, r11
    rax = v3742;

    // 0x140a46578: mov r11, r9
    r11 = v3729;

    // 0x140a4657b: xor r11, r10
    r11 = t1;

    // 0x140a4657e: imul r11, r10
    r11 = t2;

    // 0x140a46582: mov rdx, r11
    rdx = v3841;

    // 0x140a46585: shr rdx, 0x3c
    rdx = t3;

    // 0x140a46590: mov rdi, r11
    rdi = v3841;

    // 0x140a46595: shr rdi, cl
    rdi = t4;

    // 0x140a46598: mov ecx, edx
    rcx = t5;

    // 0x140a4659a: shr rdi, cl
    rdi = t6;

    // 0x140a4659d: add r15, r8
    r15 = v3760;

    // 0x140a465aa: mov rdx, r9
    rdx = v3729;

    // 0x140a465ad: xor rdx, rbp
    rdx = t7;

    // 0x140a465b0: imul rdx, rbp
    rdx = t8;

    // 0x140a465b4: mov rsi, rdx
    rsi = v3911;

    // 0x140a465b7: shr rsi, 0x3c
    rsi = t9;

    // 0x140a465bb: mov r8, rdx
    r8 = v3911;

    // 0x140a465c0: shr r8, cl
    r8 = t10;

    // 0x140a465c3: mov ecx, esi
    rcx = t11;

    // 0x140a465c5: shr r8, cl
    r8 = t12;

    // 0x140a465c8: xor rdi, r11
    rdi = t13;

    // 0x140a465cb: imul rdi, r10
    rdi = t14;

    // 0x140a465cf: xor r8, rdx
    r8 = t15;

    // 0x140a465d2: imul r8, rbp
    r8 = t16;

    // 0x140a465d6: xor r8, rdi
    r8 = t17;

    // 0x140a465e3: mov r10, r9
    r10 = v3729;

    // 0x140a465e6: xor r10, rsi
    r10 = t18;

    // 0x140a465e9: imul r10, rsi
    r10 = t19;

    // 0x140a465ed: mov rdx, r10
    rdx = v3985;

    // 0x140a465f0: shr rdx, 0x3c
    rdx = t20;

    // 0x140a465f4: mov r11, r10
    r11 = v3985;

    // 0x140a465f9: shr r11, cl
    r11 = t21;

    // 0x140a465fc: mov ecx, edx
    rcx = t22;

    // 0x140a465fe: shr r11, cl
    r11 = t23;

    // 0x140a4660b: xor rcx, r8
    rcx = t24;

    // 0x140a4660e: xor r11, r10
    r11 = t25;

    // 0x140a46611: imul r11, rsi
    r11 = t26;

    // 0x140a46615: xor r11, rdi
    r11 = t27;

    // 0x140a46622: xor rdx, r11
    rdx = t28;

    // 0x140a46641: mov r12, r11
    r12 = v4066;

    // 0x140a46644: imul r12, rsi
    r12 = v4087;

    // 0x140a46648: or rdx, rcx
    rdx = t29;

    // 0x140a4664b: sete sil
    rsi = t30;

    // 0x140a46659: mov rdx, r9
    rdx = v3729;

    // 0x140a4665c: xor rdx, r8
    rdx = t31;

    // 0x140a4665f: imul rdx, r8
    rdx = t32;

    // 0x140a46663: mov r10, rdx
    r10 = v4113;

    // 0x140a46666: shr r10, 0x3c
    r10 = t33;

    // 0x140a4666a: mov rbp, rdx
    rbp = v4113;

    // 0x140a4666f: shr rbp, cl
    rbp = t34;

    // 0x140a46672: mov ecx, r10d
    rcx = t35;

    // 0x140a46675: shr rbp, cl
    rbp = t36;

    // 0x140a46678: xor rbp, rdx
    rbp = t37;

    // 0x140a4667b: imul rbp, r8
    rbp = t38;

    // 0x140a4667f: and sil, r14b
    rsi = t39;

    // 0x140a46682: xor rbp, rdi
    rbp = t40;

    // 0x140a46697: sete dl
    rdx = t41;

    // 0x140a4669a: movzx ecx, sil
    rcx = t42;

    // 0x140a4669e: and edx, ecx
    rdx = t43;

    // 0x140a466a0: mov rbx, rdx
    rbx = v4191;

    // 0x140a466b2: mov r8, r9
    r8 = v3729;

    // 0x140a466b5: xor r8, rsi
    r8 = t44;

    // 0x140a466b8: imul r8, rsi
    r8 = t45;

    // 0x140a466bc: mov rdx, r8
    rdx = v4222;

    // 0x140a466bf: shr rdx, 0x3c
    rdx = t46;

    // 0x140a466c3: mov r14, r8
    r14 = v4222;

    // 0x140a466c8: shr r14, cl
    r14 = t47;

    // 0x140a466cb: mov ecx, edx
    rcx = t48;

    // 0x140a466cd: shr r14, cl
    r14 = t49;

    // 0x140a466d0: xor r14, r8
    r14 = t50;

    // 0x140a466d3: imul r14, rsi
    r14 = t51;

    // 0x140a466d7: xor r14, rdi
    r14 = t52;

    // 0x140a466da: sub r14, r15
    r14 = t53;

    // 0x140a466dd: sub r14, r12
    r14 = t54;

    // 0x140a466ea: add r10, r14
    r10 = t55;

    // 0x140a466ed: imul r10, rbx
    r10 = t56;

    // 0x140a466fb: mov rbx, r13
    rbx = v3299;

    // 0x140a46723: mov r14, r9
    r14 = v3729;

    // 0x140a46726: xor r14, r8
    r14 = t57;

    // 0x140a46729: imul r14, r8
    r14 = t58;

    // 0x140a4672d: mov rdx, r14
    rdx = v4350;

    // 0x140a46730: shr rdx, 0x3c
    rdx = t59;

    // 0x140a4673f: mov rsi, r14
    rsi = v4350;

    // 0x140a46744: shr rsi, cl
    rsi = t60;

    // 0x140a46747: mov ecx, edx
    rcx = t61;

    // 0x140a46749: shr rsi, cl
    rsi = t62;

    // 0x140a4674c: xor rsi, r14
    rsi = t63;

    // 0x140a4674f: imul rsi, r8
    rsi = t64;

    // 0x140a4675d: mov rbp, r9
    rbp = v3729;

    // 0x140a46760: xor rbp, r8
    rbp = t65;

    // 0x140a46763: imul rbp, r8
    rbp = t66;

    // 0x140a46767: mov rdx, rbp
    rdx = v4434;

    // 0x140a4676a: shr rdx, 0x3c
    rdx = t67;

    // 0x140a4676e: mov r14, rbp
    r14 = v4434;

    // 0x140a46773: shr r14, cl
    r14 = t68;

    // 0x140a46776: mov ecx, edx
    rcx = t69;

    // 0x140a46778: shr r14, cl
    r14 = t70;

    // 0x140a4677b: xor r14, rbp
    r14 = t71;

    // 0x140a4677e: imul r14, r8
    r14 = t72;

    // 0x140a46782: xor r14, rsi
    r14 = t73;

    // 0x140a4678f: xor rbp, r14
    rbp = t74;

    // 0x140a4679c: mov rdx, r9
    rdx = v3729;

    // 0x140a4679f: xor rdx, r8
    rdx = t75;

    // 0x140a467a2: imul rdx, r8
    rdx = t76;

    // 0x140a467a6: mov r13, rdx
    r13 = v4506;

    // 0x140a467a9: shr r13, 0x3c
    r13 = t77;

    // 0x140a467ad: mov r14, rdx
    r14 = v4506;

    // 0x140a467b2: shr r14, cl
    r14 = t78;

    // 0x140a467b5: mov ecx, r13d
    rcx = t79;

    // 0x140a467b8: shr r14, cl
    r14 = t80;

    // 0x140a467bb: xor r14, rdx
    r14 = t81;

    // 0x140a467be: imul r14, r8
    r14 = t82;

    // 0x140a467c2: xor r14, rsi
    r14 = t83;

    // 0x140a467cf: xor rcx, r14
    rcx = t84;

    // 0x140a467e1: sub r11, r10
    r11 = t85;

    // 0x140a467e4: imul r11, rdx
    r11 = v4597;

    // 0x140a467e8: or rcx, rbp
    rcx = t86;

    // 0x140a467eb: sete r8b
    r8 = t87;

    // 0x140a467f9: mov rbp, r9
    rbp = v3729;

    // 0x140a467fc: xor rbp, r14
    rbp = t88;

    // 0x140a467ff: imul rbp, r14
    rbp = t89;

    // 0x140a46803: mov rdx, rbp
    rdx = v4629;

    // 0x140a46806: shr rdx, 0x3c
    rdx = t90;

    // 0x140a4680a: mov r13, rbp
    r13 = v4629;

    // 0x140a4680f: shr r13, cl
    r13 = t91;

    // 0x140a46812: mov ecx, edx
    rcx = t92;

    // 0x140a46814: shr r13, cl
    r13 = t93;

    // 0x140a46817: xor r13, rbp
    r13 = t94;

    // 0x140a4681a: imul r13, r14
    r13 = t95;

    // 0x140a4681e: and dil, r8b
    rdi = t96;

    // 0x140a46821: xor r13, rsi
    r13 = t97;

    // 0x140a46833: sete bpl
    rbp = t98;

    // 0x140a46837: movzx edi, dil
    rdi = t99;

    // 0x140a46845: xor r9, r8
    r9 = t100;

    // 0x140a46848: imul r9, r8
    r9 = t101;

    // 0x140a4684c: mov rdx, r9
    rdx = v4720;

    // 0x140a4684f: shr rdx, 0x3c
    rdx = t102;

    // 0x140a46853: mov r14, r9
    r14 = v4720;

    // 0x140a46858: shr r14, cl
    r14 = t103;

    // 0x140a4685b: mov ecx, edx
    rcx = t104;

    // 0x140a4685d: shr r14, cl
    r14 = t105;

    // 0x140a46860: and ebp, edi
    rbp = t106;

    // 0x140a46862: xor r14, r9
    r14 = t107;

    // 0x140a46865: imul r14, r8
    r14 = t108;

    // 0x140a46869: xor r14, rsi
    r14 = t109;

    // 0x140a4686c: sub r14, r15
    r14 = t110;

    // 0x140a4686f: mov rcx, r12
    rcx = v4089;

    // 0x140a46872: sub r14, r12
    r14 = t111;

    // 0x140a46875: sub r14, r10
    r14 = t112;

    // 0x140a46878: sub r14, r11
    r14 = t113;

    // 0x140a46885: add rdx, r14
    rdx = t114;

    // 0x140a46888: mov r12, qword ptr [rsp + 0x38]
    r12 = v2673;

    // 0x140a4688d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140a4689c: add r15, r10
    r15 = t115;

    // 0x140a4689f: add r15, r11
    r15 = t116;

    // 0x140a468ac: add rax, r15
    rax = t117;

    // 0x140a468af: imul rdx, rbp
    rdx = t118;

    // 0x140a468b3: add rax, rdx
    rax = t119;

    // 0x140a468b6: mov rcx, rax
    rcx = v4885;

    // 0x140a468c4: mov dl, byte ptr [rsp + 7]
    rdx = t120;

    // 0x140a468c8: or dl, r9b
    rdx = t121;

    // 0x140a468d2: mov rdi, qword ptr [rsp + 0x18]
    rdi = v4191;

    // 0x140a468d7: or eax, edi
    rax = t122;

    // 0x140a468dd: and r11d, eax
    r11 = t123;

    // 0x140a468e0: and r11d, 1
    r11 = t124;

    // 0x140a468e4: or r11d, ebp
    r11 = t125;

    // 0x140a468f1: imul rdx, r11
    rdx = t126;

    // 0x140a468ff: add rsi, rdx
    rsi = t127;

    // 0x140a46902: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140a4690f: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x140a46917: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140a4691f: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x140a46927: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x140a46933: imul rsi, qword ptr [r12 + 0xa8]
    rsi = t128;

    // 0x140a4695a: mov rbx, qword ptr [rsp + 0x30]
    rbx = v3226;

    // 0x140a46966: sub r14, rbx
    r14 = v5045;

    // 0x140a46969: sub rsi, rbx
    rsi = v5031;

    // 0x140a4696c: add rbx, r8
    rbx = v4997;

    // 0x140a4696f: mov r15, r14
    r15 = v5053;

    // 0x140a46972: mov rcx, qword ptr [rsp + 0x60]
    rcx = v3375;

    // 0x140a46977: imul r15, rcx
    r15 = v5077;

    // 0x140a46984: mov r13, qword ptr [rsp + 0x58]
    r13 = v3656;

    // 0x140a4698d: add rbx, rsi
    rbx = v5111;

    // 0x140a46990: sub r14, rsi
    r14 = v5101;

    // 0x140a46993: mov rsi, qword ptr [rsp + 0x28]
    rsi = v4074;

    // 0x140a4699d: mov r15, rdi
    r15 = v4926;

    // 0x140a469a0: or r15, rbp
    r15 = t129;

    // 0x140a469a3: or r15, rsi
    r15 = t130;

    // 0x140a469aa: add r14, rbx
    r14 = v5115;

    // 0x140a469bf: imul rbx, r11
    rbx = t131;

    // 0x140a469cd: add r11, rbx
    r11 = t132;

    // 0x140a469d0: imul r11, rdx
    r11 = t133;

    // 0x140a469e0: mov r11, qword ptr [rsp + 0x70]
    r11 = v3265;

    // 0x140a469e5: or r11, r9
    r11 = v5210;

    // 0x140a469e8: or r11, rsi
    r11 = v5133;

    // 0x140a469eb: or r11, rbp
    r11 = t134;

    // 0x140a469ee: or rdi, r13
    rdi = v4926;

    // 0x140a469f1: or rdi, r11
    rdi = t135;

    // 0x140a469f4: sub r10, r8
    r10 = t136;

    // 0x140a469f7: imul rdi, r10
    rdi = t137;

    // 0x140a46a05: mov r11, r8
    r11 = v4997;

    // 0x140a46a15: add rdi, r8
    rdi = t138;

    // 0x140a46a4b: mov r11, r10
    r11 = v5351;

    // 0x140a46a51: mov r14, qword ptr [rsp + 0x30]
    r14 = v3226;

    // 0x140a46a5a: add r11, r8
    r11 = v5335;

    // 0x140a46a6a: sub rdx, r11
    rdx = t139;

    // 0x140a46a6d: add r8, rdx
    r8 = t140;

    // 0x140a46a70: imul r8, rcx
    r8 = v5395;

    // 0x140a46a74: add r8, r11
    r8 = t141;

    // 0x140a46a77: sub r10, r8
    r10 = t142;

    // 0x140a46a7e: add r10, r8
    r10 = v5407;

    // 0x140a46a8b: sub rdi, r10
    rdi = t143;

    // 0x140a46a8e: imul rdi, rsi
    rdi = v5437;

    // 0x140a46a92: add rdi, r10
    rdi = t144;

    // 0x140a46a9d: mov rax, qword ptr [rsp + 0x40]
    rax = v4826;

    // 0x140a46aa2: mov rdi, rax
    rdi = v5468;

    // 0x140a46aa8: mov r9, rdi
    r9 = v5472;

    // 0x140a46aab: mov rdx, qword ptr [rsp + 8]
    rdx = v4978;

    // 0x140a46acc: sub r11, r8
    r11 = v5500;

    // 0x140a46acf: imul r11, rcx
    r11 = v5502;

    // 0x140a46ad3: mov r15, rcx
    r15 = v5079;

    // 0x140a46ad6: sub r9, r8
    r9 = v5484;

    // 0x140a46ae3: sub r9, r10
    r9 = v5524;

    // 0x140a46af3: mov rcx, rax
    rcx = v5468;

    // 0x140a46af6: add r8, rax
    r8 = v5468;

    // 0x140a46aff: add r8, r10
    r8 = v5580;

    // 0x140a46b0f: imul rbx, rsi
    rbx = v5554;

    // 0x140a46b1e: mov r10, qword ptr [rsp + 0x78]
    r10 = v2962;

    // 0x140a46b23: mov rax, qword ptr [rsp + 0x68]
    rax = v3742;

    // 0x140a46b3f: sub rdi, r8
    rdi = v5655;

    // 0x140a46b4f: imul r9, rsi
    r9 = v5673;

    // 0x140a46b56: add r10, r8
    r10 = v5685;

    // 0x140a46b9a: mov rcx, r14
    rcx = v5363;

    // 0x140a46baf: add r8, rsi
    r8 = v5765;

    // 0x140a46bb2: imul r8, r15
    r8 = v5767;

    // 0x140a46bc0: sub rsi, rdi
    rsi = v5779;

    // 0x140a46bd1: imul r10, qword ptr [rsp + 0x28]
    r10 = v5809;

    // 0x140a46be8: imul rbx, qword ptr [rsp + 0x18]
    rbx = t145;

    // 0x140a46bee: sub rsi, rbx
    rsi = t146;

    // 0x140a46bf1: add r9, rsi
    r9 = t147;

    // 0x140a46bf4: imul r9, qword ptr [rsp + 0x20]
    r9 = v5839;

    // 0x140a46bfa: sub rsi, r9
    rsi = t148;

    // 0x140a46bfd: add rsi, r11
    rsi = t149;

    // 0x140a46c00: imul rsi, rbp
    rsi = t150;

    // 0x140a46c04: add rcx, rdx
    rcx = v5482;

    // 0x140a46c0a: add rcx, rdi
    rcx = v5879;

    // 0x140a46c10: add rcx, rbx
    rcx = t151;

    // 0x140a46c13: add rcx, r9
    rcx = t152;

    // 0x140a46c16: add rcx, rsi
    rcx = t153;

    // 0x140a46c19: add rcx, qword ptr [rsp + 0x50]
    rcx = t154;

    // 0x140a46c28: add rax, rcx
    rax = t155;

    // 0x140a46c32: pop rbp
    rbp = v2057;

    // 0x1418a2372: mov rbp, rsp
    rbp = v5958;

    // 0x1418a237c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1418a2384: mov rdi, qword ptr [r12 + 0x120]
    rdi = v5195;

    // 0x1418a2393: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v5732;

    // 0x1418a23a5: mov rax, rcx
    rax = v5980;

    // 0x1418a23a8: and rax, r10
    rax = t156;

    // 0x1418a23ab: lea rdx, [rcx + 0x30]
    rdx = t157;

    // 0x1418a23af: and rdx, r10
    rdx = t158;

    // 0x1418a23b2: mov r13, rcx
    r13 = v5980;

    // 0x1418a23b5: shr r13, 0x25
    r13 = t159;

    // 0x1418a23bc: mov esi, r13d
    rsi = t160;

    // 0x1418a23bf: adc esi, 0
    rsi = t161;

    // 0x1418a23c2: shl rsi, 0x25
    rsi = t162;

    // 0x1418a23c6: or rsi, rdx
    rsi = t163;

    // 0x1418a23d6: seta dl
    rdx = t164;

    // 0x1418a240c: mov rdx, r9
    rdx = v6115;

    // 0x1418a240f: sub rdx, rsi
    rdx = t165;

    // 0x1418a2433: imul rdx, rdi
    rdx = t166;

    // 0x1418a243e: mov r11, rdx
    r11 = v6161;

    // 0x1418a2441: shr r11, 0x25
    r11 = t167;

    // 0x1418a2445: add rdx, 0x14
    rdx = t168;

    // 0x1418a2449: and rdx, r10
    rdx = t169;

    // 0x1418a2450: adc r11d, 0
    r11 = t170;

    // 0x1418a2454: shl r11, 0x25
    r11 = t171;

    // 0x1418a2458: or r11, rdx
    r11 = t172;

    // 0x1418a245b: mov rdx, r9
    rdx = v6115;

    // 0x1418a245e: sub rdx, r11
    rdx = t173;

    // 0x1418a2469: add rcx, 0x38
    rcx = t174;

    // 0x1418a246d: and rcx, r10
    rcx = t175;

    // 0x1418a2474: adc r13d, 0
    r13 = t176;

    // 0x1418a2478: shl r13, 0x25
    r13 = t177;

    // 0x1418a247c: or r13, rcx
    r13 = t178;

    // 0x1418a248c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1418a2494: mov rcx, r9
    rcx = v6115;

    // 0x1418a249a: mov rdx, rcx
    rdx = v6315;

    // 0x1418a24b4: add r14, r8
    r14 = v6347;

    // 0x1418a24e9: add r8, rdx
    r8 = v6405;

    // 0x1418a24f3: mov rcx, r9
    rcx = v6115;

    // 0x1418a24f6: sub rcx, r13
    rcx = t179;

    // 0x1418a2501: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v5010;

    // 0x1418a251a: imul r8, rcx
    r8 = t180;

    // 0x1418a2525: mov rdx, r8
    rdx = v6483;

    // 0x1418a2528: shr rdx, 0x25
    rdx = t181;

    // 0x1418a252c: lea rcx, [r8 + 8]
    rcx = t182;

    // 0x1418a2530: and rcx, r10
    rcx = t183;

    // 0x1418a2537: adc edx, 0
    rdx = t184;

    // 0x1418a253a: shl rdx, 0x25
    rdx = t185;

    // 0x1418a253e: or rdx, rcx
    rdx = t186;

    // 0x1418a2548: sub r9, rdx
    r9 = t187;

    // 0x1418a2574: mov rdi, rax
    rdi = v6603;

    // 0x1418a2577: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v5711;

    // 0x1418a258d: mov r12, r14
    r12 = v6613;

    // 0x1418a2597: mov rdx, r12
    rdx = v6637;

    // 0x1418a25a5: mov r15, r12
    r15 = v6637;

    // 0x1418a25c6: mov rdx, r14
    rdx = v6613;

    // 0x1418a25d0: mov r8, rdx
    r8 = v6717;

    // 0x1418a25d7: mov rdi, rdx
    rdi = v6717;

    // 0x1418a25fd: mov r8, r14
    r8 = v6613;

    // 0x1418a2607: mov rdx, r8
    rdx = v6783;

    // 0x1418a260e: mov r9, r8
    r9 = v6783;

    // 0x1418a2663: mov rdx, r14
    rdx = v6613;

    // 0x1418a266d: mov r8, rdx
    r8 = v6913;

    // 0x1418a2674: mov r9, rdx
    r9 = v6913;

    // 0x1418a2682: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4824;

    // 0x1418a2686: mov r8, qword ptr [rcx]
    r8 = v4893;

    // 0x1418a268d: mov r8, qword ptr [rcx + 8]
    r8 = v2048;

    // 0x1418a2695: mov r8, qword ptr [rcx + 0x30]
    r8 = v2050;

    // 0x1418a269d: mov r8, qword ptr [rcx + 0xe8]
    r8 = v2051;

    // 0x1418a26a8: mov r8, qword ptr [rcx + 0xf0]
    r8 = v5160;

    // 0x1418a26b3: mov r8, qword ptr [rcx + 0x170]
    r8 = v5286;

    // 0x1418a26c1: mov r8, qword ptr [rcx + 0x198]
    r8 = v5449;

    // 0x1418a26cf: mov r10, qword ptr [rcx + 0x1a0]
    r10 = v5610;

    // 0x1418a26d6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6127;

    // 0x1418a2714: mov rdx, r14
    rdx = v7113;

    // 0x1418a271b: mov r8, r14
    r8 = v7113;

    // 0x1418a275d: mov rsi, r10
    rsi = v7039;

    // 0x1418a2760: mov r15, r10
    r15 = v7039;

    // 0x1418a276a: mov rdx, r15
    rdx = v7222;

    // 0x1418a2771: mov r10, r15
    r10 = v7222;

    // 0x1418a277e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6241;

    // 0x1418a2797: mov r8, rsi
    r8 = v7211;

    // 0x1418a279a: mov r12, rsi
    r12 = v7211;

    // 0x1418a27a4: mov rdx, r8
    rdx = v7283;

    // 0x1418a27ab: mov rsi, r8
    rsi = v7283;

    // 0x1418a27d3: mov r8, r12
    r8 = v7274;

    // 0x1418a27dd: mov rdx, r8
    rdx = v7356;

    // 0x1418a27e4: mov r9, r8
    r9 = v7356;

    // 0x1418a27fe: mov r14, rcx
    r14 = v7391;

    // 0x1418a2835: mov r8, r12
    r8 = v7274;

    // 0x1418a283f: mov rdx, r8
    rdx = v7469;

    // 0x1418a2846: mov r9, r8
    r9 = v7469;

    // 0x1418a2885: mov r14, qword ptr [rbp - 0x38]
    r14 = v6847;

    // 0x1418a2899: mov r15, qword ptr [rbp - 0x48]
    r15 = v5995;

    // 0x1418a28a3: mov rax, qword ptr [rbp - 0x20]
    rax = v6453;

    // 0x1418a28b5: mov r10, qword ptr [rbp - 0x68]
    r10 = v7000;

    // 0x1418a28b9: mov r8, r10
    r8 = v7623;

    // 0x1418a28bc: xor r8, rsi
    r8 = v7621;

    // 0x1418a28c3: mov rdx, r8
    rdx = v7634;

    // 0x1418a28d1: mov rdi, r8
    rdi = v7634;

    // 0x1418a28ef: mov r9, r10
    r9 = v7623;

    // 0x1418a28f2: xor r9, r8
    r9 = v7695;

    // 0x1418a28f9: mov rdx, r9
    rdx = v7706;

    // 0x1418a2900: mov rsi, r9
    rsi = v7706;

    // 0x1418a292e: mov r8, r10
    r8 = v7623;

    // 0x1418a2931: mov r11, r10
    r11 = v7623;

    // 0x1418a2934: xor r8, rdi
    r8 = v7766;

    // 0x1418a293b: mov rdx, r8
    rdx = v7779;

    // 0x1418a2942: mov r10, r8
    r10 = v7779;

    // 0x1418a297c: mov r13, r14
    r13 = v7583;

    // 0x1418a297f: sub rdi, r14
    rdi = v7861;

    // 0x1418a2982: imul rdi, rdx
    rdi = v7865;

    // 0x1418a2997: mov r10, r11
    r10 = v7770;

    // 0x1418a299a: mov r14, r11
    r14 = v7770;

    // 0x1418a299d: xor r10, r9
    r10 = v7886;

    // 0x1418a29a4: mov rdx, r10
    rdx = v7899;

    // 0x1418a29ab: mov r11, r10
    r11 = v7899;

    // 0x1418a29d7: mov r10, rdx
    r10 = v7974;

    // 0x1418a29e7: mov r9, r14
    r9 = v7890;

    // 0x1418a29ea: xor r9, r8
    r9 = v7980;

    // 0x1418a29f1: mov rdx, r9
    rdx = v7991;

    // 0x1418a29f8: mov r11, r9
    r11 = v7991;

    // 0x1418a2a1d: add rdi, r13
    rdi = v7873;

    // 0x1418a2a20: mov rax, r11
    rax = v8053;

    // 0x1418a2a37: mov r10, rcx
    r10 = v8099;

    // 0x1418a2a44: mov r14, qword ptr [rbp - 0x60]
    r14 = v6974;

    // 0x1418a2a48: mov r9, r14
    r9 = v8107;

    // 0x1418a2a4b: xor r9, r8
    r9 = t188;

    // 0x1418a2a4e: imul r9, r8
    r9 = t189;

    // 0x1418a2a52: mov rdx, r9
    rdx = v8118;

    // 0x1418a2a55: shr rdx, 0x3c
    rdx = t190;

    // 0x1418a2a60: mov rsi, r9
    rsi = v8118;

    // 0x1418a2a65: shr rsi, cl
    rsi = t191;

    // 0x1418a2a68: mov ecx, edx
    rcx = t192;

    // 0x1418a2a6a: shr rsi, cl
    rsi = t193;

    // 0x1418a2a6d: add r10, rdi
    r10 = v8071;

    // 0x1418a2a70: mov r11, r10
    r11 = v8169;

    // 0x1418a2a7d: mov rbx, r14
    rbx = v8107;

    // 0x1418a2a80: xor rbx, r10
    rbx = t194;

    // 0x1418a2a83: imul rbx, r10
    rbx = t195;

    // 0x1418a2a87: mov rdx, rbx
    rdx = v8190;

    // 0x1418a2a8a: shr rdx, 0x3c
    rdx = t196;

    // 0x1418a2a8e: mov rdi, rbx
    rdi = v8190;

    // 0x1418a2a93: shr rdi, cl
    rdi = t197;

    // 0x1418a2a96: mov ecx, edx
    rcx = t198;

    // 0x1418a2a98: shr rdi, cl
    rdi = t199;

    // 0x1418a2a9b: xor rsi, r9
    rsi = t200;

    // 0x1418a2a9e: imul rsi, r8
    rsi = t201;

    // 0x1418a2aa2: xor rdi, rbx
    rdi = t202;

    // 0x1418a2aa5: imul rdi, r10
    rdi = t203;

    // 0x1418a2aa9: xor rsi, rdi
    rsi = t204;

    // 0x1418a2ab6: mov r9, r14
    r9 = v8107;

    // 0x1418a2ab9: xor r9, r8
    r9 = t205;

    // 0x1418a2abc: imul r9, r8
    r9 = t206;

    // 0x1418a2ac0: mov rdx, r9
    rdx = v8264;

    // 0x1418a2ac3: shr rdx, 0x3c
    rdx = t207;

    // 0x1418a2ac7: mov r10, r9
    r10 = v8264;

    // 0x1418a2acc: shr r10, cl
    r10 = t208;

    // 0x1418a2acf: mov ecx, edx
    rcx = t209;

    // 0x1418a2ad1: shr r10, cl
    r10 = t210;

    // 0x1418a2ade: xor rcx, rsi
    rcx = t211;

    // 0x1418a2ae1: xor r10, r9
    r10 = t212;

    // 0x1418a2ae4: imul r10, r8
    r10 = t213;

    // 0x1418a2ae8: xor r10, rdi
    r10 = t214;

    // 0x1418a2af5: xor rdx, r10
    rdx = t215;

    // 0x1418a2af8: mov r8, rdx
    r8 = v8327;

    // 0x1418a2afb: mov rsi, r15
    rsi = v7596;

    // 0x1418a2b08: mov r10b, byte ptr [rbp - 0x18]
    r10 = t216;

    // 0x1418a2b1c: mov r15, r11
    r15 = v8177;

    // 0x1418a2b26: imul rsi, rdx
    rsi = v8364;

    // 0x1418a2b2a: mov r13, rsi
    r13 = v8387;

    // 0x1418a2b31: or r8, rcx
    r8 = t217;

    // 0x1418a2b3b: sete bl
    rbx = t218;

    // 0x1418a2b48: mov r8, r14
    r8 = v8107;

    // 0x1418a2b4b: xor r8, rsi
    r8 = t219;

    // 0x1418a2b4e: imul r8, rsi
    r8 = t220;

    // 0x1418a2b52: mov rdx, r8
    rdx = v8435;

    // 0x1418a2b55: shr rdx, 0x3c
    rdx = t221;

    // 0x1418a2b59: mov r9, r8
    r9 = v8435;

    // 0x1418a2b5e: shr r9, cl
    r9 = t222;

    // 0x1418a2b61: mov ecx, edx
    rcx = t223;

    // 0x1418a2b63: shr r9, cl
    r9 = t224;

    // 0x1418a2b66: xor r9, r8
    r9 = t225;

    // 0x1418a2b69: imul r9, rsi
    r9 = t226;

    // 0x1418a2b6d: and bl, r10b
    rbx = t227;

    // 0x1418a2b70: xor r9, rdi
    r9 = t228;

    // 0x1418a2b7f: xor rdx, r9
    rdx = t229;

    // 0x1418a2b89: sete cl
    rcx = t230;

    // 0x1418a2b8c: mov r9, rcx
    r9 = v8521;

    // 0x1418a2b99: mov r8, r14
    r8 = v8107;

    // 0x1418a2b9c: xor r8, rsi
    r8 = t231;

    // 0x1418a2b9f: imul r8, rsi
    r8 = t232;

    // 0x1418a2ba3: mov rdx, r8
    rdx = v8536;

    // 0x1418a2ba6: shr rdx, 0x3c
    rdx = t233;

    // 0x1418a2baa: mov r11, r8
    r11 = v8536;

    // 0x1418a2baf: shr r11, cl
    r11 = t234;

    // 0x1418a2bb2: mov ecx, edx
    rcx = t235;

    // 0x1418a2bb4: shr r11, cl
    r11 = t236;

    // 0x1418a2bb7: movzx eax, bl
    rax = t237;

    // 0x1418a2bba: and r9d, eax
    r9 = t238;

    // 0x1418a2bbd: mov r10, r9
    r10 = v8575;

    // 0x1418a2bc4: xor r11, r8
    r11 = t239;

    // 0x1418a2bc7: imul r11, rsi
    r11 = t240;

    // 0x1418a2bcb: xor r11, rdi
    r11 = t241;

    // 0x1418a2bd5: mov rax, r11
    rax = v8606;

    // 0x1418a2bd8: sub rax, r15
    rax = t242;

    // 0x1418a2bdb: mov r14, r15
    r14 = v8372;

    // 0x1418a2be2: sub rax, r13
    rax = t243;

    // 0x1418a2bef: add r13, rax
    r13 = t244;

    // 0x1418a2bfc: mov r11, r12
    r11 = v7274;

    // 0x1418a2bff: mov r8, r12
    r8 = v7274;

    // 0x1418a2c09: mov rdx, r8
    rdx = v8678;

    // 0x1418a2c10: mov r15, qword ptr [rbp - 0x48]
    r15 = v5995;

    // 0x1418a2c1b: mov rsi, r8
    rsi = v8678;

    // 0x1418a2c39: mov r8, r12
    r8 = v7274;

    // 0x1418a2c43: mov rdx, r8
    rdx = v8752;

    // 0x1418a2c4a: mov r9, r8
    r9 = v8752;

    // 0x1418a2c78: mov rdi, r12
    rdi = v7274;

    // 0x1418a2c82: mov rdx, rdi
    rdx = v8823;

    // 0x1418a2c89: mov rbx, rdi
    rbx = v8823;

    // 0x1418a2cad: imul r13, r10
    r13 = t245;

    // 0x1418a2cb1: mov r10b, byte ptr [rbp - 0x30]
    r10 = t246;

    // 0x1418a2cb5: mov edx, r10d
    rdx = t247;

    // 0x1418a2cb8: and dl, r15b
    rdx = t248;

    // 0x1418a2cbb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8387;

    // 0x1418a2cbf: add rsi, r13
    rsi = t249;

    // 0x1418a2cc2: add rsi, r14
    rsi = t250;

    // 0x1418a2ccf: sub rdi, rsi
    rdi = t251;

    // 0x1418a2cfb: mov rdx, r12
    rdx = v8973;

    // 0x1418a2d02: mov r15, r12
    r15 = v8973;

    // 0x1418a2d36: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6355;

    // 0x1418a2d56: mov r8, r11
    r8 = v9065;

    // 0x1418a2d5d: mov r12, r11
    r12 = v9065;

    // 0x1418a2d7b: mov rax, r12
    rax = v9118;

    // 0x1418a2d86: sub rax, r13
    rax = t252;

    // 0x1418a2d89: sub rax, rdi
    rax = v9143;

    // 0x1418a2d96: add rcx, rax
    rcx = t253;

    // 0x1418a2d99: add rsi, qword ptr [rbp - 0x78]
    rsi = t254;

    // 0x1418a2d9d: add rsi, rdi
    rsi = v9169;

    // 0x1418a2daa: add rax, rsi
    rax = t255;

    // 0x1418a2db1: add rax, rcx
    rax = v9187;

    // 0x1418a2dc2: mov rax, qword ptr [rbp - 0x48]
    rax = v5995;

    // 0x1418a2dd1: mov rsi, r15
    rsi = v9052;

    // 0x1418a2dd7: mov rax, qword ptr [rbp - 0x50]
    rax = v6961;

    // 0x1418a2ddb: sub rax, rsi
    rax = v9255;

    // 0x1418a2de8: mov r8, qword ptr [rbp - 0x10]
    r8 = v8927;

    // 0x1418a2e00: or r9, r14
    r9 = v9100;

    // 0x1418a2e03: or r9, qword ptr [rbp - 0x18]
    r9 = v8575;

    // 0x1418a2e07: imul rax, r9
    rax = t256;

    // 0x1418a2e0b: add rax, rsi
    rax = v9323;

    // 0x1418a2e12: mov rax, qword ptr [rbp - 0x60]
    rax = v6974;

    // 0x1418a2e16: sub rax, rdx
    rax = t257;

    // 0x1418a2e23: add rsi, rax
    rsi = t258;

    // 0x1418a2e33: imul rsi, r9
    rsi = t259;

    // 0x1418a2e37: add r13, rsi
    r13 = t260;

    // 0x1418a2e3a: or r14, r8
    r14 = v9276;

    // 0x1418a2e3d: mov rax, qword ptr [rbp - 0x90]
    rax = v8503;

    // 0x1418a2e44: or rax, qword ptr [rbp - 0x98]
    rax = t261;

    // 0x1418a2e4b: setne bl
    rbx = t262;

    // 0x1418a2e4e: or bl, dil
    rbx = t262;

    // 0x1418a2e51: and bl, r10b
    rbx = t263;

    // 0x1418a2e54: movzx r8d, bl
    r8 = t264;

    // 0x1418a2e58: or r8, r14
    r8 = v9422;

    // 0x1418a2e65: imul rdx, qword ptr [rbp - 0x108]
    rdx = t265;

    // 0x1418a2e6d: imul rdx, r8
    rdx = t266;

    // 0x1418a2e71: add rdx, qword ptr [rbp - 0x110]
    rdx = t267;

    // 0x1418a2e78: mov rsi, r15
    rsi = v9052;

    // 0x1418a2e9d: or r15, rsi
    r15 = v9494;

    // 0x1418a2ea0: mov rax, qword ptr [rbp - 0x58]
    rax = v6987;

    // 0x1418a2ea4: sub rax, r15
    rax = v9508;

    // 0x1418a2ea7: imul rax, r9
    rax = t268;

    // 0x1418a2eab: add rax, r15
    rax = v9518;

    // 0x1418a2ebc: mov r11, qword ptr [rbp - 0x88]
    r11 = v7274;

    // 0x1418a2ed5: mov r15, qword ptr [rbp - 0x68]
    r15 = v7000;

    // 0x1418a2ed9: add r15, r14
    r15 = v9545;

    // 0x1418a2ede: mov rax, qword ptr [rbp - 0xa8]
    rax = v7522;

    // 0x1418a2ef6: mov r10, qword ptr [rbp - 0x118]
    r10 = v6424;

    // 0x1418a2f04: mov rax, qword ptr [rbp - 0xc0]
    rax = v7445;

    // 0x1418a2f0d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7084;

    // 0x1418a2f1b: or rcx, qword ptr [rbp - 0xf0]
    rcx = v9600;

    // 0x1418a2f22: or rcx, rax
    rcx = v9607;

    // 0x1418a2f25: mov rax, qword ptr [rbp - 0x20]
    rax = v7848;

    // 0x1418a2f29: or rax, qword ptr [rbp - 0x40]
    rax = v9621;

    // 0x1418a2f31: or rcx, rax
    rcx = v9614;

    // 0x1418a2f34: mov rax, r15
    rax = v9557;

    // 0x1418a2f37: imul rcx, r15
    rcx = v9557;

    // 0x1418a2f3e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v7257;

    // 0x1418a2f45: add rbx, r14
    rbx = v9654;

    // 0x1418a2f50: sub rax, rbx
    rax = v9676;

    // 0x1418a2f53: mov r10, qword ptr [rbp - 0x18]
    r10 = v8575;

    // 0x1418a2f57: or r10, qword ptr [rbp - 0x10]
    r10 = v9692;

    // 0x1418a2f5f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v7026;

    // 0x1418a2f66: imul rsi, r10
    rsi = t269;

    // 0x1418a2f6a: add rsi, r14
    rsi = v9707;

    // 0x1418a2f70: sub rsi, rbx
    rsi = v9711;

    // 0x1418a2f73: add rcx, rbx
    rcx = v9672;

    // 0x1418a2f76: sub rsi, rax
    rsi = v9727;

    // 0x1418a2f79: add rcx, rax
    rcx = v9701;

    // 0x1418a2f81: add rcx, rsi
    rcx = v9759;

    // 0x1418a2f8e: imul rsi, qword ptr [rbp - 0x150]
    rsi = t270;

    // 0x1418a2f96: imul rsi, r8
    rsi = t271;

    // 0x1418a2f9a: add rsi, qword ptr [rbp - 0x148]
    rsi = t272;

    // 0x1418a2fa1: mov rax, qword ptr [rbp - 0x100]
    rax = v7013;

    // 0x1418a2fa8: sub rax, rdi
    rax = v9789;

    // 0x1418a2fab: imul rax, r9
    rax = t273;

    // 0x1418a2faf: add rax, rdi
    rax = v9799;

    // 0x1418a2fb7: mov r8d, r10d
    r8 = t274;

    // 0x1418a2fba: and r8d, ebx
    r8 = t275;

    // 0x1418a2fbd: lea edi, [r10 + 0x10]
    rdi = t276;

    // 0x1418a2fc1: and edi, ebx
    rdi = t277;

    // 0x1418a2fc3: mov r9, r10
    r9 = v9705;

    // 0x1418a2fc6: mov r15, r10
    r15 = v9705;

    // 0x1418a2fc9: shr r9, 0x1a
    r9 = t278;

    // 0x1418a2fcd: mov r10d, r9d
    r10 = t279;

    // 0x1418a2fd0: and r10d, ebx
    r10 = t280;

    // 0x1418a2fd6: adc r9d, 0
    r9 = t281;

    // 0x1418a2fda: mov r8, qword ptr [rbp - 0x130]
    r8 = v6540;

    // 0x1418a2fe1: mov r11, qword ptr [rbp - 0x128]
    r11 = v6566;

    // 0x1418a2fe8: mov r14, qword ptr [rbp - 0x120]
    r14 = v6687;

    // 0x1418a2ff3: and ebx, r9d
    rbx = t282;

    // 0x1418a2ff6: shl r9, 0x1a
    r9 = t283;

    // 0x1418a2ffa: or rdi, r9
    rdi = t284;

    // 0x1418a2ffd: shr r15, 0x34
    r15 = t285;

    // 0x1418a3004: mov r11, qword ptr [rbp - 0x70]
    r11 = v4824;

    // 0x1418a3008: mov r14, qword ptr [rbp - 0x28]
    r14 = v9199;

    // 0x1418a300f: mov r8, qword ptr [rbp - 0x50]
    r8 = v9327;

    // 0x1418a3022: mov rdx, qword ptr [rbp - 0x58]
    rdx = v9522;

    // 0x1418a3042: adc r15w, 0
    r15 = t286;

    // 0x1418a3051: and rsi, rdi
    rsi = t287;

    // 0x1418a3054: movzx ecx, r15w
    rcx = t288;

    // 0x1418a3058: shl rcx, 0x34
    rcx = t289;

    // 0x1418a305c: or rsi, rcx
    rsi = t290;

    // 0x1418a3069: mov rdx, rcx
    rdx = v10059;

    // 0x1418a306c: sub rdx, rsi
    rdx = t291;

    // 0x1418a306f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v7563;

    // 0x1418a307a: add rdx, rsi
    rdx = v10052;

    // 0x1418a307d: mov r8, qword ptr [rbp - 0x78]
    r8 = v6948;

    // 0x1418a3081: mov rsi, r8
    rsi = v10085;

    // 0x1418a3084: sub rsi, rdx
    rsi = t292;

    // 0x1418a3087: add rsi, qword ptr [rbp - 0xa0]
    rsi = t293;

    // 0x1418a3098: sub rdi, rdx
    rdi = t294;

    // 0x1418a309b: mov r9, qword ptr [rbp - 0x20]
    r9 = v9623;

    // 0x1418a309f: imul rdi, r9
    rdi = v10107;

    // 0x1418a30a3: add rdx, rdi
    rdx = t295;

    // 0x1418a30a6: sub rsi, rdi
    rsi = t296;

    // 0x1418a30b3: add rdi, rsi
    rdi = t297;

    // 0x1418a30b6: mov rax, qword ptr [rbp - 0x18]
    rax = v8575;

    // 0x1418a30ba: imul rdi, rax
    rdi = t298;

    // 0x1418a30be: add rdi, rdx
    rdi = t299;

    // 0x1418a30c1: sub rcx, rdi
    rcx = t300;

    // 0x1418a30c4: mov r15, qword ptr [rbp - 0x30]
    r15 = v9100;

    // 0x1418a30cc: add rcx, rdi
    rcx = v10153;

    // 0x1418a30d6: mov rbx, qword ptr [rbp - 0x140]
    rbx = v6311;

    // 0x1418a30dd: lea rcx, [r8 + rbx]
    rcx = t301;

    // 0x1418a30e1: mov rdi, r8
    rdi = v10085;

    // 0x1418a30ee: mov rsi, rdx
    rsi = v10200;

    // 0x1418a30f1: sub rsi, rcx
    rsi = t302;

    // 0x1418a30f8: add rsi, rcx
    rsi = v10196;

    // 0x1418a3105: sub rcx, rsi
    rcx = t303;

    // 0x1418a3108: imul rcx, r9
    rcx = v10226;

    // 0x1418a310c: add rcx, rsi
    rcx = t304;

    // 0x1418a310f: sub rdx, rcx
    rdx = t305;

    // 0x1418a311c: add rsi, rcx
    rsi = t306;

    // 0x1418a3123: add rsi, rdx
    rsi = v10256;

    // 0x1418a3137: add rcx, rdi
    rcx = t307;

    // 0x1418a313a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v6827;

    // 0x1418a3141: lea rdx, [rdi + rsi]
    rdx = t308;

    // 0x1418a3152: sub rsi, rdx
    rsi = t309;

    // 0x1418a3155: imul rsi, r9
    rsi = v10311;

    // 0x1418a3159: sub r12, rsi
    r12 = t310;

    // 0x1418a3166: add rdi, r12
    rdi = t311;

    // 0x1418a3169: add rsi, rdx
    rsi = t312;

    // 0x1418a3176: add rdx, rsi
    rdx = t313;

    // 0x1418a317d: add rdx, rdi
    rdx = v10351;

    // 0x1418a319d: add rcx, rdx
    rcx = v10289;

    // 0x1418a31bf: add rdx, rcx
    rdx = v10421;

    // 0x1418a31c2: imul rdx, r9
    rdx = v10423;

    // 0x1418a31d6: imul rsi, qword ptr [rbp - 0x38]
    rsi = v10445;

    // 0x1418a31eb: imul rdi, rax
    rdi = t314;

    // 0x1418a31ef: sub rcx, rdi
    rcx = t315;

    // 0x1418a31fc: add r8, rcx
    r8 = t316;

    // 0x1418a3212: sub rcx, r8
    rcx = v10479;

    // 0x1418a3215: add rcx, r9
    rcx = t317;

    // 0x1418a321c: add r10, rbx
    r10 = v10194;

    // 0x1418a3225: add r10, rdi
    r10 = t318;

    // 0x1418a3228: add r10, r8
    r10 = v10551;

    // 0x1418a322b: add r10, rcx
    r10 = v10559;

    // 0x1418a3238: add rcx, r10
    rcx = t319;

    // 0x1418a323b: add rcx, r14
    rcx = t320;

    // 0x1418a323e: mov r12, r11
    r12 = v9928;

    // 0x1418a3248: pop rbp
    rbp = v5953;

    // 0x1403a06c4: mov rsp, r12
    rsp = v10593;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9943;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9380;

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
    r9 = v9978;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9763;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9781;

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
    rdx = v9803;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10627;

    // 0x14014ff7b: mov rax, rcx
    rax = v10621;

    // 0x14014ff88: mov r10, rsi
    r10 = v10755;

    // 0x14014ff8b: imul r10, r8
    r10 = t321;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10763;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t322;

    // 0x14014ff96: mov rcx, r10
    rcx = v10763;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t323;

    // 0x14014ff9d: shr rbx, cl
    rbx = t324;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10677;

    // 0x14014ffa3: xor rbx, r10
    rbx = t325;

    // 0x14014ffa6: imul rbx, r8
    rbx = t326;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t327;

    // 0x14014ffad: shl rax, 0x30
    rax = t328;

    // 0x14014ffb1: or rax, r9
    rax = t329;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t330;

    // 0x14014ffc9: neg rcx
    rcx = t331;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t332;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t333;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t334;

    // 0x14014fff8: imul rdx, rbx
    rdx = t335;

    // 0x140150003: sub r9, rdx
    r9 = t336;

    // 0x140150006: mov rdx, rax
    rdx = v10819;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v10882;

    // 0x140097d94: mov rax, rcx
    rax = v10859;

    // 0x140097da1: mov r10, rcx
    r10 = v10859;

    // 0x140097da4: imul r10, rdx
    r10 = t337;

    // 0x140097da8: mov rsi, r10
    rsi = v10940;

    // 0x140097dab: shr rsi, 0x20
    rsi = t338;

    // 0x140097daf: mov rcx, r10
    rcx = v10940;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t339;

    // 0x140097db6: shr rsi, cl
    rsi = t340;

    // 0x140097db9: xor rsi, r10
    rsi = t341;

    // 0x140097dbc: imul rsi, rdx
    rsi = t342;

    // 0x140097dc0: xor rsi, rax
    rsi = t343;

    // 0x140097dcd: imul rax, rsi
    rax = t344;

    // 0x140097ddb: xor rcx, rax
    rcx = t345;

    // 0x140097de8: imul rax, rsi
    rax = t346;

    // 0x140097df6: xor r11, rax
    r11 = t347;

    // 0x140097e03: imul rax, rsi
    rax = t348;

    // 0x140097e11: xor rsi, rax
    rsi = t349;

    // 0x140097e14: mov r10, rcx
    r10 = v10995;

    // 0x140097e1c: mov rax, r10
    rax = v11032;

    // 0x140097e1f: mul r9
    rax = t350;
    rdx = t351;

    // 0x140097e22: div r8
    rax = t352;
    rdx = t353;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t354;
    *(uint8_t*)0x7fff001fee4e = t355;
    *(uint8_t*)0x7fff001fee4d = t356;
    *(uint8_t*)0x7fff001fee4c = t357;
    *(uint8_t*)0x7fff001fee4b = t358;
    *(uint8_t*)0x7fff001fee4a = t359;
    *(uint8_t*)0x7fff001fee49 = t360;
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
    *(uint8_t*)0x7fff001fee77 = t361;
    *(uint8_t*)0x7fff001fee76 = t362;
    *(uint8_t*)0x7fff001fee75 = t363;
    *(uint8_t*)0x7fff001fee74 = t364;
    *(uint8_t*)0x7fff001fee73 = t365;
    *(uint8_t*)0x7fff001fee72 = t366;
    *(uint8_t*)0x7fff001fee71 = t367;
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
    *(uint8_t*)0x7fff001fee97 = t368;
    *(uint8_t*)0x7fff001fee96 = t369;
    *(uint8_t*)0x7fff001fee95 = t370;
    *(uint8_t*)0x7fff001fee94 = t371;
    *(uint8_t*)0x7fff001fee93 = t372;
    *(uint8_t*)0x7fff001fee92 = t373;
    *(uint8_t*)0x7fff001fee91 = t374;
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
    *(uint8_t*)0x7fff001feecf = t375;
    *(uint8_t*)0x7fff001feece = t376;
    *(uint8_t*)0x7fff001feecd = t377;
    *(uint8_t*)0x7fff001feecc = t378;
    *(uint8_t*)0x7fff001feecb = t379;
    *(uint8_t*)0x7fff001feeca = t380;
    *(uint8_t*)0x7fff001feec9 = t381;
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
    *(uint8_t*)0x7fff001fee27 = t382;
    *(uint8_t*)0x7fff001fee26 = t383;
    *(uint8_t*)0x7fff001fee25 = t384;
    *(uint8_t*)0x7fff001fee24 = t385;
    *(uint8_t*)0x7fff001fee23 = t386;
    *(uint8_t*)0x7fff001fee22 = t387;
    *(uint8_t*)0x7fff001fee21 = t388;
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
    *(uint8_t*)0x7fff001fef2f = t389;
    *(uint8_t*)0x7fff001fef2e = t390;
    *(uint8_t*)0x7fff001fef2d = t391;
    *(uint8_t*)0x7fff001fef2c = t392;
    *(uint8_t*)0x7fff001fef2b = t393;
    *(uint8_t*)0x7fff001fef2a = t394;
    *(uint8_t*)0x7fff001fef29 = t395;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t396;
    *(uint8_t*)0x7fff001fef3e = t397;
    *(uint8_t*)0x7fff001fef3d = t398;
    *(uint8_t*)0x7fff001fef3c = t399;
    *(uint8_t*)0x7fff001fef3b = t400;
    *(uint8_t*)0x7fff001fef3a = t401;
    *(uint8_t*)0x7fff001fef39 = t402;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t403;
    *(uint8_t*)0x7fff001fef46 = t404;
    *(uint8_t*)0x7fff001fef45 = t405;
    *(uint8_t*)0x7fff001fef44 = t406;
    *(uint8_t*)0x7fff001fef43 = t407;
    *(uint8_t*)0x7fff001fef42 = t408;
    *(uint8_t*)0x7fff001fef41 = t409;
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
    *(uint8_t*)0x7fff001fef67 = t410;
    *(uint8_t*)0x7fff001fef66 = t411;
    *(uint8_t*)0x7fff001fef65 = t412;
    *(uint8_t*)0x7fff001fef64 = t413;
    *(uint8_t*)0x7fff001fef63 = t414;
    *(uint8_t*)0x7fff001fef62 = t415;
    *(uint8_t*)0x7fff001fef61 = t416;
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
    *(uint8_t*)0x7fff001fef97 = t417;
    *(uint8_t*)0x7fff001fef96 = t418;
    *(uint8_t*)0x7fff001fef95 = t419;
    *(uint8_t*)0x7fff001fef94 = t420;
    *(uint8_t*)0x7fff001fef93 = t421;
    *(uint8_t*)0x7fff001fef92 = t422;
    *(uint8_t*)0x7fff001fef91 = t423;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t424;
    *(uint8_t*)0x7fff001fef9e = t425;
    *(uint8_t*)0x7fff001fef9d = t426;
    *(uint8_t*)0x7fff001fef9c = t427;
    *(uint8_t*)0x7fff001fef9b = t428;
    *(uint8_t*)0x7fff001fef9a = t429;
    *(uint8_t*)0x7fff001fef99 = t430;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t431;
    *(uint8_t*)0x7fff001fefb6 = t432;
    *(uint8_t*)0x7fff001fefb5 = t433;
    *(uint8_t*)0x7fff001fefb4 = t434;
    *(uint8_t*)0x7fff001fefb3 = t435;
    *(uint8_t*)0x7fff001fefb2 = t436;
    *(uint8_t*)0x7fff001fefb1 = t437;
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

    // 0x14047a0e3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fb68f0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fb68fe: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140fb6910: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140fb6922: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x140fb6937: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140a46216: push rbp
    *(uint8_t*)0x7fff001fee37 = t410;
    *(uint8_t*)0x7fff001fee36 = t411;
    *(uint8_t*)0x7fff001fee35 = t412;
    *(uint8_t*)0x7fff001fee34 = t413;
    *(uint8_t*)0x7fff001fee33 = t414;
    *(uint8_t*)0x7fff001fee32 = t415;
    *(uint8_t*)0x7fff001fee31 = t416;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a4629c: mov qword ptr [rsp + 0x78], r10
    *(uint8_t*)0x7fff001fee2d = 0x18;
    *(uint8_t*)0x7fff001fee2c = 0xfc;
    *(uint8_t*)0x7fff001fee2b = 0x95;
    *(uint8_t*)0x7fff001fee2a = 0x60;
    *(uint8_t*)0x7fff001fee29 = 0x8a;
    *(uint64_t*)0x7fff001fee28 = v2962;

    // 0x140a46370: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2f4ec6b7b6f24bd8;

    // 0x140a4637d: mov qword ptr [rsp + 0x30], rax
    *(uint64_t*)0x7fff001fede0 = v3226;

    // 0x140a46392: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8543b2e2c7b7e801;

    // 0x140a46398: mov qword ptr [rsp + 0x70], rcx
    *(uint64_t*)0x7fff001fee20 = v3265;

    // 0x140a463a9: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8543b2e2c7b7e802;

    // 0x140a463f3: mov qword ptr [rsp + 0x60], rcx
    *(uint64_t*)0x7fff001fee10 = v3375;

    // 0x140a464d3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe2dfc79d51393a8;

    // 0x140a464e7: mov qword ptr [rsp + 0x58], rdx
    *(uint64_t*)0x7fff001fee08 = v3656;

    // 0x140a46504: mov qword ptr [rsp + 0x38], r12
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x140a46528: mov qword ptr [rsp + 0x68], r11
    *(uint64_t*)0x7fff001fee18 = v3742;

    // 0x140a46553: cmp r13, rax
    *(bytes<0>*)<sym> = 0x56206ce96e7f220f;

    // 0x140a46559: mov dword ptr [rsp + 0x14], ecx
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x140a46567: cmp r13, rax
    *(bytes<0>*)<sym> = 0x56206ce96e7f2210;

    // 0x140a46598: mov ecx, edx
    *(bytes<0>*)<sym> = t438;

    // 0x140a465c3: mov ecx, esi
    *(bytes<0>*)<sym> = t439;

    // 0x140a465fc: mov ecx, edx
    *(bytes<0>*)<sym> = t440;

    // 0x140a4663c: mov qword ptr [rsp + 0x28], rsi
    *(uint64_t*)0x7fff001fedd8 = v4074;

    // 0x140a46672: mov ecx, r10d
    *(bytes<0>*)<sym> = t441;

    // 0x140a4668f: cmp rbp, rcx
    *(bytes<0>*)<sym> = t442;

    // 0x140a4669a: movzx ecx, sil
    *(bytes<0>*)<sym> = t443;
    *(bytes<0>*)<sym> = t444;

    // 0x140a4669e: and edx, ecx
    *(bytes<0>*)<sym> = t445;

    // 0x140a466a3: mov qword ptr [rsp + 0x18], rdx
    *(uint8_t*)0x7fff001fedcf = t446;
    *(uint8_t*)0x7fff001fedce = t447;
    *(uint8_t*)0x7fff001fedcd = t448;
    *(uint8_t*)0x7fff001fedcc = t449;
    *(uint8_t*)0x7fff001fedcb = t450;
    *(uint8_t*)0x7fff001fedca = t451;
    *(uint8_t*)0x7fff001fedc9 = t452;
    *(uint64_t*)0x7fff001fedc8 = v4191;

    // 0x140a466cb: mov ecx, edx
    *(bytes<0>*)<sym> = t453;

    // 0x140a466fe: cmp r13, rax
    *(bytes<0>*)<sym> = 0x10ee3c0981900a27;

    // 0x140a46712: cmp r13, rax
    *(bytes<0>*)<sym> = 0x10ee3c0981900a28;

    // 0x140a46736: mov qword ptr [rsp + 0x48], r13
    *(uint64_t*)0x7fff001fedf8 = v3299;

    // 0x140a46747: mov ecx, edx
    *(bytes<0>*)<sym> = t454;

    // 0x140a46776: mov ecx, edx
    *(bytes<0>*)<sym> = t455;

    // 0x140a467b5: mov ecx, r13d
    *(bytes<0>*)<sym> = t456;

    // 0x140a467d9: mov qword ptr [rsp + 0x20], rdx
    *(uint64_t*)0x7fff001fedd0 = v4576;

    // 0x140a46812: mov ecx, edx
    *(bytes<0>*)<sym> = t457;

    // 0x140a46830: cmp r13, rcx
    *(bytes<0>*)<sym> = t458;

    // 0x140a46837: movzx edi, dil
    *(bytes<0>*)<sym> = t459;
    *(bytes<0>*)<sym> = t460;

    // 0x140a4685b: mov ecx, edx
    *(bytes<0>*)<sym> = t461;

    // 0x140a46860: and ebp, edi
    *(bytes<0>*)<sym> = t462;

    // 0x140a46891: mov qword ptr [rsp + 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4826;

    // 0x140a468b9: mov qword ptr [rsp + 0x50], rax
    *(uint8_t*)0x7fff001fee07 = t463;
    *(uint8_t*)0x7fff001fee06 = t464;
    *(uint8_t*)0x7fff001fee05 = t465;
    *(uint8_t*)0x7fff001fee04 = t466;
    *(uint8_t*)0x7fff001fee03 = t467;
    *(uint8_t*)0x7fff001fee02 = t468;
    *(uint8_t*)0x7fff001fee01 = t469;
    *(uint64_t*)0x7fff001fee00 = v4885;

    // 0x140a468d7: or eax, edi
    *(bytes<0>*)<sym> = t470;

    // 0x140a468dd: and r11d, eax
    *(bytes<0>*)<sym> = t471;

    // 0x140a468e0: and r11d, 1
    *(bytes<0>*)<sym> = t472;

    // 0x140a468e4: or r11d, ebp
    *(bytes<0>*)<sym> = t473;

    // 0x140a4690a: mov qword ptr [rsp + 8], rax
    *(uint64_t*)0x7fff001fedb8 = v4978;

    // 0x140a4692f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t474;
    *(uint8_t*)0x7fff001fee46 = t475;
    *(uint8_t*)0x7fff001fee45 = t476;
    *(uint8_t*)0x7fff001fee44 = t477;
    *(uint8_t*)0x7fff001fee43 = t478;
    *(uint8_t*)0x7fff001fee42 = t479;
    *(uint8_t*)0x7fff001fee41 = t480;
    *(uint64_t*)0x7fff001fee40 = v4893;

    // 0x140a4693c: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t481;
    *(uint8_t*)0x7fff001feeee = t482;
    *(uint8_t*)0x7fff001feeed = t483;
    *(uint8_t*)0x7fff001feeec = t484;
    *(uint8_t*)0x7fff001feeeb = t485;
    *(uint8_t*)0x7fff001feeea = t486;
    *(uint8_t*)0x7fff001feee9 = t487;
    *(uint64_t*)0x7fff001feee8 = v5010;

    // 0x140a469ad: mov qword ptr [r12 + 0xf0], r14
    *(uint64_t*)0x7fff001fef30 = v5160;

    // 0x140a469d4: mov qword ptr [r12 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t488;
    *(uint8_t*)0x7fff001fef66 = t489;
    *(uint8_t*)0x7fff001fef65 = t490;
    *(uint8_t*)0x7fff001fef64 = t491;
    *(uint8_t*)0x7fff001fef63 = t492;
    *(uint8_t*)0x7fff001fef62 = t493;
    *(uint8_t*)0x7fff001fef61 = t494;
    *(uint64_t*)0x7fff001fef60 = v5195;

    // 0x140a46a1c: cmp rbx, r11
    *(bytes<0>*)<sym> = 0x598;

    // 0x140a46a23: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t495;
    *(uint8_t*)0x7fff001fefb6 = t496;
    *(uint8_t*)0x7fff001fefb5 = t497;
    *(uint8_t*)0x7fff001fefb4 = t498;
    *(uint8_t*)0x7fff001fefb3 = t499;
    *(uint8_t*)0x7fff001fefb2 = t500;
    *(uint8_t*)0x7fff001fefb1 = t501;
    *(uint64_t*)0x7fff001fefb0 = v5286;

    // 0x140a46a95: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t502;
    *(uint8_t*)0x7fff001fefde = t503;
    *(uint8_t*)0x7fff001fefdd = t504;
    *(uint8_t*)0x7fff001fefdc = t505;
    *(uint8_t*)0x7fff001fefdb = t506;
    *(uint8_t*)0x7fff001fefda = t507;
    *(uint8_t*)0x7fff001fefd9 = t508;
    *(uint64_t*)0x7fff001fefd8 = v5449;

    // 0x140a46b16: mov qword ptr [r12 + 0x1a0], r9
    *(uint64_t*)0x7fff001fefe0 = v5610;

    // 0x140a46b69: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v5711;

    // 0x140a46b7e: mov qword ptr [r12 + 0x1b0], rsi
    *(uint64_t*)0x7fff001feff0 = v5732;

    // 0x1418a2371: push rbp
    *(uint8_t*)0x7fff001fee37 = t509;
    *(uint8_t*)0x7fff001fee36 = t510;
    *(uint8_t*)0x7fff001fee35 = t511;
    *(uint8_t*)0x7fff001fee34 = t512;
    *(uint8_t*)0x7fff001fee33 = t513;
    *(uint8_t*)0x7fff001fee32 = t514;
    *(uint8_t*)0x7fff001fee31 = t515;
    *(uint64_t*)0x7fff001fee30 = v5953;

    // 0x1418a238c: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t516;
    *(uint8_t*)0x7fff001fece6 = t517;
    *(uint8_t*)0x7fff001fece5 = t518;
    *(uint8_t*)0x7fff001fece4 = t519;
    *(uint8_t*)0x7fff001fece3 = t520;
    *(uint8_t*)0x7fff001fece2 = t521;
    *(uint8_t*)0x7fff001fece1 = t522;
    *(uint64_t*)0x7fff001fece0 = v5982;

    // 0x1418a23b9: cmp rdx, rax
    *(bytes<0>*)<sym> = t523;

    // 0x1418a23bc: mov esi, r13d
    *(bytes<0>*)<sym> = t524;

    // 0x1418a23bf: adc esi, 0
    *(bytes<0>*)<sym> = t525;

    // 0x1418a23d3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf07bb25aa6405742;

    // 0x1418a23e6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce10;

    // 0x1418a23f7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce0f;

    // 0x1418a23fd: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1418a2416: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6127;

    // 0x1418a2437: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t526;
    *(uint8_t*)0x7fff001fecee = t527;
    *(uint8_t*)0x7fff001feced = t528;
    *(uint8_t*)0x7fff001fecec = t529;
    *(uint8_t*)0x7fff001feceb = t530;
    *(uint8_t*)0x7fff001fecea = t531;
    *(uint8_t*)0x7fff001fece9 = t532;
    *(uint64_t*)0x7fff001fece8 = v6161;

    // 0x1418a244c: cmp rdx, 0x14
    *(bytes<0>*)<sym> = t533;

    // 0x1418a2450: adc r11d, 0
    *(bytes<0>*)<sym> = t534;

    // 0x1418a2465: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6241;

    // 0x1418a2470: cmp rcx, 0x38
    *(bytes<0>*)<sym> = t535;

    // 0x1418a2474: adc r13d, 0
    *(bytes<0>*)<sym> = t536;

    // 0x1418a24b7: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x64;
    *(uint8_t*)0x7fff001fed5e = 0x17;
    *(uint8_t*)0x7fff001fed5d = 0xe4;
    *(uint8_t*)0x7fff001fed5c = 0xc;
    *(uint8_t*)0x7fff001fed5b = 0xd1;
    *(uint8_t*)0x7fff001fed5a = 0x90;
    *(uint8_t*)0x7fff001fed59 = 0xf5;
    *(uint64_t*)0x7fff001fed58 = v6355;

    // 0x1418a24e2: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v6311;

    // 0x1418a24ec: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x7a;
    *(uint8_t*)0x7fff001fed1e = 0xac;
    *(uint8_t*)0x7fff001fed1d = 0x86;
    *(uint8_t*)0x7fff001fed1c = 0x22;
    *(uint8_t*)0x7fff001fed1b = 0x18;
    *(uint8_t*)0x7fff001fed1a = 0xe;
    *(uint8_t*)0x7fff001fed19 = 0xdd;
    *(uint64_t*)0x7fff001fed18 = v6424;

    // 0x1418a24fd: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6453;

    // 0x1418a2509: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t537;
    *(uint8_t*)0x7fff001fed2e = t538;
    *(uint8_t*)0x7fff001fed2d = t539;
    *(uint8_t*)0x7fff001fed2c = t540;
    *(uint8_t*)0x7fff001fed2b = t541;
    *(uint8_t*)0x7fff001fed2a = t542;
    *(uint8_t*)0x7fff001fed29 = t543;
    *(uint64_t*)0x7fff001fed28 = v6468;

    // 0x1418a251e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t544;
    *(uint8_t*)0x7fff001fed26 = t545;
    *(uint8_t*)0x7fff001fed25 = t546;
    *(uint8_t*)0x7fff001fed24 = t547;
    *(uint8_t*)0x7fff001fed23 = t548;
    *(uint8_t*)0x7fff001fed22 = t549;
    *(uint8_t*)0x7fff001fed21 = t550;
    *(uint64_t*)0x7fff001fed20 = v6483;

    // 0x1418a2533: cmp rcx, 8
    *(bytes<0>*)<sym> = t551;

    // 0x1418a2537: adc edx, 0
    *(bytes<0>*)<sym> = t552;

    // 0x1418a2541: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t553;
    *(uint8_t*)0x7fff001fed06 = t554;
    *(uint8_t*)0x7fff001fed05 = t555;
    *(uint8_t*)0x7fff001fed04 = t556;
    *(uint8_t*)0x7fff001fed03 = t557;
    *(uint8_t*)0x7fff001fed02 = t558;
    *(uint8_t*)0x7fff001fed01 = t559;
    *(uint64_t*)0x7fff001fed00 = v6540;

    // 0x1418a254f: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6566;

    // 0x1418a2560: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xd1;
    *(uint8_t*)0x7fff001fedee = 0xa9;
    *(uint8_t*)0x7fff001feded = 0x2c;
    *(uint8_t*)0x7fff001fedec = 0xcd;
    *(uint8_t*)0x7fff001fedeb = 0x52;
    *(uint8_t*)0x7fff001fedea = 0x12;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v5995;

    // 0x1418a2589: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v4824;

    // 0x1418a25b5: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v6687;

    // 0x1418a2625: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0xe0;
    *(uint8_t*)0x7fff001fecfe = 0xed;
    *(uint8_t*)0x7fff001fecfd = 0x24;
    *(uint8_t*)0x7fff001fecfc = 0x73;
    *(uint8_t*)0x7fff001fecfb = 0x9e;
    *(uint8_t*)0x7fff001fecfa = 0xd;
    *(uint8_t*)0x7fff001fecf9 = 0xa6;
    *(uint64_t*)0x7fff001fecf8 = v6827;

    // 0x1418a2639: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6847;

    // 0x1418a2652: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6889;

    // 0x1418a2689: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t560;
    *(uint8_t*)0x7fff001fedbe = t561;
    *(uint8_t*)0x7fff001fedbd = t562;
    *(uint8_t*)0x7fff001fedbc = t563;
    *(uint8_t*)0x7fff001fedbb = t564;
    *(uint8_t*)0x7fff001fedba = t565;
    *(uint8_t*)0x7fff001fedb9 = t566;
    *(uint64_t*)0x7fff001fedb8 = v6948;

    // 0x1418a2691: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t567;
    *(uint8_t*)0x7fff001fede6 = t568;
    *(uint8_t*)0x7fff001fede5 = t569;
    *(uint8_t*)0x7fff001fede4 = t570;
    *(uint8_t*)0x7fff001fede3 = t571;
    *(uint8_t*)0x7fff001fede2 = t572;
    *(uint8_t*)0x7fff001fede1 = t573;
    *(uint64_t*)0x7fff001fede0 = v6961;

    // 0x1418a2699: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t574;
    *(uint8_t*)0x7fff001fedd6 = t575;
    *(uint8_t*)0x7fff001fedd5 = t576;
    *(uint8_t*)0x7fff001fedd4 = t577;
    *(uint8_t*)0x7fff001fedd3 = t578;
    *(uint8_t*)0x7fff001fedd2 = t579;
    *(uint8_t*)0x7fff001fedd1 = t580;
    *(uint64_t*)0x7fff001fedd0 = v6974;

    // 0x1418a26a4: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t581;
    *(uint8_t*)0x7fff001fedde = t582;
    *(uint8_t*)0x7fff001feddd = t583;
    *(uint8_t*)0x7fff001feddc = t584;
    *(uint8_t*)0x7fff001feddb = t585;
    *(uint8_t*)0x7fff001fedda = t586;
    *(uint8_t*)0x7fff001fedd9 = t587;
    *(uint64_t*)0x7fff001fedd8 = v6987;

    // 0x1418a26af: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7000;

    // 0x1418a26ba: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t588;
    *(uint8_t*)0x7fff001fed36 = t589;
    *(uint8_t*)0x7fff001fed35 = t590;
    *(uint8_t*)0x7fff001fed34 = t591;
    *(uint8_t*)0x7fff001fed33 = t592;
    *(uint8_t*)0x7fff001fed32 = t593;
    *(uint8_t*)0x7fff001fed31 = t594;
    *(uint64_t*)0x7fff001fed30 = v7013;

    // 0x1418a26c8: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t595;
    *(uint8_t*)0x7fff001fed3e = t596;
    *(uint8_t*)0x7fff001fed3d = t597;
    *(uint8_t*)0x7fff001fed3c = t598;
    *(uint8_t*)0x7fff001fed3b = t599;
    *(uint8_t*)0x7fff001fed3a = t600;
    *(uint8_t*)0x7fff001fed39 = t601;
    *(uint64_t*)0x7fff001fed38 = v7026;

    // 0x1418a26da: mov dword ptr [rcx + rsi], ebx
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint8_t*)0x30 = 0x0;
    *(uint32_t*)0x30 = 0x0;

    // 0x1418a26f9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7084;

    // 0x1418a2744: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7180;

    // 0x1418a2786: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7257;

    // 0x1418a2801: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x7;
    *(uint8_t*)0x7fff001fed86 = 0xa4;
    *(uint8_t*)0x7fff001fed85 = 0x2e;
    *(uint8_t*)0x7fff001fed84 = 0x7b;
    *(uint8_t*)0x7fff001fed83 = 0xc;
    *(uint8_t*)0x7fff001fed82 = 0xec;
    *(uint8_t*)0x7fff001fed81 = 0x8c;
    *(uint64_t*)0x7fff001fed80 = v7391;

    // 0x1418a2824: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7445;

    // 0x1418a286a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x7;
    *(uint8_t*)0x7fff001fed8e = 0x22;
    *(uint8_t*)0x7fff001fed8d = 0x18;
    *(uint8_t*)0x7fff001fed8c = 0x3a;
    *(uint8_t*)0x7fff001fed8b = 0x3a;
    *(uint8_t*)0x7fff001fed8a = 0x28;
    *(uint8_t*)0x7fff001fed89 = 0xc3;
    *(uint64_t*)0x7fff001fed88 = v7522;

    // 0x1418a287e: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7563;

    // 0x1418a289d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xba761b35a5ed2802;

    // 0x1418a28a7: mov qword ptr [rax + r13], r11
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint64_t*)0x38 = v7257;

    // 0x1418a296e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7848;

    // 0x1418a29d1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7d921ff4393b5616;

    // 0x1418a2a08: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8024;

    // 0x1418a2a16: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x17;
    *(uint8_t*)0x7fff001fed6e = 0x78;
    *(uint8_t*)0x7fff001fed6d = 0x95;
    *(uint8_t*)0x7fff001fed6c = 0x7e;
    *(uint8_t*)0x7fff001fed6b = 0xd;
    *(uint8_t*)0x7fff001fed6a = 0x9b;
    *(uint8_t*)0x7fff001fed69 = 0x31;
    *(uint64_t*)0x7fff001fed68 = v8053;

    // 0x1418a2a68: mov ecx, edx
    *(bytes<0>*)<sym> = t602;

    // 0x1418a2a96: mov ecx, edx
    *(bytes<0>*)<sym> = t603;

    // 0x1418a2acf: mov ecx, edx
    *(bytes<0>*)<sym> = t604;

    // 0x1418a2b03: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x5a;

    // 0x1418a2b22: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8374;

    // 0x1418a2b2d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v8387;

    // 0x1418a2b34: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t605;
    *(uint8_t*)0x7fff001fed9e = t606;
    *(uint8_t*)0x7fff001fed9d = t607;
    *(uint8_t*)0x7fff001fed9c = t608;
    *(uint8_t*)0x7fff001fed9b = t609;
    *(uint8_t*)0x7fff001fed9a = t610;
    *(uint8_t*)0x7fff001fed99 = t611;
    *(uint64_t*)0x7fff001fed98 = v8404;

    // 0x1418a2b61: mov ecx, edx
    *(bytes<0>*)<sym> = t612;

    // 0x1418a2b82: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t613;
    *(uint8_t*)0x7fff001feda6 = t614;
    *(uint8_t*)0x7fff001feda5 = t615;
    *(uint8_t*)0x7fff001feda4 = t616;
    *(uint8_t*)0x7fff001feda3 = t617;
    *(uint8_t*)0x7fff001feda2 = t618;
    *(uint8_t*)0x7fff001feda1 = t619;
    *(uint64_t*)0x7fff001feda0 = v8503;

    // 0x1418a2bb2: mov ecx, edx
    *(bytes<0>*)<sym> = t620;

    // 0x1418a2bb7: movzx eax, bl
    *(bytes<0>*)<sym> = t621;
    *(bytes<0>*)<sym> = t622;

    // 0x1418a2bba: and r9d, eax
    *(bytes<0>*)<sym> = t623;

    // 0x1418a2bc0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t624;
    *(uint8_t*)0x7fff001fee1e = t625;
    *(uint8_t*)0x7fff001fee1d = t626;
    *(uint8_t*)0x7fff001fee1c = t627;
    *(uint8_t*)0x7fff001fee1b = t628;
    *(uint8_t*)0x7fff001fee1a = t629;
    *(uint8_t*)0x7fff001fee19 = t630;
    *(uint64_t*)0x7fff001fee18 = v8575;

    // 0x1418a2bce: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t631;
    *(uint8_t*)0x7fff001fed96 = t632;
    *(uint8_t*)0x7fff001fed95 = t633;
    *(uint8_t*)0x7fff001fed94 = t634;
    *(uint8_t*)0x7fff001fed93 = t635;
    *(uint8_t*)0x7fff001fed92 = t636;
    *(uint8_t*)0x7fff001fed91 = t637;
    *(uint64_t*)0x7fff001fed90 = v8606;

    // 0x1418a2bde: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x9c;
    *(uint8_t*)0x7fff001fedb6 = 0x37;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0xcd;
    *(uint8_t*)0x7fff001fedb3 = 0x1d;
    *(uint8_t*)0x7fff001fedb2 = 0xc5;
    *(uint8_t*)0x7fff001fedb1 = 0xea;
    *(uint64_t*)0x7fff001fedb0 = v8372;

    // 0x1418a2cb5: mov edx, r10d
    *(bytes<0>*)<sym> = t638;

    // 0x1418a2cd5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8927;

    // 0x1418a2ced: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0xad;
    *(uint8_t*)0x7fff001fedae = 0x21;
    *(uint8_t*)0x7fff001fedad = 0xaa;
    *(uint8_t*)0x7fff001fedac = 0x29;
    *(uint8_t*)0x7fff001fedab = 0xd4;
    *(uint8_t*)0x7fff001fedaa = 0xc6;
    *(uint8_t*)0x7fff001feda9 = 0x8;
    *(uint64_t*)0x7fff001feda8 = v7274;

    // 0x1418a2d29: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaa6420be6e9d222a;

    // 0x1418a2db4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t639;
    *(uint8_t*)0x7fff001fee0e = t640;
    *(uint8_t*)0x7fff001fee0d = t641;
    *(uint8_t*)0x7fff001fee0c = t642;
    *(uint8_t*)0x7fff001fee0b = t643;
    *(uint8_t*)0x7fff001fee0a = t644;
    *(uint8_t*)0x7fff001fee09 = t645;
    *(uint64_t*)0x7fff001fee08 = v9199;

    // 0x1418a2dfc: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9100;

    // 0x1418a2e0e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t646;
    *(uint8_t*)0x7fff001fede6 = t647;
    *(uint8_t*)0x7fff001fede5 = t648;
    *(uint8_t*)0x7fff001fede4 = t649;
    *(uint8_t*)0x7fff001fede3 = t650;
    *(uint8_t*)0x7fff001fede2 = t651;
    *(uint8_t*)0x7fff001fede1 = t652;
    *(uint64_t*)0x7fff001fede0 = v9327;

    // 0x1418a2e54: movzx r8d, bl
    *(bytes<0>*)<sym> = t653;
    *(bytes<0>*)<sym> = t654;

    // 0x1418a2eae: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t655;
    *(uint8_t*)0x7fff001fedde = t656;
    *(uint8_t*)0x7fff001feddd = t657;
    *(uint8_t*)0x7fff001feddc = t658;
    *(uint8_t*)0x7fff001feddb = t659;
    *(uint8_t*)0x7fff001fedda = t660;
    *(uint8_t*)0x7fff001fedd9 = t661;
    *(uint64_t*)0x7fff001fedd8 = v9522;

    // 0x1418a2f2d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9623;

    // 0x1418a2fb7: mov r8d, r10d
    *(bytes<0>*)<sym> = t662;

    // 0x1418a2fba: and r8d, ebx
    *(bytes<0>*)<sym> = t663;

    // 0x1418a2fbd: lea edi, [r10 + 0x10]
    *(bytes<0>*)<sym> = t664;

    // 0x1418a2fc1: and edi, ebx
    *(bytes<0>*)<sym> = t665;

    // 0x1418a2fcd: mov r10d, r9d
    *(bytes<0>*)<sym> = t666;

    // 0x1418a2fd0: and r10d, ebx
    *(bytes<0>*)<sym> = t667;

    // 0x1418a2fd3: cmp edi, r8d
    *(bytes<0>*)<sym> = t668;

    // 0x1418a2fd6: adc r9d, 0
    *(bytes<0>*)<sym> = t669;

    // 0x1418a2fef: mov qword ptr [r11 + r8], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9878;

    // 0x1418a2ff3: and ebx, r9d
    *(bytes<0>*)<sym> = t670;

    // 0x1418a3001: cmp ebx, r10d
    *(bytes<0>*)<sym> = t671;

    // 0x1418a300c: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t672;
    *(uint8_t*)0x7fff001fee46 = t673;
    *(uint8_t*)0x7fff001fee45 = t674;
    *(uint8_t*)0x7fff001fee44 = t675;
    *(uint8_t*)0x7fff001fee43 = t676;
    *(uint8_t*)0x7fff001fee42 = t677;
    *(uint8_t*)0x7fff001fee41 = t678;
    *(uint64_t*)0x7fff001fee40 = v9930;

    // 0x1418a3013: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t679;
    *(uint8_t*)0x7fff001fee4e = t680;
    *(uint8_t*)0x7fff001fee4d = t681;
    *(uint8_t*)0x7fff001fee4c = t682;
    *(uint8_t*)0x7fff001fee4b = t683;
    *(uint8_t*)0x7fff001fee4a = t684;
    *(uint8_t*)0x7fff001fee49 = t685;
    *(uint64_t*)0x7fff001fee48 = v9943;

    // 0x1418a3017: mov qword ptr [r11 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t686;
    *(uint8_t*)0x7fff001fee76 = t687;
    *(uint8_t*)0x7fff001fee75 = t688;
    *(uint8_t*)0x7fff001fee74 = t689;
    *(uint8_t*)0x7fff001fee73 = t690;
    *(uint8_t*)0x7fff001fee72 = t691;
    *(uint8_t*)0x7fff001fee71 = t692;
    *(uint64_t*)0x7fff001fee70 = v9380;

    // 0x1418a301b: mov qword ptr [r11 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t693;
    *(uint8_t*)0x7fff001feeee = t694;
    *(uint8_t*)0x7fff001feeed = t695;
    *(uint8_t*)0x7fff001feeec = t696;
    *(uint8_t*)0x7fff001feeeb = t697;
    *(uint8_t*)0x7fff001feeea = t698;
    *(uint8_t*)0x7fff001feee9 = t699;
    *(uint64_t*)0x7fff001feee8 = v9441;

    // 0x1418a3026: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t700;
    *(uint8_t*)0x7fff001fef2e = t701;
    *(uint8_t*)0x7fff001fef2d = t702;
    *(uint8_t*)0x7fff001fef2c = t703;
    *(uint8_t*)0x7fff001fef2b = t704;
    *(uint8_t*)0x7fff001fef2a = t705;
    *(uint8_t*)0x7fff001fef29 = t706;
    *(uint64_t*)0x7fff001fef28 = v9978;

    // 0x1418a302d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9763;

    // 0x1418a3034: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t707;
    *(uint8_t*)0x7fff001fef66 = t708;
    *(uint8_t*)0x7fff001fef65 = t709;
    *(uint8_t*)0x7fff001fef64 = t710;
    *(uint8_t*)0x7fff001fef63 = t711;
    *(uint8_t*)0x7fff001fef62 = t712;
    *(uint8_t*)0x7fff001fef61 = t713;
    *(uint64_t*)0x7fff001fef60 = v9781;

    // 0x1418a303b: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t714;
    *(uint8_t*)0x7fff001fefb6 = t715;
    *(uint8_t*)0x7fff001fefb5 = t716;
    *(uint8_t*)0x7fff001fefb4 = t717;
    *(uint8_t*)0x7fff001fefb3 = t718;
    *(uint8_t*)0x7fff001fefb2 = t719;
    *(uint8_t*)0x7fff001fefb1 = t720;
    *(uint64_t*)0x7fff001fefb0 = v9803;

    // 0x1418a3054: movzx ecx, r15w
    *(bytes<0>*)<sym> = t721;
    *(bytes<0>*)<sym> = t722;

    // 0x1418a30cf: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t723;
    *(uint8_t*)0x7fff001fefde = t724;
    *(uint8_t*)0x7fff001fefdd = t725;
    *(uint8_t*)0x7fff001fefdc = t726;
    *(uint8_t*)0x7fff001fefdb = t727;
    *(uint8_t*)0x7fff001fefda = t728;
    *(uint8_t*)0x7fff001fefd9 = t729;
    *(uint64_t*)0x7fff001fefd8 = v10175;

    // 0x1418a3126: mov qword ptr [r11 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t730;
    *(uint8_t*)0x7fff001fefe6 = t731;
    *(uint8_t*)0x7fff001fefe5 = t732;
    *(uint8_t*)0x7fff001fefe4 = t733;
    *(uint8_t*)0x7fff001fefe3 = t734;
    *(uint8_t*)0x7fff001fefe2 = t735;
    *(uint8_t*)0x7fff001fefe1 = t736;
    *(uint64_t*)0x7fff001fefe0 = v10268;

    // 0x1418a3180: mov qword ptr [r11 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t737;
    *(uint8_t*)0x7fff001fefee = t738;
    *(uint8_t*)0x7fff001fefed = t739;
    *(uint8_t*)0x7fff001fefec = t740;
    *(uint8_t*)0x7fff001fefeb = t741;
    *(uint8_t*)0x7fff001fefea = t742;
    *(uint8_t*)0x7fff001fefe9 = t743;
    *(uint64_t*)0x7fff001fefe8 = v10363;

    // 0x1418a31a0: mov qword ptr [r11 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t744;
    *(uint8_t*)0x7fff001feff6 = t745;
    *(uint8_t*)0x7fff001feff5 = t746;
    *(uint8_t*)0x7fff001feff4 = t747;
    *(uint8_t*)0x7fff001feff3 = t748;
    *(uint8_t*)0x7fff001feff2 = t749;
    *(uint8_t*)0x7fff001feff1 = t750;
    *(uint64_t*)0x7fff001feff0 = v10396;

    // 0x1403a06c7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1403a06cc;

    // 0x1403a06d4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1403a06d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t751;
    *(uint8_t*)0x7fff001feff6 = t752;
    *(uint8_t*)0x7fff001feff5 = t753;
    *(uint8_t*)0x7fff001feff4 = t754;
    *(uint8_t*)0x7fff001feff3 = t755;
    *(uint8_t*)0x7fff001feff2 = t756;
    *(uint8_t*)0x7fff001feff1 = t757;
    *(uint64_t*)0x7fff001feff0 = v10633;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t758;
    *(uint8_t*)0x7fff001fefee = t759;
    *(uint8_t*)0x7fff001fefed = t760;
    *(uint8_t*)0x7fff001fefec = t761;
    *(uint8_t*)0x7fff001fefeb = t762;
    *(uint8_t*)0x7fff001fefea = t763;
    *(uint8_t*)0x7fff001fefe9 = t764;
    *(uint64_t*)0x7fff001fefe8 = v10641;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t765;
    *(uint8_t*)0x7fff001fefe6 = t766;
    *(uint8_t*)0x7fff001fefe5 = t767;
    *(uint8_t*)0x7fff001fefe4 = t768;
    *(uint8_t*)0x7fff001fefe3 = t769;
    *(uint8_t*)0x7fff001fefe2 = t770;
    *(uint8_t*)0x7fff001fefe1 = t771;
    *(uint64_t*)0x7fff001fefe0 = v10673;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t772;
    *(uint8_t*)0x7fff001fefde = t773;
    *(uint8_t*)0x7fff001fefdd = t774;
    *(uint8_t*)0x7fff001fefdc = t775;
    *(uint8_t*)0x7fff001fefdb = t776;
    *(uint8_t*)0x7fff001fefda = t777;
    *(uint8_t*)0x7fff001fefd9 = t778;
    *(uint64_t*)0x7fff001fefd8 = v10671;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t779;
    *(uint8_t*)0x7fff001fefa6 = t780;
    *(uint8_t*)0x7fff001fefa5 = t781;
    *(uint8_t*)0x7fff001fefa4 = t782;
    *(uint8_t*)0x7fff001fefa3 = t783;
    *(uint8_t*)0x7fff001fefa2 = t784;
    *(uint8_t*)0x7fff001fefa1 = t785;
    *(uint64_t*)0x7fff001fefa0 = v10755;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t786;
    *(uint8_t*)0x7fff001fef9e = t787;
    *(uint8_t*)0x7fff001fef9d = t788;
    *(uint8_t*)0x7fff001fef9c = t789;
    *(uint8_t*)0x7fff001fef9b = t790;
    *(uint8_t*)0x7fff001fef9a = t791;
    *(uint8_t*)0x7fff001fef99 = t792;
    *(uint64_t*)0x7fff001fef98 = v10792;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t793;
    *(uint8_t*)0x7fff001fef96 = t794;
    *(uint8_t*)0x7fff001fef95 = t795;
    *(uint8_t*)0x7fff001fef94 = t796;
    *(uint8_t*)0x7fff001fef93 = t797;
    *(uint8_t*)0x7fff001fef92 = t798;
    *(uint8_t*)0x7fff001fef91 = t799;
    *(uint64_t*)0x7fff001fef90 = v10805;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t800;
```
