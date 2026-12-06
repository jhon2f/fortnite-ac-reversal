# Devirtualized pseudocode — chain bdll_1803fe836

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fe836` |
| seed | `0xf0a8cb5cb5232936` |
| insns_emulated | `3666` |
| expected_insns | `935` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x89c42310d319856b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 918 |
| raw mem_writes | 6564 |
| stmts after lifting | 2316 |
| constant-only writes before fold | 1143 |
| constant-only writes after fold  | 1143 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 638 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x36c0c486711b3e8
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x89c42310d319856d
```

## CSE common sub-expressions

```
    t1 = (v3216 + v2984)
    t2 = (v3271 * v3258)
    t3 = (v4448 ^ v4446)
    t4 = (v4450 * v4446)
    t5 = (v4461 >> 0x3c)
    t6 = (v4487 >> 0x20)
    t7 = zext<?>(v4498)
    t8 = (v4491 >> (zext<64>(extract<7:0>(v4463)) & 0x3f))
    t9 = (v4501 ^ v4457)
   t10 = (v4528 * v4446)
   t11 = (v4541 ^ v4539)
   t12 = (v4543 * v4539)
   t13 = (v4554 >> 0x3c)
   t14 = (v4563 >> 0x20)
   t15 = zext<?>(v4574)
   t16 = (v4567 >> (zext<64>(extract<7:0>(v4556)) & 0x3f))
   t17 = (v4577 ^ v4550)
   t18 = (v4584 * v4539)
   t19 = (v4591 ^ v4535)
   t20 = (v4602 ^ v4595)
   t21 = (v4613 ^ v4611)
   t22 = (v4615 * v4611)
   t23 = (v4626 >> 0x3c)
   t24 = (v4635 >> 0x20)
   t25 = zext<?>(v4646)
   t26 = (v4639 >> (zext<64>(extract<7:0>(v4628)) & 0x3f))
   t27 = (v4649 ^ v4622)
   t28 = (v4656 * v4611)
   t29 = (v4663 ^ v4535)
   t30 = (v4674 ^ v4667)
   t31 = (v4676 | v4604)
   t32 = concat(extract<63:8>(v4604), ((v4737 == 1) ? 0x1 : 0x0))
   t33 = (v4743 ^ v4741)
   t34 = (v4756 * v4741)
   t35 = (v4767 >> 0x3c)
   t36 = (v4776 >> 0x20)
   t37 = zext<?>(v4787)
   t38 = (v4780 >> (zext<64>(extract<7:0>(v4769)) & 0x3f))
   t39 = (v4790 ^ v4763)
   t40 = (v4814 * v4741)
   t41 = concat(extract<63:8>(v4604), (((v4737 == 1) ? 0x1 : 0x0) & 0x1))
   t42 = (v4821 ^ v4535)
   t43 = concat(0x0, ((v4854 == 1) ? 0x1 : 0x0))
   t44 = (v4134 ^ v4858)
   t45 = (v4860 * v4858)
   t46 = (v4871 >> 0x3c)
   t47 = (v4880 >> 0x20)
   t48 = zext<?>(v4891)
   t49 = (v4884 >> (zext<64>(extract<7:0>(v4873)) & 0x3f))
   t50 = zext<?>(v4902)
   t51 = zext<?>(v4905)
   t52 = (v4894 ^ v4867)
   t53 = (v4924 * v4858)
   t54 = (v4931 ^ v4535)
   t55 = (v4935 - v4694)
   t56 = (v4942 - v4728)
   t57 = (v4958 + v4950)
   t58 = (v4972 ^ v4968)
   t59 = (v4974 * v4968)
   t60 = (v4985 >> 0x3c)
   t61 = (v5013 >> 0x28)
   t62 = zext<?>(v5024)
   t63 = (v5017 >> (zext<64>(extract<7:0>(v4987)) & 0x3f))
   t64 = (v5027 ^ v4981)
   t65 = (v5034 * v4968)
   t66 = (v5047 ^ v5045)
   t67 = (v5051 * v5045)
   t68 = (v5062 >> 0x3c)
   t69 = (v5071 >> 0x28)
   t70 = zext<?>(v5082)
   t71 = (v5075 >> (zext<64>(extract<7:0>(v5064)) & 0x3f))
   t72 = (v5085 ^ v5058)
   t73 = (v5092 * v5045)
   t74 = (v5099 ^ v5041)
   t75 = (v5110 ^ v5103)
   t76 = (v5121 ^ v5119)
   t77 = (v5125 * v5119)
   t78 = (v5136 >> 0x3c)
   t79 = (v5145 >> 0x28)
   t80 = zext<?>(v5156)
   t81 = (v5149 >> (zext<64>(extract<7:0>(v5138)) & 0x3f))
   t82 = (v5159 ^ v5132)
   t83 = (v5166 * v5119)
   t84 = (v5173 ^ v5041)
   t85 = (v5184 ^ v5177)
   t86 = (v4960 * v4906)
   t87 = (v4728 + v5193)
   t88 = (v5208 + v5210)
   t89 = (v5220 - v5212)
   t90 = (v5186 | v5112)
   t91 = concat(0xcd951db6e4a5ae, ((v5252 == 1) ? 0x1 : 0x0))
   t92 = (v5265 ^ v5263)
   t93 = (v5269 * v5263)
   t94 = (v5280 >> 0x3c)
   t95 = (v5289 >> 0x28)
   t96 = zext<?>(v5300)
   t97 = (v5293 >> (zext<64>(extract<7:0>(v5282)) & 0x3f))
   t98 = (v5303 ^ v5276)
   t99 = (v5310 * v5263)
  t100 = (v5317 ^ v5041)
  t101 = concat(0x0, ((v5336 == 1) ? 0x1 : 0x0))
  t102 = (v5355 ^ v5353)
  t103 = (v5357 * v5353)
  t104 = (v5368 >> 0x3c)
  t105 = (v5377 >> 0x28)
  t106 = zext<?>(v5388)
  t107 = (v5381 >> (zext<64>(extract<7:0>(v5370)) & 0x3f))
  t108 = (v5391 ^ v5364)
  t109 = (v5398 * v5353)
  t110 = (v5405 ^ v5041)
  t111 = (v5409 - v5210)
  t112 = (v5416 - v4728)
  t113 = (v5424 - v5193)
  t114 = (v5448 + v5440)
  t115 = (v5212 + v4121)
  t116 = (v5474 + v5466)
  t117 = (v5528 & v5530)
  t118 = zext<?>(v5539)
  t119 = (v5552 - v5540)
  t120 = (v5575 + v5567)
  t121 = (v5593 + v5621)
  t122 = (v5585 - v5621)
  t123 = (v5661 | v4715)
  t124 = (v5633 * v5679)
  t125 = (v5686 + v5625)
  t126 = zext<?>(v5704)
  t127 = zext<?>(v5707)
  t128 = zext<?>(v5724)
  t129 = (v5526 + v2976)
  t130 = zext<?>(v5746)
  t131 = zext<?>(v5751)
  t132 = zext<?>(v5759)
  t133 = zext<?>(v5768)
  t134 = zext<?>(v5777)
  t135 = zext<?>(v5786)
  t136 = (v5794 >> 0x18)
  t137 = (v5803 >> 0x17)
  t138 = zext<?>(v5814)
  t139 = concat(0x0, ((v5831 == 1) ? 0x1 : 0x0))
  t140 = concat(0x0, (((~(v5848) & ~(v5852)) == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v5856)
  t142 = zext<?>(v5859)
  t143 = zext<?>(v5870)
  t144 = zext<?>(v5878)
  t145 = zext<?>(v5887)
  t146 = zext<?>(v5896)
  t147 = (v5888 << 0x18)
  t148 = (v5787 | v5904)
  t149 = zext<?>(v5918)
  t150 = (v5923 >> 0x30)
  t151 = (v5921 >> 0x2f)
  t152 = zext<?>(v5939)
  t153 = concat(0x0, ((v5959 == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v5963)
  t155 = concat(0x0, ((v5980 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v5988)
  t157 = concat(0x0, (((~(v6005) & ~(v6009)) == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v6037)
  t159 = zext<?>(v6046)
  t160 = concat(0x0, ((v6067 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v6071)
  t162 = zext<?>(v6079)
  t163 = zext<?>(v6087)
  t164 = zext<?>(v6096)
  t165 = zext<?>(v6105)
  t166 = (v6114 & v5911)
  t167 = zext<?>(v6123)
  t168 = (v6124 << 0x30)
  t169 = (v6116 | v6132)
  t170 = (v6216 * v6218)
  t171 = (v6189 + v6218)
  t172 = (v6220 + v6189)
  t173 = (v6208 ^ v6245)
  t174 = (v6247 + v6189)
  t175 = (v6262 * v6264)
  t176 = (v6264 - v5540)
  t177 = (v6331 - v6308)
  t178 = (v6352 + v6318)
  t179 = (v6368 - v6308)
  t180 = (v6360 - v6380)
  t181 = (v6403 + v6395)
  t182 = (v6444 - v6429)
  t183 = (v6555 * v6563)
  t184 = (v6563 | v6460)
  t185 = (v6601 | v5641)
  t186 = (v6580 | v6378)
  t187 = (v6629 * v6622)
  t188 = (v6646 * v6245)
  t189 = (v6648 + v6652)
  t190 = (v6622 * v6654)
  t191 = (v6656 + v6660)
  t192 = (v6660 + v6675)
  t193 = (v6675 + v6245)
  t194 = (v6697 * v6608)
  t195 = (v6727 - v6729)
  t196 = (v6731 * v6720)
  t197 = (v6739 + v6729)
  t198 = (v6766 - v6792)
  t199 = (v6784 + v6792)
  t200 = (v6794 - v6810)
  t201 = (v6802 + v6810)
  t202 = (v6830 + v6828)
  t203 = (v6812 * v6840)
  t204 = (v6832 + v6842)
  t205 = (v6865 + v6867)
  t206 = (v6885 - v6877)
  t207 = (v6869 + v6477)
  t208 = (v6887 - v6477)
  t209 = (v6903 * v6840)
  t210 = (v6911 + v6895)
  t211 = (v6934 - v6729)
  t212 = (v6936 * v6720)
  t213 = (v6944 + v6729)
  t214 = (v6985 * v4201)
  t215 = (v6987 + v6648)
  t216 = (v6991 - v6656)
  t217 = (v6654 - v6656)
  t218 = (v6545 - v7015)
  t219 = (v7025 + v7017)
  t220 = (v7049 + v7041)
  t221 = (v7090 - v7088)
  t222 = (v7088 + v6977)
  t223 = (v7162 + v6705)
  t224 = (v7191 - v7198)
  t225 = (v7208 + v7200)
  t226 = (v7386 + v7015)
  t227 = (v7418 + v7410)
  t228 = (v7420 + v5501)
  t229 = (v7612 * v7610)
  t230 = (v7618 >> 0x20)
  t231 = (v7627 >> 0x3c)
  t232 = (v7620 >> (zext<64>(extract<7:0>(v7629)) & 0x3f))
  t233 = (v7636 ^ v7614)
  t234 = (v7645 * v7610)
  t235 = (v7652 ^ v7608)
  t236 = (v7663 * v7656)
  t237 = -(v7665)
  t238 = (v7681 * v7656)
  t239 = -(v7683)
  t240 = (v7699 * v7656)
  t241 = -(v7701)
  t242 = (v7717 * v7656)
  t243 = (v7723 ^ v7608)
  t244 = (v7725 ^ v7719)
  t245 = (v7739 * v7656)
  t246 = (v7745 - v7741)
  t247 = extract<63:56>(v2059)
  t248 = extract<55:48>(v2059)
  t249 = extract<47:40>(v2059)
  t250 = extract<39:32>(v2059)
  t251 = extract<31:24>(v2059)
  t252 = extract<23:16>(v2059)
  t253 = extract<15:8>(v2059)
  t254 = extract<63:56>(v2050)
  t255 = extract<55:48>(v2050)
  t256 = extract<47:40>(v2050)
  t257 = extract<39:32>(v2050)
  t258 = extract<31:24>(v2050)
  t259 = extract<23:16>(v2050)
  t260 = extract<15:8>(v2050)
  t261 = extract<63:56>(v2056)
  t262 = extract<55:48>(v2056)
  t263 = extract<47:40>(v2056)
  t264 = extract<39:32>(v2056)
  t265 = extract<31:24>(v2056)
  t266 = extract<23:16>(v2056)
  t267 = extract<15:8>(v2056)
  t268 = extract<63:56>(v2048)
  t269 = extract<55:48>(v2048)
  t270 = extract<47:40>(v2048)
  t271 = extract<39:32>(v2048)
  t272 = extract<31:24>(v2048)
  t273 = extract<23:16>(v2048)
  t274 = extract<15:8>(v2048)
  t275 = extract<63:56>(v2049)
  t276 = extract<55:48>(v2049)
  t277 = extract<47:40>(v2049)
  t278 = extract<39:32>(v2049)
  t279 = extract<31:24>(v2049)
  t280 = extract<23:16>(v2049)
  t281 = extract<15:8>(v2049)
  t282 = extract<63:56>(v2055)
  t283 = extract<55:48>(v2055)
  t284 = extract<47:40>(v2055)
  t285 = extract<39:32>(v2055)
  t286 = extract<31:24>(v2055)
  t287 = extract<23:16>(v2055)
  t288 = extract<15:8>(v2055)
  t289 = extract<63:56>(v2054)
  t290 = extract<55:48>(v2054)
  t291 = extract<47:40>(v2054)
  t292 = extract<39:32>(v2054)
  t293 = extract<31:24>(v2054)
  t294 = extract<23:16>(v2054)
  t295 = extract<15:8>(v2054)
  t296 = extract<63:56>(v2051)
  t297 = extract<55:48>(v2051)
  t298 = extract<47:40>(v2051)
  t299 = extract<39:32>(v2051)
  t300 = extract<31:24>(v2051)
  t301 = extract<23:16>(v2051)
  t302 = extract<15:8>(v2051)
  t303 = extract<63:56>(v2247)
  t304 = extract<55:48>(v2247)
  t305 = extract<47:40>(v2247)
  t306 = extract<39:32>(v2247)
  t307 = extract<31:24>(v2247)
  t308 = extract<23:16>(v2247)
  t309 = extract<15:8>(v2247)
  t310 = extract<63:56>(v2058)
  t311 = extract<55:48>(v2058)
  t312 = extract<47:40>(v2058)
  t313 = extract<39:32>(v2058)
  t314 = extract<31:24>(v2058)
  t315 = extract<23:16>(v2058)
  t316 = extract<15:8>(v2058)
  t317 = extract<63:56>(v2053)
  t318 = extract<55:48>(v2053)
  t319 = extract<47:40>(v2053)
  t320 = extract<39:32>(v2053)
  t321 = extract<31:24>(v2053)
  t322 = extract<23:16>(v2053)
  t323 = extract<15:8>(v2053)
  t324 = extract<63:56>(v2057)
  t325 = extract<55:48>(v2057)
  t326 = extract<47:40>(v2057)
  t327 = extract<39:32>(v2057)
  t328 = extract<31:24>(v2057)
  t329 = extract<23:16>(v2057)
  t330 = extract<15:8>(v2057)
  t331 = extract<63:56>(v3218)
  t332 = extract<55:48>(v3218)
  t333 = extract<47:40>(v3218)
  t334 = extract<39:32>(v3218)
  t335 = extract<31:24>(v3218)
  t336 = extract<23:16>(v3218)
  t337 = extract<15:8>(v3218)
  t338 = extract<63:56>(v3258)
  t339 = extract<55:48>(v3258)
  t340 = extract<47:40>(v3258)
  t341 = extract<39:32>(v3258)
  t342 = extract<31:24>(v3258)
  t343 = extract<23:16>(v3258)
  t344 = extract<15:8>(v3258)
  t345 = extract<63:56>(v3273)
  t346 = extract<55:48>(v3273)
  t347 = extract<47:40>(v3273)
  t348 = extract<39:32>(v3273)
  t349 = extract<31:24>(v3273)
  t350 = extract<23:16>(v3273)
  t351 = extract<15:8>(v3273)
  t352 = extract<63:56>(v4136)
  t353 = extract<55:48>(v4136)
  t354 = extract<47:40>(v4136)
  t355 = extract<39:32>(v4136)
  t356 = extract<31:24>(v4136)
  t357 = extract<23:16>(v4136)
  t358 = extract<15:8>(v4136)
  t359 = extract<63:56>(v4162)
  t360 = extract<55:48>(v4162)
  t361 = extract<47:40>(v4162)
  t362 = extract<39:32>(v4162)
  t363 = extract<31:24>(v4162)
  t364 = extract<23:16>(v4162)
  t365 = extract<15:8>(v4162)
  t366 = extract<63:56>(v4175)
  t367 = extract<55:48>(v4175)
  t368 = extract<47:40>(v4175)
  t369 = extract<39:32>(v4175)
  t370 = extract<31:24>(v4175)
  t371 = extract<23:16>(v4175)
  t372 = extract<15:8>(v4175)
  t373 = extract<63:56>(v4188)
  t374 = extract<55:48>(v4188)
  t375 = extract<47:40>(v4188)
  t376 = extract<39:32>(v4188)
  t377 = extract<31:24>(v4188)
  t378 = extract<23:16>(v4188)
  t379 = extract<15:8>(v4188)
  t380 = extract<63:56>(v4201)
  t381 = extract<55:48>(v4201)
  t382 = extract<47:40>(v4201)
  t383 = extract<39:32>(v4201)
  t384 = extract<31:24>(v4201)
  t385 = extract<23:16>(v4201)
  t386 = extract<15:8>(v4201)
  t387 = extract<63:56>(v4214)
  t388 = extract<55:48>(v4214)
  t389 = extract<47:40>(v4214)
  t390 = extract<39:32>(v4214)
  t391 = extract<31:24>(v4214)
  t392 = extract<23:16>(v4214)
  t393 = extract<15:8>(v4214)
  t394 = extract<31:0>(v4463)
  t395 = extract<31:0>(v4556)
  t396 = extract<31:0>(v4628)
  t397 = extract<63:56>(v4134)
  t398 = extract<55:48>(v4134)
  t399 = extract<47:40>(v4134)
  t400 = extract<39:32>(v4134)
  t401 = extract<31:24>(v4134)
  t402 = extract<23:16>(v4134)
  t403 = extract<15:8>(v4134)
  t404 = extract<31:0>(v4769)
  t405 = extract<63:56>(v4799)
  t406 = extract<55:48>(v4799)
  t407 = extract<47:40>(v4799)
  t408 = extract<39:32>(v4799)
  t409 = extract<31:24>(v4799)
  t410 = extract<23:16>(v4799)
  t411 = extract<15:8>(v4799)
  t412 = (v4832 - v4839)
  t413 = extract<31:0>(v4873)
  t414 = (((v4737 == 1) ? 0x1 : 0x0) & 0x1)
  t415 = zext<?>(v4901)
  t416 = (extract<31:0>(v4856) & v4902)
  t417 = extract<63:56>(v4906)
  t418 = extract<55:48>(v4906)
  t419 = extract<47:40>(v4906)
  t420 = extract<39:32>(v4906)
  t421 = extract<31:24>(v4905)
  t422 = extract<23:16>(v4905)
  t423 = extract<15:8>(v4905)
  t424 = extract<31:0>(v4987)
  t425 = extract<31:0>(v5064)
  t426 = extract<31:0>(v5138)
  t427 = extract<31:0>(v5282)
  t428 = (v5321 - v5328)
  t429 = extract<31:0>(v5370)
  t430 = extract<63:56>(v5501)
  t431 = extract<55:48>(v5501)
  t432 = extract<47:40>(v5501)
  t433 = extract<39:32>(v5501)
  t434 = extract<31:24>(v5501)
  t435 = extract<23:16>(v5501)
  t436 = extract<15:8>(v5501)
  t437 = extract<31:0>(v5530)
  t438 = extract<63:56>(v5641)
  t439 = extract<55:48>(v5641)
  t440 = extract<47:40>(v5641)
  t441 = extract<39:32>(v5641)
  t442 = extract<63:56>(v5661)
  t443 = extract<55:48>(v5661)
  t444 = extract<47:40>(v5661)
  t445 = extract<39:32>(v5661)
  t446 = extract<31:0>(v5702)
  t447 = (v5704 & 0x5f4a5e)
  t448 = extract<31:0>((v5708 * 0x2))
  t449 = extract<63:56>(v5727)
  t450 = extract<55:48>(v5727)
  t451 = extract<47:40>(v5727)
  t452 = extract<39:32>(v5727)
  t453 = extract<31:24>(v5727)
  t454 = extract<23:16>(v5727)
  t455 = extract<15:8>(v5727)
  t456 = extract<31:0>((0xffffffffffdf4a5e + v5702))
  t457 = (v5746 & 0xffffff)
  t458 = -(v5724)
  t459 = (v5759 + extract<31:0>(v5702))
  t460 = (v5768 + 0xffdf4a5e)
  t461 = (v5777 & 0xffffff)
  t462 = (extract<31:0>(v5807) & 0xff984f67)
  t463 = (v5751 - 0xdf4a5e)
  t464 = (v5786 - v5751)
  t465 = extract<31:0>((v5837 + v5796))
  t466 = (v5856 + 0xffcc27b3)
  t467 = (v5859 & 0xffffff)
  t468 = (v5859 - v5814)
  t469 = (v5878 - extract<31:0>(v5854))
  t470 = (0xffffff & v5887)
  t471 = (extract<31:0>(v5932) & 0x18c9f)
  t472 = (v5918 & 0xffffff)
  t473 = (extract<31:0>(v5961) & extract<31:0>(v5837))
  t474 = (v5870 - 0xcc27b3)
  t475 = (extract<31:0>(v5986) | v5963)
  t476 = (v5896 - v5870)
  t477 = extract<63:56>(v5509)
  t478 = extract<55:48>(v5509)
  t479 = extract<47:40>(v5509)
  t480 = extract<39:32>(v5509)
  t481 = extract<31:24>(v5509)
  t482 = extract<23:16>(v5509)
  t483 = extract<15:8>(v5509)
  t484 = extract<63:56>(v5690)
  t485 = extract<55:48>(v5690)
  t486 = extract<47:40>(v5690)
  t487 = extract<39:32>(v5690)
  t488 = extract<31:24>(v5690)
  t489 = extract<23:16>(v5690)
  t490 = extract<15:8>(v5690)
  t491 = (v5814 + extract<31:0>(v5854))
  t492 = -(v6037)
  t493 = (v6046 & 0xffffff)
  t494 = (extract<31:0>(v6069) & extract<31:0>(v5854))
  t495 = (v6071 | extract<31:0>(v6035))
  t496 = (v6079 + v5939)
  t497 = (v5988 + extract<31:0>(v5925))
  t498 = (v6096 - v6087)
  t499 = (v6105 + 0xffffc64f)
  t500 = extract<63:56>(v6139)
  t501 = extract<55:48>(v6139)
  t502 = extract<47:40>(v6139)
  t503 = extract<39:32>(v6139)
  t504 = extract<31:24>(v6139)
  t505 = extract<23:16>(v6139)
  t506 = extract<15:8>(v6139)
  t507 = extract<63:56>(v6224)
  t508 = extract<55:48>(v6224)
  t509 = extract<47:40>(v6224)
  t510 = extract<39:32>(v6224)
  t511 = extract<31:24>(v6224)
  t512 = extract<23:16>(v6224)
  t513 = extract<15:8>(v6224)
  t514 = extract<63:56>(v6270)
  t515 = extract<55:48>(v6270)
  t516 = extract<47:40>(v6270)
  t517 = extract<39:32>(v6270)
  t518 = extract<31:24>(v6270)
  t519 = extract<23:16>(v6270)
  t520 = extract<15:8>(v6270)
  t521 = extract<63:56>(v6308)
  t522 = extract<55:48>(v6308)
  t523 = extract<47:40>(v6308)
  t524 = extract<39:32>(v6308)
  t525 = extract<31:24>(v5530)
  t526 = extract<23:16>(v5530)
  t527 = extract<15:8>(v5530)
  t528 = extract<63:56>(v6380)
  t529 = extract<55:48>(v6380)
  t530 = extract<47:40>(v6380)
  t531 = extract<39:32>(v6380)
  t532 = extract<31:24>(v6380)
  t533 = extract<23:16>(v6380)
  t534 = extract<15:8>(v6380)
  t535 = extract<63:56>(v6429)
  t536 = extract<55:48>(v6429)
  t537 = extract<47:40>(v6429)
  t538 = extract<39:32>(v6429)
  t539 = extract<31:24>(v6429)
  t540 = extract<23:16>(v6429)
  t541 = extract<15:8>(v6429)
  t542 = extract<63:56>(v6462)
  t543 = extract<55:48>(v6462)
  t544 = extract<47:40>(v6462)
  t545 = extract<39:32>(v6462)
  t546 = extract<31:24>(v6462)
  t547 = extract<23:16>(v6462)
  t548 = extract<15:8>(v6462)
  t549 = extract<63:56>(v6565)
  t550 = extract<55:48>(v6565)
  t551 = extract<47:40>(v6565)
  t552 = extract<39:32>(v6565)
  t553 = extract<31:24>(v6565)
  t554 = extract<23:16>(v6565)
  t555 = extract<15:8>(v6565)
  t556 = extract<63:56>(v6631)
  t557 = extract<55:48>(v6631)
  t558 = extract<47:40>(v6631)
  t559 = extract<39:32>(v6631)
  t560 = extract<31:24>(v6631)
  t561 = extract<23:16>(v6631)
  t562 = extract<15:8>(v6631)
  t563 = extract<63:56>(v6662)
  t564 = extract<55:48>(v6662)
  t565 = extract<47:40>(v6662)
  t566 = extract<39:32>(v6662)
  t567 = extract<31:24>(v6662)
  t568 = extract<23:16>(v6662)
  t569 = extract<15:8>(v6662)
  t570 = extract<63:56>(v6705)
  t571 = extract<55:48>(v6705)
  t572 = extract<47:40>(v6705)
  t573 = extract<39:32>(v6705)
  t574 = extract<31:24>(v6705)
  t575 = extract<23:16>(v6705)
  t576 = extract<15:8>(v6705)
  t577 = extract<63:56>(v6743)
  t578 = extract<55:48>(v6743)
  t579 = extract<47:40>(v6743)
  t580 = extract<39:32>(v6743)
  t581 = extract<31:24>(v6743)
  t582 = extract<23:16>(v6743)
  t583 = extract<15:8>(v6743)
  t584 = extract<63:56>(v6846)
  t585 = extract<55:48>(v6846)
  t586 = extract<47:40>(v6846)
  t587 = extract<39:32>(v6846)
  t588 = extract<31:24>(v6846)
  t589 = extract<23:16>(v6846)
  t590 = extract<15:8>(v6846)
  t591 = extract<63:56>(v6915)
  t592 = extract<55:48>(v6915)
  t593 = extract<47:40>(v6915)
  t594 = extract<39:32>(v6915)
  t595 = extract<31:24>(v6915)
  t596 = extract<23:16>(v6915)
  t597 = extract<15:8>(v6915)
  t598 = extract<63:56>(v6948)
  t599 = extract<55:48>(v6948)
  t600 = extract<47:40>(v6948)
  t601 = extract<39:32>(v6948)
  t602 = extract<31:24>(v6948)
  t603 = extract<23:16>(v6948)
  t604 = extract<15:8>(v6948)
  t605 = extract<63:56>(v7112)
  t606 = extract<55:48>(v7112)
  t607 = extract<47:40>(v7112)
  t608 = extract<39:32>(v7112)
  t609 = extract<31:24>(v7112)
  t610 = extract<23:16>(v7112)
  t611 = extract<15:8>(v7112)
  t612 = extract<63:56>(v7143)
  t613 = extract<55:48>(v7143)
  t614 = extract<47:40>(v7143)
  t615 = extract<39:32>(v7143)
  t616 = extract<31:24>(v7143)
  t617 = extract<23:16>(v7143)
  t618 = extract<15:8>(v7143)
  t619 = extract<63:56>(v7170)
  t620 = extract<55:48>(v7170)
  t621 = extract<47:40>(v7170)
  t622 = extract<39:32>(v7170)
  t623 = extract<31:24>(v7170)
  t624 = extract<23:16>(v7170)
  t625 = extract<15:8>(v7170)
  t626 = extract<63:56>(v7222)
  t627 = extract<55:48>(v7222)
  t628 = extract<47:40>(v7222)
  t629 = extract<39:32>(v7222)
  t630 = extract<31:24>(v7222)
  t631 = extract<23:16>(v7222)
  t632 = extract<15:8>(v7222)
  t633 = extract<63:56>(v7484)
  t634 = extract<55:48>(v7484)
  t635 = extract<47:40>(v7484)
  t636 = extract<39:32>(v7484)
  t637 = extract<31:24>(v7484)
  t638 = extract<23:16>(v7484)
  t639 = extract<15:8>(v7484)
  t640 = extract<63:56>(v7488)
  t641 = extract<55:48>(v7488)
  t642 = extract<47:40>(v7488)
  t643 = extract<39:32>(v7488)
  t644 = extract<31:24>(v7488)
  t645 = extract<23:16>(v7488)
  t646 = extract<15:8>(v7488)
  t647 = extract<63:56>(v7504)
  t648 = extract<55:48>(v7504)
  t649 = extract<47:40>(v7504)
  t650 = extract<39:32>(v7504)
  t651 = extract<31:24>(v7504)
  t652 = extract<23:16>(v7504)
  t653 = extract<15:8>(v7504)
  t654 = extract<63:56>(v7462)
  t655 = extract<55:48>(v7462)
  t656 = extract<47:40>(v7462)
  t657 = extract<39:32>(v7462)
  t658 = extract<31:24>(v7462)
  t659 = extract<23:16>(v7462)
  t660 = extract<15:8>(v7462)
  t661 = extract<63:56>(v7496)
  t662 = extract<55:48>(v7496)
  t663 = extract<47:40>(v7496)
  t664 = extract<39:32>(v7496)
  t665 = extract<31:24>(v7496)
  t666 = extract<23:16>(v7496)
  t667 = extract<15:8>(v7496)
  t668 = extract<7:0>(v7741)
  t669 = (0x2 * extract<7:0>(v7741))
  t670 = (0x3 * extract<7:0>(v7741))
  t671 = (0x4 * extract<7:0>(v7741))
  t672 = (0x5 * extract<7:0>(v7741))
  t673 = (0x6 * extract<7:0>(v7741))
  t674 = (0x7 * extract<7:0>(v7741))
  t675 = (0x8 * extract<7:0>(v7741))
  t676 = (0x9 * extract<7:0>(v7741))
  t677 = (0xa * extract<7:0>(v7741))
  t678 = (0xb * extract<7:0>(v7741))
  t679 = (0xc * extract<7:0>(v7741))
  t680 = (0xd * extract<7:0>(v7741))
  t681 = (0xe * extract<7:0>(v7741))
  t682 = (0xf * extract<7:0>(v7741))
  t683 = (0x10 * extract<7:0>(v7741))
  t684 = (0x11 * extract<7:0>(v7741))
  t685 = (0x12 * extract<7:0>(v7741))
  t686 = (0x13 * extract<7:0>(v7741))
  t687 = (0x14 * extract<7:0>(v7741))
  t688 = (0x15 * extract<7:0>(v7741))
  t689 = (0x16 * extract<7:0>(v7741))
  t690 = (0x17 * extract<7:0>(v7741))
  t691 = (0x18 * extract<7:0>(v7741))
  t692 = (0x19 * extract<7:0>(v7741))
  t693 = (0x1a * extract<7:0>(v7741))
  t694 = (0x1b * extract<7:0>(v7741))
  t695 = (0x1c * extract<7:0>(v7741))
  t696 = (0x1d * extract<7:0>(v7741))
  t697 = (0x1e * extract<7:0>(v7741))
  t698 = (0x1f * extract<7:0>(v7741))
  t699 = (0x20 * extract<7:0>(v7741))
  t700 = (0x21 * extract<7:0>(v7741))
  t701 = (0x22 * extract<7:0>(v7741))
  t702 = (0x23 * extract<7:0>(v7741))
  t703 = (0x24 * extract<7:0>(v7741))
  t704 = (0x25 * extract<7:0>(v7741))
  t705 = (0x26 * extract<7:0>(v7741))
  t706 = (0x27 * extract<7:0>(v7741))
  t707 = (0x28 * extract<7:0>(v7741))
  t708 = (0x29 * extract<7:0>(v7741))
  t709 = (0x2a * extract<7:0>(v7741))
  t710 = (0x2b * extract<7:0>(v7741))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18017b86b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1804ec50a: mov rbp, rsp
    rbp = v2770;

    // 0x1804ec514: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1804ec51c: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1804ec545: mov rax, rdx
    rax = v2792;

    // 0x1804ec54b: mov r8, rax
    r8 = v2826;

    // 0x1804ec559: mov rax, rcx
    rax = v2847;

    // 0x1804ec55c: mov r10, rcx
    r10 = v2847;

    // 0x1804ec562: mov rdi, rdx
    rdi = v2792;

    // 0x1804ec565: mov rcx, rax
    rcx = v2853;

    // 0x1804ec578: imul rdx, r14
    rdx = v2875;

    // 0x1804ec5bb: mov rcx, r8
    rcx = v2834;

    // 0x1804ec5ce: mov r8, rdx
    r8 = v2976;

    // 0x1804ec5e2: mov rcx, rax
    rcx = v2853;

    // 0x1804ec5f5: imul rdx, r14
    rdx = v3018;

    // 0x1804ec62e: mov rcx, rax
    rcx = v2853;

    // 0x1804ec641: imul rdx, r14
    rdx = v3108;

    // 0x1804ec66c: imul rcx, r14
    rcx = v3166;

    // 0x1804ec681: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1804ec689: add rax, r8
    rax = t1;

    // 0x1804ec69c: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1804ec6b5: imul rcx, rax
    rcx = t2;

    // 0x1804ec6e3: mov rcx, rsi
    rcx = v2794;

    // 0x1804ec6e6: mov rsi, rdi
    rsi = v2861;

    // 0x1804ec6ef: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x1804ec701: mov r10, r11
    r10 = v3347;

    // 0x1804ec704: xor r10, rdi
    r10 = v3349;

    // 0x1804ec70b: mov rdx, r10
    rdx = v3360;

    // 0x1804ec714: mov r13, rcx
    r13 = v3327;

    // 0x1804ec71b: mov r8, r10
    r8 = v3360;

    // 0x1804ec746: mov r10, r11
    r10 = v3347;

    // 0x1804ec749: xor r10, rdi
    r10 = v3433;

    // 0x1804ec750: mov rdx, r10
    rdx = v3444;

    // 0x1804ec757: mov rsi, r10
    rsi = v3444;

    // 0x1804ec775: mov r10, r11
    r10 = v3347;

    // 0x1804ec778: xor r10, rdi
    r10 = v3488;

    // 0x1804ec77f: mov rdx, r10
    rdx = v3499;

    // 0x1804ec786: mov rbx, r10
    rbx = v3499;

    // 0x1804ec7b4: mov rbx, r11
    rbx = v3347;

    // 0x1804ec7b7: xor rbx, rdi
    rbx = v3559;

    // 0x1804ec7be: mov rdx, rbx
    rdx = v3570;

    // 0x1804ec7c5: mov r15, rbx
    r15 = v3570;

    // 0x1804ec81b: mov r10, r11
    r10 = v3347;

    // 0x1804ec81e: xor r10, rdi
    r10 = v3689;

    // 0x1804ec825: mov rdx, r10
    rdx = v3700;

    // 0x1804ec82c: mov r9, r12
    r9 = v2673;

    // 0x1804ec82f: mov r12, r10
    r12 = v3700;

    // 0x1804ec858: mov r8, rcx
    r8 = v3770;

    // 0x1804ec865: mov rdi, r11
    rdi = v3347;

    // 0x1804ec868: xor rdi, rsi
    rdi = v3774;

    // 0x1804ec86f: mov rdx, rdi
    rdx = v3785;

    // 0x1804ec881: mov r10, rdi
    r10 = v3785;

    // 0x1804ec8a9: mov rdi, r11
    rdi = v3347;

    // 0x1804ec8ac: xor rdi, rsi
    rdi = v3875;

    // 0x1804ec8b3: mov rdx, rdi
    rdx = v3886;

    // 0x1804ec8ba: mov rbx, rdi
    rbx = v3886;

    // 0x1804ec8e8: mov rbx, r11
    rbx = v3347;

    // 0x1804ec8eb: xor rbx, rdi
    rbx = v3946;

    // 0x1804ec8f2: mov rdx, rbx
    rdx = v3957;

    // 0x1804ec8f9: mov r12, rbx
    r12 = v3957;

    // 0x1804ec935: sub rbx, r15
    rbx = v4041;

    // 0x1804ec938: imul rbx, rdx
    rbx = v4043;

    // 0x1804ec94d: mov rsi, r11
    rsi = v3347;

    // 0x1804ec950: xor rsi, rdi
    rsi = v4064;

    // 0x1804ec957: mov r12, rsi
    r12 = v4075;

    // 0x1804ec95e: mov rdx, rsi
    rdx = v4075;

    // 0x1804ec96c: mov rcx, r9
    rcx = v3713;

    // 0x1804ec976: mov r12, qword ptr [r9]
    r12 = v2710;

    // 0x1804ec980: mov r13, qword ptr [r9 + 8]
    r13 = v2059;

    // 0x1804ec984: mov r12, qword ptr [r9 + 0x38]
    r12 = v2050;

    // 0x1804ec98f: mov r12, qword ptr [r9 + 0x50]
    r12 = v2234;

    // 0x1804ec997: mov r9, qword ptr [r9 + 0x78]
    r9 = v2048;

    // 0x1804ec99f: mov r12, qword ptr [rcx + 0x80]
    r12 = v2049;

    // 0x1804ec9aa: mov r12, qword ptr [rcx + 0xa0]
    r12 = v2055;

    // 0x1804ec9b8: mov r9, qword ptr [rcx + 0x120]
    r9 = v2058;

    // 0x1804ec9c6: mov rcx, qword ptr [rcx + 0x178]
    rcx = v2057;

    // 0x1804ec9de: mov r9, qword ptr [rbp - 0x20]
    r9 = v2895;

    // 0x1804ec9e2: mov r12, qword ptr [rbp - 0x88]
    r12 = v2925;

    // 0x1804eca0d: mov rdi, rsi
    rdi = v4286;

    // 0x1804eca1a: xor r11, rsi
    r11 = v4290;

    // 0x1804eca21: mov rdx, r11
    rdx = v4299;

    // 0x1804eca28: mov r8, r11
    r8 = v4299;

    // 0x1804eca50: add rbx, r15
    rbx = v4051;

    // 0x1804eca53: mov rax, r8
    rax = v4363;

    // 0x1804eca6a: mov r9, rcx
    r9 = v4409;

    // 0x1804eca77: mov r12, qword ptr [rbp - 0x40]
    r12 = v3375;

    // 0x1804eca8c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3038;

    // 0x1804eca90: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3068;

    // 0x1804ecaa2: mov rdi, r13
    rdi = v4134;

    // 0x1804ecaa5: xor rdi, rsi
    rdi = t3;

    // 0x1804ecaa8: imul rdi, rsi
    rdi = t4;

    // 0x1804ecaac: mov rdx, rdi
    rdx = v4457;

    // 0x1804ecaaf: shr rdx, 0x3c
    rdx = t5;

    // 0x1804ecaba: mov r10, rdi
    r10 = v4457;

    // 0x1804ecabf: shr r10, cl
    r10 = t6;

    // 0x1804ecac2: mov ecx, edx
    rcx = t7;

    // 0x1804ecac4: shr r10, cl
    r10 = t8;

    // 0x1804ecad1: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3128;

    // 0x1804ecadd: add r9, rbx
    r9 = v4381;

    // 0x1804ecae0: mov r14, r9
    r14 = v4518;

    // 0x1804ecae3: xor r10, rdi
    r10 = t9;

    // 0x1804ecae6: imul r10, rsi
    r10 = t10;

    // 0x1804ecaf4: mov rdi, r13
    rdi = v4134;

    // 0x1804ecaf7: xor rdi, rsi
    rdi = t11;

    // 0x1804ecafa: imul rdi, rsi
    rdi = t12;

    // 0x1804ecafe: mov rdx, rdi
    rdx = v4550;

    // 0x1804ecb01: shr rdx, 0x3c
    rdx = t13;

    // 0x1804ecb05: mov r8, rdi
    r8 = v4550;

    // 0x1804ecb0a: shr r8, cl
    r8 = t14;

    // 0x1804ecb0d: mov ecx, edx
    rcx = t15;

    // 0x1804ecb0f: shr r8, cl
    r8 = t16;

    // 0x1804ecb12: xor r8, rdi
    r8 = t17;

    // 0x1804ecb15: imul r8, rsi
    r8 = t18;

    // 0x1804ecb19: xor r8, r10
    r8 = t19;

    // 0x1804ecb26: xor rbx, r8
    rbx = t20;

    // 0x1804ecb33: mov rdi, r13
    rdi = v4134;

    // 0x1804ecb36: xor rdi, rsi
    rdi = t21;

    // 0x1804ecb39: imul rdi, rsi
    rdi = t22;

    // 0x1804ecb3d: mov rdx, rdi
    rdx = v4622;

    // 0x1804ecb40: shr rdx, 0x3c
    rdx = t23;

    // 0x1804ecb44: mov r8, rdi
    r8 = v4622;

    // 0x1804ecb49: shr r8, cl
    r8 = t24;

    // 0x1804ecb4c: mov ecx, edx
    rcx = t25;

    // 0x1804ecb4e: shr r8, cl
    r8 = t26;

    // 0x1804ecb51: xor r8, rdi
    r8 = t27;

    // 0x1804ecb54: imul r8, rsi
    r8 = t28;

    // 0x1804ecb58: xor r8, r10
    r8 = t29;

    // 0x1804ecb65: xor rcx, r8
    rcx = t30;

    // 0x1804ecb78: mov r8, r14
    r8 = v4526;

    // 0x1804ecb89: imul r9, rdx
    r9 = v4707;

    // 0x1804ecb8d: or rcx, rbx
    rcx = t31;

    // 0x1804ecb90: sete bl
    rbx = t32;

    // 0x1804ecb9d: mov rdi, r13
    rdi = v4134;

    // 0x1804ecba4: xor rdi, rsi
    rdi = t33;

    // 0x1804ecba7: imul rdi, rsi
    rdi = t34;

    // 0x1804ecbab: mov rdx, rdi
    rdx = v4763;

    // 0x1804ecbae: shr rdx, 0x3c
    rdx = t35;

    // 0x1804ecbb2: mov r14, rdi
    r14 = v4763;

    // 0x1804ecbb7: shr r14, cl
    r14 = t36;

    // 0x1804ecbba: mov ecx, edx
    rcx = t37;

    // 0x1804ecbbc: shr r14, cl
    r14 = t38;

    // 0x1804ecbc9: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3273;

    // 0x1804ecbd0: mov r15, qword ptr [rbp - 0x18]
    r15 = v3197;

    // 0x1804ecbd8: xor r14, rdi
    r14 = t39;

    // 0x1804ecbdb: imul r14, rsi
    r14 = t40;

    // 0x1804ecbdf: and bl, r11b
    rbx = t41;

    // 0x1804ecbe2: xor r14, r10
    r14 = t42;

    // 0x1804ecbf5: sete r12b
    r12 = t43;

    // 0x1804ecc03: xor r13, rsi
    r13 = t44;

    // 0x1804ecc06: imul r13, rsi
    r13 = t45;

    // 0x1804ecc0a: mov rdx, r13
    rdx = v4867;

    // 0x1804ecc0d: shr rdx, 0x3c
    rdx = t46;

    // 0x1804ecc11: mov r11, r13
    r11 = v4867;

    // 0x1804ecc16: shr r11, cl
    r11 = t47;

    // 0x1804ecc19: mov ecx, edx
    rcx = t48;

    // 0x1804ecc1b: shr r11, cl
    r11 = t49;

    // 0x1804ecc1e: movzx eax, bl
    rax = t50;

    // 0x1804ecc21: and r12d, eax
    r12 = t51;

    // 0x1804ecc28: xor r11, r13
    r11 = t52;

    // 0x1804ecc2b: imul r11, rsi
    r11 = t53;

    // 0x1804ecc2f: xor r11, r10
    r11 = t54;

    // 0x1804ecc32: sub r11, r8
    r11 = t55;

    // 0x1804ecc35: sub r11, r9
    r11 = t56;

    // 0x1804ecc42: add r8, r11
    r8 = t57;

    // 0x1804ecc4f: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4214;

    // 0x1804ecc56: mov r11, rbx
    r11 = v4970;

    // 0x1804ecc59: xor r11, rsi
    r11 = t58;

    // 0x1804ecc5c: imul r11, rsi
    r11 = t59;

    // 0x1804ecc60: mov rdx, r11
    rdx = v4981;

    // 0x1804ecc63: shr rdx, 0x3c
    rdx = t60;

    // 0x1804ecc67: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3375;

    // 0x1804ecc71: mov r10, r11
    r10 = v4981;

    // 0x1804ecc76: shr r10, cl
    r10 = t61;

    // 0x1804ecc79: mov ecx, edx
    rcx = t62;

    // 0x1804ecc7b: shr r10, cl
    r10 = t63;

    // 0x1804ecc7e: xor r10, r11
    r10 = t64;

    // 0x1804ecc81: imul r10, rsi
    r10 = t65;

    // 0x1804ecc8f: mov r11, rbx
    r11 = v4970;

    // 0x1804ecc92: mov r15, rbx
    r15 = v4970;

    // 0x1804ecc95: xor r11, rsi
    r11 = t66;

    // 0x1804ecc98: imul r11, rsi
    r11 = t67;

    // 0x1804ecc9c: mov rdx, r11
    rdx = v5058;

    // 0x1804ecc9f: shr rdx, 0x3c
    rdx = t68;

    // 0x1804ecca3: mov rbx, r11
    rbx = v5058;

    // 0x1804ecca8: shr rbx, cl
    rbx = t69;

    // 0x1804eccab: mov ecx, edx
    rcx = t70;

    // 0x1804eccad: shr rbx, cl
    rbx = t71;

    // 0x1804eccb0: xor rbx, r11
    rbx = t72;

    // 0x1804eccb3: imul rbx, rsi
    rbx = t73;

    // 0x1804eccb7: xor rbx, r10
    rbx = t74;

    // 0x1804eccc4: xor r14, rbx
    r14 = t75;

    // 0x1804eccd1: mov r11, r15
    r11 = v5049;

    // 0x1804eccd4: mov r13, r15
    r13 = v5049;

    // 0x1804eccd7: xor r11, rsi
    r11 = t76;

    // 0x1804eccda: imul r11, rsi
    r11 = t77;

    // 0x1804eccde: mov rdx, r11
    rdx = v5132;

    // 0x1804ecce1: shr rdx, 0x3c
    rdx = t78;

    // 0x1804ecce5: mov rbx, r11
    rbx = v5132;

    // 0x1804eccea: shr rbx, cl
    rbx = t79;

    // 0x1804ecced: mov ecx, edx
    rcx = t80;

    // 0x1804eccef: shr rbx, cl
    rbx = t81;

    // 0x1804eccf2: xor rbx, r11
    rbx = t82;

    // 0x1804eccf5: imul rbx, rsi
    rbx = t83;

    // 0x1804eccf9: xor rbx, r10
    rbx = t84;

    // 0x1804ecd06: xor rcx, rbx
    rcx = t85;

    // 0x1804ecd09: imul r8, r12
    r8 = t86;

    // 0x1804ecd0f: mov r15, qword ptr [rbp - 0x10]
    r15 = v3305;

    // 0x1804ecd16: lea r11, [r9 + r8]
    r11 = t87;

    // 0x1804ecd1a: mov rdi, qword ptr [rbp - 8]
    rdi = v4526;

    // 0x1804ecd1e: add r11, rdi
    r11 = t88;

    // 0x1804ecd2b: sub rbx, r11
    rbx = t89;

    // 0x1804ecd39: or rcx, r14
    rcx = t90;

    // 0x1804ecd3c: sete sil
    rsi = t91;

    // 0x1804ecd4d: mov r15, r13
    r15 = v5123;

    // 0x1804ecd50: mov r12, r13
    r12 = v5123;

    // 0x1804ecd53: xor r15, r14
    r15 = t92;

    // 0x1804ecd56: imul r15, r14
    r15 = t93;

    // 0x1804ecd5a: mov rdx, r15
    rdx = v5276;

    // 0x1804ecd5d: shr rdx, 0x3c
    rdx = t94;

    // 0x1804ecd61: mov r13, r15
    r13 = v5276;

    // 0x1804ecd66: shr r13, cl
    r13 = t95;

    // 0x1804ecd69: mov ecx, edx
    rcx = t96;

    // 0x1804ecd6b: shr r13, cl
    r13 = t97;

    // 0x1804ecd6e: xor r13, r15
    r13 = t98;

    // 0x1804ecd71: imul r13, r14
    r13 = t99;

    // 0x1804ecd75: xor r13, r10
    r13 = t100;

    // 0x1804ecd8a: sete dl
    rdx = t101;

    // 0x1804ecd93: mov r13, rdx
    r13 = v5344;

    // 0x1804ecda0: mov r14, r12
    r14 = v5267;

    // 0x1804ecda3: xor r14, rsi
    r14 = t102;

    // 0x1804ecda6: imul r14, rsi
    r14 = t103;

    // 0x1804ecdaa: mov rdx, r14
    rdx = v5364;

    // 0x1804ecdad: shr rdx, 0x3c
    rdx = t104;

    // 0x1804ecdb1: mov r15, r14
    r15 = v5364;

    // 0x1804ecdb6: shr r15, cl
    r15 = t105;

    // 0x1804ecdb9: mov ecx, edx
    rcx = t106;

    // 0x1804ecdbb: shr r15, cl
    r15 = t107;

    // 0x1804ecdbe: xor r15, r14
    r15 = t108;

    // 0x1804ecdc1: imul r15, rsi
    r15 = t109;

    // 0x1804ecdc5: xor r15, r10
    r15 = t110;

    // 0x1804ecdc8: sub r15, rdi
    r15 = t111;

    // 0x1804ecdcb: sub r15, r9
    r15 = t112;

    // 0x1804ecdce: sub r15, r8
    r15 = t113;

    // 0x1804ecdd1: sub r15, rbx
    r15 = v5432;

    // 0x1804ecdde: add rax, r15
    rax = t114;

    // 0x1804ecde1: add r11, qword ptr [rbp - 0xb8]
    r11 = t115;

    // 0x1804ecde8: add r11, rbx
    r11 = v5458;

    // 0x1804ecdf5: add rcx, r11
    rcx = t116;

    // 0x1804ecdf8: mov rdi, r13
    rdi = v5351;

    // 0x1804ece03: add rcx, rax
    rcx = v5476;

    // 0x1804ece06: mov r12, rcx
    r12 = v5501;

    // 0x1804ece17: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3630;

    // 0x1804ece1b: mov r8, qword ptr [rcx + rax]
    r8 = v4799;

    // 0x1804ece29: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4134;

    // 0x1804ece2d: and rax, rcx
    rax = t117;

    // 0x1804ece30: mov r15d, ecx
    r15 = t118;

    // 0x1804ece33: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3846;

    // 0x1804ece48: mov r13, qword ptr [rbp - 0x40]
    r13 = v3375;

    // 0x1804ece4f: sub rdx, r15
    rdx = t119;

    // 0x1804ece52: sub rdx, rcx
    rdx = v5559;

    // 0x1804ece5f: add rsi, rdx
    rsi = t120;

    // 0x1804ece62: sub rax, rcx
    rax = v5532;

    // 0x1804ece65: add rcx, r15
    rcx = v5540;

    // 0x1804ece68: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4334;

    // 0x1804ece6c: or rdx, qword ptr [rbp - 0x38]
    rdx = v4023;

    // 0x1804ece74: imul rsi, rdx
    rsi = v5577;

    // 0x1804ece78: add rcx, rsi
    rcx = t121;

    // 0x1804ece7b: sub rax, rsi
    rax = t122;

    // 0x1804ece7e: or rdi, qword ptr [rbp - 0x30]
    rdi = v4906;

    // 0x1804ece86: mov rdx, rdi
    rdx = v5641;

    // 0x1804ece89: or rdx, qword ptr [rbp - 0x18]
    rdx = v5659;

    // 0x1804ece91: or rdx, qword ptr [rbp - 0x28]
    rdx = t123;

    // 0x1804ece95: imul rax, rdx
    rax = t124;

    // 0x1804ece99: add rax, rcx
    rax = t125;

    // 0x1804ecea1: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4201;

    // 0x1804ecea8: mov edx, edi
    rdx = t126;

    // 0x1804eceaa: and edx, 0x5f4a5e
    rdx = t127;

    // 0x1804eceb6: lea ecx, [rcx + rdx*2]
    rcx = t128;

    // 0x1804eceb9: add r8, qword ptr [rbp - 0x48]
    r8 = t129;

    // 0x1804ecec1: lea ebx, [rdi - 0x20b5a2]
    rbx = t130;

    // 0x1804ececc: and ebx, edx
    rbx = t131;

    // 0x1804ecece: neg ecx
    rcx = t132;

    // 0x1804eced0: add ecx, edi
    rcx = t133;

    // 0x1804eced2: add ecx, 0xffdf4a5e
    rcx = t134;

    // 0x1804eced8: and ecx, edx
    rcx = t135;

    // 0x1804eceda: mov r9, rdi
    r9 = v5702;

    // 0x1804ecedd: shr r9, 0x18
    r9 = t136;

    // 0x1804ecee1: mov rsi, rdi
    rsi = v5702;

    // 0x1804ecee4: mov r14, rdi
    r14 = v5702;

    // 0x1804ecee7: shr rsi, 0x17
    rsi = t137;

    // 0x1804eceeb: and esi, 0xff984f67
    rsi = t138;

    // 0x1804ecefa: setb r8b
    r8 = t139;

    // 0x1804ecf02: seta dil
    rdi = t140;

    // 0x1804ecf06: lea r10d, [r8 + r9]
    r10 = t141;

    // 0x1804ecf0a: add r10d, 0xffcc27b3
    r10 = t142;

    // 0x1804ecf11: mov ebx, r10d
    rbx = t142;

    // 0x1804ecf14: and ebx, edx
    rbx = t143;

    // 0x1804ecf16: sub r10d, esi
    r10 = t144;

    // 0x1804ecf19: sub r10d, edi
    r10 = t145;

    // 0x1804ecf1c: and edx, r10d
    rdx = t146;

    // 0x1804ecf1f: shl r10, 0x18
    r10 = t147;

    // 0x1804ecf23: or rcx, r10
    rcx = t148;

    // 0x1804ecf26: lea r11d, [r8 + r9]
    r11 = t149;

    // 0x1804ecf2a: mov r10, r14
    r10 = v5805;

    // 0x1804ecf2d: mov r9, r14
    r9 = v5805;

    // 0x1804ecf30: shr r9, 0x30
    r9 = t150;

    // 0x1804ecf34: shr r10, 0x2f
    r10 = t151;

    // 0x1804ecf38: and r10d, 0x18c9f
    r10 = t152;

    // 0x1804ecf49: sete r14b
    r14 = t153;

    // 0x1804ecf4d: and r14d, r8d
    r14 = t154;

    // 0x1804ecf59: setb r8b
    r8 = t155;

    // 0x1804ecf5d: or r8d, r14d
    r8 = t156;

    // 0x1804ecf65: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3713;

    // 0x1804ecf73: seta r11b
    r11 = t157;

    // 0x1804ecf77: add esi, edi
    rsi = t158;

    // 0x1804ecf79: neg esi
    rsi = t159;

    // 0x1804ecf83: sete al
    rax = t160;

    // 0x1804ecf86: and eax, edi
    rax = t161;

    // 0x1804ecf88: or eax, r11d
    rax = t162;

    // 0x1804ecf8b: add eax, r10d
    rax = t163;

    // 0x1804ecf8e: add r8d, r9d
    r8 = t164;

    // 0x1804ecf91: sub r8d, eax
    r8 = t165;

    // 0x1804ecf9e: and rax, rcx
    rax = t166;

    // 0x1804ecfa1: add r8d, 0xffffc64f
    r8 = t167;

    // 0x1804ecfa8: shl r8, 0x30
    r8 = t168;

    // 0x1804ecfac: or rax, r8
    rax = t169;

    // 0x1804ecfca: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2826;

    // 0x1804ed002: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4162;

    // 0x1804ed006: imul r8, rcx
    r8 = t170;

    // 0x1804ed00a: lea r12, [rax + rcx]
    r12 = t171;

    // 0x1804ed015: add r8, rax
    r8 = t172;

    // 0x1804ed018: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3258;

    // 0x1804ed01f: xor rbx, rsi
    rbx = t173;

    // 0x1804ed022: add rbx, rax
    rbx = t174;

    // 0x1804ed02f: mov rax, qword ptr [rbp - 0x70]
    rax = v4175;

    // 0x1804ed033: imul r9, rax
    r9 = t175;

    // 0x1804ed037: sub rax, r15
    rax = t176;

    // 0x1804ed03e: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3846;

    // 0x1804ed045: mov rcx, rdx
    rcx = v6289;

    // 0x1804ed050: add r15, rcx
    r15 = v5540;

    // 0x1804ed06e: mov rax, qword ptr [rbp - 0x78]
    rax = v4149;

    // 0x1804ed072: add r14, rax
    r14 = v6331;

    // 0x1804ed07c: sub rax, r15
    rax = t177;

    // 0x1804ed07f: add rax, rcx
    rax = t178;

    // 0x1804ed082: mov rcx, r9
    rcx = v6266;

    // 0x1804ed085: sub rcx, r15
    rcx = t179;

    // 0x1804ed088: mov r9, qword ptr [rbp - 0x10]
    r9 = v5603;

    // 0x1804ed08c: imul rcx, r9
    rcx = v6370;

    // 0x1804ed097: sub rax, rcx
    rax = t180;

    // 0x1804ed0a4: add r11, rax
    r11 = t181;

    // 0x1804ed0a7: mov r15, rdx
    r15 = v6289;

    // 0x1804ed0aa: mov r10, rdx
    r10 = v6289;

    // 0x1804ed0b1: sub r8, r10
    r8 = v6237;

    // 0x1804ed0b4: imul r8, r9
    r8 = v6421;

    // 0x1804ed0bf: sub rbx, r10
    rbx = v6254;

    // 0x1804ed0c2: sub rbx, r8
    rbx = t182;

    // 0x1804ed0c5: mov r8, qword ptr [rbp - 0x28]
    r8 = v4715;

    // 0x1804ed0c9: imul rbx, r8
    rbx = v6452;

    // 0x1804ed0d4: imul r11, r8
    r11 = v6405;

    // 0x1804ed0f0: add rax, rdi
    rax = v6487;

    // 0x1804ed0f3: imul rax, r9
    rax = v6489;

    // 0x1804ed10b: imul rax, r8
    rax = v6522;

    // 0x1804ed123: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4906;

    // 0x1804ed127: imul rax, rdx
    rax = t183;

    // 0x1804ed132: or rdx, r8
    rdx = t184;

    // 0x1804ed135: or r8, qword ptr [rbp - 0x18]
    r8 = v6460;

    // 0x1804ed13d: or r8, qword ptr [rbp - 0x20]
    r8 = v6594;

    // 0x1804ed141: or r8, qword ptr [rbp - 0x50]
    r8 = t185;

    // 0x1804ed145: or rdx, r9
    rdx = t186;

    // 0x1804ed148: or rdx, r15
    rdx = v6615;

    // 0x1804ed14b: mov rax, qword ptr [rbp - 0x98]
    rax = v3218;

    // 0x1804ed152: imul rax, rdx
    rax = t187;

    // 0x1804ed167: imul r12, rsi
    r12 = t188;

    // 0x1804ed16b: mov rax, qword ptr [rbp - 0x90]
    rax = v4201;

    // 0x1804ed172: lea r9, [r12 + rax]
    r9 = t189;

    // 0x1804ed176: imul rdx, r9
    rdx = t190;

    // 0x1804ed17a: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3273;

    // 0x1804ed181: lea rax, [rdx + rbx]
    rax = t191;

    // 0x1804ed189: mov rax, qword ptr [rbp - 0x48]
    rax = v2976;

    // 0x1804ed18d: add rbx, rax
    rbx = t192;

    // 0x1804ed190: add rax, rsi
    rax = t193;

    // 0x1804ed197: sub rax, rbx
    rax = v6685;

    // 0x1804ed19a: imul rax, r8
    rax = t194;

    // 0x1804ed1a2: or r8, r15
    r8 = v6608;

    // 0x1804ed1a5: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4136;

    // 0x1804ed1ac: mov r13, qword ptr [rbp - 0x100]
    r13 = v6139;

    // 0x1804ed1b3: sub rcx, r13
    rcx = t195;

    // 0x1804ed1b6: imul rcx, r8
    rcx = t196;

    // 0x1804ed1ba: add rcx, r13
    rcx = t197;

    // 0x1804ed1bd: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3713;

    // 0x1804ed1c8: mov rax, qword ptr [rbp - 0xe0]
    rax = v6224;

    // 0x1804ed1cf: sub rax, r10
    rax = v6764;

    // 0x1804ed1d2: mov rsi, qword ptr [rbp - 0x108]
    rsi = v6159;

    // 0x1804ed1e0: add rsi, r10
    rsi = v6776;

    // 0x1804ed1e3: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6429;

    // 0x1804ed1ea: sub rax, rcx
    rax = t198;

    // 0x1804ed1ed: add rsi, rcx
    rsi = t199;

    // 0x1804ed1f0: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6462;

    // 0x1804ed1f7: sub rax, rcx
    rax = t200;

    // 0x1804ed1fa: add rsi, rcx
    rsi = t201;

    // 0x1804ed1fd: mov rcx, rsi
    rcx = v6820;

    // 0x1804ed20a: add rsi, rcx
    rsi = t202;

    // 0x1804ed20d: mov rcx, qword ptr [rbp - 8]
    rcx = v5661;

    // 0x1804ed211: imul rax, rcx
    rax = t203;

    // 0x1804ed215: add rsi, rax
    rsi = t204;

    // 0x1804ed21c: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v6308;

    // 0x1804ed223: mov r10, qword ptr [rbp - 0xf0]
    r10 = v6380;

    // 0x1804ed22a: add rsi, r10
    rsi = t205;

    // 0x1804ed22d: add r10, qword ptr [rbp - 0x70]
    r10 = v6867;

    // 0x1804ed231: mov rax, qword ptr [rbp - 0x80]
    rax = v6270;

    // 0x1804ed235: sub rax, r10
    rax = t206;

    // 0x1804ed238: add rsi, r11
    rsi = t207;

    // 0x1804ed23b: sub rax, r11
    rax = t208;

    // 0x1804ed23e: imul rax, rcx
    rax = t209;

    // 0x1804ed242: add rax, rsi
    rax = t210;

    // 0x1804ed24c: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4188;

    // 0x1804ed253: sub rsi, r13
    rsi = t211;

    // 0x1804ed256: imul rsi, r8
    rsi = t212;

    // 0x1804ed25a: add rsi, r13
    rsi = t213;

    // 0x1804ed286: imul r8, qword ptr [rbp - 0x90]
    r8 = t214;

    // 0x1804ed28e: add r8, r12
    r8 = t215;

    // 0x1804ed291: sub r8, rdx
    r8 = t216;

    // 0x1804ed294: sub r9, rdx
    r9 = t217;

    // 0x1804ed297: mov r13, qword ptr [rbp - 0xe8]
    r13 = v6565;

    // 0x1804ed29e: sub rdi, r13
    rdi = t218;

    // 0x1804ed2ab: add rax, rdi
    rax = t219;

    // 0x1804ed2ae: mov r11, qword ptr [rbp - 0x18]
    r11 = v5230;

    // 0x1804ed2b6: sub rdi, rax
    rdi = v7017;

    // 0x1804ed2c3: add r10, rdi
    r10 = t220;

    // 0x1804ed2ca: sub r9, r8
    r9 = v7007;

    // 0x1804ed2cd: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5351;

    // 0x1804ed2d9: or rcx, r11
    rcx = v7035;

    // 0x1804ed2dc: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6631;

    // 0x1804ed2e3: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5727;

    // 0x1804ed2e7: sub rdi, rdx
    rdi = t221;

    // 0x1804ed2ee: add rdx, rsi
    rdx = t222;

    // 0x1804ed2f1: add rdx, rdi
    rdx = v7104;

    // 0x1804ed2f4: mov r12, r15
    r12 = v6751;

    // 0x1804ed2fe: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6662;

    // 0x1804ed302: add rdx, r8
    rdx = v7133;

    // 0x1804ed305: add r9, rdx
    r9 = v7135;

    // 0x1804ed30f: add rbx, rsi
    rbx = v6977;

    // 0x1804ed312: add rbx, qword ptr [rbp - 0x48]
    rbx = t223;

    // 0x1804ed32b: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4214;

    // 0x1804ed332: sub rdx, rdi
    rdx = t224;

    // 0x1804ed33f: add rsi, rdx
    rsi = t225;

    // 0x1804ed346: add rsi, rdi
    rsi = v7198;

    // 0x1804ed350: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3645;

    // 0x1804ed357: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4121;

    // 0x1804ed36f: imul rdx, qword ptr [rbp - 0x10]
    rdx = v7249;

    // 0x1804ed377: mov rdi, rsi
    rdi = v7261;

    // 0x1804ed39b: add rcx, rsi
    rcx = v7295;

    // 0x1804ed3d9: add rdx, rcx
    rdx = v7351;

    // 0x1804ed3eb: add r14, r13
    r14 = t226;

    // 0x1804ed3ee: add r14, rax
    r14 = v7394;

    // 0x1804ed3f1: add r14, r10
    r14 = v7402;

    // 0x1804ed3fe: add rax, r14
    rax = t227;

    // 0x1804ed401: add rax, qword ptr [rbp - 0x110]
    rax = t228;

    // 0x1804ed40f: pop rbp
    rbp = v2057;

    // 0x1803d43e6: mov rsp, r12
    rsp = v7120;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5690;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6743;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6846;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6915;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6948;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7112;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7143;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7170;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7222;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801987f6: mov rdi, rcx
    rdi = v7476;

    // 0x180198803: mov r8, rcx
    r8 = v7476;

    // 0x180198806: imul r8, rax
    r8 = t229;

    // 0x18019880a: mov r14, r8
    r14 = v7614;

    // 0x18019880d: shr r14, 0x20
    r14 = t230;

    // 0x180198811: mov rcx, r8
    rcx = v7614;

    // 0x180198814: shr rcx, 0x3c
    rcx = t231;

    // 0x180198818: shr r14, cl
    r14 = t232;

    // 0x18019881b: mov rsi, rdx
    rsi = v7478;

    // 0x18019881e: xor r14, r8
    r14 = t233;

    // 0x180198821: imul r14, rax
    r14 = t234;

    // 0x180198825: xor r14, rdi
    r14 = t235;

    // 0x180198832: imul rax, r14
    rax = t236;

    // 0x18019883d: neg rax
    rax = t237;

    // 0x180198840: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019884e: imul rax, r14
    rax = t238;

    // 0x180198859: neg rax
    rax = t239;

    // 0x18019885c: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019886a: imul rax, r14
    rax = t240;

    // 0x180198875: neg rax
    rax = t241;

    // 0x180198878: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180198886: imul rax, r14
    rax = t242;

    // 0x180198894: xor r8, rdi
    r8 = t243;

    // 0x180198897: xor r8, rax
    r8 = t244;

    // 0x1801988a4: imul rax, r14
    rax = t245;

    // 0x1801988af: sub r9, rax
    r9 = t246;

    // 0x1801988b2: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t247;
    *(uint8_t*)0x7fff001fee4e = t248;
    *(uint8_t*)0x7fff001fee4d = t249;
    *(uint8_t*)0x7fff001fee4c = t250;
    *(uint8_t*)0x7fff001fee4b = t251;
    *(uint8_t*)0x7fff001fee4a = t252;
    *(uint8_t*)0x7fff001fee49 = t253;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t254;
    *(uint8_t*)0x7fff001fee7e = t255;
    *(uint8_t*)0x7fff001fee7d = t256;
    *(uint8_t*)0x7fff001fee7c = t257;
    *(uint8_t*)0x7fff001fee7b = t258;
    *(uint8_t*)0x7fff001fee7a = t259;
    *(uint8_t*)0x7fff001fee79 = t260;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t261;
    *(uint8_t*)0x7fff001fee26 = t262;
    *(uint8_t*)0x7fff001fee25 = t263;
    *(uint8_t*)0x7fff001fee24 = t264;
    *(uint8_t*)0x7fff001fee23 = t265;
    *(uint8_t*)0x7fff001fee22 = t266;
    *(uint8_t*)0x7fff001fee21 = t267;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t268;
    *(uint8_t*)0x7fff001feebe = t269;
    *(uint8_t*)0x7fff001feebd = t270;
    *(uint8_t*)0x7fff001feebc = t271;
    *(uint8_t*)0x7fff001feebb = t272;
    *(uint8_t*)0x7fff001feeba = t273;
    *(uint8_t*)0x7fff001feeb9 = t274;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t275;
    *(uint8_t*)0x7fff001feec6 = t276;
    *(uint8_t*)0x7fff001feec5 = t277;
    *(uint8_t*)0x7fff001feec4 = t278;
    *(uint8_t*)0x7fff001feec3 = t279;
    *(uint8_t*)0x7fff001feec2 = t280;
    *(uint8_t*)0x7fff001feec1 = t281;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t282;
    *(uint8_t*)0x7fff001feee6 = t283;
    *(uint8_t*)0x7fff001feee5 = t284;
    *(uint8_t*)0x7fff001feee4 = t285;
    *(uint8_t*)0x7fff001feee3 = t286;
    *(uint8_t*)0x7fff001feee2 = t287;
    *(uint8_t*)0x7fff001feee1 = t288;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t289;
    *(uint8_t*)0x7fff001feefe = t290;
    *(uint8_t*)0x7fff001feefd = t291;
    *(uint8_t*)0x7fff001feefc = t292;
    *(uint8_t*)0x7fff001feefb = t293;
    *(uint8_t*)0x7fff001feefa = t294;
    *(uint8_t*)0x7fff001feef9 = t295;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t296;
    *(uint8_t*)0x7fff001fef0e = t297;
    *(uint8_t*)0x7fff001fef0d = t298;
    *(uint8_t*)0x7fff001fef0c = t299;
    *(uint8_t*)0x7fff001fef0b = t300;
    *(uint8_t*)0x7fff001fef0a = t301;
    *(uint8_t*)0x7fff001fef09 = t302;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t303;
    *(uint8_t*)0x7fff001fef36 = t304;
    *(uint8_t*)0x7fff001fef35 = t305;
    *(uint8_t*)0x7fff001fef34 = t306;
    *(uint8_t*)0x7fff001fef33 = t307;
    *(uint8_t*)0x7fff001fef32 = t308;
    *(uint8_t*)0x7fff001fef31 = t309;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t310;
    *(uint8_t*)0x7fff001fef66 = t311;
    *(uint8_t*)0x7fff001fef65 = t312;
    *(uint8_t*)0x7fff001fef64 = t313;
    *(uint8_t*)0x7fff001fef63 = t314;
    *(uint8_t*)0x7fff001fef62 = t315;
    *(uint8_t*)0x7fff001fef61 = t316;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t317;
    *(uint8_t*)0x7fff001fef7e = t318;
    *(uint8_t*)0x7fff001fef7d = t319;
    *(uint8_t*)0x7fff001fef7c = t320;
    *(uint8_t*)0x7fff001fef7b = t321;
    *(uint8_t*)0x7fff001fef7a = t322;
    *(uint8_t*)0x7fff001fef79 = t323;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t324;
    *(uint8_t*)0x7fff001fefbe = t325;
    *(uint8_t*)0x7fff001fefbd = t326;
    *(uint8_t*)0x7fff001fefbc = t327;
    *(uint8_t*)0x7fff001fefbb = t328;
    *(uint8_t*)0x7fff001fefba = t329;
    *(uint8_t*)0x7fff001fefb9 = t330;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fe84d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18017b87c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18017b88d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1804ec509: push rbp
    *(uint8_t*)0x7fff001fee37 = t324;
    *(uint8_t*)0x7fff001fee36 = t325;
    *(uint8_t*)0x7fff001fee35 = t326;
    *(uint8_t*)0x7fff001fee34 = t327;
    *(uint8_t*)0x7fff001fee33 = t328;
    *(uint8_t*)0x7fff001fee32 = t329;
    *(uint8_t*)0x7fff001fee31 = t330;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1804ec53e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5a7d54ed55d034ce;

    // 0x1804ec54e: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2826;

    // 0x1804ec582: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2895;

    // 0x1804ec5a0: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v2925;

    // 0x1804ec5b4: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x37;
    *(uint8_t*)0x7fff001fecfe = 0xc0;
    *(uint8_t*)0x7fff001fecfd = 0x82;
    *(uint8_t*)0x7fff001fecfc = 0xc1;
    *(uint8_t*)0x7fff001fecfb = 0xdd;
    *(uint8_t*)0x7fff001fecfa = 0xe5;
    *(uint8_t*)0x7fff001fecf9 = 0x6e;
    *(uint64_t*)0x7fff001fecf8 = v2946;

    // 0x1804ec5d1: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2976;

    // 0x1804ec5ff: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3038;

    // 0x1804ec61d: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3068;

    // 0x1804ec64b: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3128;

    // 0x1804ec673: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2861;

    // 0x1804ec67d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3197;

    // 0x1804ec68c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t331;
    *(uint8_t*)0x7fff001fed9e = t332;
    *(uint8_t*)0x7fff001fed9d = t333;
    *(uint8_t*)0x7fff001fed9c = t334;
    *(uint8_t*)0x7fff001fed9b = t335;
    *(uint8_t*)0x7fff001fed9a = t336;
    *(uint8_t*)0x7fff001fed99 = t337;
    *(uint64_t*)0x7fff001fed98 = v3218;

    // 0x1804ec6a4: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t338;
    *(uint8_t*)0x7fff001fed1e = t339;
    *(uint8_t*)0x7fff001fed1d = t340;
    *(uint8_t*)0x7fff001fed1c = t341;
    *(uint8_t*)0x7fff001fed1b = t342;
    *(uint8_t*)0x7fff001fed1a = t343;
    *(uint8_t*)0x7fff001fed19 = t344;
    *(uint64_t*)0x7fff001fed18 = v3258;

    // 0x1804ec6b9: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t345;
    *(uint8_t*)0x7fff001fed6e = t346;
    *(uint8_t*)0x7fff001fed6d = t347;
    *(uint8_t*)0x7fff001fed6c = t348;
    *(uint8_t*)0x7fff001fed6b = t349;
    *(uint8_t*)0x7fff001fed6a = t350;
    *(uint8_t*)0x7fff001fed69 = t351;
    *(uint64_t*)0x7fff001fed68 = v3273;

    // 0x1804ec6cc: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf15882d7a48a3cf2;

    // 0x1804ec6d2: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3305;

    // 0x1804ec7ee: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v3630;

    // 0x1804ec7f5: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0xfd;
    *(uint8_t*)0x7fff001fed06 = 0xb1;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0xd9;
    *(uint8_t*)0x7fff001fed03 = 0x5e;
    *(uint8_t*)0x7fff001fed02 = 0xd9;
    *(uint8_t*)0x7fff001fed01 = 0x7a;
    *(uint64_t*)0x7fff001fed00 = v3645;

    // 0x1804ec852: cmp r12, rax
    *(bytes<0>*)<sym> = 0x33eed5398b9867a1;

    // 0x1804ec876: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0xcc;
    *(uint8_t*)0x7fff001fedf6 = 0x8a;
    *(uint8_t*)0x7fff001fedf5 = 0xcf;
    *(uint8_t*)0x7fff001fedf4 = 0x96;
    *(uint8_t*)0x7fff001fedf3 = 0x10;
    *(uint8_t*)0x7fff001fedf2 = 0x3c;
    *(uint8_t*)0x7fff001fedf1 = 0xa7;
    *(uint64_t*)0x7fff001fedf0 = v3375;

    // 0x1804ec891: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3846;

    // 0x1804ec927: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4023;

    // 0x1804ec96f: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v3713;

    // 0x1804ec979: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x27;
    *(uint8_t*)0x7fff001fed7e = 0xb3;
    *(uint8_t*)0x7fff001fed7d = 0x26;
    *(uint8_t*)0x7fff001fed7c = 0x59;
    *(uint8_t*)0x7fff001fed7b = 0xa7;
    *(uint8_t*)0x7fff001fed7a = 0xf7;
    *(uint8_t*)0x7fff001fed79 = 0x12;
    *(uint64_t*)0x7fff001fed78 = v4121;

    // 0x1804ec988: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = t352;
    *(uint8_t*)0x7fff001fed16 = t353;
    *(uint8_t*)0x7fff001fed15 = t354;
    *(uint8_t*)0x7fff001fed14 = t355;
    *(uint8_t*)0x7fff001fed13 = t356;
    *(uint8_t*)0x7fff001fed12 = t357;
    *(uint8_t*)0x7fff001fed11 = t358;
    *(uint64_t*)0x7fff001fed10 = v4136;

    // 0x1804ec993: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v4149;

    // 0x1804ec99b: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t359;
    *(uint8_t*)0x7fff001fedce = t360;
    *(uint8_t*)0x7fff001fedcd = t361;
    *(uint8_t*)0x7fff001fedcc = t362;
    *(uint8_t*)0x7fff001fedcb = t363;
    *(uint8_t*)0x7fff001fedca = t364;
    *(uint8_t*)0x7fff001fedc9 = t365;
    *(uint64_t*)0x7fff001fedc8 = v4162;

    // 0x1804ec9a6: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t366;
    *(uint8_t*)0x7fff001fedc6 = t367;
    *(uint8_t*)0x7fff001fedc5 = t368;
    *(uint8_t*)0x7fff001fedc4 = t369;
    *(uint8_t*)0x7fff001fedc3 = t370;
    *(uint8_t*)0x7fff001fedc2 = t371;
    *(uint8_t*)0x7fff001fedc1 = t372;
    *(uint64_t*)0x7fff001fedc0 = v4175;

    // 0x1804ec9b1: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = t373;
    *(uint8_t*)0x7fff001fed0e = t374;
    *(uint8_t*)0x7fff001fed0d = t375;
    *(uint8_t*)0x7fff001fed0c = t376;
    *(uint8_t*)0x7fff001fed0b = t377;
    *(uint8_t*)0x7fff001fed0a = t378;
    *(uint8_t*)0x7fff001fed09 = t379;
    *(uint64_t*)0x7fff001fed08 = v4188;

    // 0x1804ec9bf: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t380;
    *(uint8_t*)0x7fff001feda6 = t381;
    *(uint8_t*)0x7fff001feda5 = t382;
    *(uint8_t*)0x7fff001feda4 = t383;
    *(uint8_t*)0x7fff001feda3 = t384;
    *(uint8_t*)0x7fff001feda2 = t385;
    *(uint8_t*)0x7fff001feda1 = t386;
    *(uint64_t*)0x7fff001feda0 = v4201;

    // 0x1804ec9cd: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t387;
    *(uint8_t*)0x7fff001fed86 = t388;
    *(uint8_t*)0x7fff001fed85 = t389;
    *(uint8_t*)0x7fff001fed84 = t390;
    *(uint8_t*)0x7fff001fed83 = t391;
    *(uint8_t*)0x7fff001fed82 = t392;
    *(uint8_t*)0x7fff001fed81 = t393;
    *(uint64_t*)0x7fff001fed80 = v4214;

    // 0x1804ec9e9: mov qword ptr [rcx + r9], r12
    *(uint64_t*)0x7fff001fecf0 = v4231;

    // 0x1804eca06: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfee1fc6f3b74c02f;

    // 0x1804eca3b: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4334;

    // 0x1804eca49: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x19;
    *(uint8_t*)0x7fff001fedae = 0x57;
    *(uint8_t*)0x7fff001fedad = 0xff;
    *(uint8_t*)0x7fff001fedac = 0xd;
    *(uint8_t*)0x7fff001fedab = 0x73;
    *(uint8_t*)0x7fff001fedaa = 0x81;
    *(uint8_t*)0x7fff001feda9 = 0x7d;
    *(uint64_t*)0x7fff001feda8 = v4363;

    // 0x1804eca7b: cmp r12, rax
    *(bytes<0>*)<sym> = 0x320a51cbbe860060;

    // 0x1804eca94: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fecf0 = v4433;

    // 0x1804ecac2: mov ecx, edx
    *(bytes<0>*)<sym> = t394;

    // 0x1804ecb0d: mov ecx, edx
    *(bytes<0>*)<sym> = t395;

    // 0x1804ecb4c: mov ecx, edx
    *(bytes<0>*)<sym> = t396;

    // 0x1804ecb7b: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v4526;

    // 0x1804ecb85: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4715;

    // 0x1804ecba0: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t397;
    *(uint8_t*)0x7fff001fede6 = t398;
    *(uint8_t*)0x7fff001fede5 = t399;
    *(uint8_t*)0x7fff001fede4 = t400;
    *(uint8_t*)0x7fff001fede3 = t401;
    *(uint8_t*)0x7fff001fede2 = t402;
    *(uint8_t*)0x7fff001fede1 = t403;
    *(uint64_t*)0x7fff001fede0 = v4134;

    // 0x1804ecbba: mov ecx, edx
    *(bytes<0>*)<sym> = t404;

    // 0x1804ecbd4: mov qword ptr [rcx + r15], rdx
    *(uint8_t*)0x7fff001fecf7 = t405;
    *(uint8_t*)0x7fff001fecf6 = t406;
    *(uint8_t*)0x7fff001fecf5 = t407;
    *(uint8_t*)0x7fff001fecf4 = t408;
    *(uint8_t*)0x7fff001fecf3 = t409;
    *(uint8_t*)0x7fff001fecf2 = t410;
    *(uint8_t*)0x7fff001fecf1 = t411;
    *(uint64_t*)0x7fff001fecf0 = v4799;

    // 0x1804ecbf2: cmp r14, rcx
    *(bytes<0>*)<sym> = t412;

    // 0x1804ecc19: mov ecx, edx
    *(bytes<0>*)<sym> = t413;

    // 0x1804ecc1e: movzx eax, bl
    *(bytes<0>*)<sym> = t414;
    *(bytes<0>*)<sym> = t415;

    // 0x1804ecc21: and r12d, eax
    *(bytes<0>*)<sym> = t416;

    // 0x1804ecc24: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t417;
    *(uint8_t*)0x7fff001fee06 = t418;
    *(uint8_t*)0x7fff001fee05 = t419;
    *(uint8_t*)0x7fff001fee04 = t420;
    *(uint8_t*)0x7fff001fee03 = t421;
    *(uint8_t*)0x7fff001fee02 = t422;
    *(uint8_t*)0x7fff001fee01 = t423;
    *(uint64_t*)0x7fff001fee00 = v4906;

    // 0x1804ecc79: mov ecx, edx
    *(bytes<0>*)<sym> = t424;

    // 0x1804eccab: mov ecx, edx
    *(bytes<0>*)<sym> = t425;

    // 0x1804ecced: mov ecx, edx
    *(bytes<0>*)<sym> = t426;

    // 0x1804ecd31: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5230;

    // 0x1804ecd69: mov ecx, edx
    *(bytes<0>*)<sym> = t427;

    // 0x1804ecd82: cmp r13, rcx
    *(bytes<0>*)<sym> = t428;

    // 0x1804ecdb9: mov ecx, edx
    *(bytes<0>*)<sym> = t429;

    // 0x1804ecdfb: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5351;

    // 0x1804ece09: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t430;
    *(uint8_t*)0x7fff001fed26 = t431;
    *(uint8_t*)0x7fff001fed25 = t432;
    *(uint8_t*)0x7fff001fed24 = t433;
    *(uint8_t*)0x7fff001fed23 = t434;
    *(uint8_t*)0x7fff001fed22 = t435;
    *(uint8_t*)0x7fff001fed21 = t436;
    *(uint64_t*)0x7fff001fed20 = v5501;

    // 0x1804ece30: mov r15d, ecx
    *(bytes<0>*)<sym> = t437;

    // 0x1804ece70: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5603;

    // 0x1804ece82: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t438;
    *(uint8_t*)0x7fff001fede6 = t439;
    *(uint8_t*)0x7fff001fede5 = t440;
    *(uint8_t*)0x7fff001fede4 = t441;
    *(uint8_t*)0x7fff001fede3 = t421;
    *(uint8_t*)0x7fff001fede2 = t422;
    *(uint8_t*)0x7fff001fede1 = t423;
    *(uint64_t*)0x7fff001fede0 = v5641;

    // 0x1804ece8d: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t442;
    *(uint8_t*)0x7fff001fee2e = t443;
    *(uint8_t*)0x7fff001fee2d = t444;
    *(uint8_t*)0x7fff001fee2c = t445;
    *(uint8_t*)0x7fff001fee2b = t421;
    *(uint8_t*)0x7fff001fee2a = t422;
    *(uint8_t*)0x7fff001fee29 = t423;
    *(uint64_t*)0x7fff001fee28 = v5661;

    // 0x1804ecea8: mov edx, edi
    *(bytes<0>*)<sym> = t446;

    // 0x1804eceaa: and edx, 0x5f4a5e
    *(bytes<0>*)<sym> = t447;

    // 0x1804eceb6: lea ecx, [rcx + rdx*2]
    *(bytes<0>*)<sym> = t448;

    // 0x1804ecebd: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t449;
    *(uint8_t*)0x7fff001fedd6 = t450;
    *(uint8_t*)0x7fff001fedd5 = t451;
    *(uint8_t*)0x7fff001fedd4 = t452;
    *(uint8_t*)0x7fff001fedd3 = t453;
    *(uint8_t*)0x7fff001fedd2 = t454;
    *(uint8_t*)0x7fff001fedd1 = t455;
    *(uint64_t*)0x7fff001fedd0 = v5727;

    // 0x1804ecec1: lea ebx, [rdi - 0x20b5a2]
    *(bytes<0>*)<sym> = t456;

    // 0x1804ececc: and ebx, edx
    *(bytes<0>*)<sym> = t457;

    // 0x1804ecece: neg ecx
    *(bytes<0>*)<sym> = t458;

    // 0x1804eced0: add ecx, edi
    *(bytes<0>*)<sym> = t459;

    // 0x1804eced2: add ecx, 0xffdf4a5e
    *(bytes<0>*)<sym> = t460;

    // 0x1804eced8: and ecx, edx
    *(bytes<0>*)<sym> = t461;

    // 0x1804eceeb: and esi, 0xff984f67
    *(bytes<0>*)<sym> = t462;

    // 0x1804ecef4: cmp ebx, 0xdf4a5e
    *(bytes<0>*)<sym> = t463;

    // 0x1804ecf00: cmp ecx, ebx
    *(bytes<0>*)<sym> = t464;

    // 0x1804ecf06: lea r10d, [r8 + r9]
    *(bytes<0>*)<sym> = t465;

    // 0x1804ecf0a: add r10d, 0xffcc27b3
    *(bytes<0>*)<sym> = t466;

    // 0x1804ecf14: and ebx, edx
    *(bytes<0>*)<sym> = t467;

    // 0x1804ecf16: sub r10d, esi
    *(bytes<0>*)<sym> = t468;

    // 0x1804ecf19: sub r10d, edi
    *(bytes<0>*)<sym> = t469;

    // 0x1804ecf1c: and edx, r10d
    *(bytes<0>*)<sym> = t470;

    // 0x1804ecf26: lea r11d, [r8 + r9]
    *(bytes<0>*)<sym> = t465;

    // 0x1804ecf38: and r10d, 0x18c9f
    *(bytes<0>*)<sym> = t471;

    // 0x1804ecf42: test r11d, 0xffffff
    *(bytes<0>*)<sym> = t472;

    // 0x1804ecf4d: and r14d, r8d
    *(bytes<0>*)<sym> = t473;

    // 0x1804ecf53: cmp ebx, 0xcc27b3
    *(bytes<0>*)<sym> = t474;

    // 0x1804ecf5d: or r8d, r14d
    *(bytes<0>*)<sym> = t475;

    // 0x1804ecf63: cmp edx, ebx
    *(bytes<0>*)<sym> = t476;

    // 0x1804ecf6c: mov qword ptr [rdx], r12
    *(uint8_t*)0x7fff001fee47 = t477;
    *(uint8_t*)0x7fff001fee46 = t478;
    *(uint8_t*)0x7fff001fee45 = t479;
    *(uint8_t*)0x7fff001fee44 = t480;
    *(uint8_t*)0x7fff001fee43 = t481;
    *(uint8_t*)0x7fff001fee42 = t482;
    *(uint8_t*)0x7fff001fee41 = t483;
    *(uint64_t*)0x7fff001fee40 = v5509;

    // 0x1804ecf6f: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t484;
    *(uint8_t*)0x7fff001fee4e = t485;
    *(uint8_t*)0x7fff001fee4d = t486;
    *(uint8_t*)0x7fff001fee4c = t487;
    *(uint8_t*)0x7fff001fee4b = t488;
    *(uint8_t*)0x7fff001fee4a = t489;
    *(uint8_t*)0x7fff001fee49 = t490;
    *(uint64_t*)0x7fff001fee48 = v5690;

    // 0x1804ecf77: add esi, edi
    *(bytes<0>*)<sym> = t491;

    // 0x1804ecf79: neg esi
    *(bytes<0>*)<sym> = t492;

    // 0x1804ecf7d: test esi, 0xffffff
    *(bytes<0>*)<sym> = t493;

    // 0x1804ecf86: and eax, edi
    *(bytes<0>*)<sym> = t494;

    // 0x1804ecf88: or eax, r11d
    *(bytes<0>*)<sym> = t495;

    // 0x1804ecf8b: add eax, r10d
    *(bytes<0>*)<sym> = t496;

    // 0x1804ecf8e: add r8d, r9d
    *(bytes<0>*)<sym> = t497;

    // 0x1804ecf91: sub r8d, eax
    *(bytes<0>*)<sym> = t498;

    // 0x1804ecfa1: add r8d, 0xffffc64f
    *(bytes<0>*)<sym> = t499;

    // 0x1804ecfaf: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t500;
    *(uint8_t*)0x7fff001fed36 = t501;
    *(uint8_t*)0x7fff001fed35 = t502;
    *(uint8_t*)0x7fff001fed34 = t503;
    *(uint8_t*)0x7fff001fed33 = t504;
    *(uint8_t*)0x7fff001fed32 = t505;
    *(uint8_t*)0x7fff001fed31 = t506;
    *(uint64_t*)0x7fff001fed30 = v6139;

    // 0x1804ecfc3: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x4c;
    *(uint8_t*)0x7fff001fed2e = 0x63;
    *(uint8_t*)0x7fff001fed2d = 0x3e;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x3;
    *(uint8_t*)0x7fff001fed2a = 0xc4;
    *(uint8_t*)0x7fff001fed29 = 0xc4;
    *(uint64_t*)0x7fff001fed28 = v6159;

    // 0x1804ed00e: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = t507;
    *(uint8_t*)0x7fff001fed56 = t508;
    *(uint8_t*)0x7fff001fed55 = t509;
    *(uint8_t*)0x7fff001fed54 = t510;
    *(uint8_t*)0x7fff001fed53 = t511;
    *(uint8_t*)0x7fff001fed52 = t512;
    *(uint8_t*)0x7fff001fed51 = t513;
    *(uint64_t*)0x7fff001fed50 = v6224;

    // 0x1804ed03a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t514;
    *(uint8_t*)0x7fff001fedb6 = t515;
    *(uint8_t*)0x7fff001fedb5 = t516;
    *(uint8_t*)0x7fff001fedb4 = t517;
    *(uint8_t*)0x7fff001fedb3 = t518;
    *(uint8_t*)0x7fff001fedb2 = t519;
    *(uint8_t*)0x7fff001fedb1 = t520;
    *(uint64_t*)0x7fff001fedb0 = v6270;

    // 0x1804ed04c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6293;

    // 0x1804ed075: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t521;
    *(uint8_t*)0x7fff001fed3e = t522;
    *(uint8_t*)0x7fff001fed3d = t523;
    *(uint8_t*)0x7fff001fed3c = t524;
    *(uint8_t*)0x7fff001fed3b = t525;
    *(uint8_t*)0x7fff001fed3a = t526;
    *(uint8_t*)0x7fff001fed39 = t527;
    *(uint64_t*)0x7fff001fed38 = v6308;

    // 0x1804ed090: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t528;
    *(uint8_t*)0x7fff001fed46 = t529;
    *(uint8_t*)0x7fff001fed45 = t530;
    *(uint8_t*)0x7fff001fed44 = t531;
    *(uint8_t*)0x7fff001fed43 = t532;
    *(uint8_t*)0x7fff001fed42 = t533;
    *(uint8_t*)0x7fff001fed41 = t534;
    *(uint64_t*)0x7fff001fed40 = v6380;

    // 0x1804ed0b8: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t535;
    *(uint8_t*)0x7fff001fed66 = t536;
    *(uint8_t*)0x7fff001fed65 = t537;
    *(uint8_t*)0x7fff001fed64 = t538;
    *(uint8_t*)0x7fff001fed63 = t539;
    *(uint8_t*)0x7fff001fed62 = t540;
    *(uint8_t*)0x7fff001fed61 = t541;
    *(uint64_t*)0x7fff001fed60 = v6429;

    // 0x1804ed0cd: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t542;
    *(uint8_t*)0x7fff001fed5e = t543;
    *(uint8_t*)0x7fff001fed5d = t544;
    *(uint8_t*)0x7fff001fed5c = t545;
    *(uint8_t*)0x7fff001fed5b = t546;
    *(uint8_t*)0x7fff001fed5a = t547;
    *(uint8_t*)0x7fff001fed59 = t548;
    *(uint64_t*)0x7fff001fed58 = v6462;

    // 0x1804ed0f7: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x3;
    *(uint8_t*)0x7fff001fedbe = 0xb8;
    *(uint8_t*)0x7fff001fedbd = 0x72;
    *(uint8_t*)0x7fff001fedbc = 0x84;
    *(uint8_t*)0x7fff001fedbb = 0xae;
    *(uint8_t*)0x7fff001fedba = 0x4f;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v6497;

    // 0x1804ed10f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x1d;
    *(uint8_t*)0x7fff001fedce = 0x32;
    *(uint8_t*)0x7fff001fedcd = 0x38;
    *(uint8_t*)0x7fff001fedcc = 0x10;
    *(uint8_t*)0x7fff001fedcb = 0x79;
    *(uint8_t*)0x7fff001fedca = 0xcb;
    *(uint8_t*)0x7fff001fedc9 = 0xdb;
    *(uint64_t*)0x7fff001fedc8 = v6530;

    // 0x1804ed12b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t549;
    *(uint8_t*)0x7fff001fed4e = t550;
    *(uint8_t*)0x7fff001fed4d = t551;
    *(uint8_t*)0x7fff001fed4c = t552;
    *(uint8_t*)0x7fff001fed4b = t553;
    *(uint8_t*)0x7fff001fed4a = t554;
    *(uint8_t*)0x7fff001fed49 = t555;
    *(uint64_t*)0x7fff001fed48 = v6565;

    // 0x1804ed156: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t556;
    *(uint8_t*)0x7fff001fed9e = t557;
    *(uint8_t*)0x7fff001fed9d = t558;
    *(uint8_t*)0x7fff001fed9c = t559;
    *(uint8_t*)0x7fff001fed9b = t560;
    *(uint8_t*)0x7fff001fed9a = t561;
    *(uint8_t*)0x7fff001fed99 = t562;
    *(uint64_t*)0x7fff001fed98 = v6631;

    // 0x1804ed185: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t563;
    *(uint8_t*)0x7fff001fedfe = t564;
    *(uint8_t*)0x7fff001fedfd = t565;
    *(uint8_t*)0x7fff001fedfc = t566;
    *(uint8_t*)0x7fff001fedfb = t567;
    *(uint8_t*)0x7fff001fedfa = t568;
    *(uint8_t*)0x7fff001fedf9 = t569;
    *(uint64_t*)0x7fff001fedf8 = v6662;

    // 0x1804ed19e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t570;
    *(uint8_t*)0x7fff001fedee = t571;
    *(uint8_t*)0x7fff001feded = t572;
    *(uint8_t*)0x7fff001fedec = t573;
    *(uint8_t*)0x7fff001fedeb = t574;
    *(uint8_t*)0x7fff001fedea = t575;
    *(uint8_t*)0x7fff001fede9 = t576;
    *(uint64_t*)0x7fff001fede8 = v6705;

    // 0x1804ed1c4: mov qword ptr [r15 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t577;
    *(uint8_t*)0x7fff001fee7e = t578;
    *(uint8_t*)0x7fff001fee7d = t579;
    *(uint8_t*)0x7fff001fee7c = t580;
    *(uint8_t*)0x7fff001fee7b = t581;
    *(uint8_t*)0x7fff001fee7a = t582;
    *(uint8_t*)0x7fff001fee79 = t583;
    *(uint64_t*)0x7fff001fee78 = v6743;

    // 0x1804ed218: mov qword ptr [r15 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t584;
    *(uint8_t*)0x7fff001feebe = t585;
    *(uint8_t*)0x7fff001feebd = t586;
    *(uint8_t*)0x7fff001feebc = t587;
    *(uint8_t*)0x7fff001feebb = t588;
    *(uint8_t*)0x7fff001feeba = t589;
    *(uint8_t*)0x7fff001feeb9 = t590;
    *(uint64_t*)0x7fff001feeb8 = v6846;

    // 0x1804ed245: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t591;
    *(uint8_t*)0x7fff001feec6 = t592;
    *(uint8_t*)0x7fff001feec5 = t593;
    *(uint8_t*)0x7fff001feec4 = t594;
    *(uint8_t*)0x7fff001feec3 = t595;
    *(uint8_t*)0x7fff001feec2 = t596;
    *(uint8_t*)0x7fff001feec1 = t597;
    *(uint64_t*)0x7fff001feec0 = v6915;

    // 0x1804ed25d: mov qword ptr [r15 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t598;
    *(uint8_t*)0x7fff001feee6 = t599;
    *(uint8_t*)0x7fff001feee5 = t600;
    *(uint8_t*)0x7fff001feee4 = t601;
    *(uint8_t*)0x7fff001feee3 = t602;
    *(uint8_t*)0x7fff001feee2 = t603;
    *(uint8_t*)0x7fff001feee1 = t604;
    *(uint64_t*)0x7fff001feee0 = v6948;

    // 0x1804ed2f7: mov qword ptr [r15 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t605;
    *(uint8_t*)0x7fff001fef0e = t606;
    *(uint8_t*)0x7fff001fef0d = t607;
    *(uint8_t*)0x7fff001fef0c = t608;
    *(uint8_t*)0x7fff001fef0b = t609;
    *(uint8_t*)0x7fff001fef0a = t610;
    *(uint8_t*)0x7fff001fef09 = t611;
    *(uint64_t*)0x7fff001fef08 = v7112;

    // 0x1804ed308: mov qword ptr [r15 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t612;
    *(uint8_t*)0x7fff001fef66 = t613;
    *(uint8_t*)0x7fff001fef65 = t614;
    *(uint8_t*)0x7fff001fef64 = t615;
    *(uint8_t*)0x7fff001fef63 = t616;
    *(uint8_t*)0x7fff001fef62 = t617;
    *(uint8_t*)0x7fff001fef61 = t618;
    *(uint64_t*)0x7fff001fef60 = v7143;

    // 0x1804ed316: mov qword ptr [r15 + 0x138], rbx
    *(uint8_t*)0x7fff001fef7f = t619;
    *(uint8_t*)0x7fff001fef7e = t620;
    *(uint8_t*)0x7fff001fef7d = t621;
    *(uint8_t*)0x7fff001fef7c = t622;
    *(uint8_t*)0x7fff001fef7b = t623;
    *(uint8_t*)0x7fff001fef7a = t624;
    *(uint8_t*)0x7fff001fef79 = t625;
    *(uint64_t*)0x7fff001fef78 = v7170;

    // 0x1804ed349: mov qword ptr [r15 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t626;
    *(uint8_t*)0x7fff001fefbe = t627;
    *(uint8_t*)0x7fff001fefbd = t628;
    *(uint8_t*)0x7fff001fefbc = t629;
    *(uint8_t*)0x7fff001fefbb = t630;
    *(uint8_t*)0x7fff001fefba = t631;
    *(uint8_t*)0x7fff001fefb9 = t632;
    *(uint64_t*)0x7fff001fefb8 = v7222;

    // 0x1804ed39e: mov qword ptr [r15 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7303;

    // 0x1804ed3af: mov qword ptr [r15 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7322;

    // 0x1804ed3dc: mov qword ptr [r15 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v7359;

    // 0x1803d43e9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x43;
    *(uint64_t*)0x7fff001fee38 = 0x1803d43ee;

    // 0x1803d43f6: call 0x1801987eb
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x43;
    *(uint64_t*)0x7fff001feff8 = 0x1803d43fb;

    // 0x1801987eb: push r15
    *(uint8_t*)0x7fff001feff7 = t633;
    *(uint8_t*)0x7fff001feff6 = t634;
    *(uint8_t*)0x7fff001feff5 = t635;
    *(uint8_t*)0x7fff001feff4 = t636;
    *(uint8_t*)0x7fff001feff3 = t637;
    *(uint8_t*)0x7fff001feff2 = t638;
    *(uint8_t*)0x7fff001feff1 = t639;
    *(uint64_t*)0x7fff001feff0 = v7484;

    // 0x1801987ed: push r14
    *(uint8_t*)0x7fff001fefef = t640;
    *(uint8_t*)0x7fff001fefee = t641;
    *(uint8_t*)0x7fff001fefed = t642;
    *(uint8_t*)0x7fff001fefec = t643;
    *(uint8_t*)0x7fff001fefeb = t644;
    *(uint8_t*)0x7fff001fefea = t645;
    *(uint8_t*)0x7fff001fefe9 = t646;
    *(uint64_t*)0x7fff001fefe8 = v7488;

    // 0x1801987ef: push rsi
    *(uint8_t*)0x7fff001fefe7 = t647;
    *(uint8_t*)0x7fff001fefe6 = t648;
    *(uint8_t*)0x7fff001fefe5 = t649;
    *(uint8_t*)0x7fff001fefe4 = t650;
    *(uint8_t*)0x7fff001fefe3 = t651;
    *(uint8_t*)0x7fff001fefe2 = t652;
    *(uint8_t*)0x7fff001fefe1 = t653;
    *(uint64_t*)0x7fff001fefe0 = v7504;

    // 0x1801987f0: push rdi
    *(uint8_t*)0x7fff001fefdf = t654;
    *(uint8_t*)0x7fff001fefde = t655;
    *(uint8_t*)0x7fff001fefdd = t656;
    *(uint8_t*)0x7fff001fefdc = t657;
    *(uint8_t*)0x7fff001fefdb = t658;
    *(uint8_t*)0x7fff001fefda = t659;
    *(uint8_t*)0x7fff001fefd9 = t660;
    *(uint64_t*)0x7fff001fefd8 = v7462;

    // 0x1801987f1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t661;
    *(uint8_t*)0x7fff001fefd6 = t662;
    *(uint8_t*)0x7fff001fefd5 = t663;
    *(uint8_t*)0x7fff001fefd4 = t664;
    *(uint8_t*)0x7fff001fefd3 = t665;
    *(uint8_t*)0x7fff001fefd2 = t666;
    *(uint8_t*)0x7fff001fefd1 = t667;
    *(uint64_t*)0x7fff001fefd0 = v7496;

    // 0x1801988b2: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x88;
    *(uint64_t*)0x7fff001fefa8 = 0x1801988b5;

    // 0x89c42310d31970e9: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t668;
    *(uint8_t*)0x36c0c486711b3e8 = t668;

    // 0x89c42310d31970eb: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t669;
    *(uint8_t*)0x36c0c486711b3e8 = t669;

    // 0x89c42310d31970ed: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t670;
    *(uint8_t*)0x36c0c486711b3e8 = t670;

    // 0x89c42310d31970ef: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t671;
    *(uint8_t*)0x36c0c486711b3e8 = t671;

    // 0x89c42310d31970f1: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t672;
    *(uint8_t*)0x36c0c486711b3e8 = t672;

    // 0x89c42310d31970f3: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t673;
    *(uint8_t*)0x36c0c486711b3e8 = t673;

    // 0x89c42310d31970f5: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t674;
    *(uint8_t*)0x36c0c486711b3e8 = t674;

    // 0x89c42310d31970f7: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t675;
    *(uint8_t*)0x36c0c486711b3e8 = t675;

    // 0x89c42310d31970f9: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t676;
    *(uint8_t*)0x36c0c486711b3e8 = t676;

    // 0x89c42310d31970fb: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t677;
    *(uint8_t*)0x36c0c486711b3e8 = t677;

    // 0x89c42310d31970fd: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t678;
    *(uint8_t*)0x36c0c486711b3e8 = t678;

    // 0x89c42310d31970ff: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t679;
    *(uint8_t*)0x36c0c486711b3e8 = t679;

    // 0x89c42310d3197101: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t680;
    *(uint8_t*)0x36c0c486711b3e8 = t680;

    // 0x89c42310d3197103: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t681;
    *(uint8_t*)0x36c0c486711b3e8 = t681;

    // 0x89c42310d3197105: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t682;
    *(uint8_t*)0x36c0c486711b3e8 = t682;

    // 0x89c42310d3197107: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t683;
    *(uint8_t*)0x36c0c486711b3e8 = t683;

    // 0x89c42310d3197109: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t684;
    *(uint8_t*)0x36c0c486711b3e8 = t684;

    // 0x89c42310d319710b: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t685;
    *(uint8_t*)0x36c0c486711b3e8 = t685;

    // 0x89c42310d319710d: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t686;
    *(uint8_t*)0x36c0c486711b3e8 = t686;

    // 0x89c42310d319710f: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t687;
    *(uint8_t*)0x36c0c486711b3e8 = t687;

    // 0x89c42310d3197111: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t688;
    *(uint8_t*)0x36c0c486711b3e8 = t688;

    // 0x89c42310d3197113: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t689;
    *(uint8_t*)0x36c0c486711b3e8 = t689;

    // 0x89c42310d3197115: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t690;
    *(uint8_t*)0x36c0c486711b3e8 = t690;

    // 0x89c42310d3197117: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t691;
    *(uint8_t*)0x36c0c486711b3e8 = t691;

    // 0x89c42310d3197119: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t692;
    *(uint8_t*)0x36c0c486711b3e8 = t692;

    // 0x89c42310d319711b: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t693;
    *(uint8_t*)0x36c0c486711b3e8 = t693;

    // 0x89c42310d319711d: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t694;
    *(uint8_t*)0x36c0c486711b3e8 = t694;

    // 0x89c42310d319711f: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t695;
    *(uint8_t*)0x36c0c486711b3e8 = t695;

    // 0x89c42310d3197121: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t696;
    *(uint8_t*)0x36c0c486711b3e8 = t696;

    // 0x89c42310d3197123: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t697;
    *(uint8_t*)0x36c0c486711b3e8 = t697;

    // 0x89c42310d3197125: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t698;
    *(uint8_t*)0x36c0c486711b3e8 = t698;

    // 0x89c42310d3197127: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t699;
    *(uint8_t*)0x36c0c486711b3e8 = t699;

    // 0x89c42310d3197129: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t700;
    *(uint8_t*)0x36c0c486711b3e8 = t700;

    // 0x89c42310d319712b: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t701;
    *(uint8_t*)0x36c0c486711b3e8 = t701;

    // 0x89c42310d319712d: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t702;
    *(uint8_t*)0x36c0c486711b3e8 = t702;

    // 0x89c42310d319712f: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t703;
    *(uint8_t*)0x36c0c486711b3e8 = t703;

    // 0x89c42310d3197131: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t704;
    *(uint8_t*)0x36c0c486711b3e8 = t704;

    // 0x89c42310d3197133: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t705;
    *(uint8_t*)0x36c0c486711b3e8 = t705;

    // 0x89c42310d3197135: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t706;
    *(uint8_t*)0x36c0c486711b3e8 = t706;

    // 0x89c42310d3197137: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t707;
    *(uint8_t*)0x36c0c486711b3e8 = t707;

    // 0x89c42310d3197139: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t708;
    *(uint8_t*)0x36c0c486711b3e8 = t708;

    // 0x89c42310d319713b: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t709;
    *(uint8_t*)0x36c0c486711b3e8 = t709;

    // 0x89c42310d319713d: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t710;
    *(uint8_t*)0x36c0c486711b3e8 = t710;
```
