# Devirtualized pseudocode — chain driver_1403cc0a5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cc0a5` |
| seed | `0x4e2e458c6ba182f3` |
| insns_emulated | `3431` |
| expected_insns | `933` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb7bf78e6c6c52ba9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 945 |
| raw mem_writes | 5873 |
| stmts after lifting | 2120 |
| constant-only writes before fold | 1082 |
| constant-only writes after fold  | 1082 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 564 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0xb7bf78e6c6c518fb
   rcx = 0x7ef151a6db195fe1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb7bf78e6c6c52bab
```

## CSE common sub-expressions

```
    t1 = (v2880 - v2794)
    t2 = (v2890 - v2800)
    t3 = (v2900 + v2892)
    t4 = (v2800 + v2794)
    t5 = (v3305 - v2794)
    t6 = (v3295 + v2882)
    t7 = (v3421 - v3429)
    t8 = (v3286 + v2794)
    t9 = (v3443 + v3429)
   t10 = (v4498 ^ v4494)
   t11 = (v4500 * v4494)
   t12 = (v4511 >> 0x3c)
   t13 = (v4520 >> 0x20)
   t14 = (v4522 >> (zext<64>(extract<7:0>(v4513)) & 0x3f))
   t15 = (v4529 ^ v4507)
   t16 = (v4545 ^ v4543)
   t17 = (v4547 * v4543)
   t18 = (v4558 >> 0x3c)
   t19 = (v4567 >> 0x20)
   t20 = (v4569 >> (zext<64>(extract<7:0>(v4560)) & 0x3f))
   t21 = (v4536 * v4494)
   t22 = (v4576 ^ v4554)
   t23 = (v4587 * v4543)
   t24 = (v4594 ^ v4583)
   t25 = (v4607 ^ v4605)
   t26 = (v4609 * v4605)
   t27 = (v4620 >> 0x3c)
   t28 = (v4629 >> 0x20)
   t29 = (v4631 >> (zext<64>(extract<7:0>(v4622)) & 0x3f))
   t30 = (v4645 ^ v4598)
   t31 = (v4638 ^ v4616)
   t32 = (v4654 * v4605)
   t33 = (v4661 ^ v4583)
   t34 = (v4672 ^ v4665)
   t35 = (v4674 | v4647)
   t36 = concat(0x0, ((v4697 == 1) ? 0x1 : 0x0))
   t37 = (v4703 ^ v4701)
   t38 = (v4705 * v4701)
   t39 = (v4716 >> 0x3c)
   t40 = (v4725 >> 0x20)
   t41 = (v4727 >> (zext<64>(extract<7:0>(v4718)) & 0x3f))
   t42 = (v4734 ^ v4712)
   t43 = (v4741 * v4701)
   t44 = (v4748 ^ v4583)
   t45 = concat(0x0, ((v4767 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4773)
   t47 = (v4796 ^ v4794)
   t48 = (v4798 * v4794)
   t49 = (v4809 >> 0x3c)
   t50 = (v4818 >> 0x20)
   t51 = (v4820 >> (zext<64>(extract<7:0>(v4811)) & 0x3f))
   t52 = (v4827 ^ v4805)
   t53 = (v4834 * v4794)
   t54 = (v4841 ^ v4583)
   t55 = (v4863 - v4681)
   t56 = (v4873 + v4865)
   t57 = (v4875 * v4781)
   t58 = (v4883 + v4681)
   t59 = (v4899 ^ v4895)
   t60 = (v4901 * v4895)
   t61 = (v4912 >> 0x3c)
   t62 = (v4921 >> 0x20)
   t63 = (v4923 >> (zext<64>(extract<7:0>(v4914)) & 0x3f))
   t64 = (v4939 ^ v4937)
   t65 = (v4941 * v4937)
   t66 = (v4952 >> 0x3c)
   t67 = (v4961 >> 0x20)
   t68 = (v4963 >> (zext<64>(extract<7:0>(v4954)) & 0x3f))
   t69 = (v4930 ^ v4908)
   t70 = (v4977 * v4895)
   t71 = (v4970 ^ v4948)
   t72 = (v4988 * v4937)
   t73 = (v4984 ^ v4995)
   t74 = (v5006 ^ v4999)
   t75 = (v5017 ^ v5015)
   t76 = (v5019 * v5015)
   t77 = (v5030 >> 0x3c)
   t78 = (v5039 >> 0x20)
   t79 = (v5041 >> (zext<64>(extract<7:0>(v5032)) & 0x3f))
   t80 = (v5048 ^ v5026)
   t81 = (v5055 * v5015)
   t82 = (v5062 ^ v4995)
   t83 = (v5073 ^ v5066)
   t84 = (v5084 ^ v5082)
   t85 = (v5086 * v5082)
   t86 = (v5097 >> 0x3c)
   t87 = (v5106 >> 0x20)
   t88 = (v5108 >> (zext<64>(extract<7:0>(v5099)) & 0x3f))
   t89 = (v5075 | v5008)
   t90 = (v5115 ^ v5093)
   t91 = (v5129 * v5082)
   t92 = (v5136 ^ v4995)
   t93 = (v5147 ^ v5140)
   t94 = (v5195 - v4887)
   t95 = (v5149 | v5122)
   t96 = concat(0x0, ((v5221 == 1) ? 0x1 : 0x0))
   t97 = (v5248 ^ v5246)
   t98 = (v5250 * v5246)
   t99 = (v5261 >> 0x3c)
  t100 = (v5270 >> 0x20)
  t101 = (v5272 >> (zext<64>(extract<7:0>(v5263)) & 0x3f))
  t102 = (v5279 ^ v5257)
  t103 = (v5319 * v5246)
  t104 = (v5326 ^ v4995)
  t105 = (v5348 - v4887)
  t106 = (v5366 + v5358)
  t107 = (v5401 - v5393)
  t108 = (v5508 - v4887)
  t109 = (v5546 ^ v5542)
  t110 = (v5548 * v5542)
  t111 = (v5559 >> 0x3c)
  t112 = (v5568 >> 0x20)
  t113 = (v5570 >> (zext<64>(extract<7:0>(v5561)) & 0x3f))
  t114 = (v5584 + v5534)
  t115 = (v5577 ^ v5555)
  t116 = (v5594 * v5542)
  t117 = (v5607 ^ v5605)
  t118 = (v5609 * v5605)
  t119 = (v5620 >> 0x3c)
  t120 = (v5629 >> 0x20)
  t121 = (v5631 >> (zext<64>(extract<7:0>(v5622)) & 0x3f))
  t122 = (v5638 ^ v5616)
  t123 = (v5645 * v5605)
  t124 = (v5652 ^ v5601)
  t125 = concat(0x0, ((v5702 == 1) ? 0x1 : 0x0))
  t126 = (v5708 ^ v5706)
  t127 = (v5710 * v5706)
  t128 = (v5721 >> 0x3c)
  t129 = (v5730 >> 0x20)
  t130 = (v5732 >> (zext<64>(extract<7:0>(v5723)) & 0x3f))
  t131 = (v5739 ^ v5717)
  t132 = (v5753 * v5706)
  t133 = (v5760 ^ v5601)
  t134 = concat(0x0, ((v5786 == 1) ? 0x1 : 0x0))
  t135 = (v5792 ^ v5790)
  t136 = (v5794 * v5790)
  t137 = (v5805 >> 0x3c)
  t138 = (v5814 >> 0x20)
  t139 = (v5816 >> (zext<64>(extract<7:0>(v5807)) & 0x3f))
  t140 = (v5823 ^ v5801)
  t141 = (v5830 * v5790)
  t142 = (v5837 ^ v5601)
  t143 = concat(0x0, ((v5856 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v5862)
  t145 = (v5874 ^ v5872)
  t146 = (v5876 * v5872)
  t147 = (v5887 >> 0x3c)
  t148 = (v5896 >> 0x20)
  t149 = (v5898 >> (zext<64>(extract<7:0>(v5889)) & 0x3f))
  t150 = (v5905 ^ v5883)
  t151 = (v5919 * v5872)
  t152 = (v5926 ^ v5601)
  t153 = (v5930 - v4887)
  t154 = (v5977 + v5969)
  t155 = (v4887 + v2970)
  t156 = (v6019 + v6011)
  t157 = (v6108 * v6117)
  t158 = -(v6125)
  t159 = (v6117 - v6125)
  t160 = (v6356 | v6106)
  t161 = (v6379 * v6370)
  t162 = concat(extract<63:8>(v6046), ((v5221 == 0) ? 0x1 : 0x0))
  t163 = concat(extract<63:8>(v6046), (((v5221 == 0) ? 0x1 : 0x0) | 0x1))
  t164 = concat(extract<63:8>(v6046), ((((v5221 == 0) ? 0x1 : 0x0) | 0x1) & 0x93))
  t165 = zext<?>(v6464)
  t166 = (v6455 * v6467)
  t167 = (v6510 - v6503)
  t168 = (v6520 + v6512)
  t169 = (v6522 * v6467)
  t170 = (v6532 + v6540)
  t171 = (v6626 - v6619)
  t172 = (v6636 + v6628)
  t173 = (v6638 * v6467)
  t174 = (v6648 + v6656)
  t175 = (v6688 - v6681)
  t176 = (v6698 + v6690)
  t177 = (v6700 * v6467)
  t178 = (v6714 + v6708)
  t179 = (v6743 & v6745)
  t180 = (v6747 + v6747)
  t181 = (v6741 + v6745)
  t182 = (v6762 - v6754)
  t183 = (v6745 >> 0x23)
  t184 = (v6785 >> 0x23)
  t185 = zext<?>(v6794)
  t186 = (v6804 & v6802)
  t187 = (v6764 & v6802)
  t188 = (v6820 >> 0x24)
  t189 = (v6774 >> 0x24)
  t190 = zext<?>(v6844)
  t191 = (v6766 & v6802)
  t192 = zext<?>(v6868)
  t193 = (v6869 << 0x24)
  t194 = (v6877 | v6853)
  t195 = (v6891 * v6884)
  t196 = (v6893 - v6741)
  t197 = (v6884 - v6741)
  t198 = (v7103 + v5330)
  t199 = (v7085 + v4845)
  t200 = (v7227 * v4774)
  t201 = (v7221 - v7235)
  t202 = (v7247 + v7239)
  t203 = (v7269 + v7261)
  t204 = (v7291 + v7283)
  t205 = (v7313 + v7305)
  t206 = (v7335 + v7327)
  t207 = (v7349 + v7235)
  t208 = (v7397 + v6046)
  t209 = (v7413 + v7405)
  t210 = (v7645 * v7643)
  t211 = (v7651 >> 0x20)
  t212 = (v7660 >> 0x3c)
  t213 = (v7653 >> (zext<64>(extract<7:0>(v7662)) & 0x3f))
  t214 = (v7669 ^ v7647)
  t215 = (v7676 * v7643)
  t216 = (v7683 ^ v7635)
  t217 = (v7641 * v7687)
  t218 = (v7635 ^ v7637)
  t219 = (v7707 ^ v7703)
  t220 = (v7687 * v7639)
  t221 = (v7725 - v7721)
  t222 = extract<63:56>(v2048)
  t223 = extract<55:48>(v2048)
  t224 = extract<47:40>(v2048)
  t225 = extract<39:32>(v2048)
  t226 = extract<31:24>(v2048)
  t227 = extract<23:16>(v2048)
  t228 = extract<15:8>(v2048)
  t229 = extract<63:56>(v2050)
  t230 = extract<55:48>(v2050)
  t231 = extract<47:40>(v2050)
  t232 = extract<39:32>(v2050)
  t233 = extract<31:24>(v2050)
  t234 = extract<23:16>(v2050)
  t235 = extract<15:8>(v2050)
  t236 = extract<63:56>(v2054)
  t237 = extract<55:48>(v2054)
  t238 = extract<47:40>(v2054)
  t239 = extract<39:32>(v2054)
  t240 = extract<31:24>(v2054)
  t241 = extract<23:16>(v2054)
  t242 = extract<15:8>(v2054)
  t243 = extract<63:56>(v2058)
  t244 = extract<55:48>(v2058)
  t245 = extract<47:40>(v2058)
  t246 = extract<39:32>(v2058)
  t247 = extract<31:24>(v2058)
  t248 = extract<23:16>(v2058)
  t249 = extract<15:8>(v2058)
  t250 = extract<63:56>(v2056)
  t251 = extract<55:48>(v2056)
  t252 = extract<47:40>(v2056)
  t253 = extract<39:32>(v2056)
  t254 = extract<31:24>(v2056)
  t255 = extract<23:16>(v2056)
  t256 = extract<15:8>(v2056)
  t257 = extract<63:56>(v2051)
  t258 = extract<55:48>(v2051)
  t259 = extract<47:40>(v2051)
  t260 = extract<39:32>(v2051)
  t261 = extract<31:24>(v2051)
  t262 = extract<23:16>(v2051)
  t263 = extract<15:8>(v2051)
  t264 = extract<63:56>(v2053)
  t265 = extract<55:48>(v2053)
  t266 = extract<47:40>(v2053)
  t267 = extract<39:32>(v2053)
  t268 = extract<31:24>(v2053)
  t269 = extract<23:16>(v2053)
  t270 = extract<15:8>(v2053)
  t271 = extract<63:56>(v2055)
  t272 = extract<55:48>(v2055)
  t273 = extract<47:40>(v2055)
  t274 = extract<39:32>(v2055)
  t275 = extract<31:24>(v2055)
  t276 = extract<23:16>(v2055)
  t277 = extract<15:8>(v2055)
  t278 = extract<63:56>(v2057)
  t279 = extract<55:48>(v2057)
  t280 = extract<47:40>(v2057)
  t281 = extract<39:32>(v2057)
  t282 = extract<31:24>(v2057)
  t283 = extract<23:16>(v2057)
  t284 = extract<15:8>(v2057)
  t285 = extract<63:56>(v2403)
  t286 = extract<55:48>(v2403)
  t287 = extract<47:40>(v2403)
  t288 = extract<39:32>(v2403)
  t289 = extract<31:24>(v2403)
  t290 = extract<23:16>(v2403)
  t291 = extract<15:8>(v2403)
  t292 = extract<63:56>(v2059)
  t293 = extract<55:48>(v2059)
  t294 = extract<47:40>(v2059)
  t295 = extract<39:32>(v2059)
  t296 = extract<31:24>(v2059)
  t297 = extract<23:16>(v2059)
  t298 = extract<15:8>(v2059)
  t299 = extract<63:56>(v2049)
  t300 = extract<55:48>(v2049)
  t301 = extract<47:40>(v2049)
  t302 = extract<39:32>(v2049)
  t303 = extract<31:24>(v2049)
  t304 = extract<23:16>(v2049)
  t305 = extract<15:8>(v2049)
  t306 = extract<63:56>(v2983)
  t307 = extract<55:48>(v2983)
  t308 = extract<47:40>(v2983)
  t309 = extract<39:32>(v2983)
  t310 = extract<31:24>(v2983)
  t311 = extract<23:16>(v2983)
  t312 = extract<15:8>(v2983)
  t313 = extract<63:56>(v2996)
  t314 = extract<55:48>(v2996)
  t315 = extract<47:40>(v2996)
  t316 = extract<39:32>(v2996)
  t317 = extract<31:24>(v2996)
  t318 = extract<23:16>(v2996)
  t319 = extract<15:8>(v2996)
  t320 = extract<63:56>(v3009)
  t321 = extract<55:48>(v3009)
  t322 = extract<47:40>(v3009)
  t323 = extract<39:32>(v3009)
  t324 = extract<31:24>(v3009)
  t325 = extract<23:16>(v3009)
  t326 = extract<15:8>(v3009)
  t327 = extract<63:56>(v3022)
  t328 = extract<55:48>(v3022)
  t329 = extract<47:40>(v3022)
  t330 = extract<39:32>(v3022)
  t331 = extract<31:24>(v3022)
  t332 = extract<23:16>(v3022)
  t333 = extract<15:8>(v3022)
  t334 = extract<63:56>(v3061)
  t335 = extract<55:48>(v3061)
  t336 = extract<47:40>(v3061)
  t337 = extract<39:32>(v3061)
  t338 = extract<31:24>(v3061)
  t339 = extract<23:16>(v3061)
  t340 = extract<15:8>(v3061)
  t341 = extract<63:56>(v3074)
  t342 = extract<55:48>(v3074)
  t343 = extract<47:40>(v3074)
  t344 = extract<39:32>(v3074)
  t345 = extract<31:24>(v3074)
  t346 = extract<23:16>(v3074)
  t347 = extract<15:8>(v3074)
  t348 = extract<63:56>(v3087)
  t349 = extract<55:48>(v3087)
  t350 = extract<47:40>(v3087)
  t351 = extract<39:32>(v3087)
  t352 = extract<31:24>(v3087)
  t353 = extract<23:16>(v3087)
  t354 = extract<15:8>(v3087)
  t355 = extract<63:56>(v3100)
  t356 = extract<55:48>(v3100)
  t357 = extract<47:40>(v3100)
  t358 = extract<39:32>(v3100)
  t359 = extract<31:24>(v3100)
  t360 = extract<23:16>(v3100)
  t361 = extract<15:8>(v3100)
  t362 = extract<63:56>(v2794)
  t363 = extract<55:48>(v2794)
  t364 = extract<47:40>(v2794)
  t365 = extract<39:32>(v2794)
  t366 = extract<31:24>(v2794)
  t367 = extract<23:16>(v2794)
  t368 = extract<15:8>(v2794)
  t369 = (v4752 - v4759)
  t370 = (extract<31:0>(v4771) & extract<31:0>(v4699))
  t371 = extract<63:56>(v4774)
  t372 = extract<55:48>(v4774)
  t373 = extract<47:40>(v4774)
  t374 = extract<39:32>(v4774)
  t375 = extract<31:24>(v4773)
  t376 = extract<23:16>(v4773)
  t377 = extract<15:8>(v4773)
  t378 = extract<63:56>(v4845)
  t379 = extract<55:48>(v4845)
  t380 = extract<47:40>(v4845)
  t381 = extract<39:32>(v4845)
  t382 = extract<31:24>(v4845)
  t383 = extract<23:16>(v4845)
  t384 = extract<15:8>(v4845)
  t385 = ((v5221 == 0) ? 0x1 : 0x0)
  t386 = extract<63:56>(v5330)
  t387 = extract<55:48>(v5330)
  t388 = extract<47:40>(v5330)
  t389 = extract<39:32>(v5330)
  t390 = extract<31:24>(v5330)
  t391 = extract<23:16>(v5330)
  t392 = extract<15:8>(v5330)
  t393 = (v5680 - v5687)
  t394 = (v5764 - v5771)
  t395 = (v5841 - v5848)
  t396 = (extract<31:0>(v5860) & extract<31:0>(v5788))
  t397 = extract<63:56>(v6046)
  t398 = extract<55:48>(v6046)
  t399 = extract<47:40>(v6046)
  t400 = extract<39:32>(v6046)
  t401 = extract<31:24>(v6046)
  t402 = extract<23:16>(v6046)
  t403 = extract<15:8>(v6046)
  t404 = extract<63:56>(v6200)
  t405 = extract<55:48>(v6200)
  t406 = extract<47:40>(v6200)
  t407 = extract<39:32>(v6200)
  t408 = extract<31:24>(v6200)
  t409 = extract<23:16>(v6200)
  t410 = extract<15:8>(v6200)
  t411 = extract<63:56>(v6391)
  t412 = extract<55:48>(v6391)
  t413 = extract<47:40>(v6391)
  t414 = extract<39:32>(v6391)
  t415 = extract<31:24>(v6391)
  t416 = extract<23:16>(v6391)
  t417 = extract<15:8>(v6391)
  t418 = ((((v5221 == 0) ? 0x1 : 0x0) | 0x1) & 0x93)
  t419 = zext<?>(v6463)
  t420 = extract<63:56>(v6478)
  t421 = extract<55:48>(v6478)
  t422 = extract<47:40>(v6478)
  t423 = extract<39:32>(v6478)
  t424 = extract<31:24>(v6478)
  t425 = extract<23:16>(v6478)
  t426 = extract<15:8>(v6478)
  t427 = extract<63:56>(v6544)
  t428 = extract<55:48>(v6544)
  t429 = extract<47:40>(v6544)
  t430 = extract<39:32>(v6544)
  t431 = extract<31:24>(v6544)
  t432 = extract<23:16>(v6544)
  t433 = extract<15:8>(v6544)
  t434 = extract<63:56>(v6660)
  t435 = extract<55:48>(v6660)
  t436 = extract<47:40>(v6660)
  t437 = extract<39:32>(v6660)
  t438 = extract<31:24>(v6660)
  t439 = extract<23:16>(v6660)
  t440 = extract<15:8>(v6660)
  t441 = extract<63:56>(v6722)
  t442 = extract<55:48>(v6722)
  t443 = extract<47:40>(v6722)
  t444 = extract<39:32>(v6722)
  t445 = extract<31:24>(v6722)
  t446 = extract<23:16>(v6722)
  t447 = extract<15:8>(v6722)
  t448 = (extract<31:0>(v6787) & extract<31:0>(v6783))
  t449 = (v6813 - v6806)
  t450 = ((extract<31:0>(v6829) + extract<31:0>(v6822)) + zext<?>(v6838))
  t451 = (v6813 - v6853)
  t452 = (v6844 - (v6794 + zext<?>(v6862)))
  t453 = extract<63:56>(v6961)
  t454 = extract<55:48>(v6961)
  t455 = extract<47:40>(v6961)
  t456 = extract<39:32>(v6961)
  t457 = extract<31:24>(v6961)
  t458 = extract<23:16>(v6961)
  t459 = extract<15:8>(v6961)
  t460 = extract<63:56>(v7192)
  t461 = extract<55:48>(v7192)
  t462 = extract<47:40>(v7192)
  t463 = extract<39:32>(v7192)
  t464 = extract<31:24>(v7192)
  t465 = extract<23:16>(v7192)
  t466 = extract<15:8>(v7192)
  t467 = extract<63:56>(v7487)
  t468 = extract<55:48>(v7487)
  t469 = extract<47:40>(v7487)
  t470 = extract<39:32>(v7487)
  t471 = extract<31:24>(v7487)
  t472 = extract<23:16>(v7487)
  t473 = extract<15:8>(v7487)
  t474 = extract<63:56>(v7463)
  t475 = extract<55:48>(v7463)
  t476 = extract<47:40>(v7463)
  t477 = extract<39:32>(v7463)
  t478 = extract<31:24>(v7463)
  t479 = extract<23:16>(v7463)
  t480 = extract<15:8>(v7463)
  t481 = extract<63:56>(v7485)
  t482 = extract<55:48>(v7485)
  t483 = extract<47:40>(v7485)
  t484 = extract<39:32>(v7485)
  t485 = extract<31:24>(v7485)
  t486 = extract<23:16>(v7485)
  t487 = extract<15:8>(v7485)
  t488 = extract<63:56>(v7471)
  t489 = extract<55:48>(v7471)
  t490 = extract<47:40>(v7471)
  t491 = extract<39:32>(v7471)
  t492 = extract<31:24>(v7471)
  t493 = extract<23:16>(v7471)
  t494 = extract<15:8>(v7471)
  t495 = extract<63:56>(v7503)
  t496 = extract<55:48>(v7503)
  t497 = extract<47:40>(v7503)
  t498 = extract<39:32>(v7503)
  t499 = extract<31:24>(v7503)
  t500 = extract<23:16>(v7503)
  t501 = extract<15:8>(v7503)
  t502 = extract<63:56>(v7493)
  t503 = extract<55:48>(v7493)
  t504 = extract<47:40>(v7493)
  t505 = extract<39:32>(v7493)
  t506 = extract<31:24>(v7493)
  t507 = extract<23:16>(v7493)
  t508 = extract<15:8>(v7493)
  t509 = extract<63:56>(v7501)
  t510 = extract<55:48>(v7501)
  t511 = extract<47:40>(v7501)
  t512 = extract<39:32>(v7501)
  t513 = extract<31:24>(v7501)
  t514 = extract<23:16>(v7501)
  t515 = extract<15:8>(v7501)
  t516 = extract<7:0>(v7727)
  t517 = (0x2 * extract<7:0>(v7727))
  t518 = (0x3 * extract<7:0>(v7727))
  t519 = (0x4 * extract<7:0>(v7727))
  t520 = (0x5 * extract<7:0>(v7727))
  t521 = (0x6 * extract<7:0>(v7727))
  t522 = (0x7 * extract<7:0>(v7727))
  t523 = (0x8 * extract<7:0>(v7727))
  t524 = (0x9 * extract<7:0>(v7727))
  t525 = (0xa * extract<7:0>(v7727))
  t526 = (0xb * extract<7:0>(v7727))
  t527 = (0xc * extract<7:0>(v7727))
  t528 = (0xd * extract<7:0>(v7727))
  t529 = (0xe * extract<7:0>(v7727))
  t530 = (0xf * extract<7:0>(v7727))
  t531 = (0x10 * extract<7:0>(v7727))
  t532 = (0x11 * extract<7:0>(v7727))
  t533 = (0x12 * extract<7:0>(v7727))
  t534 = (0x13 * extract<7:0>(v7727))
  t535 = (0x14 * extract<7:0>(v7727))
  t536 = (0x15 * extract<7:0>(v7727))
  t537 = (0x16 * extract<7:0>(v7727))
  t538 = (0x17 * extract<7:0>(v7727))
  t539 = (0x18 * extract<7:0>(v7727))
  t540 = (0x19 * extract<7:0>(v7727))
  t541 = (0x1a * extract<7:0>(v7727))
  t542 = (0x1b * extract<7:0>(v7727))
  t543 = (0x1c * extract<7:0>(v7727))
  t544 = (0x1d * extract<7:0>(v7727))
  t545 = (0x1e * extract<7:0>(v7727))
  t546 = (0x1f * extract<7:0>(v7727))
  t547 = (0x20 * extract<7:0>(v7727))
  t548 = (0x21 * extract<7:0>(v7727))
  t549 = (0x22 * extract<7:0>(v7727))
  t550 = (0x23 * extract<7:0>(v7727))
  t551 = (0x24 * extract<7:0>(v7727))
  t552 = (0x25 * extract<7:0>(v7727))
  t553 = (0x26 * extract<7:0>(v7727))
  t554 = (0x27 * extract<7:0>(v7727))
  t555 = (0x28 * extract<7:0>(v7727))
  t556 = (0x29 * extract<7:0>(v7727))
  t557 = (0x2a * extract<7:0>(v7727))
  t558 = (0x2b * extract<7:0>(v7727))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423251a6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14127e771: mov rbp, rsp
    rbp = v2770;

    // 0x14127e77b: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x14127e783: mov r15, qword ptr [r12 + 0x120]
    r15 = v2057;

    // 0x14127e78b: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14127e7d1: mov r8, rdi
    r8 = v2865;

    // 0x14127e7df: sub rdi, r15
    rdi = t1;

    // 0x14127e7e2: mov rax, rdi
    rax = v2882;

    // 0x14127e7e5: sub rax, rsi
    rax = t2;

    // 0x14127e7f2: add rcx, rax
    rcx = t3;

    // 0x14127e7f9: add rsi, r15
    rsi = t4;

    // 0x14127e7fc: add rsi, rcx
    rsi = v2914;

    // 0x14127e809: mov r9, r10
    r9 = v2792;

    // 0x14127e80c: xor r9, rax
    r9 = v2930;

    // 0x14127e813: mov rcx, r9
    rcx = v2941;

    // 0x14127e81a: mov r8, r9
    r8 = v2941;

    // 0x14127e824: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14127e82c: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14127e838: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14127e844: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14127e84d: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14127e85c: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14127e868: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14127e874: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14127e883: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14127e88f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14127e89b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14127e8c9: mov r9, r10
    r9 = v2792;

    // 0x14127e8cc: xor r9, rax
    r9 = v3137;

    // 0x14127e8d3: mov rcx, r9
    rcx = v3148;

    // 0x14127e8da: mov rsi, r9
    rsi = v3148;

    // 0x14127e905: mov r8, r10
    r8 = v2792;

    // 0x14127e908: mov r14, r10
    r14 = v2792;

    // 0x14127e90f: xor r8, rax
    r8 = v3204;

    // 0x14127e916: mov rcx, r8
    rcx = v3228;

    // 0x14127e91d: mov r9, r8
    r9 = v3228;

    // 0x14127e963: sub r10, r15
    r10 = t5;

    // 0x14127e970: or rax, rbx
    rax = v3197;

    // 0x14127e981: mov rbx, r14
    rbx = v3208;

    // 0x14127e984: xor rbx, rax
    rbx = v3342;

    // 0x14127e98b: mov rcx, rbx
    rcx = v3353;

    // 0x14127e992: mov r14, rbx
    r14 = v3353;

    // 0x14127e9be: add r9, rdi
    r9 = t6;

    // 0x14127e9c1: imul r10, rax
    r10 = v3307;

    // 0x14127e9c5: mov rdx, rax
    rdx = v3414;

    // 0x14127e9c8: sub r9, r10
    r9 = t7;

    // 0x14127e9cb: add r8, r15
    r8 = t8;

    // 0x14127e9ce: add r8, r10
    r8 = t9;

    // 0x14127e9d1: mov r10, qword ptr [rbp - 0x10]
    r10 = v2865;

    // 0x14127e9d9: add r8, r9
    r8 = v3451;

    // 0x14127e9dc: mov r14, qword ptr [rbp - 0x18]
    r14 = v3035;

    // 0x14127e9e0: mov rax, r14
    rax = v3473;

    // 0x14127e9f0: mov r15, qword ptr [rbp - 0x30]
    r15 = v2796;

    // 0x14127ea07: imul r9, rdx
    r9 = v3506;

    // 0x14127ea61: mov r10, r15
    r10 = v3487;

    // 0x14127ea67: sub r8, rcx
    r8 = v3609;

    // 0x14127ea7a: add rcx, rdi
    rcx = v3531;

    // 0x14127eaaf: imul r8, rdx
    r8 = v3685;

    // 0x14127eae3: mov rax, r11
    rax = v3741;

    // 0x14127eb00: mov rbx, r15
    rbx = v3655;

    // 0x14127eb03: xor rbx, rdx
    rbx = v3769;

    // 0x14127eb0a: mov rcx, rbx
    rcx = v3780;

    // 0x14127eb11: mov r13, rbx
    r13 = v3780;

    // 0x14127eb25: mov r14, r15
    r14 = v3655;

    // 0x14127eb28: xor r14, rax
    r14 = v3809;

    // 0x14127eb2f: mov rcx, r14
    rcx = v3820;

    // 0x14127eb3d: mov r12, r14
    r12 = v3820;

    // 0x14127eb44: shr r12, cl
    r12 = v3846;

    // 0x14127eb6f: mov rbx, r15
    rbx = v3655;

    // 0x14127eb76: xor rbx, rdx
    rbx = v3898;

    // 0x14127eb7d: mov rcx, rbx
    rcx = v3920;

    // 0x14127eb84: mov r14, rbx
    r14 = v3920;

    // 0x14127eba5: mov r14, qword ptr [rbp - 0x10]
    r14 = v2865;

    // 0x14127ebb0: or rcx, rax
    rcx = v3891;

    // 0x14127ebc1: mov rdx, r15
    rdx = v3655;

    // 0x14127ebc4: xor rdx, rax
    rdx = v3998;

    // 0x14127ebcb: mov rcx, rdx
    rcx = v4009;

    // 0x14127ebd2: mov rbx, rdx
    rbx = v4009;

    // 0x14127ebfe: mov rcx, rax
    rcx = v4070;

    // 0x14127ec04: sub r9, rdi
    r9 = v4079;

    // 0x14127ec14: imul r10, rcx
    r10 = v3761;

    // 0x14127ec18: mov rbx, rcx
    rbx = v4077;

    // 0x14127ec22: mov r10, qword ptr [rbp - 0x18]
    r10 = v3035;

    // 0x14127ec29: add r8, rdi
    r8 = v4132;

    // 0x14127ec2c: mov r9, qword ptr [rbp - 0x28]
    r9 = v3570;

    // 0x14127ec34: add r8, rax
    r8 = v4140;

    // 0x14127ec41: mov r13, qword ptr [rbp - 0x30]
    r13 = v2796;

    // 0x14127ec55: mov rcx, rax
    rcx = v4183;

    // 0x14127ec89: sub rcx, rax
    rcx = v4234;

    // 0x14127ec99: imul rdx, rbx
    rdx = v4222;

    // 0x14127eca3: add r15, rax
    r15 = v4272;

    // 0x14127ecaa: add r15, rdi
    r15 = v4280;

    // 0x14127ecd7: mov r14, qword ptr [rbp - 0x40]
    r14 = v3433;

    // 0x14127ecdb: imul rdi, r14
    rdi = v4328;

    // 0x14127ed1d: mov r10, qword ptr [rbp - 0x48]
    r10 = v2792;

    // 0x14127ed21: xor r10, rdi
    r10 = v4403;

    // 0x14127ed28: mov rcx, r10
    rcx = v4414;

    // 0x14127ed2f: mov r11, r10
    r11 = v4414;

    // 0x14127ed3d: add rax, rdx
    rax = v4395;

    // 0x14127ed65: mov r9, qword ptr [rbp - 0x68]
    r9 = v3087;

    // 0x14127ed69: mov r10, r9
    r10 = v4496;

    // 0x14127ed6c: xor r10, rdi
    r10 = t10;

    // 0x14127ed6f: imul r10, rdi
    r10 = t11;

    // 0x14127ed73: mov rcx, r10
    rcx = v4507;

    // 0x14127ed76: shr rcx, 0x3c
    rcx = t12;

    // 0x14127ed7a: mov rdx, r10
    rdx = v4507;

    // 0x14127ed7d: shr rdx, 0x20
    rdx = t13;

    // 0x14127ed81: shr rdx, cl
    rdx = t14;

    // 0x14127ed84: xor rdx, r10
    rdx = t15;

    // 0x14127ed91: mov rbx, r9
    rbx = v4496;

    // 0x14127ed94: xor rbx, r11
    rbx = t16;

    // 0x14127ed97: imul rbx, r11
    rbx = t17;

    // 0x14127ed9b: mov rcx, rbx
    rcx = v4554;

    // 0x14127ed9e: shr rcx, 0x3c
    rcx = t18;

    // 0x14127eda2: mov r10, rbx
    r10 = v4554;

    // 0x14127eda5: shr r10, 0x20
    r10 = t19;

    // 0x14127eda9: shr r10, cl
    r10 = t20;

    // 0x14127edac: imul rdx, rdi
    rdx = t21;

    // 0x14127edb0: xor r10, rbx
    r10 = t22;

    // 0x14127edb3: imul r10, r11
    r10 = t23;

    // 0x14127edb7: xor r10, rdx
    r10 = t24;

    // 0x14127edc4: mov r11, r9
    r11 = v4496;

    // 0x14127edc7: xor r11, rdi
    r11 = t25;

    // 0x14127edca: imul r11, rdi
    r11 = t26;

    // 0x14127edce: mov rcx, r11
    rcx = v4616;

    // 0x14127edd1: shr rcx, 0x3c
    rcx = t27;

    // 0x14127edd5: mov rbx, r11
    rbx = v4616;

    // 0x14127edd8: shr rbx, 0x20
    rbx = t28;

    // 0x14127eddc: shr rbx, cl
    rbx = t29;

    // 0x14127ede9: xor rcx, r10
    rcx = t30;

    // 0x14127edec: xor rbx, r11
    rbx = t31;

    // 0x14127edef: imul rbx, rdi
    rbx = t32;

    // 0x14127edf3: xor rbx, rdx
    rbx = t33;

    // 0x14127ee00: xor r10, rbx
    r10 = t34;

    // 0x14127ee03: imul rsi, r14
    rsi = v4486;

    // 0x14127ee09: or r10, rcx
    r10 = t35;

    // 0x14127ee0c: sete dil
    rdi = t36;

    // 0x14127ee1a: mov r11, r9
    r11 = v4496;

    // 0x14127ee1d: xor r11, r10
    r11 = t37;

    // 0x14127ee20: imul r11, r10
    r11 = t38;

    // 0x14127ee24: mov rcx, r11
    rcx = v4712;

    // 0x14127ee27: shr rcx, 0x3c
    rcx = t39;

    // 0x14127ee2b: mov rbx, r11
    rbx = v4712;

    // 0x14127ee2e: shr rbx, 0x20
    rbx = t40;

    // 0x14127ee32: shr rbx, cl
    rbx = t41;

    // 0x14127ee35: xor rbx, r11
    rbx = t42;

    // 0x14127ee38: imul rbx, r10
    rbx = t43;

    // 0x14127ee3c: xor rbx, rdx
    rbx = t44;

    // 0x14127ee51: sete cl
    rcx = t45;

    // 0x14127ee54: and ecx, edi
    rcx = t46;

    // 0x14127ee56: mov rax, rcx
    rax = v4774;

    // 0x14127ee67: mov r10, r9
    r10 = v4496;

    // 0x14127ee6a: xor r10, rdi
    r10 = t47;

    // 0x14127ee6d: imul r10, rdi
    r10 = t48;

    // 0x14127ee71: mov rcx, r10
    rcx = v4805;

    // 0x14127ee74: shr rcx, 0x3c
    rcx = t49;

    // 0x14127ee78: mov r9, r10
    r9 = v4805;

    // 0x14127ee7b: shr r9, 0x20
    r9 = t50;

    // 0x14127ee7f: shr r9, cl
    r9 = t51;

    // 0x14127ee82: xor r9, r10
    r9 = t52;

    // 0x14127ee85: imul r9, rdi
    r9 = t53;

    // 0x14127ee89: xor r9, rdx
    r9 = t54;

    // 0x14127ee93: mov rcx, r9
    rcx = v4845;

    // 0x14127ee96: sub rcx, rsi
    rcx = t55;

    // 0x14127eea3: add r9, rcx
    r9 = t56;

    // 0x14127eea6: imul r9, rax
    r9 = t57;

    // 0x14127eeaa: add r9, rsi
    r9 = t58;

    // 0x14127eeb7: mov rax, qword ptr [rbp - 0x60]
    rax = v3009;

    // 0x14127eebb: mov r11, rax
    r11 = v4897;

    // 0x14127eebe: xor r11, rdx
    r11 = t59;

    // 0x14127eec1: imul r11, rdx
    r11 = t60;

    // 0x14127eec5: mov rcx, r11
    rcx = v4908;

    // 0x14127eec8: shr rcx, 0x3c
    rcx = t61;

    // 0x14127eecc: mov r10, r11
    r10 = v4908;

    // 0x14127eecf: shr r10, 0x20
    r10 = t62;

    // 0x14127eed3: shr r10, cl
    r10 = t63;

    // 0x14127eee0: mov r14, rax
    r14 = v4897;

    // 0x14127eee3: xor r14, rbx
    r14 = t64;

    // 0x14127eee6: imul r14, rbx
    r14 = t65;

    // 0x14127eeea: mov rcx, r14
    rcx = v4948;

    // 0x14127eeed: shr rcx, 0x3c
    rcx = t66;

    // 0x14127eef1: mov rsi, r14
    rsi = v4948;

    // 0x14127eef4: shr rsi, 0x20
    rsi = t67;

    // 0x14127eef8: shr rsi, cl
    rsi = t68;

    // 0x14127eefb: xor r10, r11
    r10 = t69;

    // 0x14127eefe: imul r10, rdx
    r10 = t70;

    // 0x14127ef02: xor rsi, r14
    rsi = t71;

    // 0x14127ef05: imul rsi, rbx
    rsi = t72;

    // 0x14127ef09: xor r10, rsi
    r10 = t73;

    // 0x14127ef16: xor rdx, r10
    rdx = t74;

    // 0x14127ef23: mov r11, rax
    r11 = v4897;

    // 0x14127ef26: xor r11, r10
    r11 = t75;

    // 0x14127ef29: imul r11, r10
    r11 = t76;

    // 0x14127ef2d: mov rcx, r11
    rcx = v5026;

    // 0x14127ef30: shr rcx, 0x3c
    rcx = t77;

    // 0x14127ef34: mov rbx, r11
    rbx = v5026;

    // 0x14127ef37: shr rbx, 0x20
    rbx = t78;

    // 0x14127ef3b: shr rbx, cl
    rbx = t79;

    // 0x14127ef3e: xor rbx, r11
    rbx = t80;

    // 0x14127ef41: imul rbx, r10
    rbx = t81;

    // 0x14127ef45: xor rbx, rsi
    rbx = t82;

    // 0x14127ef52: xor r11, rbx
    r11 = t83;

    // 0x14127ef5f: mov rbx, rax
    rbx = v4897;

    // 0x14127ef62: xor rbx, r10
    rbx = t84;

    // 0x14127ef65: imul rbx, r10
    rbx = t85;

    // 0x14127ef69: mov rcx, rbx
    rcx = v5093;

    // 0x14127ef6c: shr rcx, 0x3c
    rcx = t86;

    // 0x14127ef70: mov r14, rbx
    r14 = v5093;

    // 0x14127ef73: shr r14, 0x20
    r14 = t87;

    // 0x14127ef77: shr r14, cl
    r14 = t88;

    // 0x14127ef7a: or r11, rdx
    r11 = t89;

    // 0x14127ef7d: xor r14, rbx
    r14 = t90;

    // 0x14127ef80: imul r14, r10
    r14 = t91;

    // 0x14127ef84: xor r14, rsi
    r14 = t92;

    // 0x14127ef91: xor rcx, r14
    rcx = t93;

    // 0x14127ef94: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2796;

    // 0x14127efa2: mov r14, rdx
    r14 = v5156;

    // 0x14127efa5: mov r10, qword ptr [rbp - 0x10]
    r10 = v2865;

    // 0x14127efba: sub r13, r9
    r13 = t94;

    // 0x14127efc3: or rcx, r11
    rcx = t95;

    // 0x14127efdb: sete dl
    rdx = t96;

    // 0x14127efde: mov rdi, rdx
    rdi = v5238;

    // 0x14127efef: mov r8, rax
    r8 = v4897;

    // 0x14127eff2: xor r8, rdx
    r8 = t97;

    // 0x14127eff5: imul r8, rdx
    r8 = t98;

    // 0x14127eff9: mov rcx, r8
    rcx = v5257;

    // 0x14127effc: shr rcx, 0x3c
    rcx = t99;

    // 0x14127f000: mov r11, r8
    r11 = v5257;

    // 0x14127f003: shr r11, 0x20
    r11 = t100;

    // 0x14127f007: shr r11, cl
    r11 = t101;

    // 0x14127f014: mov rax, qword ptr [rbp - 0x20]
    rax = v4447;

    // 0x14127f023: xor r11, r8
    r11 = t102;

    // 0x14127f026: imul r11, rdx
    r11 = t103;

    // 0x14127f02a: xor r11, rsi
    r11 = t104;

    // 0x14127f034: mov rax, r11
    rax = v5330;

    // 0x14127f037: sub rax, r9
    rax = t105;

    // 0x14127f03a: sub rax, r13
    rax = v5350;

    // 0x14127f047: add r11, rax
    r11 = t106;

    // 0x14127f059: add rax, r9
    rax = v4887;

    // 0x14127f066: sub rbx, rax
    rbx = t107;

    // 0x14127f073: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3655;

    // 0x14127f077: xor rdx, rax
    rdx = v5411;

    // 0x14127f07e: mov rcx, rdx
    rcx = v5422;

    // 0x14127f085: mov rsi, rdx
    rsi = v5422;

    // 0x14127f0a0: mov r10, qword ptr [rbp - 0x28]
    r10 = v3570;

    // 0x14127f0b5: mov rdx, rsi
    rdx = v5462;

    // 0x14127f0b8: sub rdx, r9
    rdx = t108;

    // 0x14127f0bb: sub rdx, r13
    rdx = v5510;

    // 0x14127f0be: sub rdx, r11
    rdx = v5518;

    // 0x14127f0c1: sub rdx, rbx
    rdx = v5526;

    // 0x14127f0ce: mov r12, qword ptr [rbp - 0x70]
    r12 = v3074;

    // 0x14127f0d2: mov r14, r12
    r14 = v5544;

    // 0x14127f0d5: xor r14, rsi
    r14 = t109;

    // 0x14127f0d8: imul r14, rsi
    r14 = t110;

    // 0x14127f0dc: mov rcx, r14
    rcx = v5555;

    // 0x14127f0df: shr rcx, 0x3c
    rcx = t111;

    // 0x14127f0e3: mov rdi, r14
    rdi = v5555;

    // 0x14127f0e6: shr rdi, 0x20
    rdi = t112;

    // 0x14127f0ea: shr rdi, cl
    rdi = t113;

    // 0x14127f0f7: add r8, rdx
    r8 = t114;

    // 0x14127f0fa: xor rdi, r14
    rdi = t115;

    // 0x14127f0fd: imul rdi, rsi
    rdi = t116;

    // 0x14127f10b: mov rsi, r12
    rsi = v5544;

    // 0x14127f10e: xor rsi, rdx
    rsi = t117;

    // 0x14127f111: imul rsi, rdx
    rsi = t118;

    // 0x14127f115: mov rcx, rsi
    rcx = v5616;

    // 0x14127f118: shr rcx, 0x3c
    rcx = t119;

    // 0x14127f11c: mov r14, rsi
    r14 = v5616;

    // 0x14127f11f: shr r14, 0x20
    r14 = t120;

    // 0x14127f123: shr r14, cl
    r14 = t121;

    // 0x14127f126: xor r14, rsi
    r14 = t122;

    // 0x14127f129: imul r14, rdx
    r14 = t123;

    // 0x14127f12d: mov rax, qword ptr [rbp - 0x38]
    rax = v4077;

    // 0x14127f13c: xor r14, rdi
    r14 = t124;

    // 0x14127f14e: sete sil
    rsi = t125;

    // 0x14127f15c: mov r14, r12
    r14 = v5544;

    // 0x14127f15f: xor r14, rdx
    r14 = t126;

    // 0x14127f162: imul r14, rdx
    r14 = t127;

    // 0x14127f166: mov rcx, r14
    rcx = v5717;

    // 0x14127f169: shr rcx, 0x3c
    rcx = t128;

    // 0x14127f16d: mov r15, r14
    r15 = v5717;

    // 0x14127f170: shr r15, 0x20
    r15 = t129;

    // 0x14127f174: shr r15, cl
    r15 = t130;

    // 0x14127f17a: xor r15, r14
    r15 = t131;

    // 0x14127f17d: imul r15, rdx
    r15 = t132;

    // 0x14127f181: xor r15, rdi
    r15 = t133;

    // 0x14127f193: sete dl
    rdx = t134;

    // 0x14127f1a0: mov rax, r12
    rax = v5544;

    // 0x14127f1a3: xor rax, r14
    rax = t135;

    // 0x14127f1a6: imul rax, r14
    rax = t136;

    // 0x14127f1aa: mov rcx, rax
    rcx = v5801;

    // 0x14127f1ad: shr rcx, 0x3c
    rcx = t137;

    // 0x14127f1b1: mov r15, rax
    r15 = v5801;

    // 0x14127f1b4: shr r15, 0x20
    r15 = t138;

    // 0x14127f1b8: shr r15, cl
    r15 = t139;

    // 0x14127f1bb: xor r15, rax
    r15 = t140;

    // 0x14127f1be: imul r15, r14
    r15 = t141;

    // 0x14127f1c2: xor r15, rdi
    r15 = t142;

    // 0x14127f1d7: sete al
    rax = t143;

    // 0x14127f1da: and eax, edx
    rax = t144;

    // 0x14127f1dc: mov r10, rax
    r10 = v5863;

    // 0x14127f1e9: mov rdx, r12
    rdx = v5544;

    // 0x14127f1ec: xor rdx, rax
    rdx = t145;

    // 0x14127f1ef: imul rdx, rax
    rdx = t146;

    // 0x14127f1f3: mov rcx, rdx
    rcx = v5883;

    // 0x14127f1f6: shr rcx, 0x3c
    rcx = t147;

    // 0x14127f1fa: mov r15, rdx
    r15 = v5883;

    // 0x14127f1fd: shr r15, 0x20
    r15 = t148;

    // 0x14127f201: shr r15, cl
    r15 = t149;

    // 0x14127f207: xor r15, rdx
    r15 = t150;

    // 0x14127f20a: imul r15, rax
    r15 = t151;

    // 0x14127f20e: xor r15, rdi
    r15 = t152;

    // 0x14127f211: sub r15, r9
    r15 = t153;

    // 0x14127f214: sub r15, r13
    r15 = v5937;

    // 0x14127f217: sub r15, r11
    r15 = v5945;

    // 0x14127f21a: sub r15, rbx
    r15 = v5953;

    // 0x14127f21d: sub r15, r8
    r15 = v5961;

    // 0x14127f22a: add rax, r15
    rax = t154;

    // 0x14127f22d: add r9, qword ptr [rbp - 0x78]
    r9 = t155;

    // 0x14127f231: add r9, qword ptr [rbp - 0x90]
    r9 = v5987;

    // 0x14127f238: add r9, rbx
    r9 = v5995;

    // 0x14127f23b: add r9, r8
    r9 = v6003;

    // 0x14127f248: add rcx, r9
    rcx = t156;

    // 0x14127f24f: mov r14, r10
    r14 = v5912;

    // 0x14127f259: add rcx, rax
    rcx = v6021;

    // 0x14127f260: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3655;

    // 0x14127f264: mov rax, qword ptr [rbp - 0x48]
    rax = v2792;

    // 0x14127f268: sub rdx, rax
    rdx = v6065;

    // 0x14127f26b: mov r9, qword ptr [rbp - 0x40]
    r9 = v3433;

    // 0x14127f273: add rdx, rax
    rdx = v6067;

    // 0x14127f276: mov r11, qword ptr [rbp - 0x10]
    r11 = v5301;

    // 0x14127f27a: mov r8, r11
    r8 = v6091;

    // 0x14127f27d: mov rax, qword ptr [rbp - 0x58]
    rax = v5177;

    // 0x14127f281: or r8, rax
    r8 = v6095;

    // 0x14127f284: mov rsi, r8
    rsi = v6097;

    // 0x14127f287: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4774;

    // 0x14127f28b: or rsi, rbx
    rsi = v6106;

    // 0x14127f28e: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2983;

    // 0x14127f295: sub r10, rdx
    r10 = v6115;

    // 0x14127f298: imul rsi, r10
    rsi = t157;

    // 0x14127f29c: mov r12, qword ptr [rbp - 0x98]
    r12 = v5225;

    // 0x14127f2a3: mov rdi, r12
    rdi = v6129;

    // 0x14127f2a6: sub rdi, rdx
    rdi = v6131;

    // 0x14127f2a9: add rdx, rsi
    rdx = v6125;

    // 0x14127f2ac: sub rdi, rsi
    rdi = t158;

    // 0x14127f2af: sub r10, rsi
    r10 = t159;

    // 0x14127f2b2: mov r15, qword ptr [rbp - 0x20]
    r15 = v5491;

    // 0x14127f2ba: add rdx, rdi
    rdx = v6141;

    // 0x14127f2bd: sub r10, rdi
    r10 = v6157;

    // 0x14127f2c0: mov r13, qword ptr [rbp - 0x38]
    r13 = v5658;

    // 0x14127f2c4: or r13, r14
    r13 = v6033;

    // 0x14127f2cb: add r10, rdx
    r10 = v6171;

    // 0x14127f2ce: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2673;

    // 0x14127f2dc: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3585;

    // 0x14127f310: add rsi, rdx
    rsi = v6276;

    // 0x14127f320: or rdi, rsi
    rdi = v6297;

    // 0x14127f323: mov rdx, r13
    rdx = v6189;

    // 0x14127f326: or rdx, r15
    rdx = v6165;

    // 0x14127f329: mov rsi, rax
    rsi = v6095;

    // 0x14127f32c: or rsi, r9
    rsi = v6077;

    // 0x14127f32f: mov rax, r11
    rax = v6091;

    // 0x14127f332: or rsi, r11
    rsi = v6347;

    // 0x14127f335: or rsi, rbx
    rsi = t160;

    // 0x14127f338: or rsi, rdx
    rsi = v6363;

    // 0x14127f33b: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2996;

    // 0x14127f342: sub r9, rdi
    r9 = v6377;

    // 0x14127f345: imul r9, rsi
    r9 = t161;

    // 0x14127f349: add r9, rdi
    r9 = v6387;

    // 0x14127f359: mov r9, qword ptr [rbp - 0xf0]
    r9 = v2824;

    // 0x14127f360: or rdi, r9
    rdi = v6421;

    // 0x14127f366: mov cl, byte ptr [rbp - 2]
    rcx = t162;

    // 0x14127f369: or cl, r9b
    rcx = t163;

    // 0x14127f36c: and cl, sil
    rcx = t164;

    // 0x14127f36f: mov r9, qword ptr [rbp - 0x60]
    r9 = v3009;

    // 0x14127f373: sub r9, r12
    r9 = v6453;

    // 0x14127f376: movzx esi, cl
    rsi = t165;

    // 0x14127f379: or rsi, rdx
    rsi = v6465;

    // 0x14127f37c: imul r9, rsi
    r9 = t166;

    // 0x14127f380: add r9, r12
    r9 = v6474;

    // 0x14127f383: mov r11, r12
    r11 = v6129;

    // 0x14127f394: mov r15, qword ptr [rbp - 0x30]
    r15 = v2796;

    // 0x14127f39b: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3022;

    // 0x14127f3a2: sub rbx, r9
    rbx = t167;

    // 0x14127f3af: add r10, rbx
    r10 = t168;

    // 0x14127f3bf: imul r10, rsi
    r10 = t169;

    // 0x14127f3c3: add rbx, r10
    rbx = t170;

    // 0x14127f3cd: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5491;

    // 0x14127f3d1: or rdi, rcx
    rdi = v6423;

    // 0x14127f3d4: or rdi, rax
    rdi = v6565;

    // 0x14127f3d7: or rdi, r13
    rdi = v6572;

    // 0x14127f3e4: imul r9, rdi
    r9 = v6586;

    // 0x14127f40e: mov rax, qword ptr [rbp - 0xd8]
    rax = v2794;

    // 0x14127f415: sub rax, rdi
    rax = t171;

    // 0x14127f422: add r9, rax
    r9 = t172;

    // 0x14127f432: imul r9, rsi
    r9 = t173;

    // 0x14127f436: add r10, r9
    r10 = t174;

    // 0x14127f44d: mov rax, qword ptr [rbp - 0x70]
    rax = v3074;

    // 0x14127f451: sub rax, rdi
    rax = t175;

    // 0x14127f45e: add r9, rax
    r9 = t176;

    // 0x14127f461: imul r9, rsi
    r9 = t177;

    // 0x14127f472: add rsi, r9
    rsi = t178;

    // 0x14127f47c: mov rax, qword ptr [rbp - 0x68]
    rax = v3087;

    // 0x14127f480: mov rsi, rax
    rsi = v6741;

    // 0x14127f483: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3061;

    // 0x14127f48a: and rsi, r10
    rsi = t179;

    // 0x14127f48d: add rsi, rsi
    rsi = t180;

    // 0x14127f490: lea rdi, [rax + r10]
    rdi = t181;

    // 0x14127f494: mov r9, rdi
    r9 = v6762;

    // 0x14127f497: sub rdi, rsi
    rdi = t182;

    // 0x14127f49a: mov rsi, r10
    rsi = v6745;

    // 0x14127f49d: shr r10, 0x23
    r10 = t183;

    // 0x14127f4a1: mov rbx, r10
    rbx = v6776;

    // 0x14127f4a4: mov r10, rax
    r10 = v6741;

    // 0x14127f4a7: shr r10, 0x23
    r10 = t184;

    // 0x14127f4ab: and r10d, ebx
    r10 = t185;

    // 0x14127f4b8: mov r15, rax
    r15 = v6741;

    // 0x14127f4bb: and r15, rbx
    r15 = t186;

    // 0x14127f4be: and r9, rbx
    r9 = t187;

    // 0x14127f4c1: mov r12, rax
    r12 = v6741;

    // 0x14127f4c4: shr r12, 0x24
    r12 = t188;

    // 0x14127f4c8: shr rsi, 0x24
    rsi = t189;

    // 0x14127f4cf: adc esi, r12d
    rsi = t190;

    // 0x14127f4d2: and rdi, rbx
    rdi = t191;

    // 0x14127f4d8: sbb esi, r10d
    rsi = t192;

    // 0x14127f4db: shl rsi, 0x24
    rsi = t193;

    // 0x14127f4df: or rsi, rdi
    rsi = t194;

    // 0x14127f4ec: imul rdi, rsi
    rdi = t195;

    // 0x14127f4f0: sub rdi, rax
    rdi = t196;

    // 0x14127f4f3: mov r9, qword ptr [rbp - 0x58]
    r9 = v5177;

    // 0x14127f4fb: sub rsi, rax
    rsi = t197;

    // 0x14127f4fe: sub rsi, rdi
    rsi = v6911;

    // 0x14127f501: mov r10, qword ptr [rbp - 0x10]
    r10 = v5301;

    // 0x14127f509: add rsi, rdi
    rsi = v6907;

    // 0x14127f50c: add rax, rsi
    rax = v6741;

    // 0x14127f516: add rsi, rax
    rsi = v6941;

    // 0x14127f520: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3100;

    // 0x14127f527: sub rsi, r11
    rsi = v6980;

    // 0x14127f52e: mov rax, qword ptr [rbp - 0x50]
    rax = v3655;

    // 0x14127f532: sub rax, r11
    rax = v6994;

    // 0x14127f539: sub rax, r8
    rax = v6996;

    // 0x14127f53c: sub rsi, r8
    rsi = v6982;

    // 0x14127f53f: mov rbx, rcx
    rbx = v6563;

    // 0x14127f546: add rdx, rax
    rdx = v7024;

    // 0x14127f549: sub rsi, rax
    rsi = v7014;

    // 0x14127f550: add rsi, rdx
    rsi = v7028;

    // 0x14127f564: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2970;

    // 0x14127f57c: sub rsi, rax
    rsi = v7069;

    // 0x14127f58c: add rdi, qword ptr [rbp - 0xb0]
    rdi = t198;

    // 0x14127f597: sub rsi, rdi
    rsi = v7093;

    // 0x14127f5ae: add rdi, rax
    rdi = v7079;

    // 0x14127f5bb: add rax, rdi
    rax = v7157;

    // 0x14127f5be: mov r11, qword ptr [rbp - 0x38]
    r11 = v5658;

    // 0x14127f5c6: add rax, r8
    rax = v7159;

    // 0x14127f5d0: add rdx, qword ptr [rbp - 0xb8]
    rdx = t199;

    // 0x14127f5e8: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3433;

    // 0x14127f5ec: imul rax, rcx
    rax = v7211;

    // 0x14127f5fa: imul rsi, rcx
    rsi = v7219;

    // 0x14127f60b: imul rdx, qword ptr [rbp - 0x18]
    rdx = t200;

    // 0x14127f610: sub rsi, rdx
    rsi = t201;

    // 0x14127f61d: add rdi, rsi
    rdi = t202;

    // 0x14127f624: sub rsi, rdi
    rsi = v7239;

    // 0x14127f631: add r8, rsi
    r8 = t203;

    // 0x14127f638: sub rsi, r8
    rsi = v7261;

    // 0x14127f645: add r9, rsi
    r9 = t204;

    // 0x14127f64c: sub rsi, r9
    rsi = v7283;

    // 0x14127f659: add r10, rsi
    r10 = t205;

    // 0x14127f660: sub rsi, r10
    rsi = v7305;

    // 0x14127f66d: add r11, rsi
    r11 = t206;

    // 0x14127f67c: add rax, rdx
    rax = t207;

    // 0x14127f67f: add rax, rdi
    rax = v7357;

    // 0x14127f682: add rax, r8
    rax = v7365;

    // 0x14127f685: add rax, r9
    rax = v7373;

    // 0x14127f688: add rax, r10
    rax = v7381;

    // 0x14127f68b: add rax, r11
    rax = v7389;

    // 0x14127f68e: add rax, qword ptr [rbp - 0x28]
    rax = t208;

    // 0x14127f69c: add rcx, rax
    rcx = t209;

    // 0x14127f69f: mov r12, r14
    r12 = v6208;

    // 0x14127f6a9: pop rbp
    rbp = v2057;

    // 0x140447b63: mov rsp, r12
    rsp = v7423;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6200;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6391;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6478;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6544;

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
    rax = v6602;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6660;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6722;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6961;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7048;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400521f5: mov rsi, rdx
    rsi = v7507;

    // 0x1400521f8: mov r10, rcx
    r10 = v7451;

    // 0x140052205: movabs r11, 0x30cdfdbe5c4e95e8
    r11 = 0x30cdfdbe5c4e95e8;

    // 0x140052219: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140052223: mov r9, rcx
    r9 = v7451;

    // 0x140052226: imul r9, r8
    r9 = t210;

    // 0x14005222a: mov rbx, r9
    rbx = v7647;

    // 0x14005222d: shr rbx, 0x20
    rbx = t211;

    // 0x140052231: mov rcx, r9
    rcx = v7647;

    // 0x140052234: shr rcx, 0x3c
    rcx = t212;

    // 0x140052238: shr rbx, cl
    rbx = t213;

    // 0x14005223b: xor rbx, r9
    rbx = t214;

    // 0x14005223e: imul rbx, r8
    rbx = t215;

    // 0x140052242: xor rbx, r10
    rbx = t216;

    // 0x1400523b6: imul rax, rbx
    rax = t217;

    // 0x1400523ba: xor r10, rdx
    r10 = t218;

    // 0x1400523bd: xor r10, rax
    r10 = t219;

    // 0x1400523c0: imul rbx, r11
    rbx = t220;

    // 0x1400523cb: sub rax, rbx
    rax = t221;

    // 0x1400523ce: mov rcx, r10
    rcx = v7714;

    // 0x1400523d1: mov rdx, rsi
    rdx = v7633;

    // 0x1400523d8: pop rbx
    rbx = v7501;

    // 0x1400523d9: pop rbp
    rbp = v7493;

    // 0x1400523da: pop rdi
    rdi = v7503;

    // 0x1400523db: pop rsi
    rsi = v7471;

    // 0x1400523dc: pop r12
    r12 = v7461;

    // 0x1400523de: pop r13
    r13 = v7485;

    // 0x1400523e0: pop r14
    r14 = v7463;

    // 0x1400523e2: pop r15
    r15 = v7487;
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t222;
    *(uint8_t*)0x7fff001fee4e = t223;
    *(uint8_t*)0x7fff001fee4d = t224;
    *(uint8_t*)0x7fff001fee4c = t225;
    *(uint8_t*)0x7fff001fee4b = t226;
    *(uint8_t*)0x7fff001fee4a = t227;
    *(uint8_t*)0x7fff001fee49 = t228;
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
    *(uint8_t*)0x7fff001fee77 = t229;
    *(uint8_t*)0x7fff001fee76 = t230;
    *(uint8_t*)0x7fff001fee75 = t231;
    *(uint8_t*)0x7fff001fee74 = t232;
    *(uint8_t*)0x7fff001fee73 = t233;
    *(uint8_t*)0x7fff001fee72 = t234;
    *(uint8_t*)0x7fff001fee71 = t235;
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
    *(uint8_t*)0x7fff001fee97 = t236;
    *(uint8_t*)0x7fff001fee96 = t237;
    *(uint8_t*)0x7fff001fee95 = t238;
    *(uint8_t*)0x7fff001fee94 = t239;
    *(uint8_t*)0x7fff001fee93 = t240;
    *(uint8_t*)0x7fff001fee92 = t241;
    *(uint8_t*)0x7fff001fee91 = t242;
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
    *(uint8_t*)0x7fff001feecf = t243;
    *(uint8_t*)0x7fff001feece = t244;
    *(uint8_t*)0x7fff001feecd = t245;
    *(uint8_t*)0x7fff001feecc = t246;
    *(uint8_t*)0x7fff001feecb = t247;
    *(uint8_t*)0x7fff001feeca = t248;
    *(uint8_t*)0x7fff001feec9 = t249;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t250;
    *(uint8_t*)0x7fff001fee26 = t251;
    *(uint8_t*)0x7fff001fee25 = t252;
    *(uint8_t*)0x7fff001fee24 = t253;
    *(uint8_t*)0x7fff001fee23 = t254;
    *(uint8_t*)0x7fff001fee22 = t255;
    *(uint8_t*)0x7fff001fee21 = t256;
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
    *(uint8_t*)0x7fff001fef2f = t257;
    *(uint8_t*)0x7fff001fef2e = t258;
    *(uint8_t*)0x7fff001fef2d = t259;
    *(uint8_t*)0x7fff001fef2c = t260;
    *(uint8_t*)0x7fff001fef2b = t261;
    *(uint8_t*)0x7fff001fef2a = t262;
    *(uint8_t*)0x7fff001fef29 = t263;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t264;
    *(uint8_t*)0x7fff001fef3e = t265;
    *(uint8_t*)0x7fff001fef3d = t266;
    *(uint8_t*)0x7fff001fef3c = t267;
    *(uint8_t*)0x7fff001fef3b = t268;
    *(uint8_t*)0x7fff001fef3a = t269;
    *(uint8_t*)0x7fff001fef39 = t270;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t271;
    *(uint8_t*)0x7fff001fef46 = t272;
    *(uint8_t*)0x7fff001fef45 = t273;
    *(uint8_t*)0x7fff001fef44 = t274;
    *(uint8_t*)0x7fff001fef43 = t275;
    *(uint8_t*)0x7fff001fef42 = t276;
    *(uint8_t*)0x7fff001fef41 = t277;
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
    *(uint8_t*)0x7fff001fef67 = t278;
    *(uint8_t*)0x7fff001fef66 = t279;
    *(uint8_t*)0x7fff001fef65 = t280;
    *(uint8_t*)0x7fff001fef64 = t281;
    *(uint8_t*)0x7fff001fef63 = t282;
    *(uint8_t*)0x7fff001fef62 = t283;
    *(uint8_t*)0x7fff001fef61 = t284;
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
    *(uint8_t*)0x7fff001fef97 = t285;
    *(uint8_t*)0x7fff001fef96 = t286;
    *(uint8_t*)0x7fff001fef95 = t287;
    *(uint8_t*)0x7fff001fef94 = t288;
    *(uint8_t*)0x7fff001fef93 = t289;
    *(uint8_t*)0x7fff001fef92 = t290;
    *(uint8_t*)0x7fff001fef91 = t291;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t292;
    *(uint8_t*)0x7fff001fef9e = t293;
    *(uint8_t*)0x7fff001fef9d = t294;
    *(uint8_t*)0x7fff001fef9c = t295;
    *(uint8_t*)0x7fff001fef9b = t296;
    *(uint8_t*)0x7fff001fef9a = t297;
    *(uint8_t*)0x7fff001fef99 = t298;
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
    *(uint8_t*)0x7fff001fefb7 = t299;
    *(uint8_t*)0x7fff001fefb6 = t300;
    *(uint8_t*)0x7fff001fefb5 = t301;
    *(uint8_t*)0x7fff001fefb4 = t302;
    *(uint8_t*)0x7fff001fefb3 = t303;
    *(uint8_t*)0x7fff001fefb2 = t304;
    *(uint8_t*)0x7fff001fefb1 = t305;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403cc0bc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423251b7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423251c8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14127e770: push rbp
    *(uint8_t*)0x7fff001fee37 = t278;
    *(uint8_t*)0x7fff001fee36 = t279;
    *(uint8_t*)0x7fff001fee35 = t280;
    *(uint8_t*)0x7fff001fee34 = t281;
    *(uint8_t*)0x7fff001fee33 = t282;
    *(uint8_t*)0x7fff001fee32 = t283;
    *(uint8_t*)0x7fff001fee31 = t284;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14127e7ac: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf12f08560ab951d5;

    // 0x14127e7b3: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2824;

    // 0x14127e7c6: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf12f08560ab951d6;

    // 0x14127e7c9: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x9c;
    *(uint8_t*)0x7fff001fee06 = 0x96;
    *(uint8_t*)0x7fff001fee05 = 0x81;
    *(uint8_t*)0x7fff001fee04 = 0x6b;
    *(uint8_t*)0x7fff001fee03 = 0xf1;
    *(uint8_t*)0x7fff001fee02 = 0xf9;
    *(uint8_t*)0x7fff001fee01 = 0xca;
    *(uint64_t*)0x7fff001fee00 = v2796;

    // 0x14127e7d4: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2865;

    // 0x14127e828: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xba;
    *(uint8_t*)0x7fff001fedbe = 0xf7;
    *(uint8_t*)0x7fff001fedbd = 0x90;
    *(uint8_t*)0x7fff001fedbc = 0xb2;
    *(uint8_t*)0x7fff001fedbb = 0x5a;
    *(uint8_t*)0x7fff001fedba = 0xa;
    *(uint8_t*)0x7fff001fedb9 = 0x5a;
    *(uint64_t*)0x7fff001fedb8 = v2970;

    // 0x14127e831: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t306;
    *(uint8_t*)0x7fff001fed66 = t307;
    *(uint8_t*)0x7fff001fed65 = t308;
    *(uint8_t*)0x7fff001fed64 = t309;
    *(uint8_t*)0x7fff001fed63 = t310;
    *(uint8_t*)0x7fff001fed62 = t311;
    *(uint8_t*)0x7fff001fed61 = t312;
    *(uint64_t*)0x7fff001fed60 = v2983;

    // 0x14127e83d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t313;
    *(uint8_t*)0x7fff001fed56 = t314;
    *(uint8_t*)0x7fff001fed55 = t315;
    *(uint8_t*)0x7fff001fed54 = t316;
    *(uint8_t*)0x7fff001fed53 = t317;
    *(uint8_t*)0x7fff001fed52 = t318;
    *(uint8_t*)0x7fff001fed51 = t319;
    *(uint64_t*)0x7fff001fed50 = v2996;

    // 0x14127e849: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t320;
    *(uint8_t*)0x7fff001fedd6 = t321;
    *(uint8_t*)0x7fff001fedd5 = t322;
    *(uint8_t*)0x7fff001fedd4 = t323;
    *(uint8_t*)0x7fff001fedd3 = t324;
    *(uint8_t*)0x7fff001fedd2 = t325;
    *(uint8_t*)0x7fff001fedd1 = t326;
    *(uint64_t*)0x7fff001fedd0 = v3009;

    // 0x14127e855: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t327;
    *(uint8_t*)0x7fff001fed4e = t328;
    *(uint8_t*)0x7fff001fed4d = t329;
    *(uint8_t*)0x7fff001fed4c = t330;
    *(uint8_t*)0x7fff001fed4b = t331;
    *(uint8_t*)0x7fff001fed4a = t332;
    *(uint8_t*)0x7fff001fed49 = t333;
    *(uint64_t*)0x7fff001fed48 = v3022;

    // 0x14127e864: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3035;

    // 0x14127e870: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3048;

    // 0x14127e87c: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t334;
    *(uint8_t*)0x7fff001fed3e = t335;
    *(uint8_t*)0x7fff001fed3d = t336;
    *(uint8_t*)0x7fff001fed3c = t337;
    *(uint8_t*)0x7fff001fed3b = t338;
    *(uint8_t*)0x7fff001fed3a = t339;
    *(uint8_t*)0x7fff001fed39 = t340;
    *(uint64_t*)0x7fff001fed38 = v3061;

    // 0x14127e88b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t341;
    *(uint8_t*)0x7fff001fedc6 = t342;
    *(uint8_t*)0x7fff001fedc5 = t343;
    *(uint8_t*)0x7fff001fedc4 = t344;
    *(uint8_t*)0x7fff001fedc3 = t345;
    *(uint8_t*)0x7fff001fedc2 = t346;
    *(uint8_t*)0x7fff001fedc1 = t347;
    *(uint64_t*)0x7fff001fedc0 = v3074;

    // 0x14127e897: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t348;
    *(uint8_t*)0x7fff001fedce = t349;
    *(uint8_t*)0x7fff001fedcd = t350;
    *(uint8_t*)0x7fff001fedcc = t351;
    *(uint8_t*)0x7fff001fedcb = t352;
    *(uint8_t*)0x7fff001fedca = t353;
    *(uint8_t*)0x7fff001fedc9 = t354;
    *(uint64_t*)0x7fff001fedc8 = v3087;

    // 0x14127e8a3: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t355;
    *(uint8_t*)0x7fff001fed36 = t356;
    *(uint8_t*)0x7fff001fed35 = t357;
    *(uint8_t*)0x7fff001fed34 = t358;
    *(uint8_t*)0x7fff001fed33 = t359;
    *(uint8_t*)0x7fff001fed32 = t360;
    *(uint8_t*)0x7fff001fed31 = t361;
    *(uint64_t*)0x7fff001fed30 = v3100;

    // 0x14127e8b4: mov qword ptr [rcx + rsi], r10
    *(uint8_t*)0x13f = 0x0;
    *(uint8_t*)0x13e = 0x0;
    *(uint8_t*)0x13d = 0x0;
    *(uint8_t*)0x13c = 0x0;
    *(uint8_t*)0x13b = 0x0;
    *(uint8_t*)0x13a = 0x0;
    *(uint8_t*)0x139 = 0x0;
    *(uint64_t*)0x138 = v2792;

    // 0x14127e90b: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x14127e966: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t362;
    *(uint8_t*)0x7fff001fed5e = t363;
    *(uint8_t*)0x7fff001fed5d = t364;
    *(uint8_t*)0x7fff001fed5c = t365;
    *(uint8_t*)0x7fff001fed5b = t366;
    *(uint8_t*)0x7fff001fed5a = t367;
    *(uint8_t*)0x7fff001fed59 = t368;
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x14127e9b0: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14127ea0b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3433;

    // 0x14127ea34: cmp r15, r10
    *(bytes<0>*)<sym> = 0xdb61d19b60fdb7dc;

    // 0x14127ea3a: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3570;

    // 0x14127ea4d: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3585;

    // 0x14127eb36: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x14127eb72: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3655;

    // 0x14127ebf0: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14127ec1b: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4077;

    // 0x14127ed40: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4447;

    // 0x14127ee49: cmp rbx, rcx
    *(bytes<0>*)<sym> = t369;

    // 0x14127ee54: and ecx, edi
    *(bytes<0>*)<sym> = t370;

    // 0x14127ee59: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t371;
    *(uint8_t*)0x7fff001fee1e = t372;
    *(uint8_t*)0x7fff001fee1d = t373;
    *(uint8_t*)0x7fff001fee1c = t374;
    *(uint8_t*)0x7fff001fee1b = t375;
    *(uint8_t*)0x7fff001fee1a = t376;
    *(uint8_t*)0x7fff001fee19 = t377;
    *(uint64_t*)0x7fff001fee18 = v4774;

    // 0x14127ee8c: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t378;
    *(uint8_t*)0x7fff001fed7e = t379;
    *(uint8_t*)0x7fff001fed7d = t380;
    *(uint8_t*)0x7fff001fed7c = t381;
    *(uint8_t*)0x7fff001fed7b = t382;
    *(uint8_t*)0x7fff001fed7a = t383;
    *(uint8_t*)0x7fff001fed79 = t384;
    *(uint64_t*)0x7fff001fed78 = v4845;

    // 0x14127ef9d: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x92;

    // 0x14127efac: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5177;

    // 0x14127efd4: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5225;

    // 0x14127efe1: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t385;
    *(uint8_t*)0x7fff001fee2e = t385;

    // 0x14127f018: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x5;
    *(uint8_t*)0x7fff001ff009 = 0x21;
    *(uint64_t*)0x7fff001ff008 = v5288;

    // 0x14127f01f: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5301;

    // 0x14127f02d: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t386;
    *(uint8_t*)0x7fff001fed86 = t387;
    *(uint8_t*)0x7fff001fed85 = t388;
    *(uint8_t*)0x7fff001fed84 = t389;
    *(uint8_t*)0x7fff001fed83 = t390;
    *(uint8_t*)0x7fff001fed82 = t391;
    *(uint8_t*)0x7fff001fed81 = t392;
    *(uint64_t*)0x7fff001fed80 = v5330;

    // 0x14127f052: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5380;

    // 0x14127f099: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x26;
    *(uint8_t*)0x7fff001fed96 = 0x28;
    *(uint8_t*)0x7fff001fed95 = 0x9f;
    *(uint8_t*)0x7fff001fed94 = 0x7b;
    *(uint8_t*)0x7fff001fed93 = 0xae;
    *(uint8_t*)0x7fff001fed92 = 0x59;
    *(uint8_t*)0x7fff001fed91 = 0x2b;
    *(uint64_t*)0x7fff001fed90 = v5462;

    // 0x14127f0ad: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5491;

    // 0x14127f134: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5658;

    // 0x14127f14b: cmp r14, rcx
    *(bytes<0>*)<sym> = t393;

    // 0x14127f190: cmp r15, rcx
    *(bytes<0>*)<sym> = t394;

    // 0x14127f1cf: cmp r15, rax
    *(bytes<0>*)<sym> = t395;

    // 0x14127f1da: and eax, edx
    *(bytes<0>*)<sym> = t396;

    // 0x14127f252: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5912;

    // 0x14127f25c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t397;
    *(uint8_t*)0x7fff001fee0e = t398;
    *(uint8_t*)0x7fff001fee0d = t399;
    *(uint8_t*)0x7fff001fee0c = t400;
    *(uint8_t*)0x7fff001fee0b = t401;
    *(uint8_t*)0x7fff001fee0a = t402;
    *(uint8_t*)0x7fff001fee09 = t403;
    *(uint64_t*)0x7fff001fee08 = v6046;

    // 0x14127f2d5: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = t397;
    *(uint8_t*)0x7fff001fee46 = t398;
    *(uint8_t*)0x7fff001fee45 = t399;
    *(uint8_t*)0x7fff001fee44 = t400;
    *(uint8_t*)0x7fff001fee43 = t401;
    *(uint8_t*)0x7fff001fee42 = t402;
    *(uint8_t*)0x7fff001fee41 = t403;
    *(uint64_t*)0x7fff001fee40 = v6046;

    // 0x14127f2d8: mov qword ptr [r14 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t404;
    *(uint8_t*)0x7fff001fee4e = t405;
    *(uint8_t*)0x7fff001fee4d = t406;
    *(uint8_t*)0x7fff001fee4c = t407;
    *(uint8_t*)0x7fff001fee4b = t408;
    *(uint8_t*)0x7fff001fee4a = t409;
    *(uint8_t*)0x7fff001fee49 = t410;
    *(uint64_t*)0x7fff001fee48 = v6200;

    // 0x14127f2f9: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14127f315: cmp rdx, rsi
    *(bytes<0>*)<sym> = v6276;

    // 0x14127f34c: mov qword ptr [r14 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t411;
    *(uint8_t*)0x7fff001fee76 = t412;
    *(uint8_t*)0x7fff001fee75 = t413;
    *(uint8_t*)0x7fff001fee74 = t414;
    *(uint8_t*)0x7fff001fee73 = t415;
    *(uint8_t*)0x7fff001fee72 = t416;
    *(uint8_t*)0x7fff001fee71 = t417;
    *(uint64_t*)0x7fff001fee70 = v6391;

    // 0x14127f376: movzx esi, cl
    *(bytes<0>*)<sym> = t418;
    *(bytes<0>*)<sym> = t419;

    // 0x14127f386: mov qword ptr [r14 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t420;
    *(uint8_t*)0x7fff001fee96 = t421;
    *(uint8_t*)0x7fff001fee95 = t422;
    *(uint8_t*)0x7fff001fee94 = t423;
    *(uint8_t*)0x7fff001fee93 = t424;
    *(uint8_t*)0x7fff001fee92 = t425;
    *(uint8_t*)0x7fff001fee91 = t426;
    *(uint64_t*)0x7fff001fee90 = v6478;

    // 0x14127f3c6: mov qword ptr [r14 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t427;
    *(uint8_t*)0x7fff001feece = t428;
    *(uint8_t*)0x7fff001feecd = t429;
    *(uint8_t*)0x7fff001feecc = t430;
    *(uint8_t*)0x7fff001feecb = t431;
    *(uint8_t*)0x7fff001feeca = t432;
    *(uint8_t*)0x7fff001feec9 = t433;
    *(uint64_t*)0x7fff001feec8 = v6544;

    // 0x14127f3fa: mov qword ptr [r14 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6602;

    // 0x14127f439: mov qword ptr [r14 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t434;
    *(uint8_t*)0x7fff001fef66 = t435;
    *(uint8_t*)0x7fff001fef65 = t436;
    *(uint8_t*)0x7fff001fef64 = t437;
    *(uint8_t*)0x7fff001fef63 = t438;
    *(uint8_t*)0x7fff001fef62 = t439;
    *(uint8_t*)0x7fff001fef61 = t440;
    *(uint64_t*)0x7fff001fef60 = v6660;

    // 0x14127f475: mov qword ptr [r14 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t441;
    *(uint8_t*)0x7fff001fef96 = t442;
    *(uint8_t*)0x7fff001fef95 = t443;
    *(uint8_t*)0x7fff001fef94 = t444;
    *(uint8_t*)0x7fff001fef93 = t445;
    *(uint8_t*)0x7fff001fef92 = t446;
    *(uint8_t*)0x7fff001fef91 = t447;
    *(uint64_t*)0x7fff001fef90 = v6722;

    // 0x14127f4ab: and r10d, ebx
    *(bytes<0>*)<sym> = t448;

    // 0x14127f4cc: cmp r9, r15
    *(bytes<0>*)<sym> = t449;

    // 0x14127f4cf: adc esi, r12d
    *(bytes<0>*)<sym> = t450;

    // 0x14127f4d5: cmp r9, rdi
    *(bytes<0>*)<sym> = t451;

    // 0x14127f4d8: sbb esi, r10d
    *(bytes<0>*)<sym> = t452;

    // 0x14127f519: mov qword ptr [r14 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t453;
    *(uint8_t*)0x7fff001fef9e = t454;
    *(uint8_t*)0x7fff001fef9d = t455;
    *(uint8_t*)0x7fff001fef9c = t456;
    *(uint8_t*)0x7fff001fef9b = t457;
    *(uint8_t*)0x7fff001fef9a = t458;
    *(uint8_t*)0x7fff001fef99 = t459;
    *(uint64_t*)0x7fff001fef98 = v6961;

    // 0x14127f553: mov qword ptr [r14 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7048;

    // 0x14127f5c9: mov qword ptr [r14 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7173;

    // 0x14127f5d7: mov qword ptr [r14 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t460;
    *(uint8_t*)0x7fff001fefe6 = t461;
    *(uint8_t*)0x7fff001fefe5 = t462;
    *(uint8_t*)0x7fff001fefe4 = t463;
    *(uint8_t*)0x7fff001fefe3 = t464;
    *(uint8_t*)0x7fff001fefe2 = t465;
    *(uint8_t*)0x7fff001fefe1 = t466;
    *(uint64_t*)0x7fff001fefe0 = v7192;

    // 0x140447b66: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x7b;
    *(uint64_t*)0x7fff001fee38 = 0x140447b6b;

    // 0x140447b73: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x7b;
    *(uint64_t*)0x7fff001feff8 = 0x140447b77;

    // 0x1400521e5: push r15
    *(uint8_t*)0x7fff001feff7 = t467;
    *(uint8_t*)0x7fff001feff6 = t468;
    *(uint8_t*)0x7fff001feff5 = t469;
    *(uint8_t*)0x7fff001feff4 = t470;
    *(uint8_t*)0x7fff001feff3 = t471;
    *(uint8_t*)0x7fff001feff2 = t472;
    *(uint8_t*)0x7fff001feff1 = t473;
    *(uint64_t*)0x7fff001feff0 = v7487;

    // 0x1400521e7: push r14
    *(uint8_t*)0x7fff001fefef = t474;
    *(uint8_t*)0x7fff001fefee = t475;
    *(uint8_t*)0x7fff001fefed = t476;
    *(uint8_t*)0x7fff001fefec = t477;
    *(uint8_t*)0x7fff001fefeb = t478;
    *(uint8_t*)0x7fff001fefea = t479;
    *(uint8_t*)0x7fff001fefe9 = t480;
    *(uint64_t*)0x7fff001fefe8 = v7463;

    // 0x1400521e9: push r13
    *(uint8_t*)0x7fff001fefe7 = t481;
    *(uint8_t*)0x7fff001fefe6 = t482;
    *(uint8_t*)0x7fff001fefe5 = t483;
    *(uint8_t*)0x7fff001fefe4 = t484;
    *(uint8_t*)0x7fff001fefe3 = t485;
    *(uint8_t*)0x7fff001fefe2 = t486;
    *(uint8_t*)0x7fff001fefe1 = t487;
    *(uint64_t*)0x7fff001fefe0 = v7485;

    // 0x1400521eb: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7461;

    // 0x1400521ed: push rsi
    *(uint8_t*)0x7fff001fefd7 = t488;
    *(uint8_t*)0x7fff001fefd6 = t489;
    *(uint8_t*)0x7fff001fefd5 = t490;
    *(uint8_t*)0x7fff001fefd4 = t491;
    *(uint8_t*)0x7fff001fefd3 = t492;
    *(uint8_t*)0x7fff001fefd2 = t493;
    *(uint8_t*)0x7fff001fefd1 = t494;
    *(uint64_t*)0x7fff001fefd0 = v7471;

    // 0x1400521ee: push rdi
    *(uint8_t*)0x7fff001fefcf = t495;
    *(uint8_t*)0x7fff001fefce = t496;
    *(uint8_t*)0x7fff001fefcd = t497;
    *(uint8_t*)0x7fff001fefcc = t498;
    *(uint8_t*)0x7fff001fefcb = t499;
    *(uint8_t*)0x7fff001fefca = t500;
    *(uint8_t*)0x7fff001fefc9 = t501;
    *(uint64_t*)0x7fff001fefc8 = v7503;

    // 0x1400521ef: push rbp
    *(uint8_t*)0x7fff001fefc7 = t502;
    *(uint8_t*)0x7fff001fefc6 = t503;
    *(uint8_t*)0x7fff001fefc5 = t504;
    *(uint8_t*)0x7fff001fefc4 = t505;
    *(uint8_t*)0x7fff001fefc3 = t506;
    *(uint8_t*)0x7fff001fefc2 = t507;
    *(uint8_t*)0x7fff001fefc1 = t508;
    *(uint64_t*)0x7fff001fefc0 = v7493;

    // 0x1400521f0: push rbx
    *(uint8_t*)0x7fff001fefbf = t509;
    *(uint8_t*)0x7fff001fefbe = t510;
    *(uint8_t*)0x7fff001fefbd = t511;
    *(uint8_t*)0x7fff001fefbc = t512;
    *(uint8_t*)0x7fff001fefbb = t513;
    *(uint8_t*)0x7fff001fefba = t514;
    *(uint8_t*)0x7fff001fefb9 = t515;
    *(uint64_t*)0x7fff001fefb8 = v7501;

    // 0x140052245: cmp dword ptr [rsi], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0xb7bf78e6c6c518fb: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t516;
    *(uint8_t*)0xb7bf78e6c6c518fb = t516;

    // 0xb7bf78e6c6c518fd: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t517;
    *(uint8_t*)0xb7bf78e6c6c518fb = t517;

    // 0xb7bf78e6c6c518ff: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t518;
    *(uint8_t*)0xb7bf78e6c6c518fb = t518;

    // 0xb7bf78e6c6c51901: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t519;
    *(uint8_t*)0xb7bf78e6c6c518fb = t519;

    // 0xb7bf78e6c6c51903: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t520;
    *(uint8_t*)0xb7bf78e6c6c518fb = t520;

    // 0xb7bf78e6c6c51905: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t521;
    *(uint8_t*)0xb7bf78e6c6c518fb = t521;

    // 0xb7bf78e6c6c51907: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t522;
    *(uint8_t*)0xb7bf78e6c6c518fb = t522;

    // 0xb7bf78e6c6c51909: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t523;
    *(uint8_t*)0xb7bf78e6c6c518fb = t523;

    // 0xb7bf78e6c6c5190b: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t524;
    *(uint8_t*)0xb7bf78e6c6c518fb = t524;

    // 0xb7bf78e6c6c5190d: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t525;
    *(uint8_t*)0xb7bf78e6c6c518fb = t525;

    // 0xb7bf78e6c6c5190f: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t526;
    *(uint8_t*)0xb7bf78e6c6c518fb = t526;

    // 0xb7bf78e6c6c51911: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t527;
    *(uint8_t*)0xb7bf78e6c6c518fb = t527;

    // 0xb7bf78e6c6c51913: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t528;
    *(uint8_t*)0xb7bf78e6c6c518fb = t528;

    // 0xb7bf78e6c6c51915: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t529;
    *(uint8_t*)0xb7bf78e6c6c518fb = t529;

    // 0xb7bf78e6c6c51917: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t530;
    *(uint8_t*)0xb7bf78e6c6c518fb = t530;

    // 0xb7bf78e6c6c51919: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t531;
    *(uint8_t*)0xb7bf78e6c6c518fb = t531;

    // 0xb7bf78e6c6c5191b: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t532;
    *(uint8_t*)0xb7bf78e6c6c518fb = t532;

    // 0xb7bf78e6c6c5191d: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t533;
    *(uint8_t*)0xb7bf78e6c6c518fb = t533;

    // 0xb7bf78e6c6c5191f: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t534;
    *(uint8_t*)0xb7bf78e6c6c518fb = t534;

    // 0xb7bf78e6c6c51921: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t535;
    *(uint8_t*)0xb7bf78e6c6c518fb = t535;

    // 0xb7bf78e6c6c51923: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t536;
    *(uint8_t*)0xb7bf78e6c6c518fb = t536;

    // 0xb7bf78e6c6c51925: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t537;
    *(uint8_t*)0xb7bf78e6c6c518fb = t537;

    // 0xb7bf78e6c6c51927: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t538;
    *(uint8_t*)0xb7bf78e6c6c518fb = t538;

    // 0xb7bf78e6c6c51929: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t539;
    *(uint8_t*)0xb7bf78e6c6c518fb = t539;

    // 0xb7bf78e6c6c5192b: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t540;
    *(uint8_t*)0xb7bf78e6c6c518fb = t540;

    // 0xb7bf78e6c6c5192d: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t541;
    *(uint8_t*)0xb7bf78e6c6c518fb = t541;

    // 0xb7bf78e6c6c5192f: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t542;
    *(uint8_t*)0xb7bf78e6c6c518fb = t542;

    // 0xb7bf78e6c6c51931: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t543;
    *(uint8_t*)0xb7bf78e6c6c518fb = t543;

    // 0xb7bf78e6c6c51933: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t544;
    *(uint8_t*)0xb7bf78e6c6c518fb = t544;

    // 0xb7bf78e6c6c51935: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t545;
    *(uint8_t*)0xb7bf78e6c6c518fb = t545;

    // 0xb7bf78e6c6c51937: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t546;
    *(uint8_t*)0xb7bf78e6c6c518fb = t546;

    // 0xb7bf78e6c6c51939: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t547;
    *(uint8_t*)0xb7bf78e6c6c518fb = t547;

    // 0xb7bf78e6c6c5193b: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t548;
    *(uint8_t*)0xb7bf78e6c6c518fb = t548;

    // 0xb7bf78e6c6c5193d: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t549;
    *(uint8_t*)0xb7bf78e6c6c518fb = t549;

    // 0xb7bf78e6c6c5193f: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t550;
    *(uint8_t*)0xb7bf78e6c6c518fb = t550;

    // 0xb7bf78e6c6c51941: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t551;
    *(uint8_t*)0xb7bf78e6c6c518fb = t551;

    // 0xb7bf78e6c6c51943: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t552;
    *(uint8_t*)0xb7bf78e6c6c518fb = t552;

    // 0xb7bf78e6c6c51945: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t553;
    *(uint8_t*)0xb7bf78e6c6c518fb = t553;

    // 0xb7bf78e6c6c51947: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t554;
    *(uint8_t*)0xb7bf78e6c6c518fb = t554;

    // 0xb7bf78e6c6c51949: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t555;
    *(uint8_t*)0xb7bf78e6c6c518fb = t555;

    // 0xb7bf78e6c6c5194b: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t556;
    *(uint8_t*)0xb7bf78e6c6c518fb = t556;

    // 0xb7bf78e6c6c5194d: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t557;
    *(uint8_t*)0xb7bf78e6c6c518fb = t557;

    // 0xb7bf78e6c6c5194f: add byte ptr [rax], al
    *(uint8_t*)0xb7bf78e6c6c518fb = t558;
    *(uint8_t*)0xb7bf78e6c6c518fb = t558;
```
