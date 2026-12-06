# Devirtualized pseudocode — chain bdll_1803f3449

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f3449` |
| seed | `0xc893fbe2c87b6b7f` |
| insns_emulated | `2160` |
| expected_insns | `2099` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803fa10e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1912 |
| raw mem_writes | 2195 |
| stmts after lifting | 4107 |
| constant-only writes before fold | 2525 |
| constant-only writes after fold  | 2525 |
| byte-stores coalesced | 227 |
| stmts killed by DCE | 1788 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x5
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff0f0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2888 - v2794)
    t2 = (v2890 - v2815)
    t3 = (v2906 + v2898)
    t4 = (v2815 + v2794)
    t5 = (v3035 - v3028)
    t6 = (v3045 + v3037)
    t7 = (v3905 ^ v3903)
    t8 = (v3907 * v3903)
    t9 = (v3918 >> 0x3c)
   t10 = (v3927 >> 0x20)
   t11 = (v3929 >> (zext<64>(extract<7:0>(v3920)) & 0x3f))
   t12 = (v3936 ^ v3914)
   t13 = (v3952 ^ v3950)
   t14 = (v3954 * v3950)
   t15 = (v3965 >> 0x3c)
   t16 = (v3974 >> 0x20)
   t17 = (v3976 >> (zext<64>(extract<7:0>(v3967)) & 0x3f))
   t18 = (v3943 * v3903)
   t19 = (v3983 ^ v3961)
   t20 = (v3994 * v3950)
   t21 = (v4001 ^ v3990)
   t22 = (v4014 ^ v4012)
   t23 = (v4016 * v4012)
   t24 = (v4027 >> 0x3c)
   t25 = (v4036 >> 0x20)
   t26 = (v4038 >> (zext<64>(extract<7:0>(v4029)) & 0x3f))
   t27 = (v4052 ^ v4005)
   t28 = (v4045 ^ v4023)
   t29 = (v4074 * v4012)
   t30 = (v4081 ^ v3990)
   t31 = (v4092 ^ v4085)
   t32 = (v4161 | v4094)
   t33 = concat(extract<63:8>(v4094), ((v4168 == 1) ? 0x1 : 0x0))
   t34 = (v4174 ^ v4172)
   t35 = (v4176 * v4172)
   t36 = (v4187 >> 0x3c)
   t37 = (v4196 >> 0x20)
   t38 = (v4198 >> (zext<64>(extract<7:0>(v4189)) & 0x3f))
   t39 = (v4205 ^ v4183)
   t40 = (v4212 * v4172)
   t41 = concat(extract<63:8>(v4094), 0x0)
   t42 = (v4219 ^ v3990)
   t43 = (v4237 ^ v4230)
   t44 = concat(0x0, ((v4251 == 1) ? 0x1 : 0x0))
   t45 = (v2792 ^ v4266)
   t46 = (v4268 * v4266)
   t47 = (v4279 >> 0x3c)
   t48 = (v4288 >> 0x20)
   t49 = (v4290 >> (zext<64>(extract<7:0>(v4281)) & 0x3f))
   t50 = (v4297 ^ v4275)
   t51 = (v4324 * v4266)
   t52 = (v4331 ^ v3990)
   t53 = (v4335 - v3895)
   t54 = (v4398 + v4350)
   t55 = (v4933 | v4094)
   t56 = (v4935 | v4054)
   t57 = concat(extract<63:8>(v4999), ((v5004 == 0) ? 0x1 : 0x0))
   t58 = concat(extract<63:8>(v4999), (((v5004 == 0) ? 0x1 : 0x0) | 0x1))
   t59 = concat(extract<63:8>(v4999), ((((v5004 == 0) ? 0x1 : 0x0) | 0x1) & 0xb))
   t60 = zext<?>(v5050)
   t61 = zext<?>(v5053)
   t62 = (v5083 * v5072)
   t63 = (v5087 + v5081)
   t64 = (v5129 & 0xffffffffffffff00)
   t65 = (v5138 | v5131)
   t66 = (v5149 * v5140)
   t67 = (v5151 - v5127)
   t68 = (v5147 * v5155)
   t69 = (v5221 * v5155)
   t70 = (v5155 + v5167)
   t71 = (v5217 - v5167)
   t72 = (v5223 - v5253)
   t73 = -(v5283)
   t74 = (v5673 * v5667)
   t75 = (v5765 * v5697)
   t76 = (v5771 + v5767)
   t77 = (v5773 - v5712)
   t78 = (v5800 + v5792)
   t79 = (v5856 + v5767)
   t80 = (v5849 + v5869)
   t81 = (v5877 - v5712)
   t82 = (v5901 + v5893)
   t83 = (v5712 + v5684)
   t84 = (v6524 - v6515)
   t85 = (v6534 + v6526)
   t86 = (v6515 + v6550)
   t87 = (v6592 - v6585)
   t88 = (v6602 + v6594)
   t89 = (v6585 + v6550)
   t90 = (v6641 - v6634)
   t91 = (v6651 + v6643)
   t92 = (v6717 + v5869)
   t93 = (v6724 - v6634)
   t94 = (v6748 + v6740)
   t95 = (v6634 + v6550)
   t96 = (v6840 + v5869)
   t97 = (v6847 - v6831)
   t98 = (v6863 + v6855)
   t99 = (v5869 - v6877)
  t100 = (v6896 + v6904)
  t101 = (v5767 + v6935)
  t102 = (v6935 + v6522)
  t103 = (v6522 - v6877)
  t104 = (v6975 + v6967)
  t105 = (v6877 + v6550)
  t106 = (v6926 + v6550)
  t107 = -(v9000)
  t108 = (v8976 - v9000)
  t109 = (v9122 * v9094)
  t110 = (v9094 * v9102)
  t111 = zext<?>(v9267)
  t112 = -(v9268)
  t113 = (v9397 * v9265)
  t114 = zext<?>(v9870)
  t115 = zext<?>(v9991)
  t116 = zext<?>(v10202)
  t117 = zext<?>(v10233)
  t118 = zext<?>(v10264)
  t119 = zext<?>(v10325)
  t120 = zext<?>(v10356)
  t121 = zext<?>(v10477)
  t122 = concat(v9882, v9883, v9884, v9885, v9886, v9887, v9888, v9889)
  t123 = zext<?>(v10721)
  t124 = zext<?>(v10724)
  t125 = (v10743 - v10704)
  t126 = (v10745 * v10725)
  t127 = (v10814 - v10704)
  t128 = (v10816 - v10768)
  t129 = concat(extract<63:8>(v11628), (extract<7:0>(v10724) ^ 0x1))
  t130 = zext<?>(v11651)
  t131 = (v11652 | v11637)
  t132 = (v11706 * v11699)
  t133 = (v11712 + v11708)
  t134 = (v11714 * v9174)
  t135 = (v11843 + v11845)
  t136 = concat(0xb4c5e4c0ba23e9, (0x1 | v10740))
  t137 = concat(0xa453b12c55db6d, (0x1 | (0x1 | v10740)))
  t138 = zext<?>(v12189)
  t139 = (v12190 * v11993)
  t140 = (v12206 - v12192)
  t141 = (v12222 + v12192)
  t142 = (v12230 + v12240)
  t143 = (v12312 * v12320)
  t144 = (v12328 - v12322)
  t145 = (v12352 - v12302)
  t146 = (v12354 + v10764)
  t147 = (v12362 - v12344)
  t148 = (v12302 + v12344)
  t149 = (v12378 + v12350)
  t150 = (v12370 - v12350)
  t151 = (v12487 * v12320)
  t152 = (v12565 - v12499)
  t153 = (v12558 - v12499)
  t154 = (v12581 - v12577)
  t155 = (v12637 + v12589)
  t156 = (v12682 - v12499)
  t157 = (v12684 - v12577)
  t158 = (v12499 + v12700)
  t159 = (v12483 - v12716)
  t160 = (v12740 + v12732)
  t161 = (v12772 - v12764)
  t162 = (v12499 + v11737)
  t163 = (v12782 + v12700)
  t164 = (v12814 + v12806)
  t165 = (v12864 - v12853)
  t166 = (v12880 + v12872)
  t167 = (v12890 | v10725)
  t168 = (v12945 * v12882)
  t169 = (v12966 + v12952)
  t170 = (v12982 - v12302)
  t171 = (v12984 * v12930)
  t172 = (v12992 + v12302)
  t173 = (v13021 - v13013)
  t174 = (v13023 + v13031)
  t175 = (v13048 * v13033)
  t176 = (v13063 - v13057)
  t177 = (v13071 + v13031)
  t178 = (v13033 - v13057)
  t179 = (v13057 + v13013)
  t180 = (v13138 + v13130)
  t181 = concat(extract<63:8>(v13148), 0x1)
  t182 = (v13257 * v10725)
  t183 = -(v13259)
  t184 = (v13280 + v13272)
  t185 = concat(extract<63:8>(v13148), 0x0)
  t186 = (v13272 - v13290)
  t187 = (v13255 + v13308)
  t188 = (v13382 - v13384)
  t189 = (v13386 * v12921)
  t190 = (v13394 + v13384)
  t191 = (v13468 * v11668)
  t192 = (v13456 + v13480)
  t193 = (v13514 - v13480)
  t194 = (v13678 + v13670)
  t195 = (v13692 + v13259)
  t196 = (v13700 + v13290)
  t197 = (v13732 + v13724)
  t198 = (v13734 + v12830)
  t199 = extract<63:56>(v2059)
  t200 = extract<55:48>(v2059)
  t201 = extract<47:40>(v2059)
  t202 = extract<39:32>(v2059)
  t203 = extract<31:24>(v2059)
  t204 = extract<23:16>(v2059)
  t205 = extract<15:8>(v2059)
  t206 = extract<63:56>(v2050)
  t207 = extract<55:48>(v2050)
  t208 = extract<47:40>(v2050)
  t209 = extract<39:32>(v2050)
  t210 = extract<31:24>(v2050)
  t211 = extract<23:16>(v2050)
  t212 = extract<15:8>(v2050)
  t213 = extract<63:56>(v2056)
  t214 = extract<55:48>(v2056)
  t215 = extract<47:40>(v2056)
  t216 = extract<39:32>(v2056)
  t217 = extract<31:24>(v2056)
  t218 = extract<23:16>(v2056)
  t219 = extract<15:8>(v2056)
  t220 = extract<63:56>(v2048)
  t221 = extract<55:48>(v2048)
  t222 = extract<47:40>(v2048)
  t223 = extract<39:32>(v2048)
  t224 = extract<31:24>(v2048)
  t225 = extract<23:16>(v2048)
  t226 = extract<15:8>(v2048)
  t227 = extract<63:56>(v2049)
  t228 = extract<55:48>(v2049)
  t229 = extract<47:40>(v2049)
  t230 = extract<39:32>(v2049)
  t231 = extract<31:24>(v2049)
  t232 = extract<23:16>(v2049)
  t233 = extract<15:8>(v2049)
  t234 = extract<63:56>(v2055)
  t235 = extract<55:48>(v2055)
  t236 = extract<47:40>(v2055)
  t237 = extract<39:32>(v2055)
  t238 = extract<31:24>(v2055)
  t239 = extract<23:16>(v2055)
  t240 = extract<15:8>(v2055)
  t241 = extract<63:56>(v2054)
  t242 = extract<55:48>(v2054)
  t243 = extract<47:40>(v2054)
  t244 = extract<39:32>(v2054)
  t245 = extract<31:24>(v2054)
  t246 = extract<23:16>(v2054)
  t247 = extract<15:8>(v2054)
  t248 = extract<63:56>(v2051)
  t249 = extract<55:48>(v2051)
  t250 = extract<47:40>(v2051)
  t251 = extract<39:32>(v2051)
  t252 = extract<31:24>(v2051)
  t253 = extract<23:16>(v2051)
  t254 = extract<15:8>(v2051)
  t255 = extract<63:56>(v2247)
  t256 = extract<55:48>(v2247)
  t257 = extract<47:40>(v2247)
  t258 = extract<39:32>(v2247)
  t259 = extract<31:24>(v2247)
  t260 = extract<23:16>(v2247)
  t261 = extract<15:8>(v2247)
  t262 = extract<63:56>(v2058)
  t263 = extract<55:48>(v2058)
  t264 = extract<47:40>(v2058)
  t265 = extract<39:32>(v2058)
  t266 = extract<31:24>(v2058)
  t267 = extract<23:16>(v2058)
  t268 = extract<15:8>(v2058)
  t269 = extract<63:56>(v2053)
  t270 = extract<55:48>(v2053)
  t271 = extract<47:40>(v2053)
  t272 = extract<39:32>(v2053)
  t273 = extract<31:24>(v2053)
  t274 = extract<23:16>(v2053)
  t275 = extract<15:8>(v2053)
  t276 = extract<63:56>(v2057)
  t277 = extract<55:48>(v2057)
  t278 = extract<47:40>(v2057)
  t279 = extract<39:32>(v2057)
  t280 = extract<31:24>(v2057)
  t281 = extract<23:16>(v2057)
  t282 = extract<15:8>(v2057)
  t283 = extract<63:56>(v3007)
  t284 = extract<55:48>(v3007)
  t285 = extract<47:40>(v3007)
  t286 = extract<39:32>(v3007)
  t287 = extract<31:24>(v3007)
  t288 = extract<23:16>(v3007)
  t289 = extract<15:8>(v3007)
  t290 = extract<63:56>(v4054)
  t291 = extract<55:48>(v4054)
  t292 = extract<47:40>(v4054)
  t293 = extract<39:32>(v4054)
  t294 = extract<31:24>(v4054)
  t295 = extract<23:16>(v4054)
  t296 = extract<15:8>(v4054)
  t297 = extract<63:56>(v4094)
  t298 = extract<55:48>(v4094)
  t299 = extract<47:40>(v4094)
  t300 = extract<39:32>(v4094)
  t301 = extract<31:24>(v4094)
  t302 = extract<23:16>(v4094)
  t303 = extract<15:8>(v4094)
  t304 = extract<63:56>(v4246)
  t305 = extract<55:48>(v4246)
  t306 = extract<47:40>(v4246)
  t307 = extract<39:32>(v4246)
  t308 = extract<31:24>(v4246)
  t309 = extract<23:16>(v4246)
  t310 = extract<15:8>(v4246)
  t311 = extract<63:56>(v4693)
  t312 = extract<55:48>(v4693)
  t313 = extract<47:40>(v4693)
  t314 = extract<39:32>(v4693)
  t315 = extract<31:24>(v4693)
  t316 = extract<23:16>(v4693)
  t317 = extract<15:8>(v4693)
  t318 = ((((v5004 == 0) ? 0x1 : 0x0) | 0x1) & 0xb)
  t319 = zext<?>(v5049)
  t320 = (0x1 & v5050)
  t321 = extract<63:56>(v5091)
  t322 = extract<55:48>(v5091)
  t323 = extract<47:40>(v5091)
  t324 = extract<39:32>(v5091)
  t325 = extract<31:24>(v5091)
  t326 = extract<23:16>(v5091)
  t327 = extract<15:8>(v5091)
  t328 = extract<63:56>(v5341)
  t329 = extract<55:48>(v5341)
  t330 = extract<47:40>(v5341)
  t331 = extract<39:32>(v5341)
  t332 = extract<31:24>(v5341)
  t333 = extract<23:16>(v5341)
  t334 = extract<15:8>(v5341)
  t335 = extract<63:56>(v5640)
  t336 = extract<55:48>(v5640)
  t337 = extract<47:40>(v5640)
  t338 = extract<39:32>(v5640)
  t339 = extract<31:24>(v5640)
  t340 = extract<23:16>(v5640)
  t341 = extract<15:8>(v5640)
  t342 = extract<63:56>(v5680)
  t343 = extract<55:48>(v5680)
  t344 = extract<47:40>(v5680)
  t345 = extract<39:32>(v5680)
  t346 = extract<31:24>(v5680)
  t347 = extract<23:16>(v5680)
  t348 = extract<15:8>(v5680)
  t349 = extract<63:56>(v5667)
  t350 = extract<55:48>(v5667)
  t351 = extract<47:40>(v5667)
  t352 = extract<39:32>(v5667)
  t353 = extract<31:24>(v5667)
  t354 = extract<23:16>(v5667)
  t355 = extract<15:8>(v5667)
  t356 = extract<63:56>(v5773)
  t357 = extract<55:48>(v5773)
  t358 = extract<47:40>(v5773)
  t359 = extract<39:32>(v5773)
  t360 = extract<31:24>(v5773)
  t361 = extract<23:16>(v5773)
  t362 = extract<15:8>(v5773)
  t363 = extract<63:56>(v5856)
  t364 = extract<55:48>(v5856)
  t365 = extract<47:40>(v5856)
  t366 = extract<39:32>(v5856)
  t367 = extract<31:24>(v5856)
  t368 = extract<23:16>(v5856)
  t369 = extract<15:8>(v5856)
  t370 = extract<63:56>(v6394)
  t371 = extract<55:48>(v6394)
  t372 = extract<47:40>(v6394)
  t373 = extract<39:32>(v6394)
  t374 = extract<31:24>(v6394)
  t375 = extract<23:16>(v6394)
  t376 = extract<15:8>(v6394)
  t377 = extract<63:56>(v6422)
  t378 = extract<55:48>(v6422)
  t379 = extract<47:40>(v6422)
  t380 = extract<39:32>(v6422)
  t381 = extract<31:24>(v6422)
  t382 = extract<23:16>(v6422)
  t383 = extract<15:8>(v6422)
  t384 = extract<63:56>(v6435)
  t385 = extract<55:48>(v6435)
  t386 = extract<47:40>(v6435)
  t387 = extract<39:32>(v6435)
  t388 = extract<31:24>(v6435)
  t389 = extract<23:16>(v6435)
  t390 = extract<15:8>(v6435)
  t391 = extract<63:56>(v6461)
  t392 = extract<55:48>(v6461)
  t393 = extract<47:40>(v6461)
  t394 = extract<39:32>(v6461)
  t395 = extract<31:24>(v6461)
  t396 = extract<23:16>(v6461)
  t397 = extract<15:8>(v6461)
  t398 = extract<63:56>(v6474)
  t399 = extract<55:48>(v6474)
  t400 = extract<47:40>(v6474)
  t401 = extract<39:32>(v6474)
  t402 = extract<31:24>(v6474)
  t403 = extract<23:16>(v6474)
  t404 = extract<15:8>(v6474)
  t405 = extract<63:56>(v6487)
  t406 = extract<55:48>(v6487)
  t407 = extract<47:40>(v6487)
  t408 = extract<39:32>(v6487)
  t409 = extract<31:24>(v6487)
  t410 = extract<23:16>(v6487)
  t411 = extract<15:8>(v6487)
  t412 = extract<63:56>(v8824)
  t413 = extract<55:48>(v8824)
  t414 = extract<47:40>(v8824)
  t415 = extract<39:32>(v8824)
  t416 = extract<31:24>(v8824)
  t417 = extract<23:16>(v8824)
  t418 = extract<15:8>(v8824)
  t419 = extract<63:56>(v9062)
  t420 = extract<55:48>(v9062)
  t421 = extract<47:40>(v9062)
  t422 = extract<39:32>(v9062)
  t423 = extract<31:24>(v9062)
  t424 = extract<23:16>(v9062)
  t425 = extract<15:8>(v9062)
  t426 = extract<63:56>(v9081)
  t427 = extract<55:48>(v9081)
  t428 = extract<47:40>(v9081)
  t429 = extract<39:32>(v9081)
  t430 = extract<31:24>(v9081)
  t431 = extract<23:16>(v9081)
  t432 = extract<15:8>(v9081)
  t433 = extract<63:56>(v9174)
  t434 = extract<55:48>(v9174)
  t435 = extract<47:40>(v9174)
  t436 = extract<39:32>(v9174)
  t437 = extract<31:24>(v9174)
  t438 = extract<23:16>(v9174)
  t439 = extract<15:8>(v9174)
  t440 = (extract<31:0>(v9265) * 0xb538d833)
  t441 = extract<63:56>(v9378)
  t442 = extract<55:48>(v9378)
  t443 = extract<47:40>(v9378)
  t444 = extract<39:32>(v9378)
  t445 = extract<31:24>(v9267)
  t446 = extract<23:16>(v9267)
  t447 = extract<15:8>(v9267)
  t448 = concat(v9484, v9485, v9486, v9487, v9488, v9489, v9490, v9491, v9387, v9388, v9389, v9390, v9391, v9392, v9393, v9394)
  t449 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t450 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v9183, v9184, v9185, v9186, v9187, v9188, v9189, v9190)
  t451 = concat(v9084, v9085, v9086, v9087, v9088, v9089, v9090, v9091, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t452 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t453 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v2305, v2306, v2307, v2308, v2309, v2310, v2311, v2312)
  t454 = concat(v9071, v9072, v9073, v9074, v9075, v9076, v9077, v9078, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t455 = concat(v8833, v8834, v8835, v8836, v8837, v8838, v8839, v8840, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t456 = extract<63:56>(v9780)
  t457 = extract<55:48>(v9780)
  t458 = extract<47:40>(v9780)
  t459 = extract<39:32>(v9780)
  t460 = extract<31:24>(v9780)
  t461 = extract<23:16>(v9780)
  t462 = extract<15:8>(v9780)
  t463 = extract<31:0>(v10706)
  t464 = (v10721 >> 0x1f)
  t465 = extract<63:56>(v10725)
  t466 = extract<55:48>(v10725)
  t467 = extract<47:40>(v10725)
  t468 = extract<39:32>(v10725)
  t469 = extract<31:24>(v10724)
  t470 = extract<23:16>(v10724)
  t471 = extract<15:8>(v10724)
  t472 = extract<63:56>(v10704)
  t473 = extract<55:48>(v10704)
  t474 = extract<47:40>(v10704)
  t475 = extract<39:32>(v10704)
  t476 = extract<31:24>(v10704)
  t477 = extract<23:16>(v10704)
  t478 = extract<15:8>(v10704)
  t479 = extract<63:56>(v10764)
  t480 = extract<55:48>(v10764)
  t481 = extract<47:40>(v10764)
  t482 = extract<39:32>(v10764)
  t483 = extract<31:24>(v10764)
  t484 = extract<23:16>(v10764)
  t485 = extract<15:8>(v10764)
  t486 = (extract<7:0>(v10724) ^ 0x1)
  t487 = zext<?>(v11650)
  t488 = extract<63:56>(v11668)
  t489 = extract<55:48>(v11668)
  t490 = extract<47:40>(v11668)
  t491 = extract<39:32>(v11668)
  t492 = extract<31:24>(v11668)
  t493 = extract<23:16>(v11668)
  t494 = extract<15:8>(v11668)
  t495 = extract<63:56>(v11722)
  t496 = extract<55:48>(v11722)
  t497 = extract<47:40>(v11722)
  t498 = extract<39:32>(v11722)
  t499 = extract<31:24>(v11722)
  t500 = extract<23:16>(v11722)
  t501 = extract<15:8>(v11722)
  t502 = extract<63:56>(v11750)
  t503 = extract<55:48>(v11750)
  t504 = extract<47:40>(v11750)
  t505 = extract<39:32>(v11750)
  t506 = extract<31:24>(v11750)
  t507 = extract<23:16>(v11750)
  t508 = extract<15:8>(v11750)
  t509 = extract<63:56>(v11776)
  t510 = extract<55:48>(v11776)
  t511 = extract<47:40>(v11776)
  t512 = extract<39:32>(v11776)
  t513 = extract<31:24>(v11776)
  t514 = extract<23:16>(v11776)
  t515 = extract<15:8>(v11776)
  t516 = extract<63:56>(v11802)
  t517 = extract<55:48>(v11802)
  t518 = extract<47:40>(v11802)
  t519 = extract<39:32>(v11802)
  t520 = extract<31:24>(v11802)
  t521 = extract<23:16>(v11802)
  t522 = extract<15:8>(v11802)
  t523 = (0x1 | (0x1 | v10740))
  t524 = zext<?>(v12188)
  t525 = extract<63:56>(v12830)
  t526 = extract<55:48>(v12830)
  t527 = extract<47:40>(v12830)
  t528 = extract<39:32>(v12830)
  t529 = extract<31:24>(v12830)
  t530 = extract<23:16>(v12830)
  t531 = extract<15:8>(v12830)
  t532 = extract<63:56>(v12921)
  t533 = extract<55:48>(v12921)
  t534 = extract<47:40>(v12921)
  t535 = extract<39:32>(v12921)
  t536 = extract<31:24>(v12921)
  t537 = extract<23:16>(v12921)
  t538 = extract<15:8>(v12921)
  t539 = extract<63:56>(v13201)
  t540 = extract<55:48>(v13201)
  t541 = extract<47:40>(v13201)
  t542 = extract<39:32>(v13201)
  t543 = extract<31:24>(v13201)
  t544 = extract<23:16>(v13201)
  t545 = extract<15:8>(v13201)
  t546 = extract<63:56>(v12974)
  t547 = extract<55:48>(v12974)
  t548 = extract<47:40>(v12974)
  t549 = extract<39:32>(v12974)
  t550 = extract<31:24>(v12974)
  t551 = extract<23:16>(v12974)
  t552 = extract<15:8>(v12974)
  t553 = extract<63:56>(v12996)
  t554 = extract<55:48>(v12996)
  t555 = extract<47:40>(v12996)
  t556 = extract<39:32>(v12996)
  t557 = extract<31:24>(v12996)
  t558 = extract<23:16>(v12996)
  t559 = extract<15:8>(v12996)
  t560 = extract<63:56>(v13148)
  t561 = extract<55:48>(v13148)
  t562 = extract<47:40>(v13148)
  t563 = extract<39:32>(v13148)
  t564 = extract<31:24>(v13148)
  t565 = extract<23:16>(v13148)
  t566 = extract<15:8>(v13148)
  t567 = extract<63:56>(v13369)
  t568 = extract<55:48>(v13369)
  t569 = extract<47:40>(v13369)
  t570 = extract<39:32>(v13369)
  t571 = extract<31:24>(v13369)
  t572 = extract<23:16>(v13369)
  t573 = extract<15:8>(v13369)
  t574 = extract<63:56>(v13398)
  t575 = extract<55:48>(v13398)
  t576 = extract<47:40>(v13398)
  t577 = extract<39:32>(v13398)
  t578 = extract<31:24>(v13398)
  t579 = extract<23:16>(v13398)
  t580 = extract<15:8>(v13398)
  t581 = extract<63:56>(v13542)
  t582 = extract<55:48>(v13542)
  t583 = extract<47:40>(v13542)
  t584 = extract<39:32>(v13542)
  t585 = extract<31:24>(v13542)
  t586 = extract<23:16>(v13542)
  t587 = extract<15:8>(v13542)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180eaae7b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b8d1e9: mov rbp, rsp
    rbp = v2770;

    // 0x180b8d1f3: mov rbx, qword ptr [r12 + 8]
    rbx = v2059;

    // 0x180b8d1f8: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180b8d200: mov rax, r12
    rax = v2673;

    // 0x180b8d207: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x180b8d20f: mov r13, qword ptr [rax + 0x198]
    r13 = v2731;

    // 0x180b8d275: sub rdi, rcx
    rdi = t1;

    // 0x180b8d278: sub rdi, r9
    rdi = t2;

    // 0x180b8d285: add r8, rdi
    r8 = t3;

    // 0x180b8d29f: mov r11, rdi
    r11 = v2937;

    // 0x180b8d2b2: sub rsi, r8
    rsi = v2950;

    // 0x180b8d2ca: add r9, rcx
    r9 = t4;

    // 0x180b8d2cd: add r9, r8
    r9 = v2991;

    // 0x180b8d2d0: add r9, rdi
    r9 = v2999;

    // 0x180b8d2e4: mov rsi, rbx
    rsi = v2792;

    // 0x180b8d2e7: sub rsi, rcx
    rsi = t5;

    // 0x180b8d2f4: add rdi, rsi
    rdi = t6;

    // 0x180b8d308: add rsi, rdi
    rsi = v3055;

    // 0x180b8d319: mov r8, r12
    r8 = v2809;

    // 0x180b8d31c: xor r8, rsi
    r8 = v3088;

    // 0x180b8d323: mov rcx, r8
    rcx = v3099;

    // 0x180b8d32a: mov rdi, r8
    rdi = v3099;

    // 0x180b8d33e: mov r11, r12
    r11 = v2809;

    // 0x180b8d341: xor r11, r9
    r11 = v3128;

    // 0x180b8d348: mov rcx, r11
    rcx = v3139;

    // 0x180b8d34f: mov r14, r11
    r14 = v3139;

    // 0x180b8d381: mov r9, r12
    r9 = v2809;

    // 0x180b8d384: xor r9, r8
    r9 = v3207;

    // 0x180b8d38b: mov rcx, r9
    rcx = v3218;

    // 0x180b8d392: mov r11, r9
    r11 = v3218;

    // 0x180b8d3bd: mov r11, r12
    r11 = v2809;

    // 0x180b8d3c0: xor r11, r8
    r11 = v3274;

    // 0x180b8d3c7: mov rcx, r11
    rcx = v3285;

    // 0x180b8d3ce: mov r14, r11
    r14 = v3285;

    // 0x180b8d403: mov r11, r12
    r11 = v2809;

    // 0x180b8d406: xor r11, r9
    r11 = v3357;

    // 0x180b8d40d: mov rcx, r11
    rcx = v3368;

    // 0x180b8d414: mov r14, r11
    r14 = v3368;

    // 0x180b8d43b: mov r14, rdi
    r14 = v3432;

    // 0x180b8d448: mov r11, r12
    r11 = v2809;

    // 0x180b8d44b: xor r11, r9
    r11 = v3436;

    // 0x180b8d452: mov rcx, r11
    rcx = v3447;

    // 0x180b8d459: mov rdi, r11
    rdi = v3447;

    // 0x180b8d466: mov r15, r14
    r15 = v3476;

    // 0x180b8d47e: mov r11, r12
    r11 = v2809;

    // 0x180b8d481: xor r11, r9
    r11 = v3507;

    // 0x180b8d488: mov rcx, r11
    rcx = v3518;

    // 0x180b8d48f: mov r8, r11
    r8 = v3518;

    // 0x180b8d4ad: mov r11, r12
    r11 = v2809;

    // 0x180b8d4b0: xor r11, r9
    r11 = v3565;

    // 0x180b8d4b7: mov rcx, r11
    rcx = v3576;

    // 0x180b8d4be: mov r14, r11
    r14 = v3576;

    // 0x180b8d507: sub r8, rsi
    r8 = v3665;

    // 0x180b8d50a: imul r8, r11
    r8 = v3667;

    // 0x180b8d51f: mov r14, r12
    r14 = v2809;

    // 0x180b8d522: xor r14, r11
    r14 = v3688;

    // 0x180b8d529: mov rcx, r14
    rcx = v3699;

    // 0x180b8d530: mov r15, r14
    r15 = v3699;

    // 0x180b8d55b: mov r14, r9
    r14 = v3770;

    // 0x180b8d56b: mov r11, r12
    r11 = v2809;

    // 0x180b8d56e: xor r11, r9
    r11 = v3776;

    // 0x180b8d575: mov rcx, r11
    rcx = v3787;

    // 0x180b8d57c: mov r15, r11
    r15 = v3787;

    // 0x180b8d59e: add r8, rsi
    r8 = v3675;

    // 0x180b8d5a1: mov rax, r15
    rax = v3845;

    // 0x180b8d5b8: add r15, r8
    r15 = v3863;

    // 0x180b8d5c5: mov rdi, rbx
    rdi = v2792;

    // 0x180b8d5c8: xor rdi, rsi
    rdi = t7;

    // 0x180b8d5cb: imul rdi, rsi
    rdi = t8;

    // 0x180b8d5cf: mov rcx, rdi
    rcx = v3914;

    // 0x180b8d5d2: shr rcx, 0x3c
    rcx = t9;

    // 0x180b8d5d6: mov rax, rdi
    rax = v3914;

    // 0x180b8d5d9: shr rax, 0x20
    rax = t10;

    // 0x180b8d5dd: shr rax, cl
    rax = t11;

    // 0x180b8d5e0: xor rax, rdi
    rax = t12;

    // 0x180b8d5ed: mov r9, rbx
    r9 = v2792;

    // 0x180b8d5f0: xor r9, r8
    r9 = t13;

    // 0x180b8d5f3: imul r9, r8
    r9 = t14;

    // 0x180b8d5f7: mov rcx, r9
    rcx = v3961;

    // 0x180b8d5fa: shr rcx, 0x3c
    rcx = t15;

    // 0x180b8d5fe: mov rdi, r9
    rdi = v3961;

    // 0x180b8d601: shr rdi, 0x20
    rdi = t16;

    // 0x180b8d605: shr rdi, cl
    rdi = t17;

    // 0x180b8d608: imul rax, rsi
    rax = t18;

    // 0x180b8d60c: xor rdi, r9
    rdi = t19;

    // 0x180b8d60f: imul rdi, r8
    rdi = t20;

    // 0x180b8d613: xor rdi, rax
    rdi = t21;

    // 0x180b8d620: mov r8, rbx
    r8 = v2792;

    // 0x180b8d623: xor r8, rsi
    r8 = t22;

    // 0x180b8d626: imul r8, rsi
    r8 = t23;

    // 0x180b8d62a: mov rcx, r8
    rcx = v4023;

    // 0x180b8d62d: shr rcx, 0x3c
    rcx = t24;

    // 0x180b8d631: mov r9, r8
    r9 = v4023;

    // 0x180b8d634: shr r9, 0x20
    r9 = t25;

    // 0x180b8d638: shr r9, cl
    r9 = t26;

    // 0x180b8d645: xor rcx, rdi
    rcx = t27;

    // 0x180b8d648: mov rdi, rcx
    rdi = v4054;

    // 0x180b8d64f: xor r9, r8
    r9 = t28;

    // 0x180b8d652: imul r9, rsi
    r9 = t29;

    // 0x180b8d656: xor r9, rax
    r9 = t30;

    // 0x180b8d663: xor rsi, r9
    rsi = t31;

    // 0x180b8d66a: mov r11, r13
    r11 = v2811;

    // 0x180b8d691: mov rcx, rdi
    rcx = v4061;

    // 0x180b8d694: or rcx, rsi
    rcx = t32;

    // 0x180b8d697: sete sil
    rsi = t33;

    // 0x180b8d6a5: mov r8, rbx
    r8 = v2792;

    // 0x180b8d6a8: xor r8, rdi
    r8 = t34;

    // 0x180b8d6ab: imul r8, rdi
    r8 = t35;

    // 0x180b8d6af: mov rcx, r8
    rcx = v4183;

    // 0x180b8d6b2: shr rcx, 0x3c
    rcx = t36;

    // 0x180b8d6b6: mov r9, r8
    r9 = v4183;

    // 0x180b8d6b9: shr r9, 0x20
    r9 = t37;

    // 0x180b8d6bd: shr r9, cl
    r9 = t38;

    // 0x180b8d6c0: xor r9, r8
    r9 = t39;

    // 0x180b8d6c3: imul r9, rdi
    r9 = t40;

    // 0x180b8d6c7: and sil, dl
    rsi = t41;

    // 0x180b8d6ca: xor r9, rax
    r9 = t42;

    // 0x180b8d6da: xor rdx, r9
    rdx = t43;

    // 0x180b8d6e1: sete r10b
    r10 = t44;

    // 0x180b8d6ef: xor rbx, rdi
    rbx = t45;

    // 0x180b8d6f2: imul rbx, rdi
    rbx = t46;

    // 0x180b8d6f6: mov rcx, rbx
    rcx = v4275;

    // 0x180b8d6f9: shr rcx, 0x3c
    rcx = t47;

    // 0x180b8d6fd: mov rdx, rbx
    rdx = v4275;

    // 0x180b8d700: shr rdx, 0x20
    rdx = t48;

    // 0x180b8d704: shr rdx, cl
    rdx = t49;

    // 0x180b8d715: xor rdx, rbx
    rdx = t50;

    // 0x180b8d718: imul rdx, rdi
    rdx = t51;

    // 0x180b8d71c: xor rdx, rax
    rdx = t52;

    // 0x180b8d71f: sub rdx, r15
    rdx = t53;

    // 0x180b8d722: sub rdx, r13
    rdx = v4342;

    // 0x180b8d72f: mov r8, r12
    r8 = v2809;

    // 0x180b8d732: xor r8, rsi
    r8 = v4358;

    // 0x180b8d739: mov rcx, r8
    rcx = v4369;

    // 0x180b8d740: mov rax, r8
    rax = v4369;

    // 0x180b8d747: shr rax, cl
    rax = v4384;

    // 0x180b8d754: add rdi, rdx
    rdi = t54;

    // 0x180b8d768: mov rsi, r12
    rsi = v2809;

    // 0x180b8d76b: xor rsi, rdx
    rsi = v4419;

    // 0x180b8d772: mov rcx, rsi
    rcx = v4430;

    // 0x180b8d779: mov r8, rsi
    r8 = v4430;

    // 0x180b8d7a4: mov r8, r12
    r8 = v2809;

    // 0x180b8d7a7: xor r8, rdx
    r8 = v4486;

    // 0x180b8d7ae: mov rcx, r8
    rcx = v4497;

    // 0x180b8d7b5: mov r9, r8
    r9 = v4497;

    // 0x180b8d7dd: mov r14, qword ptr [rbp - 0x10]
    r14 = v2939;

    // 0x180b8d7e8: add rdx, r15
    rdx = v3895;

    // 0x180b8d818: mov r9, r12
    r9 = v2809;

    // 0x180b8d81b: xor r9, rcx
    r9 = v4625;

    // 0x180b8d822: mov rcx, r9
    rcx = v4636;

    // 0x180b8d829: mov r8, r9
    r8 = v4636;

    // 0x180b8d830: shr r8, cl
    r8 = v4651;

    // 0x180b8d833: mov r10, qword ptr [rbp - 0x28]
    r10 = v2673;

    // 0x180b8d837: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x180b8d83e: mov rcx, qword ptr [r10 + 0xc0]
    rcx = v2398;

    // 0x180b8d849: mov rcx, qword ptr [r10 + 0x178]
    rcx = v2057;

    // 0x180b8d854: mov r11, qword ptr [r10 + 0x50]
    r11 = v2234;

    // 0x180b8d862: mov r10, qword ptr [rbp - 0x20]
    r10 = v3007;

    // 0x180b8d866: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3069;

    // 0x180b8d8a3: xor r12, r8
    r12 = v4771;

    // 0x180b8d8aa: mov rcx, r12
    rcx = v4780;

    // 0x180b8d8b1: mov r14, r12
    r14 = v4780;

    // 0x180b8d8cb: mov rax, r14
    rax = v4829;

    // 0x180b8d8d1: sub rax, r13
    rax = v4838;

    // 0x180b8d8d4: sub rax, rdi
    rax = v4846;

    // 0x180b8d8d7: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4601;

    // 0x180b8d8db: sub rax, rdi
    rax = v4854;

    // 0x180b8d8eb: mov r12, qword ptr [rbp - 0x48]
    r12 = v4667;

    // 0x180b8d8f2: add rdx, rdi
    rdx = v4884;

    // 0x180b8d90a: add rdi, rcx
    rdi = v4902;

    // 0x180b8d90d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4246;

    // 0x180b8d911: or rdx, qword ptr [rbp - 0x78]
    rdx = t55;

    // 0x180b8d91c: mov r9, qword ptr [rbp - 0x58]
    r9 = v2811;

    // 0x180b8d926: or r10, qword ptr [rbp - 0x30]
    r10 = v4588;

    // 0x180b8d92f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3816;

    // 0x180b8d933: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3647;

    // 0x180b8d93a: or rcx, rsi
    rcx = v4990;

    // 0x180b8d93d: or rdx, qword ptr [rbp - 0x80]
    rdx = t56;

    // 0x180b8d941: mov r15, qword ptr [rbp - 0x28]
    r15 = v2673;

    // 0x180b8d948: setne dl
    rdx = t57;

    // 0x180b8d94b: or dl, al
    rdx = t58;

    // 0x180b8d94d: and dl, bl
    rdx = t59;

    // 0x180b8d968: lea r8, [rdi + rax]
    r8 = v5041;

    // 0x180b8d96c: imul r8, rcx
    r8 = v5043;

    // 0x180b8d970: movzx edx, dl
    rdx = t60;

    // 0x180b8d973: and ecx, edx
    rcx = t61;

    // 0x180b8d979: or rcx, r10
    rcx = v5054;

    // 0x180b8d986: mov rax, qword ptr [rbp - 0x68]
    rax = v4680;

    // 0x180b8d98e: imul rdx, rcx
    rdx = t62;

    // 0x180b8d992: add rdx, rax
    rdx = t63;

    // 0x180b8d99c: mov rax, r9
    rax = v4961;

    // 0x180b8d9a3: mov r9, qword ptr [rbp - 0x70]
    r9 = v4693;

    // 0x180b8d9a7: mov rcx, r9
    rcx = v5127;

    // 0x180b8d9aa: and rcx, 0xffffffffffffff00
    rcx = t64;

    // 0x180b8d9b4: or rdx, rcx
    rdx = t65;

    // 0x180b8d9c5: imul r13, rdx
    r13 = t66;

    // 0x180b8d9c9: mov rcx, r9
    rcx = v5127;

    // 0x180b8d9cc: sub r13, r9
    r13 = t67;

    // 0x180b8d9cf: mov rax, rsi
    rax = v4990;

    // 0x180b8d9d2: imul r13, rsi
    r13 = v5157;

    // 0x180b8d9e0: mov rbx, r12
    rbx = v4882;

    // 0x180b8d9e7: imul rsi, rax
    rsi = v5175;

    // 0x180b8da0f: imul r15, rcx
    r15 = t68;

    // 0x180b8da1d: imul r12, rcx
    r12 = t69;

    // 0x180b8da21: add rcx, r13
    rcx = t70;

    // 0x180b8da24: sub r15, r13
    r15 = t71;

    // 0x180b8da27: mov rax, qword ptr [rbp - 0x38]
    rax = v3816;

    // 0x180b8da33: add r13, rax
    r13 = v5167;

    // 0x180b8da36: sub r12, r13
    r12 = t72;

    // 0x180b8da39: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4144;

    // 0x180b8da44: add rax, r12
    rax = v5271;

    // 0x180b8da47: add r12, r13
    r12 = v5253;

    // 0x180b8da4a: add rcx, rax
    rcx = v5227;

    // 0x180b8da4d: sub r15, rax
    r15 = v5235;

    // 0x180b8da50: neg r12
    r12 = t73;

    // 0x180b8da53: mov r13, qword ptr [rbp - 0x88]
    r13 = v4306;

    // 0x180b8da5e: add rcx, r12
    rcx = v5291;

    // 0x180b8da61: sub r15, r12
    r15 = v5299;

    // 0x180b8da68: add r15, rcx
    r15 = v5321;

    // 0x180b8da6b: mov r12, qword ptr [rbp - 0x28]
    r12 = v2673;

    // 0x180b8da77: sub rbx, r11
    rbx = v5191;

    // 0x180b8da8b: mov rcx, rbx
    rcx = v5362;

    // 0x180b8da8e: sub rcx, rax
    rcx = v5384;

    // 0x180b8daa6: sub rbx, rax
    rbx = v5408;

    // 0x180b8daa9: sub rbx, rcx
    rbx = v5416;

    // 0x180b8dabe: add r11, rsi
    r11 = v5177;

    // 0x180b8dac1: add r11, rax
    r11 = v5446;

    // 0x180b8dac4: add r11, rcx
    r11 = v5454;

    // 0x180b8dad4: add rax, r10
    rax = v5472;

    // 0x180b8db05: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3476;

    // 0x180b8db0d: sub rdi, rax
    rdi = v5510;

    // 0x180b8db17: sub rdi, rcx
    rdi = v5540;

    // 0x180b8db2c: add r8, rdx
    r8 = v5045;

    // 0x180b8db2f: add r8, rax
    r8 = v5582;

    // 0x180b8db32: add r8, rcx
    r8 = v5590;

    // 0x180b8db35: add r8, rdi
    r8 = v5598;

    // 0x180b8db50: pop rbp
    rbp = v2057;

    // 0x1812a1f1d: mov rbp, rsp
    rbp = v5645;

    // 0x1812a1f27: mov rax, qword ptr [r12 + 0xc0]
    rax = v5091;

    // 0x1812a1f2f: mov r13, qword ptr [r12 + 0x198]
    r13 = v5480;

    // 0x1812a1f44: imul rcx, rax
    rcx = t74;

    // 0x1812a1f48: mov rbx, rcx
    rbx = v5680;

    // 0x1812a1f52: mov rcx, rax
    rcx = v5667;

    // 0x1812a1f9e: imul rsi, rcx
    rsi = t75;

    // 0x1812a1fa9: add rdi, rsi
    rdi = t76;

    // 0x1812a1fb0: sub rdi, r8
    rdi = t77;

    // 0x1812a1fbd: add rcx, rdi
    rcx = t78;

    // 0x1812a1fe9: mov rax, r10
    rax = v5843;

    // 0x1812a1ff9: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x1812a2008: add rdi, rsi
    rdi = t79;

    // 0x1812a200b: add r10, rdi
    r10 = t80;

    // 0x1812a200e: sub r10, r8
    r10 = t81;

    // 0x1812a2011: sub r10, rcx
    r10 = v5885;

    // 0x1812a201e: add r11, r10
    r11 = t82;

    // 0x1812a2021: add r8, rbx
    r8 = t83;

    // 0x1812a2024: add r8, rcx
    r8 = v5911;

    // 0x1812a202f: add r8, r11
    r8 = v5919;

    // 0x1812a206d: add r10, r11
    r10 = v5996;

    // 0x1812a2070: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1812a2082: mov r14, rdx
    r14 = v6008;

    // 0x1812a2085: xor r14, rbx
    r14 = v6010;

    // 0x1812a208c: mov rcx, r14
    rcx = v6021;

    // 0x1812a2093: mov r11, r14
    r11 = v6021;

    // 0x1812a20ae: mov r12, rdx
    r12 = v6008;

    // 0x1812a20b1: xor r12, r15
    r12 = v6050;

    // 0x1812a20b8: mov rcx, r12
    rcx = v6072;

    // 0x1812a20bf: mov rax, r12
    rax = v6072;

    // 0x1812a20f1: mov r14, rdx
    r14 = v6008;

    // 0x1812a20f8: xor r14, r11
    r14 = v6139;

    // 0x1812a20ff: mov rcx, r14
    rcx = v6161;

    // 0x1812a2106: mov r15, r14
    r15 = v6161;

    // 0x1812a211a: mov r12, rax
    r12 = v6119;

    // 0x1812a214c: xor rdx, r11
    rdx = v6254;

    // 0x1812a2153: mov rcx, rdx
    rcx = v6263;

    // 0x1812a215a: mov r15, rdx
    r15 = v6263;

    // 0x1812a216b: mov r14, qword ptr [rbp - 0x10]
    r14 = v5845;

    // 0x1812a21a0: or rcx, r11
    rcx = v6362;

    // 0x1812a21ad: imul r9, rcx
    r9 = v6376;

    // 0x1812a21be: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5349;

    // 0x1812a21c5: imul r11, qword ptr [rcx + 0xb8]
    r11 = v2054;

    // 0x1812a21d4: mov rax, qword ptr [rcx]
    rax = v4925;

    // 0x1812a21db: mov rax, qword ptr [rcx + 8]
    rax = v2059;

    // 0x1812a21e3: mov rax, qword ptr [rcx + 0x38]
    rax = v2050;

    // 0x1812a21eb: mov r9, qword ptr [rcx + 0x50]
    r9 = v2234;

    // 0x1812a21f6: mov r9, qword ptr [rcx + 0x78]
    r9 = v2048;

    // 0x1812a2201: mov r9, qword ptr [rcx + 0xf0]
    r9 = v2247;

    // 0x1812a220f: mov r9, qword ptr [rcx + 0x178]
    r9 = v5341;

    // 0x1812a2238: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5773;

    // 0x1812a223c: mov r8, rdx
    r8 = v6522;

    // 0x1812a223f: sub r8, rcx
    r8 = t84;

    // 0x1812a224c: add r9, r8
    r9 = t85;

    // 0x1812a224f: mov r15, qword ptr [rbp - 0x20]
    r15 = v5750;

    // 0x1812a2257: mov r12, qword ptr [rbp - 0x98]
    r12 = v5680;

    // 0x1812a225e: add rcx, r12
    rcx = t86;

    // 0x1812a2261: add rcx, r9
    rcx = v6552;

    // 0x1812a2286: mov rcx, rdx
    rcx = v6522;

    // 0x1812a2289: sub rcx, r11
    rcx = t87;

    // 0x1812a2296: add r8, rcx
    r8 = t88;

    // 0x1812a229d: add r11, r12
    r11 = t89;

    // 0x1812a22a0: add r11, r8
    r11 = v6616;

    // 0x1812a22b0: mov r9, rdx
    r9 = v6522;

    // 0x1812a22b3: sub r9, rcx
    r9 = t90;

    // 0x1812a22c0: add r8, r9
    r8 = t91;

    // 0x1812a22c3: mov r9, r8
    r9 = v6653;

    // 0x1812a2311: add r11, rdi
    r11 = t92;

    // 0x1812a2314: sub r11, rcx
    r11 = t93;

    // 0x1812a2317: sub r11, r9
    r11 = v6732;

    // 0x1812a2324: add rbx, r11
    rbx = t94;

    // 0x1812a2327: sub r8, r9
    r8 = v6653;

    // 0x1812a232a: add rcx, r12
    rcx = t95;

    // 0x1812a232d: add rcx, r9
    rcx = v6766;

    // 0x1812a2334: sub r8, rbx
    r8 = v6758;

    // 0x1812a2337: add rcx, rbx
    rcx = v6774;

    // 0x1812a233e: add rcx, r8
    rcx = v6794;

    // 0x1812a236d: add r9, rdi
    r9 = t96;

    // 0x1812a2370: sub r9, r8
    r9 = t97;

    // 0x1812a237d: add rcx, r9
    rcx = t98;

    // 0x1812a2384: add rcx, r8
    rcx = v6831;

    // 0x1812a23a1: sub rdi, rcx
    rdi = t99;

    // 0x1812a23a4: add r8, rdi
    r8 = t100;

    // 0x1812a23c5: add rsi, r9
    rsi = t101;

    // 0x1812a23c8: add r9, rdx
    r9 = t102;

    // 0x1812a23cb: sub rdx, rcx
    rdx = t103;

    // 0x1812a23ce: sub rdx, r8
    rdx = v6959;

    // 0x1812a23db: add rdi, rdx
    rdi = t104;

    // 0x1812a23de: add rcx, r12
    rcx = t105;

    // 0x1812a23e1: add rcx, r8
    rcx = v6985;

    // 0x1812a23e8: add rcx, rdi
    rcx = v6993;

    // 0x1812a2400: add rcx, rsi
    rcx = v6943;

    // 0x1812a2407: add rsi, rax
    rsi = v6943;

    // 0x1812a240a: sub rsi, rcx
    rsi = v7040;

    // 0x1812a240d: sub r9, rcx
    r9 = v6951;

    // 0x1812a2410: add r11, r12
    r11 = t106;

    // 0x1812a2413: add r11, rcx
    r11 = v7064;

    // 0x1812a241a: sub r9, rsi
    r9 = v7056;

    // 0x1812a241d: add r11, rsi
    r11 = v7072;

    // 0x1812a2424: add r11, r9
    r11 = v7092;

    // 0x1812a2431: mov rax, qword ptr [rbp - 0x88]
    rax = v6570;

    // 0x1812a2438: mov r8, rax
    r8 = v7114;

    // 0x1812a243b: xor r8, rdx
    r8 = v7112;

    // 0x1812a2442: mov rcx, r8
    rcx = v7125;

    // 0x1812a2449: mov rdi, r8
    rdi = v7125;

    // 0x1812a245d: mov rbx, rax
    rbx = v7114;

    // 0x1812a2460: mov r14, rax
    r14 = v7114;

    // 0x1812a2463: xor rbx, r9
    rbx = v7154;

    // 0x1812a246a: mov rcx, rbx
    rcx = v7167;

    // 0x1812a2471: mov rax, rbx
    rax = v7167;

    // 0x1812a24a3: mov r8, r14
    r8 = v7158;

    // 0x1812a24a6: xor r8, rdi
    r8 = v7235;

    // 0x1812a24ad: mov rcx, r8
    rcx = v7246;

    // 0x1812a24b4: mov r9, r8
    r9 = v7246;

    // 0x1812a24df: mov r9, r14
    r9 = v7158;

    // 0x1812a24e2: xor r9, r8
    r9 = v7302;

    // 0x1812a24e9: mov rcx, r9
    rcx = v7313;

    // 0x1812a24f0: mov rbx, r9
    rbx = v7313;

    // 0x1812a2523: mov r8, r14
    r8 = v7158;

    // 0x1812a2526: xor r8, rdi
    r8 = v7385;

    // 0x1812a252d: mov rcx, r8
    rcx = v7396;

    // 0x1812a2534: mov r9, r8
    r9 = v7396;

    // 0x1812a256b: mov r14, qword ptr [rbp - 0x40]
    r14 = v6008;

    // 0x1812a256f: mov rdx, r14
    rdx = v7475;

    // 0x1812a2572: xor rdx, rax
    rdx = v7473;

    // 0x1812a2579: mov rcx, rdx
    rcx = v7486;

    // 0x1812a2580: mov r8, rdx
    r8 = v7486;

    // 0x1812a2597: mov rbx, r14
    rbx = v7475;

    // 0x1812a259a: xor rbx, r9
    rbx = v7522;

    // 0x1812a25a1: mov rcx, rbx
    rcx = v7533;

    // 0x1812a25a8: mov rdx, rbx
    rdx = v7533;

    // 0x1812a25ca: mov r9, r14
    r9 = v7475;

    // 0x1812a25cd: mov rsi, r14
    rsi = v7475;

    // 0x1812a25d0: xor r9, rax
    r9 = v7584;

    // 0x1812a25d7: mov rcx, r9
    rcx = v7597;

    // 0x1812a25de: mov rbx, r9
    rbx = v7597;

    // 0x1812a2624: sub r14, rdi
    r14 = v7693;

    // 0x1812a2642: mov r9, rsi
    r9 = v7588;

    // 0x1812a2645: xor r9, r8
    r9 = v7724;

    // 0x1812a264c: mov rcx, r9
    rcx = v7735;

    // 0x1812a2653: mov rbx, r9
    rbx = v7735;

    // 0x1812a268a: mov rbx, rcx
    rbx = v7810;

    // 0x1812a269b: mov r9, rsi
    r9 = v7588;

    // 0x1812a269e: xor r9, r8
    r9 = v7816;

    // 0x1812a26a5: mov rcx, r9
    rcx = v7827;

    // 0x1812a26ac: mov rsi, r9
    rsi = v7827;

    // 0x1812a26c6: mov rax, qword ptr [rbp - 0x48]
    rax = v6409;

    // 0x1812a26ca: add rax, rdi
    rax = v7892;

    // 0x1812a26d1: add rdi, r14
    rdi = v7711;

    // 0x1812a26d4: sub rsi, rdi
    rsi = v7885;

    // 0x1812a26e1: mov r8, r11
    r8 = v7808;

    // 0x1812a26e4: xor r8, rdx
    r8 = v7929;

    // 0x1812a26eb: mov rcx, r8
    rcx = v7940;

    // 0x1812a26f2: mov rax, r8
    rax = v7940;

    // 0x1812a271a: mov r8, r11
    r8 = v7808;

    // 0x1812a271d: mov rsi, r11
    rsi = v7808;

    // 0x1812a2720: xor rsi, rdx
    rsi = v7990;

    // 0x1812a2727: mov rcx, rsi
    rcx = v8003;

    // 0x1812a272e: mov r11, rsi
    r11 = v8003;

    // 0x1812a2759: mov rdx, r8
    rdx = v7992;

    // 0x1812a275c: xor rdx, rax
    rdx = v8059;

    // 0x1812a2763: mov rcx, rdx
    rcx = v8070;

    // 0x1812a276a: mov rsi, rdx
    rsi = v8070;

    // 0x1812a279c: add rdi, r9
    rdi = v8137;

    // 0x1812a27a9: sub rbx, rdi
    rbx = v8158;

    // 0x1812a27b7: mov rax, r15
    rax = v8052;

    // 0x1812a27cb: mov rdx, r8
    rdx = v7992;

    // 0x1812a27d2: xor rdx, rax
    rdx = v8196;

    // 0x1812a27d9: mov rcx, rdx
    rcx = v8218;

    // 0x1812a27e0: mov rsi, rdx
    rsi = v8218;

    // 0x1812a2809: mov rsi, rax
    rsi = v8288;

    // 0x1812a2816: xor r8, rax
    r8 = v8292;

    // 0x1812a281d: mov rcx, r8
    rcx = v8301;

    // 0x1812a2824: mov r10, r8
    r10 = v8301;

    // 0x1812a2842: mov rcx, r10
    rcx = v8361;

    // 0x1812a2845: sub rcx, rdi
    rcx = v8368;

    // 0x1812a2848: sub rcx, rbx
    rcx = v8370;

    // 0x1812a286a: sub rdx, rdi
    rdx = v8402;

    // 0x1812a286d: sub rdx, r13
    rdx = v8404;

    // 0x1812a287a: mov r11, qword ptr [rbp - 0x40]
    r11 = v6008;

    // 0x1812a287e: xor r11, rsi
    r11 = v8420;

    // 0x1812a2885: mov rcx, r11
    rcx = v8431;

    // 0x1812a288c: mov r8, r11
    r8 = v8431;

    // 0x1812a28a8: mov rcx, r8
    rcx = v8471;

    // 0x1812a28ab: sub rcx, rdi
    rcx = v8489;

    // 0x1812a28ae: sub rcx, rbx
    rcx = v8491;

    // 0x1812a28b1: sub rcx, rax
    rcx = v8499;

    // 0x1812a28b4: mov rax, qword ptr [rbp - 0x10]
    rax = v5845;

    // 0x1812a28c7: sub rcx, rdx
    rcx = v8507;

    // 0x1812a28d7: add r14, qword ptr [rbp - 0x20]
    r14 = v7894;

    // 0x1812a28db: add r14, r9
    r14 = v8559;

    // 0x1812a28de: add r14, r13
    r14 = v8567;

    // 0x1812a28e1: add r14, rdx
    r14 = v8575;

    // 0x1812a28f1: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6335;

    // 0x1812a28f9: add rdx, rax
    rdx = v8593;

    // 0x1812a28fc: mov r8, rdx
    r8 = v8607;

    // 0x1812a2909: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6816;

    // 0x1812a290d: mov rax, qword ptr [rbp - 0x30]
    rax = v6422;

    // 0x1812a2911: sub rax, rdi
    rax = v8637;

    // 0x1812a2914: mov r13, qword ptr [rbp - 0x50]
    r13 = v7856;

    // 0x1812a2918: mov r15, r13
    r15 = v8647;

    // 0x1812a291b: or r15, qword ptr [rbp - 0x28]
    r15 = v7675;

    // 0x1812a291f: mov rdx, r15
    rdx = v8651;

    // 0x1812a2922: or rdx, qword ptr [rbp - 0x70]
    rdx = v8168;

    // 0x1812a292a: or r11, rcx
    r11 = v8601;

    // 0x1812a292d: mov rcx, rdx
    rcx = v8660;

    // 0x1812a2930: or rcx, r11
    rcx = v8678;

    // 0x1812a2933: or rcx, qword ptr [rbp - 0x60]
    rcx = v8332;

    // 0x1812a293f: add rax, rdi
    rax = v8635;

    // 0x1812a2942: mov rdx, rax
    rdx = v8716;

    // 0x1812a2945: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v7015;

    // 0x1812a294c: mov r9, qword ptr [rbp - 0x38]
    r9 = v6435;

    // 0x1812a2950: sub r9, rdi
    r9 = v8728;

    // 0x1812a2965: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5349;

    // 0x1812a2973: mov r8, rcx
    r8 = v8758;

    // 0x1812a2980: or rax, r11
    rax = v8800;

    // 0x1812a298a: imul rax, r9
    rax = v8730;

    // 0x1812a298e: add rax, rdi
    rax = v8820;

    // 0x1812a2995: mov rax, qword ptr [rbp - 0x48]
    rax = v6409;

    // 0x1812a2999: sub rax, qword ptr [rbp - 0x58]
    rax = v8843;

    // 0x1812a29cd: mov r10, qword ptr [rbp - 0x60]
    r10 = v8332;

    // 0x1812a29d1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8660;

    // 0x1812a29d5: or rdx, r10
    rdx = v8894;

    // 0x1812a29ea: add r12, r15
    r12 = v8920;

    // 0x1812a29ed: mov rax, qword ptr [rbp - 0x70]
    rax = v8168;

    // 0x1812a29f5: sub r15, r12
    r15 = v8890;

    // 0x1812a2a02: add r14, r15
    r14 = v8944;

    // 0x1812a2a09: or r10, rax
    r10 = v8930;

    // 0x1812a2a11: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6461;

    // 0x1812a2a18: sub rcx, rdi
    rcx = v8974;

    // 0x1812a2a21: or rsi, r13
    rsi = v8986;

    // 0x1812a2a24: imul rsi, rcx
    rsi = v8976;

    // 0x1812a2a28: mov rax, qword ptr [rbp - 0x78]
    rax = v6816;

    // 0x1812a2a2c: sub rax, rdi
    rax = v9004;

    // 0x1812a2a2f: sub rax, rsi
    rax = t107;

    // 0x1812a2a32: sub rcx, rsi
    rcx = t108;

    // 0x1812a2a35: add rsi, rdi
    rsi = v9000;

    // 0x1812a2a3c: add rsi, rax
    rsi = v9030;

    // 0x1812a2a3f: sub rcx, rax
    rcx = v9022;

    // 0x1812a2a46: add rcx, rsi
    rcx = v9042;

    // 0x1812a2a4d: mov rax, qword ptr [rbp - 0xd8]
    rax = v6394;

    // 0x1812a2a5b: mov rax, qword ptr [rbp - 0x100]
    rax = v5667;

    // 0x1812a2a66: mov r11, rdx
    r11 = v9096;

    // 0x1812a2a77: add r11, qword ptr [rbp - 0x98]
    r11 = v5680;

    // 0x1812a2a96: imul r13, rax
    r13 = t109;

    // 0x1812a2a9a: imul rax, rcx
    rax = t110;

    // 0x1812a2a9e: add r13, rdx
    r13 = v9124;

    // 0x1812a2aa1: add rax, rdx
    rax = v9128;

    // 0x1812a2aa9: add r11, r13
    r11 = v9108;

    // 0x1812a2aac: sub rax, r13
    rax = v9140;

    // 0x1812a2aaf: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6335;

    // 0x1812a2ab7: add rax, r11
    rax = v9152;

    // 0x1812a2ac1: mov rax, qword ptr [rbp - 0xe0]
    rax = v6474;

    // 0x1812a2ac8: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6570;

    // 0x1812a2acf: sub rax, rcx
    rax = v9193;

    // 0x1812a2ad2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8694;

    // 0x1812a2ada: add rax, rcx
    rax = v9195;

    // 0x1812a2ae4: mov rax, qword ptr [rbp - 0xf8]
    rax = v5856;

    // 0x1812a2aeb: sub rax, rdi
    rax = v9230;

    // 0x1812a2af2: add rax, rdi
    rax = v8726;

    // 0x1812a2afc: mov r11, r8
    r11 = v8782;

    // 0x1812a2aff: mov r13, qword ptr [rbp - 0xe8]
    r13 = v6487;

    // 0x1812a2b06: imul ecx, r13d, 0xb538d833
    rcx = t111;

    // 0x1812a2b0d: mov r8, qword ptr [rbp - 0x58]
    r8 = v7992;

    // 0x1812a2b11: mov rsi, r8
    rsi = v9272;

    // 0x1812a2b14: sub rsi, rcx
    rsi = t112;

    // 0x1812a2b17: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7675;

    // 0x1812a2b1f: mov rax, qword ptr [rbp - 0x40]
    rax = v6008;

    // 0x1812a2b23: sub rax, rcx
    rax = t112;

    // 0x1812a2b26: add rcx, rdi
    rcx = v9268;

    // 0x1812a2b29: sub rax, rdi
    rax = v9292;

    // 0x1812a2b2c: sub rsi, rdi
    rsi = v9276;

    // 0x1812a2b2f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7856;

    // 0x1812a2b37: sub rsi, rdi
    rsi = v9316;

    // 0x1812a2b3e: add rcx, rdi
    rcx = v9300;

    // 0x1812a2b41: sub rax, rdi
    rax = v9308;

    // 0x1812a2b44: add rcx, rsi
    rcx = v9342;

    // 0x1812a2b47: sub rax, rsi
    rax = v9350;

    // 0x1812a2b52: add rax, rcx
    rax = v9358;

    // 0x1812a2b66: mov rsi, r13
    rsi = v9265;

    // 0x1812a2b69: imul rcx, r13
    rcx = t113;

    // 0x1812a2b6d: mov rax, qword ptr [rbp - 0xd0]
    rax = v6702;

    // 0x1812a2b74: sub rsi, rax
    rsi = v9399;

    // 0x1812a2b77: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8898;

    // 0x1812a2b7f: sub rcx, rax
    rcx = v9401;

    // 0x1812a2b86: sub rcx, rdi
    rcx = v9421;

    // 0x1812a2b89: sub rsi, rdi
    rsi = v9407;

    // 0x1812a2b8c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8524;

    // 0x1812a2b94: add r10, rcx
    r10 = v9449;

    // 0x1812a2b97: sub rsi, rcx
    rsi = v9439;

    // 0x1812a2b9a: mov rax, rdx
    rax = v9168;

    // 0x1812a2ba1: add rsi, r10
    rsi = v9453;

    // 0x1812a2bab: add r8, rbx
    r8 = v8916;

    // 0x1812a2bae: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8845;

    // 0x1812a2bb2: sub rdx, rbx
    rdx = v9502;

    // 0x1812a2bc6: add rcx, r8
    rcx = v9494;

    // 0x1812a2bd3: sub rsi, rcx
    rsi = v9534;

    // 0x1812a2bda: add rsi, rcx
    rsi = v9526;

    // 0x1812a2bf2: mov r8, qword ptr [rbp - 0x48]
    r8 = v6409;

    // 0x1812a2c1e: add r8, rsi
    r8 = v9606;

    // 0x1812a2c32: mov r8, qword ptr [rbp - 0xf0]
    r8 = v6448;

    // 0x1812a2c47: sub r15, r14
    r15 = v8936;

    // 0x1812a2c54: add rcx, r15
    rcx = v9676;

    // 0x1812a2c5b: sub r15, rcx
    r15 = v9668;

    // 0x1812a2c68: add rsi, r15
    rsi = v9698;

    // 0x1812a2c6f: add r9, r8
    r9 = v9639;

    // 0x1812a2c72: add r9, r12
    r9 = v9712;

    // 0x1812a2c75: add r9, r14
    r9 = v9720;

    // 0x1812a2c78: add r9, rcx
    r9 = v9728;

    // 0x1812a2c7b: add r9, rsi
    r9 = v9736;

    // 0x1812a2c92: mov r12, r11
    r12 = v9263;

    // 0x1812a2c9c: pop rbp
    rbp = v5640;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v9618;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v9649;

    // 0x180390c4e: mov rsp, r12
    rsp = v9770;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t114;
    zmm0 = t115;
    zmm0 = t116;
    zmm0 = t117;
    zmm0 = t118;
    zmm0 = t119;
    zmm0 = t120;
    zmm0 = t121;

    // 0x180390c85: mov r12, rsp
    r12 = v10590;

    // 0x18070a9ef: mov rbp, rsp
    rbp = v10682;

    // 0x18070a9f9: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v9081;

    // 0x18070aa01: mov rax, qword ptr [r12 + 0x170]
    rax = t122;

    // 0x18070aa10: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v10643;

    // 0x18070aa18: mov edi, eax
    rdi = t123;

    // 0x18070aa1a: shr edi, 0x1f
    rdi = t124;

    // 0x18070aa25: sub rax, rsi
    rax = t125;

    // 0x18070aa2c: imul rax, rdi
    rax = t126;

    // 0x18070aa30: mov rdi, rax
    rdi = v10764;

    // 0x18070aa63: sub rdx, rsi
    rdx = t127;

    // 0x18070aa66: sub rdx, rdi
    rdx = t128;

    // 0x18070aa69: imul rdx, r10
    rdx = v10824;

    // 0x18070aa93: mov rsi, rcx
    rsi = v10853;

    // 0x18070aa96: mov r11, rcx
    r11 = v10853;

    // 0x18070aa99: xor rsi, rax
    rsi = v10857;

    // 0x18070aaa0: mov rcx, rsi
    rcx = v10870;

    // 0x18070aaa7: mov rdi, rsi
    rdi = v10870;

    // 0x18070aab4: mov r9, rdi
    r9 = v10899;

    // 0x18070aac1: mov r8, r11
    r8 = v10861;

    // 0x18070aac4: xor r8, rdi
    r8 = v10908;

    // 0x18070aacb: mov rcx, r8
    rcx = v10919;

    // 0x18070aad2: mov rsi, r8
    rsi = v10919;

    // 0x18070aaea: mov r15, r9
    r15 = v10948;

    // 0x18070aafb: mov rdi, r11
    rdi = v10861;

    // 0x18070aafe: xor rdi, rax
    rdi = v10972;

    // 0x18070ab05: mov rcx, rdi
    rcx = v10994;

    // 0x18070ab0c: mov r8, rdi
    r8 = v10994;

    // 0x18070ab6a: mov r8, r11
    r8 = v10861;

    // 0x18070ab6d: xor r8, rdi
    r8 = v11121;

    // 0x18070ab74: mov rcx, r8
    rcx = v11132;

    // 0x18070ab7b: mov r9, r8
    r9 = v11132;

    // 0x18070abab: mov r11, rcx
    r11 = v11213;

    // 0x18070abbd: mov r9, rax
    r9 = v11217;

    // 0x18070abc0: xor r9, r8
    r9 = v11219;

    // 0x18070abc7: mov rcx, r9
    rcx = v11230;

    // 0x18070abce: mov rdi, r9
    rdi = v11230;

    // 0x18070abdf: mov r15, r11
    r15 = v11261;

    // 0x18070abf7: mov r8, rax
    r8 = v11217;

    // 0x18070abfa: xor r8, rsi
    r8 = v11292;

    // 0x18070ac01: mov rcx, r8
    rcx = v11303;

    // 0x18070ac08: mov r9, r8
    r9 = v11303;

    // 0x18070ac1c: mov r11, r9
    r11 = v11339;

    // 0x18070ac36: mov r9, rax
    r9 = v11217;

    // 0x18070ac3d: xor r9, r8
    r9 = v11361;

    // 0x18070ac44: mov rcx, r9
    rcx = v11383;

    // 0x18070ac4b: mov rdi, r9
    rdi = v11383;

    // 0x18070ac5c: mov r10, r11
    r10 = v11350;

    // 0x18070ac73: xor rax, r8
    rax = v11443;

    // 0x18070ac7a: mov rcx, rax
    rcx = v11452;

    // 0x18070ac81: mov r11, rax
    r11 = v11452;

    // 0x18070acb2: mov r9, rbx
    r9 = v10719;

    // 0x18070acdb: mov rdi, qword ptr [rbp - 0x18]
    rdi = v10725;

    // 0x18070ace9: mov r8, rax
    r8 = v11566;

    // 0x18070acec: or r8, rsi
    r8 = v11595;

    // 0x18070acf6: mov ebx, edi
    rbx = t124;

    // 0x18070acf8: xor bl, 1
    rbx = t129;

    // 0x18070ad03: movzx eax, bl
    rax = t130;

    // 0x18070ad06: or rax, rsi
    rax = t131;

    // 0x18070ad09: or rax, r15
    rax = v11654;

    // 0x18070ad0c: or rax, r8
    rax = v11661;

    // 0x18070ad20: or rax, rcx
    rax = v11668;

    // 0x18070ad2d: imul rcx, rax
    rcx = t132;

    // 0x18070ad3b: add rax, rcx
    rax = t133;

    // 0x18070ad3e: imul rax, qword ptr [r12 + 0xc0]
    rax = t134;

    // 0x18070ad4e: mov rax, qword ptr [r12]
    rax = v10622;

    // 0x18070ad56: mov rax, qword ptr [r12 + 0x38]
    rax = v8824;

    // 0x18070ad6b: mov rax, qword ptr [r12 + 0x78]
    rax = v9062;

    // 0x18070ad77: mov rax, r12
    rax = v10599;

    // 0x18070ad81: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18070adb4: mov rax, qword ptr [rbp - 0x38]
    rax = v10704;

    // 0x18070adb8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10764;

    // 0x18070adbc: add rax, rcx
    rax = t135;

    // 0x18070adbf: mov r11, qword ptr [rdx + rax]
    r11 = v8845;

    // 0x18070adcd: mov rsi, r11
    rsi = v11855;

    // 0x18070add7: mov rcx, rsi
    rcx = v11868;

    // 0x18070adde: mov r8, rsi
    r8 = v11868;

    // 0x18070adf2: mov rbx, r11
    rbx = v11855;

    // 0x18070adfc: mov rcx, rbx
    rcx = v11908;

    // 0x18070ae03: mov rdx, rbx
    rdx = v11908;

    // 0x18070ae32: sub rax, r12
    rax = v11968;

    // 0x18070ae68: mov r9, r11
    r9 = v11855;

    // 0x18070ae72: mov rcx, r9
    rcx = v12040;

    // 0x18070ae79: mov rdi, r9
    rdi = v12040;

    // 0x18070ae8a: or bl, byte ptr [rbp - 0x18]
    rbx = t136;

    // 0x18070aeab: mov r13, r11
    r13 = v11855;

    // 0x18070aeb5: mov rcx, r13
    rcx = v12116;

    // 0x18070aebc: mov r10, r13
    r10 = v12116;

    // 0x18070aee4: or r9b, bl
    r9 = t137;

    // 0x18070aee7: movzx edi, r9b
    rdi = t138;

    // 0x18070aeeb: imul rdi, r14
    rdi = t139;

    // 0x18070aefc: sub rax, rdi
    rax = t140;

    // 0x18070aeff: add rsi, r12
    rsi = v11961;

    // 0x18070af02: add rsi, rdi
    rsi = t141;

    // 0x18070af05: mov rbx, qword ptr [rbp - 0x98]
    rbx = v10812;

    // 0x18070af0c: imul rax, rbx
    rax = v12214;

    // 0x18070af10: add rsi, rax
    rsi = t142;

    // 0x18070af1d: mov rsi, qword ptr [rax + rsi]
    rsi = v8845;

    // 0x18070af37: add rsi, r11
    rsi = v11855;

    // 0x18070af41: mov r10, qword ptr [rbp - 0x18]
    r10 = v10725;

    // 0x18070af45: imul rax, r10
    rax = t143;

    // 0x18070af49: mov rdi, r9
    rdi = v12196;

    // 0x18070af4f: sub rdi, rax
    rdi = t144;

    // 0x18070af52: mov rcx, rax
    rcx = v12322;

    // 0x18070af55: imul rdi, rbx
    rdi = v12336;

    // 0x18070af59: mov r8, rdi
    r8 = v12346;

    // 0x18070af5c: mov rax, qword ptr [rbp - 0x38]
    rax = v10704;

    // 0x18070af60: sub rax, rsi
    rax = t145;

    // 0x18070af63: add rax, qword ptr [rbp - 0x10]
    rax = t146;

    // 0x18070af67: sub rax, rcx
    rax = t147;

    // 0x18070af6a: lea rdi, [rsi + rcx]
    rdi = t148;

    // 0x18070af6e: add rdi, r8
    rdi = t149;

    // 0x18070af71: sub rax, r8
    rax = t150;

    // 0x18070af85: mov rcx, r11
    rcx = v12405;

    // 0x18070af8c: mov r9, r11
    r9 = v12405;

    // 0x18070af93: shr r9, cl
    r9 = v12420;

    // 0x18070af9e: mov rax, qword ptr [rax + rdi]
    rax = v8845;

    // 0x18070afcb: mov rax, rdx
    rax = v12483;

    // 0x18070afce: sub rax, rcx
    rax = v12485;

    // 0x18070afd1: imul rax, r10
    rax = t151;

    // 0x18070afd5: add rax, rcx
    rax = v12495;

    // 0x18070afe2: mov r8, qword ptr [rbp - 0x20]
    r8 = v10861;

    // 0x18070afe6: xor r8, rdi
    r8 = v12507;

    // 0x18070afed: mov rcx, r8
    rcx = v12518;

    // 0x18070aff4: mov r9, r8
    r9 = v12518;

    // 0x18070b013: sub r8, rax
    r8 = t152;

    // 0x18070b016: mov r12, qword ptr [rbp - 0x40]
    r12 = v11637;

    // 0x18070b01a: imul r8, r12
    r8 = v12567;

    // 0x18070b01e: sub r9, rax
    r9 = t153;

    // 0x18070b021: sub r9, r8
    r9 = t154;

    // 0x18070b02e: mov r11, qword ptr [rbp - 0x28]
    r11 = v11217;

    // 0x18070b032: xor r11, r10
    r11 = v12597;

    // 0x18070b039: mov rcx, r11
    rcx = v12608;

    // 0x18070b040: mov rdi, r11
    rdi = v12608;

    // 0x18070b054: add rcx, r9
    rcx = t155;

    // 0x18070b069: mov r13, qword ptr [rbp - 0x48]
    r13 = v11261;

    // 0x18070b071: mov r9, rdi
    r9 = v12658;

    // 0x18070b074: sub r9, rax
    r9 = t156;

    // 0x18070b077: sub r9, r8
    r9 = t157;

    // 0x18070b07a: add r8, rcx
    r8 = v12577;

    // 0x18070b07d: sub r9, rcx
    r9 = v12692;

    // 0x18070b080: lea rcx, [rax + r8]
    rcx = t158;

    // 0x18070b084: sub rdx, rcx
    rdx = t159;

    // 0x18070b087: mov r15, qword ptr [rbp - 0x50]
    r15 = v11595;

    // 0x18070b08f: sub r9, rdx
    r9 = v12708;

    // 0x18070b09c: add r10, r9
    r10 = t160;

    // 0x18070b09f: mov r11, qword ptr [rbp - 0x58]
    r11 = v11566;

    // 0x18070b0a7: add rcx, rdx
    rcx = v12716;

    // 0x18070b0aa: add rcx, r10
    rcx = v12756;

    // 0x18070b0b7: sub r9, rcx
    r9 = t161;

    // 0x18070b0ba: add rax, qword ptr [rbp - 0x60]
    rax = t162;

    // 0x18070b0be: add rax, r8
    rax = t163;

    // 0x18070b0c1: add rax, rdx
    rax = v12790;

    // 0x18070b0c4: add rax, r10
    rax = v12798;

    // 0x18070b0d1: add rdx, rax
    rdx = t164;

    // 0x18070b0d4: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v11686;

    // 0x18070b0df: add rdx, r9
    rdx = v12816;

    // 0x18070b0f0: mov r14, qword ptr [rbp - 0x90]
    r14 = v10719;

    // 0x18070b0fa: mov rax, qword ptr [rbp - 0xb0]
    rax = v11750;

    // 0x18070b101: mov rcx, qword ptr [rbp - 0x80]
    rcx = v11815;

    // 0x18070b105: sub rax, rcx
    rax = v12860;

    // 0x18070b108: sub rax, r9
    rax = t165;

    // 0x18070b115: add r8, rax
    r8 = t166;

    // 0x18070b118: mov rdx, r12
    rdx = v12575;

    // 0x18070b11b: or rdx, qword ptr [rbp - 0x18]
    rdx = t167;

    // 0x18070b11f: mov r10, rdx
    r10 = v12892;

    // 0x18070b122: or r10, r15
    r10 = v12899;

    // 0x18070b125: mov rbx, r13
    rbx = v12676;

    // 0x18070b128: mov rax, r13
    rax = v12676;

    // 0x18070b12b: or rbx, r11
    rbx = v12750;

    // 0x18070b12e: mov r12, r11
    r12 = v12750;

    // 0x18070b131: or rbx, r10
    rbx = v12901;

    // 0x18070b134: mov r10, rbx
    r10 = v12921;

    // 0x18070b137: mov r13, rbx
    r13 = v12921;

    // 0x18070b13e: mov r11, qword ptr [rbp - 0x78]
    r11 = v12280;

    // 0x18070b142: or r10, r11
    r10 = v12928;

    // 0x18070b145: imul r10, r8
    r10 = t168;

    // 0x18070b149: add r9, rcx
    r9 = v12853;

    // 0x18070b159: add r8, r10
    r8 = t169;

    // 0x18070b15c: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v11776;

    // 0x18070b163: sub rbx, rsi
    rbx = t170;

    // 0x18070b166: imul rbx, r13
    rbx = t171;

    // 0x18070b16a: add rbx, rsi
    rbx = t172;

    // 0x18070b17e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v11802;

    // 0x18070b185: sub rcx, rsi
    rcx = t173;

    // 0x18070b192: add rcx, r9
    rcx = t174;

    // 0x18070b195: or rdx, rax
    rdx = v12892;

    // 0x18070b198: or rdx, r11
    rdx = v13041;

    // 0x18070b19b: mov r13, r11
    r13 = v12943;

    // 0x18070b19e: imul rdx, rcx
    rdx = t175;

    // 0x18070b1a2: mov r10, qword ptr [rbp - 0x10]
    r10 = v12438;

    // 0x18070b1a9: sub r10, rdx
    r10 = t176;

    // 0x18070b1ac: add r10, r9
    r10 = t177;

    // 0x18070b1b3: mov r9, r12
    r9 = v12919;

    // 0x18070b1b6: or r9, rdi
    r9 = v12824;

    // 0x18070b1b9: mov r15, rdi
    r15 = v12824;

    // 0x18070b1bc: sub rcx, rdx
    rcx = t178;

    // 0x18070b1bf: sub rcx, r10
    rcx = v13102;

    // 0x18070b1c6: add rdx, rsi
    rdx = t179;

    // 0x18070b1c9: add rdx, r10
    rdx = v13122;

    // 0x18070b1d6: add rsi, rdx
    rsi = t180;

    // 0x18070b1d9: add rsi, rcx
    rsi = v13140;

    // 0x18070b1dc: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v11195;

    // 0x18070b1ed: mov rax, r14
    rax = v12851;

    // 0x18070b1f2: mov r11, qword ptr [rbp - 0x38]
    r11 = v10704;

    // 0x18070b1f6: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v11830;

    // 0x18070b1fd: sub r11, rdi
    r11 = v13171;

    // 0x18070b20e: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v10599;

    // 0x18070b215: mov r9, qword ptr [rbp - 0x20]
    r9 = v12830;

    // 0x18070b22b: setne sil
    rsi = t181;

    // 0x18070b247: lea r9, [r10 + r8]
    r9 = v13255;

    // 0x18070b24b: imul r9, qword ptr [rbp - 0x18]
    r9 = t182;

    // 0x18070b250: mov r12, qword ptr [rbp - 0x48]
    r12 = v11261;

    // 0x18070b254: or r12, qword ptr [rbp - 0x40]
    r12 = v11637;

    // 0x18070b258: sub r10, r9
    r10 = t183;

    // 0x18070b265: add rbx, r10
    rbx = t184;

    // 0x18070b268: imul rbx, r12
    rbx = v13282;

    // 0x18070b26c: or sil, r14b
    rsi = t181;

    // 0x18070b26f: and sil, dl
    rsi = t185;

    // 0x18070b272: sub r10, rbx
    r10 = t186;

    // 0x18070b275: add r8, r10
    r8 = t187;

    // 0x18070b278: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v11610;

    // 0x18070b283: or rdx, r15
    rdx = v13100;

    // 0x18070b28a: or rdx, rsi
    rdx = v13337;

    // 0x18070b291: add rdx, rdi
    rdx = v13173;

    // 0x18070b29b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v11722;

    // 0x18070b2a9: mov rdx, qword ptr [rbp - 0x110]
    rdx = v10706;

    // 0x18070b2b0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v12438;

    // 0x18070b2b4: sub rdx, rsi
    rdx = t188;

    // 0x18070b2b7: imul rdx, qword ptr [rbp - 0x30]
    rdx = t189;

    // 0x18070b2bc: add rdx, rsi
    rdx = t190;

    // 0x18070b2c6: mov rdi, rax
    rdi = v13167;

    // 0x18070b2cd: mov r12, qword ptr [rbp - 0xe0]
    r12 = v11817;

    // 0x18070b2d4: mov rdx, r12
    rdx = v13434;

    // 0x18070b2e1: or rax, rdx
    rax = v13445;

    // 0x18070b300: mov rax, r12
    rax = v13434;

    // 0x18070b303: add rax, r11
    rax = v13462;

    // 0x18070b306: imul rax, qword ptr [rbp - 0xf8]
    rax = t191;

    // 0x18070b30e: mov r12, rax
    r12 = v13476;

    // 0x18070b311: mov rax, rdi
    rax = v13417;

    // 0x18070b31b: or rax, rdx
    rax = v13499;

    // 0x18070b32f: add rsi, r12
    rsi = t192;

    // 0x18070b332: sub rdx, r12
    rdx = t193;

    // 0x18070b339: add rdx, rsi
    rdx = v13522;

    // 0x18070b34d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v11595;

    // 0x18070b36d: add rsi, rdx
    rsi = v13575;

    // 0x18070b379: sub rdx, rsi
    rdx = v13571;

    // 0x18070b386: add rdi, rdx
    rdi = v13605;

    // 0x18070b389: add rax, qword ptr [rbp - 0x60]
    rax = v11737;

    // 0x18070b38d: add rax, rsi
    rax = v13615;

    // 0x18070b3a1: add rdx, rdi
    rdx = v13633;

    // 0x18070b3b9: sub r10, r8
    r10 = v13308;

    // 0x18070b3c6: add rdx, r10
    rdx = t194;

    // 0x18070b3cd: add rax, qword ptr [rbp - 0x68]
    rax = v11763;

    // 0x18070b3d1: add rax, r9
    rax = t195;

    // 0x18070b3d4: add rax, rbx
    rax = t196;

    // 0x18070b3d7: add rax, r8
    rax = v13708;

    // 0x18070b3da: add rax, rdx
    rax = v13716;

    // 0x18070b3e7: add rdx, rax
    rdx = t197;

    // 0x18070b3ea: add rdx, qword ptr [rbp - 0x20]
    rdx = t198;

    // 0x18070b3ee: mov r12, rcx
    r12 = v13199;

    // 0x18070b3f8: pop rbp
    rbp = v9780;

    // 0x1803fa0fe: mov rsp, r12
    rsp = v13750;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = 0x0;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12974;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12996;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13148;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13350;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = 0x0;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = 0x0;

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
    rax = v13398;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v13542;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803fa10e: ret
    rsp = 0x7fff001ff0f0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t199;
    *(uint8_t*)0x7fff001fee4e = t200;
    *(uint8_t*)0x7fff001fee4d = t201;
    *(uint8_t*)0x7fff001fee4c = t202;
    *(uint8_t*)0x7fff001fee4b = t203;
    *(uint8_t*)0x7fff001fee4a = t204;
    *(uint8_t*)0x7fff001fee49 = t205;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t206;
    *(uint8_t*)0x7fff001fee7e = t207;
    *(uint8_t*)0x7fff001fee7d = t208;
    *(uint8_t*)0x7fff001fee7c = t209;
    *(uint8_t*)0x7fff001fee7b = t210;
    *(uint8_t*)0x7fff001fee7a = t211;
    *(uint8_t*)0x7fff001fee79 = t212;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t213;
    *(uint8_t*)0x7fff001fee26 = t214;
    *(uint8_t*)0x7fff001fee25 = t215;
    *(uint8_t*)0x7fff001fee24 = t216;
    *(uint8_t*)0x7fff001fee23 = t217;
    *(uint8_t*)0x7fff001fee22 = t218;
    *(uint8_t*)0x7fff001fee21 = t219;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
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
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t220;
    *(uint8_t*)0x7fff001feebe = t221;
    *(uint8_t*)0x7fff001feebd = t222;
    *(uint8_t*)0x7fff001feebc = t223;
    *(uint8_t*)0x7fff001feebb = t224;
    *(uint8_t*)0x7fff001feeba = t225;
    *(uint8_t*)0x7fff001feeb9 = t226;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t227;
    *(uint8_t*)0x7fff001feec6 = t228;
    *(uint8_t*)0x7fff001feec5 = t229;
    *(uint8_t*)0x7fff001feec4 = t230;
    *(uint8_t*)0x7fff001feec3 = t231;
    *(uint8_t*)0x7fff001feec2 = t232;
    *(uint8_t*)0x7fff001feec1 = t233;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t234;
    *(uint8_t*)0x7fff001feee6 = t235;
    *(uint8_t*)0x7fff001feee5 = t236;
    *(uint8_t*)0x7fff001feee4 = t237;
    *(uint8_t*)0x7fff001feee3 = t238;
    *(uint8_t*)0x7fff001feee2 = t239;
    *(uint8_t*)0x7fff001feee1 = t240;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t241;
    *(uint8_t*)0x7fff001feefe = t242;
    *(uint8_t*)0x7fff001feefd = t243;
    *(uint8_t*)0x7fff001feefc = t244;
    *(uint8_t*)0x7fff001feefb = t245;
    *(uint8_t*)0x7fff001feefa = t246;
    *(uint8_t*)0x7fff001feef9 = t247;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t248;
    *(uint8_t*)0x7fff001fef0e = t249;
    *(uint8_t*)0x7fff001fef0d = t250;
    *(uint8_t*)0x7fff001fef0c = t251;
    *(uint8_t*)0x7fff001fef0b = t252;
    *(uint8_t*)0x7fff001fef0a = t253;
    *(uint8_t*)0x7fff001fef09 = t254;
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
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t255;
    *(uint8_t*)0x7fff001fef36 = t256;
    *(uint8_t*)0x7fff001fef35 = t257;
    *(uint8_t*)0x7fff001fef34 = t258;
    *(uint8_t*)0x7fff001fef33 = t259;
    *(uint8_t*)0x7fff001fef32 = t260;
    *(uint8_t*)0x7fff001fef31 = t261;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t262;
    *(uint8_t*)0x7fff001fef66 = t263;
    *(uint8_t*)0x7fff001fef65 = t264;
    *(uint8_t*)0x7fff001fef64 = t265;
    *(uint8_t*)0x7fff001fef63 = t266;
    *(uint8_t*)0x7fff001fef62 = t267;
    *(uint8_t*)0x7fff001fef61 = t268;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t269;
    *(uint8_t*)0x7fff001fef7e = t270;
    *(uint8_t*)0x7fff001fef7d = t271;
    *(uint8_t*)0x7fff001fef7c = t272;
    *(uint8_t*)0x7fff001fef7b = t273;
    *(uint8_t*)0x7fff001fef7a = t274;
    *(uint8_t*)0x7fff001fef79 = t275;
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
    *(uint8_t*)0x7fff001fefbf = t276;
    *(uint8_t*)0x7fff001fefbe = t277;
    *(uint8_t*)0x7fff001fefbd = t278;
    *(uint8_t*)0x7fff001fefbc = t279;
    *(uint8_t*)0x7fff001fefbb = t280;
    *(uint8_t*)0x7fff001fefba = t281;
    *(uint8_t*)0x7fff001fefb9 = t282;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803f3460: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180eaae8c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180eaae9d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b8d1e8: push rbp
    *(uint8_t*)0x7fff001fee37 = t276;
    *(uint8_t*)0x7fff001fee36 = t277;
    *(uint8_t*)0x7fff001fee35 = t278;
    *(uint8_t*)0x7fff001fee34 = t279;
    *(uint8_t*)0x7fff001fee33 = t280;
    *(uint8_t*)0x7fff001fee32 = t281;
    *(uint8_t*)0x7fff001fee31 = t282;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b8d203: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x180b8d22d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc94b758566778fbf;

    // 0x180b8d23e: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc94b758566778fc0;

    // 0x180b8d250: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x2d52223e06ae5604;

    // 0x180b8d260: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x2d52223e06ae5603;

    // 0x180b8d298: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xab6d9c5e968cc8aa;

    // 0x180b8d2c6: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2939;

    // 0x180b8d2d3: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t283;
    *(uint8_t*)0x7fff001fee16 = t284;
    *(uint8_t*)0x7fff001fee15 = t285;
    *(uint8_t*)0x7fff001fee14 = t286;
    *(uint8_t*)0x7fff001fee13 = t287;
    *(uint8_t*)0x7fff001fee12 = t288;
    *(uint8_t*)0x7fff001fee11 = t289;
    *(uint64_t*)0x7fff001fee10 = v3007;

    // 0x180b8d30b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3069;

    // 0x180b8d434: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8316d88d2f181fc2;

    // 0x180b8d469: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3476;

    // 0x180b8d4f6: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v3647;

    // 0x180b8d554: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbb7f1b30c7484598;

    // 0x180b8d589: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3816;

    // 0x180b8d597: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v3845;

    // 0x180b8d64b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t290;
    *(uint8_t*)0x7fff001fedb6 = t291;
    *(uint8_t*)0x7fff001fedb5 = t292;
    *(uint8_t*)0x7fff001fedb4 = t293;
    *(uint8_t*)0x7fff001fedb3 = t294;
    *(uint8_t*)0x7fff001fedb2 = t295;
    *(uint8_t*)0x7fff001fedb1 = t296;
    *(uint64_t*)0x7fff001fedb0 = v4054;

    // 0x180b8d666: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t297;
    *(uint8_t*)0x7fff001fedbe = t298;
    *(uint8_t*)0x7fff001fedbd = t299;
    *(uint8_t*)0x7fff001fedbc = t300;
    *(uint8_t*)0x7fff001fedbb = t301;
    *(uint8_t*)0x7fff001fedba = t302;
    *(uint8_t*)0x7fff001fedb9 = t303;
    *(uint64_t*)0x7fff001fedb8 = v4094;

    // 0x180b8d66d: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2811;

    // 0x180b8d686: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4144;

    // 0x180b8d6dd: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t304;
    *(uint8_t*)0x7fff001fedd6 = t305;
    *(uint8_t*)0x7fff001fedd5 = t306;
    *(uint8_t*)0x7fff001fedd4 = t307;
    *(uint8_t*)0x7fff001fedd3 = t308;
    *(uint8_t*)0x7fff001fedd2 = t309;
    *(uint8_t*)0x7fff001fedd1 = t310;
    *(uint64_t*)0x7fff001fedd0 = v4246;

    // 0x180b8d70e: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v4306;

    // 0x180b8d7fc: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4588;

    // 0x180b8d804: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4601;

    // 0x180b8d83a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4667;

    // 0x180b8d845: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4680;

    // 0x180b8d850: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t311;
    *(uint8_t*)0x7fff001fedc6 = t312;
    *(uint8_t*)0x7fff001fedc5 = t313;
    *(uint8_t*)0x7fff001fedc4 = t314;
    *(uint8_t*)0x7fff001fedc3 = t315;
    *(uint8_t*)0x7fff001fedc2 = t316;
    *(uint8_t*)0x7fff001fedc1 = t317;
    *(uint64_t*)0x7fff001fedc0 = v4693;

    // 0x180b8d86a: mov qword ptr [rcx + r10], rsi
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint8_t*)0x35 = 0x0;
    *(uint8_t*)0x34 = 0x0;
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint64_t*)0x30 = v4712;

    // 0x180b8d892: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe39f255c07e57367;

    // 0x180b8d902: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4811;

    // 0x180b8d918: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v4942;

    // 0x180b8d945: mov qword ptr [r15], rdi
    *(uint64_t*)0x7fff001fee40 = v4925;

    // 0x180b8d970: movzx edx, dl
    *(bytes<0>*)<sym> = t318;
    *(bytes<0>*)<sym> = t319;

    // 0x180b8d973: and ecx, edx
    *(bytes<0>*)<sym> = t320;

    // 0x180b8d975: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4972;

    // 0x180b8d995: mov qword ptr [r15 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = t321;
    *(uint8_t*)0x7fff001fef06 = t322;
    *(uint8_t*)0x7fff001fef05 = t323;
    *(uint8_t*)0x7fff001fef04 = t324;
    *(uint8_t*)0x7fff001fef03 = t325;
    *(uint8_t*)0x7fff001fef02 = t326;
    *(uint8_t*)0x7fff001fef01 = t327;
    *(uint64_t*)0x7fff001fef00 = v5091;

    // 0x180b8da6f: mov qword ptr [r12 + 0x178], r15
    *(uint8_t*)0x7fff001fefbf = t328;
    *(uint8_t*)0x7fff001fefbe = t329;
    *(uint8_t*)0x7fff001fefbd = t330;
    *(uint8_t*)0x7fff001fefbc = t331;
    *(uint8_t*)0x7fff001fefbb = t332;
    *(uint8_t*)0x7fff001fefba = t333;
    *(uint8_t*)0x7fff001fefb9 = t334;
    *(uint64_t*)0x7fff001fefb8 = v5341;

    // 0x180b8dad7: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5480;

    // 0x180b8dadf: mov qword ptr [r12 + 0x1a0], r9
    *(uint64_t*)0x7fff001fefe0 = v5183;

    // 0x1812a1f1c: push rbp
    *(uint8_t*)0x7fff001fee37 = t335;
    *(uint8_t*)0x7fff001fee36 = t336;
    *(uint8_t*)0x7fff001fee35 = t337;
    *(uint8_t*)0x7fff001fee34 = t338;
    *(uint8_t*)0x7fff001fee33 = t339;
    *(uint8_t*)0x7fff001fee32 = t340;
    *(uint8_t*)0x7fff001fee31 = t341;
    *(uint64_t*)0x7fff001fee30 = v5640;

    // 0x1812a1f4b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t342;
    *(uint8_t*)0x7fff001fed9e = t343;
    *(uint8_t*)0x7fff001fed9d = t344;
    *(uint8_t*)0x7fff001fed9c = t345;
    *(uint8_t*)0x7fff001fed9b = t346;
    *(uint8_t*)0x7fff001fed9a = t347;
    *(uint8_t*)0x7fff001fed99 = t348;
    *(uint64_t*)0x7fff001fed98 = v5680;

    // 0x1812a1f55: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t349;
    *(uint8_t*)0x7fff001fed36 = t350;
    *(uint8_t*)0x7fff001fed35 = t351;
    *(uint8_t*)0x7fff001fed34 = t352;
    *(uint8_t*)0x7fff001fed33 = t353;
    *(uint8_t*)0x7fff001fed32 = t354;
    *(uint8_t*)0x7fff001fed31 = t355;
    *(uint64_t*)0x7fff001fed30 = v5667;

    // 0x1812a1f73: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbef78375f6dad9cf;

    // 0x1812a1f86: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbef78375f6dad9d0;

    // 0x1812a1f8c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5750;

    // 0x1812a1fac: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t356;
    *(uint8_t*)0x7fff001fee0e = t357;
    *(uint8_t*)0x7fff001fee0d = t358;
    *(uint8_t*)0x7fff001fee0c = t359;
    *(uint8_t*)0x7fff001fee0b = t360;
    *(uint8_t*)0x7fff001fee0a = t361;
    *(uint8_t*)0x7fff001fee09 = t362;
    *(uint64_t*)0x7fff001fee08 = v5773;

    // 0x1812a1fce: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x54e7306e985260dd;

    // 0x1812a1fe2: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x54e7306e985260de;

    // 0x1812a2001: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t363;
    *(uint8_t*)0x7fff001fed3e = t364;
    *(uint8_t*)0x7fff001fed3d = t365;
    *(uint8_t*)0x7fff001fed3c = t366;
    *(uint8_t*)0x7fff001fed3b = t367;
    *(uint8_t*)0x7fff001fed3a = t368;
    *(uint8_t*)0x7fff001fed39 = t369;
    *(uint64_t*)0x7fff001fed38 = v5856;

    // 0x1812a2027: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5845;

    // 0x1812a20a7: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v5349;

    // 0x1812a20f4: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6008;

    // 0x1812a211d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6119;

    // 0x1812a217f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa01cf53ea87dc81;

    // 0x1812a2192: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6335;

    // 0x1812a21cd: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t370;
    *(uint8_t*)0x7fff001fed5e = t371;
    *(uint8_t*)0x7fff001fed5d = t372;
    *(uint8_t*)0x7fff001fed5c = t373;
    *(uint8_t*)0x7fff001fed5b = t374;
    *(uint8_t*)0x7fff001fed5a = t375;
    *(uint8_t*)0x7fff001fed59 = t376;
    *(uint64_t*)0x7fff001fed58 = v6394;

    // 0x1812a21d7: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x81;
    *(uint8_t*)0x7fff001fedee = 0x35;
    *(uint8_t*)0x7fff001feded = 0x18;
    *(uint8_t*)0x7fff001fedec = 0xf0;
    *(uint8_t*)0x7fff001fedeb = 0x4a;
    *(uint8_t*)0x7fff001fedea = 0xb7;
    *(uint8_t*)0x7fff001fede9 = 0xca;
    *(uint64_t*)0x7fff001fede8 = v6409;

    // 0x1812a21df: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t377;
    *(uint8_t*)0x7fff001fee06 = t378;
    *(uint8_t*)0x7fff001fee05 = t379;
    *(uint8_t*)0x7fff001fee04 = t380;
    *(uint8_t*)0x7fff001fee03 = t381;
    *(uint8_t*)0x7fff001fee02 = t382;
    *(uint8_t*)0x7fff001fee01 = t383;
    *(uint64_t*)0x7fff001fee00 = v6422;

    // 0x1812a21e7: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t384;
    *(uint8_t*)0x7fff001fedfe = t385;
    *(uint8_t*)0x7fff001fedfd = t386;
    *(uint8_t*)0x7fff001fedfc = t387;
    *(uint8_t*)0x7fff001fedfb = t388;
    *(uint8_t*)0x7fff001fedfa = t389;
    *(uint8_t*)0x7fff001fedf9 = t390;
    *(uint64_t*)0x7fff001fedf8 = v6435;

    // 0x1812a21ef: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v6448;

    // 0x1812a21fa: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t391;
    *(uint8_t*)0x7fff001fed6e = t392;
    *(uint8_t*)0x7fff001fed6d = t393;
    *(uint8_t*)0x7fff001fed6c = t394;
    *(uint8_t*)0x7fff001fed6b = t395;
    *(uint8_t*)0x7fff001fed6a = t396;
    *(uint8_t*)0x7fff001fed69 = t397;
    *(uint64_t*)0x7fff001fed68 = v6461;

    // 0x1812a2208: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t398;
    *(uint8_t*)0x7fff001fed56 = t399;
    *(uint8_t*)0x7fff001fed55 = t400;
    *(uint8_t*)0x7fff001fed54 = t401;
    *(uint8_t*)0x7fff001fed53 = t402;
    *(uint8_t*)0x7fff001fed52 = t403;
    *(uint8_t*)0x7fff001fed51 = t404;
    *(uint64_t*)0x7fff001fed50 = v6474;

    // 0x1812a2216: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t405;
    *(uint8_t*)0x7fff001fed4e = t406;
    *(uint8_t*)0x7fff001fed4d = t407;
    *(uint8_t*)0x7fff001fed4c = t408;
    *(uint8_t*)0x7fff001fed4b = t409;
    *(uint8_t*)0x7fff001fed4a = t410;
    *(uint8_t*)0x7fff001fed49 = t411;
    *(uint64_t*)0x7fff001fed48 = v6487;

    // 0x1812a2227: mov qword ptr [rcx + r8], r10
    *(uint64_t*)0x7fff001ff0b8 = v6000;

    // 0x1812a2272: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6570;

    // 0x1812a22d4: cmp r13, r10
    *(bytes<0>*)<sym> = 0x64f7e1c3293186e9;

    // 0x1812a22e8: cmp r13, rbx
    *(bytes<0>*)<sym> = 0x64f7e1c3293186ea;

    // 0x1812a22fd: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6702;

    // 0x1812a234f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6816;

    // 0x1812a23f9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7015;

    // 0x1812a2554: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6a44cca5fd728c07;

    // 0x1812a260c: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x21;
    *(uint8_t*)0x7fff001fedce = 0x1d;
    *(uint8_t*)0x7fff001fedcd = 0x35;
    *(uint8_t*)0x7fff001fedcc = 0x2b;
    *(uint8_t*)0x7fff001fedcb = 0x75;
    *(uint8_t*)0x7fff001fedca = 0x2f;
    *(uint8_t*)0x7fff001fedc9 = 0xfa;
    *(uint64_t*)0x7fff001fedc8 = v5669;

    // 0x1812a2616: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v7675;

    // 0x1812a2676: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x11a2be0df20e086b;

    // 0x1812a26b8: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7856;

    // 0x1812a26cd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7894;

    // 0x1812a278b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x33;
    *(uint8_t*)0x7fff001fed8e = 0xd6;
    *(uint8_t*)0x7fff001fed8d = 0xe2;
    *(uint8_t*)0x7fff001fed8c = 0x2c;
    *(uint8_t*)0x7fff001fed8b = 0x8;
    *(uint8_t*)0x7fff001fed8a = 0x15;
    *(uint8_t*)0x7fff001fed89 = 0x10;
    *(uint64_t*)0x7fff001fed88 = v8119;

    // 0x1812a27af: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8168;

    // 0x1812a27ce: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7992;

    // 0x1812a2834: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8332;

    // 0x1812a28a1: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xd6;
    *(uint8_t*)0x7fff001fed7e = 0x2f;
    *(uint8_t*)0x7fff001fed7d = 0xe4;
    *(uint8_t*)0x7fff001fed7c = 0x73;
    *(uint8_t*)0x7fff001fed7b = 0x2e;
    *(uint8_t*)0x7fff001fed7a = 0xa5;
    *(uint8_t*)0x7fff001fed79 = 0x96;
    *(uint64_t*)0x7fff001fed78 = v8471;

    // 0x1812a28c3: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v8524;

    // 0x1812a28ff: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xb0;
    *(uint8_t*)0x7fff001fed86 = 0x5e;
    *(uint8_t*)0x7fff001fed85 = 0x88;
    *(uint8_t*)0x7fff001fed84 = 0xfd;
    *(uint8_t*)0x7fff001fed83 = 0xa5;
    *(uint8_t*)0x7fff001fed82 = 0x81;
    *(uint8_t*)0x7fff001fed81 = 0xc;
    *(uint64_t*)0x7fff001fed80 = v8607;

    // 0x1812a2926: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8660;

    // 0x1812a2937: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8694;

    // 0x1812a296c: mov qword ptr [rcx], r8
    *(uint64_t*)0x7fff001fee40 = v8615;

    // 0x1812a296f: mov qword ptr [rcx + 8], rdx
    *(uint64_t*)0x7fff001fee48 = v8724;

    // 0x1812a2983: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8678;

    // 0x1812a2991: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t412;
    *(uint8_t*)0x7fff001fee7e = t413;
    *(uint8_t*)0x7fff001fee7d = t414;
    *(uint8_t*)0x7fff001fee7c = t415;
    *(uint8_t*)0x7fff001fee7b = t416;
    *(uint8_t*)0x7fff001fee7a = t417;
    *(uint8_t*)0x7fff001fee79 = t418;
    *(uint64_t*)0x7fff001fee78 = v8824;

    // 0x1812a299d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x81;
    *(uint8_t*)0x7fff001fedfe = 0x35;
    *(uint8_t*)0x7fff001fedfd = 0x18;
    *(uint8_t*)0x7fff001fedfc = 0xf0;
    *(uint8_t*)0x7fff001fedfb = 0x4a;
    *(uint8_t*)0x7fff001fedfa = 0xb7;
    *(uint8_t*)0x7fff001fedf9 = 0xca;
    *(uint64_t*)0x7fff001fedf8 = v8845;

    // 0x1812a29d8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8898;

    // 0x1812a2a49: mov qword ptr [r8 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t419;
    *(uint8_t*)0x7fff001feebe = t420;
    *(uint8_t*)0x7fff001feebd = t421;
    *(uint8_t*)0x7fff001feebc = t422;
    *(uint8_t*)0x7fff001feebb = t423;
    *(uint8_t*)0x7fff001feeba = t424;
    *(uint8_t*)0x7fff001feeb9 = t425;
    *(uint64_t*)0x7fff001feeb8 = v9062;

    // 0x1812a2a54: mov qword ptr [r8 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t426;
    *(uint8_t*)0x7fff001feefe = t427;
    *(uint8_t*)0x7fff001feefd = t428;
    *(uint8_t*)0x7fff001feefc = t429;
    *(uint8_t*)0x7fff001feefb = t430;
    *(uint8_t*)0x7fff001feefa = t431;
    *(uint8_t*)0x7fff001feef9 = t432;
    *(uint64_t*)0x7fff001feef8 = v9081;

    // 0x1812a2aba: mov qword ptr [r8 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = t433;
    *(uint8_t*)0x7fff001fef06 = t434;
    *(uint8_t*)0x7fff001fef05 = t435;
    *(uint8_t*)0x7fff001fef04 = t436;
    *(uint8_t*)0x7fff001fef03 = t437;
    *(uint8_t*)0x7fff001fef02 = t438;
    *(uint8_t*)0x7fff001fef01 = t439;
    *(uint64_t*)0x7fff001fef00 = v9174;

    // 0x1812a2add: mov qword ptr [r8 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v9211;

    // 0x1812a2af5: mov qword ptr [r8 + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v9244;

    // 0x1812a2b06: imul ecx, r13d, 0xb538d833
    *(bytes<0>*)<sym> = t440;

    // 0x1812a2b55: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t441;
    *(uint8_t*)0x7fff001fefb6 = t442;
    *(uint8_t*)0x7fff001fefb5 = t443;
    *(uint8_t*)0x7fff001fefb4 = t444;
    *(uint8_t*)0x7fff001fefb3 = t445;
    *(uint8_t*)0x7fff001fefb2 = t446;
    *(uint8_t*)0x7fff001fefb1 = t447;
    *(uint64_t*)0x7fff001fefb0 = v9378;

    // 0x1812a2ba4: mov qword ptr [r11 + 0x178], rsi
    *(uint64_t*)0x7fff001fefb8 = v9475;

    // 0x1812a2bdd: mov qword ptr [r11 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v9548;

    // 0x1812a2c21: mov qword ptr [r11 + 0x1a0], r8
    *(uint64_t*)0x7fff001fefe0 = v9618;

    // 0x1812a2c40: mov qword ptr [r11 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v9649;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v9784;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t448;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0a7 = v9484;
    *(uint8_t*)0x7fff001ff0a6 = v9485;
    *(uint8_t*)0x7fff001ff0a5 = v9486;
    *(uint8_t*)0x7fff001ff0a4 = v9487;
    *(uint8_t*)0x7fff001ff0a3 = v9488;
    *(uint8_t*)0x7fff001ff0a2 = v9489;
    *(uint8_t*)0x7fff001ff0a1 = v9490;
    *(uint8_t*)0x7fff001ff09f = v9387;
    *(uint8_t*)0x7fff001ff09e = v9388;
    *(uint8_t*)0x7fff001ff09d = v9389;
    *(uint8_t*)0x7fff001ff09c = v9390;
    *(uint8_t*)0x7fff001ff09b = v9391;
    *(uint8_t*)0x7fff001ff09a = v9392;
    *(uint8_t*)0x7fff001ff099 = v9393;
    *(uint128_t*)0x7fff001ff098 = v9870;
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
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t449;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v2554;
    *(uint8_t*)0x7fff001ff066 = v2555;
    *(uint8_t*)0x7fff001ff065 = v2556;
    *(uint8_t*)0x7fff001ff064 = v2557;
    *(uint8_t*)0x7fff001ff063 = v2558;
    *(uint8_t*)0x7fff001ff062 = v2559;
    *(uint8_t*)0x7fff001ff061 = v2560;
    *(uint8_t*)0x7fff001ff060 = v2561;
    *(uint8_t*)0x7fff001ff05f = v2535;
    *(uint8_t*)0x7fff001ff05e = v2536;
    *(uint8_t*)0x7fff001ff05d = v2537;
    *(uint8_t*)0x7fff001ff05c = v2538;
    *(uint8_t*)0x7fff001ff05b = v2539;
    *(uint8_t*)0x7fff001ff05a = v2540;
    *(uint8_t*)0x7fff001ff059 = v2541;
    *(uint128_t*)0x7fff001ff058 = v9991;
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
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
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
    *(uint8_t*)0x7fff001ff025 = 0x60;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x4;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x6000000004000000000000000000;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t450;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2415;
    *(uint8_t*)0x7fff001feff6 = v2416;
    *(uint8_t*)0x7fff001feff5 = v2417;
    *(uint8_t*)0x7fff001feff4 = v2418;
    *(uint8_t*)0x7fff001feff3 = v2419;
    *(uint8_t*)0x7fff001feff2 = v2420;
    *(uint8_t*)0x7fff001feff1 = v2421;
    *(uint8_t*)0x7fff001feff0 = v2422;
    *(uint8_t*)0x7fff001fefef = v9183;
    *(uint8_t*)0x7fff001fefee = v9184;
    *(uint8_t*)0x7fff001fefed = v9185;
    *(uint8_t*)0x7fff001fefec = v9186;
    *(uint8_t*)0x7fff001fefeb = v9187;
    *(uint8_t*)0x7fff001fefea = v9188;
    *(uint8_t*)0x7fff001fefe9 = v9189;
    *(uint128_t*)0x7fff001fefe8 = v10202;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t451;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v9084;
    *(uint8_t*)0x7fff001fefe6 = v9085;
    *(uint8_t*)0x7fff001fefe5 = v9086;
    *(uint8_t*)0x7fff001fefe4 = v9087;
    *(uint8_t*)0x7fff001fefe3 = v9088;
    *(uint8_t*)0x7fff001fefe2 = v9089;
    *(uint8_t*)0x7fff001fefe1 = v9090;
    *(uint8_t*)0x7fff001fefdf = v2357;
    *(uint8_t*)0x7fff001fefde = v2358;
    *(uint8_t*)0x7fff001fefdd = v2359;
    *(uint8_t*)0x7fff001fefdc = v2360;
    *(uint8_t*)0x7fff001fefdb = v2361;
    *(uint8_t*)0x7fff001fefda = v2362;
    *(uint8_t*)0x7fff001fefd9 = v2363;
    *(uint128_t*)0x7fff001fefd8 = v10233;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t452;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2365;
    *(uint8_t*)0x7fff001fefd6 = v2366;
    *(uint8_t*)0x7fff001fefd5 = v2367;
    *(uint8_t*)0x7fff001fefd4 = v2368;
    *(uint8_t*)0x7fff001fefd3 = v2369;
    *(uint8_t*)0x7fff001fefd2 = v2370;
    *(uint8_t*)0x7fff001fefd1 = v2371;
    *(uint8_t*)0x7fff001fefcf = v2346;
    *(uint8_t*)0x7fff001fefce = v2347;
    *(uint8_t*)0x7fff001fefcd = v2348;
    *(uint8_t*)0x7fff001fefcc = v2349;
    *(uint8_t*)0x7fff001fefcb = v2350;
    *(uint8_t*)0x7fff001fefca = v2351;
    *(uint8_t*)0x7fff001fefc9 = v2352;
    *(uint128_t*)0x7fff001fefc8 = v10264;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t453;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2316;
    *(uint8_t*)0x7fff001fefb6 = v2317;
    *(uint8_t*)0x7fff001fefb5 = v2318;
    *(uint8_t*)0x7fff001fefb4 = v2319;
    *(uint8_t*)0x7fff001fefb3 = v2320;
    *(uint8_t*)0x7fff001fefb2 = v2321;
    *(uint8_t*)0x7fff001fefb1 = v2322;
    *(uint8_t*)0x7fff001fefaf = v2305;
    *(uint8_t*)0x7fff001fefae = v2306;
    *(uint8_t*)0x7fff001fefad = v2307;
    *(uint8_t*)0x7fff001fefac = v2308;
    *(uint8_t*)0x7fff001fefab = v2309;
    *(uint8_t*)0x7fff001fefaa = v2310;
    *(uint8_t*)0x7fff001fefa9 = v2311;
    *(uint128_t*)0x7fff001fefa8 = v10325;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t454;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v9071;
    *(uint8_t*)0x7fff001fefa6 = v9072;
    *(uint8_t*)0x7fff001fefa5 = v9073;
    *(uint8_t*)0x7fff001fefa4 = v9074;
    *(uint8_t*)0x7fff001fefa3 = v9075;
    *(uint8_t*)0x7fff001fefa2 = v9076;
    *(uint8_t*)0x7fff001fefa1 = v9077;
    *(uint8_t*)0x7fff001fef9f = v2275;
    *(uint8_t*)0x7fff001fef9e = v2276;
    *(uint8_t*)0x7fff001fef9d = v2277;
    *(uint8_t*)0x7fff001fef9c = v2278;
    *(uint8_t*)0x7fff001fef9b = v2279;
    *(uint8_t*)0x7fff001fef9a = v2280;
    *(uint8_t*)0x7fff001fef99 = v2281;
    *(uint128_t*)0x7fff001fef98 = v10356;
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
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x7f;
    *(uint8_t*)0x7fff001fef7a = 0xff;
    *(uint8_t*)0x7fff001fef79 = 0xb6;
    *(uint128_t*)0x7fff001fef78 = 0x17fffb669;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t455;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v8833;
    *(uint8_t*)0x7fff001fef66 = v8834;
    *(uint8_t*)0x7fff001fef65 = v8835;
    *(uint8_t*)0x7fff001fef64 = v8836;
    *(uint8_t*)0x7fff001fef63 = v8837;
    *(uint8_t*)0x7fff001fef62 = v8838;
    *(uint8_t*)0x7fff001fef61 = v8839;
    *(uint8_t*)0x7fff001fef5f = v2146;
    *(uint8_t*)0x7fff001fef5e = v2147;
    *(uint8_t*)0x7fff001fef5d = v2148;
    *(uint8_t*)0x7fff001fef5c = v2149;
    *(uint8_t*)0x7fff001fef5b = v2150;
    *(uint8_t*)0x7fff001fef5a = v2151;
    *(uint8_t*)0x7fff001fef59 = v2152;
    *(uint128_t*)0x7fff001fef58 = v10477;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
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
    *(uint128_t*)0x7fff001fef38 = 0x2;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0xb05e88fda5810c45;

    // 0x18136d258: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef28 = v10622;

    // 0x18136d269: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff0cf = 0xb9;
    *(uint8_t*)0x7fff001ff0ce = 0x7b;
    *(uint8_t*)0x7fff001ff0cd = 0x29;
    *(uint8_t*)0x7fff001ff0cc = 0x6f;
    *(uint8_t*)0x7fff001ff0cb = 0x5c;
    *(uint8_t*)0x7fff001ff0ca = 0xc0;
    *(uint8_t*)0x7fff001ff0c9 = 0x82;
    *(uint64_t*)0x7fff001ff0c8 = v10643;

    // 0x18070a9ee: push rbp
    *(uint8_t*)0x7fff001fef17 = t456;
    *(uint8_t*)0x7fff001fef16 = t457;
    *(uint8_t*)0x7fff001fef15 = t458;
    *(uint8_t*)0x7fff001fef14 = t459;
    *(uint8_t*)0x7fff001fef13 = t460;
    *(uint8_t*)0x7fff001fef12 = t461;
    *(uint8_t*)0x7fff001fef11 = t462;
    *(uint64_t*)0x7fff001fef10 = v9780;

    // 0x18070aa09: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fee07 = v9882;
    *(uint8_t*)0x7fff001fee06 = v9883;
    *(uint8_t*)0x7fff001fee05 = v9884;
    *(uint8_t*)0x7fff001fee04 = v9885;
    *(uint8_t*)0x7fff001fee03 = v9886;
    *(uint8_t*)0x7fff001fee02 = v9887;
    *(uint8_t*)0x7fff001fee01 = v9888;
    *(uint64_t*)0x7fff001fee00 = v10706;

    // 0x18070aa18: mov edi, eax
    *(bytes<0>*)<sym> = t463;

    // 0x18070aa1a: shr edi, 0x1f
    *(bytes<0>*)<sym> = t464;

    // 0x18070aa1d: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001feeff = t465;
    *(uint8_t*)0x7fff001feefe = t466;
    *(uint8_t*)0x7fff001feefd = t467;
    *(uint8_t*)0x7fff001feefc = t468;
    *(uint8_t*)0x7fff001feefb = t469;
    *(uint8_t*)0x7fff001feefa = t470;
    *(uint8_t*)0x7fff001feef9 = t471;
    *(uint64_t*)0x7fff001feef8 = v10725;

    // 0x18070aa28: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001feedf = t472;
    *(uint8_t*)0x7fff001feede = t473;
    *(uint8_t*)0x7fff001feedd = t474;
    *(uint8_t*)0x7fff001feedc = t475;
    *(uint8_t*)0x7fff001feedb = t476;
    *(uint8_t*)0x7fff001feeda = t477;
    *(uint8_t*)0x7fff001feed9 = t478;
    *(uint64_t*)0x7fff001feed8 = v10704;

    // 0x18070aa33: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fef07 = t479;
    *(uint8_t*)0x7fff001fef06 = t480;
    *(uint8_t*)0x7fff001fef05 = t481;
    *(uint8_t*)0x7fff001fef04 = t482;
    *(uint8_t*)0x7fff001fef03 = t483;
    *(uint8_t*)0x7fff001fef02 = t484;
    *(uint8_t*)0x7fff001fef01 = t485;
    *(uint64_t*)0x7fff001fef00 = v10764;

    // 0x18070aa41: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x439f225f1e5c3735;

    // 0x18070aa44: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fef0f = 0x0;

    // 0x18070aa55: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x439f225f1e5c3736;

    // 0x18070aa7a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf6c216f54b000868;

    // 0x18070aaf7: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001feef0 = v10861;

    // 0x18070ab23: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fee0f = 0x3a;
    *(uint8_t*)0x7fff001fee0e = 0xc5;
    *(uint8_t*)0x7fff001fee0d = 0x79;
    *(uint8_t*)0x7fff001fee0c = 0x33;
    *(uint8_t*)0x7fff001fee0b = 0xc1;
    *(uint8_t*)0x7fff001fee0a = 0xc3;
    *(uint8_t*)0x7fff001fee09 = 0x55;
    *(uint64_t*)0x7fff001fee08 = v11025;

    // 0x18070ab34: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001feee0 = v10948;

    // 0x18070ab45: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fee17 = 0x28;
    *(uint8_t*)0x7fff001fee16 = 0xf5;
    *(uint8_t*)0x7fff001fee15 = 0xc0;
    *(uint8_t*)0x7fff001fee14 = 0x4a;
    *(uint8_t*)0x7fff001fee13 = 0x59;
    *(uint8_t*)0x7fff001fee12 = 0x4f;
    *(uint8_t*)0x7fff001fee11 = 0x8d;
    *(uint64_t*)0x7fff001fee10 = v11074;

    // 0x18070ab4c: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v10812;

    // 0x18070aba1: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fee2f = 0xfd;
    *(uint8_t*)0x7fff001fee2e = 0xb1;
    *(uint8_t*)0x7fff001fee2d = 0x3f;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0xbe;
    *(uint8_t*)0x7fff001fee2a = 0xa5;
    *(uint8_t*)0x7fff001fee29 = 0x4e;
    *(uint64_t*)0x7fff001fee28 = v11195;

    // 0x18070abe2: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v11261;

    // 0x18070ac39: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001feee8 = v11217;

    // 0x18070ac5f: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fee6f = 0x91;
    *(uint8_t*)0x7fff001fee6e = 0x8;
    *(uint8_t*)0x7fff001fee6d = 0x53;
    *(uint8_t*)0x7fff001fee6c = 0x83;
    *(uint8_t*)0x7fff001fee6b = 0xfb;
    *(uint8_t*)0x7fff001fee6a = 0x9b;
    *(uint8_t*)0x7fff001fee69 = 0x38;
    *(uint64_t*)0x7fff001fee68 = v11350;

    // 0x18070acb5: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001fee87 = 0xb9;
    *(uint8_t*)0x7fff001fee86 = 0x7b;
    *(uint8_t*)0x7fff001fee85 = 0x29;
    *(uint8_t*)0x7fff001fee84 = 0x6f;
    *(uint8_t*)0x7fff001fee83 = 0x5c;
    *(uint8_t*)0x7fff001fee82 = 0xc0;
    *(uint8_t*)0x7fff001fee81 = 0x82;
    *(uint64_t*)0x7fff001fee80 = v10719;

    // 0x18070acbc: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v10855;

    // 0x18070acd4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v11566;

    // 0x18070ace5: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v11595;

    // 0x18070acef: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11610;

    // 0x18070acff: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v11637;

    // 0x18070ad03: movzx eax, bl
    *(bytes<0>*)<sym> = t486;
    *(bytes<0>*)<sym> = t487;

    // 0x18070ad0f: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fee1f = t488;
    *(uint8_t*)0x7fff001fee1e = t489;
    *(uint8_t*)0x7fff001fee1d = t490;
    *(uint8_t*)0x7fff001fee1c = t491;
    *(uint8_t*)0x7fff001fee1b = t492;
    *(uint8_t*)0x7fff001fee1a = t493;
    *(uint8_t*)0x7fff001fee19 = t494;
    *(uint64_t*)0x7fff001fee18 = v11668;

    // 0x18070ad19: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v11686;

    // 0x18070ad47: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fee3f = t495;
    *(uint8_t*)0x7fff001fee3e = t496;
    *(uint8_t*)0x7fff001fee3d = t497;
    *(uint8_t*)0x7fff001fee3c = t498;
    *(uint8_t*)0x7fff001fee3b = t499;
    *(uint8_t*)0x7fff001fee3a = t500;
    *(uint8_t*)0x7fff001fee39 = t501;
    *(uint64_t*)0x7fff001fee38 = v11722;

    // 0x18070ad52: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001feeb7 = 0xad;
    *(uint8_t*)0x7fff001feeb6 = 0xfc;
    *(uint8_t*)0x7fff001feeb5 = 0xde;
    *(uint8_t*)0x7fff001feeb4 = 0x30;
    *(uint8_t*)0x7fff001feeb3 = 0x97;
    *(uint8_t*)0x7fff001feeb2 = 0x89;
    *(uint8_t*)0x7fff001feeb1 = 0x80;
    *(uint64_t*)0x7fff001feeb0 = v11737;

    // 0x18070ad5b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fee67 = t502;
    *(uint8_t*)0x7fff001fee66 = t503;
    *(uint8_t*)0x7fff001fee65 = t504;
    *(uint8_t*)0x7fff001fee64 = t505;
    *(uint8_t*)0x7fff001fee63 = t506;
    *(uint8_t*)0x7fff001fee62 = t507;
    *(uint8_t*)0x7fff001fee61 = t508;
    *(uint64_t*)0x7fff001fee60 = v11750;

    // 0x18070ad67: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x1;
    *(uint8_t*)0x7fff001feeab = 0x7f;
    *(uint8_t*)0x7fff001feeaa = 0xff;
    *(uint8_t*)0x7fff001feea9 = 0xb6;
    *(uint64_t*)0x7fff001feea8 = v11763;

    // 0x18070ad70: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fee57 = t509;
    *(uint8_t*)0x7fff001fee56 = t510;
    *(uint8_t*)0x7fff001fee55 = t511;
    *(uint8_t*)0x7fff001fee54 = t512;
    *(uint8_t*)0x7fff001fee53 = t513;
    *(uint8_t*)0x7fff001fee52 = t514;
    *(uint8_t*)0x7fff001fee51 = t515;
    *(uint64_t*)0x7fff001fee50 = v11776;

    // 0x18070ad7a: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x7f;
    *(uint8_t*)0x7fff001fee44 = 0xff;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x1f;
    *(uint8_t*)0x7fff001fee41 = 0xef;
    *(uint64_t*)0x7fff001fee40 = v10599;

    // 0x18070ad89: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fee77 = t516;
    *(uint8_t*)0x7fff001fee76 = t517;
    *(uint8_t*)0x7fff001fee75 = t518;
    *(uint8_t*)0x7fff001fee74 = t519;
    *(uint8_t*)0x7fff001fee73 = t520;
    *(uint8_t*)0x7fff001fee72 = t521;
    *(uint8_t*)0x7fff001fee71 = t522;
    *(uint64_t*)0x7fff001fee70 = v11802;

    // 0x18070ad9f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v11817;

    // 0x18070adad: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v11830;

    // 0x18070ae35: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v11815;

    // 0x18070ae54: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x86334b4ba2bb852b;

    // 0x18070aee7: movzx edi, r9b
    *(bytes<0>*)<sym> = t523;
    *(bytes<0>*)<sym> = t524;

    // 0x18070af33: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v12280;

    // 0x18070afa2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fef07 = 0x81;
    *(uint8_t*)0x7fff001fef06 = 0x35;
    *(uint8_t*)0x7fff001fef05 = 0x18;
    *(uint8_t*)0x7fff001fef04 = 0xf0;
    *(uint8_t*)0x7fff001fef03 = 0x4a;
    *(uint8_t*)0x7fff001fef02 = 0xb7;
    *(uint8_t*)0x7fff001fef01 = 0xca;
    *(uint64_t*)0x7fff001fef00 = v12438;

    // 0x18070b065: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001feeef = 0xa3;
    *(uint8_t*)0x7fff001feeee = 0x1d;
    *(uint8_t*)0x7fff001feeed = 0x63;
    *(uint8_t*)0x7fff001feeec = 0x63;
    *(uint8_t*)0x7fff001feeeb = 0x52;
    *(uint8_t*)0x7fff001feeea = 0x35;
    *(uint8_t*)0x7fff001feee9 = 0x70;
    *(uint64_t*)0x7fff001feee8 = v12658;

    // 0x18070b0e2: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001feef7 = t525;
    *(uint8_t*)0x7fff001feef6 = t526;
    *(uint8_t*)0x7fff001feef5 = t527;
    *(uint8_t*)0x7fff001feef4 = t528;
    *(uint8_t*)0x7fff001feef3 = t529;
    *(uint8_t*)0x7fff001feef2 = t530;
    *(uint8_t*)0x7fff001feef1 = t531;
    *(uint64_t*)0x7fff001feef0 = v12830;

    // 0x18070b13a: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001feee7 = t532;
    *(uint8_t*)0x7fff001feee6 = t533;
    *(uint8_t*)0x7fff001feee5 = t534;
    *(uint8_t*)0x7fff001feee4 = t535;
    *(uint8_t*)0x7fff001feee3 = t536;
    *(uint8_t*)0x7fff001feee2 = t537;
    *(uint8_t*)0x7fff001feee1 = t538;
    *(uint64_t*)0x7fff001feee0 = v12921;

    // 0x18070b219: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fef2f = t539;
    *(uint8_t*)0x7fff001fef2e = t540;
    *(uint8_t*)0x7fff001fef2d = t541;
    *(uint8_t*)0x7fff001fef2c = t542;
    *(uint8_t*)0x7fff001fef2b = t543;
    *(uint8_t*)0x7fff001fef2a = t544;
    *(uint8_t*)0x7fff001fef29 = t545;
    *(uint64_t*)0x7fff001fef28 = v13201;

    // 0x18070b21c: mov qword ptr [rcx + 0x38], r8
    *(uint8_t*)0x7fff001fef67 = t546;
    *(uint8_t*)0x7fff001fef66 = t547;
    *(uint8_t*)0x7fff001fef65 = t548;
    *(uint8_t*)0x7fff001fef64 = t549;
    *(uint8_t*)0x7fff001fef63 = t550;
    *(uint8_t*)0x7fff001fef62 = t551;
    *(uint8_t*)0x7fff001fef61 = t552;
    *(uint64_t*)0x7fff001fef60 = v12974;

    // 0x18070b220: mov qword ptr [rcx + 0x78], rbx
    *(uint8_t*)0x7fff001fefa7 = t553;
    *(uint8_t*)0x7fff001fefa6 = t554;
    *(uint8_t*)0x7fff001fefa5 = t555;
    *(uint8_t*)0x7fff001fefa4 = t556;
    *(uint8_t*)0x7fff001fefa3 = t557;
    *(uint8_t*)0x7fff001fefa2 = t558;
    *(uint8_t*)0x7fff001fefa1 = t559;
    *(uint64_t*)0x7fff001fefa0 = v12996;

    // 0x18070b224: mov qword ptr [rcx + 0x80], rsi
    *(uint8_t*)0x7fff001fefaf = t560;
    *(uint8_t*)0x7fff001fefae = t561;
    *(uint8_t*)0x7fff001fefad = t562;
    *(uint8_t*)0x7fff001fefac = t563;
    *(uint8_t*)0x7fff001fefab = t564;
    *(uint8_t*)0x7fff001fefaa = t565;
    *(uint8_t*)0x7fff001fefa9 = t566;
    *(uint64_t*)0x7fff001fefa8 = v13148;

    // 0x18070b294: mov qword ptr [rcx + 0xb8], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v13350;

    // 0x18070b2a2: mov qword ptr [rcx + 0xc0], rdx
    *(uint8_t*)0x7fff001fefef = t567;
    *(uint8_t*)0x7fff001fefee = t568;
    *(uint8_t*)0x7fff001fefed = t569;
    *(uint8_t*)0x7fff001fefec = t570;
    *(uint8_t*)0x7fff001fefeb = t571;
    *(uint8_t*)0x7fff001fefea = t572;
    *(uint8_t*)0x7fff001fefe9 = t573;
    *(uint64_t*)0x7fff001fefe8 = v13369;

    // 0x18070b2bf: mov qword ptr [rcx + 0x170], rdx
    *(uint8_t*)0x7fff001ff09f = t574;
    *(uint8_t*)0x7fff001ff09e = t575;
    *(uint8_t*)0x7fff001ff09d = t576;
    *(uint8_t*)0x7fff001ff09c = t577;
    *(uint8_t*)0x7fff001ff09b = t578;
    *(uint8_t*)0x7fff001ff09a = t579;
    *(uint8_t*)0x7fff001ff099 = t580;
    *(uint64_t*)0x7fff001ff098 = v13398;

    // 0x18070b33c: mov qword ptr [rcx + 0x178], rdx
    *(uint8_t*)0x7fff001ff0a7 = t581;
    *(uint8_t*)0x7fff001ff0a6 = t582;
    *(uint8_t*)0x7fff001ff0a5 = t583;
    *(uint8_t*)0x7fff001ff0a4 = t584;
    *(uint8_t*)0x7fff001ff0a3 = t585;
    *(uint8_t*)0x7fff001ff0a2 = t586;
    *(uint8_t*)0x7fff001ff0a1 = t587;
    *(uint64_t*)0x7fff001ff0a0 = v13542;

    // 0x18070b3a4: mov qword ptr [rcx + 0x198], rdx
    *(uint8_t*)0x7fff001ff0c7 = 0x21;
    *(uint8_t*)0x7fff001ff0c6 = 0x1d;
    *(uint8_t*)0x7fff001ff0c5 = 0x35;
    *(uint8_t*)0x7fff001ff0c4 = 0x2b;
    *(uint8_t*)0x7fff001ff0c3 = 0x75;
    *(uint8_t*)0x7fff001ff0c2 = 0x2f;
    *(uint8_t*)0x7fff001ff0c1 = 0xfa;
    *(uint64_t*)0x7fff001ff0c0 = v13645;

    // 0x1803fa101: call 0x180390039
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x1;
    *(uint8_t*)0x7fff001fef23 = 0x80;
    *(uint8_t*)0x7fff001fef22 = 0x3f;
    *(uint8_t*)0x7fff001fef21 = 0xa1;
    *(uint64_t*)0x7fff001fef20 = 0x1803fa106;
```
