# Devirtualized pseudocode — chain bdll_1803f3c50

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f3c50` |
| seed | `0x51ef678c5946f0df` |
| insns_emulated | `3109` |
| expected_insns | `1179` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803f8d43` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2775 |
| raw mem_writes | 2778 |
| stmts after lifting | 5553 |
| constant-only writes before fold | 3455 |
| constant-only writes after fold  | 3455 |
| byte-stores coalesced | 267 |
| stmts killed by DCE | 2110 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff3d0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2805)
    t2 = (v2967 + v2247)
    t3 = (v4462 ^ v4458)
    t4 = (v4464 * v4458)
    t5 = (v4475 >> 0x3c)
    t6 = (v4484 >> 0x20)
    t7 = (v4486 >> (zext<64>(extract<7:0>(v4477)) & 0x3f))
    t8 = (v4502 ^ v4500)
    t9 = (v4506 * v4500)
   t10 = (v4517 >> 0x3c)
   t11 = (v4526 >> 0x20)
   t12 = (v4528 >> (zext<64>(extract<7:0>(v4519)) & 0x3f))
   t13 = (v4493 ^ v4471)
   t14 = (v4542 * v4458)
   t15 = (v4535 ^ v4513)
   t16 = (v4553 * v4500)
   t17 = (v4560 ^ v4549)
   t18 = (v4573 ^ v4564)
   t19 = (v4597 ^ v4595)
   t20 = (v4601 * v4595)
   t21 = (v4612 >> 0x3c)
   t22 = (v4621 >> 0x20)
   t23 = (v4623 >> (zext<64>(extract<7:0>(v4614)) & 0x3f))
   t24 = (v4630 ^ v4608)
   t25 = (v4637 * v4595)
   t26 = (v4644 ^ v4571)
   t27 = (v4666 ^ v4648)
   t28 = (v4794 | v4582)
   t29 = concat(0x0, ((v4801 == 1) ? 0x1 : 0x0))
   t30 = (v4807 ^ v4805)
   t31 = (v4809 * v4805)
   t32 = (v4820 >> 0x3c)
   t33 = (v4829 >> 0x20)
   t34 = (v4831 >> (zext<64>(extract<7:0>(v4822)) & 0x3f))
   t35 = (v4838 ^ v4816)
   t36 = (v4845 * v4805)
   t37 = (v4852 ^ v4571)
   t38 = (v4863 ^ v4856)
   t39 = concat(0x0, ((v4870 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4876)
   t41 = (v4779 * v4877)
   t42 = (v4884 + v4240)
   t43 = (v4899 - v4723)
   t44 = (v4865 | v4575)
   t45 = (v5071 * v4877)
   t46 = (v5123 + v4929)
   t47 = (v5116 | v4668)
   t48 = concat(0x0, ((v5151 == 0) ? 0x1 : 0x0))
   t49 = (v5172 << 0x8)
   t50 = (v5190 ^ v5188)
   t51 = (v5194 * v5188)
   t52 = (v5205 >> 0x3c)
   t53 = (v5214 >> 0x20)
   t54 = (v5216 >> (zext<64>(extract<7:0>(v5207)) & 0x3f))
   t55 = (v5223 ^ v5201)
   t56 = (v5230 * v5188)
   t57 = (v5243 ^ v5241)
   t58 = (v5247 * v5241)
   t59 = (v5258 >> 0x3c)
   t60 = (v5267 >> 0x20)
   t61 = (v5269 >> (zext<64>(extract<7:0>(v5260)) & 0x3f))
   t62 = (v5276 ^ v5254)
   t63 = (v5283 * v5241)
   t64 = (v5237 ^ v5290)
   t65 = (v5303 ^ v5294)
   t66 = (v5314 ^ v5312)
   t67 = (v5327 * v5312)
   t68 = (v5338 >> 0x3c)
   t69 = (v5347 >> 0x20)
   t70 = (v5349 >> (zext<64>(extract<7:0>(v5340)) & 0x3f))
   t71 = (v5356 ^ v5334)
   t72 = (v5363 * v5312)
   t73 = (v5370 ^ v5301)
   t74 = (v5392 ^ v5374)
   t75 = (v5394 | v5305)
   t76 = concat(0x0, ((v5413 == 1) ? 0x1 : 0x0))
   t77 = (v5419 ^ v5417)
   t78 = (v5421 * v5417)
   t79 = (v5432 >> 0x3c)
   t80 = (v5441 >> 0x20)
   t81 = (v5443 >> (zext<64>(extract<7:0>(v5434)) & 0x3f))
   t82 = (v5450 ^ v5428)
   t83 = (v5457 * v5417)
   t84 = (v5464 ^ v5301)
   t85 = concat(0x0, ((v5483 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5489)
   t87 = (v5508 | v5157)
   t88 = (v5510 * v5108)
   t89 = (v5559 + v4929)
   t90 = (v5735 + v2998)
   t91 = (v5925 ^ v5923)
   t92 = (v5927 * v5923)
   t93 = (v5938 >> 0x3c)
   t94 = (v5947 >> 0x20)
   t95 = (v5949 >> (zext<64>(extract<7:0>(v5940)) & 0x3f))
   t96 = (v5956 ^ v5934)
   t97 = (v5985 * v5923)
   t98 = (v5992 ^ v4571)
   t99 = (v6057 + v6003)
  t100 = (v6102 + v6094)
  t101 = (v6589 ^ v6587)
  t102 = (v6591 * v6587)
  t103 = (v6602 >> 0x3c)
  t104 = (v6611 >> 0x20)
  t105 = (v6613 >> (zext<64>(extract<7:0>(v6604)) & 0x3f))
  t106 = (v6620 ^ v6598)
  t107 = (v6627 * v6587)
  t108 = (v6634 ^ v5301)
  t109 = (v6638 + v6057)
  t110 = (v6681 + v6673)
  t111 = (v7233 * v7235)
  t112 = (v7255 - v7249)
  t113 = (v7263 - v7249)
  t114 = (v7398 ^ v3069)
  t115 = (v7424 * v7426)
  t116 = (v7428 - v7417)
  t117 = (v7440 + v7417)
  t118 = (v7452 - v7444)
  t119 = (v7454 + v7462)
  t120 = (v7426 - v7444)
  t121 = (v7706 * v7708)
  t122 = (v7710 - v7704)
  t123 = (v7737 - v7704)
  t124 = (v7739 - v7733)
  t125 = (v7708 - v7704)
  t126 = (v7755 - v7733)
  t127 = (v7733 + v7704)
  t128 = (v7915 * v7917)
  t129 = (v7937 - v7931)
  t130 = (v7953 - v7931)
  t131 = (v8081 - v8073)
  t132 = (v8129 + v8127)
  t133 = (v8202 - v7417)
  t134 = (v8221 + v7417)
  t135 = (v8295 - v8293)
  t136 = (v8297 + v8305)
  t137 = concat(0x0, (((v5151 == 0) ? 0x1 : 0x0) | 0x1))
  t138 = (v8531 + v8523)
  t139 = (v10505 ^ v9244)
  t140 = (v10522 - v10513)
  t141 = (v10559 + v10540)
  t142 = (v11585 ^ v11581)
  t143 = (v11587 * v11581)
  t144 = (v11598 >> 0x3c)
  t145 = (v11607 >> 0x20)
  t146 = (v11609 >> (zext<64>(extract<7:0>(v11600)) & 0x3f))
  t147 = (v11616 ^ v11594)
  t148 = (v11633 * v11581)
  t149 = (v11646 ^ v11644)
  t150 = (v11648 * v11644)
  t151 = (v11659 >> 0x3c)
  t152 = (v11668 >> 0x20)
  t153 = (v11670 >> (zext<64>(extract<7:0>(v11661)) & 0x3f))
  t154 = (v11677 ^ v11655)
  t155 = (v11684 * v11644)
  t156 = (v11640 ^ v11691)
  t157 = (v11785 ^ v11778)
  t158 = concat(0x0, ((v11792 == 1) ? 0x1 : 0x0))
  t159 = (v11813 ^ v11811)
  t160 = (v11815 * v11811)
  t161 = (v11826 >> 0x3c)
  t162 = (v11835 >> 0x20)
  t163 = (v11837 >> (zext<64>(extract<7:0>(v11828)) & 0x3f))
  t164 = (v11844 ^ v11822)
  t165 = (v11866 * v11811)
  t166 = (v11873 ^ v11691)
  t167 = (v11884 ^ v11877)
  t168 = concat(extract<63:8>(v11877), ((v11891 == 1) ? 0x1 : 0x0))
  t169 = (v11912 ^ v11910)
  t170 = (v11916 * v11910)
  t171 = (v11927 >> 0x3c)
  t172 = (v11936 >> 0x20)
  t173 = (v11938 >> (zext<64>(extract<7:0>(v11929)) & 0x3f))
  t174 = (v11945 ^ v11923)
  t175 = (v11984 * v11910)
  t176 = (v11991 ^ v11691)
  t177 = (v12002 ^ v11995)
  t178 = concat(extract<63:8>(v11995), ((v12009 == 1) ? 0x1 : 0x0))
  t179 = (v12030 ^ v12028)
  t180 = (v12032 * v12028)
  t181 = (v12043 >> 0x3c)
  t182 = (v12052 >> 0x20)
  t183 = (v12054 >> (zext<64>(extract<7:0>(v12045)) & 0x3f))
  t184 = (v12061 ^ v12039)
  t185 = (v12068 * v12028)
  t186 = (v12075 ^ v11691)
  t187 = (v12115 + v12107)
  t188 = zext<?>(v12125)
  t189 = concat(extract<63:8>(v12126), (((v11891 == 1) ? 0x1 : 0x0) & ((v11792 == 1) ? 0x1 : 0x0)))
  t190 = concat(extract<63:8>(v12126), ((((v11891 == 1) ? 0x1 : 0x0) & ((v11792 == 1) ? 0x1 : 0x0)) & ((v12009 == 1) ? 0x1 : 0x0)))
  t191 = zext<?>(v12185)
  t192 = (v12868 * v12870)
  t193 = (v12878 * v12876)
  t194 = (v12886 + v12882)
  t195 = (v13058 * v12880)
  t196 = (v13150 * v13152)
  t197 = (v13169 * v13152)
  t198 = (v13189 + v13203)
  t199 = (v13225 + v13203)
  t200 = (v13245 + v13237)
  t201 = (v13264 - v13266)
  t202 = (v13268 + v13257)
  t203 = (v13284 + v13276)
  t204 = (v13296 ^ v13294)
  t205 = (v13298 * v13294)
  t206 = (v13309 >> 0x3c)
  t207 = (v13318 >> 0x20)
  t208 = (v13320 >> (zext<64>(extract<7:0>(v13311)) & 0x3f))
  t209 = (v13336 ^ v13334)
  t210 = (v13338 * v13334)
  t211 = (v13349 >> 0x3c)
  t212 = (v13358 >> 0x20)
  t213 = (v13360 >> (zext<64>(extract<7:0>(v13351)) & 0x3f))
  t214 = (v13327 ^ v13305)
  t215 = (v13374 * v13294)
  t216 = (v13367 ^ v13345)
  t217 = (v13385 * v13334)
  t218 = (v13381 ^ v13392)
  t219 = (v13403 ^ v13396)
  t220 = (v13414 ^ v13412)
  t221 = (v13416 * v13412)
  t222 = (v13427 >> 0x3c)
  t223 = (v13436 >> 0x20)
  t224 = (v13438 >> (zext<64>(extract<7:0>(v13429)) & 0x3f))
  t225 = (v13445 ^ v13423)
  t226 = (v13452 * v13412)
  t227 = (v13459 ^ v13392)
  t228 = (v13470 ^ v13463)
  t229 = (v13472 | v13405)
  t230 = concat(0x0, ((v13495 == 1) ? 0x1 : 0x0))
  t231 = (v13501 ^ v13499)
  t232 = (v13503 * v13499)
  t233 = (v13514 >> 0x3c)
  t234 = (v13523 >> 0x20)
  t235 = (v13525 >> (zext<64>(extract<7:0>(v13516)) & 0x3f))
  t236 = (v13532 ^ v13510)
  t237 = (v13539 * v13499)
  t238 = (v13546 ^ v13392)
  t239 = concat(0x0, ((v13572 == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v13576)
  t241 = (v13577 * v13286)
  t242 = (v13584 + v13266)
  t243 = (v13203 + v13588)
  t244 = (v13714 * v13710)
  t245 = (v13680 ^ v9244)
  t246 = (v13720 + v13716)
  t247 = (v13702 + v13739)
  t248 = (v13757 + v13739)
  t249 = (v13783 + v13775)
  t250 = (v13793 * v13712)
  t251 = (v13799 * v13712)
  t252 = (v13930 * v13932)
  t253 = (v13990 * v13932)
  t254 = (v13976 + v13996)
  t255 = (v13986 + v13996)
  t256 = (v14034 + v14026)
  t257 = (v13932 * v13944)
  t258 = concat(0x0, ((v12009 == 1) ? 0x1 : 0x0))
  t259 = concat(0x0, (((v12009 == 1) ? 0x1 : 0x0) & ((v11792 == 1) ? 0x1 : 0x0)))
  t260 = concat(0x0, ((((v12009 == 1) ? 0x1 : 0x0) & ((v11792 == 1) ? 0x1 : 0x0)) & ((v11891 == 1) ? 0x1 : 0x0)))
  t261 = zext<?>(v14443)
  t262 = (v14638 * v14640)
  t263 = (v14798 | v11787)
  t264 = (v14800 | v12004)
  t265 = concat(0x7fff001fee, ((v14825 == 0) ? 0x1 : 0x0))
  t266 = concat(0x7fff001fee, (((v14825 == 0) ? 0x1 : 0x0) | 0x1))
  t267 = concat(0x7fff001fee, ((((v14825 == 0) ? 0x1 : 0x0) | 0x1) & 0xa7))
  t268 = zext<?>(v15018)
  t269 = (v15021 * v14782)
  t270 = extract<127:64>((zext<?>(v15021) * 0x8be0357cdfb6e34a))
  t271 = (v15032 + v9033)
  t272 = ((v15037 + v9052) + zext<?>(v15046))
  t273 = (v15113 + v15111)
  t274 = (v15147 + v15139)
  t275 = zext<?>(v15531)
  t276 = zext<?>(v15892)
  t277 = zext<?>(v15953)
  t278 = zext<?>(v16014)
  t279 = zext<?>(v16045)
  t280 = zext<?>(v16166)
  t281 = (v18371 - v18398)
  t282 = (v18375 - v18398)
  t283 = -(v18450)
  t284 = (v18405 - v18450)
  t285 = (v18450 + v18398)
  t286 = (v18469 - v18398)
  t287 = (v18485 + v18501)
  t288 = (v18477 - v18501)
  t289 = (v18521 + v18505)
  t290 = (v18563 - v18637)
  t291 = (v18645 - v18625)
  t292 = (v18692 - v18434)
  t293 = (v18708 + v18434)
  t294 = (v18712 + v18398)
  t295 = extract<63:56>(v2059)
  t296 = extract<55:48>(v2059)
  t297 = extract<47:40>(v2059)
  t298 = extract<39:32>(v2059)
  t299 = extract<31:24>(v2059)
  t300 = extract<23:16>(v2059)
  t301 = extract<15:8>(v2059)
  t302 = extract<63:56>(v2050)
  t303 = extract<55:48>(v2050)
  t304 = extract<47:40>(v2050)
  t305 = extract<39:32>(v2050)
  t306 = extract<31:24>(v2050)
  t307 = extract<23:16>(v2050)
  t308 = extract<15:8>(v2050)
  t309 = extract<63:56>(v2056)
  t310 = extract<55:48>(v2056)
  t311 = extract<47:40>(v2056)
  t312 = extract<39:32>(v2056)
  t313 = extract<31:24>(v2056)
  t314 = extract<23:16>(v2056)
  t315 = extract<15:8>(v2056)
  t316 = extract<63:56>(v2048)
  t317 = extract<55:48>(v2048)
  t318 = extract<47:40>(v2048)
  t319 = extract<39:32>(v2048)
  t320 = extract<31:24>(v2048)
  t321 = extract<23:16>(v2048)
  t322 = extract<15:8>(v2048)
  t323 = extract<63:56>(v2049)
  t324 = extract<55:48>(v2049)
  t325 = extract<47:40>(v2049)
  t326 = extract<39:32>(v2049)
  t327 = extract<31:24>(v2049)
  t328 = extract<23:16>(v2049)
  t329 = extract<15:8>(v2049)
  t330 = extract<63:56>(v2055)
  t331 = extract<55:48>(v2055)
  t332 = extract<47:40>(v2055)
  t333 = extract<39:32>(v2055)
  t334 = extract<31:24>(v2055)
  t335 = extract<23:16>(v2055)
  t336 = extract<15:8>(v2055)
  t337 = extract<63:56>(v2054)
  t338 = extract<55:48>(v2054)
  t339 = extract<47:40>(v2054)
  t340 = extract<39:32>(v2054)
  t341 = extract<31:24>(v2054)
  t342 = extract<23:16>(v2054)
  t343 = extract<15:8>(v2054)
  t344 = extract<63:56>(v2051)
  t345 = extract<55:48>(v2051)
  t346 = extract<47:40>(v2051)
  t347 = extract<39:32>(v2051)
  t348 = extract<31:24>(v2051)
  t349 = extract<23:16>(v2051)
  t350 = extract<15:8>(v2051)
  t351 = extract<63:56>(v2247)
  t352 = extract<55:48>(v2247)
  t353 = extract<47:40>(v2247)
  t354 = extract<39:32>(v2247)
  t355 = extract<31:24>(v2247)
  t356 = extract<23:16>(v2247)
  t357 = extract<15:8>(v2247)
  t358 = extract<63:56>(v2058)
  t359 = extract<55:48>(v2058)
  t360 = extract<47:40>(v2058)
  t361 = extract<39:32>(v2058)
  t362 = extract<31:24>(v2058)
  t363 = extract<23:16>(v2058)
  t364 = extract<15:8>(v2058)
  t365 = extract<63:56>(v2053)
  t366 = extract<55:48>(v2053)
  t367 = extract<47:40>(v2053)
  t368 = extract<39:32>(v2053)
  t369 = extract<31:24>(v2053)
  t370 = extract<23:16>(v2053)
  t371 = extract<15:8>(v2053)
  t372 = extract<63:56>(v2057)
  t373 = extract<55:48>(v2057)
  t374 = extract<47:40>(v2057)
  t375 = extract<39:32>(v2057)
  t376 = extract<31:24>(v2057)
  t377 = extract<23:16>(v2057)
  t378 = extract<15:8>(v2057)
  t379 = extract<31:0>(v2059)
  t380 = extract<63:56>(v2806)
  t381 = extract<55:48>(v2806)
  t382 = extract<47:40>(v2806)
  t383 = extract<39:32>(v2806)
  t384 = extract<63:56>(v2819)
  t385 = extract<55:48>(v2819)
  t386 = extract<47:40>(v2819)
  t387 = extract<39:32>(v2819)
  t388 = extract<31:24>(v2819)
  t389 = extract<23:16>(v2819)
  t390 = extract<15:8>(v2819)
  t391 = extract<63:56>(v2998)
  t392 = extract<55:48>(v2998)
  t393 = extract<47:40>(v2998)
  t394 = extract<39:32>(v2998)
  t395 = extract<31:24>(v2998)
  t396 = extract<23:16>(v2998)
  t397 = extract<15:8>(v2998)
  t398 = extract<63:56>(v3017)
  t399 = extract<55:48>(v3017)
  t400 = extract<47:40>(v3017)
  t401 = extract<39:32>(v3017)
  t402 = extract<31:24>(v3017)
  t403 = extract<23:16>(v3017)
  t404 = extract<15:8>(v3017)
  t405 = extract<63:56>(v3030)
  t406 = extract<55:48>(v3030)
  t407 = extract<47:40>(v3030)
  t408 = extract<39:32>(v3030)
  t409 = extract<31:24>(v3030)
  t410 = extract<23:16>(v3030)
  t411 = extract<15:8>(v3030)
  t412 = extract<63:56>(v3043)
  t413 = extract<55:48>(v3043)
  t414 = extract<47:40>(v3043)
  t415 = extract<39:32>(v3043)
  t416 = extract<31:24>(v3043)
  t417 = extract<23:16>(v3043)
  t418 = extract<15:8>(v3043)
  t419 = extract<63:56>(v3069)
  t420 = extract<55:48>(v3069)
  t421 = extract<47:40>(v3069)
  t422 = extract<39:32>(v3069)
  t423 = extract<31:24>(v3069)
  t424 = extract<23:16>(v3069)
  t425 = extract<15:8>(v3069)
  t426 = extract<63:56>(v3082)
  t427 = extract<55:48>(v3082)
  t428 = extract<47:40>(v3082)
  t429 = extract<39:32>(v3082)
  t430 = extract<31:24>(v3082)
  t431 = extract<23:16>(v3082)
  t432 = extract<15:8>(v3082)
  t433 = extract<63:56>(v3108)
  t434 = extract<55:48>(v3108)
  t435 = extract<47:40>(v3108)
  t436 = extract<39:32>(v3108)
  t437 = extract<31:24>(v3108)
  t438 = extract<23:16>(v3108)
  t439 = extract<15:8>(v3108)
  t440 = extract<63:56>(v4575)
  t441 = extract<55:48>(v4575)
  t442 = extract<47:40>(v4575)
  t443 = extract<39:32>(v4575)
  t444 = extract<31:24>(v4575)
  t445 = extract<23:16>(v4575)
  t446 = extract<15:8>(v4575)
  t447 = extract<63:56>(v4571)
  t448 = extract<55:48>(v4571)
  t449 = extract<47:40>(v4571)
  t450 = extract<39:32>(v4571)
  t451 = extract<31:24>(v4571)
  t452 = extract<23:16>(v4571)
  t453 = extract<15:8>(v4571)
  t454 = (extract<31:0>(v4874) & extract<31:0>(v4803))
  t455 = extract<63:56>(v4877)
  t456 = extract<55:48>(v4877)
  t457 = extract<47:40>(v4877)
  t458 = extract<39:32>(v4877)
  t459 = extract<31:24>(v4876)
  t460 = extract<23:16>(v4876)
  t461 = extract<15:8>(v4876)
  t462 = extract<63:56>(v5245)
  t463 = extract<55:48>(v5245)
  t464 = extract<47:40>(v5245)
  t465 = extract<39:32>(v5245)
  t466 = extract<31:24>(v5245)
  t467 = extract<23:16>(v5245)
  t468 = extract<15:8>(v5245)
  t469 = extract<63:56>(v5301)
  t470 = extract<55:48>(v5301)
  t471 = extract<47:40>(v5301)
  t472 = extract<39:32>(v5301)
  t473 = extract<31:24>(v5301)
  t474 = extract<23:16>(v5301)
  t475 = extract<15:8>(v5301)
  t476 = (v5468 - v5475)
  t477 = (extract<31:0>(v5487) & extract<31:0>(v5415))
  t478 = extract<63:56>(v5490)
  t479 = extract<55:48>(v5490)
  t480 = extract<47:40>(v5490)
  t481 = extract<39:32>(v5490)
  t482 = extract<31:24>(v5489)
  t483 = extract<23:16>(v5489)
  t484 = extract<15:8>(v5489)
  t485 = extract<63:56>(v5737)
  t486 = extract<55:48>(v5737)
  t487 = extract<47:40>(v5737)
  t488 = extract<39:32>(v5737)
  t489 = extract<31:24>(v5737)
  t490 = extract<23:16>(v5737)
  t491 = extract<15:8>(v5737)
  t492 = extract<63:56>(v5996)
  t493 = extract<55:48>(v5996)
  t494 = extract<47:40>(v5996)
  t495 = extract<39:32>(v5996)
  t496 = extract<31:24>(v5996)
  t497 = extract<23:16>(v5996)
  t498 = extract<15:8>(v5996)
  t499 = extract<63:56>(v6402)
  t500 = extract<55:48>(v6402)
  t501 = extract<47:40>(v6402)
  t502 = extract<39:32>(v6402)
  t503 = extract<31:24>(v6402)
  t504 = extract<23:16>(v6402)
  t505 = extract<15:8>(v6402)
  t506 = extract<63:56>(v7366)
  t507 = extract<55:48>(v7366)
  t508 = extract<47:40>(v7366)
  t509 = extract<39:32>(v7366)
  t510 = extract<31:24>(v7366)
  t511 = extract<23:16>(v7366)
  t512 = extract<15:8>(v7366)
  t513 = extract<63:56>(v8339)
  t514 = extract<55:48>(v8339)
  t515 = extract<47:40>(v8339)
  t516 = extract<39:32>(v8339)
  t517 = extract<31:24>(v8339)
  t518 = extract<23:16>(v8339)
  t519 = extract<15:8>(v8339)
  t520 = extract<63:56>(v7538)
  t521 = extract<55:48>(v7538)
  t522 = extract<47:40>(v7538)
  t523 = extract<39:32>(v7538)
  t524 = extract<31:24>(v7538)
  t525 = extract<23:16>(v7538)
  t526 = extract<15:8>(v7538)
  t527 = extract<63:56>(v7850)
  t528 = extract<55:48>(v7850)
  t529 = extract<47:40>(v7850)
  t530 = extract<39:32>(v7850)
  t531 = extract<31:24>(v7850)
  t532 = extract<23:16>(v7850)
  t533 = extract<15:8>(v7850)
  t534 = extract<63:56>(v8033)
  t535 = extract<55:48>(v8033)
  t536 = extract<47:40>(v8033)
  t537 = extract<39:32>(v8033)
  t538 = extract<31:24>(v8033)
  t539 = extract<23:16>(v8033)
  t540 = extract<15:8>(v8033)
  t541 = extract<63:56>(v8225)
  t542 = extract<55:48>(v8225)
  t543 = extract<47:40>(v8225)
  t544 = extract<39:32>(v8225)
  t545 = extract<31:24>(v8225)
  t546 = extract<23:16>(v8225)
  t547 = extract<15:8>(v8225)
  t548 = extract<63:56>(v8488)
  t549 = extract<55:48>(v8488)
  t550 = extract<47:40>(v8488)
  t551 = extract<39:32>(v8488)
  t552 = extract<31:24>(v8488)
  t553 = extract<23:16>(v8488)
  t554 = extract<15:8>(v8488)
  t555 = extract<63:56>(v8724)
  t556 = extract<55:48>(v8724)
  t557 = extract<47:40>(v8724)
  t558 = extract<39:32>(v8724)
  t559 = extract<31:24>(v8724)
  t560 = extract<23:16>(v8724)
  t561 = extract<15:8>(v8724)
  t562 = extract<63:56>(v9114)
  t563 = extract<55:48>(v9114)
  t564 = extract<47:40>(v9114)
  t565 = extract<39:32>(v9114)
  t566 = extract<31:24>(v9114)
  t567 = extract<23:16>(v9114)
  t568 = extract<15:8>(v9114)
  t569 = extract<63:56>(v9127)
  t570 = extract<55:48>(v9127)
  t571 = extract<47:40>(v9127)
  t572 = extract<39:32>(v9127)
  t573 = extract<31:24>(v9127)
  t574 = extract<23:16>(v9127)
  t575 = extract<15:8>(v9127)
  t576 = extract<63:56>(v9153)
  t577 = extract<55:48>(v9153)
  t578 = extract<47:40>(v9153)
  t579 = extract<39:32>(v9153)
  t580 = extract<31:24>(v9153)
  t581 = extract<23:16>(v9153)
  t582 = extract<15:8>(v9153)
  t583 = extract<63:56>(v9166)
  t584 = extract<55:48>(v9166)
  t585 = extract<47:40>(v9166)
  t586 = extract<39:32>(v9166)
  t587 = extract<31:24>(v9166)
  t588 = extract<23:16>(v9166)
  t589 = extract<15:8>(v9166)
  t590 = extract<63:56>(v9179)
  t591 = extract<55:48>(v9179)
  t592 = extract<47:40>(v9179)
  t593 = extract<39:32>(v9179)
  t594 = extract<31:24>(v9179)
  t595 = extract<23:16>(v9179)
  t596 = extract<15:8>(v9179)
  t597 = extract<63:56>(v9192)
  t598 = extract<55:48>(v9192)
  t599 = extract<47:40>(v9192)
  t600 = extract<39:32>(v9192)
  t601 = extract<31:24>(v9192)
  t602 = extract<23:16>(v9192)
  t603 = extract<15:8>(v9192)
  t604 = extract<63:56>(v9205)
  t605 = extract<55:48>(v9205)
  t606 = extract<47:40>(v9205)
  t607 = extract<39:32>(v9205)
  t608 = extract<31:24>(v9205)
  t609 = extract<23:16>(v9205)
  t610 = extract<15:8>(v9205)
  t611 = extract<63:56>(v9218)
  t612 = extract<55:48>(v9218)
  t613 = extract<47:40>(v9218)
  t614 = extract<39:32>(v9218)
  t615 = extract<31:24>(v9218)
  t616 = extract<23:16>(v9218)
  t617 = extract<15:8>(v9218)
  t618 = extract<63:56>(v9244)
  t619 = extract<55:48>(v9244)
  t620 = extract<47:40>(v9244)
  t621 = extract<39:32>(v9244)
  t622 = extract<31:24>(v9244)
  t623 = extract<23:16>(v9244)
  t624 = extract<15:8>(v9244)
  t625 = extract<63:56>(v9257)
  t626 = extract<55:48>(v9257)
  t627 = extract<47:40>(v9257)
  t628 = extract<39:32>(v9257)
  t629 = extract<31:24>(v9257)
  t630 = extract<23:16>(v9257)
  t631 = extract<15:8>(v9257)
  t632 = extract<63:56>(v9309)
  t633 = extract<55:48>(v9309)
  t634 = extract<47:40>(v9309)
  t635 = extract<39:32>(v9309)
  t636 = extract<31:24>(v9309)
  t637 = extract<23:16>(v9309)
  t638 = extract<15:8>(v9309)
  t639 = extract<63:56>(v10513)
  t640 = extract<55:48>(v10513)
  t641 = extract<47:40>(v10513)
  t642 = extract<39:32>(v10513)
  t643 = extract<31:24>(v10513)
  t644 = extract<23:16>(v10513)
  t645 = extract<15:8>(v10513)
  t646 = extract<63:56>(v10915)
  t647 = extract<55:48>(v10915)
  t648 = extract<47:40>(v10915)
  t649 = extract<39:32>(v10915)
  t650 = extract<31:24>(v10915)
  t651 = extract<23:16>(v10915)
  t652 = extract<15:8>(v10915)
  t653 = extract<63:56>(v11787)
  t654 = extract<55:48>(v11787)
  t655 = extract<47:40>(v11787)
  t656 = extract<39:32>(v11787)
  t657 = extract<31:24>(v11787)
  t658 = extract<23:16>(v11787)
  t659 = extract<15:8>(v11787)
  t660 = ((v11792 == 1) ? 0x1 : 0x0)
  t661 = extract<63:56>(v11886)
  t662 = extract<55:48>(v11886)
  t663 = extract<47:40>(v11886)
  t664 = extract<39:32>(v11886)
  t665 = extract<31:24>(v11886)
  t666 = extract<23:16>(v11886)
  t667 = extract<15:8>(v11886)
  t668 = ((v11891 == 1) ? 0x1 : 0x0)
  t669 = extract<63:56>(v11971)
  t670 = extract<55:48>(v11971)
  t671 = extract<47:40>(v11971)
  t672 = extract<39:32>(v11971)
  t673 = extract<31:24>(v11971)
  t674 = extract<23:16>(v11971)
  t675 = extract<15:8>(v11971)
  t676 = extract<63:56>(v12004)
  t677 = extract<55:48>(v12004)
  t678 = extract<47:40>(v12004)
  t679 = extract<39:32>(v12004)
  t680 = extract<31:24>(v12004)
  t681 = extract<23:16>(v12004)
  t682 = extract<15:8>(v12004)
  t683 = ((v12009 == 1) ? 0x1 : 0x0)
  t684 = extract<63:56>(v12079)
  t685 = extract<55:48>(v12079)
  t686 = extract<47:40>(v12079)
  t687 = extract<39:32>(v12079)
  t688 = extract<31:24>(v12079)
  t689 = extract<23:16>(v12079)
  t690 = extract<15:8>(v12079)
  t691 = extract<31:0>(v11904)
  t692 = ((((v11891 == 1) ? 0x1 : 0x0) & ((v11792 == 1) ? 0x1 : 0x0)) & ((v12009 == 1) ? 0x1 : 0x0))
  t693 = zext<?>(v12184)
  t694 = extract<31:24>(v12469)
  t695 = extract<23:16>(v12469)
  t696 = extract<15:8>(v12469)
  t697 = extract<31:0>(v12469)
  t698 = extract<63:56>(v13131)
  t699 = extract<55:48>(v13131)
  t700 = extract<47:40>(v13131)
  t701 = extract<39:32>(v13131)
  t702 = extract<31:24>(v13131)
  t703 = extract<23:16>(v13131)
  t704 = extract<15:8>(v13131)
  t705 = extract<63:56>(v13154)
  t706 = extract<55:48>(v13154)
  t707 = extract<47:40>(v13154)
  t708 = extract<39:32>(v13154)
  t709 = extract<31:24>(v13154)
  t710 = extract<23:16>(v13154)
  t711 = extract<15:8>(v13154)
  t712 = (v13550 - v13557)
  t713 = (extract<31:0>(v13574) & extract<31:0>(v13497))
  t714 = extract<63:56>(v13650)
  t715 = extract<55:48>(v13650)
  t716 = extract<47:40>(v13650)
  t717 = extract<39:32>(v13650)
  t718 = extract<31:24>(v13650)
  t719 = extract<23:16>(v13650)
  t720 = extract<15:8>(v13650)
  t721 = ((((v12009 == 1) ? 0x1 : 0x0) & ((v11792 == 1) ? 0x1 : 0x0)) & ((v11891 == 1) ? 0x1 : 0x0))
  t722 = zext<?>(v14442)
  t723 = extract<63:56>(v14855)
  t724 = extract<55:48>(v14855)
  t725 = extract<47:40>(v14855)
  t726 = extract<39:32>(v14855)
  t727 = extract<31:24>(v14855)
  t728 = extract<23:16>(v14855)
  t729 = extract<15:8>(v14855)
  t730 = extract<63:56>(v14868)
  t731 = extract<55:48>(v14868)
  t732 = extract<47:40>(v14868)
  t733 = extract<39:32>(v14868)
  t734 = extract<31:24>(v14868)
  t735 = extract<23:16>(v14868)
  t736 = extract<15:8>(v14868)
  t737 = extract<63:56>(v13868)
  t738 = extract<55:48>(v13868)
  t739 = extract<47:40>(v13868)
  t740 = extract<39:32>(v13868)
  t741 = extract<31:24>(v13868)
  t742 = extract<23:16>(v13868)
  t743 = extract<15:8>(v13868)
  t744 = extract<63:56>(v14100)
  t745 = extract<55:48>(v14100)
  t746 = extract<47:40>(v14100)
  t747 = extract<39:32>(v14100)
  t748 = extract<31:24>(v14100)
  t749 = extract<23:16>(v14100)
  t750 = extract<15:8>(v14100)
  t751 = ((((v14825 == 0) ? 0x1 : 0x0) | 0x1) & 0xa7)
  t752 = zext<?>(v15017)
  t753 = extract<63:56>(v15052)
  t754 = extract<55:48>(v15052)
  t755 = extract<47:40>(v15052)
  t756 = extract<39:32>(v15052)
  t757 = extract<31:24>(v15052)
  t758 = extract<23:16>(v15052)
  t759 = extract<15:8>(v15052)
  t760 = extract<63:56>(v15044)
  t761 = extract<55:48>(v15044)
  t762 = extract<47:40>(v15044)
  t763 = extract<39:32>(v15044)
  t764 = extract<31:24>(v15044)
  t765 = extract<23:16>(v15044)
  t766 = extract<15:8>(v15044)
  t767 = concat(v15072, v15073, v15074, v15075, v15076, v15077, v15078, v15079, v15083, v15084, v15085, v15086, v15087, v15088, v15089, v15090)
  t768 = concat(v14904, v14905, v14906, v14907, v14908, v14909, v14910, v14911, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t769 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t770 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v14882, v14883, v14884, v14885, v14886, v14887, v14888, v14889)
  t771 = concat(v14871, v14872, v14873, v14874, v14875, v14876, v14877, v14878, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t772 = concat(v14858, v14859, v14860, v14861, v14862, v14863, v14864, v14865, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t773 = extract<63:56>(v15471)
  t774 = extract<55:48>(v15471)
  t775 = extract<47:40>(v15471)
  t776 = extract<39:32>(v15471)
  t777 = extract<31:24>(v15471)
  t778 = extract<23:16>(v15471)
  t779 = extract<15:8>(v15471)
  t780 = extract<63:56>(v18525)
  t781 = extract<55:48>(v18525)
  t782 = extract<47:40>(v18525)
  t783 = extract<39:32>(v18525)
  t784 = extract<31:24>(v18525)
  t785 = extract<23:16>(v18525)
  t786 = extract<15:8>(v18525)
  t787 = extract<63:56>(v18673)
  t788 = extract<55:48>(v18673)
  t789 = extract<47:40>(v18673)
  t790 = extract<39:32>(v18673)
  t791 = extract<31:24>(v18673)
  t792 = extract<23:16>(v18673)
  t793 = extract<15:8>(v18673)
  t794 = extract<63:56>(v18720)
  t795 = extract<55:48>(v18720)
  t796 = extract<47:40>(v18720)
  t797 = extract<39:32>(v18720)
  t798 = extract<31:24>(v18720)
  t799 = extract<23:16>(v18720)
  t800 = extract<15:8>(v18720)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18006f541: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18132cff3: mov rbp, rsp
    rbp = v2770;

    // 0x18132cffd: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18132d008: mov eax, dword ptr [r12 + 8]
    rax = t1;

    // 0x18132d011: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18132d01a: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x18132d022: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x18132d068: mov rdx, rsi
    rdx = v2891;

    // 0x18132d07b: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x18132d08e: mov r14, r9
    r14 = v2832;

    // 0x18132d095: add rcx, rdi
    rcx = v2936;

    // 0x18132d0a5: mov rbx, r8
    rbx = v2834;

    // 0x18132d0b3: add rdx, qword ptr [r12 + 0xf0]
    rdx = t2;

    // 0x18132d0c2: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x18132d0ce: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x18132d0dd: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x18132d0fb: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x18132d10a: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x18132d119: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18132d125: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x18132d14c: mov r8, r11
    r8 = v3123;

    // 0x18132d14f: xor r8, rdi
    r8 = v3125;

    // 0x18132d156: mov rcx, r8
    rcx = v3136;

    // 0x18132d15d: mov rdx, r8
    rdx = v3136;

    // 0x18132d164: shr rdx, cl
    rdx = v3151;

    // 0x18132d178: mov r9, r11
    r9 = v3123;

    // 0x18132d17b: xor r9, r8
    r9 = v3176;

    // 0x18132d182: mov rcx, r9
    rcx = v3187;

    // 0x18132d189: mov rdi, r9
    rdi = v3187;

    // 0x18132d1a7: mov r9, r11
    r9 = v3123;

    // 0x18132d1aa: xor r9, r8
    r9 = v3234;

    // 0x18132d1b1: mov rcx, r9
    rcx = v3245;

    // 0x18132d1b8: mov r10, r9
    r10 = v3245;

    // 0x18132d1f3: mov r9, r11
    r9 = v3123;

    // 0x18132d1f6: xor r9, r8
    r9 = v3317;

    // 0x18132d1fd: mov rcx, r9
    rcx = v3328;

    // 0x18132d204: mov r10, r9
    r10 = v3328;

    // 0x18132d254: mov rdi, r11
    rdi = v3123;

    // 0x18132d257: mov rax, r11
    rax = v3123;

    // 0x18132d25e: mov rdx, r11
    rdx = v3123;

    // 0x18132d27b: mov r13, r11
    r13 = v3123;

    // 0x18132d2cd: mov r12, rax
    r12 = v3428;

    // 0x18132d2ee: mov rsi, r13
    rsi = v3478;

    // 0x18132d313: imul r10, rax
    r10 = v3407;

    // 0x18132d326: add rcx, r8
    rcx = v3764;

    // 0x18132d34a: mov rax, rcx
    rax = v3786;

    // 0x18132d34d: mov r11, rcx
    r11 = v3786;

    // 0x18132d36e: mov r10, r9
    r10 = v3853;

    // 0x18132d378: mov r10, r11
    r10 = v3803;

    // 0x18132d3c2: mov r11, r13
    r11 = v3478;

    // 0x18132d3c5: xor r11, r9
    r11 = v3953;

    // 0x18132d3cc: mov rcx, r11
    rcx = v3964;

    // 0x18132d3d3: mov r10, r11
    r10 = v3964;

    // 0x18132d3f5: mov r11, r13
    r11 = v3478;

    // 0x18132d3f8: xor r11, r9
    r11 = v4022;

    // 0x18132d3ff: mov rcx, r11
    rcx = v4033;

    // 0x18132d406: mov r8, r11
    r8 = v4033;

    // 0x18132d431: mov r14, r13
    r14 = v3478;

    // 0x18132d434: xor r14, r11
    r14 = v4089;

    // 0x18132d43b: mov rcx, r14
    rcx = v4100;

    // 0x18132d442: mov r10, r14
    r10 = v4100;

    // 0x18132d460: mov r14, r13
    r14 = v3478;

    // 0x18132d463: xor r14, r11
    r14 = v4147;

    // 0x18132d46a: mov rcx, r14
    rcx = v4158;

    // 0x18132d471: mov r15, r14
    r15 = v4158;

    // 0x18132d4ac: mov rsi, r8
    rsi = v4232;

    // 0x18132d541: mov r13, qword ptr [rbp - 0x38]
    r13 = v2806;

    // 0x18132d545: mov r9, r13
    r9 = v4460;

    // 0x18132d548: xor r9, rdi
    r9 = t3;

    // 0x18132d54b: imul r9, rdi
    r9 = t4;

    // 0x18132d54f: mov rcx, r9
    rcx = v4471;

    // 0x18132d552: shr rcx, 0x3c
    rcx = t5;

    // 0x18132d556: mov rdx, r9
    rdx = v4471;

    // 0x18132d559: shr rdx, 0x20
    rdx = t6;

    // 0x18132d55d: shr rdx, cl
    rdx = t7;

    // 0x18132d56a: mov r12, r13
    r12 = v4460;

    // 0x18132d56d: mov rax, r13
    rax = v4460;

    // 0x18132d570: xor r12, r10
    r12 = t8;

    // 0x18132d573: imul r12, r10
    r12 = t9;

    // 0x18132d577: mov rcx, r12
    rcx = v4513;

    // 0x18132d57a: shr rcx, 0x3c
    rcx = t10;

    // 0x18132d57e: mov r13, r12
    r13 = v4513;

    // 0x18132d581: shr r13, 0x20
    r13 = t11;

    // 0x18132d585: shr r13, cl
    r13 = t12;

    // 0x18132d588: xor rdx, r9
    rdx = t13;

    // 0x18132d58b: imul rdx, rdi
    rdx = t14;

    // 0x18132d58f: xor r13, r12
    r13 = t15;

    // 0x18132d592: imul r13, r10
    r13 = t16;

    // 0x18132d596: xor r13, rdx
    r13 = t17;

    // 0x18132d599: mov rdi, rdx
    rdi = v4549;

    // 0x18132d5a6: xor rcx, r13
    rcx = t18;

    // 0x18132d5a9: mov r13, rcx
    r13 = v4575;

    // 0x18132d5ba: mov r10, rax
    r10 = v4504;

    // 0x18132d5bd: mov rdx, rax
    rdx = v4504;

    // 0x18132d5c0: xor r10, r9
    r10 = t19;

    // 0x18132d5c3: imul r10, r9
    r10 = t20;

    // 0x18132d5c7: mov rcx, r10
    rcx = v4608;

    // 0x18132d5ca: shr rcx, 0x3c
    rcx = t21;

    // 0x18132d5ce: mov r12, r10
    r12 = v4608;

    // 0x18132d5d1: shr r12, 0x20
    r12 = t22;

    // 0x18132d5d5: shr r12, cl
    r12 = t23;

    // 0x18132d5d8: xor r12, r10
    r12 = t24;

    // 0x18132d5db: imul r12, r9
    r12 = t25;

    // 0x18132d5df: xor r12, rdi
    r12 = t26;

    // 0x18132d5f0: xor r10, r12
    r10 = t27;

    // 0x18132d60b: or r9, qword ptr [rbp - 0x50]
    r9 = v4703;

    // 0x18132d60f: imul r9, r8
    r9 = v4232;

    // 0x18132d613: mov rax, qword ptr [rbp - 0x18]
    rax = v3993;

    // 0x18132d624: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2834;

    // 0x18132d650: mov rcx, r10
    rcx = v4668;

    // 0x18132d653: or rcx, r13
    rcx = t28;

    // 0x18132d656: sete r14b
    r14 = t29;

    // 0x18132d664: mov r12, rdx
    r12 = v4599;

    // 0x18132d667: xor r12, r15
    r12 = t30;

    // 0x18132d66a: imul r12, r15
    r12 = t31;

    // 0x18132d66e: mov rcx, r12
    rcx = v4816;

    // 0x18132d671: shr rcx, 0x3c
    rcx = t32;

    // 0x18132d675: mov r13, r12
    r13 = v4816;

    // 0x18132d678: shr r13, 0x20
    r13 = t33;

    // 0x18132d67c: shr r13, cl
    r13 = t34;

    // 0x18132d67f: xor r13, r12
    r13 = t35;

    // 0x18132d682: imul r13, r15
    r13 = t36;

    // 0x18132d686: xor r13, rdi
    r13 = t37;

    // 0x18132d693: xor rcx, r13
    rcx = t38;

    // 0x18132d69b: sete dil
    rdi = t39;

    // 0x18132d69f: and edi, r14d
    rdi = t40;

    // 0x18132d6a2: imul r11, rdi
    r11 = t41;

    // 0x18132d6aa: add r11, rsi
    r11 = t42;

    // 0x18132d6ad: sub r11, r9
    r11 = t43;

    // 0x18132d6b0: mov r13, qword ptr [rbp - 0x20]
    r13 = v2876;

    // 0x18132d6bc: mov rsi, r8
    rsi = v4767;

    // 0x18132d6bf: mov rax, r8
    rax = v4767;

    // 0x18132d6d7: mov r9, rdx
    r9 = v4921;

    // 0x18132d6f0: mov r14, r9
    r14 = v4983;

    // 0x18132d6f7: or r8, r14
    r8 = v4939;

    // 0x18132d6fa: mov r14, rdx
    r14 = v4921;

    // 0x18132d729: add r9, r15
    r9 = v5063;

    // 0x18132d72c: mov r8, qword ptr [rbp - 0x10]
    r8 = v2832;

    // 0x18132d750: or rcx, qword ptr [rbp - 0x30]
    rcx = t44;

    // 0x18132d754: imul r9, rdi
    r9 = t45;

    // 0x18132d758: add r9, rsi
    r9 = t46;

    // 0x18132d761: or rcx, r10
    rcx = t47;

    // 0x18132d769: setne dil
    rdi = t48;

    // 0x18132d76d: mov r10, rdi
    r10 = v5155;

    // 0x18132d777: mov r14, qword ptr [rbp - 0x38]
    r14 = v2806;

    // 0x18132d77b: mov rcx, r14
    rcx = v5170;

    // 0x18132d77e: shl rcx, 8
    rcx = t49;

    // 0x18132d782: or rcx, rax
    rcx = v5174;

    // 0x18132d78f: mov r8, rcx
    r8 = v5181;

    // 0x18132d792: mov r9, rcx
    r9 = v5181;

    // 0x18132d795: xor r8, rdi
    r8 = t50;

    // 0x18132d798: imul r8, rdi
    r8 = t51;

    // 0x18132d79c: mov rcx, r8
    rcx = v5201;

    // 0x18132d79f: shr rcx, 0x3c
    rcx = t52;

    // 0x18132d7a3: mov rax, r8
    rax = v5201;

    // 0x18132d7a6: shr rax, 0x20
    rax = t53;

    // 0x18132d7aa: shr rax, cl
    rax = t54;

    // 0x18132d7ad: xor rax, r8
    rax = t55;

    // 0x18132d7b0: imul rax, rdi
    rax = t56;

    // 0x18132d7be: mov r8, r9
    r8 = v5192;

    // 0x18132d7c1: mov rbx, r9
    rbx = v5192;

    // 0x18132d7c4: xor r8, rdi
    r8 = t57;

    // 0x18132d7c7: imul r8, rdi
    r8 = t58;

    // 0x18132d7cb: mov rcx, r8
    rcx = v5254;

    // 0x18132d7ce: shr rcx, 0x3c
    rcx = t59;

    // 0x18132d7d2: mov r9, r8
    r9 = v5254;

    // 0x18132d7d5: shr r9, 0x20
    r9 = t60;

    // 0x18132d7d9: shr r9, cl
    r9 = t61;

    // 0x18132d7dc: xor r9, r8
    r9 = t62;

    // 0x18132d7df: imul r9, rdi
    r9 = t63;

    // 0x18132d7e3: xor rax, r9
    rax = t64;

    // 0x18132d7e6: mov r11, r9
    r11 = v5290;

    // 0x18132d7f3: xor rdi, rax
    rdi = t65;

    // 0x18132d800: mov r8, rbx
    r8 = v5245;

    // 0x18132d80a: xor r8, rax
    r8 = t66;

    // 0x18132d80d: imul r8, rax
    r8 = t67;

    // 0x18132d811: mov rcx, r8
    rcx = v5334;

    // 0x18132d814: shr rcx, 0x3c
    rcx = t68;

    // 0x18132d818: mov r9, r8
    r9 = v5334;

    // 0x18132d81b: shr r9, 0x20
    r9 = t69;

    // 0x18132d81f: shr r9, cl
    r9 = t70;

    // 0x18132d822: xor r9, r8
    r9 = t71;

    // 0x18132d825: imul r9, rax
    r9 = t72;

    // 0x18132d829: xor r9, r11
    r9 = t73;

    // 0x18132d83d: xor rcx, r9
    rcx = t74;

    // 0x18132d842: or rcx, rdi
    rcx = t75;

    // 0x18132d845: sete al
    rax = t76;

    // 0x18132d852: mov r8, rbx
    r8 = v5245;

    // 0x18132d855: xor r8, rdi
    r8 = t77;

    // 0x18132d858: imul r8, rdi
    r8 = t78;

    // 0x18132d85c: mov rcx, r8
    rcx = v5428;

    // 0x18132d85f: shr rcx, 0x3c
    rcx = t79;

    // 0x18132d863: mov r9, r8
    r9 = v5428;

    // 0x18132d866: shr r9, 0x20
    r9 = t80;

    // 0x18132d86a: shr r9, cl
    r9 = t81;

    // 0x18132d86d: xor r9, r8
    r9 = t82;

    // 0x18132d870: imul r9, rdi
    r9 = t83;

    // 0x18132d874: xor r9, r11
    r9 = t84;

    // 0x18132d889: sete cl
    rcx = t85;

    // 0x18132d88c: and ecx, eax
    rcx = t86;

    // 0x18132d892: mov r9, rcx
    r9 = v5490;

    // 0x18132d895: or r9, r10
    r9 = t87;

    // 0x18132d8a2: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4921;

    // 0x18132d8a6: mov r8, rbx
    r8 = v5519;

    // 0x18132d8a9: xor r8, rax
    r8 = v5517;

    // 0x18132d8b0: mov rcx, r8
    rcx = v5530;

    // 0x18132d8b7: mov rdi, r8
    rdi = v5530;

    // 0x18132d8c1: imul r9, rdx
    r9 = t88;

    // 0x18132d8c5: add r9, rsi
    r9 = t89;

    // 0x18132d8d9: mov rsi, rbx
    rsi = v5519;

    // 0x18132d8dc: xor rsi, rdx
    rsi = v5582;

    // 0x18132d8e3: mov rcx, rsi
    rcx = v5593;

    // 0x18132d8ea: mov rax, rsi
    rax = v5593;

    // 0x18132d908: mov rsi, rbx
    rsi = v5519;

    // 0x18132d90b: mov r10, rbx
    r10 = v5519;

    // 0x18132d90e: xor rsi, rdx
    rsi = v5640;

    // 0x18132d915: mov rcx, rsi
    rcx = v5653;

    // 0x18132d91c: mov r8, rsi
    r8 = v5653;

    // 0x18132d94a: mov r11, r13
    r11 = v4915;

    // 0x18132d95f: add rdx, qword ptr [rbp - 0xa8]
    rdx = t90;

    // 0x18132d974: mov r9, qword ptr [rbp - 0x50]
    r9 = v3731;

    // 0x18132d978: mov rbx, r9
    rbx = v5758;

    // 0x18132d97b: imul rbx, rdx
    rbx = v5756;

    // 0x18132d991: mov rdi, r10
    rdi = v5644;

    // 0x18132d994: xor rdi, rsi
    rdi = v5782;

    // 0x18132d99b: mov rcx, rdi
    rcx = v5793;

    // 0x18132d9a2: mov r8, rdi
    r8 = v5793;

    // 0x18132d9cd: mov r15, rcx
    r15 = v5854;

    // 0x18132d9de: mov rsi, r10
    rsi = v5644;

    // 0x18132d9e1: xor rsi, rdx
    rsi = v5874;

    // 0x18132d9e8: mov rcx, rsi
    rcx = v5885;

    // 0x18132d9ef: mov rdi, rsi
    rdi = v5885;

    // 0x18132d9fc: mov r8, rdi
    r8 = v5914;

    // 0x18132da09: mov rdi, r14
    rdi = v5170;

    // 0x18132da0c: xor rdi, rsi
    rdi = t91;

    // 0x18132da0f: imul rdi, rsi
    rdi = t92;

    // 0x18132da13: mov rcx, rdi
    rcx = v5934;

    // 0x18132da16: shr rcx, 0x3c
    rcx = t93;

    // 0x18132da1a: mov r10, rdi
    r10 = v5934;

    // 0x18132da1d: shr r10, 0x20
    r10 = t94;

    // 0x18132da21: shr r10, cl
    r10 = t95;

    // 0x18132da32: xor r10, rdi
    r10 = t96;

    // 0x18132da35: imul r10, rsi
    r10 = t97;

    // 0x18132da39: xor r10, qword ptr [rbp - 0x28]
    r10 = t98;

    // 0x18132da3d: mov rdx, r10
    rdx = v5996;

    // 0x18132da5a: imul r10, r9
    r10 = v6020;

    // 0x18132da78: sub r10, r14
    r10 = v6022;

    // 0x18132da93: lea rax, [r10 + rdx]
    rax = t99;

    // 0x18132da97: sub rax, r11
    rax = v6092;

    // 0x18132daa4: add rcx, rax
    rcx = t100;

    // 0x18132daa7: mov r12, rcx
    r12 = v6104;

    // 0x18132dab4: mov r8, qword ptr [rbp - 0x80]
    r8 = v3095;

    // 0x18132dab8: mov rdx, r8
    rdx = v6116;

    // 0x18132dabb: xor rdx, r15
    rdx = v6114;

    // 0x18132dac2: mov rcx, rdx
    rcx = v6127;

    // 0x18132dac9: mov rax, rdx
    rax = v6127;

    // 0x18132dadd: mov rsi, r8
    rsi = v6116;

    // 0x18132dae0: xor rsi, r9
    rsi = v6156;

    // 0x18132dae7: mov rcx, rsi
    rcx = v6167;

    // 0x18132daee: mov rdi, rsi
    rdi = v6167;

    // 0x18132db20: mov rsi, r8
    rsi = v6116;

    // 0x18132db23: xor rsi, rax
    rsi = v6234;

    // 0x18132db2a: mov rcx, rsi
    rcx = v6245;

    // 0x18132db31: mov r9, rsi
    r9 = v6245;

    // 0x18132db52: mov rax, qword ptr [rbp - 0x18]
    rax = v4877;

    // 0x18132db56: mov r15, r13
    r15 = v4915;

    // 0x18132db82: mov rsi, r8
    rsi = v6116;

    // 0x18132db85: xor rsi, rdx
    rsi = v6358;

    // 0x18132db8c: mov rcx, rsi
    rcx = v6369;

    // 0x18132db93: mov r9, rsi
    r9 = v6369;

    // 0x18132dba4: mov r13, qword ptr [rbp - 0x48]
    r13 = v5720;

    // 0x18132dba8: mov r12, qword ptr [rbp - 0x58]
    r12 = v5737;

    // 0x18132dbdc: mov r9, rcx
    r9 = v6466;

    // 0x18132dbed: xor r8, rax
    r8 = v6486;

    // 0x18132dbf4: mov rcx, r8
    rcx = v6495;

    // 0x18132dbfb: mov rsi, r8
    rsi = v6495;

    // 0x18132dc12: sub rsi, r11
    rsi = v6542;

    // 0x18132dc15: mov r12, qword ptr [rbp - 0xc8]
    r12 = v6323;

    // 0x18132dc1c: sub rsi, r12
    rsi = v6550;

    // 0x18132dc2c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5490;

    // 0x18132dc3d: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5245;

    // 0x18132dc44: xor r8, rdx
    r8 = t101;

    // 0x18132dc47: imul r8, rdx
    r8 = t102;

    // 0x18132dc4b: mov rcx, r8
    rcx = v6598;

    // 0x18132dc4e: shr rcx, 0x3c
    rcx = t103;

    // 0x18132dc52: mov rsi, r8
    rsi = v6598;

    // 0x18132dc55: shr rsi, 0x20
    rsi = t104;

    // 0x18132dc59: shr rsi, cl
    rsi = t105;

    // 0x18132dc5c: xor rsi, r8
    rsi = t106;

    // 0x18132dc5f: imul rsi, rdx
    rsi = t107;

    // 0x18132dc63: xor rsi, qword ptr [rbp - 0xd8]
    rsi = t108;

    // 0x18132dc6a: add rsi, r10
    rsi = t109;

    // 0x18132dc71: sub rsi, r11
    rsi = v6645;

    // 0x18132dc74: sub rsi, r12
    rsi = v6657;

    // 0x18132dc77: sub rsi, rax
    rsi = v6665;

    // 0x18132dc84: add rcx, rsi
    rcx = t110;

    // 0x18132dc8e: add rbx, r14
    rbx = v6691;

    // 0x18132dc91: add rbx, r11
    rbx = v6699;

    // 0x18132dc94: add rbx, r12
    rbx = v6707;

    // 0x18132dc97: add rbx, rax
    rbx = v6715;

    // 0x18132dcab: mov r12, rdi
    r12 = v6580;

    // 0x18132dcae: add rax, rcx
    rax = v6733;

    // 0x18132dcb5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4921;

    // 0x18132dcdc: mov r10, rsi
    r10 = v6766;

    // 0x18132dcfb: mov r8, rdi
    r8 = v6870;

    // 0x18132dd02: or rax, r8
    rax = v6880;

    // 0x18132dd3e: or rax, rcx
    rax = v6973;

    // 0x18132dd41: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3786;

    // 0x18132dd72: mov r8, rdi
    r8 = v7083;

    // 0x18132dd79: or rcx, r8
    rcx = v7093;

    // 0x18132dd7c: mov r8, qword ptr [rbp - 0x60]
    r8 = v3816;

    // 0x18132dd89: mov r9, r8
    r9 = v7109;

    // 0x18132ddb2: or rcx, rdx
    rcx = v7181;

    // 0x18132ddb5: sub rcx, rax
    rcx = v7195;

    // 0x18132ddb8: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4703;

    // 0x18132ddc3: add rcx, rax
    rcx = v6989;

    // 0x18132ddc6: mov r10, qword ptr [rbp - 0x50]
    r10 = v3731;

    // 0x18132ddca: or r10, qword ptr [rbp - 0x30]
    r10 = v7224;

    // 0x18132ddd8: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2819;

    // 0x18132dddc: imul rdx, rdi
    rdx = t111;

    // 0x18132dde0: sub rdx, rcx
    rdx = v7237;

    // 0x18132dde3: imul rdx, r10
    rdx = v7241;

    // 0x18132dde7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2806;

    // 0x18132ddeb: sub rsi, rcx
    rsi = v7253;

    // 0x18132ddee: sub rdi, rcx
    rdi = v7235;

    // 0x18132ddf1: add rcx, rdx
    rcx = v7249;

    // 0x18132ddf4: sub rsi, rdx
    rsi = t112;

    // 0x18132ddf7: sub rdi, rdx
    rdi = t113;

    // 0x18132ddfa: mov rdx, rsi
    rdx = v7279;

    // 0x18132ddfd: mov r15, rsi
    r15 = v7279;

    // 0x18132de00: mov rax, qword ptr [rbp - 0x28]
    rax = v6075;

    // 0x18132de08: add rcx, rdx
    rcx = v7271;

    // 0x18132de0b: sub rdi, rdx
    rdi = v7287;

    // 0x18132de0e: sub r15, rdx
    r15 = v7297;

    // 0x18132de11: mov r14, qword ptr [rbp - 0x48]
    r14 = v6466;

    // 0x18132de15: or r14, qword ptr [rbp - 0x18]
    r14 = v6305;

    // 0x18132de19: mov rdx, rdi
    rdx = v7313;

    // 0x18132de20: add rcx, rdx
    rcx = v7305;

    // 0x18132de23: mov rsi, r15
    rsi = v7321;

    // 0x18132de26: sub rsi, rdx
    rsi = v7352;

    // 0x18132de2d: add rsi, rcx
    rsi = v7344;

    // 0x18132de3e: mov r9, qword ptr [rbp - 0x78]
    r9 = v2834;

    // 0x18132de56: xor rsi, qword ptr [rbp - 0xa0]
    rsi = t114;

    // 0x18132de67: mov r8, qword ptr [rbp - 0x128]
    r8 = v3017;

    // 0x18132de6e: imul rcx, r8
    rcx = t115;

    // 0x18132de72: sub rcx, rsi
    rcx = t116;

    // 0x18132de75: imul rcx, r10
    rcx = v7432;

    // 0x18132de79: add rcx, rsi
    rcx = t117;

    // 0x18132de7c: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4748;

    // 0x18132de83: sub rdi, rcx
    rdi = t118;

    // 0x18132de90: add rdi, rdx
    rdi = t119;

    // 0x18132de93: mov r15, rdi
    r15 = v7464;

    // 0x18132de9a: sub r8, rcx
    r8 = t120;

    // 0x18132de9d: sub r8, r15
    r8 = v7478;

    // 0x18132dea0: sub rdi, r15
    rdi = v7464;

    // 0x18132dea3: add r15, rcx
    r15 = v7444;

    // 0x18132dea6: mov rcx, r8
    rcx = v7486;

    // 0x18132dead: sub rdi, rcx
    rdi = v7494;

    // 0x18132deb0: add r15, rcx
    r15 = v7502;

    // 0x18132deb7: mov rdx, r12
    rdx = v6745;

    // 0x18132deba: add r15, rdi
    r15 = v7524;

    // 0x18132debd: mov rax, qword ptr [rbp - 0x90]
    rax = v3478;

    // 0x18132ded3: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3437;

    // 0x18132dee4: or rcx, rdi
    rcx = v7552;

    // 0x18132deeb: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3428;

    // 0x18132defe: mov r8, r13
    r8 = v6980;

    // 0x18132df04: or rcx, rdi
    rcx = v7627;

    // 0x18132df07: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4380;

    // 0x18132df12: mov r13, qword ptr [rbp - 0x120]
    r13 = v4352;

    // 0x18132df19: or r13, rdi
    r13 = v7650;

    // 0x18132df27: or r13, rdi
    r13 = v7659;

    // 0x18132df2d: mov rax, r11
    rax = v7210;

    // 0x18132df30: imul r13, r11
    r13 = v7682;

    // 0x18132df37: mov rcx, r13
    rcx = v7696;

    // 0x18132df44: mov r8, qword ptr [rbp - 0x130]
    r8 = v3030;

    // 0x18132df4b: imul r13, r8
    r13 = t121;

    // 0x18132df4f: sub r13, rcx
    r13 = t122;

    // 0x18132df56: imul r13, r10
    r13 = v7714;

    // 0x18132df5a: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3082;

    // 0x18132df61: sub rdi, rcx
    rdi = t123;

    // 0x18132df64: sub rdi, r13
    rdi = t124;

    // 0x18132df67: sub r8, rcx
    r8 = t125;

    // 0x18132df6a: sub r8, r13
    r8 = t126;

    // 0x18132df6d: add r13, rcx
    r13 = t127;

    // 0x18132df70: mov rcx, rdi
    rcx = v7747;

    // 0x18132df73: mov r12, qword ptr [rbp - 0x28]
    r12 = v6075;

    // 0x18132df7b: sub r8, rcx
    r8 = v7763;

    // 0x18132df7e: sub rdi, rcx
    rdi = v7747;

    // 0x18132df81: add r13, rcx
    r13 = v7771;

    // 0x18132df84: mov rcx, r8
    rcx = v7787;

    // 0x18132df8b: sub rdi, rcx
    rdi = v7795;

    // 0x18132df8e: add r13, rcx
    r13 = v7803;

    // 0x18132df91: mov r11, rdx
    r11 = v7536;

    // 0x18132df9c: add r13, rdi
    r13 = v7825;

    // 0x18132df9f: mov rdi, r9
    rdi = v7387;

    // 0x18132dfac: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4921;

    // 0x18132dfb3: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3786;

    // 0x18132dfbd: sub rdi, rdx
    rdi = v7888;

    // 0x18132dfc4: add rdi, rdx
    rdi = v7879;

    // 0x18132dfd1: mov r9, qword ptr [rbp - 0x140]
    r9 = v3043;

    // 0x18132dfd8: imul rcx, r9
    rcx = t128;

    // 0x18132dfdc: sub rcx, rdi
    rcx = v7919;

    // 0x18132dfdf: imul rcx, r10
    rcx = v7923;

    // 0x18132dfe3: mov r8, qword ptr [rbp - 0x148]
    r8 = v3056;

    // 0x18132dfea: sub r8, rdi
    r8 = v7935;

    // 0x18132dfed: sub r8, rcx
    r8 = t129;

    // 0x18132dff0: sub r9, rdi
    r9 = v7917;

    // 0x18132dff3: sub r9, rcx
    r9 = t130;

    // 0x18132dff6: add rcx, rdi
    rcx = v7931;

    // 0x18132dff9: mov rdi, r8
    rdi = v7945;

    // 0x18132e000: sub r9, rdi
    r9 = v7961;

    // 0x18132e003: sub r8, rdi
    r8 = v7945;

    // 0x18132e006: add rcx, rdi
    rcx = v7969;

    // 0x18132e009: mov rdi, r9
    rdi = v7983;

    // 0x18132e010: sub r8, rdi
    r8 = v7991;

    // 0x18132e013: add rcx, rdi
    rcx = v7999;

    // 0x18132e01a: add rcx, r8
    rcx = v8021;

    // 0x18132e027: mov r11, qword ptr [rbp - 0x90]
    r11 = v3478;

    // 0x18132e03f: add r11, rdi
    r11 = v8051;

    // 0x18132e042: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3731;

    // 0x18132e046: imul r11, rdx
    r11 = v8059;

    // 0x18132e04d: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2998;

    // 0x18132e054: sub r9, rbx
    r9 = t131;

    // 0x18132e057: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3095;

    // 0x18132e05f: add r8, rdi
    r8 = v8051;

    // 0x18132e065: mov rax, qword ptr [rbp - 0x30]
    rax = v5854;

    // 0x18132e06d: sub r9, r8
    r9 = v8083;

    // 0x18132e070: mov r10, r9
    r10 = v8119;

    // 0x18132e07d: add r9, r10
    r9 = t132;

    // 0x18132e080: add rdi, rbx
    rdi = v8051;

    // 0x18132e083: mov r10, r9
    r10 = v8131;

    // 0x18132e08d: sub rdi, r8
    rdi = v8153;

    // 0x18132e090: sub rdi, r10
    rdi = v8161;

    // 0x18132e097: or r14, r12
    r14 = v7781;

    // 0x18132e09a: or r14, rax
    r14 = v8113;

    // 0x18132e09d: or r14, rdx
    r14 = v8067;

    // 0x18132e0a0: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3069;

    // 0x18132e0a7: sub rbx, rsi
    rbx = t133;

    // 0x18132e0aa: mov rax, qword ptr [rbp - 0x10]
    rax = v7536;

    // 0x18132e0ae: or r14, rax
    r14 = v8195;

    // 0x18132e0b1: imul r14, rbx
    r14 = v8204;

    // 0x18132e0b5: add r14, rsi
    r14 = t134;

    // 0x18132e0bc: add r11, r8
    r11 = v8115;

    // 0x18132e0bf: sub r9, r10
    r9 = v8131;

    // 0x18132e0c2: add r11, r10
    r11 = v8149;

    // 0x18132e0c5: sub r9, rdi
    r9 = v8249;

    // 0x18132e0c8: add r11, rdi
    r11 = v8177;

    // 0x18132e0cf: add r11, r9
    r11 = v8281;

    // 0x18132e0d2: mov r8, qword ptr [rbp - 0x150]
    r8 = v3108;

    // 0x18132e0d9: mov r9, qword ptr [rbp - 0x98]
    r9 = v4748;

    // 0x18132e0e0: sub r9, r8
    r9 = t135;

    // 0x18132e0ed: add r9, rsi
    r9 = t136;

    // 0x18132e0f0: mov rax, qword ptr [rbp - 0x58]
    rax = v6442;

    // 0x18132e0fb: mov r12, qword ptr [rbp - 0x158]
    r12 = v2673;

    // 0x18132e102: mov rax, qword ptr [rbp - 0x20]
    rax = v6747;

    // 0x18132e10a: mov rax, qword ptr [rbp - 0x38]
    rax = v7366;

    // 0x18132e14d: mov r11, qword ptr [rbp - 0x60]
    r11 = v7226;

    // 0x18132e151: imul rax, r11
    rax = v8413;

    // 0x18132e163: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6075;

    // 0x18132e171: mov r10, qword ptr [rbp - 0x100]
    r10 = v5155;

    // 0x18132e178: or r10b, dil
    r10 = t137;

    // 0x18132e189: mov r10, qword ptr [rbp - 0x10]
    r10 = v7536;

    // 0x18132e194: add rdx, r8
    rdx = v8293;

    // 0x18132e1b5: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5996;

    // 0x18132e1bc: sub r8, rdx
    r8 = v8521;

    // 0x18132e1c9: add rdi, r8
    rdi = t138;

    // 0x18132e1cc: add rdx, qword ptr [rbp - 0xb0]
    rdx = v2792;

    // 0x18132e1e0: mov r9, qword ptr [rbp - 0x18]
    r9 = v6305;

    // 0x18132e1e8: add r8, rdi
    r8 = v8551;

    // 0x18132e1fd: imul rdx, r11
    rdx = v8584;

    // 0x18132e208: mov r8, rdx
    r8 = v8590;

    // 0x18132e20b: mov rdi, rax
    rdi = v8423;

    // 0x18132e20e: sub rdi, rcx
    rdi = v8600;

    // 0x18132e222: sub rdi, rax
    rdi = v8602;

    // 0x18132e237: sub rdi, rdx
    rdi = v8624;

    // 0x18132e241: add rcx, r8
    rcx = v8598;

    // 0x18132e244: add rcx, rax
    rcx = v8666;

    // 0x18132e247: add rcx, rdx
    rcx = v8674;

    // 0x18132e24a: add rcx, rdi
    rcx = v8682;

    // 0x18132e265: pop rbp
    rbp = v2057;

    // 0x1804dbdb0: mov rbp, rsp
    rbp = v8729;

    // 0x1804dbdba: mov r11, qword ptr [r12 + 0x198]
    r11 = v8565;

    // 0x1804dbde5: mov rax, rcx
    rax = v8784;

    // 0x1804dbde8: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x1804dbe26: mov r14, rax
    r14 = v8786;

    // 0x1804dbe61: mov rax, rdx
    rax = v8893;

    // 0x1804dbe67: sub rax, rcx
    rax = v8914;

    // 0x1804dbe92: mov r9, rsi
    r9 = v8936;

    // 0x1804dbef6: add rdi, r8
    rdi = v9033;

    // 0x1804dbef9: adc rdx, rsi
    rdx = v9052;

    // 0x1804dbf06: add rcx, r10
    rcx = v8839;

    // 0x1804dbf0d: mov rdx, qword ptr [r12]
    rdx = v8326;

    // 0x1804dbf18: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1804dbf21: mov rdx, qword ptr [r12 + 0x38]
    rdx = v8339;

    // 0x1804dbf2a: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1804dbf36: mov rdx, qword ptr [r12 + 0x78]
    rdx = v7538;

    // 0x1804dbf42: mov rdx, qword ptr [r12 + 0x80]
    rdx = v7850;

    // 0x1804dbf51: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1804dbf60: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1804dbf6f: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v8033;

    // 0x1804dbf7e: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1804dbf9c: mov rdx, qword ptr [r12 + 0x120]
    rdx = v8225;

    // 0x1804dbfa8: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x1804dbfd2: mov rdx, qword ptr [r12 + 0x170]
    rdx = v8285;

    // 0x1804dbfe1: mov rdx, qword ptr [r12 + 0x178]
    rdx = v8488;

    // 0x1804dc032: mov r9, rcx
    r9 = v9393;

    // 0x1804dc035: mov rcx, r10
    rcx = v8839;

    // 0x1804dc03b: mov rsi, rcx
    rsi = v9399;

    // 0x1804dc052: add rax, rdx
    rax = v9369;

    // 0x1804dc086: sub rdx, rsi
    rdx = v9479;

    // 0x1804dc099: add rax, rsi
    rax = v9505;

    // 0x1804dc0a0: add rax, rdi
    rax = v9513;

    // 0x1804dc0e1: sub rsi, rdi
    rsi = v9582;

    // 0x1804dc0f1: add rdi, rdx
    rdi = v9535;

    // 0x1804dc105: add rdx, r8
    rdx = v9626;

    // 0x1804dc123: mov rdx, rcx
    rdx = v9399;

    // 0x1804dc13d: add rax, rsi
    rax = v9684;

    // 0x1804dc15c: mov rdx, rcx
    rdx = v9399;

    // 0x1804dc176: add rax, rsi
    rax = v9737;

    // 0x1804dc19b: mov rdx, rcx
    rdx = v9399;

    // 0x1804dc1b5: add rax, rsi
    rax = v9801;

    // 0x1804dc1da: mov rdx, rcx
    rdx = v9399;

    // 0x1804dc1f4: add rax, rsi
    rax = v9865;

    // 0x1804dc216: mov rdx, rcx
    rdx = v9399;

    // 0x1804dc230: add rax, rsi
    rax = v9929;

    // 0x1804dc255: mov rax, rcx
    rax = v9399;

    // 0x1804dc26f: add rsi, rdx
    rsi = v9993;

    // 0x1804dc283: mov rdx, rcx
    rdx = v9399;

    // 0x1804dc29d: add rax, rsi
    rax = v10053;

    // 0x1804dc2b1: mov rdi, rcx
    rdi = v9399;

    // 0x1804dc2c4: mov rdi, rsi
    rdi = v10101;

    // 0x1804dc2cb: mov rax, r9
    rax = v9395;

    // 0x1804dc2ec: sub r9, rdi
    r9 = v10148;

    // 0x1804dc2fc: sub rsi, rdi
    rsi = v10101;

    // 0x1804dc302: add r15, rdi
    r15 = v10182;

    // 0x1804dc309: sub rsi, r10
    rsi = v10174;

    // 0x1804dc30c: add r15, r10
    r15 = v10190;

    // 0x1804dc313: add r15, rsi
    r15 = v10210;

    // 0x1804dc344: add rsi, rdi
    rsi = v10232;

    // 0x1804dc379: sub rcx, r9
    rcx = v10331;

    // 0x1804dc393: add rsi, r9
    rsi = v10368;

    // 0x1804dc39a: add rsi, rdi
    rsi = v10376;

    // 0x1804dc3dc: sub rdi, rax
    rdi = v10457;

    // 0x1804dc40a: xor r8, qword ptr [rbp - 0x30]
    r8 = t139;

    // 0x1804dc41f: sub rdi, r8
    rdi = t140;

    // 0x1804dc433: add rdx, rdi
    rdx = t141;

    // 0x1804dc450: mov rax, qword ptr [rbp - 0xe8]
    rax = v9947;

    // 0x1804dc457: mov r14, rax
    r14 = v10588;

    // 0x1804dc45a: xor r14, r11
    r14 = v10586;

    // 0x1804dc461: mov rcx, r14
    rcx = v10599;

    // 0x1804dc468: mov rdi, r14
    rdi = v10599;

    // 0x1804dc47f: mov r9, rcx
    r9 = v10630;

    // 0x1804dc493: mov r14, rax
    r14 = v10588;

    // 0x1804dc496: mov rbx, rax
    rbx = v10588;

    // 0x1804dc499: xor r14, r10
    r14 = v10651;

    // 0x1804dc4a0: mov rcx, r14
    rcx = v10664;

    // 0x1804dc4a7: mov r11, r14
    r11 = v10664;

    // 0x1804dc4cc: xor rax, r12
    rax = v10722;

    // 0x1804dc4d3: mov rcx, rax
    rcx = v10731;

    // 0x1804dc4da: mov r10, rax
    r10 = v10731;

    // 0x1804dc505: mov r11, rbx
    r11 = v10655;

    // 0x1804dc508: xor r11, rax
    r11 = v10788;

    // 0x1804dc50f: mov rcx, r11
    rcx = v10799;

    // 0x1804dc516: mov r12, r11
    r12 = v10799;

    // 0x1804dc556: mov r10, qword ptr [rbp - 0x10]
    r10 = v10475;

    // 0x1804dc566: add rdx, r8
    rdx = v10513;

    // 0x1804dc589: mov r11, rbx
    r11 = v10655;

    // 0x1804dc58c: xor r11, rax
    r11 = v10965;

    // 0x1804dc593: mov rcx, r11
    rcx = v10976;

    // 0x1804dc59a: mov r12, r11
    r12 = v10976;

    // 0x1804dc5d3: mov r12, qword ptr [rbp - 0x88]
    r12 = v9296;

    // 0x1804dc5da: mov r14, r12
    r14 = v11055;

    // 0x1804dc5dd: xor r14, r10
    r14 = v11053;

    // 0x1804dc5e4: mov rcx, r14
    rcx = v11066;

    // 0x1804dc5eb: mov rdi, r14
    rdi = v11066;

    // 0x1804dc5ff: mov rax, r12
    rax = v11055;

    // 0x1804dc602: mov r8, r12
    r8 = v11055;

    // 0x1804dc605: xor rax, rdx
    rax = v11095;

    // 0x1804dc60c: mov rcx, rax
    rcx = v11108;

    // 0x1804dc613: mov r12, rax
    r12 = v11108;

    // 0x1804dc62b: mov r9, qword ptr [rbp - 0x28]
    r9 = v8751;

    // 0x1804dc632: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v9395;

    // 0x1804dc64c: sub r13, r11
    r13 = v11183;

    // 0x1804dc686: mov rdx, r8
    rdx = v11099;

    // 0x1804dc689: xor rdx, rax
    rdx = v11251;

    // 0x1804dc690: mov rcx, rdx
    rcx = v11262;

    // 0x1804dc697: mov r10, rdx
    r10 = v11262;

    // 0x1804dc69e: shr r10, cl
    r10 = v11277;

    // 0x1804dc6cf: mov rdx, r8
    rdx = v11099;

    // 0x1804dc6d2: xor rdx, r14
    rdx = v11337;

    // 0x1804dc6d9: mov rcx, rdx
    rcx = v11348;

    // 0x1804dc6e0: mov r10, rdx
    r10 = v11348;

    // 0x1804dc716: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10001;

    // 0x1804dc72f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10061;

    // 0x1804dc754: mov rdx, r8
    rdx = v11099;

    // 0x1804dc757: xor rdx, rax
    rdx = v11473;

    // 0x1804dc75e: mov rcx, rdx
    rcx = v11484;

    // 0x1804dc765: mov r8, rdx
    r8 = v11484;

    // 0x1804dc780: mov rax, qword ptr [rbp - 0xf8]
    rax = v9101;

    // 0x1804dc787: add rax, r11
    rax = v11542;

    // 0x1804dc78e: add r11, r13
    r11 = v11201;

    // 0x1804dc791: mov rax, r8
    rax = v11524;

    // 0x1804dc794: sub rax, r11
    rax = v11571;

    // 0x1804dc7a1: mov rbx, qword ptr [rbp - 0x58]
    rbx = v9114;

    // 0x1804dc7a5: mov r8, rbx
    r8 = v11583;

    // 0x1804dc7a8: xor r8, rdx
    r8 = t142;

    // 0x1804dc7ab: imul r8, rdx
    r8 = t143;

    // 0x1804dc7af: mov rcx, r8
    rcx = v11594;

    // 0x1804dc7b2: shr rcx, 0x3c
    rcx = t144;

    // 0x1804dc7b6: mov r10, r8
    r10 = v11594;

    // 0x1804dc7b9: shr r10, 0x20
    r10 = t145;

    // 0x1804dc7bd: shr r10, cl
    r10 = t146;

    // 0x1804dc7cd: xor r10, r8
    r10 = t147;

    // 0x1804dc7d0: imul r10, rdx
    r10 = t148;

    // 0x1804dc7de: mov rdx, rbx
    rdx = v11583;

    // 0x1804dc7e1: xor rdx, rax
    rdx = t149;

    // 0x1804dc7e4: imul rdx, rax
    rdx = t150;

    // 0x1804dc7e8: mov rcx, rdx
    rcx = v11655;

    // 0x1804dc7eb: shr rcx, 0x3c
    rcx = t151;

    // 0x1804dc7ef: mov r8, rdx
    r8 = v11655;

    // 0x1804dc7f2: shr r8, 0x20
    r8 = t152;

    // 0x1804dc7f6: shr r8, cl
    r8 = t153;

    // 0x1804dc7f9: xor r8, rdx
    r8 = t154;

    // 0x1804dc7fc: imul r8, rax
    r8 = t155;

    // 0x1804dc819: mov r13, r9
    r13 = v11159;

    // 0x1804dc81c: mov r12, qword ptr [rbp - 0xc8]
    r12 = v8853;

    // 0x1804dc826: add r11, rdi
    r11 = v11715;

    // 0x1804dc833: sub rax, r11
    rax = v11751;

    // 0x1804dc841: xor r10, r8
    r10 = t156;

    // 0x1804dc84e: xor rcx, r10
    rcx = t157;

    // 0x1804dc858: sete dil
    rdi = t158;

    // 0x1804dc86a: mov r10, rbx
    r10 = v11583;

    // 0x1804dc86d: xor r10, rdx
    r10 = t159;

    // 0x1804dc870: imul r10, rdx
    r10 = t160;

    // 0x1804dc874: mov rcx, r10
    rcx = v11822;

    // 0x1804dc877: shr rcx, 0x3c
    rcx = t161;

    // 0x1804dc87b: mov r14, r10
    r14 = v11822;

    // 0x1804dc87e: shr r14, 0x20
    r14 = t162;

    // 0x1804dc882: shr r14, cl
    r14 = t163;

    // 0x1804dc89a: xor r14, r10
    r14 = t164;

    // 0x1804dc89d: imul r14, rdx
    r14 = t165;

    // 0x1804dc8a1: xor r14, r8
    r14 = t166;

    // 0x1804dc8ae: xor rcx, r14
    rcx = t167;

    // 0x1804dc8b8: sete r14b
    r14 = t168;

    // 0x1804dc8ca: mov r10, rbx
    r10 = v11583;

    // 0x1804dc8cd: mov r15, rbx
    r15 = v11583;

    // 0x1804dc8d0: xor r10, rdx
    r10 = t169;

    // 0x1804dc8d3: imul r10, rdx
    r10 = t170;

    // 0x1804dc8d7: mov rcx, r10
    rcx = v11923;

    // 0x1804dc8da: shr rcx, 0x3c
    rcx = t171;

    // 0x1804dc8de: mov rbx, r10
    rbx = v11923;

    // 0x1804dc8e1: shr rbx, 0x20
    rbx = t172;

    // 0x1804dc8e5: shr rbx, cl
    rbx = t173;

    // 0x1804dc8fd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10864;

    // 0x1804dc901: mov rsi, qword ptr [rbp - 0x10]
    rsi = v10896;

    // 0x1804dc905: mov r9, qword ptr [rbp - 0x48]
    r9 = v10915;

    // 0x1804dc90d: xor rbx, r10
    rbx = t174;

    // 0x1804dc910: imul rbx, rdx
    rbx = t175;

    // 0x1804dc914: xor rbx, r8
    rbx = t176;

    // 0x1804dc921: xor rcx, rbx
    rcx = t177;

    // 0x1804dc92b: sete bl
    rbx = t178;

    // 0x1804dc93b: mov rsi, r15
    rsi = v11914;

    // 0x1804dc93e: xor rsi, rdx
    rsi = t179;

    // 0x1804dc941: imul rsi, rdx
    rsi = t180;

    // 0x1804dc945: mov rcx, rsi
    rcx = v12039;

    // 0x1804dc948: shr rcx, 0x3c
    rcx = t181;

    // 0x1804dc94c: mov r9, rsi
    r9 = v12039;

    // 0x1804dc94f: shr r9, 0x20
    r9 = t182;

    // 0x1804dc953: shr r9, cl
    r9 = t183;

    // 0x1804dc956: xor r9, rsi
    r9 = t184;

    // 0x1804dc959: imul r9, rdx
    r9 = t185;

    // 0x1804dc95d: xor r9, r8
    r9 = t186;

    // 0x1804dc967: mov rcx, r9
    rcx = v12079;

    // 0x1804dc96a: sub rcx, r11
    rcx = v12097;

    // 0x1804dc96d: sub rcx, rax
    rcx = v12099;

    // 0x1804dc97a: add rdx, rcx
    rdx = t187;

    // 0x1804dc97d: mov esi, r14d
    rsi = t188;

    // 0x1804dc980: and sil, dil
    rsi = t189;

    // 0x1804dc983: and sil, bl
    rsi = t190;

    // 0x1804dc990: mov r15, qword ptr [rbp - 0x88]
    r15 = v9296;

    // 0x1804dc997: mov r10, r15
    r10 = v12144;

    // 0x1804dc99a: xor r10, r9
    r10 = v12142;

    // 0x1804dc9a1: mov rcx, r10
    rcx = v12155;

    // 0x1804dc9a8: mov rbx, r10
    rbx = v12155;

    // 0x1804dc9b2: movzx ecx, sil
    rcx = t191;

    // 0x1804dc9c9: add rcx, r11
    rcx = v11743;

    // 0x1804dc9d6: sub r8, rcx
    r8 = v12231;

    // 0x1804dc9ea: mov r14, r15
    r14 = v12144;

    // 0x1804dc9ed: xor r14, r10
    r14 = v12252;

    // 0x1804dc9f4: mov rcx, r14
    rcx = v12263;

    // 0x1804dc9fb: mov r9, r14
    r9 = v12263;

    // 0x1804dca19: mov r14, r15
    r14 = v12144;

    // 0x1804dca1c: mov rdi, r15
    rdi = v12144;

    // 0x1804dca1f: xor r14, r10
    r14 = v12310;

    // 0x1804dca26: mov rcx, r14
    rcx = v12323;

    // 0x1804dca2d: mov r15, r14
    r15 = v12323;

    // 0x1804dca34: shr r15, cl
    r15 = v12338;

    // 0x1804dca5e: mov r12, qword ptr [rbp - 0xc0]
    r12 = v8872;

    // 0x1804dca85: mov r14, rdi
    r14 = v12314;

    // 0x1804dca88: xor r14, r10
    r14 = v12425;

    // 0x1804dca8f: mov rcx, r14
    rcx = v12436;

    // 0x1804dca96: mov r15, r14
    r15 = v12436;

    // 0x1804dcaa7: mov r13, qword ptr [rbp - 0x40]
    r13 = v10934;

    // 0x1804dcaab: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9114;

    // 0x1804dcadf: mov r15, r10
    r15 = v12519;

    // 0x1804dcaec: mov r10, rdi
    r10 = v12314;

    // 0x1804dcaef: xor r10, r9
    r10 = v12528;

    // 0x1804dcaf6: mov rcx, r10
    rcx = v12539;

    // 0x1804dcafd: mov r14, r10
    r14 = v12539;

    // 0x1804dcb11: sub r14, r11
    r14 = v12579;

    // 0x1804dcb14: sub r14, rax
    r14 = v12586;

    // 0x1804dcb17: sub r14, rdx
    r14 = v12594;

    // 0x1804dcb1a: sub r14, r8
    r14 = v12602;

    // 0x1804dcb2a: mov r13, qword ptr [rbp - 0x60]
    r13 = v11201;

    // 0x1804dcb2e: add r13, qword ptr [rbp - 0x50]
    r13 = v11544;

    // 0x1804dcb32: add r13, qword ptr [rbp - 0x38]
    r13 = v12630;

    // 0x1804dcb36: add r13, qword ptr [rbp - 0x18]
    r13 = v12638;

    // 0x1804dcb3a: add r13, r8
    r13 = v12646;

    // 0x1804dcb52: add r13, rax
    r13 = v12679;

    // 0x1804dcb59: mov rax, rsi
    rax = v12469;

    // 0x1804dcb5c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9883;

    // 0x1804dcb60: sub rax, rcx
    rax = v12706;

    // 0x1804dcb63: mov r11, qword ptr [rbp - 0xe0]
    r11 = v11697;

    // 0x1804dcb6a: or r11, qword ptr [rbp - 0xf0]
    r11 = v11165;

    // 0x1804dcb71: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11761;

    // 0x1804dcb75: or rdx, qword ptr [rbp - 0x10]
    rdx = v12188;

    // 0x1804dcb79: or rdx, r11
    rdx = v12720;

    // 0x1804dcb83: mov rsi, qword ptr [rbp - 0x48]
    rsi = v12399;

    // 0x1804dcb87: or rsi, r15
    rsi = v12526;

    // 0x1804dcb8e: or rdx, rsi
    rdx = v12756;

    // 0x1804dcb99: add rax, rcx
    rax = v12708;

    // 0x1804dcbaa: mov r13, qword ptr [rbp - 0xb0]
    r13 = v11853;

    // 0x1804dcbb1: mov r9, r13
    r9 = v12817;

    // 0x1804dcbb7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v11954;

    // 0x1804dcbbe: mov r10, rcx
    r10 = v12828;

    // 0x1804dcbc7: mov rdi, r13
    rdi = v12817;

    // 0x1804dcbca: mov r8, r13
    r8 = v12817;

    // 0x1804dcbcd: sub rdi, rcx
    rdi = v12847;

    // 0x1804dcbd0: mov r12, rcx
    r12 = v12828;

    // 0x1804dcbe0: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9127;

    // 0x1804dcbe4: imul rax, rcx
    rax = t192;

    // 0x1804dcbf2: mov rsi, rcx
    rsi = v12870;

    // 0x1804dcbf5: mov r15, rcx
    r15 = v12870;

    // 0x1804dcbf8: imul rsi, r13
    rsi = t193;

    // 0x1804dcbfc: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9257;

    // 0x1804dcc00: lea rdx, [rcx + rsi]
    rdx = t194;

    // 0x1804dcc08: add rax, rdx
    rax = v12872;

    // 0x1804dcc0b: sub rsi, rdx
    rsi = v12882;

    // 0x1804dcc0e: mov r14, qword ptr [rbp - 0x28]
    r14 = v8751;

    // 0x1804dcc1f: mov rbx, r12
    rbx = v12859;

    // 0x1804dcc3c: or r8, rdi
    r8 = v12861;

    // 0x1804dcc6f: add r8, rdi
    r8 = v13024;

    // 0x1804dcc80: lea rdi, [r8 + rsi]
    rdi = v12902;

    // 0x1804dcc84: add rcx, rsi
    rcx = v12902;

    // 0x1804dcc8a: imul r13, r15
    r13 = t195;

    // 0x1804dcc8e: sub r13, rdx
    r13 = v13065;

    // 0x1804dcc91: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11761;

    // 0x1804dcc99: add rax, rdi
    rax = v12894;

    // 0x1804dcc9c: sub rcx, rdi
    rcx = v13050;

    // 0x1804dcc9f: sub r13, rdi
    r13 = v13069;

    // 0x1804dcca7: add rax, rcx
    rax = v13083;

    // 0x1804dccaa: sub r13, rcx
    r13 = v13099;

    // 0x1804dccb2: add r13, rax
    r13 = v13111;

    // 0x1804dccc3: mov rax, qword ptr [rbp - 0x160]
    rax = v9153;

    // 0x1804dccca: imul rcx, rax
    rcx = t196;

    // 0x1804dccdc: imul r8, rax
    r8 = t197;

    // 0x1804dcce0: mov r15, qword ptr [rbp - 0x80]
    r15 = v8792;

    // 0x1804dcce4: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v8788;

    // 0x1804dccfb: lea r13, [r12 + r8]
    r13 = v13171;

    // 0x1804dcd03: sub r8, r13
    r8 = v13171;

    // 0x1804dcd06: add r15, r8
    r15 = t198;

    // 0x1804dcd1b: add rax, r8
    rax = t199;

    // 0x1804dcd1e: sub rax, r15
    rax = v13229;

    // 0x1804dcd2b: add r10, rax
    r10 = t200;

    // 0x1804dcd3b: mov rcx, qword ptr [rbp - 0x100]
    rcx = v9140;

    // 0x1804dcd42: mov rbx, qword ptr [rbp - 0x170]
    rbx = v9179;

    // 0x1804dcd49: sub rcx, rbx
    rcx = t201;

    // 0x1804dcd4c: add rcx, rax
    rcx = t202;

    // 0x1804dcd59: add r14, rcx
    r14 = t203;

    // 0x1804dcd66: mov rdx, rbx
    rdx = v13266;

    // 0x1804dcd69: xor rdx, r12
    rdx = t204;

    // 0x1804dcd6c: imul rdx, r12
    rdx = t205;

    // 0x1804dcd70: mov rcx, rdx
    rcx = v13305;

    // 0x1804dcd73: shr rcx, 0x3c
    rcx = t206;

    // 0x1804dcd77: mov rax, rdx
    rax = v13305;

    // 0x1804dcd7a: shr rax, 0x20
    rax = t207;

    // 0x1804dcd7e: shr rax, cl
    rax = t208;

    // 0x1804dcd8b: mov rsi, rbx
    rsi = v13266;

    // 0x1804dcd8e: xor rsi, r9
    rsi = t209;

    // 0x1804dcd91: imul rsi, r9
    rsi = t210;

    // 0x1804dcd95: mov rcx, rsi
    rcx = v13345;

    // 0x1804dcd98: shr rcx, 0x3c
    rcx = t211;

    // 0x1804dcd9c: mov rdi, rsi
    rdi = v13345;

    // 0x1804dcd9f: shr rdi, 0x20
    rdi = t212;

    // 0x1804dcda3: shr rdi, cl
    rdi = t213;

    // 0x1804dcda6: xor rax, rdx
    rax = t214;

    // 0x1804dcda9: imul rax, r12
    rax = t215;

    // 0x1804dcdad: xor rdi, rsi
    rdi = t216;

    // 0x1804dcdb0: imul rdi, r9
    rdi = t217;

    // 0x1804dcdb4: xor rax, rdi
    rax = t218;

    // 0x1804dcdc1: xor rdx, rax
    rdx = t219;

    // 0x1804dcdce: mov rsi, rbx
    rsi = v13266;

    // 0x1804dcdd1: xor rsi, rax
    rsi = t220;

    // 0x1804dcdd4: imul rsi, rax
    rsi = t221;

    // 0x1804dcdd8: mov rcx, rsi
    rcx = v13423;

    // 0x1804dcddb: shr rcx, 0x3c
    rcx = t222;

    // 0x1804dcddf: mov r9, rsi
    r9 = v13423;

    // 0x1804dcde2: shr r9, 0x20
    r9 = t223;

    // 0x1804dcde6: shr r9, cl
    r9 = t224;

    // 0x1804dcde9: xor r9, rsi
    r9 = t225;

    // 0x1804dcdec: imul r9, rax
    r9 = t226;

    // 0x1804dcdf0: xor r9, rdi
    r9 = t227;

    // 0x1804dcdfd: xor rcx, r9
    rcx = t228;

    // 0x1804dce07: or rcx, rdx
    rcx = t229;

    // 0x1804dce0a: sete al
    rax = t230;

    // 0x1804dce17: mov rsi, rbx
    rsi = v13266;

    // 0x1804dce1a: xor rsi, rdx
    rsi = t231;

    // 0x1804dce1d: imul rsi, rdx
    rsi = t232;

    // 0x1804dce21: mov rcx, rsi
    rcx = v13510;

    // 0x1804dce24: shr rcx, 0x3c
    rcx = t233;

    // 0x1804dce28: mov r9, rsi
    r9 = v13510;

    // 0x1804dce2b: shr r9, 0x20
    r9 = t234;

    // 0x1804dce2f: shr r9, cl
    r9 = t235;

    // 0x1804dce32: xor r9, rsi
    r9 = t236;

    // 0x1804dce35: imul r9, rdx
    r9 = t237;

    // 0x1804dce39: xor r9, rdi
    r9 = t238;

    // 0x1804dce4c: sete r12b
    r12 = t239;

    // 0x1804dce50: and r12d, eax
    r12 = t240;

    // 0x1804dce53: imul r12, r14
    r12 = t241;

    // 0x1804dce57: add r12, rbx
    r12 = t242;

    // 0x1804dce5a: add r13, qword ptr [rbp - 0x70]
    r13 = v13154;

    // 0x1804dce5e: add r8, r12
    r8 = t243;

    // 0x1804dce61: sub r8, r15
    r8 = v13604;

    // 0x1804dce64: add r13, r15
    r13 = v13596;

    // 0x1804dce67: sub r8, r10
    r8 = v13612;

    // 0x1804dce6a: add r13, r10
    r13 = v13620;

    // 0x1804dce6d: mov r14, qword ptr [rbp - 0x18]
    r14 = v12756;

    // 0x1804dce75: add r13, r8
    r13 = v13636;

    // 0x1804dce97: mov rax, qword ptr [rbp - 0x150]
    rax = v10280;

    // 0x1804dce9e: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8788;

    // 0x1804dcebf: mov rax, qword ptr [rbp - 0x190]
    rax = v9166;

    // 0x1804dcec6: mov rdi, rax
    rdi = v13712;

    // 0x1804dcec9: imul rdi, rdx
    rdi = t244;

    // 0x1804dcecd: xor rcx, qword ptr [rbp - 0x30]
    rcx = t245;

    // 0x1804dced1: add rcx, rdi
    rcx = t246;

    // 0x1804dced8: sub rdi, rcx
    rdi = v13716;

    // 0x1804dcedb: add rsi, rdi
    rsi = t247;

    // 0x1804dceec: add r8, rdi
    r8 = t248;

    // 0x1804dceef: mov r13, qword ptr [rbp - 0x20]
    r13 = v11761;

    // 0x1804dcef7: sub r8, rsi
    r8 = v13761;

    // 0x1804dcf04: add rdi, r8
    rdi = t249;

    // 0x1804dcf11: imul r8, rax
    r8 = t250;

    // 0x1804dcf18: imul rdx, rax
    rdx = t251;

    // 0x1804dcf1c: sub rdx, rcx
    rdx = v13806;

    // 0x1804dcf1f: sub rdx, rsi
    rdx = v13810;

    // 0x1804dcf22: add rcx, r8
    rcx = v13795;

    // 0x1804dcf25: add rcx, rsi
    rcx = v13826;

    // 0x1804dcf28: mov rbx, qword ptr [rbp - 0x10]
    rbx = v12188;

    // 0x1804dcf30: sub rdx, rdi
    rdx = v13818;

    // 0x1804dcf33: add rcx, rdi
    rcx = v13834;

    // 0x1804dcf3a: add rcx, rdx
    rcx = v13856;

    // 0x1804dcf3d: mov rax, qword ptr [rbp - 0x198]
    rax = v9192;

    // 0x1804dcf44: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v11853;

    // 0x1804dcf4b: sub rax, rdx
    rax = v13876;

    // 0x1804dcf56: sub r12, rdx
    r12 = v13588;

    // 0x1804dcf59: add rdx, rax
    rdx = v13888;

    // 0x1804dcf5c: sub r12, rax
    r12 = v13892;

    // 0x1804dcf63: add r12, rdx
    r12 = v13900;

    // 0x1804dcf74: mov rax, qword ptr [rbp - 0x1a0]
    rax = v9205;

    // 0x1804dcf7b: imul r9, rax
    r9 = t252;

    // 0x1804dcf7f: mov rdx, r11
    rdx = v12720;

    // 0x1804dcf90: mov rsi, rdx
    rsi = v13940;

    // 0x1804dcf97: add rsi, r9
    rsi = v13934;

    // 0x1804dcf9e: mov r8, qword ptr [rbp - 0x178]
    r8 = v10130;

    // 0x1804dcfc7: imul r9, rax
    r9 = t253;

    // 0x1804dcfcb: add r9, rdx
    r9 = v13992;

    // 0x1804dcfce: add r15, r9
    r15 = t254;

    // 0x1804dcfd1: add r8, r9
    r8 = t255;

    // 0x1804dcfd8: mov r14, r13
    r14 = v13769;

    // 0x1804dcfdb: sub r8, r15
    r8 = v14012;

    // 0x1804dcfe8: add r9, r8
    r9 = t256;

    // 0x1804dcfeb: imul rax, rdi
    rax = t257;

    // 0x1804dcfef: sub rdx, r15
    rdx = v13960;

    // 0x1804dcff2: add rdx, rax
    rdx = v14044;

    // 0x1804dcff5: add r15, rsi
    r15 = v13952;

    // 0x1804dcff8: mov r8, rbx
    r8 = v13842;

    // 0x1804dcfff: sub rdx, r9
    rdx = v14056;

    // 0x1804dd002: add r15, r9
    r15 = v14064;

    // 0x1804dd005: mov r10, qword ptr [rbp - 0x18]
    r10 = v12756;

    // 0x1804dd00d: add r15, rdx
    r15 = v14086;

    // 0x1804dd010: mov rdx, qword ptr [rbp - 0x90]
    rdx = v9218;

    // 0x1804dd017: mov rax, qword ptr [rbp - 0x188]
    rax = v9755;

    // 0x1804dd01e: sub rdx, rax
    rdx = v14108;

    // 0x1804dd021: mov r13, qword ptr [rbp - 0x38]
    r13 = v12774;

    // 0x1804dd029: add rdx, rax
    rdx = v14110;

    // 0x1804dd033: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v9231;

    // 0x1804dd03a: mov r9, qword ptr [rbp - 0x120]
    r9 = v11432;

    // 0x1804dd041: sub rdi, r9
    rdi = v14145;

    // 0x1804dd044: mov rdx, r11
    rdx = v12720;

    // 0x1804dd04b: mov rax, qword ptr [rbp - 0x1c8]
    rax = v8820;

    // 0x1804dd052: sub rax, r9
    rax = v14163;

    // 0x1804dd055: sub rax, rdx
    rax = v14165;

    // 0x1804dd060: sub rdi, rsi
    rdi = v14149;

    // 0x1804dd063: add rsi, r9
    rsi = v14147;

    // 0x1804dd066: mov rbx, qword ptr [rbp - 0x98]
    rbx = v8893;

    // 0x1804dd06d: sub rbx, r9
    rbx = v14203;

    // 0x1804dd070: sub rbx, rdx
    rbx = v14205;

    // 0x1804dd073: sub rbx, rax
    rbx = v14213;

    // 0x1804dd076: mov rax, rdi
    rax = v14187;

    // 0x1804dd07d: add rsi, rax
    rsi = v14231;

    // 0x1804dd080: sub rbx, rax
    rbx = v14221;

    // 0x1804dd087: add rbx, rsi
    rbx = v14235;

    // 0x1804dd091: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9244;

    // 0x1804dd095: mov rax, qword ptr [rbp - 0xe8]
    rax = v9947;

    // 0x1804dd09c: sub rdx, rax
    rdx = v14274;

    // 0x1804dd0a3: add rdx, rax
    rdx = v14276;

    // 0x1804dd0aa: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9257;

    // 0x1804dd0ae: mov rax, qword ptr [rbp - 0x128]
    rax = v11449;

    // 0x1804dd0b5: sub rdx, rax
    rdx = v14309;

    // 0x1804dd0bc: add rdx, rax
    rdx = v14311;

    // 0x1804dd0cd: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v9283;

    // 0x1804dd0d4: sub r9, rdx
    r9 = v14348;

    // 0x1804dd0dc: mov rax, qword ptr [rbp - 0x1c0]
    rax = v9270;

    // 0x1804dd0e3: sbb rax, rsi
    rax = v14360;

    // 0x1804dd0f4: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v9395;

    // 0x1804dd108: mov r8, qword ptr [rbp - 0xc8]
    r8 = v8853;

    // 0x1804dd115: mov r13, qword ptr [rbp - 0x28]
    r13 = v8751;

    // 0x1804dd11f: mov bl, byte ptr [rbp - 1]
    rbx = t258;

    // 0x1804dd122: and bl, byte ptr [rbp - 2]
    rbx = t259;

    // 0x1804dd125: and bl, byte ptr [rbp - 3]
    rbx = t260;

    // 0x1804dd128: movzx edi, bl
    rdi = t261;

    // 0x1804dd139: mov r8, r9
    r8 = v14464;

    // 0x1804dd13c: mov rbx, r9
    rbx = v14464;

    // 0x1804dd13f: add r8, rdx
    r8 = v14346;

    // 0x1804dd142: mov r9, rax
    r9 = v14460;

    // 0x1804dd145: mov r10, rax
    r10 = v14460;

    // 0x1804dd14b: mov rax, qword ptr [rbp - 0xc0]
    rax = v8872;

    // 0x1804dd158: mov r14, rax
    r14 = v14501;

    // 0x1804dd15b: mov rdi, qword ptr [rbp - 0x1d0]
    rdi = v8945;

    // 0x1804dd162: sub rdi, rdx
    rdi = v14510;

    // 0x1804dd16f: sbb rax, rsi
    rax = v14520;

    // 0x1804dd172: sub rdi, rbx
    rdi = v14512;

    // 0x1804dd175: sbb rax, r10
    rax = v14522;

    // 0x1804dd19a: add rdx, r8
    rdx = v14472;

    // 0x1804dd1ae: mov rax, qword ptr [rbp - 0x88]
    rax = v9296;

    // 0x1804dd1c7: mov rsi, r11
    rsi = v14600;

    // 0x1804dd1ce: add rsi, r9
    rsi = v14596;

    // 0x1804dd1dd: add r8, r11
    r8 = v14620;

    // 0x1804dd1ea: mov rbx, qword ptr [rbp - 0x168]
    rbx = v10513;

    // 0x1804dd1f1: imul r9, rbx
    r9 = t262;

    // 0x1804dd1f5: add rbx, r8
    rbx = v14640;

    // 0x1804dd1f8: add r9, r8
    r9 = v14642;

    // 0x1804dd204: sub r11, rbx
    r11 = v14620;

    // 0x1804dd207: add r11, rax
    r11 = v14662;

    // 0x1804dd20a: sub r9, rbx
    r9 = v14654;

    // 0x1804dd212: sub r11, r9
    r11 = v14678;

    // 0x1804dd21a: add rbx, rsi
    rbx = v14612;

    // 0x1804dd21d: add rbx, r9
    rbx = v14694;

    // 0x1804dd220: add rbx, r11
    rbx = v14706;

    // 0x1804dd223: mov r10, qword ptr [rbp - 0x1d8]
    r10 = v9309;

    // 0x1804dd22a: mov rax, qword ptr [rbp - 0x1b0]
    rax = v9819;

    // 0x1804dd231: sub r10, rax
    r10 = v14734;

    // 0x1804dd239: add r10, rax
    r10 = v14736;

    // 0x1804dd23c: mov r9, qword ptr [rbp - 0x1e0]
    r9 = v9335;

    // 0x1804dd254: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v9322;

    // 0x1804dd26e: mov rax, qword ptr [rbp - 0x140]
    rax = v11886;

    // 0x1804dd275: or rax, qword ptr [rbp - 0x148]
    rax = t263;

    // 0x1804dd289: or rax, qword ptr [rbp - 0x130]
    rax = t264;

    // 0x1804dd290: mov rax, qword ptr [rbp - 0x180]
    rax = v8324;

    // 0x1804dd297: mov r13, qword ptr [rbp - 0x60]
    r13 = v12687;

    // 0x1804dd29e: mov r13, qword ptr [rbp - 0x58]
    r13 = v12796;

    // 0x1804dd2a6: mov r13, qword ptr [rbp - 0x78]
    r13 = v13131;

    // 0x1804dd2ae: mov r13, qword ptr [rbp - 0x80]
    r13 = v13650;

    // 0x1804dd2cb: mov rcx, qword ptr [rbp - 0x90]
    rcx = v14126;

    // 0x1804dd2d9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v14255;

    // 0x1804dd2e7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v14290;

    // 0x1804dd2f2: mov rcx, qword ptr [rbp - 0x68]
    rcx = v14325;

    // 0x1804dd312: mov r12, rax
    r12 = v14827;

    // 0x1804dd315: setne al
    rax = t265;

    // 0x1804dd318: or al, r9b
    rax = t266;

    // 0x1804dd31b: and al, r8b
    rax = t267;

    // 0x1804dd31e: movzx eax, al
    rax = t268;

    // 0x1804dd321: or rax, r14
    rax = v15019;

    // 0x1804dd328: mul rsi
    rax = t269;
    rdx = t270;

    // 0x1804dd32b: or rdx, r11
    rdx = v15033;

    // 0x1804dd32e: add rax, qword ptr [rbp - 0x1f8]
    rax = t271;

    // 0x1804dd335: adc rdx, qword ptr [rbp - 0x200]
    rdx = t272;

    // 0x1804dd35e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v11954;

    // 0x1804dd365: sub rax, rcx
    rax = v15093;

    // 0x1804dd368: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v11697;

    // 0x1804dd373: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v9101;

    // 0x1804dd37a: mov rdi, qword ptr [rbp - 0x138]
    rdi = v12079;

    // 0x1804dd381: add rdi, rdx
    rdi = t273;

    // 0x1804dd384: sub rdi, rcx
    rdi = v15115;

    // 0x1804dd387: add rcx, rax
    rcx = v15107;

    // 0x1804dd38a: sub rdi, rax
    rdi = v15123;

    // 0x1804dd397: add rax, rdi
    rax = t274;

    // 0x1804dd39a: mov r8, qword ptr [rbp - 0x10]
    r8 = v12188;

    // 0x1804dd3a2: add rax, rcx
    rax = v15131;

    // 0x1804dd3e3: add rdx, rcx
    rdx = v15219;

    // 0x1804dd3f8: mov r9, qword ptr [rbp - 0x100]
    r9 = v9140;

    // 0x1804dd418: mov r10, qword ptr [rbp - 0xf0]
    r10 = v11165;

    // 0x1804dd43b: add rcx, r10
    rcx = v15295;

    // 0x1804dd442: sub r10, rcx
    r10 = v15291;

    // 0x1804dd44f: lea rsi, [r10 + rdx]
    rsi = v15317;

    // 0x1804dd458: sub r10, rsi
    r10 = v15309;

    // 0x1804dd465: add rdi, r10
    rdi = v15333;

    // 0x1804dd473: sub r10, rdi
    r10 = v15325;

    // 0x1804dd480: add r8, r10
    r8 = v15363;

    // 0x1804dd488: sub r10, r8
    r10 = v15355;

    // 0x1804dd48b: add r10, rdx
    r10 = v15317;

    // 0x1804dd493: add rax, r9
    rax = v15252;

    // 0x1804dd496: add rax, rcx
    rax = v15397;

    // 0x1804dd499: add rax, rsi
    rax = v15405;

    // 0x1804dd49c: add rax, rdi
    rax = v15413;

    // 0x1804dd49f: add rax, r8
    rax = v15421;

    // 0x1804dd4a2: add rax, r10
    rax = v15429;

    // 0x1804dd4bd: pop rbp
    rbp = v8724;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v15231;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v15262;

    // 0x180390c4e: mov rsp, r12
    rsp = v14999;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t275;
    zmm0 = t276;
    zmm0 = t277;
    zmm0 = t278;
    zmm0 = t279;
    zmm0 = t280;

    // 0x180390c85: mov r12, rsp
    r12 = v16279;

    // 0x180b6d624: mov rsi, r10
    rsi = v16391;

    // 0x180b6d627: xor rsi, rdx
    rsi = v16393;

    // 0x180b6d62e: mov rcx, rsi
    rcx = v16404;

    // 0x180b6d635: mov r9, rsi
    r9 = v16404;

    // 0x180b6d649: mov r8, r10
    r8 = v16391;

    // 0x180b6d64c: xor r8, rdi
    r8 = v16433;

    // 0x180b6d653: mov rcx, r8
    rcx = v16444;

    // 0x180b6d65a: mov rax, r8
    rax = v16444;

    // 0x180b6d664: mov rcx, r9
    rcx = v16426;

    // 0x180b6d694: mov rsi, r10
    rsi = v16391;

    // 0x180b6d697: xor rsi, rdx
    rsi = v16525;

    // 0x180b6d69e: mov rcx, rsi
    rcx = v16536;

    // 0x180b6d6a5: mov rdi, rsi
    rdi = v16536;

    // 0x180b6d6d0: mov rdi, r10
    rdi = v16391;

    // 0x180b6d6d3: xor rdi, rdx
    rdi = v16592;

    // 0x180b6d6da: mov rcx, rdi
    rcx = v16603;

    // 0x180b6d6e1: mov r8, rdi
    r8 = v16603;

    // 0x180b6d714: mov rdi, r10
    rdi = v16391;

    // 0x180b6d717: xor rdi, rsi
    rdi = v16675;

    // 0x180b6d71e: mov rcx, rdi
    rcx = v16686;

    // 0x180b6d725: mov r8, rdi
    r8 = v16686;

    // 0x180b6d72f: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v16332;

    // 0x180b6d780: mov r13, rcx
    r13 = v16794;

    // 0x180b6d79c: mov rdi, rbx
    rdi = v16790;

    // 0x180b6d79f: xor rdi, rdx
    rdi = v16816;

    // 0x180b6d7a6: mov rcx, rdi
    rcx = v16827;

    // 0x180b6d7ad: mov rsi, rdi
    rsi = v16827;

    // 0x180b6d7b7: sub r11, r9
    r11 = v16814;

    // 0x180b6d7cb: mov r8, rbx
    r8 = v16790;

    // 0x180b6d7ce: xor r8, rdi
    r8 = v16875;

    // 0x180b6d7d5: mov rcx, r8
    rcx = v16886;

    // 0x180b6d7dc: mov rdx, r8
    rdx = v16886;

    // 0x180b6d807: mov r8, rbx
    r8 = v16790;

    // 0x180b6d80a: xor r8, rsi
    r8 = v16942;

    // 0x180b6d811: mov rcx, r8
    rcx = v16953;

    // 0x180b6d818: mov r14, r8
    r14 = v16953;

    // 0x180b6d822: imul r11, r13
    r11 = v16856;

    // 0x180b6d84e: mov r8, rbx
    r8 = v16790;

    // 0x180b6d851: xor r8, rdi
    r8 = v17022;

    // 0x180b6d858: mov rcx, r8
    rcx = v17033;

    // 0x180b6d85f: mov r14, r8
    r14 = v17033;

    // 0x180b6d866: shr r14, cl
    r14 = v17048;

    // 0x180b6d889: mov r8, rsi
    r8 = v17104;

    // 0x180b6d899: xor rbx, rsi
    rbx = v17110;

    // 0x180b6d8a0: mov rcx, rbx
    rcx = v17119;

    // 0x180b6d8a7: mov rdi, rbx
    rdi = v17119;

    // 0x180b6d8b1: mov rcx, r8
    rcx = v17106;

    // 0x180b6d8c5: add r11, r9
    r11 = v16982;

    // 0x180b6d8f3: mov r14, rcx
    r14 = v17233;

    // 0x180b6d900: mov rdi, r10
    rdi = v16391;

    // 0x180b6d903: xor rdi, rsi
    rdi = v17246;

    // 0x180b6d90a: mov rcx, rdi
    rcx = v17257;

    // 0x180b6d911: mov rax, rdi
    rax = v17257;

    // 0x180b6d91b: add r9, r11
    r9 = v17186;

    // 0x180b6d92f: mov rdi, r10
    rdi = v16391;

    // 0x180b6d932: xor rdi, rsi
    rdi = v17305;

    // 0x180b6d939: mov rcx, rdi
    rcx = v17316;

    // 0x180b6d940: mov r11, rdi
    r11 = v17316;

    // 0x180b6d96b: mov r11, r10
    r11 = v16391;

    // 0x180b6d96e: xor r11, rsi
    r11 = v17372;

    // 0x180b6d975: mov rcx, r11
    rcx = v17383;

    // 0x180b6d97c: mov rbx, r11
    rbx = v17383;

    // 0x180b6d9aa: mov rdi, r10
    rdi = v16391;

    // 0x180b6d9ad: xor rdi, r11
    rdi = v17446;

    // 0x180b6d9b4: mov rcx, rdi
    rcx = v17457;

    // 0x180b6d9bb: mov rbx, rdi
    rbx = v17457;

    // 0x180b6d9dd: imul r8, rdx
    r8 = v17508;

    // 0x180b6da0f: xor r10, rdx
    r10 = v17574;

    // 0x180b6da16: mov rcx, r10
    rcx = v17583;

    // 0x180b6da1d: mov rsi, r10
    rsi = v17583;

    // 0x180b6da5c: mov r14, r15
    r14 = v16715;

    // 0x180b6da70: mov r10, r13
    r10 = v17605;

    // 0x180b6da73: xor r10, rax
    r10 = v17683;

    // 0x180b6da7a: mov rcx, r10
    rcx = v17694;

    // 0x180b6da81: mov rdx, r10
    rdx = v17694;

    // 0x180b6da9c: mov r11, r13
    r11 = v17605;

    // 0x180b6da9f: xor r11, r10
    r11 = v17734;

    // 0x180b6daa6: mov rcx, r11
    rcx = v17745;

    // 0x180b6daad: mov rax, r11
    rax = v17745;

    // 0x180b6dacb: mov r11, r13
    r11 = v17605;

    // 0x180b6dace: xor r11, r10
    r11 = v17792;

    // 0x180b6dad5: mov rcx, r11
    rcx = v17803;

    // 0x180b6dadc: mov rbx, r11
    rbx = v17803;

    // 0x180b6db1d: lea r15, [r8 + rbp]
    r15 = v17516;

    // 0x180b6db31: imul rdx, r11
    rdx = v17913;

    // 0x180b6db45: mov r11, r13
    r11 = v17605;

    // 0x180b6db48: xor r11, r10
    r11 = v17934;

    // 0x180b6db4f: mov rcx, r11
    rcx = v17945;

    // 0x180b6db56: mov rdi, r12
    rdi = v16288;

    // 0x180b6db59: mov r12, r11
    r12 = v17945;

    // 0x180b6db84: mov rbx, r10
    rbx = v18018;

    // 0x180b6db95: xor r13, r10
    r13 = v18024;

    // 0x180b6db9c: mov rcx, r13
    rcx = v18033;

    // 0x180b6dba3: mov r11, r13
    r11 = v18033;

    // 0x180b6dbc4: mov rcx, qword ptr [rdi]
    rcx = v16311;

    // 0x180b6dbc7: mov r12, rdi
    r12 = v17958;

    // 0x180b6dbcf: sub r11, rbp
    r11 = v18106;

    // 0x180b6dbf9: add rcx, rax
    rcx = v18177;

    // 0x180b6dc1b: mov rdx, qword ptr [rsp + 0x50]
    rdx = v17150;

    // 0x180b6dc20: mov rax, rdx
    rax = v18223;

    // 0x180b6dc23: mov r11, qword ptr [rsp + 0x60]
    r11 = v16794;

    // 0x180b6dc28: or rax, r11
    rax = v18227;

    // 0x180b6dc39: mov r13, qword ptr [rsp + 0x68]
    r13 = v16749;

    // 0x180b6dc4c: add rsi, r14
    rsi = v18255;

    // 0x180b6dc4f: imul rsi, rax
    rsi = v18257;

    // 0x180b6dc68: mov rcx, qword ptr [rsp + 0x58]
    rcx = v17479;

    // 0x180b6dc6d: imul rsi, rcx
    rsi = v18290;

    // 0x180b6dc86: mov r15, qword ptr [rsp + 0x38]
    r15 = v17556;

    // 0x180b6dc94: or r15, rcx
    r15 = v18298;

    // 0x180b6dc97: or r11, r13
    r11 = v18227;

    // 0x180b6dc9a: or r11, rdx
    r11 = v18357;

    // 0x180b6dc9d: mov rax, qword ptr [rdi + 0x78]
    rax = v14868;

    // 0x180b6dca1: mov r9, qword ptr [rdi + 0x80]
    r9 = v13868;

    // 0x180b6dca8: mov rsi, qword ptr [rdi + 0xa0]
    rsi = v2055;

    // 0x180b6dccb: mov rdx, qword ptr [rsp + 8]
    rdx = v18185;

    // 0x180b6dcd3: xor rbx, qword ptr [rdi + 0x120]
    rbx = v18215;

    // 0x180b6dcda: sub rax, rbx
    rax = t281;

    // 0x180b6dcdd: mov rdx, rax
    rdx = v18405;

    // 0x180b6dce4: sub rsi, rbx
    rsi = t282;

    // 0x180b6dcea: imul r11, rsi
    r11 = v18419;

    // 0x180b6dcee: sub rsi, rdx
    rsi = v18419;

    // 0x180b6dcf1: imul rsi, qword ptr [rsp]
    rsi = v18438;

    // 0x180b6dcf6: add rsi, rdx
    rsi = v18446;

    // 0x180b6dcf9: mov rdi, qword ptr [rsp + 0x28]
    rdi = v18062;

    // 0x180b6dcfe: or rdi, qword ptr [rsp + 0x48]
    rdi = v17888;

    // 0x180b6dd03: mov rdx, rcx
    rdx = v18379;

    // 0x180b6dd06: sub rdx, rsi
    rdx = t283;

    // 0x180b6dd09: sub rax, rsi
    rax = t284;

    // 0x180b6dd0c: add rsi, rbx
    rsi = t285;

    // 0x180b6dd0f: sub rdx, rbx
    rdx = t286;

    // 0x180b6dd12: imul rdx, r15
    rdx = v18493;

    // 0x180b6dd16: add rsi, rdx
    rsi = t287;

    // 0x180b6dd19: sub rax, rdx
    rax = t288;

    // 0x180b6dd1c: imul rax, rdi
    rax = v18513;

    // 0x180b6dd20: add rax, rsi
    rax = t289;

    // 0x180b6dd44: sub r9, rcx
    r9 = v18373;

    // 0x180b6dd59: add rcx, r13
    rcx = v18577;

    // 0x180b6dd5c: sub rbp, rcx
    rbp = v18377;

    // 0x180b6dd62: imul rdx, qword ptr [rsp]
    rdx = v18597;

    // 0x180b6dd67: sub r8, rcx
    r8 = v18381;

    // 0x180b6dd6d: imul r8, r15
    r8 = v18617;

    // 0x180b6dd71: add rcx, rdx
    rcx = v18605;

    // 0x180b6dd74: add rdx, r13
    rdx = v18605;

    // 0x180b6dd77: sub r9, rdx
    r9 = t290;

    // 0x180b6dd7d: sub r9, r8
    r9 = t291;

    // 0x180b6dd80: imul r9, rdi
    r9 = v18661;

    // 0x180b6dd84: add r9, rcx
    r9 = v18669;

    // 0x180b6dd92: sub r10, r11
    r10 = t292;

    // 0x180b6dd95: imul r10, rdi
    r10 = v18700;

    // 0x180b6dd99: add r10, r11
    r10 = t293;

    // 0x180b6dd9c: add r10, rbx
    r10 = t294;

    // 0x180b6ddc3: mov rsi, qword ptr [rsp + 0x10]
    rsi = v18335;

    // 0x180b6ddc8: sub r14, rsi
    r14 = v18315;

    // 0x180b6ddd8: imul rcx, rdi
    rcx = v18780;

    // 0x180b6ddeb: add rax, rsi
    rax = v18808;

    // 0x180b6de07: pop rbp
    rbp = v15471;

    // 0x1803f8d33: mov rsp, r12
    rsp = v18116;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = 0x0;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14855;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v18525;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v18673;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v18720;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = 0x0;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v14100;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = 0x0;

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
    rax = 0x0;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = 0x0;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t275;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803f8d43: ret
    rsp = 0x7fff001ff3d0;

    // 0x1803f3c58: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x3c;
    *(uint64_t*)0x7fff001fee38 = 0x1803f3c5d;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t295;
    *(uint8_t*)0x7fff001fee4e = t296;
    *(uint8_t*)0x7fff001fee4d = t297;
    *(uint8_t*)0x7fff001fee4c = t298;
    *(uint8_t*)0x7fff001fee4b = t299;
    *(uint8_t*)0x7fff001fee4a = t300;
    *(uint8_t*)0x7fff001fee49 = t301;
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
    *(uint8_t*)0x7fff001fee7f = t302;
    *(uint8_t*)0x7fff001fee7e = t303;
    *(uint8_t*)0x7fff001fee7d = t304;
    *(uint8_t*)0x7fff001fee7c = t305;
    *(uint8_t*)0x7fff001fee7b = t306;
    *(uint8_t*)0x7fff001fee7a = t307;
    *(uint8_t*)0x7fff001fee79 = t308;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t309;
    *(uint8_t*)0x7fff001fee26 = t310;
    *(uint8_t*)0x7fff001fee25 = t311;
    *(uint8_t*)0x7fff001fee24 = t312;
    *(uint8_t*)0x7fff001fee23 = t313;
    *(uint8_t*)0x7fff001fee22 = t314;
    *(uint8_t*)0x7fff001fee21 = t315;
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
    *(uint8_t*)0x7fff001feebf = t316;
    *(uint8_t*)0x7fff001feebe = t317;
    *(uint8_t*)0x7fff001feebd = t318;
    *(uint8_t*)0x7fff001feebc = t319;
    *(uint8_t*)0x7fff001feebb = t320;
    *(uint8_t*)0x7fff001feeba = t321;
    *(uint8_t*)0x7fff001feeb9 = t322;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t323;
    *(uint8_t*)0x7fff001feec6 = t324;
    *(uint8_t*)0x7fff001feec5 = t325;
    *(uint8_t*)0x7fff001feec4 = t326;
    *(uint8_t*)0x7fff001feec3 = t327;
    *(uint8_t*)0x7fff001feec2 = t328;
    *(uint8_t*)0x7fff001feec1 = t329;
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
    *(uint8_t*)0x7fff001feee7 = t330;
    *(uint8_t*)0x7fff001feee6 = t331;
    *(uint8_t*)0x7fff001feee5 = t332;
    *(uint8_t*)0x7fff001feee4 = t333;
    *(uint8_t*)0x7fff001feee3 = t334;
    *(uint8_t*)0x7fff001feee2 = t335;
    *(uint8_t*)0x7fff001feee1 = t336;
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
    *(uint8_t*)0x7fff001feeff = t337;
    *(uint8_t*)0x7fff001feefe = t338;
    *(uint8_t*)0x7fff001feefd = t339;
    *(uint8_t*)0x7fff001feefc = t340;
    *(uint8_t*)0x7fff001feefb = t341;
    *(uint8_t*)0x7fff001feefa = t342;
    *(uint8_t*)0x7fff001feef9 = t343;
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
    *(uint8_t*)0x7fff001fef0f = t344;
    *(uint8_t*)0x7fff001fef0e = t345;
    *(uint8_t*)0x7fff001fef0d = t346;
    *(uint8_t*)0x7fff001fef0c = t347;
    *(uint8_t*)0x7fff001fef0b = t348;
    *(uint8_t*)0x7fff001fef0a = t349;
    *(uint8_t*)0x7fff001fef09 = t350;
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
    *(uint8_t*)0x7fff001fef37 = t351;
    *(uint8_t*)0x7fff001fef36 = t352;
    *(uint8_t*)0x7fff001fef35 = t353;
    *(uint8_t*)0x7fff001fef34 = t354;
    *(uint8_t*)0x7fff001fef33 = t355;
    *(uint8_t*)0x7fff001fef32 = t356;
    *(uint8_t*)0x7fff001fef31 = t357;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t358;
    *(uint8_t*)0x7fff001fef66 = t359;
    *(uint8_t*)0x7fff001fef65 = t360;
    *(uint8_t*)0x7fff001fef64 = t361;
    *(uint8_t*)0x7fff001fef63 = t362;
    *(uint8_t*)0x7fff001fef62 = t363;
    *(uint8_t*)0x7fff001fef61 = t364;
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
    *(uint8_t*)0x7fff001fef7f = t365;
    *(uint8_t*)0x7fff001fef7e = t366;
    *(uint8_t*)0x7fff001fef7d = t367;
    *(uint8_t*)0x7fff001fef7c = t368;
    *(uint8_t*)0x7fff001fef7b = t369;
    *(uint8_t*)0x7fff001fef7a = t370;
    *(uint8_t*)0x7fff001fef79 = t371;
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
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t372;
    *(uint8_t*)0x7fff001fefbe = t373;
    *(uint8_t*)0x7fff001fefbd = t374;
    *(uint8_t*)0x7fff001fefbc = t375;
    *(uint8_t*)0x7fff001fefbb = t376;
    *(uint8_t*)0x7fff001fefba = t377;
    *(uint8_t*)0x7fff001fefb9 = t378;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803f3c67: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18006f552: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18006f563: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18132cff2: push rbp
    *(uint8_t*)0x7fff001fee37 = t372;
    *(uint8_t*)0x7fff001fee36 = t373;
    *(uint8_t*)0x7fff001fee35 = t374;
    *(uint8_t*)0x7fff001fee34 = t375;
    *(uint8_t*)0x7fff001fee33 = t376;
    *(uint8_t*)0x7fff001fee32 = t377;
    *(uint8_t*)0x7fff001fee31 = t378;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18132d001: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x18132d008: mov eax, dword ptr [r12 + 8]
    *(bytes<0>*)<sym> = t379;

    // 0x18132d00d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t380;
    *(uint8_t*)0x7fff001fedfe = t381;
    *(uint8_t*)0x7fff001fedfd = t382;
    *(uint8_t*)0x7fff001fedfc = t383;
    *(uint8_t*)0x7fff001fedfb = t299;
    *(uint8_t*)0x7fff001fedfa = t300;
    *(uint8_t*)0x7fff001fedf9 = t301;
    *(uint64_t*)0x7fff001fedf8 = v2806;

    // 0x18132d016: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t384;
    *(uint8_t*)0x7fff001fedce = t385;
    *(uint8_t*)0x7fff001fedcd = t386;
    *(uint8_t*)0x7fff001fedcc = t387;
    *(uint8_t*)0x7fff001fedcb = t388;
    *(uint8_t*)0x7fff001fedca = t389;
    *(uint8_t*)0x7fff001fedc9 = t390;
    *(uint64_t*)0x7fff001fedc8 = v2819;

    // 0x18132d041: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xfec130fb3ea29cdf;

    // 0x18132d054: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xfec130fb3ea29ce0;

    // 0x18132d05a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2876;

    // 0x18132d080: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v2919;

    // 0x18132d091: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2832;

    // 0x18132d0a8: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v2834;

    // 0x18132d0ac: mov qword ptr [rbp - 0x158], r12
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x18132d0bb: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t391;
    *(uint8_t*)0x7fff001fed8e = t392;
    *(uint8_t*)0x7fff001fed8d = t393;
    *(uint8_t*)0x7fff001fed8c = t394;
    *(uint8_t*)0x7fff001fed8b = t395;
    *(uint8_t*)0x7fff001fed8a = t396;
    *(uint8_t*)0x7fff001fed89 = t397;
    *(uint64_t*)0x7fff001fed88 = v2998;

    // 0x18132d0c7: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t398;
    *(uint8_t*)0x7fff001fed0e = t399;
    *(uint8_t*)0x7fff001fed0d = t400;
    *(uint8_t*)0x7fff001fed0c = t401;
    *(uint8_t*)0x7fff001fed0b = t402;
    *(uint8_t*)0x7fff001fed0a = t403;
    *(uint8_t*)0x7fff001fed09 = t404;
    *(uint64_t*)0x7fff001fed08 = v3017;

    // 0x18132d0d6: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t405;
    *(uint8_t*)0x7fff001fed06 = t406;
    *(uint8_t*)0x7fff001fed05 = t407;
    *(uint8_t*)0x7fff001fed04 = t408;
    *(uint8_t*)0x7fff001fed03 = t409;
    *(uint8_t*)0x7fff001fed02 = t410;
    *(uint8_t*)0x7fff001fed01 = t411;
    *(uint64_t*)0x7fff001fed00 = v3030;

    // 0x18132d0e5: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t412;
    *(uint8_t*)0x7fff001fecf6 = t413;
    *(uint8_t*)0x7fff001fecf5 = t414;
    *(uint8_t*)0x7fff001fecf4 = t415;
    *(uint8_t*)0x7fff001fecf3 = t416;
    *(uint8_t*)0x7fff001fecf2 = t417;
    *(uint8_t*)0x7fff001fecf1 = t418;
    *(uint64_t*)0x7fff001fecf0 = v3043;

    // 0x18132d0f4: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v3056;

    // 0x18132d103: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t419;
    *(uint8_t*)0x7fff001fed96 = t420;
    *(uint8_t*)0x7fff001fed95 = t421;
    *(uint8_t*)0x7fff001fed94 = t422;
    *(uint8_t*)0x7fff001fed93 = t423;
    *(uint8_t*)0x7fff001fed92 = t424;
    *(uint8_t*)0x7fff001fed91 = t425;
    *(uint64_t*)0x7fff001fed90 = v3069;

    // 0x18132d112: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t426;
    *(uint8_t*)0x7fff001fecfe = t427;
    *(uint8_t*)0x7fff001fecfd = t428;
    *(uint8_t*)0x7fff001fecfc = t429;
    *(uint8_t*)0x7fff001fecfb = t430;
    *(uint8_t*)0x7fff001fecfa = t431;
    *(uint8_t*)0x7fff001fecf9 = t432;
    *(uint64_t*)0x7fff001fecf8 = v3082;

    // 0x18132d121: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3095;

    // 0x18132d12d: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t433;
    *(uint8_t*)0x7fff001fece6 = t434;
    *(uint8_t*)0x7fff001fece5 = t435;
    *(uint8_t*)0x7fff001fece4 = t436;
    *(uint8_t*)0x7fff001fece3 = t437;
    *(uint8_t*)0x7fff001fece2 = t438;
    *(uint8_t*)0x7fff001fece1 = t439;
    *(uint64_t*)0x7fff001fece0 = v3108;

    // 0x18132d270: mov dword ptr [rbp - 0x3c], ebx
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x18132d278: mov dword ptr [rbp - 0x40], ebx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x18132d28d: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v3437;

    // 0x18132d2a9: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x10;

    // 0x18132d2b9: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18132d2d0: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v3428;

    // 0x18132d2d7: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18132d30f: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3731;

    // 0x18132d350: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3786;

    // 0x18132d35b: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3816;

    // 0x18132d361: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18132d382: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18132d38d: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18132d3e0: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3993;

    // 0x18132d4bc: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v3478;

    // 0x18132d4d6: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18132d4e2: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18132d501: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v4352;

    // 0x18132d508: cmp edi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x1;

    // 0x18132d510: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v4380;

    // 0x18132d519: cmp edi, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18132d5ac: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t440;
    *(uint8_t*)0x7fff001fee06 = t441;
    *(uint8_t*)0x7fff001fee05 = t442;
    *(uint8_t*)0x7fff001fee04 = t443;
    *(uint8_t*)0x7fff001fee03 = t444;
    *(uint8_t*)0x7fff001fee02 = t445;
    *(uint8_t*)0x7fff001fee01 = t446;
    *(uint64_t*)0x7fff001fee00 = v4575;

    // 0x18132d5e2: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t447;
    *(uint8_t*)0x7fff001fee0e = t448;
    *(uint8_t*)0x7fff001fee0d = t449;
    *(uint8_t*)0x7fff001fee0c = t450;
    *(uint8_t*)0x7fff001fee0b = t451;
    *(uint8_t*)0x7fff001fee0a = t452;
    *(uint8_t*)0x7fff001fee09 = t453;
    *(uint64_t*)0x7fff001fee08 = v4571;

    // 0x18132d604: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v4703;

    // 0x18132d62f: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v4748;

    // 0x18132d69f: and edi, r14d
    *(bytes<0>*)<sym> = t454;

    // 0x18132d6a6: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t455;
    *(uint8_t*)0x7fff001fee1e = t456;
    *(uint8_t*)0x7fff001fee1d = t457;
    *(uint8_t*)0x7fff001fee1c = t458;
    *(uint8_t*)0x7fff001fee1b = t459;
    *(uint8_t*)0x7fff001fee1a = t460;
    *(uint8_t*)0x7fff001fee19 = t461;
    *(uint64_t*)0x7fff001fee18 = v4877;

    // 0x18132d6da: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4921;

    // 0x18132d6e5: cmp r8d, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x18132d704: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18132d770: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v5155;

    // 0x18132d803: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t462;
    *(uint8_t*)0x7fff001fed66 = t463;
    *(uint8_t*)0x7fff001fed65 = t464;
    *(uint8_t*)0x7fff001fed64 = t465;
    *(uint8_t*)0x7fff001fed63 = t466;
    *(uint8_t*)0x7fff001fed62 = t467;
    *(uint8_t*)0x7fff001fed61 = t468;
    *(uint64_t*)0x7fff001fed60 = v5245;

    // 0x18132d82c: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t469;
    *(uint8_t*)0x7fff001fed5e = t470;
    *(uint8_t*)0x7fff001fed5d = t471;
    *(uint8_t*)0x7fff001fed5c = t472;
    *(uint8_t*)0x7fff001fed5b = t473;
    *(uint8_t*)0x7fff001fed5a = t474;
    *(uint8_t*)0x7fff001fed59 = t475;
    *(uint64_t*)0x7fff001fed58 = v5301;

    // 0x18132d881: cmp r9, rcx
    *(bytes<0>*)<sym> = t476;

    // 0x18132d88c: and ecx, eax
    *(bytes<0>*)<sym> = t477;

    // 0x18132d88e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t478;
    *(uint8_t*)0x7fff001fee26 = t479;
    *(uint8_t*)0x7fff001fee25 = t480;
    *(uint8_t*)0x7fff001fee24 = t481;
    *(uint8_t*)0x7fff001fee23 = t482;
    *(uint8_t*)0x7fff001fee22 = t483;
    *(uint8_t*)0x7fff001fee21 = t484;
    *(uint64_t*)0x7fff001fee20 = v5490;

    // 0x18132d951: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v5720;

    // 0x18132d966: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t485;
    *(uint8_t*)0x7fff001fedde = t486;
    *(uint8_t*)0x7fff001feddd = t487;
    *(uint8_t*)0x7fff001feddc = t488;
    *(uint8_t*)0x7fff001feddb = t489;
    *(uint8_t*)0x7fff001fedda = t490;
    *(uint8_t*)0x7fff001fedd9 = t491;
    *(uint64_t*)0x7fff001fedd8 = v5737;

    // 0x18132d9c0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x45a2283f24c6f90b;

    // 0x18132d9d0: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5854;

    // 0x18132da2b: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v5967;

    // 0x18132da40: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t492;
    *(uint8_t*)0x7fff001fed4e = t493;
    *(uint8_t*)0x7fff001fed4d = t494;
    *(uint8_t*)0x7fff001fed4c = t495;
    *(uint8_t*)0x7fff001fed4b = t496;
    *(uint8_t*)0x7fff001fed4a = t497;
    *(uint8_t*)0x7fff001fed49 = t498;
    *(uint64_t*)0x7fff001fed48 = v5996;

    // 0x18132da8b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6075;

    // 0x18132db5c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6305;

    // 0x18132db64: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v6323;

    // 0x18132db6e: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v6338;

    // 0x18132dbac: mov qword ptr [r13 + rcx], r12
    *(uint8_t*)0x7fff001fed77 = t499;
    *(uint8_t*)0x7fff001fed76 = t500;
    *(uint8_t*)0x7fff001fed75 = t501;
    *(uint8_t*)0x7fff001fed74 = t502;
    *(uint8_t*)0x7fff001fed73 = t503;
    *(uint8_t*)0x7fff001fed72 = t504;
    *(uint8_t*)0x7fff001fed71 = t505;
    *(uint64_t*)0x7fff001fed70 = v6402;

    // 0x18132dbcb: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6442;

    // 0x18132dbdf: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6466;

    // 0x18132dcb1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6747;

    // 0x18132dcea: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18132dcf2: cmp eax, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18132dd0d: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18132dd23: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18132dd61: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18132dd69: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18132dd93: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18132de30: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t506;
    *(uint8_t*)0x7fff001fedfe = t507;
    *(uint8_t*)0x7fff001fedfd = t508;
    *(uint8_t*)0x7fff001fedfc = t509;
    *(uint8_t*)0x7fff001fedfb = t510;
    *(uint8_t*)0x7fff001fedfa = t511;
    *(uint8_t*)0x7fff001fedf9 = t512;
    *(uint64_t*)0x7fff001fedf8 = v7366;

    // 0x18132de52: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v7398;

    // 0x18132ded0: cmp ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x28;

    // 0x18132dee7: cmp r8d, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18132df52: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v7226;

    // 0x18132df94: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7536;

    // 0x18132e106: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8326;

    // 0x18132e10e: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t513;
    *(uint8_t*)0x7fff001fee7e = t514;
    *(uint8_t*)0x7fff001fee7d = t515;
    *(uint8_t*)0x7fff001fee7c = t516;
    *(uint8_t*)0x7fff001fee7b = t517;
    *(uint8_t*)0x7fff001fee7a = t518;
    *(uint8_t*)0x7fff001fee79 = t519;
    *(uint64_t*)0x7fff001fee78 = v8339;

    // 0x18132e113: mov qword ptr [r12 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t520;
    *(uint8_t*)0x7fff001feebe = t521;
    *(uint8_t*)0x7fff001feebd = t522;
    *(uint8_t*)0x7fff001feebc = t523;
    *(uint8_t*)0x7fff001feebb = t524;
    *(uint8_t*)0x7fff001feeba = t525;
    *(uint8_t*)0x7fff001feeb9 = t526;
    *(uint64_t*)0x7fff001feeb8 = v7538;

    // 0x18132e118: mov qword ptr [r12 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t527;
    *(uint8_t*)0x7fff001feec6 = t528;
    *(uint8_t*)0x7fff001feec5 = t529;
    *(uint8_t*)0x7fff001feec4 = t530;
    *(uint8_t*)0x7fff001feec3 = t531;
    *(uint8_t*)0x7fff001feec2 = t532;
    *(uint8_t*)0x7fff001feec1 = t533;
    *(uint64_t*)0x7fff001feec0 = v7850;

    // 0x18132e120: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t534;
    *(uint8_t*)0x7fff001fef0e = t535;
    *(uint8_t*)0x7fff001fef0d = t536;
    *(uint8_t*)0x7fff001fef0c = t537;
    *(uint8_t*)0x7fff001fef0b = t538;
    *(uint8_t*)0x7fff001fef0a = t539;
    *(uint8_t*)0x7fff001fef09 = t540;
    *(uint64_t*)0x7fff001fef08 = v8033;

    // 0x18132e128: mov qword ptr [r12 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t541;
    *(uint8_t*)0x7fff001fef66 = t542;
    *(uint8_t*)0x7fff001fef65 = t543;
    *(uint8_t*)0x7fff001fef64 = t544;
    *(uint8_t*)0x7fff001fef63 = t545;
    *(uint8_t*)0x7fff001fef62 = t546;
    *(uint8_t*)0x7fff001fef61 = t547;
    *(uint64_t*)0x7fff001fef60 = v8225;

    // 0x18132e130: mov qword ptr [r12 + 0x170], r11
    *(uint64_t*)0x7fff001fefb0 = v8285;

    // 0x18132e197: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t548;
    *(uint8_t*)0x7fff001fefbe = t549;
    *(uint8_t*)0x7fff001fefbd = t550;
    *(uint8_t*)0x7fff001fefbc = t551;
    *(uint8_t*)0x7fff001fefbb = t552;
    *(uint8_t*)0x7fff001fefba = t553;
    *(uint8_t*)0x7fff001fefb9 = t554;
    *(uint64_t*)0x7fff001fefb8 = v8488;

    // 0x18132e1eb: mov qword ptr [r12 + 0x198], r8
    *(uint64_t*)0x7fff001fefd8 = v8565;

    // 0x1804dbdaf: push rbp
    *(uint8_t*)0x7fff001fee37 = t555;
    *(uint8_t*)0x7fff001fee36 = t556;
    *(uint8_t*)0x7fff001fee35 = t557;
    *(uint8_t*)0x7fff001fee34 = t558;
    *(uint8_t*)0x7fff001fee33 = t559;
    *(uint8_t*)0x7fff001fee32 = t560;
    *(uint8_t*)0x7fff001fee31 = t561;
    *(uint64_t*)0x7fff001fee30 = v8724;

    // 0x1804dbdcc: cmp r11, rax
    *(bytes<0>*)<sym> = 0x90abae3f602ec873;

    // 0x1804dbdcf: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1804dbddf: cmp r11, rax
    *(bytes<0>*)<sym> = 0x90abae3f602ec874;

    // 0x1804dbdfd: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v8792;

    // 0x1804dbe11: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x63;
    *(uint8_t*)0x7fff001fec6e = 0xa0;
    *(uint8_t*)0x7fff001fec6d = 0x69;
    *(uint8_t*)0x7fff001fec6c = 0x7f;
    *(uint8_t*)0x7fff001fec6b = 0xe0;
    *(uint8_t*)0x7fff001fec6a = 0xd4;
    *(uint8_t*)0x7fff001fec69 = 0xd8;
    *(uint64_t*)0x7fff001fec68 = v8820;

    // 0x1804dbe36: cmp r11, rax
    *(bytes<0>*)<sym> = 0x69e9e0490b7d10f0;

    // 0x1804dbe5a: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v8893;

    // 0x1804dbe88: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0xbd;
    *(uint8_t*)0x7fff001fec66 = 0xb5;
    *(uint8_t*)0x7fff001fec65 = 0xaf;
    *(uint8_t*)0x7fff001fec64 = 0xeb;
    *(uint8_t*)0x7fff001fec63 = 0xf9;
    *(uint8_t*)0x7fff001fec62 = 0xa2;
    *(uint8_t*)0x7fff001fec61 = 0x69;
    *(uint64_t*)0x7fff001fec60 = v8945;

    // 0x1804dbe95: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x58;
    *(uint8_t*)0x7fff001fec46 = 0x58;
    *(uint8_t*)0x7fff001fec45 = 0x42;
    *(uint8_t*)0x7fff001fec44 = 0xc7;
    *(uint8_t*)0x7fff001fec43 = 0xe9;
    *(uint8_t*)0x7fff001fec42 = 0xbe;
    *(uint8_t*)0x7fff001fec41 = 0xde;
    *(uint64_t*)0x7fff001fec40 = v8936;

    // 0x1804dbee4: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = 0x74;
    *(uint8_t*)0x7fff001fec3e = 0x1f;
    *(uint8_t*)0x7fff001fec3d = 0xca;
    *(uint8_t*)0x7fff001fec3c = 0x83;
    *(uint8_t*)0x7fff001fec3b = 0x20;
    *(uint8_t*)0x7fff001fec3a = 0x49;
    *(uint8_t*)0x7fff001fec39 = 0x1c;
    *(uint64_t*)0x7fff001fec38 = v9033;

    // 0x1804dbeef: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = 0xff;
    *(uint8_t*)0x7fff001fec36 = 0xff;
    *(uint8_t*)0x7fff001fec35 = 0xff;
    *(uint8_t*)0x7fff001fec34 = 0xff;
    *(uint8_t*)0x7fff001fec33 = 0xff;
    *(uint8_t*)0x7fff001fec32 = 0xff;
    *(uint8_t*)0x7fff001fec31 = 0xff;
    *(uint64_t*)0x7fff001fec30 = v9052;

    // 0x1804dbf11: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x7f;
    *(uint8_t*)0x7fff001fed3e = 0x9;
    *(uint8_t*)0x7fff001fed3d = 0xc0;
    *(uint8_t*)0x7fff001fed3c = 0x8b;
    *(uint8_t*)0x7fff001fed3b = 0xbe;
    *(uint8_t*)0x7fff001fed3a = 0xbd;
    *(uint8_t*)0x7fff001fed39 = 0xad;
    *(uint64_t*)0x7fff001fed38 = v9101;

    // 0x1804dbf1d: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t562;
    *(uint8_t*)0x7fff001fedde = t563;
    *(uint8_t*)0x7fff001feddd = t564;
    *(uint8_t*)0x7fff001feddc = t565;
    *(uint8_t*)0x7fff001feddb = t566;
    *(uint8_t*)0x7fff001fedda = t567;
    *(uint8_t*)0x7fff001fedd9 = t568;
    *(uint64_t*)0x7fff001fedd8 = v9114;

    // 0x1804dbf26: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t569;
    *(uint8_t*)0x7fff001fedbe = t570;
    *(uint8_t*)0x7fff001fedbd = t571;
    *(uint8_t*)0x7fff001fedbc = t572;
    *(uint8_t*)0x7fff001fedbb = t573;
    *(uint8_t*)0x7fff001fedba = t574;
    *(uint8_t*)0x7fff001fedb9 = t575;
    *(uint64_t*)0x7fff001fedb8 = v9127;

    // 0x1804dbf2f: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v9140;

    // 0x1804dbf3b: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t576;
    *(uint8_t*)0x7fff001fecd6 = t577;
    *(uint8_t*)0x7fff001fecd5 = t578;
    *(uint8_t*)0x7fff001fecd4 = t579;
    *(uint8_t*)0x7fff001fecd3 = t580;
    *(uint8_t*)0x7fff001fecd2 = t581;
    *(uint8_t*)0x7fff001fecd1 = t582;
    *(uint64_t*)0x7fff001fecd0 = v9153;

    // 0x1804dbf4a: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t583;
    *(uint8_t*)0x7fff001feca6 = t584;
    *(uint8_t*)0x7fff001feca5 = t585;
    *(uint8_t*)0x7fff001feca4 = t586;
    *(uint8_t*)0x7fff001feca3 = t587;
    *(uint8_t*)0x7fff001feca2 = t588;
    *(uint8_t*)0x7fff001feca1 = t589;
    *(uint64_t*)0x7fff001feca0 = v9166;

    // 0x1804dbf59: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t590;
    *(uint8_t*)0x7fff001fecc6 = t591;
    *(uint8_t*)0x7fff001fecc5 = t592;
    *(uint8_t*)0x7fff001fecc4 = t593;
    *(uint8_t*)0x7fff001fecc3 = t594;
    *(uint8_t*)0x7fff001fecc2 = t595;
    *(uint8_t*)0x7fff001fecc1 = t596;
    *(uint64_t*)0x7fff001fecc0 = v9179;

    // 0x1804dbf68: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t597;
    *(uint8_t*)0x7fff001fec9e = t598;
    *(uint8_t*)0x7fff001fec9d = t599;
    *(uint8_t*)0x7fff001fec9c = t600;
    *(uint8_t*)0x7fff001fec9b = t601;
    *(uint8_t*)0x7fff001fec9a = t602;
    *(uint8_t*)0x7fff001fec99 = t603;
    *(uint64_t*)0x7fff001fec98 = v9192;

    // 0x1804dbf77: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t604;
    *(uint8_t*)0x7fff001fec96 = t605;
    *(uint8_t*)0x7fff001fec95 = t606;
    *(uint8_t*)0x7fff001fec94 = t607;
    *(uint8_t*)0x7fff001fec93 = t608;
    *(uint8_t*)0x7fff001fec92 = t609;
    *(uint8_t*)0x7fff001fec91 = t610;
    *(uint64_t*)0x7fff001fec90 = v9205;

    // 0x1804dbf86: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t611;
    *(uint8_t*)0x7fff001feda6 = t612;
    *(uint8_t*)0x7fff001feda5 = t613;
    *(uint8_t*)0x7fff001feda4 = t614;
    *(uint8_t*)0x7fff001feda3 = t615;
    *(uint8_t*)0x7fff001feda2 = t616;
    *(uint8_t*)0x7fff001feda1 = t617;
    *(uint64_t*)0x7fff001feda0 = v9218;

    // 0x1804dbf95: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x60;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x4;
    *(uint64_t*)0x7fff001fec88 = v9231;

    // 0x1804dbfa4: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t618;
    *(uint8_t*)0x7fff001fee06 = t619;
    *(uint8_t*)0x7fff001fee05 = t620;
    *(uint8_t*)0x7fff001fee04 = t621;
    *(uint8_t*)0x7fff001fee03 = t622;
    *(uint8_t*)0x7fff001fee02 = t623;
    *(uint8_t*)0x7fff001fee01 = t624;
    *(uint64_t*)0x7fff001fee00 = v9244;

    // 0x1804dbfb0: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t625;
    *(uint8_t*)0x7fff001fedce = t626;
    *(uint8_t*)0x7fff001fedcd = t627;
    *(uint8_t*)0x7fff001fedcc = t628;
    *(uint8_t*)0x7fff001fedcb = t629;
    *(uint8_t*)0x7fff001fedca = t630;
    *(uint8_t*)0x7fff001fedc9 = t631;
    *(uint64_t*)0x7fff001fedc8 = v9257;

    // 0x1804dbfbc: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v9270;

    // 0x1804dbfcb: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v9283;

    // 0x1804dbfda: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9296;

    // 0x1804dbfe9: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = t632;
    *(uint8_t*)0x7fff001fec5e = t633;
    *(uint8_t*)0x7fff001fec5d = t634;
    *(uint8_t*)0x7fff001fec5c = t635;
    *(uint8_t*)0x7fff001fec5b = t636;
    *(uint8_t*)0x7fff001fec5a = t637;
    *(uint8_t*)0x7fff001fec59 = t638;
    *(uint64_t*)0x7fff001fec58 = v9309;

    // 0x1804dbff8: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v9322;

    // 0x1804dc007: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v9335;

    // 0x1804dc00e: movdqu xmmword ptr [rax + rcx], xmm1
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint128_t*)0x7fff001fed20 = 0xffffffffffffffff741fca8320491cb6;

    // 0x1804dc02c: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf4d9f76d99be0ec2;

    // 0x1804dc112: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint64_t*)0x7fff001ff128 = v9630;

    // 0x1804dc187: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v9755;

    // 0x1804dc1c6: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v9819;

    // 0x1804dc205: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v9883;

    // 0x1804dc241: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9947;

    // 0x1804dc272: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v10001;

    // 0x1804dc2a0: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v10061;

    // 0x1804dc2ce: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9395;

    // 0x1804dc2e2: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0x83;
    *(uint8_t*)0x7fff001fecbe = 0x28;
    *(uint8_t*)0x7fff001fecbd = 0x27;
    *(uint8_t*)0x7fff001fecbc = 0x32;
    *(uint8_t*)0x7fff001fecbb = 0x23;
    *(uint8_t*)0x7fff001fecba = 0xb;
    *(uint8_t*)0x7fff001fecb9 = 0x8c;
    *(uint64_t*)0x7fff001fecb8 = v10130;

    // 0x1804dc354: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0xae;
    *(uint8_t*)0x7fff001fece6 = 0xfb;
    *(uint8_t*)0x7fff001fece5 = 0x28;
    *(uint8_t*)0x7fff001fece4 = 0xa2;
    *(uint8_t*)0x7fff001fece3 = 0x73;
    *(uint8_t*)0x7fff001fece2 = 0x43;
    *(uint8_t*)0x7fff001fece1 = 0xa1;
    *(uint64_t*)0x7fff001fece0 = v10280;

    // 0x1804dc36b: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8853;

    // 0x1804dc389: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v8788;

    // 0x1804dc3c8: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10433;

    // 0x1804dc3ec: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v10475;

    // 0x1804dc41b: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x20;
    *(uint8_t*)0x7fff001fee0e = 0xc0;
    *(uint8_t*)0x7fff001fee0d = 0x8f;
    *(uint8_t*)0x7fff001fee0c = 0x41;
    *(uint8_t*)0x7fff001fee0b = 0x4d;
    *(uint8_t*)0x7fff001fee0a = 0x7;
    *(uint8_t*)0x7fff001fee09 = 0x9e;
    *(uint64_t*)0x7fff001fee08 = v8751;

    // 0x1804dc422: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t639;
    *(uint8_t*)0x7fff001fecce = t640;
    *(uint8_t*)0x7fff001feccd = t641;
    *(uint8_t*)0x7fff001feccc = t642;
    *(uint8_t*)0x7fff001feccb = t643;
    *(uint8_t*)0x7fff001fecca = t644;
    *(uint8_t*)0x7fff001fecc9 = t645;
    *(uint64_t*)0x7fff001fecc8 = v10513;

    // 0x1804dc4bb: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v8324;

    // 0x1804dc54b: add qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v10864;

    // 0x1804dc54f: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8872;

    // 0x1804dc55e: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v10896;

    // 0x1804dc569: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t646;
    *(uint8_t*)0x7fff001fedee = t647;
    *(uint8_t*)0x7fff001feded = t648;
    *(uint8_t*)0x7fff001fedec = t649;
    *(uint8_t*)0x7fff001fedeb = t650;
    *(uint8_t*)0x7fff001fedea = t651;
    *(uint8_t*)0x7fff001fede9 = t652;
    *(uint64_t*)0x7fff001fede8 = v10915;

    // 0x1804dc571: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v10934;

    // 0x1804dc5bb: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfbeca596528c2a45;

    // 0x1804dc63b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11165;

    // 0x1804dc65a: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v11201;

    // 0x1804dc66d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x213eacaf6be2c6d6;

    // 0x1804dc676: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x1804dc6b7: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2b34b5eeeca0254;

    // 0x1804dc6bf: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1804dc709: cmp r10, rax
    *(bytes<0>*)<sym> = 0x3c55af95d1a3b029;

    // 0x1804dc71e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v11432;

    // 0x1804dc737: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v11449;

    // 0x1804dc744: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1804dc779: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x1d;
    *(uint8_t*)0x7fff001fecde = 0xdf;
    *(uint8_t*)0x7fff001fecdd = 0x53;
    *(uint8_t*)0x7fff001fecdc = 0xf8;
    *(uint8_t*)0x7fff001fecdb = 0xf8;
    *(uint8_t*)0x7fff001fecda = 0xfa;
    *(uint8_t*)0x7fff001fecd9 = 0xcf;
    *(uint64_t*)0x7fff001fecd8 = v11524;

    // 0x1804dc78a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x7f;
    *(uint8_t*)0x7fff001fede6 = 0x9;
    *(uint8_t*)0x7fff001fede5 = 0xc0;
    *(uint8_t*)0x7fff001fede4 = 0x8b;
    *(uint8_t*)0x7fff001fede3 = 0xbe;
    *(uint8_t*)0x7fff001fede2 = 0xbd;
    *(uint8_t*)0x7fff001fede1 = 0xad;
    *(uint64_t*)0x7fff001fede0 = v11544;

    // 0x1804dc807: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11697;

    // 0x1804dc812: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v11715;

    // 0x1804dc839: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11761;

    // 0x1804dc851: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t653;
    *(uint8_t*)0x7fff001fecee = t654;
    *(uint8_t*)0x7fff001feced = t655;
    *(uint8_t*)0x7fff001fecec = t656;
    *(uint8_t*)0x7fff001feceb = t657;
    *(uint8_t*)0x7fff001fecea = t658;
    *(uint8_t*)0x7fff001fece9 = t659;
    *(uint64_t*)0x7fff001fece8 = v11787;

    // 0x1804dc85c: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = t660;
    *(uint8_t*)0x7fff001fee2e = t660;

    // 0x1804dc893: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11853;

    // 0x1804dc8b1: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t661;
    *(uint8_t*)0x7fff001fecf6 = t662;
    *(uint8_t*)0x7fff001fecf5 = t663;
    *(uint8_t*)0x7fff001fecf4 = t664;
    *(uint8_t*)0x7fff001fecf3 = t665;
    *(uint8_t*)0x7fff001fecf2 = t666;
    *(uint8_t*)0x7fff001fecf1 = t667;
    *(uint64_t*)0x7fff001fecf0 = v11886;

    // 0x1804dc8bc: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = t668;
    *(uint8_t*)0x7fff001fee2d = t668;

    // 0x1804dc8f6: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v11954;

    // 0x1804dc909: mov qword ptr [rsi + rcx], r9
    *(uint8_t*)0x7fff001fed27 = t669;
    *(uint8_t*)0x7fff001fed26 = t670;
    *(uint8_t*)0x7fff001fed25 = t671;
    *(uint8_t*)0x7fff001fed24 = t672;
    *(uint8_t*)0x7fff001fed23 = t673;
    *(uint8_t*)0x7fff001fed22 = t674;
    *(uint8_t*)0x7fff001fed21 = t675;
    *(uint64_t*)0x7fff001fed20 = v11971;

    // 0x1804dc924: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t676;
    *(uint8_t*)0x7fff001fed06 = t677;
    *(uint8_t*)0x7fff001fed05 = t678;
    *(uint8_t*)0x7fff001fed04 = t679;
    *(uint8_t*)0x7fff001fed03 = t680;
    *(uint8_t*)0x7fff001fed02 = t681;
    *(uint8_t*)0x7fff001fed01 = t682;
    *(uint64_t*)0x7fff001fed00 = v12004;

    // 0x1804dc92e: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t683;
    *(uint8_t*)0x7fff001fee2f = t683;

    // 0x1804dc960: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t684;
    *(uint8_t*)0x7fff001fecfe = t685;
    *(uint8_t*)0x7fff001fecfd = t686;
    *(uint8_t*)0x7fff001fecfc = t687;
    *(uint8_t*)0x7fff001fecfb = t688;
    *(uint8_t*)0x7fff001fecfa = t689;
    *(uint8_t*)0x7fff001fecf9 = t690;
    *(uint64_t*)0x7fff001fecf8 = v12079;

    // 0x1804dc97d: mov esi, r14d
    *(bytes<0>*)<sym> = t691;

    // 0x1804dc9b2: movzx ecx, sil
    *(bytes<0>*)<sym> = t692;
    *(bytes<0>*)<sym> = t693;

    // 0x1804dc9b9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12188;

    // 0x1804dc9c5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v12210;

    // 0x1804dca6c: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12399;

    // 0x1804dcaaf: mov dword ptr [r13 + rcx], esi
    *(uint8_t*)0x7fff001fed23 = t694;
    *(uint8_t*)0x7fff001fed22 = t695;
    *(uint8_t*)0x7fff001fed21 = t696;
    *(uint32_t*)0x7fff001fed20 = t697;

    // 0x1804dcacb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3432fb44c5176073;

    // 0x1804dcb3d: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12526;

    // 0x1804dcb55: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0xef;
    *(uint8_t*)0x7fff001fedd6 = 0x62;
    *(uint8_t*)0x7fff001fedd5 = 0xa7;
    *(uint8_t*)0x7fff001fedd4 = 0x96;
    *(uint8_t*)0x7fff001fedd3 = 0x24;
    *(uint8_t*)0x7fff001fedd2 = 0xbc;
    *(uint8_t*)0x7fff001fedd1 = 0xdd;
    *(uint64_t*)0x7fff001fedd0 = v12687;

    // 0x1804dcb7c: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v12736;

    // 0x1804dcb8a: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12756;

    // 0x1804dcb91: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12774;

    // 0x1804dcb9c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12796;

    // 0x1804dcc26: cmp rdi, r9
    *(bytes<0>*)<sym> = v12861;

    // 0x1804dcc2d: cmp r10, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1804dccb5: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t698;
    *(uint8_t*)0x7fff001fedbe = t699;
    *(uint8_t*)0x7fff001fedbd = t700;
    *(uint8_t*)0x7fff001fedbc = t701;
    *(uint8_t*)0x7fff001fedbb = t702;
    *(uint8_t*)0x7fff001fedba = t703;
    *(uint8_t*)0x7fff001fedb9 = t704;
    *(uint64_t*)0x7fff001fedb8 = v13131;

    // 0x1804dccce: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t705;
    *(uint8_t*)0x7fff001fedc6 = t706;
    *(uint8_t*)0x7fff001fedc5 = t707;
    *(uint8_t*)0x7fff001fedc4 = t708;
    *(uint8_t*)0x7fff001fedc3 = t709;
    *(uint8_t*)0x7fff001fedc2 = t710;
    *(uint8_t*)0x7fff001fedc1 = t711;
    *(uint64_t*)0x7fff001fedc0 = v13154;

    // 0x1804dce49: cmp r9, rdx
    *(bytes<0>*)<sym> = t712;

    // 0x1804dce50: and r12d, eax
    *(bytes<0>*)<sym> = t713;

    // 0x1804dce78: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t714;
    *(uint8_t*)0x7fff001fedb6 = t715;
    *(uint8_t*)0x7fff001fedb5 = t716;
    *(uint8_t*)0x7fff001fedb4 = t717;
    *(uint8_t*)0x7fff001fedb3 = t718;
    *(uint8_t*)0x7fff001fedb2 = t719;
    *(uint8_t*)0x7fff001fedb1 = t720;
    *(uint64_t*)0x7fff001fedb0 = v13650;

    // 0x1804dd02c: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v14126;

    // 0x1804dd08a: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v14255;

    // 0x1804dd0a6: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v14290;

    // 0x1804dd0bf: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v14325;

    // 0x1804dd128: movzx edi, bl
    *(bytes<0>*)<sym> = t721;
    *(bytes<0>*)<sym> = t722;

    // 0x1804dd29b: mov qword ptr [rax], r13
    *(uint8_t*)0x7fff001fee47 = 0xef;
    *(uint8_t*)0x7fff001fee46 = 0x62;
    *(uint8_t*)0x7fff001fee45 = 0xa7;
    *(uint8_t*)0x7fff001fee44 = 0x96;
    *(uint8_t*)0x7fff001fee43 = 0x24;
    *(uint8_t*)0x7fff001fee42 = 0xbc;
    *(uint8_t*)0x7fff001fee41 = 0xdd;
    *(uint64_t*)0x7fff001fee40 = v14829;

    // 0x1804dd2a2: mov qword ptr [rax + 8], r13
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v14842;

    // 0x1804dd2aa: mov qword ptr [rax + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t723;
    *(uint8_t*)0x7fff001fee7e = t724;
    *(uint8_t*)0x7fff001fee7d = t725;
    *(uint8_t*)0x7fff001fee7c = t726;
    *(uint8_t*)0x7fff001fee7b = t727;
    *(uint8_t*)0x7fff001fee7a = t728;
    *(uint8_t*)0x7fff001fee79 = t729;
    *(uint64_t*)0x7fff001fee78 = v14855;

    // 0x1804dd2b2: mov qword ptr [rax + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t730;
    *(uint8_t*)0x7fff001feebe = t731;
    *(uint8_t*)0x7fff001feebd = t732;
    *(uint8_t*)0x7fff001feebc = t733;
    *(uint8_t*)0x7fff001feebb = t734;
    *(uint8_t*)0x7fff001feeba = t735;
    *(uint8_t*)0x7fff001feeb9 = t736;
    *(uint64_t*)0x7fff001feeb8 = v14868;

    // 0x1804dd2b6: mov qword ptr [rax + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t737;
    *(uint8_t*)0x7fff001feec6 = t738;
    *(uint8_t*)0x7fff001feec5 = t739;
    *(uint8_t*)0x7fff001feec4 = t740;
    *(uint8_t*)0x7fff001feec3 = t741;
    *(uint8_t*)0x7fff001feec2 = t742;
    *(uint8_t*)0x7fff001feec1 = t743;
    *(uint64_t*)0x7fff001feec0 = v13868;

    // 0x1804dd2bd: mov qword ptr [rax + 0xb8], r12
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v13920;

    // 0x1804dd2c4: mov qword ptr [rax + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t744;
    *(uint8_t*)0x7fff001fef0e = t745;
    *(uint8_t*)0x7fff001fef0d = t746;
    *(uint8_t*)0x7fff001fef0c = t747;
    *(uint8_t*)0x7fff001fef0b = t748;
    *(uint8_t*)0x7fff001fef0a = t749;
    *(uint8_t*)0x7fff001fef09 = t750;
    *(uint64_t*)0x7fff001fef08 = v14100;

    // 0x1804dd2d2: mov qword ptr [rax + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v14914;

    // 0x1804dd2e0: mov qword ptr [rax + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v14927;

    // 0x1804dd2eb: mov qword ptr [rax + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v14940;

    // 0x1804dd2f6: mov qword ptr [rax + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v14953;

    // 0x1804dd2fd: mov qword ptr [rax + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v14582;

    // 0x1804dd304: mov qword ptr [rax + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v14574;

    // 0x1804dd30b: mov qword ptr [rax + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v14726;

    // 0x1804dd31e: movzx eax, al
    *(bytes<0>*)<sym> = t751;
    *(bytes<0>*)<sym> = t752;

    // 0x1804dd33c: mov qword ptr [r12 + 0x178], r10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v14750;

    // 0x1804dd344: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t753;
    *(uint8_t*)0x7fff001fefce = t754;
    *(uint8_t*)0x7fff001fefcd = t755;
    *(uint8_t*)0x7fff001fefcc = t756;
    *(uint8_t*)0x7fff001fefcb = t757;
    *(uint8_t*)0x7fff001fefca = t758;
    *(uint8_t*)0x7fff001fefc9 = t759;
    *(uint64_t*)0x7fff001fefc8 = v15052;

    // 0x1804dd34c: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t760;
    *(uint8_t*)0x7fff001fefc6 = t761;
    *(uint8_t*)0x7fff001fefc5 = t762;
    *(uint8_t*)0x7fff001fefc4 = t763;
    *(uint8_t*)0x7fff001fefc3 = t764;
    *(uint8_t*)0x7fff001fefc2 = t765;
    *(uint8_t*)0x7fff001fefc1 = t766;
    *(uint64_t*)0x7fff001fefc0 = v15044;

    // 0x1804dd3a5: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v15163;

    // 0x1804dd3e6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x3;
    *(uint64_t*)0x7fff001fefe0 = v15231;

    // 0x1804dd406: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3a;
    *(uint8_t*)0x7fff001fefe9 = 0x83;
    *(uint64_t*)0x7fff001fefe8 = v15262;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v15475;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff39f = 0x0;
    *(uint8_t*)0x7fff001ff39e = 0x0;
    *(uint8_t*)0x7fff001ff39d = 0x0;
    *(uint8_t*)0x7fff001ff39c = 0x0;
    *(uint8_t*)0x7fff001ff39b = 0x0;
    *(uint8_t*)0x7fff001ff39a = 0x0;
    *(uint8_t*)0x7fff001ff399 = 0x0;
    *(uint128_t*)0x7fff001ff398 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t767;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff397 = v15072;
    *(uint8_t*)0x7fff001ff396 = v15073;
    *(uint8_t*)0x7fff001ff395 = v15074;
    *(uint8_t*)0x7fff001ff394 = v15075;
    *(uint8_t*)0x7fff001ff393 = v15076;
    *(uint8_t*)0x7fff001ff392 = v15077;
    *(uint8_t*)0x7fff001ff391 = v15078;
    *(uint8_t*)0x7fff001ff390 = v15079;
    *(uint8_t*)0x7fff001ff38f = v15083;
    *(uint8_t*)0x7fff001ff38e = v15084;
    *(uint8_t*)0x7fff001ff38d = v15085;
    *(uint8_t*)0x7fff001ff38c = v15086;
    *(uint8_t*)0x7fff001ff38b = v15087;
    *(uint8_t*)0x7fff001ff38a = v15088;
    *(uint8_t*)0x7fff001ff389 = v15089;
    *(uint128_t*)0x7fff001ff388 = v15531;
    *(uint8_t*)0x7fff001ff387 = 0x0;
    *(uint8_t*)0x7fff001ff386 = 0x0;
    *(uint8_t*)0x7fff001ff385 = 0x0;
    *(uint8_t*)0x7fff001ff384 = 0x0;
    *(uint8_t*)0x7fff001ff383 = 0x0;
    *(uint8_t*)0x7fff001ff382 = 0x0;
    *(uint8_t*)0x7fff001ff381 = 0x0;
    *(uint8_t*)0x7fff001ff380 = 0x0;
    *(uint8_t*)0x7fff001ff37f = 0x0;
    *(uint8_t*)0x7fff001ff37e = 0x0;
    *(uint8_t*)0x7fff001ff37d = 0x0;
    *(uint8_t*)0x7fff001ff37c = 0x0;
    *(uint8_t*)0x7fff001ff37b = 0x0;
    *(uint8_t*)0x7fff001ff37a = 0x0;
    *(uint8_t*)0x7fff001ff379 = 0x0;
    *(uint128_t*)0x7fff001ff378 = 0x0;
    *(uint8_t*)0x7fff001ff377 = 0x0;
    *(uint8_t*)0x7fff001ff376 = 0x0;
    *(uint8_t*)0x7fff001ff375 = 0x0;
    *(uint8_t*)0x7fff001ff374 = 0x0;
    *(uint8_t*)0x7fff001ff373 = 0x0;
    *(uint8_t*)0x7fff001ff372 = 0x0;
    *(uint8_t*)0x7fff001ff371 = 0x0;
    *(uint8_t*)0x7fff001ff370 = 0x0;
    *(uint8_t*)0x7fff001ff36f = 0x0;
    *(uint8_t*)0x7fff001ff36e = 0x0;
    *(uint8_t*)0x7fff001ff36d = 0x0;
    *(uint8_t*)0x7fff001ff36c = 0x0;
    *(uint8_t*)0x7fff001ff36b = 0x0;
    *(uint8_t*)0x7fff001ff36a = 0x0;
    *(uint8_t*)0x7fff001ff369 = 0x0;
    *(uint128_t*)0x7fff001ff368 = 0x0;
    *(uint8_t*)0x7fff001ff367 = 0x0;
    *(uint8_t*)0x7fff001ff366 = 0x0;
    *(uint8_t*)0x7fff001ff365 = 0x0;
    *(uint8_t*)0x7fff001ff364 = 0x0;
    *(uint8_t*)0x7fff001ff363 = 0x0;
    *(uint8_t*)0x7fff001ff362 = 0x0;
    *(uint8_t*)0x7fff001ff361 = 0x0;
    *(uint8_t*)0x7fff001ff360 = 0x0;
    *(uint8_t*)0x7fff001ff35f = 0x0;
    *(uint8_t*)0x7fff001ff35e = 0x0;
    *(uint8_t*)0x7fff001ff35d = 0x0;
    *(uint8_t*)0x7fff001ff35c = 0x0;
    *(uint8_t*)0x7fff001ff35b = 0x0;
    *(uint8_t*)0x7fff001ff35a = 0x0;
    *(uint8_t*)0x7fff001ff359 = 0x0;
    *(uint128_t*)0x7fff001ff358 = 0x0;
    *(uint8_t*)0x7fff001ff357 = 0x0;
    *(uint8_t*)0x7fff001ff356 = 0x0;
    *(uint8_t*)0x7fff001ff355 = 0x0;
    *(uint8_t*)0x7fff001ff354 = 0x0;
    *(uint8_t*)0x7fff001ff353 = 0x0;
    *(uint8_t*)0x7fff001ff352 = 0x0;
    *(uint8_t*)0x7fff001ff351 = 0x0;
    *(uint8_t*)0x7fff001ff350 = 0x0;
    *(uint8_t*)0x7fff001ff34f = 0x0;
    *(uint8_t*)0x7fff001ff34e = 0x0;
    *(uint8_t*)0x7fff001ff34d = 0x0;
    *(uint8_t*)0x7fff001ff34c = 0x0;
    *(uint8_t*)0x7fff001ff34b = 0x0;
    *(uint8_t*)0x7fff001ff34a = 0x0;
    *(uint8_t*)0x7fff001ff349 = 0x0;
    *(uint128_t*)0x7fff001ff348 = 0x0;
    *(uint8_t*)0x7fff001ff347 = 0x0;
    *(uint8_t*)0x7fff001ff346 = 0x0;
    *(uint8_t*)0x7fff001ff345 = 0x0;
    *(uint8_t*)0x7fff001ff344 = 0x0;
    *(uint8_t*)0x7fff001ff343 = 0x0;
    *(uint8_t*)0x7fff001ff342 = 0x0;
    *(uint8_t*)0x7fff001ff341 = 0x0;
    *(uint8_t*)0x7fff001ff340 = 0x0;
    *(uint8_t*)0x7fff001ff33f = 0x0;
    *(uint8_t*)0x7fff001ff33e = 0x0;
    *(uint8_t*)0x7fff001ff33d = 0x0;
    *(uint8_t*)0x7fff001ff33c = 0x0;
    *(uint8_t*)0x7fff001ff33b = 0x0;
    *(uint8_t*)0x7fff001ff33a = 0x0;
    *(uint8_t*)0x7fff001ff339 = 0x0;
    *(uint128_t*)0x7fff001ff338 = 0x0;
    *(uint8_t*)0x7fff001ff337 = 0x0;
    *(uint8_t*)0x7fff001ff336 = 0x0;
    *(uint8_t*)0x7fff001ff335 = 0x0;
    *(uint8_t*)0x7fff001ff334 = 0x0;
    *(uint8_t*)0x7fff001ff333 = 0x0;
    *(uint8_t*)0x7fff001ff332 = 0x0;
    *(uint8_t*)0x7fff001ff331 = 0x0;
    *(uint8_t*)0x7fff001ff330 = 0x0;
    *(uint8_t*)0x7fff001ff32f = 0x0;
    *(uint8_t*)0x7fff001ff32e = 0x0;
    *(uint8_t*)0x7fff001ff32d = 0x0;
    *(uint8_t*)0x7fff001ff32c = 0x0;
    *(uint8_t*)0x7fff001ff32b = 0x0;
    *(uint8_t*)0x7fff001ff32a = 0x0;
    *(uint8_t*)0x7fff001ff329 = 0x0;
    *(uint128_t*)0x7fff001ff328 = 0x0;
    *(uint8_t*)0x7fff001ff327 = 0x0;
    *(uint8_t*)0x7fff001ff326 = 0x0;
    *(uint8_t*)0x7fff001ff325 = 0x0;
    *(uint8_t*)0x7fff001ff324 = 0x0;
    *(uint8_t*)0x7fff001ff323 = 0x0;
    *(uint8_t*)0x7fff001ff322 = 0x0;
    *(uint8_t*)0x7fff001ff321 = 0x0;
    *(uint8_t*)0x7fff001ff320 = 0x0;
    *(uint8_t*)0x7fff001ff31f = 0x0;
    *(uint8_t*)0x7fff001ff31e = 0x0;
    *(uint8_t*)0x7fff001ff31d = 0x0;
    *(uint8_t*)0x7fff001ff31c = 0x0;
    *(uint8_t*)0x7fff001ff31b = 0x0;
    *(uint8_t*)0x7fff001ff31a = 0x0;
    *(uint8_t*)0x7fff001ff319 = 0x0;
    *(uint128_t*)0x7fff001ff318 = 0x0;
    *(uint8_t*)0x7fff001ff317 = 0x0;
    *(uint8_t*)0x7fff001ff316 = 0x0;
    *(uint8_t*)0x7fff001ff315 = 0x0;
    *(uint8_t*)0x7fff001ff314 = 0x0;
    *(uint8_t*)0x7fff001ff313 = 0x0;
    *(uint8_t*)0x7fff001ff312 = 0x0;
    *(uint8_t*)0x7fff001ff311 = 0x0;
    *(uint8_t*)0x7fff001ff310 = 0x0;
    *(uint8_t*)0x7fff001ff30f = 0x0;
    *(uint8_t*)0x7fff001ff30e = 0x0;
    *(uint8_t*)0x7fff001ff30d = 0x0;
    *(uint8_t*)0x7fff001ff30c = 0x0;
    *(uint8_t*)0x7fff001ff30b = 0x0;
    *(uint8_t*)0x7fff001ff30a = 0x0;
    *(uint8_t*)0x7fff001ff309 = 0x0;
    *(uint128_t*)0x7fff001ff308 = 0x0;
    *(uint8_t*)0x7fff001ff307 = 0x0;
    *(uint8_t*)0x7fff001ff306 = 0x0;
    *(uint8_t*)0x7fff001ff305 = 0x0;
    *(uint8_t*)0x7fff001ff304 = 0x0;
    *(uint8_t*)0x7fff001ff303 = 0x0;
    *(uint8_t*)0x7fff001ff302 = 0x0;
    *(uint8_t*)0x7fff001ff301 = 0x0;
    *(uint8_t*)0x7fff001ff300 = 0x0;
    *(uint8_t*)0x7fff001ff2ff = 0x0;
    *(uint8_t*)0x7fff001ff2fe = 0x0;
    *(uint8_t*)0x7fff001ff2fd = 0x0;
    *(uint8_t*)0x7fff001ff2fc = 0x0;
    *(uint8_t*)0x7fff001ff2fb = 0x0;
    *(uint8_t*)0x7fff001ff2fa = 0x0;
    *(uint8_t*)0x7fff001ff2f9 = 0x0;
    *(uint128_t*)0x7fff001ff2f8 = 0x0;
    *(uint8_t*)0x7fff001ff2f7 = 0x0;
    *(uint8_t*)0x7fff001ff2f6 = 0x0;
    *(uint8_t*)0x7fff001ff2f5 = 0x0;
    *(uint8_t*)0x7fff001ff2f4 = 0x0;
    *(uint8_t*)0x7fff001ff2f3 = 0x0;
    *(uint8_t*)0x7fff001ff2f2 = 0x0;
    *(uint8_t*)0x7fff001ff2f1 = 0x0;
    *(uint8_t*)0x7fff001ff2f0 = 0x0;
    *(uint8_t*)0x7fff001ff2ef = 0x0;
    *(uint8_t*)0x7fff001ff2ee = 0x0;
    *(uint8_t*)0x7fff001ff2ed = 0x0;
    *(uint8_t*)0x7fff001ff2ec = 0x0;
    *(uint8_t*)0x7fff001ff2eb = 0x0;
    *(uint8_t*)0x7fff001ff2ea = 0x0;
    *(uint8_t*)0x7fff001ff2e9 = 0x0;
    *(uint128_t*)0x7fff001ff2e8 = 0x0;
    *(uint8_t*)0x7fff001ff2e7 = 0x0;
    *(uint8_t*)0x7fff001ff2e6 = 0x0;
    *(uint8_t*)0x7fff001ff2e5 = 0x0;
    *(uint8_t*)0x7fff001ff2e4 = 0x0;
    *(uint8_t*)0x7fff001ff2e3 = 0x0;
    *(uint8_t*)0x7fff001ff2e2 = 0x0;
    *(uint8_t*)0x7fff001ff2e1 = 0x0;
    *(uint8_t*)0x7fff001ff2e0 = 0x0;
    *(uint8_t*)0x7fff001ff2df = 0x0;
    *(uint8_t*)0x7fff001ff2de = 0x0;
    *(uint8_t*)0x7fff001ff2dd = 0x0;
    *(uint8_t*)0x7fff001ff2dc = 0x0;
    *(uint8_t*)0x7fff001ff2db = 0x0;
    *(uint8_t*)0x7fff001ff2da = 0x0;
    *(uint8_t*)0x7fff001ff2d9 = 0x0;
    *(uint128_t*)0x7fff001ff2d8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t768;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2d7 = v14904;
    *(uint8_t*)0x7fff001ff2d6 = v14905;
    *(uint8_t*)0x7fff001ff2d5 = v14906;
    *(uint8_t*)0x7fff001ff2d4 = v14907;
    *(uint8_t*)0x7fff001ff2d3 = v14908;
    *(uint8_t*)0x7fff001ff2d2 = v14909;
    *(uint8_t*)0x7fff001ff2d1 = v14910;
    *(uint8_t*)0x7fff001ff2d0 = v14911;
    *(uint8_t*)0x7fff001ff2cf = v2401;
    *(uint8_t*)0x7fff001ff2ce = v2402;
    *(uint8_t*)0x7fff001ff2cd = v2403;
    *(uint8_t*)0x7fff001ff2cc = v2404;
    *(uint8_t*)0x7fff001ff2cb = v2405;
    *(uint8_t*)0x7fff001ff2ca = v2406;
    *(uint8_t*)0x7fff001ff2c9 = v2407;
    *(uint128_t*)0x7fff001ff2c8 = v15892;
    *(uint8_t*)0x7fff001ff2c7 = 0x0;
    *(uint8_t*)0x7fff001ff2c6 = 0x0;
    *(uint8_t*)0x7fff001ff2c5 = 0x0;
    *(uint8_t*)0x7fff001ff2c4 = 0x0;
    *(uint8_t*)0x7fff001ff2c3 = 0x0;
    *(uint8_t*)0x7fff001ff2c2 = 0x0;
    *(uint8_t*)0x7fff001ff2c1 = 0x0;
    *(uint8_t*)0x7fff001ff2c0 = 0x0;
    *(uint8_t*)0x7fff001ff2bf = 0x0;
    *(uint8_t*)0x7fff001ff2be = 0x0;
    *(uint8_t*)0x7fff001ff2bd = 0x0;
    *(uint8_t*)0x7fff001ff2bc = 0x0;
    *(uint8_t*)0x7fff001ff2bb = 0x0;
    *(uint8_t*)0x7fff001ff2ba = 0x0;
    *(uint8_t*)0x7fff001ff2b9 = 0x0;
    *(uint128_t*)0x7fff001ff2b8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t769;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2b7 = v2365;
    *(uint8_t*)0x7fff001ff2b6 = v2366;
    *(uint8_t*)0x7fff001ff2b5 = v2367;
    *(uint8_t*)0x7fff001ff2b4 = v2368;
    *(uint8_t*)0x7fff001ff2b3 = v2369;
    *(uint8_t*)0x7fff001ff2b2 = v2370;
    *(uint8_t*)0x7fff001ff2b1 = v2371;
    *(uint8_t*)0x7fff001ff2b0 = v2372;
    *(uint8_t*)0x7fff001ff2af = v2346;
    *(uint8_t*)0x7fff001ff2ae = v2347;
    *(uint8_t*)0x7fff001ff2ad = v2348;
    *(uint8_t*)0x7fff001ff2ac = v2349;
    *(uint8_t*)0x7fff001ff2ab = v2350;
    *(uint8_t*)0x7fff001ff2aa = v2351;
    *(uint8_t*)0x7fff001ff2a9 = v2352;
    *(uint128_t*)0x7fff001ff2a8 = v15953;
    *(uint8_t*)0x7fff001ff2a7 = 0x0;
    *(uint8_t*)0x7fff001ff2a6 = 0x0;
    *(uint8_t*)0x7fff001ff2a5 = 0x0;
    *(uint8_t*)0x7fff001ff2a4 = 0x0;
    *(uint8_t*)0x7fff001ff2a3 = 0x0;
    *(uint8_t*)0x7fff001ff2a2 = 0x0;
    *(uint8_t*)0x7fff001ff2a1 = 0x0;
    *(uint8_t*)0x7fff001ff2a0 = 0x0;
    *(uint8_t*)0x7fff001ff29f = 0x0;
    *(uint8_t*)0x7fff001ff29e = 0x0;
    *(uint8_t*)0x7fff001ff29d = 0x0;
    *(uint8_t*)0x7fff001ff29c = 0x0;
    *(uint8_t*)0x7fff001ff29b = 0x0;
    *(uint8_t*)0x7fff001ff29a = 0x0;
    *(uint8_t*)0x7fff001ff299 = 0x0;
    *(uint128_t*)0x7fff001ff298 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t770;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff297 = v2316;
    *(uint8_t*)0x7fff001ff296 = v2317;
    *(uint8_t*)0x7fff001ff295 = v2318;
    *(uint8_t*)0x7fff001ff294 = v2319;
    *(uint8_t*)0x7fff001ff293 = v2320;
    *(uint8_t*)0x7fff001ff292 = v2321;
    *(uint8_t*)0x7fff001ff291 = v2322;
    *(uint8_t*)0x7fff001ff290 = v2323;
    *(uint8_t*)0x7fff001ff28f = v14882;
    *(uint8_t*)0x7fff001ff28e = v14883;
    *(uint8_t*)0x7fff001ff28d = v14884;
    *(uint8_t*)0x7fff001ff28c = v14885;
    *(uint8_t*)0x7fff001ff28b = v14886;
    *(uint8_t*)0x7fff001ff28a = v14887;
    *(uint8_t*)0x7fff001ff289 = v14888;
    *(uint128_t*)0x7fff001ff288 = v16014;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t771;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff287 = v14871;
    *(uint8_t*)0x7fff001ff286 = v14872;
    *(uint8_t*)0x7fff001ff285 = v14873;
    *(uint8_t*)0x7fff001ff284 = v14874;
    *(uint8_t*)0x7fff001ff283 = v14875;
    *(uint8_t*)0x7fff001ff282 = v14876;
    *(uint8_t*)0x7fff001ff281 = v14877;
    *(uint8_t*)0x7fff001ff27f = v2275;
    *(uint8_t*)0x7fff001ff27e = v2276;
    *(uint8_t*)0x7fff001ff27d = v2277;
    *(uint8_t*)0x7fff001ff27c = v2278;
    *(uint8_t*)0x7fff001ff27b = v2279;
    *(uint8_t*)0x7fff001ff27a = v2280;
    *(uint8_t*)0x7fff001ff279 = v2281;
    *(uint128_t*)0x7fff001ff278 = v16045;
    *(uint8_t*)0x7fff001ff277 = 0x0;
    *(uint8_t*)0x7fff001ff276 = 0x0;
    *(uint8_t*)0x7fff001ff275 = 0x0;
    *(uint8_t*)0x7fff001ff274 = 0x0;
    *(uint8_t*)0x7fff001ff273 = 0x0;
    *(uint8_t*)0x7fff001ff272 = 0x0;
    *(uint8_t*)0x7fff001ff271 = 0x0;
    *(uint8_t*)0x7fff001ff270 = 0x0;
    *(uint8_t*)0x7fff001ff26f = 0x0;
    *(uint8_t*)0x7fff001ff26e = 0x0;
    *(uint8_t*)0x7fff001ff26d = 0x0;
    *(uint8_t*)0x7fff001ff26c = 0x0;
    *(uint8_t*)0x7fff001ff26b = 0x0;
    *(uint8_t*)0x7fff001ff26a = 0x0;
    *(uint8_t*)0x7fff001ff269 = 0x0;
    *(uint128_t*)0x7fff001ff268 = 0x0;
    *(uint8_t*)0x7fff001ff267 = 0x0;
    *(uint8_t*)0x7fff001ff266 = 0x0;
    *(uint8_t*)0x7fff001ff265 = 0x0;
    *(uint8_t*)0x7fff001ff264 = 0x0;
    *(uint8_t*)0x7fff001ff263 = 0x0;
    *(uint8_t*)0x7fff001ff262 = 0x0;
    *(uint8_t*)0x7fff001ff261 = 0x0;
    *(uint8_t*)0x7fff001ff260 = 0x0;
    *(uint8_t*)0x7fff001ff25f = 0x0;
    *(uint8_t*)0x7fff001ff25e = 0x0;
    *(uint8_t*)0x7fff001ff25d = 0x0;
    *(uint8_t*)0x7fff001ff25c = 0x1;
    *(uint8_t*)0x7fff001ff25b = 0x7f;
    *(uint8_t*)0x7fff001ff25a = 0xff;
    *(uint8_t*)0x7fff001ff259 = 0xb6;
    *(uint128_t*)0x7fff001ff258 = 0x17fffb669;
    *(uint8_t*)0x7fff001ff257 = 0x0;
    *(uint8_t*)0x7fff001ff256 = 0x0;
    *(uint8_t*)0x7fff001ff255 = 0x0;
    *(uint8_t*)0x7fff001ff254 = 0x0;
    *(uint8_t*)0x7fff001ff253 = 0x0;
    *(uint8_t*)0x7fff001ff252 = 0x0;
    *(uint8_t*)0x7fff001ff251 = 0x0;
    *(uint8_t*)0x7fff001ff250 = 0x0;
    *(uint8_t*)0x7fff001ff24f = 0x0;
    *(uint8_t*)0x7fff001ff24e = 0x0;
    *(uint8_t*)0x7fff001ff24d = 0x0;
    *(uint8_t*)0x7fff001ff24c = 0x0;
    *(uint8_t*)0x7fff001ff24b = 0x0;
    *(uint8_t*)0x7fff001ff24a = 0x0;
    *(uint8_t*)0x7fff001ff249 = 0x0;
    *(uint128_t*)0x7fff001ff248 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t772;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff247 = v14858;
    *(uint8_t*)0x7fff001ff246 = v14859;
    *(uint8_t*)0x7fff001ff245 = v14860;
    *(uint8_t*)0x7fff001ff244 = v14861;
    *(uint8_t*)0x7fff001ff243 = v14862;
    *(uint8_t*)0x7fff001ff242 = v14863;
    *(uint8_t*)0x7fff001ff241 = v14864;
    *(uint8_t*)0x7fff001ff240 = v14865;
    *(uint8_t*)0x7fff001ff23f = v2146;
    *(uint8_t*)0x7fff001ff23e = v2147;
    *(uint8_t*)0x7fff001ff23d = v2148;
    *(uint8_t*)0x7fff001ff23c = v2149;
    *(uint8_t*)0x7fff001ff23b = v2150;
    *(uint8_t*)0x7fff001ff23a = v2151;
    *(uint8_t*)0x7fff001ff239 = v2152;
    *(uint128_t*)0x7fff001ff238 = v16166;
    *(uint8_t*)0x7fff001ff237 = 0x0;
    *(uint8_t*)0x7fff001ff236 = 0x0;
    *(uint8_t*)0x7fff001ff235 = 0x0;
    *(uint8_t*)0x7fff001ff234 = 0x0;
    *(uint8_t*)0x7fff001ff233 = 0x0;
    *(uint8_t*)0x7fff001ff232 = 0x0;
    *(uint8_t*)0x7fff001ff231 = 0x0;
    *(uint8_t*)0x7fff001ff230 = 0x0;
    *(uint8_t*)0x7fff001ff22f = 0x0;
    *(uint8_t*)0x7fff001ff22e = 0x0;
    *(uint8_t*)0x7fff001ff22d = 0x0;
    *(uint8_t*)0x7fff001ff22c = 0x0;
    *(uint8_t*)0x7fff001ff22b = 0x0;
    *(uint8_t*)0x7fff001ff22a = 0x0;
    *(uint8_t*)0x7fff001ff229 = 0x0;
    *(uint128_t*)0x7fff001ff228 = 0x0;
    *(uint8_t*)0x7fff001ff227 = 0x0;
    *(uint8_t*)0x7fff001ff226 = 0x0;
    *(uint8_t*)0x7fff001ff225 = 0x0;
    *(uint8_t*)0x7fff001ff224 = 0x0;
    *(uint8_t*)0x7fff001ff223 = 0x0;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint8_t*)0x7fff001ff220 = 0x0;
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint128_t*)0x7fff001ff218 = 0x2;
    *(uint8_t*)0x7fff001ff217 = 0x0;
    *(uint8_t*)0x7fff001ff216 = 0x0;
    *(uint8_t*)0x7fff001ff215 = 0x0;
    *(uint8_t*)0x7fff001ff214 = 0x0;
    *(uint8_t*)0x7fff001ff213 = 0x0;
    *(uint8_t*)0x7fff001ff212 = 0x0;
    *(uint8_t*)0x7fff001ff211 = 0x0;
    *(uint8_t*)0x7fff001ff210 = 0x0;
    *(uint128_t*)0x7fff001ff208 = 0xef62a79624bcdd7f;

    // 0x1801df108: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff208 = v16311;

    // 0x1801df119: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff3af = 0xf2;
    *(uint8_t*)0x7fff001ff3ae = 0x5f;
    *(uint8_t*)0x7fff001ff3ad = 0x72;
    *(uint8_t*)0x7fff001ff3ac = 0x3c;
    *(uint8_t*)0x7fff001ff3ab = 0xa5;
    *(uint8_t*)0x7fff001ff3aa = 0x4d;
    *(uint8_t*)0x7fff001ff3a9 = 0xa7;
    *(uint64_t*)0x7fff001ff3a8 = v16332;

    // 0x180b6d610: push rbp
    *(uint8_t*)0x7fff001ff1f7 = t773;
    *(uint8_t*)0x7fff001ff1f6 = t774;
    *(uint8_t*)0x7fff001ff1f5 = t775;
    *(uint8_t*)0x7fff001ff1f4 = t776;
    *(uint8_t*)0x7fff001ff1f3 = t777;
    *(uint8_t*)0x7fff001ff1f2 = t778;
    *(uint8_t*)0x7fff001ff1f1 = t779;
    *(uint64_t*)0x7fff001ff1f0 = v15471;

    // 0x180b6d678: mov qword ptr [rsp + 0x70], rcx
    *(uint8_t*)0x7fff001ff1ef = 0xac;
    *(uint8_t*)0x7fff001ff1ee = 0x6e;
    *(uint8_t*)0x7fff001ff1ed = 0xe1;
    *(uint8_t*)0x7fff001ff1ec = 0xd2;
    *(uint8_t*)0x7fff001ff1eb = 0x96;
    *(uint8_t*)0x7fff001ff1ea = 0xe8;
    *(uint8_t*)0x7fff001ff1e9 = 0x33;
    *(uint64_t*)0x7fff001ff1e8 = v16497;

    // 0x180b6d74b: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf7e82112e5e53dc9;

    // 0x180b6d758: mov qword ptr [rsp + 0x68], rax
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint64_t*)0x7fff001ff1e0 = v16749;

    // 0x180b6d76d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x93dad6bb0c2f32e0;

    // 0x180b6d783: mov qword ptr [rsp + 0x60], rcx
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint64_t*)0x7fff001ff1d8 = v16794;

    // 0x180b6d882: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5d338867e0bc4f9e;

    // 0x180b6d8b6: mov qword ptr [rsp + 0x50], rcx
    *(uint8_t*)0x7fff001ff1cf = 0x0;
    *(uint8_t*)0x7fff001ff1ce = 0x0;
    *(uint8_t*)0x7fff001ff1cd = 0x0;
    *(uint8_t*)0x7fff001ff1cc = 0x0;
    *(uint8_t*)0x7fff001ff1cb = 0x0;
    *(uint8_t*)0x7fff001ff1ca = 0x0;
    *(uint8_t*)0x7fff001ff1c9 = 0x0;
    *(uint64_t*)0x7fff001ff1c8 = v17150;

    // 0x180b6d8e8: cmp r15, rax
    *(bytes<0>*)<sym> = 0x266d29e534232648;

    // 0x180b6d9c5: mov qword ptr [rsp + 0x58], rdx
    *(uint8_t*)0x7fff001ff1d7 = 0x0;
    *(uint8_t*)0x7fff001ff1d6 = 0x0;
    *(uint8_t*)0x7fff001ff1d5 = 0x0;
    *(uint8_t*)0x7fff001ff1d4 = 0x0;
    *(uint8_t*)0x7fff001ff1d3 = 0x0;
    *(uint8_t*)0x7fff001ff1d2 = 0x0;
    *(uint8_t*)0x7fff001ff1d1 = 0x0;
    *(uint64_t*)0x7fff001ff1d0 = v17479;

    // 0x180b6da00: mov qword ptr [rsp + 0x38], r14
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint64_t*)0x7fff001ff1b0 = v17556;

    // 0x180b6da5f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1734a20b4cffb08a;

    // 0x180b6db0d: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001ff1af = 0xf2;
    *(uint8_t*)0x7fff001ff1ae = 0x5f;
    *(uint8_t*)0x7fff001ff1ad = 0x72;
    *(uint8_t*)0x7fff001ff1ac = 0x3c;
    *(uint8_t*)0x7fff001ff1ab = 0xa5;
    *(uint8_t*)0x7fff001ff1aa = 0x4d;
    *(uint8_t*)0x7fff001ff1a9 = 0xa7;
    *(uint64_t*)0x7fff001ff1a8 = v16715;

    // 0x180b6db18: mov qword ptr [rsp + 0x48], r11
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint64_t*)0x7fff001ff1c0 = v17888;

    // 0x180b6db7d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8baf130dec51d3df;

    // 0x180b6dbaf: mov qword ptr [rsp + 0x28], rbx
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint64_t*)0x7fff001ff1a0 = v18062;

    // 0x180b6dbca: mov qword ptr [rsp + 0x40], rcx
    *(uint8_t*)0x7fff001ff1bf = 0xce;
    *(uint8_t*)0x7fff001ff1be = 0x84;
    *(uint8_t*)0x7fff001ff1bd = 0x31;
    *(uint8_t*)0x7fff001ff1bc = 0x7b;
    *(uint8_t*)0x7fff001ff1bb = 0xef;
    *(uint8_t*)0x7fff001ff1ba = 0x8d;
    *(uint8_t*)0x7fff001ff1b9 = 0x9a;
    *(uint64_t*)0x7fff001ff1b8 = v18114;

    // 0x180b6dbfc: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001ff187 = 0x46;
    *(uint8_t*)0x7fff001ff186 = 0x3e;
    *(uint8_t*)0x7fff001ff185 = 0xa6;
    *(uint8_t*)0x7fff001ff184 = 0x4a;
    *(uint8_t*)0x7fff001ff183 = 0x1f;
    *(uint8_t*)0x7fff001ff182 = 0xd9;
    *(uint8_t*)0x7fff001ff181 = 0xf1;
    *(uint64_t*)0x7fff001ff180 = v18185;

    // 0x180b6dc2b: mov qword ptr [rsp], rax
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint64_t*)0x7fff001ff178 = v18229;

    // 0x180b6dc53: mov qword ptr [rsp + 0x20], rsi
    *(uint8_t*)0x7fff001ff19f = 0x36;
    *(uint8_t*)0x7fff001ff19e = 0x4e;
    *(uint8_t*)0x7fff001ff19d = 0xf3;
    *(uint8_t*)0x7fff001ff19c = 0xad;
    *(uint8_t*)0x7fff001ff19b = 0x13;
    *(uint8_t*)0x7fff001ff19a = 0xd0;
    *(uint8_t*)0x7fff001ff199 = 0x36;
    *(uint64_t*)0x7fff001ff198 = v18265;

    // 0x180b6dc71: mov qword ptr [rsp + 0x18], rsi
    *(uint8_t*)0x7fff001ff197 = 0x6c;
    *(uint8_t*)0x7fff001ff196 = 0x64;
    *(uint8_t*)0x7fff001ff195 = 0x30;
    *(uint8_t*)0x7fff001ff194 = 0x86;
    *(uint8_t*)0x7fff001ff193 = 0xe6;
    *(uint8_t*)0x7fff001ff192 = 0x97;
    *(uint8_t*)0x7fff001ff191 = 0xf7;
    *(uint64_t*)0x7fff001ff190 = v18300;

    // 0x180b6dc8f: mov qword ptr [rsp + 0x10], rsi
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint64_t*)0x7fff001ff188 = v18335;

    // 0x180b6dcd0: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001ff20f = 0x46;
    *(uint8_t*)0x7fff001ff20e = 0x3e;
    *(uint8_t*)0x7fff001ff20d = 0xa6;
    *(uint8_t*)0x7fff001ff20c = 0x4a;
    *(uint8_t*)0x7fff001ff20b = 0x1f;
    *(uint8_t*)0x7fff001ff20a = 0xd9;
    *(uint8_t*)0x7fff001ff209 = 0xf1;
    *(uint64_t*)0x7fff001ff208 = v18385;

    // 0x180b6dd23: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001ff287 = t780;
    *(uint8_t*)0x7fff001ff286 = t781;
    *(uint8_t*)0x7fff001ff285 = t782;
    *(uint8_t*)0x7fff001ff284 = t783;
    *(uint8_t*)0x7fff001ff283 = t784;
    *(uint8_t*)0x7fff001ff282 = t785;
    *(uint8_t*)0x7fff001ff281 = t786;
    *(uint64_t*)0x7fff001ff280 = v18525;

    // 0x180b6dd87: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001ff28f = t787;
    *(uint8_t*)0x7fff001ff28e = t788;
    *(uint8_t*)0x7fff001ff28d = t789;
    *(uint8_t*)0x7fff001ff28c = t790;
    *(uint8_t*)0x7fff001ff28b = t791;
    *(uint8_t*)0x7fff001ff28a = t792;
    *(uint8_t*)0x7fff001ff289 = t793;
    *(uint64_t*)0x7fff001ff288 = v18673;

    // 0x180b6dd9f: mov qword ptr [r12 + 0xa0], r10
    *(uint8_t*)0x7fff001ff2af = t794;
    *(uint8_t*)0x7fff001ff2ae = t795;
    *(uint8_t*)0x7fff001ff2ad = t796;
    *(uint8_t*)0x7fff001ff2ac = t797;
    *(uint8_t*)0x7fff001ff2ab = t798;
    *(uint8_t*)0x7fff001ff2aa = t799;
    *(uint8_t*)0x7fff001ff2a9 = t800;
    *(uint64_t*)0x7fff001ff2a8 = v18720;

    // 0x180b6ddbb: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001ff3a7 = 0xd4;
    *(uint8_t*)0x7fff001ff3a6 = 0x9d;
    *(uint8_t*)0x7fff001ff3a5 = 0x28;
    *(uint8_t*)0x7fff001ff3a4 = 0x17;
    *(uint8_t*)0x7fff001ff3a3 = 0xf7;
    *(uint8_t*)0x7fff001ff3a2 = 0xfc;
    *(uint8_t*)0x7fff001ff3a1 = 0x80;
    *(uint64_t*)0x7fff001ff3a0 = v18749;

    // 0x1803f8d36: call 0x180390039
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x1;
    *(uint8_t*)0x7fff001ff203 = 0x80;
    *(uint8_t*)0x7fff001ff202 = 0x3f;
    *(uint8_t*)0x7fff001ff201 = 0x8d;
    *(uint64_t*)0x7fff001ff200 = 0x1803f8d3b;
```
