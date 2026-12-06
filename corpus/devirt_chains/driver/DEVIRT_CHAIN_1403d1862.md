# Devirtualized pseudocode — chain driver_1403d1862

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d1862` |
| seed | `0x2602efb2adf5e203` |
| insns_emulated | `3380` |
| expected_insns | `828` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8ce07` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 799 |
| raw mem_writes | 5886 |
| stmts after lifting | 1789 |
| constant-only writes before fold | 978 |
| constant-only writes after fold  | 978 |
| byte-stores coalesced | 84 |
| stmts killed by DCE | 484 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8ce09
```

## CSE common sub-expressions

```
    t1 = (v4466 ^ v4464)
    t2 = (v4468 * v4464)
    t3 = (v4479 >> 0x3c)
    t4 = (v4488 >> 0x20)
    t5 = (v4490 >> (zext<64>(extract<7:0>(v4481)) & 0x3f))
    t6 = (v4506 ^ v4504)
    t7 = (v4508 * v4504)
    t8 = (v4519 >> 0x3c)
    t9 = (v4528 >> 0x20)
   t10 = (v4530 >> (zext<64>(extract<7:0>(v4521)) & 0x3f))
   t11 = (v4497 ^ v4475)
   t12 = (v4544 * v4464)
   t13 = (v4537 ^ v4515)
   t14 = (v4555 * v4504)
   t15 = (v4568 ^ v4566)
   t16 = (v4570 * v4566)
   t17 = (v4581 >> 0x3c)
   t18 = (v4590 >> 0x20)
   t19 = (v4592 >> (zext<64>(extract<7:0>(v4583)) & 0x3f))
   t20 = (v4599 ^ v4577)
   t21 = (v4606 * v4566)
   t22 = (v4613 ^ v4562)
   t23 = (v4626 ^ v4624)
   t24 = (v4628 * v4624)
   t25 = (v4639 >> 0x3c)
   t26 = (v4648 >> 0x20)
   t27 = (v4650 >> (zext<64>(extract<7:0>(v4641)) & 0x3f))
   t28 = (v4664 ^ v4617)
   t29 = (v4657 ^ v4635)
   t30 = (v4673 * v4624)
   t31 = (v4680 ^ v4562)
   t32 = (v4691 ^ v4684)
   t33 = (v4551 ^ v4562)
   t34 = (v4718 + v4700)
   t35 = (v4693 | v4666)
   t36 = concat(0x0, ((v4740 == 1) ? 0x1 : 0x0))
   t37 = (v4746 ^ v4744)
   t38 = (v4748 * v4744)
   t39 = (v4759 >> 0x3c)
   t40 = (v4768 >> 0x20)
   t41 = (v4770 >> (zext<64>(extract<7:0>(v4761)) & 0x3f))
   t42 = (v4777 ^ v4755)
   t43 = (v4784 * v4744)
   t44 = (v4791 ^ v4562)
   t45 = concat(0x0, ((v4810 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4816)
   t47 = (v4839 ^ v4837)
   t48 = (v4841 * v4837)
   t49 = (v4852 >> 0x3c)
   t50 = (v4861 >> 0x20)
   t51 = (v4863 >> (zext<64>(extract<7:0>(v4854)) & 0x3f))
   t52 = (v4879 ^ v4877)
   t53 = (v4881 * v4877)
   t54 = (v4892 >> 0x3c)
   t55 = (v4901 >> 0x20)
   t56 = (v4903 >> (zext<64>(extract<7:0>(v4894)) & 0x3f))
   t57 = (v4870 ^ v4848)
   t58 = (v4917 * v4837)
   t59 = (v4910 ^ v4888)
   t60 = (v4928 * v4877)
   t61 = (v4935 ^ v4924)
   t62 = (v4946 ^ v4939)
   t63 = (v4957 ^ v4955)
   t64 = (v4959 * v4955)
   t65 = (v4970 >> 0x3c)
   t66 = (v4979 >> 0x20)
   t67 = (v4981 >> (zext<64>(extract<7:0>(v4972)) & 0x3f))
   t68 = (v4988 ^ v4966)
   t69 = (v4995 * v4955)
   t70 = (v5002 ^ v4924)
   t71 = (v5013 ^ v5006)
   t72 = (v4720 * v4824)
   t73 = (v5050 - v5022)
   t74 = (v5015 | v4948)
   t75 = concat(extract<63:8>(v4948), ((v5069 == 1) ? 0x1 : 0x0))
   t76 = (v5075 ^ v5073)
   t77 = (v5077 * v5073)
   t78 = (v5088 >> 0x3c)
   t79 = (v5097 >> 0x20)
   t80 = (v5099 >> (zext<64>(extract<7:0>(v5090)) & 0x3f))
   t81 = (v5106 ^ v5084)
   t82 = (v5197 * v5073)
   t83 = concat(0x0, (0x1 & ((v5069 == 1) ? 0x1 : 0x0)))
   t84 = (v5204 ^ v4924)
   t85 = concat(0x0, ((v5232 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5239)
   t87 = zext<?>(v5242)
   t88 = (v4462 ^ v5263)
   t89 = (v5265 * v5263)
   t90 = (v5276 >> 0x3c)
   t91 = (v5285 >> 0x20)
   t92 = (v5287 >> (zext<64>(extract<7:0>(v5278)) & 0x3f))
   t93 = (v5294 ^ v5272)
   t94 = (v5301 * v5263)
   t95 = (v5308 ^ v4924)
   t96 = (v5060 + v5022)
   t97 = (v5312 - v5319)
   t98 = (v5335 + v5327)
   t99 = (v5337 * v5250)
  t100 = (v5345 + v5319)
  t101 = (v5359 ^ v5357)
  t102 = (v5361 * v5357)
  t103 = (v5372 >> 0x3c)
  t104 = (v5381 >> 0x20)
  t105 = (v5383 >> (zext<64>(extract<7:0>(v5374)) & 0x3f))
  t106 = (v5399 ^ v5397)
  t107 = (v5401 * v5397)
  t108 = (v5412 >> 0x3c)
  t109 = (v5421 >> 0x20)
  t110 = (v5423 >> (zext<64>(extract<7:0>(v5414)) & 0x3f))
  t111 = (v5390 ^ v5368)
  t112 = (v5437 * v5357)
  t113 = (v5430 ^ v5408)
  t114 = (v5448 * v5397)
  t115 = (v5455 ^ v5444)
  t116 = (v5466 ^ v5459)
  t117 = (v5477 ^ v5475)
  t118 = (v5479 * v5475)
  t119 = (v5490 >> 0x3c)
  t120 = (v5499 >> 0x20)
  t121 = (v5501 >> (zext<64>(extract<7:0>(v5492)) & 0x3f))
  t122 = (v5508 ^ v5486)
  t123 = (v5515 * v5475)
  t124 = (v5522 ^ v5444)
  t125 = (v5533 ^ v5526)
  t126 = (v5544 ^ v5542)
  t127 = (v5546 * v5542)
  t128 = (v5557 >> 0x3c)
  t129 = (v5566 >> 0x20)
  t130 = (v5568 >> (zext<64>(extract<7:0>(v5559)) & 0x3f))
  t131 = (v5535 | v5468)
  t132 = (v5575 ^ v5553)
  t133 = (v5589 * v5542)
  t134 = (v5596 ^ v5444)
  t135 = (v5607 ^ v5600)
  t136 = (v5627 - v5349)
  t137 = (v5609 | v5582)
  t138 = concat(0x0, ((v5659 == 1) ? 0x1 : 0x0))
  t139 = (v5687 ^ v5685)
  t140 = (v5689 * v5685)
  t141 = (v5700 >> 0x3c)
  t142 = (v5709 >> 0x20)
  t143 = (v5711 >> (zext<64>(extract<7:0>(v5702)) & 0x3f))
  t144 = (v5718 ^ v5696)
  t145 = (v5725 * v5685)
  t146 = (v5732 ^ v5444)
  t147 = (v5754 - v5349)
  t148 = (v5772 + v5764)
  t149 = (v5786 ^ v5782)
  t150 = (v5788 * v5782)
  t151 = (v5799 >> 0x3c)
  t152 = (v5808 >> 0x20)
  t153 = (v5810 >> (zext<64>(extract<7:0>(v5801)) & 0x3f))
  t154 = (v5826 ^ v5824)
  t155 = (v5828 * v5824)
  t156 = (v5839 >> 0x3c)
  t157 = (v5848 >> 0x20)
  t158 = (v5850 >> (zext<64>(extract<7:0>(v5841)) & 0x3f))
  t159 = (v5817 ^ v5795)
  t160 = (v5864 * v5782)
  t161 = (v5857 ^ v5835)
  t162 = (v5875 * v5824)
  t163 = (v5871 ^ v5882)
  t164 = (v5893 ^ v5886)
  t165 = (v5904 ^ v5902)
  t166 = (v5906 * v5902)
  t167 = (v5917 >> 0x3c)
  t168 = (v5926 >> 0x20)
  t169 = (v5928 >> (zext<64>(extract<7:0>(v5919)) & 0x3f))
  t170 = (v5935 ^ v5913)
  t171 = (v5942 * v5902)
  t172 = (v5949 ^ v5882)
  t173 = (v5960 ^ v5953)
  t174 = (v5994 - v5986)
  t175 = (v5962 | v5895)
  t176 = concat(extract<63:8>(v5895), ((v6026 == 1) ? 0x1 : 0x0))
  t177 = concat(extract<63:8>(v5895), 0x0)
  t178 = (v6039 ^ v6037)
  t179 = (v6041 * v6037)
  t180 = (v6052 >> 0x3c)
  t181 = (v6061 >> 0x20)
  t182 = (v6063 >> (zext<64>(extract<7:0>(v6054)) & 0x3f))
  t183 = (v6070 ^ v6048)
  t184 = (v6077 * v6037)
  t185 = (v6084 ^ v5882)
  t186 = concat(0x0, ((v6110 == 1) ? 0x1 : 0x0))
  t187 = (v6116 ^ v6114)
  t188 = (v6118 * v6114)
  t189 = (v6129 >> 0x3c)
  t190 = (v6138 >> 0x20)
  t191 = (v6140 >> (zext<64>(extract<7:0>(v6131)) & 0x3f))
  t192 = (v6147 ^ v6125)
  t193 = (v6163 * v6114)
  t194 = (v6170 ^ v5882)
  t195 = (v6174 - v5349)
  t196 = (v6213 + v6205)
  t197 = (v5986 + v5115)
  t198 = (v6239 + v6231)
  t199 = (v6272 * v6274)
  t200 = (v6280 + v6276)
  t201 = (v6276 - v6292)
  t202 = (v6315 + v6307)
  t203 = (v6317 * v6325)
  t204 = (v6325 | v6290)
  t205 = (v5128 - v5784)
  t206 = (v6350 * v6274)
  t207 = (v6373 * v6274)
  t208 = (v6274 * v6340)
  t209 = (v6383 - v5784)
  t210 = (v6385 - v6379)
  t211 = (v6393 * v6331)
  t212 = (v6401 + v6379)
  t213 = (v6307 - v6327)
  t214 = (v6432 + v6424)
  t215 = (v6454 + v6446)
  t216 = (v6478 + v6470)
  t217 = (v6338 + v6413)
  t218 = (v6340 - v6413)
  t219 = -(v6527)
  t220 = -(v6369)
  t221 = (v6583 * v6331)
  t222 = (v6369 + v6595)
  t223 = (v6597 + v6591)
  t224 = (v6591 + v6369)
  t225 = (v6615 - v6607)
  t226 = (v6607 + v6595)
  t227 = (v6633 - v6625)
  t228 = (v6697 - v6699)
  t229 = (v6701 + v6690)
  t230 = (v6717 + v6709)
  t231 = (v6759 + v6761)
  t232 = (v6752 - v6763)
  t233 = (v6781 + v6771)
  t234 = (v6795 + v6779)
  t235 = (v6824 + v5736)
  t236 = (v6375 + v6838)
  t237 = (v6877 + v6292)
  t238 = (v6885 + v6327)
  t239 = (v6925 + v6917)
  t240 = (v6927 + v6557)
  t241 = extract<63:56>(v2048)
  t242 = extract<55:48>(v2048)
  t243 = extract<47:40>(v2048)
  t244 = extract<39:32>(v2048)
  t245 = extract<31:24>(v2048)
  t246 = extract<23:16>(v2048)
  t247 = extract<15:8>(v2048)
  t248 = extract<63:56>(v2050)
  t249 = extract<55:48>(v2050)
  t250 = extract<47:40>(v2050)
  t251 = extract<39:32>(v2050)
  t252 = extract<31:24>(v2050)
  t253 = extract<23:16>(v2050)
  t254 = extract<15:8>(v2050)
  t255 = extract<63:56>(v2054)
  t256 = extract<55:48>(v2054)
  t257 = extract<47:40>(v2054)
  t258 = extract<39:32>(v2054)
  t259 = extract<31:24>(v2054)
  t260 = extract<23:16>(v2054)
  t261 = extract<15:8>(v2054)
  t262 = extract<63:56>(v2058)
  t263 = extract<55:48>(v2058)
  t264 = extract<47:40>(v2058)
  t265 = extract<39:32>(v2058)
  t266 = extract<31:24>(v2058)
  t267 = extract<23:16>(v2058)
  t268 = extract<15:8>(v2058)
  t269 = extract<63:56>(v2056)
  t270 = extract<55:48>(v2056)
  t271 = extract<47:40>(v2056)
  t272 = extract<39:32>(v2056)
  t273 = extract<31:24>(v2056)
  t274 = extract<23:16>(v2056)
  t275 = extract<15:8>(v2056)
  t276 = extract<63:56>(v2051)
  t277 = extract<55:48>(v2051)
  t278 = extract<47:40>(v2051)
  t279 = extract<39:32>(v2051)
  t280 = extract<31:24>(v2051)
  t281 = extract<23:16>(v2051)
  t282 = extract<15:8>(v2051)
  t283 = extract<63:56>(v2053)
  t284 = extract<55:48>(v2053)
  t285 = extract<47:40>(v2053)
  t286 = extract<39:32>(v2053)
  t287 = extract<31:24>(v2053)
  t288 = extract<23:16>(v2053)
  t289 = extract<15:8>(v2053)
  t290 = extract<63:56>(v2055)
  t291 = extract<55:48>(v2055)
  t292 = extract<47:40>(v2055)
  t293 = extract<39:32>(v2055)
  t294 = extract<31:24>(v2055)
  t295 = extract<23:16>(v2055)
  t296 = extract<15:8>(v2055)
  t297 = extract<63:56>(v2057)
  t298 = extract<55:48>(v2057)
  t299 = extract<47:40>(v2057)
  t300 = extract<39:32>(v2057)
  t301 = extract<31:24>(v2057)
  t302 = extract<23:16>(v2057)
  t303 = extract<15:8>(v2057)
  t304 = extract<63:56>(v2403)
  t305 = extract<55:48>(v2403)
  t306 = extract<47:40>(v2403)
  t307 = extract<39:32>(v2403)
  t308 = extract<31:24>(v2403)
  t309 = extract<23:16>(v2403)
  t310 = extract<15:8>(v2403)
  t311 = extract<63:56>(v2059)
  t312 = extract<55:48>(v2059)
  t313 = extract<47:40>(v2059)
  t314 = extract<39:32>(v2059)
  t315 = extract<31:24>(v2059)
  t316 = extract<23:16>(v2059)
  t317 = extract<15:8>(v2059)
  t318 = extract<63:56>(v2049)
  t319 = extract<55:48>(v2049)
  t320 = extract<47:40>(v2049)
  t321 = extract<39:32>(v2049)
  t322 = extract<31:24>(v2049)
  t323 = extract<23:16>(v2049)
  t324 = extract<15:8>(v2049)
  t325 = extract<63:56>(v4700)
  t326 = extract<55:48>(v4700)
  t327 = extract<47:40>(v4700)
  t328 = extract<39:32>(v4700)
  t329 = extract<31:24>(v4700)
  t330 = extract<23:16>(v4700)
  t331 = extract<15:8>(v4700)
  t332 = (v4795 - v4802)
  t333 = (extract<31:0>(v4814) & extract<31:0>(v4742))
  t334 = extract<63:56>(v4817)
  t335 = extract<55:48>(v4817)
  t336 = extract<47:40>(v4817)
  t337 = extract<39:32>(v4817)
  t338 = extract<31:24>(v4816)
  t339 = extract<23:16>(v4816)
  t340 = extract<15:8>(v4816)
  t341 = extract<63:56>(v5130)
  t342 = extract<55:48>(v5130)
  t343 = extract<47:40>(v5130)
  t344 = extract<39:32>(v5130)
  t345 = extract<31:24>(v5130)
  t346 = extract<23:16>(v5130)
  t347 = extract<15:8>(v5130)
  t348 = extract<63:56>(v5156)
  t349 = extract<55:48>(v5156)
  t350 = extract<47:40>(v5156)
  t351 = extract<39:32>(v5156)
  t352 = extract<31:24>(v5156)
  t353 = extract<23:16>(v5156)
  t354 = extract<15:8>(v5156)
  t355 = extract<63:56>(v5169)
  t356 = extract<55:48>(v5169)
  t357 = extract<47:40>(v5169)
  t358 = extract<39:32>(v5169)
  t359 = extract<31:24>(v5169)
  t360 = extract<23:16>(v5169)
  t361 = extract<15:8>(v5169)
  t362 = (v5217 - v5224)
  t363 = (0x1 & ((v5069 == 1) ? 0x1 : 0x0))
  t364 = zext<?>(v5238)
  t365 = (extract<31:0>(v5236) & v5239)
  t366 = extract<63:56>(v5243)
  t367 = extract<55:48>(v5243)
  t368 = extract<47:40>(v5243)
  t369 = extract<39:32>(v5243)
  t370 = extract<31:24>(v5242)
  t371 = extract<23:16>(v5242)
  t372 = extract<15:8>(v5242)
  t373 = extract<63:56>(v5736)
  t374 = extract<55:48>(v5736)
  t375 = extract<47:40>(v5736)
  t376 = extract<39:32>(v5736)
  t377 = extract<31:24>(v5736)
  t378 = extract<23:16>(v5736)
  t379 = extract<15:8>(v5736)
  t380 = (v6088 - v6095)
  t381 = extract<63:56>(v6253)
  t382 = extract<55:48>(v6253)
  t383 = extract<47:40>(v6253)
  t384 = extract<39:32>(v6253)
  t385 = extract<31:24>(v6253)
  t386 = extract<23:16>(v6253)
  t387 = extract<15:8>(v6253)
  t388 = extract<63:56>(v6292)
  t389 = extract<55:48>(v6292)
  t390 = extract<47:40>(v6292)
  t391 = extract<39:32>(v6292)
  t392 = extract<31:24>(v6292)
  t393 = extract<23:16>(v6292)
  t394 = extract<15:8>(v6292)
  t395 = extract<63:56>(v6557)
  t396 = extract<55:48>(v6557)
  t397 = extract<47:40>(v6557)
  t398 = extract<39:32>(v6557)
  t399 = extract<31:24>(v6557)
  t400 = extract<23:16>(v6557)
  t401 = extract<15:8>(v6557)
  t402 = extract<63:56>(v6547)
  t403 = extract<55:48>(v6547)
  t404 = extract<47:40>(v6547)
  t405 = extract<39:32>(v6547)
  t406 = extract<31:24>(v6547)
  t407 = extract<23:16>(v6547)
  t408 = extract<15:8>(v6547)
  t409 = extract<63:56>(v6667)
  t410 = extract<55:48>(v6667)
  t411 = extract<47:40>(v6667)
  t412 = extract<39:32>(v6667)
  t413 = extract<31:24>(v6667)
  t414 = extract<23:16>(v6667)
  t415 = extract<15:8>(v6667)
  t416 = extract<63:56>(v6731)
  t417 = extract<55:48>(v6731)
  t418 = extract<47:40>(v6731)
  t419 = extract<39:32>(v6731)
  t420 = extract<31:24>(v6731)
  t421 = extract<23:16>(v6731)
  t422 = extract<15:8>(v6731)
  t423 = extract<63:56>(v6805)
  t424 = extract<55:48>(v6805)
  t425 = extract<47:40>(v6805)
  t426 = extract<39:32>(v6805)
  t427 = extract<31:24>(v6805)
  t428 = extract<23:16>(v6805)
  t429 = extract<15:8>(v6805)
  t430 = extract<7:0>(v7001)
  t431 = (0x2 * extract<7:0>(v7001))
  t432 = (0x3 * extract<7:0>(v7001))
  t433 = (0x4 * extract<7:0>(v7001))
  t434 = (0x5 * extract<7:0>(v7001))
  t435 = (0x6 * extract<7:0>(v7001))
  t436 = (0x7 * extract<7:0>(v7001))
  t437 = (0x8 * extract<7:0>(v7001))
  t438 = (0x9 * extract<7:0>(v7001))
  t439 = (0xa * extract<7:0>(v7001))
  t440 = (0xb * extract<7:0>(v7001))
  t441 = (0xc * extract<7:0>(v7001))
  t442 = (0xd * extract<7:0>(v7001))
  t443 = (0xe * extract<7:0>(v7001))
  t444 = (0xf * extract<7:0>(v7001))
  t445 = (0x10 * extract<7:0>(v7001))
  t446 = (0x11 * extract<7:0>(v7001))
  t447 = (0x12 * extract<7:0>(v7001))
  t448 = (0x13 * extract<7:0>(v7001))
  t449 = (0x14 * extract<7:0>(v7001))
  t450 = (0x15 * extract<7:0>(v7001))
  t451 = (0x16 * extract<7:0>(v7001))
  t452 = (0x17 * extract<7:0>(v7001))
  t453 = (0x18 * extract<7:0>(v7001))
  t454 = (0x19 * extract<7:0>(v7001))
  t455 = (0x1a * extract<7:0>(v7001))
  t456 = (0x1b * extract<7:0>(v7001))
  t457 = (0x1c * extract<7:0>(v7001))
  t458 = (0x1d * extract<7:0>(v7001))
  t459 = (0x1e * extract<7:0>(v7001))
  t460 = (0x1f * extract<7:0>(v7001))
  t461 = (0x20 * extract<7:0>(v7001))
  t462 = (0x21 * extract<7:0>(v7001))
  t463 = (0x22 * extract<7:0>(v7001))
  t464 = (0x23 * extract<7:0>(v7001))
  t465 = (0x24 * extract<7:0>(v7001))
  t466 = (0x25 * extract<7:0>(v7001))
  t467 = (0x26 * extract<7:0>(v7001))
  t468 = (0x27 * extract<7:0>(v7001))
  t469 = (0x28 * extract<7:0>(v7001))
  t470 = (0x29 * extract<7:0>(v7001))
  t471 = (0x2a * extract<7:0>(v7001))
  t472 = (0x2b * extract<7:0>(v7001))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429f0adb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140665737: mov rbp, rsp
    rbp = v2770;

    // 0x140665741: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140665769: mov rdi, rsi
    rdi = v2820;

    // 0x140665770: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140665795: imul r9, rdi
    r9 = v2856;

    // 0x1406657ef: mov r8, rdi
    r8 = v2977;

    // 0x1406657f6: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14066580e: sub rax, rcx
    rax = v3003;

    // 0x140665825: add r9, rcx
    r9 = v3033;

    // 0x140665828: add r9, rdx
    r9 = v3041;

    // 0x140665834: mov rbx, rdi
    rbx = v2992;

    // 0x14066583a: mov r11, rdi
    r11 = v2992;

    // 0x14066583d: mov r15, rdi
    r15 = v2992;

    // 0x14066584e: mov rcx, r9
    rcx = v3097;

    // 0x14066585c: mov rax, rsi
    rax = v3110;

    // 0x14066586a: add rax, rdi
    rax = v3123;

    // 0x14066586d: mov r8, rax
    r8 = v3127;

    // 0x140665870: add rax, rcx
    rax = v3103;

    // 0x14066588d: mov r14, rax
    r14 = v3137;

    // 0x140665893: add r14, r14
    r14 = v3165;

    // 0x140665896: add rax, r10
    rax = v3161;

    // 0x140665899: mov rdx, rax
    rdx = v3180;

    // 0x14066589c: sub rax, r14
    rax = v3180;

    // 0x1406658a5: mov r14, r15
    r14 = v3081;

    // 0x1406658db: mov r11, rcx
    r11 = v3154;

    // 0x140665932: mov rax, r15
    rax = v3081;

    // 0x140665946: mov rsi, rax
    rsi = v3443;

    // 0x140665949: mov rdi, rdx
    rdi = v3444;

    // 0x140665959: mov rax, rcx
    rax = v3452;

    // 0x14066595f: add rax, rsi
    rax = v3448;

    // 0x140665964: mov rsi, rax
    rsi = v3468;

    // 0x14066596a: add rsi, rsi
    rsi = v3486;

    // 0x14066596d: lea rcx, [rax + r10]
    rcx = v3161;

    // 0x140665971: mov r8, rcx
    r8 = v3501;

    // 0x140665974: sub rcx, rsi
    rcx = v3501;

    // 0x14066597a: mov rsi, rax
    rsi = v3468;

    // 0x140665990: mov rdi, rax
    rdi = v3468;

    // 0x1406659cc: mov rsi, rdx
    rsi = v3663;

    // 0x1406659db: mov rcx, r15
    rcx = v3081;

    // 0x1406659e1: mov rdx, r15
    rdx = v3081;

    // 0x1406659e4: mov r13, r15
    r13 = v3081;

    // 0x1406659f3: add rsi, r11
    rsi = v3423;

    // 0x140665a0c: mov r9, r8
    r9 = v3751;

    // 0x140665a13: add r9, rax
    r9 = v3736;

    // 0x140665a1d: mov r14, r10
    r14 = v3772;

    // 0x140665a24: add r14, r9
    r14 = v3764;

    // 0x140665a62: mov rsi, r14
    rsi = v3785;

    // 0x140665a74: mov rdi, r14
    rdi = v3785;

    // 0x140665aa3: mov rcx, r13
    rcx = v3697;

    // 0x140665af0: mov rdx, r15
    rdx = v3802;

    // 0x140665b5c: mov r15, qword ptr [rbp - 0x48]
    r15 = v2792;

    // 0x140665b8d: mov r11, r13
    r11 = v4297;

    // 0x140665b90: btr r11, 0x3f
    r11 = v4415;

    // 0x140665b9c: mov rax, qword ptr [rbp - 0x10]
    rax = v3717;

    // 0x140665ba8: add r11, rax
    r11 = v4438;

    // 0x140665bab: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x140665baf: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140665bbe: mov rdi, rdx
    rdi = v4462;

    // 0x140665bc1: xor rdi, rax
    rdi = t1;

    // 0x140665bc4: imul rdi, rax
    rdi = t2;

    // 0x140665bc8: mov rcx, rdi
    rcx = v4475;

    // 0x140665bcb: shr rcx, 0x3c
    rcx = t3;

    // 0x140665bcf: mov r10, rdi
    r10 = v4475;

    // 0x140665bd2: shr r10, 0x20
    r10 = t4;

    // 0x140665bd6: shr r10, cl
    r10 = t5;

    // 0x140665be3: mov r9, rdx
    r9 = v4462;

    // 0x140665be6: xor r9, r8
    r9 = t6;

    // 0x140665be9: imul r9, r8
    r9 = t7;

    // 0x140665bed: mov rcx, r9
    rcx = v4515;

    // 0x140665bf0: shr rcx, 0x3c
    rcx = t8;

    // 0x140665bf4: mov rsi, r9
    rsi = v4515;

    // 0x140665bf7: shr rsi, 0x20
    rsi = t9;

    // 0x140665bfb: shr rsi, cl
    rsi = t10;

    // 0x140665bfe: xor r10, rdi
    r10 = t11;

    // 0x140665c01: imul r10, rax
    r10 = t12;

    // 0x140665c05: xor rsi, r9
    rsi = t13;

    // 0x140665c08: imul rsi, r8
    rsi = t14;

    // 0x140665c16: mov r8, rdx
    r8 = v4462;

    // 0x140665c19: xor r8, rdi
    r8 = t15;

    // 0x140665c1c: imul r8, rdi
    r8 = t16;

    // 0x140665c20: mov rcx, r8
    rcx = v4577;

    // 0x140665c23: shr rcx, 0x3c
    rcx = t17;

    // 0x140665c27: mov rax, r8
    rax = v4577;

    // 0x140665c2a: shr rax, 0x20
    rax = t18;

    // 0x140665c2e: shr rax, cl
    rax = t19;

    // 0x140665c31: xor rax, r8
    rax = t20;

    // 0x140665c34: imul rax, rdi
    rax = t21;

    // 0x140665c38: xor rax, rsi
    rax = t22;

    // 0x140665c45: mov r8, rdx
    r8 = v4462;

    // 0x140665c48: xor r8, rdi
    r8 = t23;

    // 0x140665c4b: imul r8, rdi
    r8 = t24;

    // 0x140665c4f: mov rcx, r8
    rcx = v4635;

    // 0x140665c52: shr rcx, 0x3c
    rcx = t25;

    // 0x140665c56: mov r9, r8
    r9 = v4635;

    // 0x140665c59: shr r9, 0x20
    r9 = t26;

    // 0x140665c5d: shr r9, cl
    r9 = t27;

    // 0x140665c6a: xor rcx, rax
    rcx = t28;

    // 0x140665c6d: xor r9, r8
    r9 = t29;

    // 0x140665c70: imul r9, rdi
    r9 = t30;

    // 0x140665c74: xor r9, rsi
    r9 = t31;

    // 0x140665c81: xor r8, r9
    r8 = t32;

    // 0x140665c84: xor r10, rsi
    r10 = t33;

    // 0x140665c95: add rax, r10
    rax = t34;

    // 0x140665c9a: or r8, rcx
    r8 = t35;

    // 0x140665c9d: sete dil
    rdi = t36;

    // 0x140665cab: mov r9, rdx
    r9 = v4462;

    // 0x140665cae: xor r9, r8
    r9 = t37;

    // 0x140665cb1: imul r9, r8
    r9 = t38;

    // 0x140665cb5: mov rcx, r9
    rcx = v4755;

    // 0x140665cb8: shr rcx, 0x3c
    rcx = t39;

    // 0x140665cbc: mov r10, r9
    r10 = v4755;

    // 0x140665cbf: shr r10, 0x20
    r10 = t40;

    // 0x140665cc3: shr r10, cl
    r10 = t41;

    // 0x140665cc6: xor r10, r9
    r10 = t42;

    // 0x140665cc9: imul r10, r8
    r10 = t43;

    // 0x140665ccd: xor r10, rsi
    r10 = t44;

    // 0x140665ce2: sete cl
    rcx = t45;

    // 0x140665ce5: and ecx, edi
    rcx = t46;

    // 0x140665ce7: mov r14, rcx
    r14 = v4817;

    // 0x140665cfb: mov r8, rdx
    r8 = v4462;

    // 0x140665cfe: xor r8, rsi
    r8 = t47;

    // 0x140665d01: imul r8, rsi
    r8 = t48;

    // 0x140665d05: mov rcx, r8
    rcx = v4848;

    // 0x140665d08: shr rcx, 0x3c
    rcx = t49;

    // 0x140665d0c: mov rdi, r8
    rdi = v4848;

    // 0x140665d0f: shr rdi, 0x20
    rdi = t50;

    // 0x140665d13: shr rdi, cl
    rdi = t51;

    // 0x140665d20: mov r10, rdx
    r10 = v4462;

    // 0x140665d23: xor r10, r9
    r10 = t52;

    // 0x140665d26: imul r10, r9
    r10 = t53;

    // 0x140665d2a: mov rcx, r10
    rcx = v4888;

    // 0x140665d2d: shr rcx, 0x3c
    rcx = t54;

    // 0x140665d31: mov rbx, r10
    rbx = v4888;

    // 0x140665d34: shr rbx, 0x20
    rbx = t55;

    // 0x140665d38: shr rbx, cl
    rbx = t56;

    // 0x140665d3b: xor rdi, r8
    rdi = t57;

    // 0x140665d3e: imul rdi, rsi
    rdi = t58;

    // 0x140665d42: xor rbx, r10
    rbx = t59;

    // 0x140665d45: imul rbx, r9
    rbx = t60;

    // 0x140665d49: xor rbx, rdi
    rbx = t61;

    // 0x140665d56: xor rsi, rbx
    rsi = t62;

    // 0x140665d63: mov r9, rdx
    r9 = v4462;

    // 0x140665d66: xor r9, r8
    r9 = t63;

    // 0x140665d69: imul r9, r8
    r9 = t64;

    // 0x140665d6d: mov rcx, r9
    rcx = v4966;

    // 0x140665d70: shr rcx, 0x3c
    rcx = t65;

    // 0x140665d74: mov r10, r9
    r10 = v4966;

    // 0x140665d77: shr r10, 0x20
    r10 = t66;

    // 0x140665d7b: shr r10, cl
    r10 = t67;

    // 0x140665d7e: xor r10, r9
    r10 = t68;

    // 0x140665d81: imul r10, r8
    r10 = t69;

    // 0x140665d85: xor r10, rdi
    r10 = t70;

    // 0x140665d92: xor rcx, r10
    rcx = t71;

    // 0x140665d95: imul rax, r14
    rax = t72;

    // 0x140665d9c: mov r13, r15
    r13 = v4325;

    // 0x140665d9f: mov r15, qword ptr [rbp - 8]
    r15 = v2820;

    // 0x140665db7: sub r9, rax
    r9 = t73;

    // 0x140665dba: imul r9, r8
    r9 = v5052;

    // 0x140665dbe: or rcx, rsi
    rcx = t74;

    // 0x140665dc1: sete sil
    rsi = t75;

    // 0x140665dcf: mov r10, rdx
    r10 = v4462;

    // 0x140665dd2: xor r10, r8
    r10 = t76;

    // 0x140665dd5: imul r10, r8
    r10 = t77;

    // 0x140665dd9: mov rcx, r10
    rcx = v5084;

    // 0x140665ddc: shr rcx, 0x3c
    rcx = t78;

    // 0x140665de0: mov r14, r10
    r14 = v5084;

    // 0x140665de3: shr r14, 0x20
    r14 = t79;

    // 0x140665de7: shr r14, cl
    r14 = t80;

    // 0x140665dea: mov rcx, r12
    rcx = v4460;

    // 0x140665ded: mov rbx, qword ptr [r12]
    rbx = v2710;

    // 0x140665df5: mov rbx, qword ptr [r12 + 8]
    rbx = v2048;

    // 0x140665dfa: mov r12, qword ptr [r12 + 0x88]
    r12 = v2058;

    // 0x140665e06: mov r12, qword ptr [rcx + 0xc0]
    r12 = v2390;

    // 0x140665e14: mov r12, qword ptr [rcx + 0x100]
    r12 = v2055;

    // 0x140665e1f: mov r12, qword ptr [rcx + 0x170]
    r12 = v2049;

    // 0x140665e37: mov r12, qword ptr [rbp - 0x20]
    r12 = v3049;

    // 0x140665e3f: xor r14, r10
    r14 = t81;

    // 0x140665e42: imul r14, r8
    r14 = t82;

    // 0x140665e46: mov r8, r15
    r8 = v5030;

    // 0x140665e49: and r8b, sil
    r8 = t83;

    // 0x140665e4c: xor r14, rdi
    r14 = t84;

    // 0x140665e61: sete sil
    rsi = t85;

    // 0x140665e65: movzx ecx, r8b
    rcx = t86;

    // 0x140665e69: and esi, ecx
    rsi = t87;

    // 0x140665e6b: mov r10, rsi
    r10 = v5243;

    // 0x140665e7c: xor rdx, rsi
    rdx = t88;

    // 0x140665e7f: imul rdx, rsi
    rdx = t89;

    // 0x140665e83: mov rcx, rdx
    rcx = v5272;

    // 0x140665e86: shr rcx, 0x3c
    rcx = t90;

    // 0x140665e8a: mov r8, rdx
    r8 = v5272;

    // 0x140665e8d: shr r8, 0x20
    r8 = t91;

    // 0x140665e91: shr r8, cl
    r8 = t92;

    // 0x140665e94: xor r8, rdx
    r8 = t93;

    // 0x140665e97: imul r8, rsi
    r8 = t94;

    // 0x140665e9b: xor r8, rdi
    r8 = t95;

    // 0x140665e9e: add r9, rax
    r9 = t96;

    // 0x140665ea1: sub r8, r9
    r8 = t97;

    // 0x140665eae: add r11, r8
    r11 = t98;

    // 0x140665eb1: imul r11, r10
    r11 = t99;

    // 0x140665eb5: add r11, r9
    r11 = t100;

    // 0x140665ec2: mov rsi, rbx
    rsi = v5128;

    // 0x140665ec5: xor rsi, rax
    rsi = t101;

    // 0x140665ec8: imul rsi, rax
    rsi = t102;

    // 0x140665ecc: mov rcx, rsi
    rcx = v5368;

    // 0x140665ecf: shr rcx, 0x3c
    rcx = t103;

    // 0x140665ed3: mov rdx, rsi
    rdx = v5368;

    // 0x140665ed6: shr rdx, 0x20
    rdx = t104;

    // 0x140665eda: shr rdx, cl
    rdx = t105;

    // 0x140665ee7: mov r8, rbx
    r8 = v5128;

    // 0x140665eea: xor r8, rdi
    r8 = t106;

    // 0x140665eed: imul r8, rdi
    r8 = t107;

    // 0x140665ef1: mov rcx, r8
    rcx = v5408;

    // 0x140665ef4: shr rcx, 0x3c
    rcx = t108;

    // 0x140665ef8: mov r9, r8
    r9 = v5408;

    // 0x140665efb: shr r9, 0x20
    r9 = t109;

    // 0x140665eff: shr r9, cl
    r9 = t110;

    // 0x140665f02: xor rdx, rsi
    rdx = t111;

    // 0x140665f05: imul rdx, rax
    rdx = t112;

    // 0x140665f09: xor r9, r8
    r9 = t113;

    // 0x140665f0c: imul r9, rdi
    r9 = t114;

    // 0x140665f10: xor r9, rdx
    r9 = t115;

    // 0x140665f1d: xor rax, r9
    rax = t116;

    // 0x140665f2a: mov rdi, rbx
    rdi = v5128;

    // 0x140665f2d: xor rdi, rsi
    rdi = t117;

    // 0x140665f30: imul rdi, rsi
    rdi = t118;

    // 0x140665f34: mov rcx, rdi
    rcx = v5486;

    // 0x140665f37: shr rcx, 0x3c
    rcx = t119;

    // 0x140665f3b: mov r8, rdi
    r8 = v5486;

    // 0x140665f3e: shr r8, 0x20
    r8 = t120;

    // 0x140665f42: shr r8, cl
    r8 = t121;

    // 0x140665f45: xor r8, rdi
    r8 = t122;

    // 0x140665f48: imul r8, rsi
    r8 = t123;

    // 0x140665f4c: xor r8, rdx
    r8 = t124;

    // 0x140665f59: xor rsi, r8
    rsi = t125;

    // 0x140665f66: mov r8, rbx
    r8 = v5128;

    // 0x140665f69: xor r8, rdi
    r8 = t126;

    // 0x140665f6c: imul r8, rdi
    r8 = t127;

    // 0x140665f70: mov rcx, r8
    rcx = v5553;

    // 0x140665f73: shr rcx, 0x3c
    rcx = t128;

    // 0x140665f77: mov r9, r8
    r9 = v5553;

    // 0x140665f7a: shr r9, 0x20
    r9 = t129;

    // 0x140665f7e: shr r9, cl
    r9 = t130;

    // 0x140665f81: or rsi, rax
    rsi = t131;

    // 0x140665f84: xor r9, r8
    r9 = t132;

    // 0x140665f87: imul r9, rdi
    r9 = t133;

    // 0x140665f8b: xor r9, rdx
    r9 = t134;

    // 0x140665f98: xor rax, r9
    rax = t135;

    // 0x140665f9b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2896;

    // 0x140665fae: sub r8, r11
    r8 = t136;

    // 0x140665fbc: or rax, rsi
    rax = t137;

    // 0x140665fc4: sete al
    rax = t138;

    // 0x140665fc9: mov r15, rax
    r15 = v5665;

    // 0x140665fda: mov rsi, rbx
    rsi = v5128;

    // 0x140665fdd: xor rsi, rax
    rsi = t139;

    // 0x140665fe0: imul rsi, rax
    rsi = t140;

    // 0x140665fe4: mov rcx, rsi
    rcx = v5696;

    // 0x140665fe7: shr rcx, 0x3c
    rcx = t141;

    // 0x140665feb: mov rdi, rsi
    rdi = v5696;

    // 0x140665fee: shr rdi, 0x20
    rdi = t142;

    // 0x140665ff2: shr rdi, cl
    rdi = t143;

    // 0x140665ff5: xor rdi, rsi
    rdi = t144;

    // 0x140665ff8: imul rdi, rax
    rdi = t145;

    // 0x140665ffc: xor rdi, rdx
    rdi = t146;

    // 0x140666003: mov rax, rdi
    rax = v5736;

    // 0x140666006: sub rax, r11
    rax = t147;

    // 0x140666009: sub rax, r8
    rax = v5756;

    // 0x140666016: add rdi, rax
    rdi = t148;

    // 0x140666023: mov r12, qword ptr [rbp - 0x68]
    r12 = v5130;

    // 0x140666027: mov r9, r12
    r9 = v5784;

    // 0x14066602a: xor r9, rsi
    r9 = t149;

    // 0x14066602d: imul r9, rsi
    r9 = t150;

    // 0x140666031: mov rcx, r9
    rcx = v5795;

    // 0x140666034: shr rcx, 0x3c
    rcx = t151;

    // 0x140666038: mov rdx, r9
    rdx = v5795;

    // 0x14066603b: shr rdx, 0x20
    rdx = t152;

    // 0x14066603f: shr rdx, cl
    rdx = t153;

    // 0x14066604c: mov r14, r12
    r14 = v5784;

    // 0x14066604f: xor r14, r10
    r14 = t154;

    // 0x140666052: imul r14, r10
    r14 = t155;

    // 0x140666056: mov rcx, r14
    rcx = v5835;

    // 0x140666059: shr rcx, 0x3c
    rcx = t156;

    // 0x14066605d: mov rax, r14
    rax = v5835;

    // 0x140666060: shr rax, 0x20
    rax = t157;

    // 0x140666064: shr rax, cl
    rax = t158;

    // 0x140666067: xor rdx, r9
    rdx = t159;

    // 0x14066606a: imul rdx, rsi
    rdx = t160;

    // 0x14066606e: xor rax, r14
    rax = t161;

    // 0x140666071: imul rax, r10
    rax = t162;

    // 0x140666075: xor rdx, rax
    rdx = t163;

    // 0x140666082: xor r9, rdx
    r9 = t164;

    // 0x14066608f: mov rsi, r12
    rsi = v5784;

    // 0x140666092: xor rsi, rdx
    rsi = t165;

    // 0x140666095: imul rsi, rdx
    rsi = t166;

    // 0x140666099: mov rcx, rsi
    rcx = v5913;

    // 0x14066609c: shr rcx, 0x3c
    rcx = t167;

    // 0x1406660a0: mov r10, rsi
    r10 = v5913;

    // 0x1406660a3: shr r10, 0x20
    r10 = t168;

    // 0x1406660a7: shr r10, cl
    r10 = t169;

    // 0x1406660aa: xor r10, rsi
    r10 = t170;

    // 0x1406660ad: imul r10, rdx
    r10 = t171;

    // 0x1406660b1: xor r10, rax
    r10 = t172;

    // 0x1406660be: xor rcx, r10
    rcx = t173;

    // 0x1406660c5: mov r14, qword ptr [rbp - 0x18]
    r14 = v2977;

    // 0x1406660d3: add rdx, r11
    rdx = v5349;

    // 0x1406660e0: sub rsi, rdx
    rsi = t174;

    // 0x1406660ef: or rcx, r9
    rcx = t175;

    // 0x1406660f2: sete r9b
    r9 = t176;

    // 0x1406660f6: and r9b, r14b
    r9 = t177;

    // 0x140666103: mov r14, r12
    r14 = v5784;

    // 0x140666106: xor r14, r10
    r14 = t178;

    // 0x140666109: imul r14, r10
    r14 = t179;

    // 0x14066610d: mov rcx, r14
    rcx = v6048;

    // 0x140666110: shr rcx, 0x3c
    rcx = t180;

    // 0x140666114: mov r15, r14
    r15 = v6048;

    // 0x140666117: shr r15, 0x20
    r15 = t181;

    // 0x14066611b: shr r15, cl
    r15 = t182;

    // 0x14066611e: xor r15, r14
    r15 = t183;

    // 0x140666121: imul r15, r10
    r15 = t184;

    // 0x140666125: xor r15, rax
    r15 = t185;

    // 0x140666138: sete r14b
    r14 = t186;

    // 0x140666146: mov r15, r12
    r15 = v5784;

    // 0x140666149: xor r15, r10
    r15 = t187;

    // 0x14066614c: imul r15, r10
    r15 = t188;

    // 0x140666150: mov rcx, r15
    rcx = v6125;

    // 0x140666153: shr rcx, 0x3c
    rcx = t189;

    // 0x140666157: mov r13, r15
    r13 = v6125;

    // 0x14066615a: shr r13, 0x20
    r13 = t190;

    // 0x14066615e: shr r13, cl
    r13 = t191;

    // 0x140666168: xor r13, r15
    r13 = t192;

    // 0x14066616b: imul r13, r10
    r13 = t193;

    // 0x14066616f: xor r13, rax
    r13 = t194;

    // 0x140666172: sub r13, r11
    r13 = t195;

    // 0x140666175: sub r13, r8
    r13 = v6181;

    // 0x140666178: sub r13, rdi
    r13 = v6189;

    // 0x14066617b: sub r13, rsi
    r13 = v6197;

    // 0x140666188: add rax, r13
    rax = t196;

    // 0x14066618b: add rdx, qword ptr [rbp - 0x10]
    rdx = t197;

    // 0x14066618f: add rdx, rsi
    rdx = v6223;

    // 0x14066619c: add rcx, rdx
    rcx = t198;

    // 0x1406661a3: add rcx, rax
    rcx = v6241;

    // 0x1406661b4: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4817;

    // 0x1406661bb: imul rax, rsi
    rax = t199;

    // 0x1406661c9: add rdx, rax
    rdx = t200;

    // 0x1406661cc: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5032;

    // 0x1406661d3: imul rdx, rcx
    rdx = v6282;

    // 0x1406661db: sub rax, rdx
    rax = t201;

    // 0x1406661e8: add r10, rax
    r10 = t202;

    // 0x1406661eb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5243;

    // 0x1406661ef: imul r10, rdx
    r10 = t203;

    // 0x1406661f3: or rdx, rcx
    rdx = t204;

    // 0x1406661f6: mov r13, r12
    r13 = v5784;

    // 0x1406661f9: sub rbx, r12
    rbx = t205;

    // 0x1406661fc: mov r9, qword ptr [rbp - 0x40]
    r9 = v3998;

    // 0x140666208: imul r9, rsi
    r9 = t206;

    // 0x140666216: imul rdi, rsi
    rdi = t207;

    // 0x14066621a: imul rsi, rbx
    rsi = t208;

    // 0x14066621e: mov r8, qword ptr [rbp - 0x80]
    r8 = v5156;

    // 0x140666222: sub r8, r12
    r8 = t209;

    // 0x140666225: sub r8, rsi
    r8 = t210;

    // 0x140666228: imul r8, rdx
    r8 = t211;

    // 0x14066622c: add r8, rsi
    r8 = t212;

    // 0x14066622f: mov r12, r8
    r12 = v6405;

    // 0x140666232: mov r15, qword ptr [rbp - 0x78]
    r15 = v5637;

    // 0x140666236: or r15, qword ptr [rbp - 8]
    r15 = v5665;

    // 0x14066623a: sub rax, r10
    rax = t213;

    // 0x140666247: add r8, rax
    r8 = t214;

    // 0x14066624e: sub rax, r8
    rax = v6424;

    // 0x14066625b: add rsi, rax
    rsi = t215;

    // 0x14066625e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6004;

    // 0x140666266: sub rax, rsi
    rax = v6446;

    // 0x140666273: add r11, rax
    r11 = t216;

    // 0x14066627a: or r14, rcx
    r14 = v6464;

    // 0x14066627d: add r13, r12
    r13 = t217;

    // 0x140666280: sub rbx, r12
    rbx = t218;

    // 0x140666287: add r13, rbx
    r13 = v6499;

    // 0x14066628a: add rbx, r12
    rbx = v6413;

    // 0x14066628d: neg rbx
    rbx = t219;

    // 0x140666294: add rbx, r13
    rbx = v6519;

    // 0x140666297: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x14066629b: mov r13, qword ptr [rbp - 0x18]
    r13 = v6253;

    // 0x1406662a8: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3663;

    // 0x1406662af: sub rbx, r9
    rbx = t220;

    // 0x1406662b2: imul rbx, rdx
    rbx = t221;

    // 0x1406662b6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3423;

    // 0x1406662ba: lea rax, [r9 + rdx]
    rax = t222;

    // 0x1406662be: add rax, rbx
    rax = t223;

    // 0x1406662c1: add rbx, r9
    rbx = t224;

    // 0x1406662c4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6350;

    // 0x1406662c8: sub rcx, rbx
    rcx = t225;

    // 0x1406662cb: add rbx, rdx
    rbx = t226;

    // 0x1406662ce: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4420;

    // 0x1406662d2: sub rdx, rbx
    rdx = t227;

    // 0x1406662d9: add rax, rcx
    rax = v6599;

    // 0x1406662dc: sub rdx, rcx
    rdx = v6635;

    // 0x1406662e3: add rdx, rax
    rdx = v6647;

    // 0x1406662f8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2792;

    // 0x1406662ff: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2835;

    // 0x140666306: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5169;

    // 0x14066630d: sub rcx, rbx
    rcx = t228;

    // 0x140666310: add rcx, rax
    rcx = t229;

    // 0x14066631d: add rax, rcx
    rax = t230;

    // 0x140666324: add rax, rbx
    rax = v6699;

    // 0x14066633c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4700;

    // 0x140666340: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5115;

    // 0x140666344: add rcx, rbx
    rcx = t231;

    // 0x140666347: sub rax, rcx
    rax = t232;

    // 0x14066634a: mov rdx, rcx
    rdx = v6763;

    // 0x140666357: add rcx, rax
    rcx = t233;

    // 0x140666368: add rax, rdx
    rax = t234;

    // 0x14066636b: add rax, rcx
    rax = v6797;

    // 0x140666380: add rax, qword ptr [rbp - 0x38]
    rax = t235;

    // 0x140666389: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5143;

    // 0x1406663a0: add rcx, rax
    rcx = v6850;

    // 0x1406663ab: add rdi, rdx
    rdi = t236;

    // 0x1406663ae: add rdi, qword ptr [rbp - 0x60]
    rdi = t237;

    // 0x1406663b2: add rdi, r10
    rdi = t238;

    // 0x1406663b5: add rdi, r8
    rdi = v6893;

    // 0x1406663b8: add rdi, rsi
    rdi = v6901;

    // 0x1406663bb: add rdi, r11
    rdi = v6909;

    // 0x1406663c8: add rax, rdi
    rax = t239;

    // 0x1406663cb: add rax, r13
    rax = t240;

    // 0x1406663d5: pop rbp
    rbp = v2057;

    // 0x1403bdbdc: mov rsp, r12
    rsp = v6555;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6547;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6667;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v6731;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bdbec: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t241;
    *(uint8_t*)0x7fff001fee4e = t242;
    *(uint8_t*)0x7fff001fee4d = t243;
    *(uint8_t*)0x7fff001fee4c = t244;
    *(uint8_t*)0x7fff001fee4b = t245;
    *(uint8_t*)0x7fff001fee4a = t246;
    *(uint8_t*)0x7fff001fee49 = t247;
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
    *(uint8_t*)0x7fff001fee77 = t248;
    *(uint8_t*)0x7fff001fee76 = t249;
    *(uint8_t*)0x7fff001fee75 = t250;
    *(uint8_t*)0x7fff001fee74 = t251;
    *(uint8_t*)0x7fff001fee73 = t252;
    *(uint8_t*)0x7fff001fee72 = t253;
    *(uint8_t*)0x7fff001fee71 = t254;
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
    *(uint8_t*)0x7fff001fee97 = t255;
    *(uint8_t*)0x7fff001fee96 = t256;
    *(uint8_t*)0x7fff001fee95 = t257;
    *(uint8_t*)0x7fff001fee94 = t258;
    *(uint8_t*)0x7fff001fee93 = t259;
    *(uint8_t*)0x7fff001fee92 = t260;
    *(uint8_t*)0x7fff001fee91 = t261;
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
    *(uint8_t*)0x7fff001feecf = t262;
    *(uint8_t*)0x7fff001feece = t263;
    *(uint8_t*)0x7fff001feecd = t264;
    *(uint8_t*)0x7fff001feecc = t265;
    *(uint8_t*)0x7fff001feecb = t266;
    *(uint8_t*)0x7fff001feeca = t267;
    *(uint8_t*)0x7fff001feec9 = t268;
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
    *(uint8_t*)0x7fff001fee27 = t269;
    *(uint8_t*)0x7fff001fee26 = t270;
    *(uint8_t*)0x7fff001fee25 = t271;
    *(uint8_t*)0x7fff001fee24 = t272;
    *(uint8_t*)0x7fff001fee23 = t273;
    *(uint8_t*)0x7fff001fee22 = t274;
    *(uint8_t*)0x7fff001fee21 = t275;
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
    *(uint8_t*)0x7fff001fef2f = t276;
    *(uint8_t*)0x7fff001fef2e = t277;
    *(uint8_t*)0x7fff001fef2d = t278;
    *(uint8_t*)0x7fff001fef2c = t279;
    *(uint8_t*)0x7fff001fef2b = t280;
    *(uint8_t*)0x7fff001fef2a = t281;
    *(uint8_t*)0x7fff001fef29 = t282;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t283;
    *(uint8_t*)0x7fff001fef3e = t284;
    *(uint8_t*)0x7fff001fef3d = t285;
    *(uint8_t*)0x7fff001fef3c = t286;
    *(uint8_t*)0x7fff001fef3b = t287;
    *(uint8_t*)0x7fff001fef3a = t288;
    *(uint8_t*)0x7fff001fef39 = t289;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t290;
    *(uint8_t*)0x7fff001fef46 = t291;
    *(uint8_t*)0x7fff001fef45 = t292;
    *(uint8_t*)0x7fff001fef44 = t293;
    *(uint8_t*)0x7fff001fef43 = t294;
    *(uint8_t*)0x7fff001fef42 = t295;
    *(uint8_t*)0x7fff001fef41 = t296;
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
    *(uint8_t*)0x7fff001fef67 = t297;
    *(uint8_t*)0x7fff001fef66 = t298;
    *(uint8_t*)0x7fff001fef65 = t299;
    *(uint8_t*)0x7fff001fef64 = t300;
    *(uint8_t*)0x7fff001fef63 = t301;
    *(uint8_t*)0x7fff001fef62 = t302;
    *(uint8_t*)0x7fff001fef61 = t303;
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
    *(uint8_t*)0x7fff001fef97 = t304;
    *(uint8_t*)0x7fff001fef96 = t305;
    *(uint8_t*)0x7fff001fef95 = t306;
    *(uint8_t*)0x7fff001fef94 = t307;
    *(uint8_t*)0x7fff001fef93 = t308;
    *(uint8_t*)0x7fff001fef92 = t309;
    *(uint8_t*)0x7fff001fef91 = t310;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t311;
    *(uint8_t*)0x7fff001fef9e = t312;
    *(uint8_t*)0x7fff001fef9d = t313;
    *(uint8_t*)0x7fff001fef9c = t314;
    *(uint8_t*)0x7fff001fef9b = t315;
    *(uint8_t*)0x7fff001fef9a = t316;
    *(uint8_t*)0x7fff001fef99 = t317;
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
    *(uint8_t*)0x7fff001fefb7 = t318;
    *(uint8_t*)0x7fff001fefb6 = t319;
    *(uint8_t*)0x7fff001fefb5 = t320;
    *(uint8_t*)0x7fff001fefb4 = t321;
    *(uint8_t*)0x7fff001fefb3 = t322;
    *(uint8_t*)0x7fff001fefb2 = t323;
    *(uint8_t*)0x7fff001fefb1 = t324;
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

    // 0x1403d1879: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429f0aec: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429f0afd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140665736: push rbp
    *(uint8_t*)0x7fff001fee37 = t297;
    *(uint8_t*)0x7fff001fee36 = t298;
    *(uint8_t*)0x7fff001fee35 = t299;
    *(uint8_t*)0x7fff001fee34 = t300;
    *(uint8_t*)0x7fff001fee33 = t301;
    *(uint8_t*)0x7fff001fee32 = t302;
    *(uint8_t*)0x7fff001fee31 = t303;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140665762: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1aacb87673b88666;

    // 0x14066576c: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2820;

    // 0x1406657a5: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xa72d55c43ddefc1e;

    // 0x1406657a8: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x72;
    *(uint8_t*)0x7fff001fedee = 0xc;
    *(uint8_t*)0x7fff001feded = 0x53;
    *(uint8_t*)0x7fff001fedec = 0x7c;
    *(uint8_t*)0x7fff001fedeb = 0xc7;
    *(uint8_t*)0x7fff001fedea = 0x54;
    *(uint8_t*)0x7fff001fede9 = 0xad;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x1406657b0: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2896;

    // 0x1406657c4: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2835;

    // 0x1406657e8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x92462af12928fa5c;

    // 0x1406657f2: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2977;

    // 0x14066582b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3049;

    // 0x1406658e4: cmp rdi, r8
    *(bytes<0>*)<sym> = v3123;

    // 0x1406658ea: cmp rcx, r8
    *(bytes<0>*)<sym> = v3154;

    // 0x1406658f9: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140665911: cmp rdx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406659a7: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406659b0: cmp r8, rdi
    *(bytes<0>*)<sym> = v3554;

    // 0x1406659c5: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0xb4;
    *(uint8_t*)0x7fff001fedde = 0x73;
    *(uint8_t*)0x7fff001feddd = 0xee;
    *(uint8_t*)0x7fff001feddc = 0x7a;
    *(uint8_t*)0x7fff001feddb = 0xc7;
    *(uint8_t*)0x7fff001fedda = 0xc8;
    *(uint8_t*)0x7fff001fedd9 = 0xba;
    *(uint64_t*)0x7fff001fedd8 = v3423;

    // 0x1406659cf: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3663;

    // 0x1406659f6: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3717;

    // 0x140665a01: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3736;

    // 0x140665a69: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x140665a71: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140665a84: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140665a8b: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xcb724;

    // 0x140665aae: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3998;

    // 0x140665afa: cmp qword ptr [rbp - 0x30], r9
    *(bytes<0>*)<sym> = v3736;

    // 0x140665b02: cmp r15, r9
    *(bytes<0>*)<sym> = v3802;

    // 0x140665b19: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140665b2f: cmp esi, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x13c165;

    // 0x140665b63: cmp r10d, edx
    *(bytes<0>*)<sym> = 0xfffdc072;

    // 0x140665b7c: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140665b98: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x88;
    *(uint8_t*)0x7fff001fee06 = 0xfe;
    *(uint8_t*)0x7fff001fee05 = 0x3a;
    *(uint8_t*)0x7fff001fee04 = 0x78;
    *(uint8_t*)0x7fff001fee03 = 0x2c;
    *(uint8_t*)0x7fff001fee02 = 0xac;
    *(uint8_t*)0x7fff001fee01 = 0xb7;
    *(uint64_t*)0x7fff001fee00 = v4420;

    // 0x140665c87: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t325;
    *(uint8_t*)0x7fff001fee0e = t326;
    *(uint8_t*)0x7fff001fee0d = t327;
    *(uint8_t*)0x7fff001fee0c = t328;
    *(uint8_t*)0x7fff001fee0b = t329;
    *(uint8_t*)0x7fff001fee0a = t330;
    *(uint8_t*)0x7fff001fee09 = t331;
    *(uint64_t*)0x7fff001fee08 = v4700;

    // 0x140665cda: cmp r10, rcx
    *(bytes<0>*)<sym> = t332;

    // 0x140665ce5: and ecx, edi
    *(bytes<0>*)<sym> = t333;

    // 0x140665cea: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t334;
    *(uint8_t*)0x7fff001feda6 = t335;
    *(uint8_t*)0x7fff001feda5 = t336;
    *(uint8_t*)0x7fff001feda4 = t337;
    *(uint8_t*)0x7fff001feda3 = t338;
    *(uint8_t*)0x7fff001feda2 = t339;
    *(uint8_t*)0x7fff001feda1 = t340;
    *(uint64_t*)0x7fff001feda0 = v4817;

    // 0x140665da6: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5032;

    // 0x140665df1: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0xce;
    *(uint8_t*)0x7fff001fee26 = 0xb4;
    *(uint8_t*)0x7fff001fee25 = 0x1e;
    *(uint8_t*)0x7fff001fee24 = 0xac;
    *(uint8_t*)0x7fff001fee23 = 0x96;
    *(uint8_t*)0x7fff001fee22 = 0x4;
    *(uint8_t*)0x7fff001fee21 = 0xe1;
    *(uint64_t*)0x7fff001fee20 = v5115;

    // 0x140665e02: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t341;
    *(uint8_t*)0x7fff001fedce = t342;
    *(uint8_t*)0x7fff001fedcd = t343;
    *(uint8_t*)0x7fff001fedcc = t344;
    *(uint8_t*)0x7fff001fedcb = t345;
    *(uint8_t*)0x7fff001fedca = t346;
    *(uint8_t*)0x7fff001fedc9 = t347;
    *(uint64_t*)0x7fff001fedc8 = v5130;

    // 0x140665e0d: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v5143;

    // 0x140665e1b: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t348;
    *(uint8_t*)0x7fff001fedb6 = t349;
    *(uint8_t*)0x7fff001fedb5 = t350;
    *(uint8_t*)0x7fff001fedb4 = t351;
    *(uint8_t*)0x7fff001fedb3 = t352;
    *(uint8_t*)0x7fff001fedb2 = t353;
    *(uint8_t*)0x7fff001fedb1 = t354;
    *(uint64_t*)0x7fff001fedb0 = v5156;

    // 0x140665e26: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t355;
    *(uint8_t*)0x7fff001fed9e = t356;
    *(uint8_t*)0x7fff001fed9d = t357;
    *(uint8_t*)0x7fff001fed9c = t358;
    *(uint8_t*)0x7fff001fed9b = t359;
    *(uint8_t*)0x7fff001fed9a = t360;
    *(uint8_t*)0x7fff001fed99 = t361;
    *(uint64_t*)0x7fff001fed98 = v5169;

    // 0x140665e3b: mov qword ptr [rcx + r12], r11
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v4452;

    // 0x140665e59: cmp r14, rcx
    *(bytes<0>*)<sym> = t362;

    // 0x140665e65: movzx ecx, r8b
    *(bytes<0>*)<sym> = t363;
    *(bytes<0>*)<sym> = t364;

    // 0x140665e69: and esi, ecx
    *(bytes<0>*)<sym> = t365;

    // 0x140665e6e: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t366;
    *(uint8_t*)0x7fff001fee16 = t367;
    *(uint8_t*)0x7fff001fee15 = t368;
    *(uint8_t*)0x7fff001fee14 = t369;
    *(uint8_t*)0x7fff001fee13 = t370;
    *(uint8_t*)0x7fff001fee12 = t371;
    *(uint8_t*)0x7fff001fee11 = t372;
    *(uint64_t*)0x7fff001fee10 = v5243;

    // 0x140665fb4: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5637;

    // 0x140665fcc: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5665;

    // 0x140665fff: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t373;
    *(uint8_t*)0x7fff001fedfe = t374;
    *(uint8_t*)0x7fff001fedfd = t375;
    *(uint8_t*)0x7fff001fedfc = t376;
    *(uint8_t*)0x7fff001fedfb = t377;
    *(uint8_t*)0x7fff001fedfa = t378;
    *(uint8_t*)0x7fff001fedf9 = t379;
    *(uint64_t*)0x7fff001fedf8 = v5736;

    // 0x1406660e7: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6004;

    // 0x140666135: cmp r15, rcx
    *(bytes<0>*)<sym> = t380;

    // 0x1406661a6: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t381;
    *(uint8_t*)0x7fff001fee1e = t382;
    *(uint8_t*)0x7fff001fee1d = t383;
    *(uint8_t*)0x7fff001fee1c = t384;
    *(uint8_t*)0x7fff001fee1b = t385;
    *(uint8_t*)0x7fff001fee1a = t386;
    *(uint8_t*)0x7fff001fee19 = t387;
    *(uint64_t*)0x7fff001fee18 = v6253;

    // 0x1406661d7: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t388;
    *(uint8_t*)0x7fff001fedd6 = t389;
    *(uint8_t*)0x7fff001fedd5 = t390;
    *(uint8_t*)0x7fff001fedd4 = t391;
    *(uint8_t*)0x7fff001fedd3 = t392;
    *(uint8_t*)0x7fff001fedd2 = t393;
    *(uint8_t*)0x7fff001fedd1 = t394;
    *(uint64_t*)0x7fff001fedd0 = v6292;

    // 0x140666204: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x4b;
    *(uint8_t*)0x7fff001fedf6 = 0x8c;
    *(uint8_t*)0x7fff001fedf5 = 0x11;
    *(uint8_t*)0x7fff001fedf4 = 0x85;
    *(uint8_t*)0x7fff001fedf3 = 0x38;
    *(uint8_t*)0x7fff001fedf2 = 0x37;
    *(uint8_t*)0x7fff001fedf1 = 0x45;
    *(uint64_t*)0x7fff001fedf0 = v6350;

    // 0x14066629f: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t395;
    *(uint8_t*)0x7fff001fee46 = t396;
    *(uint8_t*)0x7fff001fee45 = t397;
    *(uint8_t*)0x7fff001fee44 = t398;
    *(uint8_t*)0x7fff001fee43 = t399;
    *(uint8_t*)0x7fff001fee42 = t400;
    *(uint8_t*)0x7fff001fee41 = t401;
    *(uint64_t*)0x7fff001fee40 = v6557;

    // 0x1406662a3: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t402;
    *(uint8_t*)0x7fff001fee4e = t403;
    *(uint8_t*)0x7fff001fee4d = t404;
    *(uint8_t*)0x7fff001fee4c = t405;
    *(uint8_t*)0x7fff001fee4b = t406;
    *(uint8_t*)0x7fff001fee4a = t407;
    *(uint8_t*)0x7fff001fee49 = t408;
    *(uint64_t*)0x7fff001fee48 = v6547;

    // 0x1406662e6: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t409;
    *(uint8_t*)0x7fff001fef36 = t410;
    *(uint8_t*)0x7fff001fef35 = t411;
    *(uint8_t*)0x7fff001fef34 = t412;
    *(uint8_t*)0x7fff001fef33 = t413;
    *(uint8_t*)0x7fff001fef32 = t414;
    *(uint8_t*)0x7fff001fef31 = t415;
    *(uint64_t*)0x7fff001fef30 = v6667;

    // 0x140666327: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t416;
    *(uint8_t*)0x7fff001fefb6 = t417;
    *(uint8_t*)0x7fff001fefb5 = t418;
    *(uint8_t*)0x7fff001fefb4 = t419;
    *(uint8_t*)0x7fff001fefb3 = t420;
    *(uint8_t*)0x7fff001fefb2 = t421;
    *(uint8_t*)0x7fff001fefb1 = t422;
    *(uint64_t*)0x7fff001fefb0 = v6731;

    // 0x14066636e: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t423;
    *(uint8_t*)0x7fff001fefde = t424;
    *(uint8_t*)0x7fff001fefdd = t425;
    *(uint8_t*)0x7fff001fefdc = t426;
    *(uint8_t*)0x7fff001fefdb = t427;
    *(uint8_t*)0x7fff001fefda = t428;
    *(uint8_t*)0x7fff001fefd9 = t429;
    *(uint64_t*)0x7fff001fefd8 = v6805;

    // 0x1406663a3: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x46;
    *(uint8_t*)0x7fff001fefe1 = 0xd5;
    *(uint64_t*)0x7fff001fefe0 = v6858;

    // 0x1403bdbdf: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xdb;
    *(uint64_t*)0x7fff001fee38 = 0x1403bdbe4;

    // 0x1403bdbec: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xdb;
    *(uint64_t*)0x7fff001feff8 = 0x1403bdbf0;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t430;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t430;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t431;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t431;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t432;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t432;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t433;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t433;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t434;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t434;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t435;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t435;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t436;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t436;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t437;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t437;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t438;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t438;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t439;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t439;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t440;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t440;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t441;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t441;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t442;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t442;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t443;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t443;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t444;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t444;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t445;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t445;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t446;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t446;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t447;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t447;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t448;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t448;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t449;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t449;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t450;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t450;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t451;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t451;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t452;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t452;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t453;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t453;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t454;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t454;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t455;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t455;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t456;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t456;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t457;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t457;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t458;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t458;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t459;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t459;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t460;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t460;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t461;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t461;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t462;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t462;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t463;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t463;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t464;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t464;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t465;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t465;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t466;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t466;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t467;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t467;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t468;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t468;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t469;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t469;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t470;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t470;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t471;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t471;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t472;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t472;
```
