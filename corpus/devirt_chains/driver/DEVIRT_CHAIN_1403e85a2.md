# Devirtualized pseudocode — chain driver_1403e85a2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e85a2` |
| seed | `0xbee0e2d849eb6b7c` |
| insns_emulated | `3366` |
| expected_insns | `807` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1a250b10d72eb49c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 799 |
| raw mem_writes | 5995 |
| stmts after lifting | 1938 |
| constant-only writes before fold | 832 |
| constant-only writes after fold  | 832 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 370 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x9910d0a4264aca68
   rcx = 0xed13076c074f7b04
   rdx = 0x1a250b10d72ea150
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x1a250b10d72eb49e
```

## CSE common sub-expressions

```
    t1 = (v3433 ^ v3431)
    t2 = (v3435 * v3431)
    t3 = (v3446 >> 0x3c)
    t4 = (v3455 >> 0x20)
    t5 = (v3457 >> (zext<64>(extract<7:0>(v3448)) & 0x3f))
    t6 = (v3473 ^ v3471)
    t7 = (v3475 * v3471)
    t8 = (v3486 >> 0x3c)
    t9 = (v3495 >> 0x20)
   t10 = (v3497 >> (zext<64>(extract<7:0>(v3488)) & 0x3f))
   t11 = (v3464 ^ v3442)
   t12 = (v3511 * v3431)
   t13 = (v3504 ^ v3482)
   t14 = (v3522 * v3471)
   t15 = (v3518 ^ v3529)
   t16 = (v3540 + v3533)
   t17 = (v3552 ^ v3550)
   t18 = (v3554 * v3550)
   t19 = (v3565 >> 0x3c)
   t20 = (v3574 >> 0x20)
   t21 = (v3576 >> (zext<64>(extract<7:0>(v3567)) & 0x3f))
   t22 = (v3583 ^ v3561)
   t23 = (v3590 * v3550)
   t24 = (v3597 ^ v3529)
   t25 = (v3608 ^ v3601)
   t26 = (v3619 ^ v3617)
   t27 = (v3632 * v3617)
   t28 = (v3643 >> 0x3c)
   t29 = (v3652 >> 0x20)
   t30 = (v3654 >> (zext<64>(extract<7:0>(v3645)) & 0x3f))
   t31 = (v3661 ^ v3639)
   t32 = (v3668 * v3617)
   t33 = (v3675 ^ v3529)
   t34 = (v3686 ^ v3679)
   t35 = (v3688 | v3610)
   t36 = concat(0x0, ((v3707 == 1) ? 0x1 : 0x0))
   t37 = (v3713 ^ v3711)
   t38 = (v3715 * v3711)
   t39 = (v3726 >> 0x3c)
   t40 = (v3735 >> 0x20)
   t41 = (v3737 >> (zext<64>(extract<7:0>(v3728)) & 0x3f))
   t42 = (v3744 ^ v3722)
   t43 = (v3751 * v3711)
   t44 = (v3758 ^ v3529)
   t45 = concat(0x0, ((v3777 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3783)
   t47 = (v3804 ^ v3802)
   t48 = (v3806 * v3802)
   t49 = (v3817 >> 0x3c)
   t50 = (v3826 >> 0x20)
   t51 = (v3828 >> (zext<64>(extract<7:0>(v3819)) & 0x3f))
   t52 = (v3844 ^ v3842)
   t53 = (v3846 * v3842)
   t54 = (v3857 >> 0x3c)
   t55 = (v3866 >> 0x20)
   t56 = (v3868 >> (zext<64>(extract<7:0>(v3859)) & 0x3f))
   t57 = (v3835 ^ v3813)
   t58 = (v3882 * v3802)
   t59 = (v3875 ^ v3853)
   t60 = (v3893 * v3842)
   t61 = (v3900 ^ v3889)
   t62 = (v3911 ^ v3904)
   t63 = (v3922 ^ v3920)
   t64 = (v3924 * v3920)
   t65 = (v3935 >> 0x3c)
   t66 = (v3944 >> 0x20)
   t67 = (v3946 >> (zext<64>(extract<7:0>(v3937)) & 0x3f))
   t68 = (v3953 ^ v3931)
   t69 = (v3960 * v3920)
   t70 = (v3967 ^ v3889)
   t71 = (v3978 ^ v3971)
   t72 = (v3542 * v3784)
   t73 = (v4011 - v3987)
   t74 = (v3980 | v3913)
   t75 = concat(extract<63:8>(v3913), ((v4030 == 1) ? 0x1 : 0x0))
   t76 = (v4036 ^ v4034)
   t77 = (v4051 * v4034)
   t78 = (v4062 >> 0x3c)
   t79 = (v4071 >> 0x20)
   t80 = (v4073 >> (zext<64>(extract<7:0>(v4064)) & 0x3f))
   t81 = (v4080 ^ v4058)
   t82 = (v4087 * v4034)
   t83 = concat(0x0, (0x1 & ((v4030 == 1) ? 0x1 : 0x0)))
   t84 = (v4094 ^ v3889)
   t85 = concat(0x0, ((v4127 == 1) ? 0x1 : 0x0))
   t86 = (v4135 ^ v4133)
   t87 = (v4137 * v4133)
   t88 = (v4148 >> 0x3c)
   t89 = (v4157 >> 0x20)
   t90 = (v4159 >> (zext<64>(extract<7:0>(v4150)) & 0x3f))
   t91 = zext<?>(v4174)
   t92 = zext<?>(v4177)
   t93 = (v4166 ^ v4144)
   t94 = (v4196 * v4133)
   t95 = (v4203 ^ v3889)
   t96 = (v4021 + v3987)
   t97 = (v4233 - v4225)
   t98 = (v4243 + v4235)
   t99 = (v4245 * v4178)
  t100 = (v4253 + v4225)
  t101 = (v4269 ^ v4265)
  t102 = (v4271 * v4265)
  t103 = (v4282 >> 0x3c)
  t104 = (v4291 >> 0x20)
  t105 = (v4293 >> (zext<64>(extract<7:0>(v4284)) & 0x3f))
  t106 = (v4309 ^ v4307)
  t107 = (v4313 * v4307)
  t108 = (v4324 >> 0x3c)
  t109 = (v4333 >> 0x20)
  t110 = (v4335 >> (zext<64>(extract<7:0>(v4326)) & 0x3f))
  t111 = (v4300 ^ v4278)
  t112 = (v4349 * v4265)
  t113 = (v4342 ^ v4320)
  t114 = (v4360 * v4307)
  t115 = (v4356 ^ v4367)
  t116 = (v4378 ^ v4371)
  t117 = (v4389 ^ v4387)
  t118 = (v4391 * v4387)
  t119 = (v4402 >> 0x3c)
  t120 = (v4411 >> 0x20)
  t121 = (v4413 >> (zext<64>(extract<7:0>(v4404)) & 0x3f))
  t122 = (v4420 ^ v4398)
  t123 = (v4427 * v4387)
  t124 = (v4434 ^ v4367)
  t125 = (v4445 ^ v4438)
  t126 = (v4456 ^ v4454)
  t127 = (v4460 * v4454)
  t128 = (v4471 >> 0x3c)
  t129 = (v4480 >> 0x20)
  t130 = (v4482 >> (zext<64>(extract<7:0>(v4473)) & 0x3f))
  t131 = (v4447 | v4380)
  t132 = (v4489 ^ v4467)
  t133 = (v4503 * v4454)
  t134 = (v4510 ^ v4367)
  t135 = (v4521 ^ v4514)
  t136 = (v4554 - v4257)
  t137 = (v4523 | v4496)
  t138 = concat(0x0, ((v4586 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v4592)
  t140 = (v4615 ^ v4613)
  t141 = (v4617 * v4613)
  t142 = (v4628 >> 0x3c)
  t143 = (v4637 >> 0x20)
  t144 = (v4639 >> (zext<64>(extract<7:0>(v4630)) & 0x3f))
  t145 = (v4646 ^ v4624)
  t146 = (v4653 * v4613)
  t147 = (v4660 ^ v4367)
  t148 = (v4664 - v4257)
  t149 = (v4671 - v4577)
  t150 = (v4687 + v4679)
  t151 = (v4699 ^ v4697)
  t152 = (v4701 * v4697)
  t153 = (v4712 >> 0x3c)
  t154 = (v4721 >> 0x20)
  t155 = (v4723 >> (zext<64>(extract<7:0>(v4714)) & 0x3f))
  t156 = (v4730 ^ v4708)
  t157 = (v4746 ^ v4744)
  t158 = (v4748 * v4744)
  t159 = (v4759 >> 0x3c)
  t160 = (v4768 >> 0x20)
  t161 = (v4770 >> (zext<64>(extract<7:0>(v4761)) & 0x3f))
  t162 = (v4737 * v4697)
  t163 = (v4777 ^ v4755)
  t164 = (v4788 * v4744)
  t165 = (v4795 ^ v4784)
  t166 = (v4808 ^ v4806)
  t167 = (v4810 * v4806)
  t168 = (v4821 >> 0x3c)
  t169 = (v4830 >> 0x20)
  t170 = (v4832 >> (zext<64>(extract<7:0>(v4823)) & 0x3f))
  t171 = (v4846 ^ v4799)
  t172 = (v4839 ^ v4817)
  t173 = (v4855 * v4806)
  t174 = (v4862 ^ v4784)
  t175 = (v4873 ^ v4866)
  t176 = (v4875 | v4848)
  t177 = (v4891 ^ v4889)
  t178 = (v4893 * v4889)
  t179 = (v4904 >> 0x3c)
  t180 = (v4913 >> 0x20)
  t181 = (v4915 >> (zext<64>(extract<7:0>(v4906)) & 0x3f))
  t182 = (v4922 ^ v4900)
  t183 = (v4929 * v4889)
  t184 = (v4936 ^ v4784)
  t185 = (v4947 ^ v4940)
  t186 = (v4689 * v4600)
  t187 = (v4577 + v4956)
  t188 = (v4971 + v4257)
  t189 = (v4981 - v4973)
  t190 = (v4949 | v4882)
  t191 = concat(0x0, ((v5020 == 1) ? 0x1 : 0x0))
  t192 = (v5028 ^ v5026)
  t193 = (v5030 * v5026)
  t194 = (v5041 >> 0x3c)
  t195 = (v5050 >> 0x20)
  t196 = zext<?>(v5059)
  t197 = (v5052 >> (zext<64>(extract<7:0>(v5043)) & 0x3f))
  t198 = (v5062 ^ v5037)
  t199 = (v5076 * v5026)
  t200 = (v5083 ^ v4784)
  t201 = (v5087 - v4257)
  t202 = (v5105 - v4577)
  t203 = (v5113 - v4956)
  t204 = (v5137 + v5129)
  t205 = (v4973 + v2794)
  t206 = (v5163 + v5155)
  t207 = (v5222 | v5213)
  t208 = (v5240 | v5247)
  t209 = (v5249 | v5231)
  t210 = (v5256 | v5263)
  t211 = (v5272 * v5265)
  t212 = (v5278 + v5274)
  t213 = (v5318 * v5320)
  t214 = (v5381 * v5326)
  t215 = (v5280 * v5395)
  t216 = (v5395 - v5387)
  t217 = (v5383 + v5420)
  t218 = (v5326 - v5424)
  t219 = (v5322 - v5387)
  t220 = (v5387 + v5420)
  t221 = (v5440 - v5420)
  t222 = (v5432 * v5458)
  t223 = (v5448 + v5476)
  t224 = (v5450 - v5476)
  t225 = (v5512 * v5514)
  t226 = (v5520 * v5514)
  t227 = (v5528 * v5526)
  t228 = (v5530 + v5516)
  t229 = (v5542 * v5514)
  t230 = (v5544 + v3082)
  t231 = (v5522 * v5510)
  t232 = (v5560 | v5238)
  t233 = (v5548 + v5556)
  t234 = (v5571 * v5562)
  t235 = (v5514 * v5526)
  t236 = (v5583 + v5556)
  t237 = (v5534 + v5579)
  t238 = (v5587 - v5579)
  t239 = (v5603 * v5613)
  t240 = (v5622 + v5595)
  t241 = (v5670 * v5672)
  t242 = (v5660 & v5690)
  t243 = (v5708 >> 0x2a)
  t244 = zext<?>(v5726)
  t245 = zext<?>(v5742)
  t246 = zext<?>(v5766)
  t247 = (v5767 << 0x2a)
  t248 = (v5789 - v5782)
  t249 = (v5808 | v5815)
  t250 = (v5817 | v5824)
  t251 = (v5826 * v5791)
  t252 = (v5833 + v5782)
  t253 = (v5884 * v5869)
  t254 = (v5922 * v5918)
  t255 = (v5928 * v5918)
  t256 = (v5924 + v5916)
  t257 = (v5942 * v5916)
  t258 = (v5944 + v5930)
  t259 = (v5948 * v5824)
  t260 = (v5934 + v5956)
  t261 = (v5930 - v5956)
  t262 = (v5976 * v5916)
  t263 = (v5224 * v5968)
  t264 = (v5978 + v5968)
  t265 = (v5960 + v5982)
  t266 = (v5986 - v5982)
  t267 = (v6022 * v5649)
  t268 = (v6044 & v6040)
  t269 = (v6046 + v6046)
  t270 = (v6040 + v6042)
  t271 = (v6061 - v6053)
  t272 = (v6079 & v5690)
  t273 = (v6069 & v5690)
  t274 = (v6071 & v5690)
  t275 = (v5374 * v6108)
  t276 = (v6120 >> 0x2a)
  t277 = (v6042 >> 0x29)
  t278 = zext<?>(v6136)
  t279 = concat(0x0, (((~(v6155) & ~(v6159)) == 1) ? 0x1 : 0x0))
  t280 = zext<?>(v6163)
  t281 = zext<?>(v6279)
  t282 = zext<?>(v6301)
  t283 = zext<?>(v6310)
  t284 = (v6311 << 0x2a)
  t285 = (v6095 - v6326)
  t286 = (v6334 + v6319)
  t287 = (v6116 + v6352)
  t288 = (v6108 - v6356)
  t289 = (v6364 * v5458)
  t290 = (v6376 * v6102)
  t291 = (v6378 - v6326)
  t292 = (v6382 - v6352)
  t293 = (v6352 + v6326)
  t294 = (v6390 - v6372)
  t295 = (v6398 + v6372)
  t296 = (v6447 + v4207)
  t297 = (v6449 * v6457)
  t298 = (v6463 - v6459)
  t299 = (v6479 - v6459)
  t300 = (v6499 + v6497)
  t301 = (v6459 + v2794)
  t302 = (v6525 + v6517)
  t303 = (v6558 * v6560)
  t304 = (v6566 * v6560)
  t305 = (v6572 + v6568)
  t306 = (v6568 - v6582)
  t307 = (v6594 + v6586)
  t308 = (v6596 * v6457)
  t309 = (v6586 - v6604)
  t310 = (v6616 + v6608)
  t311 = (v6608 - v6626)
  t312 = (v6638 + v6630)
  t313 = (v6640 * v4593)
  t314 = (v6630 - v6648)
  t315 = (v6660 + v6652)
  t316 = (v6682 + v6674)
  t317 = (v6562 + v2809)
  t318 = (v6696 + v6582)
  t319 = (v6704 + v6604)
  t320 = (v6712 + v6626)
  t321 = (v6720 + v6648)
  t322 = (v6752 + v6744)
  t323 = (v6754 + v5190)
  t324 = (v6910 * v6908)
  t325 = (v6916 >> 0x20)
  t326 = (v6925 >> 0x3c)
  t327 = (v6918 >> (zext<64>(extract<7:0>(v6927)) & 0x3f))
  t328 = (v6934 ^ v6912)
  t329 = (v6941 * v6908)
  t330 = (v6948 ^ v6852)
  t331 = concat(extract<63:8>(v6846), vip_ctx_208)
  t332 = (v6963 * v6952)
  t333 = (v6969 ^ v6852)
  t334 = (v6971 ^ v6965)
  t335 = (v6985 * v6952)
  t336 = (v6991 - v6987)
  t337 = extract<63:56>(v2048)
  t338 = extract<55:48>(v2048)
  t339 = extract<47:40>(v2048)
  t340 = extract<39:32>(v2048)
  t341 = extract<31:24>(v2048)
  t342 = extract<23:16>(v2048)
  t343 = extract<15:8>(v2048)
  t344 = extract<63:56>(v2050)
  t345 = extract<55:48>(v2050)
  t346 = extract<47:40>(v2050)
  t347 = extract<39:32>(v2050)
  t348 = extract<31:24>(v2050)
  t349 = extract<23:16>(v2050)
  t350 = extract<15:8>(v2050)
  t351 = extract<63:56>(v2054)
  t352 = extract<55:48>(v2054)
  t353 = extract<47:40>(v2054)
  t354 = extract<39:32>(v2054)
  t355 = extract<31:24>(v2054)
  t356 = extract<23:16>(v2054)
  t357 = extract<15:8>(v2054)
  t358 = extract<63:56>(v2058)
  t359 = extract<55:48>(v2058)
  t360 = extract<47:40>(v2058)
  t361 = extract<39:32>(v2058)
  t362 = extract<31:24>(v2058)
  t363 = extract<23:16>(v2058)
  t364 = extract<15:8>(v2058)
  t365 = extract<63:56>(v2056)
  t366 = extract<55:48>(v2056)
  t367 = extract<47:40>(v2056)
  t368 = extract<39:32>(v2056)
  t369 = extract<31:24>(v2056)
  t370 = extract<23:16>(v2056)
  t371 = extract<15:8>(v2056)
  t372 = extract<63:56>(v2051)
  t373 = extract<55:48>(v2051)
  t374 = extract<47:40>(v2051)
  t375 = extract<39:32>(v2051)
  t376 = extract<31:24>(v2051)
  t377 = extract<23:16>(v2051)
  t378 = extract<15:8>(v2051)
  t379 = extract<63:56>(v2053)
  t380 = extract<55:48>(v2053)
  t381 = extract<47:40>(v2053)
  t382 = extract<39:32>(v2053)
  t383 = extract<31:24>(v2053)
  t384 = extract<23:16>(v2053)
  t385 = extract<15:8>(v2053)
  t386 = extract<63:56>(v2055)
  t387 = extract<55:48>(v2055)
  t388 = extract<47:40>(v2055)
  t389 = extract<39:32>(v2055)
  t390 = extract<31:24>(v2055)
  t391 = extract<23:16>(v2055)
  t392 = extract<15:8>(v2055)
  t393 = extract<63:56>(v2057)
  t394 = extract<55:48>(v2057)
  t395 = extract<47:40>(v2057)
  t396 = extract<39:32>(v2057)
  t397 = extract<31:24>(v2057)
  t398 = extract<23:16>(v2057)
  t399 = extract<15:8>(v2057)
  t400 = extract<63:56>(v2403)
  t401 = extract<55:48>(v2403)
  t402 = extract<47:40>(v2403)
  t403 = extract<39:32>(v2403)
  t404 = extract<31:24>(v2403)
  t405 = extract<23:16>(v2403)
  t406 = extract<15:8>(v2403)
  t407 = extract<63:56>(v2059)
  t408 = extract<55:48>(v2059)
  t409 = extract<47:40>(v2059)
  t410 = extract<39:32>(v2059)
  t411 = extract<31:24>(v2059)
  t412 = extract<23:16>(v2059)
  t413 = extract<15:8>(v2059)
  t414 = extract<63:56>(v2049)
  t415 = extract<55:48>(v2049)
  t416 = extract<47:40>(v2049)
  t417 = extract<39:32>(v2049)
  t418 = extract<31:24>(v2049)
  t419 = extract<23:16>(v2049)
  t420 = extract<15:8>(v2049)
  t421 = extract<63:56>(v3002)
  t422 = extract<55:48>(v3002)
  t423 = extract<47:40>(v3002)
  t424 = extract<39:32>(v3002)
  t425 = extract<31:24>(v3002)
  t426 = extract<23:16>(v3002)
  t427 = extract<15:8>(v3002)
  t428 = extract<63:56>(v3015)
  t429 = extract<55:48>(v3015)
  t430 = extract<47:40>(v3015)
  t431 = extract<39:32>(v3015)
  t432 = extract<31:24>(v3015)
  t433 = extract<23:16>(v3015)
  t434 = extract<15:8>(v3015)
  t435 = extract<63:56>(v3043)
  t436 = extract<55:48>(v3043)
  t437 = extract<47:40>(v3043)
  t438 = extract<39:32>(v3043)
  t439 = extract<31:24>(v3043)
  t440 = extract<23:16>(v3043)
  t441 = extract<15:8>(v3043)
  t442 = extract<63:56>(v3056)
  t443 = extract<55:48>(v3056)
  t444 = extract<47:40>(v3056)
  t445 = extract<39:32>(v3056)
  t446 = extract<31:24>(v3056)
  t447 = extract<23:16>(v3056)
  t448 = extract<15:8>(v3056)
  t449 = extract<63:56>(v3084)
  t450 = extract<55:48>(v3084)
  t451 = extract<47:40>(v3084)
  t452 = extract<39:32>(v3084)
  t453 = extract<31:24>(v3084)
  t454 = extract<23:16>(v3084)
  t455 = extract<15:8>(v3084)
  t456 = extract<63:56>(v3097)
  t457 = extract<55:48>(v3097)
  t458 = extract<47:40>(v3097)
  t459 = extract<39:32>(v3097)
  t460 = extract<31:24>(v3097)
  t461 = extract<23:16>(v3097)
  t462 = extract<15:8>(v3097)
  t463 = extract<63:56>(v3112)
  t464 = extract<55:48>(v3112)
  t465 = extract<47:40>(v3112)
  t466 = extract<39:32>(v3112)
  t467 = extract<31:24>(v3112)
  t468 = extract<23:16>(v3112)
  t469 = extract<15:8>(v3112)
  t470 = extract<63:56>(v3110)
  t471 = extract<55:48>(v3110)
  t472 = extract<47:40>(v3110)
  t473 = extract<39:32>(v3110)
  t474 = extract<31:24>(v3110)
  t475 = extract<23:16>(v3110)
  t476 = extract<15:8>(v3110)
  t477 = (v3762 - v3769)
  t478 = (extract<31:0>(v3781) & extract<31:0>(v3709))
  t479 = extract<63:56>(v3784)
  t480 = extract<55:48>(v3784)
  t481 = extract<47:40>(v3784)
  t482 = extract<39:32>(v3784)
  t483 = extract<31:24>(v3783)
  t484 = extract<23:16>(v3783)
  t485 = extract<15:8>(v3783)
  t486 = extract<63:56>(v3082)
  t487 = extract<55:48>(v3082)
  t488 = extract<47:40>(v3082)
  t489 = extract<39:32>(v3082)
  t490 = extract<31:24>(v3082)
  t491 = extract<23:16>(v3082)
  t492 = extract<15:8>(v3082)
  t493 = (v4105 - v4112)
  t494 = (0x1 & ((v4030 == 1) ? 0x1 : 0x0))
  t495 = zext<?>(v4173)
  t496 = (extract<31:0>(v4131) & v4174)
  t497 = extract<63:56>(v4178)
  t498 = extract<55:48>(v4178)
  t499 = extract<47:40>(v4178)
  t500 = extract<39:32>(v4178)
  t501 = extract<31:24>(v4177)
  t502 = extract<23:16>(v4177)
  t503 = extract<15:8>(v4177)
  t504 = extract<63:56>(v4207)
  t505 = extract<55:48>(v4207)
  t506 = extract<47:40>(v4207)
  t507 = extract<39:32>(v4207)
  t508 = extract<31:24>(v4207)
  t509 = extract<23:16>(v4207)
  t510 = extract<15:8>(v4207)
  t511 = (extract<31:0>(v4590) & 0x1)
  t512 = extract<63:56>(v4593)
  t513 = extract<55:48>(v4593)
  t514 = extract<47:40>(v4593)
  t515 = extract<39:32>(v4593)
  t516 = extract<31:24>(v4592)
  t517 = extract<23:16>(v4592)
  t518 = extract<15:8>(v4592)
  t519 = extract<31:0>(v5043)
  t520 = extract<63:56>(v5087)
  t521 = extract<55:48>(v5087)
  t522 = extract<47:40>(v5087)
  t523 = extract<39:32>(v5087)
  t524 = extract<31:24>(v5087)
  t525 = extract<23:16>(v5087)
  t526 = extract<15:8>(v5087)
  t527 = extract<63:56>(v5190)
  t528 = extract<55:48>(v5190)
  t529 = extract<47:40>(v5190)
  t530 = extract<39:32>(v5190)
  t531 = extract<31:24>(v5190)
  t532 = extract<23:16>(v5190)
  t533 = extract<15:8>(v5190)
  t534 = extract<63:56>(v5397)
  t535 = extract<55:48>(v5397)
  t536 = extract<47:40>(v5397)
  t537 = extract<39:32>(v5397)
  t538 = extract<31:24>(v5397)
  t539 = extract<23:16>(v5397)
  t540 = extract<15:8>(v5397)
  t541 = extract<63:56>(v5458)
  t542 = extract<55:48>(v5458)
  t543 = extract<47:40>(v5458)
  t544 = extract<39:32>(v5458)
  t545 = extract<63:56>(v5626)
  t546 = extract<55:48>(v5626)
  t547 = extract<47:40>(v5626)
  t548 = extract<39:32>(v5626)
  t549 = extract<31:24>(v5626)
  t550 = extract<23:16>(v5626)
  t551 = extract<15:8>(v5626)
  t552 = extract<31:0>(v5710)
  t553 = (extract<31:0>(v5710) + zext<?>(v5736))
  t554 = (v5742 - (v5726 + zext<?>(v5760)))
  t555 = extract<63:56>(v5837)
  t556 = extract<55:48>(v5837)
  t557 = extract<47:40>(v5837)
  t558 = extract<39:32>(v5837)
  t559 = extract<31:24>(v5837)
  t560 = extract<23:16>(v5837)
  t561 = extract<15:8>(v5837)
  t562 = extract<63:56>(v5895)
  t563 = extract<55:48>(v5895)
  t564 = extract<47:40>(v5895)
  t565 = extract<39:32>(v5895)
  t566 = extract<31:24>(v5895)
  t567 = extract<23:16>(v5895)
  t568 = extract<15:8>(v5895)
  t569 = (extract<31:0>(v6129) & 0x327f9e)
  t570 = (v6095 - v6088)
  t571 = (extract<31:0>(v6161) | v6136)
  t572 = (v6088 - v6081)
  t573 = extract<63:56>(v6179)
  t574 = extract<55:48>(v6179)
  t575 = extract<47:40>(v6179)
  t576 = extract<39:32>(v6179)
  t577 = extract<31:24>(v6179)
  t578 = extract<23:16>(v6179)
  t579 = extract<15:8>(v6179)
  t580 = extract<63:56>(v5502)
  t581 = extract<55:48>(v5502)
  t582 = extract<47:40>(v5502)
  t583 = extract<39:32>(v5502)
  t584 = extract<31:24>(v5502)
  t585 = extract<23:16>(v5502)
  t586 = extract<15:8>(v5502)
  t587 = extract<63:56>(v6205)
  t588 = extract<55:48>(v6205)
  t589 = extract<47:40>(v6205)
  t590 = extract<39:32>(v6205)
  t591 = extract<31:24>(v6205)
  t592 = extract<23:16>(v6205)
  t593 = extract<15:8>(v6205)
  t594 = extract<63:56>(v6218)
  t595 = extract<55:48>(v6218)
  t596 = extract<47:40>(v6218)
  t597 = extract<39:32>(v6218)
  t598 = extract<31:24>(v6218)
  t599 = extract<23:16>(v6218)
  t600 = extract<15:8>(v6218)
  t601 = extract<63:56>(v5682)
  t602 = extract<55:48>(v5682)
  t603 = extract<47:40>(v5682)
  t604 = extract<39:32>(v5682)
  t605 = extract<31:24>(v5682)
  t606 = extract<23:16>(v5682)
  t607 = extract<15:8>(v5682)
  t608 = extract<63:56>(v6242)
  t609 = extract<55:48>(v6242)
  t610 = extract<47:40>(v6242)
  t611 = extract<39:32>(v6242)
  t612 = extract<31:24>(v6242)
  t613 = extract<23:16>(v6242)
  t614 = extract<15:8>(v6242)
  t615 = extract<63:56>(v6255)
  t616 = extract<55:48>(v6255)
  t617 = extract<47:40>(v6255)
  t618 = extract<39:32>(v6255)
  t619 = extract<31:24>(v6255)
  t620 = extract<23:16>(v6255)
  t621 = extract<15:8>(v6255)
  t622 = extract<63:56>(v6014)
  t623 = extract<55:48>(v6014)
  t624 = extract<47:40>(v6014)
  t625 = extract<39:32>(v6014)
  t626 = extract<31:24>(v6014)
  t627 = extract<23:16>(v6014)
  t628 = extract<15:8>(v6014)
  t629 = (extract<31:0>(v6122) + zext<?>(v6173))
  t630 = extract<63:56>(v6032)
  t631 = extract<55:48>(v6032)
  t632 = extract<47:40>(v6032)
  t633 = extract<39:32>(v6032)
  t634 = extract<31:24>(v6032)
  t635 = extract<23:16>(v6032)
  t636 = extract<15:8>(v6032)
  t637 = (v6279 - v6163)
  t638 = (v6301 + 0x193fcf)
  t639 = extract<63:56>(v6428)
  t640 = extract<55:48>(v6428)
  t641 = extract<47:40>(v6428)
  t642 = extract<39:32>(v6428)
  t643 = extract<31:24>(v6428)
  t644 = extract<23:16>(v6428)
  t645 = extract<15:8>(v6428)
  t646 = extract<63:56>(v6539)
  t647 = extract<55:48>(v6539)
  t648 = extract<47:40>(v6539)
  t649 = extract<39:32>(v6539)
  t650 = extract<31:24>(v6539)
  t651 = extract<23:16>(v6539)
  t652 = extract<15:8>(v6539)
  t653 = extract<63:56>(v6816)
  t654 = extract<55:48>(v6816)
  t655 = extract<47:40>(v6816)
  t656 = extract<39:32>(v6816)
  t657 = extract<31:24>(v6816)
  t658 = extract<23:16>(v6816)
  t659 = extract<15:8>(v6816)
  t660 = extract<63:56>(v6846)
  t661 = extract<55:48>(v6846)
  t662 = extract<47:40>(v6846)
  t663 = extract<39:32>(v6846)
  t664 = extract<31:24>(v6846)
  t665 = extract<23:16>(v6846)
  t666 = extract<15:8>(v6846)
  t667 = extract<7:0>(v6987)
  t668 = (0x2 * extract<7:0>(v6987))
  t669 = (0x3 * extract<7:0>(v6987))
  t670 = (0x4 * extract<7:0>(v6987))
  t671 = (0x5 * extract<7:0>(v6987))
  t672 = (0x6 * extract<7:0>(v6987))
  t673 = (0x7 * extract<7:0>(v6987))
  t674 = (0x8 * extract<7:0>(v6987))
  t675 = (0x9 * extract<7:0>(v6987))
  t676 = (0xa * extract<7:0>(v6987))
  t677 = (0xb * extract<7:0>(v6987))
  t678 = (0xc * extract<7:0>(v6987))
  t679 = (0xd * extract<7:0>(v6987))
  t680 = (0xe * extract<7:0>(v6987))
  t681 = (0xf * extract<7:0>(v6987))
  t682 = (0x10 * extract<7:0>(v6987))
  t683 = (0x11 * extract<7:0>(v6987))
  t684 = (0x12 * extract<7:0>(v6987))
  t685 = (0x13 * extract<7:0>(v6987))
  t686 = (0x14 * extract<7:0>(v6987))
  t687 = (0x15 * extract<7:0>(v6987))
  t688 = (0x16 * extract<7:0>(v6987))
  t689 = (0x17 * extract<7:0>(v6987))
  t690 = (0x18 * extract<7:0>(v6987))
  t691 = (0x19 * extract<7:0>(v6987))
  t692 = (0x1a * extract<7:0>(v6987))
  t693 = (0x1b * extract<7:0>(v6987))
  t694 = (0x1c * extract<7:0>(v6987))
  t695 = (0x1d * extract<7:0>(v6987))
  t696 = (0x1e * extract<7:0>(v6987))
  t697 = (0x1f * extract<7:0>(v6987))
  t698 = (0x20 * extract<7:0>(v6987))
  t699 = (0x21 * extract<7:0>(v6987))
  t700 = (0x22 * extract<7:0>(v6987))
  t701 = (0x23 * extract<7:0>(v6987))
  t702 = (0x24 * extract<7:0>(v6987))
  t703 = (0x25 * extract<7:0>(v6987))
  t704 = (0x26 * extract<7:0>(v6987))
  t705 = (0x27 * extract<7:0>(v6987))
  t706 = (0x28 * extract<7:0>(v6987))
  t707 = (0x29 * extract<7:0>(v6987))
  t708 = (0x2a * extract<7:0>(v6987))
  t709 = (0x2b * extract<7:0>(v6987))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141183d90: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1401db77a: mov rbp, rsp
    rbp = v2770;

    // 0x1401db784: mov r11, r12
    r11 = v2673;

    // 0x1401db787: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1401db792: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1401db79a: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1401db7a2: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1401db809: mov rbx, r9
    rbx = v2907;

    // 0x1401db81d: mov rdi, rdx
    rdi = v2932;

    // 0x1401db830: mov rdi, rbx
    rdi = v2909;

    // 0x1401db833: or rdi, rsi
    rdi = v2869;

    // 0x1401db836: imul r9, rdi
    r9 = v2952;

    // 0x1401db840: mov rbx, r11
    rbx = v2792;

    // 0x1401db84a: mov r9, qword ptr [r11 + 8]
    r9 = v2048;

    // 0x1401db852: mov r9, qword ptr [r11 + 0x30]
    r9 = v2050;

    // 0x1401db862: mov r11, qword ptr [r11 + 0x50]
    r11 = v2054;

    // 0x1401db866: mov r9, qword ptr [rbx + 0x88]
    r9 = v2058;

    // 0x1401db871: mov r9, qword ptr [rbx + 0xe8]
    r9 = v2051;

    // 0x1401db88d: mov r14, qword ptr [rbx + 0xf8]
    r14 = v2053;

    // 0x1401db894: mov r9, qword ptr [rbx + 0x100]
    r9 = v2055;

    // 0x1401db8a2: mov r9, qword ptr [rbx + 0x120]
    r9 = v2057;

    // 0x1401db8b0: mov r15, qword ptr [rbx + 0x158]
    r15 = v2059;

    // 0x1401db8b7: mov r9, qword ptr [rbx + 0x170]
    r9 = v2049;

    // 0x1401db8f4: imul r9, rdi
    r9 = v3159;

    // 0x1401db947: imul rdx, r12
    rdx = v3232;

    // 0x1401db95f: imul rax, rsi
    rax = v3271;

    // 0x1401db9b8: imul rdi, rsi
    rdi = v3360;

    // 0x1401db9df: mov r9, r15
    r9 = v3110;

    // 0x1401db9e2: xor r9, rax
    r9 = t1;

    // 0x1401db9e5: imul r9, rax
    r9 = t2;

    // 0x1401db9e9: mov rcx, r9
    rcx = v3442;

    // 0x1401db9ec: shr rcx, 0x3c
    rcx = t3;

    // 0x1401db9f0: mov rdx, r9
    rdx = v3442;

    // 0x1401db9f3: shr rdx, 0x20
    rdx = t4;

    // 0x1401db9f7: shr rdx, cl
    rdx = t5;

    // 0x1401dba04: mov rbx, r15
    rbx = v3110;

    // 0x1401dba07: xor rbx, r10
    rbx = t6;

    // 0x1401dba0a: imul rbx, r10
    rbx = t7;

    // 0x1401dba0e: mov rcx, rbx
    rcx = v3482;

    // 0x1401dba11: shr rcx, 0x3c
    rcx = t8;

    // 0x1401dba15: mov rdi, rbx
    rdi = v3482;

    // 0x1401dba18: shr rdi, 0x20
    rdi = t9;

    // 0x1401dba1c: shr rdi, cl
    rdi = t10;

    // 0x1401dba1f: xor rdx, r9
    rdx = t11;

    // 0x1401dba22: imul rdx, rax
    rdx = t12;

    // 0x1401dba26: xor rdi, rbx
    rdi = t13;

    // 0x1401dba29: imul rdi, r10
    rdi = t14;

    // 0x1401dba2d: xor rdx, rdi
    rdx = t15;

    // 0x1401dba3a: add rsi, rdx
    rsi = t16;

    // 0x1401dba47: mov r9, r15
    r9 = v3110;

    // 0x1401dba4a: xor r9, rdx
    r9 = t17;

    // 0x1401dba4d: imul r9, rdx
    r9 = t18;

    // 0x1401dba51: mov rcx, r9
    rcx = v3561;

    // 0x1401dba54: shr rcx, 0x3c
    rcx = t19;

    // 0x1401dba58: mov r10, r9
    r10 = v3561;

    // 0x1401dba5b: shr r10, 0x20
    r10 = t20;

    // 0x1401dba5f: shr r10, cl
    r10 = t21;

    // 0x1401dba62: xor r10, r9
    r10 = t22;

    // 0x1401dba65: imul r10, rdx
    r10 = t23;

    // 0x1401dba69: xor r10, rdi
    r10 = t24;

    // 0x1401dba76: xor r9, r10
    r9 = t25;

    // 0x1401dba83: mov r10, r15
    r10 = v3110;

    // 0x1401dba8d: xor r10, rdx
    r10 = t26;

    // 0x1401dba90: imul r10, rdx
    r10 = t27;

    // 0x1401dba94: mov rcx, r10
    rcx = v3639;

    // 0x1401dba97: shr rcx, 0x3c
    rcx = t28;

    // 0x1401dba9b: mov rbx, r10
    rbx = v3639;

    // 0x1401dba9e: shr rbx, 0x20
    rbx = t29;

    // 0x1401dbaa2: shr rbx, cl
    rbx = t30;

    // 0x1401dbaa5: xor rbx, r10
    rbx = t31;

    // 0x1401dbaa8: imul rbx, rdx
    rbx = t32;

    // 0x1401dbaac: xor rbx, rdi
    rbx = t33;

    // 0x1401dbab9: xor rcx, rbx
    rcx = t34;

    // 0x1401dbabe: or rcx, r9
    rcx = t35;

    // 0x1401dbac1: sete dl
    rdx = t36;

    // 0x1401dbace: mov r10, r15
    r10 = v3110;

    // 0x1401dbad1: xor r10, r9
    r10 = t37;

    // 0x1401dbad4: imul r10, r9
    r10 = t38;

    // 0x1401dbad8: mov rcx, r10
    rcx = v3722;

    // 0x1401dbadb: shr rcx, 0x3c
    rcx = t39;

    // 0x1401dbadf: mov rbx, r10
    rbx = v3722;

    // 0x1401dbae2: shr rbx, 0x20
    rbx = t40;

    // 0x1401dbae6: shr rbx, cl
    rbx = t41;

    // 0x1401dbae9: xor rbx, r10
    rbx = t42;

    // 0x1401dbaec: imul rbx, r9
    rbx = t43;

    // 0x1401dbaf0: xor rbx, rdi
    rbx = t44;

    // 0x1401dbb05: sete al
    rax = t45;

    // 0x1401dbb08: and eax, edx
    rax = t46;

    // 0x1401dbb18: mov r9, r14
    r9 = v3082;

    // 0x1401dbb1b: xor r9, rdx
    r9 = t47;

    // 0x1401dbb1e: imul r9, rdx
    r9 = t48;

    // 0x1401dbb22: mov rcx, r9
    rcx = v3813;

    // 0x1401dbb25: shr rcx, 0x3c
    rcx = t49;

    // 0x1401dbb29: mov rdi, r9
    rdi = v3813;

    // 0x1401dbb2c: shr rdi, 0x20
    rdi = t50;

    // 0x1401dbb30: shr rdi, cl
    rdi = t51;

    // 0x1401dbb3d: mov rbx, r14
    rbx = v3082;

    // 0x1401dbb40: xor rbx, r10
    rbx = t52;

    // 0x1401dbb43: imul rbx, r10
    rbx = t53;

    // 0x1401dbb47: mov rcx, rbx
    rcx = v3853;

    // 0x1401dbb4a: shr rcx, 0x3c
    rcx = t54;

    // 0x1401dbb4e: mov r15, rbx
    r15 = v3853;

    // 0x1401dbb51: shr r15, 0x20
    r15 = t55;

    // 0x1401dbb55: shr r15, cl
    r15 = t56;

    // 0x1401dbb58: xor rdi, r9
    rdi = t57;

    // 0x1401dbb5b: imul rdi, rdx
    rdi = t58;

    // 0x1401dbb5f: xor r15, rbx
    r15 = t59;

    // 0x1401dbb62: imul r15, r10
    r15 = t60;

    // 0x1401dbb66: xor r15, rdi
    r15 = t61;

    // 0x1401dbb73: xor rdx, r15
    rdx = t62;

    // 0x1401dbb80: mov r10, r14
    r10 = v3082;

    // 0x1401dbb83: xor r10, r9
    r10 = t63;

    // 0x1401dbb86: imul r10, r9
    r10 = t64;

    // 0x1401dbb8a: mov rcx, r10
    rcx = v3931;

    // 0x1401dbb8d: shr rcx, 0x3c
    rcx = t65;

    // 0x1401dbb91: mov rbx, r10
    rbx = v3931;

    // 0x1401dbb94: shr rbx, 0x20
    rbx = t66;

    // 0x1401dbb98: shr rbx, cl
    rbx = t67;

    // 0x1401dbb9b: xor rbx, r10
    rbx = t68;

    // 0x1401dbb9e: imul rbx, r9
    rbx = t69;

    // 0x1401dbba2: xor rbx, rdi
    rbx = t70;

    // 0x1401dbbaf: xor rcx, rbx
    rcx = t71;

    // 0x1401dbbb2: imul rsi, rax
    rsi = t72;

    // 0x1401dbbca: sub r9, rsi
    r9 = t73;

    // 0x1401dbbcd: imul r9, rax
    r9 = v4013;

    // 0x1401dbbd1: or rcx, rdx
    rcx = t74;

    // 0x1401dbbd4: sete dl
    rdx = t75;

    // 0x1401dbbe1: mov rbx, r14
    rbx = v3082;

    // 0x1401dbbe4: mov rax, r14
    rax = v3082;

    // 0x1401dbbee: xor rbx, r10
    rbx = t76;

    // 0x1401dbbf1: imul rbx, r10
    rbx = t77;

    // 0x1401dbbf5: mov rcx, rbx
    rcx = v4058;

    // 0x1401dbbf8: shr rcx, 0x3c
    rcx = t78;

    // 0x1401dbbfc: mov r15, rbx
    r15 = v4058;

    // 0x1401dbbff: shr r15, 0x20
    r15 = t79;

    // 0x1401dbc03: shr r15, cl
    r15 = t80;

    // 0x1401dbc06: xor r15, rbx
    r15 = t81;

    // 0x1401dbc09: imul r15, r10
    r15 = t82;

    // 0x1401dbc0d: and r12b, dl
    r12 = t83;

    // 0x1401dbc10: xor r15, rdi
    r15 = t84;

    // 0x1401dbc22: sete dl
    rdx = t85;

    // 0x1401dbc25: mov r14, rdx
    r14 = v4129;

    // 0x1401dbc32: mov r10, rax
    r10 = v4038;

    // 0x1401dbc35: xor r10, rdx
    r10 = t86;

    // 0x1401dbc38: imul r10, rdx
    r10 = t87;

    // 0x1401dbc3c: mov rcx, r10
    rcx = v4144;

    // 0x1401dbc3f: shr rcx, 0x3c
    rcx = t88;

    // 0x1401dbc43: mov rbx, r10
    rbx = v4144;

    // 0x1401dbc46: shr rbx, 0x20
    rbx = t89;

    // 0x1401dbc4a: shr rbx, cl
    rbx = t90;

    // 0x1401dbc4d: movzx ecx, r12b
    rcx = t91;

    // 0x1401dbc51: and r14d, ecx
    r14 = t92;

    // 0x1401dbc58: xor rbx, r10
    rbx = t93;

    // 0x1401dbc5b: imul rbx, rdx
    rbx = t94;

    // 0x1401dbc5f: xor rbx, rdi
    rbx = t95;

    // 0x1401dbc69: add r9, rsi
    r9 = t96;

    // 0x1401dbc6c: mov rax, rbx
    rax = v4207;

    // 0x1401dbc6f: sub rax, r9
    rax = t97;

    // 0x1401dbc7c: add r12, rax
    r12 = t98;

    // 0x1401dbc7f: imul r12, r14
    r12 = t99;

    // 0x1401dbc83: add r12, r9
    r12 = t100;

    // 0x1401dbc90: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3043;

    // 0x1401dbc94: mov r9, rsi
    r9 = v4267;

    // 0x1401dbc97: xor r9, rax
    r9 = t101;

    // 0x1401dbc9a: imul r9, rax
    r9 = t102;

    // 0x1401dbc9e: mov rcx, r9
    rcx = v4278;

    // 0x1401dbca1: shr rcx, 0x3c
    rcx = t103;

    // 0x1401dbca5: mov rdi, r9
    rdi = v4278;

    // 0x1401dbca8: shr rdi, 0x20
    rdi = t104;

    // 0x1401dbcac: shr rdi, cl
    rdi = t105;

    // 0x1401dbcb9: mov rbx, rsi
    rbx = v4267;

    // 0x1401dbcbc: mov r15, rsi
    r15 = v4267;

    // 0x1401dbcbf: xor rbx, r10
    rbx = t106;

    // 0x1401dbcc2: imul rbx, r10
    rbx = t107;

    // 0x1401dbcc6: mov rcx, rbx
    rcx = v4320;

    // 0x1401dbcc9: shr rcx, 0x3c
    rcx = t108;

    // 0x1401dbccd: mov rsi, rbx
    rsi = v4320;

    // 0x1401dbcd0: shr rsi, 0x20
    rsi = t109;

    // 0x1401dbcd4: shr rsi, cl
    rsi = t110;

    // 0x1401dbcd7: xor rdi, r9
    rdi = t111;

    // 0x1401dbcda: imul rdi, rax
    rdi = t112;

    // 0x1401dbcde: xor rsi, rbx
    rsi = t113;

    // 0x1401dbce1: imul rsi, r10
    rsi = t114;

    // 0x1401dbce5: xor rdi, rsi
    rdi = t115;

    // 0x1401dbcf2: xor rax, rdi
    rax = t116;

    // 0x1401dbcff: mov r9, r15
    r9 = v4311;

    // 0x1401dbd02: xor r9, rdi
    r9 = t117;

    // 0x1401dbd05: imul r9, rdi
    r9 = t118;

    // 0x1401dbd09: mov rcx, r9
    rcx = v4398;

    // 0x1401dbd0c: shr rcx, 0x3c
    rcx = t119;

    // 0x1401dbd10: mov r10, r9
    r10 = v4398;

    // 0x1401dbd13: shr r10, 0x20
    r10 = t120;

    // 0x1401dbd17: shr r10, cl
    r10 = t121;

    // 0x1401dbd1a: xor r10, r9
    r10 = t122;

    // 0x1401dbd1d: imul r10, rdi
    r10 = t123;

    // 0x1401dbd21: xor r10, rsi
    r10 = t124;

    // 0x1401dbd2e: xor rdi, r10
    rdi = t125;

    // 0x1401dbd3b: mov r10, r15
    r10 = v4311;

    // 0x1401dbd3e: mov rdx, r15
    rdx = v4311;

    // 0x1401dbd41: xor r10, r9
    r10 = t126;

    // 0x1401dbd44: imul r10, r9
    r10 = t127;

    // 0x1401dbd48: mov rcx, r10
    rcx = v4467;

    // 0x1401dbd4b: shr rcx, 0x3c
    rcx = t128;

    // 0x1401dbd4f: mov rbx, r10
    rbx = v4467;

    // 0x1401dbd52: shr rbx, 0x20
    rbx = t129;

    // 0x1401dbd56: shr rbx, cl
    rbx = t130;

    // 0x1401dbd59: or rdi, rax
    rdi = t131;

    // 0x1401dbd5c: xor rbx, r10
    rbx = t132;

    // 0x1401dbd5f: imul rbx, r9
    rbx = t133;

    // 0x1401dbd63: xor rbx, rsi
    rbx = t134;

    // 0x1401dbd70: xor rax, rbx
    rax = t135;

    // 0x1401dbd73: mov r9, qword ptr [rbp - 0x18]
    r9 = v2869;

    // 0x1401dbd7a: mov r13, r8
    r13 = v2811;

    // 0x1401dbd8e: sub r15, r12
    r15 = t136;

    // 0x1401dbd98: imul r15, rcx
    r15 = v4556;

    // 0x1401dbd9c: or rax, rdi
    rax = t137;

    // 0x1401dbda4: sete al
    rax = t138;

    // 0x1401dbda7: and eax, r9d
    rax = t139;

    // 0x1401dbdaa: mov r8, rax
    r8 = v4593;

    // 0x1401dbdbb: mov rdi, rdx
    rdi = v4458;

    // 0x1401dbdbe: xor rdi, rax
    rdi = t140;

    // 0x1401dbdc1: imul rdi, rax
    rdi = t141;

    // 0x1401dbdc5: mov rcx, rdi
    rcx = v4624;

    // 0x1401dbdc8: shr rcx, 0x3c
    rcx = t142;

    // 0x1401dbdcc: mov r10, rdi
    r10 = v4624;

    // 0x1401dbdcf: shr r10, 0x20
    r10 = t143;

    // 0x1401dbdd3: shr r10, cl
    r10 = t144;

    // 0x1401dbdd6: xor r10, rdi
    r10 = t145;

    // 0x1401dbdd9: imul r10, rax
    r10 = t146;

    // 0x1401dbddd: xor r10, rsi
    r10 = t147;

    // 0x1401dbde0: sub r10, r12
    r10 = t148;

    // 0x1401dbde3: sub r10, r15
    r10 = t149;

    // 0x1401dbdf0: add r14, r10
    r14 = t150;

    // 0x1401dbdfd: mov rsi, r11
    rsi = v3041;

    // 0x1401dbe00: xor rsi, rax
    rsi = t151;

    // 0x1401dbe03: imul rsi, rax
    rsi = t152;

    // 0x1401dbe07: mov rcx, rsi
    rcx = v4708;

    // 0x1401dbe0a: shr rcx, 0x3c
    rcx = t153;

    // 0x1401dbe0e: mov rdx, rsi
    rdx = v4708;

    // 0x1401dbe11: shr rdx, 0x20
    rdx = t154;

    // 0x1401dbe15: shr rdx, cl
    rdx = t155;

    // 0x1401dbe18: xor rdx, rsi
    rdx = t156;

    // 0x1401dbe25: mov rbx, r11
    rbx = v3041;

    // 0x1401dbe28: xor rbx, r10
    rbx = t157;

    // 0x1401dbe2b: imul rbx, r10
    rbx = t158;

    // 0x1401dbe2f: mov rcx, rbx
    rcx = v4755;

    // 0x1401dbe32: shr rcx, 0x3c
    rcx = t159;

    // 0x1401dbe36: mov rsi, rbx
    rsi = v4755;

    // 0x1401dbe39: shr rsi, 0x20
    rsi = t160;

    // 0x1401dbe3d: shr rsi, cl
    rsi = t161;

    // 0x1401dbe40: imul rdx, rax
    rdx = t162;

    // 0x1401dbe44: xor rsi, rbx
    rsi = t163;

    // 0x1401dbe47: imul rsi, r10
    rsi = t164;

    // 0x1401dbe4b: xor rsi, rdx
    rsi = t165;

    // 0x1401dbe58: mov r10, r11
    r10 = v3041;

    // 0x1401dbe5b: xor r10, rax
    r10 = t166;

    // 0x1401dbe5e: imul r10, rax
    r10 = t167;

    // 0x1401dbe62: mov rcx, r10
    rcx = v4817;

    // 0x1401dbe65: shr rcx, 0x3c
    rcx = t168;

    // 0x1401dbe69: mov rbx, r10
    rbx = v4817;

    // 0x1401dbe6c: shr rbx, 0x20
    rbx = t169;

    // 0x1401dbe70: shr rbx, cl
    rbx = t170;

    // 0x1401dbe7d: xor rcx, rsi
    rcx = t171;

    // 0x1401dbe80: xor rbx, r10
    rbx = t172;

    // 0x1401dbe83: imul rbx, rax
    rbx = t173;

    // 0x1401dbe87: xor rbx, rdx
    rbx = t174;

    // 0x1401dbe94: xor rsi, rbx
    rsi = t175;

    // 0x1401dbe97: or rsi, rcx
    rsi = t176;

    // 0x1401dbea4: mov r10, r11
    r10 = v3041;

    // 0x1401dbea7: xor r10, rax
    r10 = t177;

    // 0x1401dbeaa: imul r10, rax
    r10 = t178;

    // 0x1401dbeae: mov rcx, r10
    rcx = v4900;

    // 0x1401dbeb1: shr rcx, 0x3c
    rcx = t179;

    // 0x1401dbeb5: mov rbx, r10
    rbx = v4900;

    // 0x1401dbeb8: shr rbx, 0x20
    rbx = t180;

    // 0x1401dbebc: shr rbx, cl
    rbx = t181;

    // 0x1401dbebf: xor rbx, r10
    rbx = t182;

    // 0x1401dbec2: imul rbx, rax
    rbx = t183;

    // 0x1401dbec6: xor rbx, rdx
    rbx = t184;

    // 0x1401dbed3: xor rcx, rbx
    rcx = t185;

    // 0x1401dbed6: imul r14, r8
    r14 = t186;

    // 0x1401dbeda: mov r8, qword ptr [rbp - 0x20]
    r8 = v3319;

    // 0x1401dbee4: lea r10, [r15 + r14]
    r10 = t187;

    // 0x1401dbee8: add r10, r12
    r10 = t188;

    // 0x1401dbef5: sub rdi, r10
    rdi = t189;

    // 0x1401dbf05: or rcx, rsi
    rcx = t190;

    // 0x1401dbf08: sete al
    rax = t191;

    // 0x1401dbf0b: mov r13, rax
    r13 = v5022;

    // 0x1401dbf18: mov rsi, r11
    rsi = v3041;

    // 0x1401dbf1b: xor rsi, r9
    rsi = t192;

    // 0x1401dbf1e: imul rsi, r9
    rsi = t193;

    // 0x1401dbf22: mov rax, rsi
    rax = v5037;

    // 0x1401dbf25: shr rax, 0x3c
    rax = t194;

    // 0x1401dbf29: mov r11, rsi
    r11 = v5037;

    // 0x1401dbf2c: shr r11, 0x20
    r11 = t195;

    // 0x1401dbf30: mov ecx, eax
    rcx = t196;

    // 0x1401dbf32: shr r11, cl
    r11 = t197;

    // 0x1401dbf38: xor r11, rsi
    r11 = t198;

    // 0x1401dbf3b: imul r11, r9
    r11 = t199;

    // 0x1401dbf3f: xor r11, rdx
    r11 = t200;

    // 0x1401dbf49: sub r11, r12
    r11 = t201;

    // 0x1401dbf4c: sub r11, r15
    r11 = t202;

    // 0x1401dbf4f: sub r11, r14
    r11 = t203;

    // 0x1401dbf52: sub r11, rdi
    r11 = v5121;

    // 0x1401dbf5f: add rdx, r11
    rdx = t204;

    // 0x1401dbf62: add r10, qword ptr [rbp - 0x88]
    r10 = t205;

    // 0x1401dbf69: add r10, rdi
    r10 = v5147;

    // 0x1401dbf76: add rax, r10
    rax = t206;

    // 0x1401dbf7d: mov rcx, r13
    rcx = v5069;

    // 0x1401dbf84: add rax, rdx
    rax = v5165;

    // 0x1401dbf8b: mov r9, qword ptr [rbp - 0x38]
    r9 = v4564;

    // 0x1401dbf8f: mov rax, r9
    rax = v5209;

    // 0x1401dbf92: or rax, rbx
    rax = v5211;

    // 0x1401dbf95: mov r11, qword ptr [rbp - 0x68]
    r11 = v4593;

    // 0x1401dbf99: mov r15, r11
    r15 = v5220;

    // 0x1401dbf9c: or r15, rax
    r15 = t207;

    // 0x1401dbf9f: or rcx, r11
    rcx = v5220;

    // 0x1401dbfa2: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3993;

    // 0x1401dbfa9: mov r12, qword ptr [rbp - 0x48]
    r12 = v4178;

    // 0x1401dbfad: or rax, r12
    rax = t208;

    // 0x1401dbfb0: or rax, rcx
    rax = t209;

    // 0x1401dbfb3: mov r10, qword ptr [rbp - 0x78]
    r10 = v3784;

    // 0x1401dbfb7: or rax, r10
    rax = t210;

    // 0x1401dbfc4: imul rcx, rax
    rcx = t211;

    // 0x1401dbfd2: add rdx, rcx
    rdx = t212;

    // 0x1401dbfd5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2811;

    // 0x1401dbfe3: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3127;

    // 0x1401dbff4: mov r8, qword ptr [rbp - 0x30]
    r8 = v3002;

    // 0x1401dbff8: imul r14, r8
    r14 = t213;

    // 0x1401dbffc: sub r8, rsi
    r8 = v5320;

    // 0x1401dc009: mov r13, qword ptr [rbp - 8]
    r13 = v2907;

    // 0x1401dc00d: or r13, rax
    r13 = v5336;

    // 0x1401dc014: or r13, r12
    r13 = v5247;

    // 0x1401dc017: mov rax, r13
    rax = v5374;

    // 0x1401dc01a: imul rax, r8
    rax = t214;

    // 0x1401dc01e: add rsi, rax
    rsi = v5383;

    // 0x1401dc021: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3028;

    // 0x1401dc025: imul rdx, rdi
    rdx = t215;

    // 0x1401dc02d: sub rdi, rsi
    rdi = t216;

    // 0x1401dc030: imul rdi, r9
    rdi = v5412;

    // 0x1401dc034: add rax, rdi
    rax = t217;

    // 0x1401dc037: sub r8, rax
    r8 = t218;

    // 0x1401dc03a: sub r14, rsi
    r14 = t219;

    // 0x1401dc03d: lea rax, [rsi + rdi]
    rax = t220;

    // 0x1401dc041: sub r14, rdi
    r14 = t221;

    // 0x1401dc044: or r11, qword ptr [rbp - 0x18]
    r11 = v5220;

    // 0x1401dc04c: imul r8, r11
    r8 = t222;

    // 0x1401dc050: add rax, r8
    rax = t223;

    // 0x1401dc053: sub r14, r8
    r14 = t224;

    // 0x1401dc056: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5069;

    // 0x1401dc05e: add r14, rax
    r14 = v5480;

    // 0x1401dc06f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3015;

    // 0x1401dc073: imul rsi, rcx
    rsi = t225;

    // 0x1401dc077: mov r8, r10
    r8 = v5263;

    // 0x1401dc07a: imul r8, rcx
    r8 = t226;

    // 0x1401dc088: mov rax, r8
    rax = v5522;

    // 0x1401dc08b: imul rax, r10
    rax = t227;

    // 0x1401dc08f: add rax, rsi
    rax = t228;

    // 0x1401dc096: imul rsi, rcx
    rsi = t229;

    // 0x1401dc09a: add rsi, qword ptr [rbp - 0x98]
    rsi = t230;

    // 0x1401dc0a1: imul r8, rdx
    r8 = t231;

    // 0x1401dc0a5: mov rdx, r12
    rdx = v5247;

    // 0x1401dc0a8: or rdx, rbx
    rdx = t232;

    // 0x1401dc0ab: mov r11, rbx
    r11 = v5238;

    // 0x1401dc0ae: add rsi, r8
    rsi = t233;

    // 0x1401dc0b1: imul rsi, rdx
    rsi = t234;

    // 0x1401dc0b5: imul rcx, r10
    rcx = t235;

    // 0x1401dc0b9: add rcx, r8
    rcx = t236;

    // 0x1401dc0bc: add rax, rsi
    rax = t237;

    // 0x1401dc0bf: sub rcx, rsi
    rcx = t238;

    // 0x1401dc0c2: mov rdx, r15
    rdx = v5224;

    // 0x1401dc0c5: or rdx, rdi
    rdx = v5611;

    // 0x1401dc0c8: mov r10, rdi
    r10 = v5496;

    // 0x1401dc0cb: imul rcx, rdx
    rcx = t239;

    // 0x1401dc0cf: add rcx, rax
    rcx = t240;

    // 0x1401dc0d6: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3127;

    // 0x1401dc0da: mov rax, rdx
    rax = v5645;

    // 0x1401dc0dd: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3110;

    // 0x1401dc0e4: or rax, rbx
    rax = v5649;

    // 0x1401dc0e7: lea r8, [rdx + rbx]
    r8 = v5649;

    // 0x1401dc0eb: mov r9, r8
    r9 = v5658;

    // 0x1401dc0fb: mov rax, qword ptr [rbp - 0x40]
    rax = v3043;

    // 0x1401dc0ff: imul r12, rax
    r12 = t241;

    // 0x1401dc107: add r12, rax
    r12 = v5672;

    // 0x1401dc114: mov rsi, rdx
    rsi = v5645;

    // 0x1401dc11a: and r9, rdi
    r9 = t242;

    // 0x1401dc11d: mov rax, rbx
    rax = v5649;

    // 0x1401dc120: shr rax, 0x2a
    rax = t243;

    // 0x1401dc12a: or ecx, eax
    rcx = t244;

    // 0x1401dc12f: adc edx, eax
    rdx = t245;

    // 0x1401dc137: sbb edx, ecx
    rdx = t246;

    // 0x1401dc139: shl rdx, 0x2a
    rdx = t247;

    // 0x1401dc13d: or rdx, r8
    rdx = v5775;

    // 0x1401dc140: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3056;

    // 0x1401dc147: sub rcx, rdx
    rcx = t248;

    // 0x1401dc14a: mov rax, qword ptr [rbp - 8]
    rax = v5356;

    // 0x1401dc14e: or rax, qword ptr [rbp - 0x38]
    rax = v4564;

    // 0x1401dc152: or rax, r10
    rax = v5801;

    // 0x1401dc155: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5458;

    // 0x1401dc159: or rax, rsi
    rax = t249;

    // 0x1401dc15c: mov r9, qword ptr [rbp - 0x48]
    r9 = v4178;

    // 0x1401dc160: or rax, r9
    rax = t250;

    // 0x1401dc163: imul rax, rcx
    rax = t251;

    // 0x1401dc167: add rax, rdx
    rax = t252;

    // 0x1401dc16e: mov rax, qword ptr [rbp - 0x58]
    rax = v2839;

    // 0x1401dc172: or rax, qword ptr [rbp - 0x28]
    rax = v5336;

    // 0x1401dc176: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3069;

    // 0x1401dc17d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3084;

    // 0x1401dc184: sub rdx, rcx
    rdx = v5867;

    // 0x1401dc187: or rax, r10
    rax = v5620;

    // 0x1401dc18a: or rax, rsi
    rax = v5815;

    // 0x1401dc18d: imul rax, rdx
    rax = t253;

    // 0x1401dc191: add rax, rcx
    rax = v5891;

    // 0x1401dc198: mov rax, r11
    rax = v5569;

    // 0x1401dc19b: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3097;

    // 0x1401dc1a2: imul rax, rsi
    rax = v5916;

    // 0x1401dc1b0: imul rdx, rax
    rdx = t254;

    // 0x1401dc1be: imul rcx, rax
    rcx = t255;

    // 0x1401dc1c2: add rdx, rsi
    rdx = t256;

    // 0x1401dc1cf: imul rax, rsi
    rax = t257;

    // 0x1401dc1d3: add rax, rcx
    rax = t258;

    // 0x1401dc1d6: imul rax, r9
    rax = t259;

    // 0x1401dc1da: add rdx, rax
    rdx = t260;

    // 0x1401dc1dd: sub rcx, rax
    rcx = t261;

    // 0x1401dc1ea: imul r11, rsi
    r11 = t262;

    // 0x1401dc1ee: imul r15, rcx
    r15 = t263;

    // 0x1401dc1f2: add r11, rcx
    r11 = t264;

    // 0x1401dc1f5: add rdx, r15
    rdx = t265;

    // 0x1401dc1f8: sub r11, r15
    r11 = t266;

    // 0x1401dc1ff: add r11, rdx
    r11 = v5994;

    // 0x1401dc20c: imul r15, rbx
    r15 = t267;

    // 0x1401dc214: add r15, rbx
    r15 = v5649;

    // 0x1401dc221: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3043;

    // 0x1401dc225: mov rcx, rsi
    rcx = v6042;

    // 0x1401dc228: and rcx, rdx
    rcx = t268;

    // 0x1401dc22b: add rcx, rcx
    rcx = t269;

    // 0x1401dc22e: add rdx, rsi
    rdx = t270;

    // 0x1401dc231: mov rax, rdx
    rax = v6061;

    // 0x1401dc234: sub rdx, rcx
    rdx = t271;

    // 0x1401dc237: mov rcx, rsi
    rcx = v6042;

    // 0x1401dc23a: and rcx, rdi
    rcx = t272;

    // 0x1401dc23d: and rax, rdi
    rax = t273;

    // 0x1401dc240: and rdx, rdi
    rdx = t274;

    // 0x1401dc243: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3112;

    // 0x1401dc24a: mov r10, r9
    r10 = v6102;

    // 0x1401dc24d: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3200;

    // 0x1401dc254: sub r10, rbx
    r10 = v6104;

    // 0x1401dc257: imul r13, r10
    r13 = t275;

    // 0x1401dc25b: mov r8, rsi
    r8 = v6042;

    // 0x1401dc25e: shr r8, 0x2a
    r8 = t276;

    // 0x1401dc262: shr rsi, 0x29
    rsi = t277;

    // 0x1401dc266: and esi, 0x327f9e
    rsi = t278;

    // 0x1401dc26c: mov rdi, rsi
    rdi = v6137;

    // 0x1401dc274: seta sil
    rsi = t279;

    // 0x1401dc278: or esi, edi
    rsi = t280;

    // 0x1401dc27d: mov rax, qword ptr [rbp - 0x20]
    rax = v5190;

    // 0x1401dc281: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2792;

    // 0x1401dc28f: mov rax, qword ptr [rbp - 0x50]
    rax = v5626;

    // 0x1401dc297: mov rax, qword ptr [rbp - 0x30]
    rax = v5397;

    // 0x1401dc2a6: mov rax, qword ptr [rbp - 8]
    rax = v5837;

    // 0x1401dc2b1: mov rax, qword ptr [rbp - 0x58]
    rax = v5895;

    // 0x1401dc2c3: adc r8d, 0
    r8 = t281;

    // 0x1401dc2ce: mov r12, rcx
    r12 = v6181;

    // 0x1401dc2d1: sub r8d, esi
    r8 = t282;

    // 0x1401dc2d4: add r8d, 0x193fcf
    r8 = t283;

    // 0x1401dc2db: shl r8, 0x2a
    r8 = t284;

    // 0x1401dc2df: add rbx, r13
    rbx = v6116;

    // 0x1401dc2e2: sub rdx, rbx
    rdx = t285;

    // 0x1401dc2e5: add rdx, r8
    rdx = t286;

    // 0x1401dc2e8: mov r8, qword ptr [rbp - 0x38]
    r8 = v4564;

    // 0x1401dc2ec: imul rdx, r8
    rdx = v6342;

    // 0x1401dc2f0: add r13, rdx
    r13 = t287;

    // 0x1401dc2f3: sub r10, r13
    r10 = t288;

    // 0x1401dc2f6: imul r10, qword ptr [rbp - 0x10]
    r10 = t289;

    // 0x1401dc305: imul rax, r9
    rax = t290;

    // 0x1401dc309: sub rax, rbx
    rax = t291;

    // 0x1401dc30c: sub rax, rdx
    rax = t292;

    // 0x1401dc30f: add rdx, rbx
    rdx = t293;

    // 0x1401dc312: sub rax, r10
    rax = t294;

    // 0x1401dc315: add rdx, r10
    rdx = t295;

    // 0x1401dc318: mov r11, qword ptr [rbp - 0x60]
    r11 = v5069;

    // 0x1401dc320: add rdx, rax
    rdx = v6414;

    // 0x1401dc334: add rax, qword ptr [rbp - 0xa8]
    rax = t296;

    // 0x1401dc33b: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4178;

    // 0x1401dc33f: imul rax, rdi
    rax = t297;

    // 0x1401dc34d: sub rcx, rax
    rcx = t298;

    // 0x1401dc350: mov r10, qword ptr [rbp - 0x18]
    r10 = v4991;

    // 0x1401dc358: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5087;

    // 0x1401dc35f: sub rdx, rax
    rdx = t299;

    // 0x1401dc362: sub rdx, rcx
    rdx = v6481;

    // 0x1401dc365: mov rsi, rdx
    rsi = v6489;

    // 0x1401dc372: add rdx, rsi
    rdx = t300;

    // 0x1401dc375: add rax, qword ptr [rbp - 0x88]
    rax = t301;

    // 0x1401dc37c: add rax, rcx
    rax = v6509;

    // 0x1401dc389: add rcx, rax
    rcx = t302;

    // 0x1401dc390: add rcx, rdx
    rcx = v6527;

    // 0x1401dc3a5: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3784;

    // 0x1401dc3a9: imul rax, rcx
    rax = t303;

    // 0x1401dc3b7: imul rdx, rcx
    rdx = t304;

    // 0x1401dc3c5: add rcx, rdx
    rcx = t305;

    // 0x1401dc3c8: imul rcx, qword ptr [rbp - 0x70]
    rcx = v6574;

    // 0x1401dc3cd: sub rdx, rcx
    rdx = t306;

    // 0x1401dc3da: add rsi, rdx
    rsi = t307;

    // 0x1401dc3dd: imul rsi, rdi
    rsi = t308;

    // 0x1401dc3e1: sub rdx, rsi
    rdx = t309;

    // 0x1401dc3ee: add rdi, rdx
    rdi = t310;

    // 0x1401dc3f1: imul rdi, r8
    rdi = v6618;

    // 0x1401dc3f5: sub rdx, rdi
    rdx = t311;

    // 0x1401dc402: add r8, rdx
    r8 = t312;

    // 0x1401dc405: imul r8, qword ptr [rbp - 0x68]
    r8 = t313;

    // 0x1401dc40a: sub rdx, r8
    rdx = t314;

    // 0x1401dc417: add r9, rdx
    r9 = t315;

    // 0x1401dc41e: sub rdx, r9
    rdx = v6652;

    // 0x1401dc42b: add r10, rdx
    r10 = t316;

    // 0x1401dc432: add rax, qword ptr [rbp - 0xe8]
    rax = t317;

    // 0x1401dc439: add rax, rcx
    rax = t318;

    // 0x1401dc43c: add rax, rsi
    rax = t319;

    // 0x1401dc43f: add rax, rdi
    rax = t320;

    // 0x1401dc442: add rax, r8
    rax = t321;

    // 0x1401dc445: add rax, r9
    rax = v6728;

    // 0x1401dc448: add rax, r10
    rax = v6736;

    // 0x1401dc455: add rcx, rax
    rcx = t322;

    // 0x1401dc458: add rcx, qword ptr [rbp - 0x20]
    rcx = t323;

    // 0x1401dc463: pop rbp
    rbp = v2057;

    // 0x1403f67dd: mov rsp, r12
    rsp = v6299;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5502;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6205;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6218;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5682;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6242;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6255;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6014;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6032;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6428;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140025768: mov rax, rcx
    rax = v6796;

    // 0x14002576b: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140025775: mov r9, rdx
    r9 = v6852;

    // 0x140025778: imul r9, r8
    r9 = t324;

    // 0x14002577c: mov r10, r9
    r10 = v6912;

    // 0x14002577f: shr r10, 0x20
    r10 = t325;

    // 0x140025783: mov rcx, r9
    rcx = v6912;

    // 0x140025786: shr rcx, 0x3c
    rcx = t326;

    // 0x14002578a: shr r10, cl
    r10 = t327;

    // 0x14002578d: xor r10, r9
    r10 = t328;

    // 0x140025790: imul r10, r8
    r10 = t329;

    // 0x140025794: xor r10, rdx
    r10 = t330;

    // 0x140025797: mov bl, byte ptr [rax + 8]
    rbx = t331;

    // 0x14002579a: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1400257ad: imul rax, r10
    rax = t332;

    // 0x1400257bb: xor rcx, rdx
    rcx = t333;

    // 0x1400257be: xor rcx, rax
    rcx = t334;

    // 0x1400257cb: imul rax, r10
    rax = t335;

    // 0x1400257d6: sub rdx, rax
    rdx = t336;

    // 0x1400257d9: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t337;
    *(uint8_t*)0x7fff001fee4e = t338;
    *(uint8_t*)0x7fff001fee4d = t339;
    *(uint8_t*)0x7fff001fee4c = t340;
    *(uint8_t*)0x7fff001fee4b = t341;
    *(uint8_t*)0x7fff001fee4a = t342;
    *(uint8_t*)0x7fff001fee49 = t343;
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
    *(uint8_t*)0x7fff001fee77 = t344;
    *(uint8_t*)0x7fff001fee76 = t345;
    *(uint8_t*)0x7fff001fee75 = t346;
    *(uint8_t*)0x7fff001fee74 = t347;
    *(uint8_t*)0x7fff001fee73 = t348;
    *(uint8_t*)0x7fff001fee72 = t349;
    *(uint8_t*)0x7fff001fee71 = t350;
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
    *(uint8_t*)0x7fff001fee97 = t351;
    *(uint8_t*)0x7fff001fee96 = t352;
    *(uint8_t*)0x7fff001fee95 = t353;
    *(uint8_t*)0x7fff001fee94 = t354;
    *(uint8_t*)0x7fff001fee93 = t355;
    *(uint8_t*)0x7fff001fee92 = t356;
    *(uint8_t*)0x7fff001fee91 = t357;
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
    *(uint8_t*)0x7fff001feecf = t358;
    *(uint8_t*)0x7fff001feece = t359;
    *(uint8_t*)0x7fff001feecd = t360;
    *(uint8_t*)0x7fff001feecc = t361;
    *(uint8_t*)0x7fff001feecb = t362;
    *(uint8_t*)0x7fff001feeca = t363;
    *(uint8_t*)0x7fff001feec9 = t364;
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
    *(uint8_t*)0x7fff001fee27 = t365;
    *(uint8_t*)0x7fff001fee26 = t366;
    *(uint8_t*)0x7fff001fee25 = t367;
    *(uint8_t*)0x7fff001fee24 = t368;
    *(uint8_t*)0x7fff001fee23 = t369;
    *(uint8_t*)0x7fff001fee22 = t370;
    *(uint8_t*)0x7fff001fee21 = t371;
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
    *(uint8_t*)0x7fff001fef2f = t372;
    *(uint8_t*)0x7fff001fef2e = t373;
    *(uint8_t*)0x7fff001fef2d = t374;
    *(uint8_t*)0x7fff001fef2c = t375;
    *(uint8_t*)0x7fff001fef2b = t376;
    *(uint8_t*)0x7fff001fef2a = t377;
    *(uint8_t*)0x7fff001fef29 = t378;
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
    *(uint8_t*)0x7fff001fef3f = t379;
    *(uint8_t*)0x7fff001fef3e = t380;
    *(uint8_t*)0x7fff001fef3d = t381;
    *(uint8_t*)0x7fff001fef3c = t382;
    *(uint8_t*)0x7fff001fef3b = t383;
    *(uint8_t*)0x7fff001fef3a = t384;
    *(uint8_t*)0x7fff001fef39 = t385;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t386;
    *(uint8_t*)0x7fff001fef46 = t387;
    *(uint8_t*)0x7fff001fef45 = t388;
    *(uint8_t*)0x7fff001fef44 = t389;
    *(uint8_t*)0x7fff001fef43 = t390;
    *(uint8_t*)0x7fff001fef42 = t391;
    *(uint8_t*)0x7fff001fef41 = t392;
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
    *(uint8_t*)0x7fff001fef67 = t393;
    *(uint8_t*)0x7fff001fef66 = t394;
    *(uint8_t*)0x7fff001fef65 = t395;
    *(uint8_t*)0x7fff001fef64 = t396;
    *(uint8_t*)0x7fff001fef63 = t397;
    *(uint8_t*)0x7fff001fef62 = t398;
    *(uint8_t*)0x7fff001fef61 = t399;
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
    *(uint8_t*)0x7fff001fef97 = t400;
    *(uint8_t*)0x7fff001fef96 = t401;
    *(uint8_t*)0x7fff001fef95 = t402;
    *(uint8_t*)0x7fff001fef94 = t403;
    *(uint8_t*)0x7fff001fef93 = t404;
    *(uint8_t*)0x7fff001fef92 = t405;
    *(uint8_t*)0x7fff001fef91 = t406;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t407;
    *(uint8_t*)0x7fff001fef9e = t408;
    *(uint8_t*)0x7fff001fef9d = t409;
    *(uint8_t*)0x7fff001fef9c = t410;
    *(uint8_t*)0x7fff001fef9b = t411;
    *(uint8_t*)0x7fff001fef9a = t412;
    *(uint8_t*)0x7fff001fef99 = t413;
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
    *(uint8_t*)0x7fff001fefb7 = t414;
    *(uint8_t*)0x7fff001fefb6 = t415;
    *(uint8_t*)0x7fff001fefb5 = t416;
    *(uint8_t*)0x7fff001fefb4 = t417;
    *(uint8_t*)0x7fff001fefb3 = t418;
    *(uint8_t*)0x7fff001fefb2 = t419;
    *(uint8_t*)0x7fff001fefb1 = t420;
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

    // 0x1403e85b9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141183da1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141183db2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1401db779: push rbp
    *(uint8_t*)0x7fff001fee37 = t393;
    *(uint8_t*)0x7fff001fee36 = t394;
    *(uint8_t*)0x7fff001fee35 = t395;
    *(uint8_t*)0x7fff001fee34 = t396;
    *(uint8_t*)0x7fff001fee33 = t397;
    *(uint8_t*)0x7fff001fee32 = t398;
    *(uint8_t*)0x7fff001fee31 = t399;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1401db78b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x54;
    *(uint8_t*)0x7fff001fedae = 0xd4;
    *(uint8_t*)0x7fff001fedad = 0xc8;
    *(uint8_t*)0x7fff001fedac = 0x65;
    *(uint8_t*)0x7fff001fedab = 0x1c;
    *(uint8_t*)0x7fff001fedaa = 0x52;
    *(uint8_t*)0x7fff001feda9 = 0xbd;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x1401db7c3: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x4af579bd2c830b19;

    // 0x1401db7ca: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v2839;

    // 0x1401db7da: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x4af579bd2c830b1a;

    // 0x1401db7ee: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x6d173f8bb4f1b77e;

    // 0x1401db802: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x6d173f8bb4f1b77d;

    // 0x1401db80c: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2907;

    // 0x1401db843: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x1401db84e: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t421;
    *(uint8_t*)0x7fff001fee06 = t422;
    *(uint8_t*)0x7fff001fee05 = t423;
    *(uint8_t*)0x7fff001fee04 = t424;
    *(uint8_t*)0x7fff001fee03 = t425;
    *(uint8_t*)0x7fff001fee02 = t426;
    *(uint8_t*)0x7fff001fee01 = t427;
    *(uint64_t*)0x7fff001fee00 = v3002;

    // 0x1401db856: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t428;
    *(uint8_t*)0x7fff001fede6 = t429;
    *(uint8_t*)0x7fff001fede5 = t430;
    *(uint8_t*)0x7fff001fede4 = t431;
    *(uint8_t*)0x7fff001fede3 = t432;
    *(uint8_t*)0x7fff001fede2 = t433;
    *(uint8_t*)0x7fff001fede1 = t434;
    *(uint64_t*)0x7fff001fede0 = v3015;

    // 0x1401db85e: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3028;

    // 0x1401db86d: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t435;
    *(uint8_t*)0x7fff001fedf6 = t436;
    *(uint8_t*)0x7fff001fedf5 = t437;
    *(uint8_t*)0x7fff001fedf4 = t438;
    *(uint8_t*)0x7fff001fedf3 = t439;
    *(uint8_t*)0x7fff001fedf2 = t440;
    *(uint8_t*)0x7fff001fedf1 = t441;
    *(uint64_t*)0x7fff001fedf0 = v3043;

    // 0x1401db878: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t442;
    *(uint8_t*)0x7fff001fed7e = t443;
    *(uint8_t*)0x7fff001fed7d = t444;
    *(uint8_t*)0x7fff001fed7c = t445;
    *(uint8_t*)0x7fff001fed7b = t446;
    *(uint8_t*)0x7fff001fed7a = t447;
    *(uint8_t*)0x7fff001fed79 = t448;
    *(uint64_t*)0x7fff001fed78 = v3056;

    // 0x1401db886: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3069;

    // 0x1401db89b: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t449;
    *(uint8_t*)0x7fff001fed76 = t450;
    *(uint8_t*)0x7fff001fed75 = t451;
    *(uint8_t*)0x7fff001fed74 = t452;
    *(uint8_t*)0x7fff001fed73 = t453;
    *(uint8_t*)0x7fff001fed72 = t454;
    *(uint8_t*)0x7fff001fed71 = t455;
    *(uint64_t*)0x7fff001fed70 = v3084;

    // 0x1401db8a9: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t456;
    *(uint8_t*)0x7fff001fed66 = t457;
    *(uint8_t*)0x7fff001fed65 = t458;
    *(uint8_t*)0x7fff001fed64 = t459;
    *(uint8_t*)0x7fff001fed63 = t460;
    *(uint8_t*)0x7fff001fed62 = t461;
    *(uint8_t*)0x7fff001fed61 = t462;
    *(uint64_t*)0x7fff001fed60 = v3097;

    // 0x1401db8be: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t463;
    *(uint8_t*)0x7fff001fed56 = t464;
    *(uint8_t*)0x7fff001fed55 = t465;
    *(uint8_t*)0x7fff001fed54 = t466;
    *(uint8_t*)0x7fff001fed53 = t467;
    *(uint8_t*)0x7fff001fed52 = t468;
    *(uint8_t*)0x7fff001fed51 = t469;
    *(uint64_t*)0x7fff001fed50 = v3112;

    // 0x1401db8d3: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3127;

    // 0x1401db8fb: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v2809;

    // 0x1401db913: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3200;

    // 0x1401db95b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2869;

    // 0x1401db973: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfb64274be78eaf2a;

    // 0x1401db97a: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3319;

    // 0x1401db9d1: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x57;
    *(uint64_t*)0x7fff001ff008 = v3390;

    // 0x1401dba86: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t470;
    *(uint8_t*)0x7fff001fed96 = t471;
    *(uint8_t*)0x7fff001fed95 = t472;
    *(uint8_t*)0x7fff001fed94 = t473;
    *(uint8_t*)0x7fff001fed93 = t474;
    *(uint8_t*)0x7fff001fed92 = t475;
    *(uint8_t*)0x7fff001fed91 = t476;
    *(uint64_t*)0x7fff001fed90 = v3110;

    // 0x1401dbafd: cmp rbx, rcx
    *(bytes<0>*)<sym> = t477;

    // 0x1401dbb08: and eax, edx
    *(bytes<0>*)<sym> = t478;

    // 0x1401dbb0a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t479;
    *(uint8_t*)0x7fff001fedbe = t480;
    *(uint8_t*)0x7fff001fedbd = t481;
    *(uint8_t*)0x7fff001fedbc = t482;
    *(uint8_t*)0x7fff001fedbb = t483;
    *(uint8_t*)0x7fff001fedba = t484;
    *(uint8_t*)0x7fff001fedb9 = t485;
    *(uint64_t*)0x7fff001fedb8 = v3784;

    // 0x1401dbbbc: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3993;

    // 0x1401dbbe7: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t486;
    *(uint8_t*)0x7fff001fed9e = t487;
    *(uint8_t*)0x7fff001fed9d = t488;
    *(uint8_t*)0x7fff001fed9c = t489;
    *(uint8_t*)0x7fff001fed9b = t490;
    *(uint8_t*)0x7fff001fed9a = t491;
    *(uint8_t*)0x7fff001fed99 = t492;
    *(uint64_t*)0x7fff001fed98 = v3082;

    // 0x1401dbc1f: cmp r15, rcx
    *(bytes<0>*)<sym> = t493;

    // 0x1401dbc4d: movzx ecx, r12b
    *(bytes<0>*)<sym> = t494;
    *(bytes<0>*)<sym> = t495;

    // 0x1401dbc51: and r14d, ecx
    *(bytes<0>*)<sym> = t496;

    // 0x1401dbc54: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t497;
    *(uint8_t*)0x7fff001fedee = t498;
    *(uint8_t*)0x7fff001feded = t499;
    *(uint8_t*)0x7fff001fedec = t500;
    *(uint8_t*)0x7fff001fedeb = t501;
    *(uint8_t*)0x7fff001fedea = t502;
    *(uint8_t*)0x7fff001fede9 = t503;
    *(uint64_t*)0x7fff001fede8 = v4178;

    // 0x1401dbc62: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t504;
    *(uint8_t*)0x7fff001fed8e = t505;
    *(uint8_t*)0x7fff001fed8d = t506;
    *(uint8_t*)0x7fff001fed8c = t507;
    *(uint8_t*)0x7fff001fed8b = t508;
    *(uint8_t*)0x7fff001fed8a = t509;
    *(uint8_t*)0x7fff001fed89 = t510;
    *(uint64_t*)0x7fff001fed88 = v4207;

    // 0x1401dbd7d: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2811;

    // 0x1401dbd94: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4564;

    // 0x1401dbda7: and eax, r9d
    *(bytes<0>*)<sym> = t511;

    // 0x1401dbdad: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t512;
    *(uint8_t*)0x7fff001fedce = t513;
    *(uint8_t*)0x7fff001fedcd = t514;
    *(uint8_t*)0x7fff001fedcc = t515;
    *(uint8_t*)0x7fff001fedcb = t516;
    *(uint8_t*)0x7fff001fedca = t517;
    *(uint8_t*)0x7fff001fedc9 = t518;
    *(uint64_t*)0x7fff001fedc8 = v4593;

    // 0x1401dbeff: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4991;

    // 0x1401dbf30: mov ecx, eax
    *(bytes<0>*)<sym> = t519;

    // 0x1401dbf42: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t520;
    *(uint8_t*)0x7fff001feda6 = t521;
    *(uint8_t*)0x7fff001feda5 = t522;
    *(uint8_t*)0x7fff001feda4 = t523;
    *(uint8_t*)0x7fff001feda3 = t524;
    *(uint8_t*)0x7fff001feda2 = t525;
    *(uint8_t*)0x7fff001feda1 = t526;
    *(uint64_t*)0x7fff001feda0 = v5087;

    // 0x1401dbf80: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5069;

    // 0x1401dbf87: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t527;
    *(uint8_t*)0x7fff001fee16 = t528;
    *(uint8_t*)0x7fff001fee15 = t529;
    *(uint8_t*)0x7fff001fee14 = t530;
    *(uint8_t*)0x7fff001fee13 = t531;
    *(uint8_t*)0x7fff001fee12 = t532;
    *(uint8_t*)0x7fff001fee11 = t533;
    *(uint64_t*)0x7fff001fee10 = v5190;

    // 0x1401dc005: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5336;

    // 0x1401dc010: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v5356;

    // 0x1401dc029: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t534;
    *(uint8_t*)0x7fff001fee06 = t535;
    *(uint8_t*)0x7fff001fee05 = t536;
    *(uint8_t*)0x7fff001fee04 = t537;
    *(uint8_t*)0x7fff001fee03 = t538;
    *(uint8_t*)0x7fff001fee02 = t539;
    *(uint8_t*)0x7fff001fee01 = t540;
    *(uint64_t*)0x7fff001fee00 = v5397;

    // 0x1401dc048: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t541;
    *(uint8_t*)0x7fff001fee26 = t542;
    *(uint8_t*)0x7fff001fee25 = t543;
    *(uint8_t*)0x7fff001fee24 = t544;
    *(uint8_t*)0x7fff001fee23 = t516;
    *(uint8_t*)0x7fff001fee22 = t517;
    *(uint8_t*)0x7fff001fee21 = t518;
    *(uint64_t*)0x7fff001fee20 = v5458;

    // 0x1401dc0d2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t545;
    *(uint8_t*)0x7fff001fede6 = t546;
    *(uint8_t*)0x7fff001fede5 = t547;
    *(uint8_t*)0x7fff001fede4 = t548;
    *(uint8_t*)0x7fff001fede3 = t549;
    *(uint8_t*)0x7fff001fede2 = t550;
    *(uint8_t*)0x7fff001fede1 = t551;
    *(uint64_t*)0x7fff001fede0 = v5626;

    // 0x1401dc12a: or ecx, eax
    *(bytes<0>*)<sym> = t552;

    // 0x1401dc12c: cmp r9, rsi
    *(bytes<0>*)<sym> = v5701;

    // 0x1401dc12f: adc edx, eax
    *(bytes<0>*)<sym> = t553;

    // 0x1401dc134: cmp r9, r8
    *(bytes<0>*)<sym> = v5701;

    // 0x1401dc137: sbb edx, ecx
    *(bytes<0>*)<sym> = t554;

    // 0x1401dc16a: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t555;
    *(uint8_t*)0x7fff001fee2e = t556;
    *(uint8_t*)0x7fff001fee2d = t557;
    *(uint8_t*)0x7fff001fee2c = t558;
    *(uint8_t*)0x7fff001fee2b = t559;
    *(uint8_t*)0x7fff001fee2a = t560;
    *(uint8_t*)0x7fff001fee29 = t561;
    *(uint64_t*)0x7fff001fee28 = v5837;

    // 0x1401dc194: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t562;
    *(uint8_t*)0x7fff001fedde = t563;
    *(uint8_t*)0x7fff001feddd = t564;
    *(uint8_t*)0x7fff001feddc = t565;
    *(uint8_t*)0x7fff001feddb = t566;
    *(uint8_t*)0x7fff001fedda = t567;
    *(uint8_t*)0x7fff001fedd9 = t568;
    *(uint64_t*)0x7fff001fedd8 = v5895;

    // 0x1401dc266: and esi, 0x327f9e
    *(bytes<0>*)<sym> = t569;

    // 0x1401dc271: cmp rdx, rax
    *(bytes<0>*)<sym> = t570;

    // 0x1401dc278: or esi, edi
    *(bytes<0>*)<sym> = t571;

    // 0x1401dc27a: cmp rax, rcx
    *(bytes<0>*)<sym> = t572;

    // 0x1401dc288: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t573;
    *(uint8_t*)0x7fff001fee46 = t574;
    *(uint8_t*)0x7fff001fee45 = t575;
    *(uint8_t*)0x7fff001fee44 = t576;
    *(uint8_t*)0x7fff001fee43 = t577;
    *(uint8_t*)0x7fff001fee42 = t578;
    *(uint8_t*)0x7fff001fee41 = t579;
    *(uint64_t*)0x7fff001fee40 = v6179;

    // 0x1401dc28b: mov qword ptr [rcx + 8], r14
    *(uint8_t*)0x7fff001fee4f = t580;
    *(uint8_t*)0x7fff001fee4e = t581;
    *(uint8_t*)0x7fff001fee4d = t582;
    *(uint8_t*)0x7fff001fee4c = t583;
    *(uint8_t*)0x7fff001fee4b = t584;
    *(uint8_t*)0x7fff001fee4a = t585;
    *(uint8_t*)0x7fff001fee49 = t586;
    *(uint64_t*)0x7fff001fee48 = v5502;

    // 0x1401dc293: mov qword ptr [rcx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t587;
    *(uint8_t*)0x7fff001fee76 = t588;
    *(uint8_t*)0x7fff001fee75 = t589;
    *(uint8_t*)0x7fff001fee74 = t590;
    *(uint8_t*)0x7fff001fee73 = t591;
    *(uint8_t*)0x7fff001fee72 = t592;
    *(uint8_t*)0x7fff001fee71 = t593;
    *(uint64_t*)0x7fff001fee70 = v6205;

    // 0x1401dc29b: mov qword ptr [rcx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t594;
    *(uint8_t*)0x7fff001fee8e = t595;
    *(uint8_t*)0x7fff001fee8d = t596;
    *(uint8_t*)0x7fff001fee8c = t597;
    *(uint8_t*)0x7fff001fee8b = t598;
    *(uint8_t*)0x7fff001fee8a = t599;
    *(uint8_t*)0x7fff001fee89 = t600;
    *(uint64_t*)0x7fff001fee88 = v6218;

    // 0x1401dc29f: mov qword ptr [rcx + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t601;
    *(uint8_t*)0x7fff001feece = t602;
    *(uint8_t*)0x7fff001feecd = t603;
    *(uint8_t*)0x7fff001feecc = t604;
    *(uint8_t*)0x7fff001feecb = t605;
    *(uint8_t*)0x7fff001feeca = t606;
    *(uint8_t*)0x7fff001feec9 = t607;
    *(uint64_t*)0x7fff001feec8 = v5682;

    // 0x1401dc2aa: mov qword ptr [rcx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t608;
    *(uint8_t*)0x7fff001fef2e = t609;
    *(uint8_t*)0x7fff001fef2d = t610;
    *(uint8_t*)0x7fff001fef2c = t611;
    *(uint8_t*)0x7fff001fef2b = t612;
    *(uint8_t*)0x7fff001fef2a = t613;
    *(uint8_t*)0x7fff001fef29 = t614;
    *(uint64_t*)0x7fff001fef28 = v6242;

    // 0x1401dc2b5: mov qword ptr [rcx + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t615;
    *(uint8_t*)0x7fff001fef46 = t616;
    *(uint8_t*)0x7fff001fef45 = t617;
    *(uint8_t*)0x7fff001fef44 = t618;
    *(uint8_t*)0x7fff001fef43 = t619;
    *(uint8_t*)0x7fff001fef42 = t620;
    *(uint8_t*)0x7fff001fef41 = t621;
    *(uint64_t*)0x7fff001fef40 = v6255;

    // 0x1401dc2bc: mov qword ptr [rcx + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t622;
    *(uint8_t*)0x7fff001fef66 = t623;
    *(uint8_t*)0x7fff001fef65 = t624;
    *(uint8_t*)0x7fff001fef64 = t625;
    *(uint8_t*)0x7fff001fef63 = t626;
    *(uint8_t*)0x7fff001fef62 = t627;
    *(uint8_t*)0x7fff001fef61 = t628;
    *(uint64_t*)0x7fff001fef60 = v6014;

    // 0x1401dc2c3: adc r8d, 0
    *(bytes<0>*)<sym> = t629;

    // 0x1401dc2c7: mov qword ptr [rcx + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t630;
    *(uint8_t*)0x7fff001fef9e = t631;
    *(uint8_t*)0x7fff001fef9d = t632;
    *(uint8_t*)0x7fff001fef9c = t633;
    *(uint8_t*)0x7fff001fef9b = t634;
    *(uint8_t*)0x7fff001fef9a = t635;
    *(uint8_t*)0x7fff001fef99 = t636;
    *(uint64_t*)0x7fff001fef98 = v6032;

    // 0x1401dc2d1: sub r8d, esi
    *(bytes<0>*)<sym> = t637;

    // 0x1401dc2d4: add r8d, 0x193fcf
    *(bytes<0>*)<sym> = t638;

    // 0x1401dc323: mov qword ptr [rcx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t639;
    *(uint8_t*)0x7fff001fefb6 = t640;
    *(uint8_t*)0x7fff001fefb5 = t641;
    *(uint8_t*)0x7fff001fefb4 = t642;
    *(uint8_t*)0x7fff001fefb3 = t643;
    *(uint8_t*)0x7fff001fefb2 = t644;
    *(uint8_t*)0x7fff001fefb1 = t645;
    *(uint64_t*)0x7fff001fefb0 = v6428;

    // 0x1401dc393: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t646;
    *(uint8_t*)0x7fff001fefde = t647;
    *(uint8_t*)0x7fff001fefdd = t648;
    *(uint8_t*)0x7fff001fefdc = t649;
    *(uint8_t*)0x7fff001fefdb = t650;
    *(uint8_t*)0x7fff001fefda = t651;
    *(uint8_t*)0x7fff001fefd9 = t652;
    *(uint64_t*)0x7fff001fefd8 = v6539;

    // 0x1403f67e0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x67;
    *(uint64_t*)0x7fff001fee38 = 0x1403f67e5;

    // 0x1403f67ed: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x67;
    *(uint64_t*)0x7fff001feff8 = 0x1403f67f1;

    // 0x140025762: push rsi
    *(uint8_t*)0x7fff001feff7 = t653;
    *(uint8_t*)0x7fff001feff6 = t654;
    *(uint8_t*)0x7fff001feff5 = t655;
    *(uint8_t*)0x7fff001feff4 = t656;
    *(uint8_t*)0x7fff001feff3 = t657;
    *(uint8_t*)0x7fff001feff2 = t658;
    *(uint8_t*)0x7fff001feff1 = t659;
    *(uint64_t*)0x7fff001feff0 = v6816;

    // 0x140025763: push rbx
    *(uint8_t*)0x7fff001fefef = t660;
    *(uint8_t*)0x7fff001fefee = t661;
    *(uint8_t*)0x7fff001fefed = t662;
    *(uint8_t*)0x7fff001fefec = t663;
    *(uint8_t*)0x7fff001fefeb = t664;
    *(uint8_t*)0x7fff001fefea = t665;
    *(uint8_t*)0x7fff001fefe9 = t666;
    *(uint64_t*)0x7fff001fefe8 = v6846;

    // 0x1400257d9: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x57;
    *(uint64_t*)0x7fff001fefb8 = 0x1400257db;

    // 0x1a250b10d72ea150: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t667;
    *(uint8_t*)0x9910d0a4264aca68 = t667;

    // 0x1a250b10d72ea152: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t668;
    *(uint8_t*)0x9910d0a4264aca68 = t668;

    // 0x1a250b10d72ea154: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t669;
    *(uint8_t*)0x9910d0a4264aca68 = t669;

    // 0x1a250b10d72ea156: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t670;
    *(uint8_t*)0x9910d0a4264aca68 = t670;

    // 0x1a250b10d72ea158: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t671;
    *(uint8_t*)0x9910d0a4264aca68 = t671;

    // 0x1a250b10d72ea15a: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t672;
    *(uint8_t*)0x9910d0a4264aca68 = t672;

    // 0x1a250b10d72ea15c: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t673;
    *(uint8_t*)0x9910d0a4264aca68 = t673;

    // 0x1a250b10d72ea15e: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t674;
    *(uint8_t*)0x9910d0a4264aca68 = t674;

    // 0x1a250b10d72ea160: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t675;
    *(uint8_t*)0x9910d0a4264aca68 = t675;

    // 0x1a250b10d72ea162: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t676;
    *(uint8_t*)0x9910d0a4264aca68 = t676;

    // 0x1a250b10d72ea164: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t677;
    *(uint8_t*)0x9910d0a4264aca68 = t677;

    // 0x1a250b10d72ea166: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t678;
    *(uint8_t*)0x9910d0a4264aca68 = t678;

    // 0x1a250b10d72ea168: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t679;
    *(uint8_t*)0x9910d0a4264aca68 = t679;

    // 0x1a250b10d72ea16a: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t680;
    *(uint8_t*)0x9910d0a4264aca68 = t680;

    // 0x1a250b10d72ea16c: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t681;
    *(uint8_t*)0x9910d0a4264aca68 = t681;

    // 0x1a250b10d72ea16e: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t682;
    *(uint8_t*)0x9910d0a4264aca68 = t682;

    // 0x1a250b10d72ea170: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t683;
    *(uint8_t*)0x9910d0a4264aca68 = t683;

    // 0x1a250b10d72ea172: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t684;
    *(uint8_t*)0x9910d0a4264aca68 = t684;

    // 0x1a250b10d72ea174: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t685;
    *(uint8_t*)0x9910d0a4264aca68 = t685;

    // 0x1a250b10d72ea176: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t686;
    *(uint8_t*)0x9910d0a4264aca68 = t686;

    // 0x1a250b10d72ea178: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t687;
    *(uint8_t*)0x9910d0a4264aca68 = t687;

    // 0x1a250b10d72ea17a: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t688;
    *(uint8_t*)0x9910d0a4264aca68 = t688;

    // 0x1a250b10d72ea17c: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t689;
    *(uint8_t*)0x9910d0a4264aca68 = t689;

    // 0x1a250b10d72ea17e: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t690;
    *(uint8_t*)0x9910d0a4264aca68 = t690;

    // 0x1a250b10d72ea180: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t691;
    *(uint8_t*)0x9910d0a4264aca68 = t691;

    // 0x1a250b10d72ea182: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t692;
    *(uint8_t*)0x9910d0a4264aca68 = t692;

    // 0x1a250b10d72ea184: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t693;
    *(uint8_t*)0x9910d0a4264aca68 = t693;

    // 0x1a250b10d72ea186: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t694;
    *(uint8_t*)0x9910d0a4264aca68 = t694;

    // 0x1a250b10d72ea188: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t695;
    *(uint8_t*)0x9910d0a4264aca68 = t695;

    // 0x1a250b10d72ea18a: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t696;
    *(uint8_t*)0x9910d0a4264aca68 = t696;

    // 0x1a250b10d72ea18c: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t697;
    *(uint8_t*)0x9910d0a4264aca68 = t697;

    // 0x1a250b10d72ea18e: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t698;
    *(uint8_t*)0x9910d0a4264aca68 = t698;

    // 0x1a250b10d72ea190: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t699;
    *(uint8_t*)0x9910d0a4264aca68 = t699;

    // 0x1a250b10d72ea192: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t700;
    *(uint8_t*)0x9910d0a4264aca68 = t700;

    // 0x1a250b10d72ea194: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t701;
    *(uint8_t*)0x9910d0a4264aca68 = t701;

    // 0x1a250b10d72ea196: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t702;
    *(uint8_t*)0x9910d0a4264aca68 = t702;

    // 0x1a250b10d72ea198: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t703;
    *(uint8_t*)0x9910d0a4264aca68 = t703;

    // 0x1a250b10d72ea19a: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t704;
    *(uint8_t*)0x9910d0a4264aca68 = t704;

    // 0x1a250b10d72ea19c: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t705;
    *(uint8_t*)0x9910d0a4264aca68 = t705;

    // 0x1a250b10d72ea19e: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t706;
    *(uint8_t*)0x9910d0a4264aca68 = t706;

    // 0x1a250b10d72ea1a0: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t707;
    *(uint8_t*)0x9910d0a4264aca68 = t707;

    // 0x1a250b10d72ea1a2: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t708;
    *(uint8_t*)0x9910d0a4264aca68 = t708;

    // 0x1a250b10d72ea1a4: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t709;
    *(uint8_t*)0x9910d0a4264aca68 = t709;
```
