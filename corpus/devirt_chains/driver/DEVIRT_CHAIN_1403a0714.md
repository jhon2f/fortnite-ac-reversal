# Devirtualized pseudocode — chain driver_1403a0714

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a0714` |
| seed | `0xd79b6a520eb56909` |
| insns_emulated | `3295` |
| expected_insns | `880` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x152abe79db8fb1c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 839 |
| raw mem_writes | 5795 |
| stmts after lifting | 2012 |
| constant-only writes before fold | 1092 |
| constant-only writes after fold  | 1092 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 544 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.85 |

## Final register state (meta.final_regs)

```
   rax = 0x152abe79db8e8ba
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x152abe79db8fb1e
```

## CSE common sub-expressions

```
    t1 = (v2844 - v2840)
    t2 = (v2854 - v2798)
    t3 = (v2864 + v2856)
    t4 = (v2910 - v2874)
    t5 = (v2926 + v2918)
    t6 = (v2798 + v2840)
    t7 = (v2940 + v2874)
    t8 = (v2846 - v2966)
    t9 = (v2981 + v2973)
   t10 = (v3015 - v2991)
   t11 = (v3031 + v3023)
   t12 = (v2966 + v2840)
   t13 = (v3045 + v2991)
   t14 = (v3623 ^ v3621)
   t15 = (v3625 * v3621)
   t16 = (v3636 >> 0x3c)
   t17 = (v3645 >> 0x20)
   t18 = (v3647 >> (zext<64>(extract<7:0>(v3638)) & 0x3f))
   t19 = (v3654 ^ v3632)
   t20 = (v3673 * v3621)
   t21 = (v3688 ^ v3686)
   t22 = (v3690 * v3686)
   t23 = (v3701 >> 0x3c)
   t24 = (v3710 >> 0x20)
   t25 = (v3712 >> (zext<64>(extract<7:0>(v3703)) & 0x3f))
   t26 = (v3728 ^ v3726)
   t27 = (v3730 * v3726)
   t28 = (v3741 >> 0x3c)
   t29 = (v3750 >> 0x20)
   t30 = (v3752 >> (zext<64>(extract<7:0>(v3743)) & 0x3f))
   t31 = (v3719 ^ v3697)
   t32 = (v3766 * v3686)
   t33 = (v3759 ^ v3737)
   t34 = (v3777 * v3726)
   t35 = (v3684 ^ v3773)
   t36 = (v3806 + v3788)
   t37 = (v3784 ^ v3773)
   t38 = (v3823 ^ v3816)
   t39 = concat(0x0, ((v3837 == 0) ? 0x1 : 0x0))
   t40 = (v3865 ^ v3852)
   t41 = (v3867 * v3852)
   t42 = (v3878 >> 0x3c)
   t43 = (v3887 >> 0x20)
   t44 = (v3889 >> (zext<64>(extract<7:0>(v3880)) & 0x3f))
   t45 = (v3896 ^ v3874)
   t46 = (v3903 * v3852)
   t47 = (v3910 ^ v3773)
   t48 = (v3921 ^ v3914)
   t49 = concat(0x0, ((v3935 == 0) ? 0x1 : 0x0))
   t50 = (v3930 | v3832)
   t51 = concat(0x0, ((v3962 == 1) ? 0x1 : 0x0))
   t52 = (v3619 ^ v3966)
   t53 = (v3968 * v3966)
   t54 = (v3979 >> 0x3c)
   t55 = (v3988 >> 0x20)
   t56 = (v3990 >> (zext<64>(extract<7:0>(v3981)) & 0x3f))
   t57 = (v3997 ^ v3975)
   t58 = (v4004 * v3966)
   t59 = (v4011 ^ v3773)
   t60 = concat(0x0, ((v4037 == 0) ? 0x1 : 0x0))
   t61 = concat(0x0, ((v4037 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v4192)
   t63 = (v3808 * v4200)
   t64 = (v4530 - v4502)
   t65 = (v4540 + v4502)
   t66 = (v4677 - v4669)
   t67 = (v4687 + v4679)
   t68 = (v4711 ^ v4709)
   t69 = (v4713 * v4709)
   t70 = (v4724 >> 0x3c)
   t71 = (v4733 >> 0x20)
   t72 = (v4735 >> (zext<64>(extract<7:0>(v4726)) & 0x3f))
   t73 = (v4751 ^ v4749)
   t74 = (v4753 * v4749)
   t75 = (v4764 >> 0x3c)
   t76 = (v4773 >> 0x20)
   t77 = (v4775 >> (zext<64>(extract<7:0>(v4766)) & 0x3f))
   t78 = (v4742 ^ v4720)
   t79 = (v4789 * v4709)
   t80 = (v4782 ^ v4760)
   t81 = (v4800 * v4749)
   t82 = (v4796 ^ v4807)
   t83 = (v4818 ^ v4811)
   t84 = (v4829 ^ v4827)
   t85 = (v4831 * v4827)
   t86 = (v4842 >> 0x3c)
   t87 = (v4851 >> 0x20)
   t88 = (v4853 >> (zext<64>(extract<7:0>(v4844)) & 0x3f))
   t89 = (v4860 ^ v4838)
   t90 = (v4867 * v4827)
   t91 = (v4874 ^ v4807)
   t92 = (v4885 ^ v4878)
   t93 = (v4905 - v4701)
   t94 = (v4887 | v4820)
   t95 = concat(0x311643, ((v4937 == 1) ? 0x1 : 0x0))
   t96 = (v4943 ^ v4941)
   t97 = (v4945 * v4941)
   t98 = (v4956 >> 0x3c)
   t99 = (v4965 >> 0x20)
  t100 = (v4967 >> (zext<64>(extract<7:0>(v4958)) & 0x3f))
  t101 = concat(0x311643, (((v4937 == 1) ? 0x1 : 0x0) & 0x1))
  t102 = (v4974 ^ v4952)
  t103 = (v4988 * v4941)
  t104 = (v4995 ^ v4807)
  t105 = concat(0x0, ((v5021 == 1) ? 0x1 : 0x0))
  t106 = (v4130 ^ v5025)
  t107 = (v5027 * v5025)
  t108 = (v5038 >> 0x3c)
  t109 = (v5047 >> 0x20)
  t110 = (v5049 >> (zext<64>(extract<7:0>(v5040)) & 0x3f))
  t111 = zext<?>(v5064)
  t112 = zext<?>(v5067)
  t113 = (v5056 ^ v5034)
  t114 = (v5088 * v5025)
  t115 = (v5095 ^ v4807)
  t116 = (v5099 - v4701)
  t117 = (v5106 - v4928)
  t118 = (v5122 + v5114)
  t119 = (v5124 * v5075)
  t120 = (v4928 + v5391)
  t121 = (v5408 + v4701)
  t122 = (v5418 - v5410)
  t123 = (v5478 * v5474)
  t124 = (v5480 + v4089)
  t125 = (v5559 - v4701)
  t126 = (v5561 - v4928)
  t127 = (v5569 - v5391)
  t128 = (v5593 + v5585)
  t129 = (v5410 + v4050)
  t130 = (v5619 + v5611)
  t131 = (v5669 * v5476)
  t132 = (v5693 * v5476)
  t133 = (v5746 | v5724)
  t134 = (v5671 + v5776)
  t135 = (v5700 - v5776)
  t136 = (v5484 - v5776)
  t137 = (v5804 * v5718)
  t138 = (v5780 + v5806)
  t139 = (v5796 - v5806)
  t140 = (v5788 - v5806)
  t141 = (v5930 * v5932)
  t142 = (v6045 | v4175)
  t143 = (v6054 | v6047)
  t144 = (v6063 * v5894)
  t145 = (v6077 | v6069)
  t146 = (v6102 + v6065)
  t147 = (v6065 - v6123)
  t148 = (v6146 + v6138)
  t149 = (v6069 | v5718)
  t150 = (v6171 | v5967)
  t151 = (v6185 * v6178)
  t152 = -(v6187)
  t153 = (v5957 - v6187)
  t154 = (v6262 * v6264)
  t155 = (v6293 * v5762)
  t156 = (v6299 + v6295)
  t157 = (v6301 * v2792)
  t158 = (v6335 - v6328)
  t159 = (v6345 + v6337)
  t160 = (v6364 * v6347)
  t161 = (v6370 - v6366)
  t162 = (v6386 + v6378)
  t163 = (v6347 - v6366)
  t164 = (v6366 + v6328)
  t165 = (v6432 + v6424)
  t166 = (v6511 * v6497)
  t167 = (v6489 + v6513)
  t168 = (v6517 - v6513)
  t169 = (v6572 * v5894)
  t170 = (v6622 * v6614)
  t171 = -(v6624)
  t172 = (v6614 - v6624)
  t173 = (v6705 | v6707)
  t174 = (v6709 | v6716)
  t175 = (v6178 * v6814)
  t176 = -(v6822)
  t177 = (v6814 - v6822)
  t178 = (v6897 + v6895)
  t179 = (v6901 - v6899)
  t180 = (v6915 - v6895)
  t181 = (v6917 - v6911)
  t182 = (v6933 + v6925)
  t183 = (v6911 + v6899)
  t184 = (v6951 + v6943)
  t185 = (v6138 - v7042)
  t186 = (v7052 + v7044)
  t187 = (v7054 * v6716)
  t188 = (v7044 - v7062)
  t189 = (v7074 + v7066)
  t190 = (v7096 + v7088)
  t191 = (v6574 + v3521)
  t192 = (v7110 + v6123)
  t193 = (v7118 + v7042)
  t194 = (v7126 + v7062)
  t195 = (v7158 + v7150)
  t196 = (v7160 + v5635)
  t197 = extract<63:56>(v2048)
  t198 = extract<55:48>(v2048)
  t199 = extract<47:40>(v2048)
  t200 = extract<39:32>(v2048)
  t201 = extract<31:24>(v2048)
  t202 = extract<23:16>(v2048)
  t203 = extract<15:8>(v2048)
  t204 = extract<63:56>(v2050)
  t205 = extract<55:48>(v2050)
  t206 = extract<47:40>(v2050)
  t207 = extract<39:32>(v2050)
  t208 = extract<31:24>(v2050)
  t209 = extract<23:16>(v2050)
  t210 = extract<15:8>(v2050)
  t211 = extract<63:56>(v2054)
  t212 = extract<55:48>(v2054)
  t213 = extract<47:40>(v2054)
  t214 = extract<39:32>(v2054)
  t215 = extract<31:24>(v2054)
  t216 = extract<23:16>(v2054)
  t217 = extract<15:8>(v2054)
  t218 = extract<63:56>(v2058)
  t219 = extract<55:48>(v2058)
  t220 = extract<47:40>(v2058)
  t221 = extract<39:32>(v2058)
  t222 = extract<31:24>(v2058)
  t223 = extract<23:16>(v2058)
  t224 = extract<15:8>(v2058)
  t225 = extract<63:56>(v2056)
  t226 = extract<55:48>(v2056)
  t227 = extract<47:40>(v2056)
  t228 = extract<39:32>(v2056)
  t229 = extract<31:24>(v2056)
  t230 = extract<23:16>(v2056)
  t231 = extract<15:8>(v2056)
  t232 = extract<63:56>(v2051)
  t233 = extract<55:48>(v2051)
  t234 = extract<47:40>(v2051)
  t235 = extract<39:32>(v2051)
  t236 = extract<31:24>(v2051)
  t237 = extract<23:16>(v2051)
  t238 = extract<15:8>(v2051)
  t239 = extract<63:56>(v2053)
  t240 = extract<55:48>(v2053)
  t241 = extract<47:40>(v2053)
  t242 = extract<39:32>(v2053)
  t243 = extract<31:24>(v2053)
  t244 = extract<23:16>(v2053)
  t245 = extract<15:8>(v2053)
  t246 = extract<63:56>(v2055)
  t247 = extract<55:48>(v2055)
  t248 = extract<47:40>(v2055)
  t249 = extract<39:32>(v2055)
  t250 = extract<31:24>(v2055)
  t251 = extract<23:16>(v2055)
  t252 = extract<15:8>(v2055)
  t253 = extract<63:56>(v2057)
  t254 = extract<55:48>(v2057)
  t255 = extract<47:40>(v2057)
  t256 = extract<39:32>(v2057)
  t257 = extract<31:24>(v2057)
  t258 = extract<23:16>(v2057)
  t259 = extract<15:8>(v2057)
  t260 = extract<63:56>(v2403)
  t261 = extract<55:48>(v2403)
  t262 = extract<47:40>(v2403)
  t263 = extract<39:32>(v2403)
  t264 = extract<31:24>(v2403)
  t265 = extract<23:16>(v2403)
  t266 = extract<15:8>(v2403)
  t267 = extract<63:56>(v2059)
  t268 = extract<55:48>(v2059)
  t269 = extract<47:40>(v2059)
  t270 = extract<39:32>(v2059)
  t271 = extract<31:24>(v2059)
  t272 = extract<23:16>(v2059)
  t273 = extract<15:8>(v2059)
  t274 = extract<63:56>(v2049)
  t275 = extract<55:48>(v2049)
  t276 = extract<47:40>(v2049)
  t277 = extract<39:32>(v2049)
  t278 = extract<31:24>(v2049)
  t279 = extract<23:16>(v2049)
  t280 = extract<15:8>(v2049)
  t281 = extract<63:56>(v3788)
  t282 = extract<55:48>(v3788)
  t283 = extract<47:40>(v3788)
  t284 = extract<39:32>(v3788)
  t285 = extract<31:24>(v3788)
  t286 = extract<23:16>(v3788)
  t287 = extract<15:8>(v3788)
  t288 = extract<63:56>(v3619)
  t289 = extract<55:48>(v3619)
  t290 = extract<47:40>(v3619)
  t291 = extract<39:32>(v3619)
  t292 = extract<31:24>(v3619)
  t293 = extract<23:16>(v3619)
  t294 = extract<15:8>(v3619)
  t295 = (v4015 - v4022)
  t296 = extract<63:56>(v4063)
  t297 = extract<55:48>(v4063)
  t298 = extract<47:40>(v4063)
  t299 = extract<39:32>(v4063)
  t300 = extract<31:24>(v4063)
  t301 = extract<23:16>(v4063)
  t302 = extract<15:8>(v4063)
  t303 = extract<63:56>(v4076)
  t304 = extract<55:48>(v4076)
  t305 = extract<47:40>(v4076)
  t306 = extract<39:32>(v4076)
  t307 = extract<31:24>(v4076)
  t308 = extract<23:16>(v4076)
  t309 = extract<15:8>(v4076)
  t310 = extract<63:56>(v4091)
  t311 = extract<55:48>(v4091)
  t312 = extract<47:40>(v4091)
  t313 = extract<39:32>(v4091)
  t314 = extract<31:24>(v4091)
  t315 = extract<23:16>(v4091)
  t316 = extract<15:8>(v4091)
  t317 = extract<63:56>(v4104)
  t318 = extract<55:48>(v4104)
  t319 = extract<47:40>(v4104)
  t320 = extract<39:32>(v4104)
  t321 = extract<31:24>(v4104)
  t322 = extract<23:16>(v4104)
  t323 = extract<15:8>(v4104)
  t324 = extract<63:56>(v4132)
  t325 = extract<55:48>(v4132)
  t326 = extract<47:40>(v4132)
  t327 = extract<39:32>(v4132)
  t328 = extract<31:24>(v4132)
  t329 = extract<23:16>(v4132)
  t330 = extract<15:8>(v4132)
  t331 = (extract<31:0>(v4190) & extract<31:0>(v3964))
  t332 = extract<63:56>(v4193)
  t333 = extract<55:48>(v4193)
  t334 = extract<47:40>(v4193)
  t335 = extract<39:32>(v4193)
  t336 = extract<31:24>(v4192)
  t337 = extract<23:16>(v4192)
  t338 = extract<15:8>(v4192)
  t339 = (v4999 - v5006)
  t340 = (((v4937 == 1) ? 0x1 : 0x0) & 0x1)
  t341 = zext<?>(v5063)
  t342 = (extract<31:0>(v5023) & v5064)
  t343 = extract<63:56>(v5068)
  t344 = extract<55:48>(v5068)
  t345 = extract<47:40>(v5068)
  t346 = extract<39:32>(v5068)
  t347 = extract<31:24>(v5067)
  t348 = extract<23:16>(v5067)
  t349 = extract<15:8>(v5067)
  t350 = extract<63:56>(v5635)
  t351 = extract<55:48>(v5635)
  t352 = extract<47:40>(v5635)
  t353 = extract<39:32>(v5635)
  t354 = extract<31:24>(v5635)
  t355 = extract<23:16>(v5635)
  t356 = extract<15:8>(v5635)
  t357 = extract<63:56>(v5724)
  t358 = extract<55:48>(v5724)
  t359 = extract<47:40>(v5724)
  t360 = extract<39:32>(v5724)
  t361 = extract<63:56>(v5643)
  t362 = extract<55:48>(v5643)
  t363 = extract<47:40>(v5643)
  t364 = extract<39:32>(v5643)
  t365 = extract<31:24>(v5643)
  t366 = extract<23:16>(v5643)
  t367 = extract<15:8>(v5643)
  t368 = extract<63:56>(v5858)
  t369 = extract<55:48>(v5858)
  t370 = extract<47:40>(v5858)
  t371 = extract<39:32>(v5858)
  t372 = extract<31:24>(v5858)
  t373 = extract<23:16>(v5858)
  t374 = extract<15:8>(v5858)
  t375 = extract<63:56>(v5938)
  t376 = extract<55:48>(v5938)
  t377 = extract<47:40>(v5938)
  t378 = extract<39:32>(v5938)
  t379 = extract<31:24>(v5938)
  t380 = extract<23:16>(v5938)
  t381 = extract<15:8>(v5938)
  t382 = extract<63:56>(v6084)
  t383 = extract<55:48>(v6084)
  t384 = extract<47:40>(v6084)
  t385 = extract<39:32>(v6084)
  t386 = extract<31:24>(v6084)
  t387 = extract<23:16>(v6084)
  t388 = extract<15:8>(v6084)
  t389 = extract<63:56>(v6123)
  t390 = extract<55:48>(v6123)
  t391 = extract<47:40>(v6123)
  t392 = extract<39:32>(v6123)
  t393 = extract<31:24>(v6123)
  t394 = extract<23:16>(v6123)
  t395 = extract<15:8>(v6123)
  t396 = extract<63:56>(v6156)
  t397 = extract<55:48>(v6156)
  t398 = extract<47:40>(v6156)
  t399 = extract<39:32>(v6156)
  t400 = extract<31:24>(v6156)
  t401 = extract<23:16>(v6156)
  t402 = extract<15:8>(v6156)
  t403 = extract<63:56>(v6241)
  t404 = extract<55:48>(v6241)
  t405 = extract<47:40>(v6241)
  t406 = extract<39:32>(v6241)
  t407 = extract<31:24>(v6241)
  t408 = extract<23:16>(v6241)
  t409 = extract<15:8>(v6241)
  t410 = extract<63:56>(v6274)
  t411 = extract<55:48>(v6274)
  t412 = extract<47:40>(v6274)
  t413 = extract<39:32>(v6274)
  t414 = extract<31:24>(v6274)
  t415 = extract<23:16>(v6274)
  t416 = extract<15:8>(v6274)
  t417 = extract<63:56>(v6309)
  t418 = extract<55:48>(v6309)
  t419 = extract<47:40>(v6309)
  t420 = extract<39:32>(v6309)
  t421 = extract<31:24>(v6309)
  t422 = extract<23:16>(v6309)
  t423 = extract<15:8>(v6309)
  t424 = extract<63:56>(v6446)
  t425 = extract<55:48>(v6446)
  t426 = extract<47:40>(v6446)
  t427 = extract<39:32>(v6446)
  t428 = extract<31:24>(v6446)
  t429 = extract<23:16>(v6446)
  t430 = extract<15:8>(v6446)
  t431 = extract<63:56>(v6545)
  t432 = extract<55:48>(v6545)
  t433 = extract<47:40>(v6545)
  t434 = extract<39:32>(v6545)
  t435 = extract<31:24>(v6545)
  t436 = extract<23:16>(v6545)
  t437 = extract<15:8>(v6545)
  t438 = extract<63:56>(v6676)
  t439 = extract<55:48>(v6676)
  t440 = extract<47:40>(v6676)
  t441 = extract<39:32>(v6676)
  t442 = extract<31:24>(v6676)
  t443 = extract<23:16>(v6676)
  t444 = extract<15:8>(v6676)
  t445 = extract<63:56>(v6876)
  t446 = extract<55:48>(v6876)
  t447 = extract<47:40>(v6876)
  t448 = extract<39:32>(v6876)
  t449 = extract<31:24>(v6876)
  t450 = extract<23:16>(v6876)
  t451 = extract<15:8>(v6876)
  t452 = extract<63:56>(v6965)
  t453 = extract<55:48>(v6965)
  t454 = extract<47:40>(v6965)
  t455 = extract<39:32>(v6965)
  t456 = extract<31:24>(v6965)
  t457 = extract<23:16>(v6965)
  t458 = extract<15:8>(v6965)
  t459 = extract<7:0>(v7236)
  t460 = (0x2 * extract<7:0>(v7236))
  t461 = (0x3 * extract<7:0>(v7236))
  t462 = (0x4 * extract<7:0>(v7236))
  t463 = (0x5 * extract<7:0>(v7236))
  t464 = (0x6 * extract<7:0>(v7236))
  t465 = (0x7 * extract<7:0>(v7236))
  t466 = (0x8 * extract<7:0>(v7236))
  t467 = (0x9 * extract<7:0>(v7236))
  t468 = (0xa * extract<7:0>(v7236))
  t469 = (0xb * extract<7:0>(v7236))
  t470 = (0xc * extract<7:0>(v7236))
  t471 = (0xd * extract<7:0>(v7236))
  t472 = (0xe * extract<7:0>(v7236))
  t473 = (0xf * extract<7:0>(v7236))
  t474 = (0x10 * extract<7:0>(v7236))
  t475 = (0x11 * extract<7:0>(v7236))
  t476 = (0x12 * extract<7:0>(v7236))
  t477 = (0x13 * extract<7:0>(v7236))
  t478 = (0x14 * extract<7:0>(v7236))
  t479 = (0x15 * extract<7:0>(v7236))
  t480 = (0x16 * extract<7:0>(v7236))
  t481 = (0x17 * extract<7:0>(v7236))
  t482 = (0x18 * extract<7:0>(v7236))
  t483 = (0x19 * extract<7:0>(v7236))
  t484 = (0x1a * extract<7:0>(v7236))
  t485 = (0x1b * extract<7:0>(v7236))
  t486 = (0x1c * extract<7:0>(v7236))
  t487 = (0x1d * extract<7:0>(v7236))
  t488 = (0x1e * extract<7:0>(v7236))
  t489 = (0x1f * extract<7:0>(v7236))
  t490 = (0x20 * extract<7:0>(v7236))
  t491 = (0x21 * extract<7:0>(v7236))
  t492 = (0x22 * extract<7:0>(v7236))
  t493 = (0x23 * extract<7:0>(v7236))
  t494 = (0x24 * extract<7:0>(v7236))
  t495 = (0x25 * extract<7:0>(v7236))
  t496 = (0x26 * extract<7:0>(v7236))
  t497 = (0x27 * extract<7:0>(v7236))
  t498 = (0x28 * extract<7:0>(v7236))
  t499 = (0x29 * extract<7:0>(v7236))
  t500 = (0x2a * extract<7:0>(v7236))
  t501 = (0x2b * extract<7:0>(v7236))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400ada19: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140aef9dc: mov rbp, rsp
    rbp = v2770;

    // 0x140aef9e6: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140aef9ee: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140aefa26: mov r9, rdx
    r9 = v2836;

    // 0x140aefa29: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140aefa38: mov rdx, rax
    rdx = v2842;

    // 0x140aefa3b: sub rdx, rcx
    rdx = t1;

    // 0x140aefa3e: mov rdi, rdx
    rdi = v2846;

    // 0x140aefa41: sub rdi, rsi
    rdi = t2;

    // 0x140aefa4e: add r8, rdi
    r8 = t3;

    // 0x140aefa51: imul r8, r9
    r8 = v2866;

    // 0x140aefa55: mov r14, r9
    r14 = v2838;

    // 0x140aefa6c: mov rbx, r9
    rbx = v2897;

    // 0x140aefa7f: sub rdi, r8
    rdi = t4;

    // 0x140aefa8c: add r9, rdi
    r9 = t5;

    // 0x140aefa93: add rsi, rcx
    rsi = t6;

    // 0x140aefa96: add rsi, r8
    rsi = t7;

    // 0x140aefa99: add rsi, r9
    rsi = v2948;

    // 0x140aefaa9: sub rdx, rdi
    rdx = t8;

    // 0x140aefab6: add r8, rdx
    r8 = t9;

    // 0x140aefab9: imul r8, r14
    r8 = v2983;

    // 0x140aefad1: sub rdx, r8
    rdx = t10;

    // 0x140aefade: add r9, rdx
    r9 = t11;

    // 0x140aefae5: add rdi, rcx
    rdi = t12;

    // 0x140aefae8: add rdi, r8
    rdi = t13;

    // 0x140aefaeb: add rdi, r9
    rdi = v3053;

    // 0x140aefafb: mov r8, r10
    r8 = v2792;

    // 0x140aefb18: imul r10, r14
    r10 = v3109;

    // 0x140aefb4e: imul rcx, rdx
    rcx = v3167;

    // 0x140aefb52: mov r15, rdx
    r15 = v3138;

    // 0x140aefb79: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140aefb97: mov r9, rcx
    r9 = v3245;

    // 0x140aefbb4: mov r13, rbx
    r13 = v2899;

    // 0x140aefbbb: add r10, rax
    r10 = v3237;

    // 0x140aefbcf: add r8, rax
    r8 = v3344;

    // 0x140aefbd2: add rdx, r8
    rdx = v3348;

    // 0x140aefbe2: add rax, rax
    rax = v3366;

    // 0x140aefbef: lea rcx, [rdx + r8]
    rcx = v3381;

    // 0x140aefbf3: mov r9, rcx
    r9 = v3383;

    // 0x140aefbf6: sub rcx, rax
    rcx = v3383;

    // 0x140aefc06: mov rbx, r11
    rbx = v2794;

    // 0x140aefc1a: mov r14, rdx
    r14 = v3356;

    // 0x140aefc4d: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140aefc5f: mov rdx, r14
    rdx = v3503;

    // 0x140aefc82: imul r8, r15
    r8 = v3554;

    // 0x140aefca6: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140aefcb5: mov r9, rdx
    r9 = v3619;

    // 0x140aefcb8: xor r9, r8
    r9 = t14;

    // 0x140aefcbb: imul r9, r8
    r9 = t15;

    // 0x140aefcbf: mov rcx, r9
    rcx = v3632;

    // 0x140aefcc2: shr rcx, 0x3c
    rcx = t16;

    // 0x140aefcc6: mov r11, r9
    r11 = v3632;

    // 0x140aefcc9: shr r11, 0x20
    r11 = t17;

    // 0x140aefccd: shr r11, cl
    r11 = t18;

    // 0x140aefcd4: add r15, rax
    r15 = v3611;

    // 0x140aefcd7: xor r11, r9
    r11 = t19;

    // 0x140aefcda: imul r11, r8
    r11 = t20;

    // 0x140aefcde: mov r13, r11
    r13 = v3680;

    // 0x140aefceb: mov r9, rdx
    r9 = v3619;

    // 0x140aefcee: xor r9, r8
    r9 = t21;

    // 0x140aefcf1: imul r9, r8
    r9 = t22;

    // 0x140aefcf5: mov rcx, r9
    rcx = v3697;

    // 0x140aefcf8: shr rcx, 0x3c
    rcx = t23;

    // 0x140aefcfc: mov rax, r9
    rax = v3697;

    // 0x140aefcff: shr rax, 0x20
    rax = t24;

    // 0x140aefd03: shr rax, cl
    rax = t25;

    // 0x140aefd10: mov rbx, rdx
    rbx = v3619;

    // 0x140aefd13: xor rbx, r11
    rbx = t26;

    // 0x140aefd16: imul rbx, r11
    rbx = t27;

    // 0x140aefd1a: mov rcx, rbx
    rcx = v3737;

    // 0x140aefd1d: shr rcx, 0x3c
    rcx = t28;

    // 0x140aefd21: mov r14, rbx
    r14 = v3737;

    // 0x140aefd24: shr r14, 0x20
    r14 = t29;

    // 0x140aefd28: shr r14, cl
    r14 = t30;

    // 0x140aefd2b: xor rax, r9
    rax = t31;

    // 0x140aefd2e: imul rax, r8
    rax = t32;

    // 0x140aefd32: xor r14, rbx
    r14 = t33;

    // 0x140aefd35: imul r14, r11
    r14 = t34;

    // 0x140aefd39: xor r13, rax
    r13 = t35;

    // 0x140aefd4d: add r9, r13
    r9 = t36;

    // 0x140aefd50: xor r14, rax
    r14 = t37;

    // 0x140aefd5f: xor r8, r14
    r8 = t38;

    // 0x140aefd62: setne cl
    rcx = t39;

    // 0x140aefd7a: mov rbx, rdx
    rbx = v3619;

    // 0x140aefd7d: xor rbx, r11
    rbx = t40;

    // 0x140aefd80: imul rbx, r11
    rbx = t41;

    // 0x140aefd84: mov rcx, rbx
    rcx = v3874;

    // 0x140aefd87: shr rcx, 0x3c
    rcx = t42;

    // 0x140aefd8b: mov r14, rbx
    r14 = v3874;

    // 0x140aefd8e: shr r14, 0x20
    r14 = t43;

    // 0x140aefd92: shr r14, cl
    r14 = t44;

    // 0x140aefd95: xor r14, rbx
    r14 = t45;

    // 0x140aefd98: imul r14, r11
    r14 = t46;

    // 0x140aefd9c: xor r14, rax
    r14 = t47;

    // 0x140aefdac: xor rcx, r14
    rcx = t48;

    // 0x140aefdaf: setne r11b
    r11 = t49;

    // 0x140aefdb9: or rcx, r8
    rcx = t50;

    // 0x140aefdbc: sete bl
    rbx = t51;

    // 0x140aefdc9: xor rdx, r8
    rdx = t52;

    // 0x140aefdcc: imul rdx, r8
    rdx = t53;

    // 0x140aefdd0: mov rcx, rdx
    rcx = v3975;

    // 0x140aefdd3: shr rcx, 0x3c
    rcx = t54;

    // 0x140aefdd7: mov r14, rdx
    r14 = v3975;

    // 0x140aefdda: shr r14, 0x20
    r14 = t55;

    // 0x140aefdde: shr r14, cl
    r14 = t56;

    // 0x140aefde1: xor r14, rdx
    r14 = t57;

    // 0x140aefde4: imul r14, r8
    r14 = t58;

    // 0x140aefde8: xor r14, rax
    r14 = t59;

    // 0x140aefdfe: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140aefe06: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140aefe12: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140aefe20: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140aefe2f: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140aefe4d: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140aefe55: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140aefe8b: setne dl
    rdx = t60;

    // 0x140aefe9a: sete cl
    rcx = t61;

    // 0x140aefe9d: and ecx, ebx
    rcx = t62;

    // 0x140aefe9f: mov r12, rcx
    r12 = v4193;

    // 0x140aefeb3: mov rdi, r8
    rdi = v4089;

    // 0x140aefebd: mov rcx, rdi
    rcx = v4224;

    // 0x140aefec4: mov rsi, rdi
    rsi = v4224;

    // 0x140aefedb: mov r14, r8
    r14 = v4089;

    // 0x140aefee5: mov rcx, r14
    rcx = v4271;

    // 0x140aefeec: mov rdi, r14
    rdi = v4271;

    // 0x140aeff0e: mov rbx, r8
    rbx = v4089;

    // 0x140aeff18: mov rcx, rbx
    rcx = v4333;

    // 0x140aeff1f: mov r14, rbx
    r14 = v4333;

    // 0x140aeff54: mov r14, rcx
    r14 = v4402;

    // 0x140aeff68: mov r11, r8
    r11 = v4089;

    // 0x140aeff72: mov rcx, r11
    rcx = v4433;

    // 0x140aeff79: mov rbx, r11
    rbx = v4433;

    // 0x140aeff9a: mov rsi, rcx
    rsi = v4482;

    // 0x140aeffa4: imul r9, r12
    r9 = t63;

    // 0x140aeffa8: mov r13, qword ptr [rbp - 0x68]
    r13 = v2794;

    // 0x140aeffaf: mov r12, qword ptr [rbp - 8]
    r12 = v2878;

    // 0x140aeffc4: sub r11, r9
    r11 = t64;

    // 0x140aeffc7: imul r11, rcx
    r11 = v4532;

    // 0x140aeffcb: mov rcx, r14
    rcx = v4409;

    // 0x140aeffe3: mov r14, r8
    r14 = v4089;

    // 0x140aeffed: mov rcx, r14
    rcx = v4580;

    // 0x140aefff4: mov rsi, r14
    rsi = v4580;

    // 0x140af0024: add r11, r9
    r11 = t65;

    // 0x140af0027: mov rcx, rsi
    rcx = v4651;

    // 0x140af002a: sub rcx, r11
    rcx = t66;

    // 0x140af0037: add r12, rcx
    r12 = t67;

    // 0x140af003e: add r12, r11
    r12 = v4669;

    // 0x140af004b: mov r11, rax
    r11 = v4130;

    // 0x140af004e: xor r11, r10
    r11 = t68;

    // 0x140af0051: imul r11, r10
    r11 = t69;

    // 0x140af0055: mov rcx, r11
    rcx = v4720;

    // 0x140af0058: shr rcx, 0x3c
    rcx = t70;

    // 0x140af005c: mov rdi, r11
    rdi = v4720;

    // 0x140af005f: shr rdi, 0x20
    rdi = t71;

    // 0x140af0063: shr rdi, cl
    rdi = t72;

    // 0x140af0070: mov r14, rax
    r14 = v4130;

    // 0x140af0073: xor r14, rbx
    r14 = t73;

    // 0x140af0076: imul r14, rbx
    r14 = t74;

    // 0x140af007a: mov rcx, r14
    rcx = v4760;

    // 0x140af007d: shr rcx, 0x3c
    rcx = t75;

    // 0x140af0081: mov r9, r14
    r9 = v4760;

    // 0x140af0084: shr r9, 0x20
    r9 = t76;

    // 0x140af0088: shr r9, cl
    r9 = t77;

    // 0x140af008b: xor rdi, r11
    rdi = t78;

    // 0x140af008e: imul rdi, r10
    rdi = t79;

    // 0x140af0092: xor r9, r14
    r9 = t80;

    // 0x140af0095: imul r9, rbx
    r9 = t81;

    // 0x140af0099: xor rdi, r9
    rdi = t82;

    // 0x140af00a6: xor r10, rdi
    r10 = t83;

    // 0x140af00b3: mov r11, rax
    r11 = v4130;

    // 0x140af00b6: xor r11, rdi
    r11 = t84;

    // 0x140af00b9: imul r11, rdi
    r11 = t85;

    // 0x140af00bd: mov rcx, r11
    rcx = v4838;

    // 0x140af00c0: shr rcx, 0x3c
    rcx = t86;

    // 0x140af00c4: mov rbx, r11
    rbx = v4838;

    // 0x140af00c7: shr rbx, 0x20
    rbx = t87;

    // 0x140af00cb: shr rbx, cl
    rbx = t88;

    // 0x140af00ce: xor rbx, r11
    rbx = t89;

    // 0x140af00d1: imul rbx, rdi
    rbx = t90;

    // 0x140af00d5: xor rbx, r9
    rbx = t91;

    // 0x140af00e2: xor rcx, rbx
    rcx = t92;

    // 0x140af00e8: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3138;

    // 0x140af00f8: sub rdi, r12
    rdi = t93;

    // 0x140af0102: imul rdi, rsi
    rdi = v4907;

    // 0x140af0106: or rcx, r10
    rcx = t94;

    // 0x140af0109: sete bl
    rbx = t95;

    // 0x140af0116: mov r11, rax
    r11 = v4130;

    // 0x140af0119: xor r11, r10
    r11 = t96;

    // 0x140af011c: imul r11, r10
    r11 = t97;

    // 0x140af0120: mov rcx, r11
    rcx = v4952;

    // 0x140af0123: shr rcx, 0x3c
    rcx = t98;

    // 0x140af0127: mov r14, r11
    r14 = v4952;

    // 0x140af012a: shr r14, 0x20
    r14 = t99;

    // 0x140af012e: shr r14, cl
    r14 = t100;

    // 0x140af0131: and bl, dl
    rbx = t101;

    // 0x140af0133: xor r14, r11
    r14 = t102;

    // 0x140af0136: imul r14, r10
    r14 = t103;

    // 0x140af013a: xor r14, r9
    r14 = t104;

    // 0x140af014c: sete dl
    rdx = t105;

    // 0x140af0159: xor rax, r10
    rax = t106;

    // 0x140af015c: imul rax, r10
    rax = t107;

    // 0x140af0160: mov rcx, rax
    rcx = v5034;

    // 0x140af0163: shr rcx, 0x3c
    rcx = t108;

    // 0x140af0167: mov r11, rax
    r11 = v5034;

    // 0x140af016a: shr r11, 0x20
    r11 = t109;

    // 0x140af016e: shr r11, cl
    r11 = t110;

    // 0x140af0171: movzx ecx, bl
    rcx = t111;

    // 0x140af0174: and edx, ecx
    rdx = t112;

    // 0x140af0176: mov rsi, rdx
    rsi = v5068;

    // 0x140af017d: xor r11, rax
    r11 = t113;

    // 0x140af0180: imul r11, r10
    r11 = t114;

    // 0x140af0184: xor r11, r9
    r11 = t115;

    // 0x140af0187: sub r11, r12
    r11 = t116;

    // 0x140af018a: sub r11, rdi
    r11 = t117;

    // 0x140af0197: add rdx, r11
    rdx = t118;

    // 0x140af01a4: mov r11, r8
    r11 = v4089;

    // 0x140af01ae: mov rcx, r11
    rcx = v5143;

    // 0x140af01b5: mov r10, r11
    r10 = v5143;

    // 0x140af01c9: mov r15, r8
    r15 = v4089;

    // 0x140af01d3: mov rcx, r15
    rcx = v5183;

    // 0x140af01da: mov rbx, r15
    rbx = v5183;

    // 0x140af020c: mov r11, r8
    r11 = v4089;

    // 0x140af0216: mov rcx, r11
    rcx = v5261;

    // 0x140af021d: mov r14, r11
    r14 = v5261;

    // 0x140af0248: mov r14, r8
    r14 = v4089;

    // 0x140af0252: mov rcx, r14
    rcx = v5328;

    // 0x140af0259: mov r15, r14
    r15 = v5328;

    // 0x140af027d: imul rdx, rsi
    rdx = t119;

    // 0x140af0281: mov rax, qword ptr [rbp - 0x18]
    rax = v2899;

    // 0x140af028b: mov r14, r13
    r14 = v4506;

    // 0x140af028e: lea r10, [rdi + rdx]
    r10 = t120;

    // 0x140af0292: add r10, r12
    r10 = t121;

    // 0x140af029f: sub r13, r10
    r13 = t122;

    // 0x140af02c9: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4063;

    // 0x140af02d0: mov r15, rsi
    r15 = v5476;

    // 0x140af02d3: imul r15, r9
    r15 = t123;

    // 0x140af02d7: add r15, r8
    r15 = t124;

    // 0x140af02eb: mov rcx, r8
    rcx = v5501;

    // 0x140af02f2: mov r11, r8
    r11 = v5501;

    // 0x140af030d: mov rax, r11
    rax = v5541;

    // 0x140af0310: sub rax, r12
    rax = t125;

    // 0x140af0313: sub rax, rdi
    rax = t126;

    // 0x140af0316: sub rax, rdx
    rax = t127;

    // 0x140af0319: sub rax, r13
    rax = v5577;

    // 0x140af0326: add rcx, rax
    rcx = t128;

    // 0x140af0329: add r10, qword ptr [rbp - 0x80]
    r10 = t129;

    // 0x140af032d: add r10, r13
    r10 = v5603;

    // 0x140af033a: add rax, r10
    rax = t130;

    // 0x140af033d: mov r10, qword ptr [rbp - 0x18]
    r10 = v5456;

    // 0x140af0345: add rax, rcx
    rax = v5621;

    // 0x140af0348: mov r8, rax
    r8 = v5635;

    // 0x140af0352: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4482;

    // 0x140af036f: imul rax, rsi
    rax = t131;

    // 0x140af0385: imul r9, rsi
    r9 = t132;

    // 0x140af038d: mov r14, qword ptr [rbp - 0x10]
    r14 = v5068;

    // 0x140af0391: mov r11, r14
    r11 = v5718;

    // 0x140af0394: mov rdi, qword ptr [rbp - 8]
    rdi = v5428;

    // 0x140af0398: or r11, rdi
    r11 = v5720;

    // 0x140af039f: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4915;

    // 0x140af03a3: mov rbx, rsi
    rbx = v5742;

    // 0x140af03a6: or rbx, r10
    rbx = v5744;

    // 0x140af03a9: or rbx, r11
    rbx = t133;

    // 0x140af03af: or rbx, rcx
    rbx = v5753;

    // 0x140af03b2: or rcx, rsi
    rcx = v5742;

    // 0x140af03b5: imul rcx, r15
    rcx = v5484;

    // 0x140af03b9: add rax, rcx
    rax = t134;

    // 0x140af03bc: sub r9, rcx
    r9 = t135;

    // 0x140af03bf: sub r15, rcx
    r15 = t136;

    // 0x140af03c2: mov rcx, r9
    rcx = v5788;

    // 0x140af03c5: imul rcx, r14
    rcx = t137;

    // 0x140af03c9: add rax, rcx
    rax = t138;

    // 0x140af03cc: sub r15, rcx
    r15 = t139;

    // 0x140af03cf: sub r9, rcx
    r9 = t140;

    // 0x140af03d6: add rax, r15
    rax = v5810;

    // 0x140af03d9: sub r9, r15
    r9 = v5826;

    // 0x140af03e0: add r9, rax
    r9 = v5838;

    // 0x140af03e3: mov rax, qword ptr [rbp - 0x60]
    rax = v2673;

    // 0x140af03ee: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4147;

    // 0x140af03f2: mov rax, rdx
    rax = v5890;

    // 0x140af03f5: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4193;

    // 0x140af041c: add r9, rdx
    r9 = v5890;

    // 0x140af041f: mov rax, r8
    rax = v5908;

    // 0x140af0422: sub rax, rdx
    rax = v5920;

    // 0x140af042f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4076;

    // 0x140af0433: imul r15, rdx
    r15 = t141;

    // 0x140af0437: add rdx, rax
    rdx = v5932;

    // 0x140af043e: add r15, rax
    r15 = v5934;

    // 0x140af0441: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4512;

    // 0x140af0445: or rdx, qword ptr [rbp - 0x70]
    rdx = v5965;

    // 0x140af0449: mov rdi, rsi
    rdi = v5894;

    // 0x140af044c: mov rax, qword ptr [rbp - 0x78]
    rax = v3227;

    // 0x140af0454: mov rcx, rdi
    rcx = v5978;

    // 0x140af0477: add r11, rdi
    r11 = v6003;

    // 0x140af047e: sub rdi, r11
    rdi = v6003;

    // 0x140af0481: mov r10, rdi
    r10 = v6019;

    // 0x140af0484: sub r10, rax
    r10 = v6027;

    // 0x140af0487: add r10, qword ptr [rbp - 0x40]
    r10 = v3503;

    // 0x140af048b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3839;

    // 0x140af048f: or rcx, qword ptr [rbp - 0xc0]
    rcx = t142;

    // 0x140af0496: mov rax, qword ptr [rbp - 0x50]
    rax = v3937;

    // 0x140af049a: or rax, rcx
    rax = t143;

    // 0x140af04a7: imul r13, rsi
    r13 = t144;

    // 0x140af04ab: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4915;

    // 0x140af04af: imul r10, rcx
    r10 = v6037;

    // 0x140af04b3: mov r12, qword ptr [rbp - 8]
    r12 = v5428;

    // 0x140af04b7: or rax, r12
    rax = v6056;

    // 0x140af04ba: or rax, rcx
    rax = t145;

    // 0x140af04cb: add rax, r13
    rax = t146;

    // 0x140af04d2: imul rax, rdx
    rax = v6104;

    // 0x140af04da: sub r13, rax
    r13 = t147;

    // 0x140af04e7: add rax, r13
    rax = t148;

    // 0x140af04ea: imul rax, rcx
    rax = v6148;

    // 0x140af04f2: or rcx, r14
    rcx = t149;

    // 0x140af04f5: or rcx, rdx
    rcx = t150;

    // 0x140af04f8: mov rax, qword ptr [rbp - 0x28]
    rax = v5938;

    // 0x140af04fc: imul rax, rcx
    rax = t151;

    // 0x140af0500: add r9, rax
    r9 = v6187;

    // 0x140af0503: sub r8, rax
    r8 = t152;

    // 0x140af0506: sub r15, rax
    r15 = t153;

    // 0x140af050d: add r9, r8
    r9 = v6191;

    // 0x140af0510: sub r15, r8
    r15 = v6207;

    // 0x140af0513: mov r14, qword ptr [rbp - 0x18]
    r14 = v5456;

    // 0x140af051b: add r15, r9
    r15 = v6219;

    // 0x140af051e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2673;

    // 0x140af0530: mov rax, qword ptr [rbp - 0xd8]
    rax = v3619;

    // 0x140af0537: imul r8, rax
    r8 = t154;

    // 0x140af053f: add r8, rax
    r8 = v6264;

    // 0x140af0550: imul r8, rbx
    r8 = t155;

    // 0x140af055e: add r9, r8
    r9 = t156;

    // 0x140af0561: imul r9, qword ptr [rbp - 0x108]
    r9 = t157;

    // 0x140af057a: mov rax, qword ptr [rbp - 0x68]
    rax = v2794;

    // 0x140af0581: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4091;

    // 0x140af0588: sub rbx, r8
    rbx = t158;

    // 0x140af0595: add r9, rbx
    r9 = t159;

    // 0x140af05a5: mov r15, rcx
    r15 = v6178;

    // 0x140af05a8: imul r15, r9
    r15 = t160;

    // 0x140af05af: sub rbx, r15
    rbx = t161;

    // 0x140af05bc: add rax, rbx
    rax = t162;

    // 0x140af05bf: sub r9, r15
    r9 = t163;

    // 0x140af05c2: add r15, r8
    r15 = t164;

    // 0x140af05c9: sub r9, rax
    r9 = v6396;

    // 0x140af05cc: add r15, rax
    r15 = v6404;

    // 0x140af05d9: add rax, r15
    rax = t165;

    // 0x140af05e0: add rax, r9
    rax = v6434;

    // 0x140af05f9: mov r9, qword ptr [rbp - 0x78]
    r9 = v3227;

    // 0x140af05fd: add rax, r9
    rax = v6471;

    // 0x140af0600: add rax, r11
    rax = v6015;

    // 0x140af0603: add rax, r10
    rax = v6071;

    // 0x140af0617: mov r9, qword ptr [rbp - 0x38]
    r9 = v5724;

    // 0x140af061b: imul r9, rdi
    r9 = t166;

    // 0x140af061f: add r8, rdi
    r8 = v6497;

    // 0x140af0622: add rax, r9
    rax = t167;

    // 0x140af0625: sub r8, r9
    r8 = t168;

    // 0x140af062c: add r8, rax
    r8 = v6525;

    // 0x140af0636: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v4162;

    // 0x140af063d: mov rdi, rbx
    rdi = v6564;

    // 0x140af064e: imul rax, rsi
    rax = t169;

    // 0x140af0652: mov r10, qword ptr [rbp - 0x110]
    r10 = v3245;

    // 0x140af066b: add r9, r10
    r9 = v6578;

    // 0x140af066e: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4104;

    // 0x140af0675: sub r11, r10
    r11 = v6598;

    // 0x140af0686: add r11, r10
    r11 = v6600;

    // 0x140af0689: mov r8, rcx
    r8 = v6178;

    // 0x140af068c: imul r8, r11
    r8 = t170;

    // 0x140af0690: add r9, r8
    r9 = v6624;

    // 0x140af0693: sub r10, r8
    r10 = t171;

    // 0x140af0696: sub r11, r8
    r11 = t172;

    // 0x140af069d: add r9, r10
    r9 = v6628;

    // 0x140af06a0: sub r11, r10
    r11 = v6644;

    // 0x140af06a7: add r11, r9
    r11 = v6656;

    // 0x140af06bf: mov r15, qword ptr [rbp - 0xf0]
    r15 = v4117;

    // 0x140af06ca: mov r11, qword ptr [rbp - 0x50]
    r11 = v6084;

    // 0x140af06ce: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5967;

    // 0x140af06d2: or r11, rsi
    r11 = t173;

    // 0x140af06d5: mov r12, qword ptr [rbp - 0x10]
    r12 = v5068;

    // 0x140af06d9: or r11, r12
    r11 = t174;

    // 0x140af06ee: add r10, r9
    r10 = v6701;

    // 0x140af0703: add r11, r9
    r11 = v6745;

    // 0x140af070a: add r11, r10
    r11 = v6735;

    // 0x140af0722: add r8, rbx
    r8 = v6564;

    // 0x140af0725: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4132;

    // 0x140af072c: sub r10, rbx
    r10 = v6798;

    // 0x140af073d: add r10, r9
    r10 = v6800;

    // 0x140af0740: imul rcx, r10
    rcx = t175;

    // 0x140af0744: add r8, rcx
    r8 = v6822;

    // 0x140af0747: sub r9, rcx
    r9 = t176;

    // 0x140af074a: sub r10, rcx
    r10 = t177;

    // 0x140af074d: mov r11, qword ptr [rbp - 8]
    r11 = v5428;

    // 0x140af0755: add r8, r9
    r8 = v6826;

    // 0x140af0758: sub r10, r9
    r10 = v6842;

    // 0x140af075f: add r10, r8
    r10 = v6856;

    // 0x140af0769: mov r8, qword ptr [rbp - 0x100]
    r8 = v3788;

    // 0x140af0770: mov r9, qword ptr [rbp - 0x80]
    r9 = v4050;

    // 0x140af0774: lea rcx, [r9 + r8]
    rcx = t178;

    // 0x140af0782: sub rdi, rcx
    rdi = t179;

    // 0x140af0785: imul rdi, rsi
    rdi = v6903;

    // 0x140af0789: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5541;

    // 0x140af0790: sub r10, r8
    r10 = t180;

    // 0x140af0793: sub r10, rdi
    r10 = t181;

    // 0x140af07a0: add r8, r10
    r8 = t182;

    // 0x140af07a3: add rdi, rcx
    rdi = t183;

    // 0x140af07b0: add rcx, rdi
    rcx = t184;

    // 0x140af07b7: add rcx, r8
    rcx = v6953;

    // 0x140af07f5: add rdi, rcx
    rdi = v7013;

    // 0x140af07ff: mov r9, rdx
    r9 = v6249;

    // 0x140af0802: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6156;

    // 0x140af0806: sub r13, rdx
    r13 = t185;

    // 0x140af0813: add rcx, r13
    rcx = t186;

    // 0x140af0816: imul rcx, r12
    rcx = t187;

    // 0x140af081a: sub r13, rcx
    r13 = t188;

    // 0x140af0827: add rdi, r13
    rdi = t189;

    // 0x140af082e: sub r13, rdi
    r13 = v7066;

    // 0x140af083b: add r8, r13
    r8 = t190;

    // 0x140af0842: add rax, qword ptr [rbp - 0x118]
    rax = t191;

    // 0x140af0849: add rax, qword ptr [rbp - 0x40]
    rax = t192;

    // 0x140af084d: add rax, rdx
    rax = t193;

    // 0x140af0850: add rax, rcx
    rax = t194;

    // 0x140af0853: add rax, rdi
    rax = v7134;

    // 0x140af0856: add rax, r8
    rax = v7142;

    // 0x140af0863: add rcx, rax
    rcx = t195;

    // 0x140af0866: add rcx, qword ptr [rbp - 0xa0]
    rcx = t196;

    // 0x140af086d: mov r12, r9
    r12 = v7040;

    // 0x140af0877: pop rbp
    rbp = v2057;

    // 0x1403de47f: mov rsp, r12
    rsp = v7176;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5858;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6241;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6274;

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
    r9 = v6446;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6545;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6676;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6765;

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
    rdx = v6876;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403de48f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t197;
    *(uint8_t*)0x7fff001fee4e = t198;
    *(uint8_t*)0x7fff001fee4d = t199;
    *(uint8_t*)0x7fff001fee4c = t200;
    *(uint8_t*)0x7fff001fee4b = t201;
    *(uint8_t*)0x7fff001fee4a = t202;
    *(uint8_t*)0x7fff001fee49 = t203;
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
    *(uint8_t*)0x7fff001fee77 = t204;
    *(uint8_t*)0x7fff001fee76 = t205;
    *(uint8_t*)0x7fff001fee75 = t206;
    *(uint8_t*)0x7fff001fee74 = t207;
    *(uint8_t*)0x7fff001fee73 = t208;
    *(uint8_t*)0x7fff001fee72 = t209;
    *(uint8_t*)0x7fff001fee71 = t210;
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
    *(uint8_t*)0x7fff001fee97 = t211;
    *(uint8_t*)0x7fff001fee96 = t212;
    *(uint8_t*)0x7fff001fee95 = t213;
    *(uint8_t*)0x7fff001fee94 = t214;
    *(uint8_t*)0x7fff001fee93 = t215;
    *(uint8_t*)0x7fff001fee92 = t216;
    *(uint8_t*)0x7fff001fee91 = t217;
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
    *(uint8_t*)0x7fff001feecf = t218;
    *(uint8_t*)0x7fff001feece = t219;
    *(uint8_t*)0x7fff001feecd = t220;
    *(uint8_t*)0x7fff001feecc = t221;
    *(uint8_t*)0x7fff001feecb = t222;
    *(uint8_t*)0x7fff001feeca = t223;
    *(uint8_t*)0x7fff001feec9 = t224;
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
    *(uint8_t*)0x7fff001fee27 = t225;
    *(uint8_t*)0x7fff001fee26 = t226;
    *(uint8_t*)0x7fff001fee25 = t227;
    *(uint8_t*)0x7fff001fee24 = t228;
    *(uint8_t*)0x7fff001fee23 = t229;
    *(uint8_t*)0x7fff001fee22 = t230;
    *(uint8_t*)0x7fff001fee21 = t231;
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
    *(uint8_t*)0x7fff001fef2f = t232;
    *(uint8_t*)0x7fff001fef2e = t233;
    *(uint8_t*)0x7fff001fef2d = t234;
    *(uint8_t*)0x7fff001fef2c = t235;
    *(uint8_t*)0x7fff001fef2b = t236;
    *(uint8_t*)0x7fff001fef2a = t237;
    *(uint8_t*)0x7fff001fef29 = t238;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t239;
    *(uint8_t*)0x7fff001fef3e = t240;
    *(uint8_t*)0x7fff001fef3d = t241;
    *(uint8_t*)0x7fff001fef3c = t242;
    *(uint8_t*)0x7fff001fef3b = t243;
    *(uint8_t*)0x7fff001fef3a = t244;
    *(uint8_t*)0x7fff001fef39 = t245;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t246;
    *(uint8_t*)0x7fff001fef46 = t247;
    *(uint8_t*)0x7fff001fef45 = t248;
    *(uint8_t*)0x7fff001fef44 = t249;
    *(uint8_t*)0x7fff001fef43 = t250;
    *(uint8_t*)0x7fff001fef42 = t251;
    *(uint8_t*)0x7fff001fef41 = t252;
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
    *(uint8_t*)0x7fff001fef67 = t253;
    *(uint8_t*)0x7fff001fef66 = t254;
    *(uint8_t*)0x7fff001fef65 = t255;
    *(uint8_t*)0x7fff001fef64 = t256;
    *(uint8_t*)0x7fff001fef63 = t257;
    *(uint8_t*)0x7fff001fef62 = t258;
    *(uint8_t*)0x7fff001fef61 = t259;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t260;
    *(uint8_t*)0x7fff001fef96 = t261;
    *(uint8_t*)0x7fff001fef95 = t262;
    *(uint8_t*)0x7fff001fef94 = t263;
    *(uint8_t*)0x7fff001fef93 = t264;
    *(uint8_t*)0x7fff001fef92 = t265;
    *(uint8_t*)0x7fff001fef91 = t266;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t267;
    *(uint8_t*)0x7fff001fef9e = t268;
    *(uint8_t*)0x7fff001fef9d = t269;
    *(uint8_t*)0x7fff001fef9c = t270;
    *(uint8_t*)0x7fff001fef9b = t271;
    *(uint8_t*)0x7fff001fef9a = t272;
    *(uint8_t*)0x7fff001fef99 = t273;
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
    *(uint8_t*)0x7fff001fefb7 = t274;
    *(uint8_t*)0x7fff001fefb6 = t275;
    *(uint8_t*)0x7fff001fefb5 = t276;
    *(uint8_t*)0x7fff001fefb4 = t277;
    *(uint8_t*)0x7fff001fefb3 = t278;
    *(uint8_t*)0x7fff001fefb2 = t279;
    *(uint8_t*)0x7fff001fefb1 = t280;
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

    // 0x1403a072b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400ada2a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400ada3b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140aef9db: push rbp
    *(uint8_t*)0x7fff001fee37 = t253;
    *(uint8_t*)0x7fff001fee36 = t254;
    *(uint8_t*)0x7fff001fee35 = t255;
    *(uint8_t*)0x7fff001fee34 = t256;
    *(uint8_t*)0x7fff001fee33 = t257;
    *(uint8_t*)0x7fff001fee32 = t258;
    *(uint8_t*)0x7fff001fee31 = t259;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140aefa0d: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2eb94605e529bf19;

    // 0x140aefa20: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2eb94605e529bf1a;

    // 0x140aefa65: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xd76cb1a7c178be0a;

    // 0x140aefabd: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v2878;

    // 0x140aefafe: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x140aefb28: cmp r11, rax
    *(bytes<0>*)<sym> = 0x111c8581f97dd902;

    // 0x140aefb55: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3138;

    // 0x140aefb89: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3227;

    // 0x140aefb9a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3245;

    // 0x140aefbb7: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2899;

    // 0x140aefc09: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0xb4;
    *(uint8_t*)0x7fff001fedce = 0xf9;
    *(uint8_t*)0x7fff001fedcd = 0xc7;
    *(uint8_t*)0x7fff001fedcc = 0xd4;
    *(uint8_t*)0x7fff001fedcb = 0x31;
    *(uint8_t*)0x7fff001fedca = 0x16;
    *(uint8_t*)0x7fff001fedc9 = 0x43;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x140aefc2b: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aefc35: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aefc49: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3503;

    // 0x140aefc55: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v3521;

    // 0x140aefd3c: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t281;
    *(uint8_t*)0x7fff001fed36 = t282;
    *(uint8_t*)0x7fff001fed35 = t283;
    *(uint8_t*)0x7fff001fed34 = t284;
    *(uint8_t*)0x7fff001fed33 = t285;
    *(uint8_t*)0x7fff001fed32 = t286;
    *(uint8_t*)0x7fff001fed31 = t287;
    *(uint64_t*)0x7fff001fed30 = v3788;

    // 0x140aefd65: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3839;

    // 0x140aefd73: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t288;
    *(uint8_t*)0x7fff001fed5e = t289;
    *(uint8_t*)0x7fff001fed5d = t290;
    *(uint8_t*)0x7fff001fed5c = t291;
    *(uint8_t*)0x7fff001fed5b = t292;
    *(uint8_t*)0x7fff001fed5a = t293;
    *(uint8_t*)0x7fff001fed59 = t294;
    *(uint64_t*)0x7fff001fed58 = v3619;

    // 0x140aefdb3: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3937;

    // 0x140aefdf7: cmp r14, rax
    *(bytes<0>*)<sym> = t295;

    // 0x140aefdfa: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x140aefe02: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xdc;
    *(uint8_t*)0x7fff001fedb6 = 0xd2;
    *(uint8_t*)0x7fff001fedb5 = 0xb2;
    *(uint8_t*)0x7fff001fedb4 = 0x79;
    *(uint8_t*)0x7fff001fedb3 = 0x98;
    *(uint8_t*)0x7fff001fedb2 = 0x2b;
    *(uint8_t*)0x7fff001fedb1 = 0x75;
    *(uint64_t*)0x7fff001fedb0 = v4050;

    // 0x140aefe0b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t296;
    *(uint8_t*)0x7fff001fed8e = t297;
    *(uint8_t*)0x7fff001fed8d = t298;
    *(uint8_t*)0x7fff001fed8c = t299;
    *(uint8_t*)0x7fff001fed8b = t300;
    *(uint8_t*)0x7fff001fed8a = t301;
    *(uint8_t*)0x7fff001fed89 = t302;
    *(uint64_t*)0x7fff001fed88 = v4063;

    // 0x140aefe17: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t303;
    *(uint8_t*)0x7fff001fee0e = t304;
    *(uint8_t*)0x7fff001fee0d = t305;
    *(uint8_t*)0x7fff001fee0c = t306;
    *(uint8_t*)0x7fff001fee0b = t307;
    *(uint8_t*)0x7fff001fee0a = t308;
    *(uint8_t*)0x7fff001fee09 = t309;
    *(uint64_t*)0x7fff001fee08 = v4076;

    // 0x140aefe28: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t310;
    *(uint8_t*)0x7fff001fed66 = t311;
    *(uint8_t*)0x7fff001fed65 = t312;
    *(uint8_t*)0x7fff001fed64 = t313;
    *(uint8_t*)0x7fff001fed63 = t314;
    *(uint8_t*)0x7fff001fed62 = t315;
    *(uint8_t*)0x7fff001fed61 = t316;
    *(uint64_t*)0x7fff001fed60 = v4091;

    // 0x140aefe37: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t317;
    *(uint8_t*)0x7fff001fed4e = t318;
    *(uint8_t*)0x7fff001fed4d = t319;
    *(uint8_t*)0x7fff001fed4c = t320;
    *(uint8_t*)0x7fff001fed4b = t321;
    *(uint8_t*)0x7fff001fed4a = t322;
    *(uint8_t*)0x7fff001fed49 = t323;
    *(uint64_t*)0x7fff001fed48 = v4104;

    // 0x140aefe46: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4117;

    // 0x140aefe5d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t324;
    *(uint8_t*)0x7fff001fed3e = t325;
    *(uint8_t*)0x7fff001fed3d = t326;
    *(uint8_t*)0x7fff001fed3c = t327;
    *(uint8_t*)0x7fff001fed3b = t328;
    *(uint8_t*)0x7fff001fed3a = t329;
    *(uint8_t*)0x7fff001fed39 = t330;
    *(uint64_t*)0x7fff001fed38 = v4132;

    // 0x140aefe72: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4147;

    // 0x140aefe84: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4162;

    // 0x140aefe8e: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4175;

    // 0x140aefe9d: and ecx, ebx
    *(bytes<0>*)<sym> = t331;

    // 0x140aefea2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t332;
    *(uint8_t*)0x7fff001fed86 = t333;
    *(uint8_t*)0x7fff001fed85 = t334;
    *(uint8_t*)0x7fff001fed84 = t335;
    *(uint8_t*)0x7fff001fed83 = t336;
    *(uint8_t*)0x7fff001fed82 = t337;
    *(uint8_t*)0x7fff001fed81 = t338;
    *(uint64_t*)0x7fff001fed80 = v4193;

    // 0x140aeff36: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xe7;
    *(uint8_t*)0x7fff001fed9e = 0x2a;
    *(uint8_t*)0x7fff001fed9d = 0xdf;
    *(uint8_t*)0x7fff001fed9c = 0x7c;
    *(uint8_t*)0x7fff001fed9b = 0x63;
    *(uint8_t*)0x7fff001fed9a = 0x24;
    *(uint8_t*)0x7fff001fed99 = 0xe5;
    *(uint64_t*)0x7fff001fed98 = v4364;

    // 0x140aeff57: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xc;
    *(uint8_t*)0x7fff001feda6 = 0xec;
    *(uint8_t*)0x7fff001feda5 = 0xf0;
    *(uint8_t*)0x7fff001feda4 = 0xa7;
    *(uint8_t*)0x7fff001feda3 = 0x9f;
    *(uint8_t*)0x7fff001feda2 = 0x8d;
    *(uint8_t*)0x7fff001feda1 = 0x53;
    *(uint64_t*)0x7fff001feda0 = v4402;

    // 0x140aeff9d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x20;
    *(uint8_t*)0x7fff001fedae = 0x83;
    *(uint8_t*)0x7fff001fedad = 0x54;
    *(uint8_t*)0x7fff001fedac = 0x1b;
    *(uint8_t*)0x7fff001fedab = 0xc1;
    *(uint8_t*)0x7fff001fedaa = 0x99;
    *(uint8_t*)0x7fff001feda9 = 0xeb;
    *(uint64_t*)0x7fff001feda8 = v4482;

    // 0x140aeffb6: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4512;

    // 0x140af0008: mov qword ptr [rcx + r10], r15
    *(uint8_t*)0x7fff001ff00f = 0x1;
    *(uint8_t*)0x7fff001ff00e = 0x52;
    *(uint8_t*)0x7fff001ff00d = 0xab;
    *(uint8_t*)0x7fff001ff00c = 0xe7;
    *(uint8_t*)0x7fff001ff00b = 0x9d;
    *(uint8_t*)0x7fff001ff00a = 0xb8;
    *(uint8_t*)0x7fff001ff009 = 0xe8;
    *(uint64_t*)0x7fff001ff008 = v3665;

    // 0x140af000f: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4622;

    // 0x140af001d: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x52;
    *(uint8_t*)0x7fff001fed6e = 0xa7;
    *(uint8_t*)0x7fff001fed6d = 0xa1;
    *(uint8_t*)0x7fff001fed6c = 0x6b;
    *(uint8_t*)0x7fff001fed6b = 0x56;
    *(uint8_t*)0x7fff001fed6a = 0x2d;
    *(uint8_t*)0x7fff001fed69 = 0x8f;
    *(uint64_t*)0x7fff001fed68 = v4651;

    // 0x140af00fe: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4915;

    // 0x140af0149: cmp r14, rcx
    *(bytes<0>*)<sym> = t339;

    // 0x140af0171: movzx ecx, bl
    *(bytes<0>*)<sym> = t340;
    *(bytes<0>*)<sym> = t341;

    // 0x140af0174: and edx, ecx
    *(bytes<0>*)<sym> = t342;

    // 0x140af0179: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t343;
    *(uint8_t*)0x7fff001fee26 = t344;
    *(uint8_t*)0x7fff001fee25 = t345;
    *(uint8_t*)0x7fff001fee24 = t346;
    *(uint8_t*)0x7fff001fee23 = t347;
    *(uint8_t*)0x7fff001fee22 = t348;
    *(uint8_t*)0x7fff001fee21 = t349;
    *(uint64_t*)0x7fff001fee20 = v5068;

    // 0x140af02a6: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5428;

    // 0x140af02bb: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5456;

    // 0x140af0306: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x29;
    *(uint8_t*)0x7fff001fed7e = 0x8c;
    *(uint8_t*)0x7fff001fed7d = 0x2c;
    *(uint8_t*)0x7fff001fed7c = 0x15;
    *(uint8_t*)0x7fff001fed7b = 0x91;
    *(uint8_t*)0x7fff001fed7a = 0xab;
    *(uint8_t*)0x7fff001fed79 = 0xc7;
    *(uint64_t*)0x7fff001fed78 = v5541;

    // 0x140af034b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t350;
    *(uint8_t*)0x7fff001fed96 = t351;
    *(uint8_t*)0x7fff001fed95 = t352;
    *(uint8_t*)0x7fff001fed94 = t353;
    *(uint8_t*)0x7fff001fed93 = t354;
    *(uint8_t*)0x7fff001fed92 = t355;
    *(uint8_t*)0x7fff001fed91 = t356;
    *(uint64_t*)0x7fff001fed90 = v5635;

    // 0x140af039b: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t357;
    *(uint8_t*)0x7fff001fedfe = t358;
    *(uint8_t*)0x7fff001fedfd = t359;
    *(uint8_t*)0x7fff001fedfc = t360;
    *(uint8_t*)0x7fff001fedfb = t347;
    *(uint8_t*)0x7fff001fedfa = t348;
    *(uint8_t*)0x7fff001fedf9 = t349;
    *(uint64_t*)0x7fff001fedf8 = v5724;

    // 0x140af03e7: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fee47 = t361;
    *(uint8_t*)0x7fff001fee46 = t362;
    *(uint8_t*)0x7fff001fee45 = t363;
    *(uint8_t*)0x7fff001fee44 = t364;
    *(uint8_t*)0x7fff001fee43 = t365;
    *(uint8_t*)0x7fff001fee42 = t366;
    *(uint8_t*)0x7fff001fee41 = t367;
    *(uint64_t*)0x7fff001fee40 = v5643;

    // 0x140af03ea: mov qword ptr [rax + 8], r9
    *(uint8_t*)0x7fff001fee4f = t368;
    *(uint8_t*)0x7fff001fee4e = t369;
    *(uint8_t*)0x7fff001fee4d = t370;
    *(uint8_t*)0x7fff001fee4c = t371;
    *(uint8_t*)0x7fff001fee4b = t372;
    *(uint8_t*)0x7fff001fee4a = t373;
    *(uint8_t*)0x7fff001fee49 = t374;
    *(uint64_t*)0x7fff001fee48 = v5858;

    // 0x140af043a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t375;
    *(uint8_t*)0x7fff001fee0e = t376;
    *(uint8_t*)0x7fff001fee0d = t377;
    *(uint8_t*)0x7fff001fee0c = t378;
    *(uint8_t*)0x7fff001fee0b = t379;
    *(uint8_t*)0x7fff001fee0a = t380;
    *(uint8_t*)0x7fff001fee09 = t381;
    *(uint64_t*)0x7fff001fee08 = v5938;

    // 0x140af0457: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5978;

    // 0x140af04bd: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t382;
    *(uint8_t*)0x7fff001fede6 = t383;
    *(uint8_t*)0x7fff001fede5 = t384;
    *(uint8_t*)0x7fff001fede4 = t385;
    *(uint8_t*)0x7fff001fede3 = t386;
    *(uint8_t*)0x7fff001fede2 = t387;
    *(uint8_t*)0x7fff001fede1 = t388;
    *(uint64_t*)0x7fff001fede0 = v6084;

    // 0x140af04ce: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5967;

    // 0x140af04d6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t389;
    *(uint8_t*)0x7fff001fedf6 = t390;
    *(uint8_t*)0x7fff001fedf5 = t391;
    *(uint8_t*)0x7fff001fedf4 = t392;
    *(uint8_t*)0x7fff001fedf3 = t393;
    *(uint8_t*)0x7fff001fedf2 = t394;
    *(uint8_t*)0x7fff001fedf1 = t395;
    *(uint64_t*)0x7fff001fedf0 = v6123;

    // 0x140af04ee: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t396;
    *(uint8_t*)0x7fff001fee06 = t397;
    *(uint8_t*)0x7fff001fee05 = t398;
    *(uint8_t*)0x7fff001fee04 = t399;
    *(uint8_t*)0x7fff001fee03 = t400;
    *(uint8_t*)0x7fff001fee02 = t401;
    *(uint8_t*)0x7fff001fee01 = t402;
    *(uint64_t*)0x7fff001fee00 = v6156;

    // 0x140af0522: mov qword ptr [rdx + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t403;
    *(uint8_t*)0x7fff001fee76 = t404;
    *(uint8_t*)0x7fff001fee75 = t405;
    *(uint8_t*)0x7fff001fee74 = t406;
    *(uint8_t*)0x7fff001fee73 = t407;
    *(uint8_t*)0x7fff001fee72 = t408;
    *(uint8_t*)0x7fff001fee71 = t409;
    *(uint64_t*)0x7fff001fee70 = v6241;

    // 0x140af0542: mov qword ptr [rdx + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t410;
    *(uint8_t*)0x7fff001fee96 = t411;
    *(uint8_t*)0x7fff001fee95 = t412;
    *(uint8_t*)0x7fff001fee94 = t413;
    *(uint8_t*)0x7fff001fee93 = t414;
    *(uint8_t*)0x7fff001fee92 = t415;
    *(uint8_t*)0x7fff001fee91 = t416;
    *(uint64_t*)0x7fff001fee90 = v6274;

    // 0x140af0569: mov qword ptr [rdx + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = t417;
    *(uint8_t*)0x7fff001feeee = t418;
    *(uint8_t*)0x7fff001feeed = t419;
    *(uint8_t*)0x7fff001feeec = t420;
    *(uint8_t*)0x7fff001feeeb = t421;
    *(uint8_t*)0x7fff001feeea = t422;
    *(uint8_t*)0x7fff001feee9 = t423;
    *(uint64_t*)0x7fff001feee8 = v6309;

    // 0x140af05e3: mov qword ptr [rdx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t424;
    *(uint8_t*)0x7fff001fef2e = t425;
    *(uint8_t*)0x7fff001fef2d = t426;
    *(uint8_t*)0x7fff001fef2c = t427;
    *(uint8_t*)0x7fff001fef2b = t428;
    *(uint8_t*)0x7fff001fef2a = t429;
    *(uint8_t*)0x7fff001fef29 = t430;
    *(uint64_t*)0x7fff001fef28 = v6446;

    // 0x140af062f: mov qword ptr [rdx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t431;
    *(uint8_t*)0x7fff001fef36 = t432;
    *(uint8_t*)0x7fff001fef35 = t433;
    *(uint8_t*)0x7fff001fef34 = t434;
    *(uint8_t*)0x7fff001fef33 = t435;
    *(uint8_t*)0x7fff001fef32 = t436;
    *(uint8_t*)0x7fff001fef31 = t437;
    *(uint64_t*)0x7fff001fef30 = v6545;

    // 0x140af06aa: mov qword ptr [rdx + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t438;
    *(uint8_t*)0x7fff001fef66 = t439;
    *(uint8_t*)0x7fff001fef65 = t440;
    *(uint8_t*)0x7fff001fef64 = t441;
    *(uint8_t*)0x7fff001fef63 = t442;
    *(uint8_t*)0x7fff001fef62 = t443;
    *(uint8_t*)0x7fff001fef61 = t444;
    *(uint64_t*)0x7fff001fef60 = v6676;

    // 0x140af070d: mov qword ptr [rdx + 0x128], r11
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6765;

    // 0x140af0762: mov qword ptr [rdx + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t445;
    *(uint8_t*)0x7fff001fefb6 = t446;
    *(uint8_t*)0x7fff001fefb5 = t447;
    *(uint8_t*)0x7fff001fefb4 = t448;
    *(uint8_t*)0x7fff001fefb3 = t449;
    *(uint8_t*)0x7fff001fefb2 = t450;
    *(uint8_t*)0x7fff001fefb1 = t451;
    *(uint64_t*)0x7fff001fefb0 = v6876;

    // 0x140af07ba: mov qword ptr [rdx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t452;
    *(uint8_t*)0x7fff001fefde = t453;
    *(uint8_t*)0x7fff001fefdd = t454;
    *(uint8_t*)0x7fff001fefdc = t455;
    *(uint8_t*)0x7fff001fefdb = t456;
    *(uint8_t*)0x7fff001fefda = t457;
    *(uint8_t*)0x7fff001fefd9 = t458;
    *(uint64_t*)0x7fff001fefd8 = v6965;

    // 0x140af07cb: mov qword ptr [rdx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xb;
    *(uint8_t*)0x7fff001fefe6 = 0x59;
    *(uint8_t*)0x7fff001fefe5 = 0xac;
    *(uint8_t*)0x7fff001fefe4 = 0x8a;
    *(uint8_t*)0x7fff001fefe3 = 0x6f;
    *(uint8_t*)0x7fff001fefe2 = 0x44;
    *(uint8_t*)0x7fff001fefe1 = 0x31;
    *(uint64_t*)0x7fff001fefe0 = v6984;

    // 0x140af07f8: mov qword ptr [rdx + 0x1a8], rdi
    *(uint8_t*)0x7fff001fefef = 0xfc;
    *(uint8_t*)0x7fff001fefee = 0xb6;
    *(uint8_t*)0x7fff001fefed = 0x6a;
    *(uint8_t*)0x7fff001fefec = 0x9c;
    *(uint8_t*)0x7fff001fefeb = 0x2;
    *(uint8_t*)0x7fff001fefea = 0x86;
    *(uint8_t*)0x7fff001fefe9 = 0xa;
    *(uint64_t*)0x7fff001fefe8 = v7021;

    // 0x1403de482: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xe4;
    *(uint64_t*)0x7fff001fee38 = 0x1403de487;

    // 0x1403de48f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xe4;
    *(uint64_t*)0x7fff001feff8 = 0x1403de493;

    // 0x152abe79db8e8ba: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t459;
    *(uint8_t*)0x152abe79db8e8ba = t459;

    // 0x152abe79db8e8bc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t460;
    *(uint8_t*)0x152abe79db8e8ba = t460;

    // 0x152abe79db8e8be: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t461;
    *(uint8_t*)0x152abe79db8e8ba = t461;

    // 0x152abe79db8e8c0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t462;
    *(uint8_t*)0x152abe79db8e8ba = t462;

    // 0x152abe79db8e8c2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t463;
    *(uint8_t*)0x152abe79db8e8ba = t463;

    // 0x152abe79db8e8c4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t464;
    *(uint8_t*)0x152abe79db8e8ba = t464;

    // 0x152abe79db8e8c6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t465;
    *(uint8_t*)0x152abe79db8e8ba = t465;

    // 0x152abe79db8e8c8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t466;
    *(uint8_t*)0x152abe79db8e8ba = t466;

    // 0x152abe79db8e8ca: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t467;
    *(uint8_t*)0x152abe79db8e8ba = t467;

    // 0x152abe79db8e8cc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t468;
    *(uint8_t*)0x152abe79db8e8ba = t468;

    // 0x152abe79db8e8ce: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t469;
    *(uint8_t*)0x152abe79db8e8ba = t469;

    // 0x152abe79db8e8d0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t470;
    *(uint8_t*)0x152abe79db8e8ba = t470;

    // 0x152abe79db8e8d2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t471;
    *(uint8_t*)0x152abe79db8e8ba = t471;

    // 0x152abe79db8e8d4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t472;
    *(uint8_t*)0x152abe79db8e8ba = t472;

    // 0x152abe79db8e8d6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t473;
    *(uint8_t*)0x152abe79db8e8ba = t473;

    // 0x152abe79db8e8d8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t474;
    *(uint8_t*)0x152abe79db8e8ba = t474;

    // 0x152abe79db8e8da: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t475;
    *(uint8_t*)0x152abe79db8e8ba = t475;

    // 0x152abe79db8e8dc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t476;
    *(uint8_t*)0x152abe79db8e8ba = t476;

    // 0x152abe79db8e8de: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t477;
    *(uint8_t*)0x152abe79db8e8ba = t477;

    // 0x152abe79db8e8e0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t478;
    *(uint8_t*)0x152abe79db8e8ba = t478;

    // 0x152abe79db8e8e2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t479;
    *(uint8_t*)0x152abe79db8e8ba = t479;

    // 0x152abe79db8e8e4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t480;
    *(uint8_t*)0x152abe79db8e8ba = t480;

    // 0x152abe79db8e8e6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t481;
    *(uint8_t*)0x152abe79db8e8ba = t481;

    // 0x152abe79db8e8e8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t482;
    *(uint8_t*)0x152abe79db8e8ba = t482;

    // 0x152abe79db8e8ea: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t483;
    *(uint8_t*)0x152abe79db8e8ba = t483;

    // 0x152abe79db8e8ec: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t484;
    *(uint8_t*)0x152abe79db8e8ba = t484;

    // 0x152abe79db8e8ee: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t485;
    *(uint8_t*)0x152abe79db8e8ba = t485;

    // 0x152abe79db8e8f0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t486;
    *(uint8_t*)0x152abe79db8e8ba = t486;

    // 0x152abe79db8e8f2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t487;
    *(uint8_t*)0x152abe79db8e8ba = t487;

    // 0x152abe79db8e8f4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t488;
    *(uint8_t*)0x152abe79db8e8ba = t488;

    // 0x152abe79db8e8f6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t489;
    *(uint8_t*)0x152abe79db8e8ba = t489;

    // 0x152abe79db8e8f8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t490;
    *(uint8_t*)0x152abe79db8e8ba = t490;

    // 0x152abe79db8e8fa: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t491;
    *(uint8_t*)0x152abe79db8e8ba = t491;

    // 0x152abe79db8e8fc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t492;
    *(uint8_t*)0x152abe79db8e8ba = t492;

    // 0x152abe79db8e8fe: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t493;
    *(uint8_t*)0x152abe79db8e8ba = t493;

    // 0x152abe79db8e900: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t494;
    *(uint8_t*)0x152abe79db8e8ba = t494;

    // 0x152abe79db8e902: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t495;
    *(uint8_t*)0x152abe79db8e8ba = t495;

    // 0x152abe79db8e904: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t496;
    *(uint8_t*)0x152abe79db8e8ba = t496;

    // 0x152abe79db8e906: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t497;
    *(uint8_t*)0x152abe79db8e8ba = t497;

    // 0x152abe79db8e908: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t498;
    *(uint8_t*)0x152abe79db8e8ba = t498;

    // 0x152abe79db8e90a: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t499;
    *(uint8_t*)0x152abe79db8e8ba = t499;

    // 0x152abe79db8e90c: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t500;
    *(uint8_t*)0x152abe79db8e8ba = t500;

    // 0x152abe79db8e90e: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t501;
    *(uint8_t*)0x152abe79db8e8ba = t501;
```
