# Devirtualized pseudocode — chain bdll_1803c4fea

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c4fea` |
| seed | `0xda19c6fda7dc453c` |
| insns_emulated | `4000` |
| expected_insns | `965` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1814f5d65` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3487 |
| raw mem_writes | 4371 |
| stmts after lifting | 7858 |
| constant-only writes before fold | 5370 |
| constant-only writes after fold  | 5370 |
| byte-stores coalesced | 480 |
| stmts killed by DCE | 4470 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x73b1d1d9ccbb1c6b
   rcx = 0x1
   rdx = 0x1
   r12 = 0x70dab4c59d78a9c3
   r13 = 0xddfaf0bcf3282cd4
   rsp = 0x7fff001fecf0
   rip = 0x1814f5d6f
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2055), 0x0)
    t2 = (v3820 ^ v3816)
    t3 = (v3822 * v3816)
    t4 = (v3833 >> 0x3c)
    t5 = (v3842 >> 0x20)
    t6 = (v3844 >> (zext<64>(extract<7:0>(v3835)) & 0x3f))
    t7 = (v3851 ^ v3829)
    t8 = (v3867 ^ v3865)
    t9 = (v3871 * v3865)
   t10 = (v3882 >> 0x3c)
   t11 = (v3891 >> 0x20)
   t12 = (v3893 >> (zext<64>(extract<7:0>(v3884)) & 0x3f))
   t13 = (v3858 * v3816)
   t14 = (v3900 ^ v3878)
   t15 = (v3911 * v3865)
   t16 = (v3926 ^ v3924)
   t17 = (v3928 * v3924)
   t18 = (v3939 >> 0x3c)
   t19 = (v3948 >> 0x20)
   t20 = (v3950 >> (zext<64>(extract<7:0>(v3941)) & 0x3f))
   t21 = (v3957 ^ v3935)
   t22 = (v3964 * v3924)
   t23 = (v3971 ^ v3907)
   t24 = (v3982 ^ v3975)
   t25 = (v3993 ^ v3991)
   t26 = (v3995 * v3991)
   t27 = (v4006 >> 0x3c)
   t28 = (v4015 >> 0x20)
   t29 = (v4017 >> (zext<64>(extract<7:0>(v4008)) & 0x3f))
   t30 = (v4024 ^ v4002)
   t31 = (v4031 * v3991)
   t32 = (v4038 ^ v3907)
   t33 = (v4049 ^ v4042)
   t34 = (v3922 ^ v3907)
   t35 = (v4136 + v4118)
   t36 = (v4051 | v3984)
   t37 = concat(0x0, ((v4158 == 1) ? 0x1 : 0x0))
   t38 = (v4164 ^ v4162)
   t39 = (v4166 * v4162)
   t40 = (v4177 >> 0x3c)
   t41 = (v4186 >> 0x20)
   t42 = (v4188 >> (zext<64>(extract<7:0>(v4179)) & 0x3f))
   t43 = (v4195 ^ v4173)
   t44 = (v4202 * v4162)
   t45 = (v4209 ^ v3907)
   t46 = concat(0x0, ((v4235 == 1) ? 0x1 : 0x0))
   t47 = (v4243 ^ v4241)
   t48 = (v4245 * v4241)
   t49 = (v4256 >> 0x3c)
   t50 = (v4265 >> 0x20)
   t51 = (v4267 >> (zext<64>(extract<7:0>(v4258)) & 0x3f))
   t52 = zext<?>(v4281)
   t53 = (v4274 ^ v4252)
   t54 = (v4300 * v4241)
   t55 = (v4313 ^ v4311)
   t56 = (v4315 * v4311)
   t57 = (v4326 >> 0x3c)
   t58 = (v4335 >> 0x20)
   t59 = (v4337 >> (zext<64>(extract<7:0>(v4328)) & 0x3f))
   t60 = (v4344 ^ v4322)
   t61 = (v4351 * v4311)
   t62 = (v4138 * v4282)
   t63 = (v4403 - v4362)
   t64 = (v4405 + 0x42b0e)
   t65 = (v4307 ^ v4358)
   t66 = (v4432 ^ v4425)
   t67 = (v4447 ^ v4445)
   t68 = (v4449 * v4445)
   t69 = (v4460 >> 0x3c)
   t70 = (v4469 >> 0x20)
   t71 = (v4471 >> (zext<64>(extract<7:0>(v4462)) & 0x3f))
   t72 = (v4478 ^ v4456)
   t73 = (v4485 * v4445)
   t74 = (v4492 ^ v4358)
   t75 = (v4503 ^ v4496)
   t76 = (v4505 | v4434)
   t77 = (v3416 ^ v4523)
   t78 = (v4525 * v4523)
   t79 = (v4536 >> 0x3c)
   t80 = (v4545 >> 0x20)
   t81 = (v4547 >> (zext<64>(extract<7:0>(v4538)) & 0x3f))
   t82 = (v4554 ^ v4532)
   t83 = (v4561 * v4523)
   t84 = (v4568 ^ v4358)
   t85 = (v4579 ^ v4572)
   t86 = (v4581 | v4516)
   t87 = concat(0x0, ((v4604 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4648)
   t89 = (v4685 - v4692)
   t90 = (v4708 + v4700)
   t91 = (v4734 ^ v4730)
   t92 = (v4736 * v4730)
   t93 = (v4747 >> 0x3c)
   t94 = (v4756 >> 0x20)
   t95 = (v4758 >> (zext<64>(extract<7:0>(v4749)) & 0x3f))
   t96 = (v4765 ^ v4743)
   t97 = (v4781 ^ v4779)
   t98 = (v4783 * v4779)
   t99 = (v4794 >> 0x3c)
  t100 = (v4803 >> 0x20)
  t101 = (v4805 >> (zext<64>(extract<7:0>(v4796)) & 0x3f))
  t102 = (v4772 * v4730)
  t103 = (v4812 ^ v4790)
  t104 = (v4823 * v4779)
  t105 = (v4830 ^ v4819)
  t106 = (v4843 ^ v4841)
  t107 = (v4845 * v4841)
  t108 = (v4856 >> 0x3c)
  t109 = (v4865 >> 0x20)
  t110 = (v4867 >> (zext<64>(extract<7:0>(v4858)) & 0x3f))
  t111 = (v4881 ^ v4834)
  t112 = (v4874 ^ v4852)
  t113 = (v4903 * v4841)
  t114 = (v4910 ^ v4819)
  t115 = (v4921 ^ v4914)
  t116 = concat(extract<63:8>(v4358), 0x0)
  t117 = zext<?>(v4943)
  t118 = concat(extract<63:8>(v4944), 0x0)
  t119 = (v4964 - v4722)
  t120 = (v4991 | v4923)
  t121 = concat(extract<63:8>(v4923), ((v4998 == 1) ? 0x1 : 0x0))
  t122 = (v5004 ^ v5002)
  t123 = (v5008 * v5002)
  t124 = (v5019 >> 0x3c)
  t125 = (v5028 >> 0x20)
  t126 = (v5030 >> (zext<64>(extract<7:0>(v5021)) & 0x3f))
  t127 = (v5037 ^ v5015)
  t128 = (v5044 * v5002)
  t129 = concat(extract<63:8>(v4923), 0x0)
  t130 = (v5051 ^ v4819)
  t131 = (v5069 ^ v5062)
  t132 = concat(0x0, ((v5076 == 1) ? 0x1 : 0x0))
  t133 = (v5117 ^ v5115)
  t134 = (v5119 * v5115)
  t135 = (v5130 >> 0x3c)
  t136 = (v5139 >> 0x20)
  t137 = (v5141 >> (zext<64>(extract<7:0>(v5132)) & 0x3f))
  t138 = (v5148 ^ v5126)
  t139 = (v5155 * v5115)
  t140 = (v5162 ^ v4819)
  t141 = (v5184 - v4722)
  t142 = (v5202 + v5194)
  t143 = (v5343 - v5335)
  t144 = concat(extract<63:8>(v4496), 0x0)
  t145 = zext<?>(v5523)
  t146 = concat(extract<63:8>(v5524), 0x0)
  t147 = (v5635 - v4722)
  t148 = (v5669 + v5661)
  t149 = (v5335 + v3325)
  t150 = (v5695 + v5687)
  t151 = concat(0x0, ((v4510 == 0) ? 0x1 : 0x0))
  t152 = concat(0x0, ((v4586 == 0) ? 0x1 : 0x0))
  t153 = concat(0x0, (((v4510 == 0) ? 0x1 : 0x0) | ((v4586 == 0) ? 0x1 : 0x0)))
  t154 = concat(0xc5ac7aa985327b, ((v4439 == 0) ? 0x1 : 0x0))
  t155 = concat(0x0, ((((v4510 == 0) ? 0x1 : 0x0) | ((v4586 == 0) ? 0x1 : 0x0)) | ((v4439 == 0) ? 0x1 : 0x0)))
  t156 = concat(extract<63:8>(v5731), 0x0)
  t157 = concat(extract<63:8>(v4722), 0x0)
  t158 = zext<?>(v5791)
  t159 = (v5930 | v4883)
  t160 = (v5932 | v4923)
  t161 = concat(extract<63:8>(v5899), ((v5984 == 0) ? 0x1 : 0x0))
  t162 = concat(extract<63:8>(v5899), (((v5984 == 0) ? 0x1 : 0x0) | 0x1))
  t163 = zext<?>(v6039)
  t164 = concat(0x0, (((v4586 == 0) ? 0x1 : 0x0) | ((v4439 == 0) ? 0x1 : 0x0)))
  t165 = concat(0x0, ((((v4586 == 0) ? 0x1 : 0x0) | ((v4439 == 0) ? 0x1 : 0x0)) | ((v4510 == 0) ? 0x1 : 0x0)))
  t166 = zext<?>(v6078)
  t167 = (v6221 ^ v6229)
  t168 = (v6238 - v6231)
  t169 = (v6248 + v6231)
  t170 = (v6305 - v6299)
  t171 = (v6356 * v6352)
  t172 = (v6358 + v6362)
  t173 = (v6446 ^ v6229)
  t174 = (v6362 + v6454)
  t175 = (v6454 * v6352)
  t176 = (v6467 + v6362)
  t177 = (v6463 + v6362)
  t178 = zext<?>(v6755)
  t179 = (v6756 ^ v6730)
  t180 = -(v6767)
  t181 = (v6858 - v6767)
  t182 = (v7092 - v7094)
  t183 = (v7230 * v7228)
  t184 = (v7232 + v7056)
  t185 = (v7236 - v7220)
  t186 = (v7254 + v7246)
  t187 = (v7246 + v5166)
  t188 = (v7284 + v7276)
  t189 = (v7298 - v7220)
  t190 = (v7326 + v7324)
  t191 = (v7220 + v3325)
  t192 = (v7360 + v7352)
  t193 = (v7393 * v7395)
  t194 = (v7401 + v7397)
  t195 = (v7430 + v7422)
  t196 = (v7452 + v7444)
  t197 = (v7466 + v7228)
  t198 = (v7518 + v7510)
  t199 = (v7520 + v5731)
  t200 = (v8520 + v7982)
  t201 = (v11671 ^ v11667)
  t202 = (v11673 * v11667)
  t203 = (v11684 >> 0x3c)
  t204 = (v11693 >> 0x20)
  t205 = (v11695 >> (zext<64>(extract<7:0>(v11686)) & 0x3f))
  t206 = (v11702 ^ v11680)
  t207 = (v11719 * v11667)
  t208 = (v11732 ^ v11730)
  t209 = (v11734 * v11730)
  t210 = (v11745 >> 0x3c)
  t211 = (v11754 >> 0x20)
  t212 = (v11756 >> (zext<64>(extract<7:0>(v11747)) & 0x3f))
  t213 = (v11763 ^ v11741)
  t214 = (v11770 * v11730)
  t215 = (v11726 ^ v11777)
  t216 = (v11788 ^ v11781)
  t217 = (v11799 ^ v11797)
  t218 = (v11801 * v11797)
  t219 = (v11812 >> 0x3c)
  t220 = (v11821 >> 0x20)
  t221 = (v11823 >> (zext<64>(extract<7:0>(v11814)) & 0x3f))
  t222 = (v11830 ^ v11808)
  t223 = (v11837 * v11797)
  t224 = (v11844 ^ v11777)
  t225 = (v11855 ^ v11848)
  t226 = (v11857 | v11790)
  t227 = concat(0x825521b09ab135, ((v11897 == 1) ? 0x1 : 0x0))
  t228 = (v11903 ^ v11901)
  t229 = (v11905 * v11901)
  t230 = (v11916 >> 0x3c)
  t231 = (v11925 >> 0x20)
  t232 = (v11927 >> (zext<64>(extract<7:0>(v11918)) & 0x3f))
  t233 = (v11934 ^ v11912)
  t234 = (v11941 * v11901)
  t235 = (v11948 ^ v11777)
  t236 = concat(0x0, ((v11981 == 1) ? 0x1 : 0x0))
  t237 = (v11669 ^ v12008)
  t238 = (v12010 * v12008)
  t239 = (v12021 >> 0x3c)
  t240 = (v12030 >> 0x20)
  t241 = (v12032 >> (zext<64>(extract<7:0>(v12023)) & 0x3f))
  t242 = (v12039 ^ v12017)
  t243 = (v12046 * v12008)
  t244 = (v12053 ^ v11777)
  t245 = (v12057 + v11258)
  t246 = (v12096 + v12088)
  t247 = (v12252 - v12004)
  t248 = (v12336 + v12004)
  t249 = (v13081 - v12878)
  t250 = (v13141 - v13143)
  t251 = (v13153 + v13143)
  t252 = (v13169 - v13100)
  t253 = (v13189 + v12878)
  t254 = (v13349 + v8524)
  t255 = (v13373 + v13359)
  t256 = (v14118 + v13381)
  t257 = (v17269 ^ v17265)
  t258 = (v17271 * v17265)
  t259 = (v17282 >> 0x3c)
  t260 = (v17291 >> 0x20)
  t261 = (v17293 >> (zext<64>(extract<7:0>(v17284)) & 0x3f))
  t262 = (v17300 ^ v17278)
  t263 = (v17317 * v17265)
  t264 = (v17330 ^ v17328)
  t265 = (v17332 * v17328)
  t266 = (v17343 >> 0x3c)
  t267 = (v17352 >> 0x20)
  t268 = (v17354 >> (zext<64>(extract<7:0>(v17345)) & 0x3f))
  t269 = (v17361 ^ v17339)
  t270 = (v17368 * v17328)
  t271 = (v17324 ^ v17375)
  t272 = (v17386 ^ v17379)
  t273 = (v17397 ^ v17395)
  t274 = (v17399 * v17395)
  t275 = (v17410 >> 0x3c)
  t276 = (v17419 >> 0x20)
  t277 = (v17421 >> (zext<64>(extract<7:0>(v17412)) & 0x3f))
  t278 = (v17428 ^ v17406)
  t279 = (v17435 * v17395)
  t280 = (v17442 ^ v17375)
  t281 = (v17453 ^ v17446)
  t282 = (v17455 | v17388)
  t283 = concat(0xaab1678f9292d1, ((v17495 == 1) ? 0x1 : 0x0))
  t284 = (v17501 ^ v17499)
  t285 = (v17503 * v17499)
  t286 = (v17514 >> 0x3c)
  t287 = (v17523 >> 0x20)
  t288 = (v17525 >> (zext<64>(extract<7:0>(v17516)) & 0x3f))
  t289 = (v17532 ^ v17510)
  t290 = (v17539 * v17499)
  t291 = (v17546 ^ v17375)
  t292 = concat(0x0, ((v17579 == 1) ? 0x1 : 0x0))
  t293 = (v17267 ^ v17606)
  t294 = (v17608 * v17606)
  t295 = (v17619 >> 0x3c)
  t296 = (v17628 >> 0x20)
  t297 = (v17630 >> (zext<64>(extract<7:0>(v17621)) & 0x3f))
  t298 = (v17637 ^ v17615)
  t299 = (v17644 * v17606)
  t300 = (v17651 ^ v17375)
  t301 = (v17655 + v16856)
  t302 = (v17662 - v16887)
  t303 = (v17694 + v17686)
  t304 = (v18679 - v18476)
  t305 = (v18767 - v18698)
  t306 = (v18787 + v18476)
  t307 = (v18947 + v14122)
  t308 = (v18971 + v18957)
  t309 = zext<?>(v19635)
  t310 = zext<?>(v19756)
  t311 = zext<?>(v19787)
  t312 = zext<?>(v19968)
  t313 = zext<?>(v19999)
  t314 = zext<?>(v20030)
  t315 = zext<?>(v20241)
  t316 = (v20612 + v18979)
  t317 = (v23763 ^ v23759)
  t318 = (v23765 * v23759)
  t319 = (v23776 >> 0x3c)
  t320 = (v23785 >> 0x20)
  t321 = (v23787 >> (zext<64>(extract<7:0>(v23778)) & 0x3f))
  t322 = (v23794 ^ v23772)
  t323 = (v23811 * v23759)
  t324 = (v23824 ^ v23822)
  t325 = (v23826 * v23822)
  t326 = (v23837 >> 0x3c)
  t327 = (v23846 >> 0x20)
  t328 = (v23848 >> (zext<64>(extract<7:0>(v23839)) & 0x3f))
  t329 = (v23855 ^ v23833)
  t330 = (v23862 * v23822)
  t331 = (v23818 ^ v23869)
  t332 = (v23880 ^ v23873)
  t333 = (v23891 ^ v23889)
  t334 = (v23893 * v23889)
  t335 = (v23904 >> 0x3c)
  t336 = (v23913 >> 0x20)
  t337 = (v23915 >> (zext<64>(extract<7:0>(v23906)) & 0x3f))
  t338 = (v23922 ^ v23900)
  t339 = (v23929 * v23889)
  t340 = (v23936 ^ v23869)
  t341 = (v23947 ^ v23940)
  t342 = (v23949 | v23882)
  t343 = concat(0xe03ea200ac517a, ((v23989 == 1) ? 0x1 : 0x0))
  t344 = extract<63:56>(v2059)
  t345 = extract<55:48>(v2059)
  t346 = extract<47:40>(v2059)
  t347 = extract<39:32>(v2059)
  t348 = extract<31:24>(v2059)
  t349 = extract<23:16>(v2059)
  t350 = extract<15:8>(v2059)
  t351 = extract<63:56>(v2050)
  t352 = extract<55:48>(v2050)
  t353 = extract<47:40>(v2050)
  t354 = extract<39:32>(v2050)
  t355 = extract<31:24>(v2050)
  t356 = extract<23:16>(v2050)
  t357 = extract<15:8>(v2050)
  t358 = extract<63:56>(v2056)
  t359 = extract<55:48>(v2056)
  t360 = extract<47:40>(v2056)
  t361 = extract<39:32>(v2056)
  t362 = extract<31:24>(v2056)
  t363 = extract<23:16>(v2056)
  t364 = extract<15:8>(v2056)
  t365 = extract<63:56>(v2048)
  t366 = extract<55:48>(v2048)
  t367 = extract<47:40>(v2048)
  t368 = extract<39:32>(v2048)
  t369 = extract<31:24>(v2048)
  t370 = extract<23:16>(v2048)
  t371 = extract<15:8>(v2048)
  t372 = extract<63:56>(v2049)
  t373 = extract<55:48>(v2049)
  t374 = extract<47:40>(v2049)
  t375 = extract<39:32>(v2049)
  t376 = extract<31:24>(v2049)
  t377 = extract<23:16>(v2049)
  t378 = extract<15:8>(v2049)
  t379 = extract<63:56>(v2055)
  t380 = extract<55:48>(v2055)
  t381 = extract<47:40>(v2055)
  t382 = extract<39:32>(v2055)
  t383 = extract<31:24>(v2055)
  t384 = extract<23:16>(v2055)
  t385 = extract<15:8>(v2055)
  t386 = extract<63:56>(v2054)
  t387 = extract<55:48>(v2054)
  t388 = extract<47:40>(v2054)
  t389 = extract<39:32>(v2054)
  t390 = extract<31:24>(v2054)
  t391 = extract<23:16>(v2054)
  t392 = extract<15:8>(v2054)
  t393 = extract<63:56>(v2051)
  t394 = extract<55:48>(v2051)
  t395 = extract<47:40>(v2051)
  t396 = extract<39:32>(v2051)
  t397 = extract<31:24>(v2051)
  t398 = extract<23:16>(v2051)
  t399 = extract<15:8>(v2051)
  t400 = extract<63:56>(v2247)
  t401 = extract<55:48>(v2247)
  t402 = extract<47:40>(v2247)
  t403 = extract<39:32>(v2247)
  t404 = extract<31:24>(v2247)
  t405 = extract<23:16>(v2247)
  t406 = extract<15:8>(v2247)
  t407 = extract<63:56>(v2058)
  t408 = extract<55:48>(v2058)
  t409 = extract<47:40>(v2058)
  t410 = extract<39:32>(v2058)
  t411 = extract<31:24>(v2058)
  t412 = extract<23:16>(v2058)
  t413 = extract<15:8>(v2058)
  t414 = extract<63:56>(v2053)
  t415 = extract<55:48>(v2053)
  t416 = extract<47:40>(v2053)
  t417 = extract<39:32>(v2053)
  t418 = extract<31:24>(v2053)
  t419 = extract<23:16>(v2053)
  t420 = extract<15:8>(v2053)
  t421 = extract<63:56>(v2057)
  t422 = extract<55:48>(v2057)
  t423 = extract<47:40>(v2057)
  t424 = extract<39:32>(v2057)
  t425 = extract<31:24>(v2057)
  t426 = extract<23:16>(v2057)
  t427 = extract<15:8>(v2057)
  t428 = extract<63:56>(v3338)
  t429 = extract<55:48>(v3338)
  t430 = extract<47:40>(v3338)
  t431 = extract<39:32>(v3338)
  t432 = extract<31:24>(v3338)
  t433 = extract<23:16>(v3338)
  t434 = extract<15:8>(v3338)
  t435 = extract<63:56>(v3377)
  t436 = extract<55:48>(v3377)
  t437 = extract<47:40>(v3377)
  t438 = extract<39:32>(v3377)
  t439 = extract<31:24>(v3377)
  t440 = extract<23:16>(v3377)
  t441 = extract<15:8>(v3377)
  t442 = extract<63:56>(v3390)
  t443 = extract<55:48>(v3390)
  t444 = extract<47:40>(v3390)
  t445 = extract<39:32>(v3390)
  t446 = extract<31:24>(v3390)
  t447 = extract<23:16>(v3390)
  t448 = extract<15:8>(v3390)
  t449 = extract<63:56>(v3403)
  t450 = extract<55:48>(v3403)
  t451 = extract<47:40>(v3403)
  t452 = extract<39:32>(v3403)
  t453 = extract<31:24>(v3403)
  t454 = extract<23:16>(v3403)
  t455 = extract<15:8>(v3403)
  t456 = extract<63:56>(v3418)
  t457 = extract<55:48>(v3418)
  t458 = extract<47:40>(v3418)
  t459 = extract<39:32>(v3418)
  t460 = extract<31:24>(v3418)
  t461 = extract<23:16>(v3418)
  t462 = extract<15:8>(v3418)
  t463 = extract<63:56>(v3431)
  t464 = extract<55:48>(v3431)
  t465 = extract<47:40>(v3431)
  t466 = extract<39:32>(v3431)
  t467 = extract<31:24>(v3431)
  t468 = extract<23:16>(v3431)
  t469 = extract<15:8>(v3431)
  t470 = extract<63:56>(v4118)
  t471 = extract<55:48>(v4118)
  t472 = extract<47:40>(v4118)
  t473 = extract<39:32>(v4118)
  t474 = extract<31:24>(v4118)
  t475 = extract<23:16>(v4118)
  t476 = extract<15:8>(v4118)
  t477 = (v4213 - v4220)
  t478 = (extract<31:0>(v4239) & extract<31:0>(v4160))
  t479 = extract<63:56>(v4282)
  t480 = extract<55:48>(v4282)
  t481 = extract<47:40>(v4282)
  t482 = extract<39:32>(v4282)
  t483 = extract<31:24>(v4281)
  t484 = extract<23:16>(v4281)
  t485 = extract<15:8>(v4281)
  t486 = ((v4439 == 0) ? 0x1 : 0x0)
  t487 = ((v4510 == 0) ? 0x1 : 0x0)
  t488 = ((v4586 == 0) ? 0x1 : 0x0)
  t489 = (extract<31:0>(v4606) | 0x1)
  t490 = extract<63:56>(v4883)
  t491 = extract<55:48>(v4883)
  t492 = extract<47:40>(v4883)
  t493 = extract<39:32>(v4883)
  t494 = extract<31:24>(v4883)
  t495 = extract<23:16>(v4883)
  t496 = extract<15:8>(v4883)
  t497 = extract<63:56>(v4923)
  t498 = extract<55:48>(v4923)
  t499 = extract<47:40>(v4923)
  t500 = extract<39:32>(v4923)
  t501 = extract<31:24>(v4923)
  t502 = extract<23:16>(v4923)
  t503 = extract<15:8>(v4923)
  t504 = extract<31:0>(v4941)
  t505 = extract<63:56>(v5071)
  t506 = extract<55:48>(v5071)
  t507 = extract<47:40>(v5071)
  t508 = extract<39:32>(v5071)
  t509 = extract<31:24>(v5071)
  t510 = extract<23:16>(v5071)
  t511 = extract<15:8>(v5071)
  t512 = extract<63:56>(v5166)
  t513 = extract<55:48>(v5166)
  t514 = extract<47:40>(v5166)
  t515 = extract<39:32>(v5166)
  t516 = extract<31:24>(v5166)
  t517 = extract<23:16>(v5166)
  t518 = extract<15:8>(v5166)
  t519 = extract<31:0>(v5387)
  t520 = extract<63:56>(v5731)
  t521 = extract<55:48>(v5731)
  t522 = extract<47:40>(v5731)
  t523 = extract<39:32>(v5731)
  t524 = extract<31:24>(v5731)
  t525 = extract<23:16>(v5731)
  t526 = extract<15:8>(v5731)
  t527 = ((((v4510 == 0) ? 0x1 : 0x0) | ((v4586 == 0) ? 0x1 : 0x0)) | ((v4439 == 0) ? 0x1 : 0x0))
  t528 = zext<?>(v5790)
  t529 = extract<63:56>(v6005)
  t530 = extract<55:48>(v6005)
  t531 = extract<47:40>(v6005)
  t532 = extract<39:32>(v6005)
  t533 = extract<31:24>(v6005)
  t534 = extract<23:16>(v6005)
  t535 = extract<15:8>(v6005)
  t536 = extract<63:56>(v5899)
  t537 = extract<55:48>(v5899)
  t538 = extract<47:40>(v5899)
  t539 = extract<39:32>(v5899)
  t540 = extract<31:24>(v5899)
  t541 = extract<23:16>(v5899)
  t542 = extract<15:8>(v5899)
  t543 = (((v5984 == 0) ? 0x1 : 0x0) | 0x1)
  t544 = zext<?>(v6038)
  t545 = ((((v4586 == 0) ? 0x1 : 0x0) | ((v4439 == 0) ? 0x1 : 0x0)) | ((v4510 == 0) ? 0x1 : 0x0))
  t546 = zext<?>(v6077)
  t547 = extract<63:56>(v6252)
  t548 = extract<55:48>(v6252)
  t549 = extract<47:40>(v6252)
  t550 = extract<39:32>(v6252)
  t551 = extract<31:24>(v6252)
  t552 = extract<23:16>(v6252)
  t553 = extract<15:8>(v6252)
  t554 = extract<63:56>(v6333)
  t555 = extract<55:48>(v6333)
  t556 = extract<47:40>(v6333)
  t557 = extract<39:32>(v6333)
  t558 = extract<31:24>(v6333)
  t559 = extract<23:16>(v6333)
  t560 = extract<15:8>(v6333)
  t561 = extract<63:56>(v6698)
  t562 = extract<55:48>(v6698)
  t563 = extract<47:40>(v6698)
  t564 = extract<39:32>(v6698)
  t565 = extract<31:24>(v6698)
  t566 = extract<23:16>(v6698)
  t567 = extract<15:8>(v6698)
  t568 = (extract<31:0>(v6668) * 0xfb04b2c7)
  t569 = extract<63:56>(v6932)
  t570 = extract<55:48>(v6932)
  t571 = extract<47:40>(v6932)
  t572 = extract<39:32>(v6932)
  t573 = extract<31:24>(v6932)
  t574 = extract<23:16>(v6932)
  t575 = extract<15:8>(v6932)
  t576 = extract<63:56>(v7374)
  t577 = extract<55:48>(v7374)
  t578 = extract<47:40>(v7374)
  t579 = extract<39:32>(v7374)
  t580 = extract<31:24>(v7374)
  t581 = extract<23:16>(v7374)
  t582 = extract<15:8>(v7374)
  t583 = extract<63:56>(v7562)
  t584 = extract<55:48>(v7562)
  t585 = extract<47:40>(v7562)
  t586 = extract<39:32>(v7562)
  t587 = extract<31:24>(v7562)
  t588 = extract<23:16>(v7562)
  t589 = extract<15:8>(v7562)
  t590 = extract<63:56>(v7616)
  t591 = extract<55:48>(v7616)
  t592 = extract<47:40>(v7616)
  t593 = extract<39:32>(v7616)
  t594 = extract<31:24>(v7616)
  t595 = extract<23:16>(v7616)
  t596 = extract<15:8>(v7616)
  t597 = extract<63:56>(v7568)
  t598 = extract<55:48>(v7568)
  t599 = extract<47:40>(v7568)
  t600 = extract<39:32>(v7568)
  t601 = extract<31:24>(v7568)
  t602 = extract<23:16>(v7568)
  t603 = extract<15:8>(v7568)
  t604 = extract<63:56>(v7694)
  t605 = extract<55:48>(v7694)
  t606 = extract<47:40>(v7694)
  t607 = extract<39:32>(v7694)
  t608 = extract<31:24>(v7694)
  t609 = extract<23:16>(v7694)
  t610 = extract<15:8>(v7694)
  t611 = extract<63:56>(v7596)
  t612 = extract<55:48>(v7596)
  t613 = extract<47:40>(v7596)
  t614 = extract<39:32>(v7596)
  t615 = extract<31:24>(v7596)
  t616 = extract<23:16>(v7596)
  t617 = extract<15:8>(v7596)
  t618 = extract<63:56>(v7584)
  t619 = extract<55:48>(v7584)
  t620 = extract<47:40>(v7584)
  t621 = extract<39:32>(v7584)
  t622 = extract<31:24>(v7584)
  t623 = extract<23:16>(v7584)
  t624 = extract<15:8>(v7584)
  t625 = extract<63:56>(v7588)
  t626 = extract<55:48>(v7588)
  t627 = extract<47:40>(v7588)
  t628 = extract<39:32>(v7588)
  t629 = extract<31:24>(v7588)
  t630 = extract<23:16>(v7588)
  t631 = extract<15:8>(v7588)
  t632 = extract<63:56>(v7821)
  t633 = extract<55:48>(v7821)
  t634 = extract<47:40>(v7821)
  t635 = extract<39:32>(v7821)
  t636 = extract<31:24>(v7821)
  t637 = extract<23:16>(v7821)
  t638 = extract<15:8>(v7821)
  t639 = extract<63:56>(v7590)
  t640 = extract<55:48>(v7590)
  t641 = extract<47:40>(v7590)
  t642 = extract<39:32>(v7590)
  t643 = extract<31:24>(v7590)
  t644 = extract<23:16>(v7590)
  t645 = extract<15:8>(v7590)
  t646 = extract<63:56>(v7818)
  t647 = extract<55:48>(v7818)
  t648 = extract<47:40>(v7818)
  t649 = extract<39:32>(v7818)
  t650 = extract<31:24>(v7818)
  t651 = extract<23:16>(v7818)
  t652 = extract<15:8>(v7818)
  t653 = extract<63:56>(v7604)
  t654 = extract<55:48>(v7604)
  t655 = extract<47:40>(v7604)
  t656 = extract<39:32>(v7604)
  t657 = extract<31:24>(v7604)
  t658 = extract<23:16>(v7604)
  t659 = extract<15:8>(v7604)
  t660 = extract<63:56>(v7608)
  t661 = extract<55:48>(v7608)
  t662 = extract<47:40>(v7608)
  t663 = extract<39:32>(v7608)
  t664 = extract<31:24>(v7608)
  t665 = extract<23:16>(v7608)
  t666 = extract<15:8>(v7608)
  t667 = extract<63:56>(v7982)
  t668 = extract<55:48>(v7982)
  t669 = extract<47:40>(v7982)
  t670 = extract<39:32>(v7982)
  t671 = extract<31:24>(v7982)
  t672 = extract<23:16>(v7982)
  t673 = extract<15:8>(v7982)
  t674 = extract<63:56>(v7618)
  t675 = extract<55:48>(v7618)
  t676 = extract<47:40>(v7618)
  t677 = extract<39:32>(v7618)
  t678 = extract<31:24>(v7618)
  t679 = extract<23:16>(v7618)
  t680 = extract<15:8>(v7618)
  t681 = extract<63:56>(v8389)
  t682 = extract<55:48>(v8389)
  t683 = extract<47:40>(v8389)
  t684 = extract<39:32>(v8389)
  t685 = extract<31:24>(v8389)
  t686 = extract<23:16>(v8389)
  t687 = extract<15:8>(v8389)
  t688 = extract<63:56>(v8524)
  t689 = extract<55:48>(v8524)
  t690 = extract<47:40>(v8524)
  t691 = extract<39:32>(v8524)
  t692 = extract<31:24>(v8524)
  t693 = extract<23:16>(v8524)
  t694 = extract<15:8>(v8524)
  t695 = extract<63:56>(v8558)
  t696 = extract<55:48>(v8558)
  t697 = extract<47:40>(v8558)
  t698 = extract<39:32>(v8558)
  t699 = extract<31:24>(v8558)
  t700 = extract<23:16>(v8558)
  t701 = extract<15:8>(v8558)
  t702 = extract<63:56>(v8584)
  t703 = extract<55:48>(v8584)
  t704 = extract<47:40>(v8584)
  t705 = extract<39:32>(v8584)
  t706 = extract<31:24>(v8584)
  t707 = extract<23:16>(v8584)
  t708 = extract<15:8>(v8584)
  t709 = extract<63:56>(v8597)
  t710 = extract<55:48>(v8597)
  t711 = extract<47:40>(v8597)
  t712 = extract<39:32>(v8597)
  t713 = extract<31:24>(v8597)
  t714 = extract<23:16>(v8597)
  t715 = extract<15:8>(v8597)
  t716 = extract<63:56>(v9969)
  t717 = extract<55:48>(v9969)
  t718 = extract<47:40>(v9969)
  t719 = extract<39:32>(v9969)
  t720 = extract<31:24>(v9969)
  t721 = extract<23:16>(v9969)
  t722 = extract<15:8>(v9969)
  t723 = (v11959 - v11966)
  t724 = extract<63:56>(v12340)
  t725 = extract<55:48>(v12340)
  t726 = extract<47:40>(v12340)
  t727 = extract<39:32>(v12340)
  t728 = extract<31:24>(v12340)
  t729 = extract<23:16>(v12340)
  t730 = extract<15:8>(v12340)
  t731 = extract<63:56>(v12771)
  t732 = extract<55:48>(v12771)
  t733 = extract<47:40>(v12771)
  t734 = extract<39:32>(v12771)
  t735 = extract<31:24>(v12771)
  t736 = extract<23:16>(v12771)
  t737 = extract<15:8>(v12771)
  t738 = extract<63:56>(v13165)
  t739 = extract<55:48>(v13165)
  t740 = extract<47:40>(v13165)
  t741 = extract<39:32>(v13165)
  t742 = extract<31:24>(v13165)
  t743 = extract<23:16>(v13165)
  t744 = extract<15:8>(v13165)
  t745 = extract<63:56>(v13197)
  t746 = extract<55:48>(v13197)
  t747 = extract<47:40>(v13197)
  t748 = extract<39:32>(v13197)
  t749 = extract<31:24>(v13197)
  t750 = extract<23:16>(v13197)
  t751 = extract<15:8>(v13197)
  t752 = extract<63:56>(v13381)
  t753 = extract<55:48>(v13381)
  t754 = extract<47:40>(v13381)
  t755 = extract<39:32>(v13381)
  t756 = extract<31:24>(v13381)
  t757 = extract<23:16>(v13381)
  t758 = extract<15:8>(v13381)
  t759 = extract<63:56>(v13947)
  t760 = extract<55:48>(v13947)
  t761 = extract<47:40>(v13947)
  t762 = extract<39:32>(v13947)
  t763 = extract<31:24>(v13947)
  t764 = extract<23:16>(v13947)
  t765 = extract<15:8>(v13947)
  t766 = extract<63:56>(v13987)
  t767 = extract<55:48>(v13987)
  t768 = extract<47:40>(v13987)
  t769 = extract<39:32>(v13987)
  t770 = extract<31:24>(v13987)
  t771 = extract<23:16>(v13987)
  t772 = extract<15:8>(v13987)
  t773 = extract<63:56>(v14122)
  t774 = extract<55:48>(v14122)
  t775 = extract<47:40>(v14122)
  t776 = extract<39:32>(v14122)
  t777 = extract<31:24>(v14122)
  t778 = extract<23:16>(v14122)
  t779 = extract<15:8>(v14122)
  t780 = extract<63:56>(v14156)
  t781 = extract<55:48>(v14156)
  t782 = extract<47:40>(v14156)
  t783 = extract<39:32>(v14156)
  t784 = extract<31:24>(v14156)
  t785 = extract<23:16>(v14156)
  t786 = extract<15:8>(v14156)
  t787 = extract<63:56>(v14182)
  t788 = extract<55:48>(v14182)
  t789 = extract<47:40>(v14182)
  t790 = extract<39:32>(v14182)
  t791 = extract<31:24>(v14182)
  t792 = extract<23:16>(v14182)
  t793 = extract<15:8>(v14182)
  t794 = extract<63:56>(v14195)
  t795 = extract<55:48>(v14195)
  t796 = extract<47:40>(v14195)
  t797 = extract<39:32>(v14195)
  t798 = extract<31:24>(v14195)
  t799 = extract<23:16>(v14195)
  t800 = extract<15:8>(v14195)
  t801 = extract<63:56>(v15567)
  t802 = extract<55:48>(v15567)
  t803 = extract<47:40>(v15567)
  t804 = extract<39:32>(v15567)
  t805 = extract<31:24>(v15567)
  t806 = extract<23:16>(v15567)
  t807 = extract<15:8>(v15567)
  t808 = (v17557 - v17564)
  t809 = extract<63:56>(v18795)
  t810 = extract<55:48>(v18795)
  t811 = extract<47:40>(v18795)
  t812 = extract<39:32>(v18795)
  t813 = extract<31:24>(v18795)
  t814 = extract<23:16>(v18795)
  t815 = extract<15:8>(v18795)
  t816 = extract<63:56>(v18979)
  t817 = extract<55:48>(v18979)
  t818 = extract<47:40>(v18979)
  t819 = extract<39:32>(v18979)
  t820 = extract<31:24>(v18979)
  t821 = extract<23:16>(v18979)
  t822 = extract<15:8>(v18979)
  t823 = concat(v8204, v8205, v8206, v8207, v8208, v8209, v8210, v8211, v18988, v18989, v18990, v18991, v18992, v18993, v18994, v18995)
  t824 = concat(v8125, v8126, v8127, v8128, v8129, v8130, v8131, v8132, v8106, v8107, v8108, v8109, v8110, v8111, v8112, v8113)
  t825 = concat(v8114, v8115, v8116, v8117, v8118, v8119, v8120, v8121, v18915, v18916, v18917, v18918, v18919, v18920, v18921, v18922)
  t826 = concat(v7986, v7987, v7988, v7989, v7990, v7991, v7992, v7993, v18729, v18730, v18731, v18732, v18733, v18734, v18735, v18736)
  t827 = concat(v7947, v7948, v7949, v7950, v7951, v7952, v7953, v7954, v7928, v7929, v7930, v7931, v7932, v7933, v7934, v7935)
  t828 = concat(v7936, v7937, v7938, v7939, v7940, v7941, v7942, v7943, v7917, v7918, v7919, v7920, v7921, v7922, v7923, v7924)
  t829 = concat(v7736, v7737, v7738, v7739, v7740, v7741, v7742, v7743, v7717, v7718, v7719, v7720, v7721, v7722, v7723, v7724)
  t830 = extract<63:56>(v19545)
  t831 = extract<55:48>(v19545)
  t832 = extract<47:40>(v19545)
  t833 = extract<39:32>(v19545)
  t834 = extract<31:24>(v19545)
  t835 = extract<23:16>(v19545)
  t836 = extract<15:8>(v19545)
  t837 = extract<63:56>(v20616)
  t838 = extract<55:48>(v20616)
  t839 = extract<47:40>(v20616)
  t840 = extract<39:32>(v20616)
  t841 = extract<31:24>(v20616)
  t842 = extract<23:16>(v20616)
  t843 = extract<15:8>(v20616)
  t844 = extract<63:56>(v20676)
  t845 = extract<55:48>(v20676)
  t846 = extract<47:40>(v20676)
  t847 = extract<39:32>(v20676)
  t848 = extract<31:24>(v20676)
  t849 = extract<23:16>(v20676)
  t850 = extract<15:8>(v20676)
  t851 = extract<63:56>(v20689)
  t852 = extract<55:48>(v20689)
  t853 = extract<47:40>(v20689)
  t854 = extract<39:32>(v20689)
  t855 = extract<31:24>(v20689)
  t856 = extract<23:16>(v20689)
  t857 = extract<15:8>(v20689)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801dcc74: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805ac808: mov rbp, rsp
    rbp = v2783;

    // 0x1805ac812: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x1805ac81e: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x1805ac834: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x1805ac859: mov rsi, r12
    rsi = v2673;

    // 0x1805ac86a: mov r10, rcx
    r10 = v2872;

    // 0x1805ac86d: mov rdx, rcx
    rdx = v2872;

    // 0x1805ac870: xor r10, rdi
    r10 = v2874;

    // 0x1805ac877: mov rcx, r10
    rcx = v2887;

    // 0x1805ac87e: mov r12, r10
    r12 = v2887;

    // 0x1805ac895: mov r11, rdx
    r11 = v2878;

    // 0x1805ac898: xor r11, r10
    r11 = v2923;

    // 0x1805ac89f: mov rcx, r11
    rcx = v2934;

    // 0x1805ac8a6: mov rbx, r11
    rbx = v2934;

    // 0x1805ac8d9: mov r11, rdx
    r11 = v2878;

    // 0x1805ac8e0: xor r11, r10
    r11 = v2998;

    // 0x1805ac8e7: mov rcx, r11
    rcx = v3020;

    // 0x1805ac8ee: mov rbx, r11
    rbx = v3020;

    // 0x1805ac915: or rcx, rdi
    rcx = v2987;

    // 0x1805ac925: mov r10, rdx
    r10 = v2878;

    // 0x1805ac928: xor r10, rdi
    r10 = v3096;

    // 0x1805ac92f: mov rcx, r10
    rcx = v3107;

    // 0x1805ac936: mov r11, r10
    r11 = v3107;

    // 0x1805ac966: imul rax, rdi
    rax = v2862;

    // 0x1805ac974: mov rdx, r14
    rdx = v2841;

    // 0x1805ac98d: seta r15b
    r15 = t1;

    // 0x1805ac9c1: mov r11, r10
    r11 = v3260;

    // 0x1805ac9d5: mov r10, rcx
    r10 = v3277;

    // 0x1805ac9e9: imul r10, r11
    r10 = v3287;

    // 0x1805ac9ed: mov rax, rsi
    rax = v2870;

    // 0x1805ac9f7: mov rsi, qword ptr [rsi]
    rsi = v2710;

    // 0x1805ac9fe: mov rsi, qword ptr [rax + 8]
    rsi = v2059;

    // 0x1805aca1c: mov rsi, qword ptr [rax + 0x38]
    rsi = v2050;

    // 0x1805aca27: mov rsi, qword ptr [rax + 0x78]
    rsi = v2048;

    // 0x1805aca32: mov rsi, qword ptr [rax + 0x80]
    rsi = v2049;

    // 0x1805aca3d: mov rsi, qword ptr [rax + 0xb8]
    rsi = v2054;

    // 0x1805aca44: mov r15, qword ptr [rax + 0xf0]
    r15 = v2247;

    // 0x1805aca52: mov r15, qword ptr [rax + 0x120]
    r15 = v2058;

    // 0x1805aca6e: mov r13, qword ptr [rax + 0x198]
    r13 = v2729;

    // 0x1805acabe: imul r10, rdi
    r10 = v3491;

    // 0x1805acac2: mov r8, rcx
    r8 = v3277;

    // 0x1805acacb: imul r15, rdi
    r15 = v3518;

    // 0x1805acad5: imul r8, r11
    r8 = v3543;

    // 0x1805acad9: imul rcx, r11
    rcx = v3571;

    // 0x1805acadd: mov rax, r13
    rax = v3457;

    // 0x1805acaed: mov r14, r13
    r14 = v3457;

    // 0x1805acb09: mov r13, r14
    r13 = v3637;

    // 0x1805acb13: mov r13, rax
    r13 = v3587;

    // 0x1805acb65: mov rdi, rdx
    rdi = v3185;

    // 0x1805acb8b: imul r8, rax
    r8 = v3789;

    // 0x1805acba4: mov r11, qword ptr [rbp - 0x48]
    r11 = v3338;

    // 0x1805acba8: mov rax, r11
    rax = v3818;

    // 0x1805acbab: xor rax, rdx
    rax = t2;

    // 0x1805acbae: imul rax, rdx
    rax = t3;

    // 0x1805acbb2: mov rcx, rax
    rcx = v3829;

    // 0x1805acbb5: shr rcx, 0x3c
    rcx = t4;

    // 0x1805acbb9: mov r8, rax
    r8 = v3829;

    // 0x1805acbbc: shr r8, 0x20
    r8 = t5;

    // 0x1805acbc0: shr r8, cl
    r8 = t6;

    // 0x1805acbc3: xor r8, rax
    r8 = t7;

    // 0x1805acbd0: mov r10, r11
    r10 = v3818;

    // 0x1805acbd3: mov r15, r11
    r15 = v3818;

    // 0x1805acbd6: xor r10, rax
    r10 = t8;

    // 0x1805acbd9: imul r10, rax
    r10 = t9;

    // 0x1805acbdd: mov rcx, r10
    rcx = v3878;

    // 0x1805acbe0: shr rcx, 0x3c
    rcx = t10;

    // 0x1805acbe4: mov r11, r10
    r11 = v3878;

    // 0x1805acbe7: shr r11, 0x20
    r11 = t11;

    // 0x1805acbeb: shr r11, cl
    r11 = t12;

    // 0x1805acbee: imul r8, rdx
    r8 = t13;

    // 0x1805acbf2: xor r11, r10
    r11 = t14;

    // 0x1805acbf5: imul r11, rax
    r11 = t15;

    // 0x1805acbf9: mov r14, r11
    r14 = v3918;

    // 0x1805acc06: mov rdx, r15
    rdx = v3869;

    // 0x1805acc09: xor rdx, rax
    rdx = t16;

    // 0x1805acc0c: imul rdx, rax
    rdx = t17;

    // 0x1805acc10: mov rcx, rdx
    rcx = v3935;

    // 0x1805acc13: shr rcx, 0x3c
    rcx = t18;

    // 0x1805acc17: mov r10, rdx
    r10 = v3935;

    // 0x1805acc1a: shr r10, 0x20
    r10 = t19;

    // 0x1805acc1e: shr r10, cl
    r10 = t20;

    // 0x1805acc21: xor r10, rdx
    r10 = t21;

    // 0x1805acc24: imul r10, rax
    r10 = t22;

    // 0x1805acc28: xor r10, r8
    r10 = t23;

    // 0x1805acc35: xor r11, r10
    r11 = t24;

    // 0x1805acc42: mov rdx, r15
    rdx = v3869;

    // 0x1805acc45: xor rdx, rax
    rdx = t25;

    // 0x1805acc48: imul rdx, rax
    rdx = t26;

    // 0x1805acc4c: mov rcx, rdx
    rcx = v4002;

    // 0x1805acc4f: shr rcx, 0x3c
    rcx = t27;

    // 0x1805acc53: mov r10, rdx
    r10 = v4002;

    // 0x1805acc56: shr r10, 0x20
    r10 = t28;

    // 0x1805acc5a: shr r10, cl
    r10 = t29;

    // 0x1805acc5d: xor r10, rdx
    r10 = t30;

    // 0x1805acc60: imul r10, rax
    r10 = t31;

    // 0x1805acc64: xor r10, r8
    r10 = t32;

    // 0x1805acc71: xor rax, r10
    rax = t33;

    // 0x1805acc9c: add rbx, rdx
    rbx = v4080;

    // 0x1805acca6: xor r14, r8
    r14 = t34;

    // 0x1805accba: add rdx, r14
    rdx = t35;

    // 0x1805accc0: or rax, r11
    rax = t36;

    // 0x1805accc3: sete r10b
    r10 = t37;

    // 0x1805accd1: mov r11, r15
    r11 = v3869;

    // 0x1805accd4: xor r11, rax
    r11 = t38;

    // 0x1805accd7: imul r11, rax
    r11 = t39;

    // 0x1805accdb: mov rcx, r11
    rcx = v4173;

    // 0x1805accde: shr rcx, 0x3c
    rcx = t40;

    // 0x1805acce2: mov r14, r11
    r14 = v4173;

    // 0x1805acce5: shr r14, 0x20
    r14 = t41;

    // 0x1805acce9: shr r14, cl
    r14 = t42;

    // 0x1805accec: xor r14, r11
    r14 = t43;

    // 0x1805accef: imul r14, rax
    r14 = t44;

    // 0x1805accf3: xor r14, r8
    r14 = t45;

    // 0x1805acd05: sete cl
    rcx = t46;

    // 0x1805acd08: mov r14, rcx
    r14 = v4237;

    // 0x1805acd15: mov r8, rsi
    r8 = v3416;

    // 0x1805acd18: xor r8, rax
    r8 = t47;

    // 0x1805acd1b: imul r8, rax
    r8 = t48;

    // 0x1805acd1f: mov rcx, r8
    rcx = v4252;

    // 0x1805acd22: shr rcx, 0x3c
    rcx = t49;

    // 0x1805acd26: mov r11, r8
    r11 = v4252;

    // 0x1805acd29: shr r11, 0x20
    r11 = t50;

    // 0x1805acd2d: shr r11, cl
    r11 = t51;

    // 0x1805acd30: and r14d, r10d
    r14 = t52;

    // 0x1805acd3a: xor r11, r8
    r11 = t53;

    // 0x1805acd3d: imul r11, rax
    r11 = t54;

    // 0x1805acd4b: mov r8, rsi
    r8 = v3416;

    // 0x1805acd4e: xor r8, rax
    r8 = t55;

    // 0x1805acd51: imul r8, rax
    r8 = t56;

    // 0x1805acd55: mov rcx, r8
    rcx = v4322;

    // 0x1805acd58: shr rcx, 0x3c
    rcx = t57;

    // 0x1805acd5c: mov r10, r8
    r10 = v4322;

    // 0x1805acd5f: shr r10, 0x20
    r10 = t58;

    // 0x1805acd63: shr r10, cl
    r10 = t59;

    // 0x1805acd66: xor r10, r8
    r10 = t60;

    // 0x1805acd69: imul r10, rax
    r10 = t61;

    // 0x1805acd6d: imul rdx, r14
    rdx = t62;

    // 0x1805acd7a: mov r15, rdi
    r15 = v3759;

    // 0x1805acd90: sub r8, rdx
    r8 = t63;

    // 0x1805acd93: add r8, 0x42b0e
    r8 = t64;

    // 0x1805acd9e: xor r11, r10
    r11 = t65;

    // 0x1805acdab: xor rax, r11
    rax = t66;

    // 0x1805acdbc: mov r14, rsi
    r14 = v3416;

    // 0x1805acdbf: xor r14, r11
    r14 = t67;

    // 0x1805acdc2: imul r14, r11
    r14 = t68;

    // 0x1805acdc6: mov rcx, r14
    rcx = v4456;

    // 0x1805acdc9: shr rcx, 0x3c
    rcx = t69;

    // 0x1805acdcd: mov r13, r14
    r13 = v4456;

    // 0x1805acdd0: shr r13, 0x20
    r13 = t70;

    // 0x1805acdd4: shr r13, cl
    r13 = t71;

    // 0x1805acdd7: xor r13, r14
    r13 = t72;

    // 0x1805acdda: imul r13, r11
    r13 = t73;

    // 0x1805acdde: xor r13, r10
    r13 = t74;

    // 0x1805acdeb: xor r11, r13
    r11 = t75;

    // 0x1805acdf2: or r11, rax
    r11 = t76;

    // 0x1805acdff: xor rsi, rax
    rsi = t77;

    // 0x1805ace02: imul rsi, rax
    rsi = t78;

    // 0x1805ace06: mov rcx, rsi
    rcx = v4532;

    // 0x1805ace09: shr rcx, 0x3c
    rcx = t79;

    // 0x1805ace0d: mov r14, rsi
    r14 = v4532;

    // 0x1805ace10: shr r14, 0x20
    r14 = t80;

    // 0x1805ace14: shr r14, cl
    r14 = t81;

    // 0x1805ace17: xor r14, rsi
    r14 = t82;

    // 0x1805ace1a: imul r14, rax
    r14 = t83;

    // 0x1805ace1e: xor r14, r10
    r14 = t84;

    // 0x1805ace2b: xor rax, r14
    rax = t85;

    // 0x1805ace34: or rax, r11
    rax = t86;

    // 0x1805ace37: sete dil
    rdi = t87;

    // 0x1805ace45: mov r9, qword ptr [rbp - 0x20]
    r9 = v2878;

    // 0x1805ace49: xor r9, rax
    r9 = v4608;

    // 0x1805ace50: mov rcx, r9
    rcx = v4619;

    // 0x1805ace57: mov rsi, r9
    rsi = v4619;

    // 0x1805ace61: or edi, dword ptr [rbp - 0x38]
    rdi = t88;

    // 0x1805ace74: add r8, rdx
    r8 = v4362;

    // 0x1805ace77: sub rsi, r8
    rsi = t89;

    // 0x1805ace84: add rbx, rsi
    rbx = t90;

    // 0x1805ace8b: add rbx, r8
    rbx = v4692;

    // 0x1805ace98: mov r9, qword ptr [rbp - 0x60]
    r9 = v3403;

    // 0x1805ace9c: mov rsi, r9
    rsi = v4732;

    // 0x1805ace9f: xor rsi, rdx
    rsi = t91;

    // 0x1805acea2: imul rsi, rdx
    rsi = t92;

    // 0x1805acea6: mov rcx, rsi
    rcx = v4743;

    // 0x1805acea9: shr rcx, 0x3c
    rcx = t93;

    // 0x1805acead: mov rax, rsi
    rax = v4743;

    // 0x1805aceb0: shr rax, 0x20
    rax = t94;

    // 0x1805aceb4: shr rax, cl
    rax = t95;

    // 0x1805aceb7: xor rax, rsi
    rax = t96;

    // 0x1805acec4: mov r8, r9
    r8 = v4732;

    // 0x1805acec7: xor r8, rdi
    r8 = t97;

    // 0x1805aceca: imul r8, rdi
    r8 = t98;

    // 0x1805acece: mov rcx, r8
    rcx = v4790;

    // 0x1805aced1: shr rcx, 0x3c
    rcx = t99;

    // 0x1805aced5: mov rsi, r8
    rsi = v4790;

    // 0x1805aced8: shr rsi, 0x20
    rsi = t100;

    // 0x1805acedc: shr rsi, cl
    rsi = t101;

    // 0x1805acedf: imul rax, rdx
    rax = t102;

    // 0x1805acee3: xor rsi, r8
    rsi = t103;

    // 0x1805acee6: imul rsi, rdi
    rsi = t104;

    // 0x1805aceea: xor rsi, rax
    rsi = t105;

    // 0x1805acef7: mov rdi, r9
    rdi = v4732;

    // 0x1805acefa: xor rdi, rdx
    rdi = t106;

    // 0x1805acefd: imul rdi, rdx
    rdi = t107;

    // 0x1805acf01: mov rcx, rdi
    rcx = v4852;

    // 0x1805acf04: shr rcx, 0x3c
    rcx = t108;

    // 0x1805acf08: mov r8, rdi
    r8 = v4852;

    // 0x1805acf0b: shr r8, 0x20
    r8 = t109;

    // 0x1805acf0f: shr r8, cl
    r8 = t110;

    // 0x1805acf1c: xor rcx, rsi
    rcx = t111;

    // 0x1805acf1f: mov r11, rcx
    r11 = v4883;

    // 0x1805acf29: xor r8, rdi
    r8 = t112;

    // 0x1805acf2c: imul r8, rdx
    r8 = t113;

    // 0x1805acf30: xor r8, rax
    r8 = t114;

    // 0x1805acf3d: xor rdx, r8
    rdx = t115;

    // 0x1805acf47: mov r10b, byte ptr [rbp - 0x18]
    r10 = t116;

    // 0x1805acf4b: mov ecx, r10d
    rcx = t117;

    // 0x1805acf55: and cl, r15b
    rcx = t118;

    // 0x1805acf62: sub rsi, rbx
    rsi = t119;

    // 0x1805acf70: mov rcx, r11
    rcx = v4890;

    // 0x1805acf73: or rcx, rdx
    rcx = t120;

    // 0x1805acf76: sete dl
    rdx = t121;

    // 0x1805acf83: mov r8, r9
    r8 = v4732;

    // 0x1805acf86: mov r11, r9
    r11 = v4732;

    // 0x1805acf89: xor r8, rdi
    r8 = t122;

    // 0x1805acf8c: imul r8, rdi
    r8 = t123;

    // 0x1805acf90: mov rcx, r8
    rcx = v5015;

    // 0x1805acf93: shr rcx, 0x3c
    rcx = t124;

    // 0x1805acf97: mov r9, r8
    r9 = v5015;

    // 0x1805acf9a: shr r9, 0x20
    r9 = t125;

    // 0x1805acf9e: shr r9, cl
    r9 = t126;

    // 0x1805acfa1: xor r9, r8
    r9 = t127;

    // 0x1805acfa4: imul r9, rdi
    r9 = t128;

    // 0x1805acfa8: and dl, r10b
    rdx = t129;

    // 0x1805acfab: xor r9, rax
    r9 = t130;

    // 0x1805acfb8: xor rcx, r9
    rcx = t131;

    // 0x1805acfc7: sete dil
    rdi = t132;

    // 0x1805acfd0: mov r14, rdi
    r14 = v5095;

    // 0x1805acfe1: mov rdi, r11
    rdi = v5006;

    // 0x1805acfe4: xor rdi, rdx
    rdi = t133;

    // 0x1805acfe7: imul rdi, rdx
    rdi = t134;

    // 0x1805acfeb: mov rcx, rdi
    rcx = v5126;

    // 0x1805acfee: shr rcx, 0x3c
    rcx = t135;

    // 0x1805acff2: mov r8, rdi
    r8 = v5126;

    // 0x1805acff5: shr r8, 0x20
    r8 = t136;

    // 0x1805acff9: shr r8, cl
    r8 = t137;

    // 0x1805acffc: xor r8, rdi
    r8 = t138;

    // 0x1805acfff: imul r8, rdx
    r8 = t139;

    // 0x1805ad003: xor r8, rax
    r8 = t140;

    // 0x1805ad00d: mov rax, r8
    rax = v5166;

    // 0x1805ad010: sub rax, rbx
    rax = t141;

    // 0x1805ad013: sub rax, rsi
    rax = v5186;

    // 0x1805ad020: add rdx, rax
    rdx = t142;

    // 0x1805ad02d: mov r10, qword ptr [rbp - 0x68]
    r10 = v2818;

    // 0x1805ad031: mov r8, r10
    r8 = v5214;

    // 0x1805ad034: xor r8, rdi
    r8 = v5212;

    // 0x1805ad03b: mov rcx, r8
    rcx = v5225;

    // 0x1805ad042: mov rax, r8
    rax = v5225;

    // 0x1805ad059: mov r9, r10
    r9 = v5214;

    // 0x1805ad05c: mov r11, r10
    r11 = v5214;

    // 0x1805ad05f: xor r9, r8
    r9 = v5261;

    // 0x1805ad066: mov rcx, r9
    rcx = v5274;

    // 0x1805ad06d: mov r10, r9
    r10 = v5274;

    // 0x1805ad094: add rdi, rbx
    rdi = v4722;

    // 0x1805ad0a1: sub r8, rdi
    r8 = t143;

    // 0x1805ad0bf: sete r13b
    r13 = t144;

    // 0x1805ad0d1: mov r9, r11
    r9 = v5265;

    // 0x1805ad0d4: mov r15, r11
    r15 = v5265;

    // 0x1805ad0d7: xor r9, rax
    r9 = v5393;

    // 0x1805ad0de: mov rcx, r9
    rcx = v5406;

    // 0x1805ad0e5: mov r11, r9
    r11 = v5406;

    // 0x1805ad0ec: shr r11, cl
    r11 = v5421;

    // 0x1805ad117: mov r11, r15
    r11 = v5397;

    // 0x1805ad11a: xor r11, rax
    r11 = v5472;

    // 0x1805ad121: mov rcx, r11
    rcx = v5483;

    // 0x1805ad128: mov r12, r11
    r12 = v5483;

    // 0x1805ad139: mov eax, r13d
    rax = t145;

    // 0x1805ad13c: and al, r9b
    rax = t146;

    // 0x1805ad13f: and al, r14b
    rax = t146;

    // 0x1805ad163: mov r11, r15
    r11 = v5397;

    // 0x1805ad166: xor r11, r12
    r11 = v5566;

    // 0x1805ad16d: mov rcx, r11
    rcx = v5577;

    // 0x1805ad174: mov r14, r11
    r14 = v5577;

    // 0x1805ad18f: mov rcx, r14
    rcx = v5617;

    // 0x1805ad192: sub rcx, rbx
    rcx = t147;

    // 0x1805ad195: sub rcx, rsi
    rcx = v5637;

    // 0x1805ad198: sub rcx, rdx
    rcx = v5645;

    // 0x1805ad19b: sub rcx, r8
    rcx = v5653;

    // 0x1805ad1a8: add rdx, rcx
    rdx = t148;

    // 0x1805ad1ab: add rdi, qword ptr [rbp - 0x70]
    rdi = t149;

    // 0x1805ad1af: add rdi, r8
    rdi = v5679;

    // 0x1805ad1bc: add rcx, rdi
    rcx = t150;

    // 0x1805ad1c9: mov rsi, rax
    rsi = v5707;

    // 0x1805ad1d0: add rcx, rdx
    rcx = v5697;

    // 0x1805ad1d7: mov al, byte ptr [rbp - 1]
    rax = t151;

    // 0x1805ad1da: mov r15b, byte ptr [rbp - 4]
    r15 = t152;

    // 0x1805ad1de: or al, r15b
    rax = t153;

    // 0x1805ad1e1: mov r10b, byte ptr [rbp - 5]
    r10 = t154;

    // 0x1805ad1e5: or al, r10b
    rax = t155;

    // 0x1805ad1e8: mov cl, byte ptr [rbp - 2]
    rcx = t156;

    // 0x1805ad1ef: or cl, r14b
    rcx = t156;

    // 0x1805ad1f2: mov bl, byte ptr [rbp - 0xa]
    rbx = t157;

    // 0x1805ad1f5: or cl, bl
    rcx = t156;

    // 0x1805ad1f7: movzx eax, al
    rax = t158;

    // 0x1805ad1ff: mov r12, rcx
    r12 = v5796;

    // 0x1805ad206: mov rax, qword ptr [rbp - 0x48]
    rax = v3338;

    // 0x1805ad20a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3767;

    // 0x1805ad211: sub rax, rdx
    rax = v5816;

    // 0x1805ad214: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4974;

    // 0x1805ad218: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3260;

    // 0x1805ad222: or rsi, qword ptr [rbp - 0x18]
    rsi = v5353;

    // 0x1805ad22a: mov r8, rsi
    r8 = v5839;

    // 0x1805ad22d: or r8, qword ptr [rbp - 0x50]
    r8 = v5095;

    // 0x1805ad23b: mov rdi, rsi
    rdi = v5877;

    // 0x1805ad23e: or rdi, r12
    rdi = v5879;

    // 0x1805ad241: or rdi, r8
    rdi = v5881;

    // 0x1805ad244: imul rax, rdi
    rax = v5820;

    // 0x1805ad248: add rax, rdx
    rax = v5895;

    // 0x1805ad25a: mov r13, qword ptr [rbp - 0x90]
    r13 = v5071;

    // 0x1805ad261: or r13, qword ptr [rbp - 0x98]
    r13 = t159;

    // 0x1805ad289: or r13, qword ptr [rbp - 0xa0]
    r13 = t160;

    // 0x1805ad290: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3717;

    // 0x1805ad297: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3799;

    // 0x1805ad2a7: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2870;

    // 0x1805ad2ae: mov r13, qword ptr [rbp - 0x30]
    r13 = v5731;

    // 0x1805ad2bb: setne al
    rax = t161;

    // 0x1805ad2be: or al, dl
    rax = t162;

    // 0x1805ad2c0: movzx eax, al
    rax = t163;

    // 0x1805ad2c5: or r15b, r10b
    r15 = t164;

    // 0x1805ad2c8: or r15b, byte ptr [rbp - 1]
    r15 = t165;

    // 0x1805ad2d3: movzx ecx, r15b
    rcx = t166;

    // 0x1805ad2e6: mov r15, qword ptr [rbp - 0x100]
    r15 = v3351;

    // 0x1805ad2ed: mov rax, r15
    rax = v6111;

    // 0x1805ad2f3: mov rcx, rdx
    rcx = v6116;

    // 0x1805ad2f6: mov rbx, qword ptr [rbp - 0x108]
    rbx = v3364;

    // 0x1805ad2fd: mov rdx, rbx
    rdx = v6122;

    // 0x1805ad304: or rcx, rdx
    rcx = v6126;

    // 0x1805ad326: add rdx, r9
    rdx = v6145;

    // 0x1805ad329: add rdx, rcx
    rdx = v6139;

    // 0x1805ad32c: add rax, r15
    rax = v6111;

    // 0x1805ad346: mov r13, qword ptr [rbp - 0x88]
    r13 = v4381;

    // 0x1805ad35d: mov r9, qword ptr [rbp - 0x110]
    r9 = v3431;

    // 0x1805ad364: xor rcx, r9
    rcx = t167;

    // 0x1805ad367: mov rax, qword ptr [rbp - 0x118]
    rax = v3377;

    // 0x1805ad36e: sub rax, rcx
    rax = t168;

    // 0x1805ad371: imul rax, rdi
    rax = v6240;

    // 0x1805ad375: add rax, rcx
    rax = t169;

    // 0x1805ad37d: mov r15, qword ptr [rbp - 0x50]
    r15 = v5095;

    // 0x1805ad381: or rsi, r15
    rsi = v5877;

    // 0x1805ad384: or rsi, qword ptr [rbp - 0x78]
    rsi = v6273;

    // 0x1805ad388: mov rax, qword ptr [rbp - 0x128]
    rax = v3390;

    // 0x1805ad38f: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3459;

    // 0x1805ad396: sub rax, rdx
    rax = v6287;

    // 0x1805ad399: imul rsi, rax
    rsi = v6291;

    // 0x1805ad39d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3338;

    // 0x1805ad3a1: sub rcx, rdx
    rcx = v6303;

    // 0x1805ad3a4: sub rcx, rsi
    rcx = t170;

    // 0x1805ad3ac: add rcx, rsi
    rcx = v6299;

    // 0x1805ad3af: add rcx, rdx
    rcx = v6325;

    // 0x1805ad3c1: mov r14, qword ptr [rbp - 0x60]
    r14 = v3403;

    // 0x1805ad3c5: mov rcx, r14
    rcx = v6354;

    // 0x1805ad3c8: imul rcx, rsi
    rcx = t171;

    // 0x1805ad3cc: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4080;

    // 0x1805ad3d3: add rcx, rbx
    rcx = t172;

    // 0x1805ad3db: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4099;

    // 0x1805ad3e2: sub r10, rcx
    r10 = v6376;

    // 0x1805ad3f7: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4060;

    // 0x1805ad3fe: add r11, rcx
    r11 = v6399;

    // 0x1805ad404: sub rdx, r10
    rdx = v6409;

    // 0x1805ad42e: xor rdx, r9
    rdx = t173;

    // 0x1805ad431: lea rdi, [rbx + rdx]
    rdi = t174;

    // 0x1805ad435: imul rdx, rsi
    rdx = t175;

    // 0x1805ad439: mov rsi, r14
    rsi = v6354;

    // 0x1805ad43c: add rsi, rbx
    rsi = t176;

    // 0x1805ad43f: add rdx, rbx
    rdx = t177;

    // 0x1805ad442: sub rsi, rcx
    rsi = v6469;

    // 0x1805ad445: sub rdi, rcx
    rdi = v6461;

    // 0x1805ad448: sub rdx, rcx
    rdx = v6477;

    // 0x1805ad44b: mov rcx, rsi
    rcx = v6485;

    // 0x1805ad44e: sub rcx, r10
    rcx = v6509;

    // 0x1805ad451: sub rdi, r10
    rdi = v6493;

    // 0x1805ad454: sub rdx, r10
    rdx = v6501;

    // 0x1805ad457: add r11, r10
    r11 = v6401;

    // 0x1805ad45a: mov r10, qword ptr [rbp - 0x20]
    r10 = v4974;

    // 0x1805ad462: sub rcx, rax
    rcx = v6511;

    // 0x1805ad465: sub rdi, rax
    rdi = v6519;

    // 0x1805ad468: sub rdx, rax
    rdx = v6527;

    // 0x1805ad46b: add r11, rax
    r11 = v6535;

    // 0x1805ad472: sub rdi, rcx
    rdi = v6557;

    // 0x1805ad475: sub rdx, rcx
    rdx = v6565;

    // 0x1805ad478: add r11, rcx
    r11 = v6573;

    // 0x1805ad480: sub rdx, rdi
    rdx = v6593;

    // 0x1805ad483: add r11, rdi
    r11 = v6601;

    // 0x1805ad493: mov r14, qword ptr [rbp - 0x80]
    r14 = v5707;

    // 0x1805ad49b: add rax, rdx
    rax = v6631;

    // 0x1805ad4a6: mov r11, qword ptr [rbp - 0x68]
    r11 = v2818;

    // 0x1805ad4ad: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3418;

    // 0x1805ad4b4: mov rcx, rdx
    rcx = v6668;

    // 0x1805ad4b7: sub rcx, rax
    rcx = v6670;

    // 0x1805ad4be: or r8, r14
    r8 = v6680;

    // 0x1805ad4c1: imul r8, rcx
    r8 = v6672;

    // 0x1805ad4c5: add r8, rax
    r8 = v6694;

    // 0x1805ad4da: mov r9, r13
    r9 = v6210;

    // 0x1805ad4fa: imul edx, eax
    rdx = t178;

    // 0x1805ad4fd: xor rdx, rcx
    rdx = t179;

    // 0x1805ad500: mov rsi, rdx
    rsi = v6760;

    // 0x1805ad503: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5990;

    // 0x1805ad516: mov rcx, rax
    rcx = v6789;

    // 0x1805ad51d: or rdx, rcx
    rdx = v6798;

    // 0x1805ad520: mov rbx, rdx
    rbx = v6805;

    // 0x1805ad523: sub r11, rsi
    r11 = t180;

    // 0x1805ad526: mov r8, qword ptr [rbp - 0x38]
    r8 = v4656;

    // 0x1805ad52a: mov rcx, r8
    rcx = v6822;

    // 0x1805ad52d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4385;

    // 0x1805ad531: or rcx, rdi
    rcx = v6826;

    // 0x1805ad551: sub rax, rsi
    rax = t181;

    // 0x1805ad554: sub rax, rcx
    rax = v6872;

    // 0x1805ad557: add rax, rdx
    rax = v6880;

    // 0x1805ad55a: lea rdx, [rcx + rsi]
    rdx = v6767;

    // 0x1805ad55e: sub r11, rcx
    r11 = v6814;

    // 0x1805ad565: add rdx, rax
    rdx = v6896;

    // 0x1805ad568: mov rcx, r11
    rcx = v6898;

    // 0x1805ad56b: sub rcx, rax
    rcx = v6918;

    // 0x1805ad576: add rcx, rdx
    rcx = v6910;

    // 0x1805ad58e: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3444;

    // 0x1805ad5a5: mov rdx, r10
    rdx = v6543;

    // 0x1805ad5a8: mov rbx, r10
    rbx = v6543;

    // 0x1805ad5ab: or rdx, rdi
    rdx = v6826;

    // 0x1805ad5ae: or rdx, r15
    rdx = v6271;

    // 0x1805ad5b1: or rdx, qword ptr [rbp - 0x58]
    rdx = v5839;

    // 0x1805ad5b5: or rdx, r8
    rdx = v6822;

    // 0x1805ad5b8: mov r13, r8
    r13 = v6822;

    // 0x1805ad5cc: add rcx, rdx
    rcx = v7020;

    // 0x1805ad5e4: mov r9, qword ptr [rbp - 0x158]
    r9 = v2805;

    // 0x1805ad624: mov r11, qword ptr [rbp - 0x138]
    r11 = v4118;

    // 0x1805ad62b: sub rax, r11
    rax = t182;

    // 0x1805ad632: mov r10, qword ptr [rbp - 0x130]
    r10 = v4282;

    // 0x1805ad639: or r10, rdi
    r10 = v7108;

    // 0x1805ad64a: add rcx, rdx
    rcx = v7068;

    // 0x1805ad651: sub rdx, rcx
    rdx = v7088;

    // 0x1805ad654: add rsi, rdx
    rsi = v7078;

    // 0x1805ad65b: sub rdx, rsi
    rdx = v7135;

    // 0x1805ad65e: add rdx, r8
    rdx = v7117;

    // 0x1805ad661: add rcx, rdi
    rcx = v7119;

    // 0x1805ad664: add rcx, rsi
    rcx = v7151;

    // 0x1805ad671: add rsi, rcx
    rsi = v7187;

    // 0x1805ad678: add rsi, rdx
    rsi = v7189;

    // 0x1805ad683: add rax, r11
    rax = v7094;

    // 0x1805ad690: mov rcx, r10
    rcx = v7110;

    // 0x1805ad693: imul rcx, rdx
    rcx = t183;

    // 0x1805ad697: mov rsi, r9
    rsi = v7056;

    // 0x1805ad69a: add rcx, r9
    rcx = t184;

    // 0x1805ad69d: sub rsi, rax
    rsi = t185;

    // 0x1805ad6aa: add rdi, rsi
    rdi = t186;

    // 0x1805ad6ad: add rsi, qword ptr [rbp - 0xe8]
    rsi = t187;

    // 0x1805ad6b8: sub rsi, rdi
    rsi = v7264;

    // 0x1805ad6c5: add r8, rsi
    r8 = t188;

    // 0x1805ad6cc: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5617;

    // 0x1805ad6d3: sub rsi, rax
    rsi = t189;

    // 0x1805ad6d6: sub rsi, rdi
    rsi = v7300;

    // 0x1805ad6d9: sub rsi, r8
    rsi = v7308;

    // 0x1805ad6dc: mov r11, rsi
    r11 = v7316;

    // 0x1805ad6e9: add rsi, r11
    rsi = t190;

    // 0x1805ad6ec: add rax, qword ptr [rbp - 0x70]
    rax = t191;

    // 0x1805ad6f0: add rax, rdi
    rax = v7336;

    // 0x1805ad6f3: add rax, r8
    rax = v7344;

    // 0x1805ad700: add rdi, rax
    rdi = t192;

    // 0x1805ad707: add rdi, rsi
    rdi = v7362;

    // 0x1805ad712: mov r8, r10
    r8 = v7110;

    // 0x1805ad71f: imul r8, rax
    r8 = t193;

    // 0x1805ad72d: add rax, r8
    rax = t194;

    // 0x1805ad734: or r15, rbx
    r15 = v6982;

    // 0x1805ad737: sub r8, rax
    r8 = v7397;

    // 0x1805ad744: add rsi, r8
    rsi = t195;

    // 0x1805ad74b: sub r8, rsi
    r8 = v7422;

    // 0x1805ad758: add rdi, r8
    rdi = t196;

    // 0x1805ad760: sub r8, rdi
    r8 = v7444;

    // 0x1805ad763: add r8, rdx
    r8 = t197;

    // 0x1805ad76a: add rcx, rax
    rcx = v7238;

    // 0x1805ad76d: add rcx, rsi
    rcx = v7486;

    // 0x1805ad770: add rcx, rdi
    rcx = v7494;

    // 0x1805ad773: add rcx, r8
    rcx = v7502;

    // 0x1805ad780: add rax, rcx
    rax = t198;

    // 0x1805ad783: add rax, qword ptr [rbp - 0x30]
    rax = t199;

    // 0x1805ad78e: pop rbp
    rbp = v2057;

    // 0x1803b96ad: mov rsp, r12
    rsp = v6003;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5899;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6252;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6333;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6645;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6698;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6932;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7028;

    // 0x180390143: pop rax
    rax = v7616;

    // 0x18039025e: pop rbx
    rbx = v7596;

    // 0x18039025f: pop rax
    rax = v7694;

    // 0x1803901b4: pop rax
    rax = v7821;

    // 0x1813addb1: mov rax, qword ptr [r12]
    rax = v8248;

    // 0x1814f51f8: mov rbp, rsp
    rbp = v8354;

    // 0x1814f5202: mov rax, qword ptr [r12]
    rax = v8281;

    // 0x1814f520d: mov r9, qword ptr [r12 + 8]
    r9 = v7562;

    // 0x1814f5231: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v8315;

    // 0x1814f5259: mov r15, qword ptr [r12 + 0xc0]
    r15 = v7969;

    // 0x1814f5268: mov rdx, rcx
    rdx = v8460;

    // 0x1814f526b: mov rbx, rcx
    rbx = v8460;

    // 0x1814f5271: mov rcx, rdx
    rcx = v8466;

    // 0x1814f5274: mov r10, rdx
    r10 = v8466;

    // 0x1814f5287: mov rsi, qword ptr [r12 + 0x50]
    rsi = v7805;

    // 0x1814f528c: imul rdx, rdi
    rdx = v8488;

    // 0x1814f52a4: add rcx, qword ptr [r12 + 0x170]
    rcx = t200;

    // 0x1814f52b3: mov r11, qword ptr [r12 + 0x78]
    r11 = v7628;

    // 0x1814f52b8: mov rcx, qword ptr [r12 + 0x80]
    rcx = v7578;

    // 0x1814f52c7: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v7818;

    // 0x1814f52d6: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v7598;

    // 0x1814f52e2: mov rdx, qword ptr [r12 + 0x120]
    rdx = v7604;

    // 0x1814f52f1: mov rcx, qword ptr [r12 + 0x138]
    rcx = v7608;

    // 0x1814f5339: mov rcx, qword ptr [r12 + 0x198]
    rcx = v8300;

    // 0x1814f5363: mov rcx, r10
    rcx = v8476;

    // 0x1814f5376: imul rdx, rdi
    rdx = v8709;

    // 0x1814f539b: mov rax, r10
    rax = v8476;

    // 0x1814f53b2: imul rcx, rdi
    rcx = v8782;

    // 0x1814f53cd: mov rcx, r10
    rcx = v8476;

    // 0x1814f53e0: mov r14, rdx
    r14 = v8842;

    // 0x1814f5429: mov rax, rbx
    rax = v8464;

    // 0x1814f5447: imul rcx, rdi
    rcx = v8962;

    // 0x1814f5455: imul r14, rdi
    r14 = v8850;

    // 0x1814f5469: mov r9, rsi
    r9 = v8496;

    // 0x1814f546c: mov rdx, rsi
    rdx = v8496;

    // 0x1814f547a: mov r10, r11
    r10 = v8543;

    // 0x1814f547d: mov r12, r11
    r12 = v8543;

    // 0x1814f5484: mov r15, rsi
    r15 = v8496;

    // 0x1814f548b: mov rbx, r11
    rbx = v8543;

    // 0x1814f5598: mov r11, r15
    r11 = v9509;

    // 0x1814f55a2: mov rcx, r11
    rcx = v9527;

    // 0x1814f55a9: mov r14, r11
    r14 = v9527;

    // 0x1814f55bd: mov r12, r15
    r12 = v9509;

    // 0x1814f55c7: mov rcx, r12
    rcx = v9567;

    // 0x1814f55ce: mov r13, r12
    r13 = v9567;

    // 0x1814f5600: mov r11, r15
    r11 = v9509;

    // 0x1814f560a: mov rcx, r11
    rcx = v9645;

    // 0x1814f5611: mov r12, r11
    r12 = v9645;

    // 0x1814f5646: mov rcx, r15
    rcx = v9717;

    // 0x1814f564d: mov r11, r15
    r11 = v9717;

    // 0x1814f568f: mov r9, qword ptr [rbp - 0x38]
    r9 = v9029;

    // 0x1814f569b: mov r10, qword ptr [rbp - 0x10]
    r10 = v8476;

    // 0x1814f569f: sub r10, rsi
    r10 = v9835;

    // 0x1814f56a6: mov rdi, r10
    rdi = v9845;

    // 0x1814f56a9: imul rdi, qword ptr [rbp - 0x28]
    rdi = v9853;

    // 0x1814f56d1: mov rdx, rcx
    rdx = v9890;

    // 0x1814f56e5: mov rax, qword ptr [rbp - 0xb8]
    rax = v8458;

    // 0x1814f56ec: mov rcx, rax
    rcx = v9907;

    // 0x1814f5700: mov r13, rax
    r13 = v9907;

    // 0x1814f5703: mov r12, rax
    r12 = v9907;

    // 0x1814f571d: mov r14, qword ptr [rbp - 0xe0]
    r14 = v8558;

    // 0x1814f5724: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8802;

    // 0x1814f5736: sub r11, rsi
    r11 = v9999;

    // 0x1814f5755: add rsi, r12
    rsi = v9940;

    // 0x1814f575b: sub r10, r11
    r10 = v10046;

    // 0x1814f575e: add rsi, r11
    rsi = v10062;

    // 0x1814f577f: mov rdi, r8
    rdi = v8428;

    // 0x1814f57a6: mov r14, rdi
    r14 = v10115;

    // 0x1814f57ad: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v8496;

    // 0x1814f57c8: mov rax, qword ptr [rbp - 0x78]
    rax = v9812;

    // 0x1814f57d0: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8933;

    // 0x1814f57d7: sub rdi, r9
    rdi = v10198;

    // 0x1814f57dd: add r8, r9
    r8 = v10214;

    // 0x1814f57e0: mov r9, qword ptr [rbp - 0x28]
    r9 = v8456;

    // 0x1814f57e4: imul rdi, r9
    rdi = v10206;

    // 0x1814f580f: sub rdi, r15
    rdi = v10271;

    // 0x1814f5815: add r11, r15
    r11 = v10291;

    // 0x1814f5818: imul rdi, r9
    rdi = v10283;

    // 0x1814f581c: mov r15, r9
    r15 = v10230;

    // 0x1814f584a: add rsi, rdi
    rsi = v10353;

    // 0x1814f584d: mov r10, rsi
    r10 = v10372;

    // 0x1814f5850: mov r12, qword ptr [rbp - 0xb8]
    r12 = v8458;

    // 0x1814f5869: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9911;

    // 0x1814f5893: mov rdi, rdx
    rdi = v10449;

    // 0x1814f589d: imul rdi, r9
    rdi = v10453;

    // 0x1814f58d0: mov rbx, rdx
    rbx = v10449;

    // 0x1814f58d6: imul rbx, r9
    rbx = v10541;

    // 0x1814f58e8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8873;

    // 0x1814f58ec: mov rax, qword ptr [rbp - 0x18]
    rax = v8903;

    // 0x1814f58f0: mov rbx, qword ptr [rbp - 0x68]
    rbx = v9012;

    // 0x1814f5909: mov r14, rdx
    r14 = v10622;

    // 0x1814f5916: mov rax, qword ptr [rbp - 0xa0]
    rax = v8543;

    // 0x1814f591d: mov rbx, rax
    rbx = v10634;

    // 0x1814f5927: mov rcx, rbx
    rcx = v10645;

    // 0x1814f592e: mov rdx, rbx
    rdx = v10645;

    // 0x1814f5938: imul r14, r9
    r14 = v10630;

    // 0x1814f5954: mov r9, rax
    r9 = v10634;

    // 0x1814f595e: mov rcx, r9
    rcx = v10711;

    // 0x1814f5965: mov rbx, r9
    rbx = v10711;

    // 0x1814f5972: mov r14, rbx
    r14 = v10740;

    // 0x1814f597f: mov rbx, rax
    rbx = v10634;

    // 0x1814f5989: mov rcx, rbx
    rcx = v10760;

    // 0x1814f5990: mov r12, rbx
    r12 = v10760;

    // 0x1814f59a5: mov r9, qword ptr [rbp - 0x70]
    r9 = v10115;

    // 0x1814f59ba: mov rdi, r9
    rdi = v10806;

    // 0x1814f59bd: imul rdi, rcx
    rdi = v10824;

    // 0x1814f59cf: imul r9, rcx
    r9 = v10843;

    // 0x1814f59ed: mov r13, rcx
    r13 = v10877;

    // 0x1814f5a0e: mov rbx, rax
    rbx = v10634;

    // 0x1814f5a18: mov rcx, rbx
    rcx = v10919;

    // 0x1814f5a1f: mov r12, rbx
    r12 = v10919;

    // 0x1814f5a33: mov r14, qword ptr [rbp - 0x20]
    r14 = v8993;

    // 0x1814f5a3b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10078;

    // 0x1814f5a3f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v10332;

    // 0x1814f5a76: mov rcx, rax
    rcx = v11021;

    // 0x1814f5a7d: mov rdi, rax
    rdi = v11021;

    // 0x1814f5ac0: mov r12, qword ptr [rbp - 0x48]
    r12 = v8571;

    // 0x1814f5ac4: mov rax, r12
    rax = v11090;

    // 0x1814f5ace: mov rcx, rax
    rcx = v11101;

    // 0x1814f5ad5: mov rdx, rax
    rdx = v11101;

    // 0x1814f5aec: mov r8, r12
    r8 = v11090;

    // 0x1814f5af6: mov rcx, r8
    rcx = v11148;

    // 0x1814f5afd: mov rax, r8
    rax = v11148;

    // 0x1814f5b24: mov rsi, r13
    rsi = v10885;

    // 0x1814f5b32: mov rbx, qword ptr [rbp - 0x70]
    rbx = v10115;

    // 0x1814f5b38: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v9890;

    // 0x1814f5b42: sub r9, rsi
    r9 = v10845;

    // 0x1814f5b86: mov rsi, r12
    rsi = v11090;

    // 0x1814f5b90: mov rcx, rsi
    rcx = v11337;

    // 0x1814f5b97: mov r10, rsi
    r10 = v11337;

    // 0x1814f5bbd: mov r13, rcx
    r13 = v11400;

    // 0x1814f5bce: mov rsi, r12
    rsi = v11090;

    // 0x1814f5bd8: mov rcx, rsi
    rcx = v11426;

    // 0x1814f5bdf: mov r10, rsi
    r10 = v11426;

    // 0x1814f5c28: mov rdi, r12
    rdi = v11090;

    // 0x1814f5c32: mov rcx, rdi
    rcx = v11538;

    // 0x1814f5c39: mov r10, rdi
    r10 = v11538;

    // 0x1814f5c68: sub rax, r8
    rax = v11600;

    // 0x1814f5c91: mov rax, r9
    rax = v11258;

    // 0x1814f5c94: sub rax, rcx
    rax = v11657;

    // 0x1814f5ca1: mov r10, qword ptr [rbp - 0x30]
    r10 = v8597;

    // 0x1814f5ca5: mov r13, r10
    r13 = v11669;

    // 0x1814f5ca8: xor r13, r12
    r13 = t201;

    // 0x1814f5cab: imul r13, r12
    r13 = t202;

    // 0x1814f5caf: mov rcx, r13
    rcx = v11680;

    // 0x1814f5cb2: shr rcx, 0x3c
    rcx = t203;

    // 0x1814f5cb6: mov rdx, r13
    rdx = v11680;

    // 0x1814f5cb9: shr rdx, 0x20
    rdx = t204;

    // 0x1814f5cbd: shr rdx, cl
    rdx = t205;

    // 0x1814f5ccd: xor rdx, r13
    rdx = t206;

    // 0x1814f5cd0: imul rdx, r12
    rdx = t207;

    // 0x1814f5cde: mov r13, r10
    r13 = v11669;

    // 0x1814f5ce1: xor r13, r12
    r13 = t208;

    // 0x1814f5ce4: imul r13, r12
    r13 = t209;

    // 0x1814f5ce8: mov rcx, r13
    rcx = v11741;

    // 0x1814f5ceb: shr rcx, 0x3c
    rcx = t210;

    // 0x1814f5cef: mov rsi, r13
    rsi = v11741;

    // 0x1814f5cf2: shr rsi, 0x20
    rsi = t211;

    // 0x1814f5cf6: shr rsi, cl
    rsi = t212;

    // 0x1814f5cf9: xor rsi, r13
    rsi = t213;

    // 0x1814f5cfc: imul rsi, r12
    rsi = t214;

    // 0x1814f5d00: xor rdx, rsi
    rdx = t215;

    // 0x1814f5d0d: xor r12, rdx
    r12 = t216;

    // 0x1814f5d1a: mov rax, r10
    rax = v11669;

    // 0x1814f5d1d: xor rax, rdx
    rax = t217;

    // 0x1814f5d20: imul rax, rdx
    rax = t218;

    // 0x1814f5d24: mov rcx, rax
    rcx = v11808;

    // 0x1814f5d27: shr rcx, 0x3c
    rcx = t219;

    // 0x1814f5d2b: mov r13, rax
    r13 = v11808;

    // 0x1814f5d2e: shr r13, 0x20
    r13 = t220;

    // 0x1814f5d32: shr r13, cl
    r13 = t221;

    // 0x1814f5d35: xor r13, rax
    r13 = t222;

    // 0x1814f5d38: imul r13, rdx
    r13 = t223;

    // 0x1814f5d3c: xor r13, rsi
    r13 = t224;

    // 0x1814f5d49: xor rax, r13
    rax = t225;

    // 0x1814f5d4e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10044;

    // 0x1814f5d5f: or rax, r12
    rax = t226;

    // 0x1814f5d62: sete bl
    rbx = t227;

    // 0x1814f5d6f: mov r12, r10
    r12 = v11669;

    // 0x1814f5d72: xor r12, rax
    r12 = t228;

    // 0x1814f5d75: imul r12, rax
    r12 = t229;

    // 0x1814f5d79: mov rcx, r12
    rcx = v11912;

    // 0x1814f5d7c: shr rcx, 0x3c
    rcx = t230;

    // 0x1814f5d80: mov r13, r12
    r13 = v11912;

    // 0x1814f5d83: shr r13, 0x20
    r13 = t231;

    // 0x1814f5d87: shr r13, cl
    r13 = t232;

    // 0x1814f5d8a: xor r13, r12
    r13 = t233;

    // 0x1814f5d8d: imul r13, rax
    r13 = t234;

    // 0x1814f5d93: xor r13, rsi
    r13 = t235;

    // 0x1814f5da5: mov rax, qword ptr [rbp - 0x90]
    rax = v10422;

    // 0x1814f5dac: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10463;

    // 0x1814f5db3: mov rax, qword ptr [rcx + rax]
    rax = v10380;

    // 0x1814f5dbe: mov rax, qword ptr [rbp - 0x118]
    rax = v10512;

    // 0x1814f5dc5: mov rcx, qword ptr [rbp - 0x110]
    rcx = v10549;

    // 0x1814f5dcc: mov r15, qword ptr [rcx + rax]
    r15 = v10380;

    // 0x1814f5dd0: sete dl
    rdx = t236;

    // 0x1814f5ddd: xor r10, rax
    r10 = t237;

    // 0x1814f5de0: imul r10, rax
    r10 = t238;

    // 0x1814f5de4: mov rcx, r10
    rcx = v12017;

    // 0x1814f5de7: shr rcx, 0x3c
    rcx = t239;

    // 0x1814f5deb: mov r13, r10
    r13 = v12017;

    // 0x1814f5dee: shr r13, 0x20
    r13 = t240;

    // 0x1814f5df2: shr r13, cl
    r13 = t241;

    // 0x1814f5df5: xor r13, r10
    r13 = t242;

    // 0x1814f5df8: imul r13, rax
    r13 = t243;

    // 0x1814f5dfc: xor r13, rsi
    r13 = t244;

    // 0x1814f5dff: add r13, r9
    r13 = t245;

    // 0x1814f5e02: sub r13, r8
    r13 = v12064;

    // 0x1814f5e05: sub r13, rdi
    r13 = v12072;

    // 0x1814f5e08: sub r13, r11
    r13 = v12080;

    // 0x1814f5e15: add rax, r13
    rax = t246;

    // 0x1814f5e1d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10828;

    // 0x1814f5e28: add rcx, qword ptr [rbp - 0x100]
    rcx = v12117;

    // 0x1814f5e2f: add rcx, qword ptr [rbp - 0xf0]
    rcx = v12125;

    // 0x1814f5e36: add rcx, r11
    rcx = v12133;

    // 0x1814f5e3d: mov r8, rdx
    r8 = v12108;

    // 0x1814f5e51: add rcx, rax
    rcx = v12168;

    // 0x1814f5e58: mov rax, qword ptr [rbp - 0x98]
    rax = v10604;

    // 0x1814f5e5f: mov rcx, qword ptr [rbp - 0x120]
    rcx = v10674;

    // 0x1814f5e66: mov rcx, qword ptr [rcx + rax]
    rcx = v10380;

    // 0x1814f5e71: mov r9, qword ptr [rbp - 0x70]
    r9 = v10115;

    // 0x1814f5e84: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9812;

    // 0x1814f5e93: add rcx, rdx
    rcx = v12199;

    // 0x1814f5e9d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8389;

    // 0x1814f5ea4: sub rdx, r15
    rdx = t247;

    // 0x1814f5ea7: mov rdi, qword ptr [rbp - 0x10]
    rdi = v11875;

    // 0x1814f5eab: or rdi, r8
    rdi = v12153;

    // 0x1814f5ec8: or rcx, rdi
    rcx = v12314;

    // 0x1814f5ecf: mov rax, rdx
    rax = v12254;

    // 0x1814f5ed2: imul rax, rcx
    rax = v12334;

    // 0x1814f5ed6: add rax, r15
    rax = t248;

    // 0x1814f5ee0: mov r8, rsi
    r8 = v12216;

    // 0x1814f5ee3: mov r14, rsi
    r14 = v12216;

    // 0x1814f5ee6: mov r12, qword ptr [rbp - 0x140]
    r12 = v8402;

    // 0x1814f5f09: mov rax, r8
    rax = v12365;

    // 0x1814f5f0f: mov rdi, rax
    rdi = v12379;

    // 0x1814f5f12: add rdx, rcx
    rdx = v12371;

    // 0x1814f5f15: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v8415;

    // 0x1814f5f24: add r11, rdx
    r11 = v12386;

    // 0x1814f5f27: add rdi, r12
    rdi = v12363;

    // 0x1814f5f40: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8456;

    // 0x1814f5f4b: mov rcx, rdx
    rcx = v12471;

    // 0x1814f5f66: mov rax, r12
    rax = v12363;

    // 0x1814f5f6c: mov r9, rax
    r9 = v12490;

    // 0x1814f5f6f: add rdx, r15
    rdx = v12482;

    // 0x1814f5f76: add rsi, rdx
    rsi = v12497;

    // 0x1814f5f91: mov rax, r8
    rax = v12365;

    // 0x1814f5f97: mov r8, rax
    r8 = v12527;

    // 0x1814f5f9a: add rdx, r15
    rdx = v12519;

    // 0x1814f5fa1: add r14, rdx
    r14 = v12534;

    // 0x1814f5fa4: add r9, rax
    r9 = v12527;

    // 0x1814f5fb6: add rdi, r9
    rdi = v12585;

    // 0x1814f5fc5: mov r13, qword ptr [rbp - 0xb0]
    r13 = v9890;

    // 0x1814f5fd2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11400;

    // 0x1814f5ff4: mov rax, r12
    rax = v12363;

    // 0x1814f5ffa: add rdx, rbx
    rdx = v12647;

    // 0x1814f5ffd: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v8415;

    // 0x1814f6008: add rbx, rdx
    rbx = v12660;

    // 0x1814f600b: mov r15, rbx
    r15 = v12674;

    // 0x1814f6014: or rcx, rdx
    rcx = v12686;

    // 0x1814f6017: sub r8, r9
    r8 = v12532;

    // 0x1814f601a: sbb r14, rsi
    r14 = v12546;

    // 0x1814f601d: add rax, r8
    rax = v12700;

    // 0x1814f602b: mov r13, qword ptr [rbp - 0x138]
    r13 = v8244;

    // 0x1814f6032: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12176;

    // 0x1814f603a: add rdi, rax
    rdi = v12736;

    // 0x1814f6040: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v12340;

    // 0x1814f604f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v12108;

    // 0x1814f6053: or rsi, r10
    rsi = v12784;

    // 0x1814f6056: sub r8, rax
    r8 = v12700;

    // 0x1814f6059: sbb r14, r15
    r14 = v12708;

    // 0x1814f6064: add r8, rdi
    r8 = v12755;

    // 0x1814f607c: mov rdi, qword ptr [rbp - 0x148]
    rdi = v8545;

    // 0x1814f6095: mov rsi, rdi
    rsi = v12864;

    // 0x1814f6098: mov r15, rdi
    r15 = v12864;

    // 0x1814f609b: mov rdi, qword ptr [rbp - 0x128]
    rdi = v10099;

    // 0x1814f60b3: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9812;

    // 0x1814f60bb: sub r9, r11
    r9 = v12890;

    // 0x1814f60cd: add r11, qword ptr [rbp - 0x130]
    r11 = v10353;

    // 0x1814f60d4: mov rsi, qword ptr [rbp - 0x58]
    rsi = v11210;

    // 0x1814f60d8: or rsi, qword ptr [rbp - 0x68]
    rsi = v10806;

    // 0x1814f60dc: imul rax, rsi
    rax = v12916;

    // 0x1814f60e9: mov rdi, qword ptr [rbp - 0x48]
    rdi = v11622;

    // 0x1814f60ed: or rdi, qword ptr [rbp - 0x60]
    rdi = v11276;

    // 0x1814f60f5: sub r9, r8
    r9 = v12977;

    // 0x1814f60f8: add r11, r8
    r11 = v12985;

    // 0x1814f60fb: mov r12, qword ptr [rbp - 0x10]
    r12 = v12264;

    // 0x1814f6103: add r11, r9
    r11 = v13014;

    // 0x1814f6117: mov rax, qword ptr [rbp - 0xb8]
    rax = v8458;

    // 0x1814f614a: mov r11, qword ptr [rbp - 0x150]
    r11 = v8584;

    // 0x1814f6151: sub r11, r15
    r11 = t249;

    // 0x1814f6154: mov r8, rsi
    r8 = v12958;

    // 0x1814f6157: or r8, rdi
    r8 = v13091;

    // 0x1814f615a: imul r11, r8
    r11 = v13083;

    // 0x1814f615e: or r8, r12
    r8 = v13093;

    // 0x1814f6161: or r8, rcx
    r8 = v13104;

    // 0x1814f6164: imul rax, r8
    rax = v13063;

    // 0x1814f6172: mov rax, qword ptr [rbp - 0xe0]
    rax = v8558;

    // 0x1814f6179: mov r9, qword ptr [rbp - 0x88]
    r9 = v11987;

    // 0x1814f6180: sub rax, r9
    rax = t250;

    // 0x1814f6183: imul rax, qword ptr [rbp - 0x50]
    rax = v13145;

    // 0x1814f6188: add rax, r9
    rax = t251;

    // 0x1814f618b: mov r14, rax
    r14 = v13157;

    // 0x1814f618e: mov rbx, qword ptr [rbp - 0x158]
    rbx = v8662;

    // 0x1814f6198: sub rbx, r11
    rbx = t252;

    // 0x1814f619f: add rbx, r11
    rbx = v13100;

    // 0x1814f61a2: add rbx, r15
    rbx = t253;

    // 0x1814f61af: mov r15, qword ptr [rbp - 0x160]
    r15 = v8623;

    // 0x1814f61be: mov rax, qword ptr [rbp - 0x168]
    rax = v8610;

    // 0x1814f61cf: or r10, rdx
    r10 = v12686;

    // 0x1814f61d2: or r10, qword ptr [rbp - 0x20]
    r10 = v12627;

    // 0x1814f61d6: or r10, qword ptr [rbp - 0x28]
    r10 = v12478;

    // 0x1814f61da: or r10, qword ptr [rbp - 0x30]
    r10 = v13256;

    // 0x1814f61de: or r10, rcx
    r10 = v13263;

    // 0x1814f61e1: imul rax, r10
    rax = v13223;

    // 0x1814f61e5: mov r14, rax
    r14 = v13277;

    // 0x1814f61e8: mov rax, r10
    rax = v13270;

    // 0x1814f61eb: mul r15
    rax = v13211;

    // 0x1814f61ee: add rdx, r14
    rdx = v13281;

    // 0x1814f61f7: mov r12, r13
    r12 = v12740;

    // 0x1814f6219: add rax, qword ptr [rbp - 0x170]
    rax = t254;

    // 0x1814f6220: imul rax, r8
    rax = v13351;

    // 0x1814f622e: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v8496;

    // 0x1814f6246: add r8, rax
    r8 = t255;

    // 0x1814f625a: mov rdx, qword ptr [rbp - 0x178]
    rdx = v8649;

    // 0x1814f6269: mov rax, qword ptr [rbp - 0x180]
    rax = v8636;

    // 0x1814f6273: imul rax, r10
    rax = v13418;

    // 0x1814f6277: mov r11, rax
    r11 = v13426;

    // 0x1814f627a: mov rax, r10
    rax = v13270;

    // 0x1814f627d: mul rdx
    rax = v13406;

    // 0x1814f6280: add rdx, r11
    rdx = v13430;

    // 0x1814f62a1: add rax, qword ptr [rbp - 0x90]
    rax = v13485;

    // 0x1814f62a8: imul rax, rsi
    rax = v13487;

    // 0x1814f62ac: mov rdx, qword ptr [rbp - 0x98]
    rdx = v12233;

    // 0x1814f62cd: mov r10, qword ptr [rbp - 0x78]
    r10 = v9812;

    // 0x1814f62d5: add rax, rdx
    rax = v13495;

    // 0x1814f62e9: add rdx, rcx
    rdx = v13537;

    // 0x1814f6301: mov r9, qword ptr [rbp - 0xe8]
    r9 = v8376;

    // 0x1814f6308: lea rdx, [rcx + r9]
    rdx = v13574;

    // 0x1814f6319: imul rax, qword ptr [rbp - 0x68]
    rax = v13580;

    // 0x1814f631e: mov r8, qword ptr [rbp - 0xa8]
    r8 = v10849;

    // 0x1814f6351: sub rcx, rdx
    rcx = v13641;

    // 0x1814f636f: add rax, rcx
    rax = v13588;

    // 0x1814f6372: add rax, rdx
    rax = v13673;

    // 0x1814f6386: add rcx, r8
    rcx = v13691;

    // 0x1814f63ac: add rcx, rbx
    rcx = v13365;

    // 0x1814f63c8: sub rcx, rdx
    rcx = v13756;

    // 0x1814f63dd: add rax, r9
    rax = v13574;

    // 0x1814f63e0: add rax, rdx
    rax = v13786;

    // 0x1814f63f0: add rcx, r8
    rcx = v13804;

    // 0x1814f640b: imul rdx, rsi
    rdx = v13833;

    // 0x1814f6420: imul rcx, rsi
    rcx = v13847;

    // 0x1814f6435: sub rcx, rax
    rcx = v13855;

    // 0x1814f6438: mov rsi, rcx
    rsi = v13873;

    // 0x1814f6450: add rdx, rax
    rdx = v13897;

    // 0x1814f6453: add rdx, rcx
    rdx = v13905;

    // 0x1814f646e: pop rbp
    rbp = v7618;

    // 0x1814f51f8: mov rbp, rsp
    rbp = v13952;

    // 0x1814f5202: mov rax, qword ptr [r12]
    rax = v12742;

    // 0x1814f520d: mov r9, qword ptr [r12 + 8]
    r9 = v12771;

    // 0x1814f5219: mov rax, qword ptr [r12 + 0x18]
    rax = v12824;

    // 0x1814f5225: mov rax, qword ptr [r12 + 0x20]
    rax = v12832;

    // 0x1814f5231: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v13703;

    // 0x1814f5259: mov r15, qword ptr [r12 + 0xc0]
    r15 = v13122;

    // 0x1814f5268: mov rdx, rcx
    rdx = v14058;

    // 0x1814f526b: mov rbx, rcx
    rbx = v14058;

    // 0x1814f5271: mov rcx, rdx
    rcx = v14064;

    // 0x1814f5274: mov r10, rdx
    r10 = v14064;

    // 0x1814f5287: mov rsi, qword ptr [r12 + 0x50]
    rsi = v7805;

    // 0x1814f528c: imul rdx, rdi
    rdx = v14086;

    // 0x1814f52a4: add rcx, qword ptr [r12 + 0x170]
    rcx = t256;

    // 0x1814f52b3: mov r11, qword ptr [r12 + 0x78]
    r11 = v7628;

    // 0x1814f52b8: mov rcx, qword ptr [r12 + 0x80]
    rcx = v13028;

    // 0x1814f52c7: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v13165;

    // 0x1814f52d6: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v7598;

    // 0x1814f52e2: mov rdx, qword ptr [r12 + 0x120]
    rdx = v13197;

    // 0x1814f52f1: mov rcx, qword ptr [r12 + 0x138]
    rcx = v7608;

    // 0x1814f52fd: mov rcx, qword ptr [r12 + 0x148]
    rcx = v13306;

    // 0x1814f530c: mov rcx, qword ptr [r12 + 0x140]
    rcx = v13298;

    // 0x1814f531b: mov rcx, qword ptr [r12 + 0x188]
    rcx = v13455;

    // 0x1814f532a: mov rcx, qword ptr [r12 + 0x180]
    rcx = v13447;

    // 0x1814f5339: mov rcx, qword ptr [r12 + 0x198]
    rcx = v13549;

    // 0x1814f5363: mov rcx, r10
    rcx = v14074;

    // 0x1814f5376: imul rdx, rdi
    rdx = v14307;

    // 0x1814f539b: mov rax, r10
    rax = v14074;

    // 0x1814f53b2: imul rcx, rdi
    rcx = v14380;

    // 0x1814f53cd: mov rcx, r10
    rcx = v14074;

    // 0x1814f53e0: mov r14, rdx
    r14 = v14440;

    // 0x1814f5429: mov rax, rbx
    rax = v14062;

    // 0x1814f5447: imul rcx, rdi
    rcx = v14560;

    // 0x1814f5455: imul r14, rdi
    r14 = v14448;

    // 0x1814f5469: mov r9, rsi
    r9 = v14094;

    // 0x1814f546c: mov rdx, rsi
    rdx = v14094;

    // 0x1814f547a: mov r10, r11
    r10 = v14141;

    // 0x1814f547d: mov r12, r11
    r12 = v14141;

    // 0x1814f5484: mov r15, rsi
    r15 = v14094;

    // 0x1814f548b: mov rbx, r11
    rbx = v14141;

    // 0x1814f5598: mov r11, r15
    r11 = v15107;

    // 0x1814f55a2: mov rcx, r11
    rcx = v15125;

    // 0x1814f55a9: mov r14, r11
    r14 = v15125;

    // 0x1814f55bd: mov r12, r15
    r12 = v15107;

    // 0x1814f55c7: mov rcx, r12
    rcx = v15165;

    // 0x1814f55ce: mov r13, r12
    r13 = v15165;

    // 0x1814f5600: mov r11, r15
    r11 = v15107;

    // 0x1814f560a: mov rcx, r11
    rcx = v15243;

    // 0x1814f5611: mov r12, r11
    r12 = v15243;

    // 0x1814f5646: mov rcx, r15
    rcx = v15315;

    // 0x1814f564d: mov r11, r15
    r11 = v15315;

    // 0x1814f568f: mov r9, qword ptr [rbp - 0x38]
    r9 = v14627;

    // 0x1814f569b: mov r10, qword ptr [rbp - 0x10]
    r10 = v14074;

    // 0x1814f569f: sub r10, rsi
    r10 = v15433;

    // 0x1814f56a6: mov rdi, r10
    rdi = v15443;

    // 0x1814f56a9: imul rdi, qword ptr [rbp - 0x28]
    rdi = v15451;

    // 0x1814f56d1: mov rdx, rcx
    rdx = v15488;

    // 0x1814f56e5: mov rax, qword ptr [rbp - 0xb8]
    rax = v14056;

    // 0x1814f56ec: mov rcx, rax
    rcx = v15505;

    // 0x1814f5700: mov r13, rax
    r13 = v15505;

    // 0x1814f5703: mov r12, rax
    r12 = v15505;

    // 0x1814f571d: mov r14, qword ptr [rbp - 0xe0]
    r14 = v14156;

    // 0x1814f5724: mov rcx, qword ptr [rbp - 0x40]
    rcx = v14400;

    // 0x1814f5736: sub r11, rsi
    r11 = v15597;

    // 0x1814f573c: imul r11, rdx
    r11 = v15613;

    // 0x1814f5755: add rsi, r12
    rsi = v15538;

    // 0x1814f577f: mov rdi, r8
    rdi = v14026;

    // 0x1814f57a6: mov r14, rdi
    r14 = v15713;

    // 0x1814f57ad: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v14094;

    // 0x1814f57c8: mov rax, qword ptr [rbp - 0x78]
    rax = v15410;

    // 0x1814f57d0: mov rcx, qword ptr [rbp - 0x58]
    rcx = v14531;

    // 0x1814f57d7: sub rdi, r9
    rdi = v15796;

    // 0x1814f57dd: add r8, r9
    r8 = v15812;

    // 0x1814f57e0: mov r9, qword ptr [rbp - 0x28]
    r9 = v14054;

    // 0x1814f57e4: imul rdi, r9
    rdi = v15804;

    // 0x1814f580f: sub rdi, r15
    rdi = v15869;

    // 0x1814f5815: add r11, r15
    r11 = v15889;

    // 0x1814f5818: imul rdi, r9
    rdi = v15881;

    // 0x1814f581c: mov r15, r9
    r15 = v15828;

    // 0x1814f582e: imul rsi, qword ptr [rbp - 0xb0]
    rsi = v15736;

    // 0x1814f584d: mov r10, rsi
    r10 = v15970;

    // 0x1814f5850: mov r12, qword ptr [rbp - 0xb8]
    r12 = v14056;

    // 0x1814f5869: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v15509;

    // 0x1814f5893: mov rdi, rdx
    rdi = v16047;

    // 0x1814f58d0: mov rbx, rdx
    rbx = v16047;

    // 0x1814f58e8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v14471;

    // 0x1814f58ec: mov rax, qword ptr [rbp - 0x18]
    rax = v14501;

    // 0x1814f58f0: mov rbx, qword ptr [rbp - 0x68]
    rbx = v14610;

    // 0x1814f5909: mov r14, rdx
    r14 = v16220;

    // 0x1814f5916: mov rax, qword ptr [rbp - 0xa0]
    rax = v14141;

    // 0x1814f591d: mov rbx, rax
    rbx = v16232;

    // 0x1814f5927: mov rcx, rbx
    rcx = v16243;

    // 0x1814f592e: mov rdx, rbx
    rdx = v16243;

    // 0x1814f5954: mov r9, rax
    r9 = v16232;

    // 0x1814f595e: mov rcx, r9
    rcx = v16309;

    // 0x1814f5965: mov rbx, r9
    rbx = v16309;

    // 0x1814f5972: mov r14, rbx
    r14 = v16338;

    // 0x1814f597f: mov rbx, rax
    rbx = v16232;

    // 0x1814f5989: mov rcx, rbx
    rcx = v16358;

    // 0x1814f5990: mov r12, rbx
    r12 = v16358;

    // 0x1814f59a5: mov r9, qword ptr [rbp - 0x70]
    r9 = v15713;

    // 0x1814f59ba: mov rdi, r9
    rdi = v16404;

    // 0x1814f59bd: imul rdi, rcx
    rdi = v16422;

    // 0x1814f59cf: imul r9, rcx
    r9 = v16441;

    // 0x1814f59ed: mov r13, rcx
    r13 = v16475;

    // 0x1814f5a0e: mov rbx, rax
    rbx = v16232;

    // 0x1814f5a18: mov rcx, rbx
    rcx = v16517;

    // 0x1814f5a1f: mov r12, rbx
    r12 = v16517;

    // 0x1814f5a33: mov r14, qword ptr [rbp - 0x20]
    r14 = v14591;

    // 0x1814f5a3b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v15676;

    // 0x1814f5a3f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v15930;

    // 0x1814f5a76: mov rcx, rax
    rcx = v16619;

    // 0x1814f5a7d: mov rdi, rax
    rdi = v16619;

    // 0x1814f5ac0: mov r12, qword ptr [rbp - 0x48]
    r12 = v14169;

    // 0x1814f5ac4: mov rax, r12
    rax = v16688;

    // 0x1814f5ace: mov rcx, rax
    rcx = v16699;

    // 0x1814f5ad5: mov rdx, rax
    rdx = v16699;

    // 0x1814f5aec: mov r8, r12
    r8 = v16688;

    // 0x1814f5af6: mov rcx, r8
    rcx = v16746;

    // 0x1814f5afd: mov rax, r8
    rax = v16746;

    // 0x1814f5b24: mov rsi, r13
    rsi = v16483;

    // 0x1814f5b32: mov rbx, qword ptr [rbp - 0x70]
    rbx = v15713;

    // 0x1814f5b38: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v15488;

    // 0x1814f5b42: sub r9, rsi
    r9 = v16443;

    // 0x1814f5b59: imul r8, rcx
    r8 = v16866;

    // 0x1814f5b86: mov rsi, r12
    rsi = v16688;

    // 0x1814f5b90: mov rcx, rsi
    rcx = v16935;

    // 0x1814f5b97: mov r10, rsi
    r10 = v16935;

    // 0x1814f5bbd: mov r13, rcx
    r13 = v16998;

    // 0x1814f5bce: mov rsi, r12
    rsi = v16688;

    // 0x1814f5bd8: mov rcx, rsi
    rcx = v17024;

    // 0x1814f5bdf: mov r10, rsi
    r10 = v17024;

    // 0x1814f5c28: mov rdi, r12
    rdi = v16688;

    // 0x1814f5c32: mov rcx, rdi
    rcx = v17136;

    // 0x1814f5c39: mov r10, rdi
    r10 = v17136;

    // 0x1814f5c86: lea rcx, [r8 + rdi]
    rcx = v16887;

    // 0x1814f5c91: mov rax, r9
    rax = v16856;

    // 0x1814f5ca1: mov r10, qword ptr [rbp - 0x30]
    r10 = v14195;

    // 0x1814f5ca5: mov r13, r10
    r13 = v17267;

    // 0x1814f5ca8: xor r13, r12
    r13 = t257;

    // 0x1814f5cab: imul r13, r12
    r13 = t258;

    // 0x1814f5caf: mov rcx, r13
    rcx = v17278;

    // 0x1814f5cb2: shr rcx, 0x3c
    rcx = t259;

    // 0x1814f5cb6: mov rdx, r13
    rdx = v17278;

    // 0x1814f5cb9: shr rdx, 0x20
    rdx = t260;

    // 0x1814f5cbd: shr rdx, cl
    rdx = t261;

    // 0x1814f5ccd: xor rdx, r13
    rdx = t262;

    // 0x1814f5cd0: imul rdx, r12
    rdx = t263;

    // 0x1814f5cde: mov r13, r10
    r13 = v17267;

    // 0x1814f5ce1: xor r13, r12
    r13 = t264;

    // 0x1814f5ce4: imul r13, r12
    r13 = t265;

    // 0x1814f5ce8: mov rcx, r13
    rcx = v17339;

    // 0x1814f5ceb: shr rcx, 0x3c
    rcx = t266;

    // 0x1814f5cef: mov rsi, r13
    rsi = v17339;

    // 0x1814f5cf2: shr rsi, 0x20
    rsi = t267;

    // 0x1814f5cf6: shr rsi, cl
    rsi = t268;

    // 0x1814f5cf9: xor rsi, r13
    rsi = t269;

    // 0x1814f5cfc: imul rsi, r12
    rsi = t270;

    // 0x1814f5d00: xor rdx, rsi
    rdx = t271;

    // 0x1814f5d0d: xor r12, rdx
    r12 = t272;

    // 0x1814f5d1a: mov rax, r10
    rax = v17267;

    // 0x1814f5d1d: xor rax, rdx
    rax = t273;

    // 0x1814f5d20: imul rax, rdx
    rax = t274;

    // 0x1814f5d24: mov rcx, rax
    rcx = v17406;

    // 0x1814f5d27: shr rcx, 0x3c
    rcx = t275;

    // 0x1814f5d2b: mov r13, rax
    r13 = v17406;

    // 0x1814f5d2e: shr r13, 0x20
    r13 = t276;

    // 0x1814f5d32: shr r13, cl
    r13 = t277;

    // 0x1814f5d35: xor r13, rax
    r13 = t278;

    // 0x1814f5d38: imul r13, rdx
    r13 = t279;

    // 0x1814f5d3c: xor r13, rsi
    r13 = t280;

    // 0x1814f5d49: xor rax, r13
    rax = t281;

    // 0x1814f5d4e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v15642;

    // 0x1814f5d5f: or rax, r12
    rax = t282;

    // 0x1814f5d62: sete bl
    rbx = t283;

    // 0x1814f5d6f: mov r12, r10
    r12 = v17267;

    // 0x1814f5d72: xor r12, rax
    r12 = t284;

    // 0x1814f5d75: imul r12, rax
    r12 = t285;

    // 0x1814f5d79: mov rcx, r12
    rcx = v17510;

    // 0x1814f5d7c: shr rcx, 0x3c
    rcx = t286;

    // 0x1814f5d80: mov r13, r12
    r13 = v17510;

    // 0x1814f5d83: shr r13, 0x20
    r13 = t287;

    // 0x1814f5d87: shr r13, cl
    r13 = t288;

    // 0x1814f5d8a: xor r13, r12
    r13 = t289;

    // 0x1814f5d8d: imul r13, rax
    r13 = t290;

    // 0x1814f5d93: xor r13, rsi
    r13 = t291;

    // 0x1814f5da5: mov rax, qword ptr [rbp - 0x90]
    rax = v16020;

    // 0x1814f5dac: mov rcx, qword ptr [rbp - 0x88]
    rcx = v16061;

    // 0x1814f5dbe: mov rax, qword ptr [rbp - 0x118]
    rax = v16110;

    // 0x1814f5dc5: mov rcx, qword ptr [rbp - 0x110]
    rcx = v16147;

    // 0x1814f5dd0: sete dl
    rdx = t292;

    // 0x1814f5ddd: xor r10, rax
    r10 = t293;

    // 0x1814f5de0: imul r10, rax
    r10 = t294;

    // 0x1814f5de4: mov rcx, r10
    rcx = v17615;

    // 0x1814f5de7: shr rcx, 0x3c
    rcx = t295;

    // 0x1814f5deb: mov r13, r10
    r13 = v17615;

    // 0x1814f5dee: shr r13, 0x20
    r13 = t296;

    // 0x1814f5df2: shr r13, cl
    r13 = t297;

    // 0x1814f5df5: xor r13, r10
    r13 = t298;

    // 0x1814f5df8: imul r13, rax
    r13 = t299;

    // 0x1814f5dfc: xor r13, rsi
    r13 = t300;

    // 0x1814f5dff: add r13, r9
    r13 = t301;

    // 0x1814f5e02: sub r13, r8
    r13 = t302;

    // 0x1814f5e05: sub r13, rdi
    r13 = v17670;

    // 0x1814f5e08: sub r13, r11
    r13 = v17678;

    // 0x1814f5e15: add rax, r13
    rax = t303;

    // 0x1814f5e1d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v16426;

    // 0x1814f5e28: add rcx, qword ptr [rbp - 0x100]
    rcx = v17715;

    // 0x1814f5e36: add rcx, r11
    rcx = v17731;

    // 0x1814f5e3d: mov r8, rdx
    r8 = v17706;

    // 0x1814f5e51: add rcx, rax
    rcx = v17766;

    // 0x1814f5e58: mov rax, qword ptr [rbp - 0x98]
    rax = v16202;

    // 0x1814f5e5f: mov rcx, qword ptr [rbp - 0x120]
    rcx = v16272;

    // 0x1814f5e71: mov r9, qword ptr [rbp - 0x70]
    r9 = v15713;

    // 0x1814f5e84: mov rsi, qword ptr [rbp - 0x78]
    rsi = v15410;

    // 0x1814f5e93: add rcx, rdx
    rcx = v17816;

    // 0x1814f5e9d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v13987;

    // 0x1814f5ea4: sub rdx, r15
    rdx = v17850;

    // 0x1814f5ea7: mov rdi, qword ptr [rbp - 0x10]
    rdi = v17473;

    // 0x1814f5eab: or rdi, r8
    rdi = v17751;

    // 0x1814f5ec8: or rcx, rdi
    rcx = v17862;

    // 0x1814f5ecf: mov rax, rdx
    rax = v17852;

    // 0x1814f5ed6: add rax, r15
    rax = v17602;

    // 0x1814f5ee0: mov r8, rsi
    r8 = v17814;

    // 0x1814f5ee3: mov r14, rsi
    r14 = v17814;

    // 0x1814f5ee6: mov r12, qword ptr [rbp - 0x140]
    r12 = v14000;

    // 0x1814f5f09: mov rax, r8
    rax = v17963;

    // 0x1814f5f0f: mov rdi, rax
    rdi = v17977;

    // 0x1814f5f12: add rdx, rcx
    rdx = v17969;

    // 0x1814f5f15: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v14013;

    // 0x1814f5f24: add r11, rdx
    r11 = v17984;

    // 0x1814f5f27: add rdi, r12
    rdi = v17961;

    // 0x1814f5f40: mov rdx, qword ptr [rbp - 0x28]
    rdx = v14054;

    // 0x1814f5f4b: mov rcx, rdx
    rcx = v18069;

    // 0x1814f5f66: mov rax, r12
    rax = v17961;

    // 0x1814f5f6c: mov r9, rax
    r9 = v18088;

    // 0x1814f5f6f: add rdx, r15
    rdx = v18080;

    // 0x1814f5f76: add rsi, rdx
    rsi = v18095;

    // 0x1814f5f91: mov rax, r8
    rax = v17963;

    // 0x1814f5f97: mov r8, rax
    r8 = v18125;

    // 0x1814f5f9a: add rdx, r15
    rdx = v18117;

    // 0x1814f5fa1: add r14, rdx
    r14 = v18132;

    // 0x1814f5fa4: add r9, rax
    r9 = v18125;

    // 0x1814f5fb6: add rdi, r9
    rdi = v18183;

    // 0x1814f5fc5: mov r13, qword ptr [rbp - 0xb0]
    r13 = v15488;

    // 0x1814f5fd2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v16998;

    // 0x1814f5ff4: mov rax, r12
    rax = v17961;

    // 0x1814f5ffa: add rdx, rbx
    rdx = v18245;

    // 0x1814f5ffd: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v14013;

    // 0x1814f6008: add rbx, rdx
    rbx = v18258;

    // 0x1814f600b: mov r15, rbx
    r15 = v18272;

    // 0x1814f6014: or rcx, rdx
    rcx = v18284;

    // 0x1814f6017: sub r8, r9
    r8 = v18130;

    // 0x1814f601a: sbb r14, rsi
    r14 = v18144;

    // 0x1814f601d: add rax, r8
    rax = v18298;

    // 0x1814f602b: mov r13, qword ptr [rbp - 0x138]
    r13 = v13314;

    // 0x1814f6032: mov rsi, qword ptr [rbp - 0x18]
    rsi = v17774;

    // 0x1814f603a: add rdi, rax
    rdi = v18334;

    // 0x1814f6040: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v17938;

    // 0x1814f604f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v17706;

    // 0x1814f6053: or rsi, r10
    rsi = v18382;

    // 0x1814f6056: sub r8, rax
    r8 = v18298;

    // 0x1814f6059: sbb r14, r15
    r14 = v18306;

    // 0x1814f6064: add r8, rdi
    r8 = v18353;

    // 0x1814f607c: mov rdi, qword ptr [rbp - 0x148]
    rdi = v14143;

    // 0x1814f6095: mov rsi, rdi
    rsi = v18462;

    // 0x1814f6098: mov r15, rdi
    r15 = v18462;

    // 0x1814f609b: mov rdi, qword ptr [rbp - 0x128]
    rdi = v15697;

    // 0x1814f60b3: mov rcx, qword ptr [rbp - 0x78]
    rcx = v15410;

    // 0x1814f60bb: sub r9, r11
    r9 = v18488;

    // 0x1814f60cd: add r11, qword ptr [rbp - 0x130]
    r11 = v15951;

    // 0x1814f60d4: mov rsi, qword ptr [rbp - 0x58]
    rsi = v16808;

    // 0x1814f60d8: or rsi, qword ptr [rbp - 0x68]
    rsi = v16404;

    // 0x1814f60dc: imul rax, rsi
    rax = v18514;

    // 0x1814f60e9: mov rdi, qword ptr [rbp - 0x48]
    rdi = v17220;

    // 0x1814f60ed: or rdi, qword ptr [rbp - 0x60]
    rdi = v16874;

    // 0x1814f60f1: imul r8, rdi
    r8 = v18567;

    // 0x1814f60fb: mov r12, qword ptr [rbp - 0x10]
    r12 = v17862;

    // 0x1814f6103: add r11, r9
    r11 = v18612;

    // 0x1814f6117: mov rax, qword ptr [rbp - 0xb8]
    rax = v14056;

    // 0x1814f614a: mov r11, qword ptr [rbp - 0x150]
    r11 = v14182;

    // 0x1814f6151: sub r11, r15
    r11 = t304;

    // 0x1814f6154: mov r8, rsi
    r8 = v18556;

    // 0x1814f615a: imul r11, r8
    r11 = v18681;

    // 0x1814f615e: or r8, r12
    r8 = v18691;

    // 0x1814f6161: or r8, rcx
    r8 = v18702;

    // 0x1814f6164: imul rax, r8
    rax = v18661;

    // 0x1814f6172: mov rax, qword ptr [rbp - 0xe0]
    rax = v14156;

    // 0x1814f6179: mov r9, qword ptr [rbp - 0x88]
    r9 = v17585;

    // 0x1814f6180: sub rax, r9
    rax = v18739;

    // 0x1814f6188: add rax, r9
    rax = v18741;

    // 0x1814f618b: mov r14, rax
    r14 = v18755;

    // 0x1814f618e: mov rbx, qword ptr [rbp - 0x158]
    rbx = v14260;

    // 0x1814f6198: sub rbx, r11
    rbx = t305;

    // 0x1814f619f: add rbx, r11
    rbx = v18698;

    // 0x1814f61a2: add rbx, r15
    rbx = t306;

    // 0x1814f61a5: pshufd xmm2, xmm1, 0xee
    zmm2 = 0x0;

    // 0x1814f61af: mov r15, qword ptr [rbp - 0x160]
    r15 = v14221;

    // 0x1814f61be: mov rax, qword ptr [rbp - 0x168]
    rax = v14208;

    // 0x1814f61cf: or r10, rdx
    r10 = v18284;

    // 0x1814f61d2: or r10, qword ptr [rbp - 0x20]
    r10 = v18840;

    // 0x1814f61da: or r10, qword ptr [rbp - 0x30]
    r10 = v18854;

    // 0x1814f61de: or r10, rcx
    r10 = v18861;

    // 0x1814f61e1: imul rax, r10
    rax = v18821;

    // 0x1814f61e5: mov r14, rax
    r14 = v18875;

    // 0x1814f61e8: mov rax, r10
    rax = v18868;

    // 0x1814f61eb: mul r15
    rax = v18809;

    // 0x1814f61ee: add rdx, r14
    rdx = v18879;

    // 0x1814f61f7: mov r12, r13
    r12 = v18338;

    // 0x1814f6219: add rax, qword ptr [rbp - 0x170]
    rax = t307;

    // 0x1814f6220: imul rax, r8
    rax = v18949;

    // 0x1814f622e: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v14094;

    // 0x1814f6246: add r8, rax
    r8 = t308;

    // 0x1814f625a: mov rdx, qword ptr [rbp - 0x178]
    rdx = v14247;

    // 0x1814f6269: mov rax, qword ptr [rbp - 0x180]
    rax = v14234;

    // 0x1814f6273: imul rax, r10
    rax = v19016;

    // 0x1814f6277: mov r11, rax
    r11 = v19024;

    // 0x1814f627a: mov rax, r10
    rax = v18868;

    // 0x1814f627d: mul rdx
    rax = v19004;

    // 0x1814f6280: add rdx, r11
    rdx = v19028;

    // 0x1814f62a1: add rax, qword ptr [rbp - 0x90]
    rax = v19083;

    // 0x1814f62a8: imul rax, rsi
    rax = v19085;

    // 0x1814f62ac: mov rdx, qword ptr [rbp - 0x98]
    rdx = v17831;

    // 0x1814f62cd: mov r10, qword ptr [rbp - 0x78]
    r10 = v15410;

    // 0x1814f62d5: add rax, rdx
    rax = v19093;

    // 0x1814f62e5: imul rcx, rdi
    rcx = v19109;

    // 0x1814f6301: mov r9, qword ptr [rbp - 0xe8]
    r9 = v13974;

    // 0x1814f6308: lea rdx, [rcx + r9]
    rdx = v19172;

    // 0x1814f6319: imul rax, qword ptr [rbp - 0x68]
    rax = v19178;

    // 0x1814f631e: mov r8, qword ptr [rbp - 0xa8]
    r8 = v16447;

    // 0x1814f6351: sub rcx, rdx
    rcx = v19239;

    // 0x1814f636f: add rax, rcx
    rax = v19186;

    // 0x1814f6372: add rax, rdx
    rax = v19271;

    // 0x1814f6382: imul r8, rdi
    r8 = v19257;

    // 0x1814f63ac: add rcx, rbx
    rcx = v18963;

    // 0x1814f63bc: imul rdx, qword ptr [rbp - 0x60]
    rdx = v19342;

    // 0x1814f63dd: add rax, r9
    rax = v19172;

    // 0x1814f63f0: add rcx, r8
    rcx = v19402;

    // 0x1814f640b: imul rdx, rsi
    rdx = v19431;

    // 0x1814f6420: imul rcx, rsi
    rcx = v19445;

    // 0x1814f6431: imul rax, rdi
    rax = v19459;

    // 0x1814f6438: mov rsi, rcx
    rsi = v19471;

    // 0x1814f6453: add rdx, rcx
    rdx = v19503;

    // 0x1814f646e: pop rbp
    rbp = v13947;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v19301;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v19410;

    // 0x180390c4e: mov rsp, r12
    rsp = v18912;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t309;
    zmm0 = t310;
    zmm0 = t311;
    zmm0 = t312;
    zmm0 = t313;
    zmm0 = t314;
    zmm0 = t315;

    // 0x180390c85: mov r12, rsp
    r12 = v20354;

    // 0x1814f51f8: mov rbp, rsp
    rbp = v20446;

    // 0x1814f51fb: sub rsp, 0x1a0
    rsp = 0x7fff001fecf0;

    // 0x1814f5202: mov rax, qword ptr [r12]
    rax = v20386;

    // 0x1814f5231: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v20407;

    // 0x1814f5268: mov rdx, rcx
    rdx = v20552;

    // 0x1814f526b: mov rbx, rcx
    rbx = v20552;

    // 0x1814f5271: mov rcx, rdx
    rcx = v20558;

    // 0x1814f5274: mov r10, rdx
    r10 = v20558;

    // 0x1814f528c: imul rdx, rdi
    rdx = v20580;

    // 0x1814f52a4: add rcx, qword ptr [r12 + 0x170]
    rcx = t316;

    // 0x1814f52e2: mov rdx, qword ptr [r12 + 0x120]
    rdx = v18795;

    // 0x1814f52f1: mov rcx, qword ptr [r12 + 0x138]
    rcx = v7608;

    // 0x1814f5363: mov rcx, r10
    rcx = v20568;

    // 0x1814f5376: imul rdx, rdi
    rdx = v20801;

    // 0x1814f539b: mov rax, r10
    rax = v20568;

    // 0x1814f53b2: imul rcx, rdi
    rcx = v20874;

    // 0x1814f53cd: mov rcx, r10
    rcx = v20568;

    // 0x1814f53e0: mov r14, rdx
    r14 = v20934;

    // 0x1814f5429: mov rax, rbx
    rax = v20556;

    // 0x1814f5447: imul rcx, rdi
    rcx = v21054;

    // 0x1814f5455: imul r14, rdi
    r14 = v20942;

    // 0x1814f5469: mov r9, rsi
    r9 = v20588;

    // 0x1814f546c: mov rdx, rsi
    rdx = v20588;

    // 0x1814f547a: mov r10, r11
    r10 = v20635;

    // 0x1814f547d: mov r12, r11
    r12 = v20635;

    // 0x1814f5484: mov r15, rsi
    r15 = v20588;

    // 0x1814f548b: mov rbx, r11
    rbx = v20635;

    // 0x1814f5598: mov r11, r15
    r11 = v21601;

    // 0x1814f55a2: mov rcx, r11
    rcx = v21619;

    // 0x1814f55a9: mov r14, r11
    r14 = v21619;

    // 0x1814f55bd: mov r12, r15
    r12 = v21601;

    // 0x1814f55c7: mov rcx, r12
    rcx = v21659;

    // 0x1814f55ce: mov r13, r12
    r13 = v21659;

    // 0x1814f5600: mov r11, r15
    r11 = v21601;

    // 0x1814f560a: mov rcx, r11
    rcx = v21737;

    // 0x1814f5611: mov r12, r11
    r12 = v21737;

    // 0x1814f5646: mov rcx, r15
    rcx = v21809;

    // 0x1814f564d: mov r11, r15
    r11 = v21809;

    // 0x1814f568f: mov r9, qword ptr [rbp - 0x38]
    r9 = v21121;

    // 0x1814f569b: mov r10, qword ptr [rbp - 0x10]
    r10 = v20568;

    // 0x1814f569f: sub r10, rsi
    r10 = v21927;

    // 0x1814f56a6: mov rdi, r10
    rdi = v21937;

    // 0x1814f56a9: imul rdi, qword ptr [rbp - 0x28]
    rdi = v21945;

    // 0x1814f56d1: mov rdx, rcx
    rdx = v21982;

    // 0x1814f56e5: mov rax, qword ptr [rbp - 0xb8]
    rax = v20550;

    // 0x1814f56ec: mov rcx, rax
    rcx = v21999;

    // 0x1814f5700: mov r13, rax
    r13 = v21999;

    // 0x1814f5703: mov r12, rax
    r12 = v21999;

    // 0x1814f571d: mov r14, qword ptr [rbp - 0xe0]
    r14 = v20650;

    // 0x1814f5724: mov rcx, qword ptr [rbp - 0x40]
    rcx = v20894;

    // 0x1814f5736: sub r11, rsi
    r11 = v22091;

    // 0x1814f573c: imul r11, rdx
    r11 = v22107;

    // 0x1814f5755: add rsi, r12
    rsi = v22032;

    // 0x1814f577f: mov rdi, r8
    rdi = v20520;

    // 0x1814f57a6: mov r14, rdi
    r14 = v22207;

    // 0x1814f57ad: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v20588;

    // 0x1814f57c8: mov rax, qword ptr [rbp - 0x78]
    rax = v21904;

    // 0x1814f57d0: mov rcx, qword ptr [rbp - 0x58]
    rcx = v21025;

    // 0x1814f57d7: sub rdi, r9
    rdi = v22290;

    // 0x1814f57dd: add r8, r9
    r8 = v22306;

    // 0x1814f57e0: mov r9, qword ptr [rbp - 0x28]
    r9 = v20548;

    // 0x1814f57e4: imul rdi, r9
    rdi = v22298;

    // 0x1814f580f: sub rdi, r15
    rdi = v22363;

    // 0x1814f5815: add r11, r15
    r11 = v22383;

    // 0x1814f5818: imul rdi, r9
    rdi = v22375;

    // 0x1814f581c: mov r15, r9
    r15 = v22322;

    // 0x1814f5826: imul r10, rdx
    r10 = v22162;

    // 0x1814f582e: imul rsi, qword ptr [rbp - 0xb0]
    rsi = v22230;

    // 0x1814f584d: mov r10, rsi
    r10 = v22464;

    // 0x1814f5850: mov r12, qword ptr [rbp - 0xb8]
    r12 = v20550;

    // 0x1814f5869: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v22003;

    // 0x1814f5893: mov rdi, rdx
    rdi = v22541;

    // 0x1814f589d: imul rdi, r9
    rdi = v22545;

    // 0x1814f58d0: mov rbx, rdx
    rbx = v22541;

    // 0x1814f58d6: imul rbx, r9
    rbx = v22633;

    // 0x1814f58e8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v20965;

    // 0x1814f58ec: mov rax, qword ptr [rbp - 0x18]
    rax = v20995;

    // 0x1814f58f0: mov rbx, qword ptr [rbp - 0x68]
    rbx = v21104;

    // 0x1814f5909: mov r14, rdx
    r14 = v22714;

    // 0x1814f5916: mov rax, qword ptr [rbp - 0xa0]
    rax = v20635;

    // 0x1814f591d: mov rbx, rax
    rbx = v22726;

    // 0x1814f5927: mov rcx, rbx
    rcx = v22737;

    // 0x1814f592e: mov rdx, rbx
    rdx = v22737;

    // 0x1814f5938: imul r14, r9
    r14 = v22722;

    // 0x1814f5954: mov r9, rax
    r9 = v22726;

    // 0x1814f595e: mov rcx, r9
    rcx = v22803;

    // 0x1814f5965: mov rbx, r9
    rbx = v22803;

    // 0x1814f5972: mov r14, rbx
    r14 = v22832;

    // 0x1814f597f: mov rbx, rax
    rbx = v22726;

    // 0x1814f5989: mov rcx, rbx
    rcx = v22852;

    // 0x1814f5990: mov r12, rbx
    r12 = v22852;

    // 0x1814f59a5: mov r9, qword ptr [rbp - 0x70]
    r9 = v22207;

    // 0x1814f59ba: mov rdi, r9
    rdi = v22898;

    // 0x1814f59bd: imul rdi, rcx
    rdi = v22916;

    // 0x1814f59cf: imul r9, rcx
    r9 = v22935;

    // 0x1814f59ed: mov r13, rcx
    r13 = v22969;

    // 0x1814f5a0e: mov rbx, rax
    rbx = v22726;

    // 0x1814f5a18: mov rcx, rbx
    rcx = v23011;

    // 0x1814f5a1f: mov r12, rbx
    r12 = v23011;

    // 0x1814f5a33: mov r14, qword ptr [rbp - 0x20]
    r14 = v21085;

    // 0x1814f5a3b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v22170;

    // 0x1814f5a3f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v22424;

    // 0x1814f5a76: mov rcx, rax
    rcx = v23113;

    // 0x1814f5a7d: mov rdi, rax
    rdi = v23113;

    // 0x1814f5a91: movdqu xmm0, xmmword ptr [rcx + r8]
    zmm0 = 0x5e67b638c151c6123a753b8b293d989e;

    // 0x1814f5ac0: mov r12, qword ptr [rbp - 0x48]
    r12 = v20663;

    // 0x1814f5ac4: mov rax, r12
    rax = v23182;

    // 0x1814f5ace: mov rcx, rax
    rcx = v23193;

    // 0x1814f5ad5: mov rdx, rax
    rdx = v23193;

    // 0x1814f5aec: mov r8, r12
    r8 = v23182;

    // 0x1814f5af6: mov rcx, r8
    rcx = v23240;

    // 0x1814f5afd: mov rax, r8
    rax = v23240;

    // 0x1814f5b24: mov rsi, r13
    rsi = v22977;

    // 0x1814f5b32: mov rbx, qword ptr [rbp - 0x70]
    rbx = v22207;

    // 0x1814f5b38: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v21982;

    // 0x1814f5b42: sub r9, rsi
    r9 = v22937;

    // 0x1814f5b59: imul r8, rcx
    r8 = v23360;

    // 0x1814f5b86: mov rsi, r12
    rsi = v23182;

    // 0x1814f5b90: mov rcx, rsi
    rcx = v23429;

    // 0x1814f5b97: mov r10, rsi
    r10 = v23429;

    // 0x1814f5bb7: xor r14, r10
    r14 = 0x262acc5a8d183af7;

    // 0x1814f5bbd: mov r13, rcx
    r13 = v23492;

    // 0x1814f5bce: mov rsi, r12
    rsi = v23182;

    // 0x1814f5bd8: mov rcx, rsi
    rcx = v23518;

    // 0x1814f5bdf: mov r10, rsi
    r10 = v23518;

    // 0x1814f5c15: mov r15d, ecx
    r15 = 0x0;

    // 0x1814f5c28: mov rdi, r12
    rdi = v23182;

    // 0x1814f5c32: mov rcx, rdi
    rcx = v23630;

    // 0x1814f5c39: mov r10, rdi
    r10 = v23630;

    // 0x1814f5c4d: movdqu xmm1, xmmword ptr [rcx + r11]
    zmm1 = 0x5e67b638c151c6123a753b8b293d989e;

    // 0x1814f5c82: imul rdi, rax
    rdi = 0x0;

    // 0x1814f5c86: lea rcx, [r8 + rdi]
    rcx = v23381;

    // 0x1814f5c91: mov rax, r9
    rax = v23350;

    // 0x1814f5ca1: mov r10, qword ptr [rbp - 0x30]
    r10 = v20689;

    // 0x1814f5ca5: mov r13, r10
    r13 = v23761;

    // 0x1814f5ca8: xor r13, r12
    r13 = t317;

    // 0x1814f5cab: imul r13, r12
    r13 = t318;

    // 0x1814f5caf: mov rcx, r13
    rcx = v23772;

    // 0x1814f5cb2: shr rcx, 0x3c
    rcx = t319;

    // 0x1814f5cb6: mov rdx, r13
    rdx = v23772;

    // 0x1814f5cb9: shr rdx, 0x20
    rdx = t320;

    // 0x1814f5cbd: shr rdx, cl
    rdx = t321;

    // 0x1814f5ccd: xor rdx, r13
    rdx = t322;

    // 0x1814f5cd0: imul rdx, r12
    rdx = t323;

    // 0x1814f5cde: mov r13, r10
    r13 = v23761;

    // 0x1814f5ce1: xor r13, r12
    r13 = t324;

    // 0x1814f5ce4: imul r13, r12
    r13 = t325;

    // 0x1814f5ce8: mov rcx, r13
    rcx = v23833;

    // 0x1814f5ceb: shr rcx, 0x3c
    rcx = t326;

    // 0x1814f5cef: mov rsi, r13
    rsi = v23833;

    // 0x1814f5cf2: shr rsi, 0x20
    rsi = t327;

    // 0x1814f5cf6: shr rsi, cl
    rsi = t328;

    // 0x1814f5cf9: xor rsi, r13
    rsi = t329;

    // 0x1814f5cfc: imul rsi, r12
    rsi = t330;

    // 0x1814f5d00: xor rdx, rsi
    rdx = t331;

    // 0x1814f5d0d: xor r12, rdx
    r12 = t332;

    // 0x1814f5d1a: mov rax, r10
    rax = v23761;

    // 0x1814f5d1d: xor rax, rdx
    rax = t333;

    // 0x1814f5d20: imul rax, rdx
    rax = t334;

    // 0x1814f5d24: mov rcx, rax
    rcx = v23900;

    // 0x1814f5d27: shr rcx, 0x3c
    rcx = t335;

    // 0x1814f5d2b: mov r13, rax
    r13 = v23900;

    // 0x1814f5d2e: shr r13, 0x20
    r13 = t336;

    // 0x1814f5d32: shr r13, cl
    r13 = t337;

    // 0x1814f5d35: xor r13, rax
    r13 = t338;

    // 0x1814f5d38: imul r13, rdx
    r13 = t339;

    // 0x1814f5d3c: xor r13, rsi
    r13 = t340;

    // 0x1814f5d49: xor rax, r13
    rax = t341;

    // 0x1814f5d4e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v22136;

    // 0x1814f5d54: movzx ecx, cl
    rcx = 0x1;

    // 0x1814f5d5b: imul r11, rcx
    r11 = v23803;

    // 0x1814f5d5f: or rax, r12
    rax = t342;

    // 0x1814f5d62: sete bl
    rbx = t343;

    // 0x1814f5d65: movabs rax, 0x73b1d1d9ccbb1c6b
    rax = 0x73b1d1d9ccbb1c6b;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t344;
    *(uint8_t*)0x7fff001fee4e = t345;
    *(uint8_t*)0x7fff001fee4d = t346;
    *(uint8_t*)0x7fff001fee4c = t347;
    *(uint8_t*)0x7fff001fee4b = t348;
    *(uint8_t*)0x7fff001fee4a = t349;
    *(uint8_t*)0x7fff001fee49 = t350;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t351;
    *(uint8_t*)0x7fff001fee7e = t352;
    *(uint8_t*)0x7fff001fee7d = t353;
    *(uint8_t*)0x7fff001fee7c = t354;
    *(uint8_t*)0x7fff001fee7b = t355;
    *(uint8_t*)0x7fff001fee7a = t356;
    *(uint8_t*)0x7fff001fee79 = t357;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t358;
    *(uint8_t*)0x7fff001fee26 = t359;
    *(uint8_t*)0x7fff001fee25 = t360;
    *(uint8_t*)0x7fff001fee24 = t361;
    *(uint8_t*)0x7fff001fee23 = t362;
    *(uint8_t*)0x7fff001fee22 = t363;
    *(uint8_t*)0x7fff001fee21 = t364;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t365;
    *(uint8_t*)0x7fff001feebe = t366;
    *(uint8_t*)0x7fff001feebd = t367;
    *(uint8_t*)0x7fff001feebc = t368;
    *(uint8_t*)0x7fff001feebb = t369;
    *(uint8_t*)0x7fff001feeba = t370;
    *(uint8_t*)0x7fff001feeb9 = t371;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t372;
    *(uint8_t*)0x7fff001feec6 = t373;
    *(uint8_t*)0x7fff001feec5 = t374;
    *(uint8_t*)0x7fff001feec4 = t375;
    *(uint8_t*)0x7fff001feec3 = t376;
    *(uint8_t*)0x7fff001feec2 = t377;
    *(uint8_t*)0x7fff001feec1 = t378;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t379;
    *(uint8_t*)0x7fff001feee6 = t380;
    *(uint8_t*)0x7fff001feee5 = t381;
    *(uint8_t*)0x7fff001feee4 = t382;
    *(uint8_t*)0x7fff001feee3 = t383;
    *(uint8_t*)0x7fff001feee2 = t384;
    *(uint8_t*)0x7fff001feee1 = t385;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t386;
    *(uint8_t*)0x7fff001feefe = t387;
    *(uint8_t*)0x7fff001feefd = t388;
    *(uint8_t*)0x7fff001feefc = t389;
    *(uint8_t*)0x7fff001feefb = t390;
    *(uint8_t*)0x7fff001feefa = t391;
    *(uint8_t*)0x7fff001feef9 = t392;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t393;
    *(uint8_t*)0x7fff001fef0e = t394;
    *(uint8_t*)0x7fff001fef0d = t395;
    *(uint8_t*)0x7fff001fef0c = t396;
    *(uint8_t*)0x7fff001fef0b = t397;
    *(uint8_t*)0x7fff001fef0a = t398;
    *(uint8_t*)0x7fff001fef09 = t399;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t400;
    *(uint8_t*)0x7fff001fef36 = t401;
    *(uint8_t*)0x7fff001fef35 = t402;
    *(uint8_t*)0x7fff001fef34 = t403;
    *(uint8_t*)0x7fff001fef33 = t404;
    *(uint8_t*)0x7fff001fef32 = t405;
    *(uint8_t*)0x7fff001fef31 = t406;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t407;
    *(uint8_t*)0x7fff001fef66 = t408;
    *(uint8_t*)0x7fff001fef65 = t409;
    *(uint8_t*)0x7fff001fef64 = t410;
    *(uint8_t*)0x7fff001fef63 = t411;
    *(uint8_t*)0x7fff001fef62 = t412;
    *(uint8_t*)0x7fff001fef61 = t413;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t414;
    *(uint8_t*)0x7fff001fef7e = t415;
    *(uint8_t*)0x7fff001fef7d = t416;
    *(uint8_t*)0x7fff001fef7c = t417;
    *(uint8_t*)0x7fff001fef7b = t418;
    *(uint8_t*)0x7fff001fef7a = t419;
    *(uint8_t*)0x7fff001fef79 = t420;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t421;
    *(uint8_t*)0x7fff001fefbe = t422;
    *(uint8_t*)0x7fff001fefbd = t423;
    *(uint8_t*)0x7fff001fefbc = t424;
    *(uint8_t*)0x7fff001fefbb = t425;
    *(uint8_t*)0x7fff001fefba = t426;
    *(uint8_t*)0x7fff001fefb9 = t427;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803c5001: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801dcc85: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801dcc93: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1801dcca8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1805ac807: push rbp
    *(uint8_t*)0x7fff001fee37 = t421;
    *(uint8_t*)0x7fff001fee36 = t422;
    *(uint8_t*)0x7fff001fee35 = t423;
    *(uint8_t*)0x7fff001fee34 = t424;
    *(uint8_t*)0x7fff001fee33 = t425;
    *(uint8_t*)0x7fff001fee32 = t426;
    *(uint8_t*)0x7fff001fee31 = t427;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805ac817: mov qword ptr [rbp - 0x158], r8
    *(uint64_t*)0x7fff001fecd8 = v2805;

    // 0x1805ac826: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x1805ac8dc: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2878;

    // 0x1805ac954: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ac977: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5194b86c59805ca1;

    // 0x1805ac98a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5194b86c59805ca2;

    // 0x1805ac9a2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x95b700c84b5f40bc;

    // 0x1805ac9a9: mov dword ptr [rbp - 0x30], r10d
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1805ac9ba: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x95b700c84b5f40bb;

    // 0x1805ac9c4: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v3260;

    // 0x1805ac9f0: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v2870;

    // 0x1805ac9fa: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3325;

    // 0x1805aca02: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t428;
    *(uint8_t*)0x7fff001fedee = t429;
    *(uint8_t*)0x7fff001feded = t430;
    *(uint8_t*)0x7fff001fedec = t431;
    *(uint8_t*)0x7fff001fedeb = t432;
    *(uint8_t*)0x7fff001fedea = t433;
    *(uint8_t*)0x7fff001fede9 = t434;
    *(uint64_t*)0x7fff001fede8 = v3338;

    // 0x1805aca0a: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v3351;

    // 0x1805aca15: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v3364;

    // 0x1805aca20: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t435;
    *(uint8_t*)0x7fff001fed1e = t436;
    *(uint8_t*)0x7fff001fed1d = t437;
    *(uint8_t*)0x7fff001fed1c = t438;
    *(uint8_t*)0x7fff001fed1b = t439;
    *(uint8_t*)0x7fff001fed1a = t440;
    *(uint8_t*)0x7fff001fed19 = t441;
    *(uint64_t*)0x7fff001fed18 = v3377;

    // 0x1805aca2b: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t442;
    *(uint8_t*)0x7fff001fed0e = t443;
    *(uint8_t*)0x7fff001fed0d = t444;
    *(uint8_t*)0x7fff001fed0c = t445;
    *(uint8_t*)0x7fff001fed0b = t446;
    *(uint8_t*)0x7fff001fed0a = t447;
    *(uint8_t*)0x7fff001fed09 = t448;
    *(uint64_t*)0x7fff001fed08 = v3390;

    // 0x1805aca39: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t449;
    *(uint8_t*)0x7fff001fedd6 = t450;
    *(uint8_t*)0x7fff001fedd5 = t451;
    *(uint8_t*)0x7fff001fedd4 = t452;
    *(uint8_t*)0x7fff001fedd3 = t453;
    *(uint8_t*)0x7fff001fedd2 = t454;
    *(uint8_t*)0x7fff001fedd1 = t455;
    *(uint64_t*)0x7fff001fedd0 = v3403;

    // 0x1805aca4b: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = t456;
    *(uint8_t*)0x7fff001fecf6 = t457;
    *(uint8_t*)0x7fff001fecf5 = t458;
    *(uint8_t*)0x7fff001fecf4 = t459;
    *(uint8_t*)0x7fff001fecf3 = t460;
    *(uint8_t*)0x7fff001fecf2 = t461;
    *(uint8_t*)0x7fff001fecf1 = t462;
    *(uint64_t*)0x7fff001fecf0 = v3418;

    // 0x1805aca59: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t463;
    *(uint8_t*)0x7fff001fed26 = t464;
    *(uint8_t*)0x7fff001fed25 = t465;
    *(uint8_t*)0x7fff001fed24 = t466;
    *(uint8_t*)0x7fff001fed23 = t467;
    *(uint8_t*)0x7fff001fed22 = t468;
    *(uint8_t*)0x7fff001fed21 = t469;
    *(uint64_t*)0x7fff001fed20 = v3431;

    // 0x1805aca67: mov qword ptr [rbp - 0x150], r15
    *(uint64_t*)0x7fff001fece0 = v3444;

    // 0x1805aca79: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v3459;

    // 0x1805acaba: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3172;

    // 0x1805acaf0: mov qword ptr [rbp - 0x148], r13
    *(uint64_t*)0x7fff001fece8 = v3457;

    // 0x1805acafe: cmp r11d, 0x48
    *(bytes<0>*)<sym> = 0x761be1a;

    // 0x1805acb1c: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x7ccbf68;

    // 0x1805acb40: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v3717;

    // 0x1805acb51: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x5089032d77367ea3;

    // 0x1805acb62: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x5089032d77367ea4;

    // 0x1805acb74: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3767;

    // 0x1805acb8f: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v3799;

    // 0x1805acc81: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4060;

    // 0x1805acc95: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v4080;

    // 0x1805acc9f: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v4099;

    // 0x1805acca9: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t470;
    *(uint8_t*)0x7fff001fecfe = t471;
    *(uint8_t*)0x7fff001fecfd = t472;
    *(uint8_t*)0x7fff001fecfc = t473;
    *(uint8_t*)0x7fff001fecfb = t474;
    *(uint8_t*)0x7fff001fecfa = t475;
    *(uint8_t*)0x7fff001fecf9 = t476;
    *(uint64_t*)0x7fff001fecf8 = v4118;

    // 0x1805acd02: cmp r14, rax
    *(bytes<0>*)<sym> = t477;

    // 0x1805acd30: and r14d, r10d
    *(bytes<0>*)<sym> = t478;

    // 0x1805acd33: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = t479;
    *(uint8_t*)0x7fff001fed06 = t480;
    *(uint8_t*)0x7fff001fed05 = t481;
    *(uint8_t*)0x7fff001fed04 = t482;
    *(uint8_t*)0x7fff001fed03 = t483;
    *(uint8_t*)0x7fff001fed02 = t484;
    *(uint8_t*)0x7fff001fed01 = t485;
    *(uint64_t*)0x7fff001fed00 = v4282;

    // 0x1805acd82: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4385;

    // 0x1805acdae: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = t486;
    *(uint8_t*)0x7fff001fee2b = t486;

    // 0x1805acdee: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t487;
    *(uint8_t*)0x7fff001fee2f = t487;

    // 0x1805ace2e: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t488;
    *(uint8_t*)0x7fff001fee2c = t488;

    // 0x1805ace61: or edi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t489;

    // 0x1805ace66: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4656;

    // 0x1805acf22: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t490;
    *(uint8_t*)0x7fff001fed9e = t491;
    *(uint8_t*)0x7fff001fed9d = t492;
    *(uint8_t*)0x7fff001fed9c = t493;
    *(uint8_t*)0x7fff001fed9b = t494;
    *(uint8_t*)0x7fff001fed9a = t495;
    *(uint8_t*)0x7fff001fed99 = t496;
    *(uint64_t*)0x7fff001fed98 = v4883;

    // 0x1805acf40: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t497;
    *(uint8_t*)0x7fff001fed96 = t498;
    *(uint8_t*)0x7fff001fed95 = t499;
    *(uint8_t*)0x7fff001fed94 = t500;
    *(uint8_t*)0x7fff001fed93 = t501;
    *(uint8_t*)0x7fff001fed92 = t502;
    *(uint8_t*)0x7fff001fed91 = t503;
    *(uint64_t*)0x7fff001fed90 = v4923;

    // 0x1805acf4b: mov ecx, r10d
    *(bytes<0>*)<sym> = t504;

    // 0x1805acf4e: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v4381;

    // 0x1805acf68: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4974;

    // 0x1805acfbb: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t505;
    *(uint8_t*)0x7fff001feda6 = t506;
    *(uint8_t*)0x7fff001feda5 = t507;
    *(uint8_t*)0x7fff001feda4 = t508;
    *(uint8_t*)0x7fff001feda3 = t509;
    *(uint8_t*)0x7fff001feda2 = t510;
    *(uint8_t*)0x7fff001feda1 = t511;
    *(uint64_t*)0x7fff001feda0 = v5071;

    // 0x1805acfd3: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5095;

    // 0x1805ad006: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t512;
    *(uint8_t*)0x7fff001fed4e = t513;
    *(uint8_t*)0x7fff001fed4d = t514;
    *(uint8_t*)0x7fff001fed4c = t515;
    *(uint8_t*)0x7fff001fed4b = t516;
    *(uint8_t*)0x7fff001fed4a = t517;
    *(uint8_t*)0x7fff001fed49 = t518;
    *(uint64_t*)0x7fff001fed48 = v5166;

    // 0x1805ad0a7: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5353;

    // 0x1805ad0bc: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xc97d36c6aba8dab4;

    // 0x1805ad106: cmp r11, rax
    *(bytes<0>*)<sym> = 0x34df19ea621dba75;

    // 0x1805ad139: mov eax, r13d
    *(bytes<0>*)<sym> = t519;

    // 0x1805ad152: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5c93728b8a4acc7e;

    // 0x1805ad188: mov qword ptr [rbp - 0xb0], r14
    *(uint64_t*)0x7fff001fed80 = v5617;

    // 0x1805ad1cc: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5707;

    // 0x1805ad1d3: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t520;
    *(uint8_t*)0x7fff001fee06 = t521;
    *(uint8_t*)0x7fff001fee05 = t522;
    *(uint8_t*)0x7fff001fee04 = t523;
    *(uint8_t*)0x7fff001fee03 = t524;
    *(uint8_t*)0x7fff001fee02 = t525;
    *(uint8_t*)0x7fff001fee01 = t526;
    *(uint64_t*)0x7fff001fee00 = v5731;

    // 0x1805ad1f7: movzx eax, al
    *(bytes<0>*)<sym> = t527;
    *(bytes<0>*)<sym> = t528;

    // 0x1805ad202: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5796;

    // 0x1805ad226: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5839;

    // 0x1805ad231: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v5859;

    // 0x1805ad2a3: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v5990;

    // 0x1805ad2b2: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t529;
    *(uint8_t*)0x7fff001fee46 = t530;
    *(uint8_t*)0x7fff001fee45 = t531;
    *(uint8_t*)0x7fff001fee44 = t532;
    *(uint8_t*)0x7fff001fee43 = t533;
    *(uint8_t*)0x7fff001fee42 = t534;
    *(uint8_t*)0x7fff001fee41 = t535;
    *(uint64_t*)0x7fff001fee40 = v6005;

    // 0x1805ad2b6: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t536;
    *(uint8_t*)0x7fff001fee4e = t537;
    *(uint8_t*)0x7fff001fee4d = t538;
    *(uint8_t*)0x7fff001fee4c = t539;
    *(uint8_t*)0x7fff001fee4b = t540;
    *(uint8_t*)0x7fff001fee4a = t541;
    *(uint8_t*)0x7fff001fee49 = t542;
    *(uint64_t*)0x7fff001fee48 = v5899;

    // 0x1805ad2c0: movzx eax, al
    *(bytes<0>*)<sym> = t543;
    *(bytes<0>*)<sym> = t544;

    // 0x1805ad2d3: movzx ecx, r15b
    *(bytes<0>*)<sym> = t545;
    *(bytes<0>*)<sym> = t546;

    // 0x1805ad332: mov qword ptr [r12 + 0x18], rax
    *(uint64_t*)0x7fff001fee58 = v6170;

    // 0x1805ad337: mov qword ptr [r12 + 0x20], rdx
    *(uint64_t*)0x7fff001fee60 = v6178;

    // 0x1805ad378: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t547;
    *(uint8_t*)0x7fff001fee7e = t548;
    *(uint8_t*)0x7fff001fee7d = t549;
    *(uint8_t*)0x7fff001fee7c = t550;
    *(uint8_t*)0x7fff001fee7b = t551;
    *(uint8_t*)0x7fff001fee7a = t552;
    *(uint8_t*)0x7fff001fee79 = t553;
    *(uint64_t*)0x7fff001fee78 = v6252;

    // 0x1805ad3b2: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t554;
    *(uint8_t*)0x7fff001feebe = t555;
    *(uint8_t*)0x7fff001feebd = t556;
    *(uint8_t*)0x7fff001feebc = t557;
    *(uint8_t*)0x7fff001feebb = t558;
    *(uint8_t*)0x7fff001feeba = t559;
    *(uint8_t*)0x7fff001feeb9 = t560;
    *(uint64_t*)0x7fff001feeb8 = v6333;

    // 0x1805ad49e: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001feec0 = v6645;

    // 0x1805ad4c8: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t561;
    *(uint8_t*)0x7fff001fef36 = t562;
    *(uint8_t*)0x7fff001fef35 = t563;
    *(uint8_t*)0x7fff001fef34 = t564;
    *(uint8_t*)0x7fff001fef33 = t565;
    *(uint8_t*)0x7fff001fef32 = t566;
    *(uint8_t*)0x7fff001fef31 = t567;
    *(uint64_t*)0x7fff001fef30 = v6698;

    // 0x1805ad4fa: imul edx, eax
    *(bytes<0>*)<sym> = t568;

    // 0x1805ad53a: cmp eax, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ad579: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t569;
    *(uint8_t*)0x7fff001fefb6 = t570;
    *(uint8_t*)0x7fff001fefb5 = t571;
    *(uint8_t*)0x7fff001fefb4 = t572;
    *(uint8_t*)0x7fff001fefb3 = t573;
    *(uint8_t*)0x7fff001fefb2 = t574;
    *(uint8_t*)0x7fff001fefb1 = t575;
    *(uint64_t*)0x7fff001fefb0 = v6932;

    // 0x1805ad5cf: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v7028;

    // 0x1805ad67b: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v7201;

    // 0x1805ad70a: mov qword ptr [r12 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t576;
    *(uint8_t*)0x7fff001fefe6 = t577;
    *(uint8_t*)0x7fff001fefe5 = t578;
    *(uint8_t*)0x7fff001fefe4 = t579;
    *(uint8_t*)0x7fff001fefe3 = t580;
    *(uint8_t*)0x7fff001fefe2 = t581;
    *(uint8_t*)0x7fff001fefe1 = t582;
    *(uint64_t*)0x7fff001fefe0 = v7374;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t583;
    *(uint8_t*)0x7fff001fee4e = t584;
    *(uint8_t*)0x7fff001fee4d = t585;
    *(uint8_t*)0x7fff001fee4c = t586;
    *(uint8_t*)0x7fff001fee4b = t587;
    *(uint8_t*)0x7fff001fee4a = t588;
    *(uint8_t*)0x7fff001fee49 = t589;
    *(uint64_t*)0x7fff001fee48 = v7562;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t590;
    *(uint8_t*)0x7fff001fee36 = t591;
    *(uint8_t*)0x7fff001fee35 = t592;
    *(uint8_t*)0x7fff001fee34 = t593;
    *(uint8_t*)0x7fff001fee33 = t594;
    *(uint8_t*)0x7fff001fee32 = t595;
    *(uint8_t*)0x7fff001fee31 = t596;
    *(uint64_t*)0x7fff001fee30 = v7616;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v7680;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t597;
    *(uint8_t*)0x7fff001fee7e = t598;
    *(uint8_t*)0x7fff001fee7d = t599;
    *(uint8_t*)0x7fff001fee7c = t600;
    *(uint8_t*)0x7fff001fee7b = t601;
    *(uint8_t*)0x7fff001fee7a = t602;
    *(uint8_t*)0x7fff001fee79 = t603;
    *(uint64_t*)0x7fff001fee78 = v7568;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2f = t604;
    *(uint8_t*)0x7fff001fee2e = t605;
    *(uint8_t*)0x7fff001fee2d = t606;
    *(uint8_t*)0x7fff001fee2c = t607;
    *(uint8_t*)0x7fff001fee2b = t608;
    *(uint8_t*)0x7fff001fee2a = t609;
    *(uint8_t*)0x7fff001fee29 = t610;
    *(uint64_t*)0x7fff001fee28 = v7694;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t611;
    *(uint8_t*)0x7fff001fee26 = t612;
    *(uint8_t*)0x7fff001fee25 = t613;
    *(uint8_t*)0x7fff001fee24 = t614;
    *(uint8_t*)0x7fff001fee23 = t615;
    *(uint8_t*)0x7fff001fee22 = t616;
    *(uint8_t*)0x7fff001fee21 = t617;
    *(uint64_t*)0x7fff001fee20 = v7596;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v7805;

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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint64_t*)0x7fff001feeb8 = v7628;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v7578;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v7629;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t618;
    *(uint8_t*)0x7fff001feee6 = t619;
    *(uint8_t*)0x7fff001feee5 = t620;
    *(uint8_t*)0x7fff001feee4 = t621;
    *(uint8_t*)0x7fff001feee3 = t622;
    *(uint8_t*)0x7fff001feee2 = t623;
    *(uint8_t*)0x7fff001feee1 = t624;
    *(uint64_t*)0x7fff001feee0 = v7584;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t625;
    *(uint8_t*)0x7fff001feefe = t626;
    *(uint8_t*)0x7fff001feefd = t627;
    *(uint8_t*)0x7fff001feefc = t628;
    *(uint8_t*)0x7fff001feefb = t629;
    *(uint8_t*)0x7fff001feefa = t630;
    *(uint8_t*)0x7fff001feef9 = t631;
    *(uint64_t*)0x7fff001feef8 = v7588;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t632;
    *(uint8_t*)0x7fff001fee36 = t633;
    *(uint8_t*)0x7fff001fee35 = t634;
    *(uint8_t*)0x7fff001fee34 = t635;
    *(uint8_t*)0x7fff001fee33 = t636;
    *(uint8_t*)0x7fff001fee32 = t637;
    *(uint8_t*)0x7fff001fee31 = t638;
    *(uint64_t*)0x7fff001fee30 = v7821;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v7969;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t639;
    *(uint8_t*)0x7fff001fef0e = t640;
    *(uint8_t*)0x7fff001fef0d = t641;
    *(uint8_t*)0x7fff001fef0c = t642;
    *(uint8_t*)0x7fff001fef0b = t643;
    *(uint8_t*)0x7fff001fef0a = t644;
    *(uint8_t*)0x7fff001fef09 = t645;
    *(uint64_t*)0x7fff001fef08 = v7590;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t646;
    *(uint8_t*)0x7fff001fef36 = t647;
    *(uint8_t*)0x7fff001fef35 = t648;
    *(uint8_t*)0x7fff001fef34 = t649;
    *(uint8_t*)0x7fff001fef33 = t650;
    *(uint8_t*)0x7fff001fef32 = t651;
    *(uint8_t*)0x7fff001fef31 = t652;
    *(uint64_t*)0x7fff001fef30 = v7818;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v7598;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t653;
    *(uint8_t*)0x7fff001fef66 = t654;
    *(uint8_t*)0x7fff001fef65 = t655;
    *(uint8_t*)0x7fff001fef64 = t656;
    *(uint8_t*)0x7fff001fef63 = t657;
    *(uint8_t*)0x7fff001fef62 = t658;
    *(uint8_t*)0x7fff001fef61 = t659;
    *(uint64_t*)0x7fff001fef60 = v7604;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t660;
    *(uint8_t*)0x7fff001fef7e = t661;
    *(uint8_t*)0x7fff001fef7d = t662;
    *(uint8_t*)0x7fff001fef7c = t663;
    *(uint8_t*)0x7fff001fef7b = t664;
    *(uint8_t*)0x7fff001fef7a = t665;
    *(uint8_t*)0x7fff001fef79 = t666;
    *(uint64_t*)0x7fff001fef78 = v7608;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = t667;
    *(uint8_t*)0x7fff001fefb6 = t668;
    *(uint8_t*)0x7fff001fefb5 = t669;
    *(uint8_t*)0x7fff001fefb4 = t670;
    *(uint8_t*)0x7fff001fefb3 = t671;
    *(uint8_t*)0x7fff001fefb2 = t672;
    *(uint8_t*)0x7fff001fefb1 = t673;
    *(uint64_t*)0x7fff001fefb0 = v7982;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t674;
    *(uint8_t*)0x7fff001fefbe = t675;
    *(uint8_t*)0x7fff001fefbd = t676;
    *(uint8_t*)0x7fff001fefbc = t677;
    *(uint8_t*)0x7fff001fefbb = t678;
    *(uint8_t*)0x7fff001fefba = t679;
    *(uint8_t*)0x7fff001fefb9 = t680;
    *(uint64_t*)0x7fff001fefb8 = v7618;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v7622;

    // 0x1803b96d6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8248;

    // 0x1813addc2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8281;

    // 0x1813addd0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8300;

    // 0x1813adde5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8315;

    // 0x1814f51f7: push rbp
    *(uint8_t*)0x7fff001fee37 = t674;
    *(uint8_t*)0x7fff001fee36 = t675;
    *(uint8_t*)0x7fff001fee35 = t676;
    *(uint8_t*)0x7fff001fee34 = t677;
    *(uint8_t*)0x7fff001fee33 = t678;
    *(uint8_t*)0x7fff001fee32 = t679;
    *(uint8_t*)0x7fff001fee31 = t680;
    *(uint64_t*)0x7fff001fee30 = v7618;

    // 0x1814f5206: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v8376;

    // 0x1814f5212: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t681;
    *(uint8_t*)0x7fff001fed76 = t682;
    *(uint8_t*)0x7fff001fed75 = t683;
    *(uint8_t*)0x7fff001fed74 = t684;
    *(uint8_t*)0x7fff001fed73 = t685;
    *(uint8_t*)0x7fff001fed72 = t686;
    *(uint8_t*)0x7fff001fed71 = t687;
    *(uint64_t*)0x7fff001fed70 = v8389;

    // 0x1814f521e: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v8402;

    // 0x1814f522a: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v8415;

    // 0x1814f5252: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1e8e7d7216016aec;

    // 0x1814f52ac: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t688;
    *(uint8_t*)0x7fff001fecc6 = t689;
    *(uint8_t*)0x7fff001fecc5 = t690;
    *(uint8_t*)0x7fff001fecc4 = t691;
    *(uint8_t*)0x7fff001fecc3 = t692;
    *(uint8_t*)0x7fff001fecc2 = t693;
    *(uint8_t*)0x7fff001fecc1 = t694;
    *(uint64_t*)0x7fff001fecc0 = v8524;

    // 0x1814f52c0: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v8545;

    // 0x1814f52cf: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t695;
    *(uint8_t*)0x7fff001fed56 = t696;
    *(uint8_t*)0x7fff001fed55 = t697;
    *(uint8_t*)0x7fff001fed54 = t698;
    *(uint8_t*)0x7fff001fed53 = t699;
    *(uint8_t*)0x7fff001fed52 = t700;
    *(uint8_t*)0x7fff001fed51 = t701;
    *(uint64_t*)0x7fff001fed50 = v8558;

    // 0x1814f52de: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8571;

    // 0x1814f52ea: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t702;
    *(uint8_t*)0x7fff001fece6 = t703;
    *(uint8_t*)0x7fff001fece5 = t704;
    *(uint8_t*)0x7fff001fece4 = t705;
    *(uint8_t*)0x7fff001fece3 = t706;
    *(uint8_t*)0x7fff001fece2 = t707;
    *(uint8_t*)0x7fff001fece1 = t708;
    *(uint64_t*)0x7fff001fece0 = v8584;

    // 0x1814f52f9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t709;
    *(uint8_t*)0x7fff001fee06 = t710;
    *(uint8_t*)0x7fff001fee05 = t711;
    *(uint8_t*)0x7fff001fee04 = t712;
    *(uint8_t*)0x7fff001fee03 = t713;
    *(uint8_t*)0x7fff001fee02 = t714;
    *(uint8_t*)0x7fff001fee01 = t715;
    *(uint64_t*)0x7fff001fee00 = v8597;

    // 0x1814f5305: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v8610;

    // 0x1814f5314: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v8623;

    // 0x1814f5323: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v8636;

    // 0x1814f5332: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v8649;

    // 0x1814f5341: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v8662;

    // 0x1814f5352: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001feca7 = t702;
    *(uint8_t*)0x7fff001feca6 = t703;
    *(uint8_t*)0x7fff001feca5 = t704;
    *(uint8_t*)0x7fff001feca4 = t705;
    *(uint8_t*)0x7fff001feca3 = t706;
    *(uint8_t*)0x7fff001feca2 = t707;
    *(uint8_t*)0x7fff001feca1 = t708;
    *(uint64_t*)0x7fff001feca0 = v8584;

    // 0x1814f538a: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001feca7 = t681;
    *(uint8_t*)0x7fff001feca6 = t682;
    *(uint8_t*)0x7fff001feca5 = t683;
    *(uint8_t*)0x7fff001feca4 = t684;
    *(uint8_t*)0x7fff001feca3 = t685;
    *(uint8_t*)0x7fff001feca2 = t686;
    *(uint8_t*)0x7fff001feca1 = t687;
    *(uint64_t*)0x7fff001feca0 = v8389;

    // 0x1814f539e: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v8476;

    // 0x1814f53bc: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v8802;

    // 0x1814f53f0: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v8458;

    // 0x1814f53fa: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v8873;

    // 0x1814f5418: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8903;

    // 0x1814f542f: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8933;

    // 0x1814f5443: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v8456;

    // 0x1814f5451: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8993;

    // 0x1814f5459: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v9012;

    // 0x1814f5465: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9029;

    // 0x1814f5473: mov qword ptr [rbp - 0x138], r12
    *(uint64_t*)0x7fff001fecf8 = v8244;

    // 0x1814f5495: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v8496;

    // 0x1814f54a2: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v8543;

    // 0x1814f54bd: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x4997;

    // 0x1814f54c6: test r13d, r13d
    *(bytes<0>*)<sym> = 0x7fc46941;

    // 0x1814f54e5: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xfffffffd;

    // 0x1814f54ea: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x3;

    // 0x1814f54fb: test ebx, ebx
    *(bytes<0>*)<sym> = 0x7ffffffc;

    // 0x1814f551d: cmp edi, eax
    *(bytes<0>*)<sym> = 0x7fc41faa;

    // 0x1814f5527: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x7fffffff;

    // 0x1814f5684: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v9812;

    // 0x1814f56b8: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfea45a25cc9b6511;

    // 0x1814f56cb: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfea45a25cc9b6512;

    // 0x1814f56d4: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v9890;

    // 0x1814f56f2: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v9911;

    // 0x1814f570a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x48;

    // 0x1814f5728: mov qword ptr [rbx + rcx], r14
    *(uint8_t*)0x7fff001feca7 = t716;
    *(uint8_t*)0x7fff001feca6 = t717;
    *(uint8_t*)0x7fff001feca5 = t718;
    *(uint8_t*)0x7fff001feca4 = t719;
    *(uint8_t*)0x7fff001feca3 = t720;
    *(uint8_t*)0x7fff001feca2 = t721;
    *(uint8_t*)0x7fff001feca1 = t722;
    *(uint64_t*)0x7fff001feca0 = v9969;

    // 0x1814f574c: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc7748f70881b2e92;

    // 0x1814f5761: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v10078;

    // 0x1814f5785: mov qword ptr [rbp - 0x128], r12
    *(uint64_t*)0x7fff001fed08 = v10099;

    // 0x1814f57a9: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v10115;

    // 0x1814f5822: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v10044;

    // 0x1814f582a: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v10332;

    // 0x1814f5843: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v10353;

    // 0x1814f5870: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x50;

    // 0x1814f5880: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v10422;

    // 0x1814f58a1: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v10463;

    // 0x1814f58b0: cmp rdi, 0x58
    *(bytes<0>*)<sym> = 0x7001ff000;

    // 0x1814f58c1: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v10512;

    // 0x1814f58da: mov qword ptr [rbp - 0x110], rbx
    *(uint64_t*)0x7fff001fed20 = v10549;

    // 0x1814f58e1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x60;

    // 0x1814f58f4: mov qword ptr [rbx + rsi], rax
    *(uint64_t*)0x7fff001feca0 = v10582;

    // 0x1814f58ff: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v10604;

    // 0x1814f593c: mov qword ptr [rbp - 0x120], r14
    *(uint64_t*)0x7fff001fed10 = v10674;

    // 0x1814f59ac: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v10806;

    // 0x1814f59c1: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v10828;

    // 0x1814f59d6: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v10849;

    // 0x1814f59fd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xae54a9cf2197d225;

    // 0x1814f5a37: mov qword ptr [rcx + r14], rsi
    *(uint64_t*)0x7fff001feca0 = v10580;

    // 0x1814f5a43: mov qword ptr [rsi + rcx - 0x48], r10
    *(uint64_t*)0x7fff001feca0 = v10380;

    // 0x1814f5a5c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x18167e706a4bc369;

    // 0x1814f5aab: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xab54157644a94977;

    // 0x1814f5b20: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v11210;

    // 0x1814f5b2b: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v11230;

    // 0x1814f5b55: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v11276;

    // 0x1814f5b6d: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v11302;

    // 0x1814f5bc0: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v11400;

    // 0x1814f5c0b: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v11498;

    // 0x1814f5c5d: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v11582;

    // 0x1814f5c7e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v11622;

    // 0x1814f5c8a: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v11644;

    // 0x1814f5d57: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v11875;

    // 0x1814f5da2: cmp r13, rax
    *(bytes<0>*)<sym> = t723;

    // 0x1814f5db7: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v11987;

    // 0x1814f5e40: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v12108;

    // 0x1814f5e54: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v12176;

    // 0x1814f5e8c: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v12218;

    // 0x1814f5e96: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v12233;

    // 0x1814f5eae: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v12264;

    // 0x1814f5ecb: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v12316;

    // 0x1814f5ed9: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t724;
    *(uint8_t*)0x7fff001fed76 = t725;
    *(uint8_t*)0x7fff001fed75 = t726;
    *(uint8_t*)0x7fff001fed74 = t727;
    *(uint8_t*)0x7fff001fed73 = t728;
    *(uint8_t*)0x7fff001fed72 = t729;
    *(uint8_t*)0x7fff001fed71 = t730;
    *(uint64_t*)0x7fff001fed70 = v12340;

    // 0x1814f5faa: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v12478;

    // 0x1814f5fd8: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v12627;

    // 0x1814f6036: mov qword ptr [r13], rsi
    *(uint64_t*)0x7fff001fee40 = v12742;

    // 0x1814f6047: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t731;
    *(uint8_t*)0x7fff001fee4e = t732;
    *(uint8_t*)0x7fff001fee4d = t733;
    *(uint8_t*)0x7fff001fee4c = t734;
    *(uint8_t*)0x7fff001fee4b = t735;
    *(uint8_t*)0x7fff001fee4a = t736;
    *(uint8_t*)0x7fff001fee49 = t737;
    *(uint64_t*)0x7fff001fee48 = v12771;

    // 0x1814f606a: mov qword ptr [r13 + 0x20], r14
    *(uint64_t*)0x7fff001fee60 = v12832;

    // 0x1814f606e: mov qword ptr [r13 + 0x18], r8
    *(uint64_t*)0x7fff001fee58 = v12824;

    // 0x1814f6106: mov qword ptr [r13 + 0x80], r11
    *(uint64_t*)0x7fff001feec0 = v13028;

    // 0x1814f616b: mov qword ptr [r13 + 0xc0], r9
    *(uint64_t*)0x7fff001fef00 = v13122;

    // 0x1814f61c8: mov qword ptr [r13 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t738;
    *(uint8_t*)0x7fff001fef36 = t739;
    *(uint8_t*)0x7fff001fef35 = t740;
    *(uint8_t*)0x7fff001fef34 = t741;
    *(uint8_t*)0x7fff001fef33 = t742;
    *(uint8_t*)0x7fff001fef32 = t743;
    *(uint8_t*)0x7fff001fef31 = t744;
    *(uint64_t*)0x7fff001fef30 = v13165;

    // 0x1814f61fa: mov qword ptr [r13 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t745;
    *(uint8_t*)0x7fff001fef66 = t746;
    *(uint8_t*)0x7fff001fef65 = t747;
    *(uint8_t*)0x7fff001fef64 = t748;
    *(uint8_t*)0x7fff001fef63 = t749;
    *(uint8_t*)0x7fff001fef62 = t750;
    *(uint8_t*)0x7fff001fef61 = t751;
    *(uint64_t*)0x7fff001fef60 = v13197;

    // 0x1814f6201: mov qword ptr [r13 + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v13298;

    // 0x1814f6208: mov qword ptr [r13 + 0x148], rdx
    *(uint64_t*)0x7fff001fef88 = v13306;

    // 0x1814f6249: mov qword ptr [r13 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t752;
    *(uint8_t*)0x7fff001fefb6 = t753;
    *(uint8_t*)0x7fff001fefb5 = t754;
    *(uint8_t*)0x7fff001fefb4 = t755;
    *(uint8_t*)0x7fff001fefb3 = t756;
    *(uint8_t*)0x7fff001fefb2 = t757;
    *(uint8_t*)0x7fff001fefb1 = t758;
    *(uint64_t*)0x7fff001fefb0 = v13381;

    // 0x1814f6289: mov qword ptr [r13 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v13447;

    // 0x1814f6290: mov qword ptr [r13 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v13455;

    // 0x1814f62ec: mov qword ptr [r13 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v13549;

    // 0x1814f6389: mov qword ptr [r13 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v13703;

    // 0x1814f63f3: mov qword ptr [r13 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v13812;

    // 0x1814f51f7: push rbp
    *(uint8_t*)0x7fff001fee37 = t759;
    *(uint8_t*)0x7fff001fee36 = t760;
    *(uint8_t*)0x7fff001fee35 = t761;
    *(uint8_t*)0x7fff001fee34 = t762;
    *(uint8_t*)0x7fff001fee33 = t763;
    *(uint8_t*)0x7fff001fee32 = t764;
    *(uint8_t*)0x7fff001fee31 = t765;
    *(uint64_t*)0x7fff001fee30 = v13947;

    // 0x1814f5206: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v13974;

    // 0x1814f5212: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t766;
    *(uint8_t*)0x7fff001fed76 = t767;
    *(uint8_t*)0x7fff001fed75 = t768;
    *(uint8_t*)0x7fff001fed74 = t769;
    *(uint8_t*)0x7fff001fed73 = t770;
    *(uint8_t*)0x7fff001fed72 = t771;
    *(uint8_t*)0x7fff001fed71 = t772;
    *(uint64_t*)0x7fff001fed70 = v13987;

    // 0x1814f521e: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v14000;

    // 0x1814f522a: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v14013;

    // 0x1814f5252: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x46eac3510de30648;

    // 0x1814f52ac: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t773;
    *(uint8_t*)0x7fff001fecc6 = t774;
    *(uint8_t*)0x7fff001fecc5 = t775;
    *(uint8_t*)0x7fff001fecc4 = t776;
    *(uint8_t*)0x7fff001fecc3 = t777;
    *(uint8_t*)0x7fff001fecc2 = t778;
    *(uint8_t*)0x7fff001fecc1 = t779;
    *(uint64_t*)0x7fff001fecc0 = v14122;

    // 0x1814f52c0: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xa6;
    *(uint8_t*)0x7fff001fecee = 0x77;
    *(uint8_t*)0x7fff001feced = 0xc9;
    *(uint8_t*)0x7fff001fecec = 0x33;
    *(uint8_t*)0x7fff001feceb = 0x4f;
    *(uint8_t*)0x7fff001fecea = 0xdc;
    *(uint8_t*)0x7fff001fece9 = 0x4f;
    *(uint64_t*)0x7fff001fece8 = v14143;

    // 0x1814f52cf: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t780;
    *(uint8_t*)0x7fff001fed56 = t781;
    *(uint8_t*)0x7fff001fed55 = t782;
    *(uint8_t*)0x7fff001fed54 = t783;
    *(uint8_t*)0x7fff001fed53 = t784;
    *(uint8_t*)0x7fff001fed52 = t785;
    *(uint8_t*)0x7fff001fed51 = t786;
    *(uint64_t*)0x7fff001fed50 = v14156;

    // 0x1814f52de: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v14169;

    // 0x1814f52ea: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t787;
    *(uint8_t*)0x7fff001fece6 = t788;
    *(uint8_t*)0x7fff001fece5 = t789;
    *(uint8_t*)0x7fff001fece4 = t790;
    *(uint8_t*)0x7fff001fece3 = t791;
    *(uint8_t*)0x7fff001fece2 = t792;
    *(uint8_t*)0x7fff001fece1 = t793;
    *(uint64_t*)0x7fff001fece0 = v14182;

    // 0x1814f52f9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t794;
    *(uint8_t*)0x7fff001fee06 = t795;
    *(uint8_t*)0x7fff001fee05 = t796;
    *(uint8_t*)0x7fff001fee04 = t797;
    *(uint8_t*)0x7fff001fee03 = t798;
    *(uint8_t*)0x7fff001fee02 = t799;
    *(uint8_t*)0x7fff001fee01 = t800;
    *(uint64_t*)0x7fff001fee00 = v14195;

    // 0x1814f5305: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v14208;

    // 0x1814f5314: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v14221;

    // 0x1814f5323: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v14234;

    // 0x1814f5332: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v14247;

    // 0x1814f5341: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xb2;
    *(uint8_t*)0x7fff001fecde = 0x56;
    *(uint8_t*)0x7fff001fecdd = 0xf6;
    *(uint8_t*)0x7fff001fecdc = 0x1d;
    *(uint8_t*)0x7fff001fecdb = 0x50;
    *(uint8_t*)0x7fff001fecda = 0x88;
    *(uint8_t*)0x7fff001fecd9 = 0x3e;
    *(uint64_t*)0x7fff001fecd8 = v14260;

    // 0x1814f5352: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001feca7 = t787;
    *(uint8_t*)0x7fff001feca6 = t788;
    *(uint8_t*)0x7fff001feca5 = t789;
    *(uint8_t*)0x7fff001feca4 = t790;
    *(uint8_t*)0x7fff001feca3 = t791;
    *(uint8_t*)0x7fff001feca2 = t792;
    *(uint8_t*)0x7fff001feca1 = t793;
    *(uint64_t*)0x7fff001feca0 = v14182;

    // 0x1814f538a: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001feca7 = t766;
    *(uint8_t*)0x7fff001feca6 = t767;
    *(uint8_t*)0x7fff001feca5 = t768;
    *(uint8_t*)0x7fff001feca4 = t769;
    *(uint8_t*)0x7fff001feca3 = t770;
    *(uint8_t*)0x7fff001feca2 = t771;
    *(uint8_t*)0x7fff001feca1 = t772;
    *(uint64_t*)0x7fff001feca0 = v13987;

    // 0x1814f539e: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v14074;

    // 0x1814f53bc: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v14400;

    // 0x1814f53f0: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v14056;

    // 0x1814f53fa: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v14471;

    // 0x1814f5418: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v14501;

    // 0x1814f542f: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v14531;

    // 0x1814f5443: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v14054;

    // 0x1814f5451: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v14591;

    // 0x1814f5459: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v14610;

    // 0x1814f5465: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v14627;

    // 0x1814f5473: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v13314;

    // 0x1814f5495: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v14094;

    // 0x1814f54a2: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v14141;

    // 0x1814f54bd: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x4997;

    // 0x1814f54c6: test r13d, r13d
    *(bytes<0>*)<sym> = 0x7fc46941;

    // 0x1814f54e5: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xfffffffd;

    // 0x1814f54ea: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x3;

    // 0x1814f54fb: test ebx, ebx
    *(bytes<0>*)<sym> = 0x7ffffffc;

    // 0x1814f551d: cmp edi, eax
    *(bytes<0>*)<sym> = 0x7fc41faa;

    // 0x1814f5527: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x7fffffff;

    // 0x1814f5684: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v15410;

    // 0x1814f56b8: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2700a004c47d006d;

    // 0x1814f56cb: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2700a004c47d006e;

    // 0x1814f56d4: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v15488;

    // 0x1814f56f2: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v15509;

    // 0x1814f570a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x48;

    // 0x1814f5728: mov qword ptr [rbx + rcx], r14
    *(uint8_t*)0x7fff001feca7 = t801;
    *(uint8_t*)0x7fff001feca6 = t802;
    *(uint8_t*)0x7fff001feca5 = t803;
    *(uint8_t*)0x7fff001feca4 = t804;
    *(uint8_t*)0x7fff001feca3 = t805;
    *(uint8_t*)0x7fff001feca2 = t806;
    *(uint8_t*)0x7fff001feca1 = t807;
    *(uint64_t*)0x7fff001feca0 = v15567;

    // 0x1814f574c: cmp r8, rax
    *(bytes<0>*)<sym> = 0xefd0d54f7ffcc9ee;

    // 0x1814f5761: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v15676;

    // 0x1814f5785: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x5e;
    *(uint8_t*)0x7fff001fed0e = 0x67;
    *(uint8_t*)0x7fff001fed0d = 0xb6;
    *(uint8_t*)0x7fff001fed0c = 0x38;
    *(uint8_t*)0x7fff001fed0b = 0xc1;
    *(uint8_t*)0x7fff001fed0a = 0x51;
    *(uint8_t*)0x7fff001fed09 = 0xc6;
    *(uint64_t*)0x7fff001fed08 = v15697;

    // 0x1814f57a9: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v15713;

    // 0x1814f5822: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v15642;

    // 0x1814f582a: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v15930;

    // 0x1814f5843: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v15951;

    // 0x1814f5870: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x50;

    // 0x1814f5880: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v16020;

    // 0x1814f58a1: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v16061;

    // 0x1814f58b0: cmp rdi, 0x58
    *(bytes<0>*)<sym> = 0x7001ff000;

    // 0x1814f58c1: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v16110;

    // 0x1814f58da: mov qword ptr [rbp - 0x110], rbx
    *(uint64_t*)0x7fff001fed20 = v16147;

    // 0x1814f58e1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x60;

    // 0x1814f58f4: mov qword ptr [rbx + rsi], rax
    *(uint64_t*)0x7fff001feca0 = v16180;

    // 0x1814f58ff: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v16202;

    // 0x1814f593c: mov qword ptr [rbp - 0x120], r14
    *(uint64_t*)0x7fff001fed10 = v16272;

    // 0x1814f59ac: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v16404;

    // 0x1814f59c1: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v16426;

    // 0x1814f59d6: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v16447;

    // 0x1814f59fd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xae54a9cf2197d225;

    // 0x1814f5a37: mov qword ptr [rcx + r14], rsi
    *(uint8_t*)0x7fff001feca7 = 0x68;
    *(uint8_t*)0x7fff001feca6 = 0xc6;
    *(uint8_t*)0x7fff001feca5 = 0xa1;
    *(uint8_t*)0x7fff001feca4 = 0x8e;
    *(uint8_t*)0x7fff001feca3 = 0xb;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xd1;
    *(uint64_t*)0x7fff001feca0 = v16178;

    // 0x1814f5a43: mov qword ptr [rsi + rcx - 0x48], r10
    *(uint64_t*)0x7fff001ff048 = v15978;

    // 0x1814f5a5c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x18167e706a4bc369;

    // 0x1814f5aab: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xab54157644a94977;

    // 0x1814f5b20: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v16808;

    // 0x1814f5b2b: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v16828;

    // 0x1814f5b55: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v16874;

    // 0x1814f5b6d: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v16900;

    // 0x1814f5bc0: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v16998;

    // 0x1814f5c0b: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v17096;

    // 0x1814f5c18: mov dword ptr [rbp - 0xc4], ecx
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1814f5c5d: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v17180;

    // 0x1814f5c7e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v17220;

    // 0x1814f5c8a: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v17242;

    // 0x1814f5d57: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v17473;

    // 0x1814f5da2: cmp r13, rax
    *(bytes<0>*)<sym> = t808;

    // 0x1814f5db7: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v17585;

    // 0x1814f5e40: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v17706;

    // 0x1814f5e54: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v17774;

    // 0x1814f5e8c: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v17816;

    // 0x1814f5e96: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v17831;

    // 0x1814f5eae: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v17862;

    // 0x1814f5ecb: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v17914;

    // 0x1814f5ed9: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v17938;

    // 0x1814f5faa: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v18076;

    // 0x1814f5fd8: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v18225;

    // 0x1814f6036: mov qword ptr [r13], rsi
    *(uint8_t*)0x7fff001fee47 = 0x4e;
    *(uint8_t*)0x7fff001fee46 = 0xee;
    *(uint8_t*)0x7fff001fee45 = 0x78;
    *(uint8_t*)0x7fff001fee44 = 0xc1;
    *(uint8_t*)0x7fff001fee43 = 0x9c;
    *(uint8_t*)0x7fff001fee42 = 0x1d;
    *(uint8_t*)0x7fff001fee41 = 0x53;
    *(uint64_t*)0x7fff001fee40 = v18340;

    // 0x1814f6047: mov qword ptr [r13 + 8], rcx
    *(uint64_t*)0x7fff001fee48 = v18369;

    // 0x1814f606a: mov qword ptr [r13 + 0x20], r14
    *(uint64_t*)0x7fff001fee60 = v18430;

    // 0x1814f606e: mov qword ptr [r13 + 0x18], r8
    *(uint64_t*)0x7fff001fee58 = v18422;

    // 0x1814f6106: mov qword ptr [r13 + 0x80], r11
    *(uint64_t*)0x7fff001feec0 = v18626;

    // 0x1814f616b: mov qword ptr [r13 + 0xc0], r9
    *(uint64_t*)0x7fff001fef00 = v18720;

    // 0x1814f61c8: mov qword ptr [r13 + 0xf0], r14
    *(uint64_t*)0x7fff001fef30 = v18763;

    // 0x1814f61fa: mov qword ptr [r13 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t809;
    *(uint8_t*)0x7fff001fef66 = t810;
    *(uint8_t*)0x7fff001fef65 = t811;
    *(uint8_t*)0x7fff001fef64 = t812;
    *(uint8_t*)0x7fff001fef63 = t813;
    *(uint8_t*)0x7fff001fef62 = t814;
    *(uint8_t*)0x7fff001fef61 = t815;
    *(uint64_t*)0x7fff001fef60 = v18795;

    // 0x1814f6201: mov qword ptr [r13 + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v18896;

    // 0x1814f6208: mov qword ptr [r13 + 0x148], rdx
    *(uint64_t*)0x7fff001fef88 = v18904;

    // 0x1814f6249: mov qword ptr [r13 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t816;
    *(uint8_t*)0x7fff001fefb6 = t817;
    *(uint8_t*)0x7fff001fefb5 = t818;
    *(uint8_t*)0x7fff001fefb4 = t819;
    *(uint8_t*)0x7fff001fefb3 = t820;
    *(uint8_t*)0x7fff001fefb2 = t821;
    *(uint8_t*)0x7fff001fefb1 = t822;
    *(uint64_t*)0x7fff001fefb0 = v18979;

    // 0x1814f6289: mov qword ptr [r13 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v19045;

    // 0x1814f6290: mov qword ptr [r13 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v19053;

    // 0x1814f62ec: mov qword ptr [r13 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v19147;

    // 0x1814f6389: mov qword ptr [r13 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v19301;

    // 0x1814f63f3: mov qword ptr [r13 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v19410;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v19549;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0xff;
    *(uint8_t*)0x7fff001ff03e = 0xff;
    *(uint8_t*)0x7fff001ff03d = 0xff;
    *(uint8_t*)0x7fff001ff03c = 0xff;
    *(uint8_t*)0x7fff001ff03b = 0xff;
    *(uint8_t*)0x7fff001ff03a = 0xff;
    *(uint8_t*)0x7fff001ff039 = 0xff;
    *(uint128_t*)0x7fff001ff038 = 0xfffffffffffffffe;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t823;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v8204;
    *(uint8_t*)0x7fff001ff026 = v8205;
    *(uint8_t*)0x7fff001ff025 = v8206;
    *(uint8_t*)0x7fff001ff024 = v8207;
    *(uint8_t*)0x7fff001ff023 = v8208;
    *(uint8_t*)0x7fff001ff022 = v8209;
    *(uint8_t*)0x7fff001ff021 = v8210;
    *(uint8_t*)0x7fff001ff020 = v8211;
    *(uint8_t*)0x7fff001ff01f = v18988;
    *(uint8_t*)0x7fff001ff01e = v18989;
    *(uint8_t*)0x7fff001ff01d = v18990;
    *(uint8_t*)0x7fff001ff01c = v18991;
    *(uint8_t*)0x7fff001ff01b = v18992;
    *(uint8_t*)0x7fff001ff01a = v18993;
    *(uint8_t*)0x7fff001ff019 = v18994;
    *(uint128_t*)0x7fff001ff018 = v19635;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t824;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v8125;
    *(uint8_t*)0x7fff001fefe6 = v8126;
    *(uint8_t*)0x7fff001fefe5 = v8127;
    *(uint8_t*)0x7fff001fefe4 = v8128;
    *(uint8_t*)0x7fff001fefe3 = v8129;
    *(uint8_t*)0x7fff001fefe2 = v8130;
    *(uint8_t*)0x7fff001fefe1 = v8131;
    *(uint8_t*)0x7fff001fefdf = v8106;
    *(uint8_t*)0x7fff001fefde = v8107;
    *(uint8_t*)0x7fff001fefdd = v8108;
    *(uint8_t*)0x7fff001fefdc = v8109;
    *(uint8_t*)0x7fff001fefdb = v8110;
    *(uint8_t*)0x7fff001fefda = v8111;
    *(uint8_t*)0x7fff001fefd9 = v8112;
    *(uint128_t*)0x7fff001fefd8 = v19756;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t825;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v8114;
    *(uint8_t*)0x7fff001fefd6 = v8115;
    *(uint8_t*)0x7fff001fefd5 = v8116;
    *(uint8_t*)0x7fff001fefd4 = v8117;
    *(uint8_t*)0x7fff001fefd3 = v8118;
    *(uint8_t*)0x7fff001fefd2 = v8119;
    *(uint8_t*)0x7fff001fefd1 = v8120;
    *(uint8_t*)0x7fff001fefcf = v18915;
    *(uint8_t*)0x7fff001fefce = v18916;
    *(uint8_t*)0x7fff001fefcd = v18917;
    *(uint8_t*)0x7fff001fefcc = v18918;
    *(uint8_t*)0x7fff001fefcb = v18919;
    *(uint8_t*)0x7fff001fefca = v18920;
    *(uint8_t*)0x7fff001fefc9 = v18921;
    *(uint128_t*)0x7fff001fefc8 = v19787;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x60;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x4;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x6000000004000000000000000000;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t826;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v7986;
    *(uint8_t*)0x7fff001fef76 = v7987;
    *(uint8_t*)0x7fff001fef75 = v7988;
    *(uint8_t*)0x7fff001fef74 = v7989;
    *(uint8_t*)0x7fff001fef73 = v7990;
    *(uint8_t*)0x7fff001fef72 = v7991;
    *(uint8_t*)0x7fff001fef71 = v7992;
    *(uint8_t*)0x7fff001fef70 = v7993;
    *(uint8_t*)0x7fff001fef6f = v18729;
    *(uint8_t*)0x7fff001fef6e = v18730;
    *(uint8_t*)0x7fff001fef6d = v18731;
    *(uint8_t*)0x7fff001fef6c = v18732;
    *(uint8_t*)0x7fff001fef6b = v18733;
    *(uint8_t*)0x7fff001fef6a = v18734;
    *(uint8_t*)0x7fff001fef69 = v18735;
    *(uint128_t*)0x7fff001fef68 = v19968;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t827;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v7947;
    *(uint8_t*)0x7fff001fef66 = v7948;
    *(uint8_t*)0x7fff001fef65 = v7949;
    *(uint8_t*)0x7fff001fef64 = v7950;
    *(uint8_t*)0x7fff001fef63 = v7951;
    *(uint8_t*)0x7fff001fef62 = v7952;
    *(uint8_t*)0x7fff001fef61 = v7953;
    *(uint8_t*)0x7fff001fef5f = v7928;
    *(uint8_t*)0x7fff001fef5e = v7929;
    *(uint8_t*)0x7fff001fef5d = v7930;
    *(uint8_t*)0x7fff001fef5c = v7931;
    *(uint8_t*)0x7fff001fef5b = v7932;
    *(uint8_t*)0x7fff001fef5a = v7933;
    *(uint8_t*)0x7fff001fef59 = v7934;
    *(uint128_t*)0x7fff001fef58 = v19999;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t828;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v7936;
    *(uint8_t*)0x7fff001fef56 = v7937;
    *(uint8_t*)0x7fff001fef55 = v7938;
    *(uint8_t*)0x7fff001fef54 = v7939;
    *(uint8_t*)0x7fff001fef53 = v7940;
    *(uint8_t*)0x7fff001fef52 = v7941;
    *(uint8_t*)0x7fff001fef51 = v7942;
    *(uint8_t*)0x7fff001fef4f = v7917;
    *(uint8_t*)0x7fff001fef4e = v7918;
    *(uint8_t*)0x7fff001fef4d = v7919;
    *(uint8_t*)0x7fff001fef4c = v7920;
    *(uint8_t*)0x7fff001fef4b = v7921;
    *(uint8_t*)0x7fff001fef4a = v7922;
    *(uint8_t*)0x7fff001fef49 = v7923;
    *(uint128_t*)0x7fff001fef48 = v20030;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0xee;
    *(uint8_t*)0x7fff001fef2a = 0xac;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x1400000000eeac000c;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x1;
    *(uint8_t*)0x7fff001fef23 = 0x80;
    *(uint8_t*)0x7fff001fef22 = 0x3b;
    *(uint8_t*)0x7fff001fef21 = 0x96;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x1803b96bf0000000000000000;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x7f;
    *(uint8_t*)0x7fff001feefa = 0xff;
    *(uint8_t*)0x7fff001feef9 = 0xb6;
    *(uint128_t*)0x7fff001feef8 = 0x17fffb669;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t829;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v7736;
    *(uint8_t*)0x7fff001feee6 = v7737;
    *(uint8_t*)0x7fff001feee5 = v7738;
    *(uint8_t*)0x7fff001feee4 = v7739;
    *(uint8_t*)0x7fff001feee3 = v7740;
    *(uint8_t*)0x7fff001feee2 = v7741;
    *(uint8_t*)0x7fff001feee1 = v7742;
    *(uint8_t*)0x7fff001feedf = v7717;
    *(uint8_t*)0x7fff001feede = v7718;
    *(uint8_t*)0x7fff001feedd = v7719;
    *(uint8_t*)0x7fff001feedc = v7720;
    *(uint8_t*)0x7fff001feedb = v7721;
    *(uint8_t*)0x7fff001feeda = v7722;
    *(uint8_t*)0x7fff001feed9 = v7723;
    *(uint128_t*)0x7fff001feed8 = v20241;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x16;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x4eee78c19c1d53f9;

    // 0x181785a20: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feeaf = 0x93;
    *(uint8_t*)0x7fff001feeae = 0xdb;
    *(uint8_t*)0x7fff001feead = 0xd0;
    *(uint8_t*)0x7fff001feeac = 0x9d;
    *(uint8_t*)0x7fff001feeab = 0xdc;
    *(uint8_t*)0x7fff001feeaa = 0xee;
    *(uint8_t*)0x7fff001feea9 = 0x59;
    *(uint64_t*)0x7fff001feea8 = v20386;

    // 0x181785a31: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff04f = 0xe0;
    *(uint8_t*)0x7fff001ff04e = 0x3e;
    *(uint8_t*)0x7fff001ff04d = 0xa2;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0xac;
    *(uint8_t*)0x7fff001ff04a = 0x51;
    *(uint8_t*)0x7fff001ff049 = 0x7a;
    *(uint64_t*)0x7fff001ff048 = v20407;

    // 0x1814f51f7: push rbp
    *(uint8_t*)0x7fff001fee97 = t830;
    *(uint8_t*)0x7fff001fee96 = t831;
    *(uint8_t*)0x7fff001fee95 = t832;
    *(uint8_t*)0x7fff001fee94 = t833;
    *(uint8_t*)0x7fff001fee93 = t834;
    *(uint8_t*)0x7fff001fee92 = t835;
    *(uint8_t*)0x7fff001fee91 = t836;
    *(uint64_t*)0x7fff001fee90 = v19545;

    // 0x1814f5206: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fedaf = 0x93;
    *(uint8_t*)0x7fff001fedae = 0xdb;
    *(uint8_t*)0x7fff001fedad = 0xd0;
    *(uint8_t*)0x7fff001fedac = 0x9d;
    *(uint8_t*)0x7fff001fedab = 0xdc;
    *(uint8_t*)0x7fff001fedaa = 0xee;
    *(uint8_t*)0x7fff001feda9 = 0x59;
    *(uint64_t*)0x7fff001feda8 = v20468;

    // 0x1814f5212: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v20481;

    // 0x1814f521e: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v20494;

    // 0x1814f522a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v20507;

    // 0x1814f5252: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7c77fdc227a1afa6;

    // 0x1814f52ac: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fed27 = t837;
    *(uint8_t*)0x7fff001fed26 = t838;
    *(uint8_t*)0x7fff001fed25 = t839;
    *(uint8_t*)0x7fff001fed24 = t840;
    *(uint8_t*)0x7fff001fed23 = t841;
    *(uint8_t*)0x7fff001fed22 = t842;
    *(uint8_t*)0x7fff001fed21 = t843;
    *(uint64_t*)0x7fff001fed20 = v20616;

    // 0x1814f52c0: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0xee;
    *(uint8_t*)0x7fff001fed4a = 0xac;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v20637;

    // 0x1814f52cf: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v20650;

    // 0x1814f52de: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fee48 = v20663;

    // 0x1814f52ea: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fed47 = t844;
    *(uint8_t*)0x7fff001fed46 = t845;
    *(uint8_t*)0x7fff001fed45 = t846;
    *(uint8_t*)0x7fff001fed44 = t847;
    *(uint8_t*)0x7fff001fed43 = t848;
    *(uint8_t*)0x7fff001fed42 = t849;
    *(uint8_t*)0x7fff001fed41 = t850;
    *(uint64_t*)0x7fff001fed40 = v20676;

    // 0x1814f52f9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee67 = t851;
    *(uint8_t*)0x7fff001fee66 = t852;
    *(uint8_t*)0x7fff001fee65 = t853;
    *(uint8_t*)0x7fff001fee64 = t854;
    *(uint8_t*)0x7fff001fee63 = t855;
    *(uint8_t*)0x7fff001fee62 = t856;
    *(uint8_t*)0x7fff001fee61 = t857;
    *(uint64_t*)0x7fff001fee60 = v20689;

    // 0x1814f5305: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v20702;

    // 0x1814f5314: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v20715;

    // 0x1814f5323: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v20728;

    // 0x1814f5332: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v20741;

    // 0x1814f5341: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v20754;

    // 0x1814f5352: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed07 = t844;
    *(uint8_t*)0x7fff001fed06 = t845;
    *(uint8_t*)0x7fff001fed05 = t846;
    *(uint8_t*)0x7fff001fed04 = t847;
    *(uint8_t*)0x7fff001fed03 = t848;
    *(uint8_t*)0x7fff001fed02 = t849;
    *(uint8_t*)0x7fff001fed01 = t850;
    *(uint64_t*)0x7fff001fed00 = v20676;

    // 0x1814f538a: mov qword ptr [rcx + rax], r9
    *(uint64_t*)0x7fff001fed00 = v20481;

    // 0x1814f539e: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee80 = v20568;

    // 0x1814f53bc: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fee57 = 0x64;
    *(uint8_t*)0x7fff001fee56 = 0xd8;
    *(uint8_t*)0x7fff001fee55 = 0x5c;
    *(uint8_t*)0x7fff001fee54 = 0x2a;
    *(uint8_t*)0x7fff001fee53 = 0x46;
    *(uint8_t*)0x7fff001fee52 = 0x16;
    *(uint8_t*)0x7fff001fee51 = 0x34;
    *(uint64_t*)0x7fff001fee50 = v20894;

    // 0x1814f53f0: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v20550;

    // 0x1814f53fa: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fee30 = v20965;

    // 0x1814f5418: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee78 = v20995;

    // 0x1814f542f: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fee38 = v21025;

    // 0x1814f5443: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v20548;

    // 0x1814f5451: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee70 = v21085;

    // 0x1814f5459: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fee28 = v21104;

    // 0x1814f5465: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fee58 = v21121;

    // 0x1814f5473: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v20363;

    // 0x1814f5495: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x7f;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xb6;
    *(uint64_t*)0x7fff001fedc0 = v20588;

    // 0x1814f54a2: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fedf0 = v20635;

    // 0x1814f54bd: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x4997;

    // 0x1814f54c6: test r13d, r13d
    *(bytes<0>*)<sym> = 0x7fc46941;

    // 0x1814f54e5: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xfffffffd;

    // 0x1814f54ea: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x3;

    // 0x1814f54fb: test ebx, ebx
    *(bytes<0>*)<sym> = 0x7ffffffc;

    // 0x1814f551d: cmp edi, eax
    *(bytes<0>*)<sym> = 0x7fc41faa;

    // 0x1814f5527: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x7fffffff;

    // 0x1814f5684: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v21904;

    // 0x1814f56b8: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5c8dda75de3ba9cb;

    // 0x1814f56cb: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5c8dda75de3ba9cc;

    // 0x1814f56d4: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v21982;

    // 0x1814f56f2: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fede8 = v22003;

    // 0x1814f570a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x48;

    // 0x1814f5728: mov qword ptr [rbx + rcx], r14
    *(uint64_t*)0x7fff001fed00 = v22061;

    // 0x1814f574c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x255e0fc099bb734c;

    // 0x1814f5761: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xf0;
    *(uint64_t*)0x7fff001fee10 = v22170;

    // 0x1814f5785: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed6f = 0x14;
    *(uint8_t*)0x7fff001fed6e = 0xe8;
    *(uint8_t*)0x7fff001fed6d = 0x73;
    *(uint8_t*)0x7fff001fed6c = 0xb7;
    *(uint8_t*)0x7fff001fed6b = 0xff;
    *(uint8_t*)0x7fff001fed6a = 0x92;
    *(uint8_t*)0x7fff001fed69 = 0x6d;
    *(uint64_t*)0x7fff001fed68 = v22191;

    // 0x1814f57a9: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fee27 = 0xe0;
    *(uint8_t*)0x7fff001fee26 = 0x3e;
    *(uint8_t*)0x7fff001fee25 = 0xa2;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0xac;
    *(uint8_t*)0x7fff001fee22 = 0x51;
    *(uint8_t*)0x7fff001fee21 = 0x7a;
    *(uint64_t*)0x7fff001fee20 = v22207;

    // 0x1814f5822: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v22136;

    // 0x1814f582a: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee80 = v22424;

    // 0x1814f5843: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed67 = 0x6f;
    *(uint8_t*)0x7fff001fed66 = 0x3a;
    *(uint8_t*)0x7fff001fed65 = 0xa;
    *(uint8_t*)0x7fff001fed64 = 0xec;
    *(uint8_t*)0x7fff001fed63 = 0x29;
    *(uint8_t*)0x7fff001fed62 = 0x40;
    *(uint8_t*)0x7fff001fed61 = 0x4d;
    *(uint64_t*)0x7fff001fed60 = v22445;

    // 0x1814f5870: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x50;

    // 0x1814f5880: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v22514;

    // 0x1814f58a1: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fee0f = 0xff;
    *(uint8_t*)0x7fff001fee0e = 0xff;
    *(uint8_t*)0x7fff001fee0d = 0xff;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0xff;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xfc;
    *(uint64_t*)0x7fff001fee08 = v22555;

    // 0x1814f58b0: cmp rdi, 0x58
    *(bytes<0>*)<sym> = 0x7001ff000;

    // 0x1814f58c1: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v22604;

    // 0x1814f58da: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed87 = 0xff;
    *(uint8_t*)0x7fff001fed86 = 0xff;
    *(uint8_t*)0x7fff001fed85 = 0xff;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0xff;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xfc;
    *(uint64_t*)0x7fff001fed80 = v22641;

    // 0x1814f58e1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x60;

    // 0x1814f58f4: mov qword ptr [rbx + rsi], rax
    *(uint64_t*)0x7fff001fed00 = v22674;

    // 0x1814f58ff: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v22696;

    // 0x1814f593c: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0xff;
    *(uint8_t*)0x7fff001fed75 = 0xff;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0xff;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xfc;
    *(uint64_t*)0x7fff001fed70 = v22766;

    // 0x1814f59ac: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v22898;

    // 0x1814f59c1: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee7f = 0x84;
    *(uint8_t*)0x7fff001fee7e = 0xc5;
    *(uint8_t*)0x7fff001fee7d = 0x92;
    *(uint8_t*)0x7fff001fee7c = 0xfc;
    *(uint8_t*)0x7fff001fee7b = 0x7;
    *(uint8_t*)0x7fff001fee7a = 0x86;
    *(uint8_t*)0x7fff001fee79 = 0xb1;
    *(uint64_t*)0x7fff001fee78 = v22920;

    // 0x1814f59d6: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fedef = 0x18;
    *(uint8_t*)0x7fff001fedee = 0xe2;
    *(uint8_t*)0x7fff001feded = 0x1;
    *(uint8_t*)0x7fff001fedec = 0xa5;
    *(uint8_t*)0x7fff001fedeb = 0xee;
    *(uint8_t*)0x7fff001fedea = 0xe0;
    *(uint8_t*)0x7fff001fede9 = 0x97;
    *(uint64_t*)0x7fff001fede8 = v22941;

    // 0x1814f59fd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xae54a9cf2197d225;

    // 0x1814f5a37: mov qword ptr [rcx + r14], rsi
    *(uint64_t*)0x7fff001fed00 = v22672;

    // 0x1814f5a43: mov qword ptr [rsi + rcx - 0x48], r10
    *(uint8_t*)0x7fff001fed07 = 0x3a;
    *(uint8_t*)0x7fff001fed06 = 0x75;
    *(uint8_t*)0x7fff001fed05 = 0x3b;
    *(uint8_t*)0x7fff001fed04 = 0x8b;
    *(uint8_t*)0x7fff001fed03 = 0x29;
    *(uint8_t*)0x7fff001fed02 = 0x3d;
    *(uint8_t*)0x7fff001fed01 = 0x98;
    *(uint64_t*)0x7fff001fed00 = v22472;

    // 0x1814f5a5c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x18167e706a4bc369;

    // 0x1814f5aab: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xab54157644a94977;

    // 0x1814f5ab2: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee8f = 0x0;

    // 0x1814f5b20: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v23302;

    // 0x1814f5b2b: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v23322;

    // 0x1814f5b55: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v23368;

    // 0x1814f5b6d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed8f = 0xf9;
    *(uint8_t*)0x7fff001fed8e = 0x8e;
    *(uint8_t*)0x7fff001fed8d = 0x46;
    *(uint8_t*)0x7fff001fed8c = 0x46;
    *(uint8_t*)0x7fff001fed8b = 0xab;
    *(uint8_t*)0x7fff001fed8a = 0x61;
    *(uint8_t*)0x7fff001fed89 = 0xec;
    *(uint64_t*)0x7fff001fed88 = v23394;

    // 0x1814f5b78: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee8e = 0x0;

    // 0x1814f5bc0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v23492;

    // 0x1814f5c0b: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed9f = 0x41;
    *(uint8_t*)0x7fff001fed9e = 0xe9;
    *(uint8_t*)0x7fff001fed9d = 0x30;
    *(uint8_t*)0x7fff001fed9c = 0xc6;
    *(uint8_t*)0x7fff001fed9b = 0x80;
    *(uint8_t*)0x7fff001fed9a = 0x1d;
    *(uint8_t*)0x7fff001fed99 = 0x10;
    *(uint64_t*)0x7fff001fed98 = v23590;

    // 0x1814f5c18: mov dword ptr [rbp - 0xc4], ecx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x1814f5c5d: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fedf7 = 0x3c;
    *(uint8_t*)0x7fff001fedf6 = 0xe3;
    *(uint8_t*)0x7fff001fedf5 = 0x4e;
    *(uint8_t*)0x7fff001fedf4 = 0xcb;
    *(uint8_t*)0x7fff001fedf3 = 0xb7;
    *(uint8_t*)0x7fff001fedf2 = 0x19;
    *(uint8_t*)0x7fff001fedf1 = 0x73;
    *(uint64_t*)0x7fff001fedf0 = v23674;

    // 0x1814f5c7e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v23714;

    // 0x1814f5c8a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001feda7 = 0xbb;
    *(uint8_t*)0x7fff001feda6 = 0x12;
    *(uint8_t*)0x7fff001feda5 = 0xa8;
    *(uint8_t*)0x7fff001feda4 = 0x23;
    *(uint8_t*)0x7fff001feda3 = 0xbf;
    *(uint8_t*)0x7fff001feda2 = 0x2e;
    *(uint8_t*)0x7fff001feda1 = 0xf9;
    *(uint64_t*)0x7fff001feda0 = v23736;

    // 0x1814f5d57: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v23967;
```
