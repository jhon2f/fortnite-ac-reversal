# Devirtualized pseudocode — chain driver_14049c9f0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049c9f0` |
| seed | `0xb3108f906d8f772d` |
| insns_emulated | `3772` |
| expected_insns | `880` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa5eeb1d428b713c3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 831 |
| raw mem_writes | 6773 |
| stmts after lifting | 2028 |
| constant-only writes before fold | 884 |
| constant-only writes after fold  | 884 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 413 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.13 |

## Final register state (meta.final_regs)

```
   rax = 0xa5eeb1d428b6fda7
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xa5eeb1d428b713c5
```

## CSE common sub-expressions

```
    t1 = (v3742 ^ v3740)
    t2 = (v3744 * v3740)
    t3 = (v3755 >> 0x3c)
    t4 = (v3764 >> 0x20)
    t5 = (v3766 >> (zext<64>(extract<7:0>(v3757)) & 0x3f))
    t6 = (v3773 ^ v3751)
    t7 = (v3789 ^ v3787)
    t8 = (v3791 * v3787)
    t9 = (v3802 >> 0x3c)
   t10 = (v3811 >> 0x20)
   t11 = (v3813 >> (zext<64>(extract<7:0>(v3804)) & 0x3f))
   t12 = (v3780 * v3740)
   t13 = (v3820 ^ v3798)
   t14 = (v3831 * v3787)
   t15 = (v3827 ^ v3838)
   t16 = (v3849 ^ v3842)
   t17 = concat(0x0, ((v3863 == 0) ? 0x1 : 0x0))
   t18 = (v3880 ^ v3878)
   t19 = (v3882 * v3878)
   t20 = (v3893 >> 0x3c)
   t21 = (v3902 >> 0x20)
   t22 = (v3904 >> (zext<64>(extract<7:0>(v3895)) & 0x3f))
   t23 = (v3911 ^ v3889)
   t24 = (v3918 * v3878)
   t25 = (v3925 ^ v3838)
   t26 = (v3947 ^ v3929)
   t27 = concat(0x0, ((v3961 == 0) ? 0x1 : 0x0))
   t28 = (v3989 ^ v3987)
   t29 = (v3991 * v3987)
   t30 = (v4002 >> 0x3c)
   t31 = (v4011 >> 0x20)
   t32 = (v4013 >> (zext<64>(extract<7:0>(v4004)) & 0x3f))
   t33 = (v4020 ^ v3998)
   t34 = (v4027 * v3987)
   t35 = (v4034 ^ v3838)
   t36 = (v4045 ^ v4038)
   t37 = concat(0x0, ((v4059 == 0) ? 0x1 : 0x0))
   t38 = (v4078 ^ v4076)
   t39 = (v4082 * v4076)
   t40 = (v4093 >> 0x3c)
   t41 = (v4102 >> 0x20)
   t42 = (v4104 >> (zext<64>(extract<7:0>(v4095)) & 0x3f))
   t43 = (v4120 ^ v4118)
   t44 = (v4122 * v4118)
   t45 = (v4133 >> 0x3c)
   t46 = (v4142 >> 0x20)
   t47 = (v4144 >> (zext<64>(extract<7:0>(v4135)) & 0x3f))
   t48 = (v4111 ^ v4089)
   t49 = (v4158 * v4076)
   t50 = (v4151 ^ v4129)
   t51 = (v4169 * v4118)
   t52 = (v4176 ^ v4165)
   t53 = (v4187 ^ v4180)
   t54 = (v4209 ^ v4196)
   t55 = (v4211 * v4196)
   t56 = (v4222 >> 0x3c)
   t57 = (v4231 >> 0x20)
   t58 = (v4233 >> (zext<64>(extract<7:0>(v4224)) & 0x3f))
   t59 = (v4240 ^ v4218)
   t60 = (v4247 * v4196)
   t61 = (v4254 ^ v4165)
   t62 = (v4265 ^ v4258)
   t63 = (v4267 | v4189)
   t64 = concat(extract<63:8>(v4189), ((v4292 == 1) ? 0x1 : 0x0))
   t65 = (v4298 ^ v4296)
   t66 = (v4300 * v4296)
   t67 = (v4311 >> 0x3c)
   t68 = (v4320 >> 0x20)
   t69 = (v4322 >> (zext<64>(extract<7:0>(v4313)) & 0x3f))
   t70 = concat(extract<63:8>(v4189), (((v4292 == 1) ? 0x1 : 0x0) & 0x1))
   t71 = (v4329 ^ v4307)
   t72 = (v4343 * v4296)
   t73 = (v4350 ^ v4165)
   t74 = concat(0x0, ((v4369 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v4376)
   t76 = zext<?>(v4379)
   t77 = (v4404 ^ v4402)
   t78 = (v4408 * v4402)
   t79 = (v4419 >> 0x3c)
   t80 = (v4428 >> 0x20)
   t81 = (v4430 >> (zext<64>(extract<7:0>(v4421)) & 0x3f))
   t82 = (v4446 ^ v4444)
   t83 = (v4450 * v4444)
   t84 = (v4461 >> 0x3c)
   t85 = (v4470 >> 0x20)
   t86 = (v4472 >> (zext<64>(extract<7:0>(v4463)) & 0x3f))
   t87 = (v4437 ^ v4415)
   t88 = (v4486 * v4402)
   t89 = (v4479 ^ v4457)
   t90 = (v4497 * v4444)
   t91 = (v4504 ^ v4493)
   t92 = (v4515 ^ v4508)
   t93 = (v4526 ^ v4524)
   t94 = (v4539 * v4524)
   t95 = (v4550 >> 0x3c)
   t96 = (v4559 >> 0x20)
   t97 = (v4561 >> (zext<64>(extract<7:0>(v4552)) & 0x3f))
   t98 = (v4568 ^ v4546)
   t99 = (v4575 * v4524)
  t100 = (v4582 ^ v4493)
  t101 = (v4593 ^ v4586)
  t102 = (v4595 | v4517)
  t103 = concat(extract<63:8>(v4517), ((v4618 == 1) ? 0x1 : 0x0))
  t104 = (v4624 ^ v4622)
  t105 = (v4626 * v4622)
  t106 = (v4637 >> 0x3c)
  t107 = (v4646 >> 0x20)
  t108 = (v4648 >> (zext<64>(extract<7:0>(v4639)) & 0x3f))
  t109 = concat(extract<63:8>(v4517), (((v4618 == 1) ? 0x1 : 0x0) & 0x1))
  t110 = (v4655 ^ v4633)
  t111 = (v4669 * v4622)
  t112 = (v4676 ^ v4493)
  t113 = concat(0x0, ((v4695 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v4702)
  t115 = zext<?>(v4705)
  t116 = (v4072 | v3974)
  t117 = (v3876 | v4724)
  t118 = (v4751 | v4738)
  t119 = (v4771 | v4778)
  t120 = (v4791 | v4753)
  t121 = (v4798 | v4706)
  t122 = (v4812 * v4805)
  t123 = (v4820 ^ v4818)
  t124 = (v4822 * v4818)
  t125 = (v4833 >> 0x3c)
  t126 = (v4842 >> 0x20)
  t127 = (v4844 >> (zext<64>(extract<7:0>(v4835)) & 0x3f))
  t128 = (v4858 + v4814)
  t129 = (v4851 ^ v4829)
  t130 = (v4870 * v4818)
  t131 = (v4883 ^ v4881)
  t132 = (v4885 * v4881)
  t133 = (v4896 >> 0x3c)
  t134 = (v4905 >> 0x20)
  t135 = (v4907 >> (zext<64>(extract<7:0>(v4898)) & 0x3f))
  t136 = (v4914 ^ v4892)
  t137 = (v4932 ^ v4930)
  t138 = (v4934 * v4930)
  t139 = (v4945 >> 0x3c)
  t140 = (v4954 >> 0x20)
  t141 = (v4956 >> (zext<64>(extract<7:0>(v4947)) & 0x3f))
  t142 = (v4928 * v4881)
  t143 = (v4963 ^ v4941)
  t144 = (v4974 * v4930)
  t145 = (v4981 ^ v4877)
  t146 = (v4994 ^ v4992)
  t147 = (v4996 * v4992)
  t148 = (v5007 >> 0x3c)
  t149 = (v5016 >> 0x20)
  t150 = (v5018 >> (zext<64>(extract<7:0>(v5009)) & 0x3f))
  t151 = (v5032 ^ v4985)
  t152 = (v5025 ^ v5003)
  t153 = (v5041 * v4992)
  t154 = (v4868 * v2053)
  t155 = (v5048 ^ v4877)
  t156 = (v5076 ^ v5069)
  t157 = (v5085 ^ v4877)
  t158 = (v5105 + v5087)
  t159 = (v5078 | v5034)
  t160 = concat(0x0, ((v5127 == 1) ? 0x1 : 0x0))
  t161 = (v5133 ^ v5131)
  t162 = (v5135 * v5131)
  t163 = (v5146 >> 0x3c)
  t164 = (v5155 >> 0x20)
  t165 = (v5157 >> (zext<64>(extract<7:0>(v5148)) & 0x3f))
  t166 = (v5164 ^ v5142)
  t167 = (v5283 * v5131)
  t168 = (v5290 ^ v4877)
  t169 = concat(0x0, ((v5309 == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v5315)
  t171 = (v5334 | v3858)
  t172 = (v5107 * v5316)
  t173 = (v5360 - v5343)
  t174 = (v5336 | v4054)
  t175 = concat(0x0, ((v5390 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v5394)
  t177 = (v3738 ^ v5402)
  t178 = (v5404 * v5402)
  t179 = (v5415 >> 0x3c)
  t180 = (v5424 >> 0x20)
  t181 = (v5426 >> (zext<64>(extract<7:0>(v5417)) & 0x3f))
  t182 = (v5433 ^ v5411)
  t183 = (v5440 * v5402)
  t184 = (v5447 ^ v3838)
  t185 = (v5372 + v5343)
  t186 = (v5466 - v5458)
  t187 = (v5476 + v5468)
  t188 = (v5488 ^ v5486)
  t189 = (v5490 * v5486)
  t190 = (v5501 >> 0x3c)
  t191 = (v5510 >> 0x20)
  t192 = (v5512 >> (zext<64>(extract<7:0>(v5503)) & 0x3f))
  t193 = (v5478 * v5395)
  t194 = (v5526 + v5458)
  t195 = (v5519 ^ v5497)
  t196 = (v5540 * v5486)
  t197 = (v5547 ^ v4165)
  t198 = (v5569 - v5532)
  t199 = (v5583 - v5532)
  t200 = (v5585 - v5579)
  t201 = (v5601 + v5593)
  t202 = (v5613 ^ v5611)
  t203 = (v5615 * v5611)
  t204 = (v5626 >> 0x3c)
  t205 = (v5635 >> 0x20)
  t206 = (v5637 >> (zext<64>(extract<7:0>(v5628)) & 0x3f))
  t207 = (v5644 ^ v5622)
  t208 = (v5651 * v5611)
  t209 = (v5658 ^ v4493)
  t210 = (v5603 * v4380)
  t211 = (v5579 + v5680)
  t212 = (v5684 + v5532)
  t213 = (v5694 - v5532)
  t214 = (v5696 - v5579)
  t215 = (v5704 - v5680)
  t216 = (v5720 - v5686)
  t217 = (v5712 - v5732)
  t218 = (v5744 + v5736)
  t219 = (v5686 + v5754)
  t220 = (v5756 + v5732)
  t221 = (v5772 + v5764)
  t222 = (v5746 * v5782)
  t223 = (v5774 + v5784)
  t224 = (v5186 - v5863)
  t225 = (v5879 | v5530)
  t226 = (v5881 * v5871)
  t227 = (v5903 - v5863)
  t228 = (v5863 + v5899)
  t229 = (v5905 - v5899)
  t230 = (v5871 - v5899)
  t231 = (v5913 + v5937)
  t232 = (v5929 - v5937)
  t233 = (v5949 * v5782)
  t234 = (v5957 + v5941)
  t235 = zext<?>(v5997)
  t236 = zext<?>(v6000)
  t237 = (v6008 >> 0x18)
  t238 = concat(0x0, ((v6028 == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v6036)
  t240 = (v6045 << 0x18)
  t241 = (v6001 | v6047)
  t242 = (v6010 >> 0x30)
  t243 = concat(0x0, ((v6080 == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v6084)
  t245 = zext<?>(v6092)
  t246 = (v6101 & v6054)
  t247 = (v6093 << 0x30)
  t248 = (v6103 | v6110)
  t249 = (v6146 * v5530)
  t250 = (v6154 + v6136)
  t251 = (v6237 + v5451)
  t252 = (v6245 * v5530)
  t253 = (v6210 - v6253)
  t254 = (v6265 + v6257)
  t255 = (v6275 - v6117)
  t256 = -(v6158)
  t257 = (v6306 * v6308)
  t258 = (v6327 | v5530)
  t259 = (v6334 | v6308)
  t260 = (v6267 * v6308)
  t261 = (v6352 * v5316)
  t262 = (v6358 + v6354)
  t263 = (v6354 - v6370)
  t264 = (v6393 + v6385)
  t265 = (v6395 * v5530)
  t266 = (v6385 - v6414)
  t267 = (v6437 + v6429)
  t268 = (v6439 * v6308)
  t269 = (v6308 | v6325)
  t270 = (v6469 | v5530)
  t271 = (v6471 | v6478)
  t272 = (v6480 | v6462)
  t273 = (v6487 * v6277)
  t274 = (v6494 + v6117)
  t275 = (v6561 * v6563)
  t276 = (v6563 - v6569)
  t277 = (v6565 - v6569)
  t278 = (v6583 - v6579)
  t279 = (v6591 * v5530)
  t280 = (v6571 - v6579)
  t281 = (v6579 + v6569)
  t282 = (v6611 + v6599)
  t283 = (v6603 - v6599)
  t284 = (v6462 | v6478)
  t285 = (v6627 * v6635)
  t286 = (v6642 + v6619)
  t287 = (v6667 + v3661)
  t288 = (v6683 + v6685)
  t289 = (v6675 - v6685)
  t290 = (v6298 - v6685)
  t291 = (v6687 + v6713)
  t292 = (v6703 - v6713)
  t293 = (v6725 * v6478)
  t294 = (v6733 + v6717)
  t295 = (v6769 - v2865)
  t296 = (v6771 - v6170)
  t297 = (v6789 + v6787)
  t298 = (v6341 | v6478)
  t299 = (v6799 * v6791)
  t300 = (v6531 + v6806)
  t301 = (v6837 - v6829)
  t302 = (v6839 + v6847)
  t303 = (v6857 * v6849)
  t304 = (v6863 - v6829)
  t305 = (v6865 - v6859)
  t306 = (v6873 + v6847)
  t307 = (v6849 - v6859)
  t308 = (v6859 + v6829)
  t309 = (v6889 - v6905)
  t310 = (v6897 + v6905)
  t311 = (v6927 + v6919)
  t312 = (v6911 * v6478)
  t313 = (v6929 + v6937)
  t314 = (v6962 + v6960)
  t315 = (v6964 - v6253)
  t316 = (v6972 - v6348)
  t317 = (v6990 + v6988)
  t318 = (v6348 + v6253)
  t319 = (v7008 + v7000)
  t320 = (v6992 * v6478)
  t321 = (v7010 + v7018)
  t322 = (v7041 * v5316)
  t323 = (v7043 + v7047)
  t324 = (v7047 - v7057)
  t325 = (v7067 + v7059)
  t326 = (v7081 + v5551)
  t327 = (v7059 - v7077)
  t328 = (v7083 + v7091)
  t329 = (v7099 * v4380)
  t330 = (v7111 + v6960)
  t331 = (v7113 + v7077)
  t332 = (v7131 + v7129)
  t333 = (v7133 + v7107)
  t334 = (v6429 - v7160)
  t335 = (v7170 + v7162)
  t336 = (v7162 - v7180)
  t337 = (v7192 + v7184)
  t338 = (v7194 * v6478)
  t339 = (v7049 + v6370)
  t340 = (v7206 + v6414)
  t341 = (v7214 + v7160)
  t342 = (v7222 + v7180)
  t343 = (v7230 + v7202)
  t344 = (v7246 + v7238)
  t345 = (v7248 + v5788)
  t346 = extract<63:56>(v2048)
  t347 = extract<55:48>(v2048)
  t348 = extract<47:40>(v2048)
  t349 = extract<39:32>(v2048)
  t350 = extract<31:24>(v2048)
  t351 = extract<23:16>(v2048)
  t352 = extract<15:8>(v2048)
  t353 = extract<63:56>(v2050)
  t354 = extract<55:48>(v2050)
  t355 = extract<47:40>(v2050)
  t356 = extract<39:32>(v2050)
  t357 = extract<31:24>(v2050)
  t358 = extract<23:16>(v2050)
  t359 = extract<15:8>(v2050)
  t360 = extract<63:56>(v2054)
  t361 = extract<55:48>(v2054)
  t362 = extract<47:40>(v2054)
  t363 = extract<39:32>(v2054)
  t364 = extract<31:24>(v2054)
  t365 = extract<23:16>(v2054)
  t366 = extract<15:8>(v2054)
  t367 = extract<63:56>(v2058)
  t368 = extract<55:48>(v2058)
  t369 = extract<47:40>(v2058)
  t370 = extract<39:32>(v2058)
  t371 = extract<31:24>(v2058)
  t372 = extract<23:16>(v2058)
  t373 = extract<15:8>(v2058)
  t374 = extract<63:56>(v2056)
  t375 = extract<55:48>(v2056)
  t376 = extract<47:40>(v2056)
  t377 = extract<39:32>(v2056)
  t378 = extract<31:24>(v2056)
  t379 = extract<23:16>(v2056)
  t380 = extract<15:8>(v2056)
  t381 = extract<63:56>(v2051)
  t382 = extract<55:48>(v2051)
  t383 = extract<47:40>(v2051)
  t384 = extract<39:32>(v2051)
  t385 = extract<31:24>(v2051)
  t386 = extract<23:16>(v2051)
  t387 = extract<15:8>(v2051)
  t388 = extract<63:56>(v2053)
  t389 = extract<55:48>(v2053)
  t390 = extract<47:40>(v2053)
  t391 = extract<39:32>(v2053)
  t392 = extract<31:24>(v2053)
  t393 = extract<23:16>(v2053)
  t394 = extract<15:8>(v2053)
  t395 = extract<63:56>(v2055)
  t396 = extract<55:48>(v2055)
  t397 = extract<47:40>(v2055)
  t398 = extract<39:32>(v2055)
  t399 = extract<31:24>(v2055)
  t400 = extract<23:16>(v2055)
  t401 = extract<15:8>(v2055)
  t402 = extract<63:56>(v2057)
  t403 = extract<55:48>(v2057)
  t404 = extract<47:40>(v2057)
  t405 = extract<39:32>(v2057)
  t406 = extract<31:24>(v2057)
  t407 = extract<23:16>(v2057)
  t408 = extract<15:8>(v2057)
  t409 = extract<63:56>(v2403)
  t410 = extract<55:48>(v2403)
  t411 = extract<47:40>(v2403)
  t412 = extract<39:32>(v2403)
  t413 = extract<31:24>(v2403)
  t414 = extract<23:16>(v2403)
  t415 = extract<15:8>(v2403)
  t416 = extract<63:56>(v2059)
  t417 = extract<55:48>(v2059)
  t418 = extract<47:40>(v2059)
  t419 = extract<39:32>(v2059)
  t420 = extract<31:24>(v2059)
  t421 = extract<23:16>(v2059)
  t422 = extract<15:8>(v2059)
  t423 = extract<63:56>(v2049)
  t424 = extract<55:48>(v2049)
  t425 = extract<47:40>(v2049)
  t426 = extract<39:32>(v2049)
  t427 = extract<31:24>(v2049)
  t428 = extract<23:16>(v2049)
  t429 = extract<15:8>(v2049)
  t430 = extract<63:56>(v3858)
  t431 = extract<55:48>(v3858)
  t432 = extract<47:40>(v3858)
  t433 = extract<39:32>(v3858)
  t434 = extract<31:24>(v3858)
  t435 = extract<23:16>(v3858)
  t436 = extract<15:8>(v3858)
  t437 = extract<63:56>(v3838)
  t438 = extract<55:48>(v3838)
  t439 = extract<47:40>(v3838)
  t440 = extract<39:32>(v3838)
  t441 = extract<31:24>(v3838)
  t442 = extract<23:16>(v3838)
  t443 = extract<15:8>(v3838)
  t444 = extract<63:56>(v3956)
  t445 = extract<55:48>(v3956)
  t446 = extract<47:40>(v3956)
  t447 = extract<39:32>(v3956)
  t448 = extract<31:24>(v3956)
  t449 = extract<23:16>(v3956)
  t450 = extract<15:8>(v3956)
  t451 = extract<63:56>(v4054)
  t452 = extract<55:48>(v4054)
  t453 = extract<47:40>(v4054)
  t454 = extract<39:32>(v4054)
  t455 = extract<31:24>(v4054)
  t456 = extract<23:16>(v4054)
  t457 = extract<15:8>(v4054)
  t458 = extract<63:56>(v4080)
  t459 = extract<55:48>(v4080)
  t460 = extract<47:40>(v4080)
  t461 = extract<39:32>(v4080)
  t462 = extract<31:24>(v4080)
  t463 = extract<23:16>(v4080)
  t464 = extract<15:8>(v4080)
  t465 = (v4354 - v4361)
  t466 = (((v4292 == 1) ? 0x1 : 0x0) & 0x1)
  t467 = zext<?>(v4375)
  t468 = (extract<31:0>(v4373) & v4376)
  t469 = extract<63:56>(v4380)
  t470 = extract<55:48>(v4380)
  t471 = extract<47:40>(v4380)
  t472 = extract<39:32>(v4380)
  t473 = extract<31:24>(v4379)
  t474 = extract<23:16>(v4379)
  t475 = extract<15:8>(v4379)
  t476 = extract<63:56>(v4448)
  t477 = extract<55:48>(v4448)
  t478 = extract<47:40>(v4448)
  t479 = extract<39:32>(v4448)
  t480 = extract<31:24>(v4448)
  t481 = extract<23:16>(v4448)
  t482 = extract<15:8>(v4448)
  t483 = (v4680 - v4687)
  t484 = (((v4618 == 1) ? 0x1 : 0x0) & 0x1)
  t485 = zext<?>(v4701)
  t486 = (extract<31:0>(v4699) & v4702)
  t487 = extract<63:56>(v4706)
  t488 = extract<55:48>(v4706)
  t489 = extract<47:40>(v4706)
  t490 = extract<39:32>(v4706)
  t491 = extract<31:24>(v4705)
  t492 = extract<23:16>(v4705)
  t493 = extract<15:8>(v4705)
  t494 = extract<63:56>(v4753)
  t495 = extract<55:48>(v4753)
  t496 = extract<47:40>(v4753)
  t497 = extract<39:32>(v4753)
  t498 = extract<31:24>(v4753)
  t499 = extract<23:16>(v4753)
  t500 = extract<15:8>(v4753)
  t501 = extract<63:56>(v5054)
  t502 = extract<55:48>(v5054)
  t503 = extract<47:40>(v5054)
  t504 = extract<39:32>(v5054)
  t505 = extract<31:24>(v5054)
  t506 = extract<23:16>(v5054)
  t507 = extract<15:8>(v5054)
  t508 = extract<63:56>(v5087)
  t509 = extract<55:48>(v5087)
  t510 = extract<47:40>(v5087)
  t511 = extract<39:32>(v5087)
  t512 = extract<31:24>(v5087)
  t513 = extract<23:16>(v5087)
  t514 = extract<15:8>(v5087)
  t515 = extract<63:56>(v5188)
  t516 = extract<55:48>(v5188)
  t517 = extract<47:40>(v5188)
  t518 = extract<39:32>(v5188)
  t519 = extract<31:24>(v5188)
  t520 = extract<23:16>(v5188)
  t521 = extract<15:8>(v5188)
  t522 = extract<63:56>(v5214)
  t523 = extract<55:48>(v5214)
  t524 = extract<47:40>(v5214)
  t525 = extract<39:32>(v5214)
  t526 = extract<31:24>(v5214)
  t527 = extract<23:16>(v5214)
  t528 = extract<15:8>(v5214)
  t529 = extract<63:56>(v5227)
  t530 = extract<55:48>(v5227)
  t531 = extract<47:40>(v5227)
  t532 = extract<39:32>(v5227)
  t533 = extract<31:24>(v5227)
  t534 = extract<23:16>(v5227)
  t535 = extract<15:8>(v5227)
  t536 = extract<63:56>(v5240)
  t537 = extract<55:48>(v5240)
  t538 = extract<47:40>(v5240)
  t539 = extract<39:32>(v5240)
  t540 = extract<31:24>(v5240)
  t541 = extract<23:16>(v5240)
  t542 = extract<15:8>(v5240)
  t543 = extract<63:56>(v5253)
  t544 = extract<55:48>(v5253)
  t545 = extract<47:40>(v5253)
  t546 = extract<39:32>(v5253)
  t547 = extract<31:24>(v5253)
  t548 = extract<23:16>(v5253)
  t549 = extract<15:8>(v5253)
  t550 = (v5294 - v5301)
  t551 = (extract<31:0>(v5313) & extract<31:0>(v5129))
  t552 = extract<63:56>(v5316)
  t553 = extract<55:48>(v5316)
  t554 = extract<47:40>(v5316)
  t555 = extract<39:32>(v5316)
  t556 = extract<31:24>(v5315)
  t557 = extract<23:16>(v5315)
  t558 = extract<15:8>(v5315)
  t559 = (extract<31:0>(v5392) & 0x1)
  t560 = extract<63:56>(v5551)
  t561 = extract<55:48>(v5551)
  t562 = extract<47:40>(v5551)
  t563 = extract<39:32>(v5551)
  t564 = extract<31:24>(v5551)
  t565 = extract<23:16>(v5551)
  t566 = extract<15:8>(v5551)
  t567 = extract<63:56>(v5662)
  t568 = extract<55:48>(v5662)
  t569 = extract<47:40>(v5662)
  t570 = extract<39:32>(v5662)
  t571 = extract<31:24>(v5662)
  t572 = extract<23:16>(v5662)
  t573 = extract<15:8>(v5662)
  t574 = extract<63:56>(v5788)
  t575 = extract<55:48>(v5788)
  t576 = extract<47:40>(v5788)
  t577 = extract<39:32>(v5788)
  t578 = extract<31:24>(v5788)
  t579 = extract<23:16>(v5788)
  t580 = extract<15:8>(v5788)
  t581 = extract<63:56>(v5881)
  t582 = extract<55:48>(v5881)
  t583 = extract<47:40>(v5881)
  t584 = extract<39:32>(v5881)
  t585 = extract<31:24>(v5881)
  t586 = extract<23:16>(v5881)
  t587 = extract<15:8>(v5881)
  t588 = extract<63:56>(v5796)
  t589 = extract<55:48>(v5796)
  t590 = extract<47:40>(v5796)
  t591 = extract<39:32>(v5796)
  t592 = extract<31:24>(v5796)
  t593 = extract<23:16>(v5796)
  t594 = extract<15:8>(v5796)
  t595 = extract<63:56>(v5961)
  t596 = extract<55:48>(v5961)
  t597 = extract<47:40>(v5961)
  t598 = extract<39:32>(v5961)
  t599 = extract<31:24>(v5961)
  t600 = extract<23:16>(v5961)
  t601 = extract<15:8>(v5961)
  t602 = extract<31:0>((v5995 + v5993))
  t603 = (v5997 & 0xffffff)
  t604 = (v6000 - 0x160)
  t605 = (extract<31:0>(v6012) + extract<31:0>(v6034))
  t606 = (v6036 & 0xffffff)
  t607 = (extract<31:0>(v6082) & extract<31:0>(v6034))
  t608 = (v6084 + extract<31:0>(v6061))
  t609 = extract<63:56>(v6285)
  t610 = extract<55:48>(v6285)
  t611 = extract<47:40>(v6285)
  t612 = extract<39:32>(v6285)
  t613 = extract<31:24>(v6285)
  t614 = extract<23:16>(v6285)
  t615 = extract<15:8>(v6285)
  t616 = extract<63:56>(v6310)
  t617 = extract<55:48>(v6310)
  t618 = extract<47:40>(v6310)
  t619 = extract<39:32>(v6310)
  t620 = extract<31:24>(v6310)
  t621 = extract<23:16>(v6310)
  t622 = extract<15:8>(v6310)
  t623 = extract<63:56>(v6370)
  t624 = extract<55:48>(v6370)
  t625 = extract<47:40>(v6370)
  t626 = extract<39:32>(v6370)
  t627 = extract<31:24>(v6370)
  t628 = extract<23:16>(v6370)
  t629 = extract<15:8>(v6370)
  t630 = extract<63:56>(v5530)
  t631 = extract<55:48>(v5530)
  t632 = extract<47:40>(v5530)
  t633 = extract<39:32>(v5530)
  t634 = extract<31:24>(v5394)
  t635 = extract<23:16>(v5394)
  t636 = extract<15:8>(v5394)
  t637 = extract<63:56>(v6414)
  t638 = extract<55:48>(v6414)
  t639 = extract<47:40>(v6414)
  t640 = extract<39:32>(v6414)
  t641 = extract<31:24>(v6414)
  t642 = extract<23:16>(v6414)
  t643 = extract<15:8>(v6414)
  t644 = extract<63:56>(v6447)
  t645 = extract<55:48>(v6447)
  t646 = extract<47:40>(v6447)
  t647 = extract<39:32>(v6447)
  t648 = extract<31:24>(v6447)
  t649 = extract<23:16>(v6447)
  t650 = extract<15:8>(v6447)
  t651 = extract<63:56>(v6498)
  t652 = extract<55:48>(v6498)
  t653 = extract<47:40>(v6498)
  t654 = extract<39:32>(v6498)
  t655 = extract<31:24>(v6498)
  t656 = extract<23:16>(v6498)
  t657 = extract<15:8>(v6498)
  t658 = extract<63:56>(v6646)
  t659 = extract<55:48>(v6646)
  t660 = extract<47:40>(v6646)
  t661 = extract<39:32>(v6646)
  t662 = extract<31:24>(v6646)
  t663 = extract<23:16>(v6646)
  t664 = extract<15:8>(v6646)
  t665 = extract<63:56>(v6737)
  t666 = extract<55:48>(v6737)
  t667 = extract<47:40>(v6737)
  t668 = extract<39:32>(v6737)
  t669 = extract<31:24>(v6737)
  t670 = extract<23:16>(v6737)
  t671 = extract<15:8>(v6737)
  t672 = extract<63:56>(v6756)
  t673 = extract<55:48>(v6756)
  t674 = extract<47:40>(v6756)
  t675 = extract<39:32>(v6756)
  t676 = extract<31:24>(v6756)
  t677 = extract<23:16>(v6756)
  t678 = extract<15:8>(v6756)
  t679 = extract<63:56>(v6810)
  t680 = extract<55:48>(v6810)
  t681 = extract<47:40>(v6810)
  t682 = extract<39:32>(v6810)
  t683 = extract<31:24>(v6810)
  t684 = extract<23:16>(v6810)
  t685 = extract<15:8>(v6810)
  t686 = extract<63:56>(v6941)
  t687 = extract<55:48>(v6941)
  t688 = extract<47:40>(v6941)
  t689 = extract<39:32>(v6941)
  t690 = extract<31:24>(v6941)
  t691 = extract<23:16>(v6941)
  t692 = extract<15:8>(v6941)
  t693 = extract<63:56>(v7022)
  t694 = extract<55:48>(v7022)
  t695 = extract<47:40>(v7022)
  t696 = extract<39:32>(v7022)
  t697 = extract<31:24>(v7022)
  t698 = extract<23:16>(v7022)
  t699 = extract<15:8>(v7022)
  t700 = extract<63:56>(v7141)
  t701 = extract<55:48>(v7141)
  t702 = extract<47:40>(v7141)
  t703 = extract<39:32>(v7141)
  t704 = extract<31:24>(v7141)
  t705 = extract<23:16>(v7141)
  t706 = extract<15:8>(v7141)
  t707 = extract<7:0>(v7324)
  t708 = (0x2 * extract<7:0>(v7324))
  t709 = (0x3 * extract<7:0>(v7324))
  t710 = (0x4 * extract<7:0>(v7324))
  t711 = (0x5 * extract<7:0>(v7324))
  t712 = (0x6 * extract<7:0>(v7324))
  t713 = (0x7 * extract<7:0>(v7324))
  t714 = (0x8 * extract<7:0>(v7324))
  t715 = (0x9 * extract<7:0>(v7324))
  t716 = (0xa * extract<7:0>(v7324))
  t717 = (0xb * extract<7:0>(v7324))
  t718 = (0xc * extract<7:0>(v7324))
  t719 = (0xd * extract<7:0>(v7324))
  t720 = (0xe * extract<7:0>(v7324))
  t721 = (0xf * extract<7:0>(v7324))
  t722 = (0x10 * extract<7:0>(v7324))
  t723 = (0x11 * extract<7:0>(v7324))
  t724 = (0x12 * extract<7:0>(v7324))
  t725 = (0x13 * extract<7:0>(v7324))
  t726 = (0x14 * extract<7:0>(v7324))
  t727 = (0x15 * extract<7:0>(v7324))
  t728 = (0x16 * extract<7:0>(v7324))
  t729 = (0x17 * extract<7:0>(v7324))
  t730 = (0x18 * extract<7:0>(v7324))
  t731 = (0x19 * extract<7:0>(v7324))
  t732 = (0x1a * extract<7:0>(v7324))
  t733 = (0x1b * extract<7:0>(v7324))
  t734 = (0x1c * extract<7:0>(v7324))
  t735 = (0x1d * extract<7:0>(v7324))
  t736 = (0x1e * extract<7:0>(v7324))
  t737 = (0x1f * extract<7:0>(v7324))
  t738 = (0x20 * extract<7:0>(v7324))
  t739 = (0x21 * extract<7:0>(v7324))
  t740 = (0x22 * extract<7:0>(v7324))
  t741 = (0x23 * extract<7:0>(v7324))
  t742 = (0x24 * extract<7:0>(v7324))
  t743 = (0x25 * extract<7:0>(v7324))
  t744 = (0x26 * extract<7:0>(v7324))
  t745 = (0x27 * extract<7:0>(v7324))
  t746 = (0x28 * extract<7:0>(v7324))
  t747 = (0x29 * extract<7:0>(v7324))
  t748 = (0x2a * extract<7:0>(v7324))
  t749 = (0x2b * extract<7:0>(v7324))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425048b1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416a2843: mov rbp, rsp
    rbp = v2770;

    // 0x1416a284d: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1416a288a: mov rdi, rdx
    rdi = v2850;

    // 0x1416a2891: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1416a28b6: imul r9, rdi
    r9 = v2886;

    // 0x1416a28e1: mov rsi, rdx
    rsi = v2865;

    // 0x1416a28f8: imul rcx, rdi
    rcx = v2969;

    // 0x1416a290e: mov r10, rdx
    r10 = v2998;

    // 0x1416a2915: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1416a292a: mov rbx, r8
    rbx = v2792;

    // 0x1416a2944: imul rdx, r10
    rdx = v3055;

    // 0x1416a295a: mov r14, rdi
    r14 = v3013;

    // 0x1416a2960: mov r13, rdi
    r13 = v3013;

    // 0x1416a2978: mov r9, rdx
    r9 = v3140;

    // 0x1416a2986: add r9, rax
    r9 = v3153;

    // 0x1416a2994: mov r15, r12
    r15 = v3176;

    // 0x1416a299b: mov r10, r9
    r10 = v3157;

    // 0x1416a299e: add r9, r15
    r9 = v3182;

    // 0x1416a29ac: mov rcx, r9
    rcx = v3191;

    // 0x1416a29af: mov r8, r9
    r8 = v3191;

    // 0x1416a29bc: add r9, r11
    r9 = v3220;

    // 0x1416a29bf: mov r11, r9
    r11 = v3222;

    // 0x1416a29c2: sub r9, rsi
    r9 = v3222;

    // 0x1416a29fc: mov rdi, rax
    rdi = v3153;

    // 0x1416a29ff: add r15, rax
    r15 = v3153;

    // 0x1416a2a12: mov rax, qword ptr [rbp - 0x10]
    rax = v2673;

    // 0x1416a2a16: mov rax, qword ptr [rax + 0xc0]
    rax = v2390;

    // 0x1416a2a37: mov rbx, rcx
    rbx = v3304;

    // 0x1416a2a58: mov r13, rcx
    r13 = v3304;

    // 0x1416a2aa0: imul r12, qword ptr [rbp - 0x18]
    r12 = v3551;

    // 0x1416a2aff: add rax, r15
    rax = v3705;

    // 0x1416a2b06: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2673;

    // 0x1416a2b0a: mov r11, qword ptr [rdx + 0x88]
    r11 = v2058;

    // 0x1416a2b1b: mov r8, r11
    r8 = v3738;

    // 0x1416a2b1e: xor r8, rsi
    r8 = t1;

    // 0x1416a2b21: imul r8, rsi
    r8 = t2;

    // 0x1416a2b25: mov rcx, r8
    rcx = v3751;

    // 0x1416a2b28: shr rcx, 0x3c
    rcx = t3;

    // 0x1416a2b2c: mov rax, r8
    rax = v3751;

    // 0x1416a2b2f: shr rax, 0x20
    rax = t4;

    // 0x1416a2b33: shr rax, cl
    rax = t5;

    // 0x1416a2b36: xor rax, r8
    rax = t6;

    // 0x1416a2b43: mov r9, r11
    r9 = v3738;

    // 0x1416a2b46: xor r9, r8
    r9 = t7;

    // 0x1416a2b49: imul r9, r8
    r9 = t8;

    // 0x1416a2b4d: mov rcx, r9
    rcx = v3798;

    // 0x1416a2b50: shr rcx, 0x3c
    rcx = t9;

    // 0x1416a2b54: mov rdi, r9
    rdi = v3798;

    // 0x1416a2b57: shr rdi, 0x20
    rdi = t10;

    // 0x1416a2b5b: shr rdi, cl
    rdi = t11;

    // 0x1416a2b5e: imul rax, rsi
    rax = t12;

    // 0x1416a2b62: xor rdi, r9
    rdi = t13;

    // 0x1416a2b65: imul rdi, r8
    rdi = t14;

    // 0x1416a2b69: xor rax, rdi
    rax = t15;

    // 0x1416a2b79: xor rcx, rax
    rcx = t16;

    // 0x1416a2b80: setne r10b
    r10 = t17;

    // 0x1416a2b8e: mov rsi, r11
    rsi = v3738;

    // 0x1416a2b91: xor rsi, rax
    rsi = t18;

    // 0x1416a2b94: imul rsi, rax
    rsi = t19;

    // 0x1416a2b98: mov rcx, rsi
    rcx = v3889;

    // 0x1416a2b9b: shr rcx, 0x3c
    rcx = t20;

    // 0x1416a2b9f: mov r8, rsi
    r8 = v3889;

    // 0x1416a2ba2: shr r8, 0x20
    r8 = t21;

    // 0x1416a2ba6: shr r8, cl
    r8 = t22;

    // 0x1416a2ba9: xor r8, rsi
    r8 = t23;

    // 0x1416a2bac: imul r8, rax
    r8 = t24;

    // 0x1416a2bb0: xor r8, rdi
    r8 = t25;

    // 0x1416a2bc3: xor rax, r8
    rax = t26;

    // 0x1416a2bca: setne cl
    rcx = t27;

    // 0x1416a2bdb: mov rsi, r11
    rsi = v3738;

    // 0x1416a2bde: xor rsi, rax
    rsi = t28;

    // 0x1416a2be1: imul rsi, rax
    rsi = t29;

    // 0x1416a2be5: mov rcx, rsi
    rcx = v3998;

    // 0x1416a2be8: shr rcx, 0x3c
    rcx = t30;

    // 0x1416a2bec: mov r8, rsi
    r8 = v3998;

    // 0x1416a2bef: shr r8, 0x20
    r8 = t31;

    // 0x1416a2bf3: shr r8, cl
    r8 = t32;

    // 0x1416a2bf6: xor r8, rsi
    r8 = t33;

    // 0x1416a2bf9: imul r8, rax
    r8 = t34;

    // 0x1416a2bfd: xor r8, rdi
    r8 = t35;

    // 0x1416a2c0c: xor rcx, r8
    rcx = t36;

    // 0x1416a2c13: setne al
    rax = t37;

    // 0x1416a2c16: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x1416a2c27: mov rbx, rcx
    rbx = v4074;

    // 0x1416a2c2a: mov rdi, rcx
    rdi = v4074;

    // 0x1416a2c2d: xor rbx, rsi
    rbx = t38;

    // 0x1416a2c30: imul rbx, rsi
    rbx = t39;

    // 0x1416a2c34: mov rcx, rbx
    rcx = v4089;

    // 0x1416a2c37: shr rcx, 0x3c
    rcx = t40;

    // 0x1416a2c3b: mov r9, rbx
    r9 = v4089;

    // 0x1416a2c3e: shr r9, 0x20
    r9 = t41;

    // 0x1416a2c42: shr r9, cl
    r9 = t42;

    // 0x1416a2c4f: mov r14, rdi
    r14 = v4080;

    // 0x1416a2c52: xor r14, r8
    r14 = t43;

    // 0x1416a2c55: imul r14, r8
    r14 = t44;

    // 0x1416a2c59: mov rcx, r14
    rcx = v4129;

    // 0x1416a2c5c: shr rcx, 0x3c
    rcx = t45;

    // 0x1416a2c60: mov r15, r14
    r15 = v4129;

    // 0x1416a2c63: shr r15, 0x20
    r15 = t46;

    // 0x1416a2c67: shr r15, cl
    r15 = t47;

    // 0x1416a2c6a: xor r9, rbx
    r9 = t48;

    // 0x1416a2c6d: imul r9, rsi
    r9 = t49;

    // 0x1416a2c71: xor r15, r14
    r15 = t50;

    // 0x1416a2c74: imul r15, r8
    r15 = t51;

    // 0x1416a2c78: xor r15, r9
    r15 = t52;

    // 0x1416a2c85: xor rsi, r15
    rsi = t53;

    // 0x1416a2c99: mov rbx, rdi
    rbx = v4080;

    // 0x1416a2c9c: xor rbx, r8
    rbx = t54;

    // 0x1416a2c9f: imul rbx, r8
    rbx = t55;

    // 0x1416a2ca3: mov rcx, rbx
    rcx = v4218;

    // 0x1416a2ca6: shr rcx, 0x3c
    rcx = t56;

    // 0x1416a2caa: mov r14, rbx
    r14 = v4218;

    // 0x1416a2cad: shr r14, 0x20
    r14 = t57;

    // 0x1416a2cb1: shr r14, cl
    r14 = t58;

    // 0x1416a2cb4: xor r14, rbx
    r14 = t59;

    // 0x1416a2cb7: imul r14, r8
    r14 = t60;

    // 0x1416a2cbb: xor r14, r9
    r14 = t61;

    // 0x1416a2cc8: xor rcx, r14
    rcx = t62;

    // 0x1416a2ccb: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2792;

    // 0x1416a2cd1: mov r12, qword ptr [rbp - 0x28]
    r12 = v2915;

    // 0x1416a2cd8: or rcx, rsi
    rcx = t63;

    // 0x1416a2cdb: sete sil
    rsi = t64;

    // 0x1416a2ce9: mov r14, rdi
    r14 = v4080;

    // 0x1416a2cec: xor r14, r8
    r14 = t65;

    // 0x1416a2cef: imul r14, r8
    r14 = t66;

    // 0x1416a2cf3: mov rcx, r14
    rcx = v4307;

    // 0x1416a2cf6: shr rcx, 0x3c
    rcx = t67;

    // 0x1416a2cfa: mov r15, r14
    r15 = v4307;

    // 0x1416a2cfd: shr r15, 0x20
    r15 = t68;

    // 0x1416a2d01: shr r15, cl
    r15 = t69;

    // 0x1416a2d04: and sil, r12b
    rsi = t70;

    // 0x1416a2d07: xor r15, r14
    r15 = t71;

    // 0x1416a2d0a: imul r15, r8
    r15 = t72;

    // 0x1416a2d0e: xor r15, r9
    r15 = t73;

    // 0x1416a2d23: sete dil
    rdi = t74;

    // 0x1416a2d27: movzx ecx, sil
    rcx = t75;

    // 0x1416a2d2b: and edi, ecx
    rdi = t76;

    // 0x1416a2d31: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2673;

    // 0x1416a2d35: mov rcx, qword ptr [rcx + 0x150]
    rcx = v2403;

    // 0x1416a2d46: mov r14, rcx
    r14 = v4400;

    // 0x1416a2d49: mov r8, rcx
    r8 = v4400;

    // 0x1416a2d4c: xor r14, rsi
    r14 = t77;

    // 0x1416a2d4f: imul r14, rsi
    r14 = t78;

    // 0x1416a2d53: mov rcx, r14
    rcx = v4415;

    // 0x1416a2d56: shr rcx, 0x3c
    rcx = t79;

    // 0x1416a2d5a: mov r13, r14
    r13 = v4415;

    // 0x1416a2d5d: shr r13, 0x20
    r13 = t80;

    // 0x1416a2d61: shr r13, cl
    r13 = t81;

    // 0x1416a2d6e: mov rdi, r8
    rdi = v4406;

    // 0x1416a2d71: mov r15, r8
    r15 = v4406;

    // 0x1416a2d74: xor rdi, r12
    rdi = t82;

    // 0x1416a2d77: imul rdi, r12
    rdi = t83;

    // 0x1416a2d7b: mov rcx, rdi
    rcx = v4457;

    // 0x1416a2d7e: shr rcx, 0x3c
    rcx = t84;

    // 0x1416a2d82: mov r8, rdi
    r8 = v4457;

    // 0x1416a2d85: shr r8, 0x20
    r8 = t85;

    // 0x1416a2d89: shr r8, cl
    r8 = t86;

    // 0x1416a2d8c: xor r13, r14
    r13 = t87;

    // 0x1416a2d8f: imul r13, rsi
    r13 = t88;

    // 0x1416a2d93: xor r8, rdi
    r8 = t89;

    // 0x1416a2d96: imul r8, r12
    r8 = t90;

    // 0x1416a2d9a: xor r8, r13
    r8 = t91;

    // 0x1416a2da7: xor rsi, r8
    rsi = t92;

    // 0x1416a2db4: mov r8, r15
    r8 = v4448;

    // 0x1416a2dbe: xor r8, rdi
    r8 = t93;

    // 0x1416a2dc1: imul r8, rdi
    r8 = t94;

    // 0x1416a2dc5: mov rcx, r8
    rcx = v4546;

    // 0x1416a2dc8: shr rcx, 0x3c
    rcx = t95;

    // 0x1416a2dcc: mov r14, r8
    r14 = v4546;

    // 0x1416a2dcf: shr r14, 0x20
    r14 = t96;

    // 0x1416a2dd3: shr r14, cl
    r14 = t97;

    // 0x1416a2dd6: xor r14, r8
    r14 = t98;

    // 0x1416a2dd9: imul r14, rdi
    r14 = t99;

    // 0x1416a2ddd: xor r14, r13
    r14 = t100;

    // 0x1416a2dea: xor rcx, r14
    rcx = t101;

    // 0x1416a2df0: mov rdx, qword ptr [rbp - 8]
    rdx = v2998;

    // 0x1416a2df7: or rcx, rsi
    rcx = t102;

    // 0x1416a2dfa: sete sil
    rsi = t103;

    // 0x1416a2e08: mov r8, r15
    r8 = v4448;

    // 0x1416a2e0b: xor r8, rdi
    r8 = t104;

    // 0x1416a2e0e: imul r8, rdi
    r8 = t105;

    // 0x1416a2e12: mov rcx, r8
    rcx = v4633;

    // 0x1416a2e15: shr rcx, 0x3c
    rcx = t106;

    // 0x1416a2e19: mov r12, r8
    r12 = v4633;

    // 0x1416a2e1c: shr r12, 0x20
    r12 = t107;

    // 0x1416a2e20: shr r12, cl
    r12 = t108;

    // 0x1416a2e23: and sil, dl
    rsi = t109;

    // 0x1416a2e26: xor r12, r8
    r12 = t110;

    // 0x1416a2e29: imul r12, rdi
    r12 = t111;

    // 0x1416a2e2d: xor r12, r13
    r12 = t112;

    // 0x1416a2e42: sete dil
    rdi = t113;

    // 0x1416a2e46: movzx ecx, sil
    rcx = t114;

    // 0x1416a2e4a: and edi, ecx
    rdi = t115;

    // 0x1416a2e53: or rax, qword ptr [rbp - 0x20]
    rax = t116;

    // 0x1416a2e57: or r10, rax
    r10 = t117;

    // 0x1416a2e64: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4380;

    // 0x1416a2e68: or rcx, rax
    rcx = t118;

    // 0x1416a2e72: or r10, qword ptr [rbp - 0x40]
    r10 = v4731;

    // 0x1416a2e7e: or r10, rax
    r10 = t119;

    // 0x1416a2e81: or r10, rcx
    r10 = t120;

    // 0x1416a2e84: or r10, rdi
    r10 = t121;

    // 0x1416a2e91: imul rax, r10
    rax = t122;

    // 0x1416a2e9f: mov rdi, r11
    rdi = v3738;

    // 0x1416a2ea2: xor rdi, rsi
    rdi = t123;

    // 0x1416a2ea5: imul rdi, rsi
    rdi = t124;

    // 0x1416a2ea9: mov rcx, rdi
    rcx = v4829;

    // 0x1416a2eac: shr rcx, 0x3c
    rcx = t125;

    // 0x1416a2eb0: mov r10, rdi
    r10 = v4829;

    // 0x1416a2eb3: shr r10, 0x20
    r10 = t126;

    // 0x1416a2eb7: shr r10, cl
    r10 = t127;

    // 0x1416a2ec4: add rcx, rax
    rcx = t128;

    // 0x1416a2ec7: mov r14, rcx
    r14 = v4860;

    // 0x1416a2eca: xor r10, rdi
    r10 = t129;

    // 0x1416a2ecd: imul r10, rsi
    r10 = t130;

    // 0x1416a2edb: mov rsi, r11
    rsi = v3738;

    // 0x1416a2ede: xor rsi, rax
    rsi = t131;

    // 0x1416a2ee1: imul rsi, rax
    rsi = t132;

    // 0x1416a2ee5: mov rcx, rsi
    rcx = v4892;

    // 0x1416a2ee8: shr rcx, 0x3c
    rcx = t133;

    // 0x1416a2eec: mov rdi, rsi
    rdi = v4892;

    // 0x1416a2eef: shr rdi, 0x20
    rdi = t134;

    // 0x1416a2ef3: shr rdi, cl
    rdi = t135;

    // 0x1416a2ef6: xor rdi, rsi
    rdi = t136;

    // 0x1416a2ef9: mov rbx, rdi
    rbx = v4921;

    // 0x1416a2f06: mov r8, r11
    r8 = v3738;

    // 0x1416a2f09: xor r8, rdi
    r8 = t137;

    // 0x1416a2f0c: imul r8, rdi
    r8 = t138;

    // 0x1416a2f10: mov rcx, r8
    rcx = v4941;

    // 0x1416a2f13: shr rcx, 0x3c
    rcx = t139;

    // 0x1416a2f17: mov rsi, r8
    rsi = v4941;

    // 0x1416a2f1a: shr rsi, 0x20
    rsi = t140;

    // 0x1416a2f1e: shr rsi, cl
    rsi = t141;

    // 0x1416a2f21: imul rbx, rax
    rbx = t142;

    // 0x1416a2f25: xor rsi, r8
    rsi = t143;

    // 0x1416a2f28: imul rsi, rdi
    rsi = t144;

    // 0x1416a2f2c: xor rsi, r10
    rsi = t145;

    // 0x1416a2f39: mov rdi, r11
    rdi = v3738;

    // 0x1416a2f3c: xor rdi, rax
    rdi = t146;

    // 0x1416a2f3f: imul rdi, rax
    rdi = t147;

    // 0x1416a2f43: mov rcx, rdi
    rcx = v5003;

    // 0x1416a2f46: shr rcx, 0x3c
    rcx = t148;

    // 0x1416a2f4a: mov r8, rdi
    r8 = v5003;

    // 0x1416a2f4d: shr r8, 0x20
    r8 = t149;

    // 0x1416a2f51: shr r8, cl
    r8 = t150;

    // 0x1416a2f5e: xor rcx, rsi
    rcx = t151;

    // 0x1416a2f61: xor r8, rdi
    r8 = t152;

    // 0x1416a2f64: imul r8, rax
    r8 = t153;

    // 0x1416a2f68: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2673;

    // 0x1416a2f6c: imul r14, qword ptr [rdx + 0xf8]
    r14 = t154;

    // 0x1416a2f7b: xor r8, r10
    r8 = t155;

    // 0x1416a2f88: xor rax, r8
    rax = t156;

    // 0x1416a2f8b: mov rsi, rbx
    rsi = v4970;

    // 0x1416a2f8e: xor rsi, r10
    rsi = t157;

    // 0x1416a2fa2: add rbx, rsi
    rbx = t158;

    // 0x1416a2fa8: or rax, rcx
    rax = t159;

    // 0x1416a2fab: sete r12b
    r12 = t160;

    // 0x1416a2fb9: mov rdi, r11
    rdi = v3738;

    // 0x1416a2fbc: xor rdi, rsi
    rdi = t161;

    // 0x1416a2fbf: imul rdi, rsi
    rdi = t162;

    // 0x1416a2fc3: mov rcx, rdi
    rcx = v5142;

    // 0x1416a2fc6: shr rcx, 0x3c
    rcx = t163;

    // 0x1416a2fca: mov r8, rdi
    r8 = v5142;

    // 0x1416a2fcd: shr r8, 0x20
    r8 = t164;

    // 0x1416a2fd1: shr r8, cl
    r8 = t165;

    // 0x1416a2fd4: mov rcx, rdx
    rcx = v5052;

    // 0x1416a2fd7: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x1416a2fe1: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x1416a2fe5: mov rdx, qword ptr [rdx + 0x30]
    rdx = v2050;

    // 0x1416a2ff8: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x1416a3000: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x1416a300e: mov rdx, qword ptr [rcx + 0x120]
    rdx = v2057;

    // 0x1416a301c: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x1416a3031: mov r14, qword ptr [rbp - 0x38]
    r14 = v3083;

    // 0x1416a3035: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3717;

    // 0x1416a303d: xor r8, rdi
    r8 = t166;

    // 0x1416a3040: imul r8, rsi
    r8 = t167;

    // 0x1416a3044: xor r8, r10
    r8 = t168;

    // 0x1416a3059: sete cl
    rcx = t169;

    // 0x1416a305c: and ecx, r12d
    rcx = t170;

    // 0x1416a3063: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3956;

    // 0x1416a3067: or rdx, qword ptr [rbp - 0x68]
    rdx = t171;

    // 0x1416a306b: imul rbx, rcx
    rbx = t172;

    // 0x1416a306f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2850;

    // 0x1416a3075: mov r12, qword ptr [rbp - 0x30]
    r12 = v2792;

    // 0x1416a3086: sub r10, rbx
    r10 = t173;

    // 0x1416a308c: imul r10, rcx
    r10 = v5362;

    // 0x1416a3090: mov r14, rcx
    r14 = v5370;

    // 0x1416a3095: or rdx, qword ptr [rbp - 0x50]
    rdx = t174;

    // 0x1416a3099: sete sil
    rsi = t175;

    // 0x1416a309d: and esi, edi
    rsi = t176;

    // 0x1416a30a9: xor r11, rdi
    r11 = t177;

    // 0x1416a30ac: imul r11, rdi
    r11 = t178;

    // 0x1416a30b0: mov rcx, r11
    rcx = v5411;

    // 0x1416a30b3: shr rcx, 0x3c
    rcx = t179;

    // 0x1416a30b7: mov r15, r11
    r15 = v5411;

    // 0x1416a30ba: shr r15, 0x20
    r15 = t180;

    // 0x1416a30be: shr r15, cl
    r15 = t181;

    // 0x1416a30c1: xor r15, r11
    r15 = t182;

    // 0x1416a30c4: imul r15, rdi
    r15 = t183;

    // 0x1416a30c8: xor r15, qword ptr [rbp - 0x60]
    r15 = t184;

    // 0x1416a30cc: add r10, rbx
    r10 = t185;

    // 0x1416a30cf: mov rcx, r15
    rcx = v5451;

    // 0x1416a30d2: sub rcx, r10
    rcx = t186;

    // 0x1416a30df: add rdx, rcx
    rdx = t187;

    // 0x1416a30ec: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4080;

    // 0x1416a30f3: xor r8, rdi
    r8 = t188;

    // 0x1416a30f6: imul r8, rdi
    r8 = t189;

    // 0x1416a30fa: mov rcx, r8
    rcx = v5497;

    // 0x1416a30fd: shr rcx, 0x3c
    rcx = t190;

    // 0x1416a3101: mov r11, r8
    r11 = v5497;

    // 0x1416a3104: shr r11, 0x20
    r11 = t191;

    // 0x1416a3108: shr r11, cl
    r11 = t192;

    // 0x1416a310b: imul rdx, rsi
    rdx = t193;

    // 0x1416a310f: mov rbx, rsi
    rbx = v5395;

    // 0x1416a3112: add rdx, r10
    rdx = t194;

    // 0x1416a3115: xor r11, r8
    r11 = t195;

    // 0x1416a3118: imul r11, rdi
    r11 = t196;

    // 0x1416a311c: xor r11, r9
    r11 = t197;

    // 0x1416a312d: sub r9, rdx
    r9 = t198;

    // 0x1416a3130: imul r9, qword ptr [rbp - 0xa8]
    r9 = v5571;

    // 0x1416a3138: mov rcx, r11
    rcx = v5551;

    // 0x1416a313b: sub rcx, rdx
    rcx = t199;

    // 0x1416a313e: sub rcx, r9
    rcx = t200;

    // 0x1416a314b: add r10, rcx
    r10 = t201;

    // 0x1416a3158: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4448;

    // 0x1416a315f: xor rsi, rdi
    rsi = t202;

    // 0x1416a3162: imul rsi, rdi
    rsi = t203;

    // 0x1416a3166: mov rcx, rsi
    rcx = v5622;

    // 0x1416a3169: shr rcx, 0x3c
    rcx = t204;

    // 0x1416a316d: mov r8, rsi
    r8 = v5622;

    // 0x1416a3170: shr r8, 0x20
    r8 = t205;

    // 0x1416a3174: shr r8, cl
    r8 = t206;

    // 0x1416a3177: xor r8, rsi
    r8 = t207;

    // 0x1416a317a: imul r8, rdi
    r8 = t208;

    // 0x1416a317e: xor r8, r13
    r8 = t209;

    // 0x1416a3185: imul r10, qword ptr [rbp - 0x28]
    r10 = t210;

    // 0x1416a318a: lea rcx, [r9 + r10]
    rcx = t211;

    // 0x1416a318e: add rcx, rdx
    rcx = t212;

    // 0x1416a3191: mov rdi, r8
    rdi = v5662;

    // 0x1416a3194: sub rdi, rdx
    rdi = t213;

    // 0x1416a3197: sub rdi, r9
    rdi = t214;

    // 0x1416a319a: sub rdi, r10
    rdi = t215;

    // 0x1416a31a7: sub rdx, rcx
    rdx = t216;

    // 0x1416a31aa: mov r10, qword ptr [rbp - 0x20]
    r10 = v4778;

    // 0x1416a31ae: imul rdx, r10
    rdx = v5722;

    // 0x1416a31b2: sub rdi, rdx
    rdi = t217;

    // 0x1416a31bf: add r8, rdi
    r8 = t218;

    // 0x1416a31c2: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5173;

    // 0x1416a31c9: add rcx, rsi
    rcx = t219;

    // 0x1416a31cc: add rcx, rdx
    rcx = t220;

    // 0x1416a31d9: add rdx, rcx
    rdx = t221;

    // 0x1416a31dc: mov r9, qword ptr [rbp - 0x98]
    r9 = v4706;

    // 0x1416a31e3: imul r8, r9
    r8 = t222;

    // 0x1416a31e7: add rdx, r8
    rdx = t223;

    // 0x1416a31ea: mov r11, rdx
    r11 = v5788;

    // 0x1416a31fe: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2865;

    // 0x1416a3205: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5201;

    // 0x1416a3226: imul rcx, r14
    rcx = v5840;

    // 0x1416a322d: sub rax, rcx
    rax = t224;

    // 0x1416a3230: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4753;

    // 0x1416a3237: or rdx, rbx
    rdx = t225;

    // 0x1416a323e: imul rdx, rax
    rdx = t226;

    // 0x1416a3242: mov rdi, qword ptr [rbp - 8]
    rdi = v5253;

    // 0x1416a3246: sub rdi, rcx
    rdi = t227;

    // 0x1416a3249: add rcx, rdx
    rcx = t228;

    // 0x1416a324c: sub rdi, rdx
    rdi = t229;

    // 0x1416a324f: sub rax, rdx
    rax = t230;

    // 0x1416a3252: imul rdi, r10
    rdi = v5921;

    // 0x1416a3256: add rcx, rdi
    rcx = t231;

    // 0x1416a3259: sub rax, rdi
    rax = t232;

    // 0x1416a325c: imul rax, r9
    rax = t233;

    // 0x1416a3260: add rax, rcx
    rax = t234;

    // 0x1416a3263: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2673;

    // 0x1416a3273: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5214;

    // 0x1416a3277: lea eax, [rdi + rcx]
    rax = t235;

    // 0x1416a327a: and eax, 0xffffff
    rax = t236;

    // 0x1416a327f: mov rdx, rdi
    rdx = v5995;

    // 0x1416a3282: mov r9, rdi
    r9 = v5995;

    // 0x1416a3285: shr rdx, 0x18
    rdx = t237;

    // 0x1416a328d: setb dil
    rdi = t238;

    // 0x1416a3291: add edx, edi
    rdx = t239;

    // 0x1416a3293: mov rcx, rdx
    rcx = v6037;

    // 0x1416a3296: shl rcx, 0x18
    rcx = t240;

    // 0x1416a329a: or rax, rcx
    rax = t241;

    // 0x1416a329d: shr r9, 0x30
    r9 = t242;

    // 0x1416a32a9: sete cl
    rcx = t243;

    // 0x1416a32ac: and ecx, edi
    rcx = t244;

    // 0x1416a32ae: add ecx, r9d
    rcx = t245;

    // 0x1416a32bb: and r11, rax
    r11 = t246;

    // 0x1416a32be: shl rcx, 0x30
    rcx = t247;

    // 0x1416a32c2: or r11, rcx
    r11 = t248;

    // 0x1416a32c5: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3013;

    // 0x1416a32cc: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3523;

    // 0x1416a32d0: sub rcx, rdi
    rcx = v6126;

    // 0x1416a32d3: imul rcx, r14
    rcx = v6128;

    // 0x1416a32e8: imul r14, rbx
    r14 = t249;

    // 0x1416a32ec: add r14, rcx
    r14 = t250;

    // 0x1416a32f9: mov rcx, r12
    rcx = v5351;

    // 0x1416a332b: or r8, qword ptr [rbp - 0x40]
    r8 = v2820;

    // 0x1416a333c: add r12, r15
    r12 = t251;

    // 0x1416a333f: imul r12, rbx
    r12 = t252;

    // 0x1416a3343: sub rax, r12
    rax = t253;

    // 0x1416a3350: add r13, rax
    r13 = t254;

    // 0x1416a3353: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5188;

    // 0x1416a3357: sub rcx, r11
    rcx = t255;

    // 0x1416a335a: lea rax, [r14 + rdi]
    rax = v6158;

    // 0x1416a3362: neg r14
    r14 = t256;

    // 0x1416a3365: mov rax, r14
    rax = v6298;

    // 0x1416a3368: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4753;

    // 0x1416a336f: imul rax, rdi
    rax = t257;

    // 0x1416a3377: mov rax, qword ptr [rbp - 0x20]
    rax = v4778;

    // 0x1416a337b: or r8, rax
    r8 = v6325;

    // 0x1416a337e: or r8, rbx
    r8 = t258;

    // 0x1416a3381: or r8, rdi
    r8 = t259;

    // 0x1416a3384: imul r13, rdi
    r13 = t260;

    // 0x1416a3392: imul r9, qword ptr [rbp - 0x38]
    r9 = t261;

    // 0x1416a33a1: add rsi, r9
    rsi = t262;

    // 0x1416a33a4: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5376;

    // 0x1416a33ab: imul rsi, rdx
    rsi = v6360;

    // 0x1416a33b3: sub r9, rsi
    r9 = t263;

    // 0x1416a33c0: add rsi, r9
    rsi = t264;

    // 0x1416a33ca: imul rsi, rbx
    rsi = t265;

    // 0x1416a33d2: sub r9, rsi
    r9 = t266;

    // 0x1416a33df: add rsi, r9
    rsi = t267;

    // 0x1416a33e2: imul rsi, rdi
    rsi = t268;

    // 0x1416a33ea: or rdi, rax
    rdi = t269;

    // 0x1416a33ed: mov rax, rdx
    rax = v6368;

    // 0x1416a33f0: or rax, rbx
    rax = t270;

    // 0x1416a33f3: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4706;

    // 0x1416a33fa: or rax, rbx
    rax = t271;

    // 0x1416a33fd: or rax, rdi
    rax = t272;

    // 0x1416a3400: imul rax, rcx
    rax = t273;

    // 0x1416a3404: add rax, r11
    rax = t274;

    // 0x1416a3407: mov r11, qword ptr [rbp - 0x10]
    r11 = v2673;

    // 0x1416a340f: mov rax, qword ptr [rbp - 0x88]
    rax = v2865;

    // 0x1416a3437: imul rsi, rdx
    rsi = v6549;

    // 0x1416a3445: mov rax, qword ptr [rbp - 0xe0]
    rax = v5227;

    // 0x1416a344c: imul rcx, rax
    rcx = t275;

    // 0x1416a3450: mov r15, qword ptr [rbp - 8]
    r15 = v5253;

    // 0x1416a3454: sub rax, r15
    rax = t276;

    // 0x1416a3457: imul rdx, rax
    rdx = v6571;

    // 0x1416a345b: sub rcx, r15
    rcx = t277;

    // 0x1416a345e: sub rcx, rdx
    rcx = t278;

    // 0x1416a3461: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t279;

    // 0x1416a3469: sub rax, rdx
    rax = t280;

    // 0x1416a346c: add rdx, r15
    rdx = t281;

    // 0x1416a346f: add rdx, rcx
    rdx = t282;

    // 0x1416a3472: sub rax, rcx
    rax = t283;

    // 0x1416a3475: or rdi, rbx
    rdi = t284;

    // 0x1416a3478: imul rax, rdi
    rax = t285;

    // 0x1416a347c: add rax, rdx
    rax = t286;

    // 0x1416a3486: mov rax, r14
    rax = v6298;

    // 0x1416a3489: sub rax, qword ptr [rbp - 0xb8]
    rax = v6665;

    // 0x1416a3490: add rax, qword ptr [rbp - 0x100]
    rax = t287;

    // 0x1416a3497: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6285;

    // 0x1416a349b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6310;

    // 0x1416a349f: add rdi, rdx
    rdi = t288;

    // 0x1416a34a2: sub rax, rdx
    rax = t289;

    // 0x1416a34a5: sub r14, rdx
    r14 = t290;

    // 0x1416a34a8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4778;

    // 0x1416a34ac: imul rax, rdx
    rax = v6695;

    // 0x1416a34b0: add rdi, rax
    rdi = t291;

    // 0x1416a34b3: sub r14, rax
    r14 = t292;

    // 0x1416a34b6: imul r14, rbx
    r14 = t293;

    // 0x1416a34ba: add r14, rdi
    r14 = t294;

    // 0x1416a34c4: mov rax, qword ptr [rbp - 0xf0]
    rax = v5054;

    // 0x1416a34d2: mov rax, qword ptr [rbp - 8]
    rax = v5253;

    // 0x1416a34d6: sub rax, qword ptr [rbp - 0x88]
    rax = t295;

    // 0x1416a34dd: sub rax, qword ptr [rbp - 0x48]
    rax = t296;

    // 0x1416a34e1: mov rcx, rax
    rcx = v6779;

    // 0x1416a34ee: add rax, rcx
    rax = t297;

    // 0x1416a34f1: or r8, rbx
    r8 = t298;

    // 0x1416a34f4: imul r8, rax
    r8 = t299;

    // 0x1416a34f8: add r10, r8
    r10 = t300;

    // 0x1416a3506: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4080;

    // 0x1416a350d: sub rcx, rsi
    rcx = t301;

    // 0x1416a351a: add rcx, rax
    rcx = t302;

    // 0x1416a351d: mov r14, qword ptr [rbp - 0x58]
    r14 = v5881;

    // 0x1416a3521: imul r14, rcx
    r14 = t303;

    // 0x1416a3525: mov r10, qword ptr [rbp - 0xe8]
    r10 = v5240;

    // 0x1416a352c: sub r10, rsi
    r10 = t304;

    // 0x1416a352f: sub r10, r14
    r10 = t305;

    // 0x1416a3532: add r10, rax
    r10 = t306;

    // 0x1416a3535: sub rcx, r14
    rcx = t307;

    // 0x1416a3538: add r14, rsi
    r14 = t308;

    // 0x1416a353b: imul r10, rdx
    r10 = v6881;

    // 0x1416a353f: mov r8, rdx
    r8 = v6711;

    // 0x1416a3542: sub rcx, r10
    rcx = t309;

    // 0x1416a3545: add r14, r10
    r14 = t310;

    // 0x1416a3552: add rax, r14
    rax = t311;

    // 0x1416a3555: imul rcx, rbx
    rcx = t312;

    // 0x1416a3559: add rax, rcx
    rax = t313;

    // 0x1416a3563: mov r14, qword ptr [rbp - 0x90]
    r14 = v5173;

    // 0x1416a356a: mov rax, qword ptr [rbp - 0x60]
    rax = v5662;

    // 0x1416a356e: add rax, r14
    rax = t314;

    // 0x1416a3571: sub rax, r12
    rax = t315;

    // 0x1416a3574: sub rax, r13
    rax = t316;

    // 0x1416a3577: mov rcx, rax
    rcx = v6980;

    // 0x1416a3584: add rax, rcx
    rax = t317;

    // 0x1416a3587: add r13, r12
    r13 = t318;

    // 0x1416a3594: add rcx, r13
    rcx = t319;

    // 0x1416a3597: imul rax, rbx
    rax = t320;

    // 0x1416a359b: add rcx, rax
    rcx = t321;

    // 0x1416a35af: imul rax, qword ptr [rbp - 0x38]
    rax = t322;

    // 0x1416a35b4: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3339;

    // 0x1416a35bb: add rax, rcx
    rax = t323;

    // 0x1416a35be: mov r10, qword ptr [rbp - 0xf8]
    r10 = v5087;

    // 0x1416a35c5: sub rcx, r10
    rcx = t324;

    // 0x1416a35d2: add rdx, rcx
    rdx = t325;

    // 0x1416a35d5: imul rdx, qword ptr [rbp - 0xa8]
    rdx = v7069;

    // 0x1416a35e7: add rsi, qword ptr [rbp - 0x78]
    rsi = t326;

    // 0x1416a35eb: sub rcx, rdx
    rcx = t327;

    // 0x1416a35ee: add rsi, rcx
    rsi = t328;

    // 0x1416a35f1: imul rsi, qword ptr [rbp - 0x28]
    rsi = t329;

    // 0x1416a35f6: mov rcx, r10
    rcx = v7057;

    // 0x1416a35f9: add rcx, r14
    rcx = t330;

    // 0x1416a35fc: add rcx, rdx
    rcx = t331;

    // 0x1416a35ff: mov rdx, rcx
    rdx = v7121;

    // 0x1416a360c: add rcx, rdx
    rcx = t332;

    // 0x1416a360f: add rcx, rsi
    rcx = t333;

    // 0x1416a3619: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6447;

    // 0x1416a361d: sub r9, rsi
    r9 = t334;

    // 0x1416a362a: add rcx, r9
    rcx = t335;

    // 0x1416a362d: imul rcx, r8
    rcx = v7172;

    // 0x1416a3631: sub r9, rcx
    r9 = t336;

    // 0x1416a363e: add rdx, r9
    rdx = t337;

    // 0x1416a3641: imul rdx, rbx
    rdx = t338;

    // 0x1416a3645: add rax, qword ptr [rbp - 0x40]
    rax = t339;

    // 0x1416a3649: add rax, qword ptr [rbp - 0x30]
    rax = t340;

    // 0x1416a364d: add rax, rsi
    rax = t341;

    // 0x1416a3650: add rax, rcx
    rax = t342;

    // 0x1416a3653: add rax, rdx
    rax = t343;

    // 0x1416a3660: add rcx, rax
    rcx = t344;

    // 0x1416a3663: add rcx, qword ptr [rbp - 0x68]
    rcx = t345;

    // 0x1416a3667: mov r12, r11
    r12 = v6506;

    // 0x1416a3671: pop rbp
    rbp = v2057;

    // 0x1404009f8: mov rsp, r12
    rsp = v7264;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5961;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6498;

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
    r9 = v6646;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6737;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6756;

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
    rdi = v6810;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6941;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140400a08: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t346;
    *(uint8_t*)0x7fff001fee4e = t347;
    *(uint8_t*)0x7fff001fee4d = t348;
    *(uint8_t*)0x7fff001fee4c = t349;
    *(uint8_t*)0x7fff001fee4b = t350;
    *(uint8_t*)0x7fff001fee4a = t351;
    *(uint8_t*)0x7fff001fee49 = t352;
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
    *(uint8_t*)0x7fff001fee77 = t353;
    *(uint8_t*)0x7fff001fee76 = t354;
    *(uint8_t*)0x7fff001fee75 = t355;
    *(uint8_t*)0x7fff001fee74 = t356;
    *(uint8_t*)0x7fff001fee73 = t357;
    *(uint8_t*)0x7fff001fee72 = t358;
    *(uint8_t*)0x7fff001fee71 = t359;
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
    *(uint8_t*)0x7fff001fee97 = t360;
    *(uint8_t*)0x7fff001fee96 = t361;
    *(uint8_t*)0x7fff001fee95 = t362;
    *(uint8_t*)0x7fff001fee94 = t363;
    *(uint8_t*)0x7fff001fee93 = t364;
    *(uint8_t*)0x7fff001fee92 = t365;
    *(uint8_t*)0x7fff001fee91 = t366;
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
    *(uint8_t*)0x7fff001feecf = t367;
    *(uint8_t*)0x7fff001feece = t368;
    *(uint8_t*)0x7fff001feecd = t369;
    *(uint8_t*)0x7fff001feecc = t370;
    *(uint8_t*)0x7fff001feecb = t371;
    *(uint8_t*)0x7fff001feeca = t372;
    *(uint8_t*)0x7fff001feec9 = t373;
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
    *(uint8_t*)0x7fff001fee27 = t374;
    *(uint8_t*)0x7fff001fee26 = t375;
    *(uint8_t*)0x7fff001fee25 = t376;
    *(uint8_t*)0x7fff001fee24 = t377;
    *(uint8_t*)0x7fff001fee23 = t378;
    *(uint8_t*)0x7fff001fee22 = t379;
    *(uint8_t*)0x7fff001fee21 = t380;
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
    *(uint8_t*)0x7fff001fef2f = t381;
    *(uint8_t*)0x7fff001fef2e = t382;
    *(uint8_t*)0x7fff001fef2d = t383;
    *(uint8_t*)0x7fff001fef2c = t384;
    *(uint8_t*)0x7fff001fef2b = t385;
    *(uint8_t*)0x7fff001fef2a = t386;
    *(uint8_t*)0x7fff001fef29 = t387;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t388;
    *(uint8_t*)0x7fff001fef3e = t389;
    *(uint8_t*)0x7fff001fef3d = t390;
    *(uint8_t*)0x7fff001fef3c = t391;
    *(uint8_t*)0x7fff001fef3b = t392;
    *(uint8_t*)0x7fff001fef3a = t393;
    *(uint8_t*)0x7fff001fef39 = t394;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t395;
    *(uint8_t*)0x7fff001fef46 = t396;
    *(uint8_t*)0x7fff001fef45 = t397;
    *(uint8_t*)0x7fff001fef44 = t398;
    *(uint8_t*)0x7fff001fef43 = t399;
    *(uint8_t*)0x7fff001fef42 = t400;
    *(uint8_t*)0x7fff001fef41 = t401;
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
    *(uint8_t*)0x7fff001fef67 = t402;
    *(uint8_t*)0x7fff001fef66 = t403;
    *(uint8_t*)0x7fff001fef65 = t404;
    *(uint8_t*)0x7fff001fef64 = t405;
    *(uint8_t*)0x7fff001fef63 = t406;
    *(uint8_t*)0x7fff001fef62 = t407;
    *(uint8_t*)0x7fff001fef61 = t408;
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
    *(uint8_t*)0x7fff001fef97 = t409;
    *(uint8_t*)0x7fff001fef96 = t410;
    *(uint8_t*)0x7fff001fef95 = t411;
    *(uint8_t*)0x7fff001fef94 = t412;
    *(uint8_t*)0x7fff001fef93 = t413;
    *(uint8_t*)0x7fff001fef92 = t414;
    *(uint8_t*)0x7fff001fef91 = t415;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t416;
    *(uint8_t*)0x7fff001fef9e = t417;
    *(uint8_t*)0x7fff001fef9d = t418;
    *(uint8_t*)0x7fff001fef9c = t419;
    *(uint8_t*)0x7fff001fef9b = t420;
    *(uint8_t*)0x7fff001fef9a = t421;
    *(uint8_t*)0x7fff001fef99 = t422;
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
    *(uint8_t*)0x7fff001fefb7 = t423;
    *(uint8_t*)0x7fff001fefb6 = t424;
    *(uint8_t*)0x7fff001fefb5 = t425;
    *(uint8_t*)0x7fff001fefb4 = t426;
    *(uint8_t*)0x7fff001fefb3 = t427;
    *(uint8_t*)0x7fff001fefb2 = t428;
    *(uint8_t*)0x7fff001fefb1 = t429;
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

    // 0x14049ca07: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425048c2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425048d3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416a2842: push rbp
    *(uint8_t*)0x7fff001fee37 = t402;
    *(uint8_t*)0x7fff001fee36 = t403;
    *(uint8_t*)0x7fff001fee35 = t404;
    *(uint8_t*)0x7fff001fee34 = t405;
    *(uint8_t*)0x7fff001fee33 = t406;
    *(uint8_t*)0x7fff001fee32 = t407;
    *(uint8_t*)0x7fff001fee31 = t408;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416a286e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa2dde48131db6d71;

    // 0x1416a2874: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2820;

    // 0x1416a2884: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa2dde48131db6d72;

    // 0x1416a288d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2850;

    // 0x1416a28c6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3d61afd3d3457c5e;

    // 0x1416a28cd: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2915;

    // 0x1416a28e4: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2865;

    // 0x1416a2908: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3069d4f4e3ca618;

    // 0x1416a2911: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2998;

    // 0x1416a292d: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x1416a2951: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3083;

    // 0x1416a2963: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3013;

    // 0x1416a2989: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xee;
    *(uint64_t*)0x7fff001fee20 = v2673;

    // 0x1416a2a1d: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3339;

    // 0x1416a2a41: cmp rdi, r15
    *(bytes<0>*)<sym> = v3311;

    // 0x1416a2a48: cmp rcx, r15
    *(bytes<0>*)<sym> = v3304;

    // 0x1416a2a6e: cmp r11, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a2a74: cmp r11, r8
    *(bytes<0>*)<sym> = v3369;

    // 0x1416a2a8b: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3523;

    // 0x1416a2aa7: cmp rdi, r10
    *(bytes<0>*)<sym> = v3311;

    // 0x1416a2aad: cmp rcx, r10
    *(bytes<0>*)<sym> = v3304;

    // 0x1416a2ac9: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a2add: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0xa5;
    *(uint8_t*)0x7fff001fed36 = 0xee;
    *(uint8_t*)0x7fff001fed35 = 0xb1;
    *(uint8_t*)0x7fff001fed34 = 0xd4;
    *(uint8_t*)0x7fff001fed33 = 0x28;
    *(uint8_t*)0x7fff001fed32 = 0xb6;
    *(uint8_t*)0x7fff001fed31 = 0xfd;
    *(uint64_t*)0x7fff001fed30 = v3661;

    // 0x1416a2b02: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3717;

    // 0x1416a2b7c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t430;
    *(uint8_t*)0x7fff001fedce = t431;
    *(uint8_t*)0x7fff001fedcd = t432;
    *(uint8_t*)0x7fff001fedcc = t433;
    *(uint8_t*)0x7fff001fedcb = t434;
    *(uint8_t*)0x7fff001fedca = t435;
    *(uint8_t*)0x7fff001fedc9 = t436;
    *(uint64_t*)0x7fff001fedc8 = v3858;

    // 0x1416a2bb3: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t437;
    *(uint8_t*)0x7fff001fedd6 = t438;
    *(uint8_t*)0x7fff001fedd5 = t439;
    *(uint8_t*)0x7fff001fedd4 = t440;
    *(uint8_t*)0x7fff001fedd3 = t441;
    *(uint8_t*)0x7fff001fedd2 = t442;
    *(uint8_t*)0x7fff001fedd1 = t443;
    *(uint64_t*)0x7fff001fedd0 = v3838;

    // 0x1416a2bc6: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t444;
    *(uint8_t*)0x7fff001fedde = t445;
    *(uint8_t*)0x7fff001feddd = t446;
    *(uint8_t*)0x7fff001feddc = t447;
    *(uint8_t*)0x7fff001feddb = t448;
    *(uint8_t*)0x7fff001fedda = t449;
    *(uint8_t*)0x7fff001fedd9 = t450;
    *(uint64_t*)0x7fff001fedd8 = v3956;

    // 0x1416a2bcd: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3974;

    // 0x1416a2c0f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t451;
    *(uint8_t*)0x7fff001fede6 = t452;
    *(uint8_t*)0x7fff001fede5 = t453;
    *(uint8_t*)0x7fff001fede4 = t454;
    *(uint8_t*)0x7fff001fede3 = t455;
    *(uint8_t*)0x7fff001fede2 = t456;
    *(uint8_t*)0x7fff001fede1 = t457;
    *(uint64_t*)0x7fff001fede0 = v4054;

    // 0x1416a2c92: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t458;
    *(uint8_t*)0x7fff001fed86 = t459;
    *(uint8_t*)0x7fff001fed85 = t460;
    *(uint8_t*)0x7fff001fed84 = t461;
    *(uint8_t*)0x7fff001fed83 = t462;
    *(uint8_t*)0x7fff001fed82 = t463;
    *(uint8_t*)0x7fff001fed81 = t464;
    *(uint64_t*)0x7fff001fed80 = v4080;

    // 0x1416a2d1b: cmp r15, rcx
    *(bytes<0>*)<sym> = t465;

    // 0x1416a2d27: movzx ecx, sil
    *(bytes<0>*)<sym> = t466;
    *(bytes<0>*)<sym> = t467;

    // 0x1416a2d2b: and edi, ecx
    *(bytes<0>*)<sym> = t468;

    // 0x1416a2d2d: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t469;
    *(uint8_t*)0x7fff001fee0e = t470;
    *(uint8_t*)0x7fff001fee0d = t471;
    *(uint8_t*)0x7fff001fee0c = t472;
    *(uint8_t*)0x7fff001fee0b = t473;
    *(uint8_t*)0x7fff001fee0a = t474;
    *(uint8_t*)0x7fff001fee09 = t475;
    *(uint64_t*)0x7fff001fee08 = v4380;

    // 0x1416a2db7: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t476;
    *(uint8_t*)0x7fff001fed6e = t477;
    *(uint8_t*)0x7fff001fed6d = t478;
    *(uint8_t*)0x7fff001fed6c = t479;
    *(uint8_t*)0x7fff001fed6b = t480;
    *(uint8_t*)0x7fff001fed6a = t481;
    *(uint8_t*)0x7fff001fed69 = t482;
    *(uint64_t*)0x7fff001fed68 = v4448;

    // 0x1416a2e3a: cmp r12, rcx
    *(bytes<0>*)<sym> = t483;

    // 0x1416a2e46: movzx ecx, sil
    *(bytes<0>*)<sym> = t484;
    *(bytes<0>*)<sym> = t485;

    // 0x1416a2e4a: and edi, ecx
    *(bytes<0>*)<sym> = t486;

    // 0x1416a2e4c: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t487;
    *(uint8_t*)0x7fff001fed9e = t488;
    *(uint8_t*)0x7fff001fed9d = t489;
    *(uint8_t*)0x7fff001fed9c = t490;
    *(uint8_t*)0x7fff001fed9b = t491;
    *(uint8_t*)0x7fff001fed9a = t492;
    *(uint8_t*)0x7fff001fed99 = t493;
    *(uint64_t*)0x7fff001fed98 = v4706;

    // 0x1416a2e5d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4738;

    // 0x1416a2e6b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t494;
    *(uint8_t*)0x7fff001fed96 = t495;
    *(uint8_t*)0x7fff001fed95 = t496;
    *(uint8_t*)0x7fff001fed94 = t497;
    *(uint8_t*)0x7fff001fed93 = t498;
    *(uint8_t*)0x7fff001fed92 = t499;
    *(uint8_t*)0x7fff001fed91 = t500;
    *(uint64_t*)0x7fff001fed90 = v4753;

    // 0x1416a2e7a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4778;

    // 0x1416a2f74: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t501;
    *(uint8_t*)0x7fff001fed46 = t502;
    *(uint8_t*)0x7fff001fed45 = t503;
    *(uint8_t*)0x7fff001fed44 = t504;
    *(uint8_t*)0x7fff001fed43 = t505;
    *(uint8_t*)0x7fff001fed42 = t506;
    *(uint8_t*)0x7fff001fed41 = t507;
    *(uint64_t*)0x7fff001fed40 = v5054;

    // 0x1416a2f91: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t508;
    *(uint8_t*)0x7fff001fed3e = t509;
    *(uint8_t*)0x7fff001fed3d = t510;
    *(uint8_t*)0x7fff001fed3c = t511;
    *(uint8_t*)0x7fff001fed3b = t512;
    *(uint8_t*)0x7fff001fed3a = t513;
    *(uint8_t*)0x7fff001fed39 = t514;
    *(uint64_t*)0x7fff001fed38 = v5087;

    // 0x1416a2fda: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x53;
    *(uint8_t*)0x7fff001feda6 = 0x10;
    *(uint8_t*)0x7fff001feda5 = 0xb1;
    *(uint8_t*)0x7fff001feda4 = 0x1d;
    *(uint8_t*)0x7fff001feda3 = 0x29;
    *(uint8_t*)0x7fff001feda2 = 0xd;
    *(uint8_t*)0x7fff001feda1 = 0xb3;
    *(uint64_t*)0x7fff001feda0 = v5173;

    // 0x1416a2fe9: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t515;
    *(uint8_t*)0x7fff001fedc6 = t516;
    *(uint8_t*)0x7fff001fedc5 = t517;
    *(uint8_t*)0x7fff001fedc4 = t518;
    *(uint8_t*)0x7fff001fedc3 = t519;
    *(uint8_t*)0x7fff001fedc2 = t520;
    *(uint8_t*)0x7fff001fedc1 = t521;
    *(uint64_t*)0x7fff001fedc0 = v5188;

    // 0x1416a2ff1: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v5201;

    // 0x1416a2ffc: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t522;
    *(uint8_t*)0x7fff001fedee = t523;
    *(uint8_t*)0x7fff001feded = t524;
    *(uint8_t*)0x7fff001fedec = t525;
    *(uint8_t*)0x7fff001fedeb = t526;
    *(uint8_t*)0x7fff001fedea = t527;
    *(uint8_t*)0x7fff001fede9 = t528;
    *(uint64_t*)0x7fff001fede8 = v5214;

    // 0x1416a3007: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t529;
    *(uint8_t*)0x7fff001fed56 = t530;
    *(uint8_t*)0x7fff001fed55 = t531;
    *(uint8_t*)0x7fff001fed54 = t532;
    *(uint8_t*)0x7fff001fed53 = t533;
    *(uint8_t*)0x7fff001fed52 = t534;
    *(uint8_t*)0x7fff001fed51 = t535;
    *(uint64_t*)0x7fff001fed50 = v5227;

    // 0x1416a3015: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t536;
    *(uint8_t*)0x7fff001fed4e = t537;
    *(uint8_t*)0x7fff001fed4d = t538;
    *(uint8_t*)0x7fff001fed4c = t539;
    *(uint8_t*)0x7fff001fed4b = t540;
    *(uint8_t*)0x7fff001fed4a = t541;
    *(uint8_t*)0x7fff001fed49 = t542;
    *(uint64_t*)0x7fff001fed48 = v5240;

    // 0x1416a3023: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t543;
    *(uint8_t*)0x7fff001fee2e = t544;
    *(uint8_t*)0x7fff001fee2d = t545;
    *(uint8_t*)0x7fff001fee2c = t546;
    *(uint8_t*)0x7fff001fee2b = t547;
    *(uint8_t*)0x7fff001fee2a = t548;
    *(uint8_t*)0x7fff001fee29 = t549;
    *(uint64_t*)0x7fff001fee28 = v5253;

    // 0x1416a3039: mov qword ptr [rcx + r14], rdx
    *(uint8_t*)0x7fff001ff00f = 0xa5;
    *(uint8_t*)0x7fff001ff00e = 0xee;
    *(uint8_t*)0x7fff001ff00d = 0xb1;
    *(uint8_t*)0x7fff001ff00c = 0xd4;
    *(uint8_t*)0x7fff001ff00b = 0x28;
    *(uint8_t*)0x7fff001ff00a = 0xb6;
    *(uint8_t*)0x7fff001ff009 = 0xfd;
    *(uint64_t*)0x7fff001ff008 = v5270;

    // 0x1416a3051: cmp r8, rcx
    *(bytes<0>*)<sym> = t550;

    // 0x1416a305c: and ecx, r12d
    *(bytes<0>*)<sym> = t551;

    // 0x1416a305f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t552;
    *(uint8_t*)0x7fff001fedfe = t553;
    *(uint8_t*)0x7fff001fedfd = t554;
    *(uint8_t*)0x7fff001fedfc = t555;
    *(uint8_t*)0x7fff001fedfb = t556;
    *(uint8_t*)0x7fff001fedfa = t557;
    *(uint8_t*)0x7fff001fedf9 = t558;
    *(uint64_t*)0x7fff001fedf8 = v5316;

    // 0x1416a309d: and esi, edi
    *(bytes<0>*)<sym> = t559;

    // 0x1416a311f: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t560;
    *(uint8_t*)0x7fff001fedbe = t561;
    *(uint8_t*)0x7fff001fedbd = t562;
    *(uint8_t*)0x7fff001fedbc = t563;
    *(uint8_t*)0x7fff001fedbb = t564;
    *(uint8_t*)0x7fff001fedba = t565;
    *(uint8_t*)0x7fff001fedb9 = t566;
    *(uint64_t*)0x7fff001fedb8 = v5551;

    // 0x1416a3181: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t567;
    *(uint8_t*)0x7fff001fedd6 = t568;
    *(uint8_t*)0x7fff001fedd5 = t569;
    *(uint8_t*)0x7fff001fedd4 = t570;
    *(uint8_t*)0x7fff001fedd3 = t571;
    *(uint8_t*)0x7fff001fedd2 = t572;
    *(uint8_t*)0x7fff001fedd1 = t573;
    *(uint64_t*)0x7fff001fedd0 = v5662;

    // 0x1416a31ed: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t574;
    *(uint8_t*)0x7fff001fedce = t575;
    *(uint8_t*)0x7fff001fedcd = t576;
    *(uint8_t*)0x7fff001fedcc = t577;
    *(uint8_t*)0x7fff001fedcb = t578;
    *(uint8_t*)0x7fff001fedca = t579;
    *(uint8_t*)0x7fff001fedc9 = t580;
    *(uint64_t*)0x7fff001fedc8 = v5788;

    // 0x1416a321f: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5376;

    // 0x1416a323a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t581;
    *(uint8_t*)0x7fff001fedde = t582;
    *(uint8_t*)0x7fff001feddd = t583;
    *(uint8_t*)0x7fff001feddc = t584;
    *(uint8_t*)0x7fff001feddb = t585;
    *(uint8_t*)0x7fff001fedda = t586;
    *(uint8_t*)0x7fff001fedd9 = t587;
    *(uint64_t*)0x7fff001fedd8 = v5881;

    // 0x1416a3267: mov qword ptr [rcx], r11
    *(uint8_t*)0x7fff001fee47 = t588;
    *(uint8_t*)0x7fff001fee46 = t589;
    *(uint8_t*)0x7fff001fee45 = t590;
    *(uint8_t*)0x7fff001fee44 = t591;
    *(uint8_t*)0x7fff001fee43 = t592;
    *(uint8_t*)0x7fff001fee42 = t593;
    *(uint8_t*)0x7fff001fee41 = t594;
    *(uint64_t*)0x7fff001fee40 = v5796;

    // 0x1416a326a: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t595;
    *(uint8_t*)0x7fff001fee4e = t596;
    *(uint8_t*)0x7fff001fee4d = t597;
    *(uint8_t*)0x7fff001fee4c = t598;
    *(uint8_t*)0x7fff001fee4b = t599;
    *(uint8_t*)0x7fff001fee4a = t600;
    *(uint8_t*)0x7fff001fee49 = t601;
    *(uint64_t*)0x7fff001fee48 = v5961;

    // 0x1416a3277: lea eax, [rdi + rcx]
    *(bytes<0>*)<sym> = t602;

    // 0x1416a327a: and eax, 0xffffff
    *(bytes<0>*)<sym> = t603;

    // 0x1416a328b: cmp eax, ecx
    *(bytes<0>*)<sym> = t604;

    // 0x1416a3291: add edx, edi
    *(bytes<0>*)<sym> = t605;

    // 0x1416a32a3: test edx, 0xffffff
    *(bytes<0>*)<sym> = t606;

    // 0x1416a32ac: and ecx, edi
    *(bytes<0>*)<sym> = t607;

    // 0x1416a32ae: add ecx, r9d
    *(bytes<0>*)<sym> = t608;

    // 0x1416a32ff: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0xa7;
    *(uint8_t*)0x7fff001fedee = 0x8d;
    *(uint8_t*)0x7fff001feded = 0xda;
    *(uint8_t*)0x7fff001fedec = 0x1d;
    *(uint8_t*)0x7fff001fedeb = 0x3e;
    *(uint8_t*)0x7fff001fedea = 0x47;
    *(uint8_t*)0x7fff001fede9 = 0xde;
    *(uint64_t*)0x7fff001fede8 = v6170;

    // 0x1416a3310: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x65;
    *(uint8_t*)0x7fff001fee1e = 0xff;
    *(uint8_t*)0x7fff001fee1d = 0xf6;
    *(uint8_t*)0x7fff001fee1c = 0xdb;
    *(uint8_t*)0x7fff001fee1b = 0x93;
    *(uint8_t*)0x7fff001fee1a = 0x9c;
    *(uint8_t*)0x7fff001fee19 = 0xdd;
    *(uint64_t*)0x7fff001fee18 = v6190;

    // 0x1416a335e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t609;
    *(uint8_t*)0x7fff001fedc6 = t610;
    *(uint8_t*)0x7fff001fedc5 = t611;
    *(uint8_t*)0x7fff001fedc4 = t612;
    *(uint8_t*)0x7fff001fedc3 = t613;
    *(uint8_t*)0x7fff001fedc2 = t614;
    *(uint8_t*)0x7fff001fedc1 = t615;
    *(uint64_t*)0x7fff001fedc0 = v6285;

    // 0x1416a3373: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t616;
    *(uint8_t*)0x7fff001fede6 = t617;
    *(uint8_t*)0x7fff001fede5 = t618;
    *(uint8_t*)0x7fff001fede4 = t619;
    *(uint8_t*)0x7fff001fede3 = t620;
    *(uint8_t*)0x7fff001fede2 = t621;
    *(uint8_t*)0x7fff001fede1 = t622;
    *(uint64_t*)0x7fff001fede0 = v6310;

    // 0x1416a33af: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t623;
    *(uint8_t*)0x7fff001fedf6 = t624;
    *(uint8_t*)0x7fff001fedf5 = t625;
    *(uint8_t*)0x7fff001fedf4 = t626;
    *(uint8_t*)0x7fff001fedf3 = t627;
    *(uint8_t*)0x7fff001fedf2 = t628;
    *(uint8_t*)0x7fff001fedf1 = t629;
    *(uint64_t*)0x7fff001fedf0 = v6370;

    // 0x1416a33c3: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t630;
    *(uint8_t*)0x7fff001fed76 = t631;
    *(uint8_t*)0x7fff001fed75 = t632;
    *(uint8_t*)0x7fff001fed74 = t633;
    *(uint8_t*)0x7fff001fed73 = t634;
    *(uint8_t*)0x7fff001fed72 = t635;
    *(uint8_t*)0x7fff001fed71 = t636;
    *(uint64_t*)0x7fff001fed70 = v5530;

    // 0x1416a33ce: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t637;
    *(uint8_t*)0x7fff001fee06 = t638;
    *(uint8_t*)0x7fff001fee05 = t639;
    *(uint8_t*)0x7fff001fee04 = t640;
    *(uint8_t*)0x7fff001fee03 = t641;
    *(uint8_t*)0x7fff001fee02 = t642;
    *(uint8_t*)0x7fff001fee01 = t643;
    *(uint64_t*)0x7fff001fee00 = v6414;

    // 0x1416a33e6: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t644;
    *(uint8_t*)0x7fff001fedb6 = t645;
    *(uint8_t*)0x7fff001fedb5 = t646;
    *(uint8_t*)0x7fff001fedb4 = t647;
    *(uint8_t*)0x7fff001fedb3 = t648;
    *(uint8_t*)0x7fff001fedb2 = t649;
    *(uint8_t*)0x7fff001fedb1 = t650;
    *(uint64_t*)0x7fff001fedb0 = v6447;

    // 0x1416a340b: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t651;
    *(uint8_t*)0x7fff001fee76 = t652;
    *(uint8_t*)0x7fff001fee75 = t653;
    *(uint8_t*)0x7fff001fee74 = t654;
    *(uint8_t*)0x7fff001fee73 = t655;
    *(uint8_t*)0x7fff001fee72 = t656;
    *(uint8_t*)0x7fff001fee71 = t657;
    *(uint64_t*)0x7fff001fee70 = v6498;

    // 0x1416a347f: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t658;
    *(uint8_t*)0x7fff001fef2e = t659;
    *(uint8_t*)0x7fff001fef2d = t660;
    *(uint8_t*)0x7fff001fef2c = t661;
    *(uint8_t*)0x7fff001fef2b = t662;
    *(uint8_t*)0x7fff001fef2a = t663;
    *(uint8_t*)0x7fff001fef29 = t664;
    *(uint64_t*)0x7fff001fef28 = v6646;

    // 0x1416a34bd: mov qword ptr [r11 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t665;
    *(uint8_t*)0x7fff001fef36 = t666;
    *(uint8_t*)0x7fff001fef35 = t667;
    *(uint8_t*)0x7fff001fef34 = t668;
    *(uint8_t*)0x7fff001fef33 = t669;
    *(uint8_t*)0x7fff001fef32 = t670;
    *(uint8_t*)0x7fff001fef31 = t671;
    *(uint64_t*)0x7fff001fef30 = v6737;

    // 0x1416a34cb: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t672;
    *(uint8_t*)0x7fff001fef3e = t673;
    *(uint8_t*)0x7fff001fef3d = t674;
    *(uint8_t*)0x7fff001fef3c = t675;
    *(uint8_t*)0x7fff001fef3b = t676;
    *(uint8_t*)0x7fff001fef3a = t677;
    *(uint8_t*)0x7fff001fef39 = t678;
    *(uint64_t*)0x7fff001fef38 = v6756;

    // 0x1416a34fb: mov qword ptr [r11 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t679;
    *(uint8_t*)0x7fff001fef9e = t680;
    *(uint8_t*)0x7fff001fef9d = t681;
    *(uint8_t*)0x7fff001fef9c = t682;
    *(uint8_t*)0x7fff001fef9b = t683;
    *(uint8_t*)0x7fff001fef9a = t684;
    *(uint8_t*)0x7fff001fef99 = t685;
    *(uint64_t*)0x7fff001fef98 = v6810;

    // 0x1416a355c: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t686;
    *(uint8_t*)0x7fff001fefb6 = t687;
    *(uint8_t*)0x7fff001fefb5 = t688;
    *(uint8_t*)0x7fff001fefb4 = t689;
    *(uint8_t*)0x7fff001fefb3 = t690;
    *(uint8_t*)0x7fff001fefb2 = t691;
    *(uint8_t*)0x7fff001fefb1 = t692;
    *(uint64_t*)0x7fff001fefb0 = v6941;

    // 0x1416a359e: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t693;
    *(uint8_t*)0x7fff001fefde = t694;
    *(uint8_t*)0x7fff001fefdd = t695;
    *(uint8_t*)0x7fff001fefdc = t696;
    *(uint8_t*)0x7fff001fefdb = t697;
    *(uint8_t*)0x7fff001fefda = t698;
    *(uint8_t*)0x7fff001fefd9 = t699;
    *(uint64_t*)0x7fff001fefd8 = v7022;

    // 0x1416a3612: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t700;
    *(uint8_t*)0x7fff001fefe6 = t701;
    *(uint8_t*)0x7fff001fefe5 = t702;
    *(uint8_t*)0x7fff001fefe4 = t703;
    *(uint8_t*)0x7fff001fefe3 = t704;
    *(uint8_t*)0x7fff001fefe2 = t705;
    *(uint8_t*)0x7fff001fefe1 = t706;
    *(uint64_t*)0x7fff001fefe0 = v7141;

    // 0x1404009fb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xa;
    *(uint64_t*)0x7fff001fee38 = 0x140400a00;

    // 0x140400a08: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xa;
    *(uint64_t*)0x7fff001feff8 = 0x140400a0c;

    // 0xa5eeb1d428b6fda7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t707;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t707;

    // 0xa5eeb1d428b6fda9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t708;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t708;

    // 0xa5eeb1d428b6fdab: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t709;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t709;

    // 0xa5eeb1d428b6fdad: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t710;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t710;

    // 0xa5eeb1d428b6fdaf: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t711;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t711;

    // 0xa5eeb1d428b6fdb1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t712;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t712;

    // 0xa5eeb1d428b6fdb3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t713;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t713;

    // 0xa5eeb1d428b6fdb5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t714;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t714;

    // 0xa5eeb1d428b6fdb7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t715;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t715;

    // 0xa5eeb1d428b6fdb9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t716;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t716;

    // 0xa5eeb1d428b6fdbb: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t717;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t717;

    // 0xa5eeb1d428b6fdbd: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t718;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t718;

    // 0xa5eeb1d428b6fdbf: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t719;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t719;

    // 0xa5eeb1d428b6fdc1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t720;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t720;

    // 0xa5eeb1d428b6fdc3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t721;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t721;

    // 0xa5eeb1d428b6fdc5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t722;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t722;

    // 0xa5eeb1d428b6fdc7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t723;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t723;

    // 0xa5eeb1d428b6fdc9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t724;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t724;

    // 0xa5eeb1d428b6fdcb: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t725;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t725;

    // 0xa5eeb1d428b6fdcd: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t726;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t726;

    // 0xa5eeb1d428b6fdcf: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t727;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t727;

    // 0xa5eeb1d428b6fdd1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t728;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t728;

    // 0xa5eeb1d428b6fdd3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t729;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t729;

    // 0xa5eeb1d428b6fdd5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t730;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t730;

    // 0xa5eeb1d428b6fdd7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t731;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t731;

    // 0xa5eeb1d428b6fdd9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t732;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t732;

    // 0xa5eeb1d428b6fddb: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t733;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t733;

    // 0xa5eeb1d428b6fddd: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t734;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t734;

    // 0xa5eeb1d428b6fddf: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t735;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t735;

    // 0xa5eeb1d428b6fde1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t736;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t736;

    // 0xa5eeb1d428b6fde3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t737;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t737;

    // 0xa5eeb1d428b6fde5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t738;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t738;

    // 0xa5eeb1d428b6fde7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t739;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t739;

    // 0xa5eeb1d428b6fde9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t740;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t740;

    // 0xa5eeb1d428b6fdeb: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t741;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t741;

    // 0xa5eeb1d428b6fded: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t742;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t742;

    // 0xa5eeb1d428b6fdef: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t743;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t743;

    // 0xa5eeb1d428b6fdf1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t744;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t744;

    // 0xa5eeb1d428b6fdf3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t745;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t745;

    // 0xa5eeb1d428b6fdf5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t746;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t746;

    // 0xa5eeb1d428b6fdf7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t747;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t747;

    // 0xa5eeb1d428b6fdf9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t748;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t748;

    // 0xa5eeb1d428b6fdfb: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t749;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t749;
```
