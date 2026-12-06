# Devirtualized pseudocode — chain bdll_1803bbd52

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bbd52` |
| seed | `0xafe9da38836e0062` |
| insns_emulated | `1826` |
| expected_insns | `1765` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803a8ddc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1607 |
| raw mem_writes | 1916 |
| stmts after lifting | 3523 |
| constant-only writes before fold | 2047 |
| constant-only writes after fold  | 2047 |
| byte-stores coalesced | 195 |
| stmts killed by DCE | 1170 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff110
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2980 + v2796)
    t2 = (v2987 - v2971)
    t3 = (v3003 + v2995)
    t4 = (v3840 - v2794)
    t5 = (v3842 + v3699)
    t6 = (v3850 - v3813)
    t7 = (v3880 + v3872)
    t8 = (v3976 - v3974)
    t9 = (v3978 - v3967)
   t10 = (v3994 + v3986)
   t11 = (v3967 + v3974)
   t12 = (v4021 + v4017)
   t13 = (v4156 + v3974)
   t14 = (v4156 + v3124)
   t15 = (v4621 ^ v4617)
   t16 = (v4623 * v4617)
   t17 = (v4634 >> 0x3c)
   t18 = (v4643 >> 0x20)
   t19 = (v4645 >> (zext<64>(extract<7:0>(v4636)) & 0x3f))
   t20 = (v4652 ^ v4630)
   t21 = (v4670 * v4617)
   t22 = (v4683 ^ v4681)
   t23 = (v4685 * v4681)
   t24 = (v4696 >> 0x3c)
   t25 = (v4705 >> 0x20)
   t26 = (v4707 >> (zext<64>(extract<7:0>(v4698)) & 0x3f))
   t27 = (v4714 ^ v4692)
   t28 = (v4721 * v4681)
   t29 = (v4677 ^ v4728)
   t30 = (v4741 ^ v4739)
   t31 = (v4743 * v4739)
   t32 = (v4754 >> 0x3c)
   t33 = (v4763 >> 0x20)
   t34 = (v4765 >> (zext<64>(extract<7:0>(v4756)) & 0x3f))
   t35 = (v4779 ^ v4732)
   t36 = (v4772 ^ v4750)
   t37 = (v4788 * v4739)
   t38 = (v4795 ^ v4728)
   t39 = (v4806 ^ v4799)
   t40 = (v4808 | v4781)
   t41 = (v4824 ^ v4822)
   t42 = (v4826 * v4822)
   t43 = (v4837 >> 0x3c)
   t44 = (v4846 >> 0x20)
   t45 = (v4848 >> (zext<64>(extract<7:0>(v4839)) & 0x3f))
   t46 = (v4855 ^ v4833)
   t47 = (v4862 * v4822)
   t48 = (v4869 ^ v4728)
   t49 = (v4880 ^ v4873)
   t50 = (v4882 | v4815)
   t51 = concat(0x0, ((v4951 == 1) ? 0x1 : 0x0))
   t52 = (v4979 ^ v4977)
   t53 = (v4981 * v4977)
   t54 = (v4992 >> 0x3c)
   t55 = (v5001 >> 0x20)
   t56 = (v5003 >> (zext<64>(extract<7:0>(v4994)) & 0x3f))
   t57 = (v5010 ^ v4988)
   t58 = (v5017 * v4977)
   t59 = (v5024 ^ v4728)
   t60 = (v5064 + v5056)
   t61 = (v5082 ^ v5080)
   t62 = (v5084 * v5080)
   t63 = (v5095 >> 0x3c)
   t64 = (v5104 >> 0x20)
   t65 = (v5106 >> (zext<64>(extract<7:0>(v5097)) & 0x3f))
   t66 = (v5113 ^ v5091)
   t67 = (v5128 * v5080)
   t68 = (v5141 ^ v5139)
   t69 = (v5143 * v5139)
   t70 = (v5154 >> 0x3c)
   t71 = (v5163 >> 0x20)
   t72 = (v5165 >> (zext<64>(extract<7:0>(v5156)) & 0x3f))
   t73 = (v5172 ^ v5150)
   t74 = (v5179 * v5139)
   t75 = (v5186 ^ v5135)
   t76 = (v5197 ^ v5190)
   t77 = (v5208 ^ v5206)
   t78 = (v5210 * v5206)
   t79 = (v5221 >> 0x3c)
   t80 = (v5230 >> 0x20)
   t81 = (v5232 >> (zext<64>(extract<7:0>(v5223)) & 0x3f))
   t82 = (v5239 ^ v5217)
   t83 = (v5246 * v5206)
   t84 = (v5253 ^ v5135)
   t85 = (v5266 ^ v5264)
   t86 = (v5270 * v5264)
   t87 = (v5281 >> 0x3c)
   t88 = (v5290 >> 0x20)
   t89 = (v5292 >> (zext<64>(extract<7:0>(v5283)) & 0x3f))
   t90 = (v5306 ^ v5257)
   t91 = (v5308 | v5199)
   t92 = (v5299 ^ v5277)
   t93 = (v5322 * v5264)
   t94 = (v5329 ^ v5135)
   t95 = (v5340 ^ v5333)
   t96 = (v5342 | v5315)
   t97 = concat(0x0, ((v5414 == 1) ? 0x1 : 0x0))
   t98 = (v5420 ^ v5418)
   t99 = (v5422 * v5418)
  t100 = (v5433 >> 0x3c)
  t101 = (v5442 >> 0x20)
  t102 = (v5444 >> (zext<64>(extract<7:0>(v5435)) & 0x3f))
  t103 = (v5451 ^ v5429)
  t104 = (v5478 * v5418)
  t105 = (v5485 ^ v5135)
  t106 = (v5542 ^ v5538)
  t107 = (v5544 * v5538)
  t108 = (v5555 >> 0x3c)
  t109 = (v5564 >> 0x20)
  t110 = (v5566 >> (zext<64>(extract<7:0>(v5557)) & 0x3f))
  t111 = (v5580 + v5530)
  t112 = (v5573 ^ v5551)
  t113 = (v5590 * v5538)
  t114 = (v5603 ^ v5601)
  t115 = (v5605 * v5601)
  t116 = (v5616 >> 0x3c)
  t117 = (v5625 >> 0x20)
  t118 = (v5627 >> (zext<64>(extract<7:0>(v5618)) & 0x3f))
  t119 = (v5634 ^ v5612)
  t120 = (v5641 * v5601)
  t121 = (v5597 ^ v5648)
  t122 = (v5659 ^ v5652)
  t123 = (v5670 ^ v5668)
  t124 = (v5672 * v5668)
  t125 = (v5683 >> 0x3c)
  t126 = (v5692 >> 0x20)
  t127 = (v5694 >> (zext<64>(extract<7:0>(v5685)) & 0x3f))
  t128 = (v5701 ^ v5679)
  t129 = (v5708 * v5668)
  t130 = (v5715 ^ v5648)
  t131 = (v5726 ^ v5719)
  t132 = (v5728 | v5661)
  t133 = concat(extract<63:8>(v5661), ((v5792 == 1) ? 0x1 : 0x0))
  t134 = (v5798 ^ v5796)
  t135 = (v5800 * v5796)
  t136 = (v5811 >> 0x3c)
  t137 = (v5820 >> 0x20)
  t138 = (v5822 >> (zext<64>(extract<7:0>(v5813)) & 0x3f))
  t139 = concat(extract<63:8>(v5661), 0x0)
  t140 = (v5829 ^ v5807)
  t141 = (v5856 * v5796)
  t142 = (v5863 ^ v5648)
  t143 = concat(0x0, ((v5882 == 1) ? 0x1 : 0x0))
  t144 = (v5540 ^ v5905)
  t145 = (v5907 * v5905)
  t146 = (v5918 >> 0x3c)
  t147 = (v5927 >> 0x20)
  t148 = (v5929 >> (zext<64>(extract<7:0>(v5920)) & 0x3f))
  t149 = (v5936 ^ v5914)
  t150 = (v5943 * v5905)
  t151 = (v5950 ^ v5648)
  t152 = (v6006 + v5998)
  t153 = zext<?>(v6222)
  t154 = (v6225 - v6223)
  t155 = (v6201 ^ v3165)
  t156 = (v6257 - v6223)
  t157 = (v6223 + v6253)
  t158 = (v6264 - v6253)
  t159 = (v6227 - v6253)
  t160 = (v6361 - v6359)
  t161 = (v6377 - v6359)
  t162 = (v6379 - v6373)
  t163 = (v6373 + v6359)
  t164 = (v6476 - v6458)
  t165 = (v6478 + v6486)
  t166 = (v6882 + v6496)
  t167 = (v6639 - v6884)
  t168 = (v6892 + v6900)
  t169 = (v6488 - v6496)
  t170 = (v6955 + v6947)
  t171 = zext<?>(v7180)
  t172 = -(v7181)
  t173 = -(v7199)
  t174 = -(v7267)
  t175 = (v7377 + v5028)
  t176 = (v7379 + v7391)
  t177 = (v7391 + v5489)
  t178 = (v7427 + v7419)
  t179 = (v7468 + v5954)
  t180 = (v7508 + v7500)
  t181 = zext<?>(v7913)
  t182 = zext<?>(v8244)
  t183 = zext<?>(v8305)
  t184 = zext<?>(v8366)
  t185 = zext<?>(v8397)
  t186 = zext<?>(v8518)
  t187 = zext<?>(v9166)
  t188 = (v9209 ^ v9207)
  t189 = (v9211 * v9207)
  t190 = (v9222 >> 0x3c)
  t191 = (v9231 >> 0x20)
  t192 = (v9233 >> (zext<64>(extract<7:0>(v9224)) & 0x3f))
  t193 = (v9240 ^ v9218)
  t194 = (v9256 ^ v9254)
  t195 = (v9258 * v9254)
  t196 = (v9269 >> 0x3c)
  t197 = (v9278 >> 0x20)
  t198 = (v9280 >> (zext<64>(extract<7:0>(v9271)) & 0x3f))
  t199 = (v9247 * v9207)
  t200 = (v9287 ^ v9265)
  t201 = (v9298 * v9254)
  t202 = (v9294 ^ v9305)
  t203 = (v9316 ^ v9309)
  t204 = concat(0x0, ((v9330 == 0) ? 0x1 : 0x0))
  t205 = (v9347 ^ v9345)
  t206 = (v9349 * v9345)
  t207 = (v9360 >> 0x3c)
  t208 = (v9369 >> 0x20)
  t209 = (v9371 >> (zext<64>(extract<7:0>(v9362)) & 0x3f))
  t210 = (v9378 ^ v9356)
  t211 = (v9385 * v9345)
  t212 = (v9392 ^ v9305)
  t213 = (v9403 ^ v9396)
  t214 = concat(0x0, ((v9417 == 0) ? 0x1 : 0x0))
  t215 = (v9412 | v9325)
  t216 = concat(extract<63:8>(v9356), ((v9437 == 1) ? 0x1 : 0x0))
  t217 = (v9443 ^ v9441)
  t218 = (v9445 * v9441)
  t219 = (v9456 >> 0x3c)
  t220 = (v9465 >> 0x20)
  t221 = (v9467 >> (zext<64>(extract<7:0>(v9458)) & 0x3f))
  t222 = (v9474 ^ v9452)
  t223 = (v9481 * v9441)
  t224 = (v9495 ^ v9305)
  t225 = concat(0x0, ((v9521 == 0) ? 0x1 : 0x0))
  t226 = concat(0x0, ((v9521 == 1) ? 0x1 : 0x0))
  t227 = (v9564 ^ v9562)
  t228 = (v9566 * v9562)
  t229 = (v9577 >> 0x3c)
  t230 = (v9586 >> 0x20)
  t231 = (v9588 >> (zext<64>(extract<7:0>(v9579)) & 0x3f))
  t232 = (v9595 ^ v9573)
  t233 = (v9602 * v9562)
  t234 = (v9609 ^ v9305)
  t235 = (v9636 + v9628)
  t236 = (v10093 ^ v10091)
  t237 = (v10095 * v10091)
  t238 = (v10106 >> 0x3c)
  t239 = (v10115 >> 0x20)
  t240 = (v10117 >> (zext<64>(extract<7:0>(v10108)) & 0x3f))
  t241 = (v10133 ^ v10131)
  t242 = (v10135 * v10131)
  t243 = (v10146 >> 0x3c)
  t244 = (v10155 >> 0x20)
  t245 = (v10157 >> (zext<64>(extract<7:0>(v10148)) & 0x3f))
  t246 = (v10124 ^ v10102)
  t247 = (v10171 * v10091)
  t248 = (v10164 ^ v10142)
  t249 = (v10182 * v10131)
  t250 = (v10178 ^ v10189)
  t251 = (v10200 ^ v10193)
  t252 = (v10211 ^ v10209)
  t253 = (v10213 * v10209)
  t254 = (v10224 >> 0x3c)
  t255 = (v10233 >> 0x20)
  t256 = (v10235 >> (zext<64>(extract<7:0>(v10226)) & 0x3f))
  t257 = (v10242 ^ v10220)
  t258 = (v10249 * v10209)
  t259 = (v10256 ^ v10189)
  t260 = (v10267 ^ v10260)
  t261 = (v10269 | v10202)
  t262 = concat(extract<63:8>(v10202), ((v10305 == 1) ? 0x1 : 0x0))
  t263 = (v10311 ^ v10309)
  t264 = (v10313 * v10309)
  t265 = (v10324 >> 0x3c)
  t266 = (v10333 >> 0x20)
  t267 = (v10335 >> (zext<64>(extract<7:0>(v10326)) & 0x3f))
  t268 = (v10342 ^ v10320)
  t269 = (v10349 * v10309)
  t270 = (v10356 ^ v10189)
  t271 = concat(0x0, ((v10382 == 1) ? 0x1 : 0x0))
  t272 = (v10412 ^ v10410)
  t273 = (v10414 * v10410)
  t274 = (v10425 >> 0x3c)
  t275 = (v10434 >> 0x20)
  t276 = (v10436 >> (zext<64>(extract<7:0>(v10427)) & 0x3f))
  t277 = (v10443 ^ v10421)
  t278 = (v10450 * v10410)
  t279 = (v10457 ^ v10189)
  t280 = (v10500 + v10492)
  t281 = (v10571 ^ v10569)
  t282 = (v10573 * v10569)
  t283 = (v10584 >> 0x3c)
  t284 = (v10593 >> 0x20)
  t285 = (v10595 >> (zext<64>(extract<7:0>(v10586)) & 0x3f))
  t286 = (v10602 ^ v10580)
  t287 = (v10632 * v10569)
  t288 = (v10645 ^ v10643)
  t289 = (v10647 * v10643)
  t290 = (v10658 >> 0x3c)
  t291 = (v10667 >> 0x20)
  t292 = (v10669 >> (zext<64>(extract<7:0>(v10660)) & 0x3f))
  t293 = (v10676 ^ v10654)
  t294 = (v10683 * v10643)
  t295 = (v10690 ^ v10639)
  t296 = (v10701 ^ v10694)
  t297 = (v10710 + v10703)
  t298 = (v10712 >> 0x26)
  t299 = (v10778 ^ v10694)
  t300 = (v10798 - v10780)
  t301 = (v10829 + v10800)
  t302 = (v10760 & v10866)
  t303 = (v10741 & v10866)
  t304 = (v10762 >> 0x27)
  t305 = zext<?>(v10904)
  t306 = (v10743 & v10866)
  t307 = (v10928 << 0x27)
  t308 = (v10936 | v10913)
  t309 = (v10950 | v9134)
  t310 = (v10959 | v10952)
  t311 = (v10968 | v10961)
  t312 = (v10979 ^ v10977)
  t313 = (v10981 * v10977)
  t314 = (v10992 >> 0x3c)
  t315 = (v11001 >> 0x20)
  t316 = (v11003 >> (zext<64>(extract<7:0>(v10994)) & 0x3f))
  t317 = (v11010 ^ v10988)
  t318 = (v11017 * v10977)
  t319 = (v9167 ^ v11028)
  t320 = (v11030 * v11028)
  t321 = (v11041 >> 0x3c)
  t322 = (v11050 >> 0x20)
  t323 = (v11052 >> (zext<64>(extract<7:0>(v11043)) & 0x3f))
  t324 = (v11059 ^ v11037)
  t325 = (v11066 * v11028)
  t326 = (v11073 ^ v11024)
  t327 = (v11109 - v10943)
  t328 = (v11111 * v11102)
  t329 = (v11134 ^ v11077)
  t330 = (v11136 - v10943)
  t331 = (v10943 + v11119)
  t332 = (v11143 - v11119)
  t333 = (v11167 + v11159)
  t334 = (v11191 ^ v11077)
  t335 = (v11200 + v11193)
  t336 = (v10831 * v11102)
  t337 = zext<?>(v11216)
  t338 = zext<?>(v11219)
  t339 = zext<?>(v11229)
  t340 = zext<?>(v11232)
  t341 = (v11262 >> 0x1b)
  t342 = zext<?>(v11271)
  t343 = zext<?>(v11274)
  t344 = zext<?>(v11307)
  t345 = zext<?>(v11316)
  t346 = (v11308 << 0x1b)
  t347 = (v11233 | v11324)
  t348 = (v11202 >> 0x36)
  t349 = zext<?>(v11354)
  t350 = (v11476 & v11331)
  t351 = (v11468 << 0x36)
  t352 = (v11478 | v11485)
  t353 = (v10800 - v11210)
  t354 = (v11210 + v10780)
  t355 = (v11515 + v11507)
  t356 = (v11499 + v11492)
  t357 = (v11547 ^ v10694)
  t358 = (v11556 + v11549)
  t359 = (v11579 & v11570)
  t360 = -(v11380)
  t361 = (v11558 >> 0x27)
  t362 = zext<?>(v11636)
  t363 = (v11637 << 0x27)
  t364 = (v11583 - v11606)
  t365 = (v11663 + v11656)
  t366 = -(v11606)
  t367 = (v11397 - v11772)
  t368 = (v11784 * v11774)
  t369 = (v11791 + v11772)
  t370 = concat(v7925, v7926, v7927, v7928, v7929, v7930, v7931, v7932)
  t371 = extract<63:56>(v2059)
  t372 = extract<55:48>(v2059)
  t373 = extract<47:40>(v2059)
  t374 = extract<39:32>(v2059)
  t375 = extract<31:24>(v2059)
  t376 = extract<23:16>(v2059)
  t377 = extract<15:8>(v2059)
  t378 = extract<63:56>(v2050)
  t379 = extract<55:48>(v2050)
  t380 = extract<47:40>(v2050)
  t381 = extract<39:32>(v2050)
  t382 = extract<31:24>(v2050)
  t383 = extract<23:16>(v2050)
  t384 = extract<15:8>(v2050)
  t385 = extract<63:56>(v2056)
  t386 = extract<55:48>(v2056)
  t387 = extract<47:40>(v2056)
  t388 = extract<39:32>(v2056)
  t389 = extract<31:24>(v2056)
  t390 = extract<23:16>(v2056)
  t391 = extract<15:8>(v2056)
  t392 = extract<63:56>(v2048)
  t393 = extract<55:48>(v2048)
  t394 = extract<47:40>(v2048)
  t395 = extract<39:32>(v2048)
  t396 = extract<31:24>(v2048)
  t397 = extract<23:16>(v2048)
  t398 = extract<15:8>(v2048)
  t399 = extract<63:56>(v2049)
  t400 = extract<55:48>(v2049)
  t401 = extract<47:40>(v2049)
  t402 = extract<39:32>(v2049)
  t403 = extract<31:24>(v2049)
  t404 = extract<23:16>(v2049)
  t405 = extract<15:8>(v2049)
  t406 = extract<63:56>(v2055)
  t407 = extract<55:48>(v2055)
  t408 = extract<47:40>(v2055)
  t409 = extract<39:32>(v2055)
  t410 = extract<31:24>(v2055)
  t411 = extract<23:16>(v2055)
  t412 = extract<15:8>(v2055)
  t413 = extract<63:56>(v2054)
  t414 = extract<55:48>(v2054)
  t415 = extract<47:40>(v2054)
  t416 = extract<39:32>(v2054)
  t417 = extract<31:24>(v2054)
  t418 = extract<23:16>(v2054)
  t419 = extract<15:8>(v2054)
  t420 = extract<63:56>(v2051)
  t421 = extract<55:48>(v2051)
  t422 = extract<47:40>(v2051)
  t423 = extract<39:32>(v2051)
  t424 = extract<31:24>(v2051)
  t425 = extract<23:16>(v2051)
  t426 = extract<15:8>(v2051)
  t427 = extract<63:56>(v2247)
  t428 = extract<55:48>(v2247)
  t429 = extract<47:40>(v2247)
  t430 = extract<39:32>(v2247)
  t431 = extract<31:24>(v2247)
  t432 = extract<23:16>(v2247)
  t433 = extract<15:8>(v2247)
  t434 = extract<63:56>(v2058)
  t435 = extract<55:48>(v2058)
  t436 = extract<47:40>(v2058)
  t437 = extract<39:32>(v2058)
  t438 = extract<31:24>(v2058)
  t439 = extract<23:16>(v2058)
  t440 = extract<15:8>(v2058)
  t441 = extract<63:56>(v2053)
  t442 = extract<55:48>(v2053)
  t443 = extract<47:40>(v2053)
  t444 = extract<39:32>(v2053)
  t445 = extract<31:24>(v2053)
  t446 = extract<23:16>(v2053)
  t447 = extract<15:8>(v2053)
  t448 = extract<63:56>(v2057)
  t449 = extract<55:48>(v2057)
  t450 = extract<47:40>(v2057)
  t451 = extract<39:32>(v2057)
  t452 = extract<31:24>(v2057)
  t453 = extract<23:16>(v2057)
  t454 = extract<15:8>(v2057)
  t455 = extract<63:56>(v2796)
  t456 = extract<55:48>(v2796)
  t457 = extract<47:40>(v2796)
  t458 = extract<39:32>(v2796)
  t459 = extract<31:24>(v2796)
  t460 = extract<23:16>(v2796)
  t461 = extract<15:8>(v2796)
  t462 = extract<63:56>(v3048)
  t463 = extract<55:48>(v3048)
  t464 = extract<47:40>(v3048)
  t465 = extract<39:32>(v3048)
  t466 = extract<31:24>(v3048)
  t467 = extract<23:16>(v3048)
  t468 = extract<15:8>(v3048)
  t469 = extract<63:56>(v3061)
  t470 = extract<55:48>(v3061)
  t471 = extract<47:40>(v3061)
  t472 = extract<39:32>(v3061)
  t473 = extract<31:24>(v3061)
  t474 = extract<23:16>(v3061)
  t475 = extract<15:8>(v3061)
  t476 = extract<63:56>(v3098)
  t477 = extract<55:48>(v3098)
  t478 = extract<47:40>(v3098)
  t479 = extract<39:32>(v3098)
  t480 = extract<31:24>(v3098)
  t481 = extract<23:16>(v3098)
  t482 = extract<15:8>(v3098)
  t483 = extract<63:56>(v3111)
  t484 = extract<55:48>(v3111)
  t485 = extract<47:40>(v3111)
  t486 = extract<39:32>(v3111)
  t487 = extract<31:24>(v3111)
  t488 = extract<23:16>(v3111)
  t489 = extract<15:8>(v3111)
  t490 = extract<63:56>(v3126)
  t491 = extract<55:48>(v3126)
  t492 = extract<47:40>(v3126)
  t493 = extract<39:32>(v3126)
  t494 = extract<31:24>(v3126)
  t495 = extract<23:16>(v3126)
  t496 = extract<15:8>(v3126)
  t497 = extract<63:56>(v3139)
  t498 = extract<55:48>(v3139)
  t499 = extract<47:40>(v3139)
  t500 = extract<39:32>(v3139)
  t501 = extract<31:24>(v3139)
  t502 = extract<23:16>(v3139)
  t503 = extract<15:8>(v3139)
  t504 = extract<63:56>(v3165)
  t505 = extract<55:48>(v3165)
  t506 = extract<47:40>(v3165)
  t507 = extract<39:32>(v3165)
  t508 = extract<31:24>(v3165)
  t509 = extract<23:16>(v3165)
  t510 = extract<15:8>(v3165)
  t511 = extract<63:56>(v3178)
  t512 = extract<55:48>(v3178)
  t513 = extract<47:40>(v3178)
  t514 = extract<39:32>(v3178)
  t515 = extract<31:24>(v3178)
  t516 = extract<23:16>(v3178)
  t517 = extract<15:8>(v3178)
  t518 = extract<63:56>(v3204)
  t519 = extract<55:48>(v3204)
  t520 = extract<47:40>(v3204)
  t521 = extract<39:32>(v3204)
  t522 = extract<31:24>(v3204)
  t523 = extract<23:16>(v3204)
  t524 = extract<15:8>(v3204)
  t525 = extract<63:56>(v4029)
  t526 = extract<55:48>(v4029)
  t527 = extract<47:40>(v4029)
  t528 = extract<39:32>(v4029)
  t529 = extract<31:24>(v4029)
  t530 = extract<23:16>(v4029)
  t531 = extract<15:8>(v4029)
  t532 = extract<63:56>(v5028)
  t533 = extract<55:48>(v5028)
  t534 = extract<47:40>(v5028)
  t535 = extract<39:32>(v5028)
  t536 = extract<31:24>(v5028)
  t537 = extract<23:16>(v5028)
  t538 = extract<15:8>(v5028)
  t539 = extract<63:56>(v5489)
  t540 = extract<55:48>(v5489)
  t541 = extract<47:40>(v5489)
  t542 = extract<39:32>(v5489)
  t543 = extract<31:24>(v5489)
  t544 = extract<23:16>(v5489)
  t545 = extract<15:8>(v5489)
  t546 = (v5867 - v5874)
  t547 = extract<63:56>(v5954)
  t548 = extract<55:48>(v5954)
  t549 = extract<47:40>(v5954)
  t550 = extract<39:32>(v5954)
  t551 = extract<31:24>(v5954)
  t552 = extract<23:16>(v5954)
  t553 = extract<15:8>(v5954)
  t554 = extract<31:0>(v3204)
  t555 = extract<63:56>(v6340)
  t556 = extract<55:48>(v6340)
  t557 = extract<47:40>(v6340)
  t558 = extract<39:32>(v6340)
  t559 = extract<31:24>(v6340)
  t560 = extract<23:16>(v6340)
  t561 = extract<15:8>(v6340)
  t562 = extract<63:56>(v6437)
  t563 = extract<55:48>(v6437)
  t564 = extract<47:40>(v6437)
  t565 = extract<39:32>(v6437)
  t566 = extract<31:24>(v6437)
  t567 = extract<23:16>(v6437)
  t568 = extract<15:8>(v6437)
  t569 = extract<63:56>(v6808)
  t570 = extract<55:48>(v6808)
  t571 = extract<47:40>(v6808)
  t572 = extract<39:32>(v6808)
  t573 = extract<31:24>(v6808)
  t574 = extract<23:16>(v6808)
  t575 = extract<15:8>(v6808)
  t576 = extract<63:56>(v6821)
  t577 = extract<55:48>(v6821)
  t578 = extract<47:40>(v6821)
  t579 = extract<39:32>(v6821)
  t580 = extract<31:24>(v6821)
  t581 = extract<23:16>(v6821)
  t582 = extract<15:8>(v6821)
  t583 = extract<63:56>(v6971)
  t584 = extract<55:48>(v6971)
  t585 = extract<47:40>(v6971)
  t586 = extract<39:32>(v6971)
  t587 = extract<31:24>(v6971)
  t588 = extract<23:16>(v6971)
  t589 = extract<15:8>(v6971)
  t590 = extract<31:0>(v7143)
  t591 = extract<63:56>(v7323)
  t592 = extract<55:48>(v7323)
  t593 = extract<47:40>(v7323)
  t594 = extract<39:32>(v7323)
  t595 = extract<31:24>(v7143)
  t596 = extract<23:16>(v7143)
  t597 = extract<15:8>(v7143)
  t598 = concat(v7367, v7368, v7369, v7370, v7371, v7372, v7373, v7374, v7332, v7333, v7334, v7335, v7336, v7337, v7338, v7339)
  t599 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t600 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t601 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v6982, v6983, v6984, v6985, v6986, v6987, v6988, v6989)
  t602 = concat(v6824, v6825, v6826, v6827, v6828, v6829, v6830, v6831, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t603 = concat(v6811, v6812, v6813, v6814, v6815, v6816, v6817, v6818, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t604 = extract<63:56>(v7823)
  t605 = extract<55:48>(v7823)
  t606 = extract<47:40>(v7823)
  t607 = extract<39:32>(v7823)
  t608 = extract<31:24>(v7823)
  t609 = extract<23:16>(v7823)
  t610 = extract<15:8>(v7823)
  t611 = (v9499 - v9506)
  t612 = (v10367 - v10374)
  t613 = extract<63:56>(v10780)
  t614 = extract<55:48>(v10780)
  t615 = extract<47:40>(v10780)
  t616 = extract<39:32>(v10780)
  t617 = extract<31:24>(v10780)
  t618 = extract<23:16>(v10780)
  t619 = extract<15:8>(v10780)
  t620 = (v10875 - v10868)
  t621 = (extract<31:0>(v10889) + zext<?>(v10898))
  t622 = extract<63:56>(v11102)
  t623 = extract<55:48>(v11102)
  t624 = extract<47:40>(v11102)
  t625 = extract<39:32>(v11102)
  t626 = extract<31:24>(v11102)
  t627 = extract<23:16>(v11102)
  t628 = extract<15:8>(v11102)
  t629 = extract<31:0>(v11202)
  t630 = (v11216 & 0x7ffffff)
  t631 = (v11229 & 0x7ffffff)
  t632 = extract<31:0>(v11264)
  t633 = (v11271 & 0x7ffffff)
  t634 = (0x7ffffff & v11307)
  t635 = extract<31:0>(v11347)
  t636 = extract<63:56>(v11382)
  t637 = extract<55:48>(v11382)
  t638 = extract<47:40>(v11382)
  t639 = extract<39:32>(v11382)
  t640 = extract<31:24>(v11382)
  t641 = extract<23:16>(v11382)
  t642 = extract<15:8>(v11382)
  t643 = extract<63:56>(v11183)
  t644 = extract<55:48>(v11183)
  t645 = extract<47:40>(v11183)
  t646 = extract<39:32>(v11183)
  t647 = extract<31:24>(v11183)
  t648 = extract<23:16>(v11183)
  t649 = extract<15:8>(v11183)
  t650 = (extract<31:0>(v11621) + zext<?>(v11630))
  t651 = extract<63:56>(v11539)
  t652 = extract<55:48>(v11539)
  t653 = extract<47:40>(v11539)
  t654 = extract<39:32>(v11539)
  t655 = extract<31:24>(v11539)
  t656 = extract<23:16>(v11539)
  t657 = extract<15:8>(v11539)
  t658 = extract<63:56>(v11753)
  t659 = extract<55:48>(v11753)
  t660 = extract<47:40>(v11753)
  t661 = extract<39:32>(v11753)
  t662 = extract<31:24>(v11753)
  t663 = extract<23:16>(v11753)
  t664 = extract<15:8>(v11753)
  t665 = extract<63:56>(v11795)
  t666 = extract<55:48>(v11795)
  t667 = extract<47:40>(v11795)
  t668 = extract<39:32>(v11795)
  t669 = extract<31:24>(v11795)
  t670 = extract<23:16>(v11795)
  t671 = extract<15:8>(v11795)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814c6df2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806521f7: mov rbp, rsp
    rbp = v2770;

    // 0x180652201: mov rbx, r12
    rbx = v2673;

    // 0x180652204: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18065220c: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180652218: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180652291: mov r9, r13
    r9 = v2905;

    // 0x180652297: sub r9, rdx
    r9 = v2915;

    // 0x1806522ae: add r8, rdx
    r8 = v2945;

    // 0x1806522b1: add r8, r10
    r8 = v2953;

    // 0x1806522ce: add r9, rsi
    r9 = t1;

    // 0x1806522d1: sub r9, rdx
    r9 = t2;

    // 0x1806522de: add r10, r9
    r10 = t3;

    // 0x1806522ee: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1806522fd: add r9, r10
    r9 = v3036;

    // 0x180652300: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180652309: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180652319: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x180652325: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x18065232e: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x18065233a: mov r12, qword ptr [r12 + 0xa0]
    r12 = v2055;

    // 0x180652342: mov rax, qword ptr [rbx + 0xb8]
    rax = v2054;

    // 0x180652350: mov rax, qword ptr [rbx + 0xc8]
    rax = v2051;

    // 0x180652369: mov r10, qword ptr [rbx + 0x120]
    r10 = v2058;

    // 0x180652377: mov r10, qword ptr [rbx + 0x138]
    r10 = v2053;

    // 0x180652385: mov rax, qword ptr [rbx + 0x170]
    rax = v2411;

    // 0x180652393: mov r10, qword ptr [rbx + 0x178]
    r10 = v2057;

    // 0x1806523bc: mov r9, r13
    r9 = v2905;

    // 0x1806523cf: mov rcx, r14
    rcx = v2851;

    // 0x1806523d9: add r8, r10
    r8 = v3265;

    // 0x1806523fe: mov r9, r13
    r9 = v2905;

    // 0x180652418: add r8, r10
    r8 = v3329;

    // 0x18065243d: mov r9, r13
    r9 = v2905;

    // 0x180652457: add r8, r10
    r8 = v3393;

    // 0x180652479: mov r9, r13
    r9 = v2905;

    // 0x180652493: add r8, r10
    r8 = v3457;

    // 0x1806524b8: mov r10, r13
    r10 = v2905;

    // 0x1806524cb: mov rbx, r10
    rbx = v3509;

    // 0x1806524d2: mov r8, rdx
    r8 = v3152;

    // 0x1806524d8: mov r14, r8
    r14 = v3525;

    // 0x1806524de: sub r14, rbx
    r14 = v3535;

    // 0x1806524fb: sub r10, rbx
    r10 = v3509;

    // 0x180652501: add r9, rbx
    r9 = v3590;

    // 0x180652504: sub r10, r14
    r10 = v3582;

    // 0x180652507: add r9, r14
    r9 = v3598;

    // 0x18065250e: add r9, r10
    r9 = v3614;

    // 0x180652530: mov rdx, r11
    rdx = v2809;

    // 0x180652536: mov r9, r13
    r9 = v2905;

    // 0x180652549: mov rbx, r11
    rbx = v3672;

    // 0x180652567: sub r8, rbx
    r8 = v3714;

    // 0x180652577: sub r11, rbx
    r11 = v3672;

    // 0x18065257d: add r10, rbx
    r10 = v3748;

    // 0x180652584: sub r11, r14
    r11 = v3740;

    // 0x180652587: add r10, r14
    r10 = v3756;

    // 0x18065258e: add r10, r11
    r10 = v3776;

    // 0x1806525b3: mov r11, r13
    r11 = v2905;

    // 0x1806525c6: mov r11, r12
    r11 = v3124;

    // 0x1806525c9: sub r11, rdi
    r11 = t4;

    // 0x1806525cc: add r11, r9
    r11 = t5;

    // 0x1806525cf: mov r9, r10
    r9 = v3832;

    // 0x1806525d6: sub r11, r8
    r11 = t6;

    // 0x1806525d9: sub r11, r9
    r11 = v3864;

    // 0x1806525e6: add rbx, r11
    rbx = t7;

    // 0x1806525e9: sub r10, r9
    r10 = v3832;

    // 0x1806525ef: add r8, r9
    r8 = v3898;

    // 0x1806525f2: mov r11, r15
    r11 = v2901;

    // 0x1806525f9: sub r10, rbx
    r10 = v3890;

    // 0x1806525fc: add r8, rbx
    r8 = v3906;

    // 0x180652603: mov r14, rsi
    r14 = v3580;

    // 0x180652606: add r8, r10
    r8 = v3928;

    // 0x18065262b: mov r15, qword ptr [rbp - 0x60]
    r15 = v2796;

    // 0x180652636: sub rcx, r15
    rcx = t8;

    // 0x180652639: sub rcx, rax
    rcx = t9;

    // 0x180652646: add r8, rcx
    r8 = t10;

    // 0x18065264f: mov rcx, r11
    rcx = v3914;

    // 0x180652655: imul rsi, r8
    rsi = v3996;

    // 0x180652659: add rax, r15
    rax = t11;

    // 0x18065265c: add rax, rsi
    rax = t12;

    // 0x1806526ae: mov r11, rdx
    r11 = v3651;

    // 0x1806526be: mov r9, r8
    r9 = v4146;

    // 0x1806526c4: lea r10, [r9 + r15]
    r10 = t13;

    // 0x1806526c8: add r9, r12
    r9 = t14;

    // 0x1806526d1: mov r12, qword ptr [rbp - 0x18]
    r12 = v3259;

    // 0x1806526d9: sub r9, r10
    r9 = v4166;

    // 0x1806526dc: sub r8, r10
    r8 = v4174;

    // 0x1806526df: add rax, r10
    rax = v4182;

    // 0x1806526e6: mov r15, rcx
    r15 = v4013;

    // 0x1806526e9: sub r8, r9
    r8 = v4204;

    // 0x1806526ec: add rax, r9
    rax = v4212;

    // 0x1806526f3: mov rbx, r14
    rbx = v3940;

    // 0x1806526f6: add rax, r8
    rax = v4234;

    // 0x180652707: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3191;

    // 0x18065270e: mov r9, rdx
    r9 = v4269;

    // 0x180652711: xor r9, rax
    r9 = v4267;

    // 0x180652718: mov rcx, r9
    rcx = v4280;

    // 0x18065271f: mov r8, r9
    r8 = v4280;

    // 0x180652733: mov r14, rdx
    r14 = v4269;

    // 0x180652736: mov rdi, rdx
    rdi = v4269;

    // 0x180652739: xor r14, r10
    r14 = v4309;

    // 0x180652740: mov rcx, r14
    rcx = v4322;

    // 0x180652747: mov rdx, r14
    rdx = v4322;

    // 0x180652779: mov r9, rdi
    r9 = v4313;

    // 0x18065277c: xor r9, r8
    r9 = v4390;

    // 0x180652783: mov rcx, r9
    rcx = v4401;

    // 0x18065278a: mov r10, r9
    r10 = v4401;

    // 0x1806527b5: mov r10, rdi
    r10 = v4313;

    // 0x1806527b8: xor r10, r8
    r10 = v4457;

    // 0x1806527bf: mov rcx, r10
    rcx = v4468;

    // 0x1806527c6: mov r14, r10
    r14 = v4468;

    // 0x1806527fb: mov r10, rdi
    r10 = v4313;

    // 0x1806527fe: xor r10, r9
    r10 = v4540;

    // 0x180652805: mov rcx, r10
    rcx = v4551;

    // 0x18065280c: mov r14, r10
    r14 = v4551;

    // 0x18065283d: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3126;

    // 0x180652844: mov r10, r14
    r10 = v4619;

    // 0x180652847: xor r10, r9
    r10 = t15;

    // 0x18065284a: imul r10, r9
    r10 = t16;

    // 0x18065284e: mov rcx, r10
    rcx = v4630;

    // 0x180652851: shr rcx, 0x3c
    rcx = t17;

    // 0x180652855: mov rdx, r10
    rdx = v4630;

    // 0x180652858: shr rdx, 0x20
    rdx = t18;

    // 0x18065285c: shr rdx, cl
    rdx = t19;

    // 0x180652866: xor rdx, r10
    rdx = t20;

    // 0x180652869: imul rdx, r9
    rdx = t21;

    // 0x180652877: mov r9, r14
    r9 = v4619;

    // 0x18065287a: xor r9, r8
    r9 = t22;

    // 0x18065287d: imul r9, r8
    r9 = t23;

    // 0x180652881: mov rcx, r9
    rcx = v4692;

    // 0x180652884: shr rcx, 0x3c
    rcx = t24;

    // 0x180652888: mov rax, r9
    rax = v4692;

    // 0x18065288b: shr rax, 0x20
    rax = t25;

    // 0x18065288f: shr rax, cl
    rax = t26;

    // 0x180652892: xor rax, r9
    rax = t27;

    // 0x180652895: imul rax, r8
    rax = t28;

    // 0x180652899: xor rdx, rax
    rdx = t29;

    // 0x1806528a6: mov r9, r14
    r9 = v4619;

    // 0x1806528a9: xor r9, r8
    r9 = t30;

    // 0x1806528ac: imul r9, r8
    r9 = t31;

    // 0x1806528b0: mov rcx, r9
    rcx = v4750;

    // 0x1806528b3: shr rcx, 0x3c
    rcx = t32;

    // 0x1806528b7: mov r10, r9
    r10 = v4750;

    // 0x1806528ba: shr r10, 0x20
    r10 = t33;

    // 0x1806528be: shr r10, cl
    r10 = t34;

    // 0x1806528cb: xor rcx, rdx
    rcx = t35;

    // 0x1806528ce: xor r10, r9
    r10 = t36;

    // 0x1806528d1: imul r10, r8
    r10 = t37;

    // 0x1806528d5: xor r10, rax
    r10 = t38;

    // 0x1806528e2: xor rdx, r10
    rdx = t39;

    // 0x1806528e5: or rdx, rcx
    rdx = t40;

    // 0x1806528f2: mov r9, r14
    r9 = v4619;

    // 0x1806528f5: xor r9, r8
    r9 = t41;

    // 0x1806528f8: imul r9, r8
    r9 = t42;

    // 0x1806528fc: mov rcx, r9
    rcx = v4833;

    // 0x1806528ff: shr rcx, 0x3c
    rcx = t43;

    // 0x180652903: mov r10, r9
    r10 = v4833;

    // 0x180652906: shr r10, 0x20
    r10 = t44;

    // 0x18065290a: shr r10, cl
    r10 = t45;

    // 0x18065290d: xor r10, r9
    r10 = t46;

    // 0x180652910: imul r10, r8
    r10 = t47;

    // 0x180652914: xor r10, rax
    r10 = t48;

    // 0x180652921: xor rcx, r10
    rcx = t49;

    // 0x180652927: mov r10, r12
    r10 = v4190;

    // 0x18065293b: mov r9, rdi
    r9 = v4666;

    // 0x180652945: sub r8, rdi
    r8 = v4911;

    // 0x180652953: or rcx, rdx
    rcx = t50;

    // 0x18065295b: sete cl
    rcx = t51;

    // 0x180652961: mov rsi, rcx
    rsi = v4957;

    // 0x180652975: mov rdi, r14
    rdi = v4619;

    // 0x180652978: xor rdi, rdx
    rdi = t52;

    // 0x18065297b: imul rdi, rdx
    rdi = t53;

    // 0x18065297f: mov rcx, rdi
    rcx = v4988;

    // 0x180652982: shr rcx, 0x3c
    rcx = t54;

    // 0x180652986: mov r10, rdi
    r10 = v4988;

    // 0x180652989: shr r10, 0x20
    r10 = t55;

    // 0x18065298d: shr r10, cl
    r10 = t56;

    // 0x180652990: xor r10, rdi
    r10 = t57;

    // 0x180652993: imul r10, rdx
    r10 = t58;

    // 0x180652997: xor r10, rax
    r10 = t59;

    // 0x1806529a1: add r8, r9
    r8 = v4913;

    // 0x1806529a4: mov rax, r10
    rax = v5028;

    // 0x1806529a7: sub rax, r8
    rax = v5054;

    // 0x1806529b4: add rcx, rax
    rcx = t60;

    // 0x1806529bb: mov rdx, rcx
    rdx = v5074;

    // 0x1806529c8: mov r9, r14
    r9 = v4619;

    // 0x1806529cb: xor r9, rax
    r9 = t61;

    // 0x1806529ce: imul r9, rax
    r9 = t62;

    // 0x1806529d2: mov rcx, r9
    rcx = v5091;

    // 0x1806529d5: shr rcx, 0x3c
    rcx = t63;

    // 0x1806529d9: mov rdi, r9
    rdi = v5091;

    // 0x1806529dc: shr rdi, 0x20
    rdi = t64;

    // 0x1806529e0: shr rdi, cl
    rdi = t65;

    // 0x1806529e3: add rdx, r8
    rdx = v5046;

    // 0x1806529e6: xor rdi, r9
    rdi = t66;

    // 0x1806529e9: imul rdi, rax
    rdi = t67;

    // 0x1806529f7: mov r8, r14
    r8 = v4619;

    // 0x1806529fa: xor r8, rax
    r8 = t68;

    // 0x1806529fd: imul r8, rax
    r8 = t69;

    // 0x180652a01: mov rcx, r8
    rcx = v5150;

    // 0x180652a04: shr rcx, 0x3c
    rcx = t70;

    // 0x180652a08: mov r9, r8
    r9 = v5150;

    // 0x180652a0b: shr r9, 0x20
    r9 = t71;

    // 0x180652a0f: shr r9, cl
    r9 = t72;

    // 0x180652a12: xor r9, r8
    r9 = t73;

    // 0x180652a15: imul r9, rax
    r9 = t74;

    // 0x180652a19: xor r9, rdi
    r9 = t75;

    // 0x180652a26: xor rax, r9
    rax = t76;

    // 0x180652a33: mov r10, r14
    r10 = v4619;

    // 0x180652a36: xor r10, r9
    r10 = t77;

    // 0x180652a39: imul r10, r9
    r10 = t78;

    // 0x180652a3d: mov rcx, r10
    rcx = v5217;

    // 0x180652a40: shr rcx, 0x3c
    rcx = t79;

    // 0x180652a44: mov r8, r10
    r8 = v5217;

    // 0x180652a47: shr r8, 0x20
    r8 = t80;

    // 0x180652a4b: shr r8, cl
    r8 = t81;

    // 0x180652a4e: xor r8, r10
    r8 = t82;

    // 0x180652a51: imul r8, r9
    r8 = t83;

    // 0x180652a55: xor r8, rdi
    r8 = t84;

    // 0x180652a62: mov r10, r14
    r10 = v4619;

    // 0x180652a65: mov rsi, r14
    rsi = v4619;

    // 0x180652a68: xor r10, r9
    r10 = t85;

    // 0x180652a6b: imul r10, r9
    r10 = t86;

    // 0x180652a6f: mov rcx, r10
    rcx = v5277;

    // 0x180652a72: shr rcx, 0x3c
    rcx = t87;

    // 0x180652a76: mov r14, r10
    r14 = v5277;

    // 0x180652a79: shr r14, 0x20
    r14 = t88;

    // 0x180652a7d: shr r14, cl
    r14 = t89;

    // 0x180652a8a: xor rcx, r8
    rcx = t90;

    // 0x180652a8d: or rcx, rax
    rcx = t91;

    // 0x180652a90: xor r14, r10
    r14 = t92;

    // 0x180652a93: imul r14, r9
    r14 = t93;

    // 0x180652a97: xor r14, rdi
    r14 = t94;

    // 0x180652aa4: xor r8, r14
    r8 = t95;

    // 0x180652aa7: mov r12, r11
    r12 = v4142;

    // 0x180652ab4: mov rax, r15
    rax = v4224;

    // 0x180652ac4: mov r10, rdx
    r10 = v5120;

    // 0x180652ac7: sub r11, rdx
    r11 = v5373;

    // 0x180652ad8: or r8, rcx
    r8 = t96;

    // 0x180652adb: sete dl
    rdx = t97;

    // 0x180652ae8: mov r9, rsi
    r9 = v5268;

    // 0x180652aeb: xor r9, r8
    r9 = t98;

    // 0x180652aee: imul r9, r8
    r9 = t99;

    // 0x180652af2: mov rcx, r9
    rcx = v5429;

    // 0x180652af5: shr rcx, 0x3c
    rcx = t100;

    // 0x180652af9: mov rsi, r9
    rsi = v5429;

    // 0x180652afc: shr rsi, 0x20
    rsi = t101;

    // 0x180652b00: shr rsi, cl
    rsi = t102;

    // 0x180652b05: mov rax, rdx
    rax = v5458;

    // 0x180652b0c: xor rsi, r9
    rsi = t103;

    // 0x180652b0f: imul rsi, r8
    rsi = t104;

    // 0x180652b13: xor rsi, rdi
    rsi = t105;

    // 0x180652b1d: mov r8, rsi
    r8 = v5489;

    // 0x180652b20: sub r8, r10
    r8 = v5507;

    // 0x180652b23: mov rsi, r10
    rsi = v5375;

    // 0x180652b2a: sub r8, r11
    r8 = v5509;

    // 0x180652b37: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3139;

    // 0x180652b3b: mov r14, rdx
    r14 = v5540;

    // 0x180652b3e: xor r14, r9
    r14 = t106;

    // 0x180652b41: imul r14, r9
    r14 = t107;

    // 0x180652b45: mov rcx, r14
    rcx = v5551;

    // 0x180652b48: shr rcx, 0x3c
    rcx = t108;

    // 0x180652b4c: mov r10, r14
    r10 = v5551;

    // 0x180652b4f: shr r10, 0x20
    r10 = t109;

    // 0x180652b53: shr r10, cl
    r10 = t110;

    // 0x180652b60: add rdi, r8
    rdi = t111;

    // 0x180652b63: xor r10, r14
    r10 = t112;

    // 0x180652b66: imul r10, r9
    r10 = t113;

    // 0x180652b74: mov r14, rdx
    r14 = v5540;

    // 0x180652b77: xor r14, r8
    r14 = t114;

    // 0x180652b7a: imul r14, r8
    r14 = t115;

    // 0x180652b7e: mov rcx, r14
    rcx = v5612;

    // 0x180652b81: shr rcx, 0x3c
    rcx = t116;

    // 0x180652b85: mov r9, r14
    r9 = v5612;

    // 0x180652b88: shr r9, 0x20
    r9 = t117;

    // 0x180652b8c: shr r9, cl
    r9 = t118;

    // 0x180652b8f: xor r9, r14
    r9 = t119;

    // 0x180652b92: imul r9, r8
    r9 = t120;

    // 0x180652b96: xor r10, r9
    r10 = t121;

    // 0x180652ba3: xor r8, r10
    r8 = t122;

    // 0x180652bb0: mov r14, rdx
    r14 = v5540;

    // 0x180652bb3: xor r14, r10
    r14 = t123;

    // 0x180652bb6: imul r14, r10
    r14 = t124;

    // 0x180652bba: mov rcx, r14
    rcx = v5679;

    // 0x180652bbd: shr rcx, 0x3c
    rcx = t125;

    // 0x180652bc1: mov r15, r14
    r15 = v5679;

    // 0x180652bc4: shr r15, 0x20
    r15 = t126;

    // 0x180652bc8: shr r15, cl
    r15 = t127;

    // 0x180652bcb: xor r15, r14
    r15 = t128;

    // 0x180652bce: imul r15, r10
    r15 = t129;

    // 0x180652bd2: xor r15, r9
    r15 = t130;

    // 0x180652bdf: xor rcx, r15
    rcx = t131;

    // 0x180652be9: mov rax, rbx
    rax = v4246;

    // 0x180652bf3: add r15, rsi
    r15 = v5517;

    // 0x180652c00: sub r13, r15
    r13 = v5760;

    // 0x180652c12: or rcx, r8
    rcx = t132;

    // 0x180652c15: sete r8b
    r8 = t133;

    // 0x180652c23: mov r14, rdx
    r14 = v5540;

    // 0x180652c26: xor r14, r10
    r14 = t134;

    // 0x180652c29: imul r14, r10
    r14 = t135;

    // 0x180652c2d: mov rcx, r14
    rcx = v5807;

    // 0x180652c30: shr rcx, 0x3c
    rcx = t136;

    // 0x180652c34: mov r12, r14
    r12 = v5807;

    // 0x180652c37: shr r12, 0x20
    r12 = t137;

    // 0x180652c3b: shr r12, cl
    r12 = t138;

    // 0x180652c3e: mov rcx, qword ptr [rbp - 8]
    rcx = v4029;

    // 0x180652c52: and r8b, al
    r8 = t139;

    // 0x180652c55: xor r12, r14
    r12 = t140;

    // 0x180652c58: imul r12, r10
    r12 = t141;

    // 0x180652c5c: xor r12, r9
    r12 = t142;

    // 0x180652c76: mov rax, qword ptr [rbp - 0x30]
    rax = v4248;

    // 0x180652c83: sete al
    rax = t143;

    // 0x180652c8c: mov rbx, rax
    rbx = v5896;

    // 0x180652c99: xor rdx, rsi
    rdx = t144;

    // 0x180652c9c: imul rdx, rsi
    rdx = t145;

    // 0x180652ca0: mov rcx, rdx
    rcx = v5914;

    // 0x180652ca3: shr rcx, 0x3c
    rcx = t146;

    // 0x180652ca7: mov rax, rdx
    rax = v5914;

    // 0x180652caa: shr rax, 0x20
    rax = t147;

    // 0x180652cae: shr rax, cl
    rax = t148;

    // 0x180652cb1: xor rax, rdx
    rax = t149;

    // 0x180652cb4: imul rax, rsi
    rax = t150;

    // 0x180652cb8: xor rax, r9
    rax = t151;

    // 0x180652cbf: mov rcx, rax
    rcx = v5954;

    // 0x180652cc2: sub rcx, qword ptr [rbp - 0x28]
    rcx = v5972;

    // 0x180652cc6: sub rcx, r11
    rcx = v5974;

    // 0x180652cc9: sub rcx, rdi
    rcx = v5982;

    // 0x180652ccc: sub rcx, r13
    rcx = v5990;

    // 0x180652cd9: add rax, rcx
    rax = t152;

    // 0x180652cdc: add r15, qword ptr [rbp - 0xe0]
    r15 = v3023;

    // 0x180652ce3: add r15, r13
    r15 = v6016;

    // 0x180652cfb: add rcx, rax
    rcx = v6034;

    // 0x180652d02: mov rax, qword ptr [rbp - 0x48]
    rax = v3411;

    // 0x180652d06: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4050;

    // 0x180652d0a: sub rdx, rax
    rdx = v6078;

    // 0x180652d12: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3048;

    // 0x180652d16: sub rcx, rax
    rcx = v6092;

    // 0x180652d19: add rax, rdx
    rax = v6088;

    // 0x180652d1c: sub rcx, rdx
    rcx = v6094;

    // 0x180652d1f: mov r8, qword ptr [rbp - 0x90]
    r8 = v5770;

    // 0x180652d26: mov rdx, r8
    rdx = v6118;

    // 0x180652d29: mov r11, qword ptr [rbp - 0x80]
    r11 = v5385;

    // 0x180652d2d: or rdx, r11
    rdx = v6122;

    // 0x180652d30: or rbx, qword ptr [rbp - 0x18]
    rbx = v5458;

    // 0x180652d34: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4957;

    // 0x180652d3b: or rdx, rdi
    rdx = v6138;

    // 0x180652d3e: or rdx, rbx
    rdx = v6131;

    // 0x180652d49: add rcx, rax
    rcx = v6102;

    // 0x180652d5a: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4142;

    // 0x180652d73: mov r9, rdx
    r9 = v6190;

    // 0x180652d7b: mov edx, dword ptr [rbp - 0xd8]
    rdx = t153;

    // 0x180652d81: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3061;

    // 0x180652d85: sub rsi, rdx
    rsi = t154;

    // 0x180652d90: or r13, rdi
    r13 = v6237;

    // 0x180652d93: mov rcx, r13
    rcx = v6244;

    // 0x180652d96: imul rcx, rsi
    rcx = v6227;

    // 0x180652d9a: xor rax, qword ptr [rbp - 0xd0]
    rax = t155;

    // 0x180652da1: sub rax, rdx
    rax = t156;

    // 0x180652da4: add rdx, rcx
    rdx = t157;

    // 0x180652da7: sub rax, rcx
    rax = t158;

    // 0x180652daa: sub rsi, rcx
    rsi = t159;

    // 0x180652db1: add rdx, rax
    rdx = v6272;

    // 0x180652db4: mov rcx, rsi
    rcx = v6288;

    // 0x180652db7: sub rcx, rax
    rcx = v6308;

    // 0x180652dba: or rbx, r8
    rbx = v6118;

    // 0x180652dc5: add rcx, rdx
    rcx = v6300;

    // 0x180652dcc: mov r8, qword ptr [rbp - 0x60]
    r8 = v2796;

    // 0x180652dd0: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3098;

    // 0x180652dd4: sub rsi, r8
    rsi = t160;

    // 0x180652dd7: mov rax, r13
    rax = v6244;

    // 0x180652dda: imul rax, rsi
    rax = v6363;

    // 0x180652dde: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3152;

    // 0x180652de5: sub rcx, r8
    rcx = t161;

    // 0x180652de8: sub rcx, rax
    rcx = t162;

    // 0x180652deb: mov rdx, rsi
    rdx = v6363;

    // 0x180652df1: add rax, r8
    rax = t163;

    // 0x180652df8: add rax, rcx
    rax = v6405;

    // 0x180652dfb: sub rdx, rcx
    rdx = v6397;

    // 0x180652e02: add rdx, rax
    rdx = v6417;

    // 0x180652e1d: mov r12, qword ptr [rbp - 0x50]
    r12 = v3111;

    // 0x180652e21: sub r12, rax
    r12 = t164;

    // 0x180652e2e: add r12, rax
    r12 = t165;

    // 0x180652e31: imul r13, r12
    r13 = v6488;

    // 0x180652e3f: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3798;

    // 0x180652e46: mov r14, rcx
    r14 = v6502;

    // 0x180652e4c: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3952;

    // 0x180652e57: mov r8, rcx
    r8 = v6502;

    // 0x180652e5a: mov r15, rax
    r15 = v6515;

    // 0x180652e64: mov rdx, r10
    rdx = v5888;

    // 0x180652e6e: mov rbx, r10
    rbx = v5888;

    // 0x180652e77: sub rax, r10
    rax = v6515;

    // 0x180652e7a: mov r9, rax
    r9 = v6576;

    // 0x180652e80: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3636;

    // 0x180652e87: mov rdx, rcx
    rdx = v6593;

    // 0x180652e90: sub rax, rcx
    rax = v6576;

    // 0x180652e93: mov r11, rcx
    r11 = v6593;

    // 0x180652e96: mov r10, rax
    r10 = v6612;

    // 0x180652ea3: mov rdi, r8
    rdi = v6517;

    // 0x180652eaa: mov rcx, rsi
    rcx = v6513;

    // 0x180652eb1: mov r8, r11
    r8 = v6620;

    // 0x180652ebc: mov r11, qword ptr [rbp - 8]
    r11 = v5888;

    // 0x180652eed: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2673;

    // 0x180652ef4: mov r8, qword ptr [rbp - 0x10]
    r8 = v6057;

    // 0x180652efb: mov r8, qword ptr [rbp - 0x68]
    r8 = v6169;

    // 0x180652f03: mov r8, qword ptr [rbp - 0x70]
    r8 = v6340;

    // 0x180652f0b: mov r8, qword ptr [rbp - 0x78]
    r8 = v6437;

    // 0x180652f24: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6458;

    // 0x180652f2b: add rdx, r13
    rdx = t166;

    // 0x180652f2e: sub rax, rdx
    rax = t167;

    // 0x180652f3b: add rax, rsi
    rax = t168;

    // 0x180652f42: add rax, rcx
    rax = v6902;

    // 0x180652f45: sub r12, r13
    r12 = t169;

    // 0x180652f48: mov r13, qword ptr [rbp - 0x80]
    r13 = v5385;

    // 0x180652f50: sub r12, rax
    r12 = v6925;

    // 0x180652f53: add rax, rdx
    rax = v6884;

    // 0x180652f60: add rcx, rax
    rcx = t170;

    // 0x180652f63: mov r10, qword ptr [rbp - 0x40]
    r10 = v6318;

    // 0x180652f6b: add rcx, r12
    rcx = v6957;

    // 0x180652f6e: mov r12, rdi
    r12 = v6780;

    // 0x180652f78: mov rax, qword ptr [rbp - 0xa0]
    rax = v3126;

    // 0x180652f7f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3952;

    // 0x180652f86: sub rax, rcx
    rax = v6992;

    // 0x180652f89: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4893;

    // 0x180652f8d: mov r9, qword ptr [rbp - 0x48]
    r9 = v6147;

    // 0x180652f91: or r9, rdx
    r9 = v7004;

    // 0x180652f98: add rax, rcx
    rax = v6994;

    // 0x180652fa2: mov rax, qword ptr [rbp - 0x60]
    rax = v2796;

    // 0x180652fa6: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3283;

    // 0x180652fad: sub rax, rcx
    rax = v7038;

    // 0x180652fb4: add rax, rcx
    rax = v7040;

    // 0x180652fbe: mov rax, qword ptr [rbp - 0xc8]
    rax = v3152;

    // 0x180652fc5: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3636;

    // 0x180652fcc: sub rax, rsi
    rax = v7073;

    // 0x180652fd3: add rax, rsi
    rax = v7075;

    // 0x180652fdd: mov rax, qword ptr [rbp - 0xd0]
    rax = v3165;

    // 0x180652fe4: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3475;

    // 0x180652feb: sub rax, rcx
    rax = v7108;

    // 0x180652ff2: add rax, rcx
    rax = v7110;

    // 0x180652ffc: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3178;

    // 0x180653003: mov rax, rcx
    rax = v7143;

    // 0x180653006: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3798;

    // 0x18065300d: sub rax, r11
    rax = v7145;

    // 0x180653014: add rax, r11
    rax = v7147;

    // 0x18065301e: mov ecx, ecx
    rcx = t171;

    // 0x180653020: mov r15, qword ptr [rbp - 8]
    r15 = v5888;

    // 0x180653024: mov rax, r15
    rax = v7183;

    // 0x180653027: sub rax, rcx
    rax = t172;

    // 0x18065302e: add rax, rcx
    rax = v7181;

    // 0x180653031: add rsi, r15
    rsi = v7183;

    // 0x180653041: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3191;

    // 0x180653048: sub rdx, rax
    rdx = t173;

    // 0x18065304b: mov r14, qword ptr [rbp - 0x98]
    r14 = v4957;

    // 0x180653052: mov rcx, r14
    rcx = v7234;

    // 0x18065305d: mov r11, qword ptr [rbp - 0x28]
    r11 = v6686;

    // 0x180653069: add rax, rcx
    rax = v7199;

    // 0x18065306c: sub rsi, rax
    rsi = t174;

    // 0x18065306f: add rsi, r11
    rsi = v7275;

    // 0x180653072: sub rdx, rcx
    rdx = v7226;

    // 0x180653079: sub rdx, rsi
    rdx = v7291;

    // 0x180653080: add rsi, rax
    rsi = v7267;

    // 0x180653083: add rsi, rdx
    rsi = v7315;

    // 0x18065308d: mov rax, qword ptr [rbp - 0xd8]
    rax = v3204;

    // 0x180653094: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3347;

    // 0x18065309b: sub rax, rcx
    rax = v7342;

    // 0x1806530a2: add rax, rcx
    rax = v7344;

    // 0x1806530b6: add rax, qword ptr [rbp - 0xf8]
    rax = t175;

    // 0x1806530bd: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3023;

    // 0x1806530c4: mov rdx, rsi
    rdx = v7387;

    // 0x1806530c7: sub rdx, r15
    rdx = v7389;

    // 0x1806530ca: add rax, rdx
    rax = t176;

    // 0x1806530cd: add rdx, qword ptr [rbp - 0xf0]
    rdx = t177;

    // 0x1806530d8: sub rdx, rax
    rdx = v7407;

    // 0x1806530e5: add rcx, rdx
    rcx = t178;

    // 0x1806530f2: mov r11, qword ptr [rbp - 0x88]
    r11 = v4142;

    // 0x1806530fc: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3085;

    // 0x180653123: add rsi, qword ptr [rbp - 0x38]
    rsi = t179;

    // 0x180653127: mov r10, qword ptr [rbp - 0x90]
    r10 = v5770;

    // 0x180653132: sub rsi, r8
    rsi = v7486;

    // 0x18065313f: add r9, rsi
    r9 = t180;

    // 0x180653142: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5903;

    // 0x18065314a: or rsi, r10
    rsi = v7494;

    // 0x18065315a: sub r10, r15
    r10 = v7533;

    // 0x180653161: sub r10, rax
    r10 = v7540;

    // 0x180653164: mov r15, qword ptr [rbp - 0x18]
    r15 = v5458;

    // 0x18065316c: add r11, rcx
    r11 = v7560;

    // 0x18065316f: sub r10, rcx
    r10 = v7550;

    // 0x180653183: add rax, r11
    rax = v7564;

    // 0x18065318e: add r8, rdx
    r8 = v7441;

    // 0x18065319e: add rax, r9
    rax = v7623;

    // 0x1806531a9: add rdi, qword ptr [rbp - 0x100]
    rdi = v7460;

    // 0x1806531c2: mov r8, qword ptr [rbp - 0x58]
    r8 = v4893;

    // 0x1806531e2: lea rdx, [r8 + rcx]
    rdx = v7683;

    // 0x1806531ea: sub r8, rdx
    r8 = v7679;

    // 0x1806531f7: add rdi, r8
    rdi = v7699;

    // 0x1806531fe: sub r8, rdi
    r8 = v7691;

    // 0x180653201: add rcx, r8
    rcx = v7683;

    // 0x180653208: sub r8, rcx
    r8 = v7713;

    // 0x18065320b: mov r9, r8
    r9 = v7733;

    // 0x180653218: add r8, r9
    r8 = v7743;

    // 0x18065321f: add rax, rbx
    rax = v7448;

    // 0x180653222: add rax, rdx
    rax = v7757;

    // 0x180653225: add rax, rdi
    rax = v7765;

    // 0x180653228: add rax, rcx
    rax = v7773;

    // 0x18065322b: add rax, r8
    rax = v7781;

    // 0x180653246: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v7631;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v7650;

    // 0x180390c4e: mov rsp, r12
    rsp = v6979;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t181;
    zmm0 = t182;
    zmm0 = t183;
    zmm0 = t184;
    zmm0 = t185;
    zmm0 = t186;

    // 0x180390c85: mov r12, rsp
    r12 = v8631;

    // 0x18127f48e: mov rsi, rax
    rsi = v8743;

    // 0x18127f491: mov r10, rax
    r10 = v8743;

    // 0x18127f494: xor rsi, rdx
    rsi = v8745;

    // 0x18127f49b: mov rcx, rsi
    rcx = v8758;

    // 0x18127f4a2: mov rax, rsi
    rax = v8758;

    // 0x18127f4b6: mov r8, r10
    r8 = v8749;

    // 0x18127f4b9: xor r8, rdi
    r8 = v8787;

    // 0x18127f4c0: mov rcx, r8
    rcx = v8798;

    // 0x18127f4c7: mov r9, r8
    r9 = v8798;

    // 0x18127f4f9: mov rdi, r10
    rdi = v8749;

    // 0x18127f4fc: xor rdi, rsi
    rdi = v8866;

    // 0x18127f503: mov rcx, rdi
    rcx = v8877;

    // 0x18127f50a: mov r8, rdi
    r8 = v8877;

    // 0x18127f535: mov r8, r10
    r8 = v8749;

    // 0x18127f540: xor r8, rdi
    r8 = v8933;

    // 0x18127f547: mov rcx, r8
    rcx = v8955;

    // 0x18127f54e: mov r9, r8
    r9 = v8955;

    // 0x18127f582: mov r9, r10
    r9 = v8749;

    // 0x18127f585: xor r9, r8
    r9 = v9027;

    // 0x18127f58c: mov rcx, r9
    rcx = v9038;

    // 0x18127f593: mov r10, r9
    r10 = v9038;

    // 0x18127f59d: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v8684;

    // 0x18127f5f1: mov r11d, dword ptr [r12 + 0x170]
    r11 = t187;

    // 0x18127f60c: mov rdx, r8
    rdx = v9189;

    // 0x18127f60f: mov r15, r8
    r15 = v9189;

    // 0x18127f612: sub rdx, rax
    rdx = v9191;

    // 0x18127f623: mov r8, r11
    r8 = v9167;

    // 0x18127f626: xor r8, r10
    r8 = t188;

    // 0x18127f629: imul r8, r10
    r8 = t189;

    // 0x18127f62d: mov rcx, r8
    rcx = v9218;

    // 0x18127f630: shr rcx, 0x3c
    rcx = t190;

    // 0x18127f634: mov r9, r8
    r9 = v9218;

    // 0x18127f637: shr r9, 0x20
    r9 = t191;

    // 0x18127f63b: shr r9, cl
    r9 = t192;

    // 0x18127f63e: xor r9, r8
    r9 = t193;

    // 0x18127f64b: mov r14, r11
    r14 = v9167;

    // 0x18127f64e: xor r14, rbx
    r14 = t194;

    // 0x18127f651: imul r14, rbx
    r14 = t195;

    // 0x18127f655: mov rcx, r14
    rcx = v9265;

    // 0x18127f658: shr rcx, 0x3c
    rcx = t196;

    // 0x18127f65c: mov r8, r14
    r8 = v9265;

    // 0x18127f65f: shr r8, 0x20
    r8 = t197;

    // 0x18127f663: shr r8, cl
    r8 = t198;

    // 0x18127f666: imul r9, r10
    r9 = t199;

    // 0x18127f66a: xor r8, r14
    r8 = t200;

    // 0x18127f66d: imul r8, rbx
    r8 = t201;

    // 0x18127f671: xor r9, r8
    r9 = t202;

    // 0x18127f680: xor r10, r9
    r10 = t203;

    // 0x18127f683: setne cl
    rcx = t204;

    // 0x18127f695: mov rbx, r11
    rbx = v9167;

    // 0x18127f698: xor rbx, r9
    rbx = t205;

    // 0x18127f69b: imul rbx, r9
    rbx = t206;

    // 0x18127f69f: mov rcx, rbx
    rcx = v9356;

    // 0x18127f6a2: shr rcx, 0x3c
    rcx = t207;

    // 0x18127f6a6: mov r14, rbx
    r14 = v9356;

    // 0x18127f6a9: shr r14, 0x20
    r14 = t208;

    // 0x18127f6ad: shr r14, cl
    r14 = t209;

    // 0x18127f6b0: xor r14, rbx
    r14 = t210;

    // 0x18127f6b3: imul r14, r9
    r14 = t211;

    // 0x18127f6b7: xor r14, r8
    r14 = t212;

    // 0x18127f6c7: xor rcx, r14
    rcx = t213;

    // 0x18127f6ca: setne r9b
    r9 = t214;

    // 0x18127f6d3: or rcx, r10
    rcx = t215;

    // 0x18127f6d6: sete bl
    rbx = t216;

    // 0x18127f6e3: mov r10, r11
    r10 = v9167;

    // 0x18127f6e6: xor r10, r9
    r10 = t217;

    // 0x18127f6e9: imul r10, r9
    r10 = t218;

    // 0x18127f6ed: mov rcx, r10
    rcx = v9452;

    // 0x18127f6f0: shr rcx, 0x3c
    rcx = t219;

    // 0x18127f6f4: mov r14, r10
    r14 = v9452;

    // 0x18127f6f7: shr r14, 0x20
    r14 = t220;

    // 0x18127f6fb: shr r14, cl
    r14 = t221;

    // 0x18127f6fe: xor r14, r10
    r14 = t222;

    // 0x18127f704: imul r14, r9
    r14 = t223;

    // 0x18127f708: xor r14, r8
    r14 = t224;

    // 0x18127f71b: setne r9b
    r9 = t225;

    // 0x18127f729: sete r9b
    r9 = t226;

    // 0x18127f734: mov rbx, r9
    rbx = v9542;

    // 0x18127f746: mov r9, r11
    r9 = v9167;

    // 0x18127f749: xor r9, rdi
    r9 = t227;

    // 0x18127f74c: imul r9, rdi
    r9 = t228;

    // 0x18127f750: mov rcx, r9
    rcx = v9573;

    // 0x18127f753: shr rcx, 0x3c
    rcx = t229;

    // 0x18127f757: mov r10, r9
    r10 = v9573;

    // 0x18127f75a: shr r10, 0x20
    r10 = t230;

    // 0x18127f75e: shr r10, cl
    r10 = t231;

    // 0x18127f761: xor r10, r9
    r10 = t232;

    // 0x18127f764: imul r10, rdi
    r10 = t233;

    // 0x18127f768: xor r10, r8
    r10 = t234;

    // 0x18127f76b: add rdx, rax
    rdx = v9113;

    // 0x18127f76e: sub r10, rdx
    r10 = v9613;

    // 0x18127f77b: add r13, r10
    r13 = t235;

    // 0x18127f796: mov r10, r15
    r10 = v9193;

    // 0x18127f799: sub r10, rdx
    r10 = v9669;

    // 0x18127f79c: sub r10, r13
    r10 = v9671;

    // 0x18127f7ae: mov r15, rdi
    r15 = v9687;

    // 0x18127f7b1: xor r15, rbx
    r15 = v9689;

    // 0x18127f7b8: mov rcx, r15
    rcx = v9700;

    // 0x18127f7bf: mov r14, r15
    r14 = v9700;

    // 0x18127f7c6: shr r14, cl
    r14 = v9715;

    // 0x18127f7d8: mov rbp, rdi
    rbp = v9687;

    // 0x18127f7db: xor rbp, r12
    rbp = v9740;

    // 0x18127f7e2: mov rcx, rbp
    rcx = v9751;

    // 0x18127f7e9: mov r9, rbp
    r9 = v9751;

    // 0x18127f81b: mov r15, rdi
    r15 = v9687;

    // 0x18127f81e: xor r15, r14
    r15 = v9818;

    // 0x18127f825: mov rcx, r15
    rcx = v9829;

    // 0x18127f82c: mov r12, r15
    r12 = v9829;

    // 0x18127f857: mov r12, rdi
    r12 = v9687;

    // 0x18127f85a: xor r12, r15
    r12 = v9885;

    // 0x18127f861: mov rcx, r12
    rcx = v9896;

    // 0x18127f868: mov rbp, r12
    rbp = v9896;

    // 0x18127f8a9: xor rdi, rsi
    rdi = v9988;

    // 0x18127f8b0: mov rcx, rdi
    rcx = v9997;

    // 0x18127f8b7: mov rbx, rdi
    rbx = v9997;

    // 0x18127f8d0: mov rcx, rbx
    rcx = v10037;

    // 0x18127f8d3: sub rcx, rdx
    rcx = v10055;

    // 0x18127f8d6: sub rcx, r13
    rcx = v10057;

    // 0x18127f8d9: sub rcx, r10
    rcx = v10065;

    // 0x18127f8f3: mov r14, r11
    r14 = v9167;

    // 0x18127f8f6: xor r14, rbx
    r14 = t236;

    // 0x18127f8f9: imul r14, rbx
    r14 = t237;

    // 0x18127f8fd: mov rcx, r14
    rcx = v10102;

    // 0x18127f900: shr rcx, 0x3c
    rcx = t238;

    // 0x18127f904: mov r9, r14
    r9 = v10102;

    // 0x18127f907: shr r9, 0x20
    r9 = t239;

    // 0x18127f90b: shr r9, cl
    r9 = t240;

    // 0x18127f918: mov r12, r11
    r12 = v9167;

    // 0x18127f91b: xor r12, r15
    r12 = t241;

    // 0x18127f91e: imul r12, r15
    r12 = t242;

    // 0x18127f922: mov rcx, r12
    rcx = v10142;

    // 0x18127f925: shr rcx, 0x3c
    rcx = t243;

    // 0x18127f929: mov rdi, r12
    rdi = v10142;

    // 0x18127f92c: shr rdi, 0x20
    rdi = t244;

    // 0x18127f930: shr rdi, cl
    rdi = t245;

    // 0x18127f933: xor r9, r14
    r9 = t246;

    // 0x18127f936: imul r9, rbx
    r9 = t247;

    // 0x18127f93a: xor rdi, r12
    rdi = t248;

    // 0x18127f93d: imul rdi, r15
    rdi = t249;

    // 0x18127f941: xor r9, rdi
    r9 = t250;

    // 0x18127f94e: xor rbx, r9
    rbx = t251;

    // 0x18127f95b: mov r14, r11
    r14 = v9167;

    // 0x18127f95e: xor r14, r9
    r14 = t252;

    // 0x18127f961: imul r14, r9
    r14 = t253;

    // 0x18127f965: mov rcx, r14
    rcx = v10220;

    // 0x18127f968: shr rcx, 0x3c
    rcx = t254;

    // 0x18127f96c: mov r15, r14
    r15 = v10220;

    // 0x18127f96f: shr r15, 0x20
    r15 = t255;

    // 0x18127f973: shr r15, cl
    r15 = t256;

    // 0x18127f976: xor r15, r14
    r15 = t257;

    // 0x18127f979: imul r15, r9
    r15 = t258;

    // 0x18127f97d: xor r15, rdi
    r15 = t259;

    // 0x18127f98a: xor rcx, r15
    rcx = t260;

    // 0x18127f994: mov r12, rax
    r12 = v10276;

    // 0x18127f99c: or rcx, rbx
    rcx = t261;

    // 0x18127f99f: sete bl
    rbx = t262;

    // 0x18127f9ac: mov r14, r11
    r14 = v9167;

    // 0x18127f9af: xor r14, r9
    r14 = t263;

    // 0x18127f9b2: imul r14, r9
    r14 = t264;

    // 0x18127f9b6: mov rcx, r14
    rcx = v10320;

    // 0x18127f9b9: shr rcx, 0x3c
    rcx = t265;

    // 0x18127f9bd: mov r15, r14
    r15 = v10320;

    // 0x18127f9c0: shr r15, 0x20
    r15 = t266;

    // 0x18127f9c4: shr r15, cl
    r15 = t267;

    // 0x18127f9c7: xor r15, r14
    r15 = t268;

    // 0x18127f9ca: imul r15, r9
    r15 = t269;

    // 0x18127f9d1: xor r15, rdi
    r15 = t270;

    // 0x18127f9e6: sete al
    rax = t271;

    // 0x18127f9ef: mov r14, rax
    r14 = v10390;

    // 0x18127fa01: mov r9, r11
    r9 = v9167;

    // 0x18127fa04: xor r9, r8
    r9 = t272;

    // 0x18127fa07: imul r9, r8
    r9 = t273;

    // 0x18127fa0b: mov rcx, r9
    rcx = v10421;

    // 0x18127fa0e: shr rcx, 0x3c
    rcx = t274;

    // 0x18127fa12: mov rbx, r9
    rbx = v10421;

    // 0x18127fa15: shr rbx, 0x20
    rbx = t275;

    // 0x18127fa19: shr rbx, cl
    rbx = t276;

    // 0x18127fa1c: xor rbx, r9
    rbx = t277;

    // 0x18127fa1f: imul rbx, r8
    rbx = t278;

    // 0x18127fa23: xor rbx, rdi
    rbx = t279;

    // 0x18127fa26: sub rbx, rdx
    rbx = v10461;

    // 0x18127fa29: sub rbx, r13
    rbx = v10468;

    // 0x18127fa2c: sub rbx, r10
    rbx = v10476;

    // 0x18127fa2f: sub rbx, rsi
    rbx = v10484;

    // 0x18127fa3c: add rdi, rbx
    rdi = t280;

    // 0x18127fa3f: mov r15, qword ptr [rsp + 0x58]
    r15 = v8640;

    // 0x18127fa44: mov rax, qword ptr [r15]
    rax = v8663;

    // 0x18127fa4c: add rdx, rax
    rdx = v10512;

    // 0x18127fa4f: add rdx, r13
    rdx = v10525;

    // 0x18127fa52: add rdx, r10
    rdx = v10533;

    // 0x18127fa55: add rdx, rsi
    rdx = v10541;

    // 0x18127fa65: mov r8, rax
    r8 = v10559;

    // 0x18127fa72: mov rdx, r11
    rdx = v9167;

    // 0x18127fa75: xor rdx, rax
    rdx = t281;

    // 0x18127fa78: imul rdx, rax
    rdx = t282;

    // 0x18127fa7c: mov rcx, rdx
    rcx = v10580;

    // 0x18127fa7f: shr rcx, 0x3c
    rcx = t283;

    // 0x18127fa83: mov rsi, rdx
    rsi = v10580;

    // 0x18127fa86: shr rsi, 0x20
    rsi = t284;

    // 0x18127fa8a: shr rsi, cl
    rsi = t285;

    // 0x18127fa91: add r8, rdi
    r8 = v10567;

    // 0x18127fa99: xor rsi, rdx
    rsi = t286;

    // 0x18127fa9c: imul rsi, rax
    rsi = t287;

    // 0x18127faaa: mov rdx, r11
    rdx = v9167;

    // 0x18127faad: xor rdx, rax
    rdx = t288;

    // 0x18127fab0: imul rdx, rax
    rdx = t289;

    // 0x18127fab4: mov rcx, rdx
    rcx = v10654;

    // 0x18127fab7: shr rcx, 0x3c
    rcx = t290;

    // 0x18127fabb: mov r10, rdx
    r10 = v10654;

    // 0x18127fabe: shr r10, 0x20
    r10 = t291;

    // 0x18127fac2: shr r10, cl
    r10 = t292;

    // 0x18127fac5: xor r10, rdx
    r10 = t293;

    // 0x18127fac8: imul r10, rax
    r10 = t294;

    // 0x18127facc: xor r10, rsi
    r10 = t295;

    // 0x18127fad9: xor rax, r10
    rax = t296;

    // 0x18127fae6: add r8, rax
    r8 = t297;

    // 0x18127faf0: mov rax, r8
    rax = v10712;

    // 0x18127faf6: add rax, rax
    rax = v10724;

    // 0x18127faf9: lea rdx, [r8 + rcx]
    rdx = v10712;

    // 0x18127fafd: mov rsi, rdx
    rsi = v10739;

    // 0x18127fb00: sub rdx, rax
    rdx = v10739;

    // 0x18127fb03: mov rdi, rcx
    rdi = v10720;

    // 0x18127fb0a: mov r14, r8
    r14 = v10712;

    // 0x18127fb0d: mov rax, r8
    rax = v10712;

    // 0x18127fb10: shr r8, 0x26
    r8 = t298;

    // 0x18127fb21: xor r8, r10
    r8 = t299;

    // 0x18127fb33: sub r9, r8
    r9 = t300;

    // 0x18127fb49: mov rbx, qword ptr [r15 + 0x78]
    rbx = v6821;

    // 0x18127fb4d: add rbx, r9
    rbx = t301;

    // 0x18127fb5a: mov r13, qword ptr [rsp + 0x28]
    r13 = v9171;

    // 0x18127fb76: and r14, r8
    r14 = t302;

    // 0x18127fb79: and rsi, r8
    rsi = t303;

    // 0x18127fb80: shr rax, 0x27
    rax = t304;

    // 0x18127fb87: adc eax, edi
    rax = t305;

    // 0x18127fb89: and rdx, r8
    rdx = t306;

    // 0x18127fb8f: sbb eax, ecx
    rax = t305;

    // 0x18127fb91: shl rax, 0x27
    rax = t307;

    // 0x18127fb95: or rax, rdx
    rax = t308;

    // 0x18127fb98: mov rcx, qword ptr [rsp + 8]
    rcx = v9419;

    // 0x18127fb9d: or rcx, qword ptr [rsp + 0x10]
    rcx = t309;

    // 0x18127fba2: mov rdx, qword ptr [rsp]
    rdx = v9523;

    // 0x18127fba6: or rdx, rcx
    rdx = t310;

    // 0x18127fba9: mov r13, qword ptr [rsp + 0x18]
    r13 = v9332;

    // 0x18127fbae: or r13, rdx
    r13 = t311;

    // 0x18127fbbb: mov rsi, r11
    rsi = v9167;

    // 0x18127fbbe: xor rsi, rdx
    rsi = t312;

    // 0x18127fbc1: imul rsi, rdx
    rsi = t313;

    // 0x18127fbc5: mov rcx, rsi
    rcx = v10988;

    // 0x18127fbc8: shr rcx, 0x3c
    rcx = t314;

    // 0x18127fbcc: mov rdi, rsi
    rdi = v10988;

    // 0x18127fbcf: shr rdi, 0x20
    rdi = t315;

    // 0x18127fbd3: shr rdi, cl
    rdi = t316;

    // 0x18127fbd6: xor rdi, rsi
    rdi = t317;

    // 0x18127fbd9: imul rdi, rdx
    rdi = t318;

    // 0x18127fbe7: xor r11, rsi
    r11 = t319;

    // 0x18127fbea: imul r11, rsi
    r11 = t320;

    // 0x18127fbee: mov rcx, r11
    rcx = v11037;

    // 0x18127fbf1: shr rcx, 0x3c
    rcx = t321;

    // 0x18127fbf5: mov rdx, r11
    rdx = v11037;

    // 0x18127fbf8: shr rdx, 0x20
    rdx = t322;

    // 0x18127fbfc: shr rdx, cl
    rdx = t323;

    // 0x18127fbff: xor rdx, r11
    rdx = t324;

    // 0x18127fc02: imul rdx, rsi
    rdx = t325;

    // 0x18127fc06: xor rdx, rdi
    rdx = t326;

    // 0x18127fc09: or rbp, r12
    rbp = v10287;

    // 0x18127fc11: or r13, rbp
    r13 = v10970;

    // 0x18127fc14: mov rcx, qword ptr [r15 + 0x38]
    rcx = v6808;

    // 0x18127fc18: sub rcx, rax
    rcx = t327;

    // 0x18127fc1b: imul rcx, r13
    rcx = t328;

    // 0x18127fc2e: xor rsi, rdx
    rsi = t329;

    // 0x18127fc31: sub rsi, rax
    rsi = t330;

    // 0x18127fc34: add rax, rcx
    rax = t331;

    // 0x18127fc37: sub rsi, rcx
    rsi = t332;

    // 0x18127fc44: add rcx, rsi
    rcx = t333;

    // 0x18127fc47: mov r8, qword ptr [rsp + 0x38]
    r8 = v10390;

    // 0x18127fc50: add rcx, rax
    rcx = v11151;

    // 0x18127fc5d: xor rsi, rdx
    rsi = t334;

    // 0x18127fc6a: add rax, rsi
    rax = t335;

    // 0x18127fc6d: imul rbx, r13
    rbx = t336;

    // 0x18127fc76: mov edi, eax
    rdi = t337;

    // 0x18127fc78: and edi, esi
    rdi = t338;

    // 0x18127fc81: lea edx, [r11 + rax]
    rdx = t339;

    // 0x18127fc85: and edx, esi
    rdx = t340;

    // 0x18127fc87: mov r14, r11
    r14 = v11227;

    // 0x18127fc8a: mov r13, r11
    r13 = v11227;

    // 0x18127fc96: mov r11, rax
    r11 = v11202;

    // 0x18127fc99: shr r11, 0x1b
    r11 = t341;

    // 0x18127fc9d: mov r12d, r11d
    r12 = t342;

    // 0x18127fca0: and r12d, esi
    r12 = t343;

    // 0x18127fcae: add r11d, r14d
    r11 = t344;

    // 0x18127fcb1: and esi, r11d
    rsi = t345;

    // 0x18127fcb4: shl r11, 0x1b
    r11 = t346;

    // 0x18127fcb8: or rdx, r11
    rdx = t347;

    // 0x18127fcbb: mov rdi, r13
    rdi = v11242;

    // 0x18127fcc2: shr rax, 0x36
    rax = t348;

    // 0x18127fcc6: add eax, edi
    rax = t349;

    // 0x18127fcce: mov r11, r15
    r11 = v10510;

    // 0x18127fcd1: mov rdi, qword ptr [r15 + 0x80]
    rdi = v6971;

    // 0x18127fcd8: mov rsi, qword ptr [r15 + 0xa0]
    rsi = v2055;

    // 0x18127fceb: mov r12, qword ptr [r15 + 0xc8]
    r12 = v2051;

    // 0x18127fcfd: mov r15, qword ptr [rsp + 0x20]
    r15 = v10613;

    // 0x18127fd1e: add ecx, eax
    rcx = t349;

    // 0x18127fd2a: and r14, rdx
    r14 = t350;

    // 0x18127fd2d: shl rcx, 0x36
    rcx = t351;

    // 0x18127fd31: or r14, rcx
    r14 = t352;

    // 0x18127fd34: sub r9, rbx
    r9 = t353;

    // 0x18127fd37: add rbx, qword ptr [rsp + 0x40]
    rbx = t354;

    // 0x18127fd46: add rdx, rbx
    rdx = t355;

    // 0x18127fd49: add r9, r14
    r9 = t356;

    // 0x18127fd4c: mov r15, r8
    r15 = v11177;

    // 0x18127fd53: add rdx, r9
    rdx = v11517;

    // 0x18127fd60: xor rax, r10
    rax = t357;

    // 0x18127fd6d: add rcx, rax
    rcx = t358;

    // 0x18127fd70: mov r9, qword ptr [rsp + 0x48]
    r9 = v10810;

    // 0x18127fd75: mov r8, r9
    r8 = v11566;

    // 0x18127fd85: lea rax, [rcx + r9]
    rax = v11558;

    // 0x18127fd89: mov rbx, r9
    rbx = v11566;

    // 0x18127fd8c: and rax, r10
    rax = t359;

    // 0x18127fd8f: sub rsi, rdi
    rsi = t360;

    // 0x18127fd92: mov r10, qword ptr [rsp + 0x28]
    r10 = v9171;

    // 0x18127fd97: mov r9, r10
    r9 = v11598;

    // 0x18127fd9e: add rdi, r9
    rdi = v11380;

    // 0x18127fda5: shr rcx, 0x27
    rcx = t361;

    // 0x18127fdac: adc ecx, ebx
    rcx = t362;

    // 0x18127fdb2: shl rcx, 0x27
    rcx = t363;

    // 0x18127fdb6: sub rax, rdi
    rax = t364;

    // 0x18127fdb9: add rax, rcx
    rax = t365;

    // 0x18127fdbc: mov r8, qword ptr [rsp + 0x78]
    r8 = v9542;

    // 0x18127fdc5: add r9, rax
    r9 = v11681;

    // 0x18127fdc8: sub rsi, r9
    rsi = v11590;

    // 0x18127fdcb: mov r9, qword ptr [rsp + 8]
    r9 = v11084;

    // 0x18127fdd4: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8749;

    // 0x18127fddc: sub rcx, rdi
    rcx = t366;

    // 0x18127fddf: sub rcx, rsi
    rcx = v11709;

    // 0x18127fde2: sub rcx, rax
    rcx = v11717;

    // 0x18127fde5: add rax, rdi
    rax = v11606;

    // 0x18127fde8: add rax, rsi
    rax = v11733;

    // 0x18127fdef: add rax, rcx
    rax = v11741;

    // 0x18127fdf9: mov rax, qword ptr [rsp + 0x30]
    rax = v11382;

    // 0x18127fdfe: sub r12, rax
    r12 = t367;

    // 0x18127fe01: mov rcx, qword ptr [rsp + 0x18]
    rcx = v11102;

    // 0x18127fe06: or rcx, r15
    rcx = v11782;

    // 0x18127fe09: imul rcx, r12
    rcx = t368;

    // 0x18127fe0d: add rcx, rax
    rcx = t369;

    // 0x18127fe10: mov r12, rax
    r12 = v11772;

    // 0x18127fe13: mov rbx, qword ptr [rsp]
    rbx = v11399;

    // 0x18127fe17: sub r12, rbx
    r12 = v11803;

    // 0x18127fe2b: mov rax, r10
    rax = v11598;

    // 0x18127fe32: or rax, r8
    rax = v11679;

    // 0x18127fe35: or rax, r9
    rax = v11701;

    // 0x18127fe38: or rax, r15
    rax = v11533;

    // 0x18127fe3f: add rax, rbx
    rax = v11805;

    // 0x18127fe50: mov rax, qword ptr [rsp + 0x10]
    rax = v11227;

    // 0x18127fe55: sub r14, rax
    r14 = v11492;

    // 0x18127fe5c: add r14, rax
    r14 = v11886;

    // 0x18127fe8a: add rcx, rax
    rcx = v11935;

    // 0x18127fe9e: mov rcx, rdx
    rcx = v11827;

    // 0x18127fea1: add rax, rdx
    rax = v11962;

    // 0x18127fea8: sub rcx, rax
    rcx = v11964;

    // 0x18127feb5: add rdx, rcx
    rdx = v11986;

    // 0x18127febc: sub rcx, rdx
    rcx = v11978;

    // 0x18127febf: mov rsi, rdx
    rsi = v11996;

    // 0x18127fec2: mov rdx, rcx
    rdx = v12000;

    // 0x18127fecf: add rcx, rdx
    rcx = v12012;

    // 0x18127fed6: add rax, qword ptr [rsp + 0x60]
    rax = v10847;

    // 0x18127fedb: add rax, rsi
    rax = v12026;

    // 0x18127fede: add rax, rcx
    rax = v12034;

    // 0x18127fef3: mov r12, r11
    r12 = v11378;

    // 0x18127fefd: pop rbp
    rbp = v7823;

    // 0x1803a8dcc: mov rsp, r12
    rsp = v12068;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = 0x0;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11183;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11539;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11753;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11856;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = 0x0;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11795;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11900;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x0;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = 0x0;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = 0x0;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = t370;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = 0x0;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803a8ddc: ret
    rsp = 0x7fff001ff110;

    // 0x1803bbd5a: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xbd;
    *(uint64_t*)0x7fff001fee38 = 0x1803bbd5f;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t371;
    *(uint8_t*)0x7fff001fee4e = t372;
    *(uint8_t*)0x7fff001fee4d = t373;
    *(uint8_t*)0x7fff001fee4c = t374;
    *(uint8_t*)0x7fff001fee4b = t375;
    *(uint8_t*)0x7fff001fee4a = t376;
    *(uint8_t*)0x7fff001fee49 = t377;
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
    *(uint8_t*)0x7fff001fee7f = t378;
    *(uint8_t*)0x7fff001fee7e = t379;
    *(uint8_t*)0x7fff001fee7d = t380;
    *(uint8_t*)0x7fff001fee7c = t381;
    *(uint8_t*)0x7fff001fee7b = t382;
    *(uint8_t*)0x7fff001fee7a = t383;
    *(uint8_t*)0x7fff001fee79 = t384;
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
    *(uint8_t*)0x7fff001fee27 = t385;
    *(uint8_t*)0x7fff001fee26 = t386;
    *(uint8_t*)0x7fff001fee25 = t387;
    *(uint8_t*)0x7fff001fee24 = t388;
    *(uint8_t*)0x7fff001fee23 = t389;
    *(uint8_t*)0x7fff001fee22 = t390;
    *(uint8_t*)0x7fff001fee21 = t391;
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
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t392;
    *(uint8_t*)0x7fff001feebe = t393;
    *(uint8_t*)0x7fff001feebd = t394;
    *(uint8_t*)0x7fff001feebc = t395;
    *(uint8_t*)0x7fff001feebb = t396;
    *(uint8_t*)0x7fff001feeba = t397;
    *(uint8_t*)0x7fff001feeb9 = t398;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t399;
    *(uint8_t*)0x7fff001feec6 = t400;
    *(uint8_t*)0x7fff001feec5 = t401;
    *(uint8_t*)0x7fff001feec4 = t402;
    *(uint8_t*)0x7fff001feec3 = t403;
    *(uint8_t*)0x7fff001feec2 = t404;
    *(uint8_t*)0x7fff001feec1 = t405;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t406;
    *(uint8_t*)0x7fff001feee6 = t407;
    *(uint8_t*)0x7fff001feee5 = t408;
    *(uint8_t*)0x7fff001feee4 = t409;
    *(uint8_t*)0x7fff001feee3 = t410;
    *(uint8_t*)0x7fff001feee2 = t411;
    *(uint8_t*)0x7fff001feee1 = t412;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t413;
    *(uint8_t*)0x7fff001feefe = t414;
    *(uint8_t*)0x7fff001feefd = t415;
    *(uint8_t*)0x7fff001feefc = t416;
    *(uint8_t*)0x7fff001feefb = t417;
    *(uint8_t*)0x7fff001feefa = t418;
    *(uint8_t*)0x7fff001feef9 = t419;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t420;
    *(uint8_t*)0x7fff001fef0e = t421;
    *(uint8_t*)0x7fff001fef0d = t422;
    *(uint8_t*)0x7fff001fef0c = t423;
    *(uint8_t*)0x7fff001fef0b = t424;
    *(uint8_t*)0x7fff001fef0a = t425;
    *(uint8_t*)0x7fff001fef09 = t426;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t427;
    *(uint8_t*)0x7fff001fef36 = t428;
    *(uint8_t*)0x7fff001fef35 = t429;
    *(uint8_t*)0x7fff001fef34 = t430;
    *(uint8_t*)0x7fff001fef33 = t431;
    *(uint8_t*)0x7fff001fef32 = t432;
    *(uint8_t*)0x7fff001fef31 = t433;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t434;
    *(uint8_t*)0x7fff001fef66 = t435;
    *(uint8_t*)0x7fff001fef65 = t436;
    *(uint8_t*)0x7fff001fef64 = t437;
    *(uint8_t*)0x7fff001fef63 = t438;
    *(uint8_t*)0x7fff001fef62 = t439;
    *(uint8_t*)0x7fff001fef61 = t440;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t441;
    *(uint8_t*)0x7fff001fef7e = t442;
    *(uint8_t*)0x7fff001fef7d = t443;
    *(uint8_t*)0x7fff001fef7c = t444;
    *(uint8_t*)0x7fff001fef7b = t445;
    *(uint8_t*)0x7fff001fef7a = t446;
    *(uint8_t*)0x7fff001fef79 = t447;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t448;
    *(uint8_t*)0x7fff001fefbe = t449;
    *(uint8_t*)0x7fff001fefbd = t450;
    *(uint8_t*)0x7fff001fefbc = t451;
    *(uint8_t*)0x7fff001fefbb = t452;
    *(uint8_t*)0x7fff001fefba = t453;
    *(uint8_t*)0x7fff001fefb9 = t454;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803bbd69: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814c6e03: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814c6e14: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1806521f6: push rbp
    *(uint8_t*)0x7fff001fee37 = t448;
    *(uint8_t*)0x7fff001fee36 = t449;
    *(uint8_t*)0x7fff001fee35 = t450;
    *(uint8_t*)0x7fff001fee34 = t451;
    *(uint8_t*)0x7fff001fee33 = t452;
    *(uint8_t*)0x7fff001fee32 = t453;
    *(uint8_t*)0x7fff001fee31 = t454;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180652214: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t455;
    *(uint8_t*)0x7fff001fedd6 = t456;
    *(uint8_t*)0x7fff001fedd5 = t457;
    *(uint8_t*)0x7fff001fedd4 = t458;
    *(uint8_t*)0x7fff001fedd3 = t459;
    *(uint8_t*)0x7fff001fedd2 = t460;
    *(uint8_t*)0x7fff001fedd1 = t461;
    *(uint64_t*)0x7fff001fedd0 = v2796;

    // 0x180652237: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9ac77b88da98bc1d;

    // 0x18065224b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9ac77b88da98bc1e;

    // 0x180652280: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7b6dbb97000865b0;

    // 0x1806522f2: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xd3;
    *(uint8_t*)0x7fff001fed56 = 0x53;
    *(uint8_t*)0x7fff001fed55 = 0x47;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x31;
    *(uint8_t*)0x7fff001fed52 = 0x4c;
    *(uint8_t*)0x7fff001fed51 = 0x1e;
    *(uint64_t*)0x7fff001fed50 = v3023;

    // 0x180652305: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t462;
    *(uint8_t*)0x7fff001fedce = t463;
    *(uint8_t*)0x7fff001fedcd = t464;
    *(uint8_t*)0x7fff001fedcc = t465;
    *(uint8_t*)0x7fff001fedcb = t466;
    *(uint8_t*)0x7fff001fedca = t467;
    *(uint8_t*)0x7fff001fedc9 = t468;
    *(uint64_t*)0x7fff001fedc8 = v3048;

    // 0x18065230e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t469;
    *(uint8_t*)0x7fff001fedc6 = t470;
    *(uint8_t*)0x7fff001fedc5 = t471;
    *(uint8_t*)0x7fff001fedc4 = t472;
    *(uint8_t*)0x7fff001fedc3 = t473;
    *(uint8_t*)0x7fff001fedc2 = t474;
    *(uint8_t*)0x7fff001fedc1 = t475;
    *(uint64_t*)0x7fff001fedc0 = v3061;

    // 0x180652312: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x18065231e: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v3085;

    // 0x18065232a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t476;
    *(uint8_t*)0x7fff001fedbe = t477;
    *(uint8_t*)0x7fff001fedbd = t478;
    *(uint8_t*)0x7fff001fedbc = t479;
    *(uint8_t*)0x7fff001fedbb = t480;
    *(uint8_t*)0x7fff001fedba = t481;
    *(uint8_t*)0x7fff001fedb9 = t482;
    *(uint64_t*)0x7fff001fedb8 = v3098;

    // 0x180652336: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t483;
    *(uint8_t*)0x7fff001fede6 = t484;
    *(uint8_t*)0x7fff001fede5 = t485;
    *(uint8_t*)0x7fff001fede4 = t486;
    *(uint8_t*)0x7fff001fede3 = t487;
    *(uint8_t*)0x7fff001fede2 = t488;
    *(uint8_t*)0x7fff001fede1 = t489;
    *(uint64_t*)0x7fff001fede0 = v3111;

    // 0x180652349: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t490;
    *(uint8_t*)0x7fff001fed96 = t491;
    *(uint8_t*)0x7fff001fed95 = t492;
    *(uint8_t*)0x7fff001fed94 = t493;
    *(uint8_t*)0x7fff001fed93 = t494;
    *(uint8_t*)0x7fff001fed92 = t495;
    *(uint8_t*)0x7fff001fed91 = t496;
    *(uint64_t*)0x7fff001fed90 = v3126;

    // 0x180652357: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t497;
    *(uint8_t*)0x7fff001fee26 = t498;
    *(uint8_t*)0x7fff001fee25 = t499;
    *(uint8_t*)0x7fff001fee24 = t500;
    *(uint8_t*)0x7fff001fee23 = t501;
    *(uint8_t*)0x7fff001fee22 = t502;
    *(uint8_t*)0x7fff001fee21 = t503;
    *(uint64_t*)0x7fff001fee20 = v3139;

    // 0x180652362: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v3152;

    // 0x180652370: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t504;
    *(uint8_t*)0x7fff001fed66 = t505;
    *(uint8_t*)0x7fff001fed65 = t506;
    *(uint8_t*)0x7fff001fed64 = t507;
    *(uint8_t*)0x7fff001fed63 = t508;
    *(uint8_t*)0x7fff001fed62 = t509;
    *(uint8_t*)0x7fff001fed61 = t510;
    *(uint64_t*)0x7fff001fed60 = v3165;

    // 0x18065237e: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t511;
    *(uint8_t*)0x7fff001fed16 = t512;
    *(uint8_t*)0x7fff001fed15 = t513;
    *(uint8_t*)0x7fff001fed14 = t514;
    *(uint8_t*)0x7fff001fed13 = t515;
    *(uint8_t*)0x7fff001fed12 = t516;
    *(uint8_t*)0x7fff001fed11 = t517;
    *(uint64_t*)0x7fff001fed10 = v3178;

    // 0x18065238c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3191;

    // 0x18065239a: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t518;
    *(uint8_t*)0x7fff001fed5e = t519;
    *(uint8_t*)0x7fff001fed5d = t520;
    *(uint8_t*)0x7fff001fed5c = t521;
    *(uint8_t*)0x7fff001fed5b = t522;
    *(uint8_t*)0x7fff001fed5a = t523;
    *(uint8_t*)0x7fff001fed59 = t524;
    *(uint64_t*)0x7fff001fed58 = v3204;

    // 0x1806523ab: mov qword ptr [r10 + r8], r9
    *(uint64_t*)0x7fff001ff070 = v3040;

    // 0x1806523ea: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3283;

    // 0x180652429: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3347;

    // 0x180652468: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3411;

    // 0x1806524a4: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3475;

    // 0x1806524f4: cmp r11, rax
    *(bytes<0>*)<sym> = 0x58d41c08e4f4fa10;

    // 0x18065251f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3636;

    // 0x180652550: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3259;

    // 0x18065259f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3798;

    // 0x180652617: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3952;

    // 0x18065265f: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t525;
    *(uint8_t*)0x7fff001fee2e = t526;
    *(uint8_t*)0x7fff001fee2d = t527;
    *(uint8_t*)0x7fff001fee2c = t528;
    *(uint8_t*)0x7fff001fee2b = t529;
    *(uint8_t*)0x7fff001fee2a = t530;
    *(uint8_t*)0x7fff001fee29 = t531;
    *(uint64_t*)0x7fff001fee28 = v4029;

    // 0x180652670: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4050;

    // 0x18065268b: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x18065269e: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x1806526f9: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4248;

    // 0x18065282c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcd59fcd6ef09d3ef;

    // 0x18065292d: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4893;

    // 0x18065293e: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4666;

    // 0x180652964: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4957;

    // 0x18065299a: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t532;
    *(uint8_t*)0x7fff001fed3e = t533;
    *(uint8_t*)0x7fff001fed3d = t534;
    *(uint8_t*)0x7fff001fed3c = t535;
    *(uint8_t*)0x7fff001fed3b = t536;
    *(uint8_t*)0x7fff001fed3a = t537;
    *(uint8_t*)0x7fff001fed39 = t538;
    *(uint64_t*)0x7fff001fed38 = v5028;

    // 0x180652aaa: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x34;
    *(uint8_t*)0x7fff001fedae = 0x46;
    *(uint8_t*)0x7fff001fedad = 0x8b;
    *(uint8_t*)0x7fff001fedac = 0x9b;
    *(uint8_t*)0x7fff001fedab = 0x90;
    *(uint8_t*)0x7fff001fedaa = 0x34;
    *(uint8_t*)0x7fff001feda9 = 0xe5;
    *(uint64_t*)0x7fff001feda8 = v4142;

    // 0x180652ace: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5385;

    // 0x180652b08: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5458;

    // 0x180652b16: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t539;
    *(uint8_t*)0x7fff001fed46 = t540;
    *(uint8_t*)0x7fff001fed45 = t541;
    *(uint8_t*)0x7fff001fed44 = t542;
    *(uint8_t*)0x7fff001fed43 = t543;
    *(uint8_t*)0x7fff001fed42 = t544;
    *(uint8_t*)0x7fff001fed41 = t545;
    *(uint64_t*)0x7fff001fed40 = v5489;

    // 0x180652b26: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v5375;

    // 0x180652c07: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5770;

    // 0x180652c4f: mov dword ptr [rsi + rcx], ebx
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x1;
    *(uint32_t*)0x7fff001fecf8 = 0x1;

    // 0x180652c69: cmp r12, rcx
    *(bytes<0>*)<sym> = t546;

    // 0x180652cbb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t547;
    *(uint8_t*)0x7fff001fedfe = t548;
    *(uint8_t*)0x7fff001fedfd = t549;
    *(uint8_t*)0x7fff001fedfc = t550;
    *(uint8_t*)0x7fff001fedfb = t551;
    *(uint8_t*)0x7fff001fedfa = t552;
    *(uint8_t*)0x7fff001fedf9 = t553;
    *(uint64_t*)0x7fff001fedf8 = v5954;

    // 0x180652cf3: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5903;

    // 0x180652cfe: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xa5;
    *(uint8_t*)0x7fff001fee26 = 0x15;
    *(uint8_t*)0x7fff001fee25 = 0x3e;
    *(uint8_t*)0x7fff001fee24 = 0x2b;
    *(uint8_t*)0x7fff001fee23 = 0x7d;
    *(uint8_t*)0x7fff001fee22 = 0x49;
    *(uint8_t*)0x7fff001fee21 = 0x51;
    *(uint64_t*)0x7fff001fee20 = v6057;

    // 0x180652d41: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6147;

    // 0x180652d4c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6169;

    // 0x180652d7b: mov edx, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t554;

    // 0x180652dc1: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6318;

    // 0x180652dc8: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t555;
    *(uint8_t*)0x7fff001fedc6 = t556;
    *(uint8_t*)0x7fff001fedc5 = t557;
    *(uint8_t*)0x7fff001fedc4 = t558;
    *(uint8_t*)0x7fff001fedc3 = t559;
    *(uint8_t*)0x7fff001fedc2 = t560;
    *(uint8_t*)0x7fff001fedc1 = t561;
    *(uint64_t*)0x7fff001fedc0 = v6340;

    // 0x180652e05: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t562;
    *(uint8_t*)0x7fff001fedbe = t563;
    *(uint8_t*)0x7fff001fedbd = t564;
    *(uint8_t*)0x7fff001fedbc = t565;
    *(uint8_t*)0x7fff001fedbb = t566;
    *(uint8_t*)0x7fff001fedba = t567;
    *(uint8_t*)0x7fff001fedb9 = t568;
    *(uint64_t*)0x7fff001fedb8 = v6437;

    // 0x180652e16: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x4c;
    *(uint8_t*)0x7fff001fed4e = 0xe6;
    *(uint8_t*)0x7fff001fed4d = 0x6b;
    *(uint8_t*)0x7fff001fed4c = 0x52;
    *(uint8_t*)0x7fff001fed4b = 0x2d;
    *(uint8_t*)0x7fff001fed4a = 0x13;
    *(uint8_t*)0x7fff001fed49 = 0x39;
    *(uint64_t*)0x7fff001fed48 = v6458;

    // 0x180652e60: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5888;

    // 0x180652e6a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6541;

    // 0x180652eb8: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6666;

    // 0x180652ec4: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6686;

    // 0x180652eca: cmp r14, r15
    *(bytes<0>*)<sym> = v6506;

    // 0x180652ed4: cmp r9, r10
    *(bytes<0>*)<sym> = v6586;

    // 0x180652edb: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180652eea: cmp r9, r15
    *(bytes<0>*)<sym> = v6586;

    // 0x180652ef8: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = 0xa5;
    *(uint8_t*)0x7fff001fee46 = 0x15;
    *(uint8_t*)0x7fff001fee45 = 0x3e;
    *(uint8_t*)0x7fff001fee44 = 0x2b;
    *(uint8_t*)0x7fff001fee43 = 0x7d;
    *(uint8_t*)0x7fff001fee42 = 0x49;
    *(uint8_t*)0x7fff001fee41 = 0x51;
    *(uint64_t*)0x7fff001fee40 = v6782;

    // 0x180652eff: mov qword ptr [rdi + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6795;

    // 0x180652f07: mov qword ptr [rdi + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t569;
    *(uint8_t*)0x7fff001fee7e = t570;
    *(uint8_t*)0x7fff001fee7d = t571;
    *(uint8_t*)0x7fff001fee7c = t572;
    *(uint8_t*)0x7fff001fee7b = t573;
    *(uint8_t*)0x7fff001fee7a = t574;
    *(uint8_t*)0x7fff001fee79 = t575;
    *(uint64_t*)0x7fff001fee78 = v6808;

    // 0x180652f0f: mov qword ptr [rdi + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t576;
    *(uint8_t*)0x7fff001feebe = t577;
    *(uint8_t*)0x7fff001feebd = t578;
    *(uint8_t*)0x7fff001feebc = t579;
    *(uint8_t*)0x7fff001feebb = t580;
    *(uint8_t*)0x7fff001feeba = t581;
    *(uint8_t*)0x7fff001feeb9 = t582;
    *(uint64_t*)0x7fff001feeb8 = v6821;

    // 0x180652f15: cmp rax, r10
    *(bytes<0>*)<sym> = v6639;

    // 0x180652f1b: cmp rbx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180652f71: mov qword ptr [rdi + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t583;
    *(uint8_t*)0x7fff001feec6 = t584;
    *(uint8_t*)0x7fff001feec5 = t585;
    *(uint8_t*)0x7fff001feec4 = t586;
    *(uint8_t*)0x7fff001feec3 = t587;
    *(uint8_t*)0x7fff001feec2 = t588;
    *(uint8_t*)0x7fff001feec1 = t589;
    *(uint64_t*)0x7fff001feec0 = v6971;

    // 0x180652f9b: mov qword ptr [rdi + 0xb8], rax
    *(uint64_t*)0x7fff001feef8 = v7019;

    // 0x180652fb7: mov qword ptr [rdi + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7054;

    // 0x180652fd6: mov qword ptr [rdi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v7089;

    // 0x180652ff5: mov qword ptr [rdi + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v7124;

    // 0x180653017: mov qword ptr [rdi + 0x138], rax
    *(uint64_t*)0x7fff001fef78 = v7161;

    // 0x18065301e: mov ecx, ecx
    *(bytes<0>*)<sym> = t590;

    // 0x180653059: cmp rsi, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = v7217;

    // 0x180653086: mov qword ptr [rdi + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t591;
    *(uint8_t*)0x7fff001fefb6 = t592;
    *(uint8_t*)0x7fff001fefb5 = t593;
    *(uint8_t*)0x7fff001fefb4 = t594;
    *(uint8_t*)0x7fff001fefb3 = t595;
    *(uint8_t*)0x7fff001fefb2 = t596;
    *(uint8_t*)0x7fff001fefb1 = t597;
    *(uint64_t*)0x7fff001fefb0 = v7323;

    // 0x1806530a5: mov qword ptr [rdi + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v7358;

    // 0x180653186: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7594;

    // 0x1806531a1: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7631;

    // 0x1806531b0: mov qword ptr [r12 + 0x1a8], rdi
    *(uint64_t*)0x7fff001fefe8 = v7650;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v7827;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint128_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t598;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0c7 = v7367;
    *(uint8_t*)0x7fff001ff0c6 = v7368;
    *(uint8_t*)0x7fff001ff0c5 = v7369;
    *(uint8_t*)0x7fff001ff0c4 = v7370;
    *(uint8_t*)0x7fff001ff0c3 = v7371;
    *(uint8_t*)0x7fff001ff0c2 = v7372;
    *(uint8_t*)0x7fff001ff0c1 = v7373;
    *(uint8_t*)0x7fff001ff0c0 = v7374;
    *(uint8_t*)0x7fff001ff0bf = v7332;
    *(uint8_t*)0x7fff001ff0be = v7333;
    *(uint8_t*)0x7fff001ff0bd = v7334;
    *(uint8_t*)0x7fff001ff0bc = v7335;
    *(uint8_t*)0x7fff001ff0bb = v7336;
    *(uint8_t*)0x7fff001ff0ba = v7337;
    *(uint8_t*)0x7fff001ff0b9 = v7338;
    *(uint128_t*)0x7fff001ff0b8 = v7913;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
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
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t599;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2415;
    *(uint8_t*)0x7fff001ff016 = v2416;
    *(uint8_t*)0x7fff001ff015 = v2417;
    *(uint8_t*)0x7fff001ff014 = v2418;
    *(uint8_t*)0x7fff001ff013 = v2419;
    *(uint8_t*)0x7fff001ff012 = v2420;
    *(uint8_t*)0x7fff001ff011 = v2421;
    *(uint8_t*)0x7fff001ff00f = v2401;
    *(uint8_t*)0x7fff001ff00e = v2402;
    *(uint8_t*)0x7fff001ff00d = v2403;
    *(uint8_t*)0x7fff001ff00c = v2404;
    *(uint8_t*)0x7fff001ff00b = v2405;
    *(uint8_t*)0x7fff001ff00a = v2406;
    *(uint8_t*)0x7fff001ff009 = v2407;
    *(uint128_t*)0x7fff001ff008 = v8244;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t600;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2365;
    *(uint8_t*)0x7fff001feff6 = v2366;
    *(uint8_t*)0x7fff001feff5 = v2367;
    *(uint8_t*)0x7fff001feff4 = v2368;
    *(uint8_t*)0x7fff001feff3 = v2369;
    *(uint8_t*)0x7fff001feff2 = v2370;
    *(uint8_t*)0x7fff001feff1 = v2371;
    *(uint8_t*)0x7fff001feff0 = v2372;
    *(uint8_t*)0x7fff001fefef = v2346;
    *(uint8_t*)0x7fff001fefee = v2347;
    *(uint8_t*)0x7fff001fefed = v2348;
    *(uint8_t*)0x7fff001fefec = v2349;
    *(uint8_t*)0x7fff001fefeb = v2350;
    *(uint8_t*)0x7fff001fefea = v2351;
    *(uint8_t*)0x7fff001fefe9 = v2352;
    *(uint128_t*)0x7fff001fefe8 = v8305;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t601;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2316;
    *(uint8_t*)0x7fff001fefd6 = v2317;
    *(uint8_t*)0x7fff001fefd5 = v2318;
    *(uint8_t*)0x7fff001fefd4 = v2319;
    *(uint8_t*)0x7fff001fefd3 = v2320;
    *(uint8_t*)0x7fff001fefd2 = v2321;
    *(uint8_t*)0x7fff001fefd1 = v2322;
    *(uint8_t*)0x7fff001fefcf = v6982;
    *(uint8_t*)0x7fff001fefce = v6983;
    *(uint8_t*)0x7fff001fefcd = v6984;
    *(uint8_t*)0x7fff001fefcc = v6985;
    *(uint8_t*)0x7fff001fefcb = v6986;
    *(uint8_t*)0x7fff001fefca = v6987;
    *(uint8_t*)0x7fff001fefc9 = v6988;
    *(uint128_t*)0x7fff001fefc8 = v8366;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t602;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v6824;
    *(uint8_t*)0x7fff001fefc6 = v6825;
    *(uint8_t*)0x7fff001fefc5 = v6826;
    *(uint8_t*)0x7fff001fefc4 = v6827;
    *(uint8_t*)0x7fff001fefc3 = v6828;
    *(uint8_t*)0x7fff001fefc2 = v6829;
    *(uint8_t*)0x7fff001fefc1 = v6830;
    *(uint8_t*)0x7fff001fefbf = v2275;
    *(uint8_t*)0x7fff001fefbe = v2276;
    *(uint8_t*)0x7fff001fefbd = v2277;
    *(uint8_t*)0x7fff001fefbc = v2278;
    *(uint8_t*)0x7fff001fefbb = v2279;
    *(uint8_t*)0x7fff001fefba = v2280;
    *(uint8_t*)0x7fff001fefb9 = v2281;
    *(uint128_t*)0x7fff001fefb8 = v8397;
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
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x7f;
    *(uint8_t*)0x7fff001fef9a = 0xff;
    *(uint8_t*)0x7fff001fef99 = 0xb6;
    *(uint128_t*)0x7fff001fef98 = 0x17fffb669;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t603;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v6811;
    *(uint8_t*)0x7fff001fef86 = v6812;
    *(uint8_t*)0x7fff001fef85 = v6813;
    *(uint8_t*)0x7fff001fef84 = v6814;
    *(uint8_t*)0x7fff001fef83 = v6815;
    *(uint8_t*)0x7fff001fef82 = v6816;
    *(uint8_t*)0x7fff001fef81 = v6817;
    *(uint8_t*)0x7fff001fef7f = v2146;
    *(uint8_t*)0x7fff001fef7e = v2147;
    *(uint8_t*)0x7fff001fef7d = v2148;
    *(uint8_t*)0x7fff001fef7c = v2149;
    *(uint8_t*)0x7fff001fef7b = v2150;
    *(uint8_t*)0x7fff001fef7a = v2151;
    *(uint8_t*)0x7fff001fef79 = v2152;
    *(uint128_t*)0x7fff001fef78 = v8518;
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
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x2;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0xa5153e2b7d4951a2;

    // 0x1808992a3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef48 = v8663;

    // 0x1808992b4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff0ef = 0x31;
    *(uint8_t*)0x7fff001ff0ee = 0xbf;
    *(uint8_t*)0x7fff001ff0ed = 0x38;
    *(uint8_t*)0x7fff001ff0ec = 0xa;
    *(uint8_t*)0x7fff001ff0eb = 0x5b;
    *(uint8_t*)0x7fff001ff0ea = 0x7b;
    *(uint8_t*)0x7fff001ff0e9 = 0xf2;
    *(uint64_t*)0x7fff001ff0e8 = v8684;

    // 0x18127f474: push rbp
    *(uint8_t*)0x7fff001fef37 = t604;
    *(uint8_t*)0x7fff001fef36 = t605;
    *(uint8_t*)0x7fff001fef35 = t606;
    *(uint8_t*)0x7fff001fef34 = t607;
    *(uint8_t*)0x7fff001fef33 = t608;
    *(uint8_t*)0x7fff001fef32 = t609;
    *(uint8_t*)0x7fff001fef31 = t610;
    *(uint64_t*)0x7fff001fef30 = v7823;

    // 0x18127f538: mov qword ptr [rsp + 0x80], r10
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8749;

    // 0x18127f5bb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8583e59258b7e6b6;

    // 0x18127f5d3: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xca54f7636784da9b;

    // 0x18127f5d9: mov qword ptr [rsp + 0x10], rdx
    *(uint64_t*)0x7fff001feeb8 = v9134;

    // 0x18127f5ea: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xca54f7636784da9c;

    // 0x18127f5f1: mov r11d, dword ptr [r12 + 0x170]
    *(bytes<0>*)<sym> = t590;

    // 0x18127f5fd: mov qword ptr [rsp + 0x28], rcx
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v9171;

    // 0x18127f686: mov qword ptr [rsp + 0x18], rcx
    *(uint64_t*)0x7fff001feec0 = v9332;

    // 0x18127f6ce: mov qword ptr [rsp + 8], r9
    *(uint64_t*)0x7fff001feeb0 = v9419;

    // 0x18127f718: cmp r14, rcx
    *(bytes<0>*)<sym> = t611;

    // 0x18127f71f: mov qword ptr [rsp], r9
    *(uint64_t*)0x7fff001feea8 = v9523;

    // 0x18127f737: mov qword ptr [rsp + 0x78], r9
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v9542;

    // 0x18127f78f: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x541e8cd7d9f08cc2;

    // 0x18127f7c9: mov qword ptr [rsp + 0x58], r12
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xef;
    *(uint64_t*)0x7fff001fef00 = v8640;

    // 0x18127f8cb: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fef1f = 0xff;
    *(uint8_t*)0x7fff001fef1e = 0x2d;
    *(uint8_t*)0x7fff001fef1d = 0x15;
    *(uint8_t*)0x7fff001fef1c = 0xc0;
    *(uint8_t*)0x7fff001fef1b = 0x90;
    *(uint8_t*)0x7fff001fef1a = 0x59;
    *(uint8_t*)0x7fff001fef19 = 0xc8;
    *(uint64_t*)0x7fff001fef18 = v10037;

    // 0x18127f997: mov qword ptr [rsp + 0x50], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v10276;

    // 0x18127f9de: cmp r15, rcx
    *(bytes<0>*)<sym> = t612;

    // 0x18127f9f2: mov qword ptr [rsp + 0x38], rax
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v10390;

    // 0x18127fa47: mov qword ptr [rsp + 0x68], rax
    *(uint8_t*)0x7fff001fef17 = 0x52;
    *(uint8_t*)0x7fff001fef16 = 0xfd;
    *(uint8_t*)0x7fff001fef15 = 0x47;
    *(uint8_t*)0x7fff001fef14 = 0x1a;
    *(uint8_t*)0x7fff001fef13 = 0x40;
    *(uint8_t*)0x7fff001fef12 = 0x81;
    *(uint8_t*)0x7fff001fef11 = 0xa8;
    *(uint64_t*)0x7fff001fef10 = v10512;

    // 0x18127fa94: mov qword ptr [rsp + 0x20], r8
    *(uint8_t*)0x7fff001feecf = 0x54;
    *(uint8_t*)0x7fff001feece = 0x87;
    *(uint8_t*)0x7fff001feecd = 0x84;
    *(uint8_t*)0x7fff001feecc = 0x85;
    *(uint8_t*)0x7fff001feecb = 0xa2;
    *(uint8_t*)0x7fff001feeca = 0x1a;
    *(uint8_t*)0x7fff001feec9 = 0x98;
    *(uint64_t*)0x7fff001feec8 = v10613;

    // 0x18127fb24: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001feeef = t613;
    *(uint8_t*)0x7fff001feeee = t614;
    *(uint8_t*)0x7fff001feeed = t615;
    *(uint8_t*)0x7fff001feeec = t616;
    *(uint8_t*)0x7fff001feeeb = t617;
    *(uint8_t*)0x7fff001feeea = t618;
    *(uint8_t*)0x7fff001feee9 = t619;
    *(uint64_t*)0x7fff001feee8 = v10780;

    // 0x18127fb44: mov qword ptr [rsp + 0x48], r8
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v10810;

    // 0x18127fb67: mov qword ptr [rsp + 0x60], r13
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x7f;
    *(uint8_t*)0x7fff001fef0a = 0xff;
    *(uint8_t*)0x7fff001fef09 = 0xb6;
    *(uint64_t*)0x7fff001fef08 = v10847;

    // 0x18127fb84: cmp rsi, r14
    *(bytes<0>*)<sym> = t620;

    // 0x18127fb87: adc eax, edi
    *(bytes<0>*)<sym> = t621;

    // 0x18127fb8c: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127fc0c: mov qword ptr [rsp + 8], rbp
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v11084;

    // 0x18127fc1f: mov qword ptr [rsp + 0x18], r13
    *(uint8_t*)0x7fff001feec7 = t622;
    *(uint8_t*)0x7fff001feec6 = t623;
    *(uint8_t*)0x7fff001feec5 = t624;
    *(uint8_t*)0x7fff001feec4 = t625;
    *(uint8_t*)0x7fff001feec3 = t626;
    *(uint8_t*)0x7fff001feec2 = t627;
    *(uint8_t*)0x7fff001feec1 = t628;
    *(uint64_t*)0x7fff001feec0 = v11102;

    // 0x18127fc76: mov edi, eax
    *(bytes<0>*)<sym> = t629;

    // 0x18127fc78: and edi, esi
    *(bytes<0>*)<sym> = t630;

    // 0x18127fc81: lea edx, [r11 + rax]
    *(bytes<0>*)<sym> = t629;

    // 0x18127fc85: and edx, esi
    *(bytes<0>*)<sym> = t631;

    // 0x18127fc8d: mov qword ptr [rsp + 0x10], r11
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v11227;

    // 0x18127fc9d: mov r12d, r11d
    *(bytes<0>*)<sym> = t632;

    // 0x18127fca0: and r12d, esi
    *(bytes<0>*)<sym> = t633;

    // 0x18127fca5: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127fcae: add r11d, r14d
    *(bytes<0>*)<sym> = t632;

    // 0x18127fcb1: and esi, r11d
    *(bytes<0>*)<sym> = t634;

    // 0x18127fcc6: add eax, edi
    *(bytes<0>*)<sym> = t635;

    // 0x18127fccb: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127fcdf: mov qword ptr [rsp + 0x30], rsi
    *(uint8_t*)0x7fff001feedf = t636;
    *(uint8_t*)0x7fff001feede = t637;
    *(uint8_t*)0x7fff001feedd = t638;
    *(uint8_t*)0x7fff001feedc = t639;
    *(uint8_t*)0x7fff001feedb = t640;
    *(uint8_t*)0x7fff001feeda = t641;
    *(uint8_t*)0x7fff001feed9 = t642;
    *(uint64_t*)0x7fff001feed8 = v11382;

    // 0x18127fcf9: mov qword ptr [rsp], r15
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v11399;

    // 0x18127fd02: mov qword ptr [r11], r15
    *(uint8_t*)0x7fff001fef4f = 0x54;
    *(uint8_t*)0x7fff001fef4e = 0x87;
    *(uint8_t*)0x7fff001fef4d = 0x84;
    *(uint8_t*)0x7fff001fef4c = 0x85;
    *(uint8_t*)0x7fff001fef4b = 0xa2;
    *(uint8_t*)0x7fff001fef4a = 0x1a;
    *(uint8_t*)0x7fff001fef49 = 0x98;
    *(uint64_t*)0x7fff001fef48 = v11412;

    // 0x18127fd05: mov qword ptr [r11 + 0x38], rcx
    *(uint8_t*)0x7fff001fef87 = t643;
    *(uint8_t*)0x7fff001fef86 = t644;
    *(uint8_t*)0x7fff001fef85 = t645;
    *(uint8_t*)0x7fff001fef84 = t646;
    *(uint8_t*)0x7fff001fef83 = t647;
    *(uint8_t*)0x7fff001fef82 = t648;
    *(uint8_t*)0x7fff001fef81 = t649;
    *(uint64_t*)0x7fff001fef80 = v11183;

    // 0x18127fd0f: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127fda9: cmp rax, r8
    *(bytes<0>*)<sym> = v11583;

    // 0x18127fdac: adc ecx, ebx
    *(bytes<0>*)<sym> = t650;

    // 0x18127fdae: mov qword ptr [r11 + 0x78], rdx
    *(uint8_t*)0x7fff001fefc7 = t651;
    *(uint8_t*)0x7fff001fefc6 = t652;
    *(uint8_t*)0x7fff001fefc5 = t653;
    *(uint8_t*)0x7fff001fefc4 = t654;
    *(uint8_t*)0x7fff001fefc3 = t655;
    *(uint8_t*)0x7fff001fefc2 = t656;
    *(uint8_t*)0x7fff001fefc1 = t657;
    *(uint64_t*)0x7fff001fefc0 = v11539;

    // 0x18127fdf2: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001fefcf = t658;
    *(uint8_t*)0x7fff001fefce = t659;
    *(uint8_t*)0x7fff001fefcd = t660;
    *(uint8_t*)0x7fff001fefcc = t661;
    *(uint8_t*)0x7fff001fefcb = t662;
    *(uint8_t*)0x7fff001fefca = t663;
    *(uint8_t*)0x7fff001fefc9 = t664;
    *(uint64_t*)0x7fff001fefc8 = v11753;

    // 0x18127fe42: mov qword ptr [r11 + 0xa0], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v11856;

    // 0x18127fe49: mov qword ptr [r11 + 0xc8], rcx
    *(uint8_t*)0x7fff001ff017 = t665;
    *(uint8_t*)0x7fff001ff016 = t666;
    *(uint8_t*)0x7fff001ff015 = t667;
    *(uint8_t*)0x7fff001ff014 = t668;
    *(uint8_t*)0x7fff001ff013 = t669;
    *(uint8_t*)0x7fff001ff012 = t670;
    *(uint8_t*)0x7fff001ff011 = t671;
    *(uint64_t*)0x7fff001ff010 = v11795;

    // 0x18127fe5f: mov qword ptr [r11 + 0xf0], r14
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint64_t*)0x7fff001ff038 = v11900;

    // 0x18127fe8d: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001ff0e7 = 0xc4;
    *(uint8_t*)0x7fff001ff0e6 = 0x63;
    *(uint8_t*)0x7fff001ff0e5 = 0x4d;
    *(uint8_t*)0x7fff001ff0e4 = 0x81;
    *(uint8_t*)0x7fff001ff0e3 = 0xcb;
    *(uint8_t*)0x7fff001ff0e2 = 0x3c;
    *(uint8_t*)0x7fff001ff0e1 = 0xea;
    *(uint64_t*)0x7fff001ff0e0 = v11943;

    // 0x1803a8dcf: call 0x180390039
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x1;
    *(uint8_t*)0x7fff001fef43 = 0x80;
    *(uint8_t*)0x7fff001fef42 = 0x3a;
    *(uint8_t*)0x7fff001fef41 = 0x8d;
    *(uint64_t*)0x7fff001fef40 = 0x1803a8dd4;
```
