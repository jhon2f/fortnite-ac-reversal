# Devirtualized pseudocode — chain driver_14048b3fd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048b3fd` |
| seed | `0x449f9a04ba6ca924` |
| insns_emulated | `4000` |
| expected_insns | `961` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140773bcd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3609 |
| raw mem_writes | 3877 |
| stmts after lifting | 7486 |
| constant-only writes before fold | 4863 |
| constant-only writes after fold  | 4863 |
| byte-stores coalesced | 423 |
| stmts killed by DCE | 4085 |
| CSE duplicate RHS avoided | 32 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0xd8b53b1dea94e115
   rcx = 0x307d20d8d309243f
   rdx = 0x4568341874e36ec3
   r12 = 0x7fff001fee40
   r13 = 0x140003dc3
   rsp = 0x7fff001fed68
   rip = 0x140773bd0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v2984 - v2894)
    t3 = (v3000 + v2992)
    t4 = (v2852 + v2894)
    t5 = (v3023 + v2934)
    t6 = (v4052 ^ v4048)
    t7 = (v4054 * v4048)
    t8 = (v4065 >> 0x3c)
    t9 = (v4074 >> 0x20)
   t10 = (v4076 >> (zext<64>(extract<7:0>(v4067)) & 0x3f))
   t11 = (v4083 ^ v4061)
   t12 = (v4100 * v4048)
   t13 = (v4113 ^ v4111)
   t14 = (v4115 * v4111)
   t15 = (v4126 >> 0x3c)
   t16 = (v4135 >> 0x20)
   t17 = (v4137 >> (zext<64>(extract<7:0>(v4128)) & 0x3f))
   t18 = (v4153 ^ v4151)
   t19 = (v4155 * v4151)
   t20 = (v4166 >> 0x3c)
   t21 = (v4175 >> 0x20)
   t22 = (v4177 >> (zext<64>(extract<7:0>(v4168)) & 0x3f))
   t23 = (v4144 ^ v4122)
   t24 = (v4191 * v4111)
   t25 = (v4184 ^ v4162)
   t26 = (v4202 * v4151)
   t27 = (v4209 ^ v4107)
   t28 = (v4220 ^ v4213)
   t29 = (v4231 ^ v4229)
   t30 = (v4233 * v4229)
   t31 = (v4244 >> 0x3c)
   t32 = (v4253 >> 0x20)
   t33 = (v4255 >> (zext<64>(extract<7:0>(v4246)) & 0x3f))
   t34 = (v4262 ^ v4240)
   t35 = (v4269 * v4229)
   t36 = (v4276 ^ v4107)
   t37 = (v4287 ^ v4280)
   t38 = (v4198 ^ v4107)
   t39 = (v4339 + v4321)
   t40 = (v4289 | v4222)
   t41 = concat(0x0, ((v4361 == 1) ? 0x1 : 0x0))
   t42 = (v4367 ^ v4365)
   t43 = (v4369 * v4365)
   t44 = (v4380 >> 0x3c)
   t45 = (v4389 >> 0x20)
   t46 = (v4391 >> (zext<64>(extract<7:0>(v4382)) & 0x3f))
   t47 = (v4398 ^ v4376)
   t48 = (v4405 * v4365)
   t49 = (v4412 ^ v4107)
   t50 = concat(0x0, ((v4431 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v4437)
   t52 = (v4462 ^ v4458)
   t53 = (v4464 * v4458)
   t54 = (v4475 >> 0x3c)
   t55 = (v4484 >> 0x20)
   t56 = (v4486 >> (zext<64>(extract<7:0>(v4477)) & 0x3f))
   t57 = (v4493 ^ v4471)
   t58 = (v4509 ^ v4507)
   t59 = (v4511 * v4507)
   t60 = (v4522 >> 0x3c)
   t61 = (v4531 >> 0x20)
   t62 = (v4533 >> (zext<64>(extract<7:0>(v4524)) & 0x3f))
   t63 = (v4500 * v4458)
   t64 = (v4540 ^ v4518)
   t65 = (v4551 * v4507)
   t66 = (v4558 ^ v4547)
   t67 = (v4571 ^ v4569)
   t68 = (v4573 * v4569)
   t69 = (v4584 >> 0x3c)
   t70 = (v4593 >> 0x20)
   t71 = (v4595 >> (zext<64>(extract<7:0>(v4586)) & 0x3f))
   t72 = (v4609 ^ v4562)
   t73 = (v4602 ^ v4580)
   t74 = (v4618 * v4569)
   t75 = (v4625 ^ v4547)
   t76 = (v4636 ^ v4629)
   t77 = (v4638 | v4611)
   t78 = (v4654 ^ v4652)
   t79 = (v4658 * v4652)
   t80 = (v4669 >> 0x3c)
   t81 = (v4678 >> 0x20)
   t82 = (v4680 >> (zext<64>(extract<7:0>(v4671)) & 0x3f))
   t83 = (v4687 ^ v4665)
   t84 = (v4694 * v4652)
   t85 = (v4701 ^ v4547)
   t86 = (v4712 ^ v4705)
   t87 = (v4341 * v4445)
   t88 = (v4738 - v4721)
   t89 = (v4714 | v4645)
   t90 = concat(0x0, ((v4777 == 1) ? 0x1 : 0x0))
   t91 = (v4789 ^ v4787)
   t92 = (v4791 * v4787)
   t93 = (v4802 >> 0x3c)
   t94 = (v4811 >> 0x20)
   t95 = (v4813 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
   t96 = zext<?>(v4827)
   t97 = (v4820 ^ v4798)
   t98 = (v4846 * v4787)
   t99 = (v4853 ^ v4547)
  t100 = (v4761 + v4721)
  t101 = (v4883 - v4875)
  t102 = (v4893 + v4885)
  t103 = (v4895 * v4828)
  t104 = (v4903 + v4875)
  t105 = (v5191 - v4915)
  t106 = (v5595 - v4915)
  t107 = (v5639 + v5631)
  t108 = (v5812 - v5804)
  t109 = (v6037 ^ v6033)
  t110 = (v6039 * v6033)
  t111 = (v6050 >> 0x3c)
  t112 = (v6059 >> 0x20)
  t113 = (v6061 >> (zext<64>(extract<7:0>(v6052)) & 0x3f))
  t114 = (v6068 ^ v6046)
  t115 = (v6084 ^ v6082)
  t116 = (v6086 * v6082)
  t117 = (v6097 >> 0x3c)
  t118 = (v6106 >> 0x20)
  t119 = (v6108 >> (zext<64>(extract<7:0>(v6099)) & 0x3f))
  t120 = (v6075 * v6033)
  t121 = (v6115 ^ v6093)
  t122 = (v6126 * v6082)
  t123 = (v6133 ^ v6122)
  t124 = (v6146 ^ v6144)
  t125 = (v6148 * v6144)
  t126 = (v6159 >> 0x3c)
  t127 = (v6168 >> 0x20)
  t128 = (v6170 >> (zext<64>(extract<7:0>(v6161)) & 0x3f))
  t129 = (v6184 ^ v6137)
  t130 = (v6177 ^ v6155)
  t131 = (v6193 * v6144)
  t132 = (v6200 ^ v6122)
  t133 = (v6211 ^ v6204)
  t134 = (v6213 | v6186)
  t135 = (v6035 ^ v6227)
  t136 = (v6229 * v6227)
  t137 = (v6240 >> 0x3c)
  t138 = (v6249 >> 0x20)
  t139 = (v6251 >> (zext<64>(extract<7:0>(v6242)) & 0x3f))
  t140 = (v6258 ^ v6236)
  t141 = (v6265 * v6227)
  t142 = (v6272 ^ v6122)
  t143 = (v6283 ^ v6276)
  t144 = (v6285 | v6220)
  t145 = concat(extract<63:8>(v6220), ((v6297 == 0) ? 0x1 : 0x0))
  t146 = (v6389 - v4915)
  t147 = (v6423 + v6415)
  t148 = (v5804 + v2822)
  t149 = (v6449 + v6441)
  t150 = (v6513 - v4321)
  t151 = (v6523 + v6515)
  t152 = (v6535 * v4438)
  t153 = (v6541 + v6537)
  t154 = (v6537 - v6553)
  t155 = (v6576 + v6568)
  t156 = (v6578 * v6586)
  t157 = (v6568 - v6588)
  t158 = (v6600 + v6592)
  t159 = (v6625 | v6586)
  t160 = (v6533 * v6586)
  t161 = (v6586 | v6551)
  t162 = (v6654 * v6505)
  t163 = (v6696 - v6661)
  t164 = concat(extract<63:8>(v6712), 0x0)
  t165 = concat(0x0, ((v4777 == 0) ? 0x1 : 0x0))
  t166 = concat(0x0, (((v4777 == 0) ? 0x1 : 0x0) & 0x14))
  t167 = zext<?>(v6790)
  t168 = (v6802 * v6793)
  t169 = (v6837 * v6793)
  t170 = (v6877 - v6870)
  t171 = (v6887 + v6879)
  t172 = (v6889 * v6793)
  t173 = (v6899 + v6907)
  t174 = (v6948 * v6937)
  t175 = (v6956 + v6946)
  t176 = (v6988 - v6981)
  t177 = (v6998 + v6990)
  t178 = (v7000 * v6793)
  t179 = (v7014 + v7008)
  t180 = (v7041 + v7043)
  t181 = (v7045 + v7047)
  t182 = (v7051 - v7049)
  t183 = (v7061 - v7049)
  t184 = (v7063 + v7073)
  t185 = (v7100 + v7092)
  t186 = (v6382 - v7045)
  t187 = (v7140 + v7132)
  t188 = (v7041 + v7047)
  t189 = (v7150 + v7043)
  t190 = (v7182 + v7174)
  t191 = (v7423 * v4438)
  t192 = (v7437 + v7429)
  t193 = (v7459 + v7451)
  t194 = (v7481 + v7473)
  t195 = (v7425 + v7249)
  t196 = (v7495 + v6553)
  t197 = (v7503 + v6588)
  t198 = (v7551 + v7543)
  t199 = (v7553 + v6465)
  t200 = zext<?>(v7781)
  t201 = (v7786 * v7784)
  t202 = (v7792 >> 0x20)
  t203 = (v7801 >> 0x3c)
  t204 = (v7794 >> (zext<64>(extract<7:0>(v7803)) & 0x3f))
  t205 = (v8744 - v8742)
  t206 = (v8754 - v8680)
  t207 = (v8764 + v8756)
  t208 = (v8680 + v8742)
  t209 = (v8920 - v8742)
  t210 = (v8932 + v8922)
  t211 = (v8932 + v8746)
  t212 = (v9320 - v9314)
  t213 = (v8907 + v9336)
  t214 = (v9338 + v9314)
  t215 = (v9396 + v8922)
  t216 = (v9396 + v8746)
  t217 = (v9421 - v9417)
  t218 = (v9387 + v9336)
  t219 = (v9437 + v9417)
  t220 = (v8922 + v9489)
  t221 = (v9489 + v8746)
  t222 = (v9505 - v9513)
  t223 = (v9480 + v9336)
  t224 = (v9527 + v9513)
  t225 = (v9525 - v8918)
  t226 = (v9561 + v9568)
  t227 = (v9584 + v9576)
  t228 = (v10233 + v9568)
  t229 = (v10248 + v10240)
  t230 = (v10274 - v10258)
  t231 = (v10258 + v8918)
  t232 = (v10266 - v10305)
  t233 = (v10305 + v8918)
  t234 = (v12710 - v12703)
  t235 = (v12720 + v12712)
  t236 = (v12829 + v12823)
  t237 = (v12856 + v9046)
  t238 = (v13072 - v13051)
  t239 = (v13015 + v13074)
  t240 = zext<?>(v13243)
  t241 = zext<?>(v13246)
  t242 = zext<?>(v13254)
  t243 = zext<?>(v13257)
  t244 = (v13265 >> 0x18)
  t245 = zext<?>(v13274)
  t246 = zext<?>(v13277)
  t247 = concat(0x0, (((~(v13303) & ~(v13307)) == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v13328)
  t249 = zext<?>(v13337)
  t250 = zext<?>(v13346)
  t251 = (v13338 << 0x18)
  t252 = (v13258 | v13354)
  t253 = (v13070 >> 0x30)
  t254 = zext<?>(v13382)
  t255 = concat(0x0, (((~(v13400) & ~(v13404)) == 1) ? 0x1 : 0x0))
  t256 = concat(0x0, ((v13474 == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v13478)
  t258 = zext<?>(v13486)
  t259 = zext<?>(v13494)
  t260 = (v13503 & v13361)
  t261 = (v13495 << 0x30)
  t262 = (v13505 + v13512)
  t263 = (v13519 + v13539)
  t264 = (v14681 - v14709)
  t265 = (v14756 + v14746)
  t266 = (v14763 - v14739)
  t267 = (v14779 + v14771)
  t268 = (v14802 - v14789)
  t269 = (v14818 + v14810)
  t270 = (v14739 + v14709)
  t271 = (v14357 - v14832)
  t272 = (v14851 - v14789)
  t273 = (v14859 - v14828)
  t274 = (v14875 + v14867)
  t275 = (v14832 + v14789)
  t276 = (v14885 + v14828)
  t277 = (v14915 + v14746)
  t278 = (v14922 - v14932)
  t279 = (v14947 + v14939)
  t280 = (v14957 + v14932)
  t281 = (v14971 - v14961)
  t282 = (v14986 + v14978)
  t283 = (v15004 - v14961)
  t284 = (v15011 - v14998)
  t285 = (v15027 + v15019)
  t286 = (v14961 + v14709)
  t287 = (v15037 + v14998)
  t288 = (v17930 - v17923)
  t289 = (v17940 + v17932)
  t290 = (v17942 - v17999)
  t291 = (v18074 - v18101)
  t292 = (v19044 + v19035)
  t293 = (v19068 + v19060)
  t294 = (v20595 ^ v20593)
  t295 = (v20599 * v20593)
  t296 = (v20610 >> 0x3c)
  t297 = (v20619 >> 0x20)
  t298 = (v20621 >> (zext<64>(extract<7:0>(v20612)) & 0x3f))
  t299 = (v20628 ^ v20606)
  t300 = (v20646 ^ v20644)
  t301 = (v20648 * v20644)
  t302 = (v20659 >> 0x3c)
  t303 = (v20668 >> 0x20)
  t304 = (v20670 >> (zext<64>(extract<7:0>(v20661)) & 0x3f))
  t305 = (v20642 * v20593)
  t306 = (v20677 ^ v20655)
  t307 = (v20688 * v20644)
  t308 = (v20684 ^ v20695)
  t309 = (v20721 ^ v20719)
  t310 = (v20723 * v20719)
  t311 = (v20734 >> 0x3c)
  t312 = (v20743 >> 0x20)
  t313 = (v20745 >> (zext<64>(extract<7:0>(v20736)) & 0x3f))
  t314 = (v20759 + v20706)
  t315 = (v20752 ^ v20730)
  t316 = (v20769 * v20719)
  t317 = (v20776 ^ v20695)
  t318 = (v20787 ^ v20780)
  t319 = (v20822 ^ v20809)
  t320 = (v20824 * v20809)
  t321 = (v20835 >> 0x3c)
  t322 = (v20844 >> 0x20)
  t323 = (v20846 >> (zext<64>(extract<7:0>(v20837)) & 0x3f))
  t324 = (v20853 ^ v20831)
  t325 = (v20860 * v20809)
  t326 = (v20867 ^ v20695)
  t327 = (v20878 ^ v20871)
  t328 = (v20880 | v20796)
  t329 = concat(0x0, ((v20910 == 1) ? 0x1 : 0x0))
  t330 = (v20916 ^ v20914)
  t331 = (v20918 * v20914)
  t332 = (v20929 >> 0x3c)
  t333 = (v20938 >> 0x20)
  t334 = (v20940 >> (zext<64>(extract<7:0>(v20931)) & 0x3f))
  t335 = (v20947 ^ v20925)
  t336 = (v20956 * v20914)
  t337 = (v20963 ^ v20695)
  t338 = (v20974 ^ v20967)
  t339 = concat(0x0, ((v20981 == 1) ? 0x1 : 0x0))
  t340 = zext<?>(v20998)
  t341 = (v20761 * v20999)
  t342 = (v21186 - v21017)
  t343 = (v21200 + v21017)
  t344 = (v21533 - v21277)
  t345 = (v21634 - v21277)
  t346 = (v21636 - v21547)
  t347 = (v21698 + v21644)
  t348 = (v22098 - v21277)
  t349 = (v22100 - v21652)
  t350 = (v22128 + v22120)
  t351 = (v22187 ^ v22185)
  t352 = (v22189 * v22185)
  t353 = (v22200 >> 0x3c)
  t354 = (v22209 >> 0x20)
  t355 = (v22211 >> (zext<64>(extract<7:0>(v22202)) & 0x3f))
  t356 = (v22218 ^ v22196)
  t357 = (v22234 ^ v22232)
  t358 = (v22236 * v22232)
  t359 = (v22247 >> 0x3c)
  t360 = (v22256 >> 0x20)
  t361 = (v22258 >> (zext<64>(extract<7:0>(v22249)) & 0x3f))
  t362 = (v22225 * v22185)
  t363 = (v22265 ^ v22243)
  t364 = (v22276 * v22232)
  t365 = (v22272 ^ v22283)
  t366 = (v22296 ^ v22294)
  t367 = (v22298 * v22294)
  t368 = (v22309 >> 0x3c)
  t369 = (v22318 >> 0x20)
  t370 = (v22320 >> (zext<64>(extract<7:0>(v22311)) & 0x3f))
  t371 = (v22334 ^ v22287)
  t372 = (v22327 ^ v22305)
  t373 = (v22343 * v22294)
  t374 = (v22350 ^ v22283)
  t375 = (v22361 ^ v22354)
  t376 = (v22363 | v22336)
  t377 = (v22379 ^ v22377)
  t378 = (v22381 * v22377)
  t379 = (v22392 >> 0x3c)
  t380 = (v22401 >> 0x20)
  t381 = (v22403 >> (zext<64>(extract<7:0>(v22394)) & 0x3f))
  t382 = (v22410 ^ v22388)
  t383 = (v22417 * v22377)
  t384 = (v22424 ^ v22283)
  t385 = (v22435 ^ v22428)
  t386 = (v22479 + v22108)
  t387 = (v22499 - v22491)
  t388 = (v22437 | v22370)
  t389 = concat(0x0, ((v22525 == 1) ? 0x1 : 0x0))
  t390 = (v22183 ^ v22529)
  t391 = (v22531 * v22529)
  t392 = (v22542 >> 0x3c)
  t393 = (v22551 >> 0x20)
  t394 = (v22553 >> (zext<64>(extract<7:0>(v22544)) & 0x3f))
  t395 = (v22560 ^ v22538)
  t396 = (v22567 * v22529)
  t397 = (v22574 ^ v22283)
  t398 = (v22585 - v22481)
  t399 = (v22587 - v22110)
  t400 = (v22611 - v22509)
  t401 = (v22627 + v22619)
  t402 = (v22491 + v22639)
  t403 = (v22652 + v22509)
  t404 = (v22668 + v22660)
  t405 = zext<?>(v22678)
  t406 = (v22629 * v22679)
  t407 = (v22670 + v22686)
  t408 = zext<?>(v22783)
  t409 = (v22791 * v22784)
  t410 = (v22799 * v22797)
  t411 = extract<127:64>((zext<?>(v22799) * 0x1efae21ed82826cc))
  t412 = (v22802 + v22793)
  t413 = (v22801 + v22814)
  t414 = ((v22824 + v22806) + zext<?>(v22818))
  t415 = (v22934 * v22784)
  t416 = (v22942 * v22940)
  t417 = extract<127:64>((zext<?>(v22942) * 0x579f6d09f6741b12))
  t418 = (v22945 + v22936)
  t419 = (v22944 + v22957)
  t420 = ((v22967 + v22949) + zext<?>(v22961))
  t421 = (v23008 | v20789)
  t422 = (v23010 | v20880)
  t423 = concat(0x0, ((v23030 == 0) ? 0x1 : 0x0))
  t424 = concat(0x0, (0x1 | ((v23030 == 0) ? 0x1 : 0x0)))
  t425 = zext<?>(v23066)
  t426 = zext<?>(v23069)
  t427 = (v23114 | v23105)
  t428 = (v23185 * v23121)
  t429 = (v23193 + v23177)
  t430 = (v23226 * v23234)
  t431 = (v23242 - v23236)
  t432 = (v23254 + v23246)
  t433 = (v23266 + v20597)
  t434 = (v23270 - v23236)
  t435 = (v23284 - v23280)
  t436 = (v23300 + v23292)
  t437 = (v23236 + v23312)
  t438 = (v23316 + v23280)
  t439 = (v23332 + v23324)
  t440 = (v23121 | v23171)
  t441 = (v23302 * v23342)
  t442 = (v23334 + v23349)
  t443 = (v23380 * v23234)
  t444 = (v23394 - v23388)
  t445 = (v23406 + v23398)
  t446 = (v23424 + v19802)
  t447 = (v23428 - v23388)
  t448 = (v23436 - v23416)
  t449 = (v23452 + v23444)
  t450 = (v23454 * v23342)
  t451 = (v23388 + v23468)
  t452 = (v23472 + v23416)
  t453 = (v23488 + v23480)
  t454 = (v23490 + v23462)
  t455 = (v23506 * v22784)
  t456 = (v23514 * v23512)
  t457 = extract<127:64>((zext<?>(v23514) * 0x691ffeec1fdc0fda))
  t458 = (v23517 + v23508)
  t459 = (v23516 + v23529)
  t460 = ((v23539 + v23521) + zext<?>(v23533))
  t461 = (v23617 + v20699)
  t462 = (v23625 * v23234)
  t463 = (v23656 - v23652)
  t464 = (v23666 + v23658)
  t465 = (v23652 + v23676)
  t466 = (v23688 - v23680)
  t467 = (v23644 + v23690)
  t468 = (v22855 - v23680)
  t469 = (v23712 - v23708)
  t470 = (v23728 + v23720)
  t471 = (v23744 - v23680)
  t472 = (v23754 + v23746)
  t473 = (v23756 - v23708)
  t474 = (v23782 + v23780)
  t475 = (v23676 + v23708)
  t476 = (v23658 - v23792)
  t477 = (v23830 + v23822)
  t478 = (v23746 + v22578)
  t479 = (v23840 - v23708)
  t480 = (v23870 - v23850)
  t481 = (v23886 + v23878)
  t482 = (v23708 + v23680)
  t483 = (v23912 + v23850)
  t484 = (v23928 + v23920)
  t485 = (v23888 * v23938)
  t486 = (v23930 + v23940)
  t487 = extract<63:56>(v2048)
  t488 = extract<55:48>(v2048)
  t489 = extract<47:40>(v2048)
  t490 = extract<39:32>(v2048)
  t491 = extract<31:24>(v2048)
  t492 = extract<23:16>(v2048)
  t493 = extract<15:8>(v2048)
  t494 = extract<63:56>(v2050)
  t495 = extract<55:48>(v2050)
  t496 = extract<47:40>(v2050)
  t497 = extract<39:32>(v2050)
  t498 = extract<31:24>(v2050)
  t499 = extract<23:16>(v2050)
  t500 = extract<15:8>(v2050)
  t501 = extract<63:56>(v2054)
  t502 = extract<55:48>(v2054)
  t503 = extract<47:40>(v2054)
  t504 = extract<39:32>(v2054)
  t505 = extract<31:24>(v2054)
  t506 = extract<23:16>(v2054)
  t507 = extract<15:8>(v2054)
  t508 = extract<63:56>(v2058)
  t509 = extract<55:48>(v2058)
  t510 = extract<47:40>(v2058)
  t511 = extract<39:32>(v2058)
  t512 = extract<31:24>(v2058)
  t513 = extract<23:16>(v2058)
  t514 = extract<15:8>(v2058)
  t515 = extract<63:56>(v2056)
  t516 = extract<55:48>(v2056)
  t517 = extract<47:40>(v2056)
  t518 = extract<39:32>(v2056)
  t519 = extract<31:24>(v2056)
  t520 = extract<23:16>(v2056)
  t521 = extract<15:8>(v2056)
  t522 = extract<63:56>(v2051)
  t523 = extract<55:48>(v2051)
  t524 = extract<47:40>(v2051)
  t525 = extract<39:32>(v2051)
  t526 = extract<31:24>(v2051)
  t527 = extract<23:16>(v2051)
  t528 = extract<15:8>(v2051)
  t529 = extract<63:56>(v2053)
  t530 = extract<55:48>(v2053)
  t531 = extract<47:40>(v2053)
  t532 = extract<39:32>(v2053)
  t533 = extract<31:24>(v2053)
  t534 = extract<23:16>(v2053)
  t535 = extract<15:8>(v2053)
  t536 = extract<63:56>(v2055)
  t537 = extract<55:48>(v2055)
  t538 = extract<47:40>(v2055)
  t539 = extract<39:32>(v2055)
  t540 = extract<31:24>(v2055)
  t541 = extract<23:16>(v2055)
  t542 = extract<15:8>(v2055)
  t543 = extract<63:56>(v2057)
  t544 = extract<55:48>(v2057)
  t545 = extract<47:40>(v2057)
  t546 = extract<39:32>(v2057)
  t547 = extract<31:24>(v2057)
  t548 = extract<23:16>(v2057)
  t549 = extract<15:8>(v2057)
  t550 = extract<63:56>(v2403)
  t551 = extract<55:48>(v2403)
  t552 = extract<47:40>(v2403)
  t553 = extract<39:32>(v2403)
  t554 = extract<31:24>(v2403)
  t555 = extract<23:16>(v2403)
  t556 = extract<15:8>(v2403)
  t557 = extract<63:56>(v2059)
  t558 = extract<55:48>(v2059)
  t559 = extract<47:40>(v2059)
  t560 = extract<39:32>(v2059)
  t561 = extract<31:24>(v2059)
  t562 = extract<23:16>(v2059)
  t563 = extract<15:8>(v2059)
  t564 = extract<63:56>(v2049)
  t565 = extract<55:48>(v2049)
  t566 = extract<47:40>(v2049)
  t567 = extract<39:32>(v2049)
  t568 = extract<31:24>(v2049)
  t569 = extract<23:16>(v2049)
  t570 = extract<15:8>(v2049)
  t571 = extract<63:56>(v2835)
  t572 = extract<55:48>(v2835)
  t573 = extract<47:40>(v2835)
  t574 = extract<39:32>(v2835)
  t575 = extract<31:24>(v2835)
  t576 = extract<23:16>(v2835)
  t577 = extract<15:8>(v2835)
  t578 = extract<63:56>(v2894)
  t579 = extract<55:48>(v2894)
  t580 = extract<47:40>(v2894)
  t581 = extract<39:32>(v2894)
  t582 = extract<31:24>(v2894)
  t583 = extract<23:16>(v2894)
  t584 = extract<15:8>(v2894)
  t585 = extract<63:56>(v3010)
  t586 = extract<55:48>(v3010)
  t587 = extract<47:40>(v3010)
  t588 = extract<39:32>(v3010)
  t589 = extract<31:24>(v3010)
  t590 = extract<23:16>(v3010)
  t591 = extract<15:8>(v3010)
  t592 = extract<63:56>(v3039)
  t593 = extract<55:48>(v3039)
  t594 = extract<47:40>(v3039)
  t595 = extract<39:32>(v3039)
  t596 = extract<31:24>(v3039)
  t597 = extract<23:16>(v3039)
  t598 = extract<15:8>(v3039)
  t599 = extract<63:56>(v3064)
  t600 = extract<55:48>(v3064)
  t601 = extract<47:40>(v3064)
  t602 = extract<39:32>(v3064)
  t603 = extract<31:24>(v3064)
  t604 = extract<23:16>(v3064)
  t605 = extract<15:8>(v3064)
  t606 = extract<63:56>(v3105)
  t607 = extract<55:48>(v3105)
  t608 = extract<47:40>(v3105)
  t609 = extract<39:32>(v3105)
  t610 = extract<31:24>(v3105)
  t611 = extract<23:16>(v3105)
  t612 = extract<15:8>(v3105)
  t613 = extract<63:56>(v3120)
  t614 = extract<55:48>(v3120)
  t615 = extract<47:40>(v3120)
  t616 = extract<39:32>(v3120)
  t617 = extract<31:24>(v3120)
  t618 = extract<23:16>(v3120)
  t619 = extract<15:8>(v3120)
  t620 = extract<63:56>(v3133)
  t621 = extract<55:48>(v3133)
  t622 = extract<47:40>(v3133)
  t623 = extract<39:32>(v3133)
  t624 = extract<31:24>(v3133)
  t625 = extract<23:16>(v3133)
  t626 = extract<15:8>(v3133)
  t627 = extract<63:56>(v4321)
  t628 = extract<55:48>(v4321)
  t629 = extract<47:40>(v4321)
  t630 = extract<39:32>(v4321)
  t631 = extract<31:24>(v4321)
  t632 = extract<23:16>(v4321)
  t633 = extract<15:8>(v4321)
  t634 = (v4416 - v4423)
  t635 = (extract<31:0>(v4435) & extract<31:0>(v4363))
  t636 = extract<63:56>(v4438)
  t637 = extract<55:48>(v4438)
  t638 = extract<47:40>(v4438)
  t639 = extract<39:32>(v4438)
  t640 = extract<31:24>(v4437)
  t641 = extract<23:16>(v4437)
  t642 = extract<15:8>(v4437)
  t643 = ((v4777 == 0) ? 0x1 : 0x0)
  t644 = (extract<31:0>(v4781) & 0x1)
  t645 = extract<63:56>(v4828)
  t646 = extract<55:48>(v4828)
  t647 = extract<47:40>(v4828)
  t648 = extract<39:32>(v4828)
  t649 = extract<31:24>(v4827)
  t650 = extract<23:16>(v4827)
  t651 = extract<15:8>(v4827)
  t652 = extract<63:56>(v4857)
  t653 = extract<55:48>(v4857)
  t654 = extract<47:40>(v4857)
  t655 = extract<39:32>(v4857)
  t656 = extract<31:24>(v4857)
  t657 = extract<23:16>(v4857)
  t658 = extract<15:8>(v4857)
  t659 = extract<63:56>(v4915)
  t660 = extract<55:48>(v4915)
  t661 = extract<47:40>(v4915)
  t662 = extract<39:32>(v4915)
  t663 = extract<31:24>(v4915)
  t664 = extract<23:16>(v4915)
  t665 = extract<15:8>(v4915)
  t666 = extract<63:56>(v6465)
  t667 = extract<55:48>(v6465)
  t668 = extract<47:40>(v6465)
  t669 = extract<39:32>(v6465)
  t670 = extract<31:24>(v6465)
  t671 = extract<23:16>(v6465)
  t672 = extract<15:8>(v6465)
  t673 = extract<63:56>(v6553)
  t674 = extract<55:48>(v6553)
  t675 = extract<47:40>(v6553)
  t676 = extract<39:32>(v6553)
  t677 = extract<31:24>(v6553)
  t678 = extract<23:16>(v6553)
  t679 = extract<15:8>(v6553)
  t680 = extract<63:56>(v6639)
  t681 = extract<55:48>(v6639)
  t682 = extract<47:40>(v6639)
  t683 = extract<39:32>(v6639)
  t684 = extract<31:24>(v6639)
  t685 = extract<23:16>(v6639)
  t686 = extract<15:8>(v6639)
  t687 = extract<63:56>(v6734)
  t688 = extract<55:48>(v6734)
  t689 = extract<47:40>(v6734)
  t690 = extract<39:32>(v6734)
  t691 = extract<31:24>(v6734)
  t692 = extract<23:16>(v6734)
  t693 = extract<15:8>(v6734)
  t694 = extract<63:56>(v6724)
  t695 = extract<55:48>(v6724)
  t696 = extract<47:40>(v6724)
  t697 = extract<39:32>(v6724)
  t698 = extract<31:24>(v6724)
  t699 = extract<23:16>(v6724)
  t700 = extract<15:8>(v6724)
  t701 = (((v4777 == 0) ? 0x1 : 0x0) & 0x14)
  t702 = zext<?>(v6789)
  t703 = extract<63:56>(v6814)
  t704 = extract<55:48>(v6814)
  t705 = extract<47:40>(v6814)
  t706 = extract<39:32>(v6814)
  t707 = extract<31:24>(v6814)
  t708 = extract<23:16>(v6814)
  t709 = extract<15:8>(v6814)
  t710 = extract<63:56>(v6849)
  t711 = extract<55:48>(v6849)
  t712 = extract<47:40>(v6849)
  t713 = extract<39:32>(v6849)
  t714 = extract<31:24>(v6849)
  t715 = extract<23:16>(v6849)
  t716 = extract<15:8>(v6849)
  t717 = extract<63:56>(v6911)
  t718 = extract<55:48>(v6911)
  t719 = extract<47:40>(v6911)
  t720 = extract<39:32>(v6911)
  t721 = extract<31:24>(v6911)
  t722 = extract<23:16>(v6911)
  t723 = extract<15:8>(v6911)
  t724 = extract<63:56>(v6960)
  t725 = extract<55:48>(v6960)
  t726 = extract<47:40>(v6960)
  t727 = extract<39:32>(v6960)
  t728 = extract<31:24>(v6960)
  t729 = extract<23:16>(v6960)
  t730 = extract<15:8>(v6960)
  t731 = extract<63:56>(v7022)
  t732 = extract<55:48>(v7022)
  t733 = extract<47:40>(v7022)
  t734 = extract<39:32>(v7022)
  t735 = extract<31:24>(v7022)
  t736 = extract<23:16>(v7022)
  t737 = extract<15:8>(v7022)
  t738 = extract<63:56>(v7198)
  t739 = extract<55:48>(v7198)
  t740 = extract<47:40>(v7198)
  t741 = extract<39:32>(v7198)
  t742 = extract<31:24>(v7198)
  t743 = extract<23:16>(v7198)
  t744 = extract<63:56>(v7631)
  t745 = extract<55:48>(v7631)
  t746 = extract<47:40>(v7631)
  t747 = extract<39:32>(v7631)
  t748 = extract<31:24>(v7631)
  t749 = extract<23:16>(v7631)
  t750 = extract<15:8>(v7631)
  t751 = extract<63:56>(v7607)
  t752 = extract<55:48>(v7607)
  t753 = extract<47:40>(v7607)
  t754 = extract<39:32>(v7607)
  t755 = extract<31:24>(v7607)
  t756 = extract<23:16>(v7607)
  t757 = extract<63:56>(v7629)
  t758 = extract<55:48>(v7629)
  t759 = extract<47:40>(v7629)
  t760 = extract<39:32>(v7629)
  t761 = extract<31:24>(v7629)
  t762 = extract<23:16>(v7629)
  t763 = extract<63:56>(v7615)
  t764 = extract<55:48>(v7615)
  t765 = extract<47:40>(v7615)
  t766 = extract<39:32>(v7615)
  t767 = extract<31:24>(v7615)
  t768 = extract<23:16>(v7615)
  t769 = extract<15:8>(v7615)
  t770 = extract<63:56>(v7647)
  t771 = extract<55:48>(v7647)
  t772 = extract<47:40>(v7647)
  t773 = extract<39:32>(v7647)
  t774 = extract<31:24>(v7647)
  t775 = extract<23:16>(v7647)
  t776 = extract<15:8>(v7647)
  t777 = extract<63:56>(v7637)
  t778 = extract<55:48>(v7637)
  t779 = extract<47:40>(v7637)
  t780 = extract<39:32>(v7637)
  t781 = extract<31:24>(v7637)
  t782 = extract<23:16>(v7637)
  t783 = extract<15:8>(v7637)
  t784 = extract<63:56>(v7645)
  t785 = extract<55:48>(v7645)
  t786 = extract<47:40>(v7645)
  t787 = extract<39:32>(v7645)
  t788 = extract<31:24>(v7645)
  t789 = extract<23:16>(v7645)
  t790 = extract<15:8>(v7645)
  t791 = extract<31:0>(v7595)
  t792 = extract<63:56>(v7601)
  t793 = extract<55:48>(v7601)
  t794 = extract<47:40>(v7601)
  t795 = extract<39:32>(v7601)
  t796 = extract<31:24>(v7601)
  t797 = extract<23:16>(v7601)
  t798 = extract<15:8>(v7601)
  t799 = extract<63:56>(v7779)
  t800 = extract<55:48>(v7779)
  t801 = extract<47:40>(v7779)
  t802 = extract<39:32>(v7779)
  t803 = extract<31:24>(v7779)
  t804 = extract<23:16>(v7779)
  t805 = extract<15:8>(v7779)
  t806 = extract<63:56>(v7803)
  t807 = extract<55:48>(v7803)
  t808 = extract<47:40>(v7803)
  t809 = extract<39:32>(v7803)
  t810 = extract<31:24>(v7803)
  t811 = extract<23:16>(v7803)
  t812 = extract<15:8>(v7803)
  t813 = extract<63:56>(v7884)
  t814 = extract<55:48>(v7884)
  t815 = extract<47:40>(v7884)
  t816 = extract<39:32>(v7884)
  t817 = extract<31:24>(v7884)
  t818 = extract<23:16>(v7884)
  t819 = extract<15:8>(v7884)
  t820 = extract<63:56>(v7875)
  t821 = extract<55:48>(v7875)
  t822 = extract<47:40>(v7875)
  t823 = extract<39:32>(v7875)
  t824 = extract<31:24>(v7875)
  t825 = extract<23:16>(v7875)
  t826 = extract<15:8>(v7875)
  t827 = extract<63:56>(v7866)
  t828 = extract<55:48>(v7866)
  t829 = extract<47:40>(v7866)
  t830 = extract<39:32>(v7866)
  t831 = extract<31:24>(v7866)
  t832 = extract<23:16>(v7866)
  t833 = extract<15:8>(v7866)
  t834 = extract<63:56>(v7881)
  t835 = extract<55:48>(v7881)
  t836 = extract<47:40>(v7881)
  t837 = extract<39:32>(v7881)
  t838 = extract<31:24>(v7881)
  t839 = extract<23:16>(v7881)
  t840 = extract<15:8>(v7881)
  t841 = extract<63:56>(v7887)
  t842 = extract<55:48>(v7887)
  t843 = extract<47:40>(v7887)
  t844 = extract<39:32>(v7887)
  t845 = extract<31:24>(v7887)
  t846 = extract<23:16>(v7887)
  t847 = extract<15:8>(v7887)
  t848 = extract<63:56>(v7869)
  t849 = extract<55:48>(v7869)
  t850 = extract<47:40>(v7869)
  t851 = extract<39:32>(v7869)
  t852 = extract<31:24>(v7869)
  t853 = extract<23:16>(v7869)
  t854 = extract<15:8>(v7869)
  t855 = extract<63:56>(v7810)
  t856 = extract<55:48>(v7810)
  t857 = extract<47:40>(v7810)
  t858 = extract<39:32>(v7810)
  t859 = extract<31:24>(v7810)
  t860 = extract<23:16>(v7810)
  t861 = extract<15:8>(v7810)
  t862 = extract<63:56>(v8235)
  t863 = extract<55:48>(v8235)
  t864 = extract<47:40>(v8235)
  t865 = extract<39:32>(v8235)
  t866 = extract<31:24>(v8235)
  t867 = extract<23:16>(v8235)
  t868 = extract<15:8>(v8235)
  t869 = extract<63:56>(v7872)
  t870 = extract<55:48>(v7872)
  t871 = extract<47:40>(v7872)
  t872 = extract<39:32>(v7872)
  t873 = extract<31:24>(v7872)
  t874 = extract<23:16>(v7872)
  t875 = extract<15:8>(v7872)
  t876 = extract<63:56>(v8742)
  t877 = extract<55:48>(v8742)
  t878 = extract<47:40>(v8742)
  t879 = extract<39:32>(v8742)
  t880 = extract<31:24>(v8742)
  t881 = extract<23:16>(v8742)
  t882 = extract<15:8>(v8742)
  t883 = extract<63:56>(v9033)
  t884 = extract<55:48>(v9033)
  t885 = extract<47:40>(v9033)
  t886 = extract<39:32>(v9033)
  t887 = extract<31:24>(v9033)
  t888 = extract<23:16>(v9033)
  t889 = extract<15:8>(v9033)
  t890 = extract<63:56>(v9046)
  t891 = extract<55:48>(v9046)
  t892 = extract<47:40>(v9046)
  t893 = extract<39:32>(v9046)
  t894 = extract<31:24>(v9046)
  t895 = extract<23:16>(v9046)
  t896 = extract<15:8>(v9046)
  t897 = extract<63:56>(v9370)
  t898 = extract<55:48>(v9370)
  t899 = extract<47:40>(v9370)
  t900 = extract<39:32>(v9370)
  t901 = extract<31:24>(v9370)
  t902 = extract<23:16>(v9370)
  t903 = extract<15:8>(v9370)
  t904 = extract<63:56>(v10286)
  t905 = extract<55:48>(v10286)
  t906 = extract<47:40>(v10286)
  t907 = extract<39:32>(v10286)
  t908 = extract<31:24>(v10286)
  t909 = extract<23:16>(v10286)
  t910 = extract<15:8>(v10286)
  t911 = extract<63:56>(v10328)
  t912 = extract<55:48>(v10328)
  t913 = extract<47:40>(v10328)
  t914 = extract<39:32>(v10328)
  t915 = extract<31:24>(v10328)
  t916 = extract<23:16>(v10328)
  t917 = extract<15:8>(v10328)
  t918 = extract<63:56>(v12837)
  t919 = extract<55:48>(v12837)
  t920 = extract<47:40>(v12837)
  t921 = extract<39:32>(v12837)
  t922 = extract<31:24>(v12837)
  t923 = extract<23:16>(v12837)
  t924 = extract<15:8>(v12837)
  t925 = extract<31:0>(v13070)
  t926 = (v13243 & 0xffffff)
  t927 = extract<31:0>((v13210 + v13070))
  t928 = (v13254 & 0xffffff)
  t929 = extract<31:0>(v13267)
  t930 = (v13274 & 0xffffff)
  t931 = (v13246 - v13257)
  t932 = (0xe2471299 + extract<31:0>(v13309))
  t933 = (extract<31:0>(v13267) + v13328)
  t934 = (0xffffff & v13337)
  t935 = (0x17e2 + extract<31:0>(v13368))
  t936 = (v13277 - v13346)
  t937 = extract<63:56>(v13421)
  t938 = extract<55:48>(v13421)
  t939 = extract<47:40>(v13421)
  t940 = extract<39:32>(v13421)
  t941 = extract<31:24>(v13421)
  t942 = extract<23:16>(v13421)
  t943 = extract<15:8>(v13421)
  t944 = (v13328 & 0xffffff)
  t945 = (extract<31:0>(v13476) & extract<31:0>(v13309))
  t946 = (v13478 | extract<31:0>(v13447))
  t947 = (v13486 + v13382)
  t948 = extract<63:56>(v14266)
  t949 = extract<55:48>(v14266)
  t950 = extract<47:40>(v14266)
  t951 = extract<39:32>(v14266)
  t952 = extract<31:24>(v14266)
  t953 = extract<23:16>(v14266)
  t954 = extract<15:8>(v14266)
  t955 = extract<63:56>(v14655)
  t956 = extract<55:48>(v14655)
  t957 = extract<47:40>(v14655)
  t958 = extract<39:32>(v14655)
  t959 = extract<31:24>(v14655)
  t960 = extract<23:16>(v14655)
  t961 = extract<15:8>(v14655)
  t962 = extract<63:56>(v14668)
  t963 = extract<55:48>(v14668)
  t964 = extract<47:40>(v14668)
  t965 = extract<39:32>(v14668)
  t966 = extract<31:24>(v14668)
  t967 = extract<23:16>(v14668)
  t968 = extract<15:8>(v14668)
  t969 = extract<63:56>(v14709)
  t970 = extract<55:48>(v14709)
  t971 = extract<47:40>(v14709)
  t972 = extract<39:32>(v14709)
  t973 = extract<31:24>(v14709)
  t974 = extract<23:16>(v14709)
  t975 = extract<15:8>(v14709)
  t976 = extract<63:56>(v19557)
  t977 = extract<55:48>(v19557)
  t978 = extract<47:40>(v19557)
  t979 = extract<39:32>(v19557)
  t980 = extract<31:24>(v19557)
  t981 = extract<23:16>(v19557)
  t982 = extract<15:8>(v19557)
  t983 = extract<63:56>(v19533)
  t984 = extract<55:48>(v19533)
  t985 = extract<47:40>(v19533)
  t986 = extract<39:32>(v19533)
  t987 = extract<31:24>(v19533)
  t988 = extract<23:16>(v19533)
  t989 = extract<63:56>(v19555)
  t990 = extract<55:48>(v19555)
  t991 = extract<47:40>(v19555)
  t992 = extract<39:32>(v19555)
  t993 = extract<31:24>(v19555)
  t994 = extract<23:16>(v19555)
  t995 = extract<63:56>(v19573)
  t996 = extract<55:48>(v19573)
  t997 = extract<47:40>(v19573)
  t998 = extract<39:32>(v19573)
  t999 = extract<31:24>(v19573)
  t1000 = extract<23:16>(v19573)
  t1001 = extract<15:8>(v19573)
  t1002 = extract<63:56>(v19563)
  t1003 = extract<55:48>(v19563)
  t1004 = extract<47:40>(v19563)
  t1005 = extract<39:32>(v19563)
  t1006 = extract<31:24>(v19563)
  t1007 = extract<23:16>(v19563)
  t1008 = extract<15:8>(v19563)
  t1009 = extract<63:56>(v19571)
  t1010 = extract<55:48>(v19571)
  t1011 = extract<47:40>(v19571)
  t1012 = extract<39:32>(v19571)
  t1013 = extract<31:24>(v19571)
  t1014 = extract<23:16>(v19571)
  t1015 = extract<15:8>(v19571)
  t1016 = extract<63:56>(v19814)
  t1017 = extract<55:48>(v19814)
  t1018 = extract<47:40>(v19814)
  t1019 = extract<39:32>(v19814)
  t1020 = extract<31:24>(v19814)
  t1021 = extract<23:16>(v19814)
  t1022 = extract<15:8>(v19814)
  t1023 = extract<63:56>(v19796)
  t1024 = extract<55:48>(v19796)
  t1025 = extract<47:40>(v19796)
  t1026 = extract<39:32>(v19796)
  t1027 = extract<31:24>(v19796)
  t1028 = extract<23:16>(v19796)
  t1029 = extract<15:8>(v19796)
  t1030 = extract<63:56>(v19811)
  t1031 = extract<55:48>(v19811)
  t1032 = extract<47:40>(v19811)
  t1033 = extract<39:32>(v19811)
  t1034 = extract<31:24>(v19811)
  t1035 = extract<23:16>(v19811)
  t1036 = extract<15:8>(v19811)
  t1037 = extract<63:56>(v19817)
  t1038 = extract<55:48>(v19817)
  t1039 = extract<47:40>(v19817)
  t1040 = extract<39:32>(v19817)
  t1041 = extract<31:24>(v19817)
  t1042 = extract<23:16>(v19817)
  t1043 = extract<15:8>(v19817)
  t1044 = extract<63:56>(v19799)
  t1045 = extract<55:48>(v19799)
  t1046 = extract<47:40>(v19799)
  t1047 = extract<39:32>(v19799)
  t1048 = extract<31:24>(v19799)
  t1049 = extract<23:16>(v19799)
  t1050 = extract<15:8>(v19799)
  t1051 = extract<63:56>(v20165)
  t1052 = extract<55:48>(v20165)
  t1053 = extract<47:40>(v20165)
  t1054 = extract<39:32>(v20165)
  t1055 = extract<31:24>(v20165)
  t1056 = extract<23:16>(v20165)
  t1057 = extract<15:8>(v20165)
  t1058 = extract<63:56>(v19802)
  t1059 = extract<55:48>(v19802)
  t1060 = extract<47:40>(v19802)
  t1061 = extract<39:32>(v19802)
  t1062 = extract<31:24>(v19802)
  t1063 = extract<23:16>(v19802)
  t1064 = extract<15:8>(v19802)
  t1065 = extract<63:56>(v20699)
  t1066 = extract<55:48>(v20699)
  t1067 = extract<47:40>(v20699)
  t1068 = extract<39:32>(v20699)
  t1069 = extract<31:24>(v20699)
  t1070 = extract<23:16>(v20699)
  t1071 = extract<15:8>(v20699)
  t1072 = extract<63:56>(v20789)
  t1073 = extract<55:48>(v20789)
  t1074 = extract<47:40>(v20789)
  t1075 = extract<39:32>(v20789)
  t1076 = extract<31:24>(v20789)
  t1077 = extract<23:16>(v20789)
  t1078 = extract<15:8>(v20789)
  t1079 = extract<63:56>(v20597)
  t1080 = extract<55:48>(v20597)
  t1081 = extract<47:40>(v20597)
  t1082 = extract<39:32>(v20597)
  t1083 = extract<31:24>(v20597)
  t1084 = extract<23:16>(v20597)
  t1085 = extract<15:8>(v20597)
  t1086 = extract<63:56>(v20880)
  t1087 = extract<55:48>(v20880)
  t1088 = extract<47:40>(v20880)
  t1089 = extract<39:32>(v20880)
  t1090 = extract<31:24>(v20880)
  t1091 = extract<23:16>(v20880)
  t1092 = extract<15:8>(v20880)
  t1093 = extract<63:56>(v20976)
  t1094 = extract<55:48>(v20976)
  t1095 = extract<47:40>(v20976)
  t1096 = extract<39:32>(v20976)
  t1097 = extract<31:24>(v20976)
  t1098 = extract<23:16>(v20976)
  t1099 = extract<15:8>(v20976)
  t1100 = (extract<31:0>(v20996) & extract<31:0>(v20912))
  t1101 = extract<63:56>(v20999)
  t1102 = extract<55:48>(v20999)
  t1103 = extract<47:40>(v20999)
  t1104 = extract<39:32>(v20999)
  t1105 = extract<31:24>(v20998)
  t1106 = extract<23:16>(v20998)
  t1107 = extract<15:8>(v20998)
  t1108 = (extract<31:0>(v22527) & 0x1)
  t1109 = extract<63:56>(v22690)
  t1110 = extract<55:48>(v22690)
  t1111 = extract<47:40>(v22690)
  t1112 = extract<39:32>(v22690)
  t1113 = extract<31:24>(v22690)
  t1114 = extract<23:16>(v22690)
  t1115 = extract<15:8>(v22690)
  t1116 = extract<63:56>(v22679)
  t1117 = extract<55:48>(v22679)
  t1118 = extract<47:40>(v22679)
  t1119 = extract<39:32>(v22679)
  t1120 = extract<31:24>(v22678)
  t1121 = extract<23:16>(v22678)
  t1122 = extract<15:8>(v22678)
  t1123 = (v22678 | 0x1)
  t1124 = extract<63:56>(v22840)
  t1125 = extract<55:48>(v22840)
  t1126 = extract<47:40>(v22840)
  t1127 = extract<39:32>(v22840)
  t1128 = extract<31:24>(v22840)
  t1129 = extract<23:16>(v22840)
  t1130 = extract<15:8>(v22840)
  t1131 = extract<63:56>(v22698)
  t1132 = extract<55:48>(v22698)
  t1133 = extract<47:40>(v22698)
  t1134 = extract<39:32>(v22698)
  t1135 = extract<31:24>(v22698)
  t1136 = extract<23:16>(v22698)
  t1137 = extract<15:8>(v22698)
  t1138 = (0x1 | ((v23030 == 0) ? 0x1 : 0x0))
  t1139 = zext<?>(v23065)
  t1140 = (v23066 & 0x1)
  t1141 = extract<63:56>(v23197)
  t1142 = extract<55:48>(v23197)
  t1143 = extract<47:40>(v23197)
  t1144 = extract<39:32>(v23197)
  t1145 = extract<31:24>(v23197)
  t1146 = extract<23:16>(v23197)
  t1147 = extract<15:8>(v23197)
  t1148 = extract<63:56>(v23353)
  t1149 = extract<55:48>(v23353)
  t1150 = extract<47:40>(v23353)
  t1151 = extract<39:32>(v23353)
  t1152 = extract<31:24>(v23353)
  t1153 = extract<23:16>(v23353)
  t1154 = extract<15:8>(v23353)
  t1155 = extract<63:56>(v23498)
  t1156 = extract<55:48>(v23498)
  t1157 = extract<47:40>(v23498)
  t1158 = extract<39:32>(v23498)
  t1159 = extract<31:24>(v23498)
  t1160 = extract<23:16>(v23498)
  t1161 = extract<15:8>(v23498)
  t1162 = extract<63:56>(v23944)
  t1163 = extract<55:48>(v23944)
  t1164 = extract<47:40>(v23944)
  t1165 = extract<39:32>(v23944)
  t1166 = extract<31:24>(v23944)
  t1167 = extract<23:16>(v23944)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140016386: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14099679c: mov rbp, rsp
    rbp = v2800;

    // 0x1409967a6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1409967ae: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1409967ba: mov r8, qword ptr [r12 + 0x1a9]
    r8 = v2761;

    // 0x1409967dc: setb bl
    rbx = t1;

    // 0x1409967f5: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x140996821: imul rdx, rsi
    rdx = v2926;

    // 0x140996825: mov r11, rsi
    r11 = v2892;

    // 0x14099683f: mov r10, rsi
    r10 = v2968;

    // 0x140996849: mov rdi, rax
    rdi = v2972;

    // 0x140996852: sub rdi, r9
    rdi = t2;

    // 0x14099685f: add rsi, rdi
    rsi = t3;

    // 0x140996862: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x14099686e: add rcx, r9
    rcx = t4;

    // 0x140996871: add rcx, rdx
    rcx = t5;

    // 0x140996874: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140996881: add rcx, rsi
    rcx = v3031;

    // 0x140996884: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140996893: mov rdx, qword ptr [r12 + 0x90]
    rdx = v2267;

    // 0x14099689f: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1409968a7: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1409968b3: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1409968c2: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1409968ca: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1409968d6: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1409968f1: mov rsi, qword ptr [r12 + 0x1a1]
    rsi = v2746;

    // 0x140996922: mov rsi, rax
    rsi = v3196;

    // 0x140996935: or bl, r10b
    rbx = t1;

    // 0x140996946: add rcx, rsi
    rcx = v3248;

    // 0x140996985: imul rsi, r11
    rsi = v3316;

    // 0x1409969a6: add rdi, rcx
    rdi = v3362;

    // 0x1409969b2: mov rdx, r9
    rdx = v3118;

    // 0x1409969ca: mov r13, r14
    r13 = v3429;

    // 0x1409969dc: add r13, rax
    r13 = v3442;

    // 0x1409969e6: mov r8, rdi
    r8 = v3465;

    // 0x1409969ed: add r8, r13
    r8 = v3457;

    // 0x140996a34: mov rsi, rcx
    rsi = v3495;

    // 0x140996a8d: mov rax, qword ptr [rbp - 0x68]
    rax = v3118;

    // 0x140996aa0: mov rdx, rcx
    rdx = v3495;

    // 0x140996b3a: mov r14, qword ptr [rbp - 0x60]
    r14 = v2848;

    // 0x140996b48: mov r10, rcx
    r10 = v4001;

    // 0x140996b5c: mov r12, qword ptr [rbp - 0x38]
    r12 = v3120;

    // 0x140996b60: mov rsi, r12
    rsi = v4050;

    // 0x140996b63: xor rsi, rdx
    rsi = t6;

    // 0x140996b66: imul rsi, rdx
    rsi = t7;

    // 0x140996b6a: mov rcx, rsi
    rcx = v4061;

    // 0x140996b6d: shr rcx, 0x3c
    rcx = t8;

    // 0x140996b71: mov r8, rsi
    r8 = v4061;

    // 0x140996b74: shr r8, 0x20
    r8 = t9;

    // 0x140996b78: shr r8, cl
    r8 = t10;

    // 0x140996b88: xor r8, rsi
    r8 = t11;

    // 0x140996b8b: imul r8, rdx
    r8 = t12;

    // 0x140996b99: mov rdx, r12
    rdx = v4050;

    // 0x140996b9c: xor rdx, rax
    rdx = t13;

    // 0x140996b9f: imul rdx, rax
    rdx = t14;

    // 0x140996ba3: mov rcx, rdx
    rcx = v4122;

    // 0x140996ba6: shr rcx, 0x3c
    rcx = t15;

    // 0x140996baa: mov r11, rdx
    r11 = v4122;

    // 0x140996bad: shr r11, 0x20
    r11 = t16;

    // 0x140996bb1: shr r11, cl
    r11 = t17;

    // 0x140996bbe: mov rdi, r12
    rdi = v4050;

    // 0x140996bc1: xor rdi, rsi
    rdi = t18;

    // 0x140996bc4: imul rdi, rsi
    rdi = t19;

    // 0x140996bc8: mov rcx, rdi
    rcx = v4162;

    // 0x140996bcb: shr rcx, 0x3c
    rcx = t20;

    // 0x140996bcf: mov r9, rdi
    r9 = v4162;

    // 0x140996bd2: shr r9, 0x20
    r9 = t21;

    // 0x140996bd6: shr r9, cl
    r9 = t22;

    // 0x140996bd9: xor r11, rdx
    r11 = t23;

    // 0x140996bdc: imul r11, rax
    r11 = t24;

    // 0x140996be0: xor r9, rdi
    r9 = t25;

    // 0x140996be3: imul r9, rsi
    r9 = t26;

    // 0x140996be7: xor r9, r8
    r9 = t27;

    // 0x140996bf4: xor rax, r9
    rax = t28;

    // 0x140996c01: mov rsi, r12
    rsi = v4050;

    // 0x140996c04: xor rsi, rdx
    rsi = t29;

    // 0x140996c07: imul rsi, rdx
    rsi = t30;

    // 0x140996c0b: mov rcx, rsi
    rcx = v4240;

    // 0x140996c0e: shr rcx, 0x3c
    rcx = t31;

    // 0x140996c12: mov rdi, rsi
    rdi = v4240;

    // 0x140996c15: shr rdi, 0x20
    rdi = t32;

    // 0x140996c19: shr rdi, cl
    rdi = t33;

    // 0x140996c1c: xor rdi, rsi
    rdi = t34;

    // 0x140996c1f: imul rdi, rdx
    rdi = t35;

    // 0x140996c23: xor rdi, r8
    rdi = t36;

    // 0x140996c30: xor rcx, rdi
    rcx = t37;

    // 0x140996c33: mov r15, qword ptr [rbp - 0x50]
    r15 = v2892;

    // 0x140996c37: imul rbx, r15
    rbx = v4092;

    // 0x140996c45: xor r11, r8
    r11 = t38;

    // 0x140996c56: add rdi, r11
    rdi = t39;

    // 0x140996c5b: or rcx, rax
    rcx = t40;

    // 0x140996c5e: sete dl
    rdx = t41;

    // 0x140996c6b: mov r9, r12
    r9 = v4050;

    // 0x140996c6e: xor r9, rax
    r9 = t42;

    // 0x140996c71: imul r9, rax
    r9 = t43;

    // 0x140996c75: mov rcx, r9
    rcx = v4376;

    // 0x140996c78: shr rcx, 0x3c
    rcx = t44;

    // 0x140996c7c: mov rsi, r9
    rsi = v4376;

    // 0x140996c7f: shr rsi, 0x20
    rsi = t45;

    // 0x140996c83: shr rsi, cl
    rsi = t46;

    // 0x140996c86: xor rsi, r9
    rsi = t47;

    // 0x140996c89: imul rsi, rax
    rsi = t48;

    // 0x140996c8d: xor rsi, r8
    rsi = t49;

    // 0x140996ca2: sete al
    rax = t50;

    // 0x140996ca5: and eax, edx
    rax = t51;

    // 0x140996ca7: mov r10, rax
    r10 = v4438;

    // 0x140996cb8: mov r11, qword ptr [rbp - 0x10]
    r11 = v3039;

    // 0x140996cbc: mov rsi, r11
    rsi = v4460;

    // 0x140996cbf: xor rsi, rdx
    rsi = t52;

    // 0x140996cc2: imul rsi, rdx
    rsi = t53;

    // 0x140996cc6: mov rcx, rsi
    rcx = v4471;

    // 0x140996cc9: shr rcx, 0x3c
    rcx = t54;

    // 0x140996ccd: mov rax, rsi
    rax = v4471;

    // 0x140996cd0: shr rax, 0x20
    rax = t55;

    // 0x140996cd4: shr rax, cl
    rax = t56;

    // 0x140996cd7: xor rax, rsi
    rax = t57;

    // 0x140996ce4: mov r9, r11
    r9 = v4460;

    // 0x140996ce7: xor r9, r8
    r9 = t58;

    // 0x140996cea: imul r9, r8
    r9 = t59;

    // 0x140996cee: mov rcx, r9
    rcx = v4518;

    // 0x140996cf1: shr rcx, 0x3c
    rcx = t60;

    // 0x140996cf5: mov rsi, r9
    rsi = v4518;

    // 0x140996cf8: shr rsi, 0x20
    rsi = t61;

    // 0x140996cfc: shr rsi, cl
    rsi = t62;

    // 0x140996cff: imul rax, rdx
    rax = t63;

    // 0x140996d03: xor rsi, r9
    rsi = t64;

    // 0x140996d06: imul rsi, r8
    rsi = t65;

    // 0x140996d0a: xor rsi, rax
    rsi = t66;

    // 0x140996d17: mov r8, r11
    r8 = v4460;

    // 0x140996d1a: xor r8, rdx
    r8 = t67;

    // 0x140996d1d: imul r8, rdx
    r8 = t68;

    // 0x140996d21: mov rcx, r8
    rcx = v4580;

    // 0x140996d24: shr rcx, 0x3c
    rcx = t69;

    // 0x140996d28: mov r9, r8
    r9 = v4580;

    // 0x140996d2b: shr r9, 0x20
    r9 = t70;

    // 0x140996d2f: shr r9, cl
    r9 = t71;

    // 0x140996d3c: xor rcx, rsi
    rcx = t72;

    // 0x140996d3f: xor r9, r8
    r9 = t73;

    // 0x140996d42: imul r9, rdx
    r9 = t74;

    // 0x140996d46: xor r9, rax
    r9 = t75;

    // 0x140996d53: xor rsi, r9
    rsi = t76;

    // 0x140996d56: or rsi, rcx
    rsi = t77;

    // 0x140996d63: mov r8, r11
    r8 = v4460;

    // 0x140996d66: mov r12, r11
    r12 = v4460;

    // 0x140996d69: xor r8, rdx
    r8 = t78;

    // 0x140996d6c: imul r8, rdx
    r8 = t79;

    // 0x140996d70: mov rcx, r8
    rcx = v4665;

    // 0x140996d73: shr rcx, 0x3c
    rcx = t80;

    // 0x140996d77: mov r9, r8
    r9 = v4665;

    // 0x140996d7a: shr r9, 0x20
    r9 = t81;

    // 0x140996d7e: shr r9, cl
    r9 = t82;

    // 0x140996d81: xor r9, r8
    r9 = t83;

    // 0x140996d84: imul r9, rdx
    r9 = t84;

    // 0x140996d88: xor r9, rax
    r9 = t85;

    // 0x140996d95: xor rcx, r9
    rcx = t86;

    // 0x140996d98: imul rdi, r10
    rdi = t87;

    // 0x140996d9c: mov r11, r15
    r11 = v4296;

    // 0x140996da2: mov r10, r14
    r10 = v4010;

    // 0x140996db2: sub rdx, rdi
    rdx = t88;

    // 0x140996dc0: imul rdx, r8
    rdx = v4740;

    // 0x140996dc7: or rcx, rsi
    rcx = t89;

    // 0x140996dca: sete r8b
    r8 = t90;

    // 0x140996dce: mov r9, r8
    r9 = v4779;

    // 0x140996ddf: mov r8, r12
    r8 = v4656;

    // 0x140996de2: xor r8, rsi
    r8 = t91;

    // 0x140996de5: imul r8, rsi
    r8 = t92;

    // 0x140996de9: mov rcx, r8
    rcx = v4798;

    // 0x140996dec: shr rcx, 0x3c
    rcx = t93;

    // 0x140996df0: mov rbx, r8
    rbx = v4798;

    // 0x140996df3: shr rbx, 0x20
    rbx = t94;

    // 0x140996df7: shr rbx, cl
    rbx = t95;

    // 0x140996dfa: and r9d, r11d
    r9 = t96;

    // 0x140996e01: xor rbx, r8
    rbx = t97;

    // 0x140996e04: imul rbx, rsi
    rbx = t98;

    // 0x140996e08: xor rbx, rax
    rbx = t99;

    // 0x140996e12: add rdx, rdi
    rdx = t100;

    // 0x140996e15: mov rax, rbx
    rax = v4857;

    // 0x140996e18: sub rax, rdx
    rax = t101;

    // 0x140996e25: add rcx, rax
    rcx = t102;

    // 0x140996e28: imul rcx, r9
    rcx = t103;

    // 0x140996e2c: add rcx, rdx
    rcx = t104;

    // 0x140996e2f: mov r14, rcx
    r14 = v4907;

    // 0x140996e3c: mov r9, qword ptr [rbp - 0x20]
    r9 = v3077;

    // 0x140996e40: mov rsi, r9
    rsi = v4919;

    // 0x140996e4a: mov rcx, rsi
    rcx = v4930;

    // 0x140996e51: mov rax, rsi
    rax = v4930;

    // 0x140996e68: mov r8, r9
    r8 = v4919;

    // 0x140996e72: mov rcx, r8
    rcx = v4977;

    // 0x140996e79: mov rsi, r8
    rsi = v4977;

    // 0x140996e9b: mov rdi, r9
    rdi = v4919;

    // 0x140996ea5: mov rcx, rdi
    rcx = v5039;

    // 0x140996eac: mov r8, rdi
    r8 = v5039;

    // 0x140996ee7: mov r8, r9
    r8 = v4919;

    // 0x140996ef1: mov rcx, r8
    rcx = v5122;

    // 0x140996ef8: mov rdi, r8
    rdi = v5122;

    // 0x140996f1c: mov rbx, r10
    rbx = v4729;

    // 0x140996f1f: mov r12, qword ptr [rbp - 0x28]
    r12 = v2970;

    // 0x140996f30: sub rsi, r14
    rsi = t105;

    // 0x140996f3e: mov r13, rsi
    r13 = v5214;

    // 0x140996f51: mov r11, qword ptr [rbp - 0x30]
    r11 = v3146;

    // 0x140996f55: mov r9, r11
    r9 = v5231;

    // 0x140996f5f: mov rcx, r9
    rcx = v5242;

    // 0x140996f66: mov rdi, r9
    rdi = v5242;

    // 0x140996f7a: mov r10, r11
    r10 = v5231;

    // 0x140996f84: mov rcx, r10
    rcx = v5282;

    // 0x140996f8b: mov rdx, r10
    rdx = v5282;

    // 0x140996fbd: mov r8, r11
    r8 = v5231;

    // 0x140996fc7: mov rcx, r8
    rcx = v5360;

    // 0x140996fce: mov r9, r8
    r9 = v5360;

    // 0x140996ff9: mov r9, r11
    r9 = v5231;

    // 0x140997003: mov rcx, r9
    rcx = v5427;

    // 0x14099700a: mov r10, r9
    r10 = v5427;

    // 0x140997042: mov rdi, r11
    rdi = v5231;

    // 0x14099704c: mov rcx, rdi
    rcx = v5517;

    // 0x140997053: mov r8, rdi
    r8 = v5517;

    // 0x140997079: mov rax, r8
    rax = v5577;

    // 0x14099707c: mov r11, r14
    r11 = v4915;

    // 0x140997083: sub rax, r14
    rax = t106;

    // 0x140997086: mov r14, r13
    r14 = v5218;

    // 0x140997090: sub rax, r13
    rax = v5610;

    // 0x14099709d: add r15, rax
    r15 = t107;

    // 0x1409970b0: mov r10, rbx
    r10 = v5180;

    // 0x1409970c8: mov r13, qword ptr [rbp - 0x58]
    r13 = v3159;

    // 0x1409970cc: mov rdi, r13
    rdi = v5685;

    // 0x1409970d6: mov rcx, rdi
    rcx = v5696;

    // 0x1409970dd: mov rdx, rdi
    rdx = v5696;

    // 0x1409970f1: mov r9, r13
    r9 = v5685;

    // 0x1409970fb: mov rcx, r9
    rcx = v5736;

    // 0x140997102: mov rsi, r9
    rsi = v5736;

    // 0x14099711f: add r14, r15
    r14 = v5649;

    // 0x140997122: add r14, r11
    r14 = v5597;

    // 0x14099712f: sub r11, r14
    r11 = t108;

    // 0x14099715a: mov r9, r13
    r9 = v5685;

    // 0x140997164: mov rcx, r9
    rcx = v5869;

    // 0x14099716b: mov r12, r9
    r12 = v5869;

    // 0x14099717f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3374;

    // 0x140997183: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4302;

    // 0x1409971b3: mov r9, r13
    r9 = v5685;

    // 0x1409971bd: mov rcx, r9
    rcx = v5956;

    // 0x1409971c4: mov r12, r9
    r12 = v5956;

    // 0x1409971f8: mov r8, qword ptr [rbp - 0x10]
    r8 = v3039;

    // 0x1409971fc: mov rax, r8
    rax = v6035;

    // 0x1409971ff: xor rax, r12
    rax = t109;

    // 0x140997202: imul rax, r12
    rax = t110;

    // 0x140997206: mov rcx, rax
    rcx = v6046;

    // 0x140997209: shr rcx, 0x3c
    rcx = t111;

    // 0x14099720d: mov r9, rax
    r9 = v6046;

    // 0x140997210: shr r9, 0x20
    r9 = t112;

    // 0x140997214: shr r9, cl
    r9 = t113;

    // 0x140997217: xor r9, rax
    r9 = t114;

    // 0x140997224: mov rdx, r8
    rdx = v6035;

    // 0x140997227: xor rdx, rdi
    rdx = t115;

    // 0x14099722a: imul rdx, rdi
    rdx = t116;

    // 0x14099722e: mov rcx, rdx
    rcx = v6093;

    // 0x140997231: shr rcx, 0x3c
    rcx = t117;

    // 0x140997235: mov rax, rdx
    rax = v6093;

    // 0x140997238: shr rax, 0x20
    rax = t118;

    // 0x14099723c: shr rax, cl
    rax = t119;

    // 0x14099723f: imul r9, r12
    r9 = t120;

    // 0x140997243: xor rax, rdx
    rax = t121;

    // 0x140997246: imul rax, rdi
    rax = t122;

    // 0x14099724a: xor rax, r9
    rax = t123;

    // 0x140997257: mov rdi, r8
    rdi = v6035;

    // 0x14099725a: xor rdi, rdx
    rdi = t124;

    // 0x14099725d: imul rdi, rdx
    rdi = t125;

    // 0x140997261: mov rcx, rdi
    rcx = v6155;

    // 0x140997264: shr rcx, 0x3c
    rcx = t126;

    // 0x140997268: mov r12, rdi
    r12 = v6155;

    // 0x14099726b: shr r12, 0x20
    r12 = t127;

    // 0x14099726f: shr r12, cl
    r12 = t128;

    // 0x14099727c: xor rcx, rax
    rcx = t129;

    // 0x14099727f: xor r12, rdi
    r12 = t130;

    // 0x140997282: imul r12, rdx
    r12 = t131;

    // 0x140997286: xor r12, r9
    r12 = t132;

    // 0x140997293: xor rax, r12
    rax = t133;

    // 0x140997296: or rax, rcx
    rax = t134;

    // 0x1409972a3: xor r8, rdx
    r8 = t135;

    // 0x1409972a6: imul r8, rdx
    r8 = t136;

    // 0x1409972aa: mov rcx, r8
    rcx = v6236;

    // 0x1409972ad: shr rcx, 0x3c
    rcx = t137;

    // 0x1409972b1: mov rdi, r8
    rdi = v6236;

    // 0x1409972b4: shr rdi, 0x20
    rdi = t138;

    // 0x1409972b8: shr rdi, cl
    rdi = t139;

    // 0x1409972bb: xor rdi, r8
    rdi = t140;

    // 0x1409972be: imul rdi, rdx
    rdi = t141;

    // 0x1409972c2: xor rdi, r9
    rdi = t142;

    // 0x1409972cf: xor rcx, rdi
    rcx = t143;

    // 0x1409972d2: or rcx, rax
    rcx = t144;

    // 0x1409972d5: setne al
    rax = t145;

    // 0x1409972f1: mov rcx, r13
    rcx = v6331;

    // 0x1409972f8: mov r10, r13
    r10 = v6331;

    // 0x140997305: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6020;

    // 0x140997315: mov rax, r10
    rax = v6382;

    // 0x140997318: sub rax, qword ptr [rbp - 0x80]
    rax = t146;

    // 0x14099731c: sub rax, qword ptr [rbp - 0x88]
    rax = v6391;

    // 0x140997323: sub rax, r15
    rax = v6399;

    // 0x140997326: sub rax, r11
    rax = v6407;

    // 0x140997333: add rcx, rax
    rcx = t147;

    // 0x140997336: add r14, qword ptr [rbp - 0x70]
    r14 = t148;

    // 0x14099733a: add r14, r11
    r14 = v6433;

    // 0x140997347: add rax, r14
    rax = t149;

    // 0x14099734e: mov r8, rdi
    r8 = v6364;

    // 0x140997351: add rax, rcx
    rax = v6451;

    // 0x140997366: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3174;

    // 0x14099736d: sub rax, r15
    rax = v6486;

    // 0x14099737d: mov rax, qword ptr [rbp - 0x90]
    rax = v4857;

    // 0x140997384: sub rax, qword ptr [rbp - 0x40]
    rax = t150;

    // 0x140997392: add rsi, rax
    rsi = t151;

    // 0x140997395: mov r9, rsi
    r9 = v6525;

    // 0x1409973a2: imul rsi, qword ptr [rbp - 0x38]
    rsi = t152;

    // 0x1409973b1: add rax, rsi
    rax = t153;

    // 0x1409973b4: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4748;

    // 0x1409973bb: imul rax, rdi
    rax = v6543;

    // 0x1409973c3: sub rsi, rax
    rsi = t154;

    // 0x1409973d0: add r13, rsi
    r13 = t155;

    // 0x1409973d3: mov r14, qword ptr [rbp - 0x50]
    r14 = v4828;

    // 0x1409973d7: imul r13, r14
    r13 = t156;

    // 0x1409973db: sub rsi, r13
    rsi = t157;

    // 0x1409973e8: add rbx, rsi
    rbx = t158;

    // 0x1409973eb: mov rax, qword ptr [rbp - 0x48]
    rax = v5201;

    // 0x1409973f3: or rax, qword ptr [rbp - 0x20]
    rax = v5822;

    // 0x1409973f7: mov r11, rax
    r11 = v6616;

    // 0x1409973fa: or rax, rdi
    rax = v6551;

    // 0x1409973fd: or rax, r14
    rax = t159;

    // 0x140997400: imul r9, r14
    r9 = t160;

    // 0x140997408: or r14, rdi
    r14 = t161;

    // 0x14099740b: imul r14, rcx
    r14 = t162;

    // 0x14099740f: mov r9, r8
    r9 = v6463;

    // 0x140997416: or r11, r8
    r11 = v6463;

    // 0x140997419: mov r8, qword ptr [rbp - 0x28]
    r8 = v5548;

    // 0x14099741d: or r11, r8
    r11 = v6685;

    // 0x140997420: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2835;

    // 0x140997427: sub rcx, r15
    rcx = v6694;

    // 0x14099742a: sub rcx, r14
    rcx = t163;

    // 0x14099742d: add r14, r15
    r14 = v6661;

    // 0x140997434: add rcx, r14
    rcx = v6712;

    // 0x140997437: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x14099743e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6465;

    // 0x14099744b: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2848;

    // 0x140997453: mov r14b, byte ptr [rbp - 2]
    r14 = t164;

    // 0x14099745a: mov dil, byte ptr [rbp - 1]
    rdi = t165;

    // 0x14099745e: or dil, r14b
    rdi = t165;

    // 0x140997461: and dil, cl
    rdi = t166;

    // 0x140997464: movzx ecx, dil
    rcx = t167;

    // 0x140997468: or rcx, r11
    rcx = v6791;

    // 0x14099746b: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3010;

    // 0x140997472: sub rdi, r15
    rdi = v6800;

    // 0x140997475: imul rdi, rcx
    rdi = t168;

    // 0x140997479: add rdi, r15
    rdi = v6810;

    // 0x140997481: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3118;

    // 0x140997485: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3064;

    // 0x14099748c: sub r11, rdi
    r11 = v6835;

    // 0x14099748f: imul r11, rcx
    r11 = t169;

    // 0x140997493: add r11, rdi
    r11 = v6845;

    // 0x1409974ab: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3105;

    // 0x1409974b2: sub r15, r11
    r15 = t170;

    // 0x1409974bf: add r14, r15
    r14 = t171;

    // 0x1409974cf: imul r14, rcx
    r14 = t172;

    // 0x1409974d3: add r15, r14
    r15 = t173;

    // 0x1409974de: or rax, r9
    rax = v6632;

    // 0x1409974e1: or rax, r8
    rax = v6930;

    // 0x1409974e4: mov r11, rdi
    r11 = v6833;

    // 0x1409974e7: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4001;

    // 0x1409974f1: imul r11, rax
    r11 = t174;

    // 0x1409974f5: add r11, rdi
    r11 = t175;

    // 0x14099750d: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3133;

    // 0x140997514: sub r14, rax
    r14 = t176;

    // 0x140997521: add r11, r14
    r11 = t177;

    // 0x140997524: imul r11, rcx
    r11 = t178;

    // 0x140997535: add rcx, r11
    rcx = t179;

    // 0x140997540: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4321;

    // 0x140997544: mov r9, qword ptr [rbp - 0x48]
    r9 = v6639;

    // 0x140997548: lea rax, [rdi + r9]
    rax = t180;

    // 0x14099754c: mov r14, qword ptr [rbp - 0x70]
    r14 = v2822;

    // 0x140997550: lea rcx, [rax + r14]
    rcx = t181;

    // 0x14099755e: sub r11, rcx
    r11 = t182;

    // 0x140997561: mov r15, qword ptr [rbp - 0xe8]
    r15 = v2894;

    // 0x140997568: sub r15, rcx
    r15 = t183;

    // 0x140997578: add r15, rcx
    r15 = t184;

    // 0x14099757f: sub r15, r11
    r15 = v7080;

    // 0x14099758c: add rcx, r15
    rcx = t185;

    // 0x14099758f: sub r10, rax
    r10 = t186;

    // 0x140997592: mov r8, qword ptr [rbp - 0x20]
    r8 = v5822;

    // 0x14099759a: sub r10, r11
    r10 = v7110;

    // 0x14099759d: sub r10, rcx
    r10 = v7124;

    // 0x1409975aa: add rax, r10
    rax = t187;

    // 0x1409975ad: add rdi, r14
    rdi = t188;

    // 0x1409975b0: add rdi, r9
    rdi = t189;

    // 0x1409975b3: add rdi, r11
    rdi = v7158;

    // 0x1409975b6: add rdi, rcx
    rdi = v7166;

    // 0x1409975c3: add rcx, rdi
    rcx = t190;

    // 0x1409975c6: mov r15, qword ptr [rbp - 0x18]
    r15 = v6463;

    // 0x1409975ce: add rcx, rax
    rcx = v7184;

    // 0x1409975ea: mov r11, qword ptr [rbp - 0x78]
    r11 = v3092;

    // 0x14099761a: add rdi, r9
    rdi = v7277;

    // 0x140997627: mov rax, rdi
    rax = v7279;

    // 0x140997675: mov rax, rdi
    rax = v7341;

    // 0x140997684: mov rax, rdi
    rax = v7341;

    // 0x1409976aa: imul rax, qword ptr [rbp - 0x38]
    rax = t191;

    // 0x1409976af: sub rsi, rbx
    rsi = v6592;

    // 0x1409976bc: add rcx, rsi
    rcx = t192;

    // 0x1409976c4: sub rsi, rcx
    rsi = v7429;

    // 0x1409976d1: add rdi, rsi
    rdi = t193;

    // 0x1409976d8: sub rsi, rdi
    rsi = v7451;

    // 0x1409976e5: add r9, rsi
    r9 = t194;

    // 0x1409976ec: add rax, r11
    rax = t195;

    // 0x1409976ef: add rax, qword ptr [rbp - 0x58]
    rax = t196;

    // 0x1409976f3: add rax, r13
    rax = t197;

    // 0x1409976f6: add rax, rbx
    rax = v7511;

    // 0x1409976f9: add rax, rcx
    rax = v7519;

    // 0x1409976fc: add rax, rdi
    rax = v7527;

    // 0x1409976ff: add rax, r9
    rax = v7535;

    // 0x14099770c: add rcx, rax
    rcx = t198;

    // 0x14099770f: add rcx, qword ptr [rbp - 0x10]
    rcx = t199;

    // 0x14099771a: pop rbp
    rbp = v2057;

    // 0x14045ce93: mov rsp, r12
    rsp = v6732;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6724;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6814;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6849;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6911;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6960;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7022;

    // 0x1401bcc58: mov rsi, r9
    rsi = v7625;

    // 0x1401bcc5b: mov rax, rdx
    rax = v7651;

    // 0x1401bcc5e: mov ebp, ecx
    rbp = t200;

    // 0x1401bcc6a: mov r13, rsi
    r13 = v7777;

    // 0x1401bcc6d: imul r13, r9
    r13 = t201;

    // 0x1401bcc71: mov r10, r13
    r10 = v7788;

    // 0x1401bcc74: shr r10, 0x20
    r10 = t202;

    // 0x1401bcc78: mov rcx, r13
    rcx = v7788;

    // 0x1401bcc7b: shr rcx, 0x3c
    rcx = t203;

    // 0x1401bcc7f: shr r10, cl
    r10 = t204;

    // 0x1401bcc82: mov rdx, qword ptr [rsp + 0xc0]
    rdx = v3118;

    // 0x1401bcfd4: mov rax, r15
    rax = v7849;

    // 0x1401bcfdb: pop rbx
    rbx = v7645;

    // 0x1401bcfdc: pop rbp
    rbp = v7637;

    // 0x1401bcfdd: pop rdi
    rdi = v7647;

    // 0x1401bcfde: pop rsi
    rsi = v7615;

    // 0x1401bcfdf: pop r12
    r12 = v7605;

    // 0x1401bcfe1: pop r13
    r13 = v7629;

    // 0x1401bcfe3: pop r14
    r14 = v7607;

    // 0x1401bcfe5: pop r15
    r15 = v7631;

    // 0x14038d0ae: pop rax
    rax = v7856;

    // 0x14038d0c9: pop rax
    rax = v8113;

    // 0x14038d18b: pop rbx
    rbx = v7866;

    // 0x14038d18c: pop rax
    rax = v8160;

    // 0x140196b91: mov rax, qword ptr [r12]
    rax = v8509;

    // 0x1410b4887: mov rbp, rsp
    rbp = v8641;

    // 0x1410b4891: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v8238;

    // 0x1410b4899: mov r9, qword ptr [r12 + 0x1b0]
    r9 = v8602;

    // 0x1410b48e0: mov r14, qword ptr [r12 + 0x120]
    r14 = v7869;

    // 0x1410b48ef: sub r13, r14
    r13 = t205;

    // 0x1410b48f2: mov rax, r13
    rax = v8746;

    // 0x1410b48f5: sub rax, r10
    rax = t206;

    // 0x1410b4902: add rcx, rax
    rcx = t207;

    // 0x1410b4909: add r10, r14
    r10 = t208;

    // 0x1410b4913: add r10, rcx
    r10 = v8778;

    // 0x1410b4920: mov rax, rsi
    rax = v8663;

    // 0x1410b4923: xor rax, rdx
    rax = v8805;

    // 0x1410b492a: mov rcx, rax
    rcx = v8816;

    // 0x1410b4931: mov rbx, rax
    rbx = v8816;

    // 0x1410b4948: mov r8, rsi
    r8 = v8663;

    // 0x1410b494b: mov r15, rsi
    r15 = v8663;

    // 0x1410b494e: xor r8, rdi
    r8 = v8852;

    // 0x1410b4955: mov rcx, r8
    rcx = v8865;

    // 0x1410b495c: mov rsi, r8
    rsi = v8865;

    // 0x1410b4985: mov r9, r8
    r9 = v8918;

    // 0x1410b4988: sub r9, r14
    r9 = t209;

    // 0x1410b49bb: mov r14, r15
    r14 = v8856;

    // 0x1410b49be: mov rdx, r15
    rdx = v8856;

    // 0x1410b49c1: xor r14, rbx
    r14 = v8976;

    // 0x1410b49c8: mov rcx, r14
    rcx = v8989;

    // 0x1410b49cf: mov r15, r14
    r15 = v8989;

    // 0x1410b49d9: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v8505;

    // 0x1410b49e0: mov rax, qword ptr [rcx]
    rax = v8542;

    // 0x1410b49ea: mov rax, qword ptr [rcx + 8]
    rax = v7803;

    // 0x1410b49f5: mov rax, qword ptr [rcx + 0x88]
    rax = v7875;

    // 0x1410b4a00: mov rax, qword ptr [rcx + 0xa8]
    rax = v8147;

    // 0x1410b4a0b: mov rax, qword ptr [rcx + 0xc0]
    rax = v8222;

    // 0x1410b4a19: mov rax, qword ptr [rcx + 0x198]
    rax = v8561;

    // 0x1410b4a27: mov rax, qword ptr [rcx + 0x1a0]
    rax = v8574;

    // 0x1410b4a35: mov rax, qword ptr [rcx + 0x1a8]
    rax = v8587;

    // 0x1410b4a7a: or rcx, r12
    rcx = v8956;

    // 0x1410b4a8a: mov r10, rdx
    r10 = v8980;

    // 0x1410b4a8d: mov r15, rdx
    r15 = v8980;

    // 0x1410b4a90: xor r10, rax
    r10 = v9211;

    // 0x1410b4a97: mov rcx, r10
    rcx = v9224;

    // 0x1410b4a9e: mov r14, r10
    r14 = v9224;

    // 0x1410b4ad5: lea rcx, [rdi + r9]
    rcx = t210;

    // 0x1410b4ad9: imul rcx, rax
    rcx = v9312;

    // 0x1410b4add: mov r10, rax
    r10 = v9305;

    // 0x1410b4ae0: add rdi, r13
    rdi = t211;

    // 0x1410b4ae3: sub rdi, rcx
    rdi = t212;

    // 0x1410b4ae6: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v8742;

    // 0x1410b4aed: add r11, rsi
    r11 = t213;

    // 0x1410b4af0: add r11, rcx
    r11 = t214;

    // 0x1410b4af3: mov rbx, qword ptr [rbp - 0x60]
    rbx = v8729;

    // 0x1410b4afb: add r11, rdi
    r11 = v9346;

    // 0x1410b4b08: mov rax, qword ptr [rbp - 0x58]
    rax = v9046;

    // 0x1410b4b1a: mov rax, qword ptr [rbp - 0x30]
    rax = v8665;

    // 0x1410b4b2e: lea rdi, [rdx + r9]
    rdi = t215;

    // 0x1410b4b36: imul rdi, r10
    rdi = v9404;

    // 0x1410b4b3a: add rdx, r13
    rdx = t216;

    // 0x1410b4b3d: sub rdx, rdi
    rdx = t217;

    // 0x1410b4b40: add rcx, rsi
    rcx = t218;

    // 0x1410b4b43: add rcx, rdi
    rcx = t219;

    // 0x1410b4b4a: add rcx, rdx
    rcx = v9445;

    // 0x1410b4b75: add r9, rdx
    r9 = t220;

    // 0x1410b4b78: add rdx, r13
    rdx = t221;

    // 0x1410b4b7b: imul r9, r10
    r9 = v9497;

    // 0x1410b4b7f: sub rdx, r9
    rdx = t222;

    // 0x1410b4b82: mov r10, rsi
    r10 = v9336;

    // 0x1410b4b85: add rcx, rsi
    rcx = t223;

    // 0x1410b4b88: add rcx, r9
    rcx = t224;

    // 0x1410b4b8f: add rcx, rdx
    rcx = v9535;

    // 0x1410b4b9c: mov rdx, qword ptr [rdx + rcx]
    rdx = v9215;

    // 0x1410b4bad: sub r10, r8
    r10 = t225;

    // 0x1410b4bb0: add rcx, r10
    rcx = t226;

    // 0x1410b4bbd: add r13, rcx
    r13 = t227;

    // 0x1410b4bcb: mov rax, r15
    rax = v9215;

    // 0x1410b4bd5: mov r9, rdx
    r9 = v9557;

    // 0x1410b4bd8: mov rsi, rdx
    rsi = v9557;

    // 0x1410b4be9: mov rdx, rax
    rdx = v9607;

    // 0x1410b4c1c: or rcx, r9
    rcx = v9749;

    // 0x1410b4c21: mov r9, rsi
    r9 = v9634;

    // 0x1410b4c28: mov r15, rax
    r15 = v9607;

    // 0x1410b4c7a: or r11, r9
    r11 = v9908;

    // 0x1410b4c87: mov rdx, r11
    rdx = v9915;

    // 0x1410b4c8a: xor rdx, rax
    rdx = v9922;

    // 0x1410b4c91: mov rcx, rdx
    rcx = v9933;

    // 0x1410b4c98: mov r9, rdx
    r9 = v9933;

    // 0x1410b4cb3: mov rdx, r11
    rdx = v9915;

    // 0x1410b4cb6: xor rdx, rax
    rdx = v9973;

    // 0x1410b4cbd: mov rcx, rdx
    rcx = v9984;

    // 0x1410b4cc4: mov rbx, rdx
    rbx = v9984;

    // 0x1410b4cfa: mov r9, r11
    r9 = v9915;

    // 0x1410b4cfd: xor r9, rax
    r9 = v10059;

    // 0x1410b4d04: mov rcx, r9
    rcx = v10070;

    // 0x1410b4d0b: mov r14, r9
    r14 = v10070;

    // 0x1410b4d1c: or rdx, qword ptr [rbp - 0x28]
    rdx = v9318;

    // 0x1410b4d41: mov r15, r11
    r15 = v9915;

    // 0x1410b4d44: xor r15, rax
    r15 = v10142;

    // 0x1410b4d4b: mov rcx, r15
    rcx = v10153;

    // 0x1410b4d52: mov r14, r15
    r14 = v10153;

    // 0x1410b4d7b: or rax, r9
    rax = v10140;

    // 0x1410b4d7e: or rax, rdx
    rax = v10110;

    // 0x1410b4d81: mov rcx, rax
    rcx = v10220;

    // 0x1410b4d8e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8665;

    // 0x1410b4d95: add rax, r10
    rax = t228;

    // 0x1410b4da2: add rdx, rax
    rdx = t229;

    // 0x1410b4da5: imul r13, rcx
    r13 = v9586;

    // 0x1410b4db0: mov r14, r9
    r14 = v10262;

    // 0x1410b4db6: mov rax, r14
    rax = v10266;

    // 0x1410b4db9: sub rax, r13
    rax = t230;

    // 0x1410b4dbc: mov r10, rax
    r10 = v10276;

    // 0x1410b4dbf: add r13, r8
    r13 = t231;

    // 0x1410b4dc6: imul rdx, rcx
    rdx = v10250;

    // 0x1410b4dd1: sub r14, rdx
    r14 = t232;

    // 0x1410b4dd4: add rdx, r8
    rdx = t233;

    // 0x1410b4de5: mov r13, qword ptr [rbp - 8]
    r13 = v9059;

    // 0x1410b4e08: imul r8, rcx
    r8 = v10384;

    // 0x1410b4e12: mov r13, qword ptr [rbp - 0x60]
    r13 = v8729;

    // 0x1410b4e1a: add rdx, rax
    rdx = v10420;

    // 0x1410b4e56: xor r11, rax
    r11 = v10491;

    // 0x1410b4e5d: mov rcx, r11
    rcx = v10500;

    // 0x1410b4e64: mov r9, r11
    r9 = v10500;

    // 0x1410b4ea3: mov r14, r13
    r14 = v10428;

    // 0x1410b4eb7: or r15, r12
    r15 = v10133;

    // 0x1410b4ec9: mov r9, qword ptr [rbp - 0x50]
    r9 = v9607;

    // 0x1410b4ecd: xor r9, rax
    r9 = v10657;

    // 0x1410b4ed4: mov rcx, r9
    rcx = v10668;

    // 0x1410b4edb: mov rdx, r9
    rdx = v10668;

    // 0x1410b4ee2: shr rdx, cl
    rdx = v10683;

    // 0x1410b4ee5: imul rdi, r8
    rdi = v10549;

    // 0x1410b4efb: mov rax, rdx
    rax = v10712;

    // 0x1410b4f18: mov rsi, qword ptr [rbp - 0x40]
    rsi = v9557;

    // 0x1410b4f1c: mov r9, rsi
    r9 = v10752;

    // 0x1410b4f1f: xor r9, r8
    r9 = v10750;

    // 0x1410b4f26: mov rcx, r9
    rcx = v10763;

    // 0x1410b4f2d: mov rax, r9
    rax = v10763;

    // 0x1410b4f41: mov r12, rsi
    r12 = v10752;

    // 0x1410b4f44: xor r12, r11
    r12 = v10792;

    // 0x1410b4f4b: mov rcx, r12
    rcx = v10803;

    // 0x1410b4f52: mov r13, r12
    r13 = v10803;

    // 0x1410b4f84: mov r11, rsi
    r11 = v10752;

    // 0x1410b4f87: xor r11, r8
    r11 = v10870;

    // 0x1410b4f8e: mov rcx, r11
    rcx = v10881;

    // 0x1410b4f95: mov r12, r11
    r12 = v10881;

    // 0x1410b4fb6: imul rbx, qword ptr [rbp - 0x28]
    rbx = v10742;

    // 0x1410b4fd6: mov r11, rsi
    r11 = v10752;

    // 0x1410b4fd9: xor r11, r9
    r11 = v10968;

    // 0x1410b4fe0: mov rcx, r11
    rcx = v10979;

    // 0x1410b4fe7: mov r12, r11
    r12 = v10979;

    // 0x1410b501a: mov r11, rcx
    r11 = v11050;

    // 0x1410b502e: xor rsi, r8
    rsi = v11070;

    // 0x1410b5035: mov rcx, rsi
    rcx = v11079;

    // 0x1410b503c: mov r15, rsi
    r15 = v11079;

    // 0x1410b5053: mov rax, r15
    rax = v11119;

    // 0x1410b5056: sub rax, rbx
    rax = v11134;

    // 0x1410b5070: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9085;

    // 0x1410b5077: mov rdi, rdx
    rdi = v11156;

    // 0x1410b5081: mov rcx, rdi
    rcx = v11167;

    // 0x1410b5088: mov rax, rdi
    rax = v11167;

    // 0x1410b509c: mov r12, rdx
    r12 = v11156;

    // 0x1410b509f: mov r9, rdx
    r9 = v11156;

    // 0x1410b50a9: mov rcx, r12
    rcx = v11209;

    // 0x1410b50b0: mov r13, r12
    r13 = v11209;

    // 0x1410b50cc: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8665;

    // 0x1410b50d0: mov rdx, r14
    rdx = v10608;

    // 0x1410b50e1: mov r10, rsi
    r10 = v11260;

    // 0x1410b50f2: sub r14, r11
    r14 = v11312;

    // 0x1410b5127: mov r12, r9
    r12 = v11200;

    // 0x1410b5131: mov rcx, r12
    rcx = v11382;

    // 0x1410b5138: mov r13, r12
    r13 = v11382;

    // 0x1410b5178: mov r12, r9
    r12 = v11200;

    // 0x1410b5182: mov rcx, r12
    rcx = v11478;

    // 0x1410b5189: mov r13, r12
    r13 = v11478;

    // 0x1410b51c8: mov rdi, rdx
    rdi = v11567;

    // 0x1410b51d5: mov r13, r9
    r13 = v11200;

    // 0x1410b51df: mov rcx, r13
    rcx = v11587;

    // 0x1410b51e6: mov rdx, r13
    rdx = v11587;

    // 0x1410b5207: sub rdx, rbx
    rdx = v11645;

    // 0x1410b520a: sub rdx, r10
    rdx = v11663;

    // 0x1410b5214: sub rdx, r14
    rdx = v11671;

    // 0x1410b5221: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v9098;

    // 0x1410b5228: mov rax, rsi
    rax = v11700;

    // 0x1410b5232: mov rcx, rax
    rcx = v11711;

    // 0x1410b5239: mov r12, rax
    r12 = v11711;

    // 0x1410b5240: shr r12, cl
    r12 = v11726;

    // 0x1410b5261: mov r13, rsi
    r13 = v11700;

    // 0x1410b526b: mov rcx, r13
    rcx = v11772;

    // 0x1410b5272: mov rax, r13
    rax = v11772;

    // 0x1410b52af: mov r12, rsi
    r12 = v11700;

    // 0x1410b52b9: mov rcx, r12
    rcx = v11864;

    // 0x1410b52c0: mov r13, r12
    r13 = v11864;

    // 0x1410b52f6: mov r12, rsi
    r12 = v11700;

    // 0x1410b5300: mov rcx, r12
    rcx = v11948;

    // 0x1410b5307: mov r13, r12
    r13 = v11948;

    // 0x1410b5311: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10286;

    // 0x1410b5315: mov r9, qword ptr [rbp - 0x68]
    r9 = v10557;

    // 0x1410b532f: mov r9, qword ptr [rbp - 0x60]
    r9 = v8729;

    // 0x1410b535b: mov r12, rsi
    r12 = v11700;

    // 0x1410b5365: mov rcx, r12
    rcx = v12066;

    // 0x1410b536c: mov rsi, r12
    rsi = v12066;

    // 0x1410b5376: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10328;

    // 0x1410b537d: mov r13, qword ptr [rbp - 0xe8]
    r13 = v10593;

    // 0x1410b5397: mov rax, rsi
    rax = v12119;

    // 0x1410b539a: sub rax, qword ptr [rbp - 8]
    rax = v12137;

    // 0x1410b539e: sub rax, qword ptr [rbp - 0x38]
    rax = v12139;

    // 0x1410b53a2: sub rax, r14
    rax = v12147;

    // 0x1410b53a5: sub rax, r10
    rax = v12155;

    // 0x1410b53bf: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v9111;

    // 0x1410b53c6: mov rax, rdi
    rax = v12183;

    // 0x1410b53d0: mov rcx, rax
    rcx = v12194;

    // 0x1410b53d7: mov r12, rax
    r12 = v12194;

    // 0x1410b53de: shr r12, cl
    r12 = v12209;

    // 0x1410b53ee: mov rax, rdi
    rax = v12183;

    // 0x1410b53f8: mov rcx, rax
    rcx = v12241;

    // 0x1410b53ff: mov rdx, rax
    rdx = v12241;

    // 0x1410b5406: shr rdx, cl
    rdx = v12256;

    // 0x1410b5443: mov rbx, rdi
    rbx = v12183;

    // 0x1410b544d: mov rcx, rbx
    rcx = v12346;

    // 0x1410b5454: mov r12, rbx
    r12 = v12346;

    // 0x1410b5487: mov r12, rdi
    r12 = v12183;

    // 0x1410b548a: mov r8, rdi
    r8 = v12183;

    // 0x1410b5494: mov rcx, r12
    rcx = v12432;

    // 0x1410b549b: mov r13, r12
    r13 = v12432;

    // 0x1410b54c9: mov rdi, rax
    rdi = v12500;

    // 0x1410b54d6: mov rbx, r8
    rbx = v12423;

    // 0x1410b54e0: mov rcx, rbx
    rcx = v12520;

    // 0x1410b54e7: mov r14, rbx
    r14 = v12520;

    // 0x1410b54fb: mov rax, r14
    rax = v12560;

    // 0x1410b54fe: sub rax, qword ptr [rbp - 8]
    rax = v12567;

    // 0x1410b5502: sub rax, qword ptr [rbp - 0x38]
    rax = v12569;

    // 0x1410b5506: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v11322;

    // 0x1410b550d: sub rax, rdx
    rax = v12577;

    // 0x1410b5510: sub rax, r10
    rax = v12587;

    // 0x1410b5513: sub rax, rsi
    rax = v12595;

    // 0x1410b5523: mov r12, qword ptr [rbp - 0xc0]
    r12 = v9020;

    // 0x1410b552a: add r11, r12
    r11 = v12621;

    // 0x1410b552d: add r11, rdx
    r11 = v12623;

    // 0x1410b5530: add r11, r10
    r11 = v12631;

    // 0x1410b5533: add r11, rsi
    r11 = v12639;

    // 0x1410b554b: add rax, rcx
    rax = v12657;

    // 0x1410b555c: mov r10, qword ptr [rbp - 0x30]
    r10 = v8665;

    // 0x1410b5563: mov rdx, qword ptr [rbp - 0x148]
    rdx = v9033;

    // 0x1410b556a: sub rdx, rax
    rdx = t234;

    // 0x1410b5577: add rcx, rdx
    rcx = t235;

    // 0x1410b557c: mov rsi, qword ptr [rbp - 0x108]
    rsi = v11028;

    // 0x1410b558d: mov rsi, qword ptr [rbp - 0x150]
    rsi = v9182;

    // 0x1410b5594: or rsi, qword ptr [rbp - 0x140]
    rsi = v9288;

    // 0x1410b559b: mov r8, qword ptr [rbp - 0x78]
    r8 = v8963;

    // 0x1410b559f: or r8, rsi
    r8 = v12750;

    // 0x1410b55a8: mov rsi, rdi
    rsi = v12507;

    // 0x1410b55ab: or rsi, qword ptr [rbp - 0x20]
    rsi = v12287;

    // 0x1410b55af: mov rdi, rsi
    rdi = v12775;

    // 0x1410b55b2: mov rbx, qword ptr [rbp - 0x40]
    rbx = v11268;

    // 0x1410b55b6: or rdi, rbx
    rdi = v12784;

    // 0x1410b55b9: mov r9, qword ptr [rbp - 0x18]
    r9 = v11616;

    // 0x1410b55bd: or r8, r9
    r8 = v12793;

    // 0x1410b55c0: or r8, rdi
    r8 = v12786;

    // 0x1410b55c3: or rdi, r9
    rdi = v12793;

    // 0x1410b55c6: or rdi, rdx
    rdi = v12766;

    // 0x1410b55c9: imul rdi, rcx
    rdi = v12722;

    // 0x1410b55da: add rcx, rdi
    rcx = t236;

    // 0x1410b55eb: add rax, qword ptr [rbp - 0x58]
    rax = t237;

    // 0x1410b55ef: mov r11, qword ptr [rbp - 0xa8]
    r11 = v11050;

    // 0x1410b55f6: or r8, r11
    r8 = v12866;

    // 0x1410b5607: add rax, r8
    rax = v12879;

    // 0x1410b560e: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v11536;

    // 0x1410b5621: mov rdi, qword ptr [rbp - 0x50]
    rdi = v9607;

    // 0x1410b5625: mov r9, qword ptr [rbp - 0x88]
    r9 = v9085;

    // 0x1410b5645: or rax, rsi
    rax = v12957;

    // 0x1410b5648: imul rax, rdi
    rax = v12917;

    // 0x1410b564c: mov r13, rax
    r13 = v12966;

    // 0x1410b5660: imul r8, qword ptr [rbp - 0x28]
    r8 = v12974;

    // 0x1410b5697: lea rax, [r8 + rcx]
    rax = v12982;

    // 0x1410b56a6: mov r10, qword ptr [rbp - 0xc8]
    r10 = v8742;

    // 0x1410b56ad: mov rdx, r10
    rdx = v13070;

    // 0x1410b56b0: sub rdx, rax
    rdx = t238;

    // 0x1410b56bd: mov rsi, r9
    rsi = v12915;

    // 0x1410b56c7: mov rcx, r9
    rcx = v13093;

    // 0x1410b56ce: mov rax, r9
    rax = v13093;

    // 0x1410b56d8: add r15, rdx
    r15 = t239;

    // 0x1410b56ec: mov rdi, rsi
    rdi = v13084;

    // 0x1410b56f6: mov rcx, rdi
    rcx = v13152;

    // 0x1410b56fd: mov r9, rdi
    r9 = v13152;

    // 0x1410b573b: mov edi, r10d
    rdi = t240;

    // 0x1410b573e: and edi, esi
    rdi = t241;

    // 0x1410b5740: lea r9d, [rdx + r10]
    r9 = t242;

    // 0x1410b5744: and r9d, esi
    r9 = t243;

    // 0x1410b5747: mov rax, r10
    rax = v13070;

    // 0x1410b574a: shr rax, 0x18
    rax = t244;

    // 0x1410b574e: mov r11d, eax
    r11 = t245;

    // 0x1410b5751: and r11d, esi
    r11 = t246;

    // 0x1410b5754: mov rcx, rdx
    rcx = v13210;

    // 0x1410b5760: seta bl
    rbx = t247;

    // 0x1410b576d: mov r13, qword ptr [rbp - 0x138]
    r13 = v10434;

    // 0x1410b5774: mov r12, qword ptr [rbp - 0x130]
    r12 = v10472;

    // 0x1410b577f: add ecx, ebx
    rcx = t248;

    // 0x1410b5781: add eax, ecx
    rax = t249;

    // 0x1410b5783: and esi, eax
    rsi = t250;

    // 0x1410b5785: shl rax, 0x18
    rax = t251;

    // 0x1410b5789: or r9, rax
    r9 = t252;

    // 0x1410b578c: shr r10, 0x30
    r10 = t253;

    // 0x1410b5794: add edx, r10d
    rdx = t254;

    // 0x1410b579c: mov r12, qword ptr [rbp - 0xd8]
    r12 = v8505;

    // 0x1410b57a3: mov rdi, qword ptr [rbp - 8]
    rdi = v12680;

    // 0x1410b57ab: mov rdi, qword ptr [rbp - 0x38]
    rdi = v12837;

    // 0x1410b57b4: mov rdi, qword ptr [rbp - 0x58]
    rdi = v12881;

    // 0x1410b57c0: seta al
    rax = t255;

    // 0x1410b57c3: mov rdi, qword ptr [rbp - 0x78]
    rdi = v13218;

    // 0x1410b57d7: sete sil
    rsi = t256;

    // 0x1410b57db: and esi, ebx
    rsi = t257;

    // 0x1410b57dd: or esi, eax
    rsi = t258;

    // 0x1410b57df: add esi, edx
    rsi = t259;

    // 0x1410b57eb: and rax, r9
    rax = t260;

    // 0x1410b57ee: shl rsi, 0x30
    rsi = t261;

    // 0x1410b57f2: add rax, rsi
    rax = t262;

    // 0x1410b57f5: mov rdx, qword ptr [rbp - 0x80]
    rdx = v13051;

    // 0x1410b57f9: add rdx, r15
    rdx = v13527;

    // 0x1410b5809: add rax, rcx
    rax = t263;

    // 0x1410b581c: sub rcx, rax
    rcx = v13555;

    // 0x1410b5824: sub r14, r15
    r14 = v13563;

    // 0x1410b5827: sub r14, rax
    r14 = v13587;

    // 0x1410b582a: sub r14, rcx
    r14 = v13595;

    // 0x1410b583a: mov r14, qword ptr [rbp - 0xc0]
    r14 = v9020;

    // 0x1410b5844: add r8, qword ptr [rbp - 0x28]
    r8 = v13623;

    // 0x1410b5848: add r8, r15
    r8 = v13631;

    // 0x1410b584b: add r8, rax
    r8 = v13639;

    // 0x1410b584e: add r8, rcx
    r8 = v13647;

    // 0x1410b5863: add rax, rdx
    rax = v13665;

    // 0x1410b586e: mov rax, qword ptr [rbp - 0x90]
    rax = v9072;

    // 0x1410b5899: mov rbx, qword ptr [rbp - 0x60]
    rbx = v8729;

    // 0x1410b58a9: mov r9, qword ptr [rbp - 0x30]
    r9 = v8665;

    // 0x1410b58cb: mov r11, qword ptr [rbp - 0xb0]
    r11 = v9098;

    // 0x1410b58da: mov r8, r9
    r8 = v13749;

    // 0x1410b5906: mov r15, qword ptr [rbp - 0xd0]
    r15 = v10227;

    // 0x1410b590d: imul r8, r15
    r8 = v13848;

    // 0x1410b5926: sub r8, rsi
    r8 = v13852;

    // 0x1410b5942: sub r8, r9
    r8 = v13870;

    // 0x1410b5952: mov rax, qword ptr [rbp - 0x18]
    rax = v11616;

    // 0x1410b5961: mov rdi, qword ptr [rbp - 0x120]
    rdi = v11840;

    // 0x1410b5978: sub r11, rax
    r11 = v13965;

    // 0x1410b597f: add rax, rdx
    rax = v13840;

    // 0x1410b5982: add r11, rax
    r11 = v13985;

    // 0x1410b5985: mov rax, r11
    rax = v13993;

    // 0x1410b59ad: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v9111;

    // 0x1410b59c6: mov rcx, rdi
    rcx = v14040;

    // 0x1410b59c9: mov rax, rdi
    rax = v14040;

    // 0x1410b59d8: mov rax, rdi
    rax = v14040;

    // 0x1410b5a17: imul rax, r15
    rax = v14142;

    // 0x1410b5a1b: sub r8, r10
    r8 = v13907;

    // 0x1410b5a30: sub r8, rcx
    r8 = v14148;

    // 0x1410b5a4c: add rax, rsi
    rax = v14192;

    // 0x1410b5a4f: add rax, r9
    rax = v14200;

    // 0x1410b5a52: add rax, r10
    rax = v14208;

    // 0x1410b5a55: add rax, rcx
    rax = v14216;

    // 0x1410b5a58: add rax, rdx
    rax = v14224;

    // 0x1410b5a73: pop rbp
    rbp = v7869;

    // 0x142ab1e89: mov rbp, rsp
    rbp = v14271;

    // 0x142ab1e93: mov r8, qword ptr [r12 + 0xa8]
    r8 = v8147;

    // 0x142ab1e9b: mov r11, qword ptr [r12 + 0x198]
    r11 = v13677;

    // 0x142ab1edd: mov rdi, rsi
    rdi = v14353;

    // 0x142ab1ee7: mov rsi, rax
    rsi = v14357;

    // 0x142ab1f01: mov rsi, rdx
    rsi = v14390;

    // 0x142ab1f04: imul rsi, rdi
    rsi = v14398;

    // 0x142ab1f08: mov r13, rdi
    r13 = v14355;

    // 0x142ab1f1f: mov r10, r9
    r10 = v14423;

    // 0x142ab1f42: imul r9, r10
    r9 = v14454;

    // 0x142ab1f46: mov r15, r10
    r15 = v14425;

    // 0x142ab1f59: mov r14, qword ptr [r12 + 0x88]
    r14 = v13434;

    // 0x142ab1f76: mov rbx, r10
    rbx = v14498;

    // 0x142ab1f82: add rcx, rdx
    rcx = v14538;

    // 0x142ab1fbe: imul rdx, r15
    rdx = v14590;

    // 0x142ab1fd9: mov rsi, qword ptr [r12]
    rsi = v13408;

    // 0x142ab1fe4: mov rsi, qword ptr [r12 + 8]
    rsi = v13421;

    // 0x142ab1fed: mov rsi, qword ptr [r12 + 0x30]
    rsi = v7601;

    // 0x142ab1ff6: mov r8, qword ptr [r12 + 0xc0]
    r8 = v8222;

    // 0x142ab2005: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v7784;

    // 0x142ab2014: mov r14, qword ptr [r12 + 0xf0]
    r14 = v13449;

    // 0x142ab201c: mov rdi, qword ptr [r12 + 0x120]
    rdi = v7869;

    // 0x142ab2024: mov rsi, qword ptr [r12 + 0x170]
    rsi = v7817;

    // 0x142ab204e: sub r8, rdi
    r8 = t264;

    // 0x142ab205e: add rdx, r8
    rdx = t265;

    // 0x142ab2061: sub rdx, r10
    rdx = t266;

    // 0x142ab206e: add rcx, rdx
    rcx = t267;

    // 0x142ab2071: imul rcx, r13
    rcx = v14781;

    // 0x142ab2085: sub rdx, rcx
    rdx = t268;

    // 0x142ab2092: add rsi, rdx
    rsi = t269;

    // 0x142ab2095: imul rsi, r15
    rsi = v14820;

    // 0x142ab2099: add r10, rdi
    r10 = t270;

    // 0x142ab20a3: sub rax, r10
    rax = t271;

    // 0x142ab20a6: sub rax, rcx
    rax = t272;

    // 0x142ab20a9: sub rax, rsi
    rax = t273;

    // 0x142ab20b6: add rdx, rax
    rdx = t274;

    // 0x142ab20b9: add r10, rcx
    r10 = t275;

    // 0x142ab20bc: add r10, rsi
    r10 = t276;

    // 0x142ab20c3: add r10, rdx
    r10 = v14893;

    // 0x142ab20d3: add rax, r8
    rax = t277;

    // 0x142ab20e3: sub rax, rcx
    rax = t278;

    // 0x142ab20f0: add r9, rax
    r9 = t279;

    // 0x142ab20f3: imul r9, r13
    r9 = v14949;

    // 0x142ab20f7: add r9, rcx
    r9 = t280;

    // 0x142ab2107: sub rax, r9
    rax = t281;

    // 0x142ab2114: add rcx, rax
    rcx = t282;

    // 0x142ab2117: mov rsi, r15
    rsi = v14466;

    // 0x142ab211a: imul rcx, r15
    rcx = v14988;

    // 0x142ab212b: sub rax, r9
    rax = t283;

    // 0x142ab212e: sub rax, rcx
    rax = t284;

    // 0x142ab213b: add rdx, rax
    rdx = t285;

    // 0x142ab213e: add r9, rdi
    r9 = t286;

    // 0x142ab2141: add r9, rcx
    r9 = t287;

    // 0x142ab214c: add r9, rdx
    r9 = v15045;

    // 0x142ab2179: imul rdi, r13
    rdi = v15104;

    // 0x142ab217d: mov r15, r13
    r15 = v14404;

    // 0x142ab21a0: imul rcx, rsi
    rcx = v15145;

    // 0x142ab21d3: add rdi, rdx
    rdi = v15211;

    // 0x142ab2208: imul r8, r13
    r8 = v15281;

    // 0x142ab2230: mov rax, r14
    rax = v14707;

    // 0x142ab2260: add r11, rcx
    r11 = v15350;

    // 0x142ab2263: imul rbx, rsi
    rbx = v15320;

    // 0x142ab229c: mov rcx, r11
    rcx = v15369;

    // 0x142ab22a9: mov rsi, r11
    rsi = v15369;

    // 0x142ab22db: mov r12, r11
    r12 = v15369;

    // 0x142ab2352: mov rdx, qword ptr [rbp - 0x90]
    rdx = v14681;

    // 0x142ab2383: mov r8, rcx
    r8 = v15790;

    // 0x142ab2390: mov rsi, rdi
    rsi = v15680;

    // 0x142ab2393: xor rsi, rdx
    rsi = v15800;

    // 0x142ab239a: mov rcx, rsi
    rcx = v15811;

    // 0x142ab23a1: mov r9, rsi
    r9 = v15811;

    // 0x142ab23b0: add r8, rax
    r8 = v15798;

    // 0x142ab23cb: mov rdx, rdi
    rdx = v15680;

    // 0x142ab23ce: mov r11, rdi
    r11 = v15680;

    // 0x142ab23d1: xor rdx, rax
    rdx = v15874;

    // 0x142ab23d8: mov rcx, rdx
    rcx = v15887;

    // 0x142ab23df: mov r8, rdx
    r8 = v15887;

    // 0x142ab23f3: xor rdi, rsi
    rdi = v15916;

    // 0x142ab23fa: mov rcx, rdi
    rcx = v15925;

    // 0x142ab2401: mov r10, rdi
    r10 = v15925;

    // 0x142ab240b: mov rcx, r8
    rcx = v15909;

    // 0x142ab2455: mov rsi, r11
    rsi = v15878;

    // 0x142ab2458: xor rsi, rax
    rsi = v16038;

    // 0x142ab245f: mov rcx, rsi
    rcx = v16049;

    // 0x142ab2466: mov rdi, rsi
    rdi = v16049;

    // 0x142ab24a1: mov rsi, r11
    rsi = v15878;

    // 0x142ab24a4: xor rsi, rdx
    rsi = v16137;

    // 0x142ab24ab: mov rcx, rsi
    rcx = v16148;

    // 0x142ab24b2: mov rdi, rsi
    rdi = v16148;

    // 0x142ab24e5: mov r10, rcx
    r10 = v16225;

    // 0x142ab24f6: mov rdx, r11
    rdx = v15878;

    // 0x142ab24f9: xor rdx, rax
    rdx = v16245;

    // 0x142ab2500: mov rcx, rdx
    rcx = v16256;

    // 0x142ab2507: mov r9, rdx
    r9 = v16256;

    // 0x142ab251e: mov rdi, r11
    rdi = v15878;

    // 0x142ab2521: xor rdi, rsi
    rdi = v16292;

    // 0x142ab2528: mov rcx, rdi
    rcx = v16303;

    // 0x142ab252f: mov rdx, rdi
    rdx = v16303;

    // 0x142ab2551: mov rsi, r11
    rsi = v15878;

    // 0x142ab2554: xor rsi, rax
    rsi = v16354;

    // 0x142ab255b: mov rcx, rsi
    rcx = v16365;

    // 0x142ab2562: mov rdi, rsi
    rdi = v16365;

    // 0x142ab25a2: mov rbx, qword ptr [rbp - 0x18]
    rbx = v14295;

    // 0x142ab25b9: sub r10, r8
    r10 = v16478;

    // 0x142ab25bc: imul r10, rax
    r10 = v16480;

    // 0x142ab25c0: mov rax, rcx
    rax = v16396;

    // 0x142ab25d3: mov rsi, r11
    rsi = v15878;

    // 0x142ab25da: xor rsi, rdx
    rsi = v16503;

    // 0x142ab25e1: mov rcx, rsi
    rcx = v16525;

    // 0x142ab25e8: mov rdi, rsi
    rdi = v16525;

    // 0x142ab2621: mov r15, rcx
    r15 = v16605;

    // 0x142ab2632: mov rdx, r11
    rdx = v15878;

    // 0x142ab2635: xor rdx, rax
    rdx = v16625;

    // 0x142ab263c: mov rcx, rdx
    rcx = v16636;

    // 0x142ab2643: mov rsi, rdx
    rsi = v16636;

    // 0x142ab265e: add r10, r8
    r10 = v16488;

    // 0x142ab2661: mov rax, rsi
    rax = v16676;

    // 0x142ab267e: mov rdi, qword ptr [rbp - 0x68]
    rdi = v14707;

    // 0x142ab2682: mov rdx, rdi
    rdx = v16724;

    // 0x142ab2685: xor rdx, rax
    rdx = v16722;

    // 0x142ab268c: mov rcx, rdx
    rcx = v16735;

    // 0x142ab2693: mov r8, rdx
    r8 = v16735;

    // 0x142ab26a1: add rsi, r10
    rsi = v16694;

    // 0x142ab26a4: mov r10, rsi
    r10 = v16768;

    // 0x142ab26b8: mov rsi, rdi
    rsi = v16724;

    // 0x142ab26bb: mov r9, rdi
    r9 = v16724;

    // 0x142ab26be: xor rsi, rdx
    rsi = v16789;

    // 0x142ab26c5: mov rcx, rsi
    rcx = v16802;

    // 0x142ab26cc: mov rax, rsi
    rax = v16802;

    // 0x142ab26ea: mov rsi, rdi
    rsi = v16724;

    // 0x142ab26ed: xor rsi, rdx
    rsi = v16849;

    // 0x142ab26f4: mov rcx, rsi
    rcx = v16860;

    // 0x142ab26fb: mov rdi, rsi
    rdi = v16860;

    // 0x142ab272b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v14996;

    // 0x142ab2746: imul r15, rdx
    r15 = v16938;

    // 0x142ab275d: mov rdi, r9
    rdi = v16793;

    // 0x142ab2760: mov rsi, r9
    rsi = v16793;

    // 0x142ab2763: xor rsi, rdx
    rsi = v16979;

    // 0x142ab276a: mov rcx, rsi
    rcx = v16992;

    // 0x142ab2771: mov r9, rsi
    r9 = v16992;

    // 0x142ab279f: mov r11, rcx
    r11 = v17055;

    // 0x142ab27b0: mov rdx, rdi
    rdx = v16981;

    // 0x142ab27b3: xor rdx, rax
    rdx = v17075;

    // 0x142ab27ba: mov rcx, rdx
    rcx = v17086;

    // 0x142ab27c1: mov rsi, rdx
    rsi = v17086;

    // 0x142ab27dc: mov rax, rsi
    rax = v17126;

    // 0x142ab27e2: mov rdi, r10
    rdi = v16776;

    // 0x142ab2806: mov r12, qword ptr [rbp - 0x88]
    r12 = v14485;

    // 0x142ab280d: mov rsi, r12
    rsi = v17187;

    // 0x142ab2817: mov rcx, rsi
    rcx = v17198;

    // 0x142ab281e: mov rax, rsi
    rax = v17198;

    // 0x142ab2832: mov r10, r12
    r10 = v17187;

    // 0x142ab283c: mov rcx, r10
    rcx = v17238;

    // 0x142ab2843: mov r13, r10
    r13 = v17238;

    // 0x142ab2875: mov rsi, r12
    rsi = v17187;

    // 0x142ab287f: mov rcx, rsi
    rcx = v17316;

    // 0x142ab2886: mov r8, rsi
    r8 = v17316;

    // 0x142ab28ab: mov r11, qword ptr [rbp - 8]
    r11 = v14520;

    // 0x142ab28b2: lea r9, [r15 + r14]
    r9 = v16959;

    // 0x142ab28e1: mov r8, r12
    r8 = v17187;

    // 0x142ab28e4: mov rdi, r12
    rdi = v17187;

    // 0x142ab28ee: mov rcx, r8
    rcx = v17444;

    // 0x142ab28f5: mov r10, r8
    r10 = v17444;

    // 0x142ab2909: mov rbx, qword ptr [rbp - 0x28]
    rbx = v15223;

    // 0x142ab290d: mov r12, qword ptr [rbp - 0xa8]
    r12 = v15844;

    // 0x142ab2951: mov rcx, rdi
    rcx = v17547;

    // 0x142ab2958: mov r8, rdi
    r8 = v17547;

    // 0x142ab2976: sub r8, r14
    r8 = v17602;

    // 0x142ab2979: sub r8, rax
    r8 = v17610;

    // 0x142ab2990: add r9, rax
    r9 = v17636;

    // 0x142ab2997: mov r11, rsi
    r11 = v17531;

    // 0x142ab29a7: add r9, rcx
    r9 = v17660;

    // 0x142ab29ae: mov rdi, qword ptr [rbp - 0x30]
    rdi = v14655;

    // 0x142ab29b2: mov rbx, qword ptr [rbp - 0x70]
    rbx = v15665;

    // 0x142ab29b6: sub rdi, rbx
    rdi = v17687;

    // 0x142ab29b9: mov r9, qword ptr [rbp - 0x18]
    r9 = v14295;

    // 0x142ab29c6: mov r12, rbx
    r12 = v17689;

    // 0x142ab29cc: mov r10, qword ptr [rbp - 0x40]
    r10 = v16225;

    // 0x142ab29d0: mov rdx, r10
    rdx = v17727;

    // 0x142ab29db: mov r15, rbx
    r15 = v17689;

    // 0x142ab29de: sub r12, rax
    r12 = v17720;

    // 0x142ab29e1: mov r8, qword ptr [rbp - 0x10]
    r8 = v16460;

    // 0x142ab29e9: add rdx, r12
    rdx = v17749;

    // 0x142ab29ec: sub rdi, rdx
    rdi = v17691;

    // 0x142ab29ef: mov rsi, rdi
    rsi = v17761;

    // 0x142ab29f2: mov r13, qword ptr [rbp - 0x60]
    r13 = v16605;

    // 0x142ab29fa: mov rbx, qword ptr [rbp - 0x20]
    rbx = v17055;

    // 0x142ab29fe: or rbx, qword ptr [rbp - 0x80]
    rbx = v16946;

    // 0x142ab2a02: mov rcx, qword ptr [rbp - 0x78]
    rcx = v15878;

    // 0x142ab2a06: sub rcx, rdx
    rcx = v17786;

    // 0x142ab2a09: add rdx, rsi
    rdx = v17773;

    // 0x142ab2a13: sub rcx, r15
    rcx = v17788;

    // 0x142ab2a16: sub rcx, rsi
    rcx = v17816;

    // 0x142ab2a19: sub rcx, rdx
    rcx = v17824;

    // 0x142ab2a1c: add rdx, rsi
    rdx = v17773;

    // 0x142ab2a1f: add r12, rax
    r12 = v17735;

    // 0x142ab2a22: mov rax, rdi
    rax = v17761;

    // 0x142ab2a25: sub rax, rdx
    rax = v17856;

    // 0x142ab2a28: add r12, rdx
    r12 = v17840;

    // 0x142ab2a2b: mov r15, qword ptr [rbp - 0x58]
    r15 = v17405;

    // 0x142ab2a33: sub rax, rcx
    rax = v17858;

    // 0x142ab2a36: add r12, rcx
    r12 = v17876;

    // 0x142ab2a3d: mov r14, r11
    r14 = v17656;

    // 0x142ab2a44: add r12, rax
    r12 = v17896;

    // 0x142ab2a54: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14668;

    // 0x142ab2a58: sub rdx, rdi
    rdx = t288;

    // 0x142ab2a65: add rax, rdx
    rax = t289;

    // 0x142ab2a68: mov rdx, r10
    rdx = v17727;

    // 0x142ab2a7c: mov r11, r9
    r11 = v17699;

    // 0x142ab2a7f: add rdi, rdx
    rdi = v17923;

    // 0x142ab2a92: imul rcx, r8
    rcx = v17985;

    // 0x142ab2a96: mov r10, r8
    r10 = v17747;

    // 0x142ab2a99: add rdx, rcx
    rdx = v17993;

    // 0x142ab2a9c: sub rax, rdx
    rax = t290;

    // 0x142ab2a9f: mov rdx, rax
    rdx = v18007;

    // 0x142ab2aa2: mov r9, r13
    r9 = v17771;

    // 0x142ab2abc: sub rsi, rdx
    rsi = v18040;

    // 0x142ab2acf: sub rax, rdx
    rax = v18007;

    // 0x142ab2ad2: add rcx, rdx
    rcx = v18066;

    // 0x142ab2ad9: imul r8, rbx
    r8 = v18058;

    // 0x142ab2add: sub rax, r8
    rax = t291;

    // 0x142ab2af0: mov r11, r14
    r11 = v17900;

    // 0x142ab2af3: or r11, r15
    r11 = v17874;

    // 0x142ab2afa: add rdx, rax
    rdx = v18123;

    // 0x142ab2b01: mov rax, qword ptr [rbp - 0x88]
    rax = v14485;

    // 0x142ab2b1c: mov r13, qword ptr [rbp - 0x40]
    r13 = v16225;

    // 0x142ab2b20: mov r14, r13
    r14 = v18183;

    // 0x142ab2b23: or r14, r10
    r14 = v17997;

    // 0x142ab2b26: or r14, r9
    r14 = v18187;

    // 0x142ab2b29: imul r14, rax
    r14 = v18175;

    // 0x142ab2b2d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v14590;

    // 0x142ab2b41: imul rcx, rbx
    rcx = v18207;

    // 0x142ab2b4f: add r14, rax
    r14 = v18243;

    // 0x142ab2b60: mov r10, qword ptr [rbp - 0x108]
    r10 = v14694;

    // 0x142ab2b81: mov r8, qword ptr [rbp - 0x70]
    r8 = v15665;

    // 0x142ab2b8b: mov rcx, r8
    rcx = v18298;

    // 0x142ab2bd4: or r8, rbx
    r8 = v18416;

    // 0x142ab2c29: add rax, rcx
    rax = v18547;

    // 0x142ab2c2c: add r9, r13
    r9 = v18265;

    // 0x142ab2c35: imul rax, qword ptr [rbp - 0x10]
    rax = v18573;

    // 0x142ab2c3a: add r13, rax
    r13 = v18581;

    // 0x142ab2c40: mov rcx, r10
    rcx = v18593;

    // 0x142ab2c43: mov r13, qword ptr [rbp - 0x60]
    r13 = v16605;

    // 0x142ab2c55: mov rdi, qword ptr [rbp - 0x18]
    rdi = v14295;

    // 0x142ab2c62: sub rdx, rcx
    rdx = v18628;

    // 0x142ab2c72: mov rbx, qword ptr [rbp - 0x30]
    rbx = v17779;

    // 0x142ab2c7a: sub r10, rcx
    r10 = v18593;

    // 0x142ab2c7d: sub r10, rsi
    r10 = v18660;

    // 0x142ab2c87: add rax, rcx
    rax = v18680;

    // 0x142ab2c8a: add rax, rsi
    rax = v18688;

    // 0x142ab2c9a: add r9, r10
    r9 = v18676;

    // 0x142ab2c9d: mov rdx, rdi
    rdx = v18611;

    // 0x142ab2cb1: mov rdi, qword ptr [rbp - 0x68]
    rdi = v14707;

    // 0x142ab2ccb: mov rsi, qword ptr [rbp - 0x120]
    rsi = v14323;

    // 0x142ab2cd2: or rcx, rsi
    rcx = v18766;

    // 0x142ab2cd5: or rcx, rbx
    rcx = v18654;

    // 0x142ab2cd8: mov r10, rbx
    r10 = v18654;

    // 0x142ab2cdb: or rcx, r13
    rcx = v18775;

    // 0x142ab2cde: imul rcx, rdi
    rcx = v18749;

    // 0x142ab2ce5: mov r11, qword ptr [rbp - 0xd8]
    r11 = v15724;

    // 0x142ab2cf5: mov r15, qword ptr [rbp - 0x58]
    r15 = v17405;

    // 0x142ab2cfd: sub rdi, r11
    rdi = v18821;

    // 0x142ab2d00: add r11, rax
    r11 = v18795;

    // 0x142ab2d10: mov r8, qword ptr [rbp - 0x28]
    r8 = v17656;

    // 0x142ab2d18: add rax, rdi
    rax = v18863;

    // 0x142ab2d1b: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v16581;

    // 0x142ab2d29: mov rdx, qword ptr [rbp - 0x118]
    rdx = v14711;

    // 0x142ab2d30: mov rbx, qword ptr [rbp - 0x78]
    rbx = v15878;

    // 0x142ab2d34: sub rbx, rdx
    rbx = v18886;

    // 0x142ab2d3e: mov r11, qword ptr [rbp - 0x100]
    r11 = v13406;

    // 0x142ab2d45: mov rcx, qword ptr [rbp - 8]
    rcx = v17668;

    // 0x142ab2d50: mov rcx, qword ptr [rbp - 0x38]
    rcx = v18144;

    // 0x142ab2d79: mov r14, qword ptr [rbp - 0x10]
    r14 = v16460;

    // 0x142ab2d82: mov rcx, rsi
    rcx = v18766;

    // 0x142ab2da1: mov rsi, qword ptr [rbp - 0x110]
    rsi = v14709;

    // 0x142ab2da8: sub rsi, rdx
    rsi = v19042;

    // 0x142ab2dab: add rsi, rcx
    rsi = t292;

    // 0x142ab2dae: sub rsi, rax
    rsi = v19052;

    // 0x142ab2dbb: add rcx, rsi
    rcx = t293;

    // 0x142ab2dc2: add rcx, rax
    rcx = v19029;

    // 0x142ab2dc5: add rdx, rcx
    rdx = v19082;

    // 0x142ab2dcb: mov rbx, r8
    rbx = v18861;

    // 0x142ab2dd2: add rcx, rdx
    rcx = v19090;

    // 0x142ab2de6: mov rsi, qword ptr [rbp - 0x98]
    rsi = v14642;

    // 0x142ab2dfb: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v17126;

    // 0x142ab2e05: sub rdx, rax
    rdx = v19157;

    // 0x142ab2e1f: add rdx, rax
    rdx = v19183;

    // 0x142ab2e22: mov r9, qword ptr [rbp - 0x20]
    r9 = v17055;

    // 0x142ab2e2a: add rdx, rcx
    rdx = v19185;

    // 0x142ab2e7b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v16225;

    // 0x142ab2e9b: add rcx, rdx
    rcx = v19287;

    // 0x142ab2e9e: imul rcx, r14
    rcx = v19289;

    // 0x142ab2eb6: sub rdx, rsi
    rdx = v19301;

    // 0x142ab2ec6: imul rdi, qword ptr [rbp - 0x80]
    rdi = v19333;

    // 0x142ab2ee6: sub rdx, r8
    rdx = v19345;

    // 0x142ab2efa: sub rdx, r9
    rdx = v19375;

    // 0x142ab2f0e: add rax, qword ptr [rbp - 0x90]
    rax = v14681;

    // 0x142ab2f18: add rax, rsi
    rax = v19427;

    // 0x142ab2f1e: add rax, r8
    rax = v19443;

    // 0x142ab2f21: add rax, r9
    rax = v19451;

    // 0x142ab2f24: add rax, r10
    rax = v19459;

    // 0x142ab2f38: mov r12, r11
    r12 = v18903;

    // 0x142ab2f42: pop rbp
    rbp = v14266;

    // 0x1404245b4: mov rsp, r12
    rsp = v19493;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v17913;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v18929;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7878;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7884;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v18255;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v18714;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v18867;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7881;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7887;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7633;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7869;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7810;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8235;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7872;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v19112;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401bd28e: mov r14, r9
    r14 = v19551;

    // 0x1401bd291: mov rax, rcx
    rax = v19521;

    // 0x1401bd294: mov rbp, qword ptr [rsp + 0xb0]
    rbp = v14634;

    // 0x1401bd2a6: mov r13, rbp
    r13 = v19707;

    // 0x1401bd2ad: mov r10, r13
    r10 = v19713;

    // 0x1401bd2b4: mov rcx, r13
    rcx = v19713;

    // 0x1401bd2bb: shr r10, cl
    r10 = v19719;

    // 0x1401bd5dd: pop rbx
    rbx = v19571;

    // 0x1401bd5de: pop rbp
    rbp = v19563;

    // 0x1401bd5df: pop rdi
    rdi = v19573;

    // 0x1401bd5e0: pop rsi
    rsi = v19541;

    // 0x1401bd5e1: pop r12
    r12 = v19531;

    // 0x1401bd5e3: pop r13
    r13 = v19555;

    // 0x1401bd5e5: pop r14
    r14 = v19533;

    // 0x1401bd5e7: pop r15
    r15 = v19557;

    // 0x14038d0ae: pop rax
    rax = v19786;

    // 0x14038d0c9: pop rax
    rax = v20043;

    // 0x14038d18b: pop rbx
    rbx = v19796;

    // 0x14038d18c: pop rax
    rax = v20090;

    // 0x140172330: mov rax, qword ptr [r12]
    rax = v20439;

    // 0x140773025: sub rsp, 0xc8
    rsp = 0x7fff001fed68;

    // 0x14077302c: mov rcx, qword ptr [r12 + 0x150]
    rcx = v20165;

    // 0x14077303e: mov rdx, rcx
    rdx = v20591;

    // 0x140773041: mov r10, rcx
    r10 = v20591;

    // 0x140773044: xor rdx, rax
    rdx = t294;

    // 0x140773047: imul rdx, rax
    rdx = t295;

    // 0x14077304b: mov rcx, rdx
    rcx = v20606;

    // 0x14077304e: shr rcx, 0x3c
    rcx = t296;

    // 0x140773052: mov rsi, rdx
    rsi = v20606;

    // 0x140773055: shr rsi, 0x20
    rsi = t297;

    // 0x140773059: shr rsi, cl
    rsi = t298;

    // 0x14077305c: xor rsi, rdx
    rsi = t299;

    // 0x14077305f: mov r8, rsi
    r8 = v20635;

    // 0x14077306c: mov rdi, r10
    rdi = v20597;

    // 0x14077306f: xor rdi, rsi
    rdi = t300;

    // 0x140773072: imul rdi, rsi
    rdi = t301;

    // 0x140773076: mov rcx, rdi
    rcx = v20655;

    // 0x140773079: shr rcx, 0x3c
    rcx = t302;

    // 0x14077307d: mov rdx, rdi
    rdx = v20655;

    // 0x140773080: shr rdx, 0x20
    rdx = t303;

    // 0x140773084: shr rdx, cl
    rdx = t304;

    // 0x140773087: imul r8, rax
    r8 = t305;

    // 0x14077308b: xor rdx, rdi
    rdx = t306;

    // 0x14077308e: imul rdx, rsi
    rdx = t307;

    // 0x140773092: xor r8, rdx
    r8 = t308;

    // 0x140773095: mov r9, r8
    r9 = v20699;

    // 0x1407730aa: mov rdi, r10
    rdi = v20597;

    // 0x1407730ad: xor rdi, rsi
    rdi = t309;

    // 0x1407730b0: imul rdi, rsi
    rdi = t310;

    // 0x1407730b4: mov rcx, rdi
    rcx = v20730;

    // 0x1407730b7: shr rcx, 0x3c
    rcx = t311;

    // 0x1407730bb: mov r8, rdi
    r8 = v20730;

    // 0x1407730be: shr r8, 0x20
    r8 = t312;

    // 0x1407730c2: shr r8, cl
    r8 = t313;

    // 0x1407730cf: add rax, r9
    rax = t314;

    // 0x1407730d2: xor r8, rdi
    r8 = t315;

    // 0x1407730d5: imul r8, rsi
    r8 = t316;

    // 0x1407730d9: xor r8, rdx
    r8 = t317;

    // 0x1407730e6: xor rcx, r8
    rcx = t318;

    // 0x1407730e9: mov r9, rcx
    r9 = v20789;

    // 0x140773106: mov rdi, r10
    rdi = v20597;

    // 0x140773109: xor rdi, rsi
    rdi = t319;

    // 0x14077310c: imul rdi, rsi
    rdi = t320;

    // 0x140773110: mov rcx, rdi
    rcx = v20831;

    // 0x140773113: shr rcx, 0x3c
    rcx = t321;

    // 0x140773117: mov r8, rdi
    r8 = v20831;

    // 0x14077311a: shr r8, 0x20
    r8 = t322;

    // 0x14077311e: shr r8, cl
    r8 = t323;

    // 0x140773121: xor r8, rdi
    r8 = t324;

    // 0x140773124: imul r8, rsi
    r8 = t325;

    // 0x140773128: xor r8, rdx
    r8 = t326;

    // 0x140773135: xor rcx, r8
    rcx = t327;

    // 0x140773142: or rcx, r9
    rcx = t328;

    // 0x140773145: sete sil
    rsi = t329;

    // 0x140773153: mov r8, r10
    r8 = v20597;

    // 0x140773156: xor r8, rdi
    r8 = t330;

    // 0x140773159: imul r8, rdi
    r8 = t331;

    // 0x14077315d: mov rcx, r8
    rcx = v20925;

    // 0x140773160: shr rcx, 0x3c
    rcx = t332;

    // 0x140773164: mov r9, r8
    r9 = v20925;

    // 0x140773167: shr r9, 0x20
    r9 = t333;

    // 0x14077316b: shr r9, cl
    r9 = t334;

    // 0x14077316e: mov r10, qword ptr [r12 + 0xc0]
    r10 = v20152;

    // 0x140773176: xor r9, r8
    r9 = t335;

    // 0x140773179: imul r9, rdi
    r9 = t336;

    // 0x14077317d: xor r9, rdx
    r9 = t337;

    // 0x14077318a: xor rcx, r9
    rcx = t338;

    // 0x14077319a: sete cl
    rcx = t339;

    // 0x14077319d: and ecx, esi
    rcx = t340;

    // 0x1407731a4: imul rax, rcx
    rax = t341;

    // 0x1407731a8: mov r8, qword ptr [r12 + 0x1b0]
    r8 = v20532;

    // 0x14077322c: sub rdx, rax
    rdx = t342;

    // 0x14077322f: imul rdx, rcx
    rdx = v21188;

    // 0x140773233: mov r10, rdx
    r10 = v21196;

    // 0x140773245: mov r9, r8
    r9 = v21021;

    // 0x140773248: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v20168;

    // 0x14077325f: mov rdi, rcx
    rdi = v21221;

    // 0x140773262: mov r8, rcx
    r8 = v21221;

    // 0x140773265: xor rdi, rsi
    rdi = v21227;

    // 0x14077326c: mov rcx, rdi
    rcx = v21240;

    // 0x140773273: mov rdx, rdi
    rdx = v21240;

    // 0x14077327d: add r10, rax
    r10 = t343;

    // 0x140773280: mov r14, r10
    r14 = v21269;

    // 0x140773294: mov rsi, r8
    rsi = v21231;

    // 0x140773297: xor rsi, rax
    rsi = v21290;

    // 0x14077329e: mov rcx, rsi
    rcx = v21301;

    // 0x1407732a5: mov rdi, rsi
    rdi = v21301;

    // 0x1407732c3: mov rsi, r8
    rsi = v21231;

    // 0x1407732c6: mov r10, r8
    r10 = v21231;

    // 0x1407732c9: xor rsi, rax
    rsi = v21348;

    // 0x1407732d0: mov rcx, rsi
    rcx = v21361;

    // 0x1407732d7: mov r8, rsi
    r8 = v21361;

    // 0x140773312: mov rdi, r10
    rdi = v21352;

    // 0x14077331a: xor rdi, rsi
    rdi = v21433;

    // 0x140773321: mov rcx, rdi
    rcx = v21455;

    // 0x140773328: mov r8, rdi
    r8 = v21455;

    // 0x14077334c: mov r11, r9
    r11 = v21219;

    // 0x140773360: sub rdi, r14
    rdi = t344;

    // 0x140773363: imul rdi, rsi
    rdi = v21535;

    // 0x140773367: mov r9, rdi
    r9 = v21543;

    // 0x14077337e: mov rsi, r10
    rsi = v21352;

    // 0x140773381: xor rsi, rax
    rsi = v21565;

    // 0x140773388: mov rcx, rsi
    rcx = v21576;

    // 0x14077338f: mov rdi, rsi
    rdi = v21576;

    // 0x1407733ab: mov rdx, rdi
    rdx = v21616;

    // 0x1407733ae: sub rdx, r14
    rdx = t345;

    // 0x1407733b1: sub rdx, r9
    rdx = t346;

    // 0x1407733b4: mov r15, r9
    r15 = v21547;

    // 0x1407733b7: mov rax, qword ptr [r12 + 0x1a8]
    rax = v20517;

    // 0x1407733c9: mov rdi, rax
    rdi = v21654;

    // 0x1407733cc: mov r9, rax
    r9 = v21654;

    // 0x1407733d6: mov rcx, rdi
    rcx = v21669;

    // 0x1407733dd: mov rax, rdi
    rax = v21669;

    // 0x1407733f1: add rbp, rdx
    rbp = t347;

    // 0x140773405: mov rsi, r9
    rsi = v21660;

    // 0x14077340f: mov rcx, rsi
    rcx = v21730;

    // 0x140773416: mov rdi, rsi
    rdi = v21730;

    // 0x140773444: mov r13, r12
    r13 = v20435;

    // 0x140773454: mov r8, rdx
    r8 = v21836;

    // 0x140773466: mov rsi, r9
    rsi = v21660;

    // 0x140773470: mov rcx, rsi
    rcx = v21862;

    // 0x140773477: mov rdi, rsi
    rdi = v21862;

    // 0x1407734aa: mov rsi, r9
    rsi = v21660;

    // 0x1407734bc: mov rcx, rsi
    rcx = v21947;

    // 0x1407734c3: mov rdi, rsi
    rdi = v21947;

    // 0x1407734fd: mov rdi, r9
    rdi = v21660;

    // 0x140773507: mov rcx, rdi
    rcx = v22040;

    // 0x14077350e: mov r8, rdi
    r8 = v22040;

    // 0x140773527: mov rax, r8
    rax = v22080;

    // 0x14077352a: sub rax, r14
    rax = t348;

    // 0x14077352d: mov r10, r14
    r10 = v21277;

    // 0x140773530: mov rbx, r15
    rbx = v21652;

    // 0x140773533: sub rax, r15
    rax = t349;

    // 0x140773536: sub rax, rbp
    rax = v22112;

    // 0x140773543: add r14, rax
    r14 = t350;

    // 0x140773565: mov rdi, r11
    rdi = v21513;

    // 0x14077356c: mov r8, qword ptr [r13 + 0x50]
    r8 = v19814;

    // 0x14077357a: mov rdx, r8
    rdx = v22183;

    // 0x14077357d: xor rdx, r9
    rdx = t351;

    // 0x140773580: imul rdx, r9
    rdx = t352;

    // 0x140773584: mov rcx, rdx
    rcx = v22196;

    // 0x140773587: shr rcx, 0x3c
    rcx = t353;

    // 0x14077358b: mov rax, rdx
    rax = v22196;

    // 0x14077358e: shr rax, 0x20
    rax = t354;

    // 0x140773592: shr rax, cl
    rax = t355;

    // 0x140773595: xor rax, rdx
    rax = t356;

    // 0x1407735a2: mov rdx, r8
    rdx = v22183;

    // 0x1407735a5: xor rdx, r11
    rdx = t357;

    // 0x1407735a8: imul rdx, r11
    rdx = t358;

    // 0x1407735ac: mov rcx, rdx
    rcx = v22243;

    // 0x1407735af: shr rcx, 0x3c
    rcx = t359;

    // 0x1407735b3: mov rsi, rdx
    rsi = v22243;

    // 0x1407735b6: shr rsi, 0x20
    rsi = t360;

    // 0x1407735ba: shr rsi, cl
    rsi = t361;

    // 0x1407735bd: imul rax, r9
    rax = t362;

    // 0x1407735c1: xor rsi, rdx
    rsi = t363;

    // 0x1407735c4: imul rsi, r11
    rsi = t364;

    // 0x1407735c8: xor rax, rsi
    rax = t365;

    // 0x1407735d5: mov r11, r8
    r11 = v22183;

    // 0x1407735d8: xor r11, rdx
    r11 = t366;

    // 0x1407735db: imul r11, rdx
    r11 = t367;

    // 0x1407735df: mov rcx, r11
    rcx = v22305;

    // 0x1407735e2: shr rcx, 0x3c
    rcx = t368;

    // 0x1407735e6: mov r9, r11
    r9 = v22305;

    // 0x1407735e9: shr r9, 0x20
    r9 = t369;

    // 0x1407735ed: shr r9, cl
    r9 = t370;

    // 0x1407735fa: xor rcx, rax
    rcx = t371;

    // 0x1407735fd: xor r9, r11
    r9 = t372;

    // 0x140773600: imul r9, rdx
    r9 = t373;

    // 0x140773604: xor r9, rsi
    r9 = t374;

    // 0x140773611: xor r11, r9
    r11 = t375;

    // 0x140773614: or r11, rcx
    r11 = t376;

    // 0x140773621: mov rdx, r8
    rdx = v22183;

    // 0x140773624: xor rdx, rax
    rdx = t377;

    // 0x140773627: imul rdx, rax
    rdx = t378;

    // 0x14077362b: mov rcx, rdx
    rcx = v22388;

    // 0x14077362e: shr rcx, 0x3c
    rcx = t379;

    // 0x140773632: mov r9, rdx
    r9 = v22388;

    // 0x140773635: shr r9, 0x20
    r9 = t380;

    // 0x140773639: shr r9, cl
    r9 = t381;

    // 0x14077363c: xor r9, rdx
    r9 = t382;

    // 0x14077363f: imul r9, rax
    r9 = t383;

    // 0x140773643: xor r9, rsi
    r9 = t384;

    // 0x140773650: xor rcx, r9
    rcx = t385;

    // 0x140773655: mov r13, rdi
    r13 = v22179;

    // 0x140773668: lea rax, [rbx + rbp]
    rax = v22110;

    // 0x14077366c: mov r9, r10
    r9 = v22108;

    // 0x14077366f: add rax, r10
    rax = t386;

    // 0x140773672: add rax, r14
    rax = v22483;

    // 0x14077367f: sub rdx, rax
    rdx = t387;

    // 0x140773682: imul rdx, rdi
    rdx = v22501;

    // 0x140773688: or rcx, r11
    rcx = t388;

    // 0x14077368b: sete dil
    rdi = t389;

    // 0x140773699: xor r8, r10
    r8 = t390;

    // 0x14077369c: imul r8, r10
    r8 = t391;

    // 0x1407736a0: mov rcx, r8
    rcx = v22538;

    // 0x1407736a3: shr rcx, 0x3c
    rcx = t392;

    // 0x1407736a7: mov r11, r8
    r11 = v22538;

    // 0x1407736aa: shr r11, 0x20
    r11 = t393;

    // 0x1407736ae: shr r11, cl
    r11 = t394;

    // 0x1407736b1: xor r11, r8
    r11 = t395;

    // 0x1407736b4: imul r11, r10
    r11 = t396;

    // 0x1407736b8: xor r11, rsi
    r11 = t397;

    // 0x1407736bb: mov rcx, r11
    rcx = v22578;

    // 0x1407736be: sub rcx, r9
    rcx = t398;

    // 0x1407736c1: sub rcx, rbx
    rcx = t399;

    // 0x1407736c4: sub rcx, rbp
    rcx = v22595;

    // 0x1407736c7: sub rcx, r14
    rcx = v22603;

    // 0x1407736ca: sub rcx, rdx
    rcx = t400;

    // 0x1407736d7: add rsi, rcx
    rsi = t401;

    // 0x1407736da: mov r14, qword ptr [rsp + 0x48]
    r14 = v20435;

    // 0x1407736df: mov rcx, qword ptr [r14]
    rcx = v20472;

    // 0x1407736e7: add rax, rcx
    rax = t402;

    // 0x1407736ea: add rax, rdx
    rax = t403;

    // 0x1407736f7: add rcx, rax
    rcx = t404;

    // 0x1407736fa: and edi, r15d
    rdi = t405;

    // 0x1407736fd: imul rsi, rdi
    rsi = t406;

    // 0x140773701: add rcx, rsi
    rcx = t407;

    // 0x140773704: mov r10, rcx
    r10 = v22690;

    // 0x14077371e: mov rsi, qword ptr [rsp + 8]
    rsi = v21836;

    // 0x14077372c: mov rbx, qword ptr [rsp + 0x18]
    rbx = v21777;

    // 0x140773733: or esi, edi
    rsi = t405;

    // 0x140773735: mov r8, rdi
    r8 = v22679;

    // 0x14077373d: or esi, eax
    rsi = t408;

    // 0x140773749: imul rcx, rsi
    rcx = t409;

    // 0x140773757: mov rax, rsi
    rax = v22784;

    // 0x14077375a: mul rdx
    rax = t410;
    rdx = t411;

    // 0x14077375d: add rdx, rcx
    rdx = t412;

    // 0x14077376a: add rax, rcx
    rax = t413;

    // 0x140773777: adc r9, rdx
    r9 = t414;

    // 0x14077377a: mov r12, r14
    r12 = v22637;

    // 0x140773785: mov rcx, qword ptr [r14 + 0x120]
    rcx = v19799;

    // 0x140773797: mov r14, qword ptr [r14 + 0x198]
    r14 = v20491;

    // 0x14077379e: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v20504;

    // 0x1407737bf: add rdx, r9
    rdx = v22881;

    // 0x1407737c2: add rdx, r10
    rdx = v22887;

    // 0x1407737d9: imul r9, rsi
    r9 = t415;

    // 0x1407737e7: mov rax, rsi
    rax = v22784;

    // 0x1407737ea: mul rdx
    rax = t416;
    rdx = t417;

    // 0x1407737ed: add rdx, r9
    rdx = t418;

    // 0x1407737fa: add rax, r9
    rax = t419;

    // 0x140773807: adc r9, rdx
    r9 = t420;

    // 0x14077381a: add rdx, r9
    rdx = v22977;

    // 0x14077381d: add rdx, r10
    rdx = v22983;

    // 0x140773820: mov rcx, qword ptr [rsp + 0x88]
    rcx = v20976;

    // 0x140773828: or rcx, qword ptr [rsp + 0x98]
    rcx = t421;

    // 0x14077383a: mov r9, qword ptr [rsp + 0x70]
    r9 = v21352;

    // 0x140773843: or rcx, qword ptr [rsp + 0xa0]
    rcx = t422;

    // 0x140773855: setne al
    rax = t423;

    // 0x140773858: mov rcx, qword ptr [rsp + 0x80]
    rcx = v21155;

    // 0x140773860: or cl, al
    rcx = t424;

    // 0x140773862: movzx eax, cl
    rax = t425;

    // 0x140773865: and eax, 1
    rax = t426;

    // 0x14077386c: mov rcx, r9
    rcx = v23019;

    // 0x14077387d: add rdx, rdi
    rdx = v23021;

    // 0x14077388e: mov r9, rbx
    r9 = v22754;

    // 0x140773891: or r9, qword ptr [rsp + 0x20]
    r9 = v22466;

    // 0x140773896: mov rax, r8
    rax = v22770;

    // 0x140773899: or rax, qword ptr [rsp + 0x30]
    rax = v23112;

    // 0x14077389e: or rax, r9
    rax = t427;

    // 0x1407738ab: mov r10, rcx
    r10 = v23081;

    // 0x1407738b9: add r10, r14
    r10 = v22855;

    // 0x1407738bc: add r10, rdi
    r10 = v23147;

    // 0x1407738bf: add r9, rdi
    r9 = v23099;

    // 0x1407738c2: mov rcx, qword ptr [rsp + 0x28]
    rcx = v21515;

    // 0x1407738c7: imul r10, rcx
    r10 = v23155;

    // 0x1407738cb: add rdx, r10
    rdx = v23173;

    // 0x1407738d1: imul r9, rax
    r9 = t428;

    // 0x1407738d5: add r9, rdx
    r9 = t429;

    // 0x1407738ea: mov r13, qword ptr [rsp + 0xa8]
    r13 = v20954;

    // 0x140773903: mov rbp, qword ptr [rsp + 0x40]
    rbp = v20999;

    // 0x140773908: imul rdx, rbp
    rdx = t430;

    // 0x14077391a: sub rdi, rdx
    rdi = t431;

    // 0x140773927: add r9, rdi
    r9 = t432;

    // 0x140773938: add rdi, qword ptr [rsp + 0xb0]
    rdi = t433;

    // 0x140773940: mov rbx, qword ptr [rsp + 0x38]
    rbx = v21168;

    // 0x140773945: imul r9, rbx
    r9 = v23256;

    // 0x140773949: sub rdi, rdx
    rdi = t434;

    // 0x14077394c: sub rdi, r9
    rdi = t435;

    // 0x140773959: add r10, rdi
    r10 = t436;

    // 0x14077396a: add rdx, rdi
    rdx = t437;

    // 0x14077396d: add rdx, r9
    rdx = t438;

    // 0x14077397a: add rdi, rdx
    rdi = t439;

    // 0x14077397d: or rax, rcx
    rax = t440;

    // 0x140773980: imul r10, rax
    r10 = t441;

    // 0x140773984: add rdi, r10
    rdi = t442;

    // 0x1407739aa: imul rdx, rbp
    rdx = t443;

    // 0x1407739bc: sub rdi, rdx
    rdi = t444;

    // 0x1407739c9: add r9, rdi
    r9 = t445;

    // 0x1407739cc: imul r9, rbx
    r9 = v23408;

    // 0x1407739d0: mov rcx, rbx
    rcx = v23278;

    // 0x1407739e1: add rdi, qword ptr [r12 + 0x158]
    rdi = t446;

    // 0x1407739e9: sub rdi, rdx
    rdi = t447;

    // 0x1407739ec: sub rdi, r9
    rdi = t448;

    // 0x1407739f9: add r10, rdi
    r10 = t449;

    // 0x1407739fc: imul r10, rax
    r10 = t450;

    // 0x140773a0e: add rdx, rax
    rdx = t451;

    // 0x140773a11: add rdx, r9
    rdx = t452;

    // 0x140773a1e: add rdi, rdx
    rdi = t453;

    // 0x140773a21: add rdi, r10
    rdi = t454;

    // 0x140773a2e: imul r9, rsi
    r9 = t455;

    // 0x140773a3c: mov rax, rsi
    rax = v22784;

    // 0x140773a3f: mul rdx
    rax = t456;
    rdx = t457;

    // 0x140773a42: add rdx, r9
    rdx = t458;

    // 0x140773a4f: add rax, r9
    rax = t459;

    // 0x140773a5c: adc r9, rdx
    r9 = t460;

    // 0x140773a7a: add rdx, r9
    rdx = v23560;

    // 0x140773a7d: add rdx, rdi
    rdx = v23566;

    // 0x140773a9a: mov r8, qword ptr [rsp + 0x68]
    r8 = v22639;

    // 0x140773aa2: add rax, qword ptr [rsp + 0xc0]
    rax = t461;

    // 0x140773ac6: imul rax, rbp
    rax = t462;

    // 0x140773aca: mov rdi, r8
    rdi = v23615;

    // 0x140773acd: sub rdi, rax
    rdi = t463;

    // 0x140773ada: add rbx, rdi
    rbx = t464;

    // 0x140773add: imul rbx, rcx
    rbx = v23668;

    // 0x140773ae1: add rax, rbx
    rax = t465;

    // 0x140773ae4: mov rcx, qword ptr [rsp]
    rcx = v22840;

    // 0x140773ae8: sub rcx, rax
    rcx = t466;

    // 0x140773aeb: add rdx, rcx
    rdx = t467;

    // 0x140773aee: mov rbp, qword ptr [rsp + 0x28]
    rbp = v21515;

    // 0x140773af3: imul rdx, rbp
    rdx = v23698;

    // 0x140773af7: sub r14, rax
    r14 = t468;

    // 0x140773afa: sub r14, rdx
    r14 = t469;

    // 0x140773b07: add rsi, r14
    rsi = t470;

    // 0x140773b0a: mov r14, qword ptr [rsp + 0x18]
    r14 = v21777;

    // 0x140773b0f: imul rsi, r14
    rsi = 0x0;

    // 0x140773b13: mov r9, r8
    r9 = v23615;

    // 0x140773b16: sub r9, rax
    r9 = t471;

    // 0x140773b19: mov rcx, qword ptr [rsp + 0x58]
    rcx = v22080;

    // 0x140773b1e: add rcx, r9
    rcx = t472;

    // 0x140773b21: sub rcx, rdx
    rcx = t473;

    // 0x140773b24: sub rcx, rsi
    rcx = v23764;

    // 0x140773b27: mov r10, rcx
    r10 = v23772;

    // 0x140773b34: add rcx, r10
    rcx = t474;

    // 0x140773b37: add rbx, rdx
    rbx = t475;

    // 0x140773b3a: sub rdi, rbx
    rdi = t476;

    // 0x140773b3d: mov rbx, qword ptr [rsp + 0x30]
    rbx = v22140;

    // 0x140773b46: sub rdi, rsi
    rdi = v23800;

    // 0x140773b49: sub rdi, rcx
    rdi = v23814;

    // 0x140773b56: add r10, rdi
    r10 = t477;

    // 0x140773b59: add r9, r11
    r9 = t478;

    // 0x140773b5c: mov r11, qword ptr [rsp + 0x20]
    r11 = v22466;

    // 0x140773b61: imul r10, r11
    r10 = v23832;

    // 0x140773b65: sub r9, rdx
    r9 = t479;

    // 0x140773b68: sub r9, rsi
    r9 = v23854;

    // 0x140773b6b: sub r9, rcx
    r9 = v23862;

    // 0x140773b6e: sub r9, r10
    r9 = t480;

    // 0x140773b7b: add rdi, r9
    rdi = t481;

    // 0x140773b7e: add rdx, rax
    rdx = t482;

    // 0x140773b81: add rdx, rsi
    rdx = v23896;

    // 0x140773b84: add rdx, rcx
    rdx = v23904;

    // 0x140773b87: add rdx, r10
    rdx = t483;

    // 0x140773b94: add rax, rdx
    rax = t484;

    // 0x140773b97: mov r15, qword ptr [rsp + 0x50]
    r15 = v22679;

    // 0x140773b9c: imul rdi, r15
    rdi = t485;

    // 0x140773ba0: add rax, rdi
    rax = t486;

    // 0x140773ba3: mov r9, qword ptr [rsp + 0x90]
    r9 = v21660;

    // 0x140773bab: sub r9, r8
    r9 = 0xf01a8679d92f8add;

    // 0x140773bc0: add rax, r8
    rax = 0xd8b53b1dea94e115;

    // 0x140773bcd: add rcx, r8
    rcx = 0x307d20d8d309243f;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t487;
    *(uint8_t*)0x7fff001fee4e = t488;
    *(uint8_t*)0x7fff001fee4d = t489;
    *(uint8_t*)0x7fff001fee4c = t490;
    *(uint8_t*)0x7fff001fee4b = t491;
    *(uint8_t*)0x7fff001fee4a = t492;
    *(uint8_t*)0x7fff001fee49 = t493;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t494;
    *(uint8_t*)0x7fff001fee76 = t495;
    *(uint8_t*)0x7fff001fee75 = t496;
    *(uint8_t*)0x7fff001fee74 = t497;
    *(uint8_t*)0x7fff001fee73 = t498;
    *(uint8_t*)0x7fff001fee72 = t499;
    *(uint8_t*)0x7fff001fee71 = t500;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t501;
    *(uint8_t*)0x7fff001fee96 = t502;
    *(uint8_t*)0x7fff001fee95 = t503;
    *(uint8_t*)0x7fff001fee94 = t504;
    *(uint8_t*)0x7fff001fee93 = t505;
    *(uint8_t*)0x7fff001fee92 = t506;
    *(uint8_t*)0x7fff001fee91 = t507;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t508;
    *(uint8_t*)0x7fff001feece = t509;
    *(uint8_t*)0x7fff001feecd = t510;
    *(uint8_t*)0x7fff001feecc = t511;
    *(uint8_t*)0x7fff001feecb = t512;
    *(uint8_t*)0x7fff001feeca = t513;
    *(uint8_t*)0x7fff001feec9 = t514;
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
    *(uint8_t*)0x7fff001fee27 = t515;
    *(uint8_t*)0x7fff001fee26 = t516;
    *(uint8_t*)0x7fff001fee25 = t517;
    *(uint8_t*)0x7fff001fee24 = t518;
    *(uint8_t*)0x7fff001fee23 = t519;
    *(uint8_t*)0x7fff001fee22 = t520;
    *(uint8_t*)0x7fff001fee21 = t521;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t522;
    *(uint8_t*)0x7fff001fef2e = t523;
    *(uint8_t*)0x7fff001fef2d = t524;
    *(uint8_t*)0x7fff001fef2c = t525;
    *(uint8_t*)0x7fff001fef2b = t526;
    *(uint8_t*)0x7fff001fef2a = t527;
    *(uint8_t*)0x7fff001fef29 = t528;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t529;
    *(uint8_t*)0x7fff001fef3e = t530;
    *(uint8_t*)0x7fff001fef3d = t531;
    *(uint8_t*)0x7fff001fef3c = t532;
    *(uint8_t*)0x7fff001fef3b = t533;
    *(uint8_t*)0x7fff001fef3a = t534;
    *(uint8_t*)0x7fff001fef39 = t535;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t536;
    *(uint8_t*)0x7fff001fef46 = t537;
    *(uint8_t*)0x7fff001fef45 = t538;
    *(uint8_t*)0x7fff001fef44 = t539;
    *(uint8_t*)0x7fff001fef43 = t540;
    *(uint8_t*)0x7fff001fef42 = t541;
    *(uint8_t*)0x7fff001fef41 = t542;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t543;
    *(uint8_t*)0x7fff001fef66 = t544;
    *(uint8_t*)0x7fff001fef65 = t545;
    *(uint8_t*)0x7fff001fef64 = t546;
    *(uint8_t*)0x7fff001fef63 = t547;
    *(uint8_t*)0x7fff001fef62 = t548;
    *(uint8_t*)0x7fff001fef61 = t549;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t550;
    *(uint8_t*)0x7fff001fef96 = t551;
    *(uint8_t*)0x7fff001fef95 = t552;
    *(uint8_t*)0x7fff001fef94 = t553;
    *(uint8_t*)0x7fff001fef93 = t554;
    *(uint8_t*)0x7fff001fef92 = t555;
    *(uint8_t*)0x7fff001fef91 = t556;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t557;
    *(uint8_t*)0x7fff001fef9e = t558;
    *(uint8_t*)0x7fff001fef9d = t559;
    *(uint8_t*)0x7fff001fef9c = t560;
    *(uint8_t*)0x7fff001fef9b = t561;
    *(uint8_t*)0x7fff001fef9a = t562;
    *(uint8_t*)0x7fff001fef99 = t563;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t564;
    *(uint8_t*)0x7fff001fefb6 = t565;
    *(uint8_t*)0x7fff001fefb5 = t566;
    *(uint8_t*)0x7fff001fefb4 = t567;
    *(uint8_t*)0x7fff001fefb3 = t568;
    *(uint8_t*)0x7fff001fefb2 = t569;
    *(uint8_t*)0x7fff001fefb1 = t570;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14048b414: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140016397: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400163ae: mov qword ptr [r12 + 0x199], rdx
    *(uint64_t*)0x7fff001fefd9 = v2733;

    // 0x1400163c0: mov qword ptr [r12 + 0x1a1], rdx
    *(uint64_t*)0x7fff001fefe1 = v2746;

    // 0x1400163d5: mov qword ptr [r12 + 0x1a9], rdx
    *(uint64_t*)0x7fff001fefe9 = v2761;

    // 0x14099679b: push rbp
    *(uint8_t*)0x7fff001fee37 = t543;
    *(uint8_t*)0x7fff001fee36 = t544;
    *(uint8_t*)0x7fff001fee35 = t545;
    *(uint8_t*)0x7fff001fee34 = t546;
    *(uint8_t*)0x7fff001fee33 = t547;
    *(uint8_t*)0x7fff001fee32 = t548;
    *(uint8_t*)0x7fff001fee31 = t549;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409967aa: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2822;

    // 0x1409967b3: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t571;
    *(uint8_t*)0x7fff001fed46 = t572;
    *(uint8_t*)0x7fff001fed45 = t573;
    *(uint8_t*)0x7fff001fed44 = t574;
    *(uint8_t*)0x7fff001fed43 = t575;
    *(uint8_t*)0x7fff001fed42 = t576;
    *(uint8_t*)0x7fff001fed41 = t577;
    *(uint64_t*)0x7fff001fed40 = v2835;

    // 0x1409967d9: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf27b604650ec5d7;

    // 0x1409967ee: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf27b604650ec5d8;

    // 0x1409967fd: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t578;
    *(uint8_t*)0x7fff001fed4e = t579;
    *(uint8_t*)0x7fff001fed4d = t580;
    *(uint8_t*)0x7fff001fed4c = t581;
    *(uint8_t*)0x7fff001fed4b = t582;
    *(uint8_t*)0x7fff001fed4a = t583;
    *(uint8_t*)0x7fff001fed49 = t584;
    *(uint64_t*)0x7fff001fed48 = v2894;

    // 0x140996828: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2892;

    // 0x140996838: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe645ed4130bde082;

    // 0x140996867: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t585;
    *(uint8_t*)0x7fff001fed5e = t586;
    *(uint8_t*)0x7fff001fed5d = t587;
    *(uint8_t*)0x7fff001fed5c = t588;
    *(uint8_t*)0x7fff001fed5b = t589;
    *(uint8_t*)0x7fff001fed5a = t590;
    *(uint8_t*)0x7fff001fed59 = t591;
    *(uint64_t*)0x7fff001fed58 = v3010;

    // 0x140996879: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t592;
    *(uint8_t*)0x7fff001fee26 = t593;
    *(uint8_t*)0x7fff001fee25 = t594;
    *(uint8_t*)0x7fff001fee24 = t595;
    *(uint8_t*)0x7fff001fee23 = t596;
    *(uint8_t*)0x7fff001fee22 = t597;
    *(uint8_t*)0x7fff001fee21 = t598;
    *(uint64_t*)0x7fff001fee20 = v3039;

    // 0x14099688c: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t599;
    *(uint8_t*)0x7fff001fed6e = t600;
    *(uint8_t*)0x7fff001fed6d = t601;
    *(uint8_t*)0x7fff001fed6c = t602;
    *(uint8_t*)0x7fff001fed6b = t603;
    *(uint8_t*)0x7fff001fed6a = t604;
    *(uint8_t*)0x7fff001fed69 = t605;
    *(uint64_t*)0x7fff001fed68 = v3064;

    // 0x14099689b: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3077;

    // 0x1409968af: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3092;

    // 0x1409968bb: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t606;
    *(uint8_t*)0x7fff001fed66 = t607;
    *(uint8_t*)0x7fff001fed65 = t608;
    *(uint8_t*)0x7fff001fed64 = t609;
    *(uint8_t*)0x7fff001fed63 = t610;
    *(uint8_t*)0x7fff001fed62 = t611;
    *(uint8_t*)0x7fff001fed61 = t612;
    *(uint64_t*)0x7fff001fed60 = v3105;

    // 0x1409968d2: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t613;
    *(uint8_t*)0x7fff001fedfe = t614;
    *(uint8_t*)0x7fff001fedfd = t615;
    *(uint8_t*)0x7fff001fedfc = t616;
    *(uint8_t*)0x7fff001fedfb = t617;
    *(uint8_t*)0x7fff001fedfa = t618;
    *(uint8_t*)0x7fff001fedf9 = t619;
    *(uint64_t*)0x7fff001fedf8 = v3120;

    // 0x1409968de: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t620;
    *(uint8_t*)0x7fff001fed56 = t621;
    *(uint8_t*)0x7fff001fed55 = t622;
    *(uint8_t*)0x7fff001fed54 = t623;
    *(uint8_t*)0x7fff001fed53 = t624;
    *(uint8_t*)0x7fff001fed52 = t625;
    *(uint8_t*)0x7fff001fed51 = t626;
    *(uint64_t*)0x7fff001fed50 = v3133;

    // 0x1409968ed: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3146;

    // 0x1409968f9: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3159;

    // 0x14099690b: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3174;

    // 0x140996938: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2970;

    // 0x140996953: mov qword ptr [rsi + rcx], r9
    *(uint64_t*)0x7fff001ff020 = v3118;

    // 0x140996961: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v2848;

    // 0x1409969a9: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3374;

    // 0x1409969b5: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3118;

    // 0x1409969d8: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3442;

    // 0x140996a1f: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x140996a48: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140996a51: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140996aa9: cmp qword ptr [rbp - 0x40], r13
    *(bytes<0>*)<sym> = v3442;

    // 0x140996ab1: cmp rcx, r13
    *(bytes<0>*)<sym> = v3495;

    // 0x140996ac0: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140996ad4: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140996af4: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140996b04: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140996b4b: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4001;

    // 0x140996c3e: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v4302;

    // 0x140996c48: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t627;
    *(uint8_t*)0x7fff001fedf6 = t628;
    *(uint8_t*)0x7fff001fedf5 = t629;
    *(uint8_t*)0x7fff001fedf4 = t630;
    *(uint8_t*)0x7fff001fedf3 = t631;
    *(uint8_t*)0x7fff001fedf2 = t632;
    *(uint8_t*)0x7fff001fedf1 = t633;
    *(uint64_t*)0x7fff001fedf0 = v4321;

    // 0x140996c9a: cmp rsi, rax
    *(bytes<0>*)<sym> = t634;

    // 0x140996ca5: and eax, edx
    *(bytes<0>*)<sym> = t635;

    // 0x140996caa: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t636;
    *(uint8_t*)0x7fff001fedfe = t637;
    *(uint8_t*)0x7fff001fedfd = t638;
    *(uint8_t*)0x7fff001fedfc = t639;
    *(uint8_t*)0x7fff001fedfb = t640;
    *(uint8_t*)0x7fff001fedfa = t641;
    *(uint8_t*)0x7fff001fedf9 = t642;
    *(uint64_t*)0x7fff001fedf8 = v4438;

    // 0x140996db9: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v4748;

    // 0x140996dd1: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t643;
    *(uint8_t*)0x7fff001fee2f = t643;

    // 0x140996dfa: and r9d, r11d
    *(bytes<0>*)<sym> = t644;

    // 0x140996dfd: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t645;
    *(uint8_t*)0x7fff001fede6 = t646;
    *(uint8_t*)0x7fff001fede5 = t647;
    *(uint8_t*)0x7fff001fede4 = t648;
    *(uint8_t*)0x7fff001fede3 = t649;
    *(uint8_t*)0x7fff001fede2 = t650;
    *(uint8_t*)0x7fff001fede1 = t651;
    *(uint64_t*)0x7fff001fede0 = v4828;

    // 0x140996e0b: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t652;
    *(uint8_t*)0x7fff001feda6 = t653;
    *(uint8_t*)0x7fff001feda5 = t654;
    *(uint8_t*)0x7fff001feda4 = t655;
    *(uint8_t*)0x7fff001feda3 = t656;
    *(uint8_t*)0x7fff001feda2 = t657;
    *(uint8_t*)0x7fff001feda1 = t658;
    *(uint64_t*)0x7fff001feda0 = v4857;

    // 0x140996f36: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5201;

    // 0x140997064: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5548;

    // 0x140997072: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v5577;

    // 0x14099707f: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t659;
    *(uint8_t*)0x7fff001fedb6 = t660;
    *(uint8_t*)0x7fff001fedb5 = t661;
    *(uint8_t*)0x7fff001fedb4 = t662;
    *(uint8_t*)0x7fff001fedb3 = t663;
    *(uint8_t*)0x7fff001fedb2 = t664;
    *(uint8_t*)0x7fff001fedb1 = t665;
    *(uint64_t*)0x7fff001fedb0 = v4915;

    // 0x140997089: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v5218;

    // 0x1409970b3: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x646cdf9ae49276fc;

    // 0x1409970bb: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x140997135: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5822;

    // 0x14099714a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xbb07ada19b134015;

    // 0x14099718a: mov qword ptr [rcx + rdx], rdi
    *(uint64_t*)0x7fff001ff008 = v5902;

    // 0x1409971a2: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd9f353ffca1701bd;

    // 0x1409971e4: cmp r12, rax
    *(bytes<0>*)<sym> = 0xadf9ca1110c8d22c;

    // 0x1409971ea: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6020;

    // 0x140997354: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t666;
    *(uint8_t*)0x7fff001fee26 = t667;
    *(uint8_t*)0x7fff001fee25 = t668;
    *(uint8_t*)0x7fff001fee24 = t669;
    *(uint8_t*)0x7fff001fee23 = t670;
    *(uint8_t*)0x7fff001fee22 = t671;
    *(uint8_t*)0x7fff001fee21 = t672;
    *(uint64_t*)0x7fff001fee20 = v6465;

    // 0x1409973bf: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t673;
    *(uint8_t*)0x7fff001fedde = t674;
    *(uint8_t*)0x7fff001feddd = t675;
    *(uint8_t*)0x7fff001feddc = t676;
    *(uint8_t*)0x7fff001feddb = t677;
    *(uint8_t*)0x7fff001fedda = t678;
    *(uint8_t*)0x7fff001fedd9 = t679;
    *(uint64_t*)0x7fff001fedd8 = v6553;

    // 0x140997404: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t680;
    *(uint8_t*)0x7fff001fedee = t681;
    *(uint8_t*)0x7fff001feded = t682;
    *(uint8_t*)0x7fff001fedec = t683;
    *(uint8_t*)0x7fff001fedeb = t684;
    *(uint8_t*)0x7fff001fedea = t685;
    *(uint8_t*)0x7fff001fede9 = t686;
    *(uint64_t*)0x7fff001fede8 = v6639;

    // 0x140997412: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v6463;

    // 0x140997442: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t687;
    *(uint8_t*)0x7fff001fee46 = t688;
    *(uint8_t*)0x7fff001fee45 = t689;
    *(uint8_t*)0x7fff001fee44 = t690;
    *(uint8_t*)0x7fff001fee43 = t691;
    *(uint8_t*)0x7fff001fee42 = t692;
    *(uint8_t*)0x7fff001fee41 = t693;
    *(uint64_t*)0x7fff001fee40 = v6734;

    // 0x140997446: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t694;
    *(uint8_t*)0x7fff001fee4e = t695;
    *(uint8_t*)0x7fff001fee4d = t696;
    *(uint8_t*)0x7fff001fee4c = t697;
    *(uint8_t*)0x7fff001fee4b = t698;
    *(uint8_t*)0x7fff001fee4a = t699;
    *(uint8_t*)0x7fff001fee49 = t700;
    *(uint64_t*)0x7fff001fee48 = v6724;

    // 0x140997464: movzx ecx, dil
    *(bytes<0>*)<sym> = t701;
    *(bytes<0>*)<sym> = t702;

    // 0x14099747c: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t703;
    *(uint8_t*)0x7fff001fee76 = t704;
    *(uint8_t*)0x7fff001fee75 = t705;
    *(uint8_t*)0x7fff001fee74 = t706;
    *(uint8_t*)0x7fff001fee73 = t707;
    *(uint8_t*)0x7fff001fee72 = t708;
    *(uint8_t*)0x7fff001fee71 = t709;
    *(uint64_t*)0x7fff001fee70 = v6814;

    // 0x140997496: mov qword ptr [r12 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t710;
    *(uint8_t*)0x7fff001feece = t711;
    *(uint8_t*)0x7fff001feecd = t712;
    *(uint8_t*)0x7fff001feecc = t713;
    *(uint8_t*)0x7fff001feecb = t714;
    *(uint8_t*)0x7fff001feeca = t715;
    *(uint8_t*)0x7fff001feec9 = t716;
    *(uint64_t*)0x7fff001feec8 = v6849;

    // 0x1409974d6: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t717;
    *(uint8_t*)0x7fff001fef2e = t718;
    *(uint8_t*)0x7fff001fef2d = t719;
    *(uint8_t*)0x7fff001fef2c = t720;
    *(uint8_t*)0x7fff001fef2b = t721;
    *(uint8_t*)0x7fff001fef2a = t722;
    *(uint8_t*)0x7fff001fef29 = t723;
    *(uint64_t*)0x7fff001fef28 = v6911;

    // 0x1409974f8: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t724;
    *(uint8_t*)0x7fff001fef36 = t725;
    *(uint8_t*)0x7fff001fef35 = t726;
    *(uint8_t*)0x7fff001fef34 = t727;
    *(uint8_t*)0x7fff001fef33 = t728;
    *(uint8_t*)0x7fff001fef32 = t729;
    *(uint8_t*)0x7fff001fef31 = t730;
    *(uint64_t*)0x7fff001fef30 = v6960;

    // 0x140997538: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t731;
    *(uint8_t*)0x7fff001fefb6 = t732;
    *(uint8_t*)0x7fff001fefb5 = t733;
    *(uint8_t*)0x7fff001fefb4 = t734;
    *(uint8_t*)0x7fff001fefb3 = t735;
    *(uint8_t*)0x7fff001fefb2 = t736;
    *(uint8_t*)0x7fff001fefb1 = t737;
    *(uint64_t*)0x7fff001fefb0 = v7022;

    // 0x1409975d1: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t738;
    *(uint8_t*)0x7fff001fefde = t739;
    *(uint8_t*)0x7fff001fefdd = t740;
    *(uint8_t*)0x7fff001fefdc = t741;
    *(uint8_t*)0x7fff001fefdb = t742;
    *(uint8_t*)0x7fff001fefda = t743;
    *(uint64_t*)0x7fff001fefd8 = v7198;

    // 0x1401bcc48: push r15
    *(uint8_t*)0x7fff001feff7 = t744;
    *(uint8_t*)0x7fff001feff6 = t745;
    *(uint8_t*)0x7fff001feff5 = t746;
    *(uint8_t*)0x7fff001feff4 = t747;
    *(uint8_t*)0x7fff001feff3 = t748;
    *(uint8_t*)0x7fff001feff2 = t749;
    *(uint8_t*)0x7fff001feff1 = t750;
    *(uint64_t*)0x7fff001feff0 = v7631;

    // 0x1401bcc4a: push r14
    *(uint8_t*)0x7fff001fefef = t751;
    *(uint8_t*)0x7fff001fefee = t752;
    *(uint8_t*)0x7fff001fefed = t753;
    *(uint8_t*)0x7fff001fefec = t754;
    *(uint8_t*)0x7fff001fefeb = t755;
    *(uint8_t*)0x7fff001fefea = t756;
    *(uint64_t*)0x7fff001fefe8 = v7607;

    // 0x1401bcc4c: push r13
    *(uint8_t*)0x7fff001fefe7 = t757;
    *(uint8_t*)0x7fff001fefe6 = t758;
    *(uint8_t*)0x7fff001fefe5 = t759;
    *(uint8_t*)0x7fff001fefe4 = t760;
    *(uint8_t*)0x7fff001fefe3 = t761;
    *(uint8_t*)0x7fff001fefe2 = t762;
    *(uint64_t*)0x7fff001fefe0 = v7629;

    // 0x1401bcc4e: push r12
    *(uint64_t*)0x7fff001fefd8 = v7605;

    // 0x1401bcc50: push rsi
    *(uint8_t*)0x7fff001fefd7 = t763;
    *(uint8_t*)0x7fff001fefd6 = t764;
    *(uint8_t*)0x7fff001fefd5 = t765;
    *(uint8_t*)0x7fff001fefd4 = t766;
    *(uint8_t*)0x7fff001fefd3 = t767;
    *(uint8_t*)0x7fff001fefd2 = t768;
    *(uint8_t*)0x7fff001fefd1 = t769;
    *(uint64_t*)0x7fff001fefd0 = v7615;

    // 0x1401bcc51: push rdi
    *(uint8_t*)0x7fff001fefcf = t770;
    *(uint8_t*)0x7fff001fefce = t771;
    *(uint8_t*)0x7fff001fefcd = t772;
    *(uint8_t*)0x7fff001fefcc = t773;
    *(uint8_t*)0x7fff001fefcb = t774;
    *(uint8_t*)0x7fff001fefca = t775;
    *(uint8_t*)0x7fff001fefc9 = t776;
    *(uint64_t*)0x7fff001fefc8 = v7647;

    // 0x1401bcc52: push rbp
    *(uint8_t*)0x7fff001fefc7 = t777;
    *(uint8_t*)0x7fff001fefc6 = t778;
    *(uint8_t*)0x7fff001fefc5 = t779;
    *(uint8_t*)0x7fff001fefc4 = t780;
    *(uint8_t*)0x7fff001fefc3 = t781;
    *(uint8_t*)0x7fff001fefc2 = t782;
    *(uint8_t*)0x7fff001fefc1 = t783;
    *(uint64_t*)0x7fff001fefc0 = v7637;

    // 0x1401bcc53: push rbx
    *(uint8_t*)0x7fff001fefbf = t784;
    *(uint8_t*)0x7fff001fefbe = t785;
    *(uint8_t*)0x7fff001fefbd = t786;
    *(uint8_t*)0x7fff001fefbc = t787;
    *(uint8_t*)0x7fff001fefbb = t788;
    *(uint8_t*)0x7fff001fefba = t789;
    *(uint8_t*)0x7fff001fefb9 = t790;
    *(uint64_t*)0x7fff001fefb8 = v7645;

    // 0x1401bcc5e: mov ebp, ecx
    *(bytes<0>*)<sym> = t791;

    // 0x1401bcc8a: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fef9f = t792;
    *(uint8_t*)0x7fff001fef9e = t793;
    *(uint8_t*)0x7fff001fef9d = t794;
    *(uint8_t*)0x7fff001fef9c = t795;
    *(uint8_t*)0x7fff001fef9b = t796;
    *(uint8_t*)0x7fff001fef9a = t797;
    *(uint8_t*)0x7fff001fef99 = t798;
    *(uint64_t*)0x7fff001fef98 = v7601;

    // 0x1401bcc8f: mov qword ptr [rsp + 0x40], rax
    *(uint8_t*)0x7fff001fefa7 = t799;
    *(uint8_t*)0x7fff001fefa6 = t800;
    *(uint8_t*)0x7fff001fefa5 = t801;
    *(uint8_t*)0x7fff001fefa4 = t802;
    *(uint8_t*)0x7fff001fefa3 = t803;
    *(uint8_t*)0x7fff001fefa2 = t804;
    *(uint8_t*)0x7fff001fefa1 = t805;
    *(uint64_t*)0x7fff001fefa0 = v7779;

    // 0x1401bcc94: test rdx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t806;
    *(uint8_t*)0x7fff001fee4e = t807;
    *(uint8_t*)0x7fff001fee4d = t808;
    *(uint8_t*)0x7fff001fee4c = t809;
    *(uint8_t*)0x7fff001fee4b = t810;
    *(uint8_t*)0x7fff001fee4a = t811;
    *(uint8_t*)0x7fff001fee49 = t812;
    *(uint64_t*)0x7fff001fee48 = v7803;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t792;
    *(uint8_t*)0x7fff001fee76 = t793;
    *(uint8_t*)0x7fff001fee75 = t794;
    *(uint8_t*)0x7fff001fee74 = t795;
    *(uint8_t*)0x7fff001fee73 = t796;
    *(uint8_t*)0x7fff001fee72 = t797;
    *(uint8_t*)0x7fff001fee71 = t798;
    *(uint64_t*)0x7fff001fee70 = v7601;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = v7878;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t813;
    *(uint8_t*)0x7fff001fee96 = t814;
    *(uint8_t*)0x7fff001fee95 = t815;
    *(uint8_t*)0x7fff001fee94 = t816;
    *(uint8_t*)0x7fff001fee93 = t817;
    *(uint8_t*)0x7fff001fee92 = t818;
    *(uint8_t*)0x7fff001fee91 = t819;
    *(uint64_t*)0x7fff001fee90 = v7884;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t820;
    *(uint8_t*)0x7fff001feece = t821;
    *(uint8_t*)0x7fff001feecd = t822;
    *(uint8_t*)0x7fff001feecc = t823;
    *(uint8_t*)0x7fff001feecb = t824;
    *(uint8_t*)0x7fff001feeca = t825;
    *(uint8_t*)0x7fff001feec9 = t826;
    *(uint64_t*)0x7fff001feec8 = v7875;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v7856;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v8099;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v8113;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v8147;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v8160;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t827;
    *(uint8_t*)0x7fff001fee26 = t828;
    *(uint8_t*)0x7fff001fee25 = t829;
    *(uint8_t*)0x7fff001fee24 = t830;
    *(uint8_t*)0x7fff001fee23 = t831;
    *(uint8_t*)0x7fff001fee22 = t832;
    *(uint8_t*)0x7fff001fee21 = t833;
    *(uint64_t*)0x7fff001fee20 = v7866;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v8222;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint64_t*)0x7fff001fef28 = v7784;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v8238;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t834;
    *(uint8_t*)0x7fff001fef3e = t835;
    *(uint8_t*)0x7fff001fef3d = t836;
    *(uint8_t*)0x7fff001fef3c = t837;
    *(uint8_t*)0x7fff001fef3b = t838;
    *(uint8_t*)0x7fff001fef3a = t839;
    *(uint8_t*)0x7fff001fef39 = t840;
    *(uint64_t*)0x7fff001fef38 = v7881;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t841;
    *(uint8_t*)0x7fff001fef46 = t842;
    *(uint8_t*)0x7fff001fef45 = t843;
    *(uint8_t*)0x7fff001fef44 = t844;
    *(uint8_t*)0x7fff001fef43 = t845;
    *(uint8_t*)0x7fff001fef42 = t846;
    *(uint8_t*)0x7fff001fef41 = t847;
    *(uint64_t*)0x7fff001fef40 = v7887;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = v7633;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t848;
    *(uint8_t*)0x7fff001fef66 = t849;
    *(uint8_t*)0x7fff001fef65 = t850;
    *(uint8_t*)0x7fff001fef64 = t851;
    *(uint8_t*)0x7fff001fef63 = t852;
    *(uint8_t*)0x7fff001fef62 = t853;
    *(uint8_t*)0x7fff001fef61 = t854;
    *(uint64_t*)0x7fff001fef60 = v7869;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = t855;
    *(uint8_t*)0x7fff001fef6e = t856;
    *(uint8_t*)0x7fff001fef6d = t857;
    *(uint8_t*)0x7fff001fef6c = t858;
    *(uint8_t*)0x7fff001fef6b = t859;
    *(uint8_t*)0x7fff001fef6a = t860;
    *(uint8_t*)0x7fff001fef69 = t861;
    *(uint64_t*)0x7fff001fef68 = v7810;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t862;
    *(uint8_t*)0x7fff001fef96 = t863;
    *(uint8_t*)0x7fff001fef95 = t864;
    *(uint8_t*)0x7fff001fef94 = t865;
    *(uint8_t*)0x7fff001fef93 = t866;
    *(uint8_t*)0x7fff001fef92 = t867;
    *(uint8_t*)0x7fff001fef91 = t868;
    *(uint64_t*)0x7fff001fef90 = v8235;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t869;
    *(uint8_t*)0x7fff001fef9e = t870;
    *(uint8_t*)0x7fff001fef9d = t871;
    *(uint8_t*)0x7fff001fef9c = t872;
    *(uint8_t*)0x7fff001fef9b = t873;
    *(uint8_t*)0x7fff001fef9a = t874;
    *(uint8_t*)0x7fff001fef99 = t875;
    *(uint64_t*)0x7fff001fef98 = v7872;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint64_t*)0x7fff001fefb0 = v7817;

    // 0x14045cebe: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8509;

    // 0x140196ba2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8542;

    // 0x140196bb0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8561;

    // 0x140196bc2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8574;

    // 0x140196bd4: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v8587;

    // 0x140196be9: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v8602;

    // 0x1410b4886: push rbp
    *(uint8_t*)0x7fff001fee37 = t848;
    *(uint8_t*)0x7fff001fee36 = t849;
    *(uint8_t*)0x7fff001fee35 = t850;
    *(uint8_t*)0x7fff001fee34 = t851;
    *(uint8_t*)0x7fff001fee33 = t852;
    *(uint8_t*)0x7fff001fee32 = t853;
    *(uint8_t*)0x7fff001fee31 = t854;
    *(uint64_t*)0x7fff001fee30 = v7869;

    // 0x1410b48a1: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v8505;

    // 0x1410b48bf: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc08da4c50dceb54b;

    // 0x1410b48d2: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc08da4c50dceb54c;

    // 0x1410b48d5: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v8665;

    // 0x1410b48dc: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v8729;

    // 0x1410b490c: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t876;
    *(uint8_t*)0x7fff001fed6e = t877;
    *(uint8_t*)0x7fff001fed6d = t878;
    *(uint8_t*)0x7fff001fed6c = t879;
    *(uint8_t*)0x7fff001fed6b = t880;
    *(uint8_t*)0x7fff001fed6a = t881;
    *(uint8_t*)0x7fff001fed69 = t882;
    *(uint64_t*)0x7fff001fed68 = v8742;

    // 0x1410b49ad: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v8963;

    // 0x1410b49e3: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v9020;

    // 0x1410b49ee: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t883;
    *(uint8_t*)0x7fff001fecee = t884;
    *(uint8_t*)0x7fff001feced = t885;
    *(uint8_t*)0x7fff001fecec = t886;
    *(uint8_t*)0x7fff001feceb = t887;
    *(uint8_t*)0x7fff001fecea = t888;
    *(uint8_t*)0x7fff001fece9 = t889;
    *(uint64_t*)0x7fff001fece8 = v9033;

    // 0x1410b49fc: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t890;
    *(uint8_t*)0x7fff001fedde = t891;
    *(uint8_t*)0x7fff001feddd = t892;
    *(uint8_t*)0x7fff001feddc = t893;
    *(uint8_t*)0x7fff001feddb = t894;
    *(uint8_t*)0x7fff001fedda = t895;
    *(uint8_t*)0x7fff001fedd9 = t896;
    *(uint64_t*)0x7fff001fedd8 = v9046;

    // 0x1410b4a07: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v9059;

    // 0x1410b4a12: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v9072;

    // 0x1410b4a20: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v9085;

    // 0x1410b4a2e: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v9098;

    // 0x1410b4a3c: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v9111;

    // 0x1410b4a4d: mov qword ptr [rcx + r10], rdx
    *(uint8_t*)0x117 = 0x0;
    *(uint8_t*)0x116 = 0x0;
    *(uint8_t*)0x115 = 0x0;
    *(uint8_t*)0x114 = 0x0;
    *(uint8_t*)0x113 = 0x0;
    *(uint8_t*)0x112 = 0x0;
    *(uint8_t*)0x111 = 0x0;
    *(uint64_t*)0x110 = v8980;

    // 0x1410b4a5b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v8914;

    // 0x1410b4a71: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9182;

    // 0x1410b4abe: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b4ac4: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9288;

    // 0x1410b4b0c: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0x7fff001fecd7 = t897;
    *(uint8_t*)0x7fff001fecd6 = t898;
    *(uint8_t*)0x7fff001fecd5 = t899;
    *(uint8_t*)0x7fff001fecd4 = t900;
    *(uint8_t*)0x7fff001fecd3 = t901;
    *(uint8_t*)0x7fff001fecd2 = t902;
    *(uint8_t*)0x7fff001fecd1 = t903;
    *(uint64_t*)0x7fff001fecd0 = v9370;

    // 0x1410b4b32: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v9318;

    // 0x1410b4b57: mov qword ptr [rdx + rcx], r15
    *(uint64_t*)0x7fff001fecd0 = v9215;

    // 0x1410b4bdb: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v9557;

    // 0x1410b4bec: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9607;

    // 0x1410b4bf7: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b4bff: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b4c31: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b4c39: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b4c4d: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b4ce6: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410b4dc2: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t904;
    *(uint8_t*)0x7fff001fedee = t905;
    *(uint8_t*)0x7fff001feded = t906;
    *(uint8_t*)0x7fff001fedec = t907;
    *(uint8_t*)0x7fff001fedeb = t908;
    *(uint8_t*)0x7fff001fedea = t909;
    *(uint8_t*)0x7fff001fede9 = t910;
    *(uint64_t*)0x7fff001fede8 = v10286;

    // 0x1410b4dca: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v10227;

    // 0x1410b4dd7: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t911;
    *(uint8_t*)0x7fff001fee16 = t912;
    *(uint8_t*)0x7fff001fee15 = t913;
    *(uint8_t*)0x7fff001fee14 = t914;
    *(uint8_t*)0x7fff001fee13 = t915;
    *(uint8_t*)0x7fff001fee12 = t916;
    *(uint8_t*)0x7fff001fee11 = t917;
    *(uint64_t*)0x7fff001fee10 = v10328;

    // 0x1410b4e1d: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x3c;
    *(uint8_t*)0x7fff001fecfe = 0xb0;
    *(uint8_t*)0x7fff001fecfd = 0xf7;
    *(uint8_t*)0x7fff001fecfc = 0x1c;
    *(uint8_t*)0x7fff001fecfb = 0xd2;
    *(uint8_t*)0x7fff001fecfa = 0x3f;
    *(uint8_t*)0x7fff001fecf9 = 0xd5;
    *(uint64_t*)0x7fff001fecf8 = v10434;

    // 0x1410b4e45: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0xc;
    *(uint8_t*)0x7fff001fed01 = 0xcb;
    *(uint64_t*)0x7fff001fed00 = v10472;

    // 0x1410b4e89: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v10557;

    // 0x1410b4e9c: mov qword ptr [rbp - 0xe8], r14
    *(uint64_t*)0x7fff001fed48 = v10593;

    // 0x1410b4eb2: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x1410b4ef4: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xc0;
    *(uint8_t*)0x7fff001fed0e = 0x1d;
    *(uint8_t*)0x7fff001fed0d = 0x87;
    *(uint8_t*)0x7fff001fed0c = 0xd2;
    *(uint8_t*)0x7fff001fed0b = 0xbe;
    *(uint8_t*)0x7fff001fed0a = 0x8b;
    *(uint8_t*)0x7fff001fed09 = 0x2f;
    *(uint64_t*)0x7fff001fed08 = v10712;

    // 0x1410b4fc1: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v10948;

    // 0x1410b5008: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v11028;

    // 0x1410b501d: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v11050;

    // 0x1410b50d5: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v11268;

    // 0x1410b50d9: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v11126;

    // 0x1410b50e4: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v11260;

    // 0x1410b510b: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v11342;

    // 0x1410b5117: mov dword ptr [rbp - 0x9c], ecx
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1410b515b: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v11438;

    // 0x1410b5168: mov dword ptr [rbp - 0x94], ecx
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1410b51ae: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v11536;

    // 0x1410b51bd: mov dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1410b51f2: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v11616;

    // 0x1410b5200: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v11645;

    // 0x1410b520d: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v11322;

    // 0x1410b5297: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf5f8ebdb09e10202;

    // 0x1410b529e: mov qword ptr [rbp - 0x120], r8
    *(uint64_t*)0x7fff001fed10 = v11840;

    // 0x1410b52e0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf249278ac1cc50bc;

    // 0x1410b52e6: mov dword ptr [rbp - 0xa0], edx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1410b531c: mov byte ptr [r9 + rcx], bl
    *(uint8_t*)0x1af = 0x0;

    // 0x1410b5345: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6d9c6d694e1a360c;

    // 0x1410b534e: mov dword ptr [rbp - 0xc], edx
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x1410b5384: mov dword ptr [r13 + rcx], edi
    *(uint8_t*)0x1ab = 0x0;
    *(uint8_t*)0x1aa = 0x0;
    *(uint8_t*)0x1a9 = 0x0;
    *(uint8_t*)0x1a8 = 0x1;
    *(uint32_t*)0x1a8 = 0x1;

    // 0x1410b5393: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v12119;

    // 0x1410b541a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v12287;

    // 0x1410b5432: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4a861fb11bd2a0f9;

    // 0x1410b5477: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe5117e14df2847b8;

    // 0x1410b54b9: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3c7d2c7ddc2b2c26;

    // 0x1410b5543: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v12507;

    // 0x1410b554e: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v12680;

    // 0x1410b55dd: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t918;
    *(uint8_t*)0x7fff001fedfe = t919;
    *(uint8_t*)0x7fff001fedfd = t920;
    *(uint8_t*)0x7fff001fedfc = t921;
    *(uint8_t*)0x7fff001fedfb = t922;
    *(uint8_t*)0x7fff001fedfa = t923;
    *(uint8_t*)0x7fff001fedf9 = t924;
    *(uint64_t*)0x7fff001fedf8 = v12837;

    // 0x1410b560a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v12881;

    // 0x1410b5693: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v13023;

    // 0x1410b569b: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v13038;

    // 0x1410b56a2: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v13051;

    // 0x1410b572e: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v13218;

    // 0x1410b573b: mov edi, r10d
    *(bytes<0>*)<sym> = t925;

    // 0x1410b573e: and edi, esi
    *(bytes<0>*)<sym> = t926;

    // 0x1410b5740: lea r9d, [rdx + r10]
    *(bytes<0>*)<sym> = t927;

    // 0x1410b5744: and r9d, esi
    *(bytes<0>*)<sym> = t928;

    // 0x1410b574e: mov r11d, eax
    *(bytes<0>*)<sym> = t929;

    // 0x1410b5751: and r11d, esi
    *(bytes<0>*)<sym> = t930;

    // 0x1410b575d: cmp edi, r9d
    *(bytes<0>*)<sym> = t931;

    // 0x1410b577b: mov qword ptr [rdi + r13], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0xc;
    *(uint8_t*)0x7fff001fecd1 = 0xcb;
    *(uint64_t*)0x7fff001fecd0 = v13315;

    // 0x1410b577f: add ecx, ebx
    *(bytes<0>*)<sym> = t932;

    // 0x1410b5781: add eax, ecx
    *(bytes<0>*)<sym> = t933;

    // 0x1410b5783: and esi, eax
    *(bytes<0>*)<sym> = t934;

    // 0x1410b5794: add edx, r10d
    *(bytes<0>*)<sym> = t935;

    // 0x1410b5799: cmp r11d, esi
    *(bytes<0>*)<sym> = t936;

    // 0x1410b57a7: mov qword ptr [r12], rdi
    *(uint64_t*)0x7fff001fee40 = v13408;

    // 0x1410b57af: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t937;
    *(uint8_t*)0x7fff001fee4e = t938;
    *(uint8_t*)0x7fff001fee4d = t939;
    *(uint8_t*)0x7fff001fee4c = t940;
    *(uint8_t*)0x7fff001fee4b = t941;
    *(uint8_t*)0x7fff001fee4a = t942;
    *(uint8_t*)0x7fff001fee49 = t943;
    *(uint64_t*)0x7fff001fee48 = v13421;

    // 0x1410b57b8: mov qword ptr [r12 + 0x88], rdi
    *(uint64_t*)0x7fff001feec8 = v13434;

    // 0x1410b57c7: mov qword ptr [r12 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v13449;

    // 0x1410b57d1: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t944;

    // 0x1410b57db: and esi, ebx
    *(bytes<0>*)<sym> = t945;

    // 0x1410b57dd: or esi, eax
    *(bytes<0>*)<sym> = t946;

    // 0x1410b57df: add esi, edx
    *(bytes<0>*)<sym> = t947;

    // 0x1410b5866: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v13677;

    // 0x1410b5994: mov dword ptr [r12 + 0x1a1], r11d
    *(uint32_t*)0x7fff001fefe1 = 0x4049dc7c;

    // 0x1410b59a0: mov word ptr [r12 + 0x1a5], r11w
    *(uint16_t*)0x7fff001fefe5 = 0x1;

    // 0x1410b59df: mov word ptr [r12 + 0x1ad], cx
    *(uint16_t*)0x7fff001fefed = 0x7adc;

    // 0x1410b59ec: mov dword ptr [r12 + 0x1a9], eax
    *(uint32_t*)0x7fff001fefe9 = 0xd0f8e1b7;

    // 0x1410b5a05: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v14123;

    // 0x142ab1e88: push rbp
    *(uint8_t*)0x7fff001fee37 = t948;
    *(uint8_t*)0x7fff001fee36 = t949;
    *(uint8_t*)0x7fff001fee35 = t950;
    *(uint8_t*)0x7fff001fee34 = t951;
    *(uint8_t*)0x7fff001fee33 = t952;
    *(uint8_t*)0x7fff001fee32 = t953;
    *(uint8_t*)0x7fff001fee31 = t954;
    *(uint64_t*)0x7fff001fee30 = v14266;

    // 0x142ab1ebc: cmp r11, rax
    *(bytes<0>*)<sym> = 0x750bf6075ba2fc4b;

    // 0x142ab1ec3: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v14323;

    // 0x142ab1ed6: cmp r11, rax
    *(bytes<0>*)<sym> = 0x750bf6075ba2fc4c;

    // 0x142ab1eed: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v14293;

    // 0x142ab1f18: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x502274a33b9dc0e8;

    // 0x142ab1f56: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xe9a18ed514fd133e;

    // 0x142ab1f61: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v14485;

    // 0x142ab1f92: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0xf1;
    *(uint8_t*)0x7fff001fed4e = 0x5c;
    *(uint8_t*)0x7fff001fed4d = 0xf3;
    *(uint8_t*)0x7fff001fed4c = 0x65;
    *(uint8_t*)0x7fff001fed4b = 0x4b;
    *(uint8_t*)0x7fff001fed4a = 0xac;
    *(uint8_t*)0x7fff001fed49 = 0x2e;
    *(uint64_t*)0x7fff001fed48 = v14556;

    // 0x142ab1fb7: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x6c;
    *(uint8_t*)0x7fff001fed46 = 0xc1;
    *(uint8_t*)0x7fff001fed45 = 0x13;
    *(uint8_t*)0x7fff001fed44 = 0x1d;
    *(uint8_t*)0x7fff001fed43 = 0xb6;
    *(uint8_t*)0x7fff001fed42 = 0x79;
    *(uint8_t*)0x7fff001fed41 = 0x96;
    *(uint64_t*)0x7fff001fed40 = v14590;

    // 0x142ab1fcf: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xfb;
    *(uint8_t*)0x7fff001fed3e = 0x86;
    *(uint8_t*)0x7fff001fed3d = 0xf2;
    *(uint8_t*)0x7fff001fed3c = 0x6e;
    *(uint8_t*)0x7fff001fed3b = 0x16;
    *(uint8_t*)0x7fff001fed3a = 0xdc;
    *(uint8_t*)0x7fff001fed39 = 0xc;
    *(uint64_t*)0x7fff001fed38 = v14615;

    // 0x142ab1fdd: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v14642;

    // 0x142ab1fe9: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t955;
    *(uint8_t*)0x7fff001fee06 = t956;
    *(uint8_t*)0x7fff001fee05 = t957;
    *(uint8_t*)0x7fff001fee04 = t958;
    *(uint8_t*)0x7fff001fee03 = t959;
    *(uint8_t*)0x7fff001fee02 = t960;
    *(uint8_t*)0x7fff001fee01 = t961;
    *(uint64_t*)0x7fff001fee00 = v14655;

    // 0x142ab1ff2: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t962;
    *(uint8_t*)0x7fff001fedfe = t963;
    *(uint8_t*)0x7fff001fedfd = t964;
    *(uint8_t*)0x7fff001fedfc = t965;
    *(uint8_t*)0x7fff001fedfb = t966;
    *(uint8_t*)0x7fff001fedfa = t967;
    *(uint8_t*)0x7fff001fedf9 = t968;
    *(uint64_t*)0x7fff001fedf8 = v14668;

    // 0x142ab1ffe: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v14681;

    // 0x142ab200d: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0x51;
    *(uint8_t*)0x7fff001fed2d = 0xaf;
    *(uint8_t*)0x7fff001fed2c = 0xd7;
    *(uint8_t*)0x7fff001fed2b = 0xed;
    *(uint8_t*)0x7fff001fed2a = 0x55;
    *(uint8_t*)0x7fff001fed29 = 0x8c;
    *(uint64_t*)0x7fff001fed28 = v14694;

    // 0x142ab202c: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v14711;

    // 0x142ab203d: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001ff027 = 0x68;
    *(uint8_t*)0x7fff001ff026 = 0x48;
    *(uint8_t*)0x7fff001ff025 = 0x5;
    *(uint8_t*)0x7fff001ff024 = 0x8b;
    *(uint8_t*)0x7fff001ff023 = 0xcd;
    *(uint8_t*)0x7fff001ff022 = 0x55;
    *(uint8_t*)0x7fff001ff021 = 0xa2;
    *(uint64_t*)0x7fff001ff020 = v14634;

    // 0x142ab209c: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t969;
    *(uint8_t*)0x7fff001fed26 = t970;
    *(uint8_t*)0x7fff001fed25 = t971;
    *(uint8_t*)0x7fff001fed24 = t972;
    *(uint8_t*)0x7fff001fed23 = t973;
    *(uint8_t*)0x7fff001fed22 = t974;
    *(uint8_t*)0x7fff001fed21 = t975;
    *(uint64_t*)0x7fff001fed20 = v14709;

    // 0x142ab2148: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v14520;

    // 0x142ab21a4: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v14996;

    // 0x142ab21d6: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v15223;

    // 0x142ab21f4: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v14295;

    // 0x142ab222c: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v14707;

    // 0x142ab2267: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v13406;

    // 0x142ab22b8: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab22be: cmp eax, edi
    *(bytes<0>*)<sym> = 0x6b41ec9;

    // 0x142ab22ee: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab22fb: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab2305: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x5025aa1;

    // 0x142ab2316: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v15665;

    // 0x142ab234b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xb7;
    *(uint8_t*)0x7fff001fed5e = 0x50;
    *(uint8_t*)0x7fff001fed5d = 0x25;
    *(uint8_t*)0x7fff001fed5c = 0xaa;
    *(uint8_t*)0x7fff001fed5b = 0x16;
    *(uint8_t*)0x7fff001fed5a = 0xb4;
    *(uint8_t*)0x7fff001fed59 = 0x1e;
    *(uint64_t*)0x7fff001fed58 = v15724;

    // 0x142ab23b3: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v15844;

    // 0x142ab241f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x62;
    *(uint8_t*)0x7fff001fed56 = 0x4a;
    *(uint8_t*)0x7fff001fed55 = 0x48;
    *(uint8_t*)0x7fff001fed54 = 0xaa;
    *(uint8_t*)0x7fff001fed53 = 0x3b;
    *(uint8_t*)0x7fff001fed52 = 0x4c;
    *(uint8_t*)0x7fff001fed51 = 0x13;
    *(uint64_t*)0x7fff001fed50 = v15978;

    // 0x142ab2448: mov dword ptr [rbp - 0x4c], eax
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x142ab248c: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x142ab24d2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x769139355c4490b1;

    // 0x142ab24d8: mov dword ptr [rbp - 0x44], edx
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x142ab24e8: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v16225;

    // 0x142ab2579: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v16396;

    // 0x142ab2597: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v16434;

    // 0x142ab25ab: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v16460;

    // 0x142ab25d6: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v15878;

    // 0x142ab260c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7b = 0xeb;
    *(uint8_t*)0x7fff001fed7a = 0xab;
    *(uint8_t*)0x7fff001fed79 = 0x40;
    *(uint64_t*)0x7fff001fed78 = v16581;

    // 0x142ab2624: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v16605;

    // 0x142ab2657: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0xd9;
    *(uint8_t*)0x7fff001fed66 = 0x10;
    *(uint8_t*)0x7fff001fed65 = 0xe0;
    *(uint8_t*)0x7fff001fed64 = 0x96;
    *(uint8_t*)0x7fff001fed63 = 0x56;
    *(uint8_t*)0x7fff001fed62 = 0xf7;
    *(uint8_t*)0x7fff001fed61 = 0x61;
    *(uint64_t*)0x7fff001fed60 = v16676;

    // 0x142ab2742: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v16946;

    // 0x142ab278f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6f4c8523f55d5fb5;

    // 0x142ab27a2: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v17055;

    // 0x142ab27d5: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v17126;

    // 0x142ab27e5: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v16776;

    // 0x142ab28c9: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v17405;

    // 0x142ab2914: mov qword ptr [rcx + rbx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xd2;
    *(uint64_t*)0x7fff001ff008 = v17477;

    // 0x142ab292f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1f3f95764164a200;

    // 0x142ab29aa: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v17668;

    // 0x142ab2a40: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v17656;

    // 0x142ab2ad5: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v17779;

    // 0x142ab2afd: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v18144;

    // 0x142ab2ba4: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab2bad: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x142ab2bd7: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab2be8: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab2bf4: test edx, 0x1ff80001
    *(bytes<0>*)<sym> = 0x1ff80001;

    // 0x142ab2c00: cmp r15d, eax
    *(bytes<0>*)<sym> = 0xfff80001;

    // 0x142ab2d49: mov qword ptr [r11], rcx
    *(uint64_t*)0x7fff001fee40 = v18905;

    // 0x142ab2d4c: mov qword ptr [r11 + 8], r12
    *(uint64_t*)0x7fff001fee48 = v17913;

    // 0x142ab2d54: mov qword ptr [r11 + 0x30], rcx
    *(uint64_t*)0x7fff001fee70 = v18929;

    // 0x142ab2d58: mov qword ptr [r11 + 0x88], r14
    *(uint64_t*)0x7fff001feec8 = v18255;

    // 0x142ab2d5f: mov qword ptr [r11 + 0xe8], r9
    *(uint64_t*)0x7fff001fef28 = v18714;

    // 0x142ab2d66: mov qword ptr [r11 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v18867;

    // 0x142ab2dd5: mov qword ptr [r11 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v19112;

    // 0x142ab2e2d: mov qword ptr [r11 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v19199;

    // 0x142ab2e3e: mov qword ptr [r11 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v19218;

    // 0x142ab2e4f: mov qword ptr [r11 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v19231;

    // 0x142ab2e6a: mov qword ptr [r11 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v19254;

    // 0x1404245c4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x45;
    *(uint64_t*)0x7fff001feff8 = 0x1404245c8;

    // 0x1401bd27e: push r15
    *(uint8_t*)0x7fff001feff7 = t976;
    *(uint8_t*)0x7fff001feff6 = t977;
    *(uint8_t*)0x7fff001feff5 = t978;
    *(uint8_t*)0x7fff001feff4 = t979;
    *(uint8_t*)0x7fff001feff3 = t980;
    *(uint8_t*)0x7fff001feff2 = t981;
    *(uint8_t*)0x7fff001feff1 = t982;
    *(uint64_t*)0x7fff001feff0 = v19557;

    // 0x1401bd280: push r14
    *(uint8_t*)0x7fff001fefef = t983;
    *(uint8_t*)0x7fff001fefee = t984;
    *(uint8_t*)0x7fff001fefed = t985;
    *(uint8_t*)0x7fff001fefec = t986;
    *(uint8_t*)0x7fff001fefeb = t987;
    *(uint8_t*)0x7fff001fefea = t988;
    *(uint64_t*)0x7fff001fefe8 = v19533;

    // 0x1401bd282: push r13
    *(uint8_t*)0x7fff001fefe7 = t989;
    *(uint8_t*)0x7fff001fefe6 = t990;
    *(uint8_t*)0x7fff001fefe5 = t991;
    *(uint8_t*)0x7fff001fefe4 = t992;
    *(uint8_t*)0x7fff001fefe3 = t993;
    *(uint8_t*)0x7fff001fefe2 = t994;
    *(uint64_t*)0x7fff001fefe0 = v19555;

    // 0x1401bd284: push r12
    *(uint64_t*)0x7fff001fefd8 = v19531;

    // 0x1401bd286: push rsi
    *(uint64_t*)0x7fff001fefd0 = v19541;

    // 0x1401bd287: push rdi
    *(uint8_t*)0x7fff001fefcf = t995;
    *(uint8_t*)0x7fff001fefce = t996;
    *(uint8_t*)0x7fff001fefcd = t997;
    *(uint8_t*)0x7fff001fefcc = t998;
    *(uint8_t*)0x7fff001fefcb = t999;
    *(uint8_t*)0x7fff001fefca = t1000;
    *(uint8_t*)0x7fff001fefc9 = t1001;
    *(uint64_t*)0x7fff001fefc8 = v19573;

    // 0x1401bd288: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1002;
    *(uint8_t*)0x7fff001fefc6 = t1003;
    *(uint8_t*)0x7fff001fefc5 = t1004;
    *(uint8_t*)0x7fff001fefc4 = t1005;
    *(uint8_t*)0x7fff001fefc3 = t1006;
    *(uint8_t*)0x7fff001fefc2 = t1007;
    *(uint8_t*)0x7fff001fefc1 = t1008;
    *(uint64_t*)0x7fff001fefc0 = v19563;

    // 0x1401bd289: push rbx
    *(uint8_t*)0x7fff001fefbf = t1009;
    *(uint8_t*)0x7fff001fefbe = t1010;
    *(uint8_t*)0x7fff001fefbd = t1011;
    *(uint8_t*)0x7fff001fefbc = t1012;
    *(uint8_t*)0x7fff001fefbb = t1013;
    *(uint8_t*)0x7fff001fefba = t1014;
    *(uint8_t*)0x7fff001fefb9 = t1015;
    *(uint64_t*)0x7fff001fefb8 = v19571;

    // 0x1401bd2be: mov qword ptr [rsp + 0x30], rax
    *(uint64_t*)0x7fff001fefa0 = v19705;

    // 0x1401bd2c3: test rdx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401bd2c9: test rax, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404245d0: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x45;
    *(uint64_t*)0x7fff001fee38 = 0x1404245d5;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v19760;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x80;
    *(uint64_t*)0x7fff001fee70 = v19527;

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
    *(uint64_t*)0x7fff001fee88 = v19808;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t1016;
    *(uint8_t*)0x7fff001fee96 = t1017;
    *(uint8_t*)0x7fff001fee95 = t1018;
    *(uint8_t*)0x7fff001fee94 = t1019;
    *(uint8_t*)0x7fff001fee93 = t1020;
    *(uint8_t*)0x7fff001fee92 = t1021;
    *(uint8_t*)0x7fff001fee91 = t1022;
    *(uint64_t*)0x7fff001fee90 = v19814;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = 0x68;
    *(uint8_t*)0x7fff001feece = 0x48;
    *(uint8_t*)0x7fff001feecd = 0x5;
    *(uint8_t*)0x7fff001feecc = 0x8b;
    *(uint8_t*)0x7fff001feecb = 0xcd;
    *(uint8_t*)0x7fff001feeca = 0x55;
    *(uint8_t*)0x7fff001feec9 = 0xa2;
    *(uint64_t*)0x7fff001feec8 = v19805;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v19786;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v20029;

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
    *(uint64_t*)0x7fff001fee30 = v20043;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v20077;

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
    *(uint64_t*)0x7fff001fee28 = v20090;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t1023;
    *(uint8_t*)0x7fff001fee26 = t1024;
    *(uint8_t*)0x7fff001fee25 = t1025;
    *(uint8_t*)0x7fff001fee24 = t1026;
    *(uint8_t*)0x7fff001fee23 = t1027;
    *(uint8_t*)0x7fff001fee22 = t1028;
    *(uint8_t*)0x7fff001fee21 = t1029;
    *(uint64_t*)0x7fff001fee20 = v19796;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v20152;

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
    *(uint8_t*)0x7fff001fef2f = 0xff;
    *(uint8_t*)0x7fff001fef2e = 0x51;
    *(uint8_t*)0x7fff001fef2d = 0xaf;
    *(uint8_t*)0x7fff001fef2c = 0xd7;
    *(uint8_t*)0x7fff001fef2b = 0xed;
    *(uint8_t*)0x7fff001fef2a = 0x55;
    *(uint8_t*)0x7fff001fef29 = 0x8c;
    *(uint64_t*)0x7fff001fef28 = v19709;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v20168;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t1030;
    *(uint8_t*)0x7fff001fef3e = t1031;
    *(uint8_t*)0x7fff001fef3d = t1032;
    *(uint8_t*)0x7fff001fef3c = t1033;
    *(uint8_t*)0x7fff001fef3b = t1034;
    *(uint8_t*)0x7fff001fef3a = t1035;
    *(uint8_t*)0x7fff001fef39 = t1036;
    *(uint64_t*)0x7fff001fef38 = v19811;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t1037;
    *(uint8_t*)0x7fff001fef46 = t1038;
    *(uint8_t*)0x7fff001fef45 = t1039;
    *(uint8_t*)0x7fff001fef44 = t1040;
    *(uint8_t*)0x7fff001fef43 = t1041;
    *(uint8_t*)0x7fff001fef42 = t1042;
    *(uint8_t*)0x7fff001fef41 = t1043;
    *(uint64_t*)0x7fff001fef40 = v19817;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v19559;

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
    *(uint8_t*)0x7fff001fef67 = t1044;
    *(uint8_t*)0x7fff001fef66 = t1045;
    *(uint8_t*)0x7fff001fef65 = t1046;
    *(uint8_t*)0x7fff001fef64 = t1047;
    *(uint8_t*)0x7fff001fef63 = t1048;
    *(uint8_t*)0x7fff001fef62 = t1049;
    *(uint8_t*)0x7fff001fef61 = t1050;
    *(uint64_t*)0x7fff001fef60 = v19799;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0xd;
    *(uint8_t*)0x7fff001fef6a = 0x51;
    *(uint8_t*)0x7fff001fef69 = 0xc2;
    *(uint64_t*)0x7fff001fef68 = v19735;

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
    *(uint8_t*)0x7fff001fef97 = t1051;
    *(uint8_t*)0x7fff001fef96 = t1052;
    *(uint8_t*)0x7fff001fef95 = t1053;
    *(uint8_t*)0x7fff001fef94 = t1054;
    *(uint8_t*)0x7fff001fef93 = t1055;
    *(uint8_t*)0x7fff001fef92 = t1056;
    *(uint8_t*)0x7fff001fef91 = t1057;
    *(uint64_t*)0x7fff001fef90 = v20165;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t1058;
    *(uint8_t*)0x7fff001fef9e = t1059;
    *(uint8_t*)0x7fff001fef9d = t1060;
    *(uint8_t*)0x7fff001fef9c = t1061;
    *(uint8_t*)0x7fff001fef9b = t1062;
    *(uint8_t*)0x7fff001fef9a = t1063;
    *(uint8_t*)0x7fff001fef99 = t1064;
    *(uint64_t*)0x7fff001fef98 = v19802;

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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v19577;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1404245df: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v20439;

    // 0x140172341: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v20472;

    // 0x14017234f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v20491;

    // 0x140172361: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x21;
    *(uint8_t*)0x7fff001fefe6 = 0xbd;
    *(uint8_t*)0x7fff001fefe5 = 0xbe;
    *(uint8_t*)0x7fff001fefe4 = 0xa2;
    *(uint8_t*)0x7fff001fefe3 = 0x86;
    *(uint8_t*)0x7fff001fefe2 = 0xb2;
    *(uint64_t*)0x7fff001fefe0 = v20504;

    // 0x140172373: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x18;
    *(uint8_t*)0x7fff001fefee = 0x48;
    *(uint8_t*)0x7fff001fefed = 0x3e;
    *(uint8_t*)0x7fff001fefec = 0xab;
    *(uint8_t*)0x7fff001fefeb = 0x9e;
    *(uint8_t*)0x7fff001fefea = 0x42;
    *(uint64_t*)0x7fff001fefe8 = v20517;

    // 0x140172388: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0x93;
    *(uint8_t*)0x7fff001feff6 = 0xa2;
    *(uint8_t*)0x7fff001feff5 = 0x25;
    *(uint8_t*)0x7fff001feff4 = 0x82;
    *(uint8_t*)0x7fff001feff3 = 0xef;
    *(uint8_t*)0x7fff001feff2 = 0xe7;
    *(uint8_t*)0x7fff001feff1 = 0x40;
    *(uint64_t*)0x7fff001feff0 = v20532;

    // 0x140773024: push rbp
    *(uint8_t*)0x7fff001fee37 = t1044;
    *(uint8_t*)0x7fff001fee36 = t1045;
    *(uint8_t*)0x7fff001fee35 = t1046;
    *(uint8_t*)0x7fff001fee34 = t1047;
    *(uint8_t*)0x7fff001fee33 = t1048;
    *(uint8_t*)0x7fff001fee32 = t1049;
    *(uint8_t*)0x7fff001fee31 = t1050;
    *(uint64_t*)0x7fff001fee30 = v19799;

    // 0x140773098: mov qword ptr [rsp + 0xc0], r8
    *(uint8_t*)0x7fff001fee2f = t1065;
    *(uint8_t*)0x7fff001fee2e = t1066;
    *(uint8_t*)0x7fff001fee2d = t1067;
    *(uint8_t*)0x7fff001fee2c = t1068;
    *(uint8_t*)0x7fff001fee2b = t1069;
    *(uint8_t*)0x7fff001fee2a = t1070;
    *(uint8_t*)0x7fff001fee29 = t1071;
    *(uint64_t*)0x7fff001fee28 = v20699;

    // 0x1407730ec: mov qword ptr [rsp + 0x98], rcx
    *(uint8_t*)0x7fff001fee07 = t1072;
    *(uint8_t*)0x7fff001fee06 = t1073;
    *(uint8_t*)0x7fff001fee05 = t1074;
    *(uint8_t*)0x7fff001fee04 = t1075;
    *(uint8_t*)0x7fff001fee03 = t1076;
    *(uint8_t*)0x7fff001fee02 = t1077;
    *(uint8_t*)0x7fff001fee01 = t1078;
    *(uint64_t*)0x7fff001fee00 = v20789;

    // 0x1407730fe: mov qword ptr [rsp + 0xb0], r10
    *(uint8_t*)0x7fff001fee1f = t1079;
    *(uint8_t*)0x7fff001fee1e = t1080;
    *(uint8_t*)0x7fff001fee1d = t1081;
    *(uint8_t*)0x7fff001fee1c = t1082;
    *(uint8_t*)0x7fff001fee1b = t1083;
    *(uint8_t*)0x7fff001fee1a = t1084;
    *(uint8_t*)0x7fff001fee19 = t1085;
    *(uint64_t*)0x7fff001fee18 = v20597;

    // 0x140773138: mov qword ptr [rsp + 0xa0], rcx
    *(uint8_t*)0x7fff001fee0f = t1086;
    *(uint8_t*)0x7fff001fee0e = t1087;
    *(uint8_t*)0x7fff001fee0d = t1088;
    *(uint8_t*)0x7fff001fee0c = t1089;
    *(uint8_t*)0x7fff001fee0b = t1090;
    *(uint8_t*)0x7fff001fee0a = t1091;
    *(uint8_t*)0x7fff001fee09 = t1092;
    *(uint64_t*)0x7fff001fee08 = v20880;

    // 0x14077318d: mov qword ptr [rsp + 0x88], rcx
    *(uint8_t*)0x7fff001fedf7 = t1093;
    *(uint8_t*)0x7fff001fedf6 = t1094;
    *(uint8_t*)0x7fff001fedf5 = t1095;
    *(uint8_t*)0x7fff001fedf4 = t1096;
    *(uint8_t*)0x7fff001fedf3 = t1097;
    *(uint8_t*)0x7fff001fedf2 = t1098;
    *(uint8_t*)0x7fff001fedf1 = t1099;
    *(uint64_t*)0x7fff001fedf0 = v20976;

    // 0x14077319d: and ecx, esi
    *(bytes<0>*)<sym> = t1100;

    // 0x14077319f: mov qword ptr [rsp + 0x40], rcx
    *(uint8_t*)0x7fff001fedaf = t1101;
    *(uint8_t*)0x7fff001fedae = t1102;
    *(uint8_t*)0x7fff001fedad = t1103;
    *(uint8_t*)0x7fff001fedac = t1104;
    *(uint8_t*)0x7fff001fedab = t1105;
    *(uint8_t*)0x7fff001fedaa = t1106;
    *(uint8_t*)0x7fff001feda9 = t1107;
    *(uint64_t*)0x7fff001feda8 = v20999;

    // 0x1407731c7: mov qword ptr [rsp + 0xa8], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x40;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x3d;
    *(uint64_t*)0x7fff001fee10 = v20954;

    // 0x140773212: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v21155;

    // 0x14077321d: mov qword ptr [rsp + 0x38], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v21168;

    // 0x140773242: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x364b5cf971bfbe58;

    // 0x140773315: mov qword ptr [rsp + 0x70], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v21352;

    // 0x140773351: mov qword ptr [rsp + 0x28], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v21515;

    // 0x1407733a3: mov qword ptr [rsp + 0xb8], rdi
    *(uint8_t*)0x7fff001fee27 = 0x3c;
    *(uint8_t*)0x7fff001fee26 = 0x98;
    *(uint8_t*)0x7fff001fee25 = 0xfa;
    *(uint8_t*)0x7fff001fee24 = 0x66;
    *(uint8_t*)0x7fff001fee23 = 0x75;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x23;
    *(uint64_t*)0x7fff001fee20 = v21616;

    // 0x140773427: mov dword ptr [rsp + 0x14], ebx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint32_t*)0x7fff001fed7c = 0x1;

    // 0x14077342e: mov qword ptr [rsp + 0x18], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v21777;

    // 0x140773447: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v20435;

    // 0x14077344e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6e2bde5876e0c70e;

    // 0x140773457: mov qword ptr [rsp + 8], rdx
    *(uint64_t*)0x7fff001fed70 = v21836;

    // 0x140773495: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd84b35e82f998a85;

    // 0x1407734ad: mov qword ptr [rsp + 0x90], r9
    *(uint8_t*)0x7fff001fedff = 0x18;
    *(uint8_t*)0x7fff001fedfe = 0x48;
    *(uint8_t*)0x7fff001fedfd = 0x3e;
    *(uint8_t*)0x7fff001fedfc = 0xab;
    *(uint8_t*)0x7fff001fedfb = 0x9e;
    *(uint8_t*)0x7fff001fedfa = 0x42;
    *(uint8_t*)0x7fff001fedf9 = 0x6e;
    *(uint64_t*)0x7fff001fedf8 = v21660;

    // 0x1407734ec: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x873a6a2c11c06029;

    // 0x140773522: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fedc7 = 0x6a;
    *(uint8_t*)0x7fff001fedc6 = 0x4f;
    *(uint8_t*)0x7fff001fedc5 = 0xa2;
    *(uint8_t*)0x7fff001fedc4 = 0x4f;
    *(uint8_t*)0x7fff001fedc3 = 0xf1;
    *(uint8_t*)0x7fff001fedc2 = 0x3f;
    *(uint8_t*)0x7fff001fedc1 = 0x8;
    *(uint64_t*)0x7fff001fedc0 = v22080;

    // 0x14077354c: mov qword ptr [rsp + 0x30], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v22140;

    // 0x140773562: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4ca0109376e677a;

    // 0x140773658: mov qword ptr [rsp + 0x60], rdi
    *(uint8_t*)0x7fff001fedcf = 0x93;
    *(uint8_t*)0x7fff001fedce = 0xa2;
    *(uint8_t*)0x7fff001fedcd = 0x25;
    *(uint8_t*)0x7fff001fedcc = 0x82;
    *(uint8_t*)0x7fff001fedcb = 0xef;
    *(uint8_t*)0x7fff001fedca = 0xe7;
    *(uint8_t*)0x7fff001fedc9 = 0x40;
    *(uint64_t*)0x7fff001fedc8 = v22179;

    // 0x140773663: mov qword ptr [rsp + 0x20], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v22466;

    // 0x1407736e2: mov qword ptr [rsp + 0x68], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x28;
    *(uint8_t*)0x7fff001fedd6 = 0x2d;
    *(uint8_t*)0x7fff001fedd5 = 0xb8;
    *(uint8_t*)0x7fff001fedd4 = 0x31;
    *(uint8_t*)0x7fff001fedd3 = 0xc5;
    *(uint8_t*)0x7fff001fedd2 = 0x12;
    *(uint8_t*)0x7fff001fedd1 = 0xe3;
    *(uint64_t*)0x7fff001fedd0 = v22639;

    // 0x1407736fa: and edi, r15d
    *(bytes<0>*)<sym> = t1108;

    // 0x140773707: mov qword ptr [rsp + 0x78], rcx
    *(uint8_t*)0x7fff001fede7 = t1109;
    *(uint8_t*)0x7fff001fede6 = t1110;
    *(uint8_t*)0x7fff001fede5 = t1111;
    *(uint8_t*)0x7fff001fede4 = t1112;
    *(uint8_t*)0x7fff001fede3 = t1113;
    *(uint8_t*)0x7fff001fede2 = t1114;
    *(uint8_t*)0x7fff001fede1 = t1115;
    *(uint64_t*)0x7fff001fede0 = v22690;

    // 0x140773738: mov qword ptr [rsp + 0x50], rdi
    *(uint8_t*)0x7fff001fedbf = t1116;
    *(uint8_t*)0x7fff001fedbe = t1117;
    *(uint8_t*)0x7fff001fedbd = t1118;
    *(uint8_t*)0x7fff001fedbc = t1119;
    *(uint8_t*)0x7fff001fedbb = t1120;
    *(uint8_t*)0x7fff001fedba = t1121;
    *(uint8_t*)0x7fff001fedb9 = t1122;
    *(uint64_t*)0x7fff001fedb8 = v22679;

    // 0x14077373d: or esi, eax
    *(bytes<0>*)<sym> = t1123;

    // 0x14077378c: mov qword ptr [rsp], rcx
    *(uint8_t*)0x7fff001fed6f = t1124;
    *(uint8_t*)0x7fff001fed6e = t1125;
    *(uint8_t*)0x7fff001fed6d = t1126;
    *(uint8_t*)0x7fff001fed6c = t1127;
    *(uint8_t*)0x7fff001fed6b = t1128;
    *(uint8_t*)0x7fff001fed6a = t1129;
    *(uint8_t*)0x7fff001fed69 = t1130;
    *(uint64_t*)0x7fff001fed68 = v22840;

    // 0x1407737a6: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fed77 = 0x21;
    *(uint8_t*)0x7fff001fed76 = 0xbd;
    *(uint8_t*)0x7fff001fed75 = 0xbe;
    *(uint8_t*)0x7fff001fed74 = 0xa2;
    *(uint8_t*)0x7fff001fed73 = 0x86;
    *(uint8_t*)0x7fff001fed72 = 0xb2;
    *(uint8_t*)0x7fff001fed71 = 0x1b;
    *(uint64_t*)0x7fff001fed70 = v22857;

    // 0x1407737ab: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t1131;
    *(uint8_t*)0x7fff001fee46 = t1132;
    *(uint8_t*)0x7fff001fee45 = t1133;
    *(uint8_t*)0x7fff001fee44 = t1134;
    *(uint8_t*)0x7fff001fee43 = t1135;
    *(uint8_t*)0x7fff001fee42 = t1136;
    *(uint8_t*)0x7fff001fee41 = t1137;
    *(uint64_t*)0x7fff001fee40 = v22698;

    // 0x1407737c5: mov qword ptr [r12 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v22891;

    // 0x1407737ca: mov qword ptr [r12 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v22904;

    // 0x14077384b: mov qword ptr [r12 + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v22987;

    // 0x140773850: mov qword ptr [r12 + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v23000;

    // 0x140773862: movzx eax, cl
    *(bytes<0>*)<sym> = t1138;
    *(bytes<0>*)<sym> = t1139;

    // 0x140773865: and eax, 1
    *(bytes<0>*)<sym> = t1140;

    // 0x1407738d8: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t1141;
    *(uint8_t*)0x7fff001fef36 = t1142;
    *(uint8_t*)0x7fff001fef35 = t1143;
    *(uint8_t*)0x7fff001fef34 = t1144;
    *(uint8_t*)0x7fff001fef33 = t1145;
    *(uint8_t*)0x7fff001fef32 = t1146;
    *(uint8_t*)0x7fff001fef31 = t1147;
    *(uint64_t*)0x7fff001fef30 = v23197;

    // 0x140773987: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t1148;
    *(uint8_t*)0x7fff001fef96 = t1149;
    *(uint8_t*)0x7fff001fef95 = t1150;
    *(uint8_t*)0x7fff001fef94 = t1151;
    *(uint8_t*)0x7fff001fef93 = t1152;
    *(uint8_t*)0x7fff001fef92 = t1153;
    *(uint8_t*)0x7fff001fef91 = t1154;
    *(uint64_t*)0x7fff001fef90 = v23353;

    // 0x140773a5f: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t1155;
    *(uint8_t*)0x7fff001fef9e = t1156;
    *(uint8_t*)0x7fff001fef9d = t1157;
    *(uint8_t*)0x7fff001fef9c = t1158;
    *(uint8_t*)0x7fff001fef9b = t1159;
    *(uint8_t*)0x7fff001fef9a = t1160;
    *(uint8_t*)0x7fff001fef99 = t1161;
    *(uint64_t*)0x7fff001fef98 = v23498;

    // 0x140773a80: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v23570;

    // 0x140773a88: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v23583;

    // 0x140773bae: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1162;
    *(uint8_t*)0x7fff001fefde = t1163;
    *(uint8_t*)0x7fff001fefdd = t1164;
    *(uint8_t*)0x7fff001fefdc = t1165;
    *(uint8_t*)0x7fff001fefdb = t1166;
    *(uint8_t*)0x7fff001fefda = t1167;
    *(uint64_t*)0x7fff001fefd8 = v23944;
```
