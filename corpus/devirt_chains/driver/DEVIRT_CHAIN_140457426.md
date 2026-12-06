# Devirtualized pseudocode — chain driver_140457426

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140457426` |
| seed | `0xc2199d4349c50ff` |
| insns_emulated | `4000` |
| expected_insns | `907` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2559a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1806 |
| raw mem_writes | 6273 |
| stmts after lifting | 4183 |
| constant-only writes before fold | 2182 |
| constant-only writes after fold  | 2182 |
| byte-stores coalesced | 224 |
| stmts killed by DCE | 1619 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.81 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2559c
```

## CSE common sub-expressions

```
    t1 = (v3442 + v3550)
    t2 = (v3444 + v3550)
    t3 = (v4227 ^ v4225)
    t4 = (v4229 * v4225)
    t5 = (v4240 >> 0x3c)
    t6 = (v4249 >> 0x20)
    t7 = (v4251 >> (zext<64>(extract<7:0>(v4242)) & 0x3f))
    t8 = (v4267 ^ v4265)
    t9 = (v4269 * v4265)
   t10 = (v4280 >> 0x3c)
   t11 = (v4289 >> 0x20)
   t12 = (v4291 >> (zext<64>(extract<7:0>(v4282)) & 0x3f))
   t13 = (v4258 ^ v4236)
   t14 = (v4305 * v4225)
   t15 = (v4298 ^ v4276)
   t16 = (v4316 * v4265)
   t17 = (v4329 ^ v4327)
   t18 = (v4331 * v4327)
   t19 = (v4342 >> 0x3c)
   t20 = (v4351 >> 0x20)
   t21 = (v4353 >> (zext<64>(extract<7:0>(v4344)) & 0x3f))
   t22 = (v4360 ^ v4338)
   t23 = (v4367 * v4327)
   t24 = (v4374 ^ v4323)
   t25 = (v4387 ^ v4385)
   t26 = (v4389 * v4385)
   t27 = (v4400 >> 0x3c)
   t28 = (v4409 >> 0x20)
   t29 = (v4411 >> (zext<64>(extract<7:0>(v4402)) & 0x3f))
   t30 = (v4425 ^ v4378)
   t31 = (v4418 ^ v4396)
   t32 = (v4434 * v4385)
   t33 = (v4441 ^ v4323)
   t34 = (v4452 ^ v4445)
   t35 = (v4312 ^ v4323)
   t36 = (v4479 + v4461)
   t37 = (v4454 | v4427)
   t38 = concat(0x0, ((v4501 == 1) ? 0x1 : 0x0))
   t39 = (v4507 ^ v4505)
   t40 = (v4509 * v4505)
   t41 = (v4520 >> 0x3c)
   t42 = (v4529 >> 0x20)
   t43 = (v4531 >> (zext<64>(extract<7:0>(v4522)) & 0x3f))
   t44 = (v4538 ^ v4516)
   t45 = (v4545 * v4505)
   t46 = (v4552 ^ v4323)
   t47 = concat(0x0, ((v4571 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4577)
   t49 = (v4598 ^ v4596)
   t50 = (v4600 * v4596)
   t51 = (v4611 >> 0x3c)
   t52 = (v4620 >> 0x20)
   t53 = (v4622 >> (zext<64>(extract<7:0>(v4613)) & 0x3f))
   t54 = (v4638 ^ v4636)
   t55 = (v4640 * v4636)
   t56 = (v4651 >> 0x3c)
   t57 = (v4660 >> 0x20)
   t58 = (v4662 >> (zext<64>(extract<7:0>(v4653)) & 0x3f))
   t59 = (v4629 ^ v4607)
   t60 = (v4676 * v4596)
   t61 = (v4669 ^ v4647)
   t62 = (v4687 * v4636)
   t63 = (v4694 ^ v4683)
   t64 = (v4705 ^ v4698)
   t65 = (v4716 ^ v4714)
   t66 = (v4718 * v4714)
   t67 = (v4729 >> 0x3c)
   t68 = (v4738 >> 0x20)
   t69 = (v4740 >> (zext<64>(extract<7:0>(v4731)) & 0x3f))
   t70 = (v4747 ^ v4725)
   t71 = (v4754 * v4714)
   t72 = (v4761 ^ v4683)
   t73 = (v4772 ^ v4765)
   t74 = (v4783 ^ v4781)
   t75 = (v4785 * v4781)
   t76 = (v4796 >> 0x3c)
   t77 = (v4805 >> 0x20)
   t78 = (v4807 >> (zext<64>(extract<7:0>(v4798)) & 0x3f))
   t79 = (v4774 | v4707)
   t80 = (v4814 ^ v4792)
   t81 = (v4828 * v4781)
   t82 = (v4835 ^ v4683)
   t83 = (v4846 ^ v4839)
   t84 = (v4481 * v4578)
   t85 = (v4879 - v4855)
   t86 = (v4848 | v4821)
   t87 = concat(0x0, ((v4898 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4904)
   t89 = (v3399 ^ v4925)
   t90 = (v4927 * v4925)
   t91 = (v4938 >> 0x3c)
   t92 = (v4947 >> 0x20)
   t93 = (v4949 >> (zext<64>(extract<7:0>(v4940)) & 0x3f))
   t94 = (v4956 ^ v4934)
   t95 = (v4963 * v4925)
   t96 = (v4970 ^ v4683)
   t97 = (v4889 + v4855)
   t98 = (v4974 - v4981)
   t99 = (v4997 + v4989)
  t100 = (v4999 * v4912)
  t101 = (v5007 + v4981)
  t102 = (v5106 - v5011)
  t103 = (v5070 - v5011)
  t104 = (v5133 - v5129)
  t105 = (v5191 + v5141)
  t106 = (v5129 + v5348)
  t107 = (v5363 + v5011)
  t108 = (v5373 - v5365)
  t109 = (v5573 - v5011)
  t110 = (v5575 - v5129)
  t111 = (v5583 - v5348)
  t112 = (v5591 - v5396)
  t113 = (v5607 + v5599)
  t114 = (v5365 + v3347)
  t115 = (v5617 + v5396)
  t116 = (v5633 + v5625)
  t117 = (v5680 | v4861)
  t118 = (v5682 | v5689)
  t119 = (v5698 * v5672)
  t120 = (v5760 - v5767)
  t121 = (v5767 + v5779)
  t122 = (v5779 + v5713)
  t123 = -(v5791)
  t124 = (v5783 + v5857)
  t125 = (v5829 - v5857)
  t126 = (v5869 + v5672)
  t127 = (v5861 + v5889)
  t128 = (v5879 - v5889)
  t129 = (v5966 * v5968)
  t130 = (v5958 - v5970)
  t131 = (v5982 - v5970)
  t132 = (v5968 - v5970)
  t133 = (v5970 + v3529)
  t134 = (v5984 - v6010)
  t135 = (v5992 - v6010)
  t136 = (v6000 + v6010)
  t137 = (v6042 - v6038)
  t138 = (v6030 + v6038)
  t139 = (v6060 + v6052)
  t140 = (v6062 + v6077)
  t141 = (v6133 | v5689)
  t142 = (v6140 | v6070)
  t143 = (v6147 | v5855)
  t144 = (v6163 * v6161)
  t145 = (v6169 + v6165)
  t146 = zext<?>(v6183)
  t147 = zext<?>(v6191)
  t148 = (v6171 * v3373)
  t149 = -(v6223)
  t150 = (v6223 + v6233)
  t151 = zext<?>(v6267)
  t152 = (v6282 >> 0x16)
  t153 = zext<?>(v6311)
  t154 = zext<?>(v6314)
  t155 = concat(0x0, (((~(v6331) & ~(v6335)) == 1) ? 0x1 : 0x0))
  t156 = concat(0x0, (((~(v6348) & ~(v6352)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v6356)
  t158 = zext<?>(v6367)
  t159 = zext<?>(v6375)
  t160 = zext<?>(v6384)
  t161 = zext<?>(v6393)
  t162 = (v6385 << 0x16)
  t163 = (v6284 >> 0x2c)
  t164 = zext<?>(v6442)
  t165 = concat(0x0, (((~(v6459) & ~(v6463)) == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v6467)
  t167 = concat(0x0, ((v6488 == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v6492)
  t169 = zext<?>(v6500)
  t170 = concat(0x0, (((~(v6517) & ~(v6521)) == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v6579)
  t172 = zext<?>(v6588)
  t173 = concat(0x0, ((v6609 == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v6613)
  t175 = zext<?>(v6621)
  t176 = zext<?>(v6629)
  t177 = zext<?>(v6638)
  t178 = zext<?>(v6647)
  t179 = zext<?>(v6656)
  t180 = (v6665 & v6408)
  t181 = (v6657 << 0x2c)
  t182 = (v6667 - v6681)
  t183 = (v6683 + v6674)
  t184 = (v6681 + v6701)
  t185 = (v6701 + v6233)
  t186 = -(v6715)
  t187 = (v6733 + v6713)
  t188 = (v6890 - v6892)
  t189 = (v6902 * v6894)
  t190 = (v6892 + v6904)
  t191 = (v6916 - v6908)
  t192 = (v6904 + v6928)
  t193 = (v6894 - v6932)
  t194 = -(v6908)
  t195 = (v6950 - v6928)
  t196 = (v6968 - v6928)
  t197 = (v6928 + v6908)
  t198 = (v6976 - v6992)
  t199 = (v6940 - v6992)
  t200 = (v6984 + v6992)
  t201 = (v7004 - v7022)
  t202 = (v7012 + v7022)
  t203 = (v7069 - v7067)
  t204 = (v7067 + v7079)
  t205 = (v7089 - v7081)
  t206 = (v7071 - v7101)
  t207 = (v7115 + v7113)
  t208 = (v7101 + v7081)
  t209 = (v7133 + v7125)
  t210 = (v7187 * v7189)
  t211 = (v7195 * v7189)
  t212 = (v7201 + v7197)
  t213 = (v7197 - v7211)
  t214 = (v7223 + v7215)
  t215 = (v7225 * v4905)
  t216 = (v7215 - v7233)
  t217 = (v7245 + v7237)
  t218 = (v7237 - v7255)
  t219 = (v7267 + v7259)
  t220 = (v7259 - v7277)
  t221 = (v7289 + v7281)
  t222 = (v7281 - v7299)
  t223 = (v7311 + v7303)
  t224 = (v7191 + v3401)
  t225 = (v7325 + v7211)
  t226 = (v7333 + v7233)
  t227 = (v7341 + v7255)
  t228 = (v7349 + v7277)
  t229 = (v7357 + v7299)
  t230 = (v7381 + v7373)
  t231 = (v7383 + v5649)
  t232 = (v7599 * v7597)
  t233 = (v7605 >> 0x20)
  t234 = (v7614 >> 0x3c)
  t235 = (v7607 >> (zext<64>(extract<7:0>(v7616)) & 0x3f))
  t236 = (v7623 ^ v7601)
  t237 = (v7630 * v7597)
  t238 = (v7637 ^ v7595)
  t239 = (v7648 * v7641)
  t240 = -(v7650)
  t241 = (v9096 + v9204)
  t242 = (v9098 + v9204)
  t243 = (v9881 ^ v9879)
  t244 = (v9883 * v9879)
  t245 = (v9894 >> 0x3c)
  t246 = (v9903 >> 0x20)
  t247 = (v9905 >> (zext<64>(extract<7:0>(v9896)) & 0x3f))
  t248 = (v9921 ^ v9919)
  t249 = (v9923 * v9919)
  t250 = (v9934 >> 0x3c)
  t251 = (v9943 >> 0x20)
  t252 = (v9945 >> (zext<64>(extract<7:0>(v9936)) & 0x3f))
  t253 = (v9912 ^ v9890)
  t254 = (v9959 * v9879)
  t255 = (v9952 ^ v9930)
  t256 = (v9970 * v9919)
  t257 = (v9983 ^ v9981)
  t258 = (v9985 * v9981)
  t259 = (v9996 >> 0x3c)
  t260 = (v10005 >> 0x20)
  t261 = (v10007 >> (zext<64>(extract<7:0>(v9998)) & 0x3f))
  t262 = (v10014 ^ v9992)
  t263 = (v10021 * v9981)
  t264 = (v10028 ^ v9977)
  t265 = (v10041 ^ v10039)
  t266 = (v10043 * v10039)
  t267 = (v10054 >> 0x3c)
  t268 = (v10063 >> 0x20)
  t269 = (v10065 >> (zext<64>(extract<7:0>(v10056)) & 0x3f))
  t270 = (v10079 ^ v10032)
  t271 = (v10072 ^ v10050)
  t272 = (v10088 * v10039)
  t273 = (v10095 ^ v9977)
  t274 = (v10106 ^ v10099)
  t275 = (v9966 ^ v9977)
  t276 = (v10133 + v10115)
  t277 = (v10108 | v10081)
  t278 = concat(0x0, ((v10155 == 1) ? 0x1 : 0x0))
  t279 = (v10161 ^ v10159)
  t280 = (v10163 * v10159)
  t281 = (v10174 >> 0x3c)
  t282 = (v10183 >> 0x20)
  t283 = (v10185 >> (zext<64>(extract<7:0>(v10176)) & 0x3f))
  t284 = (v10192 ^ v10170)
  t285 = (v10199 * v10159)
  t286 = (v10206 ^ v9977)
  t287 = concat(0x0, ((v10225 == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v10231)
  t289 = (v10252 ^ v10250)
  t290 = (v10254 * v10250)
  t291 = (v10265 >> 0x3c)
  t292 = (v10274 >> 0x20)
  t293 = (v10276 >> (zext<64>(extract<7:0>(v10267)) & 0x3f))
  t294 = (v10292 ^ v10290)
  t295 = (v10294 * v10290)
  t296 = (v10305 >> 0x3c)
  t297 = (v10314 >> 0x20)
  t298 = (v10316 >> (zext<64>(extract<7:0>(v10307)) & 0x3f))
  t299 = (v10283 ^ v10261)
  t300 = (v10330 * v10250)
  t301 = (v10323 ^ v10301)
  t302 = (v10341 * v10290)
  t303 = (v10348 ^ v10337)
  t304 = (v10359 ^ v10352)
  t305 = (v10370 ^ v10368)
  t306 = (v10372 * v10368)
  t307 = (v10383 >> 0x3c)
  t308 = (v10392 >> 0x20)
  t309 = (v10394 >> (zext<64>(extract<7:0>(v10385)) & 0x3f))
  t310 = (v10401 ^ v10379)
  t311 = (v10408 * v10368)
  t312 = (v10415 ^ v10337)
  t313 = (v10426 ^ v10419)
  t314 = (v10437 ^ v10435)
  t315 = (v10439 * v10435)
  t316 = (v10450 >> 0x3c)
  t317 = (v10459 >> 0x20)
  t318 = (v10461 >> (zext<64>(extract<7:0>(v10452)) & 0x3f))
  t319 = (v10428 | v10361)
  t320 = (v10468 ^ v10446)
  t321 = (v10482 * v10435)
  t322 = (v10489 ^ v10337)
  t323 = (v10500 ^ v10493)
  t324 = (v10135 * v10232)
  t325 = (v10533 - v10509)
  t326 = (v10502 | v10475)
  t327 = concat(0x0, ((v10552 == 1) ? 0x1 : 0x0))
  t328 = zext<?>(v10558)
  t329 = (v9053 ^ v10579)
  t330 = (v10581 * v10579)
  t331 = (v10592 >> 0x3c)
  t332 = (v10601 >> 0x20)
  t333 = (v10603 >> (zext<64>(extract<7:0>(v10594)) & 0x3f))
  t334 = (v10610 ^ v10588)
  t335 = (v10617 * v10579)
  t336 = (v10624 ^ v10337)
  t337 = (v10543 + v10509)
  t338 = (v10628 - v10635)
  t339 = (v10651 + v10643)
  t340 = (v10653 * v10566)
  t341 = (v10661 + v10635)
  t342 = (v10760 - v10665)
  t343 = (v10724 - v10665)
  t344 = (v10787 - v10783)
  t345 = (v10845 + v10795)
  t346 = (v10783 + v11002)
  t347 = (v11017 + v10665)
  t348 = (v11027 - v11019)
  t349 = (v11227 - v10665)
  t350 = (v11229 - v10783)
  t351 = (v11237 - v11002)
  t352 = (v11261 + v11253)
  t353 = (v11019 + v9001)
  t354 = (v11287 + v11279)
  t355 = (v11334 | v10515)
  t356 = (v11336 | v11343)
  t357 = (v11352 * v11326)
  t358 = (v11393 & v11412)
  t359 = (v11414 - v11421)
  t360 = (v11421 + v11433)
  t361 = (v11433 + v11367)
  t362 = -(v11445)
  t363 = (v11437 + v11511)
  t364 = (v11483 - v11511)
  t365 = (v11523 + v11326)
  t366 = (v11595 >> 0x29)
  t367 = (v11597 + v9204)
  t368 = (v11620 * v11622)
  t369 = (v11612 - v11624)
  t370 = (v11636 - v11624)
  t371 = (v11622 - v11624)
  t372 = (v11624 + v9183)
  t373 = (v11638 - v11664)
  t374 = (v11646 - v11664)
  t375 = (v11654 + v11664)
  t376 = (v11696 - v11692)
  t377 = (v11684 + v11692)
  t378 = (v11714 + v11706)
  t379 = (v11787 | v11343)
  t380 = (v11801 | v11509)
  t381 = (v11817 * v11815)
  t382 = (v11823 + v11819)
  t383 = zext<?>(v11837)
  t384 = zext<?>(v11845)
  t385 = (v11825 * v9027)
  t386 = -(v11877)
  t387 = (v11877 + v11887)
  t388 = zext<?>(v11921)
  t389 = (v11936 >> 0x16)
  t390 = zext<?>(v11965)
  t391 = zext<?>(v11968)
  t392 = concat(0x0, (((~(v11985) & ~(v11989)) == 1) ? 0x1 : 0x0))
  t393 = concat(0x0, (((~(v12002) & ~(v12006)) == 1) ? 0x1 : 0x0))
  t394 = zext<?>(v12010)
  t395 = zext<?>(v12021)
  t396 = zext<?>(v12029)
  t397 = zext<?>(v12038)
  t398 = zext<?>(v12047)
  t399 = (v12039 << 0x16)
  t400 = (v11938 >> 0x2c)
  t401 = zext<?>(v12096)
  t402 = concat(0x0, (((~(v12113) & ~(v12117)) == 1) ? 0x1 : 0x0))
  t403 = zext<?>(v12121)
  t404 = concat(0x0, ((v12142 == 1) ? 0x1 : 0x0))
  t405 = zext<?>(v12146)
  t406 = zext<?>(v12154)
  t407 = concat(0x0, (((~(v12171) & ~(v12175)) == 1) ? 0x1 : 0x0))
  t408 = zext<?>(v12233)
  t409 = zext<?>(v12242)
  t410 = concat(0x0, ((v12263 == 1) ? 0x1 : 0x0))
  t411 = zext<?>(v12267)
  t412 = zext<?>(v12275)
  t413 = zext<?>(v12283)
  t414 = zext<?>(v12292)
  t415 = zext<?>(v12301)
  t416 = zext<?>(v12310)
  t417 = (v12319 & v12062)
  t418 = (v12311 << 0x2c)
  t419 = (v12321 - v12335)
  t420 = (v12337 + v12328)
  t421 = (v12335 + v12355)
  t422 = (v12355 + v11887)
  t423 = -(v12369)
  t424 = (v12544 - v12546)
  t425 = (v12556 * v12548)
  t426 = (v12546 + v12558)
  t427 = (v12570 - v12562)
  t428 = (v12558 + v12582)
  t429 = (v12548 - v12586)
  t430 = -(v12562)
  t431 = (v12604 - v12582)
  t432 = (v12622 - v12582)
  t433 = (v12582 + v12562)
  t434 = (v12630 - v12646)
  t435 = (v12594 - v12646)
  t436 = (v12638 + v12646)
  t437 = (v12723 - v12721)
  t438 = (v12721 + v12733)
  t439 = (v12743 - v12735)
  t440 = (v12725 - v12755)
  t441 = (v12769 + v12767)
  t442 = (v12755 + v12735)
  t443 = (v12787 + v12779)
  t444 = (v12841 * v12843)
  t445 = (v12849 * v12843)
  t446 = (v12855 + v12851)
  t447 = (v12851 - v12865)
  t448 = (v12877 + v12869)
  t449 = (v12879 * v10559)
  t450 = (v12869 - v12887)
  t451 = (v12899 + v12891)
  t452 = (v12891 - v12909)
  t453 = (v12921 + v12913)
  t454 = (v12913 - v12931)
  t455 = (v12943 + v12935)
  t456 = (v12965 + v12957)
  t457 = (v12845 + v9055)
  t458 = (v12979 + v12865)
  t459 = (v12987 + v12887)
  t460 = (v12995 + v12909)
  t461 = (v13003 + v12931)
  t462 = (v13035 + v13027)
  t463 = (v13037 + v11303)
  t464 = (v13219 * v13217)
  t465 = (v13225 >> 0x20)
  t466 = (v13234 >> 0x3c)
  t467 = (v13227 >> (zext<64>(extract<7:0>(v13236)) & 0x3f))
  t468 = (v13243 ^ v13221)
  t469 = (v13252 * v13217)
  t470 = (v13259 ^ v13213)
  t471 = (v13215 << 0x30)
  t472 = (v13270 | v13109)
  t473 = (v13284 * v13263)
  t474 = -(v13286)
  t475 = (v13302 * v13263)
  t476 = (v13308 ^ v13213)
  t477 = (v13310 ^ v13304)
  t478 = (v13324 * v13263)
  t479 = (v13330 - v13326)
  t480 = extract<63:56>(v2048)
  t481 = extract<55:48>(v2048)
  t482 = extract<47:40>(v2048)
  t483 = extract<39:32>(v2048)
  t484 = extract<31:24>(v2048)
  t485 = extract<23:16>(v2048)
  t486 = extract<15:8>(v2048)
  t487 = extract<63:56>(v2050)
  t488 = extract<55:48>(v2050)
  t489 = extract<47:40>(v2050)
  t490 = extract<39:32>(v2050)
  t491 = extract<31:24>(v2050)
  t492 = extract<23:16>(v2050)
  t493 = extract<15:8>(v2050)
  t494 = extract<63:56>(v2054)
  t495 = extract<55:48>(v2054)
  t496 = extract<47:40>(v2054)
  t497 = extract<39:32>(v2054)
  t498 = extract<31:24>(v2054)
  t499 = extract<23:16>(v2054)
  t500 = extract<15:8>(v2054)
  t501 = extract<63:56>(v2058)
  t502 = extract<55:48>(v2058)
  t503 = extract<47:40>(v2058)
  t504 = extract<39:32>(v2058)
  t505 = extract<31:24>(v2058)
  t506 = extract<23:16>(v2058)
  t507 = extract<15:8>(v2058)
  t508 = extract<63:56>(v2056)
  t509 = extract<55:48>(v2056)
  t510 = extract<47:40>(v2056)
  t511 = extract<39:32>(v2056)
  t512 = extract<31:24>(v2056)
  t513 = extract<23:16>(v2056)
  t514 = extract<15:8>(v2056)
  t515 = extract<63:56>(v2051)
  t516 = extract<55:48>(v2051)
  t517 = extract<47:40>(v2051)
  t518 = extract<39:32>(v2051)
  t519 = extract<31:24>(v2051)
  t520 = extract<23:16>(v2051)
  t521 = extract<15:8>(v2051)
  t522 = extract<63:56>(v2053)
  t523 = extract<55:48>(v2053)
  t524 = extract<47:40>(v2053)
  t525 = extract<39:32>(v2053)
  t526 = extract<31:24>(v2053)
  t527 = extract<23:16>(v2053)
  t528 = extract<15:8>(v2053)
  t529 = extract<63:56>(v2055)
  t530 = extract<55:48>(v2055)
  t531 = extract<47:40>(v2055)
  t532 = extract<39:32>(v2055)
  t533 = extract<31:24>(v2055)
  t534 = extract<23:16>(v2055)
  t535 = extract<15:8>(v2055)
  t536 = extract<63:56>(v2057)
  t537 = extract<55:48>(v2057)
  t538 = extract<47:40>(v2057)
  t539 = extract<39:32>(v2057)
  t540 = extract<31:24>(v2057)
  t541 = extract<23:16>(v2057)
  t542 = extract<15:8>(v2057)
  t543 = extract<63:56>(v2403)
  t544 = extract<55:48>(v2403)
  t545 = extract<47:40>(v2403)
  t546 = extract<39:32>(v2403)
  t547 = extract<31:24>(v2403)
  t548 = extract<23:16>(v2403)
  t549 = extract<15:8>(v2403)
  t550 = extract<63:56>(v2059)
  t551 = extract<55:48>(v2059)
  t552 = extract<47:40>(v2059)
  t553 = extract<39:32>(v2059)
  t554 = extract<31:24>(v2059)
  t555 = extract<23:16>(v2059)
  t556 = extract<15:8>(v2059)
  t557 = extract<63:56>(v2049)
  t558 = extract<55:48>(v2049)
  t559 = extract<47:40>(v2049)
  t560 = extract<39:32>(v2049)
  t561 = extract<31:24>(v2049)
  t562 = extract<23:16>(v2049)
  t563 = extract<15:8>(v2049)
  t564 = extract<63:56>(v3360)
  t565 = extract<55:48>(v3360)
  t566 = extract<47:40>(v3360)
  t567 = extract<39:32>(v3360)
  t568 = extract<31:24>(v3360)
  t569 = extract<23:16>(v3360)
  t570 = extract<15:8>(v3360)
  t571 = extract<63:56>(v3386)
  t572 = extract<55:48>(v3386)
  t573 = extract<47:40>(v3386)
  t574 = extract<39:32>(v3386)
  t575 = extract<31:24>(v3386)
  t576 = extract<23:16>(v3386)
  t577 = extract<15:8>(v3386)
  t578 = extract<63:56>(v3403)
  t579 = extract<55:48>(v3403)
  t580 = extract<47:40>(v3403)
  t581 = extract<39:32>(v3403)
  t582 = extract<31:24>(v3403)
  t583 = extract<23:16>(v3403)
  t584 = extract<15:8>(v3403)
  t585 = extract<63:56>(v3416)
  t586 = extract<55:48>(v3416)
  t587 = extract<47:40>(v3416)
  t588 = extract<39:32>(v3416)
  t589 = extract<31:24>(v3416)
  t590 = extract<23:16>(v3416)
  t591 = extract<15:8>(v3416)
  t592 = extract<63:56>(v3429)
  t593 = extract<55:48>(v3429)
  t594 = extract<47:40>(v3429)
  t595 = extract<39:32>(v3429)
  t596 = extract<31:24>(v3429)
  t597 = extract<23:16>(v3429)
  t598 = extract<15:8>(v3429)
  t599 = extract<63:56>(v3569)
  t600 = extract<55:48>(v3569)
  t601 = extract<47:40>(v3569)
  t602 = extract<39:32>(v3569)
  t603 = extract<31:24>(v3569)
  t604 = extract<23:16>(v3569)
  t605 = extract<15:8>(v3569)
  t606 = extract<63:56>(v3588)
  t607 = extract<55:48>(v3588)
  t608 = extract<47:40>(v3588)
  t609 = extract<39:32>(v3588)
  t610 = extract<31:24>(v3588)
  t611 = extract<23:16>(v3588)
  t612 = extract<15:8>(v3588)
  t613 = extract<63:56>(v4461)
  t614 = extract<55:48>(v4461)
  t615 = extract<47:40>(v4461)
  t616 = extract<39:32>(v4461)
  t617 = extract<31:24>(v4461)
  t618 = extract<23:16>(v4461)
  t619 = extract<15:8>(v4461)
  t620 = (v4556 - v4563)
  t621 = (extract<31:0>(v4575) & extract<31:0>(v4503))
  t622 = extract<63:56>(v4578)
  t623 = extract<55:48>(v4578)
  t624 = extract<47:40>(v4578)
  t625 = extract<39:32>(v4578)
  t626 = extract<31:24>(v4577)
  t627 = extract<23:16>(v4577)
  t628 = extract<15:8>(v4577)
  t629 = (extract<31:0>(v4902) & 0x1)
  t630 = extract<63:56>(v4905)
  t631 = extract<55:48>(v4905)
  t632 = extract<47:40>(v4905)
  t633 = extract<39:32>(v4905)
  t634 = extract<31:24>(v4904)
  t635 = extract<23:16>(v4904)
  t636 = extract<15:8>(v4904)
  t637 = extract<63:56>(v5649)
  t638 = extract<55:48>(v5649)
  t639 = extract<47:40>(v5649)
  t640 = extract<39:32>(v5649)
  t641 = extract<31:24>(v5649)
  t642 = extract<23:16>(v5649)
  t643 = extract<15:8>(v5649)
  t644 = extract<63:56>(v5691)
  t645 = extract<55:48>(v5691)
  t646 = extract<47:40>(v5691)
  t647 = extract<39:32>(v5691)
  t648 = extract<31:24>(v5691)
  t649 = extract<23:16>(v5691)
  t650 = extract<15:8>(v5691)
  t651 = extract<63:56>(v6092)
  t652 = extract<55:48>(v6092)
  t653 = extract<47:40>(v6092)
  t654 = extract<39:32>(v6092)
  t655 = extract<31:24>(v6092)
  t656 = extract<23:16>(v6092)
  t657 = extract<15:8>(v6092)
  t658 = extract<31:0>(v6181)
  t659 = extract<63:56>(v6206)
  t660 = extract<55:48>(v6206)
  t661 = extract<47:40>(v6206)
  t662 = extract<39:32>(v6206)
  t663 = extract<31:24>(v6206)
  t664 = extract<23:16>(v6206)
  t665 = extract<15:8>(v6206)
  t666 = extract<63:56>(v6237)
  t667 = extract<55:48>(v6237)
  t668 = extract<47:40>(v6237)
  t669 = extract<39:32>(v6237)
  t670 = extract<31:24>(v6237)
  t671 = extract<23:16>(v6237)
  t672 = extract<15:8>(v6237)
  t673 = (v6191 & 0x3fffff)
  t674 = extract<31:0>(v6286)
  t675 = -(v6267)
  t676 = (v6311 + extract<31:0>(v6337))
  t677 = (v6356 & 0x3fffff)
  t678 = (v6356 - v6314)
  t679 = (v6375 - extract<31:0>(v6354))
  t680 = (0x3fffff & v6384)
  t681 = extract<63:56>(v6415)
  t682 = extract<55:48>(v6415)
  t683 = extract<47:40>(v6415)
  t684 = extract<39:32>(v6415)
  t685 = extract<31:24>(v6415)
  t686 = extract<23:16>(v6415)
  t687 = extract<15:8>(v6415)
  t688 = extract<31:0>(v6415)
  t689 = -(v6367)
  t690 = (extract<31:0>(v6286) + extract<31:0>(v6337))
  t691 = (v6467 & 0x3fffff)
  t692 = (extract<31:0>(v6490) & extract<31:0>(v6337))
  t693 = (v6492 | extract<31:0>(v6465))
  t694 = (v6393 - v6367)
  t695 = extract<63:56>(v6525)
  t696 = extract<55:48>(v6525)
  t697 = extract<47:40>(v6525)
  t698 = extract<39:32>(v6525)
  t699 = extract<31:24>(v6525)
  t700 = extract<23:16>(v6525)
  t701 = extract<15:8>(v6525)
  t702 = extract<63:56>(v5950)
  t703 = extract<55:48>(v5950)
  t704 = extract<47:40>(v5950)
  t705 = extract<39:32>(v5950)
  t706 = extract<31:24>(v5950)
  t707 = extract<23:16>(v5950)
  t708 = extract<15:8>(v5950)
  t709 = extract<63:56>(v6549)
  t710 = extract<55:48>(v6549)
  t711 = extract<47:40>(v6549)
  t712 = extract<39:32>(v6549)
  t713 = extract<31:24>(v6549)
  t714 = extract<23:16>(v6549)
  t715 = extract<15:8>(v6549)
  t716 = extract<63:56>(v6562)
  t717 = extract<55:48>(v6562)
  t718 = extract<47:40>(v6562)
  t719 = extract<39:32>(v6562)
  t720 = extract<31:24>(v6562)
  t721 = extract<23:16>(v6562)
  t722 = extract<15:8>(v6562)
  t723 = (v6314 + extract<31:0>(v6354))
  t724 = -(v6579)
  t725 = (v6588 & 0x3fffff)
  t726 = (extract<31:0>(v6611) & extract<31:0>(v6354))
  t727 = (v6613 | extract<31:0>(v6577))
  t728 = (v6621 + v6442)
  t729 = (v6638 + v6500)
  t730 = (v6647 - v6629)
  t731 = extract<63:56>(v6737)
  t732 = extract<55:48>(v6737)
  t733 = extract<47:40>(v6737)
  t734 = extract<39:32>(v6737)
  t735 = extract<31:24>(v6737)
  t736 = extract<23:16>(v6737)
  t737 = extract<15:8>(v6737)
  t738 = extract<63:56>(v6871)
  t739 = extract<55:48>(v6871)
  t740 = extract<47:40>(v6871)
  t741 = extract<39:32>(v6871)
  t742 = extract<31:24>(v6871)
  t743 = extract<23:16>(v6871)
  t744 = extract<15:8>(v6871)
  t745 = extract<63:56>(v7048)
  t746 = extract<55:48>(v7048)
  t747 = extract<47:40>(v7048)
  t748 = extract<39:32>(v7048)
  t749 = extract<31:24>(v7048)
  t750 = extract<23:16>(v7048)
  t751 = extract<15:8>(v7048)
  t752 = extract<63:56>(v7147)
  t753 = extract<55:48>(v7147)
  t754 = extract<47:40>(v7147)
  t755 = extract<39:32>(v7147)
  t756 = extract<31:24>(v7147)
  t757 = extract<23:16>(v7147)
  t758 = extract<15:8>(v7147)
  t759 = extract<63:56>(v7461)
  t760 = extract<55:48>(v7461)
  t761 = extract<47:40>(v7461)
  t762 = extract<39:32>(v7461)
  t763 = extract<31:24>(v7461)
  t764 = extract<23:16>(v7461)
  t765 = extract<15:8>(v7461)
  t766 = extract<63:56>(v7437)
  t767 = extract<55:48>(v7437)
  t768 = extract<47:40>(v7437)
  t769 = extract<39:32>(v7437)
  t770 = extract<31:24>(v7437)
  t771 = extract<23:16>(v7437)
  t772 = extract<15:8>(v7437)
  t773 = extract<63:56>(v7435)
  t774 = extract<55:48>(v7435)
  t775 = extract<47:40>(v7435)
  t776 = extract<39:32>(v7435)
  t777 = extract<31:24>(v7435)
  t778 = extract<23:16>(v7435)
  t779 = extract<15:8>(v7435)
  t780 = extract<63:56>(v7445)
  t781 = extract<55:48>(v7445)
  t782 = extract<47:40>(v7445)
  t783 = extract<39:32>(v7445)
  t784 = extract<31:24>(v7445)
  t785 = extract<23:16>(v7445)
  t786 = extract<15:8>(v7445)
  t787 = extract<63:56>(v7477)
  t788 = extract<55:48>(v7477)
  t789 = extract<47:40>(v7477)
  t790 = extract<39:32>(v7477)
  t791 = extract<31:24>(v7477)
  t792 = extract<23:16>(v7477)
  t793 = extract<15:8>(v7477)
  t794 = extract<63:56>(v7467)
  t795 = extract<55:48>(v7467)
  t796 = extract<47:40>(v7467)
  t797 = extract<39:32>(v7467)
  t798 = extract<31:24>(v7467)
  t799 = extract<23:16>(v7467)
  t800 = extract<15:8>(v7467)
  t801 = extract<63:56>(v7475)
  t802 = extract<55:48>(v7475)
  t803 = extract<47:40>(v7475)
  t804 = extract<39:32>(v7475)
  t805 = extract<31:24>(v7475)
  t806 = extract<23:16>(v7475)
  t807 = extract<15:8>(v7475)
  t808 = extract<63:56>(v7601)
  t809 = extract<55:48>(v7601)
  t810 = extract<47:40>(v7601)
  t811 = extract<39:32>(v7601)
  t812 = extract<31:24>(v7601)
  t813 = extract<23:16>(v7601)
  t814 = extract<15:8>(v7601)
  t815 = extract<63:56>(v7703)
  t816 = extract<55:48>(v7703)
  t817 = extract<47:40>(v7703)
  t818 = extract<39:32>(v7703)
  t819 = extract<31:24>(v7703)
  t820 = extract<23:16>(v7703)
  t821 = extract<15:8>(v7703)
  t822 = extract<63:56>(v7706)
  t823 = extract<55:48>(v7706)
  t824 = extract<47:40>(v7706)
  t825 = extract<39:32>(v7706)
  t826 = extract<31:24>(v7706)
  t827 = extract<23:16>(v7706)
  t828 = extract<15:8>(v7706)
  t829 = extract<63:56>(v7700)
  t830 = extract<55:48>(v7700)
  t831 = extract<47:40>(v7700)
  t832 = extract<39:32>(v7700)
  t833 = extract<31:24>(v7700)
  t834 = extract<23:16>(v7700)
  t835 = extract<15:8>(v7700)
  t836 = extract<63:56>(v7691)
  t837 = extract<55:48>(v7691)
  t838 = extract<47:40>(v7691)
  t839 = extract<39:32>(v7691)
  t840 = extract<31:24>(v7691)
  t841 = extract<23:16>(v7691)
  t842 = extract<15:8>(v7691)
  t843 = extract<63:56>(v7455)
  t844 = extract<55:48>(v7455)
  t845 = extract<47:40>(v7455)
  t846 = extract<39:32>(v7455)
  t847 = extract<31:24>(v7455)
  t848 = extract<23:16>(v7455)
  t849 = extract<15:8>(v7455)
  t850 = extract<63:56>(v7459)
  t851 = extract<55:48>(v7459)
  t852 = extract<47:40>(v7459)
  t853 = extract<39:32>(v7459)
  t854 = extract<31:24>(v7459)
  t855 = extract<23:16>(v7459)
  t856 = extract<15:8>(v7459)
  t857 = extract<63:56>(v7709)
  t858 = extract<55:48>(v7709)
  t859 = extract<47:40>(v7709)
  t860 = extract<39:32>(v7709)
  t861 = extract<31:24>(v7709)
  t862 = extract<23:16>(v7709)
  t863 = extract<15:8>(v7709)
  t864 = extract<63:56>(v7694)
  t865 = extract<55:48>(v7694)
  t866 = extract<47:40>(v7694)
  t867 = extract<39:32>(v7694)
  t868 = extract<31:24>(v7694)
  t869 = extract<23:16>(v7694)
  t870 = extract<15:8>(v7694)
  t871 = extract<63:56>(v8057)
  t872 = extract<55:48>(v8057)
  t873 = extract<47:40>(v8057)
  t874 = extract<39:32>(v8057)
  t875 = extract<31:24>(v8057)
  t876 = extract<23:16>(v8057)
  t877 = extract<15:8>(v8057)
  t878 = extract<63:56>(v7697)
  t879 = extract<55:48>(v7697)
  t880 = extract<47:40>(v7697)
  t881 = extract<39:32>(v7697)
  t882 = extract<31:24>(v7697)
  t883 = extract<23:16>(v7697)
  t884 = extract<15:8>(v7697)
  t885 = extract<63:56>(v7481)
  t886 = extract<55:48>(v7481)
  t887 = extract<47:40>(v7481)
  t888 = extract<39:32>(v7481)
  t889 = extract<31:24>(v7481)
  t890 = extract<23:16>(v7481)
  t891 = extract<15:8>(v7481)
  t892 = extract<63:56>(v9027)
  t893 = extract<55:48>(v9027)
  t894 = extract<47:40>(v9027)
  t895 = extract<39:32>(v9027)
  t896 = extract<31:24>(v9027)
  t897 = extract<23:16>(v9027)
  t898 = extract<15:8>(v9027)
  t899 = extract<63:56>(v9040)
  t900 = extract<55:48>(v9040)
  t901 = extract<47:40>(v9040)
  t902 = extract<39:32>(v9040)
  t903 = extract<31:24>(v9040)
  t904 = extract<23:16>(v9040)
  t905 = extract<15:8>(v9040)
  t906 = extract<63:56>(v9057)
  t907 = extract<55:48>(v9057)
  t908 = extract<47:40>(v9057)
  t909 = extract<39:32>(v9057)
  t910 = extract<31:24>(v9057)
  t911 = extract<23:16>(v9057)
  t912 = extract<15:8>(v9057)
  t913 = extract<63:56>(v9070)
  t914 = extract<55:48>(v9070)
  t915 = extract<47:40>(v9070)
  t916 = extract<39:32>(v9070)
  t917 = extract<31:24>(v9070)
  t918 = extract<23:16>(v9070)
  t919 = extract<15:8>(v9070)
  t920 = extract<63:56>(v9083)
  t921 = extract<55:48>(v9083)
  t922 = extract<47:40>(v9083)
  t923 = extract<39:32>(v9083)
  t924 = extract<31:24>(v9083)
  t925 = extract<23:16>(v9083)
  t926 = extract<15:8>(v9083)
  t927 = extract<63:56>(v9223)
  t928 = extract<55:48>(v9223)
  t929 = extract<47:40>(v9223)
  t930 = extract<39:32>(v9223)
  t931 = extract<31:24>(v9223)
  t932 = extract<23:16>(v9223)
  t933 = extract<15:8>(v9223)
  t934 = extract<63:56>(v9242)
  t935 = extract<55:48>(v9242)
  t936 = extract<47:40>(v9242)
  t937 = extract<39:32>(v9242)
  t938 = extract<31:24>(v9242)
  t939 = extract<23:16>(v9242)
  t940 = extract<15:8>(v9242)
  t941 = extract<63:56>(v10115)
  t942 = extract<55:48>(v10115)
  t943 = extract<47:40>(v10115)
  t944 = extract<39:32>(v10115)
  t945 = extract<31:24>(v10115)
  t946 = extract<23:16>(v10115)
  t947 = extract<15:8>(v10115)
  t948 = (v10210 - v10217)
  t949 = (extract<31:0>(v10229) & extract<31:0>(v10157))
  t950 = extract<63:56>(v10232)
  t951 = extract<55:48>(v10232)
  t952 = extract<47:40>(v10232)
  t953 = extract<39:32>(v10232)
  t954 = extract<31:24>(v10231)
  t955 = extract<23:16>(v10231)
  t956 = extract<15:8>(v10231)
  t957 = (extract<31:0>(v10556) & 0x1)
  t958 = extract<63:56>(v10559)
  t959 = extract<55:48>(v10559)
  t960 = extract<47:40>(v10559)
  t961 = extract<39:32>(v10559)
  t962 = extract<31:24>(v10558)
  t963 = extract<23:16>(v10558)
  t964 = extract<15:8>(v10558)
  t965 = extract<63:56>(v11303)
  t966 = extract<55:48>(v11303)
  t967 = extract<47:40>(v11303)
  t968 = extract<39:32>(v11303)
  t969 = extract<31:24>(v11303)
  t970 = extract<23:16>(v11303)
  t971 = extract<15:8>(v11303)
  t972 = extract<63:56>(v11345)
  t973 = extract<55:48>(v11345)
  t974 = extract<47:40>(v11345)
  t975 = extract<39:32>(v11345)
  t976 = extract<31:24>(v11345)
  t977 = extract<23:16>(v11345)
  t978 = extract<15:8>(v11345)
  t979 = extract<63:56>(v11746)
  t980 = extract<55:48>(v11746)
  t981 = extract<47:40>(v11746)
  t982 = extract<39:32>(v11746)
  t983 = extract<31:24>(v11746)
  t984 = extract<23:16>(v11746)
  t985 = extract<15:8>(v11746)
  t986 = extract<31:0>(v11835)
  t987 = extract<63:56>(v11860)
  t988 = extract<55:48>(v11860)
  t989 = extract<47:40>(v11860)
  t990 = extract<39:32>(v11860)
  t991 = extract<31:24>(v11860)
  t992 = extract<23:16>(v11860)
  t993 = extract<15:8>(v11860)
  t994 = extract<63:56>(v11891)
  t995 = extract<55:48>(v11891)
  t996 = extract<47:40>(v11891)
  t997 = extract<39:32>(v11891)
  t998 = extract<31:24>(v11891)
  t999 = extract<23:16>(v11891)
  t1000 = extract<15:8>(v11891)
  t1001 = (v11845 & 0x3fffff)
  t1002 = extract<31:0>(v11940)
  t1003 = -(v11921)
  t1004 = (v11965 + extract<31:0>(v11991))
  t1005 = (v12010 & 0x3fffff)
  t1006 = (v12010 - v11968)
  t1007 = (v12029 - extract<31:0>(v12008))
  t1008 = (0x3fffff & v12038)
  t1009 = extract<63:56>(v12069)
  t1010 = extract<55:48>(v12069)
  t1011 = extract<47:40>(v12069)
  t1012 = extract<39:32>(v12069)
  t1013 = extract<31:24>(v12069)
  t1014 = extract<23:16>(v12069)
  t1015 = extract<15:8>(v12069)
  t1016 = extract<31:0>(v12069)
  t1017 = -(v12021)
  t1018 = (extract<31:0>(v11940) + extract<31:0>(v11991))
  t1019 = (v12121 & 0x3fffff)
  t1020 = (extract<31:0>(v12144) & extract<31:0>(v11991))
  t1021 = (v12146 | extract<31:0>(v12119))
  t1022 = (v12047 - v12021)
  t1023 = extract<63:56>(v12179)
  t1024 = extract<55:48>(v12179)
  t1025 = extract<47:40>(v12179)
  t1026 = extract<39:32>(v12179)
  t1027 = extract<31:24>(v12179)
  t1028 = extract<23:16>(v12179)
  t1029 = extract<15:8>(v12179)
  t1030 = extract<63:56>(v11604)
  t1031 = extract<55:48>(v11604)
  t1032 = extract<47:40>(v11604)
  t1033 = extract<39:32>(v11604)
  t1034 = extract<31:24>(v11604)
  t1035 = extract<23:16>(v11604)
  t1036 = extract<15:8>(v11604)
  t1037 = extract<63:56>(v12203)
  t1038 = extract<55:48>(v12203)
  t1039 = extract<47:40>(v12203)
  t1040 = extract<39:32>(v12203)
  t1041 = extract<31:24>(v12203)
  t1042 = extract<23:16>(v12203)
  t1043 = extract<15:8>(v12203)
  t1044 = extract<63:56>(v12216)
  t1045 = extract<55:48>(v12216)
  t1046 = extract<47:40>(v12216)
  t1047 = extract<39:32>(v12216)
  t1048 = extract<31:24>(v12216)
  t1049 = extract<23:16>(v12216)
  t1050 = extract<15:8>(v12216)
  t1051 = (v11968 + extract<31:0>(v12008))
  t1052 = -(v12233)
  t1053 = (v12242 & 0x3fffff)
  t1054 = (extract<31:0>(v12265) & extract<31:0>(v12008))
  t1055 = (v12267 | extract<31:0>(v12231))
  t1056 = (v12275 + v12096)
  t1057 = (v12292 + v12154)
  t1058 = (v12301 - v12283)
  t1059 = extract<63:56>(v12391)
  t1060 = extract<55:48>(v12391)
  t1061 = extract<47:40>(v12391)
  t1062 = extract<39:32>(v12391)
  t1063 = extract<31:24>(v12391)
  t1064 = extract<23:16>(v12391)
  t1065 = extract<15:8>(v12391)
  t1066 = extract<63:56>(v12702)
  t1067 = extract<55:48>(v12702)
  t1068 = extract<47:40>(v12702)
  t1069 = extract<39:32>(v12702)
  t1070 = extract<31:24>(v12702)
  t1071 = extract<23:16>(v12702)
  t1072 = extract<15:8>(v12702)
  t1073 = extract<63:56>(v12801)
  t1074 = extract<55:48>(v12801)
  t1075 = extract<47:40>(v12801)
  t1076 = extract<39:32>(v12801)
  t1077 = extract<31:24>(v12801)
  t1078 = extract<23:16>(v12801)
  t1079 = extract<15:8>(v12801)
  t1080 = extract<63:56>(v13091)
  t1081 = extract<55:48>(v13091)
  t1082 = extract<47:40>(v13091)
  t1083 = extract<39:32>(v13091)
  t1084 = extract<31:24>(v13091)
  t1085 = extract<23:16>(v13091)
  t1086 = extract<15:8>(v13091)
  t1087 = extract<63:56>(v13099)
  t1088 = extract<55:48>(v13099)
  t1089 = extract<47:40>(v13099)
  t1090 = extract<39:32>(v13099)
  t1091 = extract<31:24>(v13099)
  t1092 = extract<23:16>(v13099)
  t1093 = extract<15:8>(v13099)
  t1094 = extract<63:56>(v13131)
  t1095 = extract<55:48>(v13131)
  t1096 = extract<47:40>(v13131)
  t1097 = extract<39:32>(v13131)
  t1098 = extract<31:24>(v13131)
  t1099 = extract<23:16>(v13131)
  t1100 = extract<15:8>(v13131)
  t1101 = extract<63:56>(v13129)
  t1102 = extract<55:48>(v13129)
  t1103 = extract<47:40>(v13129)
  t1104 = extract<39:32>(v13129)
  t1105 = extract<31:24>(v13129)
  t1106 = extract<23:16>(v13129)
  t1107 = extract<15:8>(v13129)
  t1108 = extract<7:0>(v13277)
  t1109 = (0x2 * extract<7:0>(v13277))
  t1110 = (0x3 * extract<7:0>(v13277))
  t1111 = (0x4 * extract<7:0>(v13277))
  t1112 = (0x5 * extract<7:0>(v13277))
  t1113 = (0x6 * extract<7:0>(v13277))
  t1114 = (0x7 * extract<7:0>(v13277))
  t1115 = (0x8 * extract<7:0>(v13277))
  t1116 = (0x9 * extract<7:0>(v13277))
  t1117 = (0xa * extract<7:0>(v13277))
  t1118 = (0xb * extract<7:0>(v13277))
  t1119 = (0xc * extract<7:0>(v13277))
  t1120 = (0xd * extract<7:0>(v13277))
  t1121 = (0xe * extract<7:0>(v13277))
  t1122 = (0xf * extract<7:0>(v13277))
  t1123 = (0x10 * extract<7:0>(v13277))
  t1124 = (0x11 * extract<7:0>(v13277))
  t1125 = (0x12 * extract<7:0>(v13277))
  t1126 = (0x13 * extract<7:0>(v13277))
  t1127 = (0x14 * extract<7:0>(v13277))
  t1128 = (0x15 * extract<7:0>(v13277))
  t1129 = (0x16 * extract<7:0>(v13277))
  t1130 = (0x17 * extract<7:0>(v13277))
  t1131 = (0x18 * extract<7:0>(v13277))
  t1132 = (0x19 * extract<7:0>(v13277))
  t1133 = (0x1a * extract<7:0>(v13277))
  t1134 = (0x1b * extract<7:0>(v13277))
  t1135 = (0x1c * extract<7:0>(v13277))
  t1136 = (0x1d * extract<7:0>(v13277))
  t1137 = (0x1e * extract<7:0>(v13277))
  t1138 = (0x1f * extract<7:0>(v13277))
  t1139 = (0x20 * extract<7:0>(v13277))
  t1140 = (0x21 * extract<7:0>(v13277))
  t1141 = (0x22 * extract<7:0>(v13277))
  t1142 = (0x23 * extract<7:0>(v13277))
  t1143 = (0x24 * extract<7:0>(v13277))
  t1144 = (0x25 * extract<7:0>(v13277))
  t1145 = (0x26 * extract<7:0>(v13277))
  t1146 = (0x27 * extract<7:0>(v13277))
  t1147 = (0x28 * extract<7:0>(v13277))
  t1148 = (0x29 * extract<7:0>(v13277))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142bb524e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428d6262: mov rbp, rsp
    rbp = v2770;

    // 0x1428d626c: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1428d6274: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1428d6283: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1428d629f: mov rcx, r13
    rcx = v2792;

    // 0x1428d62c3: mov r10, rcx
    r10 = v2848;

    // 0x1428d62c6: mov rsi, rcx
    rsi = v2848;

    // 0x1428d62c9: xor r10, rax
    r10 = v2850;

    // 0x1428d62d0: mov rcx, r10
    rcx = v2863;

    // 0x1428d62d7: mov r8, r10
    r8 = v2863;

    // 0x1428d62de: shr r8, cl
    r8 = v2878;

    // 0x1428d62ee: mov r11, rsi
    r11 = v2854;

    // 0x1428d62f1: xor r11, r10
    r11 = v2899;

    // 0x1428d62f8: mov rcx, r11
    rcx = v2910;

    // 0x1428d62ff: mov r14, r11
    r14 = v2910;

    // 0x1428d6306: shr r14, cl
    r14 = v2925;

    // 0x1428d633a: mov r11, rsi
    r11 = v2854;

    // 0x1428d6341: xor r11, rax
    r11 = v2990;

    // 0x1428d6348: mov rcx, r11
    rcx = v3012;

    // 0x1428d634f: mov r14, r11
    r14 = v3012;

    // 0x1428d6382: or rcx, r10
    rcx = v2970;

    // 0x1428d6392: mov r11, rsi
    r11 = v2854;

    // 0x1428d6395: xor r11, r10
    r11 = v3115;

    // 0x1428d639c: mov rcx, r11
    rcx = v3126;

    // 0x1428d63a3: mov r14, r11
    r14 = v3126;

    // 0x1428d63db: imul rdx, rbx
    rdx = v2840;

    // 0x1428d63f1: mov rsi, rcx
    rsi = v3235;

    // 0x1428d6420: mov r10, rcx
    r10 = v3297;

    // 0x1428d6431: mov rcx, rax
    rcx = v3312;

    // 0x1428d6437: mov r11, rcx
    r11 = v3316;

    // 0x1428d6441: or r10, rsi
    r10 = v3237;

    // 0x1428d6444: imul r11, r10
    r11 = v3326;

    // 0x1428d6448: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1428d6453: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1428d6465: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1428d646e: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1428d6476: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1428d647e: mov r15, qword ptr [r12 + 0xe8]
    r15 = v2051;

    // 0x1428d648a: mov r15, qword ptr [r12 + 0x120]
    r15 = v2057;

    // 0x1428d6499: mov r15, qword ptr [r12 + 0x170]
    r15 = v2049;

    // 0x1428d64a8: mov r15, qword ptr [r12 + 0x30]
    r15 = v2050;

    // 0x1428d64ad: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x1428d64cd: mov r14, rdx
    r14 = v3401;

    // 0x1428d64e3: imul r11, rbx
    r11 = v3488;

    // 0x1428d64ed: imul rcx, r10
    rcx = v3508;

    // 0x1428d6519: add r15, r11
    r15 = t1;

    // 0x1428d6520: add r8, r11
    r8 = t2;

    // 0x1428d6571: mov rdi, rax
    rdi = v3678;

    // 0x1428d6591: mov r15, rdx
    r15 = v3401;

    // 0x1428d6594: mov r10, rdx
    r10 = v3401;

    // 0x1428d65c8: imul rcx, r11
    rcx = v3698;

    // 0x1428d65df: mov rdx, rbx
    rdx = v3207;

    // 0x1428d65e6: imul r12, rbx
    r12 = v3776;

    // 0x1428d65ed: mov r12, qword ptr [rbp - 8]
    r12 = v3267;

    // 0x1428d65f1: imul r14, r12
    r14 = v3831;

    // 0x1428d661b: mov r8, qword ptr [rbp - 0x10]
    r8 = v3235;

    // 0x1428d661f: imul r15, r8
    r15 = v3872;

    // 0x1428d6655: imul rcx, r11
    rcx = v3944;

    // 0x1428d6679: imul rdi, r12
    rdi = v3983;

    // 0x1428d66a3: imul r14, r8
    r14 = v4022;

    // 0x1428d66b4: mov r13, r9
    r13 = v2807;

    // 0x1428d66f4: imul rbx, rdx
    rbx = v4088;

    // 0x1428d66fb: imul r14, r12
    r14 = v4127;

    // 0x1428d6732: imul rbx, r8
    rbx = v4166;

    // 0x1428d6751: mov rbx, rsi
    rbx = v3399;

    // 0x1428d6754: xor rbx, rax
    rbx = t3;

    // 0x1428d6757: imul rbx, rax
    rbx = t4;

    // 0x1428d675b: mov rcx, rbx
    rcx = v4236;

    // 0x1428d675e: shr rcx, 0x3c
    rcx = t5;

    // 0x1428d6762: mov rdx, rbx
    rdx = v4236;

    // 0x1428d6765: shr rdx, 0x20
    rdx = t6;

    // 0x1428d6769: shr rdx, cl
    rdx = t7;

    // 0x1428d6776: mov r15, rsi
    r15 = v3399;

    // 0x1428d6779: xor r15, r14
    r15 = t8;

    // 0x1428d677c: imul r15, r14
    r15 = t9;

    // 0x1428d6780: mov rcx, r15
    rcx = v4276;

    // 0x1428d6783: shr rcx, 0x3c
    rcx = t10;

    // 0x1428d6787: mov rdi, r15
    rdi = v4276;

    // 0x1428d678a: shr rdi, 0x20
    rdi = t11;

    // 0x1428d678e: shr rdi, cl
    rdi = t12;

    // 0x1428d6791: xor rdx, rbx
    rdx = t13;

    // 0x1428d6794: imul rdx, rax
    rdx = t14;

    // 0x1428d6798: xor rdi, r15
    rdi = t15;

    // 0x1428d679b: imul rdi, r14
    rdi = t16;

    // 0x1428d67a9: mov r14, rsi
    r14 = v3399;

    // 0x1428d67ac: xor r14, rbx
    r14 = t17;

    // 0x1428d67af: imul r14, rbx
    r14 = t18;

    // 0x1428d67b3: mov rcx, r14
    rcx = v4338;

    // 0x1428d67b6: shr rcx, 0x3c
    rcx = t19;

    // 0x1428d67ba: mov rax, r14
    rax = v4338;

    // 0x1428d67bd: shr rax, 0x20
    rax = t20;

    // 0x1428d67c1: shr rax, cl
    rax = t21;

    // 0x1428d67c4: xor rax, r14
    rax = t22;

    // 0x1428d67c7: imul rax, rbx
    rax = t23;

    // 0x1428d67cb: xor rax, rdi
    rax = t24;

    // 0x1428d67d8: mov r14, rsi
    r14 = v3399;

    // 0x1428d67db: xor r14, rbx
    r14 = t25;

    // 0x1428d67de: imul r14, rbx
    r14 = t26;

    // 0x1428d67e2: mov rcx, r14
    rcx = v4396;

    // 0x1428d67e5: shr rcx, 0x3c
    rcx = t27;

    // 0x1428d67e9: mov r15, r14
    r15 = v4396;

    // 0x1428d67ec: shr r15, 0x20
    r15 = t28;

    // 0x1428d67f0: shr r15, cl
    r15 = t29;

    // 0x1428d67fd: xor rcx, rax
    rcx = t30;

    // 0x1428d6800: xor r15, r14
    r15 = t31;

    // 0x1428d6803: imul r15, rbx
    r15 = t32;

    // 0x1428d6807: xor r15, rdi
    r15 = t33;

    // 0x1428d6814: xor r14, r15
    r14 = t34;

    // 0x1428d6817: xor rdx, rdi
    rdx = t35;

    // 0x1428d682b: add rax, rdx
    rax = t36;

    // 0x1428d6830: or r14, rcx
    r14 = t37;

    // 0x1428d6833: sete bl
    rbx = t38;

    // 0x1428d6840: mov r15, rsi
    r15 = v3399;

    // 0x1428d6843: xor r15, r14
    r15 = t39;

    // 0x1428d6846: imul r15, r14
    r15 = t40;

    // 0x1428d684a: mov rcx, r15
    rcx = v4516;

    // 0x1428d684d: shr rcx, 0x3c
    rcx = t41;

    // 0x1428d6851: mov r12, r15
    r12 = v4516;

    // 0x1428d6854: shr r12, 0x20
    r12 = t42;

    // 0x1428d6858: shr r12, cl
    r12 = t43;

    // 0x1428d685b: xor r12, r15
    r12 = t44;

    // 0x1428d685e: imul r12, r14
    r12 = t45;

    // 0x1428d6862: xor r12, rdi
    r12 = t46;

    // 0x1428d6878: sete r8b
    r8 = t47;

    // 0x1428d687c: and r8d, ebx
    r8 = t48;

    // 0x1428d688d: mov r14, rsi
    r14 = v3399;

    // 0x1428d6890: xor r14, rdi
    r14 = t49;

    // 0x1428d6893: imul r14, rdi
    r14 = t50;

    // 0x1428d6897: mov rcx, r14
    rcx = v4607;

    // 0x1428d689a: shr rcx, 0x3c
    rcx = t51;

    // 0x1428d689e: mov rbx, r14
    rbx = v4607;

    // 0x1428d68a1: shr rbx, 0x20
    rbx = t52;

    // 0x1428d68a5: shr rbx, cl
    rbx = t53;

    // 0x1428d68b2: mov rdx, rsi
    rdx = v3399;

    // 0x1428d68b5: xor rdx, r15
    rdx = t54;

    // 0x1428d68b8: imul rdx, r15
    rdx = t55;

    // 0x1428d68bc: mov rcx, rdx
    rcx = v4647;

    // 0x1428d68bf: shr rcx, 0x3c
    rcx = t56;

    // 0x1428d68c3: mov r12, rdx
    r12 = v4647;

    // 0x1428d68c6: shr r12, 0x20
    r12 = t57;

    // 0x1428d68ca: shr r12, cl
    r12 = t58;

    // 0x1428d68cd: xor rbx, r14
    rbx = t59;

    // 0x1428d68d0: imul rbx, rdi
    rbx = t60;

    // 0x1428d68d4: xor r12, rdx
    r12 = t61;

    // 0x1428d68d7: imul r12, r15
    r12 = t62;

    // 0x1428d68db: xor r12, rbx
    r12 = t63;

    // 0x1428d68e8: xor rdi, r12
    rdi = t64;

    // 0x1428d68f5: mov r14, rsi
    r14 = v3399;

    // 0x1428d68f8: xor r14, rdx
    r14 = t65;

    // 0x1428d68fb: imul r14, rdx
    r14 = t66;

    // 0x1428d68ff: mov rcx, r14
    rcx = v4725;

    // 0x1428d6902: shr rcx, 0x3c
    rcx = t67;

    // 0x1428d6906: mov r15, r14
    r15 = v4725;

    // 0x1428d6909: shr r15, 0x20
    r15 = t68;

    // 0x1428d690d: shr r15, cl
    r15 = t69;

    // 0x1428d6910: xor r15, r14
    r15 = t70;

    // 0x1428d6913: imul r15, rdx
    r15 = t71;

    // 0x1428d6917: xor r15, rbx
    r15 = t72;

    // 0x1428d6924: xor r14, r15
    r14 = t73;

    // 0x1428d6931: mov r15, rsi
    r15 = v3399;

    // 0x1428d6934: xor r15, rdx
    r15 = t74;

    // 0x1428d6937: imul r15, rdx
    r15 = t75;

    // 0x1428d693b: mov rcx, r15
    rcx = v4792;

    // 0x1428d693e: shr rcx, 0x3c
    rcx = t76;

    // 0x1428d6942: mov r12, r15
    r12 = v4792;

    // 0x1428d6945: shr r12, 0x20
    r12 = t77;

    // 0x1428d6949: shr r12, cl
    r12 = t78;

    // 0x1428d694c: or r14, rdi
    r14 = t79;

    // 0x1428d694f: xor r12, r15
    r12 = t80;

    // 0x1428d6952: imul r12, rdx
    r12 = t81;

    // 0x1428d6956: xor r12, rbx
    r12 = t82;

    // 0x1428d6963: xor rcx, r12
    rcx = t83;

    // 0x1428d6966: imul rax, r8
    rax = t84;

    // 0x1428d697e: sub rdi, rax
    rdi = t85;

    // 0x1428d6981: imul rdi, rdx
    rdi = v4881;

    // 0x1428d6985: or rcx, r14
    rcx = t86;

    // 0x1428d698d: sete cl
    rcx = t87;

    // 0x1428d6990: and ecx, r11d
    rcx = t88;

    // 0x1428d6993: mov r8, rcx
    r8 = v4905;

    // 0x1428d69a4: xor rsi, rdx
    rsi = t89;

    // 0x1428d69a7: imul rsi, rdx
    rsi = t90;

    // 0x1428d69ab: mov rcx, rsi
    rcx = v4934;

    // 0x1428d69ae: shr rcx, 0x3c
    rcx = t91;

    // 0x1428d69b2: mov r10, rsi
    r10 = v4934;

    // 0x1428d69b5: shr r10, 0x20
    r10 = t92;

    // 0x1428d69b9: shr r10, cl
    r10 = t93;

    // 0x1428d69bc: xor r10, rsi
    r10 = t94;

    // 0x1428d69bf: imul r10, rdx
    r10 = t95;

    // 0x1428d69c3: xor r10, rbx
    r10 = t96;

    // 0x1428d69c6: add rdi, rax
    rdi = t97;

    // 0x1428d69c9: sub r10, rdi
    r10 = t98;

    // 0x1428d69d6: add r9, r10
    r9 = t99;

    // 0x1428d69d9: imul r9, r8
    r9 = t100;

    // 0x1428d69dd: add r9, rdi
    r9 = t101;

    // 0x1428d69ea: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2854;

    // 0x1428d69ee: xor rsi, rax
    rsi = v5019;

    // 0x1428d69f5: mov rcx, rsi
    rcx = v5030;

    // 0x1428d69fc: mov rdi, rsi
    rdi = v5030;

    // 0x1428d6a11: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3207;

    // 0x1428d6a15: mov rcx, qword ptr [rbp - 8]
    rcx = v3267;

    // 0x1428d6a2c: sub r11, r9
    r11 = t102;

    // 0x1428d6a36: imul r11, rax
    r11 = v5108;

    // 0x1428d6a3a: sub rdi, r9
    rdi = t103;

    // 0x1428d6a3d: sub rdi, r11
    rdi = t104;

    // 0x1428d6a4a: mov r14, qword ptr [rbp - 0x88]
    r14 = v2794;

    // 0x1428d6a51: mov rbx, r14
    rbx = v5151;

    // 0x1428d6a54: xor rbx, r8
    rbx = v5149;

    // 0x1428d6a5b: mov rcx, rbx
    rcx = v5162;

    // 0x1428d6a62: mov r10, rbx
    r10 = v5162;

    // 0x1428d6a76: add rsi, rdi
    rsi = t105;

    // 0x1428d6a8a: mov rbx, r14
    rbx = v5151;

    // 0x1428d6a8d: xor rbx, r8
    rbx = v5212;

    // 0x1428d6a94: mov rcx, rbx
    rcx = v5223;

    // 0x1428d6a9b: mov rdi, rbx
    rdi = v5223;

    // 0x1428d6ac6: mov rbx, r14
    rbx = v5151;

    // 0x1428d6ac9: mov r12, r14
    r12 = v5151;

    // 0x1428d6acc: xor rbx, r10
    rbx = v5279;

    // 0x1428d6ad3: mov rcx, rbx
    rcx = v5292;

    // 0x1428d6ada: mov r14, rbx
    r14 = v5292;

    // 0x1428d6afb: imul rsi, rdx
    rsi = v5193;

    // 0x1428d6b02: mov rax, qword ptr [rbp - 0x10]
    rax = v3235;

    // 0x1428d6b09: lea r10, [r11 + rsi]
    r10 = t106;

    // 0x1428d6b0d: add r10, r9
    r10 = t107;

    // 0x1428d6b1a: sub rbx, r10
    rbx = t108;

    // 0x1428d6b25: imul rbx, rdx
    rbx = v5375;

    // 0x1428d6b3a: mov r15, r12
    r15 = v5283;

    // 0x1428d6b3d: mov rdx, r12
    rdx = v5283;

    // 0x1428d6b40: xor r15, r14
    r15 = v5409;

    // 0x1428d6b47: mov rcx, r15
    rcx = v5422;

    // 0x1428d6b4e: mov r12, r15
    r12 = v5422;

    // 0x1428d6b79: mov r12, r14
    r12 = v5493;

    // 0x1428d6b86: xor rdx, r14
    rdx = v5497;

    // 0x1428d6b8d: mov rcx, rdx
    rcx = v5506;

    // 0x1428d6b94: mov rax, rdx
    rax = v5506;

    // 0x1428d6bb3: mov rcx, rax
    rcx = v5555;

    // 0x1428d6bb6: sub rcx, r9
    rcx = t109;

    // 0x1428d6bb9: sub rcx, r11
    rcx = t110;

    // 0x1428d6bbc: sub rcx, rsi
    rcx = t111;

    // 0x1428d6bbf: sub rcx, rbx
    rcx = t112;

    // 0x1428d6bcc: add rax, rcx
    rax = t113;

    // 0x1428d6bcf: add r10, qword ptr [rbp - 0x90]
    r10 = t114;

    // 0x1428d6bd6: add r10, rbx
    r10 = t115;

    // 0x1428d6be3: add rcx, r10
    rcx = t116;

    // 0x1428d6bea: mov r11, r12
    r11 = v5537;

    // 0x1428d6bed: add rcx, rax
    rcx = v5635;

    // 0x1428d6bf4: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3912;

    // 0x1428d6bf8: mov r8, qword ptr [rbp - 0x30]
    r8 = v3360;

    // 0x1428d6bfc: sub r8, rbx
    r8 = v5670;

    // 0x1428d6bff: mov rax, qword ptr [rbp - 0x80]
    rax = v4578;

    // 0x1428d6c03: or rax, qword ptr [rbp - 0x78]
    rax = t117;

    // 0x1428d6c07: mov r10, qword ptr [rbp - 0x70]
    r10 = v4905;

    // 0x1428d6c0b: or rax, r10
    rax = t118;

    // 0x1428d6c0e: mov rcx, rax
    rcx = v5691;

    // 0x1428d6c11: mov r14, rax
    r14 = v5691;

    // 0x1428d6c1b: imul rcx, r8
    rcx = t119;

    // 0x1428d6c44: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3373;

    // 0x1428d6c4b: lea rax, [rcx + rbx]
    rax = v5713;

    // 0x1428d6c4f: sub rsi, rax
    rsi = t120;

    // 0x1428d6c52: mov r15, qword ptr [rbp - 0x18]
    r15 = v5116;

    // 0x1428d6c56: imul rsi, r15
    rsi = v5769;

    // 0x1428d6c5a: add rax, rsi
    rax = t121;

    // 0x1428d6c5d: add rsi, rcx
    rsi = t122;

    // 0x1428d6c63: mov r9, r13
    r9 = v4060;

    // 0x1428d6c6c: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3665;

    // 0x1428d6c73: mov rdx, r12
    rdx = v5818;

    // 0x1428d6c79: neg rsi
    rsi = t123;

    // 0x1428d6c7c: mov rcx, rsi
    rcx = v5829;

    // 0x1428d6c7f: sub rcx, rbx
    rcx = v5837;

    // 0x1428d6c82: add rcx, rdx
    rcx = v5839;

    // 0x1428d6c85: mov r13, qword ptr [rbp - 0x20]
    r13 = v5081;

    // 0x1428d6c89: imul rcx, r13
    rcx = v5847;

    // 0x1428d6c8d: add rax, rcx
    rax = t124;

    // 0x1428d6c90: sub rsi, rcx
    rsi = t125;

    // 0x1428d6c93: mov rcx, rsi
    rcx = v5869;

    // 0x1428d6c96: add rsi, r8
    rsi = t126;

    // 0x1428d6c99: mov rbx, qword ptr [rbp - 8]
    rbx = v5383;

    // 0x1428d6c9d: imul rcx, rbx
    rcx = v5877;

    // 0x1428d6ca1: add rax, rcx
    rax = t127;

    // 0x1428d6ca4: sub rsi, rcx
    rsi = t128;

    // 0x1428d6cbb: mov rdx, rdi
    rdx = v5758;

    // 0x1428d6cc1: add rsi, rax
    rsi = v5893;

    // 0x1428d6cc4: add rdx, qword ptr [rbp - 0xc0]
    rdx = v3550;

    // 0x1428d6ccb: mov rax, r14
    rax = v5700;

    // 0x1428d6cce: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3569;

    // 0x1428d6cd2: imul rax, rdi
    rax = t129;

    // 0x1428d6cd6: sub rdx, rax
    rdx = t130;

    // 0x1428d6cd9: mov r8, qword ptr [rbp - 0x40]
    r8 = v3588;

    // 0x1428d6cdd: sub r8, rax
    r8 = t131;

    // 0x1428d6ce0: sub rdi, rax
    rdi = t132;

    // 0x1428d6ce3: add rax, qword ptr [rbp - 0x48]
    rax = t133;

    // 0x1428d6ce7: mov r14, r15
    r14 = v5777;

    // 0x1428d6cea: imul rdx, r15
    rdx = v5974;

    // 0x1428d6cee: sub r8, rdx
    r8 = t134;

    // 0x1428d6cf1: sub rdi, rdx
    rdi = t135;

    // 0x1428d6cf4: add rax, rdx
    rax = t136;

    // 0x1428d6cf7: imul r8, r13
    r8 = v6014;

    // 0x1428d6cfb: mov rdx, rdi
    rdx = v6022;

    // 0x1428d6cfe: sub rdx, r8
    rdx = t137;

    // 0x1428d6d01: add rax, r8
    rax = t138;

    // 0x1428d6d0e: add rdi, rax
    rdi = t139;

    // 0x1428d6d11: or r11, rbx
    r11 = v5887;

    // 0x1428d6d14: imul rdx, r11
    rdx = v6044;

    // 0x1428d6d1c: add rdi, rdx
    rdi = t140;

    // 0x1428d6d23: mov rax, r9
    rax = v5801;

    // 0x1428d6d30: mov rax, qword ptr [rbp - 0xb0]
    rax = v3633;

    // 0x1428d6d37: or rax, r15
    rax = v6117;

    // 0x1428d6d3a: or rax, r14
    rax = v6008;

    // 0x1428d6d3d: or rax, r10
    rax = t141;

    // 0x1428d6d40: or rax, r11
    rax = t142;

    // 0x1428d6d43: or rax, r13
    rax = t143;

    // 0x1428d6d46: mov rdi, rax
    rdi = v6154;

    // 0x1428d6d53: imul rax, rdi
    rax = t144;

    // 0x1428d6d61: add rcx, rax
    rcx = t145;

    // 0x1428d6d67: mov r13, qword ptr [rbp - 0x60]
    r13 = v3386;

    // 0x1428d6d6b: or eax, r13d
    rax = t146;

    // 0x1428d6d6e: lea r11d, [r12 + r13]
    r11 = t147;

    // 0x1428d6d72: mov r8, r13
    r8 = v6181;

    // 0x1428d6d75: mov edi, r11d
    rdi = t147;

    // 0x1428d6d7b: imul rcx, qword ptr [rbp - 0x58]
    rcx = t148;

    // 0x1428d6d84: mov r13, qword ptr [rbp - 0x50]
    r13 = v3912;

    // 0x1428d6d88: mov rax, qword ptr [rbp - 0x68]
    rax = v3403;

    // 0x1428d6d8c: sub r13, rax
    r13 = t149;

    // 0x1428d6d8f: imul r13, r14
    r13 = v6225;

    // 0x1428d6d93: add rax, r13
    rax = t150;

    // 0x1428d6da4: and edi, edx
    rdi = t151;

    // 0x1428d6da9: mov rax, r8
    rax = v6194;

    // 0x1428d6dac: mov rcx, r8
    rcx = v6194;

    // 0x1428d6daf: shr rax, 0x16
    rax = t152;

    // 0x1428d6db3: mov r14, r12
    r14 = v5818;

    // 0x1428d6dc0: lea r8d, [r14 + rax]
    r8 = t153;

    // 0x1428d6dc4: or r14d, eax
    r14 = t154;

    // 0x1428d6dcc: seta r9b
    r9 = t155;

    // 0x1428d6dd5: seta bl
    rbx = t156;

    // 0x1428d6dd8: add r8d, r9d
    r8 = t157;

    // 0x1428d6ddb: mov edi, r8d
    rdi = t157;

    // 0x1428d6dde: and edi, edx
    rdi = t158;

    // 0x1428d6de0: sub r8d, r14d
    r8 = t159;

    // 0x1428d6de3: sub r8d, ebx
    r8 = t160;

    // 0x1428d6de6: and edx, r8d
    rdx = t161;

    // 0x1428d6de9: shl r8, 0x16
    r8 = t162;

    // 0x1428d6ded: or r11, r8
    r11 = v6401;

    // 0x1428d6df0: shr rcx, 0x2c
    rcx = t163;

    // 0x1428d6dff: or r8d, ecx
    r8 = t164;

    // 0x1428d6e07: seta cl
    rcx = t165;

    // 0x1428d6e0a: add eax, r9d
    rax = t166;

    // 0x1428d6e15: sete r10b
    r10 = t167;

    // 0x1428d6e19: and r10d, r9d
    r10 = t168;

    // 0x1428d6e1c: or r10d, ecx
    r10 = t169;

    // 0x1428d6e23: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2673;

    // 0x1428d6e2a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5649;

    // 0x1428d6e35: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6092;

    // 0x1428d6e3d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6206;

    // 0x1428d6e45: mov rsi, rcx
    rsi = v6523;

    // 0x1428d6e48: seta al
    rax = t170;

    // 0x1428d6e4b: add r14d, ebx
    r14 = t171;

    // 0x1428d6e4e: neg r14d
    r14 = t172;

    // 0x1428d6e5a: sete cl
    rcx = t173;

    // 0x1428d6e5d: and ecx, ebx
    rcx = t174;

    // 0x1428d6e5f: or ecx, eax
    rcx = t175;

    // 0x1428d6e61: add ecx, r8d
    rcx = t176;

    // 0x1428d6e64: add r12d, dword ptr [rbp - 0x60]
    r12 = t177;

    // 0x1428d6e68: add r12d, r10d
    r12 = t178;

    // 0x1428d6e6b: sub r12d, ecx
    r12 = t179;

    // 0x1428d6e78: and rax, r11
    rax = t180;

    // 0x1428d6e7b: shl r12, 0x2c
    r12 = t181;

    // 0x1428d6e7f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6237;

    // 0x1428d6e83: sub rax, rdx
    rax = t182;

    // 0x1428d6e86: add rax, r12
    rax = t183;

    // 0x1428d6e89: mov r9, qword ptr [rbp - 0x20]
    r9 = v5081;

    // 0x1428d6e8d: imul rax, r9
    rax = v6691;

    // 0x1428d6e91: add rdx, rax
    rdx = t184;

    // 0x1428d6e94: mov rcx, rdx
    rcx = v6705;

    // 0x1428d6e97: add rax, r13
    rax = t185;

    // 0x1428d6e9a: neg rax
    rax = t186;

    // 0x1428d6e9d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6070;

    // 0x1428d6ea1: imul rax, rdx
    rax = v6723;

    // 0x1428d6ea5: add rax, rcx
    rax = t187;

    // 0x1428d6eaf: mov r8, qword ptr [rbp - 0x88]
    r8 = v2794;

    // 0x1428d6eb6: mov rax, r8
    rax = v6756;

    // 0x1428d6ecd: mov rax, rdx
    rax = v6731;

    // 0x1428d6ed0: or rax, qword ptr [rbp - 0xe0]
    rax = v6778;

    // 0x1428d6ed7: or r15, r9
    r15 = v6699;

    // 0x1428d6edd: mov rdx, rax
    rdx = v6780;

    // 0x1428d6ee0: imul r15, rcx
    r15 = v6770;

    // 0x1428d6eef: mov r12, rsi
    r12 = v6575;

    // 0x1428d6ef2: mov rax, qword ptr [rbp - 0x108]
    rax = v3086;

    // 0x1428d6ef9: or rax, qword ptr [rbp - 0x100]
    rax = v3190;

    // 0x1428d6f00: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2977;

    // 0x1428d6f07: or rcx, rax
    rcx = v6830;

    // 0x1428d6f0a: or rcx, rdx
    rcx = v6801;

    // 0x1428d6f0d: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3416;

    // 0x1428d6f14: mov rax, rdi
    rax = v6853;

    // 0x1428d6f17: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3446;

    // 0x1428d6f1e: sub rax, rdx
    rax = v6855;

    // 0x1428d6f21: imul rcx, rax
    rcx = v6859;

    // 0x1428d6f25: add rcx, rdx
    rcx = v6867;

    // 0x1428d6f2f: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3429;

    // 0x1428d6f36: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3373;

    // 0x1428d6f3a: sub rdx, rsi
    rdx = t188;

    // 0x1428d6f3d: mov rax, qword ptr [rbp - 0x98]
    rax = v5691;

    // 0x1428d6f44: imul rax, rdx
    rax = t189;

    // 0x1428d6f48: add rsi, rax
    rsi = t190;

    // 0x1428d6f4b: mov rcx, rdi
    rcx = v6853;

    // 0x1428d6f4e: sub rcx, rsi
    rcx = t191;

    // 0x1428d6f51: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5116;

    // 0x1428d6f55: imul rcx, rbx
    rcx = v6918;

    // 0x1428d6f59: add rax, rcx
    rax = t192;

    // 0x1428d6f5c: sub rdx, rax
    rdx = t193;

    // 0x1428d6f5f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3912;

    // 0x1428d6f63: sub rdi, rsi
    rdi = t194;

    // 0x1428d6f66: sub rdi, rcx
    rdi = t195;

    // 0x1428d6f69: mov rax, r8
    rax = v6756;

    // 0x1428d6f6c: sub rax, rsi
    rax = t194;

    // 0x1428d6f6f: sub rax, rcx
    rax = t196;

    // 0x1428d6f72: add rcx, rsi
    rcx = t197;

    // 0x1428d6f75: imul rdi, r9
    rdi = v6958;

    // 0x1428d6f79: sub rax, rdi
    rax = t198;

    // 0x1428d6f7c: sub rdx, rdi
    rdx = t199;

    // 0x1428d6f7f: add rcx, rdi
    rcx = t200;

    // 0x1428d6f82: mov r10, qword ptr [rbp - 8]
    r10 = v5383;

    // 0x1428d6f86: imul rax, r10
    rax = v6996;

    // 0x1428d6f8a: sub rdx, rax
    rdx = t201;

    // 0x1428d6f8d: add rcx, rax
    rcx = t202;

    // 0x1428d6f90: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5647;

    // 0x1428d6f9b: add rcx, rdx
    rcx = v7034;

    // 0x1428d6fa6: mov rax, qword ptr [rbp - 0xc8]
    rax = v4461;

    // 0x1428d6fad: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5555;

    // 0x1428d6fb1: sub rdx, rax
    rdx = t203;

    // 0x1428d6fb4: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3347;

    // 0x1428d6fbb: add rax, rsi
    rax = t204;

    // 0x1428d6fc8: sub rcx, rax
    rcx = t205;

    // 0x1428d6fcb: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4861;

    // 0x1428d6fcf: imul rcx, rdi
    rcx = v7091;

    // 0x1428d6fd3: sub rdx, rcx
    rdx = t206;

    // 0x1428d6fd6: mov r8, rdx
    r8 = v7105;

    // 0x1428d6fe3: add rdx, r8
    rdx = t207;

    // 0x1428d6fe6: add rcx, rax
    rcx = t208;

    // 0x1428d6ff3: add rax, rcx
    rax = t209;

    // 0x1428d6ffa: add rax, rdx
    rax = v7135;

    // 0x1428d7024: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4578;

    // 0x1428d7028: imul rax, rcx
    rax = t210;

    // 0x1428d7036: imul rdx, rcx
    rdx = t211;

    // 0x1428d7044: add rcx, rdx
    rcx = t212;

    // 0x1428d7047: imul rcx, rdi
    rcx = v7203;

    // 0x1428d704b: sub rdx, rcx
    rdx = t213;

    // 0x1428d7058: add rsi, rdx
    rsi = t214;

    // 0x1428d705b: imul rsi, qword ptr [rbp - 0x70]
    rsi = t215;

    // 0x1428d7060: sub rdx, rsi
    rdx = t216;

    // 0x1428d706d: add rdi, rdx
    rdi = t217;

    // 0x1428d7070: imul rdi, rbx
    rdi = v7247;

    // 0x1428d7074: sub rdx, rdi
    rdx = t218;

    // 0x1428d7081: add r8, rdx
    r8 = t219;

    // 0x1428d7084: imul r8, r9
    r8 = v7269;

    // 0x1428d7088: sub rdx, r8
    rdx = t220;

    // 0x1428d7095: add r9, rdx
    r9 = t221;

    // 0x1428d7098: imul r9, r10
    r9 = v7291;

    // 0x1428d709c: sub rdx, r9
    rdx = t222;

    // 0x1428d70a9: add r10, rdx
    r10 = t223;

    // 0x1428d70b0: add rax, qword ptr [rbp - 0xd8]
    rax = t224;

    // 0x1428d70b7: add rax, rcx
    rax = t225;

    // 0x1428d70ba: add rax, rsi
    rax = t226;

    // 0x1428d70bd: add rax, rdi
    rax = t227;

    // 0x1428d70c0: add rax, r8
    rax = t228;

    // 0x1428d70c3: add rax, r9
    rax = t229;

    // 0x1428d70c6: add rax, r10
    rax = v7365;

    // 0x1428d70d3: add rcx, rax
    rcx = t230;

    // 0x1428d70d6: add rcx, qword ptr [rbp - 0x10]
    rcx = t231;

    // 0x1428d70e1: pop rbp
    rbp = v2057;

    // 0x1404819dd: mov rsp, r12
    rsp = v6826;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5950;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6549;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6562;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6737;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6807;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6871;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7048;

    // 0x14001da04: mov rsi, rcx
    rsi = v7425;

    // 0x14001da11: mov r8, rcx
    r8 = v7425;

    // 0x14001da14: imul r8, rax
    r8 = t232;

    // 0x14001da18: mov r14, r8
    r14 = v7601;

    // 0x14001da1b: shr r14, 0x20
    r14 = t233;

    // 0x14001da1f: mov rcx, r8
    rcx = v7601;

    // 0x14001da22: shr rcx, 0x3c
    rcx = t234;

    // 0x14001da26: shr r14, cl
    r14 = t235;

    // 0x14001da29: xor r14, r8
    r14 = t236;

    // 0x14001da2c: imul r14, rax
    r14 = t237;

    // 0x14001da30: xor r14, rsi
    r14 = t238;

    // 0x14001da3d: imul rax, r14
    rax = t239;

    // 0x14001da48: neg rax
    rax = t240;

    // 0x14001dc4c: pop rbx
    rbx = v7475;

    // 0x14001dc4d: pop rbp
    rbp = v7467;

    // 0x14001dc4e: pop rdi
    rdi = v7477;

    // 0x14001dc4f: pop rsi
    rsi = v7445;

    // 0x14001dc50: pop r12
    r12 = v7435;

    // 0x14001dc52: pop r14
    r14 = v7437;

    // 0x14001dc54: pop r15
    r15 = v7461;

    // 0x14038d0ae: pop rax
    rax = v7681;

    // 0x14038d0c9: pop rax
    rax = v7935;

    // 0x14038d18b: pop rbx
    rbx = v7691;

    // 0x14038d18c: pop rax
    rax = v7982;

    // 0x1401e1444: mov rax, qword ptr [r12]
    rax = v8331;

    // 0x1428d6262: mov rbp, rsp
    rbp = v8424;

    // 0x1428d626c: mov r13, qword ptr [r12 + 0xa8]
    r13 = v7969;

    // 0x1428d6274: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v8060;

    // 0x1428d6283: mov r9, qword ptr [r12 + 0x198]
    r9 = v8385;

    // 0x1428d629f: mov rcx, r13
    rcx = v8446;

    // 0x1428d62c3: mov r10, rcx
    r10 = v8502;

    // 0x1428d62c6: mov rsi, rcx
    rsi = v8502;

    // 0x1428d62c9: xor r10, rax
    r10 = v8504;

    // 0x1428d62d0: mov rcx, r10
    rcx = v8517;

    // 0x1428d62d7: mov r8, r10
    r8 = v8517;

    // 0x1428d62de: shr r8, cl
    r8 = v8532;

    // 0x1428d62ee: mov r11, rsi
    r11 = v8508;

    // 0x1428d62f1: xor r11, r10
    r11 = v8553;

    // 0x1428d62f8: mov rcx, r11
    rcx = v8564;

    // 0x1428d62ff: mov r14, r11
    r14 = v8564;

    // 0x1428d6306: shr r14, cl
    r14 = v8579;

    // 0x1428d633a: mov r11, rsi
    r11 = v8508;

    // 0x1428d6341: xor r11, rax
    r11 = v8644;

    // 0x1428d6348: mov rcx, r11
    rcx = v8666;

    // 0x1428d634f: mov r14, r11
    r14 = v8666;

    // 0x1428d6382: or rcx, r10
    rcx = v8624;

    // 0x1428d6392: mov r11, rsi
    r11 = v8508;

    // 0x1428d6395: xor r11, r10
    r11 = v8769;

    // 0x1428d639c: mov rcx, r11
    rcx = v8780;

    // 0x1428d63a3: mov r14, r11
    r14 = v8780;

    // 0x1428d63db: imul rdx, rbx
    rdx = v8494;

    // 0x1428d63f1: mov rsi, rcx
    rsi = v8889;

    // 0x1428d6420: mov r10, rcx
    r10 = v8951;

    // 0x1428d6431: mov rcx, rax
    rcx = v8966;

    // 0x1428d6437: mov r11, rcx
    r11 = v8970;

    // 0x1428d6441: or r10, rsi
    r10 = v8891;

    // 0x1428d6448: mov rdx, qword ptr [r12]
    rdx = v8364;

    // 0x1428d6453: mov rdx, qword ptr [r12 + 8]
    rdx = v7654;

    // 0x1428d645c: mov rdx, qword ptr [r12 + 0x48]
    rdx = v7703;

    // 0x1428d6465: mov rdx, qword ptr [r12 + 0x50]
    rdx = v7706;

    // 0x1428d646e: mov rsi, qword ptr [r12 + 0x88]
    rsi = v7700;

    // 0x1428d6476: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v8044;

    // 0x1428d647e: mov r15, qword ptr [r12 + 0xe8]
    r15 = v7455;

    // 0x1428d648a: mov r15, qword ptr [r12 + 0x120]
    r15 = v7694;

    // 0x1428d6499: mov r15, qword ptr [r12 + 0x170]
    r15 = v7481;

    // 0x1428d64a8: mov r15, qword ptr [r12 + 0x30]
    r15 = v7601;

    // 0x1428d64ad: mov r8, qword ptr [r12 + 0x100]
    r8 = v7709;

    // 0x1428d64cd: mov r14, rdx
    r14 = v9055;

    // 0x1428d64e3: imul r11, rbx
    r11 = v9142;

    // 0x1428d6519: add r15, r11
    r15 = t241;

    // 0x1428d6520: add r8, r11
    r8 = t242;

    // 0x1428d6571: mov rdi, rax
    rdi = v9332;

    // 0x1428d6591: mov r15, rdx
    r15 = v9055;

    // 0x1428d6594: mov r10, rdx
    r10 = v9055;

    // 0x1428d65c8: imul rcx, r11
    rcx = v9352;

    // 0x1428d65df: mov rdx, rbx
    rdx = v8861;

    // 0x1428d65e6: imul r12, rbx
    r12 = v9430;

    // 0x1428d65ed: mov r12, qword ptr [rbp - 8]
    r12 = v8921;

    // 0x1428d65f1: imul r14, r12
    r14 = v9485;

    // 0x1428d661b: mov r8, qword ptr [rbp - 0x10]
    r8 = v8889;

    // 0x1428d6623: add rcx, r15
    rcx = v9542;

    // 0x1428d6655: imul rcx, r11
    rcx = v9598;

    // 0x1428d6679: imul rdi, r12
    rdi = v9637;

    // 0x1428d66a7: add rcx, r14
    rcx = v9692;

    // 0x1428d66b4: mov r13, r9
    r13 = v8461;

    // 0x1428d66f4: imul rbx, rdx
    rbx = v9742;

    // 0x1428d66fb: imul r14, r12
    r14 = v9781;

    // 0x1428d6736: add rdi, rbx
    rdi = v9846;

    // 0x1428d6751: mov rbx, rsi
    rbx = v9053;

    // 0x1428d6754: xor rbx, rax
    rbx = t243;

    // 0x1428d6757: imul rbx, rax
    rbx = t244;

    // 0x1428d675b: mov rcx, rbx
    rcx = v9890;

    // 0x1428d675e: shr rcx, 0x3c
    rcx = t245;

    // 0x1428d6762: mov rdx, rbx
    rdx = v9890;

    // 0x1428d6765: shr rdx, 0x20
    rdx = t246;

    // 0x1428d6769: shr rdx, cl
    rdx = t247;

    // 0x1428d6776: mov r15, rsi
    r15 = v9053;

    // 0x1428d6779: xor r15, r14
    r15 = t248;

    // 0x1428d677c: imul r15, r14
    r15 = t249;

    // 0x1428d6780: mov rcx, r15
    rcx = v9930;

    // 0x1428d6783: shr rcx, 0x3c
    rcx = t250;

    // 0x1428d6787: mov rdi, r15
    rdi = v9930;

    // 0x1428d678a: shr rdi, 0x20
    rdi = t251;

    // 0x1428d678e: shr rdi, cl
    rdi = t252;

    // 0x1428d6791: xor rdx, rbx
    rdx = t253;

    // 0x1428d6794: imul rdx, rax
    rdx = t254;

    // 0x1428d6798: xor rdi, r15
    rdi = t255;

    // 0x1428d679b: imul rdi, r14
    rdi = t256;

    // 0x1428d67a9: mov r14, rsi
    r14 = v9053;

    // 0x1428d67ac: xor r14, rbx
    r14 = t257;

    // 0x1428d67af: imul r14, rbx
    r14 = t258;

    // 0x1428d67b3: mov rcx, r14
    rcx = v9992;

    // 0x1428d67b6: shr rcx, 0x3c
    rcx = t259;

    // 0x1428d67ba: mov rax, r14
    rax = v9992;

    // 0x1428d67bd: shr rax, 0x20
    rax = t260;

    // 0x1428d67c1: shr rax, cl
    rax = t261;

    // 0x1428d67c4: xor rax, r14
    rax = t262;

    // 0x1428d67c7: imul rax, rbx
    rax = t263;

    // 0x1428d67cb: xor rax, rdi
    rax = t264;

    // 0x1428d67d8: mov r14, rsi
    r14 = v9053;

    // 0x1428d67db: xor r14, rbx
    r14 = t265;

    // 0x1428d67de: imul r14, rbx
    r14 = t266;

    // 0x1428d67e2: mov rcx, r14
    rcx = v10050;

    // 0x1428d67e5: shr rcx, 0x3c
    rcx = t267;

    // 0x1428d67e9: mov r15, r14
    r15 = v10050;

    // 0x1428d67ec: shr r15, 0x20
    r15 = t268;

    // 0x1428d67f0: shr r15, cl
    r15 = t269;

    // 0x1428d67fd: xor rcx, rax
    rcx = t270;

    // 0x1428d6800: xor r15, r14
    r15 = t271;

    // 0x1428d6803: imul r15, rbx
    r15 = t272;

    // 0x1428d6807: xor r15, rdi
    r15 = t273;

    // 0x1428d6814: xor r14, r15
    r14 = t274;

    // 0x1428d6817: xor rdx, rdi
    rdx = t275;

    // 0x1428d682b: add rax, rdx
    rax = t276;

    // 0x1428d6830: or r14, rcx
    r14 = t277;

    // 0x1428d6833: sete bl
    rbx = t278;

    // 0x1428d6840: mov r15, rsi
    r15 = v9053;

    // 0x1428d6843: xor r15, r14
    r15 = t279;

    // 0x1428d6846: imul r15, r14
    r15 = t280;

    // 0x1428d684a: mov rcx, r15
    rcx = v10170;

    // 0x1428d684d: shr rcx, 0x3c
    rcx = t281;

    // 0x1428d6851: mov r12, r15
    r12 = v10170;

    // 0x1428d6854: shr r12, 0x20
    r12 = t282;

    // 0x1428d6858: shr r12, cl
    r12 = t283;

    // 0x1428d685b: xor r12, r15
    r12 = t284;

    // 0x1428d685e: imul r12, r14
    r12 = t285;

    // 0x1428d6862: xor r12, rdi
    r12 = t286;

    // 0x1428d6878: sete r8b
    r8 = t287;

    // 0x1428d687c: and r8d, ebx
    r8 = t288;

    // 0x1428d688d: mov r14, rsi
    r14 = v9053;

    // 0x1428d6890: xor r14, rdi
    r14 = t289;

    // 0x1428d6893: imul r14, rdi
    r14 = t290;

    // 0x1428d6897: mov rcx, r14
    rcx = v10261;

    // 0x1428d689a: shr rcx, 0x3c
    rcx = t291;

    // 0x1428d689e: mov rbx, r14
    rbx = v10261;

    // 0x1428d68a1: shr rbx, 0x20
    rbx = t292;

    // 0x1428d68a5: shr rbx, cl
    rbx = t293;

    // 0x1428d68b2: mov rdx, rsi
    rdx = v9053;

    // 0x1428d68b5: xor rdx, r15
    rdx = t294;

    // 0x1428d68b8: imul rdx, r15
    rdx = t295;

    // 0x1428d68bc: mov rcx, rdx
    rcx = v10301;

    // 0x1428d68bf: shr rcx, 0x3c
    rcx = t296;

    // 0x1428d68c3: mov r12, rdx
    r12 = v10301;

    // 0x1428d68c6: shr r12, 0x20
    r12 = t297;

    // 0x1428d68ca: shr r12, cl
    r12 = t298;

    // 0x1428d68cd: xor rbx, r14
    rbx = t299;

    // 0x1428d68d0: imul rbx, rdi
    rbx = t300;

    // 0x1428d68d4: xor r12, rdx
    r12 = t301;

    // 0x1428d68d7: imul r12, r15
    r12 = t302;

    // 0x1428d68db: xor r12, rbx
    r12 = t303;

    // 0x1428d68e8: xor rdi, r12
    rdi = t304;

    // 0x1428d68f5: mov r14, rsi
    r14 = v9053;

    // 0x1428d68f8: xor r14, rdx
    r14 = t305;

    // 0x1428d68fb: imul r14, rdx
    r14 = t306;

    // 0x1428d68ff: mov rcx, r14
    rcx = v10379;

    // 0x1428d6902: shr rcx, 0x3c
    rcx = t307;

    // 0x1428d6906: mov r15, r14
    r15 = v10379;

    // 0x1428d6909: shr r15, 0x20
    r15 = t308;

    // 0x1428d690d: shr r15, cl
    r15 = t309;

    // 0x1428d6910: xor r15, r14
    r15 = t310;

    // 0x1428d6913: imul r15, rdx
    r15 = t311;

    // 0x1428d6917: xor r15, rbx
    r15 = t312;

    // 0x1428d6924: xor r14, r15
    r14 = t313;

    // 0x1428d6931: mov r15, rsi
    r15 = v9053;

    // 0x1428d6934: xor r15, rdx
    r15 = t314;

    // 0x1428d6937: imul r15, rdx
    r15 = t315;

    // 0x1428d693b: mov rcx, r15
    rcx = v10446;

    // 0x1428d693e: shr rcx, 0x3c
    rcx = t316;

    // 0x1428d6942: mov r12, r15
    r12 = v10446;

    // 0x1428d6945: shr r12, 0x20
    r12 = t317;

    // 0x1428d6949: shr r12, cl
    r12 = t318;

    // 0x1428d694c: or r14, rdi
    r14 = t319;

    // 0x1428d694f: xor r12, r15
    r12 = t320;

    // 0x1428d6952: imul r12, rdx
    r12 = t321;

    // 0x1428d6956: xor r12, rbx
    r12 = t322;

    // 0x1428d6963: xor rcx, r12
    rcx = t323;

    // 0x1428d6966: imul rax, r8
    rax = t324;

    // 0x1428d697e: sub rdi, rax
    rdi = t325;

    // 0x1428d6981: imul rdi, rdx
    rdi = v10535;

    // 0x1428d6985: or rcx, r14
    rcx = t326;

    // 0x1428d698d: sete cl
    rcx = t327;

    // 0x1428d6990: and ecx, r11d
    rcx = t328;

    // 0x1428d6993: mov r8, rcx
    r8 = v10559;

    // 0x1428d69a4: xor rsi, rdx
    rsi = t329;

    // 0x1428d69a7: imul rsi, rdx
    rsi = t330;

    // 0x1428d69ab: mov rcx, rsi
    rcx = v10588;

    // 0x1428d69ae: shr rcx, 0x3c
    rcx = t331;

    // 0x1428d69b2: mov r10, rsi
    r10 = v10588;

    // 0x1428d69b5: shr r10, 0x20
    r10 = t332;

    // 0x1428d69b9: shr r10, cl
    r10 = t333;

    // 0x1428d69bc: xor r10, rsi
    r10 = t334;

    // 0x1428d69bf: imul r10, rdx
    r10 = t335;

    // 0x1428d69c3: xor r10, rbx
    r10 = t336;

    // 0x1428d69c6: add rdi, rax
    rdi = t337;

    // 0x1428d69c9: sub r10, rdi
    r10 = t338;

    // 0x1428d69d6: add r9, r10
    r9 = t339;

    // 0x1428d69d9: imul r9, r8
    r9 = t340;

    // 0x1428d69dd: add r9, rdi
    r9 = t341;

    // 0x1428d69ea: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8508;

    // 0x1428d69ee: xor rsi, rax
    rsi = v10673;

    // 0x1428d69f5: mov rcx, rsi
    rcx = v10684;

    // 0x1428d69fc: mov rdi, rsi
    rdi = v10684;

    // 0x1428d6a11: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8861;

    // 0x1428d6a15: mov rcx, qword ptr [rbp - 8]
    rcx = v8921;

    // 0x1428d6a2c: sub r11, r9
    r11 = t342;

    // 0x1428d6a36: imul r11, rax
    r11 = v10762;

    // 0x1428d6a3a: sub rdi, r9
    rdi = t343;

    // 0x1428d6a3d: sub rdi, r11
    rdi = t344;

    // 0x1428d6a4a: mov r14, qword ptr [rbp - 0x88]
    r14 = v8448;

    // 0x1428d6a51: mov rbx, r14
    rbx = v10805;

    // 0x1428d6a54: xor rbx, r8
    rbx = v10803;

    // 0x1428d6a5b: mov rcx, rbx
    rcx = v10816;

    // 0x1428d6a62: mov r10, rbx
    r10 = v10816;

    // 0x1428d6a76: add rsi, rdi
    rsi = t345;

    // 0x1428d6a8a: mov rbx, r14
    rbx = v10805;

    // 0x1428d6a8d: xor rbx, r8
    rbx = v10866;

    // 0x1428d6a94: mov rcx, rbx
    rcx = v10877;

    // 0x1428d6a9b: mov rdi, rbx
    rdi = v10877;

    // 0x1428d6ac6: mov rbx, r14
    rbx = v10805;

    // 0x1428d6ac9: mov r12, r14
    r12 = v10805;

    // 0x1428d6acc: xor rbx, r10
    rbx = v10933;

    // 0x1428d6ad3: mov rcx, rbx
    rcx = v10946;

    // 0x1428d6ada: mov r14, rbx
    r14 = v10946;

    // 0x1428d6afb: imul rsi, rdx
    rsi = v10847;

    // 0x1428d6b02: mov rax, qword ptr [rbp - 0x10]
    rax = v8889;

    // 0x1428d6b09: lea r10, [r11 + rsi]
    r10 = t346;

    // 0x1428d6b0d: add r10, r9
    r10 = t347;

    // 0x1428d6b1a: sub rbx, r10
    rbx = t348;

    // 0x1428d6b3a: mov r15, r12
    r15 = v10937;

    // 0x1428d6b3d: mov rdx, r12
    rdx = v10937;

    // 0x1428d6b40: xor r15, r14
    r15 = v11063;

    // 0x1428d6b47: mov rcx, r15
    rcx = v11076;

    // 0x1428d6b4e: mov r12, r15
    r12 = v11076;

    // 0x1428d6b79: mov r12, r14
    r12 = v11147;

    // 0x1428d6b86: xor rdx, r14
    rdx = v11151;

    // 0x1428d6b8d: mov rcx, rdx
    rcx = v11160;

    // 0x1428d6b94: mov rax, rdx
    rax = v11160;

    // 0x1428d6bb3: mov rcx, rax
    rcx = v11209;

    // 0x1428d6bb6: sub rcx, r9
    rcx = t349;

    // 0x1428d6bb9: sub rcx, r11
    rcx = t350;

    // 0x1428d6bbc: sub rcx, rsi
    rcx = t351;

    // 0x1428d6bbf: sub rcx, rbx
    rcx = v11245;

    // 0x1428d6bcc: add rax, rcx
    rax = t352;

    // 0x1428d6bcf: add r10, qword ptr [rbp - 0x90]
    r10 = t353;

    // 0x1428d6bd6: add r10, rbx
    r10 = v11271;

    // 0x1428d6be3: add rcx, r10
    rcx = t354;

    // 0x1428d6bea: mov r11, r12
    r11 = v11191;

    // 0x1428d6bed: add rcx, rax
    rcx = v11289;

    // 0x1428d6bf4: mov rbx, qword ptr [rbp - 0x50]
    rbx = v9566;

    // 0x1428d6bf8: mov r8, qword ptr [rbp - 0x30]
    r8 = v9014;

    // 0x1428d6bfc: sub r8, rbx
    r8 = v11324;

    // 0x1428d6bff: mov rax, qword ptr [rbp - 0x80]
    rax = v10232;

    // 0x1428d6c03: or rax, qword ptr [rbp - 0x78]
    rax = t355;

    // 0x1428d6c07: mov r10, qword ptr [rbp - 0x70]
    r10 = v10559;

    // 0x1428d6c0b: or rax, r10
    rax = t356;

    // 0x1428d6c0e: mov rcx, rax
    rcx = v11345;

    // 0x1428d6c11: mov r14, rax
    r14 = v11345;

    // 0x1428d6c1b: imul rcx, r8
    rcx = t357;

    // 0x1428d6c44: mov rdi, qword ptr [rbp - 0x58]
    rdi = v9027;

    // 0x1428d6c48: and rsi, rdi
    rsi = t358;

    // 0x1428d6c4b: lea rax, [rcx + rbx]
    rax = v11367;

    // 0x1428d6c4f: sub rsi, rax
    rsi = t359;

    // 0x1428d6c52: mov r15, qword ptr [rbp - 0x18]
    r15 = v10770;

    // 0x1428d6c56: imul rsi, r15
    rsi = v11423;

    // 0x1428d6c5a: add rax, rsi
    rax = t360;

    // 0x1428d6c5d: add rsi, rcx
    rsi = t361;

    // 0x1428d6c63: mov r9, r13
    r9 = v9714;

    // 0x1428d6c6c: mov r12, qword ptr [rbp - 0xb8]
    r12 = v9319;

    // 0x1428d6c73: mov rdx, r12
    rdx = v11472;

    // 0x1428d6c79: neg rsi
    rsi = t362;

    // 0x1428d6c7c: mov rcx, rsi
    rcx = v11483;

    // 0x1428d6c7f: sub rcx, rbx
    rcx = v11491;

    // 0x1428d6c82: add rcx, rdx
    rcx = v11493;

    // 0x1428d6c85: mov r13, qword ptr [rbp - 0x20]
    r13 = v10735;

    // 0x1428d6c89: imul rcx, r13
    rcx = v11501;

    // 0x1428d6c8d: add rax, rcx
    rax = t363;

    // 0x1428d6c90: sub rsi, rcx
    rsi = t364;

    // 0x1428d6c93: mov rcx, rsi
    rcx = v11523;

    // 0x1428d6c96: add rsi, r8
    rsi = t365;

    // 0x1428d6c99: mov rbx, qword ptr [rbp - 8]
    rbx = v11037;

    // 0x1428d6ca1: add rax, rcx
    rax = v11515;

    // 0x1428d6ca4: sub rsi, rcx
    rsi = v11533;

    // 0x1428d6cbb: mov rdx, rdi
    rdx = v11412;

    // 0x1428d6cbe: shr rdx, cl
    rdx = t366;

    // 0x1428d6cc1: add rsi, rax
    rsi = v11547;

    // 0x1428d6cc4: add rdx, qword ptr [rbp - 0xc0]
    rdx = t367;

    // 0x1428d6ccb: mov rax, r14
    rax = v11354;

    // 0x1428d6cce: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9223;

    // 0x1428d6cd2: imul rax, rdi
    rax = t368;

    // 0x1428d6cd6: sub rdx, rax
    rdx = t369;

    // 0x1428d6cd9: mov r8, qword ptr [rbp - 0x40]
    r8 = v9242;

    // 0x1428d6cdd: sub r8, rax
    r8 = t370;

    // 0x1428d6ce0: sub rdi, rax
    rdi = t371;

    // 0x1428d6ce3: add rax, qword ptr [rbp - 0x48]
    rax = t372;

    // 0x1428d6ce7: mov r14, r15
    r14 = v11431;

    // 0x1428d6cea: imul rdx, r15
    rdx = v11628;

    // 0x1428d6cee: sub r8, rdx
    r8 = t373;

    // 0x1428d6cf1: sub rdi, rdx
    rdi = t374;

    // 0x1428d6cf4: add rax, rdx
    rax = t375;

    // 0x1428d6cf7: imul r8, r13
    r8 = v11668;

    // 0x1428d6cfb: mov rdx, rdi
    rdx = v11676;

    // 0x1428d6cfe: sub rdx, r8
    rdx = t376;

    // 0x1428d6d01: add rax, r8
    rax = t377;

    // 0x1428d6d0e: add rdi, rax
    rdi = t378;

    // 0x1428d6d11: or r11, rbx
    r11 = v11541;

    // 0x1428d6d1c: add rdi, rdx
    rdi = v11716;

    // 0x1428d6d23: mov rax, r9
    rax = v11455;

    // 0x1428d6d30: mov rax, qword ptr [rbp - 0xb0]
    rax = v9287;

    // 0x1428d6d37: or rax, r15
    rax = v11771;

    // 0x1428d6d3a: or rax, r14
    rax = v11662;

    // 0x1428d6d3d: or rax, r10
    rax = t379;

    // 0x1428d6d40: or rax, r11
    rax = v11794;

    // 0x1428d6d43: or rax, r13
    rax = t380;

    // 0x1428d6d46: mov rdi, rax
    rdi = v11808;

    // 0x1428d6d53: imul rax, rdi
    rax = t381;

    // 0x1428d6d61: add rcx, rax
    rcx = t382;

    // 0x1428d6d67: mov r13, qword ptr [rbp - 0x60]
    r13 = v9040;

    // 0x1428d6d6b: or eax, r13d
    rax = t383;

    // 0x1428d6d6e: lea r11d, [r12 + r13]
    r11 = t384;

    // 0x1428d6d72: mov r8, r13
    r8 = v11835;

    // 0x1428d6d75: mov edi, r11d
    rdi = t384;

    // 0x1428d6d7b: imul rcx, qword ptr [rbp - 0x58]
    rcx = t385;

    // 0x1428d6d84: mov r13, qword ptr [rbp - 0x50]
    r13 = v9566;

    // 0x1428d6d88: mov rax, qword ptr [rbp - 0x68]
    rax = v9057;

    // 0x1428d6d8c: sub r13, rax
    r13 = t386;

    // 0x1428d6d8f: imul r13, r14
    r13 = v11879;

    // 0x1428d6d93: add rax, r13
    rax = t387;

    // 0x1428d6da4: and edi, edx
    rdi = t388;

    // 0x1428d6da9: mov rax, r8
    rax = v11848;

    // 0x1428d6dac: mov rcx, r8
    rcx = v11848;

    // 0x1428d6daf: shr rax, 0x16
    rax = t389;

    // 0x1428d6db3: mov r14, r12
    r14 = v11472;

    // 0x1428d6dc0: lea r8d, [r14 + rax]
    r8 = t390;

    // 0x1428d6dc4: or r14d, eax
    r14 = t391;

    // 0x1428d6dcc: seta r9b
    r9 = t392;

    // 0x1428d6dd5: seta bl
    rbx = t393;

    // 0x1428d6dd8: add r8d, r9d
    r8 = t394;

    // 0x1428d6ddb: mov edi, r8d
    rdi = t394;

    // 0x1428d6dde: and edi, edx
    rdi = t395;

    // 0x1428d6de0: sub r8d, r14d
    r8 = t396;

    // 0x1428d6de3: sub r8d, ebx
    r8 = t397;

    // 0x1428d6de6: and edx, r8d
    rdx = t398;

    // 0x1428d6de9: shl r8, 0x16
    r8 = t399;

    // 0x1428d6ded: or r11, r8
    r11 = v12055;

    // 0x1428d6df0: shr rcx, 0x2c
    rcx = t400;

    // 0x1428d6dff: or r8d, ecx
    r8 = t401;

    // 0x1428d6e07: seta cl
    rcx = t402;

    // 0x1428d6e0a: add eax, r9d
    rax = t403;

    // 0x1428d6e15: sete r10b
    r10 = t404;

    // 0x1428d6e19: and r10d, r9d
    r10 = t405;

    // 0x1428d6e1c: or r10d, ecx
    r10 = t406;

    // 0x1428d6e23: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v8327;

    // 0x1428d6e2a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11303;

    // 0x1428d6e35: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11746;

    // 0x1428d6e3d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11860;

    // 0x1428d6e45: mov rsi, rcx
    rsi = v12177;

    // 0x1428d6e48: seta al
    rax = t407;

    // 0x1428d6e4b: add r14d, ebx
    r14 = t408;

    // 0x1428d6e4e: neg r14d
    r14 = t409;

    // 0x1428d6e5a: sete cl
    rcx = t410;

    // 0x1428d6e5d: and ecx, ebx
    rcx = t411;

    // 0x1428d6e5f: or ecx, eax
    rcx = t412;

    // 0x1428d6e61: add ecx, r8d
    rcx = t413;

    // 0x1428d6e64: add r12d, dword ptr [rbp - 0x60]
    r12 = t414;

    // 0x1428d6e68: add r12d, r10d
    r12 = t415;

    // 0x1428d6e6b: sub r12d, ecx
    r12 = t416;

    // 0x1428d6e78: and rax, r11
    rax = t417;

    // 0x1428d6e7b: shl r12, 0x2c
    r12 = t418;

    // 0x1428d6e7f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v11891;

    // 0x1428d6e83: sub rax, rdx
    rax = t419;

    // 0x1428d6e86: add rax, r12
    rax = t420;

    // 0x1428d6e89: mov r9, qword ptr [rbp - 0x20]
    r9 = v10735;

    // 0x1428d6e8d: imul rax, r9
    rax = v12345;

    // 0x1428d6e91: add rdx, rax
    rdx = t421;

    // 0x1428d6e94: mov rcx, rdx
    rcx = v12359;

    // 0x1428d6e97: add rax, r13
    rax = t422;

    // 0x1428d6e9a: neg rax
    rax = t423;

    // 0x1428d6e9d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v11724;

    // 0x1428d6ea5: add rax, rcx
    rax = v12367;

    // 0x1428d6eaf: mov r8, qword ptr [rbp - 0x88]
    r8 = v8448;

    // 0x1428d6eb6: mov rax, r8
    rax = v12410;

    // 0x1428d6ecd: mov rax, rdx
    rax = v12385;

    // 0x1428d6ed0: or rax, qword ptr [rbp - 0xe0]
    rax = v8951;

    // 0x1428d6ed7: or r15, r9
    r15 = v12353;

    // 0x1428d6eda: or r15, rax
    r15 = v12441;

    // 0x1428d6edd: mov rdx, rax
    rdx = v12434;

    // 0x1428d6ee0: imul r15, rcx
    r15 = v12424;

    // 0x1428d6eef: mov r12, rsi
    r12 = v12229;

    // 0x1428d6ef2: mov rax, qword ptr [rbp - 0x108]
    rax = v8740;

    // 0x1428d6ef9: or rax, qword ptr [rbp - 0x100]
    rax = v8844;

    // 0x1428d6f00: mov rcx, qword ptr [rbp - 0x110]
    rcx = v8631;

    // 0x1428d6f07: or rcx, rax
    rcx = v12484;

    // 0x1428d6f0a: or rcx, rdx
    rcx = v12455;

    // 0x1428d6f0d: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v9070;

    // 0x1428d6f14: mov rax, rdi
    rax = v12507;

    // 0x1428d6f17: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9100;

    // 0x1428d6f1e: sub rax, rdx
    rax = v12509;

    // 0x1428d6f25: add rcx, rdx
    rcx = v12511;

    // 0x1428d6f2f: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v9083;

    // 0x1428d6f36: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9027;

    // 0x1428d6f3a: sub rdx, rsi
    rdx = t424;

    // 0x1428d6f3d: mov rax, qword ptr [rbp - 0x98]
    rax = v11345;

    // 0x1428d6f44: imul rax, rdx
    rax = t425;

    // 0x1428d6f48: add rsi, rax
    rsi = t426;

    // 0x1428d6f4b: mov rcx, rdi
    rcx = v12507;

    // 0x1428d6f4e: sub rcx, rsi
    rcx = t427;

    // 0x1428d6f51: mov rbx, qword ptr [rbp - 0x18]
    rbx = v10770;

    // 0x1428d6f55: imul rcx, rbx
    rcx = v12572;

    // 0x1428d6f59: add rax, rcx
    rax = t428;

    // 0x1428d6f5c: sub rdx, rax
    rdx = t429;

    // 0x1428d6f5f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v9566;

    // 0x1428d6f63: sub rdi, rsi
    rdi = t430;

    // 0x1428d6f66: sub rdi, rcx
    rdi = t431;

    // 0x1428d6f69: mov rax, r8
    rax = v12410;

    // 0x1428d6f6c: sub rax, rsi
    rax = t430;

    // 0x1428d6f6f: sub rax, rcx
    rax = t432;

    // 0x1428d6f72: add rcx, rsi
    rcx = t433;

    // 0x1428d6f75: imul rdi, r9
    rdi = v12612;

    // 0x1428d6f79: sub rax, rdi
    rax = t434;

    // 0x1428d6f7c: sub rdx, rdi
    rdx = t435;

    // 0x1428d6f7f: add rcx, rdi
    rcx = t436;

    // 0x1428d6f82: mov r10, qword ptr [rbp - 8]
    r10 = v11037;

    // 0x1428d6f8a: sub rdx, rax
    rdx = v12658;

    // 0x1428d6f8d: add rcx, rax
    rcx = v12666;

    // 0x1428d6f90: mov r11, qword ptr [rbp - 0xa0]
    r11 = v11301;

    // 0x1428d6f9b: add rcx, rdx
    rcx = v12688;

    // 0x1428d6fa6: mov rax, qword ptr [rbp - 0xc8]
    rax = v10115;

    // 0x1428d6fad: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11209;

    // 0x1428d6fb1: sub rdx, rax
    rdx = t437;

    // 0x1428d6fb4: mov rsi, qword ptr [rbp - 0x90]
    rsi = v9001;

    // 0x1428d6fbb: add rax, rsi
    rax = t438;

    // 0x1428d6fc8: sub rcx, rax
    rcx = t439;

    // 0x1428d6fcb: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10515;

    // 0x1428d6fcf: imul rcx, rdi
    rcx = v12745;

    // 0x1428d6fd3: sub rdx, rcx
    rdx = t440;

    // 0x1428d6fd6: mov r8, rdx
    r8 = v12759;

    // 0x1428d6fe3: add rdx, r8
    rdx = t441;

    // 0x1428d6fe6: add rcx, rax
    rcx = t442;

    // 0x1428d6ff3: add rax, rcx
    rax = t443;

    // 0x1428d6ffa: add rax, rdx
    rax = v12789;

    // 0x1428d7024: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10232;

    // 0x1428d7028: imul rax, rcx
    rax = t444;

    // 0x1428d7036: imul rdx, rcx
    rdx = t445;

    // 0x1428d7044: add rcx, rdx
    rcx = t446;

    // 0x1428d7047: imul rcx, rdi
    rcx = v12857;

    // 0x1428d704b: sub rdx, rcx
    rdx = t447;

    // 0x1428d7058: add rsi, rdx
    rsi = t448;

    // 0x1428d705b: imul rsi, qword ptr [rbp - 0x70]
    rsi = t449;

    // 0x1428d7060: sub rdx, rsi
    rdx = t450;

    // 0x1428d706d: add rdi, rdx
    rdi = t451;

    // 0x1428d7070: imul rdi, rbx
    rdi = v12901;

    // 0x1428d7074: sub rdx, rdi
    rdx = t452;

    // 0x1428d7081: add r8, rdx
    r8 = t453;

    // 0x1428d7084: imul r8, r9
    r8 = v12923;

    // 0x1428d7088: sub rdx, r8
    rdx = t454;

    // 0x1428d7095: add r9, rdx
    r9 = t455;

    // 0x1428d709c: sub rdx, r9
    rdx = v12935;

    // 0x1428d70a9: add r10, rdx
    r10 = t456;

    // 0x1428d70b0: add rax, qword ptr [rbp - 0xd8]
    rax = t457;

    // 0x1428d70b7: add rax, rcx
    rax = t458;

    // 0x1428d70ba: add rax, rsi
    rax = t459;

    // 0x1428d70bd: add rax, rdi
    rax = t460;

    // 0x1428d70c0: add rax, r8
    rax = t461;

    // 0x1428d70c3: add rax, r9
    rax = v13011;

    // 0x1428d70c6: add rax, r10
    rax = v13019;

    // 0x1428d70d3: add rcx, rax
    rcx = t462;

    // 0x1428d70d6: add rcx, qword ptr [rbp - 0x10]
    rcx = t463;

    // 0x1428d70e1: pop rbp
    rbp = v7694;

    // 0x1403f0848: mov rsp, r12
    rsp = v12480;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11604;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12203;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12216;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7706;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7700;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12391;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12461;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7459;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7709;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7463;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12525;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7469;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8057;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7697;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12702;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13085;

    // 0x14014ff7b: mov rax, rcx
    rax = v13079;

    // 0x14014ff88: mov r10, rsi
    r10 = v13213;

    // 0x14014ff8b: imul r10, r8
    r10 = t464;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13221;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t465;

    // 0x14014ff96: mov rcx, r10
    rcx = v13221;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t466;

    // 0x14014ff9d: shr rbx, cl
    rbx = t467;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13135;

    // 0x14014ffa3: xor rbx, r10
    rbx = t468;

    // 0x14014ffa6: imul rbx, r8
    rbx = t469;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t470;

    // 0x14014ffad: shl rax, 0x30
    rax = t471;

    // 0x14014ffb1: or rax, r9
    rax = t472;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t473;

    // 0x14014ffc9: neg rcx
    rcx = t474;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t475;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t476;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t477;

    // 0x14014fff8: imul rdx, rbx
    rdx = t478;

    // 0x140150003: sub r9, rdx
    r9 = t479;

    // 0x140150006: mov rdx, rax
    rdx = v13277;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t480;
    *(uint8_t*)0x7fff001fee4e = t481;
    *(uint8_t*)0x7fff001fee4d = t482;
    *(uint8_t*)0x7fff001fee4c = t483;
    *(uint8_t*)0x7fff001fee4b = t484;
    *(uint8_t*)0x7fff001fee4a = t485;
    *(uint8_t*)0x7fff001fee49 = t486;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t487;
    *(uint8_t*)0x7fff001fee76 = t488;
    *(uint8_t*)0x7fff001fee75 = t489;
    *(uint8_t*)0x7fff001fee74 = t490;
    *(uint8_t*)0x7fff001fee73 = t491;
    *(uint8_t*)0x7fff001fee72 = t492;
    *(uint8_t*)0x7fff001fee71 = t493;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t494;
    *(uint8_t*)0x7fff001fee96 = t495;
    *(uint8_t*)0x7fff001fee95 = t496;
    *(uint8_t*)0x7fff001fee94 = t497;
    *(uint8_t*)0x7fff001fee93 = t498;
    *(uint8_t*)0x7fff001fee92 = t499;
    *(uint8_t*)0x7fff001fee91 = t500;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t501;
    *(uint8_t*)0x7fff001feece = t502;
    *(uint8_t*)0x7fff001feecd = t503;
    *(uint8_t*)0x7fff001feecc = t504;
    *(uint8_t*)0x7fff001feecb = t505;
    *(uint8_t*)0x7fff001feeca = t506;
    *(uint8_t*)0x7fff001feec9 = t507;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t508;
    *(uint8_t*)0x7fff001fee26 = t509;
    *(uint8_t*)0x7fff001fee25 = t510;
    *(uint8_t*)0x7fff001fee24 = t511;
    *(uint8_t*)0x7fff001fee23 = t512;
    *(uint8_t*)0x7fff001fee22 = t513;
    *(uint8_t*)0x7fff001fee21 = t514;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t515;
    *(uint8_t*)0x7fff001fef2e = t516;
    *(uint8_t*)0x7fff001fef2d = t517;
    *(uint8_t*)0x7fff001fef2c = t518;
    *(uint8_t*)0x7fff001fef2b = t519;
    *(uint8_t*)0x7fff001fef2a = t520;
    *(uint8_t*)0x7fff001fef29 = t521;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t522;
    *(uint8_t*)0x7fff001fef3e = t523;
    *(uint8_t*)0x7fff001fef3d = t524;
    *(uint8_t*)0x7fff001fef3c = t525;
    *(uint8_t*)0x7fff001fef3b = t526;
    *(uint8_t*)0x7fff001fef3a = t527;
    *(uint8_t*)0x7fff001fef39 = t528;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t529;
    *(uint8_t*)0x7fff001fef46 = t530;
    *(uint8_t*)0x7fff001fef45 = t531;
    *(uint8_t*)0x7fff001fef44 = t532;
    *(uint8_t*)0x7fff001fef43 = t533;
    *(uint8_t*)0x7fff001fef42 = t534;
    *(uint8_t*)0x7fff001fef41 = t535;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t536;
    *(uint8_t*)0x7fff001fef66 = t537;
    *(uint8_t*)0x7fff001fef65 = t538;
    *(uint8_t*)0x7fff001fef64 = t539;
    *(uint8_t*)0x7fff001fef63 = t540;
    *(uint8_t*)0x7fff001fef62 = t541;
    *(uint8_t*)0x7fff001fef61 = t542;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t543;
    *(uint8_t*)0x7fff001fef96 = t544;
    *(uint8_t*)0x7fff001fef95 = t545;
    *(uint8_t*)0x7fff001fef94 = t546;
    *(uint8_t*)0x7fff001fef93 = t547;
    *(uint8_t*)0x7fff001fef92 = t548;
    *(uint8_t*)0x7fff001fef91 = t549;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t550;
    *(uint8_t*)0x7fff001fef9e = t551;
    *(uint8_t*)0x7fff001fef9d = t552;
    *(uint8_t*)0x7fff001fef9c = t553;
    *(uint8_t*)0x7fff001fef9b = t554;
    *(uint8_t*)0x7fff001fef9a = t555;
    *(uint8_t*)0x7fff001fef99 = t556;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t557;
    *(uint8_t*)0x7fff001fefb6 = t558;
    *(uint8_t*)0x7fff001fefb5 = t559;
    *(uint8_t*)0x7fff001fefb4 = t560;
    *(uint8_t*)0x7fff001fefb3 = t561;
    *(uint8_t*)0x7fff001fefb2 = t562;
    *(uint8_t*)0x7fff001fefb1 = t563;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14045743d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142bb525f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142bb5270: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428d6261: push rbp
    *(uint8_t*)0x7fff001fee37 = t536;
    *(uint8_t*)0x7fff001fee36 = t537;
    *(uint8_t*)0x7fff001fee35 = t538;
    *(uint8_t*)0x7fff001fee34 = t539;
    *(uint8_t*)0x7fff001fee33 = t540;
    *(uint8_t*)0x7fff001fee32 = t541;
    *(uint8_t*)0x7fff001fee31 = t542;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428d627c: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x1428d6329: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v2977;

    // 0x1428d633d: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2854;

    // 0x1428d6363: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2939;

    // 0x1428d6379: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v3086;

    // 0x1428d63c3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d63ca: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v3190;

    // 0x1428d63eb: cmp r9, rax
    *(bytes<0>*)<sym> = 0xba8567ec1a5bd3c;

    // 0x1428d63f4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3235;

    // 0x1428d6404: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3891cdf1dcfe34ec;

    // 0x1428d640a: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3267;

    // 0x1428d641a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3891cdf1dcfe34eb;

    // 0x1428d6423: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3297;

    // 0x1428d644c: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3347;

    // 0x1428d6458: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t564;
    *(uint8_t*)0x7fff001fee06 = t565;
    *(uint8_t*)0x7fff001fee05 = t566;
    *(uint8_t*)0x7fff001fee04 = t567;
    *(uint8_t*)0x7fff001fee03 = t568;
    *(uint8_t*)0x7fff001fee02 = t569;
    *(uint8_t*)0x7fff001fee01 = t570;
    *(uint64_t*)0x7fff001fee00 = v3360;

    // 0x1428d6461: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3373;

    // 0x1428d646a: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t571;
    *(uint8_t*)0x7fff001fedd6 = t572;
    *(uint8_t*)0x7fff001fedd5 = t573;
    *(uint8_t*)0x7fff001fedd4 = t574;
    *(uint8_t*)0x7fff001fedd3 = t575;
    *(uint8_t*)0x7fff001fedd2 = t576;
    *(uint8_t*)0x7fff001fedd1 = t577;
    *(uint64_t*)0x7fff001fedd0 = v3386;

    // 0x1428d6486: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t578;
    *(uint8_t*)0x7fff001fedce = t579;
    *(uint8_t*)0x7fff001fedcd = t580;
    *(uint8_t*)0x7fff001fedcc = t581;
    *(uint8_t*)0x7fff001fedcb = t582;
    *(uint8_t*)0x7fff001fedca = t583;
    *(uint8_t*)0x7fff001fedc9 = t584;
    *(uint64_t*)0x7fff001fedc8 = v3403;

    // 0x1428d6492: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = t585;
    *(uint8_t*)0x7fff001fed46 = t586;
    *(uint8_t*)0x7fff001fed45 = t587;
    *(uint8_t*)0x7fff001fed44 = t588;
    *(uint8_t*)0x7fff001fed43 = t589;
    *(uint8_t*)0x7fff001fed42 = t590;
    *(uint8_t*)0x7fff001fed41 = t591;
    *(uint64_t*)0x7fff001fed40 = v3416;

    // 0x1428d64a1: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t592;
    *(uint8_t*)0x7fff001fed3e = t593;
    *(uint8_t*)0x7fff001fed3d = t594;
    *(uint8_t*)0x7fff001fed3c = t595;
    *(uint8_t*)0x7fff001fed3b = t596;
    *(uint8_t*)0x7fff001fed3a = t597;
    *(uint8_t*)0x7fff001fed39 = t598;
    *(uint64_t*)0x7fff001fed38 = v3429;

    // 0x1428d64b9: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v3446;

    // 0x1428d6501: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3529;

    // 0x1428d6512: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v3550;

    // 0x1428d651c: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t599;
    *(uint8_t*)0x7fff001fedfe = t600;
    *(uint8_t*)0x7fff001fedfd = t601;
    *(uint8_t*)0x7fff001fedfc = t602;
    *(uint8_t*)0x7fff001fedfb = t603;
    *(uint8_t*)0x7fff001fedfa = t604;
    *(uint8_t*)0x7fff001fedf9 = t605;
    *(uint64_t*)0x7fff001fedf8 = v3569;

    // 0x1428d6523: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t606;
    *(uint8_t*)0x7fff001fedf6 = t607;
    *(uint8_t*)0x7fff001fedf5 = t608;
    *(uint8_t*)0x7fff001fedf4 = t609;
    *(uint8_t*)0x7fff001fedf3 = t610;
    *(uint8_t*)0x7fff001fedf2 = t611;
    *(uint8_t*)0x7fff001fedf1 = t612;
    *(uint64_t*)0x7fff001fedf0 = v3588;

    // 0x1428d6541: cmp r9, r10
    *(bytes<0>*)<sym> = 0x9fa787d6015ce817;

    // 0x1428d6548: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v3633;

    // 0x1428d655c: cmp r9, r15
    *(bytes<0>*)<sym> = 0x9fa787d6015ce818;

    // 0x1428d6567: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3665;

    // 0x1428d6597: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v3401;

    // 0x1428d65b4: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x1428d65e2: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3207;

    // 0x1428d6634: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3912;

    // 0x1428d6743: mov qword ptr [rax + rcx], rdi
    *(uint64_t*)0x7fff001ff008 = v4204;

    // 0x1428d681a: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t613;
    *(uint8_t*)0x7fff001fed6e = t614;
    *(uint8_t*)0x7fff001fed6d = t615;
    *(uint8_t*)0x7fff001fed6c = t616;
    *(uint8_t*)0x7fff001fed6b = t617;
    *(uint8_t*)0x7fff001fed6a = t618;
    *(uint8_t*)0x7fff001fed69 = t619;
    *(uint64_t*)0x7fff001fed68 = v4461;

    // 0x1428d686f: cmp r12, rcx
    *(bytes<0>*)<sym> = t620;

    // 0x1428d687c: and r8d, ebx
    *(bytes<0>*)<sym> = t621;

    // 0x1428d687f: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t622;
    *(uint8_t*)0x7fff001fedb6 = t623;
    *(uint8_t*)0x7fff001fedb5 = t624;
    *(uint8_t*)0x7fff001fedb4 = t625;
    *(uint8_t*)0x7fff001fedb3 = t626;
    *(uint8_t*)0x7fff001fedb2 = t627;
    *(uint8_t*)0x7fff001fedb1 = t628;
    *(uint64_t*)0x7fff001fedb0 = v4578;

    // 0x1428d6970: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4861;

    // 0x1428d6990: and ecx, r11d
    *(bytes<0>*)<sym> = t629;

    // 0x1428d6996: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t630;
    *(uint8_t*)0x7fff001fedc6 = t631;
    *(uint8_t*)0x7fff001fedc5 = t632;
    *(uint8_t*)0x7fff001fedc4 = t633;
    *(uint8_t*)0x7fff001fedc3 = t634;
    *(uint8_t*)0x7fff001fedc2 = t635;
    *(uint8_t*)0x7fff001fedc1 = t636;
    *(uint64_t*)0x7fff001fedc0 = v4905;

    // 0x1428d6a1b: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5081;

    // 0x1428d6a32: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5116;

    // 0x1428d6b21: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5383;

    // 0x1428d6b72: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb9ce4f775ad618ac;

    // 0x1428d6baf: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5555;

    // 0x1428d6bf0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t637;
    *(uint8_t*)0x7fff001fee26 = t638;
    *(uint8_t*)0x7fff001fee25 = t639;
    *(uint8_t*)0x7fff001fee24 = t640;
    *(uint8_t*)0x7fff001fee23 = t641;
    *(uint8_t*)0x7fff001fee22 = t642;
    *(uint8_t*)0x7fff001fee21 = t643;
    *(uint64_t*)0x7fff001fee20 = v5649;

    // 0x1428d6c14: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t644;
    *(uint8_t*)0x7fff001fed9e = t645;
    *(uint8_t*)0x7fff001fed9d = t646;
    *(uint8_t*)0x7fff001fed9c = t647;
    *(uint8_t*)0x7fff001fed9b = t648;
    *(uint8_t*)0x7fff001fed9a = t649;
    *(uint8_t*)0x7fff001fed99 = t650;
    *(uint64_t*)0x7fff001fed98 = v5691;

    // 0x1428d6c2c: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v5719;

    // 0x1428d6c40: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v5739;

    // 0x1428d6cab: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v5647;

    // 0x1428d6d18: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v6070;

    // 0x1428d6d1f: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t651;
    *(uint8_t*)0x7fff001fedf6 = t652;
    *(uint8_t*)0x7fff001fedf5 = t653;
    *(uint8_t*)0x7fff001fedf4 = t654;
    *(uint8_t*)0x7fff001fedf3 = t655;
    *(uint8_t*)0x7fff001fedf2 = t656;
    *(uint8_t*)0x7fff001fedf1 = t657;
    *(uint64_t*)0x7fff001fedf0 = v6092;

    // 0x1428d6d6b: or eax, r13d
    *(bytes<0>*)<sym> = t658;

    // 0x1428d6d6e: lea r11d, [r12 + r13]
    *(bytes<0>*)<sym> = t658;

    // 0x1428d6d80: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t659;
    *(uint8_t*)0x7fff001fedfe = t660;
    *(uint8_t*)0x7fff001fedfd = t661;
    *(uint8_t*)0x7fff001fedfc = t662;
    *(uint8_t*)0x7fff001fedfb = t663;
    *(uint8_t*)0x7fff001fedfa = t664;
    *(uint8_t*)0x7fff001fedf9 = t665;
    *(uint64_t*)0x7fff001fedf8 = v6206;

    // 0x1428d6d96: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t666;
    *(uint8_t*)0x7fff001fedce = t667;
    *(uint8_t*)0x7fff001fedcd = t668;
    *(uint8_t*)0x7fff001fedcc = t669;
    *(uint8_t*)0x7fff001fedcb = t670;
    *(uint8_t*)0x7fff001fedca = t671;
    *(uint8_t*)0x7fff001fedc9 = t672;
    *(uint64_t*)0x7fff001fedc8 = v6237;

    // 0x1428d6da4: and edi, edx
    *(bytes<0>*)<sym> = t673;

    // 0x1428d6dc0: lea r8d, [r14 + rax]
    *(bytes<0>*)<sym> = t674;

    // 0x1428d6dc4: or r14d, eax
    *(bytes<0>*)<sym> = t674;

    // 0x1428d6dca: cmp ebx, edi
    *(bytes<0>*)<sym> = t675;

    // 0x1428d6dd2: cmp r11d, edi
    *(bytes<0>*)<sym> = t675;

    // 0x1428d6dd8: add r8d, r9d
    *(bytes<0>*)<sym> = t676;

    // 0x1428d6dde: and edi, edx
    *(bytes<0>*)<sym> = t677;

    // 0x1428d6de0: sub r8d, r14d
    *(bytes<0>*)<sym> = t678;

    // 0x1428d6de3: sub r8d, ebx
    *(bytes<0>*)<sym> = t679;

    // 0x1428d6de6: and edx, r8d
    *(bytes<0>*)<sym> = t680;

    // 0x1428d6df4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t681;
    *(uint8_t*)0x7fff001fedd6 = t682;
    *(uint8_t*)0x7fff001fedd5 = t683;
    *(uint8_t*)0x7fff001fedd4 = t684;
    *(uint8_t*)0x7fff001fedd3 = t685;
    *(uint8_t*)0x7fff001fedd2 = t686;
    *(uint8_t*)0x7fff001fedd1 = t687;
    *(uint64_t*)0x7fff001fedd0 = v6415;

    // 0x1428d6dff: or r8d, ecx
    *(bytes<0>*)<sym> = t688;

    // 0x1428d6e04: cmp r10d, edi
    *(bytes<0>*)<sym> = t689;

    // 0x1428d6e0a: add eax, r9d
    *(bytes<0>*)<sym> = t690;

    // 0x1428d6e10: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t691;

    // 0x1428d6e19: and r10d, r9d
    *(bytes<0>*)<sym> = t692;

    // 0x1428d6e1c: or r10d, ecx
    *(bytes<0>*)<sym> = t693;

    // 0x1428d6e21: cmp edx, edi
    *(bytes<0>*)<sym> = t694;

    // 0x1428d6e2e: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t695;
    *(uint8_t*)0x7fff001fee46 = t696;
    *(uint8_t*)0x7fff001fee45 = t697;
    *(uint8_t*)0x7fff001fee44 = t698;
    *(uint8_t*)0x7fff001fee43 = t699;
    *(uint8_t*)0x7fff001fee42 = t700;
    *(uint8_t*)0x7fff001fee41 = t701;
    *(uint64_t*)0x7fff001fee40 = v6525;

    // 0x1428d6e31: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t702;
    *(uint8_t*)0x7fff001fee4e = t703;
    *(uint8_t*)0x7fff001fee4d = t704;
    *(uint8_t*)0x7fff001fee4c = t705;
    *(uint8_t*)0x7fff001fee4b = t706;
    *(uint8_t*)0x7fff001fee4a = t707;
    *(uint8_t*)0x7fff001fee49 = t708;
    *(uint64_t*)0x7fff001fee48 = v5950;

    // 0x1428d6e39: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t709;
    *(uint8_t*)0x7fff001fee76 = t710;
    *(uint8_t*)0x7fff001fee75 = t711;
    *(uint8_t*)0x7fff001fee74 = t712;
    *(uint8_t*)0x7fff001fee73 = t713;
    *(uint8_t*)0x7fff001fee72 = t714;
    *(uint8_t*)0x7fff001fee71 = t715;
    *(uint64_t*)0x7fff001fee70 = v6549;

    // 0x1428d6e41: mov qword ptr [rcx + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t716;
    *(uint8_t*)0x7fff001fee8e = t717;
    *(uint8_t*)0x7fff001fee8d = t718;
    *(uint8_t*)0x7fff001fee8c = t719;
    *(uint8_t*)0x7fff001fee8b = t720;
    *(uint8_t*)0x7fff001fee8a = t721;
    *(uint8_t*)0x7fff001fee89 = t722;
    *(uint64_t*)0x7fff001fee88 = v6562;

    // 0x1428d6e4b: add r14d, ebx
    *(bytes<0>*)<sym> = t723;

    // 0x1428d6e4e: neg r14d
    *(bytes<0>*)<sym> = t724;

    // 0x1428d6e53: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = t725;

    // 0x1428d6e5d: and ecx, ebx
    *(bytes<0>*)<sym> = t726;

    // 0x1428d6e5f: or ecx, eax
    *(bytes<0>*)<sym> = t727;

    // 0x1428d6e61: add ecx, r8d
    *(bytes<0>*)<sym> = t728;

    // 0x1428d6e64: add r12d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t688;

    // 0x1428d6e68: add r12d, r10d
    *(bytes<0>*)<sym> = t729;

    // 0x1428d6e6b: sub r12d, ecx
    *(bytes<0>*)<sym> = t730;

    // 0x1428d6ea8: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t731;
    *(uint8_t*)0x7fff001fef2e = t732;
    *(uint8_t*)0x7fff001fef2d = t733;
    *(uint8_t*)0x7fff001fef2c = t734;
    *(uint8_t*)0x7fff001fef2b = t735;
    *(uint8_t*)0x7fff001fef2a = t736;
    *(uint8_t*)0x7fff001fef29 = t737;
    *(uint64_t*)0x7fff001fef28 = v6737;

    // 0x1428d6ee8: mov qword ptr [rsi + 0xf0], r15
    *(uint64_t*)0x7fff001fef30 = v6807;

    // 0x1428d6f28: mov qword ptr [rsi + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t738;
    *(uint8_t*)0x7fff001fef66 = t739;
    *(uint8_t*)0x7fff001fef65 = t740;
    *(uint8_t*)0x7fff001fef64 = t741;
    *(uint8_t*)0x7fff001fef63 = t742;
    *(uint8_t*)0x7fff001fef62 = t743;
    *(uint8_t*)0x7fff001fef61 = t744;
    *(uint64_t*)0x7fff001fef60 = v6871;

    // 0x1428d6f9e: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t745;
    *(uint8_t*)0x7fff001fefb6 = t746;
    *(uint8_t*)0x7fff001fefb5 = t747;
    *(uint8_t*)0x7fff001fefb4 = t748;
    *(uint8_t*)0x7fff001fefb3 = t749;
    *(uint8_t*)0x7fff001fefb2 = t750;
    *(uint8_t*)0x7fff001fefb1 = t751;
    *(uint64_t*)0x7fff001fefb0 = v7048;

    // 0x1428d6ffd: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t752;
    *(uint8_t*)0x7fff001fefde = t753;
    *(uint8_t*)0x7fff001fefdd = t754;
    *(uint8_t*)0x7fff001fefdc = t755;
    *(uint8_t*)0x7fff001fefdb = t756;
    *(uint8_t*)0x7fff001fefda = t757;
    *(uint8_t*)0x7fff001fefd9 = t758;
    *(uint64_t*)0x7fff001fefd8 = v7147;

    // 0x1428d7012: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7168;

    // 0x14001d9f6: push r15
    *(uint8_t*)0x7fff001feff7 = t759;
    *(uint8_t*)0x7fff001feff6 = t760;
    *(uint8_t*)0x7fff001feff5 = t761;
    *(uint8_t*)0x7fff001feff4 = t762;
    *(uint8_t*)0x7fff001feff3 = t763;
    *(uint8_t*)0x7fff001feff2 = t764;
    *(uint8_t*)0x7fff001feff1 = t765;
    *(uint64_t*)0x7fff001feff0 = v7461;

    // 0x14001d9f8: push r14
    *(uint8_t*)0x7fff001fefef = t766;
    *(uint8_t*)0x7fff001fefee = t767;
    *(uint8_t*)0x7fff001fefed = t768;
    *(uint8_t*)0x7fff001fefec = t769;
    *(uint8_t*)0x7fff001fefeb = t770;
    *(uint8_t*)0x7fff001fefea = t771;
    *(uint8_t*)0x7fff001fefe9 = t772;
    *(uint64_t*)0x7fff001fefe8 = v7437;

    // 0x14001d9fa: push r12
    *(uint8_t*)0x7fff001fefe7 = t773;
    *(uint8_t*)0x7fff001fefe6 = t774;
    *(uint8_t*)0x7fff001fefe5 = t775;
    *(uint8_t*)0x7fff001fefe4 = t776;
    *(uint8_t*)0x7fff001fefe3 = t777;
    *(uint8_t*)0x7fff001fefe2 = t778;
    *(uint8_t*)0x7fff001fefe1 = t779;
    *(uint64_t*)0x7fff001fefe0 = v7435;

    // 0x14001d9fc: push rsi
    *(uint8_t*)0x7fff001fefdf = t780;
    *(uint8_t*)0x7fff001fefde = t781;
    *(uint8_t*)0x7fff001fefdd = t782;
    *(uint8_t*)0x7fff001fefdc = t783;
    *(uint8_t*)0x7fff001fefdb = t784;
    *(uint8_t*)0x7fff001fefda = t785;
    *(uint8_t*)0x7fff001fefd9 = t786;
    *(uint64_t*)0x7fff001fefd8 = v7445;

    // 0x14001d9fd: push rdi
    *(uint8_t*)0x7fff001fefd7 = t787;
    *(uint8_t*)0x7fff001fefd6 = t788;
    *(uint8_t*)0x7fff001fefd5 = t789;
    *(uint8_t*)0x7fff001fefd4 = t790;
    *(uint8_t*)0x7fff001fefd3 = t791;
    *(uint8_t*)0x7fff001fefd2 = t792;
    *(uint8_t*)0x7fff001fefd1 = t793;
    *(uint64_t*)0x7fff001fefd0 = v7477;

    // 0x14001d9fe: push rbp
    *(uint8_t*)0x7fff001fefcf = t794;
    *(uint8_t*)0x7fff001fefce = t795;
    *(uint8_t*)0x7fff001fefcd = t796;
    *(uint8_t*)0x7fff001fefcc = t797;
    *(uint8_t*)0x7fff001fefcb = t798;
    *(uint8_t*)0x7fff001fefca = t799;
    *(uint8_t*)0x7fff001fefc9 = t800;
    *(uint64_t*)0x7fff001fefc8 = v7467;

    // 0x14001d9ff: push rbx
    *(uint8_t*)0x7fff001fefc7 = t801;
    *(uint8_t*)0x7fff001fefc6 = t802;
    *(uint8_t*)0x7fff001fefc5 = t803;
    *(uint8_t*)0x7fff001fefc4 = t804;
    *(uint8_t*)0x7fff001fefc3 = t805;
    *(uint8_t*)0x7fff001fefc2 = t806;
    *(uint8_t*)0x7fff001fefc1 = t807;
    *(uint64_t*)0x7fff001fefc0 = v7475;

    // 0x14001da50: test rdx, rdx
    *(bytes<0>*)<sym> = v7481;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v7654;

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
    *(uint8_t*)0x7fff001fee77 = t808;
    *(uint8_t*)0x7fff001fee76 = t809;
    *(uint8_t*)0x7fff001fee75 = t810;
    *(uint8_t*)0x7fff001fee74 = t811;
    *(uint8_t*)0x7fff001fee73 = t812;
    *(uint8_t*)0x7fff001fee72 = t813;
    *(uint8_t*)0x7fff001fee71 = t814;
    *(uint64_t*)0x7fff001fee70 = v7601;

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
    *(uint8_t*)0x7fff001fee8f = t815;
    *(uint8_t*)0x7fff001fee8e = t816;
    *(uint8_t*)0x7fff001fee8d = t817;
    *(uint8_t*)0x7fff001fee8c = t818;
    *(uint8_t*)0x7fff001fee8b = t819;
    *(uint8_t*)0x7fff001fee8a = t820;
    *(uint8_t*)0x7fff001fee89 = t821;
    *(uint64_t*)0x7fff001fee88 = v7703;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t822;
    *(uint8_t*)0x7fff001fee96 = t823;
    *(uint8_t*)0x7fff001fee95 = t824;
    *(uint8_t*)0x7fff001fee94 = t825;
    *(uint8_t*)0x7fff001fee93 = t826;
    *(uint8_t*)0x7fff001fee92 = t827;
    *(uint8_t*)0x7fff001fee91 = t828;
    *(uint64_t*)0x7fff001fee90 = v7706;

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
    *(uint8_t*)0x7fff001feecf = t829;
    *(uint8_t*)0x7fff001feece = t830;
    *(uint8_t*)0x7fff001feecd = t831;
    *(uint8_t*)0x7fff001feecc = t832;
    *(uint8_t*)0x7fff001feecb = t833;
    *(uint8_t*)0x7fff001feeca = t834;
    *(uint8_t*)0x7fff001feec9 = t835;
    *(uint64_t*)0x7fff001feec8 = v7700;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v7681;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v7921;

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
    *(uint64_t*)0x7fff001fee30 = v7935;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7969;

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
    *(uint64_t*)0x7fff001fee28 = v7982;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t836;
    *(uint8_t*)0x7fff001fee26 = t837;
    *(uint8_t*)0x7fff001fee25 = t838;
    *(uint8_t*)0x7fff001fee24 = t839;
    *(uint8_t*)0x7fff001fee23 = t840;
    *(uint8_t*)0x7fff001fee22 = t841;
    *(uint8_t*)0x7fff001fee21 = t842;
    *(uint64_t*)0x7fff001fee20 = v7691;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v8044;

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
    *(uint8_t*)0x7fff001fef2f = t843;
    *(uint8_t*)0x7fff001fef2e = t844;
    *(uint8_t*)0x7fff001fef2d = t845;
    *(uint8_t*)0x7fff001fef2c = t846;
    *(uint8_t*)0x7fff001fef2b = t847;
    *(uint8_t*)0x7fff001fef2a = t848;
    *(uint8_t*)0x7fff001fef29 = t849;
    *(uint64_t*)0x7fff001fef28 = v7455;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v8060;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t850;
    *(uint8_t*)0x7fff001fef3e = t851;
    *(uint8_t*)0x7fff001fef3d = t852;
    *(uint8_t*)0x7fff001fef3c = t853;
    *(uint8_t*)0x7fff001fef3b = t854;
    *(uint8_t*)0x7fff001fef3a = t855;
    *(uint8_t*)0x7fff001fef39 = t856;
    *(uint64_t*)0x7fff001fef38 = v7459;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t857;
    *(uint8_t*)0x7fff001fef46 = t858;
    *(uint8_t*)0x7fff001fef45 = t859;
    *(uint8_t*)0x7fff001fef44 = t860;
    *(uint8_t*)0x7fff001fef43 = t861;
    *(uint8_t*)0x7fff001fef42 = t862;
    *(uint8_t*)0x7fff001fef41 = t863;
    *(uint64_t*)0x7fff001fef40 = v7709;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7463;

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
    *(uint8_t*)0x7fff001fef67 = t864;
    *(uint8_t*)0x7fff001fef66 = t865;
    *(uint8_t*)0x7fff001fef65 = t866;
    *(uint8_t*)0x7fff001fef64 = t867;
    *(uint8_t*)0x7fff001fef63 = t868;
    *(uint8_t*)0x7fff001fef62 = t869;
    *(uint8_t*)0x7fff001fef61 = t870;
    *(uint64_t*)0x7fff001fef60 = v7694;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7469;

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
    *(uint8_t*)0x7fff001fef97 = t871;
    *(uint8_t*)0x7fff001fef96 = t872;
    *(uint8_t*)0x7fff001fef95 = t873;
    *(uint8_t*)0x7fff001fef94 = t874;
    *(uint8_t*)0x7fff001fef93 = t875;
    *(uint8_t*)0x7fff001fef92 = t876;
    *(uint8_t*)0x7fff001fef91 = t877;
    *(uint64_t*)0x7fff001fef90 = v8057;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t878;
    *(uint8_t*)0x7fff001fef9e = t879;
    *(uint8_t*)0x7fff001fef9d = t880;
    *(uint8_t*)0x7fff001fef9c = t881;
    *(uint8_t*)0x7fff001fef9b = t882;
    *(uint8_t*)0x7fff001fef9a = t883;
    *(uint8_t*)0x7fff001fef99 = t884;
    *(uint64_t*)0x7fff001fef98 = v7697;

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
    *(uint8_t*)0x7fff001fefb7 = t885;
    *(uint8_t*)0x7fff001fefb6 = t886;
    *(uint8_t*)0x7fff001fefb5 = t887;
    *(uint8_t*)0x7fff001fefb4 = t888;
    *(uint8_t*)0x7fff001fefb3 = t889;
    *(uint8_t*)0x7fff001fefb2 = t890;
    *(uint8_t*)0x7fff001fefb1 = t891;
    *(uint64_t*)0x7fff001fefb0 = v7481;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140481a08: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8331;

    // 0x1401e1455: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8364;

    // 0x1401e1466: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8385;

    // 0x1428d6261: push rbp
    *(uint8_t*)0x7fff001fee37 = t864;
    *(uint8_t*)0x7fff001fee36 = t865;
    *(uint8_t*)0x7fff001fee35 = t866;
    *(uint8_t*)0x7fff001fee34 = t867;
    *(uint8_t*)0x7fff001fee33 = t868;
    *(uint8_t*)0x7fff001fee32 = t869;
    *(uint8_t*)0x7fff001fee31 = t870;
    *(uint64_t*)0x7fff001fee30 = v7694;

    // 0x1428d627c: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8448;

    // 0x1428d6329: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8631;

    // 0x1428d633d: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v8508;

    // 0x1428d6363: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v8593;

    // 0x1428d6379: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8740;

    // 0x1428d63c3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d63ca: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8844;

    // 0x1428d63eb: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe74592e41889226c;

    // 0x1428d63f4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8889;

    // 0x1428d6404: cmp r9, rax
    *(bytes<0>*)<sym> = 0x142f0a5733e19a1c;

    // 0x1428d640a: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v8921;

    // 0x1428d641a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x142f0a5733e19a1b;

    // 0x1428d6423: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8951;

    // 0x1428d644c: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x51;
    *(uint8_t*)0x7fff001feda6 = 0x33;
    *(uint8_t*)0x7fff001feda5 = 0x8b;
    *(uint8_t*)0x7fff001feda4 = 0x22;
    *(uint8_t*)0x7fff001feda3 = 0xf3;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xe5;
    *(uint64_t*)0x7fff001feda0 = v9001;

    // 0x1428d6458: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v9014;

    // 0x1428d6461: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t892;
    *(uint8_t*)0x7fff001fedde = t893;
    *(uint8_t*)0x7fff001feddd = t894;
    *(uint8_t*)0x7fff001feddc = t895;
    *(uint8_t*)0x7fff001feddb = t896;
    *(uint8_t*)0x7fff001fedda = t897;
    *(uint8_t*)0x7fff001fedd9 = t898;
    *(uint64_t*)0x7fff001fedd8 = v9027;

    // 0x1428d646a: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t899;
    *(uint8_t*)0x7fff001fedd6 = t900;
    *(uint8_t*)0x7fff001fedd5 = t901;
    *(uint8_t*)0x7fff001fedd4 = t902;
    *(uint8_t*)0x7fff001fedd3 = t903;
    *(uint8_t*)0x7fff001fedd2 = t904;
    *(uint8_t*)0x7fff001fedd1 = t905;
    *(uint64_t*)0x7fff001fedd0 = v9040;

    // 0x1428d6486: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t906;
    *(uint8_t*)0x7fff001fedce = t907;
    *(uint8_t*)0x7fff001fedcd = t908;
    *(uint8_t*)0x7fff001fedcc = t909;
    *(uint8_t*)0x7fff001fedcb = t910;
    *(uint8_t*)0x7fff001fedca = t911;
    *(uint8_t*)0x7fff001fedc9 = t912;
    *(uint64_t*)0x7fff001fedc8 = v9057;

    // 0x1428d6492: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = t913;
    *(uint8_t*)0x7fff001fed46 = t914;
    *(uint8_t*)0x7fff001fed45 = t915;
    *(uint8_t*)0x7fff001fed44 = t916;
    *(uint8_t*)0x7fff001fed43 = t917;
    *(uint8_t*)0x7fff001fed42 = t918;
    *(uint8_t*)0x7fff001fed41 = t919;
    *(uint64_t*)0x7fff001fed40 = v9070;

    // 0x1428d64a1: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t920;
    *(uint8_t*)0x7fff001fed3e = t921;
    *(uint8_t*)0x7fff001fed3d = t922;
    *(uint8_t*)0x7fff001fed3c = t923;
    *(uint8_t*)0x7fff001fed3b = t924;
    *(uint8_t*)0x7fff001fed3a = t925;
    *(uint8_t*)0x7fff001fed39 = t926;
    *(uint64_t*)0x7fff001fed38 = v9083;

    // 0x1428d64b9: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9100;

    // 0x1428d6501: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v9183;

    // 0x1428d6512: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x3;
    *(uint8_t*)0x7fff001fed76 = 0x18;
    *(uint8_t*)0x7fff001fed75 = 0x1b;
    *(uint8_t*)0x7fff001fed74 = 0x8;
    *(uint8_t*)0x7fff001fed73 = 0xf1;
    *(uint8_t*)0x7fff001fed72 = 0xe7;
    *(uint8_t*)0x7fff001fed71 = 0xf1;
    *(uint64_t*)0x7fff001fed70 = v9204;

    // 0x1428d651c: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t927;
    *(uint8_t*)0x7fff001fedfe = t928;
    *(uint8_t*)0x7fff001fedfd = t929;
    *(uint8_t*)0x7fff001fedfc = t930;
    *(uint8_t*)0x7fff001fedfb = t931;
    *(uint8_t*)0x7fff001fedfa = t932;
    *(uint8_t*)0x7fff001fedf9 = t933;
    *(uint64_t*)0x7fff001fedf8 = v9223;

    // 0x1428d6523: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t934;
    *(uint8_t*)0x7fff001fedf6 = t935;
    *(uint8_t*)0x7fff001fedf5 = t936;
    *(uint8_t*)0x7fff001fedf4 = t937;
    *(uint8_t*)0x7fff001fedf3 = t938;
    *(uint8_t*)0x7fff001fedf2 = t939;
    *(uint8_t*)0x7fff001fedf1 = t940;
    *(uint64_t*)0x7fff001fedf0 = v9242;

    // 0x1428d6541: cmp r9, r10
    *(bytes<0>*)<sym> = 0x7b44c43b58404d47;

    // 0x1428d6548: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9287;

    // 0x1428d655c: cmp r9, r15
    *(bytes<0>*)<sym> = 0x7b44c43b58404d48;

    // 0x1428d6567: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9319;

    // 0x1428d6597: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v9055;

    // 0x1428d65b4: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v8327;

    // 0x1428d65e2: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v8861;

    // 0x1428d6634: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9566;

    // 0x1428d6743: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9858;

    // 0x1428d681a: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t941;
    *(uint8_t*)0x7fff001fed6e = t942;
    *(uint8_t*)0x7fff001fed6d = t943;
    *(uint8_t*)0x7fff001fed6c = t944;
    *(uint8_t*)0x7fff001fed6b = t945;
    *(uint8_t*)0x7fff001fed6a = t946;
    *(uint8_t*)0x7fff001fed69 = t947;
    *(uint64_t*)0x7fff001fed68 = v10115;

    // 0x1428d686f: cmp r12, rcx
    *(bytes<0>*)<sym> = t948;

    // 0x1428d687c: and r8d, ebx
    *(bytes<0>*)<sym> = t949;

    // 0x1428d687f: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t950;
    *(uint8_t*)0x7fff001fedb6 = t951;
    *(uint8_t*)0x7fff001fedb5 = t952;
    *(uint8_t*)0x7fff001fedb4 = t953;
    *(uint8_t*)0x7fff001fedb3 = t954;
    *(uint8_t*)0x7fff001fedb2 = t955;
    *(uint8_t*)0x7fff001fedb1 = t956;
    *(uint64_t*)0x7fff001fedb0 = v10232;

    // 0x1428d6970: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10515;

    // 0x1428d6990: and ecx, r11d
    *(bytes<0>*)<sym> = t957;

    // 0x1428d6996: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t958;
    *(uint8_t*)0x7fff001fedc6 = t959;
    *(uint8_t*)0x7fff001fedc5 = t960;
    *(uint8_t*)0x7fff001fedc4 = t961;
    *(uint8_t*)0x7fff001fedc3 = t962;
    *(uint8_t*)0x7fff001fedc2 = t963;
    *(uint8_t*)0x7fff001fedc1 = t964;
    *(uint64_t*)0x7fff001fedc0 = v10559;

    // 0x1428d6a1b: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10735;

    // 0x1428d6a32: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10770;

    // 0x1428d6b21: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11037;

    // 0x1428d6b72: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb9ce4f775ad618ac;

    // 0x1428d6baf: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xee;
    *(uint8_t*)0x7fff001fee0e = 0x46;
    *(uint8_t*)0x7fff001fee0d = 0x93;
    *(uint8_t*)0x7fff001fee0c = 0x29;
    *(uint8_t*)0x7fff001fee0b = 0x6e;
    *(uint8_t*)0x7fff001fee0a = 0x77;
    *(uint8_t*)0x7fff001fee09 = 0x53;
    *(uint64_t*)0x7fff001fee08 = v11209;

    // 0x1428d6bf0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t965;
    *(uint8_t*)0x7fff001fee26 = t966;
    *(uint8_t*)0x7fff001fee25 = t967;
    *(uint8_t*)0x7fff001fee24 = t968;
    *(uint8_t*)0x7fff001fee23 = t969;
    *(uint8_t*)0x7fff001fee22 = t970;
    *(uint8_t*)0x7fff001fee21 = t971;
    *(uint64_t*)0x7fff001fee20 = v11303;

    // 0x1428d6c14: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t972;
    *(uint8_t*)0x7fff001fed9e = t973;
    *(uint8_t*)0x7fff001fed9d = t974;
    *(uint8_t*)0x7fff001fed9c = t975;
    *(uint8_t*)0x7fff001fed9b = t976;
    *(uint8_t*)0x7fff001fed9a = t977;
    *(uint8_t*)0x7fff001fed99 = t978;
    *(uint64_t*)0x7fff001fed98 = v11345;

    // 0x1428d6c2c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x29;
    *(uint8_t*)0x7fff001fed8e = 0x49;
    *(uint8_t*)0x7fff001fed8d = 0x70;
    *(uint8_t*)0x7fff001fed8c = 0x58;
    *(uint8_t*)0x7fff001fed8b = 0xd1;
    *(uint8_t*)0x7fff001fed8a = 0xb3;
    *(uint8_t*)0x7fff001fed89 = 0xd0;
    *(uint64_t*)0x7fff001fed88 = v11373;

    // 0x1428d6c40: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x1;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0xff;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0xff;
    *(uint64_t*)0x7fff001fee00 = v11393;

    // 0x1428d6cab: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11301;

    // 0x1428d6d18: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11724;

    // 0x1428d6d1f: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t979;
    *(uint8_t*)0x7fff001fedf6 = t980;
    *(uint8_t*)0x7fff001fedf5 = t981;
    *(uint8_t*)0x7fff001fedf4 = t982;
    *(uint8_t*)0x7fff001fedf3 = t983;
    *(uint8_t*)0x7fff001fedf2 = t984;
    *(uint8_t*)0x7fff001fedf1 = t985;
    *(uint64_t*)0x7fff001fedf0 = v11746;

    // 0x1428d6d6b: or eax, r13d
    *(bytes<0>*)<sym> = t986;

    // 0x1428d6d6e: lea r11d, [r12 + r13]
    *(bytes<0>*)<sym> = t986;

    // 0x1428d6d80: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t987;
    *(uint8_t*)0x7fff001fedfe = t988;
    *(uint8_t*)0x7fff001fedfd = t989;
    *(uint8_t*)0x7fff001fedfc = t990;
    *(uint8_t*)0x7fff001fedfb = t991;
    *(uint8_t*)0x7fff001fedfa = t992;
    *(uint8_t*)0x7fff001fedf9 = t993;
    *(uint64_t*)0x7fff001fedf8 = v11860;

    // 0x1428d6d96: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t994;
    *(uint8_t*)0x7fff001fedce = t995;
    *(uint8_t*)0x7fff001fedcd = t996;
    *(uint8_t*)0x7fff001fedcc = t997;
    *(uint8_t*)0x7fff001fedcb = t998;
    *(uint8_t*)0x7fff001fedca = t999;
    *(uint8_t*)0x7fff001fedc9 = t1000;
    *(uint64_t*)0x7fff001fedc8 = v11891;

    // 0x1428d6da4: and edi, edx
    *(bytes<0>*)<sym> = t1001;

    // 0x1428d6dc0: lea r8d, [r14 + rax]
    *(bytes<0>*)<sym> = t1002;

    // 0x1428d6dc4: or r14d, eax
    *(bytes<0>*)<sym> = t1002;

    // 0x1428d6dca: cmp ebx, edi
    *(bytes<0>*)<sym> = t1003;

    // 0x1428d6dd2: cmp r11d, edi
    *(bytes<0>*)<sym> = t1003;

    // 0x1428d6dd8: add r8d, r9d
    *(bytes<0>*)<sym> = t1004;

    // 0x1428d6dde: and edi, edx
    *(bytes<0>*)<sym> = t1005;

    // 0x1428d6de0: sub r8d, r14d
    *(bytes<0>*)<sym> = t1006;

    // 0x1428d6de3: sub r8d, ebx
    *(bytes<0>*)<sym> = t1007;

    // 0x1428d6de6: and edx, r8d
    *(bytes<0>*)<sym> = t1008;

    // 0x1428d6df4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t1009;
    *(uint8_t*)0x7fff001fedd6 = t1010;
    *(uint8_t*)0x7fff001fedd5 = t1011;
    *(uint8_t*)0x7fff001fedd4 = t1012;
    *(uint8_t*)0x7fff001fedd3 = t1013;
    *(uint8_t*)0x7fff001fedd2 = t1014;
    *(uint8_t*)0x7fff001fedd1 = t1015;
    *(uint64_t*)0x7fff001fedd0 = v12069;

    // 0x1428d6dff: or r8d, ecx
    *(bytes<0>*)<sym> = t1016;

    // 0x1428d6e04: cmp r10d, edi
    *(bytes<0>*)<sym> = t1017;

    // 0x1428d6e0a: add eax, r9d
    *(bytes<0>*)<sym> = t1018;

    // 0x1428d6e10: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t1019;

    // 0x1428d6e19: and r10d, r9d
    *(bytes<0>*)<sym> = t1020;

    // 0x1428d6e1c: or r10d, ecx
    *(bytes<0>*)<sym> = t1021;

    // 0x1428d6e21: cmp edx, edi
    *(bytes<0>*)<sym> = t1022;

    // 0x1428d6e2e: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t1023;
    *(uint8_t*)0x7fff001fee46 = t1024;
    *(uint8_t*)0x7fff001fee45 = t1025;
    *(uint8_t*)0x7fff001fee44 = t1026;
    *(uint8_t*)0x7fff001fee43 = t1027;
    *(uint8_t*)0x7fff001fee42 = t1028;
    *(uint8_t*)0x7fff001fee41 = t1029;
    *(uint64_t*)0x7fff001fee40 = v12179;

    // 0x1428d6e31: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t1030;
    *(uint8_t*)0x7fff001fee4e = t1031;
    *(uint8_t*)0x7fff001fee4d = t1032;
    *(uint8_t*)0x7fff001fee4c = t1033;
    *(uint8_t*)0x7fff001fee4b = t1034;
    *(uint8_t*)0x7fff001fee4a = t1035;
    *(uint8_t*)0x7fff001fee49 = t1036;
    *(uint64_t*)0x7fff001fee48 = v11604;

    // 0x1428d6e39: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t1037;
    *(uint8_t*)0x7fff001fee76 = t1038;
    *(uint8_t*)0x7fff001fee75 = t1039;
    *(uint8_t*)0x7fff001fee74 = t1040;
    *(uint8_t*)0x7fff001fee73 = t1041;
    *(uint8_t*)0x7fff001fee72 = t1042;
    *(uint8_t*)0x7fff001fee71 = t1043;
    *(uint64_t*)0x7fff001fee70 = v12203;

    // 0x1428d6e41: mov qword ptr [rcx + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t1044;
    *(uint8_t*)0x7fff001fee8e = t1045;
    *(uint8_t*)0x7fff001fee8d = t1046;
    *(uint8_t*)0x7fff001fee8c = t1047;
    *(uint8_t*)0x7fff001fee8b = t1048;
    *(uint8_t*)0x7fff001fee8a = t1049;
    *(uint8_t*)0x7fff001fee89 = t1050;
    *(uint64_t*)0x7fff001fee88 = v12216;

    // 0x1428d6e4b: add r14d, ebx
    *(bytes<0>*)<sym> = t1051;

    // 0x1428d6e4e: neg r14d
    *(bytes<0>*)<sym> = t1052;

    // 0x1428d6e53: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = t1053;

    // 0x1428d6e5d: and ecx, ebx
    *(bytes<0>*)<sym> = t1054;

    // 0x1428d6e5f: or ecx, eax
    *(bytes<0>*)<sym> = t1055;

    // 0x1428d6e61: add ecx, r8d
    *(bytes<0>*)<sym> = t1056;

    // 0x1428d6e64: add r12d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t1016;

    // 0x1428d6e68: add r12d, r10d
    *(bytes<0>*)<sym> = t1057;

    // 0x1428d6e6b: sub r12d, ecx
    *(bytes<0>*)<sym> = t1058;

    // 0x1428d6ea8: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t1059;
    *(uint8_t*)0x7fff001fef2e = t1060;
    *(uint8_t*)0x7fff001fef2d = t1061;
    *(uint8_t*)0x7fff001fef2c = t1062;
    *(uint8_t*)0x7fff001fef2b = t1063;
    *(uint8_t*)0x7fff001fef2a = t1064;
    *(uint8_t*)0x7fff001fef29 = t1065;
    *(uint64_t*)0x7fff001fef28 = v12391;

    // 0x1428d6ee8: mov qword ptr [rsi + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12461;

    // 0x1428d6f28: mov qword ptr [rsi + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v12525;

    // 0x1428d6f9e: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1066;
    *(uint8_t*)0x7fff001fefb6 = t1067;
    *(uint8_t*)0x7fff001fefb5 = t1068;
    *(uint8_t*)0x7fff001fefb4 = t1069;
    *(uint8_t*)0x7fff001fefb3 = t1070;
    *(uint8_t*)0x7fff001fefb2 = t1071;
    *(uint8_t*)0x7fff001fefb1 = t1072;
    *(uint64_t*)0x7fff001fefb0 = v12702;

    // 0x1428d6ffd: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1073;
    *(uint8_t*)0x7fff001fefde = t1074;
    *(uint8_t*)0x7fff001fefdd = t1075;
    *(uint8_t*)0x7fff001fefdc = t1076;
    *(uint8_t*)0x7fff001fefdb = t1077;
    *(uint8_t*)0x7fff001fefda = t1078;
    *(uint8_t*)0x7fff001fefd9 = t1079;
    *(uint64_t*)0x7fff001fefd8 = v12801;

    // 0x1428d7012: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v12822;

    // 0x1403f084b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x8;
    *(uint64_t*)0x7fff001fee38 = 0x1403f0850;

    // 0x1403f0858: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x8;
    *(uint64_t*)0x7fff001feff8 = 0x1403f085c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1080;
    *(uint8_t*)0x7fff001feff6 = t1081;
    *(uint8_t*)0x7fff001feff5 = t1082;
    *(uint8_t*)0x7fff001feff4 = t1083;
    *(uint8_t*)0x7fff001feff3 = t1084;
    *(uint8_t*)0x7fff001feff2 = t1085;
    *(uint8_t*)0x7fff001feff1 = t1086;
    *(uint64_t*)0x7fff001feff0 = v13091;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1087;
    *(uint8_t*)0x7fff001fefee = t1088;
    *(uint8_t*)0x7fff001fefed = t1089;
    *(uint8_t*)0x7fff001fefec = t1090;
    *(uint8_t*)0x7fff001fefeb = t1091;
    *(uint8_t*)0x7fff001fefea = t1092;
    *(uint8_t*)0x7fff001fefe9 = t1093;
    *(uint64_t*)0x7fff001fefe8 = v13099;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1094;
    *(uint8_t*)0x7fff001fefe6 = t1095;
    *(uint8_t*)0x7fff001fefe5 = t1096;
    *(uint8_t*)0x7fff001fefe4 = t1097;
    *(uint8_t*)0x7fff001fefe3 = t1098;
    *(uint8_t*)0x7fff001fefe2 = t1099;
    *(uint8_t*)0x7fff001fefe1 = t1100;
    *(uint64_t*)0x7fff001fefe0 = v13131;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1101;
    *(uint8_t*)0x7fff001fefde = t1102;
    *(uint8_t*)0x7fff001fefdd = t1103;
    *(uint8_t*)0x7fff001fefdc = t1104;
    *(uint8_t*)0x7fff001fefdb = t1105;
    *(uint8_t*)0x7fff001fefda = t1106;
    *(uint8_t*)0x7fff001fefd9 = t1107;
    *(uint64_t*)0x7fff001fefd8 = v13129;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1108;
    *(uint8_t*)0x0 = t1108;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1109;
    *(uint8_t*)0x0 = t1109;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1110;
    *(uint8_t*)0x0 = t1110;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1111;
    *(uint8_t*)0x0 = t1111;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1112;
    *(uint8_t*)0x0 = t1112;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1113;
    *(uint8_t*)0x0 = t1113;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1114;
    *(uint8_t*)0x0 = t1114;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1115;
    *(uint8_t*)0x0 = t1115;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1116;
    *(uint8_t*)0x0 = t1116;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1117;
    *(uint8_t*)0x0 = t1117;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1118;
    *(uint8_t*)0x0 = t1118;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1119;
    *(uint8_t*)0x0 = t1119;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1120;
    *(uint8_t*)0x0 = t1120;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1121;
    *(uint8_t*)0x0 = t1121;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1122;
    *(uint8_t*)0x0 = t1122;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1123;
    *(uint8_t*)0x0 = t1123;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1124;
    *(uint8_t*)0x0 = t1124;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1125;
    *(uint8_t*)0x0 = t1125;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1126;
    *(uint8_t*)0x0 = t1126;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1127;
    *(uint8_t*)0x0 = t1127;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1128;
    *(uint8_t*)0x0 = t1128;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1129;
    *(uint8_t*)0x0 = t1129;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1130;
    *(uint8_t*)0x0 = t1130;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1131;
    *(uint8_t*)0x0 = t1131;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1132;
    *(uint8_t*)0x0 = t1132;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1133;
    *(uint8_t*)0x0 = t1133;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1134;
    *(uint8_t*)0x0 = t1134;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1137;
    *(uint8_t*)0x0 = t1137;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1138;
    *(uint8_t*)0x0 = t1138;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1139;
    *(uint8_t*)0x0 = t1139;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1140;
    *(uint8_t*)0x0 = t1140;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1141;
    *(uint8_t*)0x0 = t1141;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1142;
    *(uint8_t*)0x0 = t1142;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1143;
    *(uint8_t*)0x0 = t1143;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1144;
    *(uint8_t*)0x0 = t1144;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1145;
    *(uint8_t*)0x0 = t1145;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1146;
    *(uint8_t*)0x0 = t1146;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1148;
    *(uint8_t*)0x0 = t1148;
```
