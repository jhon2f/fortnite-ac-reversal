# Devirtualized pseudocode — chain bdll_1803c232e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c232e` |
| seed | `0x82d59ccc997478e7` |
| insns_emulated | `1043` |
| expected_insns | `951` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 922 |
| raw mem_writes | 1266 |
| stmts after lifting | 2188 |
| constant-only writes before fold | 1188 |
| constant-only writes after fold  | 1188 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 557 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x5941c563b1ff4800
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2805)
    t2 = (v2982 + v2963)
    t3 = (v3003 + v2963)
    t4 = (v3084 + v3065)
    t5 = (v3405 - v3146)
    t6 = (v3574 + v3187)
    t7 = (v3576 + v3556)
    t8 = (v3843 + v3187)
    t9 = (v3845 + v3815)
   t10 = (v2809 - v3989)
   t11 = (v3991 - v4007)
   t12 = (v4024 + v4016)
   t13 = (v4034 - v3187)
   t14 = (v4007 + v3989)
   t15 = (v4448 - v4450)
   t16 = (v3187 - v4490)
   t17 = -(v4560)
   t18 = (v4562 - v4450)
   t19 = (v4589 + v3452)
   t20 = (v4684 ^ v4680)
   t21 = (v4686 * v4680)
   t22 = (v4697 >> 0x3c)
   t23 = (v4706 >> 0x20)
   t24 = (v4708 >> (zext<64>(extract<7:0>(v4699)) & 0x3f))
   t25 = (v4715 ^ v4693)
   t26 = (v4731 ^ v4729)
   t27 = (v4733 * v4729)
   t28 = (v4744 >> 0x3c)
   t29 = (v4753 >> 0x20)
   t30 = (v4755 >> (zext<64>(extract<7:0>(v4746)) & 0x3f))
   t31 = (v4722 * v4680)
   t32 = (v4762 ^ v4740)
   t33 = (v4773 * v4729)
   t34 = (v4780 ^ v4769)
   t35 = (v4793 ^ v4791)
   t36 = (v4795 * v4791)
   t37 = (v4806 >> 0x3c)
   t38 = (v4815 >> 0x20)
   t39 = (v4817 >> (zext<64>(extract<7:0>(v4808)) & 0x3f))
   t40 = (v4831 ^ v4784)
   t41 = (v4824 ^ v4802)
   t42 = (v4840 * v4791)
   t43 = (v4847 ^ v4769)
   t44 = (v4858 ^ v4851)
   t45 = (v4860 | v4833)
   t46 = (v4876 ^ v4874)
   t47 = (v4878 * v4874)
   t48 = (v4889 >> 0x3c)
   t49 = (v4898 >> 0x20)
   t50 = (v4900 >> (zext<64>(extract<7:0>(v4891)) & 0x3f))
   t51 = (v4907 ^ v4885)
   t52 = (v4914 * v4874)
   t53 = (v4921 ^ v4769)
   t54 = (v4932 ^ v4925)
   t55 = (v4934 | v4867)
   t56 = concat(0x0, ((v4971 == 1) ? 0x1 : 0x0))
   t57 = (v4979 ^ v4977)
   t58 = (v4981 * v4977)
   t59 = (v4992 >> 0x3c)
   t60 = (v5001 >> 0x20)
   t61 = (v5003 >> (zext<64>(extract<7:0>(v4994)) & 0x3f))
   t62 = zext<?>(v5017)
   t63 = (v5010 ^ v4988)
   t64 = (v5036 * v4977)
   t65 = (v5043 ^ v4769)
   t66 = (v5073 - v5065)
   t67 = (v5083 + v5075)
   t68 = (v5085 * v5018)
   t69 = (v5093 + v5065)
   t70 = (v5316 - v5097)
   t71 = (v5511 - v5097)
   t72 = (v5513 - v5339)
   t73 = (v5529 + v5521)
   t74 = (v5739 + v5097)
   t75 = (v5749 - v5741)
   t76 = (v5942 - v5097)
   t77 = (v5944 - v5339)
   t78 = (v5976 + v5968)
   t79 = (v5741 + v3105)
   t80 = (v6002 + v5994)
   t81 = (v6039 - v6037)
   t82 = (v6065 - v6057)
   t83 = (v6041 - v6081)
   t84 = (v6077 + v6057)
   t85 = (v5504 - v6107)
   t86 = (v6117 + v6109)
   t87 = (v5935 - v6107)
   t88 = (v6160 + v6152)
   t89 = (v6215 * v6223)
   t90 = (v6205 - v6225)
   t91 = (v6248 + v6240)
   t92 = (v6240 - v6260)
   t93 = (v6283 + v6275)
   t94 = (v6316 + v6308)
   t95 = (v6351 + v6343)
   t96 = (v6402 * v6223)
   t97 = -(v6105)
   t98 = (v6410 - v6404)
   t99 = (v6432 - v6105)
  t100 = (v6451 - v6404)
  t101 = (v6404 + v6426)
  t102 = (v6459 - v6426)
  t103 = (v6400 - v6467)
  t104 = (v6105 + v6467)
  t105 = (v6588 + v6586)
  t106 = (v6606 + v6586)
  t107 = (v6614 - v6624)
  t108 = (v6630 - v6624)
  t109 = (v6590 - v6638)
  t110 = (v6688 * v6223)
  t111 = (v6646 - v6692)
  t112 = (v6680 - v6692)
  t113 = (v6654 - v6692)
  t114 = (v6638 + v6672)
  t115 = (v6720 + v6692)
  t116 = (v6704 - v6736)
  t117 = (v6712 - v6736)
  t118 = (v6728 + v6736)
  t119 = (v3556 + v6432)
  t120 = (v6852 + v3044)
  t121 = (v6862 - v6848)
  t122 = (v6824 - v6870)
  t123 = (v6894 * v6690)
  t124 = (v6878 - v6896)
  t125 = (v6908 + v6900)
  t126 = (v6886 - v6896)
  t127 = (v6965 - v6896)
  t128 = (v6955 - v6999)
  t129 = (v6973 - v6999)
  t130 = (v6989 + v6999)
  t131 = (v7033 + v7049)
  t132 = (v7084 + v3146)
  t133 = (v6811 | v7094)
  t134 = (v7103 | v6997)
  t135 = (v7112 * v7086)
  t136 = (v6939 - v7119)
  t137 = (v7123 + v7131)
  t138 = (v7119 + v6947)
  t139 = (v7174 - v4541)
  t140 = (v7184 * v7094)
  t141 = (v7190 - v7186)
  t142 = (v7204 - v7186)
  t143 = (v7186 + v7200)
  t144 = (v7206 - v7200)
  t145 = (v7230 + v4490)
  t146 = (v7176 - v7214)
  t147 = (v7232 + v7214)
  t148 = (v7299 + v7301)
  t149 = (v7303 + v7311)
  t150 = (v7096 * v7313)
  t151 = (v7323 - v7331)
  t152 = (v7343 + v7335)
  t153 = (v7313 - v7331)
  t154 = (v6578 - v7331)
  t155 = (v7331 + v6672)
  t156 = (v7357 - v7353)
  t157 = (v7365 - v7353)
  t158 = (v7373 + v7353)
  t159 = (v7585 + v3105)
  t160 = (v7605 + v7603)
  t161 = (v7642 + v6225)
  t162 = (v7650 + v6260)
  t163 = (v7690 + v7682)
  t164 = (v7692 + v6016)
  t165 = (v7856 * v7854)
  t166 = (v7862 >> 0x20)
  t167 = (v7871 >> 0x3c)
  t168 = (v7864 >> (zext<64>(extract<7:0>(v7873)) & 0x3f))
  t169 = (v7880 ^ v7858)
  t170 = (v7887 * v7854)
  t171 = (v7894 ^ v7852)
  t172 = (v7905 * v7898)
  t173 = (v7911 ^ v7907)
  t174 = (v7898 * v7928)
  t175 = (v7934 ^ v7930)
  t176 = (v7953 * v7850)
  t177 = extract<127:64>((zext<?>(v7953) * zext<?>(v7850)))
  t178 = extract<63:0>(bvudiv(concat(v7956, v7955), zext<?>(v7742)))
  t179 = extract<63:0>(bvurem(concat(v7956, v7955), zext<?>(v7742)))
  t180 = extract<63:56>(v2059)
  t181 = extract<55:48>(v2059)
  t182 = extract<47:40>(v2059)
  t183 = extract<39:32>(v2059)
  t184 = extract<31:24>(v2059)
  t185 = extract<23:16>(v2059)
  t186 = extract<15:8>(v2059)
  t187 = extract<63:56>(v2050)
  t188 = extract<55:48>(v2050)
  t189 = extract<47:40>(v2050)
  t190 = extract<39:32>(v2050)
  t191 = extract<31:24>(v2050)
  t192 = extract<23:16>(v2050)
  t193 = extract<15:8>(v2050)
  t194 = extract<63:56>(v2056)
  t195 = extract<55:48>(v2056)
  t196 = extract<47:40>(v2056)
  t197 = extract<39:32>(v2056)
  t198 = extract<31:24>(v2056)
  t199 = extract<23:16>(v2056)
  t200 = extract<15:8>(v2056)
  t201 = extract<63:56>(v2048)
  t202 = extract<55:48>(v2048)
  t203 = extract<47:40>(v2048)
  t204 = extract<39:32>(v2048)
  t205 = extract<31:24>(v2048)
  t206 = extract<23:16>(v2048)
  t207 = extract<15:8>(v2048)
  t208 = extract<63:56>(v2049)
  t209 = extract<55:48>(v2049)
  t210 = extract<47:40>(v2049)
  t211 = extract<39:32>(v2049)
  t212 = extract<31:24>(v2049)
  t213 = extract<23:16>(v2049)
  t214 = extract<15:8>(v2049)
  t215 = extract<63:56>(v2055)
  t216 = extract<55:48>(v2055)
  t217 = extract<47:40>(v2055)
  t218 = extract<39:32>(v2055)
  t219 = extract<31:24>(v2055)
  t220 = extract<23:16>(v2055)
  t221 = extract<15:8>(v2055)
  t222 = extract<63:56>(v2054)
  t223 = extract<55:48>(v2054)
  t224 = extract<47:40>(v2054)
  t225 = extract<39:32>(v2054)
  t226 = extract<31:24>(v2054)
  t227 = extract<23:16>(v2054)
  t228 = extract<15:8>(v2054)
  t229 = extract<63:56>(v2051)
  t230 = extract<55:48>(v2051)
  t231 = extract<47:40>(v2051)
  t232 = extract<39:32>(v2051)
  t233 = extract<31:24>(v2051)
  t234 = extract<23:16>(v2051)
  t235 = extract<15:8>(v2051)
  t236 = extract<63:56>(v2247)
  t237 = extract<55:48>(v2247)
  t238 = extract<47:40>(v2247)
  t239 = extract<39:32>(v2247)
  t240 = extract<31:24>(v2247)
  t241 = extract<23:16>(v2247)
  t242 = extract<15:8>(v2247)
  t243 = extract<63:56>(v2058)
  t244 = extract<55:48>(v2058)
  t245 = extract<47:40>(v2058)
  t246 = extract<39:32>(v2058)
  t247 = extract<31:24>(v2058)
  t248 = extract<23:16>(v2058)
  t249 = extract<15:8>(v2058)
  t250 = extract<63:56>(v2053)
  t251 = extract<55:48>(v2053)
  t252 = extract<47:40>(v2053)
  t253 = extract<39:32>(v2053)
  t254 = extract<31:24>(v2053)
  t255 = extract<23:16>(v2053)
  t256 = extract<15:8>(v2053)
  t257 = extract<63:56>(v2057)
  t258 = extract<55:48>(v2057)
  t259 = extract<47:40>(v2057)
  t260 = extract<39:32>(v2057)
  t261 = extract<31:24>(v2057)
  t262 = extract<23:16>(v2057)
  t263 = extract<15:8>(v2057)
  t264 = extract<63:56>(v2805)
  t265 = extract<55:48>(v2805)
  t266 = extract<47:40>(v2805)
  t267 = extract<39:32>(v2805)
  t268 = extract<31:24>(v2805)
  t269 = extract<23:16>(v2805)
  t270 = extract<15:8>(v2805)
  t271 = extract<63:56>(v2984)
  t272 = extract<55:48>(v2984)
  t273 = extract<47:40>(v2984)
  t274 = extract<39:32>(v2984)
  t275 = extract<31:24>(v2984)
  t276 = extract<23:16>(v2984)
  t277 = extract<15:8>(v2984)
  t278 = extract<63:56>(v3005)
  t279 = extract<55:48>(v3005)
  t280 = extract<47:40>(v3005)
  t281 = extract<39:32>(v3005)
  t282 = extract<31:24>(v3005)
  t283 = extract<23:16>(v3005)
  t284 = extract<15:8>(v3005)
  t285 = extract<63:56>(v3086)
  t286 = extract<55:48>(v3086)
  t287 = extract<47:40>(v3086)
  t288 = extract<39:32>(v3086)
  t289 = extract<31:24>(v3086)
  t290 = extract<23:16>(v3086)
  t291 = extract<15:8>(v3086)
  t292 = extract<63:56>(v3118)
  t293 = extract<55:48>(v3118)
  t294 = extract<47:40>(v3118)
  t295 = extract<39:32>(v3118)
  t296 = extract<31:24>(v3118)
  t297 = extract<23:16>(v3118)
  t298 = extract<15:8>(v3118)
  t299 = extract<63:56>(v3131)
  t300 = extract<55:48>(v3131)
  t301 = extract<47:40>(v3131)
  t302 = extract<39:32>(v3131)
  t303 = extract<31:24>(v3131)
  t304 = extract<23:16>(v3131)
  t305 = extract<15:8>(v3131)
  t306 = extract<63:56>(v3148)
  t307 = extract<55:48>(v3148)
  t308 = extract<47:40>(v3148)
  t309 = extract<39:32>(v3148)
  t310 = extract<31:24>(v3148)
  t311 = extract<23:16>(v3148)
  t312 = extract<15:8>(v3148)
  t313 = extract<63:56>(v3161)
  t314 = extract<55:48>(v3161)
  t315 = extract<47:40>(v3161)
  t316 = extract<39:32>(v3161)
  t317 = extract<31:24>(v3161)
  t318 = extract<23:16>(v3161)
  t319 = extract<15:8>(v3161)
  t320 = extract<63:56>(v3202)
  t321 = extract<55:48>(v3202)
  t322 = extract<47:40>(v3202)
  t323 = extract<39:32>(v3202)
  t324 = extract<31:24>(v3202)
  t325 = extract<23:16>(v3202)
  t326 = extract<15:8>(v3202)
  t327 = extract<63:56>(v3146)
  t328 = extract<55:48>(v3146)
  t329 = extract<47:40>(v3146)
  t330 = extract<39:32>(v3146)
  t331 = extract<31:24>(v3146)
  t332 = extract<23:16>(v3146)
  t333 = extract<15:8>(v3146)
  t334 = extract<63:56>(v3584)
  t335 = extract<55:48>(v3584)
  t336 = extract<47:40>(v3584)
  t337 = extract<39:32>(v3584)
  t338 = extract<31:24>(v3584)
  t339 = extract<23:16>(v3584)
  t340 = extract<15:8>(v3584)
  t341 = extract<63:56>(v3853)
  t342 = extract<55:48>(v3853)
  t343 = extract<47:40>(v3853)
  t344 = extract<39:32>(v3853)
  t345 = extract<31:24>(v3853)
  t346 = extract<23:16>(v3853)
  t347 = extract<15:8>(v3853)
  t348 = extract<63:56>(v3187)
  t349 = extract<55:48>(v3187)
  t350 = extract<47:40>(v3187)
  t351 = extract<39:32>(v3187)
  t352 = extract<31:24>(v3187)
  t353 = extract<23:16>(v3187)
  t354 = extract<15:8>(v3187)
  t355 = extract<63:56>(v4081)
  t356 = extract<55:48>(v4081)
  t357 = extract<47:40>(v4081)
  t358 = extract<39:32>(v4081)
  t359 = extract<31:24>(v4081)
  t360 = extract<23:16>(v4081)
  t361 = extract<15:8>(v4081)
  t362 = extract<63:56>(v4287)
  t363 = extract<55:48>(v4287)
  t364 = extract<47:40>(v4287)
  t365 = extract<39:32>(v4287)
  t366 = extract<31:24>(v4287)
  t367 = extract<23:16>(v4287)
  t368 = extract<15:8>(v4287)
  t369 = extract<63:56>(v4452)
  t370 = extract<55:48>(v4452)
  t371 = extract<47:40>(v4452)
  t372 = extract<39:32>(v4452)
  t373 = extract<31:24>(v4452)
  t374 = extract<23:16>(v4452)
  t375 = extract<15:8>(v4452)
  t376 = extract<63:56>(v4490)
  t377 = extract<55:48>(v4490)
  t378 = extract<47:40>(v4490)
  t379 = extract<39:32>(v4490)
  t380 = extract<31:24>(v4490)
  t381 = extract<23:16>(v4490)
  t382 = extract<15:8>(v4490)
  t383 = extract<63:56>(v4513)
  t384 = extract<55:48>(v4513)
  t385 = extract<47:40>(v4513)
  t386 = extract<39:32>(v4513)
  t387 = extract<31:24>(v4513)
  t388 = extract<23:16>(v4513)
  t389 = extract<15:8>(v4513)
  t390 = extract<63:56>(v4541)
  t391 = extract<55:48>(v4541)
  t392 = extract<47:40>(v4541)
  t393 = extract<39:32>(v4541)
  t394 = extract<31:24>(v4541)
  t395 = extract<23:16>(v4541)
  t396 = extract<15:8>(v4541)
  t397 = extract<63:56>(v4562)
  t398 = extract<55:48>(v4562)
  t399 = extract<47:40>(v4562)
  t400 = extract<39:32>(v4562)
  t401 = extract<31:24>(v4562)
  t402 = extract<23:16>(v4562)
  t403 = extract<15:8>(v4562)
  t404 = extract<63:56>(v4633)
  t405 = extract<55:48>(v4633)
  t406 = extract<47:40>(v4633)
  t407 = extract<39:32>(v4633)
  t408 = extract<31:24>(v4633)
  t409 = extract<23:16>(v4633)
  t410 = extract<15:8>(v4633)
  t411 = (extract<31:0>(v4975) & 0x1)
  t412 = extract<63:56>(v5018)
  t413 = extract<55:48>(v5018)
  t414 = extract<47:40>(v5018)
  t415 = extract<39:32>(v5018)
  t416 = extract<31:24>(v5017)
  t417 = extract<23:16>(v5017)
  t418 = extract<15:8>(v5017)
  t419 = extract<63:56>(v5047)
  t420 = extract<55:48>(v5047)
  t421 = extract<47:40>(v5047)
  t422 = extract<39:32>(v5047)
  t423 = extract<31:24>(v5047)
  t424 = extract<23:16>(v5047)
  t425 = extract<15:8>(v5047)
  t426 = extract<63:56>(v6016)
  t427 = extract<55:48>(v6016)
  t428 = extract<47:40>(v6016)
  t429 = extract<39:32>(v6016)
  t430 = extract<31:24>(v6016)
  t431 = extract<23:16>(v6016)
  t432 = extract<15:8>(v6016)
  t433 = extract<63:56>(v6225)
  t434 = extract<55:48>(v6225)
  t435 = extract<47:40>(v6225)
  t436 = extract<39:32>(v6225)
  t437 = extract<31:24>(v6225)
  t438 = extract<23:16>(v6225)
  t439 = extract<15:8>(v6225)
  t440 = extract<63:56>(v6260)
  t441 = extract<55:48>(v6260)
  t442 = extract<47:40>(v6260)
  t443 = extract<39:32>(v6260)
  t444 = extract<31:24>(v6260)
  t445 = extract<23:16>(v6260)
  t446 = extract<15:8>(v6260)
  t447 = extract<63:56>((v3556 + v6432))
  t448 = extract<55:48>((v3556 + v6432))
  t449 = extract<47:40>((v3556 + v6432))
  t450 = extract<39:32>((v3556 + v6432))
  t451 = extract<31:24>((v3556 + v6432))
  t452 = extract<23:16>((v3556 + v6432))
  t453 = extract<15:8>((v3556 + v6432))
  t454 = extract<63:56>(v6024)
  t455 = extract<55:48>(v6024)
  t456 = extract<47:40>(v6024)
  t457 = extract<39:32>(v6024)
  t458 = extract<31:24>(v6024)
  t459 = extract<23:16>(v6024)
  t460 = extract<15:8>(v6024)
  t461 = extract<63:56>(v6525)
  t462 = extract<55:48>(v6525)
  t463 = extract<47:40>(v6525)
  t464 = extract<39:32>(v6525)
  t465 = extract<31:24>(v6525)
  t466 = extract<23:16>(v6525)
  t467 = extract<15:8>(v6525)
  t468 = extract<63:56>(v6788)
  t469 = extract<55:48>(v6788)
  t470 = extract<47:40>(v6788)
  t471 = extract<39:32>(v6788)
  t472 = extract<31:24>(v6788)
  t473 = extract<23:16>(v6788)
  t474 = extract<15:8>(v6788)
  t475 = extract<63:56>(v7063)
  t476 = extract<55:48>(v7063)
  t477 = extract<47:40>(v7063)
  t478 = extract<39:32>(v7063)
  t479 = extract<31:24>(v7063)
  t480 = extract<23:16>(v7063)
  t481 = extract<15:8>(v7063)
  t482 = extract<63:56>(v7153)
  t483 = extract<55:48>(v7153)
  t484 = extract<47:40>(v7153)
  t485 = extract<39:32>(v7153)
  t486 = extract<31:24>(v7153)
  t487 = extract<23:16>(v7153)
  t488 = extract<15:8>(v7153)
  t489 = extract<63:56>(v7280)
  t490 = extract<55:48>(v7280)
  t491 = extract<47:40>(v7280)
  t492 = extract<39:32>(v7280)
  t493 = extract<31:24>(v7280)
  t494 = extract<23:16>(v7280)
  t495 = extract<15:8>(v7280)
  t496 = extract<63:56>(v7429)
  t497 = extract<55:48>(v7429)
  t498 = extract<47:40>(v7429)
  t499 = extract<39:32>(v7429)
  t500 = extract<31:24>(v7429)
  t501 = extract<23:16>(v7429)
  t502 = extract<15:8>(v7429)
  t503 = extract<63:56>(v7523)
  t504 = extract<55:48>(v7523)
  t505 = extract<47:40>(v7523)
  t506 = extract<39:32>(v7523)
  t507 = extract<31:24>(v7523)
  t508 = extract<23:16>(v7523)
  t509 = extract<15:8>(v7523)
  t510 = extract<63:56>(v7615)
  t511 = extract<55:48>(v7615)
  t512 = extract<47:40>(v7615)
  t513 = extract<39:32>(v7615)
  t514 = extract<31:24>(v7615)
  t515 = extract<23:16>(v7615)
  t516 = extract<15:8>(v7615)
  t517 = extract<63:56>(v7778)
  t518 = extract<55:48>(v7778)
  t519 = extract<47:40>(v7778)
  t520 = extract<39:32>(v7778)
  t521 = extract<31:24>(v7778)
  t522 = extract<23:16>(v7778)
  t523 = extract<15:8>(v7778)
  t524 = extract<63:56>(v7736)
  t525 = extract<55:48>(v7736)
  t526 = extract<47:40>(v7736)
  t527 = extract<39:32>(v7736)
  t528 = extract<31:24>(v7736)
  t529 = extract<23:16>(v7736)
  t530 = extract<15:8>(v7736)
  t531 = extract<63:56>(v7770)
  t532 = extract<55:48>(v7770)
  t533 = extract<47:40>(v7770)
  t534 = extract<39:32>(v7770)
  t535 = extract<31:24>(v7770)
  t536 = extract<23:16>(v7770)
  t537 = extract<15:8>(v7770)
  t538 = (v7764 & v7913)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808be8d8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1808fe23c: mov rbp, rsp
    rbp = v2770;

    // 0x1808fe246: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1808fe252: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x1808fe25a: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1808fe269: mov rax, r15
    rax = v2809;

    // 0x1808fe26c: sub rax, rsi
    rax = t1;

    // 0x1808fe2bd: or r9, r13
    r9 = v2849;

    // 0x1808fe2df: mov rdx, r8
    rdx = v2933;

    // 0x1808fe2ec: mov r11, qword ptr [r12 + 0x78]
    r11 = v2048;

    // 0x1808fe2f1: add r11, rdx
    r11 = t2;

    // 0x1808fe2fb: mov r11, qword ptr [r12 + 0x138]
    r11 = v2053;

    // 0x1808fe303: add r11, rdx
    r11 = t3;

    // 0x1808fe33f: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x1808fe347: add r8, rdx
    r8 = t4;

    // 0x1808fe351: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1808fe35c: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1808fe365: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1808fe36e: mov r14, qword ptr [r12 + 0x50]
    r14 = v2234;

    // 0x1808fe373: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x1808fe37b: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1808fe387: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1808fe39f: mov r10, qword ptr [r12 + 0x120]
    r10 = v2058;

    // 0x1808fe3a7: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1808fe3b3: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1808fe3d1: mov r11, rcx
    r11 = v3215;

    // 0x1808fe3ee: or rdx, r11
    rdx = v3230;

    // 0x1808fe3f1: mov rsi, rcx
    rsi = v3215;

    // 0x1808fe412: or rax, rdx
    rax = v3330;

    // 0x1808fe432: mov rdx, r15
    rdx = v2809;

    // 0x1808fe440: mov rax, r15
    rax = v2809;

    // 0x1808fe44a: sub rax, r8
    rax = t5;

    // 0x1808fe48a: mov rsi, r15
    rsi = v2809;

    // 0x1808fe490: mov rax, rsi
    rax = v3493;

    // 0x1808fe4ad: mov r8, r14
    r8 = v3144;

    // 0x1808fe4b4: add rdx, r11
    rdx = v3521;

    // 0x1808fe4d5: add rax, r10
    rax = t6;

    // 0x1808fe4d8: add rax, r11
    rax = t7;

    // 0x1808fe53a: imul r11, rcx
    r11 = v3675;

    // 0x1808fe55e: mov rcx, qword ptr [rbp - 8]
    rcx = v2868;

    // 0x1808fe562: imul rbx, rcx
    rbx = v3714;

    // 0x1808fe59b: add r11, r12
    r11 = v3793;

    // 0x1808fe5c9: add rbx, r10
    rbx = t8;

    // 0x1808fe5cc: add rbx, rax
    rbx = t9;

    // 0x1808fe5fa: imul rax, rsi
    rax = v3891;

    // 0x1808fe611: mov r12, rdi
    r12 = v2807;

    // 0x1808fe614: mov rax, r15
    rax = v2809;

    // 0x1808fe617: mov r13, qword ptr [rbp - 0x60]
    r13 = v2792;

    // 0x1808fe635: add r14, rsi
    r14 = v3973;

    // 0x1808fe638: mov r13, qword ptr [rbp - 0x10]
    r13 = v3202;

    // 0x1808fe63c: sub r15, r13
    r15 = t10;

    // 0x1808fe63f: mov rdi, r9
    rdi = v2911;

    // 0x1808fe653: mov r8, r12
    r8 = v3937;

    // 0x1808fe656: sub r15, rsi
    r15 = t11;

    // 0x1808fe663: add rax, r15
    rax = t12;

    // 0x1808fe666: mov r12, rdx
    r12 = v3824;

    // 0x1808fe669: sub r12, r10
    r12 = t13;

    // 0x1808fe673: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3189;

    // 0x1808fe677: add r12, rcx
    r12 = v4036;

    // 0x1808fe682: add rsi, r13
    rsi = t14;

    // 0x1808fe685: add rsi, rax
    rsi = v4073;

    // 0x1808fe696: mov rax, rcx
    rax = v4055;

    // 0x1808fe699: mov r15, rcx
    r15 = v4055;

    // 0x1808fe69c: xor rax, r13
    rax = v4100;

    // 0x1808fe6a3: mov rcx, rax
    rcx = v4113;

    // 0x1808fe6aa: mov r9, rax
    r9 = v4113;

    // 0x1808fe6c1: mov rdx, r15
    rdx = v4104;

    // 0x1808fe6c4: xor rdx, rsi
    rdx = v4149;

    // 0x1808fe6cb: mov rcx, rdx
    rcx = v4160;

    // 0x1808fe6d2: mov rax, rdx
    rax = v4160;

    // 0x1808fe6f4: mov rsi, r15
    rsi = v4104;

    // 0x1808fe6f7: xor rsi, rdx
    rsi = v4211;

    // 0x1808fe6fe: mov rcx, rsi
    rcx = v4222;

    // 0x1808fe705: mov r13, rsi
    r13 = v4222;

    // 0x1808fe70c: shr r13, cl
    r13 = v4237;

    // 0x1808fe733: add r12, qword ptr [rbp - 0x90]
    r12 = v3853;

    // 0x1808fe74e: mov rdx, r15
    rdx = v4104;

    // 0x1808fe751: xor rdx, rax
    rdx = v4311;

    // 0x1808fe758: mov rcx, rdx
    rcx = v4322;

    // 0x1808fe75f: mov rsi, rdx
    rsi = v4322;

    // 0x1808fe7c2: mov rdx, rax
    rdx = v4426;

    // 0x1808fe7c5: mov r12, qword ptr [rbp - 0x20]
    r12 = v3643;

    // 0x1808fe7cf: mov r11, r8
    r11 = v4014;

    // 0x1808fe7d2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3161;

    // 0x1808fe7d6: mov r8, qword ptr [rbp - 0x28]
    r8 = v3118;

    // 0x1808fe7da: sub rcx, r8
    rcx = t15;

    // 0x1808fe7e1: mov rsi, rdx
    rsi = v4433;

    // 0x1808fe7e4: mov r14, rdx
    r14 = v4433;

    // 0x1808fe7ef: lea rcx, [r8 + rsi]
    rcx = v4450;

    // 0x1808fe7fa: sub r10, rcx
    r10 = t16;

    // 0x1808fe800: imul r10, rax
    r10 = v4503;

    // 0x1808fe804: mov rbx, rax
    rbx = v4511;

    // 0x1808fe815: add rsi, r10
    rsi = v4513;

    // 0x1808fe81f: mov rax, rsi
    rax = v4541;

    // 0x1808fe822: neg rax
    rax = t17;

    // 0x1808fe82c: sub rax, r8
    rax = t18;

    // 0x1808fe82f: mov rsi, rax
    rsi = v4581;

    // 0x1808fe83c: mov rdx, r15
    rdx = v4104;

    // 0x1808fe83f: xor rdx, rax
    rdx = v4591;

    // 0x1808fe846: mov rcx, rdx
    rcx = v4602;

    // 0x1808fe84d: mov r8, rdx
    r8 = v4602;

    // 0x1808fe857: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3202;

    // 0x1808fe85b: add rsi, qword ptr [rdi + rcx]
    rsi = t19;

    // 0x1808fe887: mov r13, qword ptr [rbp - 0x18]
    r13 = v3148;

    // 0x1808fe88b: mov rdx, r13
    rdx = v4682;

    // 0x1808fe88e: xor rdx, rax
    rdx = t20;

    // 0x1808fe891: imul rdx, rax
    rdx = t21;

    // 0x1808fe895: mov rcx, rdx
    rcx = v4693;

    // 0x1808fe898: shr rcx, 0x3c
    rcx = t22;

    // 0x1808fe89c: mov r8, rdx
    r8 = v4693;

    // 0x1808fe89f: shr r8, 0x20
    r8 = t23;

    // 0x1808fe8a3: shr r8, cl
    r8 = t24;

    // 0x1808fe8a6: xor r8, rdx
    r8 = t25;

    // 0x1808fe8b3: mov rdi, r13
    rdi = v4682;

    // 0x1808fe8b6: xor rdi, rdx
    rdi = t26;

    // 0x1808fe8b9: imul rdi, rdx
    rdi = t27;

    // 0x1808fe8bd: mov rcx, rdi
    rcx = v4740;

    // 0x1808fe8c0: shr rcx, 0x3c
    rcx = t28;

    // 0x1808fe8c4: mov r9, rdi
    r9 = v4740;

    // 0x1808fe8c7: shr r9, 0x20
    r9 = t29;

    // 0x1808fe8cb: shr r9, cl
    r9 = t30;

    // 0x1808fe8ce: imul r8, rax
    r8 = t31;

    // 0x1808fe8d2: xor r9, rdi
    r9 = t32;

    // 0x1808fe8d5: imul r9, rdx
    r9 = t33;

    // 0x1808fe8d9: xor r9, r8
    r9 = t34;

    // 0x1808fe8e6: mov rdx, r13
    rdx = v4682;

    // 0x1808fe8e9: xor rdx, rax
    rdx = t35;

    // 0x1808fe8ec: imul rdx, rax
    rdx = t36;

    // 0x1808fe8f0: mov rcx, rdx
    rcx = v4802;

    // 0x1808fe8f3: shr rcx, 0x3c
    rcx = t37;

    // 0x1808fe8f7: mov rdi, rdx
    rdi = v4802;

    // 0x1808fe8fa: shr rdi, 0x20
    rdi = t38;

    // 0x1808fe8fe: shr rdi, cl
    rdi = t39;

    // 0x1808fe90b: xor rcx, r9
    rcx = t40;

    // 0x1808fe90e: xor rdi, rdx
    rdi = t41;

    // 0x1808fe911: imul rdi, rax
    rdi = t42;

    // 0x1808fe915: xor rdi, r8
    rdi = t43;

    // 0x1808fe922: xor r10, rdi
    r10 = t44;

    // 0x1808fe925: or r10, rcx
    r10 = t45;

    // 0x1808fe932: mov rdx, r13
    rdx = v4682;

    // 0x1808fe935: xor rdx, rax
    rdx = t46;

    // 0x1808fe938: imul rdx, rax
    rdx = t47;

    // 0x1808fe93c: mov rcx, rdx
    rcx = v4885;

    // 0x1808fe93f: shr rcx, 0x3c
    rcx = t48;

    // 0x1808fe943: mov rdi, rdx
    rdi = v4885;

    // 0x1808fe946: shr rdi, 0x20
    rdi = t49;

    // 0x1808fe94a: shr rdi, cl
    rdi = t50;

    // 0x1808fe94d: xor rdi, rdx
    rdi = t51;

    // 0x1808fe950: imul rdi, rax
    rdi = t52;

    // 0x1808fe954: xor rdi, r8
    rdi = t53;

    // 0x1808fe961: xor rax, rdi
    rax = t54;

    // 0x1808fe972: sub r9, rsi
    r9 = v4945;

    // 0x1808fe975: imul r9, rbx
    r9 = v4947;

    // 0x1808fe97b: or rax, r10
    rax = t55;

    // 0x1808fe97e: sete cl
    rcx = t56;

    // 0x1808fe981: mov r10, rcx
    r10 = v4973;

    // 0x1808fe98e: mov rdx, r13
    rdx = v4682;

    // 0x1808fe991: xor rdx, rax
    rdx = t57;

    // 0x1808fe994: imul rdx, rax
    rdx = t58;

    // 0x1808fe998: mov rcx, rdx
    rcx = v4988;

    // 0x1808fe99b: shr rcx, 0x3c
    rcx = t59;

    // 0x1808fe99f: mov rdi, rdx
    rdi = v4988;

    // 0x1808fe9a2: shr rdi, 0x20
    rdi = t60;

    // 0x1808fe9a6: shr rdi, cl
    rdi = t61;

    // 0x1808fe9a9: and r10d, r12d
    r10 = t62;

    // 0x1808fe9b0: xor rdi, rdx
    rdi = t63;

    // 0x1808fe9b3: imul rdi, rax
    rdi = t64;

    // 0x1808fe9b7: xor rdi, r8
    rdi = t65;

    // 0x1808fe9be: add r9, rsi
    r9 = v4955;

    // 0x1808fe9c1: mov rax, rdi
    rax = v5047;

    // 0x1808fe9c4: sub rax, r9
    rax = t66;

    // 0x1808fe9d1: add r13, rax
    r13 = t67;

    // 0x1808fe9d4: imul r13, r10
    r13 = t68;

    // 0x1808fe9d8: add r13, r9
    r13 = t69;

    // 0x1808fe9e5: mov r14, qword ptr [rbp - 0x30]
    r14 = v3215;

    // 0x1808fe9e9: mov rsi, r14
    rsi = v5107;

    // 0x1808fe9ec: xor rsi, rax
    rsi = v5105;

    // 0x1808fe9f3: mov rcx, rsi
    rcx = v5118;

    // 0x1808fe9fa: mov r8, rsi
    r8 = v5118;

    // 0x1808fea11: mov r9, r14
    r9 = v5107;

    // 0x1808fea14: xor r9, rdi
    r9 = v5154;

    // 0x1808fea1b: mov rcx, r9
    rcx = v5165;

    // 0x1808fea22: mov rsi, r9
    rsi = v5165;

    // 0x1808fea44: mov rdi, r14
    rdi = v5107;

    // 0x1808fea47: xor rdi, rax
    rdi = v5216;

    // 0x1808fea4e: mov rcx, rdi
    rcx = v5227;

    // 0x1808fea55: mov r9, rdi
    r9 = v5227;

    // 0x1808fea86: mov r12, r11
    r12 = v4446;

    // 0x1808fea8d: mov r9, qword ptr [rbp - 8]
    r9 = v2868;

    // 0x1808fea9e: sub rsi, r13
    rsi = t70;

    // 0x1808feaa8: imul rsi, rdx
    rsi = v5318;

    // 0x1808feabf: mov r9, r14
    r9 = v5107;

    // 0x1808feac2: xor r9, rdi
    r9 = v5359;

    // 0x1808feac9: mov rcx, r9
    rcx = v5370;

    // 0x1808fead0: mov r10, r9
    r10 = v5370;

    // 0x1808feafe: mov rdx, rcx
    rdx = v5433;

    // 0x1808feb0f: mov r9, r14
    r9 = v5107;

    // 0x1808feb12: xor r9, rax
    r9 = v5453;

    // 0x1808feb19: mov rcx, r9
    rcx = v5464;

    // 0x1808feb20: mov rdi, r9
    rdi = v5464;

    // 0x1808feb34: mov rax, rdi
    rax = v5504;

    // 0x1808feb37: sub rax, r13
    rax = t71;

    // 0x1808feb3a: sub rax, rsi
    rax = t72;

    // 0x1808feb47: add r8, rax
    r8 = t73;

    // 0x1808feb54: mov r11, r15
    r11 = v4104;

    // 0x1808feb57: xor r11, rax
    r11 = v5539;

    // 0x1808feb5e: mov rcx, r11
    rcx = v5550;

    // 0x1808feb65: mov r10, r11
    r10 = v5550;

    // 0x1808feb79: mov r14, r15
    r14 = v4104;

    // 0x1808feb7c: xor r14, rbx
    r14 = v5579;

    // 0x1808feb83: mov rcx, r14
    rcx = v5590;

    // 0x1808feb8a: mov r9, r14
    r9 = v5590;

    // 0x1808feb91: shr r9, cl
    r9 = v5605;

    // 0x1808febbc: mov r11, r15
    r11 = v4104;

    // 0x1808febbf: xor r11, r10
    r11 = v5657;

    // 0x1808febc6: mov rcx, r11
    rcx = v5668;

    // 0x1808febcd: mov rbx, r11
    rbx = v5668;

    // 0x1808febf2: mov r14, qword ptr [rbp - 0x40]
    r14 = v2849;

    // 0x1808febfc: lea r10, [rsi + r8]
    r10 = v5339;

    // 0x1808fec00: add r10, r13
    r10 = t74;

    // 0x1808fec0d: sub rbx, r10
    rbx = t75;

    // 0x1808fec2f: mov r14, r15
    r14 = v4104;

    // 0x1808fec32: mov r12, r15
    r12 = v4104;

    // 0x1808fec35: xor r14, r11
    r14 = v5792;

    // 0x1808fec3c: mov rcx, r14
    rcx = v5805;

    // 0x1808fec43: mov r15, r14
    r15 = v5805;

    // 0x1808fec71: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4081;

    // 0x1808fec8d: xor r12, r15
    r12 = v5886;

    // 0x1808fec94: mov rcx, r12
    rcx = v5895;

    // 0x1808fec9b: mov rax, r12
    rax = v5895;

    // 0x1808fecaf: mov rcx, rax
    rcx = v5935;

    // 0x1808fecb2: sub rcx, r13
    rcx = t76;

    // 0x1808fecb5: sub rcx, rsi
    rcx = t77;

    // 0x1808fecb8: sub rcx, r8
    rcx = v5952;

    // 0x1808fecbb: sub rcx, rbx
    rcx = v5960;

    // 0x1808fecc8: add rdx, rcx
    rdx = t78;

    // 0x1808feccb: add r10, qword ptr [rbp - 0xa0]
    r10 = t79;

    // 0x1808fecd2: add r10, rbx
    r10 = v5986;

    // 0x1808fecdf: add rcx, r10
    rcx = t80;

    // 0x1808fece6: add rcx, rdx
    rcx = v6004;

    // 0x1808fece9: mov r10, rcx
    r10 = v6016;

    // 0x1808fecf3: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3174;

    // 0x1808fecf7: mov r8, qword ptr [rbp - 0x48]
    r8 = v3131;

    // 0x1808fecfb: sub r8, rdx
    r8 = t81;

    // 0x1808fecfe: mov r9, qword ptr [rbp - 0x68]
    r9 = v4433;

    // 0x1808fed02: mov rcx, r9
    rcx = v6049;

    // 0x1808fed09: add rdx, rcx
    rdx = v6037;

    // 0x1808fed0c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3148;

    // 0x1808fed10: sub rsi, rdx
    rsi = t82;

    // 0x1808fed13: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4511;

    // 0x1808fed1a: imul rsi, r15
    rsi = v6067;

    // 0x1808fed1e: add rcx, rsi
    rcx = v6077;

    // 0x1808fed21: sub r8, rcx
    r8 = t83;

    // 0x1808fed24: add rsi, rdx
    rsi = t84;

    // 0x1808fed27: mov rdx, rsi
    rdx = v6097;

    // 0x1808fed2a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5047;

    // 0x1808fed2e: sub rdi, rcx
    rdi = t85;

    // 0x1808fed3b: add rbx, rdi
    rbx = t86;

    // 0x1808fed3e: mov r12, qword ptr [rbp - 8]
    r12 = v5433;

    // 0x1808fed4a: sub rax, rcx
    rax = t87;

    // 0x1808fed4d: sub rax, rbx
    rax = v6144;

    // 0x1808fed5a: add rcx, rax
    rcx = t88;

    // 0x1808fed5d: mov rbx, rcx
    rbx = v6162;

    // 0x1808fed6a: mov rdi, r9
    rdi = v6049;

    // 0x1808fed7b: add rcx, rax
    rcx = v6180;

    // 0x1808fed7e: imul rcx, r15
    rcx = v6182;

    // 0x1808fed96: mov r13, qword ptr [rbp - 0x10]
    r13 = v5018;

    // 0x1808fed9a: imul rcx, r13
    rcx = t89;

    // 0x1808feda2: sub rax, rcx
    rax = t90;

    // 0x1808fedaf: add r9, rax
    r9 = t91;

    // 0x1808fedb2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5326;

    // 0x1808fedb6: imul r9, rcx
    r9 = v6250;

    // 0x1808fedbe: sub rax, r9
    rax = t92;

    // 0x1808fedcb: add r9, rax
    r9 = t93;

    // 0x1808fedd9: sub rax, r9
    rax = v6275;

    // 0x1808fede6: add r9, rax
    r9 = t94;

    // 0x1808fede9: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5759;

    // 0x1808fedf8: sub rax, r9
    rax = v6308;

    // 0x1808fee05: add r9, rax
    r9 = t95;

    // 0x1808fee1e: mov rbx, r11
    rbx = v5879;

    // 0x1808fee21: or rbx, rsi
    rbx = v6326;

    // 0x1808fee24: mov rsi, r8
    rsi = v6089;

    // 0x1808fee27: mov rax, r8
    rax = v6089;

    // 0x1808fee2a: imul rax, r13
    rax = t96;

    // 0x1808fee2e: mov r8, r14
    r8 = v5873;

    // 0x1808fee31: sub r8, rdx
    r8 = t97;

    // 0x1808fee34: sub r8, rax
    r8 = t98;

    // 0x1808fee37: imul r8, rcx
    r8 = v6418;

    // 0x1808fee3b: mov r14, rcx
    r14 = v6258;

    // 0x1808fee3e: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3187;

    // 0x1808fee4c: sub rcx, rdx
    rcx = t99;

    // 0x1808fee4f: sub rcx, rax
    rcx = t100;

    // 0x1808fee52: add rax, r8
    rax = t101;

    // 0x1808fee55: sub rcx, r8
    rcx = t102;

    // 0x1808fee58: sub rsi, rax
    rsi = t103;

    // 0x1808fee5b: add rdx, rax
    rdx = t104;

    // 0x1808fee62: mov r9, r12
    r9 = v6127;

    // 0x1808fee65: sub rcx, rsi
    rcx = v6475;

    // 0x1808fee68: add rdx, rsi
    rdx = v6491;

    // 0x1808fee6f: add rdx, rcx
    rdx = v6513;

    // 0x1808fee72: mov r11, qword ptr [rbp - 0x80]
    r11 = v2673;

    // 0x1808fee8b: mov r8, qword ptr [rbp - 0x138]
    r8 = v2943;

    // 0x1808feeac: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2984;

    // 0x1808feeb3: add rsi, rcx
    rsi = t105;

    // 0x1808feeb6: mov rax, rdi
    rax = v6174;

    // 0x1808feebd: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3005;

    // 0x1808feec4: sub rdi, rax
    rdi = v6604;

    // 0x1808feec7: add rdi, rcx
    rdi = t106;

    // 0x1808feeca: mov rcx, rdi
    rcx = v6614;

    // 0x1808feecd: imul rcx, r15
    rcx = v6622;

    // 0x1808feed1: mov rdx, r10
    rdx = v6578;

    // 0x1808feed4: sub rdx, rax
    rdx = v6628;

    // 0x1808feed7: add rax, rcx
    rax = v6624;

    // 0x1808feeda: sub rdi, rcx
    rdi = t107;

    // 0x1808feedd: sub rdx, rcx
    rdx = t108;

    // 0x1808feef1: sub rsi, rax
    rsi = t109;

    // 0x1808feef4: mov rcx, rsi
    rcx = v6680;

    // 0x1808feef7: mov r8, r13
    r8 = v6223;

    // 0x1808feefa: imul rcx, r13
    rcx = t110;

    // 0x1808feefe: sub rdi, rcx
    rdi = t111;

    // 0x1808fef01: sub rsi, rcx
    rsi = t112;

    // 0x1808fef04: sub rdx, rcx
    rdx = t113;

    // 0x1808fef07: add rax, r12
    rax = t114;

    // 0x1808fef0a: add rax, rcx
    rax = t115;

    // 0x1808fef0d: imul rdi, r14
    rdi = v6696;

    // 0x1808fef11: sub rsi, rdi
    rsi = t116;

    // 0x1808fef14: sub rdx, rdi
    rdx = t117;

    // 0x1808fef17: add rax, rdi
    rax = t118;

    // 0x1808fef1e: sub rdx, rsi
    rdx = v6748;

    // 0x1808fef21: add rax, rsi
    rax = v6756;

    // 0x1808fef28: add rax, rdx
    rax = v6776;

    // 0x1808fef2f: mov r13, r15
    r13 = v6075;

    // 0x1808fef32: mov rax, qword ptr [rbp - 0x68]
    rax = v4433;

    // 0x1808fef36: or r13, rax
    r13 = v6807;

    // 0x1808fef47: mov r9, qword ptr [rbp - 0x150]
    r9 = v3086;

    // 0x1808fef52: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4394;

    // 0x1808fef59: add rsi, qword ptr [rbp - 0x98]
    rsi = v3065;

    // 0x1808fef60: sub rsi, rax
    rsi = v6832;

    // 0x1808fef63: imul rsi, r15
    rsi = v6840;

    // 0x1808fef67: mov rdx, qword ptr [rbp - 0x88]
    rdx = t119;

    // 0x1808fef6e: add rdx, qword ptr [rbp - 0x158]
    rdx = t120;

    // 0x1808fef75: sub rdx, rax
    rdx = v6854;

    // 0x1808fef78: add rax, rsi
    rax = v6848;

    // 0x1808fef7b: sub rdx, rsi
    rdx = t121;

    // 0x1808fef7e: sub r9, rax
    r9 = t122;

    // 0x1808fef81: mov rdi, r9
    rdi = v6886;

    // 0x1808fef84: imul rdi, r8
    rdi = t123;

    // 0x1808fef88: sub rdx, rdi
    rdx = t124;

    // 0x1808fef95: add rsi, rdx
    rsi = t125;

    // 0x1808fefb4: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3026;

    // 0x1808fefc1: sub r9, rdi
    r9 = t126;

    // 0x1808fefc4: mov rcx, rdx
    rcx = v6939;

    // 0x1808fefca: sub rcx, rdi
    rcx = t127;

    // 0x1808fefd0: add rax, rdi
    rax = v6896;

    // 0x1808fefd3: mov r11, qword ptr [rbp - 0x20]
    r11 = v5326;

    // 0x1808fefd7: imul rsi, r11
    rsi = v6910;

    // 0x1808fefdb: sub r9, rsi
    r9 = t128;

    // 0x1808fefde: sub rcx, rsi
    rcx = t129;

    // 0x1808fefe1: add rax, rsi
    rax = t130;

    // 0x1808fefe4: mov r15, qword ptr [rbp - 8]
    r15 = v5433;

    // 0x1808fefec: sub rcx, r9
    rcx = v7011;

    // 0x1808fefef: add rax, r9
    rax = v7019;

    // 0x1808feffc: add rcx, rsi
    rcx = t131;

    // 0x1808ff003: add rax, rcx
    rax = v7041;

    // 0x1808ff006: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2673;

    // 0x1808ff011: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3065;

    // 0x1808ff018: add rcx, qword ptr [rbp - 0x128]
    rcx = t132;

    // 0x1808ff01f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5018;

    // 0x1808ff023: or r13, rdi
    r13 = t133;

    // 0x1808ff026: mov rax, r13
    rax = v7096;

    // 0x1808ff029: or rax, r11
    rax = t134;

    // 0x1808ff02c: or rax, r15
    rax = v7105;

    // 0x1808ff02f: imul rax, rcx
    rax = t135;

    // 0x1808ff033: sub rdx, rax
    rdx = t136;

    // 0x1808ff040: add rdx, rcx
    rdx = t137;

    // 0x1808ff043: add rax, r8
    rax = t138;

    // 0x1808ff04a: add rax, rdx
    rax = v7141;

    // 0x1808ff04d: mov r8, rsi
    r8 = v7071;

    // 0x1808ff057: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4452;

    // 0x1808ff05b: sub rcx, qword ptr [rbp - 0xf0]
    rcx = t139;

    // 0x1808ff062: mov rax, rcx
    rax = v7176;

    // 0x1808ff065: imul rax, rdi
    rax = t140;

    // 0x1808ff069: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4633;

    // 0x1808ff070: sub rdx, rax
    rdx = t141;

    // 0x1808ff073: imul rdx, r11
    rdx = v7192;

    // 0x1808ff077: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4562;

    // 0x1808ff07e: sub rsi, rax
    rsi = t142;

    // 0x1808ff081: add rax, rdx
    rax = t143;

    // 0x1808ff084: sub rsi, rdx
    rsi = t144;

    // 0x1808ff087: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4513;

    // 0x1808ff08e: add rdx, qword ptr [rbp - 0x108]
    rdx = t145;

    // 0x1808ff095: sub rcx, rax
    rcx = t146;

    // 0x1808ff098: add rdx, rax
    rdx = t147;

    // 0x1808ff09f: sub rsi, rcx
    rsi = v7222;

    // 0x1808ff0a2: add rdx, rcx
    rdx = v7248;

    // 0x1808ff0a9: add rdx, rsi
    rdx = v7268;

    // 0x1808ff0b3: mov rcx, qword ptr [rbp - 0x178]
    rcx = v2805;

    // 0x1808ff0c4: add rcx, rax
    rcx = t148;

    // 0x1808ff0c7: mov rax, qword ptr [rbp - 0x180]
    rax = v2963;

    // 0x1808ff0ce: add rcx, rax
    rcx = t149;

    // 0x1808ff0d1: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3521;

    // 0x1808ff0db: imul r13, rcx
    r13 = t150;

    // 0x1808ff0df: sub rdx, r13
    rdx = t151;

    // 0x1808ff0ec: add rax, rdx
    rax = t152;

    // 0x1808ff0ef: imul rax, r11
    rax = v7345;

    // 0x1808ff0f3: sub rcx, r13
    rcx = t153;

    // 0x1808ff0f6: sub r10, r13
    r10 = t154;

    // 0x1808ff0f9: add r13, r12
    r13 = t155;

    // 0x1808ff0fc: sub rcx, rax
    rcx = t156;

    // 0x1808ff0ff: sub r10, rax
    r10 = t157;

    // 0x1808ff102: add r13, rax
    r13 = t158;

    // 0x1808ff109: sub r10, rcx
    r10 = v7389;

    // 0x1808ff10c: add r13, rcx
    r13 = v7397;

    // 0x1808ff113: add r13, r10
    r13 = v7417;

    // 0x1808ff11d: mov rax, qword ptr [rbp - 0x50]
    rax = v4446;

    // 0x1808ff129: or rax, qword ptr [rbp - 0x188]
    rax = v2898;

    // 0x1808ff130: or rax, rbx
    rax = v6393;

    // 0x1808ff133: or rax, r15
    rax = v7027;

    // 0x1808ff136: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3174;

    // 0x1808ff13a: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4409;

    // 0x1808ff141: sub rcx, rdx
    rcx = v7482;

    // 0x1808ff148: add rcx, rdx
    rcx = v7484;

    // 0x1808ff152: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3824;

    // 0x1808ff15d: add rcx, qword ptr [rbp - 0x90]
    rcx = v3853;

    // 0x1808ff16b: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3189;

    // 0x1808ff187: add rcx, qword ptr [rbp - 0x170]
    rcx = v3452;

    // 0x1808ff195: mov rax, qword ptr [rbp - 0x28]
    rax = v5047;

    // 0x1808ff199: add rax, qword ptr [rbp - 0xa0]
    rax = t159;

    // 0x1808ff1a0: add rax, qword ptr [rbp - 0x18]
    rax = v7587;

    // 0x1808ff1a4: mov rcx, rax
    rcx = v7595;

    // 0x1808ff1b1: add rax, rcx
    rax = t160;

    // 0x1808ff1b4: add rax, qword ptr [rbp - 0xb0]
    rax = v7607;

    // 0x1808ff1c2: add r14, qword ptr [rbp - 0x120]
    r14 = v3540;

    // 0x1808ff1cd: add r14, qword ptr [rbp - 0x40]
    r14 = t161;

    // 0x1808ff1d1: add r14, qword ptr [rbp - 0x38]
    r14 = t162;

    // 0x1808ff1d5: add r14, qword ptr [rbp - 0xc8]
    r14 = v7658;

    // 0x1808ff1dc: add r14, qword ptr [rbp - 0xc0]
    r14 = v7666;

    // 0x1808ff1e3: add r14, qword ptr [rbp - 0xb8]
    r14 = v7674;

    // 0x1808ff1f4: add rax, r14
    rax = t163;

    // 0x1808ff1f7: add rax, qword ptr [rbp - 0xa8]
    rax = t164;

    // 0x1808ff1fe: mov r12, r8
    r12 = v7161;

    // 0x1808ff208: pop rbp
    rbp = v2057;

    // 0x1803f3883: mov rsp, r12
    rsp = v7708;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6525;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6788;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7063;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7153;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7280;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7429;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7498;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7523;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7566;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7752;

    // 0x18014a178: mov rax, rcx
    rax = v7750;

    // 0x18014a185: mov rsi, rcx
    rsi = v7750;

    // 0x18014a188: imul rsi, r11
    rsi = t165;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7858;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t166;

    // 0x18014a193: mov rcx, rsi
    rcx = v7858;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t167;

    // 0x18014a19a: shr rdx, cl
    rdx = t168;

    // 0x18014a19d: xor rdx, rsi
    rdx = t169;

    // 0x18014a1a0: imul rdx, r11
    rdx = t170;

    // 0x18014a1a4: xor rdx, rax
    rdx = t171;

    // 0x18014a1b1: imul rax, rdx
    rax = t172;

    // 0x18014a1bf: xor rcx, rax
    rcx = t173;

    // 0x18014a1d1: imul rdx, rax
    rdx = t174;

    // 0x18014a1df: xor rsi, rdx
    rsi = t175;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7913;

    // 0x18014a1ea: mov rax, r11
    rax = v7943;

    // 0x18014a1ed: mul r10
    rax = t176;
    rdx = t177;

    // 0x18014a1f0: div r8
    rax = t178;
    rdx = t179;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t180;
    *(uint8_t*)0x7fff001fee4e = t181;
    *(uint8_t*)0x7fff001fee4d = t182;
    *(uint8_t*)0x7fff001fee4c = t183;
    *(uint8_t*)0x7fff001fee4b = t184;
    *(uint8_t*)0x7fff001fee4a = t185;
    *(uint8_t*)0x7fff001fee49 = t186;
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
    *(uint8_t*)0x7fff001fee7f = t187;
    *(uint8_t*)0x7fff001fee7e = t188;
    *(uint8_t*)0x7fff001fee7d = t189;
    *(uint8_t*)0x7fff001fee7c = t190;
    *(uint8_t*)0x7fff001fee7b = t191;
    *(uint8_t*)0x7fff001fee7a = t192;
    *(uint8_t*)0x7fff001fee79 = t193;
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
    *(uint8_t*)0x7fff001fee27 = t194;
    *(uint8_t*)0x7fff001fee26 = t195;
    *(uint8_t*)0x7fff001fee25 = t196;
    *(uint8_t*)0x7fff001fee24 = t197;
    *(uint8_t*)0x7fff001fee23 = t198;
    *(uint8_t*)0x7fff001fee22 = t199;
    *(uint8_t*)0x7fff001fee21 = t200;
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
    *(uint8_t*)0x7fff001feebf = t201;
    *(uint8_t*)0x7fff001feebe = t202;
    *(uint8_t*)0x7fff001feebd = t203;
    *(uint8_t*)0x7fff001feebc = t204;
    *(uint8_t*)0x7fff001feebb = t205;
    *(uint8_t*)0x7fff001feeba = t206;
    *(uint8_t*)0x7fff001feeb9 = t207;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t208;
    *(uint8_t*)0x7fff001feec6 = t209;
    *(uint8_t*)0x7fff001feec5 = t210;
    *(uint8_t*)0x7fff001feec4 = t211;
    *(uint8_t*)0x7fff001feec3 = t212;
    *(uint8_t*)0x7fff001feec2 = t213;
    *(uint8_t*)0x7fff001feec1 = t214;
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
    *(uint8_t*)0x7fff001feee7 = t215;
    *(uint8_t*)0x7fff001feee6 = t216;
    *(uint8_t*)0x7fff001feee5 = t217;
    *(uint8_t*)0x7fff001feee4 = t218;
    *(uint8_t*)0x7fff001feee3 = t219;
    *(uint8_t*)0x7fff001feee2 = t220;
    *(uint8_t*)0x7fff001feee1 = t221;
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
    *(uint8_t*)0x7fff001feeff = t222;
    *(uint8_t*)0x7fff001feefe = t223;
    *(uint8_t*)0x7fff001feefd = t224;
    *(uint8_t*)0x7fff001feefc = t225;
    *(uint8_t*)0x7fff001feefb = t226;
    *(uint8_t*)0x7fff001feefa = t227;
    *(uint8_t*)0x7fff001feef9 = t228;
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
    *(uint8_t*)0x7fff001fef0f = t229;
    *(uint8_t*)0x7fff001fef0e = t230;
    *(uint8_t*)0x7fff001fef0d = t231;
    *(uint8_t*)0x7fff001fef0c = t232;
    *(uint8_t*)0x7fff001fef0b = t233;
    *(uint8_t*)0x7fff001fef0a = t234;
    *(uint8_t*)0x7fff001fef09 = t235;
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
    *(uint8_t*)0x7fff001fef37 = t236;
    *(uint8_t*)0x7fff001fef36 = t237;
    *(uint8_t*)0x7fff001fef35 = t238;
    *(uint8_t*)0x7fff001fef34 = t239;
    *(uint8_t*)0x7fff001fef33 = t240;
    *(uint8_t*)0x7fff001fef32 = t241;
    *(uint8_t*)0x7fff001fef31 = t242;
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
    *(uint8_t*)0x7fff001fef67 = t243;
    *(uint8_t*)0x7fff001fef66 = t244;
    *(uint8_t*)0x7fff001fef65 = t245;
    *(uint8_t*)0x7fff001fef64 = t246;
    *(uint8_t*)0x7fff001fef63 = t247;
    *(uint8_t*)0x7fff001fef62 = t248;
    *(uint8_t*)0x7fff001fef61 = t249;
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
    *(uint8_t*)0x7fff001fef7f = t250;
    *(uint8_t*)0x7fff001fef7e = t251;
    *(uint8_t*)0x7fff001fef7d = t252;
    *(uint8_t*)0x7fff001fef7c = t253;
    *(uint8_t*)0x7fff001fef7b = t254;
    *(uint8_t*)0x7fff001fef7a = t255;
    *(uint8_t*)0x7fff001fef79 = t256;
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
    *(uint8_t*)0x7fff001fefbf = t257;
    *(uint8_t*)0x7fff001fefbe = t258;
    *(uint8_t*)0x7fff001fefbd = t259;
    *(uint8_t*)0x7fff001fefbc = t260;
    *(uint8_t*)0x7fff001fefbb = t261;
    *(uint8_t*)0x7fff001fefba = t262;
    *(uint8_t*)0x7fff001fefb9 = t263;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803c2345: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808be8e9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808be8fa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1808fe23b: push rbp
    *(uint8_t*)0x7fff001fee37 = t257;
    *(uint8_t*)0x7fff001fee36 = t258;
    *(uint8_t*)0x7fff001fee35 = t259;
    *(uint8_t*)0x7fff001fee34 = t260;
    *(uint8_t*)0x7fff001fee33 = t261;
    *(uint8_t*)0x7fff001fee32 = t262;
    *(uint8_t*)0x7fff001fee31 = t263;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1808fe24e: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x1808fe26f: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t264;
    *(uint8_t*)0x7fff001fecbe = t265;
    *(uint8_t*)0x7fff001fecbd = t266;
    *(uint8_t*)0x7fff001fecbc = t267;
    *(uint8_t*)0x7fff001fecbb = t268;
    *(uint8_t*)0x7fff001fecba = t269;
    *(uint8_t*)0x7fff001fecb9 = t270;
    *(uint64_t*)0x7fff001fecb8 = v2805;

    // 0x1808fe283: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xeadc279d15a6faa6;

    // 0x1808fe297: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x17da9a4c0eb47c3c;

    // 0x1808fe29e: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2868;

    // 0x1808fe2af: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x17da9a4c0eb47c3b;

    // 0x1808fe2b6: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v2898;

    // 0x1808fe2c0: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2849;

    // 0x1808fe2d8: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x83;
    *(uint8_t*)0x7fff001fecfe = 0x93;
    *(uint8_t*)0x7fff001fecfd = 0xc3;
    *(uint8_t*)0x7fff001fecfc = 0x1f;
    *(uint8_t*)0x7fff001fecfb = 0x75;
    *(uint8_t*)0x7fff001fecfa = 0x22;
    *(uint8_t*)0x7fff001fecf9 = 0xb9;
    *(uint64_t*)0x7fff001fecf8 = v2943;

    // 0x1808fe2e5: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x7c;
    *(uint8_t*)0x7fff001fecb6 = 0x6b;
    *(uint8_t*)0x7fff001fecb5 = 0xbc;
    *(uint8_t*)0x7fff001fecb4 = 0xe1;
    *(uint8_t*)0x7fff001fecb3 = 0x8a;
    *(uint8_t*)0x7fff001fecb2 = 0xbd;
    *(uint8_t*)0x7fff001fecb1 = 0x56;
    *(uint64_t*)0x7fff001fecb0 = v2963;

    // 0x1808fe2f4: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = t271;
    *(uint8_t*)0x7fff001fecf6 = t272;
    *(uint8_t*)0x7fff001fecf5 = t273;
    *(uint8_t*)0x7fff001fecf4 = t274;
    *(uint8_t*)0x7fff001fecf3 = t275;
    *(uint8_t*)0x7fff001fecf2 = t276;
    *(uint8_t*)0x7fff001fecf1 = t277;
    *(uint64_t*)0x7fff001fecf0 = v2984;

    // 0x1808fe306: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t278;
    *(uint8_t*)0x7fff001fecee = t279;
    *(uint8_t*)0x7fff001feced = t280;
    *(uint8_t*)0x7fff001fecec = t281;
    *(uint8_t*)0x7fff001feceb = t282;
    *(uint8_t*)0x7fff001fecea = t283;
    *(uint8_t*)0x7fff001fece9 = t284;
    *(uint64_t*)0x7fff001fece8 = v3005;

    // 0x1808fe31a: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0xe7;
    *(uint8_t*)0x7fff001fecce = 0x33;
    *(uint8_t*)0x7fff001feccd = 0xb0;
    *(uint8_t*)0x7fff001feccc = 0xd8;
    *(uint8_t*)0x7fff001feccb = 0x28;
    *(uint8_t*)0x7fff001fecca = 0xa3;
    *(uint8_t*)0x7fff001fecc9 = 0x21;
    *(uint64_t*)0x7fff001fecc8 = v3026;

    // 0x1808fe324: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x18;
    *(uint8_t*)0x7fff001fecde = 0xcb;
    *(uint8_t*)0x7fff001fecdd = 0xcf;
    *(uint8_t*)0x7fff001fecdc = 0x28;
    *(uint8_t*)0x7fff001fecdb = 0xd7;
    *(uint8_t*)0x7fff001fecda = 0x3c;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v3044;

    // 0x1808fe338: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x7c;
    *(uint8_t*)0x7fff001fed9e = 0x21;
    *(uint8_t*)0x7fff001fed9d = 0xfe;
    *(uint8_t*)0x7fff001fed9c = 0x6a;
    *(uint8_t*)0x7fff001fed9b = 0xd7;
    *(uint8_t*)0x7fff001fed9a = 0xd2;
    *(uint8_t*)0x7fff001fed99 = 0x6f;
    *(uint64_t*)0x7fff001fed98 = v3065;

    // 0x1808fe34a: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t285;
    *(uint8_t*)0x7fff001fece6 = t286;
    *(uint8_t*)0x7fff001fece5 = t287;
    *(uint8_t*)0x7fff001fece4 = t288;
    *(uint8_t*)0x7fff001fece3 = t289;
    *(uint8_t*)0x7fff001fece2 = t290;
    *(uint8_t*)0x7fff001fece1 = t291;
    *(uint64_t*)0x7fff001fece0 = v3086;

    // 0x1808fe355: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0xd5;
    *(uint8_t*)0x7fff001fed96 = 0xa6;
    *(uint8_t*)0x7fff001fed95 = 0xdc;
    *(uint8_t*)0x7fff001fed94 = 0x50;
    *(uint8_t*)0x7fff001fed93 = 0xfd;
    *(uint8_t*)0x7fff001fed92 = 0xf1;
    *(uint8_t*)0x7fff001fed91 = 0x9f;
    *(uint64_t*)0x7fff001fed90 = v3105;

    // 0x1808fe361: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t292;
    *(uint8_t*)0x7fff001fee0e = t293;
    *(uint8_t*)0x7fff001fee0d = t294;
    *(uint8_t*)0x7fff001fee0c = t295;
    *(uint8_t*)0x7fff001fee0b = t296;
    *(uint8_t*)0x7fff001fee0a = t297;
    *(uint8_t*)0x7fff001fee09 = t298;
    *(uint64_t*)0x7fff001fee08 = v3118;

    // 0x1808fe36a: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t299;
    *(uint8_t*)0x7fff001fedee = t300;
    *(uint8_t*)0x7fff001feded = t301;
    *(uint8_t*)0x7fff001fedec = t302;
    *(uint8_t*)0x7fff001fedeb = t303;
    *(uint8_t*)0x7fff001fedea = t304;
    *(uint8_t*)0x7fff001fede9 = t305;
    *(uint64_t*)0x7fff001fede8 = v3131;

    // 0x1808fe383: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t306;
    *(uint8_t*)0x7fff001fee1e = t307;
    *(uint8_t*)0x7fff001fee1d = t308;
    *(uint8_t*)0x7fff001fee1c = t309;
    *(uint8_t*)0x7fff001fee1b = t310;
    *(uint8_t*)0x7fff001fee1a = t311;
    *(uint8_t*)0x7fff001fee19 = t312;
    *(uint64_t*)0x7fff001fee18 = v3148;

    // 0x1808fe38f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t313;
    *(uint8_t*)0x7fff001fedde = t314;
    *(uint8_t*)0x7fff001feddd = t315;
    *(uint8_t*)0x7fff001feddc = t316;
    *(uint8_t*)0x7fff001feddb = t317;
    *(uint8_t*)0x7fff001fedda = t318;
    *(uint8_t*)0x7fff001fedd9 = t319;
    *(uint64_t*)0x7fff001fedd8 = v3161;

    // 0x1808fe39b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v3174;

    // 0x1808fe3af: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3189;

    // 0x1808fe3bb: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t320;
    *(uint8_t*)0x7fff001fee26 = t321;
    *(uint8_t*)0x7fff001fee25 = t322;
    *(uint8_t*)0x7fff001fee24 = t323;
    *(uint8_t*)0x7fff001fee23 = t324;
    *(uint8_t*)0x7fff001fee22 = t325;
    *(uint8_t*)0x7fff001fee21 = t326;
    *(uint64_t*)0x7fff001fee20 = v3202;

    // 0x1808fe3d4: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3215;

    // 0x1808fe3e1: cmp edx, esi
    *(bytes<0>*)<sym> = 0x18;

    // 0x1808fe3f8: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808fe43c: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x31;
    *(uint8_t*)0x19 = 0xfd;
    *(uint64_t*)0x18 = v3372;

    // 0x1808fe443: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t327;
    *(uint8_t*)0x7fff001fed0e = t328;
    *(uint8_t*)0x7fff001fed0d = t329;
    *(uint8_t*)0x7fff001fed0c = t330;
    *(uint8_t*)0x7fff001fed0b = t331;
    *(uint8_t*)0x7fff001fed0a = t332;
    *(uint8_t*)0x7fff001fed09 = t333;
    *(uint64_t*)0x7fff001fed08 = v3146;

    // 0x1808fe45e: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0xc8;
    *(uint8_t*)0x7fff001fecd6 = 0x13;
    *(uint8_t*)0x7fff001fecd5 = 0xd2;
    *(uint8_t*)0x7fff001fecd4 = 0xf6;
    *(uint8_t*)0x7fff001fecd3 = 0xac;
    *(uint8_t*)0x7fff001fecd2 = 0xc9;
    *(uint8_t*)0x7fff001fecd1 = 0xed;
    *(uint64_t*)0x7fff001fecd0 = v3432;

    // 0x1808fe472: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x4f;
    *(uint8_t*)0x7fff001fecc6 = 0xaa;
    *(uint8_t*)0x7fff001fecc5 = 0x8b;
    *(uint8_t*)0x7fff001fecc4 = 0x32;
    *(uint8_t*)0x7fff001fecc3 = 0xb2;
    *(uint8_t*)0x7fff001fecc2 = 0x4f;
    *(uint8_t*)0x7fff001fecc1 = 0xa8;
    *(uint64_t*)0x7fff001fecc0 = v3452;

    // 0x1808fe479: mov qword ptr [rax + r8], rdx
    *(uint8_t*)0x7 = 0x4f;
    *(uint8_t*)0x6 = 0xaa;
    *(uint8_t*)0x5 = 0x8b;
    *(uint8_t*)0x4 = 0x32;
    *(uint8_t*)0x3 = 0xb2;
    *(uint8_t*)0x2 = 0x4f;
    *(uint8_t*)0x1 = 0xa8;
    *(uint64_t*)0x0 = v3452;

    // 0x1808fe4a6: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x4f;
    *(uint8_t*)0x7fff001fed06 = 0x3f;
    *(uint8_t*)0x7fff001fed05 = 0x13;
    *(uint8_t*)0x7fff001fed04 = 0x14;
    *(uint8_t*)0x7fff001fed03 = 0x39;
    *(uint8_t*)0x7fff001fed02 = 0x51;
    *(uint8_t*)0x7fff001fed01 = 0x12;
    *(uint64_t*)0x7fff001fed00 = v3521;

    // 0x1808fe4c4: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v3556;

    // 0x1808fe4e5: mov qword ptr [r11 + rdx], rax
    *(uint8_t*)0x18032084f = t334;
    *(uint8_t*)0x18032084e = t335;
    *(uint8_t*)0x18032084d = t336;
    *(uint8_t*)0x18032084c = t337;
    *(uint8_t*)0x18032084b = t338;
    *(uint8_t*)0x18032084a = t339;
    *(uint8_t*)0x180320849 = t340;
    *(uint64_t*)0x180320848 = v3584;

    // 0x1808fe500: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x5a111403fe8f2beb;

    // 0x1808fe513: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x5a111403fe8f2bec;

    // 0x1808fe519: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3643;

    // 0x1808fe579: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x1808fe58a: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v3540;

    // 0x1808fe5b8: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xff;
    *(uint8_t*)0x7fff001fed1d = 0xff;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0xd8;
    *(uint8_t*)0x7fff001fed1a = 0xe0;
    *(uint8_t*)0x7fff001fed19 = 0x54;
    *(uint64_t*)0x7fff001fed18 = v3824;

    // 0x1808fe5cf: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t341;
    *(uint8_t*)0x7fff001feda6 = t342;
    *(uint8_t*)0x7fff001feda5 = t343;
    *(uint8_t*)0x7fff001feda4 = t344;
    *(uint8_t*)0x7fff001feda3 = t345;
    *(uint8_t*)0x7fff001feda2 = t346;
    *(uint8_t*)0x7fff001feda1 = t347;
    *(uint64_t*)0x7fff001feda0 = v3853;

    // 0x1808fe66c: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t348;
    *(uint8_t*)0x7fff001fed5e = t349;
    *(uint8_t*)0x7fff001fed5d = t350;
    *(uint8_t*)0x7fff001fed5c = t351;
    *(uint8_t*)0x7fff001fed5b = t352;
    *(uint8_t*)0x7fff001fed5a = t353;
    *(uint8_t*)0x7fff001fed59 = t354;
    *(uint64_t*)0x7fff001fed58 = v3187;

    // 0x1808fe688: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t355;
    *(uint8_t*)0x7fff001fedfe = t356;
    *(uint8_t*)0x7fff001fedfd = t357;
    *(uint8_t*)0x7fff001fedfc = t358;
    *(uint8_t*)0x7fff001fedfb = t359;
    *(uint8_t*)0x7fff001fedfa = t360;
    *(uint8_t*)0x7fff001fedf9 = t361;
    *(uint64_t*)0x7fff001fedf8 = v4081;

    // 0x1808fe773: mov qword ptr [rcx + r11], r12
    *(uint8_t*)0x180320857 = t362;
    *(uint8_t*)0x180320856 = t363;
    *(uint8_t*)0x180320855 = t364;
    *(uint8_t*)0x180320854 = t365;
    *(uint8_t*)0x180320853 = t366;
    *(uint8_t*)0x180320852 = t367;
    *(uint8_t*)0x180320851 = t368;
    *(uint64_t*)0x180320850 = v4287;

    // 0x1808fe78b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x813e693668014abf;

    // 0x1808fe79b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4394;

    // 0x1808fe7b0: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4409;

    // 0x1808fe7dd: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t369;
    *(uint8_t*)0x7fff001fedde = t370;
    *(uint8_t*)0x7fff001feddd = t371;
    *(uint8_t*)0x7fff001feddc = t372;
    *(uint8_t*)0x7fff001feddb = t373;
    *(uint8_t*)0x7fff001fedda = t374;
    *(uint8_t*)0x7fff001fedd9 = t375;
    *(uint64_t*)0x7fff001fedd8 = v4452;

    // 0x1808fe7e7: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4433;

    // 0x1808fe7f3: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t376;
    *(uint8_t*)0x7fff001fed2e = t377;
    *(uint8_t*)0x7fff001fed2d = t378;
    *(uint8_t*)0x7fff001fed2c = t379;
    *(uint8_t*)0x7fff001fed2b = t380;
    *(uint8_t*)0x7fff001fed2a = t381;
    *(uint8_t*)0x7fff001fed29 = t382;
    *(uint64_t*)0x7fff001fed28 = v4490;

    // 0x1808fe807: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4511;

    // 0x1808fe80e: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t383;
    *(uint8_t*)0x7fff001fed36 = t384;
    *(uint8_t*)0x7fff001fed35 = t385;
    *(uint8_t*)0x7fff001fed34 = t386;
    *(uint8_t*)0x7fff001fed33 = t387;
    *(uint8_t*)0x7fff001fed32 = t388;
    *(uint8_t*)0x7fff001fed31 = t389;
    *(uint64_t*)0x7fff001fed30 = v4513;

    // 0x1808fe818: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t390;
    *(uint8_t*)0x7fff001fed46 = t391;
    *(uint8_t*)0x7fff001fed45 = t392;
    *(uint8_t*)0x7fff001fed44 = t393;
    *(uint8_t*)0x7fff001fed43 = t394;
    *(uint8_t*)0x7fff001fed42 = t395;
    *(uint8_t*)0x7fff001fed41 = t396;
    *(uint64_t*)0x7fff001fed40 = v4541;

    // 0x1808fe825: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t397;
    *(uint8_t*)0x7fff001fed3e = t398;
    *(uint8_t*)0x7fff001fed3d = t399;
    *(uint8_t*)0x7fff001fed3c = t400;
    *(uint8_t*)0x7fff001fed3b = t401;
    *(uint8_t*)0x7fff001fed3a = t402;
    *(uint8_t*)0x7fff001fed39 = t403;
    *(uint64_t*)0x7fff001fed38 = v4562;

    // 0x1808fe85f: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t404;
    *(uint8_t*)0x7fff001fed4e = t405;
    *(uint8_t*)0x7fff001fed4d = t406;
    *(uint8_t*)0x7fff001fed4c = t407;
    *(uint8_t*)0x7fff001fed4b = t408;
    *(uint8_t*)0x7fff001fed4a = t409;
    *(uint8_t*)0x7fff001fed49 = t410;
    *(uint64_t*)0x7fff001fed48 = v4633;

    // 0x1808fe9a9: and r10d, r12d
    *(bytes<0>*)<sym> = t411;

    // 0x1808fe9ac: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t412;
    *(uint8_t*)0x7fff001fee26 = t413;
    *(uint8_t*)0x7fff001fee25 = t414;
    *(uint8_t*)0x7fff001fee24 = t415;
    *(uint8_t*)0x7fff001fee23 = t416;
    *(uint8_t*)0x7fff001fee22 = t417;
    *(uint8_t*)0x7fff001fee21 = t418;
    *(uint64_t*)0x7fff001fee20 = v5018;

    // 0x1808fe9ba: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t419;
    *(uint8_t*)0x7fff001fee0e = t420;
    *(uint8_t*)0x7fff001fee0d = t421;
    *(uint8_t*)0x7fff001fee0c = t422;
    *(uint8_t*)0x7fff001fee0b = t423;
    *(uint8_t*)0x7fff001fee0a = t424;
    *(uint8_t*)0x7fff001fee09 = t425;
    *(uint64_t*)0x7fff001fee08 = v5047;

    // 0x1808fea89: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0xac;
    *(uint8_t*)0x7fff001fede6 = 0xb4;
    *(uint8_t*)0x7fff001fede5 = 0xb;
    *(uint8_t*)0x7fff001fede4 = 0x48;
    *(uint8_t*)0x7fff001fede3 = 0x5c;
    *(uint8_t*)0x7fff001fede2 = 0x9b;
    *(uint8_t*)0x7fff001fede1 = 0xd;
    *(uint64_t*)0x7fff001fede0 = v4446;

    // 0x1808feaa4: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5326;

    // 0x1808feaee: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x282cf6c7a52b1ef9;

    // 0x1808feb01: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5433;

    // 0x1808fec14: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5759;

    // 0x1808fec64: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x50d42c4359c0f296;

    // 0x1808fecec: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t426;
    *(uint8_t*)0x7fff001fed8e = t427;
    *(uint8_t*)0x7fff001fed8d = t428;
    *(uint8_t*)0x7fff001fed8c = t429;
    *(uint8_t*)0x7fff001fed8b = t430;
    *(uint8_t*)0x7fff001fed8a = t431;
    *(uint8_t*)0x7fff001fed89 = t432;
    *(uint64_t*)0x7fff001fed88 = v6016;

    // 0x1808fed46: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6129;

    // 0x1808fed82: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x42;
    *(uint8_t*)0x7fff001fedee = 0x42;
    *(uint8_t*)0x7fff001feded = 0xd2;
    *(uint8_t*)0x7fff001fedec = 0xb5;
    *(uint8_t*)0x7fff001fedeb = 0x1e;
    *(uint8_t*)0x7fff001fedea = 0x30;
    *(uint8_t*)0x7fff001fede9 = 0x48;
    *(uint64_t*)0x7fff001fede8 = v6190;

    // 0x1808fed9e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t433;
    *(uint8_t*)0x7fff001fedf6 = t434;
    *(uint8_t*)0x7fff001fedf5 = t435;
    *(uint8_t*)0x7fff001fedf4 = t436;
    *(uint8_t*)0x7fff001fedf3 = t437;
    *(uint8_t*)0x7fff001fedf2 = t438;
    *(uint8_t*)0x7fff001fedf1 = t439;
    *(uint64_t*)0x7fff001fedf0 = v6225;

    // 0x1808fedba: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t440;
    *(uint8_t*)0x7fff001fedfe = t441;
    *(uint8_t*)0x7fff001fedfd = t442;
    *(uint8_t*)0x7fff001fedfc = t443;
    *(uint8_t*)0x7fff001fedfb = t444;
    *(uint8_t*)0x7fff001fedfa = t445;
    *(uint8_t*)0x7fff001fedf9 = t446;
    *(uint64_t*)0x7fff001fedf8 = v6260;

    // 0x1808fedd2: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6293;

    // 0x1808fedf1: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6328;

    // 0x1808fee0c: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6361;

    // 0x1808fee17: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6376;

    // 0x1808fee45: add qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t447;
    *(uint8_t*)0x7fff001fedae = t448;
    *(uint8_t*)0x7fff001fedad = t449;
    *(uint8_t*)0x7fff001fedac = t450;
    *(uint8_t*)0x7fff001fedab = t451;
    *(uint8_t*)0x7fff001fedaa = t452;
    *(uint8_t*)0x7fff001feda9 = t453;
    *(uint64_t*)0x7fff001feda8 = t119;

    // 0x1808fee76: mov qword ptr [r11], r10
    *(uint8_t*)0x7fff001fee47 = t454;
    *(uint8_t*)0x7fff001fee46 = t455;
    *(uint8_t*)0x7fff001fee45 = t456;
    *(uint8_t*)0x7fff001fee44 = t457;
    *(uint8_t*)0x7fff001fee43 = t458;
    *(uint8_t*)0x7fff001fee42 = t459;
    *(uint8_t*)0x7fff001fee41 = t460;
    *(uint64_t*)0x7fff001fee40 = v6024;

    // 0x1808fee79: mov qword ptr [r11 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t461;
    *(uint8_t*)0x7fff001fee7e = t462;
    *(uint8_t*)0x7fff001fee7d = t463;
    *(uint8_t*)0x7fff001fee7c = t464;
    *(uint8_t*)0x7fff001fee7b = t465;
    *(uint8_t*)0x7fff001fee7a = t466;
    *(uint8_t*)0x7fff001fee79 = t467;
    *(uint64_t*)0x7fff001fee78 = v6525;

    // 0x1808fef2b: mov qword ptr [r11 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t468;
    *(uint8_t*)0x7fff001feebe = t469;
    *(uint8_t*)0x7fff001feebd = t470;
    *(uint8_t*)0x7fff001feebc = t471;
    *(uint8_t*)0x7fff001feebb = t472;
    *(uint8_t*)0x7fff001feeba = t473;
    *(uint8_t*)0x7fff001feeb9 = t474;
    *(uint64_t*)0x7fff001feeb8 = v6788;

    // 0x1808ff00a: mov qword ptr [rsi + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t475;
    *(uint8_t*)0x7fff001feec6 = t476;
    *(uint8_t*)0x7fff001feec5 = t477;
    *(uint8_t*)0x7fff001feec4 = t478;
    *(uint8_t*)0x7fff001feec3 = t479;
    *(uint8_t*)0x7fff001feec2 = t480;
    *(uint8_t*)0x7fff001feec1 = t481;
    *(uint64_t*)0x7fff001feec0 = v7063;

    // 0x1808ff050: mov qword ptr [rsi + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t482;
    *(uint8_t*)0x7fff001feee6 = t483;
    *(uint8_t*)0x7fff001feee5 = t484;
    *(uint8_t*)0x7fff001feee4 = t485;
    *(uint8_t*)0x7fff001feee3 = t486;
    *(uint8_t*)0x7fff001feee2 = t487;
    *(uint8_t*)0x7fff001feee1 = t488;
    *(uint64_t*)0x7fff001feee0 = v7153;

    // 0x1808ff0ac: mov qword ptr [r8 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t489;
    *(uint8_t*)0x7fff001fef0e = t490;
    *(uint8_t*)0x7fff001fef0d = t491;
    *(uint8_t*)0x7fff001fef0c = t492;
    *(uint8_t*)0x7fff001fef0b = t493;
    *(uint8_t*)0x7fff001fef0a = t494;
    *(uint8_t*)0x7fff001fef09 = t495;
    *(uint64_t*)0x7fff001fef08 = v7280;

    // 0x1808ff116: mov qword ptr [r8 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t496;
    *(uint8_t*)0x7fff001fef36 = t497;
    *(uint8_t*)0x7fff001fef35 = t498;
    *(uint8_t*)0x7fff001fef34 = t499;
    *(uint8_t*)0x7fff001fef33 = t500;
    *(uint8_t*)0x7fff001fef32 = t501;
    *(uint8_t*)0x7fff001fef31 = t502;
    *(uint64_t*)0x7fff001fef30 = v7429;

    // 0x1808ff14b: mov qword ptr [r8 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v7498;

    // 0x1808ff164: mov qword ptr [r8 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t503;
    *(uint8_t*)0x7fff001fef66 = t504;
    *(uint8_t*)0x7fff001fef65 = t505;
    *(uint8_t*)0x7fff001fef64 = t506;
    *(uint8_t*)0x7fff001fef63 = t507;
    *(uint8_t*)0x7fff001fef62 = t508;
    *(uint8_t*)0x7fff001fef61 = t509;
    *(uint64_t*)0x7fff001fef60 = v7523;

    // 0x1808ff18e: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x4f;
    *(uint8_t*)0x7fff001fefb6 = 0xaa;
    *(uint8_t*)0x7fff001fefb5 = 0x8b;
    *(uint8_t*)0x7fff001fefb4 = 0x32;
    *(uint8_t*)0x7fff001fefb3 = 0xb2;
    *(uint8_t*)0x7fff001fefb2 = 0x4f;
    *(uint8_t*)0x7fff001fefb1 = 0xa8;
    *(uint64_t*)0x7fff001fefb0 = v7566;

    // 0x1808ff1bb: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t510;
    *(uint8_t*)0x7fff001fefde = t511;
    *(uint8_t*)0x7fff001fefdd = t512;
    *(uint8_t*)0x7fff001fefdc = t513;
    *(uint8_t*)0x7fff001fefdb = t514;
    *(uint8_t*)0x7fff001fefda = t515;
    *(uint8_t*)0x7fff001fefd9 = t516;
    *(uint64_t*)0x7fff001fefd8 = v7615;

    // 0x1803f3886: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x38;
    *(uint64_t*)0x7fff001fee38 = 0x1803f388b;

    // 0x1803f3893: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x38;
    *(uint64_t*)0x7fff001feff8 = 0x1803f3898;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t517;
    *(uint8_t*)0x7fff001feff6 = t518;
    *(uint8_t*)0x7fff001feff5 = t519;
    *(uint8_t*)0x7fff001feff4 = t520;
    *(uint8_t*)0x7fff001feff3 = t521;
    *(uint8_t*)0x7fff001feff2 = t522;
    *(uint8_t*)0x7fff001feff1 = t523;
    *(uint64_t*)0x7fff001feff0 = v7778;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t524;
    *(uint8_t*)0x7fff001fefee = t525;
    *(uint8_t*)0x7fff001fefed = t526;
    *(uint8_t*)0x7fff001fefec = t527;
    *(uint8_t*)0x7fff001fefeb = t528;
    *(uint8_t*)0x7fff001fefea = t529;
    *(uint8_t*)0x7fff001fefe9 = t530;
    *(uint64_t*)0x7fff001fefe8 = v7736;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t531;
    *(uint8_t*)0x7fff001fefe6 = t532;
    *(uint8_t*)0x7fff001fefe5 = t533;
    *(uint8_t*)0x7fff001fefe4 = t534;
    *(uint8_t*)0x7fff001fefe3 = t535;
    *(uint8_t*)0x7fff001fefe2 = t536;
    *(uint8_t*)0x7fff001fefe1 = t537;
    *(uint64_t*)0x7fff001fefe0 = v7770;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7764;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t538;
```
