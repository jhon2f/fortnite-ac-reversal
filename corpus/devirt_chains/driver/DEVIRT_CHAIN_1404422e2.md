# Devirtualized pseudocode — chain driver_1404422e2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404422e2` |
| seed | `0xb83bf22987e5d6d7` |
| insns_emulated | `3571` |
| expected_insns | `875` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfd214b08bf20f868` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 869 |
| raw mem_writes | 6391 |
| stmts after lifting | 2168 |
| constant-only writes before fold | 1126 |
| constant-only writes after fold  | 1126 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 628 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x80a8f0ee79ea2b3e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xfd214b08bf20f86a
```

## CSE common sub-expressions

```
    t1 = (v3523 ^ v3521)
    t2 = (v3525 * v3521)
    t3 = (v3536 >> 0x3c)
    t4 = (v3545 >> 0x20)
    t5 = (v3547 >> (zext<64>(extract<7:0>(v3538)) & 0x3f))
    t6 = (v3563 ^ v3561)
    t7 = (v3565 * v3561)
    t8 = (v3576 >> 0x3c)
    t9 = (v3585 >> 0x20)
   t10 = (v3587 >> (zext<64>(extract<7:0>(v3578)) & 0x3f))
   t11 = (v3554 ^ v3532)
   t12 = (v3601 * v3521)
   t13 = (v3594 ^ v3572)
   t14 = (v3612 * v3561)
   t15 = (v3619 ^ v3608)
   t16 = (v3630 ^ v3623)
   t17 = (v3641 ^ v3639)
   t18 = (v3643 * v3639)
   t19 = (v3654 >> 0x3c)
   t20 = (v3663 >> 0x20)
   t21 = (v3665 >> (zext<64>(extract<7:0>(v3656)) & 0x3f))
   t22 = (v3672 ^ v3650)
   t23 = (v3679 * v3639)
   t24 = (v3686 ^ v3608)
   t25 = (v3727 ^ v3720)
   t26 = concat(0x0, ((v3741 == 1) ? 0x1 : 0x0))
   t27 = (v3758 ^ v3756)
   t28 = (v3760 * v3756)
   t29 = (v3771 >> 0x3c)
   t30 = (v3780 >> 0x20)
   t31 = (v3782 >> (zext<64>(extract<7:0>(v3773)) & 0x3f))
   t32 = (v3789 ^ v3767)
   t33 = (v3796 * v3756)
   t34 = (v3803 ^ v3608)
   t35 = (v3814 ^ v3807)
   t36 = (v3816 | v3632)
   t37 = (v3736 | v3823)
   t38 = concat(0x0, ((v3853 == 0) ? 0x1 : 0x0))
   t39 = zext<?>(v3983)
   t40 = (v4070 * v4055)
   t41 = (v4113 * v4057)
   t42 = (v4125 + v4121)
   t43 = (v4504 ^ v4502)
   t44 = (v4506 * v4502)
   t45 = (v4517 >> 0x3c)
   t46 = (v4526 >> 0x20)
   t47 = (v4528 >> (zext<64>(extract<7:0>(v4519)) & 0x3f))
   t48 = (v4535 ^ v4513)
   t49 = (v4562 * v4502)
   t50 = (v4575 ^ v4573)
   t51 = (v4577 * v4573)
   t52 = (v4588 >> 0x3c)
   t53 = (v4597 >> 0x20)
   t54 = (v4599 >> (zext<64>(extract<7:0>(v4590)) & 0x3f))
   t55 = (v4606 ^ v4584)
   t56 = (v4613 * v4573)
   t57 = (v4569 ^ v4620)
   t58 = (v4631 ^ v4624)
   t59 = (v4642 ^ v4640)
   t60 = (v4644 * v4640)
   t61 = (v4655 >> 0x3c)
   t62 = (v4664 >> 0x20)
   t63 = (v4666 >> (zext<64>(extract<7:0>(v4657)) & 0x3f))
   t64 = (v4673 ^ v4651)
   t65 = (v4680 * v4640)
   t66 = (v4687 ^ v4620)
   t67 = (v4698 ^ v4691)
   t68 = (v4121 - v4135)
   t69 = (v4717 + v4707)
   t70 = (v4769 + v4761)
   t71 = (v4700 | v4633)
   t72 = concat(0x9bfc14, ((v4803 == 1) ? 0x1 : 0x0))
   t73 = concat(0x9bfc14, (((v4803 == 1) ? 0x1 : 0x0) & 0x1))
   t74 = (v4816 ^ v4814)
   t75 = (v4818 * v4814)
   t76 = (v4829 >> 0x3c)
   t77 = (v4838 >> 0x20)
   t78 = (v4840 >> (zext<64>(extract<7:0>(v4831)) & 0x3f))
   t79 = (v4847 ^ v4825)
   t80 = (v4854 * v4814)
   t81 = (v4861 ^ v4620)
   t82 = concat(0x0, ((v4887 == 1) ? 0x1 : 0x0))
   t83 = (v4895 ^ v4893)
   t84 = (v4897 * v4893)
   t85 = (v4908 >> 0x3c)
   t86 = (v4917 >> 0x20)
   t87 = (v4919 >> (zext<64>(extract<7:0>(v4910)) & 0x3f))
   t88 = zext<?>(v4934)
   t89 = zext<?>(v4937)
   t90 = (v4926 ^ v4904)
   t91 = (v4958 * v4893)
   t92 = (v4965 ^ v4620)
   t93 = (v4969 + v4761)
   t94 = (v4976 - v4796)
   t95 = (v4992 + v4984)
   t96 = (v5006 ^ v5002)
   t97 = (v5008 * v5002)
   t98 = (v5019 >> 0x3c)
   t99 = (v5028 >> 0x20)
  t100 = (v5030 >> (zext<64>(extract<7:0>(v5021)) & 0x3f))
  t101 = (v5046 ^ v5044)
  t102 = (v5050 * v5044)
  t103 = (v5061 >> 0x3c)
  t104 = (v5070 >> 0x20)
  t105 = (v5072 >> (zext<64>(extract<7:0>(v5063)) & 0x3f))
  t106 = (v5037 ^ v5015)
  t107 = (v5086 * v5002)
  t108 = (v5079 ^ v5057)
  t109 = (v5097 * v5044)
  t110 = (v5093 ^ v5104)
  t111 = (v5115 ^ v5108)
  t112 = (v5126 ^ v5124)
  t113 = (v5128 * v5124)
  t114 = (v5139 >> 0x3c)
  t115 = (v5148 >> 0x20)
  t116 = (v5150 >> (zext<64>(extract<7:0>(v5141)) & 0x3f))
  t117 = (v5157 ^ v5135)
  t118 = (v5164 * v5124)
  t119 = (v5171 ^ v5104)
  t120 = (v5182 ^ v5175)
  t121 = (v5193 ^ v5191)
  t122 = (v5195 * v5191)
  t123 = (v5206 >> 0x3c)
  t124 = (v5215 >> 0x20)
  t125 = (v5217 >> (zext<64>(extract<7:0>(v5208)) & 0x3f))
  t126 = (v5184 | v5117)
  t127 = (v5224 ^ v5202)
  t128 = (v5238 * v5191)
  t129 = (v5245 ^ v5104)
  t130 = (v5256 ^ v5249)
  t131 = (v4994 * v4945)
  t132 = (v5258 | v5231)
  t133 = concat(0x0, ((v5281 == 0) ? 0x1 : 0x0))
  t134 = (v4796 + v5265)
  t135 = (v5304 - v5291)
  t136 = (v5314 + v5306)
  t137 = (v4761 + v5684)
  t138 = (v5691 - v4796)
  t139 = (v5699 - v5265)
  t140 = (v5723 + v5715)
  t141 = (v5735 + v5733)
  t142 = (v5737 + v4135)
  t143 = (v5753 + v5291)
  t144 = (v5779 + v5777)
  t145 = (v5833 & 0xffffffffffffff00)
  t146 = (v5842 | v5835)
  t147 = (v5851 * v5844)
  t148 = (v5859 * v5844)
  t149 = (v5831 + v5861)
  t150 = concat(0x0, ((v5917 == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v5923)
  t152 = (v5924 | v5897)
  t153 = (v5969 * v5865)
  t154 = (v5857 + v5987)
  t155 = zext<?>(v6023)
  t156 = zext<?>(v6026)
  t157 = zext<?>(v6034)
  t158 = zext<?>(v6037)
  t159 = zext<?>(v6045)
  t160 = zext<?>(v6054)
  t161 = zext<?>(v6057)
  t162 = zext<?>(v6065)
  t163 = zext<?>(v6074)
  t164 = zext<?>(v6077)
  t165 = zext<?>(v6086)
  t166 = (v6094 >> 0x19)
  t167 = zext<?>(v6103)
  t168 = zext<?>(v6106)
  t169 = (v6114 >> 0x18)
  t170 = zext<?>(v6123)
  t171 = concat(0x0, (((~(v6140) & ~(v6144)) == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v6156)
  t173 = zext<?>(v6167)
  t174 = zext<?>(v6176)
  t175 = (v6177 << 0x19)
  t176 = (v6087 | v6187)
  t177 = zext<?>(v6201)
  t178 = zext<?>(v6209)
  t179 = (v6217 >> 0x32)
  t180 = (v3519 >> 0x31)
  t181 = zext<?>(v6233)
  t182 = zext<?>(v6241)
  t183 = zext<?>(v6250)
  t184 = concat(0x0, ((v6271 == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v6275)
  t186 = concat(0x0, (((~(v6292) & ~(v6296)) == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v6300)
  t188 = zext<?>(v6308)
  t189 = concat(extract<63:16>(v6219), (extract<15:0>(v6219) + zext<?>(v6318)))
  t190 = zext<?>(v6332)
  t191 = (v6341 & v6194)
  t192 = (v6343 + v5861)
  t193 = zext<?>(v6358)
  t194 = (v6359 << 0x32)
  t195 = (v6350 + v6367)
  t196 = (v6449 * v6451)
  t197 = (v6457 - v5733)
  t198 = (v6467 + v6459)
  t199 = (v6441 * v6451)
  t200 = (v6487 + v6483)
  t201 = (v4938 | v5949)
  t202 = (v6514 | v6512)
  t203 = (v6453 - v6479)
  t204 = (v6429 + v6523)
  t205 = (v6483 - v6497)
  t206 = (v6553 + v6545)
  t207 = (v6523 + v2995)
  t208 = (v6599 + v6591)
  t209 = (v6459 - v6609)
  t210 = (v6637 + v6629)
  t211 = (v6667 + v6659)
  t212 = (v6669 * v6512)
  t213 = (v6659 - v6690)
  t214 = (v6702 + v6694)
  t215 = (v6726 + v6724)
  t216 = (v6738 | v6677)
  t217 = (v6798 - v6796)
  t218 = (v6808 - v6796)
  t219 = (v6800 * v6677)
  t220 = (v6822 + v6818)
  t221 = (v6810 - v6818)
  t222 = (v6878 * v6752)
  t223 = (v6884 + v6880)
  t224 = (v6886 * v3927)
  t225 = (v6770 * v6911)
  t226 = (v6923 + v6919)
  t227 = (v6946 - v6944)
  t228 = (v6948 + v6956)
  t229 = (v6966 * v6958)
  t230 = (v6972 - v6968)
  t231 = (v6974 - v6944)
  t232 = (v6982 + v6990)
  t233 = (v6992 * v6512)
  t234 = (v6958 - v7000)
  t235 = (v7004 - v6968)
  t236 = (v6968 + v3146)
  t237 = (v7024 + v7000)
  t238 = (v7059 * v7061)
  t239 = (v7063 + v7067)
  t240 = (v7069 + v6609)
  t241 = (v7093 + v7085)
  t242 = (v7151 * v7061)
  t243 = (v7153 + v2995)
  t244 = (v7157 + v6497)
  t245 = (v7173 + v6690)
  t246 = (v7207 + v7205)
  t247 = (v7209 + v5793)
  t248 = (v7377 * v7375)
  t249 = (v7383 >> 0x20)
  t250 = (v7392 >> 0x3c)
  t251 = (v7385 >> (zext<64>(extract<7:0>(v7394)) & 0x3f))
  t252 = (v7401 ^ v7379)
  t253 = (v7408 * v7375)
  t254 = (v7415 ^ v7373)
  t255 = (v7446 * v7419)
  t256 = -(v7448)
  t257 = (v7464 * v7419)
  t258 = -(v7466)
  t259 = (v7482 * v7419)
  t260 = (v7488 ^ v7373)
  t261 = (v7490 ^ v7484)
  t262 = (v7520 * v7419)
  t263 = (v7526 - v7522)
  t264 = extract<63:56>(v2048)
  t265 = extract<55:48>(v2048)
  t266 = extract<47:40>(v2048)
  t267 = extract<39:32>(v2048)
  t268 = extract<31:24>(v2048)
  t269 = extract<23:16>(v2048)
  t270 = extract<15:8>(v2048)
  t271 = extract<63:56>(v2050)
  t272 = extract<55:48>(v2050)
  t273 = extract<47:40>(v2050)
  t274 = extract<39:32>(v2050)
  t275 = extract<31:24>(v2050)
  t276 = extract<23:16>(v2050)
  t277 = extract<15:8>(v2050)
  t278 = extract<63:56>(v2054)
  t279 = extract<55:48>(v2054)
  t280 = extract<47:40>(v2054)
  t281 = extract<39:32>(v2054)
  t282 = extract<31:24>(v2054)
  t283 = extract<23:16>(v2054)
  t284 = extract<15:8>(v2054)
  t285 = extract<63:56>(v2058)
  t286 = extract<55:48>(v2058)
  t287 = extract<47:40>(v2058)
  t288 = extract<39:32>(v2058)
  t289 = extract<31:24>(v2058)
  t290 = extract<23:16>(v2058)
  t291 = extract<15:8>(v2058)
  t292 = extract<63:56>(v2056)
  t293 = extract<55:48>(v2056)
  t294 = extract<47:40>(v2056)
  t295 = extract<39:32>(v2056)
  t296 = extract<31:24>(v2056)
  t297 = extract<23:16>(v2056)
  t298 = extract<15:8>(v2056)
  t299 = extract<63:56>(v2051)
  t300 = extract<55:48>(v2051)
  t301 = extract<47:40>(v2051)
  t302 = extract<39:32>(v2051)
  t303 = extract<31:24>(v2051)
  t304 = extract<23:16>(v2051)
  t305 = extract<15:8>(v2051)
  t306 = extract<63:56>(v2053)
  t307 = extract<55:48>(v2053)
  t308 = extract<47:40>(v2053)
  t309 = extract<39:32>(v2053)
  t310 = extract<31:24>(v2053)
  t311 = extract<23:16>(v2053)
  t312 = extract<15:8>(v2053)
  t313 = extract<63:56>(v2055)
  t314 = extract<55:48>(v2055)
  t315 = extract<47:40>(v2055)
  t316 = extract<39:32>(v2055)
  t317 = extract<31:24>(v2055)
  t318 = extract<23:16>(v2055)
  t319 = extract<15:8>(v2055)
  t320 = extract<63:56>(v2057)
  t321 = extract<55:48>(v2057)
  t322 = extract<47:40>(v2057)
  t323 = extract<39:32>(v2057)
  t324 = extract<31:24>(v2057)
  t325 = extract<23:16>(v2057)
  t326 = extract<15:8>(v2057)
  t327 = extract<63:56>(v2403)
  t328 = extract<55:48>(v2403)
  t329 = extract<47:40>(v2403)
  t330 = extract<39:32>(v2403)
  t331 = extract<31:24>(v2403)
  t332 = extract<23:16>(v2403)
  t333 = extract<15:8>(v2403)
  t334 = extract<63:56>(v2059)
  t335 = extract<55:48>(v2059)
  t336 = extract<47:40>(v2059)
  t337 = extract<39:32>(v2059)
  t338 = extract<31:24>(v2059)
  t339 = extract<23:16>(v2059)
  t340 = extract<15:8>(v2059)
  t341 = extract<63:56>(v2049)
  t342 = extract<55:48>(v2049)
  t343 = extract<47:40>(v2049)
  t344 = extract<39:32>(v2049)
  t345 = extract<31:24>(v2049)
  t346 = extract<23:16>(v2049)
  t347 = extract<15:8>(v2049)
  t348 = extract<63:56>(v3823)
  t349 = extract<55:48>(v3823)
  t350 = extract<47:40>(v3823)
  t351 = extract<39:32>(v3823)
  t352 = extract<31:24>(v3823)
  t353 = extract<23:16>(v3823)
  t354 = extract<15:8>(v3823)
  t355 = extract<63:56>(v3914)
  t356 = extract<55:48>(v3914)
  t357 = extract<47:40>(v3914)
  t358 = extract<39:32>(v3914)
  t359 = extract<31:24>(v3914)
  t360 = extract<23:16>(v3914)
  t361 = extract<15:8>(v3914)
  t362 = extract<63:56>(v3940)
  t363 = extract<55:48>(v3940)
  t364 = extract<47:40>(v3940)
  t365 = extract<39:32>(v3940)
  t366 = extract<31:24>(v3940)
  t367 = extract<23:16>(v3940)
  t368 = extract<15:8>(v3940)
  t369 = extract<63:56>(v3953)
  t370 = extract<55:48>(v3953)
  t371 = extract<47:40>(v3953)
  t372 = extract<39:32>(v3953)
  t373 = extract<31:24>(v3953)
  t374 = extract<23:16>(v3953)
  t375 = extract<15:8>(v3953)
  t376 = (extract<31:0>(v3855) & 0x1)
  t377 = extract<63:56>(v3984)
  t378 = extract<55:48>(v3984)
  t379 = extract<47:40>(v3984)
  t380 = extract<39:32>(v3984)
  t381 = extract<31:24>(v3983)
  t382 = extract<23:16>(v3983)
  t383 = extract<15:8>(v3983)
  t384 = extract<63:56>(v4072)
  t385 = extract<55:48>(v4072)
  t386 = extract<47:40>(v4072)
  t387 = extract<39:32>(v4072)
  t388 = extract<31:24>(v4072)
  t389 = extract<23:16>(v4072)
  t390 = extract<15:8>(v4072)
  t391 = extract<63:56>(v4135)
  t392 = extract<55:48>(v4135)
  t393 = extract<47:40>(v4135)
  t394 = extract<39:32>(v4135)
  t395 = extract<31:24>(v4135)
  t396 = extract<23:16>(v4135)
  t397 = extract<15:8>(v4135)
  t398 = (v4865 - v4872)
  t399 = (((v4803 == 1) ? 0x1 : 0x0) & 0x1)
  t400 = zext<?>(v4933)
  t401 = (extract<31:0>(v4891) & v4934)
  t402 = extract<63:56>(v4938)
  t403 = extract<55:48>(v4938)
  t404 = extract<47:40>(v4938)
  t405 = extract<39:32>(v4938)
  t406 = extract<31:24>(v4937)
  t407 = extract<23:16>(v4937)
  t408 = extract<15:8>(v4937)
  t409 = extract<63:56>(v5291)
  t410 = extract<55:48>(v5291)
  t411 = extract<47:40>(v5291)
  t412 = extract<39:32>(v5291)
  t413 = extract<31:24>(v5291)
  t414 = extract<23:16>(v5291)
  t415 = extract<15:8>(v5291)
  t416 = extract<63:56>(v5793)
  t417 = extract<55:48>(v5793)
  t418 = extract<47:40>(v5793)
  t419 = extract<39:32>(v5793)
  t420 = extract<31:24>(v5793)
  t421 = extract<23:16>(v5793)
  t422 = extract<15:8>(v5793)
  t423 = extract<63:56>(v5865)
  t424 = extract<55:48>(v5865)
  t425 = extract<47:40>(v5865)
  t426 = extract<39:32>(v5865)
  t427 = extract<31:24>(v5865)
  t428 = extract<23:16>(v5865)
  t429 = extract<15:8>(v5865)
  t430 = (extract<31:0>(v5921) & extract<31:0>(v5919))
  t431 = extract<63:56>(v5931)
  t432 = extract<55:48>(v5931)
  t433 = extract<47:40>(v5931)
  t434 = extract<39:32>(v5931)
  t435 = extract<31:24>(v5931)
  t436 = extract<23:16>(v5931)
  t437 = extract<15:8>(v5931)
  t438 = extract<63:56>((v4938 | v5949))
  t439 = extract<55:48>((v4938 | v5949))
  t440 = extract<47:40>((v4938 | v5949))
  t441 = extract<39:32>((v4938 | v5949))
  t442 = extract<31:24>((v4938 | v5949))
  t443 = extract<23:16>((v4938 | v5949))
  t444 = extract<15:8>((v4938 | v5949))
  t445 = extract<63:56>(v5969)
  t446 = extract<55:48>(v5969)
  t447 = extract<47:40>(v5969)
  t448 = extract<39:32>(v5969)
  t449 = extract<31:24>(v5969)
  t450 = extract<23:16>(v5969)
  t451 = extract<15:8>(v5969)
  t452 = extract<63:56>(v5987)
  t453 = extract<55:48>(v5987)
  t454 = extract<47:40>(v5987)
  t455 = extract<39:32>(v5987)
  t456 = extract<31:24>(v5987)
  t457 = extract<23:16>(v5987)
  t458 = extract<15:8>(v5987)
  t459 = extract<63:56>(v6002)
  t460 = extract<55:48>(v6002)
  t461 = extract<47:40>(v6002)
  t462 = extract<39:32>(v6002)
  t463 = extract<31:24>(v6002)
  t464 = extract<23:16>(v6002)
  t465 = extract<15:8>(v6002)
  t466 = extract<31:0>(v3519)
  t467 = (v6023 & 0x1ffffff)
  t468 = (v6034 & 0xaa3061)
  t469 = (v6037 + v6037)
  t470 = extract<31:0>((0x1aa3061 + v3519))
  t471 = (v6054 & 0x1ffffff)
  t472 = -(v6045)
  t473 = extract<31:0>((v6066 + v3519))
  t474 = (v6074 + 0x1aa3061)
  t475 = (v6077 & 0x1ffffff)
  t476 = extract<31:0>(v6096)
  t477 = (v6103 & 0x1ffffff)
  t478 = (extract<31:0>(v6116) & 0x16fa17b)
  t479 = (v6086 - v6057)
  t480 = (v6057 - v6026)
  t481 = ((extract<31:0>(v6096) + 0xb7d0bd) + zext<?>(v6150))
  t482 = (v6156 - v6123)
  t483 = (v6167 - extract<31:0>(v6146))
  t484 = (v6176 & 0x1ffffff)
  t485 = (v6156 & 0x1ffffff)
  t486 = (extract<31:0>(v6226) & 0x2a3a)
  t487 = (v6123 + extract<31:0>(v6146))
  t488 = -(v6241)
  t489 = (v6250 & 0x1ffffff)
  t490 = (extract<31:0>(v6273) & extract<31:0>(v6146))
  t491 = (v6201 - v6209)
  t492 = (extract<31:0>(v6298) | v6275)
  t493 = (v6300 | v6233)
  t494 = (v6209 - v6106)
  t495 = (extract<31:0>(v6324) - v6308)
  t496 = (v6332 + 0x151d)
  t497 = extract<63:56>(v6374)
  t498 = extract<55:48>(v6374)
  t499 = extract<47:40>(v6374)
  t500 = extract<39:32>(v6374)
  t501 = extract<31:24>(v6374)
  t502 = extract<23:16>(v6374)
  t503 = extract<15:8>(v6374)
  t504 = extract<63:56>(v6497)
  t505 = extract<55:48>(v6497)
  t506 = extract<47:40>(v6497)
  t507 = extract<39:32>(v6497)
  t508 = extract<31:24>(v6497)
  t509 = extract<23:16>(v6497)
  t510 = extract<15:8>(v6497)
  t511 = extract<63:56>(v6512)
  t512 = extract<55:48>(v6512)
  t513 = extract<47:40>(v6512)
  t514 = extract<39:32>(v6512)
  t515 = extract<31:24>(v6512)
  t516 = extract<23:16>(v6512)
  t517 = extract<15:8>(v6512)
  t518 = extract<63:56>(v6752)
  t519 = extract<55:48>(v6752)
  t520 = extract<47:40>(v6752)
  t521 = extract<39:32>(v6752)
  t522 = extract<31:24>(v6752)
  t523 = extract<23:16>(v6752)
  t524 = extract<15:8>(v6752)
  t525 = extract<63:56>(v6854)
  t526 = extract<55:48>(v6854)
  t527 = extract<47:40>(v6854)
  t528 = extract<39:32>(v6854)
  t529 = extract<31:24>(v6854)
  t530 = extract<23:16>(v6854)
  t531 = extract<15:8>(v6854)
  t532 = extract<63:56>(v6844)
  t533 = extract<55:48>(v6844)
  t534 = extract<47:40>(v6844)
  t535 = extract<39:32>(v6844)
  t536 = extract<31:24>(v6844)
  t537 = extract<23:16>(v6844)
  t538 = extract<15:8>(v6844)
  t539 = extract<63:56>(v6894)
  t540 = extract<55:48>(v6894)
  t541 = extract<47:40>(v6894)
  t542 = extract<39:32>(v6894)
  t543 = extract<31:24>(v6894)
  t544 = extract<23:16>(v6894)
  t545 = extract<15:8>(v6894)
  t546 = extract<63:56>(v6925)
  t547 = extract<55:48>(v6925)
  t548 = extract<47:40>(v6925)
  t549 = extract<39:32>(v6925)
  t550 = extract<31:24>(v6925)
  t551 = extract<23:16>(v6925)
  t552 = extract<15:8>(v6925)
  t553 = extract<63:56>(v7040)
  t554 = extract<55:48>(v7040)
  t555 = extract<47:40>(v7040)
  t556 = extract<39:32>(v7040)
  t557 = extract<31:24>(v7040)
  t558 = extract<23:16>(v7040)
  t559 = extract<15:8>(v7040)
  t560 = extract<63:56>(v7103)
  t561 = extract<55:48>(v7103)
  t562 = extract<47:40>(v7103)
  t563 = extract<39:32>(v7103)
  t564 = extract<31:24>(v7103)
  t565 = extract<23:16>(v7103)
  t566 = extract<15:8>(v7103)
  t567 = extract<63:56>(v7271)
  t568 = extract<55:48>(v7271)
  t569 = extract<47:40>(v7271)
  t570 = extract<39:32>(v7271)
  t571 = extract<31:24>(v7271)
  t572 = extract<23:16>(v7271)
  t573 = extract<15:8>(v7271)
  t574 = extract<63:56>(v7303)
  t575 = extract<55:48>(v7303)
  t576 = extract<47:40>(v7303)
  t577 = extract<39:32>(v7303)
  t578 = extract<31:24>(v7303)
  t579 = extract<23:16>(v7303)
  t580 = extract<15:8>(v7303)
  t581 = extract<63:56>(v7301)
  t582 = extract<55:48>(v7301)
  t583 = extract<47:40>(v7301)
  t584 = extract<39:32>(v7301)
  t585 = extract<31:24>(v7301)
  t586 = extract<23:16>(v7301)
  t587 = extract<15:8>(v7301)
  t588 = extract<7:0>(v7522)
  t589 = (0x2 * extract<7:0>(v7522))
  t590 = (0x3 * extract<7:0>(v7522))
  t591 = (0x4 * extract<7:0>(v7522))
  t592 = (0x5 * extract<7:0>(v7522))
  t593 = (0x6 * extract<7:0>(v7522))
  t594 = (0x7 * extract<7:0>(v7522))
  t595 = (0x8 * extract<7:0>(v7522))
  t596 = (0x9 * extract<7:0>(v7522))
  t597 = (0xa * extract<7:0>(v7522))
  t598 = (0xb * extract<7:0>(v7522))
  t599 = (0xc * extract<7:0>(v7522))
  t600 = (0xd * extract<7:0>(v7522))
  t601 = (0xe * extract<7:0>(v7522))
  t602 = (0xf * extract<7:0>(v7522))
  t603 = (0x10 * extract<7:0>(v7522))
  t604 = (0x11 * extract<7:0>(v7522))
  t605 = (0x12 * extract<7:0>(v7522))
  t606 = (0x13 * extract<7:0>(v7522))
  t607 = (0x14 * extract<7:0>(v7522))
  t608 = (0x15 * extract<7:0>(v7522))
  t609 = (0x16 * extract<7:0>(v7522))
  t610 = (0x17 * extract<7:0>(v7522))
  t611 = (0x18 * extract<7:0>(v7522))
  t612 = (0x19 * extract<7:0>(v7522))
  t613 = (0x1a * extract<7:0>(v7522))
  t614 = (0x1b * extract<7:0>(v7522))
  t615 = (0x1c * extract<7:0>(v7522))
  t616 = (0x1d * extract<7:0>(v7522))
  t617 = (0x1e * extract<7:0>(v7522))
  t618 = (0x1f * extract<7:0>(v7522))
  t619 = (0x20 * extract<7:0>(v7522))
  t620 = (0x21 * extract<7:0>(v7522))
  t621 = (0x22 * extract<7:0>(v7522))
  t622 = (0x23 * extract<7:0>(v7522))
  t623 = (0x24 * extract<7:0>(v7522))
  t624 = (0x25 * extract<7:0>(v7522))
  t625 = (0x26 * extract<7:0>(v7522))
  t626 = (0x27 * extract<7:0>(v7522))
  t627 = (0x28 * extract<7:0>(v7522))
  t628 = (0x29 * extract<7:0>(v7522))
  t629 = (0x2a * extract<7:0>(v7522))
  t630 = (0x2b * extract<7:0>(v7522))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141caea81: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142231004: mov rbp, rsp
    rbp = v2796;

    // 0x14223100e: mov rcx, r12
    rcx = v2673;

    // 0x142231011: mov r12, qword ptr [r12 + 0xa8]
    r12 = v2315;

    // 0x14223101f: mov rdi, qword ptr [rcx + 0x1a8]
    rdi = v2757;

    // 0x142231026: mov r11, rcx
    r11 = v2818;

    // 0x142231044: mov r9, r12
    r9 = v2820;

    // 0x14223106c: imul r15, r10
    r15 = v2904;

    // 0x1422310c7: mov r14, qword ptr [r11 + 0xc0]
    r14 = v2390;

    // 0x1422310ec: mov rax, rdi
    rax = v2824;

    // 0x142231109: mov rsi, r13
    rsi = v2862;

    // 0x14223110f: mov rdi, r11
    rdi = v3059;

    // 0x142231120: imul rdi, r8
    rdi = v3069;

    // 0x142231135: mov r13, rax
    r13 = v3028;

    // 0x142231157: imul rcx, r10
    rcx = v2978;

    // 0x14223115b: mov r15, r11
    r15 = v3059;

    // 0x142231168: imul r15, r8
    r15 = v3182;

    // 0x14223116c: imul rdx, r10
    rdx = v3047;

    // 0x142231176: mov rdi, r11
    rdi = v3225;

    // 0x142231179: imul rdi, r8
    rdi = v3233;

    // 0x142231180: mov rcx, rsi
    rcx = v3239;

    // 0x1422311b9: imul rdx, rsi
    rdx = v3303;

    // 0x142231210: mov rax, qword ptr [rbp - 8]
    rax = v2885;

    // 0x142231217: imul rcx, rsi
    rcx = v3437;

    // 0x14223122f: mov rcx, r14
    rcx = v2995;

    // 0x14223124c: mov r10, qword ptr [rbp - 0x98]
    r10 = v2818;

    // 0x142231253: mov r13, qword ptr [r10 + 0x50]
    r13 = v2054;

    // 0x142231261: mov rdi, r13
    rdi = v3519;

    // 0x142231264: xor rdi, rdx
    rdi = t1;

    // 0x142231267: imul rdi, rdx
    rdi = t2;

    // 0x14223126b: mov rcx, rdi
    rcx = v3532;

    // 0x14223126e: shr rcx, 0x3c
    rcx = t3;

    // 0x142231272: mov rax, rdi
    rax = v3532;

    // 0x142231275: shr rax, 0x20
    rax = t4;

    // 0x142231279: shr rax, cl
    rax = t5;

    // 0x142231286: mov r14, r13
    r14 = v3519;

    // 0x142231289: xor r14, r12
    r14 = t6;

    // 0x14223128c: imul r14, r12
    r14 = t7;

    // 0x142231290: mov rcx, r14
    rcx = v3572;

    // 0x142231293: shr rcx, 0x3c
    rcx = t8;

    // 0x142231297: mov r9, r14
    r9 = v3572;

    // 0x14223129a: shr r9, 0x20
    r9 = t9;

    // 0x14223129e: shr r9, cl
    r9 = t10;

    // 0x1422312a1: xor rax, rdi
    rax = t11;

    // 0x1422312a4: imul rax, rdx
    rax = t12;

    // 0x1422312a8: xor r9, r14
    r9 = t13;

    // 0x1422312ab: imul r9, r12
    r9 = t14;

    // 0x1422312af: xor r9, rax
    r9 = t15;

    // 0x1422312bc: xor rdx, r9
    rdx = t16;

    // 0x1422312c9: mov r9, r13
    r9 = v3519;

    // 0x1422312cc: xor r9, rdi
    r9 = t17;

    // 0x1422312cf: imul r9, rdi
    r9 = t18;

    // 0x1422312d3: mov rcx, r9
    rcx = v3650;

    // 0x1422312d6: shr rcx, 0x3c
    rcx = t19;

    // 0x1422312da: mov r14, r9
    r14 = v3650;

    // 0x1422312dd: shr r14, 0x20
    r14 = t20;

    // 0x1422312e1: shr r14, cl
    r14 = t21;

    // 0x1422312e4: xor r14, r9
    r14 = t22;

    // 0x1422312e7: imul r14, rdi
    r14 = t23;

    // 0x1422312fb: xor r14, rax
    r14 = t24;

    // 0x14223130a: xor rdi, r14
    rdi = t25;

    // 0x14223130d: sete cl
    rcx = t26;

    // 0x14223131e: mov r14, r13
    r14 = v3519;

    // 0x142231321: xor r14, r9
    r14 = t27;

    // 0x142231324: imul r14, r9
    r14 = t28;

    // 0x142231328: mov rcx, r14
    rcx = v3767;

    // 0x14223132b: shr rcx, 0x3c
    rcx = t29;

    // 0x14223132f: mov r12, r14
    r12 = v3767;

    // 0x142231332: shr r12, 0x20
    r12 = t30;

    // 0x142231336: shr r12, cl
    r12 = t31;

    // 0x142231339: xor r12, r14
    r12 = t32;

    // 0x14223133c: imul r12, r9
    r12 = t33;

    // 0x142231340: xor r12, rax
    r12 = t34;

    // 0x14223134d: xor rax, r12
    rax = t35;

    // 0x142231350: or rax, rdx
    rax = t36;

    // 0x14223135a: or rdi, rax
    rdi = t37;

    // 0x14223135d: setne r14b
    r14 = t38;

    // 0x142231361: mov rax, qword ptr [r10 + 0xf0]
    rax = v2406;

    // 0x142231372: mov rdi, rax
    rdi = v3857;

    // 0x142231375: mov r9, rax
    r9 = v3857;

    // 0x142231378: xor rdi, rdx
    rdi = v3859;

    // 0x14223137f: mov rcx, rdi
    rcx = v3872;

    // 0x142231386: mov rax, rdi
    rax = v3872;

    // 0x142231390: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x14223139a: mov rcx, qword ptr [r10 + 8]
    rcx = v2048;

    // 0x1422313ad: mov rcx, qword ptr [r10 + 0x158]
    rcx = v2059;

    // 0x1422313bb: mov rcx, qword ptr [r10 + 0x170]
    rcx = v2049;

    // 0x1422313c9: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3146;

    // 0x1422313d0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3077;

    // 0x1422313d4: mov r8, qword ptr [rbp - 0x38]
    r8 = v3107;

    // 0x1422313dc: and r14d, dword ptr [rbp - 0x10]
    r14 = t39;

    // 0x1422313f1: mov rdi, r9
    rdi = v3863;

    // 0x1422313f4: mov rbx, r9
    rbx = v3863;

    // 0x1422313f7: xor rdi, rdx
    rdi = v4002;

    // 0x1422313fe: mov rcx, rdi
    rcx = v4015;

    // 0x142231405: mov r9, rdi
    r9 = v4015;

    // 0x142231420: mov rdi, r14
    rdi = v3984;

    // 0x142231427: mov rdx, r14
    rdx = v3984;

    // 0x14223142a: imul rdx, rcx
    rdx = t40;

    // 0x142231435: mov r14, qword ptr [rbp - 0x28]
    r14 = v3131;

    // 0x142231439: mov r10, qword ptr [rbp - 0x40]
    r10 = v2957;

    // 0x142231456: imul rdx, rdi
    rdx = t41;

    // 0x142231464: add rcx, rdx
    rcx = t42;

    // 0x142231467: imul rcx, r14
    rcx = v4127;

    // 0x142231495: mov r14, rbx
    r14 = v4006;

    // 0x142231498: xor r14, r9
    r14 = v4186;

    // 0x14223149f: mov rcx, r14
    rcx = v4197;

    // 0x1422314a6: mov r12, r14
    r12 = v4197;

    // 0x1422314e6: mov r14, rbx
    r14 = v4006;

    // 0x1422314f0: xor r14, r9
    r14 = v4282;

    // 0x1422314f7: mov rcx, r14
    rcx = v4304;

    // 0x1422314fe: mov r12, r14
    r12 = v4304;

    // 0x142231508: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3007;

    // 0x14223150c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3190;

    // 0x142231514: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3326;

    // 0x142231518: mov rsi, qword ptr [rbp - 8]
    rsi = v3459;

    // 0x14223154a: mov r8, rdi
    r8 = v4425;

    // 0x142231557: mov rdi, rbx
    rdi = v4006;

    // 0x14223155a: xor rdi, rsi
    rdi = v4429;

    // 0x142231561: mov rcx, rdi
    rcx = v4440;

    // 0x142231568: mov r9, rdi
    r9 = v4440;

    // 0x142231579: mov r11, r8
    r11 = v4471;

    // 0x142231591: mov r8, r13
    r8 = v3519;

    // 0x142231594: xor r8, rsi
    r8 = t43;

    // 0x142231597: imul r8, rsi
    r8 = t44;

    // 0x14223159b: mov rcx, r8
    rcx = v4513;

    // 0x14223159e: shr rcx, 0x3c
    rcx = t45;

    // 0x1422315a2: mov rdi, r8
    rdi = v4513;

    // 0x1422315a5: shr rdi, 0x20
    rdi = t46;

    // 0x1422315a9: shr rdi, cl
    rdi = t47;

    // 0x1422315af: mov rbx, r9
    rbx = v4542;

    // 0x1422315b6: xor rdi, r8
    rdi = t48;

    // 0x1422315b9: imul rdi, rsi
    rdi = t49;

    // 0x1422315c7: mov r8, r13
    r8 = v3519;

    // 0x1422315ca: xor r8, rsi
    r8 = t50;

    // 0x1422315cd: imul r8, rsi
    r8 = t51;

    // 0x1422315d1: mov rcx, r8
    rcx = v4584;

    // 0x1422315d4: shr rcx, 0x3c
    rcx = t52;

    // 0x1422315d8: mov rax, r8
    rax = v4584;

    // 0x1422315db: shr rax, 0x20
    rax = t53;

    // 0x1422315df: shr rax, cl
    rax = t54;

    // 0x1422315e2: xor rax, r8
    rax = t55;

    // 0x1422315e5: imul rax, rsi
    rax = t56;

    // 0x1422315e9: xor rdi, rax
    rdi = t57;

    // 0x1422315f6: xor rsi, rdi
    rsi = t58;

    // 0x142231603: mov r8, r13
    r8 = v3519;

    // 0x142231606: xor r8, rdi
    r8 = t59;

    // 0x142231609: imul r8, rdi
    r8 = t60;

    // 0x14223160d: mov rcx, r8
    rcx = v4651;

    // 0x142231610: shr rcx, 0x3c
    rcx = t61;

    // 0x142231614: mov r9, r8
    r9 = v4651;

    // 0x142231617: shr r9, 0x20
    r9 = t62;

    // 0x14223161b: shr r9, cl
    r9 = t63;

    // 0x14223161e: xor r9, r8
    r9 = t64;

    // 0x142231621: imul r9, rdi
    r9 = t65;

    // 0x142231625: xor r9, rax
    r9 = t66;

    // 0x142231632: xor rcx, r9
    rcx = t67;

    // 0x142231635: sub rdx, qword ptr [rbp - 0x10]
    rdx = t68;

    // 0x142231646: add r8, rdx
    r8 = t69;

    // 0x142231651: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3131;

    // 0x142231657: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3266;

    // 0x14223165e: sub rdx, r8
    rdx = v4707;

    // 0x14223166b: add r9, rdx
    r9 = t70;

    // 0x142231676: imul r9, r8
    r9 = v4771;

    // 0x14223167a: mov r10, r9
    r10 = v4792;

    // 0x14223167d: or rcx, rsi
    rcx = t71;

    // 0x142231680: sete bl
    rbx = t72;

    // 0x142231683: and bl, dil
    rbx = t73;

    // 0x142231690: mov r8, r13
    r8 = v3519;

    // 0x142231693: xor r8, rsi
    r8 = t74;

    // 0x142231696: imul r8, rsi
    r8 = t75;

    // 0x14223169a: mov rcx, r8
    rcx = v4825;

    // 0x14223169d: shr rcx, 0x3c
    rcx = t76;

    // 0x1422316a1: mov r11, r8
    r11 = v4825;

    // 0x1422316a4: shr r11, 0x20
    r11 = t77;

    // 0x1422316a8: shr r11, cl
    r11 = t78;

    // 0x1422316ab: xor r11, r8
    r11 = t79;

    // 0x1422316ae: imul r11, rsi
    r11 = t80;

    // 0x1422316b2: xor r11, rax
    r11 = t81;

    // 0x1422316c4: sete sil
    rsi = t82;

    // 0x1422316c8: mov rdi, rsi
    rdi = v4889;

    // 0x1422316d5: mov r8, r13
    r8 = v3519;

    // 0x1422316d8: xor r8, rsi
    r8 = t83;

    // 0x1422316db: imul r8, rsi
    r8 = t84;

    // 0x1422316df: mov rcx, r8
    rcx = v4904;

    // 0x1422316e2: shr rcx, 0x3c
    rcx = t85;

    // 0x1422316e6: mov r11, r8
    r11 = v4904;

    // 0x1422316e9: shr r11, 0x20
    r11 = t86;

    // 0x1422316ed: shr r11, cl
    r11 = t87;

    // 0x1422316f0: movzx ecx, bl
    rcx = t88;

    // 0x1422316f3: and edi, ecx
    rdi = t89;

    // 0x1422316f5: mov r9, rdi
    r9 = v4938;

    // 0x1422316fc: xor r11, r8
    r11 = t90;

    // 0x1422316ff: imul r11, rsi
    r11 = t91;

    // 0x142231703: xor r11, rax
    r11 = t92;

    // 0x142231706: add r11, rdx
    r11 = t93;

    // 0x142231709: sub r11, r10
    r11 = t94;

    // 0x142231716: add r15, r11
    r15 = t95;

    // 0x142231723: mov rax, qword ptr [rbp - 0x90]
    rax = v3940;

    // 0x14223172a: mov r11, rax
    r11 = v5004;

    // 0x14223172d: xor r11, rsi
    r11 = t96;

    // 0x142231730: imul r11, rsi
    r11 = t97;

    // 0x142231734: mov rcx, r11
    rcx = v5015;

    // 0x142231737: shr rcx, 0x3c
    rcx = t98;

    // 0x14223173b: mov r8, r11
    r8 = v5015;

    // 0x14223173e: shr r8, 0x20
    r8 = t99;

    // 0x142231742: shr r8, cl
    r8 = t100;

    // 0x14223174f: mov r14, rax
    r14 = v5004;

    // 0x142231752: mov rdi, rax
    rdi = v5004;

    // 0x142231755: xor r14, rbx
    r14 = t101;

    // 0x142231758: imul r14, rbx
    r14 = t102;

    // 0x14223175c: mov rcx, r14
    rcx = v5057;

    // 0x14223175f: shr rcx, 0x3c
    rcx = t103;

    // 0x142231763: mov rax, r14
    rax = v5057;

    // 0x142231766: shr rax, 0x20
    rax = t104;

    // 0x14223176a: shr rax, cl
    rax = t105;

    // 0x14223176d: xor r8, r11
    r8 = t106;

    // 0x142231770: imul r8, rsi
    r8 = t107;

    // 0x142231774: xor rax, r14
    rax = t108;

    // 0x142231777: imul rax, rbx
    rax = t109;

    // 0x14223177b: xor r8, rax
    r8 = t110;

    // 0x142231788: xor rsi, r8
    rsi = t111;

    // 0x142231795: mov r11, rdi
    r11 = v5048;

    // 0x142231798: xor r11, r8
    r11 = t112;

    // 0x14223179b: imul r11, r8
    r11 = t113;

    // 0x14223179f: mov rcx, r11
    rcx = v5135;

    // 0x1422317a2: shr rcx, 0x3c
    rcx = t114;

    // 0x1422317a6: mov rbx, r11
    rbx = v5135;

    // 0x1422317a9: shr rbx, 0x20
    rbx = t115;

    // 0x1422317ad: shr rbx, cl
    rbx = t116;

    // 0x1422317b0: xor rbx, r11
    rbx = t117;

    // 0x1422317b3: imul rbx, r8
    rbx = t118;

    // 0x1422317b7: xor rbx, rax
    rbx = t119;

    // 0x1422317c4: xor r8, rbx
    r8 = t120;

    // 0x1422317d1: mov rbx, rdi
    rbx = v5048;

    // 0x1422317d4: xor rbx, r11
    rbx = t121;

    // 0x1422317d7: imul rbx, r11
    rbx = t122;

    // 0x1422317db: mov rcx, rbx
    rcx = v5202;

    // 0x1422317de: shr rcx, 0x3c
    rcx = t123;

    // 0x1422317e2: mov r14, rbx
    r14 = v5202;

    // 0x1422317e5: shr r14, 0x20
    r14 = t124;

    // 0x1422317e9: shr r14, cl
    r14 = t125;

    // 0x1422317ec: or r8, rsi
    r8 = t126;

    // 0x1422317ef: xor r14, rbx
    r14 = t127;

    // 0x1422317f2: imul r14, r11
    r14 = t128;

    // 0x1422317f6: xor r14, rax
    r14 = t129;

    // 0x142231803: xor rax, r14
    rax = t130;

    // 0x142231806: imul r15, r9
    r15 = t131;

    // 0x14223180d: or rax, r8
    rax = t132;

    // 0x142231817: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3705;

    // 0x14223181b: mov r8, qword ptr [rcx + rax]
    r8 = v4333;

    // 0x14223181f: setne r9b
    r9 = t133;

    // 0x142231823: lea rcx, [r10 + r15]
    rcx = t134;

    // 0x14223182e: mov rax, rdx
    rax = v4761;

    // 0x142231831: sub rax, rcx
    rax = t135;

    // 0x14223183e: add rsi, rax
    rsi = t136;

    // 0x14223184b: mov r11, r8
    r11 = v5287;

    // 0x142231855: mov rcx, r11
    rcx = v5335;

    // 0x14223185c: mov rax, r11
    rax = v5335;

    // 0x142231870: mov r12, r8
    r12 = v5287;

    // 0x14223187a: mov rcx, r12
    rcx = v5375;

    // 0x142231881: mov r14, r12
    r14 = v5375;

    // 0x1422318b3: mov rbx, r8
    rbx = v5287;

    // 0x1422318bd: mov rcx, rbx
    rcx = v5453;

    // 0x1422318c4: mov r14, rbx
    r14 = v5453;

    // 0x1422318e5: mov r12, qword ptr [rbp - 0x58]
    r12 = v3362;

    // 0x142231904: mov r11, r8
    r11 = v5287;

    // 0x14223190e: mov rcx, r11
    rcx = v5553;

    // 0x142231915: mov r14, r11
    r14 = v5553;

    // 0x14223194f: mov rcx, r8
    rcx = v5635;

    // 0x142231956: mov r14, r8
    r14 = v5635;

    // 0x142231970: add rdx, r14
    rdx = t137;

    // 0x142231973: sub rdx, r10
    rdx = t138;

    // 0x142231976: sub rdx, r15
    rdx = t139;

    // 0x142231979: sub rdx, rsi
    rdx = v5707;

    // 0x142231986: add rax, rdx
    rax = t140;

    // 0x142231989: mov r15, qword ptr [rbp - 0x88]
    r15 = v3901;

    // 0x142231990: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4072;

    // 0x142231997: add rcx, r15
    rcx = t141;

    // 0x14223199a: add rcx, qword ptr [rbp - 0x10]
    rcx = t142;

    // 0x14223199e: add rcx, qword ptr [rbp - 0x40]
    rcx = v5745;

    // 0x1422319a2: add rcx, qword ptr [rbp - 0xb8]
    rcx = t143;

    // 0x1422319a9: add rcx, rsi
    rcx = v5761;

    // 0x1422319ac: mov rdx, rcx
    rdx = v5769;

    // 0x1422319b9: add rcx, rdx
    rcx = t144;

    // 0x1422319c0: add rcx, rax
    rcx = v5781;

    // 0x1422319c7: mov rax, qword ptr [rbp - 0x28]
    rax = v3131;

    // 0x1422319cf: mov rcx, rax
    rcx = v5821;

    // 0x1422319d2: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3914;

    // 0x1422319d6: mov rax, rdx
    rax = v5831;

    // 0x1422319d9: and rax, 0xffffffffffffff00
    rax = t145;

    // 0x1422319e2: or rcx, rax
    rcx = t146;

    // 0x1422319ef: imul rax, rcx
    rax = t147;

    // 0x1422319f3: mov rsi, rax
    rsi = v5853;

    // 0x142231a00: imul r11, rcx
    r11 = t148;

    // 0x142231a04: add rdx, r11
    rdx = t149;

    // 0x142231a16: or rax, qword ptr [rbp - 0x18]
    rax = v4091;

    // 0x142231a21: sete cl
    rcx = t150;

    // 0x142231a24: mov r9, qword ptr [rbp - 0x80]
    r9 = v3743;

    // 0x142231a28: and r9d, ecx
    r9 = t151;

    // 0x142231a2b: or r9, rax
    r9 = t152;

    // 0x142231a32: mov rax, qword ptr [rbp - 0x48]
    rax = v4779;

    // 0x142231a3a: mov rax, r9
    rax = v5931;

    // 0x142231a3d: or rax, qword ptr [rbp - 0x30]
    rax = v5967;

    // 0x142231a45: imul rax, rdx
    rax = t153;

    // 0x142231a4d: add rsi, rax
    rsi = t154;

    // 0x142231a59: mov r12d, r13d
    r12 = t155;

    // 0x142231a5c: and r12d, edx
    r12 = t156;

    // 0x142231a5f: mov eax, r13d
    rax = t157;

    // 0x142231a62: and eax, 0xaa3061
    rax = t158;

    // 0x142231a67: add eax, eax
    rax = t159;

    // 0x142231a69: lea r8d, [r13 + 0x1aa3061]
    r8 = t160;

    // 0x142231a70: and r8d, edx
    r8 = t161;

    // 0x142231a73: neg eax
    rax = t162;

    // 0x142231a75: lea esi, [rax + r13]
    rsi = t163;

    // 0x142231a79: add esi, 0x1aa3061
    rsi = t164;

    // 0x142231a7f: and esi, edx
    rsi = t165;

    // 0x142231a81: mov rax, r13
    rax = v3519;

    // 0x142231a84: shr rax, 0x19
    rax = t166;

    // 0x142231a88: mov ecx, eax
    rcx = t167;

    // 0x142231a8a: and ecx, edx
    rcx = t168;

    // 0x142231a8c: mov rdi, r13
    rdi = v3519;

    // 0x142231a8f: shr rdi, 0x18
    rdi = t169;

    // 0x142231a93: and edi, 0x16fa17b
    rdi = t170;

    // 0x142231a9f: seta r10b
    r10 = t171;

    // 0x142231aa6: adc eax, 0xb7d0bd
    rax = t172;

    // 0x142231aab: mov r8d, eax
    r8 = t172;

    // 0x142231aae: sub r8d, edi
    r8 = t173;

    // 0x142231ab1: sub r8d, r10d
    r8 = t174;

    // 0x142231ab4: mov r12d, r8d
    r12 = t174;

    // 0x142231ab7: shl r8, 0x19
    r8 = t175;

    // 0x142231abb: or rsi, r8
    rsi = t176;

    // 0x142231abe: and r12d, edx
    r12 = t177;

    // 0x142231ac1: and eax, edx
    rax = t178;

    // 0x142231ac3: mov rdx, r13
    rdx = v3519;

    // 0x142231ac6: shr rdx, 0x32
    rdx = t179;

    // 0x142231aca: shr r13, 0x31
    r13 = t180;

    // 0x142231ace: and r13d, 0x2a3a
    r13 = t181;

    // 0x142231ad5: add edi, r10d
    rdi = t182;

    // 0x142231ad8: neg edi
    rdi = t183;

    // 0x142231ae3: sete r8b
    r8 = t184;

    // 0x142231ae7: and r8d, r10d
    r8 = t185;

    // 0x142231aef: seta dil
    rdi = t186;

    // 0x142231af3: or edi, r8d
    rdi = t187;

    // 0x142231af6: or edi, r13d
    rdi = t188;

    // 0x142231afb: adc dx, 0
    rdx = t189;

    // 0x142231aff: sub edx, edi
    rdx = t190;

    // 0x142231b0b: and rax, rsi
    rax = t191;

    // 0x142231b0e: add rax, r11
    rax = t192;

    // 0x142231b11: add edx, 0x151d
    rdx = t193;

    // 0x142231b17: shl rdx, 0x32
    rdx = t194;

    // 0x142231b1b: add rax, rdx
    rax = t195;

    // 0x142231b22: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4260;

    // 0x142231b29: or rcx, qword ptr [rbp - 0xf0]
    rcx = v6393;

    // 0x142231b30: mov rax, qword ptr [rbp - 0xd0]
    rax = v4173;

    // 0x142231b68: mov rax, qword ptr [rbp - 0x38]
    rax = v3984;

    // 0x142231b6c: imul rdx, rax
    rdx = t196;

    // 0x142231b70: mov rcx, rdx
    rcx = v6453;

    // 0x142231b73: sub rcx, r15
    rcx = t197;

    // 0x142231b80: add r8, rcx
    r8 = t198;

    // 0x142231b83: mov r10, qword ptr [rbp - 0x18]
    r10 = v4091;

    // 0x142231b87: imul r8, r10
    r8 = v6469;

    // 0x142231b8b: imul r12, rax
    r12 = t199;

    // 0x142231b99: add rsi, r12
    rsi = t200;

    // 0x142231b9c: imul rsi, r10
    rsi = v6489;

    // 0x142231ba4: mov rdi, qword ptr [rbp - 0x20]
    rdi = t201;

    // 0x142231ba8: mov r10, qword ptr [rbp - 0x80]
    r10 = v5931;

    // 0x142231bac: or r10, rdi
    r10 = t202;

    // 0x142231baf: sub rdx, r8
    rdx = t203;

    // 0x142231bb2: add r9, rdx
    r9 = t204;

    // 0x142231bb5: mov rax, qword ptr [rbp - 0x30]
    rax = v4471;

    // 0x142231bbd: sub r12, rsi
    r12 = t205;

    // 0x142231bca: add r15, r12
    r15 = t206;

    // 0x142231bd1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5511;

    // 0x142231bd5: or rax, rsi
    rax = v6567;

    // 0x142231bd8: or rax, r10
    rax = v6516;

    // 0x142231bdb: add rdx, qword ptr [rbp - 0xa0]
    rdx = t207;

    // 0x142231be2: sub rdx, r9
    rdx = v6583;

    // 0x142231bef: add r11, rdx
    r11 = t208;

    // 0x142231bf2: add r9, r8
    r9 = v6479;

    // 0x142231bf9: sub rcx, r9
    rcx = t209;

    // 0x142231bfc: sub rcx, r11
    rcx = v6621;

    // 0x142231c09: add r10, rcx
    r10 = t210;

    // 0x142231c19: mov rdx, r12
    rdx = v6545;

    // 0x142231c1c: sub rdx, r15
    rdx = v6657;

    // 0x142231c29: add r8, rdx
    r8 = t211;

    // 0x142231c2c: mov r12, rdi
    r12 = v6512;

    // 0x142231c33: imul r8, rdi
    r8 = t212;

    // 0x142231c37: sub rdx, r8
    rdx = t213;

    // 0x142231c44: add rcx, rdx
    rcx = t214;

    // 0x142231c4b: sub rdx, rcx
    rdx = v6694;

    // 0x142231c4e: mov r14, rdx
    r14 = v6716;

    // 0x142231c5b: add rdx, r14
    rdx = t215;

    // 0x142231c5e: mov rdi, qword ptr [rbp - 8]
    rdi = v4412;

    // 0x142231c62: or rdi, rsi
    rdi = v6736;

    // 0x142231c65: or rdi, r12
    rdi = t216;

    // 0x142231c68: or rdi, rbx
    rdi = v6745;

    // 0x142231c6f: or rax, rbx
    rax = v6576;

    // 0x142231c7e: or rbx, rsi
    rbx = v6567;

    // 0x142231c81: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5987;

    // 0x142231c85: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6374;

    // 0x142231c89: sub rdi, rsi
    rdi = t217;

    // 0x142231c8c: mov r14, qword ptr [rbp - 0x78]
    r14 = v5865;

    // 0x142231c90: sub r14, rsi
    r14 = t218;

    // 0x142231c93: imul rdi, r12
    rdi = t219;

    // 0x142231c97: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6002;

    // 0x142231c9b: add rsi, rdi
    rsi = t220;

    // 0x142231c9e: sub r14, rdi
    r14 = t221;

    // 0x142231ca5: add r14, rsi
    r14 = v6824;

    // 0x142231ca8: mov r12, qword ptr [rbp - 0x98]
    r12 = v2818;

    // 0x142231caf: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5793;

    // 0x142231cc6: imul rdi, qword ptr [rbp - 8]
    rdi = t222;

    // 0x142231cd5: add r14, rdi
    r14 = t223;

    // 0x142231cd8: imul r14, qword ptr [rbp - 0xe0]
    r14 = t224;

    // 0x142231cef: add rdi, qword ptr [rbp - 0xd8]
    rdi = v6909;

    // 0x142231cf6: imul rax, rdi
    rax = t225;

    // 0x142231d04: add rdi, rax
    rdi = t226;

    // 0x142231d0f: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3124;

    // 0x142231d16: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3953;

    // 0x142231d1d: sub r14, rdi
    r14 = t227;

    // 0x142231d2a: add r14, rax
    r14 = t228;

    // 0x142231d2d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5969;

    // 0x142231d31: imul rsi, r14
    rsi = t229;

    // 0x142231d35: mov rax, qword ptr [rbp - 0x90]
    rax = v3940;

    // 0x142231d3c: sub rax, rsi
    rax = t230;

    // 0x142231d3f: sub rax, rdi
    rax = t231;

    // 0x142231d4c: add rax, rdi
    rax = t232;

    // 0x142231d4f: imul rax, qword ptr [rbp - 0x20]
    rax = t233;

    // 0x142231d54: sub r14, rax
    r14 = t234;

    // 0x142231d57: sub r14, rsi
    r14 = t235;

    // 0x142231d5e: add rsi, qword ptr [rbp - 0xa8]
    rsi = t236;

    // 0x142231d65: add rsi, rax
    rsi = t237;

    // 0x142231d68: add rsi, r14
    rsi = v7032;

    // 0x142231d7d: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3984;

    // 0x142231d81: imul rax, rbx
    rax = t238;

    // 0x142231d85: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3901;

    // 0x142231d8c: add rax, rdi
    rax = t239;

    // 0x142231d8f: add rax, r9
    rax = t240;

    // 0x142231d92: add rax, r11
    rax = v7077;

    // 0x142231d9f: add rsi, rax
    rsi = t241;

    // 0x142231da2: add rsi, r10
    rsi = v7095;

    // 0x142231dba: add rax, r13
    rax = v7124;

    // 0x142231dcf: imul rax, rbx
    rax = t242;

    // 0x142231dd3: add rax, qword ptr [rbp - 0xa0]
    rax = t243;

    // 0x142231dda: add rax, qword ptr [rbp - 0x18]
    rax = t244;

    // 0x142231dde: add rax, r15
    rax = v7165;

    // 0x142231de1: add rax, r8
    rax = t245;

    // 0x142231de4: add rax, rcx
    rax = v7181;

    // 0x142231de7: add rax, rdx
    rax = v7189;

    // 0x142231dea: mov rcx, rax
    rcx = v7197;

    // 0x142231df7: add rax, rcx
    rax = t246;

    // 0x142231dfa: add rax, qword ptr [rbp - 0x10]
    rax = t247;

    // 0x142231e05: pop rbp
    rbp = v2057;

    // 0x140470558: mov rsp, r12
    rsp = v6852;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6844;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6894;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6925;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7040;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400827bf: mov rax, rcx
    rax = v7251;

    // 0x1400827cc: mov r9, rcx
    r9 = v7251;

    // 0x1400827cf: imul r9, r8
    r9 = t248;

    // 0x1400827d3: mov rbx, r9
    rbx = v7379;

    // 0x1400827d6: shr rbx, 0x20
    rbx = t249;

    // 0x1400827da: mov rcx, r9
    rcx = v7379;

    // 0x1400827dd: shr rcx, 0x3c
    rcx = t250;

    // 0x1400827e1: shr rbx, cl
    rbx = t251;

    // 0x1400827e4: xor rbx, r9
    rbx = t252;

    // 0x1400827e7: imul rbx, r8
    rbx = t253;

    // 0x1400827eb: xor rbx, rax
    rbx = t254;

    // 0x140082800: add rsi, r8
    rsi = v7430;

    // 0x140082803: mov rdi, qword ptr [rcx]
    rdi = 0x0;

    // 0x140082810: imul rcx, rbx
    rcx = t255;

    // 0x14008281b: neg rcx
    rcx = t256;

    // 0x14008282c: imul rdx, rbx
    rdx = t257;

    // 0x140082837: neg rdx
    rdx = t258;

    // 0x14008283a: mov rdx, qword ptr [r8 + rdx]
    rdx = 0x0;

    // 0x140082848: imul r9, rbx
    r9 = t259;

    // 0x140082856: xor r8, rax
    r8 = t260;

    // 0x140082859: xor r8, r9
    r8 = t261;

    // 0x140082866: and r9, rcx
    r9 = 0x0;

    // 0x140082869: shr rcx, 0x30
    rcx = 0x0;

    // 0x140082877: imul rax, rbx
    rax = t262;

    // 0x140082882: sub r10, rax
    r10 = t263;

    // 0x140082885: call r10
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t264;
    *(uint8_t*)0x7fff001fee4e = t265;
    *(uint8_t*)0x7fff001fee4d = t266;
    *(uint8_t*)0x7fff001fee4c = t267;
    *(uint8_t*)0x7fff001fee4b = t268;
    *(uint8_t*)0x7fff001fee4a = t269;
    *(uint8_t*)0x7fff001fee49 = t270;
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
    *(uint8_t*)0x7fff001fee77 = t271;
    *(uint8_t*)0x7fff001fee76 = t272;
    *(uint8_t*)0x7fff001fee75 = t273;
    *(uint8_t*)0x7fff001fee74 = t274;
    *(uint8_t*)0x7fff001fee73 = t275;
    *(uint8_t*)0x7fff001fee72 = t276;
    *(uint8_t*)0x7fff001fee71 = t277;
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
    *(uint8_t*)0x7fff001fee97 = t278;
    *(uint8_t*)0x7fff001fee96 = t279;
    *(uint8_t*)0x7fff001fee95 = t280;
    *(uint8_t*)0x7fff001fee94 = t281;
    *(uint8_t*)0x7fff001fee93 = t282;
    *(uint8_t*)0x7fff001fee92 = t283;
    *(uint8_t*)0x7fff001fee91 = t284;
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
    *(uint8_t*)0x7fff001feecf = t285;
    *(uint8_t*)0x7fff001feece = t286;
    *(uint8_t*)0x7fff001feecd = t287;
    *(uint8_t*)0x7fff001feecc = t288;
    *(uint8_t*)0x7fff001feecb = t289;
    *(uint8_t*)0x7fff001feeca = t290;
    *(uint8_t*)0x7fff001feec9 = t291;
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
    *(uint8_t*)0x7fff001fee27 = t292;
    *(uint8_t*)0x7fff001fee26 = t293;
    *(uint8_t*)0x7fff001fee25 = t294;
    *(uint8_t*)0x7fff001fee24 = t295;
    *(uint8_t*)0x7fff001fee23 = t296;
    *(uint8_t*)0x7fff001fee22 = t297;
    *(uint8_t*)0x7fff001fee21 = t298;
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
    *(uint8_t*)0x7fff001fef2f = t299;
    *(uint8_t*)0x7fff001fef2e = t300;
    *(uint8_t*)0x7fff001fef2d = t301;
    *(uint8_t*)0x7fff001fef2c = t302;
    *(uint8_t*)0x7fff001fef2b = t303;
    *(uint8_t*)0x7fff001fef2a = t304;
    *(uint8_t*)0x7fff001fef29 = t305;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t306;
    *(uint8_t*)0x7fff001fef3e = t307;
    *(uint8_t*)0x7fff001fef3d = t308;
    *(uint8_t*)0x7fff001fef3c = t309;
    *(uint8_t*)0x7fff001fef3b = t310;
    *(uint8_t*)0x7fff001fef3a = t311;
    *(uint8_t*)0x7fff001fef39 = t312;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t313;
    *(uint8_t*)0x7fff001fef46 = t314;
    *(uint8_t*)0x7fff001fef45 = t315;
    *(uint8_t*)0x7fff001fef44 = t316;
    *(uint8_t*)0x7fff001fef43 = t317;
    *(uint8_t*)0x7fff001fef42 = t318;
    *(uint8_t*)0x7fff001fef41 = t319;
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
    *(uint8_t*)0x7fff001fef67 = t320;
    *(uint8_t*)0x7fff001fef66 = t321;
    *(uint8_t*)0x7fff001fef65 = t322;
    *(uint8_t*)0x7fff001fef64 = t323;
    *(uint8_t*)0x7fff001fef63 = t324;
    *(uint8_t*)0x7fff001fef62 = t325;
    *(uint8_t*)0x7fff001fef61 = t326;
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
    *(uint8_t*)0x7fff001fef97 = t327;
    *(uint8_t*)0x7fff001fef96 = t328;
    *(uint8_t*)0x7fff001fef95 = t329;
    *(uint8_t*)0x7fff001fef94 = t330;
    *(uint8_t*)0x7fff001fef93 = t331;
    *(uint8_t*)0x7fff001fef92 = t332;
    *(uint8_t*)0x7fff001fef91 = t333;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t334;
    *(uint8_t*)0x7fff001fef9e = t335;
    *(uint8_t*)0x7fff001fef9d = t336;
    *(uint8_t*)0x7fff001fef9c = t337;
    *(uint8_t*)0x7fff001fef9b = t338;
    *(uint8_t*)0x7fff001fef9a = t339;
    *(uint8_t*)0x7fff001fef99 = t340;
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
    *(uint8_t*)0x7fff001fefb7 = t341;
    *(uint8_t*)0x7fff001fefb6 = t342;
    *(uint8_t*)0x7fff001fefb5 = t343;
    *(uint8_t*)0x7fff001fefb4 = t344;
    *(uint8_t*)0x7fff001fefb3 = t345;
    *(uint8_t*)0x7fff001fefb2 = t346;
    *(uint8_t*)0x7fff001fefb1 = t347;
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

    // 0x1404422f9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141caea92: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141caeaa0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141caeab2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141caeac7: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x142231003: push rbp
    *(uint8_t*)0x7fff001fee37 = t320;
    *(uint8_t*)0x7fff001fee36 = t321;
    *(uint8_t*)0x7fff001fee35 = t322;
    *(uint8_t*)0x7fff001fee34 = t323;
    *(uint8_t*)0x7fff001fee33 = t324;
    *(uint8_t*)0x7fff001fee32 = t325;
    *(uint8_t*)0x7fff001fee31 = t326;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142231029: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2818;

    // 0x142231033: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x103b29b;

    // 0x142231064: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2885;

    // 0x14223107c: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x82854c3d7183e605;

    // 0x142231082: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2927;

    // 0x142231096: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x82854c3d7183e606;

    // 0x1422310de: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3007;

    // 0x142231118: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3077;

    // 0x14223111c: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2957;

    // 0x142231124: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3107;

    // 0x142231138: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xa0;
    *(uint8_t*)0x7fff001fed3e = 0x45;
    *(uint8_t*)0x7fff001fed3d = 0xa4;
    *(uint8_t*)0x7fff001fed3c = 0x62;
    *(uint8_t*)0x7fff001fed3b = 0x65;
    *(uint8_t*)0x7fff001fed3a = 0x63;
    *(uint8_t*)0x7fff001fed39 = 0x4f;
    *(uint64_t*)0x7fff001fed38 = v3124;

    // 0x14223114c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x90;
    *(uint8_t*)0x7fff001fed8e = 0x36;
    *(uint8_t*)0x7fff001fed8d = 0x5e;
    *(uint8_t*)0x7fff001fed8c = 0xa3;
    *(uint8_t*)0x7fff001fed8b = 0xbf;
    *(uint8_t*)0x7fff001fed8a = 0xc;
    *(uint8_t*)0x7fff001fed89 = 0xa1;
    *(uint64_t*)0x7fff001fed88 = v3146;

    // 0x142231153: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2855;

    // 0x142231164: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3190;

    // 0x14223118f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x26c0cf54d75bbb56;

    // 0x1422311bd: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3266;

    // 0x1422311c4: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3326;

    // 0x1422311d5: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdab8c22e0564836e;

    // 0x1422311ec: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3131;

    // 0x1422311f6: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2995;

    // 0x14223121e: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3459;

    // 0x1422312eb: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3362;

    // 0x1422312f7: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3705;

    // 0x142231310: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3743;

    // 0x142231353: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t348;
    *(uint8_t*)0x7fff001fedce = t349;
    *(uint8_t*)0x7fff001fedcd = t350;
    *(uint8_t*)0x7fff001fedcc = t351;
    *(uint8_t*)0x7fff001fedcb = t352;
    *(uint8_t*)0x7fff001fedca = t353;
    *(uint8_t*)0x7fff001fedc9 = t354;
    *(uint64_t*)0x7fff001fedc8 = v3823;

    // 0x142231393: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x87;
    *(uint8_t*)0x7fff001fedae = 0x1b;
    *(uint8_t*)0x7fff001fedad = 0xaf;
    *(uint8_t*)0x7fff001fedac = 0x19;
    *(uint8_t*)0x7fff001fedab = 0xe5;
    *(uint8_t*)0x7fff001fedaa = 0xda;
    *(uint8_t*)0x7fff001feda9 = 0x83;
    *(uint64_t*)0x7fff001feda8 = v3901;

    // 0x14223139e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t355;
    *(uint8_t*)0x7fff001fedbe = t356;
    *(uint8_t*)0x7fff001fedbd = t357;
    *(uint8_t*)0x7fff001fedbc = t358;
    *(uint8_t*)0x7fff001fedbb = t359;
    *(uint8_t*)0x7fff001fedba = t360;
    *(uint8_t*)0x7fff001fedb9 = t361;
    *(uint64_t*)0x7fff001fedb8 = v3914;

    // 0x1422313a6: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v3927;

    // 0x1422313b4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t362;
    *(uint8_t*)0x7fff001feda6 = t363;
    *(uint8_t*)0x7fff001feda5 = t364;
    *(uint8_t*)0x7fff001feda4 = t365;
    *(uint8_t*)0x7fff001feda3 = t366;
    *(uint8_t*)0x7fff001feda2 = t367;
    *(uint8_t*)0x7fff001feda1 = t368;
    *(uint64_t*)0x7fff001feda0 = v3940;

    // 0x1422313c2: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t369;
    *(uint8_t*)0x7fff001fed4e = t370;
    *(uint8_t*)0x7fff001fed4d = t371;
    *(uint8_t*)0x7fff001fed4c = t372;
    *(uint8_t*)0x7fff001fed4b = t373;
    *(uint8_t*)0x7fff001fed4a = t374;
    *(uint8_t*)0x7fff001fed49 = t375;
    *(uint64_t*)0x7fff001fed48 = v3953;

    // 0x1422313d8: mov qword ptr [r8 + rsi], rcx
    *(uint64_t*)0x7fff001fed80 = v3966;

    // 0x1422313dc: and r14d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t376;

    // 0x142231423: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t377;
    *(uint8_t*)0x7fff001fedfe = t378;
    *(uint8_t*)0x7fff001fedfd = t379;
    *(uint8_t*)0x7fff001fedfc = t380;
    *(uint8_t*)0x7fff001fedfb = t381;
    *(uint8_t*)0x7fff001fedfa = t382;
    *(uint8_t*)0x7fff001fedf9 = t383;
    *(uint64_t*)0x7fff001fedf8 = v3984;

    // 0x14223142e: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t384;
    *(uint8_t*)0x7fff001fed76 = t385;
    *(uint8_t*)0x7fff001fed75 = t386;
    *(uint8_t*)0x7fff001fed74 = t387;
    *(uint8_t*)0x7fff001fed73 = t388;
    *(uint8_t*)0x7fff001fed72 = t389;
    *(uint8_t*)0x7fff001fed71 = t390;
    *(uint64_t*)0x7fff001fed70 = v4072;

    // 0x142231440: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v4091;

    // 0x14223146b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t391;
    *(uint8_t*)0x7fff001fee26 = t392;
    *(uint8_t*)0x7fff001fee25 = t393;
    *(uint8_t*)0x7fff001fee24 = t394;
    *(uint8_t*)0x7fff001fee23 = t395;
    *(uint8_t*)0x7fff001fee22 = t396;
    *(uint8_t*)0x7fff001fee21 = t397;
    *(uint64_t*)0x7fff001fee20 = v4135;

    // 0x142231484: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4173;

    // 0x1422314ce: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4260;

    // 0x1422314e9: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4006;

    // 0x142231510: mov qword ptr [r15 + rsi], rcx
    *(uint8_t*)0x7fff001fed87 = 0xaf;
    *(uint8_t*)0x7fff001fed86 = 0xc9;
    *(uint8_t*)0x7fff001fed85 = 0xe0;
    *(uint8_t*)0x7fff001fed84 = 0xcd;
    *(uint8_t*)0x7fff001fed83 = 0x7f;
    *(uint8_t*)0x7fff001fed82 = 0x5a;
    *(uint8_t*)0x7fff001fed81 = 0x1a;
    *(uint64_t*)0x7fff001fed80 = v4333;

    // 0x14223151c: mov qword ptr [r11 + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0x27;
    *(uint64_t*)0x7fff001ff008 = v4350;

    // 0x14223153b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb0dd204abe6ee503;

    // 0x142231542: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4412;

    // 0x14223157c: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4471;

    // 0x1422315b2: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0xea;
    *(uint8_t*)0x7fff001fedd6 = 0x44;
    *(uint8_t*)0x7fff001fedd5 = 0x97;
    *(uint8_t*)0x7fff001fedd4 = 0x14;
    *(uint8_t*)0x7fff001fedd3 = 0xeb;
    *(uint8_t*)0x7fff001fedd2 = 0xa1;
    *(uint8_t*)0x7fff001fedd1 = 0x41;
    *(uint64_t*)0x7fff001fedd0 = v4542;

    // 0x14223164d: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4733;

    // 0x142231672: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4779;

    // 0x1422316c1: cmp r11, rcx
    *(bytes<0>*)<sym> = t398;

    // 0x1422316f0: movzx ecx, bl
    *(bytes<0>*)<sym> = t399;
    *(bytes<0>*)<sym> = t400;

    // 0x1422316f3: and edi, ecx
    *(bytes<0>*)<sym> = t401;

    // 0x1422316f8: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t402;
    *(uint8_t*)0x7fff001fee16 = t403;
    *(uint8_t*)0x7fff001fee15 = t404;
    *(uint8_t*)0x7fff001fee14 = t405;
    *(uint8_t*)0x7fff001fee13 = t406;
    *(uint8_t*)0x7fff001fee12 = t407;
    *(uint8_t*)0x7fff001fee11 = t408;
    *(uint64_t*)0x7fff001fee10 = v4938;

    // 0x142231827: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t409;
    *(uint8_t*)0x7fff001fed7e = t410;
    *(uint8_t*)0x7fff001fed7d = t411;
    *(uint8_t*)0x7fff001fed7c = t412;
    *(uint8_t*)0x7fff001fed7b = t413;
    *(uint8_t*)0x7fff001fed7a = t414;
    *(uint8_t*)0x7fff001fed79 = t415;
    *(uint64_t*)0x7fff001fed78 = v5291;

    // 0x1422318ec: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5511;

    // 0x142231938: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa2c35509389b4c72;

    // 0x1422319c3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t416;
    *(uint8_t*)0x7fff001fee26 = t417;
    *(uint8_t*)0x7fff001fee25 = t418;
    *(uint8_t*)0x7fff001fee24 = t419;
    *(uint8_t*)0x7fff001fee23 = t420;
    *(uint8_t*)0x7fff001fee22 = t421;
    *(uint8_t*)0x7fff001fee21 = t422;
    *(uint64_t*)0x7fff001fee20 = v5793;

    // 0x142231a07: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t423;
    *(uint8_t*)0x7fff001fedbe = t424;
    *(uint8_t*)0x7fff001fedbd = t425;
    *(uint8_t*)0x7fff001fedbc = t426;
    *(uint8_t*)0x7fff001fedbb = t427;
    *(uint8_t*)0x7fff001fedba = t428;
    *(uint8_t*)0x7fff001fedb9 = t429;
    *(uint64_t*)0x7fff001fedb8 = v5865;

    // 0x142231a1c: cmp qword ptr [rbp - 0x68], 0
    *(bytes<0>*)<sym> = v3823;

    // 0x142231a28: and r9d, ecx
    *(bytes<0>*)<sym> = t430;

    // 0x142231a2e: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t431;
    *(uint8_t*)0x7fff001fedb6 = t432;
    *(uint8_t*)0x7fff001fedb5 = t433;
    *(uint8_t*)0x7fff001fedb4 = t434;
    *(uint8_t*)0x7fff001fedb3 = t435;
    *(uint8_t*)0x7fff001fedb2 = t436;
    *(uint8_t*)0x7fff001fedb1 = t437;
    *(uint64_t*)0x7fff001fedb0 = v5931;

    // 0x142231a36: or qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t438;
    *(uint8_t*)0x7fff001fee16 = t439;
    *(uint8_t*)0x7fff001fee15 = t440;
    *(uint8_t*)0x7fff001fee14 = t441;
    *(uint8_t*)0x7fff001fee13 = t442;
    *(uint8_t*)0x7fff001fee12 = t443;
    *(uint8_t*)0x7fff001fee11 = t444;
    *(uint64_t*)0x7fff001fee10 = t201;

    // 0x142231a41: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t445;
    *(uint8_t*)0x7fff001fee0e = t446;
    *(uint8_t*)0x7fff001fee0d = t447;
    *(uint8_t*)0x7fff001fee0c = t448;
    *(uint8_t*)0x7fff001fee0b = t449;
    *(uint8_t*)0x7fff001fee0a = t450;
    *(uint8_t*)0x7fff001fee09 = t451;
    *(uint64_t*)0x7fff001fee08 = v5969;

    // 0x142231a49: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t452;
    *(uint8_t*)0x7fff001fedce = t453;
    *(uint8_t*)0x7fff001fedcd = t454;
    *(uint8_t*)0x7fff001fedcc = t455;
    *(uint8_t*)0x7fff001fedcb = t456;
    *(uint8_t*)0x7fff001fedca = t457;
    *(uint8_t*)0x7fff001fedc9 = t458;
    *(uint64_t*)0x7fff001fedc8 = v5987;

    // 0x142231a50: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t459;
    *(uint8_t*)0x7fff001fedc6 = t460;
    *(uint8_t*)0x7fff001fedc5 = t461;
    *(uint8_t*)0x7fff001fedc4 = t462;
    *(uint8_t*)0x7fff001fedc3 = t463;
    *(uint8_t*)0x7fff001fedc2 = t464;
    *(uint8_t*)0x7fff001fedc1 = t465;
    *(uint64_t*)0x7fff001fedc0 = v6002;

    // 0x142231a59: mov r12d, r13d
    *(bytes<0>*)<sym> = t466;

    // 0x142231a5c: and r12d, edx
    *(bytes<0>*)<sym> = t467;

    // 0x142231a5f: mov eax, r13d
    *(bytes<0>*)<sym> = t466;

    // 0x142231a62: and eax, 0xaa3061
    *(bytes<0>*)<sym> = t468;

    // 0x142231a67: add eax, eax
    *(bytes<0>*)<sym> = t469;

    // 0x142231a69: lea r8d, [r13 + 0x1aa3061]
    *(bytes<0>*)<sym> = t470;

    // 0x142231a70: and r8d, edx
    *(bytes<0>*)<sym> = t471;

    // 0x142231a73: neg eax
    *(bytes<0>*)<sym> = t472;

    // 0x142231a75: lea esi, [rax + r13]
    *(bytes<0>*)<sym> = t473;

    // 0x142231a79: add esi, 0x1aa3061
    *(bytes<0>*)<sym> = t474;

    // 0x142231a7f: and esi, edx
    *(bytes<0>*)<sym> = t475;

    // 0x142231a88: mov ecx, eax
    *(bytes<0>*)<sym> = t476;

    // 0x142231a8a: and ecx, edx
    *(bytes<0>*)<sym> = t477;

    // 0x142231a93: and edi, 0x16fa17b
    *(bytes<0>*)<sym> = t478;

    // 0x142231a9c: cmp esi, r8d
    *(bytes<0>*)<sym> = t479;

    // 0x142231aa3: cmp r8d, r12d
    *(bytes<0>*)<sym> = t480;

    // 0x142231aa6: adc eax, 0xb7d0bd
    *(bytes<0>*)<sym> = t481;

    // 0x142231aae: sub r8d, edi
    *(bytes<0>*)<sym> = t482;

    // 0x142231ab1: sub r8d, r10d
    *(bytes<0>*)<sym> = t483;

    // 0x142231abe: and r12d, edx
    *(bytes<0>*)<sym> = t484;

    // 0x142231ac1: and eax, edx
    *(bytes<0>*)<sym> = t485;

    // 0x142231ace: and r13d, 0x2a3a
    *(bytes<0>*)<sym> = t486;

    // 0x142231ad5: add edi, r10d
    *(bytes<0>*)<sym> = t487;

    // 0x142231ad8: neg edi
    *(bytes<0>*)<sym> = t488;

    // 0x142231add: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t489;

    // 0x142231ae7: and r8d, r10d
    *(bytes<0>*)<sym> = t490;

    // 0x142231aec: cmp r12d, eax
    *(bytes<0>*)<sym> = t491;

    // 0x142231af3: or edi, r8d
    *(bytes<0>*)<sym> = t492;

    // 0x142231af6: or edi, r13d
    *(bytes<0>*)<sym> = t493;

    // 0x142231af9: cmp eax, ecx
    *(bytes<0>*)<sym> = t494;

    // 0x142231aff: sub edx, edi
    *(bytes<0>*)<sym> = t495;

    // 0x142231b11: add edx, 0x151d
    *(bytes<0>*)<sym> = t496;

    // 0x142231b1e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t497;
    *(uint8_t*)0x7fff001fedde = t498;
    *(uint8_t*)0x7fff001feddd = t499;
    *(uint8_t*)0x7fff001feddc = t500;
    *(uint8_t*)0x7fff001feddb = t501;
    *(uint8_t*)0x7fff001fedda = t502;
    *(uint8_t*)0x7fff001fedd9 = t503;
    *(uint64_t*)0x7fff001fedd8 = v6374;

    // 0x142231b3a: or qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4412;

    // 0x142231ba0: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t504;
    *(uint8_t*)0x7fff001fee1e = t505;
    *(uint8_t*)0x7fff001fee1d = t506;
    *(uint8_t*)0x7fff001fee1c = t507;
    *(uint8_t*)0x7fff001fee1b = t508;
    *(uint8_t*)0x7fff001fee1a = t509;
    *(uint8_t*)0x7fff001fee19 = t510;
    *(uint64_t*)0x7fff001fee18 = v6497;

    // 0x142231c2f: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t511;
    *(uint8_t*)0x7fff001fee16 = t512;
    *(uint8_t*)0x7fff001fee15 = t513;
    *(uint8_t*)0x7fff001fee14 = t514;
    *(uint8_t*)0x7fff001fee13 = t515;
    *(uint8_t*)0x7fff001fee12 = t516;
    *(uint8_t*)0x7fff001fee11 = t517;
    *(uint64_t*)0x7fff001fee10 = v6512;

    // 0x142231c6b: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t518;
    *(uint8_t*)0x7fff001fee2e = t519;
    *(uint8_t*)0x7fff001fee2d = t520;
    *(uint8_t*)0x7fff001fee2c = t521;
    *(uint8_t*)0x7fff001fee2b = t522;
    *(uint8_t*)0x7fff001fee2a = t523;
    *(uint8_t*)0x7fff001fee29 = t524;
    *(uint64_t*)0x7fff001fee28 = v6752;

    // 0x142231cb3: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t525;
    *(uint8_t*)0x7fff001fee46 = t526;
    *(uint8_t*)0x7fff001fee45 = t527;
    *(uint8_t*)0x7fff001fee44 = t528;
    *(uint8_t*)0x7fff001fee43 = t529;
    *(uint8_t*)0x7fff001fee42 = t530;
    *(uint8_t*)0x7fff001fee41 = t531;
    *(uint64_t*)0x7fff001fee40 = v6854;

    // 0x142231cb7: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t532;
    *(uint8_t*)0x7fff001fee4e = t533;
    *(uint8_t*)0x7fff001fee4d = t534;
    *(uint8_t*)0x7fff001fee4c = t535;
    *(uint8_t*)0x7fff001fee4b = t536;
    *(uint8_t*)0x7fff001fee4a = t537;
    *(uint8_t*)0x7fff001fee49 = t538;
    *(uint64_t*)0x7fff001fee48 = v6844;

    // 0x142231ce0: mov qword ptr [r12 + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = t539;
    *(uint8_t*)0x7fff001fee8e = t540;
    *(uint8_t*)0x7fff001fee8d = t541;
    *(uint8_t*)0x7fff001fee8c = t542;
    *(uint8_t*)0x7fff001fee8b = t543;
    *(uint8_t*)0x7fff001fee8a = t544;
    *(uint8_t*)0x7fff001fee89 = t545;
    *(uint64_t*)0x7fff001fee88 = v6894;

    // 0x142231d07: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t546;
    *(uint8_t*)0x7fff001fef36 = t547;
    *(uint8_t*)0x7fff001fef35 = t548;
    *(uint8_t*)0x7fff001fef34 = t549;
    *(uint8_t*)0x7fff001fef33 = t550;
    *(uint8_t*)0x7fff001fef32 = t551;
    *(uint8_t*)0x7fff001fef31 = t552;
    *(uint64_t*)0x7fff001fef30 = v6925;

    // 0x142231d6b: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t553;
    *(uint8_t*)0x7fff001fefb6 = t554;
    *(uint8_t*)0x7fff001fefb5 = t555;
    *(uint8_t*)0x7fff001fefb4 = t556;
    *(uint8_t*)0x7fff001fefb3 = t557;
    *(uint8_t*)0x7fff001fefb2 = t558;
    *(uint8_t*)0x7fff001fefb1 = t559;
    *(uint64_t*)0x7fff001fefb0 = v7040;

    // 0x142231da5: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t560;
    *(uint8_t*)0x7fff001fefde = t561;
    *(uint8_t*)0x7fff001fefdd = t562;
    *(uint8_t*)0x7fff001fefdc = t563;
    *(uint8_t*)0x7fff001fefdb = t564;
    *(uint8_t*)0x7fff001fefda = t565;
    *(uint8_t*)0x7fff001fefd9 = t566;
    *(uint64_t*)0x7fff001fefd8 = v7103;

    // 0x142231dbd: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7132;

    // 0x14047055b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x5;
    *(uint64_t*)0x7fff001fee38 = 0x140470560;

    // 0x140470568: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x5;
    *(uint64_t*)0x7fff001feff8 = 0x14047056c;

    // 0x1400827b8: push rsi
    *(uint8_t*)0x7fff001feff7 = t567;
    *(uint8_t*)0x7fff001feff6 = t568;
    *(uint8_t*)0x7fff001feff5 = t569;
    *(uint8_t*)0x7fff001feff4 = t570;
    *(uint8_t*)0x7fff001feff3 = t571;
    *(uint8_t*)0x7fff001feff2 = t572;
    *(uint8_t*)0x7fff001feff1 = t573;
    *(uint64_t*)0x7fff001feff0 = v7271;

    // 0x1400827b9: push rdi
    *(uint8_t*)0x7fff001fefef = t574;
    *(uint8_t*)0x7fff001fefee = t575;
    *(uint8_t*)0x7fff001fefed = t576;
    *(uint8_t*)0x7fff001fefec = t577;
    *(uint8_t*)0x7fff001fefeb = t578;
    *(uint8_t*)0x7fff001fefea = t579;
    *(uint8_t*)0x7fff001fefe9 = t580;
    *(uint64_t*)0x7fff001fefe8 = v7303;

    // 0x1400827ba: push rbx
    *(uint8_t*)0x7fff001fefe7 = t581;
    *(uint8_t*)0x7fff001fefe6 = t582;
    *(uint8_t*)0x7fff001fefe5 = t583;
    *(uint8_t*)0x7fff001fefe4 = t584;
    *(uint8_t*)0x7fff001fefe3 = t585;
    *(uint8_t*)0x7fff001fefe2 = t586;
    *(uint8_t*)0x7fff001fefe1 = t587;
    *(uint64_t*)0x7fff001fefe0 = v7301;

    // 0x140082885: call r10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x8;
    *(uint8_t*)0x7fff001fefb9 = 0x28;
    *(uint64_t*)0x7fff001fefb8 = 0x140082888;

    // 0xfd214b08bf20e430: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t588;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t588;

    // 0xfd214b08bf20e432: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t589;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t589;

    // 0xfd214b08bf20e434: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t590;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t590;

    // 0xfd214b08bf20e436: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t591;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t591;

    // 0xfd214b08bf20e438: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t592;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t592;

    // 0xfd214b08bf20e43a: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t593;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t593;

    // 0xfd214b08bf20e43c: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t594;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t594;

    // 0xfd214b08bf20e43e: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t595;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t595;

    // 0xfd214b08bf20e440: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t596;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t596;

    // 0xfd214b08bf20e442: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t597;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t597;

    // 0xfd214b08bf20e444: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t598;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t598;

    // 0xfd214b08bf20e446: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t599;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t599;

    // 0xfd214b08bf20e448: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t600;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t600;

    // 0xfd214b08bf20e44a: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t601;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t601;

    // 0xfd214b08bf20e44c: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t602;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t602;

    // 0xfd214b08bf20e44e: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t603;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t603;

    // 0xfd214b08bf20e450: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t604;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t604;

    // 0xfd214b08bf20e452: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t605;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t605;

    // 0xfd214b08bf20e454: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t606;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t606;

    // 0xfd214b08bf20e456: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t607;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t607;

    // 0xfd214b08bf20e458: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t608;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t608;

    // 0xfd214b08bf20e45a: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t609;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t609;

    // 0xfd214b08bf20e45c: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t610;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t610;

    // 0xfd214b08bf20e45e: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t611;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t611;

    // 0xfd214b08bf20e460: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t612;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t612;

    // 0xfd214b08bf20e462: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t613;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t613;

    // 0xfd214b08bf20e464: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t614;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t614;

    // 0xfd214b08bf20e466: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t615;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t615;

    // 0xfd214b08bf20e468: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t616;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t616;

    // 0xfd214b08bf20e46a: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t617;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t617;

    // 0xfd214b08bf20e46c: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t618;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t618;

    // 0xfd214b08bf20e46e: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t619;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t619;

    // 0xfd214b08bf20e470: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t620;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t620;

    // 0xfd214b08bf20e472: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t621;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t621;

    // 0xfd214b08bf20e474: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t622;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t622;

    // 0xfd214b08bf20e476: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t623;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t623;

    // 0xfd214b08bf20e478: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t624;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t624;

    // 0xfd214b08bf20e47a: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t625;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t625;

    // 0xfd214b08bf20e47c: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t626;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t626;

    // 0xfd214b08bf20e47e: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t627;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t627;

    // 0xfd214b08bf20e480: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t628;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t628;

    // 0xfd214b08bf20e482: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t629;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t629;

    // 0xfd214b08bf20e484: add byte ptr [rax], al
    *(uint8_t*)0x80a8f0ee79ea2b3e = t630;
    *(uint8_t*)0x80a8f0ee79ea2b3e = t630;
```
